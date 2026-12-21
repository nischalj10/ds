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
            # print(f"interval = {intervals[i].start}, {intervals[i].end}")

            if len(active_meetings) == 0:
                # print("added to active_meetings - 0")
                active_meetings.append(intervals[i])
                max_num = max(len(active_meetings), max_num)
            else:
                # check if any active meeting is over
                swap = False
                to_remove = [] # maintain so that we don't change length of active_meetings during iter

                for m in range(len(active_meetings)):
                    if active_meetings[m].end <= intervals[i].start:
                        # that meeting has ended. remove the meeting 
                        to_remove.append(m)
                        # print(f"removing - {active_meetings[m].start} {active_meetings[m].end}")
                        swap = True
                    else:
                        continue
                
                if swap:
                    # remove all the meetings that need to go
                    active_meetings[:] = [val for i,val in enumerate(active_meetings) if i not in to_remove]
                    # add current meeting once.
                    active_meetings.append(intervals[i])
                    max_num = max(len(active_meetings), max_num)
                else:
                    # print(f"no overlap add - {intervals[i].start}, {intervals[i].end}")
                    active_meetings.append(intervals[i])
                    max_num = max(len(active_meetings), max_num)
                    
        
        return max_num
        

                        
                        



        