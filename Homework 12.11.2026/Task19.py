n = int(input())
total_dots = 0

for i in range(n + 1):
    for j in range(i, n + 1):
        total_dots += i + j

print(total_dots)