class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max = 0
        l , r = 0 , len(heights) - 1
        while l < r:
            small = min([heights[l],heights[r]])
            if ((r-l) * small) > max:
                max = (r-l) * small
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return max
            
