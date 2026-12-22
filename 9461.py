import sys
input = sys.stdin.readline

p = [0] * 101
p[1] = p[2] = p[3] = 1

for i in range(4, 101):
    p[i] = p[i - 2] + p[i - 3]

T = int(input())
for _ in range(T):
    n = int(input())
    print(p[n])