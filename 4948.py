import sys
input = sys.stdin.readline

n_list = []
while True:
    n = int(input())
    if n == 0:
        break
    n_list.append(n)

m = max(n_list) * 2
p = [True] * (m + 1)
p[0] = False
p[1] = False

for i in range(2, int(m ** 0.5) + 1):
    if p[i]:
        for j in range(i * i, m + 1, i):
            p[j] = False

for n in n_list:
    cnt = 0
    for i in range(n + 1, 2 * n + 1):
        if p[i]:
            cnt += 1
    print(cnt)