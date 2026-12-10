# Author: Elias & Carolyn
# Date: 11/11/2026
# File: adopter_routes.py
# Description: Define routes for adopter-related pages and handle exceptions

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from app.auth.auth_tools import role_required
from app.adopter.adopter_controller import AdopterController

adopters_bp = Blueprint(
    "adopters",
    __name__,
    url_prefix="/adopters",
    template_folder="templates",
)


@adopters_bp.route("/", strict_slashes=False)
def list_adopters():
    # Display sorted and searched adopter records
    search_query = request.args.get("search", "")
    match_mode = request.args.get("mode", "all")
    sort_by = request.args.get("sort", "last_name")
    order = request.args.get("order", "asc")

    adopters = AdopterController.fetch_adopters(
        search_query=search_query,
        match_mode=match_mode,
        sort_by=sort_by,
        order=order,
    )

    return render_template(
        "adopters.html",
        adopters=adopters,
        search_query=search_query,
        match_mode=match_mode,
        selected_sort=sort_by,
        selected_order=order,
    )


@adopters_bp.route("/<int:adopter_id>")
def adopter_detail(adopter_id):
    # Display an adopter profile and their submitted applications
    adopter = AdopterController.fetch_adopter_details(adopter_id)
    return render_template("adopter_detail.html", adopter=adopter)


# Restrict adopter creation to Admins and Managers.
@adopters_bp.route("/create", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def create_adopter():
    # Render create form on GET; validate and insert new adopter on POST
    if request.method == "POST":
        new_adopter = AdopterController.create_adopter(request.form)
        flash(
            f"Adopter '{new_adopter.first_name} "
            f"{new_adopter.last_name}' was created successfully."
        )
        return redirect(url_for("adopters.list_adopters"))

    return render_template("adopter_create.html")


# Restrict adopter editing to Admins and Managers
@adopters_bp.route("/<int:adopter_id>/edit", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def edit_adopter(adopter_id):
    # Render pre-filled edit form on GET; validate and update adopter on POST
    if request.method == "POST":
        updated_adopter = AdopterController.update_adopter(
            adopter_id, request.form
        )
        flash(
            f"Adopter '{updated_adopter.first_name} "
            f"{updated_adopter.last_name}' was updated successfully."
        )
        return redirect(url_for("adopters.list_adopters"))

    adopter = AdopterController.fetch_adopter_details(adopter_id)
    return render_template("adopter_edit.html", adopter=adopter)


# Restrict adopter deletion to Admins and Managers
@adopters_bp.route("/<int:adopter_id>/delete", methods=["GET", "POST"])
@login_required
@role_required("admin", "manager")
def delete_adopter(adopter_id):
    # Render delete confirmation page on GET; delete record on POST
    if request.method == "POST":
        deleted_name = AdopterController.delete_adopter(adopter_id)
        flash(f"Adopter '{deleted_name}' was deleted.")
        return redirect(url_for("adopters.list_adopters"))

    adopter = AdopterController.fetch_adopter_details(adopter_id)
    return render_template("adopter_delete.html", adopter=adopter)