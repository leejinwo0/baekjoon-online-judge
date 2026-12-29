import sys
input = sys.stdin.readline

N = int(input())
D = list(map(int, input().split()))
C = list(map(int, input().split()))

m = C[0]
p = 0

for i in range(N - 1):
    if C[i] < m:
        m = C[i]
    p += m * D[i]

print(p)