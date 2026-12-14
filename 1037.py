import sys

input = sys.stdin.readline

N = int(input())
M = list(map(int, input().split()))[:N]

M.sort()
result = M[0] * M[-1]

print(result)