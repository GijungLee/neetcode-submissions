class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        res = max(nums) + 1
        while l <= r:
            # if nums[l] < nums[r]:
            #     res = min(res, nums[l])
            #     break
            mid = (l + r) // 2
            # print(mid)
            if nums[mid] >= nums[r]:
                res = min(res, nums[r])
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid - 1
            res = min(res, nums[mid])
        return res