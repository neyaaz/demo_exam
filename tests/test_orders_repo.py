#!/usr/bin/env python3

"""
Тестирование OrderRepository
"""

from db import DatabaseConnection, OrderRepository

print("Тестирование OrderRepository")
print("=" * 50)

db = DatabaseConnection()
if db.connect():
    print("Подключено к БД")
    
    repo = OrderRepository(db)
    print("OrderRepository создан")
    
    orders = repo.get_all_orders()
    print(f"Получено заказов: {len(orders)}")
    print(f"Тип orders: {type(orders)}")
    
    if orders:
        print("\nПервый заказ:")
        for key, value in orders[0].items():
            print(f"  {key}: {value}")
    else:
        print("Заказы не найдены!")
else:
    print("Ошибка подключения!")

print("=" * 50)
