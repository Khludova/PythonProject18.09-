x = int(input())
count = 0

for a in range(1, int((x / 2) ** 0.5) + 1):
    b_sq = x - a ** 2
    b = int(b_sq ** 0.5)
    if b ** 2 == b_sq:
        count += 1

print(count)