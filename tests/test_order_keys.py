#!/usr/bin/env python3

"""
Отладка - какие ключи возвращает OrderRepository
"""

from db import DatabaseConnection
import psycopg2.extras

print("Отладка keys OrderRepository")
print("=" * 50)

db = DatabaseConnection()
if db.connect():
    cursor = db.connection.cursor(cursor_factory=psycopg2.extras.DictCursor)
    
    query = """
        SELECT o.OrderNumber, o.OrderArticle, o.OrderDate, o.DeliveryDate,
               o.PickupPointId, o.ClientFIO, o.ReceiptCode, o.Status,
               CONCAT(pp.PostalCode, ', ', pp.City, ', ', pp.Street, ', ', pp.HouseNumber) AS PickupAddress
        FROM Orders o
        INNER JOIN PickupPoints pp ON o.PickupPointId = pp.Id
        ORDER BY o.OrderDate DESC
        LIMIT 1
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    if results:
        row = results[0]
        print(f"Тип row: {type(row)}")
        print(f"Keys: {row.keys()}")
        print(f"Values: {dict(row)}")
    else:
        print("No results!")
    
    cursor.close()
else:
    print("Connection failed!")

print("=" * 50)
