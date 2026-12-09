import sys
import math
input = sys.stdin.readline

A, B = map(int, input().split())
C, D = map(int, input().split())

bottom = math.lcm(B, D)
top = (A * (bottom // B) + C * (bottom // D))

g = math.gcd(top, bottom)
print(top // g, bottom // g)