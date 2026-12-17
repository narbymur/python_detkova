# Задача 4. Допуск карточки к публикации
photo = input('Есть фотография? (да/нет): ') == 'да'
description = input('Есть описание? (да/нет): ') == 'да'
price = float(input('Цена, ₽: '))
remainder = int(input('Остаток, шт: '))
moderation = input('Заблокирована модерацией? (да/нет): ') == 'нет'

is_publish = True

if not photo:
    is_publish = False
if not description:
    is_publish = False
if price <= 0:
    is_publish = False
if remainder <= 0:
    is_publish = False
if not moderation:
    is_publish = False

print(is_publish)

if is_publish:
    print('Карточка опубликована!')

if not is_publish:
    print("Что мешает: ")
    if not photo:
        print('Нет фотографии')
    if not description:
        print('Нет описания')
    if price <= 0:
        print('Нет цены')
    if remainder <= 0:
        print('Нет остатка')
    if not moderation:
        print('Карточка заблокирована')

# Задача 1. Бесплатная доставка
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
normalization_category = category.strip().lower()

if normalization_category in 'электроника':
    rate = 15
    commission = price * 0.85
elif normalization_category in 'одежда':
    rate = 20
    commission = price * 0.8
elif normalization_category in 'книги':
    rate = 8
    commission = price * 0.92
else:
    rate = 12
    commission = price * 0.88

print(f'Ваша категория: {normalization_category}')
print(f'Ставка комиссии: {rate} %')
print(f'Итоговая цена с комиссией: {commission:.2f} ₽')

# Задача 4. Допуск карточки к публикации
photo = input('Есть фотография? (да/нет): ') == 'да'
description = input('Есть описание? (да/нет): ') == 'да'
price = float(input('Цена, ₽: '))
remainder = int(input('Остаток, шт: '))
moderation = input('Заблокирована модерацией? (да/нет): ') == 'нет'

is_publish = True

if not photo:
    is_publish = False
if not description:
    is_publish = False
if price <= 0:
    is_publish = False
if remainder <= 0:
    is_publish = False
if not moderation:
    is_publish = False

print(is_publish)

if is_publish:
    print('Карточка опубликована!')

if not is_publish:
    print("Что мешает: ")
    if not photo:
        print('Нет фотографии')
    if not description:
        print('Нет описания')
    if price <= 0:
        print('Нет цены')
    if remainder <= 0:
        print('Нет остатка')
    if not moderation:
        print('Карточка заблокирована')
##
# Задача 5. Скидка

