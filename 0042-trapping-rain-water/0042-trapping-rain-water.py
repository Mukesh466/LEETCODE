class Solution:
    def trap(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        leftheight=height[left]
        rightheight=height[right]
        trapping=0
        while left < right:
            if leftheight<rightheight:
                left +=1
                leftheight=max(leftheight,height[left])
                trapping +=leftheight-height[left]
            else:
                right -=1
                rightheight=max(rightheight,height[right])
                trapping+=rightheight-height[right]
        return trapping
