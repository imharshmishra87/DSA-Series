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
"""The goal is preety simple maintain 3 variable, total sum, left_sum and right_sum , calculate right_sum=total_sum-left_sum-current_sum and than check if left and right both are equal if yes than return the index else return -1"""
