with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

try:
    n = int(lines[0])
    if len(lines) - 1 == n:
        result = 'YES'
    else:
        result = 'NO'
except (ValueError, IndexError):
    result = 'ERROR'

with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(result)