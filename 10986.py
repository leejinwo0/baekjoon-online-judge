import sys
input = sys.stdin.readline

N, M = map(int, input().split())
A = list(map(int, input().split()))

cnt = [0] * M
s = 0

for i in range(N):
    s += A[i]
    cnt[s % M] += 1

p = cnt[0]

for c in cnt:
    p += c * (c - 1) // 2

print(p)