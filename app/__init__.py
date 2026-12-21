import os

from flask import Flask

from . import db
from .config import Config
from .routes import register_blueprints


def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)
    app.teardown_appcontext(db.close_db)
    for folder in (app.config["UPLOAD_DIR"], app.config["BACKUP_DIR"]):
        os.makedirs(folder, exist_ok=True)
    with app.app_context():
        db.init_db()
    register_blueprints(app)
    return app
