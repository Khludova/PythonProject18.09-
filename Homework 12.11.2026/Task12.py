x = int(input('Введите число X: '))
total = 0
expression = ''

for i in range(1, x + 1):
    total += i
    if i == 1:
        expression = '1'
        print(expression)
    else:
        expression += ' + ' + str(i)
        print(expression, '=', total)