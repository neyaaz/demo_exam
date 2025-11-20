#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Скрипт для добавления тестовых заказов в БД
"""

import psycopg2
from datetime import datetime, timedelta
import sys

sys.stdout.reconfigure(encoding='utf-8')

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
        ('ORD-001', 'Novyy', 'Ivanov Ivan', '1234'),
        ('ORD-002', 'V obrabotke', 'Petrov Petr', '5678'),
        ('ORD-003', 'Gotov k otpravke', 'Sidorov Sergey', '9012'),
        ('ORD-004', 'Otpravn', 'Kozlov Igor', '3456'),
        ('ORD-005', 'Novyy', 'Volkov Vladimir', '7890'),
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
            print(f"Error adding order {article}: {e}")
    
    conn.commit()
    cursor.close()
    conn.close()
    
    print("OK: Test orders added successfully!")
    
except Exception as e:
    print(f"ERROR: Connection failed: {e}")
