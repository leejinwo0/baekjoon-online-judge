import sys
input = sys.stdin.readline

N = int(input())
p = [[0] * 10 for _ in range(N + 1)]

p[1][0] = 0
for i in range(1, 10):
    p[1][i] = 1

for i in range(2, N + 1):
    for j in range(10):
        if j == 0:
            p[i][0] = p[i - 1][1]
        elif j == 9:
            p[i][9] = p[i - 1][8]
        else:
            p[i][j] = p[i - 1][j - 1] + p[i - 1][j + 1]

print(sum(p[N]) % 1000000000)