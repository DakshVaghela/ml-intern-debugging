# type_c_env/L1/model_loader.py
import os
from pathlib import Path


def get_model_path() -> Path:
    """
    BUG: os.environ["MODEL_PATH"] raises KeyError if env var not set.
    Fix option 1: export MODEL_PATH=/tmp/model.pkl in shell
    Fix option 2: use python-dotenv: from dotenv import load_dotenv; load_dotenv()
    """
    model_path = os.environ["MODEL_PATH"]  # BUG: KeyError if not set
    return Path(model_path)


def load_model_metadata() -> dict:
    path = get_model_path()
    return {"path": str(path), "exists": path.exists()}
