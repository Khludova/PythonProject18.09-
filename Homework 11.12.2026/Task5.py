with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

try:
    a = int(lines[0])
    b = int(lines[1])
    c = int(lines[2])
    result = str(a / b + c)
except ValueError:
    result = 'data error'
except ZeroDivisionError:
    result = 'division by 0'

with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(result)