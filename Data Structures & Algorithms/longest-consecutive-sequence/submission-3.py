class Solution:
    def longestConsecutive(self, nums):

        seen = set(nums)
        max_len = 0

        for num in nums:
            if num - 1 not in seen:
                curr = num
                lent = 1

                while curr + 1 in seen:
                    lent += 1
                    curr += 1

                max_len = max(max_len, lent)

        return max_len