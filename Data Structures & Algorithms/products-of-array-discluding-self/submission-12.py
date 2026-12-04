class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        output = []

        prefix = 1
        for num in nums:
            output.append(prefix)
            prefix *= num

        suffix = 1
        N = len(nums)
        for i in range(N-1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output