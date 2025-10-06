from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from geopy.geocoders import Nominatim
from backend.utils.places import find_nearby_places


app = FastAPI(title="SafeWay - Emergency Location Assistant")

# Model to receive manual location input
class LocationInput(BaseModel):
    address: str
    city: str
    province: str

# Endpoint to manually add location and get coordinates
@app.post("/get_location")
def get_location(location: LocationInput):
    try:
        geolocator = Nominatim(user_agent="safeway_app")
        full_address = f"{location.address}, {location.city}, {location.province}"
        geo_location = geolocator.geocode(full_address)

        if geo_location:
            return {
                "latitude": geo_location.latitude,
                "longitude": geo_location.longitude,
                "full_address": geo_location.address
            }
        else:
            raise HTTPException(status_code=404, detail="Location not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/nearby_services")
def nearby_services(location: LocationInput):
    try:
        geolocator = Nominatim(user_agent="safeway_app")
        full_address = f"{location.address}, {location.city}, {location.province}"
        geo_location = geolocator.geocode(full_address)

        if geo_location:
            services = ["hospital", "police", "fire station", "post office", "pharmacy", "fuel station"]
            nearby = {}

            for service in services:
                nearby[service.replace(" ", "_")] = find_nearby_places(
                    geo_location.latitude, geo_location.longitude, place_type=service
                )

            return {
                "coordinates": {
                    "latitude": geo_location.latitude,
                    "longitude": geo_location.longitude,
                    "full_address": geo_location.address
                },
                "nearby_services": nearby
            }
        else:
            return {"error": "Location not found"}
    except Exception as e:
        return {"error": str(e)}