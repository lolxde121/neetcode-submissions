class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        sufix = []
        result = []

        prefix.append(1)
        sufix.append(1)
    
        for i in range(len(nums)):
            if i != (len(nums) - 1):
                prefix.append(nums[i] * prefix[i])

        nums = list(reversed(nums))

        for i in range(len(nums)):
            if i != (len(nums) - 1):
                sufix.append(nums[i] * sufix[i])

        sufix = list(reversed(sufix))
    
        for i in range(len(prefix)):
            result.append(prefix[i] * sufix[i])
    

        return result