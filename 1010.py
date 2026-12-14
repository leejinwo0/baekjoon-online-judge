import sys
import math
input = sys.stdin.readline

T = int(input())

for i in range(T):
    N, M = map(int, input().split())
    result = 1

    for j in range(N):
        result *= M
        M -= 1

    print(result // math.factorial(N))