#!/usr/bin/env python3

"""
Импорт учетных записей пользователей в БД
"""

import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src")); from db import DatabaseConnection

users_data = [
    ('Никифорова Весения Николаевна', '94d5ous@gmail.com', 'uzWC67', 'Администратор'),
    ('Сазонов Руслан Германович', 'uth4iz@mail.com', '2L6KZG', 'Администратор'),
    ('Одинцов Серафим Артёмович', 'yzls62@outlook.com', 'JlFRCZ', 'Администратор'),
    ('Степанов Михаил Артёмович', '1diph5e@tutanota.com', '8ntwUp', 'Менеджер'),
    ('Ворсин Петр Евгеньевич', 'tjde7c@yahoo.com', 'YOyhfR', 'Менеджер'),
    ('Старикова Елена Павловна', 'wpmrc3do@tutanota.com', 'RSbvHv', 'Менеджер'),
    ('Михайлюк Анна Вячеславовна', '5d4zbu@tutanota.com', 'rwVDh9', 'Клиент'),
    ('Ситдикова Елена Анатольевна', 'ptec8ym@yahoo.com', 'LdNyos', 'Клиент'),
    ('Ворсин Петр Евгеньевич', '1qz4kw@mail.com', 'gynQMT', 'Клиент'),
    ('Старикова Елена Павловна', '4np6se@mail.com', 'AtnDjr', 'Клиент'),
]

db = DatabaseConnection()

if db.connect():
    print("Подключение успешно!")
    cursor = db.connection.cursor()
    
    # Получаем ID ролей
    cursor.execute("SELECT Id, Name FROM Roles")
    roles = {row[1]: row[0] for row in cursor.fetchall()}
    
    print(f"Доступные роли: {roles}")
    
    # Импортируем пользователей
    count = 0
    for fio, login, password, role_name in users_data:
        try:
            role_id = roles.get(role_name)
            
            if not role_id:
                print(f"✗ ПРОПУСК {fio}: Роль '{role_name}' не найдена")
                continue
            
            cursor.execute("""
                INSERT INTO Users (RoleId, FIO, Login, Password)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (Login) DO UPDATE SET
                    FIO = EXCLUDED.FIO,
                    RoleId = EXCLUDED.RoleId,
                    Password = EXCLUDED.Password
            """, (role_id, fio, login, password))
            
            count += 1
            print(f"✓ {fio} ({role_name}) - {login}")
        
        except Exception as e:
            print(f"✗ Ошибка {fio}: {e}")
    
    db.connection.commit()
    cursor.close()
    print(f"\n✅ Успешно импортировано: {count} пользователей")
else:
    print("❌ Ошибка подключения к БД!")

