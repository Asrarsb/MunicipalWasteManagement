from flask import Blueprint,render_template,request,redirect,url_for
from database import db
from models import Bin

bin_bp=Blueprint("bin_bp",__name__)


@bin_bp.route("/bins")
def bins():

    bins=Bin.query.all()

    return render_template("bins.html",bins=bins)


@bin_bp.route("/add-bin",methods=["GET","POST"])
def add_bin():

    if request.method=="POST":

        new_bin=Bin(

            bin_code=request.form["bin_code"],

            area=request.form["area"],

            location=request.form["location"],

            waste_type=request.form["waste_type"],

            capacity=request.form["capacity"],

            fill_level=request.form["fill_level"],

            status=request.form["status"],

            last_collected=request.form["last_collected"]

        )

        db.session.add(new_bin)

        db.session.commit()

        return redirect(url_for("bin_bp.bins"))

    return render_template("add_bin.html")


@bin_bp.route("/delete-bin/<int:id>")
def delete_bin(id):

    b=Bin.query.get_or_404(id)

    db.session.delete(b)

    db.session.commit()

    return redirect(url_for("bin_bp.bins"))