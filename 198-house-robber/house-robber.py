class Solution:
    def rob(self, nums: list[int]) -> int:
        x=y=0
        for v in nums:
            x,y=y,max(y,x+v)
        return y