from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class Colors:
    PRIMARY = "#10B981"        # Emerald-500
    PRIMARY_HOVER = "#059669"  # Emerald-600
    PRIMARY_LIGHT = "#D1FAE5"  # Emerald-100
    SECONDARY = "#6366F1"      # Indigo-500
    
    WHITE = "#FFFFFF"
    BLACK = "#000000"
    GRAY_50 = "#F9FAFB"
    GRAY_100 = "#F3F4F6"
    GRAY_200 = "#E5E7EB"
    GRAY_300 = "#D1D5DB"
    GRAY_400 = "#9CA3AF"
    GRAY_500 = "#6B7280"
    GRAY_600 = "#4B5563"
    GRAY_700 = "#374151"
    GRAY_800 = "#1F2937"
    GRAY_900 = "#111827"
    
    SUCCESS = "#10B981"
    WARNING = "#F59E0B"
    ERROR = "#EF4444"
    INFO = "#3B82F6"
    
    BACKGROUND = "#FFFFFF"
    SURFACE = "#F9FAFB"
    PANEL = "#F3F4F6"
    
    BORDER = "#E5E7EB"
    BORDER_FOCUS = "#10B981"

class Spacing:
    XS = 4    # 0.25rem
    SM = 8    # 0.5rem
    MD = 16   # 1rem
    LG = 24   # 1.5rem
    XL = 32   # 2rem
    XXL = 48  # 3rem
    XXXL = 64 # 4rem
    
    # Совместимость со старым кодом
    TINY = 4
    SMALL = 8
    MEDIUM = 16
    LARGE = 24
    EXTRA_LARGE = 32
    HUGE = 48

class Sizes:
    BUTTON_HEIGHT = 44
    BUTTON_PADDING_X = 24
    BUTTON_PADDING_Y = 12
    
    INPUT_HEIGHT = 44
    INPUT_PADDING_X = 16
    INPUT_PADDING_Y = 12
    
    RADIUS_SM = 6
    RADIUS_MD = 8
    RADIUS_LG = 12
    RADIUS_XL = 16
    
    BORDER_WIDTH = 1
    BORDER_WIDTH_FOCUS = 2
    
    WINDOW_MIN_WIDTH = 1000
    WINDOW_MIN_HEIGHT = 700
    DIALOG_WIDTH = 600
    DIALOG_HEIGHT = 700
    
    MAIN_WINDOW_WIDTH = 1200
    MAIN_WINDOW_HEIGHT = 800
    LOGIN_WINDOW_WIDTH = 500
    LOGIN_WINDOW_HEIGHT = 600

class Typography:
    FONT_FAMILY = "Segoe UI, system-ui, -apple-system, sans-serif"
    FONT_FAMILY_MONO = "Consolas, Monaco, monospace"
    
    TEXT_XS = 12
    TEXT_SM = 14
    TEXT_BASE = 16
    TEXT_LG = 18
    TEXT_XL = 20
    TEXT_2XL = 24
    TEXT_3XL = 30
    
    WEIGHT_NORMAL = 400
    WEIGHT_MEDIUM = 500
    WEIGHT_SEMIBOLD = 600
    WEIGHT_BOLD = 700

def get_complete_stylesheet():
    """Полный современный стиль приложения"""
    return f"""
        QApplication {{
            font-family: "{Typography.FONT_FAMILY}";
            font-size: {Typography.TEXT_BASE}px;
            color: {Colors.GRAY_900};
        }}
        
        QMainWindow, QDialog, QWidget {{
            background-color: {Colors.BACKGROUND};
            font-family: "{Typography.FONT_FAMILY}";
            font-size: {Typography.TEXT_BASE}px;
            color: {Colors.GRAY_900};
        }}
        
        QPushButton {{
            background-color: {Colors.PRIMARY};
            color: {Colors.WHITE};
            border: {Sizes.BORDER_WIDTH}px solid {Colors.PRIMARY};
            border-radius: {Sizes.RADIUS_MD}px;
            padding: {Sizes.BUTTON_PADDING_Y}px {Sizes.BUTTON_PADDING_X}px;
            font-family: "{Typography.FONT_FAMILY}";
            font-size: {Typography.TEXT_SM}px;
            font-weight: {Typography.WEIGHT_MEDIUM};
            min-height: {Sizes.BUTTON_HEIGHT}px;
            min-width: 120px;
        }}
        
        QPushButton:hover {{
            background-color: {Colors.PRIMARY_HOVER};
            border-color: {Colors.PRIMARY_HOVER};
        }}
        
        QPushButton:pressed {{
            background-color: {Colors.PRIMARY_HOVER};
        }}
        
        QPushButton:disabled {{
            background-color: {Colors.GRAY_300};
            color: {Colors.GRAY_500};
            border-color: {Colors.GRAY_300};
        }}
        
        QPushButton[class="secondary"] {{
            background-color: {Colors.WHITE};
            color: {Colors.GRAY_700};
            border: {Sizes.BORDER_WIDTH}px solid {Colors.GRAY_300};
        }}
        
        QPushButton[class="secondary"]:hover {{
            background-color: {Colors.GRAY_50};
            border-color: {Colors.GRAY_400};
        }}
        
        QPushButton[class="danger"] {{
            background-color: {Colors.ERROR};
            border-color: {Colors.ERROR};
        }}
        
        QPushButton[class="danger"]:hover {{
            background-color: #DC2626;
            border-color: #DC2626;
        }}
        
        QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox {{
            background-color: {Colors.WHITE};
            border: {Sizes.BORDER_WIDTH}px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_MD}px;
            padding: {Sizes.INPUT_PADDING_Y}px {Sizes.INPUT_PADDING_X}px;
            font-family: "{Typography.FONT_FAMILY}";
            font-size: {Typography.TEXT_SM}px;
            color: {Colors.GRAY_900};
            min-height: {Sizes.INPUT_HEIGHT}px;
        }}
        
        QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
            border: {Sizes.BORDER_WIDTH_FOCUS}px solid {Colors.BORDER_FOCUS};
            outline: none;
        }}
        
        QComboBox {{
            background-color: {Colors.WHITE};
            border: {Sizes.BORDER_WIDTH}px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_MD}px;
            padding: {Sizes.INPUT_PADDING_Y}px {Sizes.INPUT_PADDING_X}px;
            font-family: "{Typography.FONT_FAMILY}";
            font-size: {Typography.TEXT_SM}px;
            color: {Colors.GRAY_900};
            min-height: {Sizes.INPUT_HEIGHT}px;
        }}
        
        QComboBox:focus {{
            border: {Sizes.BORDER_WIDTH_FOCUS}px solid {Colors.BORDER_FOCUS};
            outline: none;
        }}
        
        QComboBox::drop-down {{
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: 30px;
            border-left-width: 1px;
            border-left-color: {Colors.BORDER};
            border-left-style: solid;
            border-top-right-radius: {Sizes.RADIUS_MD}px;
            border-bottom-right-radius: {Sizes.RADIUS_MD}px;
            background-color: {Colors.GRAY_50};
        }}
        
        QComboBox::drop-down:hover {{
            background-color: {Colors.GRAY_100};
        }}
        
        QComboBox::drop-down::down-arrow {{
            width: 12px;
            height: 12px;
            border-left: 2px solid {Colors.GRAY_600};
            border-bottom: 2px solid {Colors.GRAY_600};
            margin-top: -3px;
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {Colors.WHITE};
            border: 2px solid {Colors.BORDER_FOCUS};
            border-radius: {Sizes.RADIUS_MD}px;
            selection-background-color: {Colors.PRIMARY_LIGHT};
            padding: {Spacing.SM}px;
            font-size: {Typography.TEXT_SM}px;
            outline: none;
        }}
        
        QComboBox QAbstractItemView::item {{
            padding: {Spacing.SM}px {Spacing.MD}px;
            border: none;
            border-radius: {Sizes.RADIUS_SM}px;
            margin: 2px;
        }}
        
        QComboBox QAbstractItemView::item:selected {{
            background-color: {Colors.PRIMARY_LIGHT};
            color: {Colors.GRAY_900};
        }}
        
        QComboBox QAbstractItemView::item:hover {{
            background-color: {Colors.GRAY_50};
        }}
        
        QLabel {{
            color: {Colors.GRAY_900};
            font-family: "{Typography.FONT_FAMILY}";
            font-size: {Typography.TEXT_SM}px;
            font-weight: {Typography.WEIGHT_MEDIUM};
        }}
        
        QLabel[class="title"] {{
            font-size: {Typography.TEXT_2XL}px;
            font-weight: {Typography.WEIGHT_BOLD};
            color: {Colors.GRAY_900};
            padding: {Spacing.LG}px;
            background-color: {Colors.SURFACE};
            border: 1px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_LG}px;
            margin: {Spacing.MD}px 0px;
        }}
        
        QFrame[class="panel"] {{
            background-color: {Colors.SURFACE};
            border: 1px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_LG}px;
            padding: {Spacing.LG}px;
            margin: {Spacing.MD}px 0px;
        }}
        
        QGroupBox {{
            font-size: {Typography.TEXT_BASE}px;
            font-weight: {Typography.WEIGHT_SEMIBOLD};
            color: {Colors.GRAY_900};
            border: 1px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_LG}px;
            margin-top: {Spacing.MD}px;
            padding-top: {Spacing.MD}px;
            background-color: {Colors.WHITE};
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: {Spacing.MD}px;
            padding: 0 {Spacing.SM}px;
            background-color: {Colors.WHITE};
            color: {Colors.GRAY_900};
        }}
        
        QTableWidget {{
            background-color: {Colors.WHITE};
            border: 1px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_LG}px;
            gridline-color: {Colors.BORDER};
            font-size: {Typography.TEXT_SM}px;
            selection-background-color: {Colors.PRIMARY_LIGHT};
        }}
        
        QTableWidget::item {{
            padding: {Spacing.MD}px;
            border: none;
            border-bottom: 1px solid {Colors.BORDER};
        }}
        
        QTableWidget::item:selected {{
            background-color: {Colors.PRIMARY_LIGHT};
            color: {Colors.GRAY_900};
        }}
        
        QHeaderView::section {{
            background-color: {Colors.SURFACE};
            color: {Colors.GRAY_700};
            padding: {Spacing.MD}px;
            border: none;
            border-bottom: 1px solid {Colors.BORDER};
            border-right: 1px solid {Colors.BORDER};
            font-size: {Typography.TEXT_SM}px;
            font-weight: {Typography.WEIGHT_SEMIBOLD};
        }}
        
        QCheckBox {{
            color: {Colors.GRAY_900};
            font-size: {Typography.TEXT_SM}px;
            font-weight: {Typography.WEIGHT_MEDIUM};
            spacing: {Spacing.SM}px;
        }}
        
        QCheckBox::indicator {{
            width: 20px;
            height: 20px;
            border: {Sizes.BORDER_WIDTH}px solid {Colors.BORDER};
            border-radius: {Sizes.RADIUS_SM}px;
            background-color: {Colors.WHITE};
        }}
        
        QCheckBox::indicator:checked {{
            background-color: {Colors.PRIMARY};
            border-color: {Colors.PRIMARY};
        }}
    """

def setup_title_label(label, text=""):
    if text:
        label.setText(text)
    label.setProperty("class", "title")
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)

def setup_panel_frame(frame):
    frame.setProperty("class", "panel")

def setup_secondary_button(button):
    button.setProperty("class", "secondary")

def setup_danger_button(button):
    button.setProperty("class", "danger")