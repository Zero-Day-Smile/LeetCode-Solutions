class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        r=[]
        for s,e in sorted(intervals):
            if r and s<=r[-1][1]:
                r[-1][1]=max(r[-1][1],e)
            else: 
                r.append([s,e])
        return r