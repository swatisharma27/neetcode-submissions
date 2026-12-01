class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        maxCount = 0

        for element in nums:
            count = 1
            left = element - 1
            if left not in nums_set:
                right = element + 1
                while right in nums_set:
                    count += 1
                    right += 1
                maxCount = max(maxCount, count)
            else:
                continue
        return maxCount
