class Solution:
    def isPalindrome(self, s: str) -> bool:
        listaString = list(filter(lambda x: ord(x) >= 97 and ord(x) <= 122 or (ord(x) >= 48 and ord(x) <= 57), s.replace(" ", "").lower()))

        i = 0
        j = len(listaString) - 1
    
        while i <= j:
            if listaString[i] != listaString[j]:
                return False
            i +=1
            j -=1

        return True
        