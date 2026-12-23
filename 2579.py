import sys

input = sys.stdin.readline

n = int(input())
A = [0] * 301
p = [0] * 301

for i in range(1, n + 1):
    A[i] = int(input())

p[1] = A[1]
p[2] = A[1] + A[2]
p[3] = max(A[1] + A[3], A[2] + A[3])

for i in range(4, n + 1):
    p[i] = max(p[i - 2] + A[i], p[i - 3] + A[i - 1] + A[i])

print(p[n])