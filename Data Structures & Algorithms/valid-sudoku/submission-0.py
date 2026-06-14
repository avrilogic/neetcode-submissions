class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # idea (simple)
        #validate evry row, col, box
        # row
        for row in range(9):
            cache = [False]*10
            for col in range(9):
                num = board[row][col]
                if(num == '.'):
                    continue
                num = int(num)
                if(cache[num]):
                    return False
                cache[num] = True
        # cols
        for col in range(9):
            cache = [False]*10
            for row in range(9):
                num = board[row][col]
                if(num == '.'):
                    continue
                num = int(num)
                if(cache[num]):
                    return False
                cache[num] = True
        # boxes
        for nth_box in range(9):
            box_col = nth_box % 3
            box_row = nth_box // 3
            cache = [False]*10
            for sub_row in range(3):
                for sub_col in range(3):
                    char = board[box_row*3 + sub_row][box_col*3 + sub_col]
                    if(char =='.'):
                        continue
                    num = int(char)
                    if(cache[num]):
                        return False
                    cache[num] = True
        return True

            
