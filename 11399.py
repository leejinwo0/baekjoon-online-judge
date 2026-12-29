import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))

A.sort()

s = 0
p = 0 

for i in range(N):
    s += A[i]
    p += s 

print(p)