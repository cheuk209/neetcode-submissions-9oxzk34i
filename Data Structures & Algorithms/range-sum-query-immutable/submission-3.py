class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums

    def sumRange(self, left: int, right: int) -> int:
        sums = [0] * len(self.nums)
        current_sum = 0
        for i in range(len(sums)):
            current_sum += self.nums[i]
            sums[i] = current_sum
        if left == 0:
            return sums[right]
        else:
            return sums[right] - sums[left-1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)