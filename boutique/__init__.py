from flask import Flask
from .extensions import db, migrate, login_manager

def create_app(config_object="config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from . import models  # registra los modelos

    @login_manager.user_loader
    def load_user(user_id):
        from .models import User
        return User.query.get(int(user_id))

    # Blueprint de auth
    from .auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    @app.get("/ping")
    def ping():
        return "pong"

    return app
