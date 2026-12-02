import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me")
    DATABASE_URL = os.environ["DATABASE_URL"]
    ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
    ADMIN_PASS = os.environ.get("ADMIN_PASS", "admin123")

    SITE_NAME = "Université de Boumerdès"
    SITE_SHORT = "UMBB"
