def tribonacci_sequence(start_sequence, length):

    sequence = [start_sequence[0], start_sequence[1], start_sequence[2]]

    if length == 0:
        return []
    elif length == 1:
        return [start_sequence[0]]
    elif length == 2:
        return [start_sequence[0], start_sequence[1]]
    elif length == 3:
        return start_sequence
    else:
        for i in range(3, length):
            next_value = sequence[i - 1] + sequence[i - 2] + sequence[i - 3]
            sequence.append(next_value)

    return sequence


print(tribonacci_sequence([123, 456, 789], 8))
