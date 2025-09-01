from dotenv import load_dotenv
load_dotenv()

import httpx
import os

ORS_API_KEY = os.getenv("ORS_API_KEY")

PREDEFINED_GEOCODES = {
    "kk8": [101.649527, 3.129857],
    "kk10": [101.650449, 3.130767],
    "kk7": [101.650511, 3.126247],
    "kk4": [101.649428, 3.124683],
    "kk3": [101.650532, 3.124072]
}

async def geocode_address(address: str):
    url = "https://api.openrouteservice.org/geocode/search"
    params = {
        "api_key": ORS_API_KEY,
        "text": address,
        "size": 1
    }
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()
        coords = data["features"][0]["geometry"]["coordinates"]  # [lon, lat]
        return coords
    

async def get_distance_matrix(origins, destinations):
    url = "https://api.openrouteservice.org/v2/matrix/driving-car"
    headers = {"Authorization": ORS_API_KEY, "Content-Type": "application/json"}
    locations = origins + destinations  # [[lon, lat], ...]
    body = {
        "locations": locations,
        "sources": list(range(len(origins))),
        "destinations": list(range(len(origins), len(locations))),
        "metrics": ["distance"]
    }
    print(body)
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, headers=headers, json=body)
        resp.raise_for_status()
        return resp.json()["distances"]