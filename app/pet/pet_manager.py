# Author: Elias Arriaga
# Date: 11/18/2026
# File: pet_manager.py
# Description:Data access layer for querying and filtering pet records from the database.

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from app.pet.pet_model import Pet
from app.pet.pet_exceptions import PetDatabaseError


class PetManager:
    SORT_FIELDS = {
        "name": Pet.name,
        "intake_date": Pet.intake_date,
        "birth_date": Pet.birth_date,
    }

    @staticmethod
    def get_filtered_pets(
        breed_id=None,
        sex=None,
        spay_neuter=None,
        sort_by="name",
        order="asc",
        limit=None,
    ):
        # Build a SQLAlchemy 2.0 select() statement with filters, sorting, and limit
        try:
            stmt = select(Pet)

            if breed_id is not None:
                stmt = stmt.where(Pet.breed_id == breed_id)
            if sex:
                stmt = stmt.where(Pet.sex == sex)
            if spay_neuter:
                stmt = stmt.where(Pet.spay_neuter_status == spay_neuter)

            sort_column = PetManager.SORT_FIELDS.get(sort_by, Pet.name)
            if order == "desc":
                stmt = stmt.order_by(sort_column.desc())
            else:
                stmt = stmt.order_by(sort_column.asc())

            if limit is not None:
                stmt = stmt.limit(limit)

            return db.session.execute(stmt).scalars().all()
        except SQLAlchemyError as e:
            raise PetDatabaseError("Failed to retrieve pets from the database.") from e

    @staticmethod
    def get_pet_by_id(pet_id):
        # Retrieve a single pet using select() and scalar_one_or_none()
        try:
            stmt = select(Pet).where(Pet.pet_id == pet_id)
            return db.session.execute(stmt).scalar_one_or_none()
        except SQLAlchemyError as e:
            raise PetDatabaseError("Failed to retrieve pet details from the database.") from e