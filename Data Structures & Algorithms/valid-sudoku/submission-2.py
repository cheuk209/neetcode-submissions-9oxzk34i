from collections import defaultdict
from math import ceil
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m = len(board)
        n = len(board[0])
        row_set = defaultdict(set)
        col_set = defaultdict(set)
        subbox_set = defaultdict(set)
        for row in range(m):
            for col in range(n):
                current_val = board[row][col]
                if current_val == ".":
                    continue
                if current_val in row_set[row]:
                    return False
                if current_val in col_set[col]:
                    return False
                subbox_dimension = (row // 3, col // 3)
                if current_val in subbox_set[subbox_dimension]:
                    return False

                row_set[row].add(current_val)
                col_set[col].add(current_val)
                subbox_set[subbox_dimension].add(current_val)

        return True
