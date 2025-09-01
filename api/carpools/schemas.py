from pydantic import BaseModel
from typing import List

class CarpoolGroup(BaseModel):
    driver_id: str
    driver_name: str
    rider_ids: List[str]
    rider_names: List[str]
    capacity: int
    locations: List[str]  # addresses of all in the group