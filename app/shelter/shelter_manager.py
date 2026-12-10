# Author: Elias & Carolyn
# Date: 11/11/2026
# File: shelter_manager.py
# Description: Manage shelter-related operations and interactions with the database

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from app.shelter.shelter_model import Shelter
from app.shelter.shelter_exceptions import ShelterError, ShelterDatabaseError


class ShelterManager:
    SORT_FIELDS = {
        "name": Shelter.name,
        "city": Shelter.city,
        "zip_code": Shelter.zip_code,
    }

    @staticmethod
    def get_filtered_shelters(city=None, sort_by="name", order="asc", limit=None):
        # Build a SQLAlchemy 2.0 select() statement with optional filtering, sorting, and limit
        try:
            stmt = select(Shelter)

            if city:
                stmt = stmt.where(Shelter.city.like(f"%{city}%"))

            sort_column = ShelterManager.SORT_FIELDS.get(sort_by, Shelter.name)
            if order == "desc":
                stmt = stmt.order_by(sort_column.desc())
            else:
                stmt = stmt.order_by(sort_column.asc())

            if limit is not None:
                stmt = stmt.limit(limit)

            return db.session.execute(stmt).scalars().all()
        except Exception as e:
            ShelterManager.handle_exceptions(
                e, "Failed to retrieve shelters from the database."
            )

    @staticmethod
    def get_shelter_by_id(shelter_id):
        # Retrieve a single shelter using select() and scalar_one_or_none()
        try:
            stmt = select(Shelter).where(Shelter.shelter_id == shelter_id)
            return db.session.execute(stmt).scalar_one_or_none()
        except Exception as e:
            ShelterManager.handle_exceptions(
                e, "Failed to retrieve shelter details from the database."
            )

    @staticmethod
    def create_shelter(name, street_address, city, state, zip_code, phone):
        # Insert a new Shelter record via db.session.add() and commit()
        try:
            new_shelter = Shelter(
                name=name,
                street_address=street_address,
                city=city,
                state=state,
                zip_code=zip_code,
                phone=phone,
            )
            db.session.add(new_shelter)
            db.session.commit()
            return new_shelter
        except Exception as e:
            ShelterManager.handle_exceptions(
                e, "Failed to create the new shelter record."
            )

    @staticmethod
    def update_shelter(shelter, name, street_address, city, state, zip_code, phone):
        # Update attributes on an existing Shelter ORM object and commit changes
        try:
            shelter.name = name
            shelter.street_address = street_address
            shelter.city = city
            shelter.state = state
            shelter.zip_code = zip_code
            shelter.phone = phone
            db.session.commit()
            return shelter
        except Exception as e:
            ShelterManager.handle_exceptions(
                e, "Failed to update the shelter record."
            )

    @staticmethod
    def delete_shelter(shelter):
        # Remove an existing Shelter ORM object from the session and commit
        try:
            db.session.delete(shelter)
            db.session.commit()
        except Exception as e:
            ShelterManager.handle_exceptions(
                e, "Failed to delete the shelter record."
            )

    # Handle errors from all Shelter manager operations.
    @staticmethod
    def handle_exceptions(e, message):
        db.session.rollback()

        if isinstance(e, SQLAlchemyError):
            raise ShelterDatabaseError(message) from e

        raise ShelterError(
            "An unexpected error occurred while processing shelter data."
        ) from e