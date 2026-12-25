class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = {"+", "-", "/", "*"}
        stackOps = []
        currentVal = 0;
    


        for token in tokens:
            if token in operations:    
                match token:
                    case "+":
                        currentVal = stackOps[-2] + stackOps[-1]
                        stackOps.pop()
                        stackOps.pop()
                        stackOps.append(currentVal)
                
                    case "-":
                        currentVal = stackOps[-2] - stackOps[-1]
                        stackOps.pop()
                        stackOps.pop()
                        stackOps.append(currentVal)
                
                    case "/":
                        if stackOps[-1] !=0:
                            currentVal = int(stackOps[-2] / stackOps[-1])
                            stackOps.pop()
                            stackOps.pop()
                            stackOps.append(currentVal)                
                    case "*":
                        currentVal = stackOps[-2] * stackOps[-1]
                        stackOps.pop()
                        stackOps.pop()
                        stackOps.append(currentVal)
            
            else:
                stackOps.append(int(token))


        return stackOps[-1]