import sys
input = sys.stdin.readline

S = input().rstrip()
q = int(input())

p = [[0] * 26 for i in range(len(S))]

for i in range(len(S)):
    if i > 0:
        p[i] = p[i - 1][:]
    p[i][ord(S[i]) - 97] += 1

for i in range(q):
    a, l, r = input().split()
    l, r = int(l), int(r)
    idx = ord(a) - 97

    if l == 0:
        print(p[r][idx])
    else:
        print(p[r][idx] - p[l - 1][idx])