from collections import Counter
class Solution(object):
    def groupAnagrams(self, strs):
        hashmap = {}
        for word in strs:
            count = [0] * 26
            for ch in word:
                count[ord(ch) - 97] += 1

            if tuple(count) not in hashmap:
                hashmap[tuple(count)] = []

            hashmap[tuple(count)].append(word)

        return list(hashmap.values())