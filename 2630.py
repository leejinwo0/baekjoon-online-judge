import sys
input = sys.stdin.readline

N = int(input())
A = [list(map(int, input().split())) for i in range(N)]

w = 0
b = 0 

def f(x, y, n):
    global w, b
    c = A[x][y]

    for i in range(x, x + n):
        for j in range(y, y + n):
            if A[i][j] != c:
                h = n // 2
                f(x, y, h)
                f(x, y + h, h)
                f(x + h, y, h)
                f(x + h, y + h, h)
                return
    if c == 0:
        w += 1
    else:
        b += 1

f(0, 0, N)
print(w)
print(b)