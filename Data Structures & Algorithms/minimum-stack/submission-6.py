class MinStack:

    def __init__(self):
        self.stack = []
        self.stackMin = []
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.stackMin:
            self.stackMin.append(val)
        elif self.stackMin[-1] < self.stack[-1]:
            self.stackMin.append(self.stackMin[-1])
        else: self.stackMin.append(val)
        #     self.stackMax.append(val)
        # elif self.stackMin and self.stackMin > val:
        #     self.stackMin[0] = val
        # elif self.stackMax and self.stackMax < val:
        #     self.stackMax[0] = val
        return self.stack
    def pop(self) -> None:
        stack_pop = self.stack[-1]
        self.stack = self.stack[:-1]
        return stack_pop
    def top(self) -> int:
        # top_element = max(self.stack)
        top_element = self.stack[-1]
        return top_element
    def getMin(self) -> int:
        min_element = min(self.stack)
        return min_element
        # return self.stackMin[-1]
