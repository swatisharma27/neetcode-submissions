class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums_set = set(nums)
        maxlen = 0

        for num in nums:
            count = 1
            left = num - 1
            if left not in nums_set:
                right = num + 1
                while right in nums_set:
                    count += 1
                    right += 1
            maxlen = max(maxlen, count)
            
        return maxlen
