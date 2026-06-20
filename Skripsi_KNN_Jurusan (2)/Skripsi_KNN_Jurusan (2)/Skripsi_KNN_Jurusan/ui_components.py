"""
UI Utilities dan Custom Widgets untuk aplikasi
Membantu membangun antarmuka yang konsisten dengan tema modern
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QLineEdit, QComboBox, QFrame, QScrollArea
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon, QPixmap, QColor, QPainter, QBrush, QPen
from theme import GLOBAL_STYLESHEET, COLORS


class GlassFrame(QFrame):
    """Custom Frame dengan efek glassmorphism"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 15px;
            }
        """)
        self.setObjectName("glass")


class GradientButton(QPushButton):
    """Custom Button dengan gradient dan efek hover yang mulus"""
    
    def __init__(self, text="", parent=None, size="medium"):
        super().__init__(text, parent)
        self.size = size
        
        if size == "large":
            self.setMinimumHeight(45)
            self.setMinimumWidth(200)
            font = QFont()
            font.setPointSize(11)
            font.setBold(True)
            self.setFont(font)
        elif size == "medium":
            self.setMinimumHeight(40)
            self.setMinimumWidth(120)
            font = QFont()
            font.setPointSize(10)
            font.setBold(True)
            self.setFont(font)
        else:  # small
            self.setMinimumHeight(35)
            self.setMinimumWidth(80)
            font = QFont()
            font.setPointSize(9)
            self.setFont(font)
        
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                           stop:0 #8B5CF6, stop:1 #EC4899);
                color: white;
                border: none;
                border-radius: 12px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                           stop:0 #A78BFA, stop:1 #F472B6);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                           stop:0 #7C3AED, stop:1 #DB2777);
            }
        """)


class ModernLineEdit(QLineEdit):
    """Custom LineEdit dengan styling modern"""
    
    def __init__(self, placeholder="", parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setMinimumHeight(40)
        self.setStyleSheet("""
            QLineEdit {
                background: rgba(255, 255, 255, 0.08);
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.15);
                border-radius: 10px;
                padding: 8px 12px;
                font-size: 10pt;
                selection-background-color: #8B5CF6;
            }
            QLineEdit:focus {
                background: rgba(255, 255, 255, 0.12);
                border: 2px solid #8B5CF6;
            }
            QLineEdit::placeholder {
                color: rgba(255, 255, 255, 0.5);
            }
        """)


class ModernComboBox(QComboBox):
    """Custom ComboBox dengan styling modern"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(40)
        self.setStyleSheet("""
            QComboBox {
                background: rgba(255, 255, 255, 0.08);
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.15);
                border-radius: 10px;
                padding: 6px 10px;
                font-size: 10pt;
            }
            QComboBox:focus {
                border: 2px solid #8B5CF6;
                background: rgba(255, 255, 255, 0.12);
            }
            QComboBox::drop-down {
                border: none;
                background: rgba(139, 92, 246, 0.3);
                border-radius: 8px;
                width: 30px;
            }
            QAbstractItemView {
                background: #2D1B3D;
                color: white;
                selection-background-color: #8B5CF6;
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 8px;
            }
        """)


class ModernLabel(QLabel):
    """Custom Label dengan styling modern"""
    
    def __init__(self, text="", style="normal", parent=None):
        super().__init__(text, parent)
        
        font = QFont()
        font.setFamily("Segoe UI")
        
        if style == "title":
            font.setPointSize(20)
            font.setBold(True)
            self.setStyleSheet("color: #FFFFFF;")
        elif style == "subtitle":
            font.setPointSize(13)
            font.setBold(True)
            self.setStyleSheet("color: #E0E0E0;")
        elif style == "header":
            font.setPointSize(12)
            font.setBold(True)
            self.setStyleSheet("color: #A78BFA;")
        elif style == "hint":
            font.setPointSize(8)
            self.setStyleSheet("color: rgba(255, 255, 255, 0.7);")
        else:  # normal
            font.setPointSize(10)
            self.setStyleSheet("color: #FFFFFF;")
        
        self.setFont(font)


class StatCard(GlassFrame):
    """Card untuk menampilkan statistik"""
    
    def __init__(self, title="", value="", icon_path=None, parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)
        
        # Title
        title_label = ModernLabel(title, style="subtitle")
        layout.addWidget(title_label)
        
        # Value
        value_label = QLabel(value)
        value_label.setStyleSheet("""
            QLabel {
                color: #A78BFA;
                font-size: 24pt;
                font-weight: bold;
            }
        """)
        layout.addWidget(value_label)
        
        layout.addStretch()


class ModernDataTable(QFrame):
    """Frame untuk membungkus tabel dengan styling modern"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 15px;
                padding: 20px;
            }
        """)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(15)


class ActionButtonGroup(QFrame):
    """Frame untuk mengelompokkan tombol aksi"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setStyleSheet("""
            QFrame {
                background: transparent;
                border: none;
            }
        """)
        
        self.layout = QHBoxLayout(self)
        self.layout.setSpacing(10)
        self.layout.setContentsMargins(0, 0, 0, 0)


def create_app_stylesheet():
    """Membuat stylesheet aplikasi lengkap"""
    return GLOBAL_STYLESHEET


def setup_application_theme(app):
    """Setup tema untuk seluruh aplikasi"""
    app.setStyle('Fusion')
    app.setStyleSheet(create_app_stylesheet())


def get_primary_gradient_button(text="", parent=None):
    """Helper untuk membuat primary gradient button"""
    btn = GradientButton(text, parent, size="medium")
    return btn


def get_secondary_button(text="", parent=None):
    """Helper untuk membuat secondary button"""
    btn = QPushButton(text, parent)
    btn.setMinimumHeight(40)
    btn.setStyleSheet("""
        QPushButton {
            background: rgba(255, 255, 255, 0.1);
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 10px;
            padding: 8px 16px;
            font-weight: bold;
            font-size: 10pt;
        }
        QPushButton:hover {
            background: rgba(255, 255, 255, 0.15);
            border: 1px solid rgba(255, 255, 255, 0.3);
        }
        QPushButton:pressed {
            background: rgba(255, 255, 255, 0.1);
        }
    """)
    btn.setCursor(Qt.PointingHandCursor)
    return btn


def create_welcome_header(name=""):
    """Membuat welcome header section"""
    frame = GlassFrame()
    frame.setMinimumHeight(120)
    
    layout = QVBoxLayout(frame)
    layout.setContentsMargins(30, 20, 30, 20)
    layout.setSpacing(10)
    
    welcome_label = ModernLabel("Selamat Datang!", style="title")
    layout.addWidget(welcome_label)
    
    if name:
        name_label = ModernLabel(f"Halo, {name}", style="subtitle")
        layout.addWidget(name_label)
    
    layout.addStretch()
    
    return frame
