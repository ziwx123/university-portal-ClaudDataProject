from flask import Flask
from app.config import Config
from app.db import init_db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    @app.context_processor
    def inject_site():
        return {"site_name": app.config["SITE_NAME"],
                "site_short": app.config["SITE_SHORT"]}

    from app.routes import public, auth, admin
    app.register_blueprint(public.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(admin.bp)

    with app.app_context():
        init_db()

    return app
