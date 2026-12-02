from flask import Blueprint, render_template, jsonify
from app.repositories import announcements, departments
from app.db import query

bp = Blueprint("public", __name__)


@bp.route("/")
def home():
    return render_template("public/home.html", news=announcements.latest(3))


@bp.route("/departments")
def departments_page():
    return render_template("public/departments.html", deps=departments.all_departments())


@bp.route("/news")
def news():
    return render_template("public/news.html", news=announcements.all_announcements())


@bp.route("/health")
def health():
    try:
        query("SELECT 1", fetch=True)
        return jsonify(status="ok", database="up"), 200
    except Exception:
        return jsonify(status="error", database="down"), 503
