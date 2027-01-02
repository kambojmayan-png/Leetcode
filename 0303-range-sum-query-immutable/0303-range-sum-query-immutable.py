class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        self.pre = []
        count = 0
        for num in self.nums:
            count += num
            self.pre.append(count)

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.pre[right]
            
        return self.pre[right] - self.pre[left - 1]

        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)