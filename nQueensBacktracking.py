def n_queens(n):
    cols = set()
    pos_diagonals = set()
    neg_diagonals = set()

    solutions = []
    board = [["0"] * n for _ in range(n)]

    def backtrack(row):
        if row == n:
            solutions.append([" ".join(r) for r in board])
            return

        for col in range(n):
            if col in cols or (row + col) in pos_diagonals or (row - col) in neg_diagonals:
                continue

            cols.add(col)
            pos_diagonals.add(row + col)
            neg_diagonals.add(row - col)
            board[row][col] = "1"

            backtrack(row + 1)

            cols.remove(col)
            pos_diagonals.remove(row + col)
            neg_diagonals.remove(row - col)
            board[row][col] = "0"

    backtrack(0)

    for idx, sol in enumerate(solutions, start=1):
        print(f"Solution {idx}:")
        for row in sol:
            print(row)
        print()

if __name__ == "__main__":
    n = 4
    n_queens(n)
