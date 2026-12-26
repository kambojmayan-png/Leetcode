class Solution(object):
    def twoSum(self, nums, target):
        hashmap = {}
        for index in range(len(nums)):
            if target - nums[index] in hashmap:
                return [hashmap[target - nums[index]], index]
            hashmap[nums[index]] = index    