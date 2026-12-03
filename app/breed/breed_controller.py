# Author: Elias Arriaga
# Date: 11/18/2026
# File: breed_controller.py
# Description: Controller handling application logic between breed routes and the breed manager.

from app.breed.breed_manager import BreedManager
from app.breed.breed_exceptions import (
    BreedError,
    BreedValidationError,
    BreedNotFoundError,
    BreedConflictError,
)


class BreedController:
    @staticmethod
    def _validate_breed_form(form_data):
        # Validate breed name and species fields from form submission
        breed_name = form_data.get("breed_name", "").strip()
        species = form_data.get("species", "").strip()

        if not breed_name or not species:
            raise BreedValidationError("Both Breed Name and Species are required.")

        return {
            "breed_name": breed_name,
            "species": species,
        }

    @staticmethod
    def fetch_breeds(search_query="", match_mode="all"):
        # Parse keywords and execute multi-term search
        try:
            if match_mode not in ("all", "any"):
                raise BreedValidationError("Search match mode must be 'all' or 'any'.")

            terms = [word.strip() for word in search_query.split() if word.strip()]
            return BreedManager.search_breeds(terms=terms, match_mode=match_mode)
        except BreedError:
            raise
        except Exception as e:
            raise BreedError("An unexpected error occurred while searching breeds.") from e

    @staticmethod
    def fetch_breed_details(breed_id):
        # Retrieve a breed by ID and load related pets
        try:
            breed = BreedManager.get_breed_by_id(breed_id)
            if breed is None:
                raise BreedNotFoundError(f"Breed with ID {breed_id} was not found.")

            _ = breed.pets
            return breed
        except BreedError:
            raise
        except Exception as e:
            raise BreedError("An error occurred while loading breed details.") from e

    @staticmethod
    def create_breed(form_data):
        # Validate input and insert a new breed record
        try:
            cleaned = BreedController._validate_breed_form(form_data)
            return BreedManager.create_breed(**cleaned)
        except BreedError:
            raise
        except Exception as e:
            raise BreedError("An unexpected error occurred while creating the breed.") from e

    @staticmethod
    def update_breed(breed_id, form_data):
        # Verify breed exists, validate input, and update the record
        try:
            breed = BreedManager.get_breed_by_id(breed_id)
            if breed is None:
                raise BreedNotFoundError(f"Breed with ID {breed_id} was not found.")

            cleaned = BreedController._validate_breed_form(form_data)
            return BreedManager.update_breed(breed, **cleaned)
        except BreedError:
            raise
        except Exception as e:
            raise BreedError("An unexpected error occurred while updating the breed.") from e

    @staticmethod
    def delete_breed(breed_id):
        # Verify breed exists and has no associated pets before deleting
        try:
            breed = BreedManager.get_breed_by_id(breed_id)
            if breed is None:
                raise BreedNotFoundError(f"Breed with ID {breed_id} was not found.")

            if breed.pets:
                raise BreedConflictError(
                    f"Cannot delete '{breed.breed_name}' because {len(breed.pets)} pet(s) use this breed."
                )

            BreedManager.delete_breed(breed)
            return breed.breed_name
        except BreedError:
            raise
        except Exception as e:
            raise BreedError("An unexpected error occurred while deleting the breed.") from e