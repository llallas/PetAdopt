# Author: Elias & Carolyn
# Date: 11/11/2026
# File: shelter_routes.py
# Description: Define the routes for managing shelters

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from app.auth.auth_tools import role_required
from app.shelter.shelter_controller import ShelterController

shelters_bp = Blueprint(
    "shelters",
    __name__,
    url_prefix="/shelters",
    template_folder="templates",
)


@shelters_bp.route("/", strict_slashes=False)
def list_shelters():
    # Display filtered, sorted, and limited shelter records
    city = request.args.get("city", "")
    sort_by = request.args.get("sort", "name")
    order = request.args.get("order", "asc")
    limit_raw = request.args.get("limit", "")

    shelters = ShelterController.fetch_shelters(
        city=city,
        sort_by=sort_by,
        order=order,
        limit_raw=limit_raw,
    )

    return render_template(
        "shelters.html",
        shelters=shelters,
        city_filter=city,
        selected_sort=sort_by,
        selected_order=order,
        limit_value=limit_raw,
    )


@shelters_bp.route("/<int:shelter_id>")
def shelter_detail(shelter_id):
    # Display a single shelter and its housed pets
    shelter = ShelterController.fetch_shelter_details(shelter_id)
    return render_template("shelter_detail.html", shelter=shelter)


# Restrict shelter creation to Admins and Managers.
@shelters_bp.route("/create", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def create_shelter():
    # Render create form on GET; validate and insert new shelter on POST
    if request.method == "POST":
        new_shelter = ShelterController.create_shelter(request.form)
        flash(f"Shelter '{new_shelter.name}' was created successfully.")
        return redirect(url_for("shelters.list_shelters"))

    return render_template("shelter_create.html")


# Restrict shelter editing to Admins and Managers
@shelters_bp.route("/<int:shelter_id>/edit", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def edit_shelter(shelter_id):
    # Render pre-filled edit form on GET; validate and update shelter on POST
    if request.method == "POST":
        updated_shelter = ShelterController.update_shelter(
            shelter_id, request.form
        )
        flash(f"Shelter '{updated_shelter.name}' was updated successfully.")
        return redirect(url_for("shelters.list_shelters"))

    shelter = ShelterController.fetch_shelter_details(shelter_id)
    return render_template("shelter_edit.html", shelter=shelter)


# Restrict shelter deletion to Admins and Managers
@shelters_bp.route("/<int:shelter_id>/delete", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def delete_shelter(shelter_id):
    # Render delete confirmation page on GET; delete record on POST
    if request.method == "POST":
        deleted_name = ShelterController.delete_shelter(shelter_id)
        flash(f"Shelter '{deleted_name}' was deleted.")
        return redirect(url_for("shelters.list_shelters"))

    shelter = ShelterController.fetch_shelter_details(shelter_id)
    return render_template("shelter_delete.html", shelter=shelter)