import sys
input = sys.stdin.readline

coordinate_x = []
coordinate_y = []

for i in range(3):
    x, y = map(int, input().split())

    if x in coordinate_x:
        coordinate_x.remove(x)
    else:
        coordinate_x.append(x)

    if y in coordinate_y:
            coordinate_y.remove(y)
    else:
        coordinate_y.append(y)

print(coordinate_x[0], coordinate_y[0])