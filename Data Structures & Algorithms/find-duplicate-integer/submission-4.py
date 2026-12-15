class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = set()
        for num in nums:
            # seen.add(num)
            # print(seen)
            if num in seen:
                # print(seen)
                return num
            seen.add(num)
            # print(seen)
        return -1