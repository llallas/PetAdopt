# Author: Elias & Carolyn
# Date: 11/11/2026
# File: breed_manager.py
# Description: Manage breed-related operations and interactions with the database

from sqlalchemy import and_, or_, select
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from app.breed.breed_model import Breed
from app.breed.breed_exceptions import BreedError, BreedDatabaseError


class BreedManager:
    @staticmethod
    def search_breeds(terms=None, match_mode="all"):
        # Build a SQLAlchemy 2.0 select() query with multi-term LIKE pattern matching
        try:
            stmt = select(Breed)

            if terms:
                term_conditions = []
                for term in terms:
                    pattern = f"%{term}%"
                    term_conditions.append(
                        or_(
                            Breed.breed_name.like(pattern),
                            Breed.species.like(pattern),
                        )
                    )

                if match_mode == "any":
                    stmt = stmt.where(or_(*term_conditions))
                else:
                    stmt = stmt.where(and_(*term_conditions))

            stmt = stmt.order_by(Breed.breed_name.asc())
            return db.session.execute(stmt).scalars().all()
        except Exception as e:
            BreedManager.handle_exceptions(
                e, "Failed to retrieve breeds from the database."
            )

    @staticmethod
    def get_breed_by_id(breed_id):
        # Retrieve a single breed using select() and scalar_one_or_none()
        try:
            stmt = select(Breed).where(Breed.breed_id == breed_id)
            return db.session.execute(stmt).scalar_one_or_none()
        except Exception as e:
            BreedManager.handle_exceptions(
                e, "Failed to retrieve breed details from the database."
            )

    @staticmethod
    def create_breed(breed_name, species):
        # Add a new Breed record to db.session and commit
        try:
            new_breed = Breed(breed_name=breed_name, species=species)
            db.session.add(new_breed)
            db.session.commit()
            return new_breed
        except Exception as e:
            BreedManager.handle_exceptions(
                e, "Failed to create the new breed record."
            )

    @staticmethod
    def update_breed(breed, breed_name, species):
        # Update an existing Breed ORM object and commit changes
        try:
            breed.breed_name = breed_name
            breed.species = species
            db.session.commit()
            return breed
        except Exception as e:
            BreedManager.handle_exceptions(
                e, "Failed to update the breed record."
            )

    @staticmethod
    def delete_breed(breed):
        # Delete an existing Breed ORM object and commit
        try:
            db.session.delete(breed)
            db.session.commit()
        except Exception as e:
            BreedManager.handle_exceptions(
                e, "Failed to delete the breed record."
            )

    # Handle errors from all Breed manager operations.
    @staticmethod
    def handle_exceptions(e, message):
        db.session.rollback()

        if isinstance(e, SQLAlchemyError):
            raise BreedDatabaseError(message) from e

        raise BreedError(
            "An unexpected error occurred while processing breed data."
        ) from e