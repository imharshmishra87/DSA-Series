def checkPermutations(nums1: list[int], nums2: list[int]) -> bool:
    if len(nums1) != len(nums2):
        return False
    my_hash = {}
    for nums in nums1:
        my_hash[nums] = my_hash.get(nums, 0) + 1
    for nums in nums2:
        if nums not in my_hash:
            return False
        my_hash[nums] -= 1

    return all(count == 0 for count in my_hash.values())


print(checkPermutations(nums1=[1, 2, 1, 2], nums2=[1, 8, 2, 1]))
