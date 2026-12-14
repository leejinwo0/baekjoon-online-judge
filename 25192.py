import sys
input = sys.stdin.readline

N = int(input())
N_list = set()
sum = 0

for i in range(N):
    chat = input().strip()
    
    if chat == "ENTER":
        sum += len(N_list)
        N_list.clear()
    else:
        N_list.add(chat)

print(sum + (len(N_list)))