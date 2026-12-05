def run_part1(path: str) -> int:
    with open(path) as f:
        grid = f.readlines()
    squares = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '#':
                for k in range(1, min(len(grid) - i, len(grid[i]) - j)):
                    if grid[i + k][j] == '#' and grid[i][j + k] == '#' and grid[i + k][j + k] == '#':
                        squares += 1
    return squares

def run_part2(path: str) -> int:
    with open(path) as f:
        grid = f.readlines()
    squares = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != '#':
                continue
            for k in range(i, len(grid)):
                for l in range(j+1, len(grid[k])):
                    if grid[k][l] != '#':
                        continue
                    bottom_right_x = k + l - j
                    bottom_right_y = l - (k - i)
                    if bottom_right_x < 0 or bottom_right_x >= len(grid) or bottom_right_y < 0 or bottom_right_y >= len(grid[bottom_right_x]) or grid[bottom_right_x][bottom_right_y] != '#':
                        continue
                    bottom_left_x = bottom_right_x - (k - i)
                    bottom_left_y = bottom_right_y - (l - j)
                    if bottom_left_x < 0 or bottom_left_x >= len(grid) or bottom_left_y < 0 or bottom_left_y >= len(grid[bottom_left_x]) or grid[bottom_left_x][bottom_left_y] != '#':
                        continue
                    squares += 1
    return squares
