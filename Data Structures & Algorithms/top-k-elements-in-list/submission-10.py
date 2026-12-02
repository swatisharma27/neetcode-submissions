class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1


        import heapq
        min_heap = []
        for num, count in freq.items():
            heapq.heappush(min_heap, (count, num))

            if len(min_heap) > k:
                heapq.heappop(min_heap)

        output = []
        for i in min_heap:
            output.append(i[1])

        return output

        """
        {
            1: 1, 
            2: 2, 
            3: 3
        }
        """
