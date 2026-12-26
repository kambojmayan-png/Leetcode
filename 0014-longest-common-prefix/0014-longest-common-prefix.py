class Solution(object):
    def longestCommonPrefix(self, strs):

        res = ""
        for i in range(len(strs[0])):
            for word in strs:
                if i == len(word) or strs[0][i] != word[i]:
                    return res
            
            res += strs[0][i]
        
        return res