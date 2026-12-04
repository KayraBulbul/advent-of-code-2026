with open("test2.txt", "r") as input:
    lines = input.read()

    map = lines.split("\n")
    squares = 0
    num_cols = len(map[0])
    num_rows = len(map[:-1])

    for row in range(num_rows):
        if row == num_rows - 1:
            break
        for col in range(num_cols):
            if map[row][col] == "#" and col < num_cols - 1:
                for i in range(col, num_cols - 1):
                    skips = i
                    k = 1
                    while True:
                        while col + k <= num_cols - 1 and map[row][col + k] != "#":
                            k += 1
                        if col + k == num_cols:
                            break
                        if skips > 0:
                            skips -= 1
                            k += 1
                            continue
                        else:
                            break
                    if (
                        skips == 0
                        and row + k <= num_rows - 1
                        and col + k <= num_cols - 1
                        and map[row][col + k] == "#"
                        and map[row + k][col] == "#"
                        and map[row + k][col + k] == "#"
                    ):
                        squares += 1

    print(squares)


#   #.#.#
#   .....
#   #.#.#
#   .....
#   #.#.#
