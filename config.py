import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATABASE_URL = os.getenv("DATABASE_URL")


def env_flag(name, default=False):
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret-key-for-production")
    SQLALCHEMY_DATABASE_URI = (
        DATABASE_URL
        or f"sqlite:///{(BASE_DIR / 'resume_builder.sqlite3').as_posix()}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    AUTO_CREATE_DATABASE = env_flag("AUTO_CREATE_DATABASE", default=not bool(DATABASE_URL))
    ADMIN_NAME = os.getenv("ADMIN_NAME", "Project Admin")
    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@resumeai.local")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")
