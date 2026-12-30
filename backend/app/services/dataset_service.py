import io
import os
import re
import uuid
import pandas as pd
import duckdb
from typing import Dict, List, Optional, Tuple, Any
from app.config import settings
from app.schemas.dataset import JoinSuggestion


class DatasetService:
    def __init__(self):
        self.datasets: Dict[str, pd.DataFrame] = {}
        self.metadata: Dict[str, Dict[str, Any]] = {}
        self.duckdb_conn = duckdb.connect(database=':memory:')

    def validate_file(self, filename: str, content: bytes) -> Tuple[bool, str]:
        ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        if ext != 'csv':
            return False, "Invalid file format. Only CSV files are supported."
        size_mb = len(content) / (1024 * 1024)
        if size_mb > settings.MAX_FILE_SIZE_MB:
            return False, f"File size exceeds limit of {settings.MAX_FILE_SIZE_MB} MB."
        if len(content) == 0:
            return False, "File is empty."
        return True, "Valid file"

    def _unique_table_name(self, filename: str, dataset_id: str) -> str:
        base = re.sub(r"[^a-zA-Z0-9_]", "_", filename.rsplit('.', 1)[0].strip().lower()).strip("_")
        if not base or not base[0].isalpha():
            base = f"tbl_{dataset_id}"
        existing = {m["table_name"] for m in self.metadata.values()}
        candidate = base
        counter = 2
        while candidate in existing:
            candidate = f"{base}_{counter}"
            counter += 1
        return candidate

    def load_dataset(self, filename: str, content: bytes) -> Tuple[str, pd.DataFrame]:
        valid, msg = self.validate_file(filename, content)
        if not valid:
            raise ValueError(msg)

        df = None
        for enc in ['utf-8', 'latin1', 'iso-8859-1', 'cp1252']:
            try:
                df = pd.read_csv(io.BytesIO(content), encoding=enc)
                break
            except Exception:
                continue

        if df is None:
            raise ValueError("Failed to parse CSV file. Malformed format or unknown encoding.")
        if df.empty:
            raise ValueError("CSV file contains no data rows.")

        df.columns = [str(c).strip() for c in df.columns]
        if len(df.columns) != len(set(df.columns)):
            new_cols, counts = [], {}
            for col in df.columns:
                if col in counts:
                    counts[col] += 1
                    new_cols.append(f"{col}_{counts[col]}")
                else:
                    counts[col] = 0
                    new_cols.append(col)
            df.columns = new_cols

        dataset_id = str(uuid.uuid4())[:8]
        safe_table_name = self._unique_table_name(filename, dataset_id)
        safe_name = os.path.basename(filename)

        self.datasets[dataset_id] = df
        self.metadata[dataset_id] = {
            "dataset_id": dataset_id,
            "filename": safe_name,
            "table_name": safe_table_name,
            "rows": len(df),
            "columns": len(df.columns),
            "memory_kb": round(df.memory_usage(deep=True).sum() / 1024, 2),
        }

        try:
            self.duckdb_conn.register(safe_table_name, df)
            self.duckdb_conn.register(f"df_{dataset_id}", df)
        except Exception as e:
            print(f"DuckDB registration warning: {e}")

        return dataset_id, df

    def delete_dataset(self, dataset_id: str) -> bool:
        meta = self.metadata.pop(dataset_id, None)
        df = self.datasets.pop(dataset_id, None)
        if meta is None and df is None:
            return False
        for view in filter(None, [meta.get("table_name") if meta else None, f"df_{dataset_id}"]):
            try:
                self.duckdb_conn.unregister(view)
            except Exception:
                pass
        return True

    def get_dataset(self, dataset_id: str) -> Optional[pd.DataFrame]:
        return self.datasets.get(dataset_id)

    def get_metadata(self, dataset_id: str) -> Optional[Dict[str, Any]]:
        return self.metadata.get(dataset_id)

    def list_datasets(self) -> List[Dict[str, Any]]:
        return list(self.metadata.values())

    def infer_joins(self) -> List[JoinSuggestion]:
        suggestions = []
        ids = list(self.datasets.keys())
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                id1, id2 = ids[i], ids[j]
                df1, df2 = self.datasets[id1], self.datasets[id2]
                fn1, fn2 = self.metadata[id1]['filename'], self.metadata[id2]['filename']
                for c in set(df1.columns).intersection(set(df2.columns)):
                    if 'id' in c.lower() or 'key' in c.lower() or c.lower() in ['code', 'number']:
                        suggestions.append(
                            JoinSuggestion(
                                left_dataset=fn1,
                                right_dataset=fn2,
                                left_column=c,
                                right_column=c,
                                confidence=0.9,
                                reasoning=f"Matching join key '{c}' found in both {fn1} and {fn2}.",
                            )
                        )
        return suggestions

    def join_datasets(self, dataset_id_1: str, dataset_id_2: str, join_key: str) -> pd.DataFrame:
        df1 = self.get_dataset(dataset_id_1)
        df2 = self.get_dataset(dataset_id_2)
        if df1 is None or df2 is None:
            raise ValueError("One or both datasets not found.")
        if join_key not in df1.columns or join_key not in df2.columns:
            raise ValueError(f"Join key '{join_key}' not present in both datasets.")
        return pd.merge(df1, df2, on=join_key, how='inner', suffixes=('_left', '_right'))


dataset_service = DatasetService()
