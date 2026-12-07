import sys
input = sys.stdin.readline

num_list = []
num_sum = 0

for i in range(5):
    num = int(input())
    num_list.append(num)

num_list.sort()

for i in range(5):
    num_sum += num_list[i]

num_avg = num_sum / 5

print(int(num_avg))
print(num_list[2])