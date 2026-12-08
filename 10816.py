import sys
input = sys.stdin.readline

N = int(input())
N_list = list(map(int, input().split()))

M = int(input())
M_list = list(map(int, input().split()))

count_dict = {}

for num in N_list:
    if num in count_dict:
        count_dict[num] += 1
    else:
        count_dict[num] = 1

for m in M_list:
    if m in count_dict:
        print(count_dict[m], end=' ')
    else:
        print(0, end=' ')