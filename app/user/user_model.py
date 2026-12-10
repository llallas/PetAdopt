# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: user_model.py
# Description: Define user accounts for authentication and authorization.

from datetime import datetime
from flask_login import UserMixin
from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from extensions import db


class User(db.Model, UserMixin):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    fullname: Mapped[str] = mapped_column(String(100), nullable=False)
    username: Mapped[str] = mapped_column(
        String(25), nullable=False, unique=True
    )
    email: Mapped[str] = mapped_column(
        String(254), nullable=False, unique=True
    )
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(
        String(20), nullable=False, default="User"
    )
    date_created: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now
    )

    # Return the account ID used by Flask-Login
    def get_id(self):
        return str(self.user_id)