class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # first sort by start time
        intervals.sort(key = lambda x:x[0])

        try:
            for i in range(len(intervals)):
                while intervals[i+1][0] <= intervals[i][1]:
                    # print(f"overlap - {intervals[i]} , {intervals[i+1]}")
                    # the start time of next interval is less than the end time of current
                    new_end_time = max(intervals[i][1], intervals[i+1][1])
                    new_interval = [intervals[i][0], new_end_time]
                    intervals.pop(i+1)
                    intervals[i] = new_interval
                    # print(f"intervals = {intervals}")
        except:
            # index out of bound, done
            return intervals
        
        return intervals



        