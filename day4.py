# Part A

# grid = []
# accessible_locations = 0
# with open("input_a_day4.txt", "r") as f:
#     for line in f.readlines():
#         row = []
#         for pos in line:
#             if pos == ".":
#                 row.append(0)
#             elif pos == "@":
#                 row.append(1)
#         grid.append(row)
#     print(grid)

#     for pos_y, row in enumerate(grid):
#         for pos_x, current_location in enumerate(row):
#             if grid[pos_y][pos_x] != 1:
#                 continue
#             num_adjacent_paper_rolls = 0
#             for y in range(pos_y - 1, pos_y + 2 ):
#                 for x in range(pos_x -1, pos_x +2):
#                     if y == pos_y and x == pos_x:
#                         continue
                    
#                     if y >= 0 and y < len(grid) and x >= 0 and x < len(row):
#                             num_adjacent_paper_rolls += grid[y][x]

#             if num_adjacent_paper_rolls < 4:
#                 accessible_locations += 1

#     print(accessible_locations)

# Part B
# same as above but mark the positions where  the paper will be removed next round and set all to 0 at the end of the iteration
# while there was at least one difference, keep going

def remove_paper_rolls(grid):
    num_removed_paper_rolls = 0
    positions_to_remove = []
    for pos_y, row in enumerate(grid):
        for pos_x, _ in enumerate(row):
            if grid[pos_y][pos_x] != 1:
                continue
            num_adjacent_paper_rolls = 0
            for y in range(pos_y - 1, pos_y + 2 ):
                for x in range(pos_x -1, pos_x +2):
                    if y == pos_y and x == pos_x:
                        continue
                    
                    if y >= 0 and y < len(grid) and x >= 0 and x < len(row):
                            num_adjacent_paper_rolls += grid[y][x]

            if num_adjacent_paper_rolls < 4:
                num_removed_paper_rolls += 1
                positions_to_remove.append((pos_x, pos_y))

    return positions_to_remove, num_removed_paper_rolls

grid = []
total_removed_paper_rolls = 0
with open("input_b_day4.txt", "r") as f:
    for line in f.readlines():
        row = []
        for pos in line:
            if pos == ".":
                row.append(0)
            elif pos == "@":
                row.append(1)
        grid.append(row)

    positions_to_remove, num_removed_paper_rolls = remove_paper_rolls(grid)
    total_removed_paper_rolls += num_removed_paper_rolls

    while positions_to_remove:
        for pos_x, pos_y in positions_to_remove:
            grid[pos_y][pos_x] = 0

        positions_to_remove, num_removed_paper_rolls = remove_paper_rolls(grid)
        total_removed_paper_rolls += num_removed_paper_rolls
        

print(total_removed_paper_rolls)