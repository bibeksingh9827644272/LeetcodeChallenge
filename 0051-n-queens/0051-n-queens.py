
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        ans = []
        board = [["."] * n for _ in range(n)]

        col = [False] * n
        diag1 = [False] * (2 * n - 1)
        diag2 = [False] * (2 * n - 1)

        def solve(row):
            if row == n:
                ans.append(["".join(r) for r in board])
                return

            for c in range(n):
                d1 = row - c + n - 1
                d2 = row + c

                if col[c] or diag1[d1] or diag2[d2]:
                    continue

                board[row][c] = "Q"
                col[c] = diag1[d1] = diag2[d2] = True

                solve(row + 1)

                board[row][c] = "."
                col[c] = diag1[d1] = diag2[d2] = False

        solve(0)
        return ans
