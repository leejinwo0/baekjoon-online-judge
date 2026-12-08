import sys
input = sys.stdin.readline

N, M = map(int, input().split())
N_set = set()
M_list = []
cnt = 0

for n in range(N):
    words = input().strip()
    N_set.add(words)

for m in range(M):
    words = input().strip()
    M_list.append(words)

for i in range(M):
    if M_list[i] in N_set:
        cnt += 1

print(cnt)