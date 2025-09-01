from fastapi import APIRouter, HTTPException
from db import db
from typing import List
from .schemas import CarpoolGroup
from api.common.geo_helpers import PREDEFINED_GEOCODES, get_distance_matrix
import asyncio

router = APIRouter()

def get_geocode(location_key: str):
    # Returns [lon, lat] for a given location key
    return PREDEFINED_GEOCODES.get(location_key)

@router.get("/{trip_id}", response_model=List[CarpoolGroup])
async def get_carpool_groups(trip_id: str):
    drivers = []
    riders = []
    async for doc in db.participants.find({"is_driver": True, "trip_id": trip_id}):
        drivers.append(doc)
    async for doc in db.participants.find({"is_driver": False, "trip_id": trip_id}):
        riders.append(doc)

    if not drivers or not riders:
        return []

    # Get geocodes for drivers and riders
    driver_coords = [get_geocode(driver["location"]) for driver in drivers]
    rider_coords = [get_geocode(rider["location"]) for rider in riders]

    # If any geocode is missing, raise error
    if None in driver_coords or None in rider_coords:
        raise HTTPException(status_code=400, detail="Some locations do not have geocodes.")

    print(driver_coords, rider_coords)
    # Get distance matrix: drivers as origins, riders as destinations
    distances = await get_distance_matrix(driver_coords, rider_coords)  # shape: drivers x riders

    # Track assignments and driver capacities
    assigned_riders = set()
    driver_remaining = [driver.get("capacity", 0) for driver in drivers]
    groups = [{"driver": driver, "riders": []} for driver in drivers]

    # For each rider, find the nearest available driver
    for rider_idx, _ in enumerate(riders):
        min_dist = float("inf")
        chosen_driver_idx = None
        for driver_idx, dist_list in enumerate(distances):
            if driver_remaining[driver_idx] > 0:
                dist = dist_list[rider_idx]
                if dist < min_dist:
                    min_dist = dist
                    chosen_driver_idx = driver_idx
        if chosen_driver_idx is not None:
            groups[chosen_driver_idx]["riders"].append(riders[rider_idx])
            driver_remaining[chosen_driver_idx] -= 1
            assigned_riders.add(rider_idx)

    # Build CarpoolGroup results
    result = []
    for group in groups:
        driver = group["driver"]
        group_riders = group["riders"]
        result.append(CarpoolGroup(
            driver_id=str(driver["_id"]),
            driver_name=driver["name"],
            rider_ids=[str(r["_id"]) for r in group_riders],
            rider_names=[r["name"] for r in group_riders],
            capacity=driver.get("capacity", 0),
            locations=[driver["location"]] + [r["location"] for r in group_riders]
        ))

    return result