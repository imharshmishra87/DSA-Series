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


# print(checkPermutations(nums1=[1, 2, 1, 2], nums2=[1, 8, 2, 1]))


"""Approach we will be using:
Step1: check if the length of both the arrays are same if not than return false immediately
Step2: Now We will use a dictionary and store the frequency count for all the elements in the arr1
step3: Now for the second arr2 we will first check if the element does not exist return false else subtract the element  value by 1
now return all(coutn==0 for count in dict.values())"""
