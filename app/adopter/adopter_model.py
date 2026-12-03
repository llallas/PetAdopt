# Author: Elias & Carolyn
# Date: 11/11/2026
# File: adopter_model.py
# Description: Define the Adopter model for the database

from typing import List
from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from extensions import db


class Adopter(db.Model):
    __tablename__ = "adopter"

    adopter_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(Text, nullable=False)
    last_name: Mapped[str] = mapped_column(Text, nullable=False)
    email: Mapped[str] = mapped_column(Text, nullable=False)
    phone: Mapped[str] = mapped_column(Text, nullable=False)

    # One-to-many ORM relationship: one adopter submits many applications
    applications: Mapped[List["Application"]] = relationship("Application", back_populates="adopter")