prev = float(input())
count = 0

while prev != 0:
    curr = float(input())
    if curr != 0 and curr < prev:
        count += 1
    prev = curr

print(count)