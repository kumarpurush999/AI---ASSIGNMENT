
n = 4
board = [-1] * n
count = 0

def isSafe(row, col):
    for i in range(row):
        if board[i] == col:
            return False

        if abs(board[i] - col) == abs(i - row):
            return False

    return True

def display():
    global count
    count += 1

    print("\nSolution", count)

    for i in range(n):
        for j in range(n):
            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

def solve(row):
    if row == n:
        display()
        return

    for col in range(n):
        if isSafe(row, col):
            board[row] = col
            solve(row + 1)
            board[row] = -1

solve(0)

print("\nTotal solutions =", count)
