import sys
input = sys.stdin.readline

T = int(input())
n_list = []

for i in range(T):
    n = int(input())
    n_list.append(n)

m = max(n_list)
p = [True] * (m + 1)
p[0] = False
p[1] = False

for i in range(2, int(m ** 0.5) + 1):
    if p[i]:
        for j in range(i * i, m + 1, i):
            p[j] = False

for n in n_list:
    cnt = 0
    for i in range(2, n // 2 + 1):
        if p[i] and p[n - i]:
            cnt += 1
    print(cnt)