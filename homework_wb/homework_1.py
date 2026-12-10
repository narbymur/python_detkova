# Задача 1. Цена со скидкой
price = 2490
discount = 15
discount_amount = price * discount / 100

print(f'Скидка: {discount_amount:.2f}')

final_price = price * 0.85

print(f'Итоговая цена: {final_price:.2f}')

print('Тип данных: ', type(price))
print('Тип данных: ', type(final_price))

# Задача 2. Сколько получит продавец
price = 3200
category_commission = 17 #0.83
acquiring = 1.5 #0.985
logistics = 55

result = price * 0.83 * 0.985 - logistics
share = result / price * 100

print(f'Итог: {result:.2f}')
print(f'Доля: {share:.1f}%')

# Задача 3. Отгрузка на склад
total_quantity_goods = 1240
goods = 48

full_boxes = total_quantity_goods // goods
print('Полных коробок:', full_boxes)

remainder = total_quantity_goods % goods
print('Остаток товаров:', remainder)

total_boxes = -(-total_quantity_goods // goods)
print('Итоговое количество коробок:', total_boxes)

# Задача 4. Разбор артикула
sku = 'WB-2026-0457-XL'

print(sku[:2], sku[3:7], sku[8:12], sku[-2:], sep=' | ')

print(len(sku)) #находим длину, чтобы узнать сколько индексов есть и осуществлять поиск по фиксированным индексам

size_1 = sku.find('')
print(size_1)

i = sku.rfind('-')
print(i)

# Задача 5. Домен покупателя
mail = 'Ivanov.Petr@Mail.RU.'

print(mail.lower())
print('@' in mail)
print(mail[:6], mail[7:11])
print('@Mail.RU' in mail)

# Задача 6. Калькулятор маржинальности
cost_price = int(input(f'Себестоимость товара: '))
print(f'{cost_price:.2f}')

selling_price = int(input('Цена продажи: '))
print(f'{selling_price:.2f}')

commission_percentage = int(input('Процент комиссии: '))
print(f'{commission_percentage:.2f}')

commission = selling_price * commission_percentage / 100
income = selling_price - cost_price - commission
profit = income / cost_price * 100

print('Прибыль с единицы: ', income)
print('Маржинальность: ', profit, '%')