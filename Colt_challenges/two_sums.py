def sum_pairs(input_list, target):
    seen = set()

    for num in input_list:
        difference = target - num

        if difference in seen:
            return [difference, num]

        seen.add(num)

    return []