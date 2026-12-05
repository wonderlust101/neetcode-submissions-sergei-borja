class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowHash = defaultdict(list)
        colHash = defaultdict(list)
        squHash = defaultdict(list)

        for row in range(9):
            for col in range(9):
                value = board[row][col]

                if value == ".":
                    continue
                
                squ = (row // 3, col // 3)

                if value in rowHash[row] or value in colHash[col] or value in squHash[squ]:
                    return False
                
                rowHash[row].append(value)
                colHash[col].append(value)
                squHash[squ].append(value)
        
        return True