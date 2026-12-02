from app.db import query


def latest(limit=3):
    return query("SELECT id, title, content, created_at FROM announcements "
                 "ORDER BY created_at DESC, id DESC LIMIT %s", (limit,), fetch=True)


def all_announcements():
    return query("SELECT id, title, content, created_at FROM announcements "
                 "ORDER BY created_at DESC, id DESC", fetch=True)


def create(title, content):
    query("INSERT INTO announcements (title, content) VALUES (%s, %s)", (title, content))


def update(ann_id, title, content):
    query("UPDATE announcements SET title=%s, content=%s WHERE id=%s", (title, content, ann_id))


def delete(ann_id):
    query("DELETE FROM announcements WHERE id=%s", (ann_id,))
