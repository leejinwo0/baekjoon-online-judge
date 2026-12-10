import sys
input = sys.stdin.readline

S = int(input())
students = list(map(int, input().split()))

line = []
target = 1

for s in students:
    if s == target:
        target += 1
    else:
        line.append(s)

    while line and line[-1] == target:
        line.pop()
        target += 1

if len(line) == 0:
    print("Nice")
else:
    print("Sad")