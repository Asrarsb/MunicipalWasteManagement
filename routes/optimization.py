from flask import Blueprint, render_template
from models import Bin, Vehicle, Area

optimization_bp = Blueprint("optimization_bp", __name__)


@optimization_bp.route("/optimization")
def optimization():

    bins = Bin.query.all()
    vehicles = Vehicle.query.all()
    areas = Area.query.all()

    priority = {
        "Overflow": 1,
        "Full": 2,
        "Half Full": 3,
        "Available": 4
    }

    sorted_bins = sorted(
        bins,
        key=lambda b: (
            priority.get(b.status, 5),
            -(int(b.fill_level) if b.fill_level else 0)
        )
    )

    distance = round(len(sorted_bins) * 2.4, 2)
    time = len(sorted_bins) * 8

    return render_template(
        "optimization.html",
        bins=sorted_bins,
        vehicles=vehicles,
        areas=areas,
        distance=distance,
        time=time
    )