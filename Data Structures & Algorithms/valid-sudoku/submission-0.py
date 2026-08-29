class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        filas = {i: set() for i in range(len(board))}
        columnas = {i: set() for i in range(len(board[0]))}
        cajas = {i: set() for i in range(9)}
    
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] in filas.get(i, set()) or board[i][j] in columnas.get(j, set()) or board[i][j] in cajas.get((i // 3) * 3 + (j // 3), set()): 
                    return False
                if board[i][j] != '.':
                    filas.get(i,set()).add(board[i][j])
                    columnas.get(j,set()).add(board[i][j])
                    cajas.get((i // 3) * 3 + (j // 3), set()).add(board[i][j])

        
            
        return True