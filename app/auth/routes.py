# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: routes.py
# Description: Define authentication routes

from flask_login import login_required
from . import bp
from .auth_controller import AuthController


# User registration
@bp.route("/register", methods=["GET", "POST"])
def register():
    return AuthController.register()


# User login
@bp.route("/login", methods=["GET", "POST"])
def login():
    return AuthController.login()


# User logout
@bp.route("/logout", methods=["GET", "POST"])
@login_required
def logout():
    return AuthController.logout()