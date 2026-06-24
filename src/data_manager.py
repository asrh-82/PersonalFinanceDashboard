from pathlib import Path


DATA_DIR = Path("data")


def ensure_data_dir() -> None:
    DATA_DIR.mkdir(exist_ok=True)