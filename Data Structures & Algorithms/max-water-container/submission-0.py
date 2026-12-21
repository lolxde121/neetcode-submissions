class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0;

        left = 0;
        right = len(heights) - 1;


        while left < right:
            maxHeight = min(heights[left], heights[right])

            width = (right - left)

            currentArea = width * maxHeight

            if currentArea > maxArea:
                maxArea = currentArea


            if heights[left] == maxHeight:
                left +=1
            else:
                right -=1

        return maxArea


        