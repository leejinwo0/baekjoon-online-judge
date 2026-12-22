import sys

input = sys.stdin.readline

n = int(input())
n_list = list(map(int, input().split()))

p = [0] * n
p[0] = n_list[0]

for i in range(1, n):
    p[i] = max(p[i - 1] + n_list[i], n_list[i])
    
print(max(p))