class Solution:
    def canJump(self, nums: list[int]) -> bool:
        m=0
        for i,x in enumerate(nums):
            if i>m:
                return False
            m=max(m,i+x)
        return True