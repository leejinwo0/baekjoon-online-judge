import sys
input = sys.stdin.readline

N = int(input())
CC = {"ChongChong"}

for i in range(N):
    A, B = input().split()
    if A in CC or B in CC:
        CC.add(A)
        CC.add(B)

print(len(CC))