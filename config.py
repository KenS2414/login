import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
    WTF_CSRF_ENABLED = True
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{(BASE_DIR / 'app.db').as_posix()}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Secure cookie defaults (ajusta en prod)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "0") == "1"
    # Auth
    AUTH_REQUIRE_CONFIRMATION = True
    CONFIRM_TOKEN_MAX_AGE = int(os.getenv("CONFIRM_TOKEN_MAX_AGE", str(60 * 60 * 24)))
    RESET_TOKEN_MAX_AGE = int(os.getenv("RESET_TOKEN_MAX_AGE", str(60 * 60 * 2)))

class DevConfig(Config):
    DEBUG = True

class TestConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    AUTH_REQUIRE_CONFIRMATION = False
