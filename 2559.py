import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))

nums = sum(A[:K])
p = nums

for i in range(K, N):
    nums = nums - A[i - K] + A[i]
    p = max(p, nums)

print(p)