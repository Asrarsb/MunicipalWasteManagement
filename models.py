from database import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

# -------------------------
# User Model
# -------------------------
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="Admin")

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)


# -------------------------
# Area Model
# -------------------------
class Area(db.Model):
    __tablename__ = "areas"

    id = db.Column(db.Integer, primary_key=True)
    area_name = db.Column(db.String(100), nullable=False)
    ward_no = db.Column(db.String(20))
    population = db.Column(db.Integer)
    no_of_bins = db.Column(db.Integer, default=0)

class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)

    citizen_name = db.Column(db.String(100))

    phone = db.Column(db.String(20))

    area = db.Column(db.String(100))

    complaint = db.Column(db.Text)

    status = db.Column(db.String(30), default="Pending")


# -------------------------
# Bin Model
# -------------------------
class Bin(db.Model):

    __tablename__="bins"

    id=db.Column(db.Integer,primary_key=True)

    bin_code=db.Column(db.String(30),unique=True)

    area=db.Column(db.String(100))

    location=db.Column(db.String(200))

    waste_type=db.Column(db.String(50))

    capacity=db.Column(db.Integer)

    fill_level=db.Column(db.Integer)

    status=db.Column(db.String(50))

    last_collected=db.Column(db.String(50))

# -------------------------
# Vehicle Model
# -------------------------
class Vehicle(db.Model):
    __tablename__ = "vehicles"

    id = db.Column(db.Integer, primary_key=True)
    vehicle_number = db.Column(db.String(30))
    driver_name = db.Column(db.String(100))
    capacity = db.Column(db.Integer)
    fuel_type = db.Column(db.String(50))
    status = db.Column(db.String(30))


# -------------------------
# Driver Model
# -------------------------
class Driver(db.Model):
    __tablename__ = "drivers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    license_number = db.Column(db.String(50))
    assigned_vehicle = db.Column(db.String(50))


# -------------------------
# Collection Schedule
# -------------------------
class Schedule(db.Model):
    __tablename__ = "schedules"

    id = db.Column(db.Integer, primary_key=True)
    area = db.Column(db.String(100))
    vehicle = db.Column(db.String(50))
    collection_date = db.Column(db.String(50))
    collection_time = db.Column(db.String(50))
    status = db.Column(db.String(30))
