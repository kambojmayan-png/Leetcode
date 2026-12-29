class NumArray:

    def __init__(self, nums: list[int]):
        self.PreSumArr = [0] * len(nums)
        PreSum = 0
        for i in range(len(nums)):
            PreSum += nums[i]
            self.PreSumArr[i] += PreSum

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.PreSumArr[right]

        return self.PreSumArr[right] - self.PreSumArr[left - 1]

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)