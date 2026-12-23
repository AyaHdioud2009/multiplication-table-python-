play = 'yes'
while play == 'yes':
    number = int(input('What is the number? '))
    for i in range(1, 11):
        print(number, '×', i, '=', i * number)
    play = input('Do you want another table? yes / no: ')
print('Goodbye')
