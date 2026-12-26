class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        hash1 = {}

        for ch in s:
            hash1[ch] = hash1.get(ch, 0) + 1
           
        for ch in t:
            if ch not in hash1 or hash1[ch] == 0:
                return False
            
            hash1[ch] = hash1.get(ch, 0) - 1

        return True