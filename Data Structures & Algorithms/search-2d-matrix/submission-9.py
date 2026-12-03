class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        mTop = 0
        mBottom = len(matrix) - 1
        nL = 0
        nR = len(matrix[0]) - 1
        row = 0

        while mTop <= mBottom:
            mid = (mTop + mBottom) // 2
            
            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                row = mid
                break
            elif target < matrix[mid][0]:
                mBottom = mid - 1
            elif target > matrix[mid][-1]:
                mTop = mid + 1

        if not (mTop <= mBottom):
            return False

        while nL <= nR:
            mid = (nL + nR) // 2
            if target == matrix[row][mid]:
                return True
            elif matrix[row][mid] < target:
                nL = mid + 1
            elif matrix[row][mid] > target:
                nR = mid - 1

        return False