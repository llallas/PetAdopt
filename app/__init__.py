# Author: Elias & Carolyn
# Date: 11/11/2026
# File: __init__.py
# Description: Initialize the Flask application and register blueprints

from flask import Flask, render_template
from database import init_db
from app.errors import register_error_handlers

# Import all SQLAlchemy 2.0 models so relationships are mapped before queries run
from app.shelter.shelter_model import Shelter
from app.breed.breed_model import Breed
from app.adopter.adopter_model import Adopter
from app.pet.pet_model import Pet, Vaccination, Application

# Import domain Blueprints
from app.shelter.shelter_routes import shelters_bp
from app.breed.breed_routes import breeds_bp
from app.adopter.adopter_routes import adopters_bp
from app.pet.pet_routes import pets_bp


def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    # Secret key required for flash confirmation banners after create/update/delete
    app.config["SECRET_KEY"] = "pet-adoption-phase4-secret-key"

    # Initialize SQLite database connection
    init_db(app)

    # Register domain Blueprints
    app.register_blueprint(shelters_bp)
    app.register_blueprint(breeds_bp)
    app.register_blueprint(adopters_bp)
    app.register_blueprint(pets_bp)

    # Register centralized error handlers
    register_error_handlers(app)

    # Home page route
    @app.route("/")
    def home():
        return render_template("index.html")

    return app