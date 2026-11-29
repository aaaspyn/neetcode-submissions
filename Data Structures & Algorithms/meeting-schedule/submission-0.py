"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals.sort(key= lambda x:x.start)
        
        for x in range(1, len(intervals)):
            prex = intervals[x - 1] 
            nextx = intervals[x]

            if prex.end > nextx.start:
                return False
        return True