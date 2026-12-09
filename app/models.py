
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float
from sqlalchemy.orm import relationship
from app.database import Base


# 1. User Model
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), default="customer")

    vehicles = relationship("Vehicle", back_populates="owner")
    reservations = relationship("Reservation", back_populates="user")


# 2. Vehicle Model
class Vehicle(Base):

    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    vehicle_number = Column(String(20), unique=True, nullable=False)
    vehicle_type = Column(String(30), nullable=False)

    owner = relationship("User", back_populates="vehicles")
    reservations = relationship("Reservation", back_populates="vehicle")


# 3. Parking Location Model
class ParkingLocation(Base):

    __tablename__ = "parking_locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    total_slots = Column(Integer, nullable=False)

    slots = relationship("ParkingSlot", back_populates="location")


# 4. Parking Slot Model
class ParkingSlot(Base):

    __tablename__ = "parking_slots"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("parking_locations.id"))
    slot_number = Column(String(20), nullable=False)
    vehicle_type = Column(String(30), nullable=False)
    status = Column(String(20), default="available")

    location = relationship("ParkingLocation", back_populates="slots")
    reservations = relationship("Reservation", back_populates="slot")


# 5. Reservation Model
class Reservation(Base):

    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    slot_id = Column(Integer, ForeignKey("parking_slots.id"))

    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    status = Column(String(20), default="booked")

    user = relationship("User", back_populates="reservations")
    vehicle = relationship("Vehicle", back_populates="reservations")
    slot = relationship("ParkingSlot", back_populates="reservations")


# 6. Payment Model
class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    reservation_id = Column(Integer, ForeignKey("reservations.id"))
    amount = Column(Float, nullable=False)
    payment_status = Column(String(20), default="pending")
    payment_date = Column(DateTime)
