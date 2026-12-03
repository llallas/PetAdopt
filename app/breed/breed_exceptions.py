# Author: Elias & Carolyn
# Date: 11/11/2026
# File: breed_exceptions.py
# Description: Define custom exceptions for breed-related errors

from app.errors import (
    AppError,
    ValidationError,
    NotFoundError,
    ConflictError,
    DatabaseError,
)


class BreedError(AppError):
    """Base exception for breed-related errors."""
    pass


class BreedValidationError(BreedError, ValidationError):
    """Raised when breed form input or search parameters are invalid."""
    pass


class BreedNotFoundError(BreedError, NotFoundError):
    """Raised when a requested breed ID does not exist."""
    pass


class BreedConflictError(BreedError, ConflictError):
    """Raised when deleting a breed that still has pets assigned to it."""
    pass


class BreedDatabaseError(BreedError, DatabaseError):
    """Raised when a database operation fails for breeds."""
    pass