import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import current_app

DB_DIR = os.path.join(os.path.dirname(__file__), "..", "db")


def query(sql, args=(), fetch=False):
    """Exécute une requête. Retourne une liste de dicts si fetch=True."""
    with psycopg2.connect(current_app.config["DATABASE_URL"]) as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, args)
            if fetch:
                return cur.fetchall()


def _read(name):
    with open(os.path.join(DB_DIR, name), encoding="utf-8") as f:
        return f.read()


def init_db(retries=10, delay=2):
    """Crée les tables (idempotent) et insère les données fictives si la base est vide."""
    for _ in range(retries):
        try:
            query(_read("schema.sql"))
            n = query("SELECT COUNT(*) AS n FROM departments", fetch=True)[0]["n"]
            if n == 0:
                query(_read("seed.sql"))
            return
        except psycopg2.OperationalError:
            time.sleep(delay)
    raise RuntimeError("Impossible de se connecter à la base de données")
