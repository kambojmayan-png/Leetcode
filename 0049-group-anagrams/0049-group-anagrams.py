from collections import Counter
class Solution(object):
    def groupAnagrams(self, strs):
        hashmap = {}
        for word in strs:
            count = [0] * 26
            key = ""
            for ch in word:
                count[ord(ch) - 97] += 1

            for i in range(26):
                if count[i] != 0:
                    key += chr(i + 97) + str(count[i])

            if key not in hashmap:
                hashmap[key] = []

            hashmap[key].append(word)

        return list(hashmap.values())