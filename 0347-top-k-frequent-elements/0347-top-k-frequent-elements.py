class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)

        hashmap = {}
        count = [[] for _ in range(n + 1)]

        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        for key, value in hashmap.items():
            count[value].append(key)

        res = []

        for index in range(len(count) - 1, -1, -1):
            for keys in count[index]:
                res.append(keys)
            if len(res) == k:
                return res 