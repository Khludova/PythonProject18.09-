import os

os.makedirs('simple', exist_ok=True)

with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

with open('simple/output.txt', 'w', encoding='utf-8') as outfile:
    for i in range(1, len(lines), 2):
        outfile.write(lines[i])