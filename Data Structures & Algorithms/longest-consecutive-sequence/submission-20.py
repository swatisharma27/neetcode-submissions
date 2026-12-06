class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums_set = set(nums)
        max_len = 0

        for i in nums_set:
            count = 1
            left = i - 1
            if left not in nums_set:
                right = i + 1
                while right in nums_set:
                    count += 1
                    right += 1
                max_len = max(max_len, count)

        return max_len
