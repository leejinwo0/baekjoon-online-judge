import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
add, sub, mul, div = map(int, input().split())

max_v = -int(1e9)
min_v = int(1e9)

def dfs(idx, res, add, sub, mul, div):
    global max_v, min_v
    if idx == N:
        max_v = max(max_v, res)
        min_v = min(min_v, res)
        return

    if add > 0:
        dfs(idx + 1, res + A[idx], add - 1, sub, mul, div)
    if sub > 0:
        dfs(idx + 1, res - A[idx], add, sub - 1, mul, div)
    if mul > 0:
        dfs(idx + 1, res * A[idx], add, sub, mul - 1, div)
    if div > 0:
        dfs(idx + 1, int(res / A[idx]), add, sub, mul, div - 1)

dfs(1, A[0], add, sub, mul, div)
print(max_v)
print(min_v)