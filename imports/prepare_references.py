#!/usr/bin/env python3

"""
Подготовка справочников для импорта товаров
"""

from db import DatabaseConnection

db = DatabaseConnection()

if db.connect():
    print("Подключение успешно!")
    cursor = db.connection.cursor()
    
    # Справочники которые нужны
    manufacturers_needed = ['Kari', 'Marco Tozzi', 'Rieker', 'Alessio Nesca', 'CROSBY', 'Рос']
    suppliers_needed = ['Обувь для вас', 'Kari', 'Рос']
    categories_needed = ['Женская обувь', 'Мужская обувь']
    
    # Добавляем производителей
    print("\n📦 Добавляю производителей...")
    for mfg in manufacturers_needed:
        cursor.execute("INSERT INTO Manufacturers (Name) VALUES (%s) ON CONFLICT (Name) DO NOTHING", (mfg,))
        print(f"  ✓ {mfg}")
    
    # Добавляем поставщиков
    print("\n🏪 Добавляю поставщиков...")
    for supp in suppliers_needed:
        cursor.execute("INSERT INTO Suppliers (Name) VALUES (%s) ON CONFLICT (Name) DO NOTHING", (supp,))
        print(f"  ✓ {supp}")
    
    # Добавляем категории
    print("\n📁 Добавляю категории...")
    for cat in categories_needed:
        cursor.execute("INSERT INTO Categories (Name) VALUES (%s) ON CONFLICT (Name) DO NOTHING", (cat,))
        print(f"  ✓ {cat}")
    
    # Добавляем единицу измерения
    print("\n📏 Добавляю единицы измерения...")
    cursor.execute("INSERT INTO Units (Name) VALUES (%s) ON CONFLICT (Name) DO NOTHING", ('шт.',))
    print(f"  ✓ шт.")
    
    db.connection.commit()
    cursor.close()
    
    print("\n✅ Справочники готовы!")
else:
    print("Ошибка подключения к БД!")
