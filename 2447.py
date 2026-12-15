import sys
input = sys.stdin.readline

def star(n):
    if n == 1:
        return ["*"]

    s = star(n // 3)
    p = []

    for line in s:
        p.append(line * 3)
    for line in s:
        p.append(line + " " * (n // 3) + line)
    for line in s:
        p.append(line * 3)

    return p

N = int(input())
print("\n".join(star(N)))