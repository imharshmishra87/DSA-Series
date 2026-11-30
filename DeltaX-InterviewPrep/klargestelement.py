import heapq


def Klargest(arr: list[int], k: int):
    return heapq.nlargest(k, arr)


def Klargest(arr: list[int], k: int):
    heap = []
    for nums in arr:
        if len(heap) < k:
            heap.append(nums)
            heap.sort()
        elif nums > heap[0]:
            heap[0] = nums
            heap.sort()
    return heap


print(Klargest(arr=[12, 5, 787, 1, 23], k=2))
