import sys
input = sys.stdin.readline

N, M = map(int, input().split())
persons = []
N_list = []
M_set = set()

for n in range(N):
    person1 = input().strip()
    N_list.append(person1)

for m in range(M):
    person2 = input().strip()
    M_set.add(person2)

for p in N_list:
    if p in M_set:
        persons.append(p)

persons.sort()

print(len(persons))
for i in range(len(persons)):
    print(persons[i])