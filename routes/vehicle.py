from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models import Vehicle

vehicle_bp = Blueprint("vehicle_bp", __name__)

@vehicle_bp.route("/vehicles")
def vehicles():
    vehicles = Vehicle.query.all()
    return render_template("vehicles.html", vehicles=vehicles)

@vehicle_bp.route("/add-vehicle", methods=["GET", "POST"])
def add_vehicle():

    if request.method == "POST":

        vehicle = Vehicle(
            vehicle_number=request.form["vehicle_number"],
            driver_name=request.form["driver_name"],
            capacity=request.form["capacity"],
            fuel_type=request.form["fuel_type"],
            status=request.form["status"]
        )

        db.session.add(vehicle)
        db.session.commit()

        return redirect(url_for("vehicle_bp.vehicles"))

    return render_template("add_vehicle.html")


@vehicle_bp.route("/delete-vehicle/<int:id>")
def delete_vehicle(id):

    vehicle = Vehicle.query.get_or_404(id)

    db.session.delete(vehicle)

    db.session.commit()

    return redirect(url_for("vehicle_bp.vehicles"))