class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        #brute force check the visited list then iterate

        visited = set()
        def recurseBoard(row,col,idx,currWord):
            if row > len(board) - 1 or  row < 0 or col > len(board[0]) - 1 or col < 0 or (row,col) in visited:
                return 
            
            if board[row][col] == word[idx]:
                visited.add((row,col))
                currWord += word[idx]
                idx += 1
                if currWord == word:
                    return True
                if recurseBoard(row-1,col,idx,currWord):
                    return True
                if recurseBoard(row+1,col,idx,currWord):
                    return True
                if recurseBoard(row,col-1,idx,currWord):
                    return True
                if recurseBoard(row,col+1,idx,currWord):
                    return True
                
                visited.remove((row,col))
            


        for i in range(0,len(board)):
            for j in range(0,len(board[0])):
                if board[i][j] == word[0]:
                    if recurseBoard(i,j,0,""):
                        return True

        return False