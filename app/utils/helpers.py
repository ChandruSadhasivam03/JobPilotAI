"""
Common helper functions for JobPilot AI.
"""

from pathlib import Path
from datetime import datetime
import json


def create_directory(path: Path) -> None:
    """
    Create a directory if it doesn't exist.
    """
    path.mkdir(parents=True, exist_ok=True)


def get_timestamp() -> str:
    """
    Return current timestamp.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_json(data: dict, file_path: Path) -> None:
    """
    Save dictionary as JSON.
    """
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_json(file_path: Path) -> dict:
    """
    Load JSON file.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def is_pdf(file_path: Path) -> bool:
    """
    Check if the file is a PDF.
    """
    return file_path.suffix.lower() == ".pdf"


def is_docx(file_path: Path) -> bool:
    """Check if the file has a .docx extension"""
    return file_path.suffix.lower() == ".docx"


