class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash1 = set(nums)
        longest = 0
        for n in nums:
            if (n-1) not in hash1:
                length = 0
                while (n+length) in hash1:
                    length+=1
                longest = max(length,longest)
        return longest

