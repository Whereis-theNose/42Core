import math

def get_player_pos() -> tuple[float, float, float]:
    a = input("Enter new coordinates as floats in format 'x,y,z': ")

    coords = []
    for x in a.split(','):
        coords.append(x.strip())

    if len(coords) != 3:
        print(f"Invalid input: expected 3 coordinates, got {len(coords)}")
        raise ValueError("Must provide exactly 3 coordinates")

    valid_coords = []
    for point in coords:
        try:
            valid_coords.append(float(point))
        except ValueError:
            print(f"Invalid syntax: '{point}' is not a number")

    if len(valid_coords) != 3:
        print("Could not parse all coordinates")
        raise ValueError("All 3 coordinates must be valid numbers")

    return tuple(valid_coords)




if __name__=="__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    while True:
        try:
            result = get_player_pos()
            print(f"Valid coordinates: {result}")
            break
        except ValueError as e:
            print(f"Error: {e}. Please try again.\n")
    x1 = result[0]
    y1 = result[1]
    z1 = result[2]
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    x2 = 0
    y2 = 0
    z2 = 0
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance to center: {round(distance, 2)}")
    print("\nGet a second set of coordinates")
    while True:
        try:
            result = get_player_pos()
            print(f"Valid coordinates: {result}")
            break
        except ValueError as e:
            print(f"Error: {e}. Please try again.\n")
    x2 = result[0]
    y2 = result[1]
    z2 = result[2]
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"It includes: X={x2}, Y={y2}, Z={z2}")
    print(f"Distance between the 2 sets of coodinates: {round(distance, 2)}")