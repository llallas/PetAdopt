# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: __init__.py
# Description: Define the Auth Blueprint, load callbacks and routes

from flask import Blueprint

bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
    template_folder="templates",
)

from . import auth_tools
from . import routes