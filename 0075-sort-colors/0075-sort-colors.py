class Solution:
    def sortColors(self, nums: list[int]) -> None:
        def partition(nums, st, end):
            pivot = nums[end]
            j = st - 1
            for i in range(st,end):
                if nums[i] <= pivot:
                    j += 1
                    nums[j],nums[i] = nums[i],nums[j]
            nums[j + 1],nums[end] = nums[end],nums[j + 1]
            return j + 1

        def quickSort(nums, st, end):
            if st >= end:
                return
            mid = partition(nums, st, end)

            quickSort(nums, st, mid - 1)
            quickSort(nums, mid + 1, end)

        quickSort(nums, 0, len(nums) - 1)