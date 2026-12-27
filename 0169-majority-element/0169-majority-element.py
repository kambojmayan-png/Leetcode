class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        max_value = 0
        max_key = 0
        for k, v in hashmap.items():
            if max_value < v:
                max_value = v
                max_key = k

        return max_key