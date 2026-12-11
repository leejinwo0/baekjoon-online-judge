import sys
from collections import deque

input = sys.stdin.readline

N = int(input())
num = list(map(int, input().split()))

q = deque(enumerate(num, start=1))
p = []

while q:
    i, move = q.popleft()
    p.append(i)

    if not q:
        break

    if move > 0:
        for n in range(move - 1):
            q.append(q.popleft())
    else:
        for m in range(abs(move)):
            q.appendleft(q.pop())

print(*p)