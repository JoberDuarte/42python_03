import math


def calculate_distance(p1, p2):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def parse_coordenate(coord_string):
    parts = coord_string.split(",")

    x = int(parts[0])
    y = int(parts[1])
    z = int(parts[2])

    return (x, y, z)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    origin = (0, 0, 0)
    position = (10, 20, 5)

    print(f"Position created: {position}")

    distance = calculate_distance(origin, position)

    print(f"Distance between {origin} and {position}: {round(distance, 2)}\n")

    coord_string = "3,4,0"
    print(f"Parsing coordinates: {coord_string}")

    try:
        parced = parse_coordenate(coord_string)
        print(f"Parsed possition: {parced}")

        distance2 = calculate_distance(origin, parced)
        print(f"Distance between {origin} and {parced}: "
              f"{round(distance2, 2)}\n")

    except Exception as e:
        print("Error parsing coordinates:", e)
        print("Error details- Type:", type(e).__name__, ", Args:", e.args)

    print("Unpacking demonstration:")

    position = (3, 4, 0)

    x, y, z = position

    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")
