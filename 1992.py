import sys
input = sys.stdin.readline

N = int(input())
A = [input().rstrip() for i in range(N)]

def f(x, y, n):
    c = A[x][y]

    for i in range(x, x + n):
        for j in range(y, y + n):
            if A[i][j] != c:
                h = n // 2
                print('(', end='')
                f(x, y, h)
                f(x, y + h, h)
                f(x + h, y, h)
                f(x + h, y + h, h)
                print(')', end='')
                return

    print(c, end='')

f(0, 0, N)