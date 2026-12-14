from utils.input import get_lines

def get_maximized_program(orig_program, distance_map):
    maximized_program = ""
    waypoint_counts = {}

    # condense orig_program into map of waypoint counts
    for waypoint in orig_program:
        if waypoint not in waypoint_counts:
            waypoint_counts[waypoint] = 1
        else:
            waypoint_counts[waypoint] += 1

    curr_waypoint = "r"
    for _ in range(len(orig_program)):
        farthest_waypoint = None

        for end_waypoint in waypoint_counts.keys():
            # Skip end_waypoint if we used them all up
            if waypoint_counts[end_waypoint] == 0: 
                continue

            # Set farthest_waypoint if this is the first waypoint we encounter
            if farthest_waypoint == None: 
                farthest_waypoint = end_waypoint
                continue

            # Compare end_waypoint's distance with furthest_waypoint's distance
            if distance_map[curr_waypoint][end_waypoint] > distance_map[curr_waypoint][farthest_waypoint]:
                farthest_waypoint = end_waypoint

        # Add farthest waypoint to maximized_program
        maximized_program += farthest_waypoint

        # Decrease waypoint count
        waypoint_counts[farthest_waypoint] -= 1

        # Update curr_waypoint
        curr_waypoint = farthest_waypoint

    return maximized_program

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
    distance_map = get_distance_map()

    program = get_maximized_program(get_lines("input.txt")[0], distance_map)

    total_distance = 0
    curr_waypoint = "r"
    for end_waypoint in program:
        total_distance += (distance_map[curr_waypoint])[end_waypoint]
        curr_waypoint = end_waypoint

    print(f"total_distance: {total_distance}")


if __name__ == "__main__":
    main()