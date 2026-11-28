class Solution:
    def rob(self, nums: list[int]) -> int:
        p1,p2=0,0
        for i in nums:
            p2,p1=p1,max(p2+i,p1)
        return p1