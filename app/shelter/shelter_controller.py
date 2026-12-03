# Author: Elias Arriaga
# Date: 11/18/2026
# File: shelter_controller.py
# Description: Controller handling application logic between shelter routes and the shelter manager.

from app.shelter.shelter_manager import ShelterManager
from app.shelter.shelter_exceptions import (
    ShelterError,
    ShelterValidationError,
    ShelterNotFoundError,
    ShelterConflictError,
)


class ShelterController:
    @staticmethod
    def _validate_shelter_form(form_data):
        # Extract and validate required form inputs for creating or updating a shelter
        name = form_data.get("name", "").strip()
        street_address = form_data.get("street_address", "").strip()
        city = form_data.get("city", "").strip()
        state = form_data.get("state", "").strip().upper()
        zip_code = form_data.get("zip_code", "").strip()
        phone = form_data.get("phone", "").strip()

        if not all([name, street_address, city, state, zip_code, phone]):
            raise ShelterValidationError("All shelter fields are required.")

        if len(state) != 2 or not state.isalpha():
            raise ShelterValidationError("State must be a 2-letter abbreviation (e.g., IN).")

        if not zip_code.isdigit() or len(zip_code) != 5:
            raise ShelterValidationError("Zip code must be a 5-digit number.")

        return {
            "name": name,
            "street_address": street_address,
            "city": city,
            "state": state,
            "zip_code": zip_code,
            "phone": phone,
        }

    @staticmethod
    def fetch_shelters(city="", sort_by="name", order="asc", limit_raw=""):
        # Validate filter, sort, and limit query parameters
        try:
            if sort_by not in ShelterManager.SORT_FIELDS:
                raise ShelterValidationError(f"Invalid sort field: '{sort_by}'.")

            if order not in ("asc", "desc"):
                raise ShelterValidationError("Sort order must be 'asc' or 'desc'.")

            limit = None
            if limit_raw:
                try:
                    limit = int(limit_raw)
                except ValueError as e:
                    raise ShelterValidationError("Limit must be a positive whole number.") from e
                if limit <= 0:
                    raise ShelterValidationError("Limit must be greater than 0.")

            return ShelterManager.get_filtered_shelters(
                city=city.strip() or None,
                sort_by=sort_by,
                order=order,
                limit=limit,
            )
        except ShelterError:
            raise
        except Exception as e:
            raise ShelterError("An unexpected error occurred while retrieving shelters.") from e

    @staticmethod
    def fetch_shelter_details(shelter_id):
        # Retrieve a shelter by ID and load its related pets
        try:
            shelter = ShelterManager.get_shelter_by_id(shelter_id)
            if shelter is None:
                raise ShelterNotFoundError(f"Shelter with ID {shelter_id} was not found.")

            _ = shelter.pets
            return shelter
        except ShelterError:
            raise
        except Exception as e:
            raise ShelterError("An error occurred while loading shelter details.") from e

    @staticmethod
    def create_shelter(form_data):
        # Validate form submission and create a new shelter
        try:
            cleaned = ShelterController._validate_shelter_form(form_data)
            return ShelterManager.create_shelter(**cleaned)
        except ShelterError:
            raise
        except Exception as e:
            raise ShelterError("An unexpected error occurred while creating the shelter.") from e

    @staticmethod
    def update_shelter(shelter_id, form_data):
        # Verify shelter exists, validate form input, and save updates
        try:
            shelter = ShelterManager.get_shelter_by_id(shelter_id)
            if shelter is None:
                raise ShelterNotFoundError(f"Shelter with ID {shelter_id} was not found.")

            cleaned = ShelterController._validate_shelter_form(form_data)
            return ShelterManager.update_shelter(shelter, **cleaned)
        except ShelterError:
            raise
        except Exception as e:
            raise ShelterError("An unexpected error occurred while updating the shelter.") from e

    @staticmethod
    def delete_shelter(shelter_id):
        # Verify shelter exists and has no dependent pets before deleting
        try:
            shelter = ShelterManager.get_shelter_by_id(shelter_id)
            if shelter is None:
                raise ShelterNotFoundError(f"Shelter with ID {shelter_id} was not found.")

            if shelter.pets:
                raise ShelterConflictError(
                    f"Cannot delete '{shelter.name}' because {len(shelter.pets)} pet(s) are currently assigned to it."
                )

            ShelterManager.delete_shelter(shelter)
            return shelter.name
        except ShelterError:
            raise
        except Exception as e:
            raise ShelterError("An unexpected error occurred while deleting the shelter.") from e