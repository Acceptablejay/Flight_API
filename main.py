from fastapi import FastAPI, HTTPException
import requests
import os
from datetime import datetime
#from dotenv import load_dotenv

#load_dotenv()

from fastapi import FastAPI, Query
from amadeus_client import get_flights_from_amadeus
from cache import get_cached_flight, set_cached_flight
from mock_data import generate_mock_flight

app = FastAPI(title="Flight API")

@app.get("/flights")
def get_flights(
    origin: str = Query(..., min_length=3, description="Origin airport code"),
    destination: str = Query(..., min_length=3, description="Destination airport code")
):
    key = f"{origin}-{destination}"

    # 1️⃣ Try Amadeus
    try:
        data = get_flights_from_amadeus(origin, destination)
        set_cached_flight(key, data)
        return {"source": "amadeus", "data": data}
    except Exception as e:
        print("Amadeus failed:", e)

    # 2️⃣ Try cache
    cached = get_cached_flight(key)
    if cached:
        return {"source": "cache", "data": cached}

    # 3️⃣ Mock fallback
    return {"source": "mock", "data": generate_mock_flight(origin, destination)}

