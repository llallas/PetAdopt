# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: auth_exceptions.py
# Description: Define authentication related exceptions

from app.errors import AppError


class AuthError(AppError):
    # Base exception for authentication errors
    pass


class UserAlreadyExistsException(AuthError):
    # Raised when a username or email is already registered
    status_code = 409


class InvalidCredentialsException(AuthError):
    # Raised when login credentials are incorrect
    status_code = 401


class AuthDatabaseError(AuthError):
    # Raised when an authentication database operation fails
    status_code = 500