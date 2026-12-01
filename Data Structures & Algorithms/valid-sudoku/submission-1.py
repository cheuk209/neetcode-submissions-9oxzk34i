from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m = len(board)
        n = len(board[0])
        r_hashmap = defaultdict(set)
        c_hashmap = defaultdict(set)
        box_hashmap = defaultdict(set)
        for row in range(m):
            for col in range(n):
                if board[row][col] == ".":
                    continue
                if board[row][col] in r_hashmap[row]:
                    print("error", f"({row},{col})")
                    return False
                if board[row][col] in c_hashmap[col]:
                    print("error", f"({row},{col})")
                    return False
                box_row = row // 3
                box_col = col // 3
                if board[row][col] in box_hashmap[(box_row, box_col)]:
                    return False
                box_hashmap[(box_row, box_col)].add(board[row][col])
                r_hashmap[row].add(board[row][col])
                c_hashmap[col].add(board[row][col])

        return True

            