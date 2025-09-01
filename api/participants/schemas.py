from pydantic import BaseModel
from typing import Optional
from enum import Enum

class LocationKey(str, Enum):
    kk8 = "kk8"
    kk10 = "kk10"
    kk7 = "kk7"
    kk4 = "kk4"
    kk3 = "kk3"
    # Add more keys as needed

class ParticipantBase(BaseModel):
    name: str
    phone: str
    location: LocationKey  # Only accept predefined keys
    trip_id: str           # Add trip_id for trip association

class RiderCreate(ParticipantBase):
    pass

class DriverCreate(ParticipantBase):
    capacity: int

class Participant(ParticipantBase):
    id: str
    is_driver: bool
    capacity: Optional[int] = None