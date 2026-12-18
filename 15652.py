import sys
input = sys.stdin.readline

N, M = map(int, input().split())
p = []

def dfs(start):
    if len(p) == M:
        print(*p)
        return

    for i in range(start, N + 1):
        p.append(i)
        dfs(i)
        p.pop()

dfs(1)