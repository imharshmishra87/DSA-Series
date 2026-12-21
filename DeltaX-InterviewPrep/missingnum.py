def FindMissing(arr: list[int]):
    n = len(arr) + 1
    desired_sum = n * (n + 1) / 2
    actual_sum = sum(arr)
    return int(desired_sum - actual_sum)


# print(FindMissing(arr=[1, 2, 3, 5]))


"""practice question: 1"""


def findMissing(arr: list[int]) -> int:
    N = len(arr) + 1
    actual_sum = (N * (N + 1)) // 2
    predicted_sum = sum(arr)
    remaining_element = actual_sum - predicted_sum
    return remaining_element


# print(findMissing(arr=[1, 2, 4, 5]))


"""XOR Approach"""


def findMissing(arr: list[int]) -> int:
    num = 0
    for i in range(1, len(arr) + 2):
        num ^= i
    for nums in arr:
        num ^= nums
    return num


print(findMissing(arr=[1, 2, 4, 5]))
