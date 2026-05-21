import os

from flask import Flask

from .extensions import db
from .logging_setup import configure_logging
from .routes import api_bp


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=os.getenv(
            "DATABASE_URL", "sqlite:///task_api.db"
        ),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        LOG_LEVEL=os.getenv("LOG_LEVEL", "INFO"),
        LOG_TO_FILE=os.getenv("LOG_TO_FILE", "true").lower() == "true",
        APP_LOG_FILE=os.getenv("APP_LOG_FILE", "logs/app.log"),
    )

    if test_config:
        app.config.update(test_config)

    configure_logging(app)
    db.init_app(app)
    app.register_blueprint(api_bp)

    with app.app_context():
        db.create_all()

    return app
