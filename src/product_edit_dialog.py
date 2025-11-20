from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
                             QLabel, QLineEdit, QPushButton, QComboBox, QSpinBox,
                             QDoubleSpinBox, QFileDialog, QMessageBox, QTextEdit,
                             QGroupBox, QFrame, QScrollArea)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPixmap, QIcon
import os
from db import DatabaseConnection, ProductRepository, CategoryRepository, ManufacturerRepository, SupplierRepository
from utils import resize_image
from styles import get_complete_stylesheet, setup_title_label, setup_secondary_button, Colors, Sizes, Spacing, Typography

class ProductEditDialog(QDialog):
    
    def __init__(self, db: DatabaseConnection, parent=None, product_article: str = None):
        super().__init__(parent)
        self.db = db
        self.product_article = product_article
        self.product_repo = ProductRepository(db)
        self.category_repo = CategoryRepository(db)
        self.manufacturer_repo = ManufacturerRepository(db)
        self.supplier_repo = SupplierRepository(db)
        self.new_image_path = ''
        self.old_image_path = ''
        
        self.init_ui()
        self.load_categories()
        
        if product_article:
            self.load_product_data()
    
    def init_ui(self):
        title = 'Редактирование товара' if self.product_article else 'Добавление товара'
        self.setWindowTitle(title)
        self.setMinimumSize(Sizes.DIALOG_WIDTH, Sizes.DIALOG_HEIGHT)
        self.setModal(True)
        
        screen = self.screen().availableGeometry()
        window_rect = self.frameGeometry()
        center_point = screen.center()
        window_rect.moveCenter(center_point)
        self.move(window_rect.topLeft())
        
        if os.path.exists('../assets/Icon.png'):
            self.setWindowIcon(QIcon('../assets/Icon.png'))
        elif os.path.exists('../assets/Icon.JPG'):
            self.setWindowIcon(QIcon('../assets/Icon.JPG'))
        elif os.path.exists('icon.ico'):
            self.setWindowIcon(QIcon('icon.ico'))
        
        self.setStyleSheet(get_complete_stylesheet())
        
        self.create_interface()
    
    def create_interface(self):
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(Spacing.LG)
        main_layout.setContentsMargins(Spacing.XL, Spacing.LG, Spacing.XL, Spacing.LG)
        
        title = 'Редактирование товара' if self.product_article else 'Добавление товара'
        title_label = QLabel(title)
        setup_title_label(title_label)
        main_layout.addWidget(title_label)
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        content_widget = QFrame()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(Spacing.LG)
        
        main_group = QGroupBox("Основная информация")
        main_form = QFormLayout(main_group)
        main_form.setSpacing(Spacing.MD)
        main_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.article_edit = QLineEdit()
        self.article_edit.setPlaceholderText("Введите артикул товара")
        main_form.addRow("Артикул*:", self.article_edit)
        
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Введите название товара")
        main_form.addRow("Название*:", self.name_edit)
        
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText("Введите описание товара")
        self.description_edit.setMaximumHeight(100)
        main_form.addRow("Описание:", self.description_edit)
        
        self.category_combo = QComboBox()
        main_form.addRow("Категория*:", self.category_combo)
        
        content_layout.addWidget(main_group)
        
        price_group = QGroupBox("Цена и скидки")
        price_form = QFormLayout(price_group)
        price_form.setSpacing(Spacing.MD)
        price_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.price_edit = QDoubleSpinBox()
        self.price_edit.setRange(0.01, 999999.99)
        self.price_edit.setDecimals(2)
        self.price_edit.setSuffix(" ₽")
        price_form.addRow("Цена*:", self.price_edit)
        
        self.max_discount_edit = QDoubleSpinBox()
        self.max_discount_edit.setRange(0.0, 100.0)
        self.max_discount_edit.setDecimals(1)
        self.max_discount_edit.setSuffix("%")
        price_form.addRow("Макс. скидка:", self.max_discount_edit)
        
        self.current_discount_edit = QDoubleSpinBox()
        self.current_discount_edit.setRange(0.0, 100.0)
        self.current_discount_edit.setDecimals(1)
        self.current_discount_edit.setSuffix("%")
        price_form.addRow("Действующая скидка:", self.current_discount_edit)
        
        content_layout.addWidget(price_group)
        
        stock_group = QGroupBox("Информация о складе")
        stock_form = QFormLayout(stock_group)
        stock_form.setSpacing(Spacing.MD)
        stock_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.quantity_edit = QSpinBox()
        self.quantity_edit.setRange(0, 99999)
        self.quantity_edit.setSuffix(" шт.")
        stock_form.addRow("Количество:", self.quantity_edit)
        
        content_layout.addWidget(stock_group)
        
        photo_group = QGroupBox("Фотография товара")
        photo_layout = QVBoxLayout(photo_group)
        photo_layout.setSpacing(Spacing.MD)
        
        preview_frame = QFrame()
        preview_frame.setFixedHeight(220)
        
        preview_layout = QVBoxLayout(preview_frame)
        preview_layout.setContentsMargins(Spacing.MD, Spacing.MD, Spacing.MD, Spacing.MD)
        
        self.photo_label = QLabel("Перетащите изображение сюда\nили нажмите кнопку ниже")
        self.photo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        preview_layout.addWidget(self.photo_label)
        
        photo_layout.addWidget(preview_frame)
        
        photo_btn_layout = QHBoxLayout()
        photo_btn_layout.addStretch()
        
        self.photo_button = QPushButton("📷 Предварительный просмотр изображения")
        self.photo_button.clicked.connect(self.select_photo)
        photo_btn_layout.addWidget(self.photo_button)
        
        photo_btn_layout.addStretch()
        photo_layout.addLayout(photo_btn_layout)
        
        content_layout.addWidget(photo_group)
        
        content_layout.addStretch()
        
        scroll_area.setWidget(content_widget)
        main_layout.addWidget(scroll_area)
        
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(Spacing.MD)
        buttons_layout.addStretch()
        
        self.cancel_button = QPushButton("❌ Отмена")
        setup_secondary_button(self.cancel_button)
        self.cancel_button.clicked.connect(self.reject)
        buttons_layout.addWidget(self.cancel_button)
        
        self.save_button = QPushButton("💾 Сохранить")
        self.save_button.clicked.connect(self.save_product)
        buttons_layout.addWidget(self.save_button)
        
        buttons_layout.addStretch()
        main_layout.addLayout(buttons_layout)

    def select_photo(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            'Выберите изображение товара', 
            '', 
            'Изображения (*.png *.jpg *.jpeg *.gif *.bmp);;Все файлы (*.*)'
        )
        
        if not file_path:
            return
        
        try:
            pixmap = QPixmap(file_path)
            if not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(380, 180, Qt.AspectRatioMode.KeepAspectRatio,
                                             Qt.TransformationMode.SmoothTransformation)
                self.photo_label.setPixmap(scaled_pixmap)
                
                self.new_image_path = file_path
            else:
                QMessageBox.critical(self, 'Ошибка', 'Не удалось загрузить изображение!')
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка загрузки изображения: {str(e)}')

    def load_categories(self):
        try:
            categories = self.category_repo.get_all_categories()
            self.category_combo.clear()
            self.category_combo.addItem("Выберите категорию...", None)
            
            for category in categories:
                category_key, category_name = category
                self.category_combo.addItem(category_name, category_key)
                
        except Exception as e:
            print(f"Ошибка загрузки категорий: {e}")
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить категории: {str(e)}')

    def load_product_data(self):
        try:
            product = self.product_repo.get_product_by_article(self.product_article)
            
            if not product:
                QMessageBox.critical(self, 'Ошибка', 'Товар не найден!')
                self.reject()
                return
            
            self.article_edit.setText(str(product.get('ArticleNumber', '')))
            self.name_edit.setText(str(product.get('Name', '')))
            self.description_edit.setPlainText(str(product.get('Description', '')))
            self.price_edit.setValue(float(product.get('Price', 0)))
            self.max_discount_edit.setValue(float(product.get('MaxDiscount', 0)))
            self.current_discount_edit.setValue(float(product.get('CurrentDiscount', 0)))
            self.quantity_edit.setValue(int(product.get('QuantityInStock', 0)))
            
            category_id = product.get('CategoryId')
            if category_id:
                for i in range(1, self.category_combo.count()):
                    if self.category_combo.itemData(i) == category_id:
                        self.category_combo.setCurrentIndex(i)
                        break
            
            photo = product.get('Photo')
            if photo:
                self.old_image_path = photo
                self.photo_label.setText("🖼️ Изображения отключены")
                    
        except Exception as e:
            print(f"Ошибка загрузки данных товара: {e}")
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить данные товара: {str(e)}')

    def save_product(self):
        article = self.article_edit.text().strip()
        name = self.name_edit.text().strip()
        price = self.price_edit.value()
        category_id = self.category_combo.currentData()
        
        if not article:
            QMessageBox.warning(self, '⚠️ Внимание', 'Введите артикул товара!')
            self.article_edit.setFocus()
            return
        
        if not name:
            QMessageBox.warning(self, '⚠️ Внимание', 'Введите название товара!')
            self.name_edit.setFocus()
            return
        
        if price <= 0:
            QMessageBox.warning(self, '⚠️ Внимание', 'Цена должна быть больше 0!')
            self.price_edit.setFocus()
            return
            
        if category_id is None:
            QMessageBox.warning(self, '⚠️ Внимание', 'Выберите категорию!')
            self.category_combo.setFocus()
            return
        
        description = self.description_edit.toPlainText().strip()
        max_discount = self.max_discount_edit.value()
        current_discount = self.current_discount_edit.value()
        quantity = self.quantity_edit.value()
        image_path = ''
        
        try:
            if self.product_id:
                success = self.product_repo.update_product(
                    article=article,
                    name=name,
                    price=price,
                    max_discount=max_discount,
                    current_discount=current_discount,
                    quantity=quantity,
                    category_id=category_id,
                    manufacturer_id=1,
                    supplier_id=1,
                    unit_id=1,
                    description=description,
                    photo=image_path if image_path else ''
                )
                
                if success:
                    QMessageBox.information(self, '✅ Успех', 'Товар успешно обновлен!')
                    self.accept()
                else:
                    QMessageBox.critical(self, '❌ Ошибка', 'Не удалось обновить товар!\nВозможно, артикул уже используется.')
            else:
                success = self.product_repo.add_product(
                    article=article,
                    name=name,
                    price=price,
                    max_discount=max_discount,
                    current_discount=current_discount,
                    quantity=quantity,
                    category_id=category_id,
                    manufacturer_id=1,
                    supplier_id=1,
                    unit_id=1,
                    description=description,
                    photo=image_path if image_path else ''
                )
                
                if success:
                    QMessageBox.information(self, '✅ Успех', 'Товар успешно добавлен!')
                    self.accept()
                else:
                    QMessageBox.critical(self, '❌ Ошибка', 'Не удалось добавить товар!\nВозможно, артикул уже используется.')
                    
        except Exception as e:
            print(f"Ошибка сохранения товара: {e}")
            QMessageBox.critical(self, '❌ Ошибка', f'Не удалось сохранить товар: {str(e)}')
