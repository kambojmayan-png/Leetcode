from collections import Counter
class Solution(object):
    def groupAnagrams(self, strs):
        hashmap = {}
        for word in strs:
            key = frozenset(Counter(word).items())
            if key not in hashmap:
                hashmap[key] = []
            
            hashmap[key].append(word)

        return list(hashmap.values())