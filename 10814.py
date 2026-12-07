import sys
input = sys.stdin.readline

N = int(input())
N_list = []

for i in range(N):
    age, name = input().split()
    N_list.append([int(age), name])

N_list.sort(key=lambda x: x[0])

for j in N_list:
    print(*j)