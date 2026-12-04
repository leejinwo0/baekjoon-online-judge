import sys
input = sys.stdin.readline

N = int(input())

for i in range(1, N+1):
    sum_i = sum(map(int, str(i)))
    sum_all = i + sum_i

    if sum_all == N:
        print(i)
        break

else:
    print(0)