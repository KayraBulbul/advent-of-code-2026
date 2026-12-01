import operator

with open("puzzle1Input.txt", "r") as input:
    file_content = input.read()
    split = file_content.split("\n")
    nums = {}

    for num in split:
        if num in nums:
            nums[num] += 1
        else:
            nums[num] = 1

    sort = dict(sorted(nums.items(), key=operator.itemgetter(1), reverse=True))
    keys_list = list(sort.keys())

    answer_p1 = int(keys_list[0]) * int(keys_list[1]) * int(keys_list[2])
    print(f"part 1 answer = {answer_p1}")

    answer_p2 = int(keys_list[-2]) * int(keys_list[-3]) * int(keys_list[-4])
    print(f"part 2 answer = {answer_p2}")
