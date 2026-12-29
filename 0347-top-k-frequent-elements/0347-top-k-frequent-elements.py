class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)

        count = [[] for _ in range(n + 2)]

        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        for key,value in hashmap.items():
            count[value].append(key)

        res = []
        for index in range(len(count) - 1, -1, -1):
            if count[index]:
                res.extend(count[index])
            if len(res) == k:
                return res