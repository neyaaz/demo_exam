import psycopg2
from psycopg2.extras import DictCursor
import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src")); from db import DatabaseConnection
from datetime import datetime

def parse_order_items(items_str):
    """Парсит строку 'А112Т4, 2, F635R4, 2' в список (article, qty)"""
    parts = [p.strip() for p in items_str.split(',')]
    items = []
    for i in range(0, len(parts), 2):
        if i + 1 < len(parts):
            article = parts[i]
            qty = int(parts[i + 1])
            items.append((article, qty))
    return items


def convert_date(date_str):
    """Преобразует DD.MM.YYYY в YYYY-MM-DD"""
    return datetime.strptime(date_str, "%d.%m.%Y").date()


# Заказы с данными
orders_data = [
    # (номер, товары_с_кол, дата_заказа, дата_доставки, адрес_пункта, ФИО, код_получения, статус)
    (11, "А112Т4, 2, F635R4, 2", "27.02.2025", "20.04.2025", 1, "Степанов Михаил Артёмович", 901, "Завершен"),
    (12, "А112Т4, 1, F635R4, 1", "28.09.2022", "01.11.2022", 11, "Кулешов Даниил Евгеньевич", 902, "Новый"),
    (13, "H782T5, 3", "19.04.2024", "20.05.2024", 2, "Жаров Максим Владимирович", 903, "Завершен"),
    (14, "G783F5, 2, J384T6, 1", "05.01.2024", "10.02.2024", 15, "Косицын Максим Юрьевич", 904, "Завершен"),
    (15, "J384T6, 4", "17.10.2024", "20.11.2024", 19, "Морозова Анна Викторовна", 905, "Новый"),
    (16, "D572U8, 1, F572H7, 1, D329H3, 1", "11.03.2024", "15.04.2024", 3, "Лебедев Игорь Петрович", 906, "Завершен"),
    (17, "B320R5, 2", "02.02.2024", "05.03.2024", 5, "Сисова Юлия Сергеевна", 907, "Завершен"),
    (18, "G432E4, 1, S213E3, 1", "14.05.2024", "20.06.2024", 9, "Новиков Алексей Игоревич", 908, "Новый"),
    (19, "E482R4, 3", "08.12.2023", "15.01.2024", 25, "Шумова Дарья Сергеевна", 909, "Завершен"),
    (20, "S634B5, 2, K345R4, 1", "30.11.2024", "31.12.2024", 36, "Сергеев Петр Николаевич", 910, "Новый"),
]

try:
    db = DatabaseConnection()
    
    if not db.connect():
        print("❌ Ошибка подключения к базе данных")
        exit(1)
    
    conn = db.connection
    cursor = conn.cursor(cursor_factory=DictCursor)
    
    print("✓ Подключено к PostgreSQL")
    
    # Получаем маппинг артиклей → артикль (для проверки существования)
    cursor.execute("SELECT articlenumber FROM Products")
    product_articles = {row['articlenumber'] for row in cursor.fetchall()}
    
    count_success = 0
    
    for order_data in orders_data:
        order_num, items_str, date_order, date_delivery, pickup_id, client_fio, receipt_code, status = order_data
        
        # Преобразуем даты
        order_date = convert_date(date_order)
        delivery_date = convert_date(date_delivery)
        
        # Парсим товары
        items = parse_order_items(items_str)
        
        # Создаём строку orderarticle как конкатенацию всех артиклей
        # Это должно быть уникально для каждого заказа
        order_articles = "; ".join([f"{article}×{qty}" for article, qty in items])
        
        # Проверяем, что товары существуют
        all_exist = all(article in product_articles for article, _ in items)
        
        if not all_exist:
            missing = [article for article, _ in items if article not in product_articles]
            print(f"⚠ Пропускаю заказ {order_num} - отсутствуют товары: {', '.join(missing)}")
            continue
        
        try:
            # Вставляем заказ
            cursor.execute("""
                INSERT INTO Orders (OrderNumber, OrderArticle, OrderDate, DeliveryDate, PickupPointId, ClientFIO, ReceiptCode, Status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (order_num, order_articles, order_date, delivery_date, pickup_id, client_fio, receipt_code, status))
            
            # Вставляем товары в заказе
            for article, qty in items:
                cursor.execute("""
                    INSERT INTO OrderItems (OrderNumber, ProductArticle, Quantity)
                    VALUES (%s, %s, %s)
                """, (order_num, article, qty))
            
            count_success += 1
            items_desc = ', '.join([f'{a}×{q}' for a, q in items])
            print(f"✓ Заказ {order_num} ({items_desc})")
        
        except Exception as item_error:
            print(f"❌ Ошибка при вставке заказа {order_num}: {item_error}")
    
    conn.commit()
    cursor.close()
    
    print(f"\n✅ Успешно импортировано: {count_success} заказов")
    
except Exception as e:
    print(f"❌ Ошибка: {e}")
    import traceback
    traceback.print_exc()

