import sys
input = sys.stdin.readline

M = int(input())
N = int(input())
factor = []

for i in range(M, N + 1):
    if i < 2:
        continue
    else:
        for j in range(2, i):
            if i % j == 0:
                break
        else:
            factor.append(i)

if len(factor) == 0:
    print(-1)
else:
    print(sum(factor))
    print(min(factor))