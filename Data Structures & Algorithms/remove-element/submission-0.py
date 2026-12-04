class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
    

        """
        [0,1,3,_,_,0,4,2]
                 |
                   |
        val = 2


        """

        low = 0
        high = 0
        N = len(nums)

        while high < N:
            
            if nums[high] != val:
                nums[low], nums[high] = nums[high], nums[low]
                low += 1

            high += 1
            
        return low