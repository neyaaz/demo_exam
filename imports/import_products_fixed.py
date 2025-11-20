#!/usr/bin/env python3

"""
Исправленный импорт товаров с правильным маппингом
"""

import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src")); from db import DatabaseConnection

db = DatabaseConnection()

if db.connect():
    print("Подключение успешно!")
    cursor = db.connection.cursor()
    
    # Сначала добавим недостающих производителей
    manufacturers_to_add = ['Marco Tozzi', 'Rieker', 'Alessio Nesca', 'CROSBY']
    for mfg in manufacturers_to_add:
        cursor.execute("INSERT INTO Manufacturers (Name) VALUES (%s) ON CONFLICT (Name) DO NOTHING", (mfg,))
    
    db.connection.commit()
    
    # Получаем все ID
    cursor.execute("SELECT Id, Name FROM Manufacturers")
    manufacturers = {row[1]: row[0] for row in cursor.fetchall()}
    
    cursor.execute("SELECT Id, Name FROM Suppliers")
    suppliers = {row[1]: row[0] for row in cursor.fetchall()}
    
    cursor.execute("SELECT Id, Name FROM Categories")
    categories = {row[1]: row[0] for row in cursor.fetchall()}
    
    cursor.execute("SELECT Id FROM Units WHERE Name = 'шт.'")
    unit_id = cursor.fetchone()[0]
    
    print(f"Производители: {manufacturers}")
    print(f"Поставщики: {suppliers}")
    print(f"Категории: {categories}")
    
    # Данные для импорта с правильным маппингом
    # Используем реальные производителей - бренды обуви
    products_data = [
        ('А112Т4', 'Ботинки', 4990, 'Kari', 'Kari', 'Женская обувь', 3, 6, 'Женские Ботинки демисезонные kari', '1.jpg'),
        ('F635R4', 'Ботинки', 3244, 'Marco Tozzi', 'Обувь для вас', 'Женская обувь', 2, 13, 'Ботинки Marco Tozzi женские демисезонные, размер 39, цвет бежевый', '2.jpg'),
        ('H782T5', 'Туфли', 4499, 'Kari', 'Kari', 'Мужская обувь', 4, 5, 'Туфли kari мужские классика MYZ21AW-450A, размер 43, цвет: черный', '3.jpg'),
        ('G783F5', 'Ботинки', 5900, 'Рос', 'Kari', 'Мужская обувь', 2, 8, 'Мужские ботинки Рос-Обувь кожаные с натуральным мехом', '4.jpg'),
        ('J384T6', 'Ботинки', 3800, 'Rieker', 'Обувь для вас', 'Мужская обувь', 2, 16, 'B3430/14 Полуботинки мужские Rieker', '5.jpg'),
        ('D572U8', 'Кроссовки', 4100, 'Рос', 'Обувь для вас', 'Мужская обувь', 3, 6, '129615-4 Кроссовки мужские', '6.jpg'),
        ('F572H7', 'Туфли', 2700, 'Marco Tozzi', 'Kari', 'Женская обувь', 2, 14, 'Туфли Marco Tozzi женские летние, размер 39, цвет черный', '7.jpg'),
        ('D329H3', 'Полуботинки', 1890, 'Alessio Nesca', 'Обувь для вас', 'Женская обувь', 4, 4, 'Полуботинки Alessio Nesca женские 3-30797-47, размер 37, цвет: бордовый', '8.jpg'),
        ('B320R5', 'Туфли', 4300, 'Rieker', 'Kari', 'Женская обувь', 2, 6, 'Туфли Rieker женские демисезонные, размер 41, цвет коричневый', '9.jpg'),
        ('G432E4', 'Туфли', 2800, 'Kari', 'Kari', 'Женская обувь', 3, 15, 'Туфли kari женские TR-YR-413017, размер 37, цвет: черный', '10.jpg'),
        ('S213E3', 'Полуботинки', 2156, 'CROSBY', 'Обувь для вас', 'Мужская обувь', 3, 6, '407700/01-01 Полуботинки мужские CROSBY', None),
        ('E482R4', 'Полуботинки', 1800, 'Kari', 'Kari', 'Женская обувь', 2, 14, 'Полуботинки kari женские MYZ20S-149, размер 41, цвет: черный', None),
        ('S634B5', 'Кеды', 5500, 'CROSBY', 'Обувь для вас', 'Мужская обувь', 3, 0, 'Кеды Caprice мужские демисезонные, размер 42, цвет черный', None),
        ('K345R4', 'Полуботинки', 2100, 'CROSBY', 'Обувь для вас', 'Мужская обувь', 2, 3, '407700/01-02 Полуботинки мужские CROSBY', None),
        ('O754F4', 'Туфли', 5400, 'Rieker', 'Обувь для вас', 'Женская обувь', 4, 18, 'Туфли женские демисезонные Rieker артикул 55073-68/37', None),
        ('G531F4', 'Ботинки', 6600, 'Kari', 'Kari', 'Женская обувь', 12, 9, 'Ботинки женские зимние ROMER арт. 893167-01 Черный', None),
        ('J542F5', 'Тапочки', 500, 'Kari', 'Kari', 'Мужская обувь', 13, 0, 'Тапочки мужские Арт.70701-55-67син р.41', None),
        ('B431R5', 'Ботинки', 2700, 'Rieker', 'Обувь для вас', 'Мужская обувь', 2, 5, 'Мужские кожаные ботинки/мужские ботинки', None),
        ('P764G4', 'Туфли', 6800, 'CROSBY', 'Kari', 'Женская обувь', 15, 15, 'Туфли женские, ARGO, размер 38', None),
        ('C436G5', 'Ботинки', 10200, 'Alessio Nesca', 'Kari', 'Женская обувь', 15, 9, 'Ботинки женские, ARGO, размер 40', None),
        ('F427R5', 'Ботинки', 11800, 'Rieker', 'Обувь для вас', 'Женская обувь', 15, 11, 'Ботинки на молнии с декоративной пряжкой FRAU', None),
        ('N457T5', 'Полуботинки', 4600, 'CROSBY', 'Kari', 'Женская обувь', 3, 13, 'Полуботинки Ботинки черные зимние, мех', None),
        ('D364R4', 'Туфли', 12400, 'Kari', 'Kari', 'Женская обувь', 16, 5, 'Туфли Luiza Belly женские Kate-lazo черные из натуральной замши', None),
        ('S326R5', 'Тапочки', 9900, 'CROSBY', 'Обувь для вас', 'Мужская обувь', 17, 15, 'Мужские кожаные тапочки "Профиль С.Дали"', None),
        ('L754R4', 'Полуботинки', 1700, 'Kari', 'Kari', 'Женская обувь', 2, 7, 'Полуботинки kari женские WB2020SS-26, размер 38, цвет: черный', None),
        ('M542T5', 'Кроссовки', 2800, 'Rieker', 'Обувь для вас', 'Мужская обувь', 18, 3, 'Кроссовки мужские TOFA', None),
        ('D268G5', 'Туфли', 4399, 'Rieker', 'Обувь для вас', 'Женская обувь', 3, 12, 'Туфли Rieker женские демисезонные, размер 36, цвет коричневый', None),
        ('T324F5', 'Сапоги', 4699, 'CROSBY', 'Kari', 'Женская обувь', 2, 5, 'Сапоги замша Цвет: синий', None),
        ('K358H6', 'Тапочки', 599, 'Rieker', 'Kari', 'Мужская обувь', 20, 2, 'Тапочки мужские син р.41', None),
        ('H535R5', 'Ботинки', 2300, 'Rieker', 'Обувь для вас', 'Женская обувь', 2, 7, 'Женские Ботинки демисезонные', None),
    ]
    
    # Импортируем товары
    count = 0
    for article, product_name, price, manufacturer, supplier, category, discount, quantity, description, photo in products_data:
        try:
            mfg_id = manufacturers.get(manufacturer)
            supp_id = suppliers.get(supplier)
            cat_id = categories.get(category)
            
            if not mfg_id or not supp_id or not cat_id:
                print(f"ПРОПУСК {article}: mfg={manufacturer}({mfg_id}), supp={supplier}({supp_id}), cat={category}({cat_id})")
                continue
            
            cursor.execute("""
                INSERT INTO Products 
                (ArticleNumber, Name, UnitId, Price, MaxDiscount, ManufacturerId, SupplierId, CategoryId, 
                 CurrentDiscount, QuantityInStock, Description, Photo)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (ArticleNumber) DO UPDATE SET
                    Name = EXCLUDED.Name,
                    Price = EXCLUDED.Price,
                    CurrentDiscount = EXCLUDED.CurrentDiscount,
                    QuantityInStock = EXCLUDED.QuantityInStock,
                    Description = EXCLUDED.Description
            """, (article, product_name, unit_id, price, 0, mfg_id, supp_id, cat_id, 
                  discount, quantity, description, photo))
            
            count += 1
            print(f"✓ {article} - {product_name}")
        
        except Exception as e:
            print(f"✗ Ошибка {article}: {e}")
    
    db.connection.commit()
    cursor.close()
    print(f"\n✅ Успешно: {count} товаров")
else:
    print("Ошибка подключения к БД!")

