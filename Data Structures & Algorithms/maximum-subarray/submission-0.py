class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sumaActual = 0;
        sumaMaxima = nums[0]
    

        for i in range(len(nums)):
            sumaActual += nums[i]
        
            if sumaActual > sumaMaxima:
                sumaMaxima = sumaActual
                if sumaActual < 0:
                    sumaActual = 0
            elif sumaActual < 0:
                sumaActual = 0
            

        return sumaMaxima
        