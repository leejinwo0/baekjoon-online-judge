import sys
input = sys.stdin.readline

N = int(input())
S = [list(map(int, input().split())) for _ in range(N)]
v = [False] * N
res = int(1e9)

def dfs(idx, cnt):
    global res
    if cnt == N // 2:
        s_sum, l_sum = 0, 0
        for i in range(N):
            for j in range(N):
                if v[i] and v[j]:
                    s_sum += S[i][j]
                elif not v[i] and not v[j]:
                    l_sum += S[i][j]
        res = min(res, abs(s_sum - l_sum))
        if res == 0:
            print(0)
            sys.exit()
        return

    for i in range(idx, N):
        if not v[i]:
            v[i] = True
            dfs(i + 1, cnt + 1)
            v[i] = False

v[0] = True
dfs(1, 1)
print(res)