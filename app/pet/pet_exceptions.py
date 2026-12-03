# Author: Elias Arriaga
# Date: 11/18/2026
# File: pet_exceptions.py
# Description: This module defines custom exceptions for handling errors related to pet operations in the application.

from app.errors import AppError, ValidationError, NotFoundError, DatabaseError


class PetError(AppError):
    """Base exception for pet-related errors."""
    pass


class PetValidationError(PetError, ValidationError):
    """Raised when pet filter, sort, or limit parameters are invalid."""
    pass


class PetNotFoundError(PetError, NotFoundError):
    """Raised when a requested pet ID does not exist."""
    pass


class PetDatabaseError(PetError, DatabaseError):
    """Raised when a database query fails for pets."""
    pass