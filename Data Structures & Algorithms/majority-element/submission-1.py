class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        # freq = {}
        # for i in nums:
        #     freq[i] = freq.get(i, 0) + 1

        # max_freq = max(freq.items(), key=lambda x:x[1])

        # if max_freq[1] > (len(nums)//2):
        #     return max_freq[0]


        

        # Booye-Moore's

        candidate = None
        count = 0

        for num in nums:

            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1
            
        return candidate
