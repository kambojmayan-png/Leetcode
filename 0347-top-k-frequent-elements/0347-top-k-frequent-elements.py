class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {}
        for i in nums:
            hashmap[i] = hashmap.get(i, 0) + 1

        return sorted(hashmap, key=lambda k:hashmap[k], reverse = True)[:k]