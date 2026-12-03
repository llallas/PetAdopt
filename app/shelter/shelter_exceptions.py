# Author: Elias & Carolyn
# Date: 11/11/2026
# File: shelter_exceptions.py
# Description: Define custom exceptions for shelter-related errors

from app.errors import (
    AppError,
    ValidationError,
    NotFoundError,
    ConflictError,
    DatabaseError,
)


class ShelterError(AppError):
    """Base exception for shelter-related errors."""
    pass


class ShelterValidationError(ShelterError, ValidationError):
    """Raised when shelter form fields or query parameters are invalid."""
    pass


class ShelterNotFoundError(ShelterError, NotFoundError):
    """Raised when a requested shelter ID does not exist."""
    pass


class ShelterConflictError(ShelterError, ConflictError):
    """Raised when deleting a shelter that still has pets assigned to it."""
    pass


class ShelterDatabaseError(ShelterError, DatabaseError):
    """Raised when a database operation fails for shelters."""
    pass