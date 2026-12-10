with open('input.txt', 'r', encoding='utf-8') as infile, open('output.txt', 'w', encoding='utf-8') as outfile:
    for line in infile:
        if line.startswith(('A', 'a')):
            outfile.write(line)