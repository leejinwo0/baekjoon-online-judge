import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = [[0, 0]] + [list(map(int, input().split())) for _ in range(N)]
p = [[0] * (K + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    wt, val = A[i]
    for w in range(1, K + 1):
        if w < wt:
            p[i][w] = p[i - 1][w]
        else:
            p[i][w] = max(p[i - 1][w], p[i - 1][w - wt] + val)

print(p[N][K])