# Author: Elias & Carolyn
# Date: 11/11/2026
# File: adopter_manager.py
# Description: Manage adopter-related operations and interactions with the database

from sqlalchemy import and_, or_, select
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from app.adopter.adopter_model import Adopter
from app.adopter.adopter_exceptions import AdopterDatabaseError


class AdopterManager:
    SORT_FIELDS = {
        "last_name": Adopter.last_name,
        "first_name": Adopter.first_name,
    }

    @staticmethod
    def get_adopters(terms=None, match_mode="all", sort_by="last_name", order="asc"):
        # Build a SQLAlchemy 2.0 select() query with optional keyword search and name sorting
        try:
            stmt = select(Adopter)

            if terms:
                term_conditions = []
                for term in terms:
                    pattern = f"%{term}%"
                    term_conditions.append(
                        or_(
                            Adopter.first_name.like(pattern),
                            Adopter.last_name.like(pattern),
                            Adopter.email.like(pattern),
                        )
                    )

                if match_mode == "any":
                    stmt = stmt.where(or_(*term_conditions))
                else:
                    stmt = stmt.where(and_(*term_conditions))

            sort_column = AdopterManager.SORT_FIELDS.get(sort_by, Adopter.last_name)
            if order == "desc":
                stmt = stmt.order_by(sort_column.desc())
            else:
                stmt = stmt.order_by(sort_column.asc())

            return db.session.execute(stmt).scalars().all()
        except SQLAlchemyError as e:
            raise AdopterDatabaseError("Failed to retrieve adopters from the database.") from e

    @staticmethod
    def get_adopter_by_id(adopter_id):
        # Retrieve a single adopter using select() and scalar_one_or_none()
        try:
            stmt = select(Adopter).where(Adopter.adopter_id == adopter_id)
            return db.session.execute(stmt).scalar_one_or_none()
        except SQLAlchemyError as e:
            raise AdopterDatabaseError("Failed to retrieve adopter details from the database.") from e

    @staticmethod
    def create_adopter(first_name, last_name, email, phone):
        # Insert a new Adopter record via db.session.add() and commit()
        try:
            new_adopter = Adopter(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
            )
            db.session.add(new_adopter)
            db.session.commit()
            return new_adopter
        except SQLAlchemyError as e:
            db.session.rollback()
            raise AdopterDatabaseError("Failed to create the new adopter record.") from e

    @staticmethod
    def update_adopter(adopter, first_name, last_name, email, phone):
        # Update attributes on an existing Adopter ORM object and commit
        try:
            adopter.first_name = first_name
            adopter.last_name = last_name
            adopter.email = email
            adopter.phone = phone
            db.session.commit()
            return adopter
        except SQLAlchemyError as e:
            db.session.rollback()
            raise AdopterDatabaseError("Failed to update the adopter record.") from e

    @staticmethod
    def delete_adopter(adopter):
        # Remove an existing Adopter ORM object and commit
        try:
            db.session.delete(adopter)
            db.session.commit()
        except SQLAlchemyError as e:
            db.session.rollback()
            raise AdopterDatabaseError("Failed to delete the adopter record.") from e