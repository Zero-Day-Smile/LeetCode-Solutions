class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c=Counter(nums)
        a=[]
        for item,count in c.most_common(k):
            a.append(item)
        return a