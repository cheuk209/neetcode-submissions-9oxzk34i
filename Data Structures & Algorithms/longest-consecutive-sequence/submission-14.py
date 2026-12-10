class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest_seq = 1
        if len(nums) == 0:
            return 0
        for num in nums:
            current_seq = 1
            if num-1 in nums:
                continue
            else:
                start = num
                while start + 1 in nums:
                    start = start + 1
                    current_seq += 1
                    longest_seq = max(current_seq, longest_seq)
        return longest_seq