# UAV Link EU tests. Original: DroneKit-Python (Apache-2.0). See LICENSE.
from eudeploy.geofence_eu import (
    distance_to_boundary_m,
    haversine_m,
    point_in_polygon,
)

SQUARE = [(0.0, 0.0), (0.0, 1.0), (1.0, 1.0), (1.0, 0.0)]


def test_point_inside_polygon():
    assert point_in_polygon(0.5, 0.5, SQUARE) is True


def test_point_outside_polygon():
    assert point_in_polygon(1.5, 0.5, SQUARE) is False


def test_point_in_concave_notch():
    polygon = [(0, 0), (0, 3), (3, 3), (3, 0), (2, 0), (2, 2), (1, 2), (1, 0)]
    assert point_in_polygon(0.5, 0.5, polygon) is True
    assert point_in_polygon(1.5, 0.5, polygon) is False


def test_polygon_needs_three_points():
    try:
        point_in_polygon(0.5, 0.5, [(0, 0), (1, 1)])
    except ValueError:
        return
    raise AssertionError("expected ValueError for short polygon")


def test_haversine_one_degree_latitude():
    d = haversine_m(0.0, 0.0, 1.0, 0.0)
    assert abs(d - 111195.0) < 50.0


def test_distance_to_boundary_uses_nearest_vertex():
    d = distance_to_boundary_m(0.1, 0.0, SQUARE)
    assert abs(d - haversine_m(0.1, 0.0, 0.0, 0.0)) < 1e-6
