class NumArray:

    def __init__(self, nums: list[int]):
        self.numArr = nums


    def sumRange(self, left: int, right: int) -> int:
        Sum = 0
        for i in range(left,right+1,1):
            Sum += self.numArr[i]

        return Sum


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)