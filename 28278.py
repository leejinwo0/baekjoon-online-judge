import sys
input = sys.stdin.readline

stack = []

N = int(input())

for i in range(N):
    cmd = list(map(int, input().split()))
    n = cmd[0]

    if n == 1:
        stack.append(cmd[1])
    elif n == 2:
        if len(stack) > 0:
            num = stack.pop()
            print(num)
        else:
            print(-1)
    elif n == 3:
        print(len(stack))
    elif n == 4:
        if len(stack) > 0:
            print(0)
        else:
            print(1)
    elif n == 5:
        if len(stack) > 0:
            print(stack[-1])
        else:
            print(-1)