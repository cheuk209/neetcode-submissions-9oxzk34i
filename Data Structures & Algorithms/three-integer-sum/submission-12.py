class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        print(nums)
        for i in range(len(nums)):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                current_sum = nums[i] + nums[l] + nums[r]
                if current_sum == 0:
                    print("hit", nums[i], nums[l], nums[r], i, l, r)
                    res.append([nums[i], nums[l], nums[r]])
                    while l < r and nums[l+1] == nums[l]:
                        l += 1
                    l += 1
                elif current_sum < 0:
                    while nums[l+1] == nums[l]:
                        l += 1
                    l += 1
                    continue
                else: 
                    r -= 1
                    continue
        return res