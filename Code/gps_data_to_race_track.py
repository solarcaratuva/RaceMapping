import math

# name: (latitude, longitude, radius in meters)
RACE_TRACKS = {
    "NCM Motorsports Park":           (37.000633, -86.368416, 2000),
    "Ozarks International Raceway":   (38.267882, -92.893021, 2000),
    "Brainerd International Raceway": (46.417440, -94.284881, 2000),
}


def gps_data_to_race_track(lat, lon):
    """Return the name of the race track at (lat, lon), or None if not near one."""
    if lat is None or lon is None:
        return None
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError(f"Invalid coordinates: {lat}, {lon}")

    closest_name, closest_dist = None, float("inf")
    for name, (t_lat, t_lon, radius_m) in RACE_TRACKS.items():
        # Haversine distance in meters
        phi1, phi2 = math.radians(lat), math.radians(t_lat)
        dphi = math.radians(t_lat - lat)
        dlmb = math.radians(t_lon - lon)
        a = (math.sin(dphi / 2) ** 2
             + math.cos(phi1) * math.cos(phi2) * math.sin(dlmb / 2) ** 2)
        dist = 2 * 6_371_000 * math.asin(math.sqrt(a))

        if dist <= radius_m and dist < closest_dist:
            closest_name, closest_dist = name, dist

    return closest_name