import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
A = [input().rstrip() for i in range(N)]

p = [[0] * (M + 1) for i in range(N + 1)]

for i in range(1, N + 1):
    for j in range(1, M + 1):
        if (i + j) % 2 == 0:
            val = 0 if A[i - 1][j - 1] == 'W' else 1
        else:
            val = 0 if A[i - 1][j - 1] == 'B' else 1
        p[i][j] = p[i - 1][j] + p[i][j - 1] - p[i - 1][j - 1] + val

m = K * K
for i in range(K, N + 1):
    for j in range(K, M + 1):
        cnt = p[i][j] - p[i - K][j] - p[i][j - K] + p[i - K][j - K]
        m = min(m, cnt, K * K - cnt)

print(m)