from flask import Flask
from flask_swagger_ui import get_swaggerui_blueprint

from . import db
from .config import Config
from .routes import api, pages

SWAGGER_URL = "/api-docs"
API_URL = "/apispec.json"


def create_app(config_class=Config):
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    app.register_blueprint(pages.bp)
    app.register_blueprint(api.bp)
    app.register_blueprint(
        get_swaggerui_blueprint(
            SWAGGER_URL, API_URL, config={"app_name": "Blog App API"}
        )
    )

    return app
