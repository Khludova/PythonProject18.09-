word = ''

with open('input.txt', 'r', encoding='utf-8') as infile:
    for line in infile:
        if line.strip():
            word += line[0]

with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(word)