"""Ps: Generate only the unique subsequence and ignore the rest of all"""

"""Brute Force Solution"""


def combinationSum(candidates: list[int], target: int) -> list[list]:
    candidates.sort()
    result = []
    subset = []

    def backtrack(index: int, total: int):
        if total == target:
            result.append(subset.copy())
            return

        elif total > target:
            return
        if index >= len(candidates):
            return

        subset.append(candidates[index])
        backtrack(index + 1, total + candidates[index])
        subset.pop()
        next_index = index + 1
        while (
            next_index < len(candidates) and candidates[next_index] == candidates[index]
        ):
            next_index += 1
        backtrack(next_index, total)

    backtrack(0, 0)
    return result


# print(combinationSum(candidates=[10, 1, 2, 7, 6, 1, 5], target=8))

"""Optimal Solution"""


def CombinationSum(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()
    result = []
    subset = []
    n = len(candidates)

    def backtrack(index: int, total: int):
        if total == 0:
            result.append(subset.copy())
            return
        if total < 0 or index >= n:
            return

        for i in range(index, n):
            if i > index and candidates[i] == candidates[i - 1]:
                continue
            subset.append(candidates[i])
            backtrack(i + 1, total - candidates[i])
            subset.pop()

    backtrack(0, target)
    return result


print(CombinationSum(candidates=[4, 2, 6, 8, 0, 1, 9], target=8))
