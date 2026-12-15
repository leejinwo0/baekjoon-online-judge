import sys
input = sys.stdin.readline

def cantor(n):
    if n == 0:
        return "-"
    s = cantor(n - 1)
    return s + " " * (3 ** (n - 1)) + s

while True:
    line = input().strip()
    if not line:
        break
    N = int(line)
    print(cantor(N))