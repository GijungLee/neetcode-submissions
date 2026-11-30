class MinStack:

    def __init__(self):
        self.stack = []
        self.stackMin = []

    def push(self, val: int) -> None:
        # self.stack.append(val)
        # if not self.stackMin:
        #     self.stackMin.append(val)
        # elif self.stackMin[-1] < self.stack[-1]:
        #     self.stackMin.append(self.stackMin[-1])
        # else: self.stackMin.append(val)
        self.stack.append(val)
        val = min(val, self.stackMin[-1] if self.stackMin else val)
        self.stackMin.append(val)

    def pop(self) -> None:
        # stack_pop = self.stack[-1]
        # self.stack = self.stack[:-1]
        # self.stackMin = self.stack[:-1]
        self.stack.pop()
        self.stackMin.pop()

    def top(self) -> int:
        top_element = self.stack[-1]
        return top_element

    def getMin(self) -> int:
        return self.stackMin[-1]
