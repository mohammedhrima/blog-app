"""JSON API endpoints (documented in Swagger UI at /api-docs)."""

from flask import Blueprint, jsonify

from ..data import news_articles
from ..db import get_db
from ..openapi import spec

bp = Blueprint("api", __name__)


@bp.route("/apispec.json", methods=["GET"])
def apispec():
    """Serve the OpenAPI spec consumed by Swagger UI."""
    return jsonify(spec)


@bp.route("/users", methods=["GET"])
def get_all_users():
    db = get_db()
    rows = db.execute("SELECT id, username, email FROM users").fetchall()
    return jsonify([dict(row) for row in rows])


@bp.route("/news", methods=["GET"])
def get_news():
    return jsonify(news_articles)
