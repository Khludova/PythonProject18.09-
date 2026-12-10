with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

with open('input.txt', 'w', encoding='utf-8') as outfile:
    for line in lines:
        if line.strip() != '100':
            outfile.write(line)