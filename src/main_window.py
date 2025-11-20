from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QFrame, QGridLayout)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QIcon, QPixmap
import os
from styles import get_complete_stylesheet, setup_title_label, setup_panel_frame, setup_secondary_button, Colors, Sizes, Spacing


class MainWindow(QMainWindow):
    show_products = pyqtSignal()
    show_orders = pyqtSignal()
    logout = pyqtSignal()
    
    def __init__(self, user_info: dict = None):
        super().__init__()
        self.user_info = user_info
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('ООО «Обувь» - Главное окно')
        self.setMinimumSize(Sizes.MAIN_WINDOW_WIDTH, Sizes.MAIN_WINDOW_HEIGHT)
        
        screen = self.screen().availableGeometry()
        window_rect = self.frameGeometry()
        center_point = screen.center()
        window_rect.moveCenter(center_point)
        self.move(window_rect.topLeft())
        
        icon_paths = ['../assets/Icon.png', '../assets/Icon.JPG', '../assets/icon.ico']
        for icon_path in icon_paths:
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
                break
        
        self.setStyleSheet(get_complete_stylesheet())
        self.create_interface()
    
    def create_interface(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(Spacing.LG)
        main_layout.setContentsMargins(Spacing.XL, Spacing.LG, Spacing.XL, Spacing.LG)
        
        icon_paths = ['../assets/Icon.png', '../assets/Icon.JPG', '../assets/icon.ico']
        for icon_path in icon_paths:
            if os.path.exists(icon_path):
                logo_label = QLabel()
                pixmap = QPixmap(icon_path)
                scaled_pixmap = pixmap.scaled(120, 120, Qt.AspectRatioMode.KeepAspectRatio,
                                             Qt.TransformationMode.SmoothTransformation)
                logo_label.setPixmap(scaled_pixmap)
                logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                main_layout.addWidget(logo_label)
                break
        
        welcome_text = 'Добро пожаловать в систему управления!' if not self.user_info else \
                      f'Добро пожаловать, {self.user_info.get("FIO", "Пользователь")}!'
        welcome_label = QLabel(welcome_text)
        setup_title_label(welcome_label)
        main_layout.addWidget(welcome_label)
        
        if self.user_info:
            role_text = f'Роль: {self.user_info.get("RoleName", "Пользователь")}'
            role_label = QLabel(role_text)
            role_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            role_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {Sizes.INPUT_PADDING_X}px;
                    color: {Colors.GRAY_600};
                    margin: {Spacing.SM}px 0px;
                }}
            """)
            main_layout.addWidget(role_label)
        
        actions_frame = QFrame()
        setup_panel_frame(actions_frame)
        actions_layout = QGridLayout(actions_frame)
        actions_layout.setSpacing(Spacing.MD)
        actions_layout.setContentsMargins(Spacing.LG, Spacing.LG, Spacing.LG, Spacing.LG)
        
        products_button = QPushButton('📦 Каталог товаров')
        products_button.setToolTip('Просмотр и управление товарами')
        products_button.clicked.connect(self.on_show_products)
        products_button.setMinimumHeight(60)
        actions_layout.addWidget(products_button, 0, 0)
        
        if self.user_info and self.user_info.get('RoleName') in ['Менеджер', 'Администратор']:
            orders_button = QPushButton('📋 Управление заказами')
            orders_button.setToolTip('Просмотр и обработка заказов')
            orders_button.clicked.connect(self.on_show_orders)
            orders_button.setMinimumHeight(60)
            actions_layout.addWidget(orders_button, 0, 1)
        
        main_layout.addWidget(actions_frame)
        
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BORDER};
                border: none;
                height: 1px;
                margin: {Spacing.LG}px {Spacing.XXL}px;
            }}
        """)
        main_layout.addWidget(separator)
        
        logout_layout = QHBoxLayout()
        logout_layout.addStretch()
        
        logout_button = QPushButton('🚪 Выйти из системы')
        setup_secondary_button(logout_button)
        logout_button.setToolTip('Выход и возврат к авторизации')
        logout_button.clicked.connect(self.on_logout)
        logout_button.setMinimumHeight(50)
        logout_layout.addWidget(logout_button)
        
        logout_layout.addStretch()
        main_layout.addLayout(logout_layout)
        
        main_layout.addStretch()
    
    def on_show_products(self):
        self.show_products.emit()
    
    def on_show_orders(self):
        self.show_orders.emit()
    
    def on_logout(self):
        self.logout.emit()
        self.close()
