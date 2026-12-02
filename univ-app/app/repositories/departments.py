from app.db import query


def all_departments():
    return query("SELECT id, name, description, icon FROM departments ORDER BY id", fetch=True)
