from geopy.geocoders import Nominatim

def find_nearby_places(latitude, longitude, place_type="hospital", limit=5):
    """
    Search for nearby places using OpenStreetMap Nominatim.
    """
    geolocator = Nominatim(user_agent="safeway_app")
    location = geolocator.reverse((latitude, longitude), exactly_one=True)
    city = location.raw['address'].get('city', '')
    
    # Search query
    search_query = f"{place_type} in {city}"
    results = geolocator.geocode(search_query, exactly_one=False, limit=limit)
    
    places_list = []
    if results:
        for place in results:
            places_list.append({
                "name": place.address,
                "latitude": place.latitude,
                "longitude": place.longitude
            })
    return places_list
