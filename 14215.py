import sys
input = sys.stdin.readline

sticks = list(map(int, input().split()))
sticks.sort()

if sticks[0] + sticks[1] > sticks[2]:
    print(sum(sticks))
else:
    max_longest = sticks[0] + sticks[1] - 1
    print(sticks[0] + sticks[1] + max_longest)