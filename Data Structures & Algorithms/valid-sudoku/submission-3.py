class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        def get_square(i: int, j: int) -> int:
            return (i // 3) * 3 + j // 3
        
        sq = [set() for _ in range(9)]
        col = [set() for _ in range(9)]
        row = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue
                
                s_idx = get_square(i, j)
                if val in row[i] or val in col[j] or val in sq[s_idx]:
                    return False
                
                row[i].add(val)
                col[j].add(val)
                sq[s_idx].add(val)

        return True