year = int(input('Введите год: '))
century = (abs(year) - 1) // 100 + 1
if year == 0:
    print('Нет нулевого года')
elif year < 0:
    print(year, 'год до н. э.,', century, 'век до н. э.')
else:
    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
        print(year, 'год н. э.,', century, 'век, високосный год')
    else:
        print(year, 'год н. э.,', century, 'век, невисокосный год')
