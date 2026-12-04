import sys
input = sys.stdin.readline

N, M = map(int, input().split())
cards = list(map(int, input().split()))[:N]
best = 0


for i in range(N-2):
    for j in range(i+1, N-1):
        for k in range(j+1, N):
            current = cards[i] + cards[j] + cards[k]

            if current <= M:
                best = max(best, current)

print(best)