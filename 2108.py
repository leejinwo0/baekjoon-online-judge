import sys
input = sys.stdin.readline

N = int(input())
N_list = []

for i in range(N):
    M = int(input())
    N_list.append(M)

N_list.sort()

print(int(round(sum(N_list) / N)))

print(N_list[N // 2])

cnt = {}
for n in N_list:
    if n in cnt:
        cnt[n] += 1
    else:
        cnt[n] = 1

max_cnt = max(cnt.values())
p = []

for n in cnt:
    if cnt[n] == max_cnt:
        p.append(n)

if len(p) > 1:
    print(p[1])
else:
    print(p[0])

print(N_list[-1] - N_list[0])