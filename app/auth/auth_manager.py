# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: auth_manager.py
# Description: Manage user registration and authentication

from flask import flash
from sqlalchemy import select, or_
from extensions import db, bcrypt
from app.user.user_model import User
from .auth_exceptions import (
    UserAlreadyExistsException,
    InvalidCredentialsException,
    AuthDatabaseError,
)


class AuthManager:
    # Register a new user
    @staticmethod
    def register_user(fullname, email, username, password, role):
        try:
            stmt = select(User).where(
                or_(User.username == username, User.email == email)
            )
            user = db.session.scalar(stmt)

            if user:
                raise UserAlreadyExistsException(
                    f"Registration failed. '{username}' or '{email}' already exists."
                )

            hashed_password = bcrypt.generate_password_hash(
                password
            ).decode("utf-8")

            user = User(
                fullname=fullname,
                email=email,
                username=username,
                password=hashed_password,
                role=role,
            )

            db.session.add(user)
            db.session.commit()
            return user
        except Exception as e:
            AuthManager.handle_exceptions(e)

    # Authenticate a user's login credentials
    @staticmethod
    def authenticate_user(username, password):
        try:
            stmt = select(User).where(User.username == username)
            user = db.session.scalar(stmt)

            if user and bcrypt.check_password_hash(user.password, password):
                return user

            raise InvalidCredentialsException(
                "Username or password is incorrect."
            )
        except Exception as e:
            AuthManager.handle_exceptions(e)

    # Handle authentication-related exceptions
    @staticmethod
    def handle_exceptions(e):
        db.session.rollback()

        if isinstance(
            e, (UserAlreadyExistsException, InvalidCredentialsException)
        ):
            flash(str(e), "error")
        else:
            raise AuthDatabaseError(
                "An unexpected error occurred while processing your account."
            ) from e