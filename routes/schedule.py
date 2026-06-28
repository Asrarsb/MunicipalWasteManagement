from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models import Schedule, Area, Vehicle

schedule_bp = Blueprint("schedule_bp", __name__)


@schedule_bp.route("/schedules")
def schedules():
    schedules = Schedule.query.all()
    return render_template("schedules.html", schedules=schedules)


@schedule_bp.route("/add-schedule", methods=["GET", "POST"])
def add_schedule():

    if request.method == "POST":

        schedule = Schedule(
            area=request.form["area"],
            vehicle=request.form["vehicle"],
            collection_date=request.form["collection_date"],
            collection_time=request.form["collection_time"],
            status=request.form["status"]
        )

        db.session.add(schedule)
        db.session.commit()

        return redirect(url_for("schedule_bp.schedules"))

    # Load Areas and Vehicles for dropdowns
    areas = Area.query.all()
    vehicles = Vehicle.query.all()

    print("========== AREAS ==========")
    print(areas)

    for a in areas:
        print(a.id, a.area_name)

    return render_template(
        "add_schedule.html",
        areas=areas,
        vehicles=vehicles
    )


@schedule_bp.route("/delete-schedule/<int:id>")
def delete_schedule(id):

    schedule = Schedule.query.get_or_404(id)

    db.session.delete(schedule)
    db.session.commit()

    return redirect(url_for("schedule_bp.schedules"))