
import os
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from db import DatabaseConnection, ProductRepository, CategoryRepository
from styles import get_complete_stylesheet, setup_title_label, setup_danger_button, Colors, Sizes, Typography

class ProductsWindow(QMainWindow):
    def __init__(self, user_info=None):
        super().__init__()
        self.user_info = user_info
        
        self.db = DatabaseConnection() 
        if not self.db.connect():
            print("ОШИБКА подключения к БД!")
            return
            
        self.product_repo = ProductRepository(self.db)
        self.category_repo = CategoryRepository(self.db)
        
        self.init_ui()
        self.load_products()
        
    def init_ui(self):
        self.setWindowTitle('Каталог товаров')
        self.setGeometry(100, 100, Sizes.MAIN_WINDOW_WIDTH, Sizes.MAIN_WINDOW_HEIGHT)
        self.setMinimumSize(Sizes.WINDOW_MIN_WIDTH, Sizes.WINDOW_MIN_HEIGHT)
        
        self.setStyleSheet(get_complete_stylesheet())
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(Sizes.BUTTON_PADDING_X, Sizes.BUTTON_PADDING_Y, 
                                  Sizes.BUTTON_PADDING_X, Sizes.BUTTON_PADDING_Y)
        layout.setSpacing(Sizes.BUTTON_PADDING_Y)
        central_widget.setLayout(layout)
        
        title = QLabel('Каталог товаров')
        setup_title_label(title)
        layout.addWidget(title)
        
        if self.user_info and self.user_info.get('RoleName') == 'Администратор':
            btn_layout = QHBoxLayout()
            btn_layout.setSpacing(Sizes.BUTTON_PADDING_Y)
            
            add_btn = QPushButton('✚ Добавить товар')
            add_btn.clicked.connect(self.add_product)
            btn_layout.addWidget(add_btn)
            
            edit_btn = QPushButton('✎ Редактировать')  
            edit_btn.clicked.connect(self.edit_product)
            btn_layout.addWidget(edit_btn)
            
            delete_btn = QPushButton('🗑 Удалить')
            setup_danger_button(delete_btn)
            delete_btn.clicked.connect(self.delete_product)
            btn_layout.addWidget(delete_btn)
            
            btn_layout.addStretch()
            layout.addLayout(btn_layout)
        
        self.products_table = QTableWidget()
        self.products_table.setColumnCount(8)
        self.products_table.setHorizontalHeaderLabels([
            'Фото', 'Артикул', 'Название', 'Цена', 'Скидка', 
            'Цена со скидкой', 'Количество', 'Категория'
        ])
        
        self.products_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.products_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.products_table.setAlternatingRowColors(True)
        
        header = self.products_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(7, QHeaderView.ResizeMode.ResizeToContents)
        
        self.products_table.setColumnWidth(0, 80)
        self.products_table.setColumnWidth(4, 80)
        self.products_table.setColumnWidth(6, 100)
        
        self.products_table.verticalHeader().setDefaultSectionSize(50)
        self.products_table.verticalHeader().setVisible(False)
        
        layout.addWidget(self.products_table)
        
    def load_products(self):
        print("НАЧИНАЕМ ЗАГРУЗКУ ТОВАРОВ...")
        
        try:
            db = DatabaseConnection()
            if not db.connect():
                print("Ошибка подключения к БД!")
                return
            
            repo = ProductRepository(db)
            products = repo.get_all_products()
            print(f"ПОЛУЧЕНО ТОВАРОВ: {len(products)}")
            
            if not products:
                print("НЕТ ТОВАРОВ!")
                return
            
            self.products_table.setRowCount(len(products))
            
            for i, product in enumerate(products):
                print(f"ДОБАВЛЯЕМ ТОВАР {i}: {product['Name']}")
                
                photo_item = QTableWidgetItem("📷")
                photo_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 0, photo_item)
                
                article_item = QTableWidgetItem(str(product['ArticleNumber']))
                article_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 1, article_item)
                
                name_item = QTableWidgetItem(str(product['Name']))
                self.products_table.setItem(i, 2, name_item)
                
                price_item = QTableWidgetItem(f"{float(product['Price']):.2f} ₽")
                price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 3, price_item)
                
                discount_item = QTableWidgetItem(f"{float(product['CurrentDiscount']):.1f}%")
                discount_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 4, discount_item)
                
                original_price = float(product['Price'])
                discount_percent = float(product['CurrentDiscount'])
                discounted_price = original_price * (1 - discount_percent / 100)
                disc_price_item = QTableWidgetItem(f"{discounted_price:.2f} ₽")
                disc_price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 5, disc_price_item)
                
                quantity_item = QTableWidgetItem(str(product['QuantityInStock']))
                quantity_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 6, quantity_item)
                
                category_item = QTableWidgetItem(str(product['CategoryName']))
                category_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.products_table.setItem(i, 7, category_item)
            
            print(f"ТАБЛИЦА ЗАПОЛНЕНА! СТРОК: {self.products_table.rowCount()}")
            
            self.products_table.update()
            self.products_table.repaint()
            
        except Exception as e:
            print(f"ОШИБКА: {e}")
            import traceback
            traceback.print_exc()
    
    def add_product(self):
        QMessageBox.information(self, "Добавление", "Функция добавления товара будет реализована")
    
    def edit_product(self):
        current_row = self.products_table.currentRow()
        if current_row >= 0:
            QMessageBox.information(self, "Редактирование", f"Редактируется товар в строке {current_row + 1}")
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите товар для редактирования")
    
    def delete_product(self):
        current_row = self.products_table.currentRow()
        if current_row >= 0:
            reply = QMessageBox.question(self, "Подтверждение", 
                                       f"Удалить товар в строке {current_row + 1}?",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                QMessageBox.information(self, "Удаление", "Функция удаления будет реализована")
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите товар для удаления")
