class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort(key=lambda x:x[1])

        prevEnd = float("-inf")
        count = 0

        for interval in intervals:
            # conflict
            if prevEnd > interval[0]:
                count += 1
            # not conflict
            else:
                prevEnd = interval[1]

        return count
