import sys
input = sys.stdin.readline

N = int(input())
M = list(map(int, input().split()))[:N]
count = 0

for i in M:
    if i < 2:
        continue

    for j in range(2, i):
        if i % j == 0:
            break
    else:
        count += 1

print(count)