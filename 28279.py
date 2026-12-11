import sys
from collections import deque

input = sys.stdin.readline
q = deque()
N = int(input())

for i in range(N):
    cmd = input().split()
    n = cmd[0]

    if n == "1":
        q.appendleft(cmd[1])
    elif n == "2":
        q.append(cmd[1])
    elif n == "3":
        if len(q) > 0:
            num = q.popleft()
            print(num)
        else:
            print(-1)
    elif n == "4":
        if len(q) > 0:
            num = q.pop()
            print(num)
        else:
            print(-1)
    elif n == "5":
        print(len(q))
    elif n == "6":
        if len(q) > 0:
            print(0)
        else:
            print(1)
    elif n == "7":
        if len(q) > 0:
            print(q[0])
        else:
            print(-1)
    elif n == "8":
        if len(q) > 0:
            print(q[-1])
        else:
            print(-1)