import sys
input = sys.stdin.readline

board = [list(map(int, input().split())) for _ in range(9)]
p = []

for r in range(9):
    for c in range(9):
        if board[r][c] == 0:
            p.append((r, c))

def check(r, c, n):
    for i in range(9):
        if board[r][i] == n or board[i][c] == n:
            return False

    sr = (r // 3) * 3
    sc = (c // 3) * 3
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            if board[i][j] == n:
                return False

    return True

def dfs(idx):
    if idx == len(p):
        for row in board:
            print(*row)
        sys.exit()

    r, c = p[idx]
    for n in range(1, 10):
        if check(r, c, n):
            board[r][c] = n
            dfs(idx + 1)
            board[r][c] = 0

dfs(0)