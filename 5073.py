import sys
input = sys.stdin.readline

while True:
    s1, s2, s3 = map(int, input().split())
    s_list = []
    s_list.append(s1)
    s_list.append(s2)
    s_list.append(s3)

    max_s = max(s_list)
    s_list.remove(max_s)

    if s1 == s2 == s3 == 0:
        break
    elif max_s >= sum(s_list):
        print("Invalid")
    elif s1 == s2 and s2 == s3 and s3 == s1:
        print("Equilateral")
    elif (s1 == s2 and s1 != s3) or (s1 == s3 and s1 != s2) or (s2 == s3 and s2 != s1):
        print("Isosceles")
    else:
        print("Scalene")