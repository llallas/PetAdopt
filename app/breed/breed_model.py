# Author: Elias & Carolyn
# Date: 11/11/2026
# File: breed_model.py
# Description: Define the Breed model for the database

from typing import List
from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from extensions import db


class Breed(db.Model):
    __tablename__ = "breed"

    breed_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    breed_name: Mapped[str] = mapped_column(Text, nullable=False)
    species: Mapped[str] = mapped_column(Text, nullable=False)

    # One-to-many ORM relationship: one breed has many pets
    pets: Mapped[List["Pet"]] = relationship("Pet", back_populates="breed")