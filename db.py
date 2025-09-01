from dotenv import load_dotenv
load_dotenv()

from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
print("Connecting to:", MONGODB_URL)
client = AsyncIOMotorClient(MONGODB_URL)
db = client["pbum_carpool"]