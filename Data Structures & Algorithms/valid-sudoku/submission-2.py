class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        def get_square(i: int, j: int) -> int:
            return (i // 3) * 3 + j // 3
        
        sq, col, row = [defaultdict(bool) for _ in range(9)], [defaultdict(bool) for _ in range(9)], [defaultdict(bool) for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    continue
                
                cur = ord(board[i][j])
                if row[i][cur] or col[j][cur] or sq[get_square(i, j)][cur]:
                    return False
                row[i][cur] = 1
                col[j][cur] = 1
                sq[get_square(i, j)][cur] = 1

        return True