import sys
input = sys.stdin.readline

N = int(input())
N_list = []

for i in range(N):
    xy = list(map(int, input().split()))
    N_list.append(xy)

N_list.sort()

for j in range(N):
    print(*N_list[j])