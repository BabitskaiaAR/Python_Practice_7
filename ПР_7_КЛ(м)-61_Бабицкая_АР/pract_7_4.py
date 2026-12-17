age = int(input('Введите возраст:'))
agreement = input('Наличие согласия на обработку данных:')
is_student = input('Является ли респондент студентом:')
agreement = agreement.lower()
is_student = is_student.lower()
if 18 <= age <= 65 and agreement == is_student == 'да':
    print ('Данные приняты')
else:
    print('Данные отклонены')
    if age < 18 or age > 65:
     print('Возраст вне диапазона')
    elif agreement == 'нет':
     print('Нет согласия')
    elif is_student == 'нет':
     print('Респондент не является студентом')
