# Задача 1. Бесплатная доставка
from homework_wb.homework_1 import price

order_total = int(input('Сумма заказа: '))

if order_total > 5000:
    print('Ура! Доставка бесплатная!')
elif order_total < 5000:
    until_free_delivery = 5000 - order_total
    print(f'До бесплатной доставки: {until_free_delivery} ₽')
    delivery_and_order = order_total + 350
    print(f'Сумма заказа с доставкой: {delivery_and_order} ₽')

# Задача 2. Уровень продавца
turnover = int(input('Оборот: '))

if turnover < 100000:
    level = 'Старт'
    discount = 0
elif 100000 <= turnover <= 999999:
    level = 'Профи'
    discount = 1
elif turnover >= 1000000:
    level = 'Топ'
    discount = 3

print(f'Ваш уровень - {level}, скидка к комиссии - {discount} %')

# Задача 3. Комиссия по категории
category = str(input('Категория: '))
price = float(input('Цена товара, ₽: '))

if category in 'электроника':
    commission = price * 0.85
elif category in 'одежда':
    commission = price * 0.8
elif category in 'книги':
    commission = price * 0.92
else:
    commission = price * 0.88

print(f'Итоговая цена с комиссией: ' f'{commission:.2f}')




# Задача 4. Допуск карточки к публикации

# Задача 5. Скидка

