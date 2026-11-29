class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        new_intervals = []
        for interval in intervals:
            if(newInterval[0] > interval[1]):
                new_intervals.append(interval)
            elif(newInterval[1] < interval[0]):
                new_intervals.append(newInterval)
                newInterval = interval
            else:
                newInterval = [min(newInterval[0],interval[0]),max(newInterval[1],interval[1])]

        new_intervals.append(newInterval)
        return new_intervals