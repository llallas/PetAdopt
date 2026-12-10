# Author: Elias & Carolyn
# Date: 11/11/2026
# File: breed_routes.py
# Description: Define the routes for breed-related pages in the Flask application

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from app.auth.auth_tools import role_required
from app.breed.breed_controller import BreedController

breeds_bp = Blueprint(
    "breeds",
    __name__,
    url_prefix="/breeds",
    template_folder="templates",
)


@breeds_bp.route("/", strict_slashes=False)
def list_breeds():
    # Display searched/sorted breed records
    search_query = request.args.get("search", "")
    match_mode = request.args.get("mode", "all")

    breeds = BreedController.fetch_breeds(
        search_query=search_query,
        match_mode=match_mode,
    )

    return render_template(
        "breeds.html",
        breeds=breeds,
        search_query=search_query,
        match_mode=match_mode,
    )


@breeds_bp.route("/<int:breed_id>")
def breed_detail(breed_id):
    # Display a single breed and its associated pets
    breed = BreedController.fetch_breed_details(breed_id)
    return render_template("breed_detail.html", breed=breed)


# Restrict breed creation to Admins and Managers
@breeds_bp.route("/create", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def create_breed():
    # Render create form on GET; validate and insert new breed on POST
    if request.method == "POST":
        new_breed = BreedController.create_breed(request.form)
        flash(f"Breed '{new_breed.breed_name}' was created successfully.")
        return redirect(url_for("breeds.list_breeds"))

    return render_template("breed_create.html")


# Restrict breed editing to Admins and Managers.
@breeds_bp.route("/<int:breed_id>/edit", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def edit_breed(breed_id):
    # Render pre-filled edit form on GET; validate and update breed on POST
    if request.method == "POST":
        updated_breed = BreedController.update_breed(breed_id, request.form)
        flash(f"Breed '{updated_breed.breed_name}' was updated successfully.")
        return redirect(url_for("breeds.list_breeds"))

    breed = BreedController.fetch_breed_details(breed_id)
    return render_template("breed_edit.html", breed=breed)


# Restrict breed deletion to Admins and Managers
@breeds_bp.route("/<int:breed_id>/delete", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def delete_breed(breed_id):
    # Render delete confirmation page on GET; delete record on POST
    if request.method == "POST":
        deleted_name = BreedController.delete_breed(breed_id)
        flash(f"Breed '{deleted_name}' was deleted.")
        return redirect(url_for("breeds.list_breeds"))

    breed = BreedController.fetch_breed_details(breed_id)
    return render_template("breed_delete.html", breed=breed)