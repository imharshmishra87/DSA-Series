def Mergearrays(arr1: list[int], arr2: list[int]) -> list[int]:
    i, j = 0, 0
    m, n = len(arr1), len(arr2)
    sorted_array = []
    while i < m and j < n:
        if arr1[i] <= arr2[j]:
            sorted_array.append(arr1[i])
            i += 1
        else:
            sorted_array.append(arr2[j])
            j += 1
    while i < m:
        sorted_array.append(arr1[i])
        i += 1
    while j < n:
        sorted_array.append(arr2[j])
        j += 1
    return sorted_array


print(Mergearrays(arr1=[1, 3, 5, 7], arr2=[2, 4, 6, 8]))

# Merge 2 sorted arrays but without using any extra array
"""The three pointer approach is pretty much straight forward we are given with m and n which are the actual no of elements each array consist off.
The first thing is create 3 var, p1--> m-1 , p2-->n-1 and w-->m+n-1
Now check 
If both p1 and p2 are greater than 0 and also check for first condition if arr1[p1]>arr2[p2]: than swap the last position of arr1 with arr1[p1] than do p1-=1 and w-=1.
Else:
arr1[w]=arr2[p2] than do p2-=1 and w-=1
"""


def Mergearrays(arr1: list[int], m: int, arr2: list[int], n: int) -> list[int]:
    p1 = m - 1
    p2 = n - 1
    w = m + n - 1
    while p1 >= 0 and p2 >= 0:
        if arr1[p1] >= arr2[p2]:
            arr1[w] = arr1[p1]
            p1 -= 1
        else:
            arr1[w] = arr2[p2]
            p2 -= 1
        w -= 1
    while p2 >= 0:
        arr1[w] = arr2[p2]
        p2 -= 1
        w -= 1
    return arr1


print(Mergearrays(arr1=[1, 2, 3, 0, 0, 0], m=3, arr2=[2, 5, 6], n=3))
