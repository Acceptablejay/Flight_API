
import random

def generate_mock_flight(origin, destination):
    """Generate fake flight data if real API fails."""
    return {
        "origin": origin,
        "destination": destination,
        "price": random.randint(200, 700),
        "currency": "EUR",
        "airline": "Mock Air",
        "note": "Fallback data – price may not be live"
    }
