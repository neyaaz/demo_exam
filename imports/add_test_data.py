#!/usr/bin/env python3

"""
Добавление тестовых заказов через DB класс
"""

from db import DatabaseConnection
from datetime import datetime, timedelta

db = DatabaseConnection()
if db.connect():
    cursor = db.connection.cursor()
    
    # Добавляем тестовые заказы
    orders = [
        ('ORD-001', 'Новый', 'Иванов Иван', '1234'),
        ('ORD-002', 'В обработке', 'Петров Петр', '5678'),
        ('ORD-003', 'Готов к отправке', 'Сидоров Сергей', '9012'),
        ('ORD-004', 'Отправлен', 'Козлов Игорь', '3456'),
        ('ORD-005', 'Новый', 'Волков Владимир', '7890'),
    ]
    
    for article, status, fio, code in orders:
        delivery_date = datetime.now() + timedelta(days=5)
        try:
            cursor.execute("""
                INSERT INTO Orders (OrderArticle, DeliveryDate, PickupPointId, ClientFIO, ReceiptCode, Status)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (OrderArticle) DO NOTHING
            """, (article, delivery_date, 1, fio, code, status))
        except Exception as e:
            print(f"Error: {e}")
    
    db.connection.commit()
    cursor.close()
    print("✅ Orders added!")
else:
    print("❌ Connection failed")
