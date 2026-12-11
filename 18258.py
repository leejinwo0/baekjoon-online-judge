import sys
from collections import deque

input = sys.stdin.readline
q = deque()
N = int(input())

for i in range(N):
    cmd = input().split()
    n = cmd[0]

    if n == "push":
        q.append(cmd[1])
    elif n == "pop":
        if len(q) > 0:
            num = q.popleft()
            print(num)
        else:
            print(-1)
    elif n == "size":
        print(len(q))
    elif n == "empty":
        if len(q) > 0:
            print(0)
        else:
            print(1)
    elif n == "front":
        if len(q) > 0:
            print(q[0])
        else:
            print(-1)
    elif n == "back":
        if len(q) > 0:
            print(q[-1])
        else:
            print(-1)