class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        freq = {}
        N = len(nums)

        for i in range(N):

            comp = target - nums[i]

            if comp in freq:
                return [freq[comp], i]
            else:
                freq[nums[i]] = i

        return -1

    
