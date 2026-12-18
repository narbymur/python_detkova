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