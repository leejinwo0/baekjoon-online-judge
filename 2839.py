import sys
input = sys.stdin.readline

N = int(input())
bag5 = 0
bag3 = 0
bag3 = 0
found = False

for i in range(N // 3 + 1):
    for j in range(N // 5 + 1):
        if (5 * j + 3 * i) > N:
            break
        elif (5 * j + 3 * i) == N:
            bag5 = j
            bag3 = i
            print(bag3 + bag5)
            found = True
            break
    if found:
        break

if not found:
    print(-1)