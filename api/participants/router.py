from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from db import db
from .schemas import RiderCreate, DriverCreate, Participant, LOCATION_ADDRESS_MAP
from bson import ObjectId

router = APIRouter()

def participant_doc_to_model(doc) -> Participant:
    return Participant(
        id=str(doc["_id"]),
        name=doc["name"],
        phone=doc["phone"],
        location=doc["location"],
        is_driver=doc.get("is_driver", False),
        capacity=doc.get("capacity"),
    )

@router.post("/riders", response_model=Participant, status_code=status.HTTP_201_CREATED)
async def create_rider(rider: RiderCreate):
    doc = rider.model_dump()
    doc["is_driver"] = False
    doc["location"] = LOCATION_ADDRESS_MAP[doc["location"]]
    result = await db.participants.insert_one(doc)
    doc["_id"] = result.inserted_id
    return participant_doc_to_model(doc)

@router.post("/drivers", response_model=Participant, status_code=status.HTTP_201_CREATED)
async def create_driver(driver: DriverCreate):
    doc = driver.model_dump()
    doc["is_driver"] = True
    doc["location"] = LOCATION_ADDRESS_MAP[doc["location"]]
    result = await db.participants.insert_one(doc)
    doc["_id"] = result.inserted_id
    return participant_doc_to_model(doc)

@router.get("/", response_model=List[Participant])
async def list_participants():
    participants = []
    async for doc in db.participants.find():
        participants.append(participant_doc_to_model(doc))
    return participants

@router.get("/riders", response_model=List[Participant])
async def list_riders():
    participants = []
    async for doc in db.participants.find({"is_driver": False}):
        participants.append(participant_doc_to_model(doc))
    return participants

@router.get("/drivers", response_model=List[Participant])
async def list_drivers():
    participants = []
    async for doc in db.participants.find({"is_driver": True}):
        participants.append(participant_doc_to_model(doc))
    return participants