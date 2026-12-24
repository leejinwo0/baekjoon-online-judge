import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))

p1 = [1] * N
p2 = [1] * N

for i in range(1, N):
    for j in range(i):
        if A[i] > A[j]:
            p1[i] = max(p1[i], p1[j] + 1)

for i in range(N - 1, -1, -1):
    for j in range(N - 1, i, -1):
        if A[i] > A[j]:
            p2[i] = max(p2[i], p2[j] + 1)

res = 0
for i in range(N):
    res = max(res, p1[i] + p2[i] - 1)

print(res)