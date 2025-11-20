from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIcon, QPixmap
import os
from db import DatabaseConnection, UserRepository
from styles import get_complete_stylesheet, Colors, Sizes, Spacing, Typography


class LoginWindow(QWidget):
    login_successful = pyqtSignal(dict)
    guest_mode = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.init_database()
    
    def init_ui(self):
        self.setWindowTitle('Авторизация - ООО «Обувь»')
        self.setFixedSize(Sizes.LOGIN_WINDOW_WIDTH, Sizes.LOGIN_WINDOW_HEIGHT)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowMaximizeButtonHint)
        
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
        
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        for icon_path in icon_paths:
            if os.path.exists(icon_path):
                logo_label = QLabel()
                pixmap = QPixmap(icon_path)
                scaled_pixmap = pixmap.scaled(80, 80, Qt.AspectRatioMode.KeepAspectRatio, 
                                             Qt.TransformationMode.SmoothTransformation)
                logo_label.setPixmap(scaled_pixmap)
                logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                main_layout.addWidget(logo_label)
                break
        
        title_label = QLabel('Вход в систему')
        title_font = QFont('Times New Roman', 14, QFont.Weight.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title_label)
        
        main_layout.addSpacing(10)
        
        login_label = QLabel('Логин:')
        main_layout.addWidget(login_label)
        
        self.login_edit = QLineEdit()
        self.login_edit.setPlaceholderText('Введите логин')
        main_layout.addWidget(self.login_edit)
        
        password_label = QLabel('Пароль:')
        main_layout.addWidget(password_label)
        
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText('Введите пароль')
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.returnPressed.connect(self.on_login_clicked)
        main_layout.addWidget(self.password_edit)
        
        main_layout.addSpacing(10)
        
        self.login_button = QPushButton('Войти')
        self.login_button.clicked.connect(self.on_login_clicked)
        main_layout.addWidget(self.login_button)
        
        self.guest_button = QPushButton('Войти как гость')
        self.guest_button.clicked.connect(self.on_guest_clicked)
        main_layout.addWidget(self.guest_button)
        
        main_layout.addStretch()
        
        self.setLayout(main_layout)
    
    def init_database(self):
        self.db = DatabaseConnection()
        if not self.db.connect():
            QMessageBox.critical(self, 'Ошибка', 
                               'Не удалось подключиться к базе данных PostgreSQL!')
            self.close()
    
    def on_login_clicked(self):
        login = self.login_edit.text().strip()
        password = self.password_edit.text()
        
        if not login or not password:
            QMessageBox.warning(self, 'Внимание', 'Заполните все поля!')
            return
        
        user_repo = UserRepository(self.db)
        user = user_repo.authenticate(login, password)
        
        if user is None:
            QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль!')
            self.password_edit.clear()
            return
        
        if password != user['Password']:
            QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль!')
            self.password_edit.clear()
            return
        
        self.login_successful.emit(user)
        self.close()
    
    def on_guest_clicked(self):
        self.guest_mode.emit()
        self.close()
    
    def closeEvent(self, event):
        if self.db:
            self.db.disconnect()
        event.accept()
