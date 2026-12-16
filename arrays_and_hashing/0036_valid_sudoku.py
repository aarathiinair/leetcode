class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for row in board:
            seen=set()
            for value in row:
                if value==".":
                    continue
                elif value in seen:
                    return False
                seen.add(value)

        for c in range(9):
            seen=set()
            for r in range(9):
                value=board[r][c]
                if value==".":
                    continue
                elif value in seen:
                    return False
                seen.add(value)
        
        for box_r in range(0,9,3):
            for box_c in range(0,9,3):
                seen=set()
                for i in range(3):
                    for j in range(3):
                        value=board[box_r+i][box_c+j]
                        if value==".":
                            continue
                        elif value in seen:
                            return False
                        seen.add(value)

        return True


        