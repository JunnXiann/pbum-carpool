from pydantic import BaseModel
from typing import Optional
from enum import Enum

class LocationKey(str, Enum):
    home = "home"
    temple = "temple"
    work = "work"
    # Add more keys as needed

LOCATION_ADDRESS_MAP = {
    "home": "123 Jalan ABC, Kuala Lumpur, Malaysia",
    "temple": "456 Jalan XYZ, Kuala Lumpur, Malaysia",
    "work": "789 Jalan DEF, Kuala Lumpur, Malaysia",
    # Add more mappings as needed
}

class ParticipantBase(BaseModel):
    name: str
    phone: str
    location: str

class RiderCreate(ParticipantBase):
    pass

class DriverCreate(ParticipantBase):
    capacity: int

class Participant(ParticipantBase):
    id: str
    is_driver: bool
    capacity: Optional[int] = None
