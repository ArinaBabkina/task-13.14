purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]

def total_revenue(purchases_list):
    total = 0
    for p in purchases_list:
        total += p['price'] * p['quantity']
    return total

def items_by_category(purchases_list):
    items_by_cat = {}
    for p in purchases_list:
        items_by_cat.setdefault(p['category'], []).append(p['item'])
    return items_by_cat

def expensive_purchases(purchases_list, min_price):
    expensive_purchases_list = []
    for p in purchases_list:
        if p['price'] >= min_price:
            expensive_purchases_list.append(p)
    return expensive_purchases_list

def average_price_by_category(purchases_list):
    avg_price_by_category = {}
    for p in purchases_list:
        avg_price_by_category.setdefault(p['category'], []).append(p['price'])
    # for c in avg_price_by_category:
    #     avg_price_by_category[c] = sum(avg_price_by_category[c]) / len(avg_price_by_category[c])
    return {c: sum(p) / len(p) for c, p in avg_price_by_category.items()}

def most_frequent_category(purchases_list):
    return max(purchases_list, key=lambda p: p['quantity'])['category']

#Вывод
print(f'Общая выручка: {total_revenue(purchases)}')
print(f'Товары по категориям: {items_by_category(purchases)}')
print(f'Покупки дороже 1.0: {expensive_purchases(purchases, 1.0)}')
print(f'Средняя цена по категориям: {average_price_by_category(purchases)}')
print(f'Категория с наибольшим количеством проданных товаров: {most_frequent_category(purchases)}')