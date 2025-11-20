import psycopg2
import psycopg2.extras
import os
from dotenv import load_dotenv
from typing import Optional, List, Dict, Any

load_dotenv()


class DatabaseConnection:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.connection = None
            self.initialized = True
    
    def connect(self, host: str = None, port: str = None, database: str = None, 
                user: str = None, password: str = None) -> bool:
        try:
            if host is None:
                host = os.getenv('DB_HOST', 'localhost')
            if port is None:
                port = os.getenv('DB_PORT', '5432')
            if database is None:
                database = os.getenv('DB_NAME', 'demo_exam')
            if user is None:
                user = os.getenv('DB_USER', 'postgres')
            if password is None:
                password = os.getenv('DB_PASSWORD', '')
            
            self.connection = psycopg2.connect(
                host=host,
                port=port,
                database=database,
                user=user,
                password=password
            )
            print(f"✓ Подключено к PostgreSQL: {host}:{port}/{database}")
            return True
        except psycopg2.Error as e:
            print(f"✗ Ошибка подключения к БД PostgreSQL: {e}")
            return False
    
    def disconnect(self):
        if self.connection:
            self.connection.close()
            self.connection = None
    
    def execute_query(self, query: str, params: tuple = None) -> Optional[List[Dict[str, Any]]]:
        try:
            cursor = self.connection.cursor(cursor_factory=psycopg2.extras.DictCursor)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            results = cursor.fetchall()
            cursor.close()
            return [dict(row) for row in results] if results else []
        except psycopg2.Error as e:
            print(f"Ошибка выполнения запроса: {e}")
            return None
    
    def execute_non_query(self, query: str, params: tuple = None) -> bool:
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            cursor.close()
            return True
        except psycopg2.Error as e:
            print(f"Ошибка выполнения команды: {e}")
            self.connection.rollback()
            return False
    
    def execute_scalar(self, query: str, params: tuple = None) -> Optional[Any]:
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchone()
            cursor.close()
            return result[0] if result else None
        except psycopg2.Error as e:
            print(f"Ошибка выполнения запроса: {e}")
            return None


class UserRepository:
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_user_by_login(self, login: str) -> Optional[Dict[str, Any]]:
        query = """
            SELECT u.Id, u.Login, u.Password, u.RoleId, u.FIO, r.Name as RoleName
            FROM Users u
            INNER JOIN Roles r ON u.RoleId = r.Id
            WHERE u.Login = %s
        """
        result = self.db.execute_query(query, (login,))
        if result and len(result) > 0:
            row = result[0]
            return {
                'Id': row['id'],
                'Login': row['login'],
                'Password': row['password'],
                'RoleId': row['roleid'],
                'FIO': row['fio'],
                'RoleName': row['rolename']
            }
        return None
    
    def authenticate(self, login: str, password: str) -> Optional[Dict[str, Any]]:
        user = self.get_user_by_login(login)
        if user and user['Password'] == password:
            return user
        return None
    
    def update_user_password(self, login: str, password: str) -> bool:
        query = "UPDATE Users SET Password = %s WHERE Login = %s"
        return self.db.execute_non_query(query, (password, login))


class ProductRepository:
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_products(self, search: str = '', category_id: int = 0, 
                        in_stock_only: bool = False) -> List[Dict[str, Any]]:
        query = """
            SELECT p.ArticleNumber, p.Name, p.Price, p.MaxDiscount, p.CurrentDiscount, 
                   p.QuantityInStock, p.CategoryId, c.Name as CategoryName, 
                   p.Photo, p.Description, m.Name as Manufacturer, s.Name as Supplier
            FROM Products p
            INNER JOIN Categories c ON p.CategoryId = c.Id
            INNER JOIN Manufacturers m ON p.ManufacturerId = m.Id
            INNER JOIN Suppliers s ON p.SupplierId = s.Id
            WHERE 1=1
        """
        params = []
        
        if search:
            query += " AND (p.Name LIKE %s OR p.ArticleNumber LIKE %s)"
            params.extend([f'%{search}%', f'%{search}%'])
        
        if category_id > 0:
            query += " AND p.CategoryId = %s"
            params.append(category_id)
        
        if in_stock_only:
            query += " AND p.QuantityInStock > 0"
        
        query += " ORDER BY p.Name"
        
        results = self.db.execute_query(query, tuple(params) if params else None)
        products = []
        if results:
            for row in results:
                products.append({
                    'ArticleNumber': row['articlenumber'],
                    'Name': row['name'],
                    'Price': float(row['price']),
                    'MaxDiscount': float(row['maxdiscount']),
                    'CurrentDiscount': float(row['currentdiscount']),
                    'QuantityInStock': row['quantityinstock'],
                    'CategoryId': row['categoryid'],
                    'CategoryName': row['categoryname'],
                    'Photo': row['photo'] if row['photo'] else '',
                    'Description': row['description'] if row['description'] else '',
                    'Manufacturer': row['manufacturer'],
                    'Supplier': row['supplier']
                })
        return products
    
    def get_product_by_article(self, article: str) -> Optional[Dict[str, Any]]:
        query = """
            SELECT p.ArticleNumber, p.Name, p.Price, p.MaxDiscount, p.CurrentDiscount, 
                   p.QuantityInStock, p.CategoryId, c.Name as CategoryName, 
                   p.Photo, p.Description, p.ManufacturerId, p.SupplierId, p.UnitId
            FROM Products p
            INNER JOIN Categories c ON p.CategoryId = c.Id
            WHERE p.ArticleNumber = %s
        """
        result = self.db.execute_query(query, (article,))
        if result and len(result) > 0:
            row = result[0]
            return {
                'ArticleNumber': row['articlenumber'],
                'Name': row['name'],
                'Price': float(row['price']),
                'MaxDiscount': float(row['maxdiscount']),
                'CurrentDiscount': float(row['currentdiscount']),
                'QuantityInStock': row['quantityinstock'],
                'CategoryId': row['categoryid'],
                'CategoryName': row['categoryname'],
                'Photo': row['photo'] if row['photo'] else '',
                'Description': row['description'] if row['description'] else '',
                'ManufacturerId': row['manufacturerid'],
                'SupplierId': row['supplierid'],
                'UnitId': row['unitid']
            }
        return None
    
    def add_product(self, article: str, name: str, price: float, max_discount: float,
                   current_discount: float, quantity: int, category_id: int, 
                   manufacturer_id: int, supplier_id: int, unit_id: int = 1,
                   description: str = '', photo: str = '') -> bool:
        query = """
            INSERT INTO Products (ArticleNumber, Name, UnitId, Price, MaxDiscount, 
                                ManufacturerId, SupplierId, CategoryId, 
                                CurrentDiscount, QuantityInStock, Description, Photo)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        return self.db.execute_non_query(query, (article, name, unit_id, price, max_discount,
                                                 manufacturer_id, supplier_id, category_id,
                                                 current_discount, quantity, description, photo))
    
    def update_product(self, article: str, name: str, price: float, max_discount: float,
                      current_discount: float, quantity: int, category_id: int,
                      manufacturer_id: int, supplier_id: int, unit_id: int = 1,
                      description: str = '', photo: str = '') -> bool:
        query = """
            UPDATE Products 
            SET Name = %s, UnitId = %s, Price = %s, MaxDiscount = %s, 
                ManufacturerId = %s, SupplierId = %s, CategoryId = %s, 
                CurrentDiscount = %s, QuantityInStock = %s, Description = %s, Photo = %s
            WHERE ArticleNumber = %s
        """
        return self.db.execute_non_query(query, (name, unit_id, price, max_discount,
                                                 manufacturer_id, supplier_id, category_id,
                                                 current_discount, quantity, description, photo, article))
    
    def delete_product(self, article: str) -> bool:
        query = "DELETE FROM Products WHERE ArticleNumber = ?"
        return self.db.execute_non_query(query, (article,))
    
    def is_product_in_orders(self, article: str) -> bool:
        query = "SELECT COUNT(*) FROM OrderItems WHERE ProductArticle = ?"
        count = self.db.execute_scalar(query, (article,))
        return count > 0 if count else False


class CategoryRepository:
    """Репозиторий для работы с категориями"""
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_categories(self) -> List[tuple]:
        """Получение всех категорий"""
        query = "SELECT id, name FROM Categories ORDER BY name"
        results = self.db.execute_query(query)
        categories = []
        if results:
            for row in results:
                if isinstance(row, dict):
                    categories.append((row['id'], row['name']))
                else:
                    categories.append((row[0], row[1]))
        return categories


class ManufacturerRepository:
    """Репозиторий для работы с производителями"""
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_manufacturers(self) -> List[Dict[str, Any]]:
        """Получение всех производителей"""
        query = "SELECT Id, Name FROM Manufacturers ORDER BY Name"
        results = self.db.execute_query(query)
        manufacturers = []
        if results:
            for row in results:
                manufacturers.append({'Id': row['id'], 'Name': row['name']})
        return manufacturers


class SupplierRepository:
    """Репозиторий для работы с поставщиками"""
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_suppliers(self) -> List[Dict[str, Any]]:
        """Получение всех поставщиков"""
        query = "SELECT Id, Name FROM Suppliers ORDER BY Name"
        results = self.db.execute_query(query)
        suppliers = []
        if results:
            for row in results:
                suppliers.append({'Id': row['id'], 'Name': row['name']})
        return suppliers


class PickupPointRepository:
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_pickup_points(self) -> List[Dict[str, Any]]:
        query = """
            SELECT Id, PostalCode, City, Street, HouseNumber
            FROM PickupPoints
            ORDER BY City, Street
        """
        results = self.db.execute_query(query)
        points = []
        if results:
            for row in results:
                address = f"{row['postalcode']}, {row['city']}, {row['street']}, {row['housenumber']}"
                points.append({
                    'Id': row['id'],
                    'PostalCode': row['postalcode'],
                    'City': row['city'],
                    'Street': row['street'],
                    'HouseNumber': row['housenumber'],
                    'FullAddress': address
                })
        return points


class OrderRepository:
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_orders(self) -> List[Dict[str, Any]]:
        query = """
            SELECT o.OrderNumber, o.OrderArticle, o.OrderDate, o.DeliveryDate,
                   o.PickupPointId, o.ClientFIO, o.ReceiptCode, o.Status,
                   CONCAT(pp.PostalCode, ', ', pp.City, ', ', pp.Street, ', ', pp.HouseNumber) AS PickupAddress
            FROM Orders o
            INNER JOIN PickupPoints pp ON o.PickupPointId = pp.Id
            ORDER BY o.OrderDate DESC
        """
        results = self.db.execute_query(query)
        orders = []
        if results:
            for row in results:
                orders.append({
                    'OrderNumber': row['ordernumber'],
                    'OrderArticle': row['orderarticle'],
                    'OrderDate': row['orderdate'],
                    'DeliveryDate': row['deliverydate'],
                    'PickupPointId': row['pickuppointid'],
                    'ClientFIO': row['clientfio'],
                    'ReceiptCode': row['receiptcode'],
                    'Status': row['status'],
                    'PickupAddress': row['pickupaddress']
                })
        return orders
    
    def get_order_items(self, order_number: int) -> List[Dict[str, Any]]:
        query = """
            SELECT oi.Id, oi.ProductArticle, p.Name, oi.Quantity, 
                   p.Price, p.CurrentDiscount
            FROM OrderItems oi
            INNER JOIN Products p ON oi.ProductArticle = p.ArticleNumber
            WHERE oi.OrderNumber = %s
        """
        results = self.db.execute_query(query, (order_number,))
        items = []
        if results:
            for row in results:
                items.append({
                    'Id': row['id'],
                    'ProductArticle': row['productarticle'],
                    'ProductName': row['name'],
                    'Quantity': row['quantity'],
                    'Price': float(row['price']),
                    'Discount': float(row['currentdiscount'])
                })
        return items
    
    def update_order_status(self, order_number: int, status: str) -> bool:
        query = "UPDATE Orders SET Status = ? WHERE OrderNumber = ?"
        return self.db.execute_non_query(query, (status, order_number))
    
    def delete_order(self, order_number: int) -> bool:
        query = "DELETE FROM Orders WHERE OrderNumber = %s"
        return self.db.execute_non_query(query, (order_number,))

        results = self.db.execute_query(query)
        if results:
            formatted_results = []
            for row in results:
                formatted_results.append({
                    'Id': row.get('id') or row.get('Id', 0),
                    'Name': row.get('name') or row.get('Name', '')
                })
            return formatted_results
        return []


class SupplierRepository:
    """Репозиторий для работы с поставщиками"""
    
    def __init__(self, db: DatabaseConnection):
        self.db = db
    
    def get_all_suppliers(self) -> List[Dict[str, Any]]:
        """Получение всех поставщиков"""
        query = "SELECT Id, Name FROM Suppliers ORDER BY Name"
        results = self.db.execute_query(query)
        if results:
            formatted_results = []
            for row in results:
                formatted_results.append({
                    'Id': row.get('id') or row.get('Id', 0),
                    'Name': row.get('name') or row.get('Name', '')
                })
            return formatted_results
        return []


# Глобальная переменная для соединения с БД
db_connection = DatabaseConnection()
