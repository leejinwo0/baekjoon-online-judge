import sys
input = sys.stdin.readline

A, B = map(int, input().split())
A_set = set(map(int, input().split()))
B_set = set(map(int, input().split()))

A_difference = len(A_set - B_set)
B_difference = len(B_set - A_set)

print(A_difference + B_difference)