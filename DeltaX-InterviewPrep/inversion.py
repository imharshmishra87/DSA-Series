# Brute Force Solution
def inversionCount(arr: list[int]) -> int:
    count = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                count += 1
    return count


# print(inversionCount(arr=[2, 3, 4, 5, 6]))

# Optimal Solution


class Solution:
    def Merge(self, arr: list[int], start: int, mid: int, end: int):
        left = arr[start : mid + 1]
        right = arr[mid + 1 : end + 1]
        m, n = len(left), len(right)
        inversion_count = 0
        sorted_array = []
        i, j = 0, 0

        while i < m and j < n:
            if left[i] <= right[j]:
                sorted_array.append(left[i])
                i += 1
            else:
                sorted_array.append(right[j])
                inversion_count += len(left) - i
                j += 1

        while i < m:
            sorted_array.append(left[i])
            i += 1
        while j < n:
            sorted_array.append(right[j])
            j += 1

        arr[start : end + 1] = sorted_array

        return inversion_count

    def MergeSort(self, arr: list[int], st: int, end: int):
        if st < end:
            mid = st + (end - st) // 2
            left_inv = self.MergeSort(arr, st, mid)
            right_inv = self.MergeSort(arr, mid + 1, end)
            inv_count = self.Merge(arr, st, mid, end)
            return left_inv + right_inv + inv_count
        return 0

    def inversionCount(self, arr):
        start = 0
        end = len(arr) - 1
        return self.MergeSort(arr, start, end)


obj = Solution()
# print(obj.inversionCount(arr=[2, 4, 1, 3, 5]))


"""Practice """


def inversionCount(arr: list[int]) -> int:
    def Merge(arr: list[int], start: int, end: int, mid: int) -> list[int]:
        lefthalf = arr[start : mid + 1]
        righthalf = arr[mid + 1 : end + 1]
        m, n = len(lefthalf), len(righthalf)
        i, j = 0, 0
        inversion_count = 0
        sorted_array = []
        while i < m and j < n:
            if lefthalf[i] <= righthalf[j]:
                sorted_array.append(lefthalf[i])
                i += 1
            else:
                sorted_array.append(righthalf[j])
                inversion_count += len(lefthalf) - i
                j += 1

        while i < m:
            sorted_array.append(lefthalf[i])
            i += 1
        while j < n:
            sorted_array.append(righthalf[j])
            j += 1

        arr[start : end + 1] = sorted_array

        return inversion_count

    def Divide(arr: list[int], st: int, end: int):
        if st < end:
            mid = st + (end - st) // 2
            left_inv = Divide(arr, st, mid)
            right_inv = Divide(arr, mid + 1, end)
            inv_count = Merge(arr, st, end, mid)
            return left_inv + right_inv + inv_count
        return 0

    st = 0
    end = len(arr) - 1
    output = Divide(arr, st, end)
    return output


print(inversionCount(arr=[2, 4, 1, 3, 5]))

"""Approach
We will use the similar approach as merge sort, start by first desigining the sorted array logic.
Our mergesort function will accept 4 prams, 1.arr, 2.start, 3.mid, 4.end the goal is simple to sort and merge the array but with one extension and that is inversion count when the lefthalf > righthalf than we will update the inversion count value else everything will remain same and one more thing after the entire process is completed we will update the sorted array is arr[start:end+1]=sorted_array

further the divide func accepts prams as arr, start and end checks if start<end and does it's part"""
