with open('input.txt', 'r', encoding='utf-8') as infile:
    steps = [int(line) for line in infile]

if len(steps) == 366:
    days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
else:
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

start = 0
with open('output.txt', 'w', encoding='utf-8') as outfile:
    for days in days_in_month:
        month_steps = steps[start : start + days]
        average = sum(month_steps) / days
        outfile.write(str(average) + '\n')
        start += days