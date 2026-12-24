## Задача 1. Разбор списка городов
cities = str(input('Города через запятую: '))
cities_list = cities.replace(' ', '').split(',')
print(cities_list)
print('Москва' in cities)
city = 'Казань' in cities

if not city:
    print('Города "Казань" нет в списке')

print(f'Количество городов в списке:  {len(cities_list)}')
print(f'Первые 3 города в списке: {cities_list[:3]}', f'Последний город в списке: {cities_list[-1]}', sep='\n')

## Задача 2. Корректировка заказа
goods = str(input('Товары в заказе через запятую: '))
append_goods = str(input('Что добавить: '))
remove_goods = str(input('Что удалить: '))

goods_list = goods.replace(' ', '').split(',')
print(f'Исходный заказ: {goods_list}')

goods_list.append(append_goods)
print(f'Заказ после добавления товара: {goods_list}')

if remove_goods in goods_list:
    goods_list.remove(remove_goods)
    print(f'Товар "{remove_goods}" удалён.')
else:
    print(f'Товара "{goods_list}" нет в заказе.')

print(f'Заказ после удаления товара: {goods_list}')

print(f'Итоговый заказ: {goods_list}')
print('Количество позиций:', len(goods_list))

## Задача 3. Отток клиентов
jan_addresses = str(input('Адреса за январь через запятую: '))
feb_addresses = str(input('Адреса за февраль через запятую: '))

jan_list = set(jan_addresses.split(','))
feb_list = set(feb_addresses.split(','))

print(f'Количество уникальных клиентов в январе: {len(jan_list)}')
print(f'Количество уникальных клиентов в феврале: {len(feb_list)}')

stayed = sorted(jan_list & feb_list)
left = sorted(jan_list - feb_list)
came = sorted(feb_list - jan_list)

print(f'Остались:', {len(stayed)}, stayed)
print(f'Ушли:', {len(left)}, left)
print(f'Пришли:', {len(came)}, came)

## Задача 4. Комплектация заказа
stock = str(input('Товары на складе через запятую: '))
order = str(input('Товары в заказе через запятую: '))

stock_list = set(stock.split(','))
order_list = set(order.split(','))

print(f'Позиций на складе: {len(stock_list)}')
print(f'Позиций в заказе: {len(order_list)}')

can_collect = order_list <= stock_list
print('Можно собрать заказ целиком:', can_collect)

missing = sorted(order_list - stock_list)
available = sorted(order_list & stock_list)

print('Недостающие позиции: ', missing)
print('Позиции заказа в наличии: ', available)

## Задача 5. Цена по каталогу
catalog = {'хлеб': 60, 'молоко': 90, 'сыр': 450, 'вода': 40}

name = input('Название товара: ')
quantity = int(input('Количество, шт.: '))

name_new = name.strip().lower()

print(f'Товаров в каталоге: {len(catalog)}')

if name_new in catalog:
    price = catalog[name_new]
    price_qty = price * quantity
    print('Цена за штуку: ', price)
    print('Стоимость всего количества: ', price_qty)
else:
    print(f'Товара "{name}" нет в каталоге')
    print('Доступные товары: ', sorted(catalog))