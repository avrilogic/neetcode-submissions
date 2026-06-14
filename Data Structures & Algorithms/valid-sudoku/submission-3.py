class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # idea (simple)
        #validate evry row, col, box
        # row

        # step 2: optimization: combine loops, skip conversion with sets
        rows_cache = [set() for _ in range(9)]
        cols_cache = [set() for _ in range(9)]
        box_cache = [set() for _ in range(9)]
        for row in range(9):
            for col in range(9):
                char = board[row][col]
                if(char == '.'):
                    continue
                
                # box index -> nth col // 3 and nth row //3 * 3
                box = col // 3 + (row // 3) * 3
                
                # check if element exits somewhere
                if char in rows_cache[row] or char in cols_cache[col] or char in box_cache[box]:
                    return False

                rows_cache[row].add(char)
                cols_cache[col].add(char)
                box_cache[box].add(char)

        return True
