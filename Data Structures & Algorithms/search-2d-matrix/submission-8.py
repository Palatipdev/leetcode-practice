class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary searching the group

        
        low = 0
        hi = len(matrix) - 1

        while low <= hi: 
            mid = int((low + hi) / 2)


            if target <= matrix[mid][-1] and target >= matrix[mid][0]:
                candLow = 0
                candHi = len(matrix[mid]) - 1

                # [12 20 30]
                while candLow <= candHi:
                    candMid = int((candLow + candHi) / 2) 
                    if matrix[mid][candMid] == target:
                        return True
                    elif matrix[mid][candMid] < target:
                        candLow = candMid + 1
                    else:
                        candHi = candMid - 1
                return False
                
            elif target > matrix[mid][-1]:
                low = mid + 1
            else:
                hi = mid - 1

        return False