import sys
input = sys.stdin.readline

T = int(input())

for i in range(T):
    ps = input().strip()
    stack = []

    for p in ps:
        if p == '(':
            stack.append(p)
        elif p == ')':
            if not stack:
                print("NO")
                break
            stack.pop()
    else:
        if len(stack) == 0:
            print("YES")
        else:
            print("NO")