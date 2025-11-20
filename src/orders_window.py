
import os
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from db import DatabaseConnection, OrderRepository
from styles import get_complete_stylesheet, setup_title_label, setup_danger_button, Colors, Sizes, Typography

class OrdersWindow(QMainWindow):
    def __init__(self, user_info=None):
        super().__init__()
        self.user_info = user_info
        
        self.db = DatabaseConnection() 
        if not self.db.connect():
            print("ОШИБКА подключения к БД!")
            return
            
        self.order_repo = OrderRepository(self.db)
        
        self.init_ui()
        self.load_orders()
        
    def init_ui(self):
        self.setWindowTitle('Управление заказами')
        self.setGeometry(100, 100, Sizes.MAIN_WINDOW_WIDTH + 200, Sizes.MAIN_WINDOW_HEIGHT)
        self.setMinimumSize(Sizes.WINDOW_MIN_WIDTH + 200, Sizes.WINDOW_MIN_HEIGHT)
        
        self.setStyleSheet(get_complete_stylesheet())
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(Sizes.BUTTON_PADDING_X, Sizes.BUTTON_PADDING_Y, 
                                  Sizes.BUTTON_PADDING_X, Sizes.BUTTON_PADDING_Y)
        layout.setSpacing(Sizes.BUTTON_PADDING_Y)
        central_widget.setLayout(layout)
        
        title = QLabel('Управление заказами')
        setup_title_label(title)
        layout.addWidget(title)
        
        if self.user_info and self.user_info.get('RoleName') in ['Администратор', 'Менеджер']:
            btn_layout = QHBoxLayout()
            btn_layout.setSpacing(Sizes.BUTTON_PADDING_Y)
            
            if self.user_info.get('RoleName') == 'Администратор':
                add_btn = QPushButton('✚ Новый заказ')
                add_btn.clicked.connect(self.add_order)
                btn_layout.addWidget(add_btn)
                
                edit_btn = QPushButton('✎ Редактировать')  
                edit_btn.clicked.connect(self.edit_order)
                btn_layout.addWidget(edit_btn)
                
                delete_btn = QPushButton('🗑 Удалить')
                setup_danger_button(delete_btn)
                delete_btn.clicked.connect(self.delete_order)
                btn_layout.addWidget(delete_btn)
            
            if self.user_info.get('RoleName') == 'Менеджер':
                status_btn = QPushButton('🔄 Изменить статус')
                status_btn.clicked.connect(self.change_status)
                btn_layout.addWidget(status_btn)
            
            btn_layout.addStretch()
            layout.addLayout(btn_layout)
        
        self.orders_table = QTableWidget()
        self.orders_table.setColumnCount(9)
        self.orders_table.setHorizontalHeaderLabels([
            '№ Заказа', 'Артикул', 'Дата заказа', 'Дата доставки', 'ФИО клиента',
            'Статус', 'Код получения', 'Точка доставки', 'Адрес'
        ])
        
        self.orders_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.orders_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.orders_table.setAlternatingRowColors(True)
        
        header = self.orders_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(7, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(8, QHeaderView.ResizeMode.Stretch)
        
        self.orders_table.setColumnWidth(0, 100)
        self.orders_table.setColumnWidth(6, 120)
        
        self.orders_table.verticalHeader().setDefaultSectionSize(50)
        self.orders_table.verticalHeader().setVisible(False)
        
        layout.addWidget(self.orders_table)
        
    def load_orders(self):
        try:
            db = DatabaseConnection()
            if not db.connect():
                print("Ошибка подключения к БД!")
                return
            
            repo = OrderRepository(db)
            orders = repo.get_all_orders()
            
            if not orders:
                return
            
            self.orders_table.setRowCount(len(orders))
            
            for i, order in enumerate(orders):
                print(f"ДОБАВЛЯЕМ ЗАКАЗ {i}: {order['OrderArticle']}")
                
                order_num = QTableWidgetItem(str(order['OrderNumber']))
                order_num.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                order_num.setFont(QFont("", 11, QFont.Weight.Bold))
                self.orders_table.setItem(i, 0, order_num)
                
                article_item = QTableWidgetItem(str(order['OrderArticle']))
                article_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.orders_table.setItem(i, 1, article_item)
                
                order_date = QTableWidgetItem(str(order['OrderDate'].date()) if order['OrderDate'] else "")
                order_date.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.orders_table.setItem(i, 2, order_date)
                
                delivery_date = QTableWidgetItem(str(order['DeliveryDate'].date()) if order['DeliveryDate'] else "")
                delivery_date.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.orders_table.setItem(i, 3, delivery_date)
                
                fio_item = QTableWidgetItem(str(order['ClientFIO']))
                self.orders_table.setItem(i, 4, fio_item)
                
                status_item = QTableWidgetItem(str(order['Status']))
                status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                status = str(order['Status'])
                if status == 'Новый':
                    status_item.setForeground(QColor("#10B981"))
                elif status == 'В обработке':
                    status_item.setForeground(QColor("#F59E0B"))
                elif status == 'Готов к отправке':
                    status_item.setForeground(QColor("#3B82F6"))
                elif status == 'Отправлен':
                    status_item.setForeground(QColor("#6B7280"))
                else:
                    status_item.setForeground(QColor("#374151"))
                self.orders_table.setItem(i, 5, status_item)
                
                code_item = QTableWidgetItem(str(order['ReceiptCode']))
                code_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                code_item.setFont(QFont("Courier", 10, QFont.Weight.Bold))
                self.orders_table.setItem(i, 6, code_item)
                
                pp_item = QTableWidgetItem(str(order['PickupPointId']))
                pp_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.orders_table.setItem(i, 7, pp_item)
                
                addr_item = QTableWidgetItem(str(order['PickupAddress']))
                self.orders_table.setItem(i, 8, addr_item)
            
            self.orders_table.update()
            self.orders_table.repaint()
            
        except Exception as e:
            print(f"ОШИБКА: {e}")
            import traceback
            traceback.print_exc()
    
    def add_order(self):
        QMessageBox.information(self, "Добавление", "Функция добавления заказа будет реализована")
    
    def edit_order(self):
        current_row = self.orders_table.currentRow()
        if current_row >= 0:
            QMessageBox.information(self, "Редактирование", f"Редактируется заказ в строке {current_row + 1}")
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите заказ для редактирования")
    
    def delete_order(self):
        current_row = self.orders_table.currentRow()
        if current_row >= 0:
            reply = QMessageBox.question(self, "Подтверждение", 
                                       f"Удалить заказ в строке {current_row + 1}?",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                QMessageBox.information(self, "Удаление", "Функция удаления будет реализована")
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите заказ для удаления")
    
    def change_status(self):
        current_row = self.orders_table.currentRow()
        if current_row >= 0:
            statuses = ['Новый', 'В обработке', 'Готов к отправке', 'Отправлен', 'Доставлен']
            status, ok = QInputDialog.getItem(
                self, "Изменение статуса", "Выберите новый статус:",
                statuses, 0, False
            )
            if ok and status:
                QMessageBox.information(self, "Статус", f"Статус изменен на: {status}")
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите заказ для изменения статуса")
