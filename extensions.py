# Author: Elias & Carolyn
# Date: 11/11/2026
# File: extensions.py
# Description: Initialize the SQLAlchemy extension

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# Create the shared database object
db = SQLAlchemy()

# Manage authenticated user sessions
login_manager = LoginManager()

# Hash and verify passwords
bcrypt = Bcrypt()