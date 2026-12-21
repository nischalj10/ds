"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # sort by start time, check if end_time[i] < start_time[i+1]
        # if start time is same for two consecutive - its also failure

        intervals.sort(key = lambda x: x.start)

        # print(f"sorted {intervals}")

        can_attend = True

        for i in range(len(intervals) - 1):
            if intervals[i].start == intervals[i+1].start:
                # overlap
                can_attend = False
                break
            elif intervals[i].end > intervals[i+1].start:
                can_attend = False
                break
            else:
                continue
        
        return can_attend

                
