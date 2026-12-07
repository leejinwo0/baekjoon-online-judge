import sys
input = sys.stdin.readline

N = int(input())
N_list = set()

for i in range(N):
    word = input().strip()
    N_list.add(word)

N_list = list(N_list)
N_list.sort(key=lambda x: (len(x), x))

for j in N_list:
    print(j)