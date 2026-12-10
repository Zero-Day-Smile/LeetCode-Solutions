class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        c=set()
        left=0
        length=0
        for right in range(len(s)):
            while s[right] in c:
                c.remove(s[left])
                left+=1
            c.add(s[right])
            length=max(length,right-left+1)
        return length