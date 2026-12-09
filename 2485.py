import sys
import math
input = sys.stdin.readline

N = int(input())
N_list = []

for i in range(N):
    t = int(input())
    N_list.append(t)

gaps = []
for i in range(N - 1):
    gaps.append(N_list[i + 1] - N_list[i])

g = math.gcd(*gaps)

cnt = 0
for gap in gaps:
    cnt += (gap // g) - 1

print(cnt)