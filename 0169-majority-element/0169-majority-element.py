class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        return max(hashmap.items(), key=lambda pair: pair[1])[0]