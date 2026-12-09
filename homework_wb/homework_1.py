# Задача 1. Цена со скидкой
price = 2490
discount = 15
discount_amount = price * discount / 100

print(f'Скидка: {discount_amount:.2f}')

final_price = price * 0.85

print(f'Итоговая цена: {final_price:.2f}')

print(type(price))
print(type(final_price))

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

# Задача 5. Домен покупателя

# Задача 6. Калькулятор маржинальности
