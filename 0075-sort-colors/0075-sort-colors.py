class Solution:
    def sortColors(self, nums: List[int]) -> None:
        def swap(a,b):
            nums[a],nums[b] = nums[b],nums[a]

        l,r = 0, len(nums) - 1
        i = 0
        
        while i <= r:
            if nums[i] == 0:
                swap(i,l)
                l += 1
            elif nums[i] == 2:
                swap(i,r)
                i -= 1
                r -= 1
            i += 1    