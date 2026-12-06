class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        result = []

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        N = len(nums)
        buckets = [[] for _ in range(N+1)]

        for num, cnt in freq.items():
            buckets[cnt].append(num)

        M = len(buckets)
        for i in range(M-1, -1, -1):
            for j in buckets[i]:
                result.append(j)
                if len(result) == k:
                    return result

