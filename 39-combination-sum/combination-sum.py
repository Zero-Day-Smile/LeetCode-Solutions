class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        dp=[[[]]]+[[] for _ in range(target)]
        for x in candidates:
            for i in range(x,target+1):
                dp[i]+=[y+[x] for y in dp[i-x]]
        return dp[target]