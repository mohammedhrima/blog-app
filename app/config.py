import os


class Config:
    """Application configuration, overridable via environment variables."""

    SECRET_KEY = os.environ.get("SECRET_KEY") or os.urandom(24).hex()
    DATABASE = os.environ.get("DATABASE", "users.db")
