class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # h = []
        # res = 0
        # op = ("+","-","*","/")
        # for t in tokens:
        #     if t in op and not h:
        #         t1 = heapq.heappop(h)
        #         t2 = heapq.heappop(h)
        #         if t == "+":
        #             cal = int(t1 + t2)
        #         elif t == "-":
        #             cal = int(t1 - t2)
        #         elif t == "*":
        #             cal = int(t1 * t2)
        #         else:
        #             cal = int(t1/t2)
        #         heapq.heappush(h, cal)
        #     if t not in op:
        #         t = int(t)
        #         heapq.heappush(h, t)
        # res = heapq.heappop(h)
        # return res
        stack = []
        for c in tokens:
            if c == "+":
                stack.append(stack.pop() + stack.pop())
            elif c == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif c == "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(float(b) / a))
            else:
                stack.append(int(c))
        return stack[0]