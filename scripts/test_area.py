import unittest

from architecture_area import (
    calculate_floor_area,
    calculate_building_area
)


class TestArchitectureArea(unittest.TestCase):

    def test_floor_area(self):
        self.assertEqual(
            calculate_floor_area(80, 48),
            3840
        )

    def test_tower_area(self):
        self.assertEqual(
            calculate_floor_area(48, 40),
            1920
        )

    def test_building_area(self):
        floors = [
            {"length": 80, "width": 48},
            {"length": 48, "width": 40},
        ]

        self.assertEqual(
            calculate_building_area(floors),
            5760
        )


if __name__ == "__main__":
    unittest.main()
