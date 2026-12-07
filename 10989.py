import sys
input = sys.stdin.readline

N = int(input())
cnt = [0] * 10001

for i in range(N):
    cnt[int(input())] += 1

for j in range(1, 10001):
    if cnt[j] != 0:
        for k in range(cnt[j]):
            print(j)