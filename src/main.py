import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont
from login_window import LoginWindow
from main_window import MainWindow
from products_window import ProductsWindow
from orders_window import OrdersWindow


class Application:
    
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.current_window = None
        self.user_info = None
        
        self.init_resources()
        
        font = QFont('Times New Roman', 11)
        self.app.setFont(font)
        
        self.show_login()
    
    def init_resources(self):
        assets_dir = os.path.join(os.path.dirname(__file__), '..', 'assets')
        if not os.path.exists(assets_dir):
            os.makedirs(assets_dir)
    
    def show_login(self):
        login_window = LoginWindow()
        login_window.login_successful.connect(self.on_login_successful)
        login_window.guest_mode.connect(self.on_guest_mode)
        login_window.show()
        self.current_window = login_window
    
    def on_login_successful(self, user_info: dict):
        self.user_info = user_info
        self.show_main_window()
    
    def on_guest_mode(self):
        self.user_info = None
        self.show_products_window()
    
    def show_main_window(self):
        main_window = MainWindow(self.user_info)
        main_window.show_products.connect(self.show_products_window)
        main_window.show_orders.connect(self.show_orders_window)
        main_window.logout.connect(self.on_logout)
        main_window.show()
        self.current_window = main_window
    
    def show_products_window(self):
        products_window = ProductsWindow(self.user_info)
        products_window.show()
        self.current_window = products_window
    
    def show_orders_window(self):
        if self.user_info and self.user_info['RoleName'] in ['Администратор', 'Менеджер']:
            orders_window = OrdersWindow(self.user_info)
            orders_window.show()
            self.current_window = orders_window
    
    def on_logout(self):
        self.user_info = None
        self.show_login()
    
    def run(self):
        return self.app.exec()


def main():
    app = Application()
    sys.exit(app.run())


if __name__ == '__main__':
    main()
