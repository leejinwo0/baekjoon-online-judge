import sys
input = sys.stdin.readline

ang1 = int(input())
ang2 = int(input())
ang3 = int(input())

if ang1 == ang2 == ang3 == 60:
    print("Equilateral")
elif ang1 + ang2 + ang3 != 180:
    print("Error")
elif ang1 + ang2 + ang3 == 180 and ang1 != ang2 and ang2 != ang3 and ang1 != ang3:
    print("Scalene")
else:
    print("Isosceles")