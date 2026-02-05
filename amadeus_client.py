
import os
import requests

AMADEUS_ENDPOINT = "https://test.api.amadeus.com/v2/shopping/flight-offers"

def get_flights_from_amadeus(origin, destination):
    """
    Fetch flight offers from Amadeus.
    Raises exception if the request fails.
    """
    token = os.getenv("AMADEUS_TOKEN")
    if not token:
        raise Exception("AMADEUS_TOKEN not set in environment")

    headers = {
        "Authorization": f"Bearer {token}"
    }

    params = {
        "originLocationCode": origin,
        "destinationLocationCode": destination,
        "departureDate": "2025-02-05",  # Example date
        "adults": 1,
        "max": 1
    }

    response = requests.get(AMADEUS_ENDPOINT, headers=headers, params=params, timeout=10)
    response.raise_for_status()  # Will raise if status != 200
    return response.json()
