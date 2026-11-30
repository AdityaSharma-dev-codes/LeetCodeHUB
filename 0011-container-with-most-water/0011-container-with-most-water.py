class Solution:
    def maxArea(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        greatest = 0
        while l < r:
            if greatest < (r-l) * min(height[l], height[r]):
                greatest = (r-l) * min(height[l], height[r])
            
            elif height[l] < height[r]:
                l += 1
            
            else:
                r -= 1
        return greatest