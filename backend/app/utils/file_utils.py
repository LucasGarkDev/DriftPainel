from pathlib import Path

ALLOWED_EXTENSIONS = {".csv", ".parquet"}


def get_extension(filename: str) -> str:
    return Path(filename).suffix.lower()


def is_allowed_dataset(filename: str) -> bool:
    return get_extension(filename) in ALLOWED_EXTENSIONS
