import sys
input = sys.stdin.readline

T = int(input())

for i in range(T):
    n = int(input())

    if n < 2:
        print(2)
        continue

    while True:
        for j in range(2, int(n ** 0.5) + 1):
            if n % j == 0:
                n += 1
                break
        else:
            print(n)
            break