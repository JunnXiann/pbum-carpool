from fastapi import FastAPI
from api.participants.router import router as participants_router
from api.trips.router import router as trips_router
from api.carpools.router import router as carpools_router

app = FastAPI()

app.include_router(participants_router, prefix="/participants", tags=["participants"])
app.include_router(trips_router, prefix="/trips", tags=["trips"])
app.include_router(carpools_router, prefix="/carpools", tags=["carpools"])

@app.get("/")
def read_root():
    return {"msg": "PBUM Carpool API is running!"}