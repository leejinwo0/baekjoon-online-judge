import sys
input = sys.stdin.readline

N = int(input())
v1 = [0] * N
v2 = [0] * (2 * N)
v3 = [0] * (2 * N)
cnt = 0

def dfs(r):
    global cnt
    if r == N:
        cnt += 1
        return

    for c in range(N):
        if not v1[c] and not v2[r + c] and not v3[r - c + N]:
            v1[c] = v2[r + c] = v3[r - c + N] = 1
            dfs(r + 1)
            v1[c] = v2[r + c] = v3[r - c + N] = 0

dfs(0)
print(cnt)