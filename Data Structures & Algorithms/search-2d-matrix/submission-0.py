class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary searching the group

        
        low = 0
        hi = len(matrix) - 1

        while low <= hi: 
            mid = int((low + hi) / 2)
            print (low, mid, hi)
            print (matrix[mid][-1] , target, matrix[mid][0])

            if target <= matrix[mid][-1] and target >= matrix[mid][0]:
                for num in matrix[mid]:
                    if num == target:
                        return True
                return False
                
            elif target > matrix[mid][-1]:
                low = mid + 1
            else:
                hi = mid - 1

        return False