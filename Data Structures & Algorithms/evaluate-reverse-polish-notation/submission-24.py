class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        op = {"+", "-", "*", "/"}
        for t in tokens:
            if t in op:
                t2 = stack.pop()
                t1 = stack.pop()
                if t == "+":
                    # cal = int(t1 + t2)
                    cal = t1 + t2
                elif t == "-":
                    # cal = int(t1 - t2)
                    cal = t1 - t2
                elif t == "*":
                    # cal = int(t1 * t2)
                    cal = t1 * t2
                elif t == "/":
                    cal = int(t1 / t2)
                stack.append(cal)
            else:
                stack.append(int(t))
        return stack[0]