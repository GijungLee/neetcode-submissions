class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        res = 0

        for i, p in enumerate(position):
            time = (target - p) / speed[i]
            stack.append([p, time])

        stack.sort()

        r = len(stack) - 1
        l = r - 1

        while l >= 0:
            if stack[r][1] < stack[l][1]:
                res += 1
                r = l
                l = r - 1

            else:
                l -= 1

        res += 1
        return res