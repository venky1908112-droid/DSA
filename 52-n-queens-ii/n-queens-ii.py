class Solution:
    def totalNQueens(self, n: int) -> int:
        board = [['.'] * n for _ in range(n)]
        res = 0

        def isvalid(row, col):
            left = col - 1
            right = col + 1
            for i in range(row - 1, -1, -1):
                if board[i][col] == 'Q':
                    return False
                if left >= 0 and board[i][left] == 'Q':
                    return False
                if right < n and board[i][right] == 'Q':
                    return False
                left -= 1
                right += 1

            return True

        def solve(row):
            nonlocal res
            if row == n:
                res += 1
                return 
            for col in range(n):
                if isvalid(row, col):
                    board[row][col] = 'Q'
                    solve(row + 1)
                    board[row][col] = '.'

        solve(0)
        return res