"""Generate combination where element can be repeated multiple times"""


def generateCombination(nums: list[int], target: int) -> list[list[int]]:
    subset = []
    result = []

    def backtrack(index, subset, total):
        if total == target:
            result.append(subset.copy())
            return
        if total > target or index >= len(nums):
            return
        subset.append(nums[index])
        # The only difference b/w this and without duplicates is we are passing same index
        backtrack(index, subset, total + nums[index])
        subset.pop()
        backtrack(index + 1, subset, total)

    backtrack(0, subset, 0)
    return result


print(generateCombination(nums=[2, 3, 6, 7], target=6))
