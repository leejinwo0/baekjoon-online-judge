import sys
input = sys.stdin.readline

n = int(input())

p = [0] * (n + 2)
p[1] = 1
p[2] = 2

for i in range(3, n + 1):
    p[i] = (p[i - 1] + p[i - 2]) % 15746

print(p[n])