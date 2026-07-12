import json

sales_data = [
      {"product": "Смартфон", "category": "Електроніка", "quantity": 1, "price": 15000},
      {"product": "Книга 'Python для всіх'", "category": "Книги", "quantity": 2, "price": 700},
      {"product": "Навушники", "category": "Електроніка", "quantity": 2, "price": 2500},
      {"product": "Чайник", "category": "Побутова техніка", "quantity": 1, "price": 1200},
      {"product": "Книга 'Алгоритми'", "category": "Книги", "quantity": 1, "price": 900},
      {"product": "Ноутбук", "category": "Електроніка", "quantity": 1, "price": 32000}
]
category_report = {}
for sale in sales_data:
    category = sale["category"]
    revenue = sale["quantity"] * sale["price"]

    if category not in category_report:
        category_report[category] = {"total_revenue": 0, "total_items_sold": 0}

    category_report[category]["total_revenue"] += revenue
    category_report[category]["total_items_sold"] += sale["quantity"]

print(json.dumps(category_report, ensure_ascii=False, indent=4))

#Творче доповнення

total_revenue = 0
for category in category_report:
    total_revenue += category_report[category]["total_revenue"]
print("Загальний дохід магазину:", total_revenue, "грн")

for category in category_report:
    data = category_report[category]
    data["average_price"] = round(data["total_revenue"] / data["total_items_sold"], 2)
print(f'Середня ціна по кожній з категорій:', data["average_price"])