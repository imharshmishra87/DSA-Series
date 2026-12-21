def FindEquilbrium(nums: list[int]) -> int:
    total_sum = sum(nums)
    left_sum = 0
    for i in range(len(nums)):
        right_sum = total_sum - left_sum - nums[i]
        if left_sum == right_sum:
            return i
        left_sum += nums[i]
    return -1


print(FindEquilbrium(nums=[1, 3, 5, 2, 2]))
