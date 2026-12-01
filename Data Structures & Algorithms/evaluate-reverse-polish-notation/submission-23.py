class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        op = {"+", "-", "*", "/"}

        for t in tokens:
            if t in op:
                t2 = stack.pop()   # right operand
                t1 = stack.pop()   # left operand
                
                if t == "+":
                    cal = t1 + t2
                elif t == "-":
                    cal = t1 - t2
                elif t == "*":
                    cal = t1 * t2
                elif t == "/":
                    cal = int(t1 / t2)  # truncates toward zero
                    
                stack.append(cal)
            else:
                stack.append(int(t))

        return stack[0]