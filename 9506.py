import sys
input = sys.stdin.readline

while True:
    n = int(input())
    n_factor = []
    sum = 0

    if n < 0:
        break
    else:
        for i in range(1, n):
            if n % i == 0:
                n_factor.append(i)
            else:
                continue

    for i in range(len(n_factor)):
        sum += n_factor[i]

    if n == sum:
        print(n, end = "")
        for i in range(len(n_factor)):
            if i == 0:
                print(" =", n_factor[i], end = "")
            elif i != len(n_factor) - 1:
                print(" +", n_factor[i], end = "")
            else:
                print(" +", n_factor[i])
    else:
        print(n, "is NOT perfect.")