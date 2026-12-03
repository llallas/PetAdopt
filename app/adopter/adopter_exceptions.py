# Author: Elias & Carolyn
# Date: 11/11/2026
# File: adopter_exceptions.py
# Description: Define custom exceptions for adopter-related errors

from app.errors import (
    AppError,
    ValidationError,
    NotFoundError,
    ConflictError,
    DatabaseError,
)


class AdopterError(AppError):
    """Base exception for adopter-related errors."""
    pass


class AdopterValidationError(AdopterError, ValidationError):
    """Raised when adopter form inputs or query parameters are invalid."""
    pass


class AdopterNotFoundError(AdopterError, NotFoundError):
    """Raised when a requested adopter ID does not exist."""
    pass


class AdopterConflictError(AdopterError, ConflictError):
    """Raised when deleting an adopter who has submitted adoption applications."""
    pass


class AdopterDatabaseError(AdopterError, DatabaseError):
    """Raised when a database operation fails for adopters."""
    pass