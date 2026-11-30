def FindMissing(arr: list[int]):
    n = len(arr) + 1
    desired_sum = n * (n + 1) / 2
    actual_sum = sum(arr)
    return int(desired_sum - actual_sum)


print(FindMissing(arr=[1, 2, 3, 5]))
