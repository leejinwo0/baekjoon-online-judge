import sys
input = sys.stdin.readline

M, N = map(int, input().split())
M_list = []
poketmon_dict = {}

for m in range(M):
    poketmon = input().strip()
    M_list.append(poketmon)
    poketmon_dict[poketmon] = m + 1

for n in range(N):
    words = input().strip()
    if words.isdigit():
        print(M_list[int(words) - 1])
    else:
        print(poketmon_dict[words])