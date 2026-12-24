import sys
input = sys.stdin.readline

N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]
A.sort()

p = [1] * N

for i in range(1, N):
    for j in range(i):
        if A[i][1] > A[j][1]:
            p[i] = max(p[i], p[j] + 1)

print(N - max(p))