class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k1 = 1
        k2 = max(piles)
        res = max(piles)
        while k1 <= k2:
            mid = (k1+k2) // 2
            # print(mid)
            t = 0
            for b in piles:
                # while b > 0:
                    # t += 1
                    # b -= mid
                t += (b + mid - 1) // mid
                # t += math.ceil(b/mid)
            # print(t)
            if t <= h:
                res = min(res, mid)
                k2 = mid-1
            else:
                k1 = mid+1
                # res = mid
                # res = min(res, mid)
        return res