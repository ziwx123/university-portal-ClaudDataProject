from flask import Blueprint, render_template, request, redirect, flash
from app.routes.auth import login_required
from app.repositories import announcements

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/")
@login_required
def dashboard():
    return render_template("admin/dashboard.html", news=announcements.all_announcements())


@bp.route("/add", methods=["POST"])
@login_required
def add():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    if not title:
        flash("Le titre est obligatoire.", "danger")
    else:
        announcements.create(title, content)
        flash("Annonce ajoutée.", "success")
    return redirect("/admin/")


@bp.route("/edit/<int:ann_id>", methods=["POST"])
@login_required
def edit(ann_id):
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    if not title:
        flash("Le titre est obligatoire.", "danger")
    else:
        announcements.update(ann_id, title, content)
        flash("Annonce modifiée.", "success")
    return redirect("/admin/")


@bp.route("/delete/<int:ann_id>", methods=["POST"])
@login_required
def delete(ann_id):
    announcements.delete(ann_id)
    flash("Annonce supprimée.", "success")
    return redirect("/admin/")
