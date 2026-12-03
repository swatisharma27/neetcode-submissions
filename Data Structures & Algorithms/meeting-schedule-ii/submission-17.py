"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        # conflict
        # (0,40),(5,10)
        # heap = [40, 10] >> [10, 40]
        # prevEndInterval > currStartInterval

        # not conflict
        # heap = [40]
        # heap = [40, 20] >> [20, 40]
        # (15,20)
        import heapq
        heap = [] 

        intervals.sort(key=lambda x:x.start)

        for interval in intervals:

            if heap and heap[0] <= interval.start:
                heapq.heappop(heap)

            heapq.heappush(heap, interval.end)

        return len(heap)
