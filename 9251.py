import sys
input = sys.stdin.readline

A = input().strip()
B = input().strip()

p = [[0] * (len(B) + 1) for _ in range(len(A) + 1)]

for i in range(1, len(A) + 1):
    for j in range(1, len(B) + 1):
        if A[i - 1] == B[j - 1]:
            p[i][j] = p[i - 1][j - 1] + 1
        else:
            p[i][j] = max(p[i - 1][j], p[i][j - 1])

print(p[-1][-1])