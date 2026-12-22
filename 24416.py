import sys
input = sys.stdin.readline

n = int(input())

p = [0] * (n + 1)
p[1] = p[2] = 1
cnt = 0

for i in range(3, n + 1):
    p[i] = p[i - 1] + p[i - 2]
    cnt += 1

print(p[n], cnt)