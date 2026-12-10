# Author: Elias & Carolyn
# Date: 11/11/2026
# File: __init__.py
# Description: Initialize the Flask application and register blueprints

from flask import Flask, render_template
from database import init_db
from extensions import login_manager, bcrypt
from app.errors import register_error_handlers

# Import database models
from app.shelter.shelter_model import Shelter
from app.breed.breed_model import Breed
from app.adopter.adopter_model import Adopter
from app.pet.pet_model import Pet, Vaccination, Application
from app.user.user_model import User

# Import domain Blueprints
from app.shelter.shelter_routes import shelters_bp
from app.breed.breed_routes import breeds_bp
from app.adopter.adopter_routes import adopters_bp
from app.pet.pet_routes import pets_bp
from app.auth import bp as auth_bp


def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )

    # Secret key used for sessions, forms, and flash messages.
    app.config["SECRET_KEY"] = "pet-adoption-phase4-secret-key"

    # Initialize the database connection
    init_db(app)

    # Initialize authentication extensions
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Register domain Blueprints.
    app.register_blueprint(shelters_bp)
    app.register_blueprint(breeds_bp)
    app.register_blueprint(adopters_bp)
    app.register_blueprint(pets_bp)
    app.register_blueprint(auth_bp)

    # Register centralized error handlers
    register_error_handlers(app)

    # Display the home page
    @app.route("/")
    def home():
        return render_template("index.html")

    return app