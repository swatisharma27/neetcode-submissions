class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        freq = {} # complement: index
        N = len(nums)
        for indx in range(N):
            comp = target - nums[indx]
            if comp in freq:
                return [freq[comp], indx]
            else:
                freq[nums[indx]] = indx