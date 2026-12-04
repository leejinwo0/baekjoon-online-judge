import sys
input = sys.stdin.readline

N = int(input())
i = 666
count_6 = 0

while True:
    if '666' in str(i):
        count_6 += 1
        if count_6 == N:
            print(i)
            break
    i += 1