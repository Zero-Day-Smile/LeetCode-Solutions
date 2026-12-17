class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen={0:1}
        s=0
        ans=0
        for n in nums:
            s+=n
            ans+=seen.get(s-k,0)
            seen[s]=seen.get(s,0)+1
        return ans