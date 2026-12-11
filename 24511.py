import sys
from collections import deque

input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
M = int(input())
C = list(map(int, input().split()))

q = deque()
p = []

for i in range(N):
    if A[i] == 0:
        q.append(B[i])

for num in C:
    q.appendleft(num)
    p.append(q.pop())

print(*p)