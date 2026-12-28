import sys

input = sys.stdin.readline

N, M = map(int, input().split())
nums = list(map(int, input().split()))

p = [0] * (N + 1)
for a in range(1, N + 1):
    p[a] = p[a - 1] + nums[a - 1]
    
for b in range(M):
    i, j = map(int, input().split())
    print(p[j] - p[i - 1])