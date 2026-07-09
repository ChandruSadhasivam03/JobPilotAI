"""
Application Configuration

This module loads all application settings from environment variables.
"""

from pathlib import Path
import os
from dotenv import load_dotenv

# Root folder of the project
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


class Settings:
    """Application Settings"""

    APP_NAME = "JobPilot AI"

    VERSION = "1.0.0"

    AUTHOR = "Chandru"

    DATABASE_NAME = "jobpilot.db"

    DATABASE_PATH = BASE_DIR / "database"

    LOG_PATH = BASE_DIR / "logs"

    RESUME_PATH = BASE_DIR / "resumes"

    REPORT_PATH = BASE_DIR / "reports"

    SCREENSHOT_PATH = BASE_DIR / "screenshots"

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

    DATA_DIR = BASE_DIR / "app" / "data"

    SKILLS_FILE = DATA_DIR / "skills.json"


