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


## Задача 4. Комплектация заказа


## Задача 5. Цена по каталогу
