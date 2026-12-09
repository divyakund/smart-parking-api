
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


# 1. User Schemas

class UserCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6)
    role: str = "customer"


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}


# 2. Vehicle Schemas

class VehicleCreate(BaseModel):
    user_id: int
    vehicle_number: str
    vehicle_type: str


class VehicleResponse(BaseModel):
    id: int
    user_id: int
    vehicle_number: str
    vehicle_type: str

    model_config = {"from_attributes": True}


# 3. Parking Location Schemas

class LocationCreate(BaseModel):
    name: str
    address: str
    total_slots: int = Field(gt=0)


class LocationResponse(BaseModel):
    id: int
    name: str
    address: str
    total_slots: int

    model_config = {"from_attributes": True}


# 4. Parking Slot Schemas

class SlotCreate(BaseModel):
    location_id: int
    slot_number: str
    vehicle_type: str


class SlotResponse(BaseModel):
    id: int
    location_id: int
    slot_number: str
    vehicle_type: str
    status: str

    model_config = {"from_attributes": True}


# 5. Reservation Schemas

class ReservationCreate(BaseModel):
    user_id: int
    vehicle_id: int
    slot_id: int
    start_time: datetime
    end_time: datetime


class ReservationResponse(BaseModel):
    id: int
    user_id: int
    vehicle_id: int
    slot_id: int
    start_time: datetime
    end_time: datetime
    status: str

    model_config = {"from_attributes": True}


# 6. Payment Schemas

class PaymentCreate(BaseModel):
    reservation_id: int
    amount: float = Field(gt=0)


class PaymentResponse(BaseModel):
    id: int
    reservation_id: int
    amount: float
    payment_status: str
    payment_date: datetime | None

    model_config = {"from_attributes": True}
