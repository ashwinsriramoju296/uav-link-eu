# UAV Link EU helper. Original: DroneKit-Python (Apache-2.0). See LICENSE.
"""Small geofence helpers for UAV Link EU."""
from math import asin, cos, radians, sin, sqrt

EARTH_RADIUS_M = 6371008.8


def point_in_polygon(lat: float, lon: float, polygon) -> bool:
    """Ray-casting test. polygon is a list of (lat, lon) vertices."""
    if len(polygon) < 3:
        raise ValueError("polygon needs at least 3 vertices")
    inside = False
    n = len(polygon)
    for i in range(n):
        lat1, lon1 = polygon[i]
        lat2, lon2 = polygon[(i + 1) % n]
        crosses = (lat1 > lat) != (lat2 > lat)
        if crosses:
            lon_at_lat = (lon2 - lon1) * (lat - lat1) / (lat2 - lat1) + lon1
            if lon < lon_at_lat:
                inside = not inside
    return inside


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance in metres between two WGS84 points."""
    p1, p2 = radians(lat1), radians(lat2)
    dp = radians(lat2 - lat1)
    dl = radians(lon2 - lon1)
    a = sin(dp / 2) ** 2 + cos(p1) * cos(p2) * sin(dl / 2) ** 2
    return 2 * EARTH_RADIUS_M * asin(sqrt(a))


def distance_to_boundary_m(lat: float, lon: float, polygon) -> float:
    """Minimum great-circle distance from a point to the polygon vertices."""
    if not polygon:
        raise ValueError("polygon is empty")
    return min(haversine_m(lat, lon, plat, plon) for plat, plon in polygon)
