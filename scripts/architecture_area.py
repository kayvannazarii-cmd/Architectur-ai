"""
Architectur-ai
Architectural Area Calculator

A simple tool for calculating floor areas
and total building area.
"""

def calculate_floor_area(length, width):
    return length * width


def calculate_building_area(floors):
    total_area = 0

    for floor in floors:
        total_area += calculate_floor_area(
            floor["length"],
            floor["width"]
        )

    return total_area


if __name__ == "__main__":

    floors = [
        {"name": "Podium", "length": 80, "width": 48},
        {"name": "Tower", "length": 48, "width": 40},
    ]

    for floor in floors:
        area = calculate_floor_area(
            floor["length"],
            floor["width"]
        )
        print(f'{floor["name"]}: {area} sqm')

    print("Total Area:",
          calculate_building_area(floors), "sqm")
