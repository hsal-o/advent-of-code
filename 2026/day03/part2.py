from utils.input import get_lines

def get_tree_coords(grid):
    tree_coords = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "#":
                tree_coords.append((x, y))

    return tree_coords

def get_adjacent_tree_coords(origin_coord, tree_coords):
    (origin_x, origin_y) = origin_coord
    return [
        (x, y) 
        for (x, y) in tree_coords 
        if 
            x >= origin_x 
            and y >= origin_y 
            and (x, y) != (origin_x, origin_y)
    ]

def check_all_valid_trees(potential_tree_coords, grid):
    for (x, y) in potential_tree_coords:
        if (
            x >= len(grid[0])
            or y >= len(grid)
            or x < 0
            or y < 0
        ):
            return False 

        if grid[y][x] != "#":
            return False

    return True

def main():
    grid = [list(line) for line in get_lines("input.txt")]

    square_count = 0
    tree_coords = get_tree_coords(grid)
    seen_square_coords = set()

    for tree_coord in tree_coords:
        adjacent_tree_coords = get_adjacent_tree_coords(tree_coord, tree_coords)
        if len(adjacent_tree_coords) == 0: continue

        for adjacent_tree_coord in adjacent_tree_coords:
            d_a = adjacent_tree_coord[0] - tree_coord[0]
            d_b = adjacent_tree_coord[1]  - tree_coord[1]

            third_adjacent_tree_coord = (
                adjacent_tree_coord[0] - d_b, 
                adjacent_tree_coord[1] + d_a
            )

            fourth_adjacent_tree_coord = (
                third_adjacent_tree_coord[0] - d_a,
                third_adjacent_tree_coord[1] - d_b
            )

            square_coords = frozenset([
                tree_coord, 
                adjacent_tree_coord,
                third_adjacent_tree_coord,
                fourth_adjacent_tree_coord
            ])

            if(square_coords in seen_square_coords):
                continue
            
            if(check_all_valid_trees(square_coords, grid)):
                seen_square_coords.add(square_coords)
                square_count += 1

    print(f"square_count: {square_count}")


if __name__ == "__main__":
    main()