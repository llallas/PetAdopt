# Author: Elias & Carolyn
# Date: 11/11/2026
# File: shelter_model.py
# Description: Define the Shelter model for the pet adoption application

from typing import List
from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from extensions import db


class Shelter(db.Model):
    __tablename__ = "shelter"

    shelter_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    street_address: Mapped[str] = mapped_column(Text, nullable=False)
    city: Mapped[str] = mapped_column(Text, nullable=False)
    state: Mapped[str] = mapped_column(Text, nullable=False)
    zip_code: Mapped[str] = mapped_column(Text, nullable=False)
    phone: Mapped[str] = mapped_column(Text, nullable=False)

    # One-to-many ORM relationship: one shelter houses many pets
    pets: Mapped[List["Pet"]] = relationship("Pet", back_populates="shelter")