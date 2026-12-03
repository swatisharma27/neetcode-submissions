class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
    
        """
        intervals = [[1, 3], [4, 6]]
        newInterval = [2,5]

        """
        # Traverse the intervals    
        # check newInterval[1] < interval[0]
        # add the newInterval to result + interval[i:]; return

        # after the curr interval
        ## non-overalap
        ## insert our current and move ahead

        ## overlap
        ## newInterval = [min(start_prev, start_curr), max(end_prev, end_curr)]

        N = len(intervals)
        result =[]

        for i in range(N):
            if newInterval[1] < intervals[i][0]:
                result.append(newInterval)
                return result + intervals[i:]


            elif intervals[i][1] < newInterval[0]:
                result.append(intervals[i])


            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]


        result.append(newInterval)

        return result
