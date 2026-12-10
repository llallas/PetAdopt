# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: auth_tools.py
# Description: Load logged in users and check access permissions

from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user
from sqlalchemy import select
from extensions import db, login_manager
from app.user.user_model import User


# Load the user associated with the session
@login_manager.user_loader
def load_user(user_id):
    return db.session.scalar(
        select(User).filter_by(user_id=user_id)
    )


# Redirect visitors who need to log in
@login_manager.unauthorized_handler
def unauthorized_callback():
    flash("You must log in to view this page.", "warning")
    return redirect(url_for("auth.login"))


# Restrict access to the specified roles
def role_required(*roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if (
                not current_user.is_authenticated
                or current_user.role.lower()
                not in [role.lower() for role in roles]
            ):
                flash(
                    "You don't have permission to access this page.",
                    "danger"
                )
                return redirect(url_for("auth.login"))

            return func(*args, **kwargs)

        return wrapper

    return decorator