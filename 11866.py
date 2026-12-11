import sys
from collections import deque

input = sys.stdin.readline

N, K = map(int, input().split())
q = deque(range(1, N + 1))
p = []

while q:
    for i in range(K - 1):
        q.append(q.popleft())
    p.append(q.popleft())

print("<" + ", ".join(map(str, p)) + ">")