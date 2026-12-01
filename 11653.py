import sys
input = sys.stdin.readline

N = int(input())
num = 2

if N >= 2:
    while True:
        if num > N:
            break
        elif N % num == 0:
            print(num)
            N //= num
        else:
            num += 1