import sys

input = sys.stdin.readline

N, M = map(int, input().split())
p = []

def dfs():
    if len(p) == M:
        print(*p)
        return
    
    for i in range(1, N + 1):
            p.append(i)
            dfs()
            p.pop()

dfs()