import sys
input = sys.stdin.readline

N = int(input())
A = [list(map(int, input().split())) for i in range(N)]

cnt = [0, 0, 0]

def f(x, y, n):
    c = A[x][y]

    for i in range(x, x + n):
        for j in range(y, y + n):
            if A[i][j] != c:
                h = n // 3
                for a in range(3):
                    for b in range(3):
                        f(x + a * h, y + b * h, h)
                return

    cnt[c + 1] += 1

f(0, 0, N)
print(cnt[0])
print(cnt[1])
print(cnt[2])