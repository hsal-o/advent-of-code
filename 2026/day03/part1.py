from utils.input import get_lines

def get_tree_coords(grid):
    tree_coords = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "#":
                tree_coords.append((x, y))

    return tree_coords

def main():
    lines = [list(line) for line in get_lines("input.txt")]

    square_count = 0
    width = len(lines[0])
    height = len(lines)
    tree_coords = get_tree_coords(lines)

    for coords in tree_coords:
        start_x, start_y = coords

        max_offset = min(
            width - (start_x+1),
            height - (start_y+1)
        )

        for offset in range(1, max_offset+1):
            if(
                start_x + offset >= width
                or start_y + offset >= height 
            ):
                continue

            if(
                lines[start_y][start_x + offset] == "#"                 # east
                and lines[start_y + offset][start_x] == "#"             # south
                and lines[start_y + offset][start_x + offset] == "#"    # southeast
            ):
                square_count += 1

    print(f"square_count: {square_count}")


if __name__ == "__main__":
    main()