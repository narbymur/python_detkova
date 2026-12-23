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
elif not description:
    is_publish = False
elif price <= 0:
    is_publish = False
elif remainder <= 0:
    is_publish = False
elif not moderation:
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

# Задача 5. Скидка
quantity = int(input('Количество товаров: '))
price = float(input('Цена за штуку, ₽: '))
regular_client = input('Постоянный клиент? (да/нет): ') == 'да'

discount_quantity = 0
discount_regular_client = 0
discount_sum = 0
discount_final = 0

total_sum = price * quantity
print(f'Базовая сумма без скидок: {total_sum}', '|', end=' ')

if regular_client:
    discount_regular_client = 5
    discount_sum += discount_regular_client

if 5 <= quantity < 10:
    discount_quantity += 7
elif quantity >= 10:
    discount_quantity += 15

discount_sum = discount_quantity + discount_regular_client
discount_final = min(discount_sum, 15)

print(f'Скидка постоянного клиента: {discount_regular_client} %', f'Скидка за количество: {discount_quantity} %', f'Сумма всех скидок: {discount_sum} %', f'Фактически применный процент: {discount_final} %' , sep=' | ')
##