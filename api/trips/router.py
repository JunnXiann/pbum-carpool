from fastapi import APIRouter, HTTPException, status
from typing import List
from db import db
from .schemas import TripCreate, Trip
from bson import ObjectId

router = APIRouter()

def trip_doc_to_model(doc) -> Trip:
    return Trip(
        id=str(doc["_id"]),
        name=doc["name"],
        date=doc["date"],
        description=doc.get("description")
    )

@router.post("/", response_model=Trip, status_code=status.HTTP_201_CREATED)
async def create_trip(trip: TripCreate):
    doc = trip.model_dump()
    result = await db.trips.insert_one(doc)
    doc["_id"] = result.inserted_id
    return trip_doc_to_model(doc)

@router.get("/", response_model=List[Trip])
async def list_trips():
    trips = []
    async for doc in db.trips.find():
        trips.append(trip_doc_to_model(doc))
    return trips

@router.get("/{trip_id}", response_model=Trip)
async def get_trip(trip_id: str):
    doc = await db.trips.find_one({"_id": ObjectId(trip_id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip_doc_to_model(doc)