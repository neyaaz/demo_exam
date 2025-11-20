#!/usr/bin/env python3

"""
Скрипт для добавления тестовых заказов в БД
"""

import psycopg2
from datetime import datetime, timedelta

try:
    conn = psycopg2.connect(
        host='localhost',
        database='demo_exam',
        user='postgres',
        password='postgres'
    )
    
    cursor = conn.cursor()
    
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
            print(f"Ошибка при добавлении заказа {article}: {e}")
    
    conn.commit()
    cursor.close()
    conn.close()
    
    print("✅ Тестовые заказы добавлены успешно!")
    
except Exception as e:
    print(f"❌ Ошибка подключения: {e}")
