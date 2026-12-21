"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # maintain active meetings. # iterate via a sorted invetrvals array.
        # push off any active meetings whose end time < start time of the current interval.
        # maintain a seprate int of max length of active meetings array so that we have a druable 
        # record

        active_meetings = []
        max_num = 0

        intervals.sort(key = lambda x: x.start)

        for i in range(len(intervals)):
            if len(active_meetings) == 0:
                active_meetings.append(intervals[i])
                max_num = max(len(active_meetings), max_num)
            else:
                # check if any active meeting is over
                swap = False

                for m in range(len(active_meetings)):
                    if active_meetings[m].end < intervals[i].start:
                        # that meeting has ended. remove the meeting 
                        # and add current meeting
                        active_meetings.pop(m)
                        # so that if there are multiple active meetigs that need to be removed
                        # we are not adding the current meeting multiple times
                        if intervals[i] not in active_meetings:
                            swap = True
                            active_meetings.append(intervals[i])
                            max_num = max(len(active_meetings), max_num)
                    else:
                        continue
                
                if not swap:
                    # no possible swap.
                    # add to active_meetings
                    active_meetings.append(intervals[i])
                    max_num = max(len(active_meetings), max_num)
        
        return max_num
        

                        
                        



        