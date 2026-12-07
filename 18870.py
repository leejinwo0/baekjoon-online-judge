import sys
input = sys.stdin.readline

N = int(input())
N_list = list(map(int, input().split()))[:N]

sort_list = list(set(N_list))
sort_list.sort()

rank = {}
for i in range(len(sort_list)):
    rank[sort_list[i]] = i

for j in N_list:
    print(rank[j], end=' ')