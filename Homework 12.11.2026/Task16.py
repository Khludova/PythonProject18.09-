n = int(input())

for num in range(2, n + 1):
    divisors_sum = 0
    for d in range(1, num // 2 + 1):
        if num % d == 0:
            divisors_sum += d
    if divisors_sum == num:
        print(num)