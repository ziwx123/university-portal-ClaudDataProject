from functools import wraps
from flask import Blueprint, render_template, request, redirect, session, flash, current_app
from werkzeug.security import generate_password_hash, check_password_hash

bp = Blueprint("auth", __name__)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin"):
            flash("Veuillez vous connecter.", "warning")
            return redirect("/login")
        return view(*args, **kwargs)
    return wrapped


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("u", "")
        pwd = request.form.get("p", "")
        expected_hash = generate_password_hash(current_app.config["ADMIN_PASS"])
        if user == current_app.config["ADMIN_USER"] and check_password_hash(expected_hash, pwd):
            session.clear()
            session["admin"] = True
            flash("Connexion réussie.", "success")
            return redirect("/admin/")
        flash("Identifiants incorrects.", "danger")
    return render_template("auth/login.html")


@bp.route("/logout")
def logout():
    session.clear()
    flash("Vous êtes déconnecté.", "info")
    return redirect("/")
