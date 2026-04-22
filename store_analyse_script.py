purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]

def total_revenue(purchases):
    sum = 0
    for purchase in purchases:
        sum += purchase["price"] * purchase["quantity"]
    return sum

def items_by_category(purchases):
    result = {}
    for purchase in purchases:
        if purchase["category"] in result.keys():
            result[purchase["category"]].append(purchase["item"])
        else:
            result[purchase["category"]] = [purchase["item"]]
    return result

def expensive_purchases(purchases, min_price):
    result = []
    for purchase in purchases:
        if purchase["price"] >= min_price:
            result.append(purchase)
    return result

def average_price_by_category(purchases):
    result = {}
    sum_price = {}
    count = {}

    for purchase in purchases:
        category = purchase["category"]
        price = purchase["price"]
        if category in sum_price.keys():
            sum_price[category] += price
            count[category] += 1
        else:
            sum_price[category] = price
            count[category] = 1

    for e in sum_price:
        result[e] = sum_price[e] / count[e]
    return result

def most_frequent_category(purchases):
    count = {}

    for purchase in purchases:
        if purchase["category"] in count.keys():
            count[purchase["category"]] += purchase["quantity"]
            continue
        count[purchase["category"]] = purchase["quantity"]

    result = sorted(count.keys(), key=lambda x: x[1], reverse=True)[0]
    return result

if __name__ == "__main__":
    rev = total_revenue(purchases)
    print(f"Общая выручка: {rev}")

    items_cat = items_by_category(purchases)
    print(f"Товары по категориям: {items_cat}")

    min_price = 1.0
    exp = expensive_purchases(purchases, min_price)
    print(f"Покупки дороже {min_price}: {exp}")

    avg_price = average_price_by_category(purchases)
    print(f"Средняя цена по категориям: {avg_price}")

    freq_cat = most_frequent_category(purchases)
    print(f"Категория с наибольшим количеством проданных товаров: {freq_cat}")