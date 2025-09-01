from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TripCreate(BaseModel):
    name: str
    date: datetime
    description: Optional[str] = None

class Trip(BaseModel):
    id: str
    name: str
    date: datetime
    description: Optional[str] = None