class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # split into 3 checks
            # within 3x3 checks 1-9   -  duplicate check & range check
            # whole row check 1-9   -   
            # whole col check 1-9
        def checkRow(row):
            seen = set()
            for num in row:
                if num == ".":
                    continue
                if num in seen:
                    return False
                seen.add(num)
            print("CheckRow: pass")
            return True

        def checkCol(idx):
            col = set()

            for row in board:
                if row[idx] in col:
                    print("CheckCol: fail")
                    return False
                if row[idx] != ".":
                    col.add(row[idx])
            print("CheckCol: pass")
            return True

        def check3x3(board3x3):
            # takes a 3x3 board as parameter then recurse through the rest.
            boardSet = set()
            for row in board3x3:
                for num in row:
                    if num == ".":
                        continue

                    if num in boardSet:
                        return False
                    boardSet.add(num)
            return True

        for i in range (0,len(board)):
            if not checkCol(i) or not checkRow(board[i]):
                return False
            
            

            # 0-2  3-5 6-8
        for row in range (0,9,3):
            for col in range(0,9,3):
                threeRows = board[row:row+3]
                tempBoard = [r[col:col+3] for r in threeRows]
                if not check3x3(tempBoard):
                    return False

        return True
