#!/usr/bin/env python3

"""
Импорт товаров из текстовых данных в БД
"""

import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src")); from db import DatabaseConnection

# Данные для импорта
products_data = [
    ('А112Т4', 'Ботинки', 'шт.', 4990, 'Kari', 'Kari', 'Женская обувь', 3, 6, 'Женские Ботинки демисезонные kari', '1.jpg'),
    ('F635R4', 'Ботинки', 'шт.', 3244, 'Обувь для вас', 'Marco Tozzi', 'Женская обувь', 2, 13, 'Ботинки Marco Tozzi женские демисезонные, размер 39, цвет бежевый', '2.jpg'),
    ('H782T5', 'Туфли', 'шт.', 4499, 'Kari', 'Kari', 'Мужская обувь', 4, 5, 'Туфли kari мужские классика MYZ21AW-450A, размер 43, цвет: черный', '3.jpg'),
    ('G783F5', 'Ботинки', 'шт.', 5900, 'Kari', 'Рос', 'Мужская обувь', 2, 8, 'Мужские ботинки Рос-Обувь кожаные с натуральным мехом', '4.jpg'),
    ('J384T6', 'Ботинки', 'шт.', 3800, 'Обувь для вас', 'Rieker', 'Мужская обувь', 2, 16, 'B3430/14 Полуботинки мужские Rieker', '5.jpg'),
    ('D572U8', 'Кроссовки', 'шт.', 4100, 'Обувь для вас', 'Рос', 'Мужская обувь', 3, 6, '129615-4 Кроссовки мужские', '6.jpg'),
    ('F572H7', 'Туфли', 'шт.', 2700, 'Kari', 'Marco Tozzi', 'Женская обувь', 2, 14, 'Туфли Marco Tozzi женские летние, размер 39, цвет черный', '7.jpg'),
    ('D329H3', 'Полуботинки', 'шт.', 1890, 'Обувь для вас', 'Alessio Nesca', 'Женская обувь', 4, 4, 'Полуботинки Alessio Nesca женские 3-30797-47, размер 37, цвет: бордовый', '8.jpg'),
    ('B320R5', 'Туфли', 'шт.', 4300, 'Kari', 'Rieker', 'Женская обувь', 2, 6, 'Туфли Rieker женские демисезонные, размер 41, цвет коричневый', '9.jpg'),
    ('G432E4', 'Туфли', 'шт.', 2800, 'Kari', 'Kari', 'Женская обувь', 3, 15, 'Туфли kari женские TR-YR-413017, размер 37, цвет: черный', '10.jpg'),
    ('S213E3', 'Полуботинки', 'шт.', 2156, 'Обувь для вас', 'CROSBY', 'Мужская обувь', 3, 6, '407700/01-01 Полуботинки мужские CROSBY', None),
    ('E482R4', 'Полуботинки', 'шт.', 1800, 'Kari', 'Kari', 'Женская обувь', 2, 14, 'Полуботинки kari женские MYZ20S-149, размер 41, цвет: черный', None),
    ('S634B5', 'Кеды', 'шт.', 5500, 'Обувь для вас', 'CROSBY', 'Мужская обувь', 3, 0, 'Кеды Caprice мужские демисезонные, размер 42, цвет черный', None),
    ('K345R4', 'Полуботинки', 'шт.', 2100, 'Обувь для вас', 'CROSBY', 'Мужская обувь', 2, 3, '407700/01-02 Полуботинки мужские CROSBY', None),
    ('O754F4', 'Туфли', 'шт.', 5400, 'Обувь для вас', 'Rieker', 'Женская обувь', 4, 18, 'Туфли женские демисезонные Rieker артикул 55073-68/37', None),
    ('G531F4', 'Ботинки', 'шт.', 6600, 'Kari', 'Kari', 'Женская обувь', 12, 9, 'Ботинки женские зимние ROMER арт. 893167-01 Черный', None),
    ('J542F5', 'Тапочки', 'шт.', 500, 'Kari', 'Kari', 'Мужская обувь', 13, 0, 'Тапочки мужские Арт.70701-55-67син р.41', None),
    ('B431R5', 'Ботинки', 'шт.', 2700, 'Обувь для вас', 'Rieker', 'Мужская обувь', 2, 5, 'Мужские кожаные ботинки/мужские ботинки', None),
    ('P764G4', 'Туфли', 'шт.', 6800, 'Kari', 'CROSBY', 'Женская обувь', 15, 15, 'Туфли женские, ARGO, размер 38', None),
    ('C436G5', 'Ботинки', 'шт.', 10200, 'Kari', 'Alessio Nesca', 'Женская обувь', 15, 9, 'Ботинки женские, ARGO, размер 40', None),
    ('F427R5', 'Ботинки', 'шт.', 11800, 'Обувь для вас', 'Rieker', 'Женская обувь', 15, 11, 'Ботинки на молнии с декоративной пряжкой FRAU', None),
    ('N457T5', 'Полуботинки', 'шт.', 4600, 'Kari', 'CROSBY', 'Женская обувь', 3, 13, 'Полуботинки Ботинки черные зимние, мех', None),
    ('D364R4', 'Туфли', 'шт.', 12400, 'Kari', 'Kari', 'Женская обувь', 16, 5, 'Туфли Luiza Belly женские Kate-lazo черные из натуральной замши', None),
    ('S326R5', 'Тапочки', 'шт.', 9900, 'Обувь для вас', 'CROSBY', 'Мужская обувь', 17, 15, 'Мужские кожаные тапочки "Профиль С.Дали"', None),
    ('L754R4', 'Полуботинки', 'шт.', 1700, 'Kari', 'Kari', 'Женская обувь', 2, 7, 'Полуботинки kari женские WB2020SS-26, размер 38, цвет: черный', None),
    ('M542T5', 'Кроссовки', 'шт.', 2800, 'Обувь для вас', 'Rieker', 'Мужская обувь', 18, 3, 'Кроссовки мужские TOFA', None),
    ('D268G5', 'Туфли', 'шт.', 4399, 'Обувь для вас', 'Rieker', 'Женская обувь', 3, 12, 'Туфли Rieker женские демисезонные, размер 36, цвет коричневый', None),
    ('T324F5', 'Сапоги', 'шт.', 4699, 'Kari', 'CROSBY', 'Женская обувь', 2, 5, 'Сапоги замша Цвет: синий', None),
    ('K358H6', 'Тапочки', 'шт.', 599, 'Kari', 'Rieker', 'Мужская обувь', 20, 2, 'Тапочки мужские син р.41', None),
    ('H535R5', 'Ботинки', 'шт.', 2300, 'Обувь для вас', 'Rieker', 'Женская обувь', 2, 7, 'Женские Ботинки демисезонные', None),
]

db = DatabaseConnection()

if db.connect():
    print("Подключение успешно!")
    cursor = db.connection.cursor()
    
    # Получаем все возможные ID
    cursor.execute("SELECT Id, Name FROM Manufacturers")
    manufacturers = {row[1]: row[0] for row in cursor.fetchall()}
    
    cursor.execute("SELECT Id, Name FROM Suppliers")
    suppliers = {row[1]: row[0] for row in cursor.fetchall()}
    
    cursor.execute("SELECT Id, Name FROM Categories")
    categories = {row[1]: row[0] for row in cursor.fetchall()}
    
    cursor.execute("SELECT Id FROM Units WHERE Name = 'шт.'")
    unit_id = cursor.fetchone()[0]
    
    print(f"Найдено производителей: {len(manufacturers)}")
    print(f"Найдено поставщиков: {len(suppliers)}")
    print(f"Найдено категорий: {len(categories)}")
    
    # Импортируем товары
    count = 0
    for article, product_type, unit, price, manufacturer, supplier, category, discount, quantity, description, photo in products_data:
        try:
            mfg_id = manufacturers.get(manufacturer)
            supp_id = suppliers.get(supplier)
            cat_id = categories.get(category)
            
            if not mfg_id or not supp_id or not cat_id:
                print(f"ПРОПУСК {article}: Не найдены справочники (mfg={mfg_id}, supp={supp_id}, cat={cat_id})")
                continue
            
            cursor.execute("""
                INSERT INTO Products 
                (ArticleNumber, Name, UnitId, Price, MaxDiscount, ManufacturerId, SupplierId, CategoryId, 
                 CurrentDiscount, QuantityInStock, Description, Photo)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (ArticleNumber) DO NOTHING
            """, (article, product_type, unit_id, price, 0, mfg_id, supp_id, cat_id, 
                  discount, quantity, description, photo))
            
            if cursor.rowcount > 0:
                count += 1
                print(f"✓ Добавлен: {article} - {product_type}")
            else:
                print(f"⚠ Пропущен (уже существует): {article}")
        
        except Exception as e:
            print(f"✗ Ошибка при добавлении {article}: {e}")
    
    db.connection.commit()
    cursor.close()
    print(f"\n✅ Успешно импортировано: {count} товаров")
else:
    print("Ошибка подключения к БД!")

