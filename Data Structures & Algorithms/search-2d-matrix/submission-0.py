class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1

        while left <= right:
            mid = (left + right) // 2
            if matrix[mid][0] <= target:
                if matrix[mid][-1] >= target:
                    break              
                else:
                    left = mid + 1
            else:
                right = mid - 1

        if left > right:
            return False

        l = 0 
        r = len(matrix[mid]) - 1
        while l <= r:
            middle = (l + r) // 2
            if matrix[mid][middle] == target:
                return True
            elif matrix[mid][middle] > target:
                r = middle - 1
            else:
                l = middle + 1
        return False


