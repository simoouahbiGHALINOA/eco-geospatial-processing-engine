import unittest

from eco_geospatial_processing_engine import Point, distance_km


class DistanceTests(unittest.TestCase):
    def test_same_point_has_zero_distance(self) -> None:
        point = Point(0, 0)
        self.assertAlmostEqual(distance_km(point, point), 0)

    def test_known_equatorial_distance(self) -> None:
        self.assertAlmostEqual(distance_km(Point(0, 0), Point(0, 1)), 111.195, places=2)

    def test_rejects_out_of_range_and_non_finite_coordinates(self) -> None:
        with self.assertRaises(ValueError):
            Point(91, 0)
        with self.assertRaises(ValueError):
            Point(0, float("nan"))

    def test_handles_antipodal_points(self) -> None:
        self.assertAlmostEqual(
            distance_km(Point(0, 0), Point(0, 180)),
            2 * 3.141592653589793 * 6371.0088 / 2,
            places=5,
        )


if __name__ == "__main__":
    unittest.main()
