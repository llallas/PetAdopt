# Author: Elias & Carolyn
# Date: 11/11/2026
# File: database.py
# Description: Initialize the database connection and configuration
import os
from sqlalchemy import event
from sqlalchemy.engine import Engine
from extensions import db


@event.listens_for(Engine, "connect")
def enable_sqlite_foreign_keys(dbapi_connection, connection_record):
    # Ensure SQLite enforces foreign key constraints on every connection
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def init_db(app):
    # Resolve the path to pet_adoption.sqlite in the project root
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(base_dir, "pet_adoption.sqlite")

    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Bind SQLAlchemy to the Flask application
    db.init_app(app)