import sys
input = sys.stdin.readline

N = int(input())
A = [list(map(int, input().split())) for i in range(N)]

A.sort(key=lambda x: (x[1], x[0]))

cnt = 0
end = 0


for s, e in A:
    if s >= end:
        cnt += 1
        end = e

print(cnt)