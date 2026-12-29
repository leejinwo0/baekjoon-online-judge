import sys
input = sys.stdin.readline

A = input().rstrip().split('-')

p = sum(map(int, A[0].split('+')))

for i in range(1, len(A)):
    p -= sum(map(int, A[i].split('+')))

print(p)