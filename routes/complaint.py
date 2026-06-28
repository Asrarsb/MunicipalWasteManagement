from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models import Complaint, Area

complaint_bp = Blueprint("complaint_bp", __name__)


@complaint_bp.route("/complaints")
def complaints():
    complaints = Complaint.query.all()
    return render_template("complaints.html", complaints=complaints)


@complaint_bp.route("/add-complaint", methods=["GET", "POST"])
def add_complaint():

    if request.method == "POST":

        new_complaint = Complaint(
            citizen_name=request.form["citizen_name"],
            phone=request.form["phone"],
            area=request.form["area"],
            complaint=request.form["complaint"],
            status="Pending"
        )

        db.session.add(new_complaint)
        db.session.commit()

        return redirect(url_for("complaint_bp.complaints"))

    areas = Area.query.all()

    print("================================")
    print("Total Areas:", len(areas))

    for a in areas:
        print(a.id, a.area_name)

    print("================================")

    return render_template(
        "add_complaint.html",
        areas=areas
    )


@complaint_bp.route("/delete-complaint/<int:id>")
def delete_complaint(id):

    complaint = Complaint.query.get_or_404(id)

    db.session.delete(complaint)
    db.session.commit()

    return redirect(url_for("complaint_bp.complaints"))