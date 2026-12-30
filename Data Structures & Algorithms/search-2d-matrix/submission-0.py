class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary search on list size m*n
        # we need a function that converts i to 2d coordinates

        def get_2d(i):
            m = i // len(matrix[0])
            n = ((i+1) % len(matrix[0])) - 1
            return (m,n)

        l = 0
        r = ( len(matrix) * len(matrix[0]) ) - 1

        while (l <= r):
            mid = (l+r) // 2

            m,n = get_2d(mid)

            if matrix[m][n] == target:
                return True
            elif matrix[m][n] > target:
                r = mid - 1
                continue
            else:
                l = mid + 1
                continue
        
        return False
