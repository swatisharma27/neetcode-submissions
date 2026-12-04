class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        N = len(nums)
        buckets = [[] for i in range(N+1)]

        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1


        for num, count in freq.items():
            buckets[count].append(num)

        M = len(buckets)
        result = []
        for i in range(M-1, -1, -1):
            for j in buckets[i]:

                result.append(j)
                if len(result) == k:
                    return result

