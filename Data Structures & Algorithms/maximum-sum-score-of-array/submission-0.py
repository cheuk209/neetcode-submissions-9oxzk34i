class Solution:
    def maximumSumScore(self, nums: List[int]) -> int:
        prefix = nums[:]
        suffix = nums[:]
        for i in range(1, len(nums)):
            prefix[i] = nums[i] + prefix[i-1]
    
        for i in range(len(nums)-2, -1, -1):
            suffix[i] = nums[i] + suffix[i+1]
        res = [0] * len(nums)
        for i in range(len(nums)):
            res[i] = max(suffix[i], prefix[i])
        return max(res)
