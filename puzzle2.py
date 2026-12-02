with open("puzzle2Input.txt", "r") as input:
    string = input.read()
    sum1 = 0

    positions = {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6,
    }

    for move in string:
        if move != "\n":
            moves = positions[move]
            sum1 += moves

            for key in positions:
                positions[key] -= moves
                if positions[key] <= 0:
                    positions[key] += 6

    print(sum1)

    order_string = "rvbgyo"
    order_map = {char: i for i, char in enumerate(order_string)}
    sorted_text = ''.join(sorted(string, key=lambda x: order_map.get(x, 999)))
    print(sorted_text)
    sum2 = 0

    positions = {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6,
    }

    for move in sorted_text:
        if move != "\n":
            moves = positions[move]
            sum2 += moves

            for key in positions:
                positions[key] -= moves
                if positions[key] <= 0:
                    positions[key] += 6
    print(sum2)


# r -> o +1
# o = 0, y = 1, g = 2, b = 3, v = 4, r = 5
# o =6
#
#
# o -> r +5
# o = 1, y = -4, g = -3, b = -2, v = -1, r = 0
# o = 1, y = 2, g = 3, b = 4, v = 5, r = 6
#
# o -> o +6
# y = -5, g = -4, b = -3, v = -2, r = -1, o = 0
# y = 1, g = 2, b = 3, v = 2, r = 1, o = 6
