class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0;
        right = len(height) - 1;
        maxLeft = 0;
        maxRight = 0;
        water = 0;



        while left < right:
            if height[left] > maxLeft:
                maxLeft = height[left]

            if height[right] > maxRight:
                maxRight = height[right]



            if left !=0 and (height[left] < maxLeft):
                water += maxLeft - height[left];

            if right != len(height) - 1 and (height[right] < maxRight):
                water += maxRight - height[right]

            
            if height[left] < max(height[left], height[right]):
                left +=1
            elif height[left] == height[right]:
                left +=1
            else:
                right -=1

        return water
            

    
        