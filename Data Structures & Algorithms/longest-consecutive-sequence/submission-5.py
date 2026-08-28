class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seteados = set(nums)
        conteo = 1;
        longest = []
        num = []
    
        if len(nums) == 0:
            return 0
    
        for i in seteados:
            if i - 1 not in seteados:
                num = i

                while num + 1 in seteados:
                    conteo +=1
                    num+=1
                    longest.append(conteo)
            else:
                conteo = 1;
                longest.append(conteo)
            
        if len(longest) ==0:
            return conteo
        else:
            return max(longest)

            