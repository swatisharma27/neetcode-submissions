class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        max_freq = max(freq.items(), key=lambda x:x[1])

        if max_freq[1] >= (len(nums)//2):
            return max_freq[0]
