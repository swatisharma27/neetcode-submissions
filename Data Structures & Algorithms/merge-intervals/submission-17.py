class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort(key=lambda x:x[0])
        result = [intervals[0]]
        for interval in intervals[1:]:

            # conflict - overlap, and greater than 
            if result[-1][1] >= interval[0]:
                result[-1] = [min(interval[0], result[-1][0]), max(interval[1], result[-1][1])]
            # not conflict 
            else:
                result.append(interval)

        return result
