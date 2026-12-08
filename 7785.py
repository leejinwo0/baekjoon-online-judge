import sys
input = sys.stdin.readline

job_log = {}

log = int(input())

for i in range(log):
    name, job = input().split()
    job_log[name] = job

company = []
for name in job_log:
    if job_log[name] == "enter":
            company.append(name)
    
company.sort(reverse=True)

for name in company:
    print(name)