class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        h = {")":"(",
            "]":"[",
            "}":"{"}
        for c in s:
            # if c not in h:
            #     stack.append(c)
            if stack and c in h:
                if stack[-1] == h[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False