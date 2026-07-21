import math

def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance in kilometers between two points 
    on the earth (specified in decimal degrees)
    """
    # convert decimal degrees to radians 
    lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])

    # haversine formula 
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a)) 
    r = 6371 # Radius of earth in kilometers.
    return c * r

def geocode_eircode(eircode: str) -> tuple[float, float]:
    """
    Geocode an Irish Eircode routing key to approximate decimal latitude and longitude coordinates.
    """
    if not eircode:
        return 53.3498, -6.2603  # Default Dublin coordinates
        
    # Clean and uppercase
    key = eircode.strip().upper().replace(" ", "")[:3]
    
    # Mapping of common Eircode routing keys to coordinates
    mappings = {
        "D01": (53.3533, -6.2500),
        "D02": (53.3400, -6.2550),
        "D03": (53.3650, -6.2100),
        "D04": (53.3250, -6.2200),
        "D05": (53.3850, -6.2000),
        "D06": (53.3150, -6.2600),
        "D07": (53.3590, -6.2800),
        "D08": (53.3380, -6.2850),
        "D09": (53.3890, -6.2600),
        "D10": (53.3400, -6.3500),
        "D11": (53.3950, -6.2900),
        "D12": (53.3200, -6.3150),
        "D13": (53.3980, -6.1500),
        "D14": (53.2950, -6.2450),
        "D15": (53.3850, -6.3750),
        "D16": (53.2750, -6.2800),
        "D17": (53.4050, -6.1950),
        "D18": (53.2650, -6.2100),
        "D20": (53.3550, -6.3600),
        "D22": (53.3250, -6.4000),
        "D24": (53.2850, -6.3700),
        "K67": (53.4500, -6.2200),  # Swords
        "V92": (52.2700, -9.7000),  # Tralee / Kerry
        "A94": (53.2900, -6.1800),  # Blackrock
        "T12": (51.8900, -8.4900),  # Cork City
        "H91": (53.2700, -9.0500),  # Galway City
        "V94": (52.6680, -8.6300),  # Limerick City
        "X91": (52.2580, -7.1100),  # Waterford
        "F31": (53.8500, -9.3000),  # Castlebar
        "F35": (53.9400, -9.2100),  # Westport
    }
    
    if key in mappings:
        return mappings[key]
        
    # Semi-deterministic fallback nearby Dublin based on hash of string
    val = sum(ord(c) for c in eircode)
    offset_lat = (val % 50) * 0.001
    offset_lng = (val % 30) * 0.001
    return 53.3498 + offset_lat, -6.2603 - offset_lng

def extract_and_geocode_address(address: str) -> tuple[float | None, float | None]:
    """
    Extract Irish Eircodes from address strings and run geocoding lookup.
    """
    import re
    if not address:
        return None, None
        
    # Match Irish Eircode format e.g. D02 RY83, K67 T6X0, v92 c123
    match = re.search(r'\b([A-Z0-9]{3})\s?([A-Z0-9]{4})\b', address.upper())
    if match:
        eircode = match.group(1) + match.group(2)
        return geocode_eircode(eircode)
        
    return None, None
