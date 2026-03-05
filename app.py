"""
Choice Hotels Demo API - Example endpoints for the hospitality (HTM) industry.
Demo only; not production code.
"""

from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Choice Hotels Demo API",
    description="Demo API showcasing endpoints typical for a hospitality company.",
    version="1.0.0",
)

# Demo data for HTM-style endpoints
PROPERTIES = [
    {
        "id": "prop-001",
        "name": "Comfort Inn Downtown",
        "brand": "Comfort Inn",
        "address": {"city": "Phoenix", "state": "AZ", "country": "US"},
        "starRating": 3,
        "amenityCodes": ["wifi", "breakfast", "pool", "parking"],
    },
    {
        "id": "prop-002",
        "name": "Quality Inn Airport",
        "brand": "Quality Inn",
        "address": {"city": "Atlanta", "state": "GA", "country": "US"},
        "starRating": 3,
        "amenityCodes": ["wifi", "breakfast", "parking", "shuttle"],
    },
]

ROOMS = {
    "prop-001": [
        {"roomTypeId": "std-king", "name": "Standard King", "maxOccupancy": 2, "bedType": "King"},
        {"roomTypeId": "std-2queen", "name": "Standard Two Queen", "maxOccupancy": 4, "bedType": "Two Queen"},
    ],
    "prop-002": [
        {"roomTypeId": "std-king", "name": "Standard King", "maxOccupancy": 2, "bedType": "King"},
    ],
}

RATES = {
    "prop-001": [
        {"roomTypeId": "std-king", "ratePlan": "Best Flexible", "amount": 129.99, "currency": "USD"},
        {"roomTypeId": "std-2queen", "ratePlan": "Best Flexible", "amount": 139.99, "currency": "USD"},
    ],
    "prop-002": [
        {"roomTypeId": "std-king", "ratePlan": "Best Flexible", "amount": 99.99, "currency": "USD"},
    ],
}

AMENITIES = [
    {"code": "wifi", "name": "Free WiFi", "category": "internet"},
    {"code": "breakfast", "name": "Complimentary Breakfast", "category": "dining"},
    {"code": "pool", "name": "Pool", "category": "recreation"},
    {"code": "parking", "name": "Free Parking", "category": "parking"},
    {"code": "shuttle", "name": "Airport Shuttle", "category": "transport"},
]


@app.get("/properties")
def list_properties():
    """List demo hotel properties (e.g. for search or browse)."""
    return {"properties": PROPERTIES, "total": len(PROPERTIES)}


@app.get("/properties/{property_id}")
def get_property(property_id: str):
    """Get a single property by ID."""
    for p in PROPERTIES:
        if p["id"] == property_id:
            return p
    raise HTTPException(status_code=404, detail="Property not found")


@app.get("/properties/{property_id}/rooms")
def get_property_rooms(property_id: str):
    """Get room types available at a property."""
    if property_id not in ROOMS:
        raise HTTPException(status_code=404, detail="Property not found")
    return {"propertyId": property_id, "rooms": ROOMS[property_id]}


@app.get("/properties/{property_id}/rates")
def get_property_rates(property_id: str):
    """Get sample rates for a property (e.g. for availability/booking flow)."""
    if property_id not in RATES:
        raise HTTPException(status_code=404, detail="Property not found")
    return {"propertyId": property_id, "rates": RATES[property_id]}


@app.get("/amenities")
def list_amenities():
    """List amenity codes and names (reference data for filtering)."""
    return {"amenities": AMENITIES}


@app.get("/health")
def health():
    """Health check for local testing."""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
