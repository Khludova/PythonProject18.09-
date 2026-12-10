days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def date_to_days(date_str):
    day, month = map(int, date_str.split('.'))
    return sum(days_in_month[:month - 1]) + day


with open('input.txt', 'r', encoding='utf-8') as infile:
    current_date = infile.readline().strip()
    current_days = date_to_days(current_date)

    n = int(infile.readline().strip())

    with open('output.txt', 'w', encoding='utf-8') as outfile:
        for _ in range(n):
            cell_num, drop_date = infile.readline().split()
            drop_days = date_to_days(drop_date)

            if current_days - drop_days > 3:
                outfile.write(cell_num + '\n')