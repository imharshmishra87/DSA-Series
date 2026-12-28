import heapq


def heapify_up(heap, i):
    while i > 0:
        parent = (i - 1) // 2
        if heap[i] < heap[parent]:
            heap[i], heap[parent] = heap[parent], heap[i]
            i = parent
        else:
            break


def heapify_down(heap, i):
    n = len(heap)
    while True:
        smallest = i
        left = i * 2 + 1
        right = i * 2 + 2
        if left < n and heap[left] < heap[smallest]:
            smallest = left
        if right < n and heap[right] < heap[smallest]:
            smallest = right
        if smallest == i:
            break
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest


def klargest(arr: list[int], k: int):
    heap = []
    for i in range(len(arr)):
        if len(heap) < k:
            heap.append(arr[i])
            heapify_up(heap, i)
        elif arr[i] > heap[0]:
            heap[0] = arr[i]
            heapify_down(heap, 0)
    return heap


# def Klargest(arr: list[int], k: int):
#     return heapq.nlargest(k, arr)


# def Klargest(arr: list[int], k: int):
#     heap = []
#     for nums in arr:
#         if len(heap) < k:
#             heap.append(nums)
#             heap.sort()
#         elif nums > heap[0]:
#             heap[0] = nums
#             heap.sort()
#     return heap


# print(klargest(arr=[12, 5, 787, 1, 23], k=2))


def heapifyUP(heap: list[int], value: int):
    heap.append(value)
    new_index = len(heap) - 1

    while new_index > 0:
        parent = (new_index - 1) // 2
        if heap[parent] > heap[new_index]:
            heap[parent], heap[new_index] = heap[new_index], heap[parent]
            new_index = parent
        else:
            break
    return heap


"""The point is simple when we insert an element into the heap we have to check the parent and if the parent element is greater than the new element than our condition is not satisfied and we swap the parent with the new node added and update the new_index to parent"""


def heapifyDown(heap: list[int], i: int):
    n = len(heap)
    smallest = i
    while True:
        left_child = 2 * i + 1
        right_child = 2 * i + 2
        if left_child < n and heap[left_child] < heap[smallest]:
            smallest = left_child
        if right_child < n and heap[right_child] < heap[smallest]:
            smallest = right_child
        if smallest == i:
            break
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest
    return heap


"""In heapify down our goal is to check if we remove an element from the top than compare it with left and right child and find out the smallest element and finally replace root with that element here we are comparing with child node"""


def Klargest(nums: list[int], k: int) -> list[int]:
    heap = []
    for i in range(len(nums)):
        if len(heap) < k:
            heapifyUP(heap, nums[i])
        else:
            if nums[i] > heap[0]:
                heap[0] = nums[i]
                heapifyDown(heap, 0)
    return heap


print(klargest(arr=[3, 2, 1, 5, 6, 4], k=2))
