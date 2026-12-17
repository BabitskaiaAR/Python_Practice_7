symbol_amount = int(input('Введите количество символов: '))
if symbol_amount < 100:
    print ('Короткая заметка')
elif symbol_amount <= 500:
    print ('Абзац')
else:
    print ('Большой фрагмент')