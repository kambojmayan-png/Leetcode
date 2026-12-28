class Solution:
    def sortColors(self, nums: list[int]) -> None:
        def selection(nums):
            for i in range(len(nums) - 1):
                key = i
                for j in range(i + 1, len(nums)):
                    if nums[j] < nums[key]:
                        key = j
                nums[i],nums[key] = nums[key],nums[i]
            return nums

        return selection(nums)