from utils.input import get_lines


def get_distance_map():
    waypoints = ["r", "o", "y", "g", "b", "v"]
    distance_offsets = [6, 1, 2, 3, 4, 5]

    distance_map = {}

    for start_waypoint in waypoints:
        distance_from_start = {}

        for i, end_waypoint in enumerate(waypoints):
            distance_from_start[end_waypoint] = distance_offsets[i]

        distance_map[start_waypoint] = distance_from_start

        distance_offsets.insert(0, distance_offsets.pop(-1))

    return distance_map

def main():
    program = get_lines("input.txt")[0]

    distance_map = get_distance_map()

    total_distance = 0
    curr_waypoint = "r"
    for end_waypoint in program:
        total_distance += (distance_map[curr_waypoint])[end_waypoint]
        curr_waypoint = end_waypoint

    print(f"total_distance: {total_distance}")


if __name__ == "__main__":
    main()