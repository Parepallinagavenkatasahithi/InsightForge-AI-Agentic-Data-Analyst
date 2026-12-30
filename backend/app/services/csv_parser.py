import csv
import io
import pandas as pd


def parse_delimited_bytes(filename: str, content: bytes) -> pd.DataFrame:
    """Parse CSV or TSV bytes with encoding fallback and delimiter detection."""
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else "csv"
    if ext not in {"csv", "tsv"}:
        raise ValueError("Only CSV and TSV files are supported.")
    if not content:
        raise ValueError("Uploaded file is empty.")

    last_err = None
    for enc in ("utf-8-sig", "utf-8", "latin1", "cp1252"):
        try:
            text = content.decode(enc)
            if ext == "tsv":
                sep = "\t"
            else:
                sample = text[:4096]
                try:
                    sep = csv.Sniffer().sniff(sample, delimiters=",\t;|").delimiter
                except csv.Error:
                    sep = ","
            df = pd.read_csv(io.StringIO(text), sep=sep)
            if df.empty:
                raise ValueError("File contains no data rows.")
            return df
        except ValueError:
            raise
        except Exception as e:
            last_err = e
    raise ValueError(f"Failed to parse delimited file: {last_err}")
