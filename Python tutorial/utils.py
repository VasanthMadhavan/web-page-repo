def find_max(numbers):
    if not numbers:
        return None
    max_num = numbers[0]
    for num in numbers:
        max_num = max(max_num, num)
    return max_num
