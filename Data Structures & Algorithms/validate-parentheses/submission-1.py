class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 0:
            return True
        arrStr = list(s)

        openParen = []
        isValid = False
        opens = {'{', '[', '('}
        pairs = {']': '[', '}': '{', ')': '('}

        for i in arrStr:

            if i in opens:
                openParen.append(i)
            else:
                if i in pairs and (len(openParen) != 0) and pairs[i] == openParen[-1]:
                    isValid = True
                    openParen.pop()
                else:
                    return False
            
        if len(openParen) > 0:
            return False
        return isValid