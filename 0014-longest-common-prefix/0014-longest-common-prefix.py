class Solution(object):
    def longestCommonPrefix(self, strs):

        res = ""
        for i in range(len(strs[0])):
            for word in strs:
                if not i < len(word):
                    return res
                if strs[0][i] != word[i]:
                    return res
            
            res += strs[0][i]
        
        return res