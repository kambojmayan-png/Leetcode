class Solution:
    def sortColors(self, nums: List[int]) -> None:
        count = [0]*3

        for num in nums:
            count[num] += 1

        index = 0

        for i in range(3):
            while count[i] != 0:
                nums[index] = i
                count[i] -= 1
                index += 1