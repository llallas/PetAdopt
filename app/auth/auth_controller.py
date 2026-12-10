# Author: Carolyn Rodriguez
# Date: 12/8/26
# File: auth_controller.py
# Description: Handle registration, login and logout pages

from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user
from .auth_manager import AuthManager
from .auth_forms import RegistrationForm, LoginForm


class AuthController:
    # Register a new user
    @staticmethod
    def register():
        form = RegistrationForm()

        if form.validate_on_submit():
            fullname = form.fullname.data
            email = form.email.data
            username = form.username.data
            password = form.password.data
            role = "User"

            user = AuthManager.register_user(
                fullname, email, username, password, role
            )

            if user:
                login_user(user)
                flash(
                    f"User {username} registered successfully!",
                    "success"
                )
                return redirect(url_for("home"))

        elif request.method == "POST":
            for field, errors in form.errors.items():
                for error in errors:
                    flash(
                        f"Error in {getattr(form, field).label.text}: {error}",
                        "error"
                    )

        return render_template("auth/register.html", form=form)

    # Log in an existing user
    @staticmethod
    def login():
        form = LoginForm()

        if form.validate_on_submit():
            username = form.username.data
            password = form.password.data
            remember = form.remember.data

            user = AuthManager.authenticate_user(username, password)

            if user:
                login_user(user, remember=remember)
                flash(f"Welcome back, {user.fullname}!", "success")
                return redirect(url_for("home"))

        elif request.method == "POST":
            for field, errors in form.errors.items():
                for error in errors:
                    flash(
                        f"Error in {getattr(form, field).label.text}: {error}",
                        "error"
                    )

        return render_template("auth/login.html", form=form)

    # Log out after confirmation
    @staticmethod
    def logout():
        if request.method == "POST":
            logout_user()
            flash(
                "Thank you for your visit. You have been logged out.",
                "info"
            )
            return redirect(url_for("home"))

        return render_template("auth/logout.html")