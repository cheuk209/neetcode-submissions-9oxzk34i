class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        print(nums)
        if len(nums) == 0:
            return 0
        longest_consec = 1
        l = 1
        current_consec = 1
        while l < len(nums):
            if nums[l-1] + 1 == nums[l]:
                current_consec += 1
            elif nums[l-1] + 1 != nums[l]:
                current_consec = 1
            longest_consec = max(longest_consec, current_consec)

            l += 1
        return longest_consec