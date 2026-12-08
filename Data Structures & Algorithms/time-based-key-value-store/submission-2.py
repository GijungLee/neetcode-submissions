class TimeMap:

    def __init__(self):
        self.dic = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dic:
            self.dic[key] = []
        self.dic[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dic:
            return ""
        l, r = 0, len(self.dic[key]) - 1
        res = ""
        while l <= r:
            mid = (l+r)//2

            if self.dic[key][mid][1] <= timestamp:
                res = self.dic[key][mid][0]
                l = mid + 1
            else:
                r = mid - 1
        return res
    
