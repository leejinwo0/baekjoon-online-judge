import sys
input = sys.stdin.readline

N, M = map(int, input().split())
N_list = []

for i in range(N):
    word = input().rstrip()
    if len(word) >= M:
        N_list.append(word)

cnt = {}
for n in N_list:
    if n in cnt:
        cnt[n] += 1
    else:
        cnt[n] = 1

p = list(cnt.keys())
p.sort(key=lambda x: (-cnt[x], -len(x), x))

for word in p:
    print(word)