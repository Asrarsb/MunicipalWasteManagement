from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models import Area

area = Blueprint("area", __name__)

# Display all areas
@area.route("/areas")
def areas():
    all_areas = Area.query.all()
    return render_template("areas.html", areas=all_areas)

# Add new area
@area.route("/add-area", methods=["GET", "POST"])
def add_area():
    if request.method == "POST":

        area_name = request.form["area_name"]
        ward_no = request.form["ward_no"]
        population = request.form["population"]
        no_of_bins = request.form["no_of_bins"]

        new_area = Area(
            area_name=area_name,
            ward_no=ward_no,
            population=population,
            no_of_bins=no_of_bins
        )

        db.session.add(new_area)
        db.session.commit()

        return redirect(url_for("area.areas"))

    return render_template("add_area.html")

# Delete area
@area.route("/delete-area/<int:id>")
def delete_area(id):

    area_data = Area.query.get_or_404(id)

    db.session.delete(area_data)

    db.session.commit()

    return redirect(url_for("area.areas"))