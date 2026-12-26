class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        hash1, hash2 = {}, {}

        for index in range(len(s)):
            hash1[s[index]] = hash1.get(s[index], 0) + 1
            hash2[t[index]] = hash2.get(t[index], 0) + 1

        return hash1 == hash2