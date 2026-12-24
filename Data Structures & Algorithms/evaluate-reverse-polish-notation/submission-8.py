class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        sum1 = []
        sym = ["-","+","*","/"]
        for i in tokens:
            if i in sym:
                match i :
                    case "-":
                        sum1.append(res[-2]- res[-1])
                    case "+":
                        sum1.append(res[-2]+ res[-1])
                    case "*":
                        sum1.append(res[-2] * res[-1])
                    case "/":
                        sum1.append(int(res[-2] / res[-1]))
                res.pop()
                res.pop()
                res.append(sum1[0])
                sum1.pop()
            else:
                res.append(int(i))
        return res[0]
                        
                        
            
        