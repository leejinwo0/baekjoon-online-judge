import sys
input = sys.stdin.readline

N, K = map(int, input().split())
N_factor = []

for i in range(1, N + 1):
    if N % i == 0:
        N_factor.append(i)

if K > len(N_factor):
    print("0")
else:
    print(N_factor[K - 1])