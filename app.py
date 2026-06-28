from flask import Flask, render_template
from flask_login import LoginManager, login_required

from config import Config
from routes.area import area
from routes.vehicle import vehicle_bp
from routes.schedule import schedule_bp
from routes.bin import bin_bp
from routes.optimization import optimization_bp
from database import db
from routes.complaint import complaint_bp
from models import User
from routes.auth import auth


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


app.register_blueprint(auth)
app.register_blueprint(area)
app.register_blueprint(bin_bp)
app.register_blueprint(vehicle_bp)
app.register_blueprint(schedule_bp)
app.register_blueprint(optimization_bp)
app.register_blueprint(complaint_bp)
@app.route("/")
@login_required
def dashboard():

    total_bins = 120
    full_bins = 35
    vehicles = 15
    areas = 8

    return render_template(
        "dashboard.html",
        total_bins=total_bins,
        full_bins=full_bins,
        vehicles=vehicles,
        areas=areas,
    )


with app.app_context():

    db.create_all()

    if User.query.filter_by(username="admin").first() is None:

        admin = User(username="admin")

        admin.set_password("admin123")

        db.session.add(admin)

        db.session.commit()


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)