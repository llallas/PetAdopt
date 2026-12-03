# Author: Elias & Carolyn
# Date: 11/11/26
# File: pet_model.py
# Description: Define the Pet model for the database

from typing import List, Optional
from sqlalchemy import Integer, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from extensions import db


class Pet(db.Model):
    __tablename__ = "pet"

    pet_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    shelter_id: Mapped[int] = mapped_column(Integer, ForeignKey("shelter.shelter_id"), nullable=False)
    breed_id: Mapped[int] = mapped_column(Integer, ForeignKey("breed.breed_id"), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    birth_date: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    color: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    sex: Mapped[str] = mapped_column(Text, nullable=False)
    spay_neuter_status: Mapped[str] = mapped_column(Text, nullable=False)
    intake_date: Mapped[str] = mapped_column(Text, nullable=False)
    adoption_status: Mapped[str] = mapped_column(Text, nullable=False)

    # ORM relationships connecting Pet to Shelter, Breed, Vaccination, and Application
    shelter: Mapped["Shelter"] = relationship("Shelter", back_populates="pets")
    breed: Mapped["Breed"] = relationship("Breed", back_populates="pets")
    vaccinations: Mapped[List["Vaccination"]] = relationship("Vaccination", back_populates="pet")
    applications: Mapped[List["Application"]] = relationship("Application", back_populates="pet")


class Vaccination(db.Model):
    __tablename__ = "vaccination"

    vaccination_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey("pet.pet_id"), nullable=False)
    vaccine_name: Mapped[str] = mapped_column(Text, nullable=False)
    vaccination_date: Mapped[str] = mapped_column(Text, nullable=False)
    expiration_date: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Relationship back to the vaccinated pet
    pet: Mapped["Pet"] = relationship("Pet", back_populates="vaccinations")


class Application(db.Model):
    __tablename__ = "application"

    application_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    adopter_id: Mapped[int] = mapped_column(Integer, ForeignKey("adopter.adopter_id"), nullable=False)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey("pet.pet_id"), nullable=False)
    application_date: Mapped[str] = mapped_column(Text, nullable=False)
    application_status: Mapped[str] = mapped_column(Text, nullable=False)
    decision_date: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Relationships connecting each application to its adopter and pet
    adopter: Mapped["Adopter"] = relationship("Adopter", back_populates="applications")
    pet: Mapped["Pet"] = relationship("Pet", back_populates="applications")