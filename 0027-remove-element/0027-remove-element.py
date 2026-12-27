class Solution(object):
    def removeElement(self, nums, val):
        res = 0
        cur = -1
        for index in range(len(nums)):
            if nums[index] != val:
                cur += 1
                nums[cur], nums[index] = nums[index], nums[cur]
                res += 1

        return res