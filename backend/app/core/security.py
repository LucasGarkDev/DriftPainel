from pathlib import Path
from re import sub


def sanitize_filename(filename: str) -> str:
    safe = Path(filename).name.strip().replace(" ", "_")
    safe = sub(r"[^A-Za-z0-9._-]", "_", safe)
    return safe or "dataset.csv"
