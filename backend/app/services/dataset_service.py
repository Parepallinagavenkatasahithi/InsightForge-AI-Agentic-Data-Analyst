import os
import uuid
import pandas as pd
import duckdb
from typing import Dict, List, Optional, Tuple, Any
from app.config import settings
from app.schemas.dataset import JoinSuggestion

class DatasetService:
    def __init__(self):
        # In-memory stores
        self.datasets: Dict[str, pd.DataFrame] = {}
        self.metadata: Dict[str, Dict[str, Any]] = {}
        self.duckdb_conn = duckdb.connect(database=':memory:')

    def validate_file(self, filename: str, content: bytes) -> Tuple[bool, str]:
        # File extension check
        ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        if ext != 'csv':
            return False, "Invalid file format. Only CSV files are supported."

        # File size check
        size_mb = len(content) / (1024 * 1024)
        if size_mb > settings.MAX_FILE_SIZE_MB:
            return False, f"File size exceeds limit of {settings.MAX_FILE_SIZE_MB} MB."

        if len(content) == 0:
            return False, "File is empty."

        return True, "Valid file"

    def load_dataset(self, filename: str, content: bytes) -> Tuple[str, pd.DataFrame]:
        valid, msg = self.validate_file(filename, content)
        if not valid:
            raise ValueError(msg)

        # Detect encoding
        df = None
        for enc in ['utf-8', 'latin1', 'iso-8859-1', 'cp1252']:
            try:
                import io
                df = pd.read_csv(io.BytesIO(content), encoding=enc)
                break
            except Exception:
                continue

        if df is None:
            raise ValueError("Failed to parse CSV file. Malformed format or unknown encoding.")

        if df.empty:
            raise ValueError("CSV file contains no data rows.")

        # Sanitize column names
        df.columns = [str(c).strip() for c in df.columns]

        # Duplicate columns handling
        if len(df.columns) != len(set(df.columns)):
            # Rename duplicates
            new_cols = []
            counts = {}
            for col in df.columns:
                if col in counts:
                    counts[col] += 1
                    new_cols.append(f"{col}_{counts[col]}")
                else:
                    counts[col] = 0
                    new_cols.append(col)
            df.columns = new_cols

        dataset_id = str(uuid.uuid4())[:8]
        safe_table_name = filename.rsplit('.', 1)[0].replace(' ', '_').replace('-', '_').lower()
        if not safe_table_name.isidentifier():
            safe_table_name = f"tbl_{dataset_id}"

        self.datasets[dataset_id] = df
        self.metadata[dataset_id] = {
            "dataset_id": dataset_id,
            "filename": filename,
            "table_name": safe_table_name,
            "rows": len(df),
            "columns": len(df.columns),
            "memory_kb": round(df.memory_usage(deep=True).sum() / 1024, 2)
        }

        # Register in DuckDB
        try:
            self.duckdb_conn.register(safe_table_name, df)
            self.duckdb_conn.register(f"df_{dataset_id}", df)
        except Exception as e:
            print(f"DuckDB registration warning: {e}")

        return dataset_id, df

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

                cols1 = set(df1.columns)
                cols2 = set(df2.columns)
                common = cols1.intersection(cols2)

                for c in common:
                    if 'id' in c.lower() or 'key' in c.lower() or c.lower() in ['code', 'number']:
                        suggestions.append(JoinSuggestion(
                            left_dataset=fn1,
                            right_dataset=fn2,
                            left_column=c,
                            right_column=c,
                            confidence=0.9,
                            reasoning=f"Matching join key '{c}' found in both {fn1} and {fn2}."
                        ))
        return suggestions

    def join_datasets(self, dataset_id_1: str, dataset_id_2: str, join_key: str) -> pd.DataFrame:
        df1 = self.get_dataset(dataset_id_1)
        df2 = self.get_dataset(dataset_id_2)
        if df1 is None or df2 is None:
            raise ValueError("One or both datasets not found.")
        if join_key not in df1.columns or join_key not in df2.columns:
            raise ValueError(f"Join key '{join_key}' not present in both datasets.")

        merged = pd.merge(df1, df2, on=join_key, how='inner', suffixes=('_left', '_right'))
        return merged

dataset_service = DatasetService()
