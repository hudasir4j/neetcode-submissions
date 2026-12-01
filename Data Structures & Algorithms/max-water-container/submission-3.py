class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxA = 0

        while (l < r):
            height = min(heights[l], heights[r])
            width = r - l
            area = height * width

            maxA = max(maxA, area)

            if (heights[l] > heights[r]):
                r -= 1
            elif (heights[r] > heights[l]):
                l += 1
            else:
                l+= 1
                r -= 1
        
        return maxA

