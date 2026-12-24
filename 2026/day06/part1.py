from utils.input import get_lines

def parse_light(line):
    id, connections = line.split("-")
    id = int(id)
    connections = [int(num) for num in connections.split(",")]

    return id, connections

def get_light_connections(lines):
    light_connections = {}

    def add_light_connections(light_id, connections):
        if light_id not in light_connections:
            light_connections[light_id] = connections
        else:
            for connection_id in connections:
                light_connections[light_id].append(connection_id)

        for connection_id in connections:
            if connection_id not in light_connections:
                light_connections[connection_id] = [light_id]
            else:
                light_connections[connection_id].append(light_id)

    for line in lines:
        light_id, connections = parse_light(line)
        add_light_connections(light_id, connections)

    return light_connections

def main():
    lines = get_lines("input.txt")

    light_connections = get_light_connections(lines)

    while len(light_connections) > 1:
        # Get lights with the min number of connections
        min_connections = min(len(connections) for connections in light_connections.values())
        light_ids = [
            light_id for light_id, connections in light_connections.items()
            if len(connections) == min_connections
        ]

        for light_id in light_ids:
            # Remove light id from all connections
            for connection_id in light_connections[light_id]:
                light_connections[connection_id].remove(light_id)

            # Remove light from dictionary
            light_connections.pop(light_id)

    print(f"middle id: {(list(light_connections))[0]}")

if __name__ == "__main__":
    main()