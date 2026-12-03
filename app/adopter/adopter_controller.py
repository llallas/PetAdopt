# Author: Elias Arriaga
# Date: 11/18/2026
# File: adopter_controller.py
# Description: Controller handling application logic between adopter routes and the adopter manager.

from app.adopter.adopter_manager import AdopterManager
from app.adopter.adopter_exceptions import (
    AdopterError,
    AdopterValidationError,
    AdopterNotFoundError,
    AdopterConflictError,
)


class AdopterController:
    @staticmethod
    def _validate_adopter_form(form_data):
        # Validate required adopter fields and basic email formatting
        first_name = form_data.get("first_name", "").strip()
        last_name = form_data.get("last_name", "").strip()
        email = form_data.get("email", "").strip()
        phone = form_data.get("phone", "").strip()

        if not all([first_name, last_name, email, phone]):
            raise AdopterValidationError("All adopter fields are required.")

        if "@" not in email or "." not in email.split("@")[-1]:
            raise AdopterValidationError("Please enter a valid email address.")

        return {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone": phone,
        }

    @staticmethod
    def fetch_adopters(search_query="", match_mode="all", sort_by="last_name", order="asc"):
        # Validate sort/search parameters and retrieve matching adopters
        try:
            if sort_by not in AdopterManager.SORT_FIELDS:
                raise AdopterValidationError(
                    f"Invalid sort field '{sort_by}'. Use 'first_name' or 'last_name'."
                )

            if order not in ("asc", "desc"):
                raise AdopterValidationError("Sort order must be 'asc' or 'desc'.")

            if match_mode not in ("all", "any"):
                raise AdopterValidationError("Search match mode must be 'all' or 'any'.")

            terms = [word.strip() for word in search_query.split() if word.strip()]
            return AdopterManager.get_adopters(
                terms=terms,
                match_mode=match_mode,
                sort_by=sort_by,
                order=order,
            )
        except AdopterError:
            raise
        except Exception as e:
            raise AdopterError("An unexpected error occurred while retrieving adopters.") from e

    @staticmethod
    def fetch_adopter_details(adopter_id):
        # Retrieve an adopter by ID and pre-load related applications and pets
        try:
            adopter = AdopterManager.get_adopter_by_id(adopter_id)
            if adopter is None:
                raise AdopterNotFoundError(f"Adopter with ID {adopter_id} was not found.")

            for application in adopter.applications:
                _ = application.pet

            return adopter
        except AdopterError:
            raise
        except Exception as e:
            raise AdopterError("An error occurred while loading adopter details.") from e

    @staticmethod
    def create_adopter(form_data):
        # Validate form input and create a new adopter record
        try:
            cleaned = AdopterController._validate_adopter_form(form_data)
            return AdopterManager.create_adopter(**cleaned)
        except AdopterError:
            raise
        except Exception as e:
            raise AdopterError("An unexpected error occurred while creating the adopter.") from e

    @staticmethod
    def update_adopter(adopter_id, form_data):
        # Verify adopter exists, validate input, and save changes
        try:
            adopter = AdopterManager.get_adopter_by_id(adopter_id)
            if adopter is None:
                raise AdopterNotFoundError(f"Adopter with ID {adopter_id} was not found.")

            cleaned = AdopterController._validate_adopter_form(form_data)
            return AdopterManager.update_adopter(adopter, **cleaned)
        except AdopterError:
            raise
        except Exception as e:
            raise AdopterError("An unexpected error occurred while updating the adopter.") from e

    @staticmethod
    def delete_adopter(adopter_id):
        # Verify adopter exists and has no submitted applications before deleting
        try:
            adopter = AdopterManager.get_adopter_by_id(adopter_id)
            if adopter is None:
                raise AdopterNotFoundError(f"Adopter with ID {adopter_id} was not found.")

            full_name = f"{adopter.first_name} {adopter.last_name}"
            if adopter.applications:
                raise AdopterConflictError(
                    f"Cannot delete '{full_name}' because they have {len(adopter.applications)} application(s) on file."
                )

            AdopterManager.delete_adopter(adopter)
            return full_name
        except AdopterError:
            raise
        except Exception as e:
            raise AdopterError("An unexpected error occurred while deleting the adopter.") from e