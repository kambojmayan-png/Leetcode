class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {}
        for i in nums:
            hashmap[i] = hashmap.get(i, 0) + 1

        res = []
        sortedHashmap = dict(sorted(hashmap.items() , key=lambda item: item[1], reverse = True))
        
        for key,v in sortedHashmap.items():
            if k > 0:
                res.append(key)
                k -= 1

        return res