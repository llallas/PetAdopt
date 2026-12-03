# Author: Elias Arriaga
# Date: 11/18/2026
# File: errors.py
# Centralized exception handling for domain errors, database errors, and HTTP errors.

from flask import render_template
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from extensions import db


class AppError(Exception):
    """Base application exception handled centrally by Flask."""
    status_code = 500

    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.message = message
        if status_code is not None:
            self.status_code = status_code


class ValidationError(AppError):
    """Raised when form input or query parameters fail validation."""
    status_code = 400


class NotFoundError(AppError):
    """Raised when a requested record does not exist in the database."""
    status_code = 404


class ConflictError(AppError):
    """Raised when deleting or updating a record conflicts with related records."""
    status_code = 409


class DatabaseError(AppError):
    """Raised when a database read or write operation fails."""
    status_code = 500


def register_error_handlers(app):
    @app.errorhandler(AppError)
    def handle_app_error(error):
        db.session.rollback()
        return render_template("error.html", message=error.message), error.status_code

    @app.errorhandler(IntegrityError)
    def handle_integrity_error(error):
        db.session.rollback()
        return render_template(
            "error.html",
            message="This action could not be completed because the record is linked to other data.",
        ), 409

    @app.errorhandler(SQLAlchemyError)
    def handle_sqlalchemy_error(error):
        db.session.rollback()
        return render_template(
            "error.html",
            message="A database error occurred while processing your request.",
        ), 500

    @app.errorhandler(404)
    def handle_not_found(error):
        return render_template(
            "error.html",
            message="The requested page could not be found.",
        ), 404

    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        return render_template(
            "error.html",
            message="That request method is not allowed for this page.",
        ), 405

    @app.errorhandler(500)
    def handle_internal_server_error(error):
        db.session.rollback()
        return render_template(
            "error.html",
            message="An unexpected server error occurred.",
        ), 500