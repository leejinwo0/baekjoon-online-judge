import sys

input = sys.stdin.readline

n = int(input())
p = [list(map(int, input().split())) for _ in range(n)]

for r in range(1, n):
    for c in range(r + 1):
        if c == 0:
            p[r][c] += p[r - 1][0]
        elif c == r:
            p[r][c] += p[r - 1][c - 1]
        else:
            p[r][c] += max(p[r - 1][c - 1], p[r - 1][c])

print(max(p[n - 1]))