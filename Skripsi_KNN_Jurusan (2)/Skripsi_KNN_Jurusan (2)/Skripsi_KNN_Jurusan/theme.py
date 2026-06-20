"""
Theme dan styling untuk aplikasi Sistem Rekomendasi Jurusan
Menggunakan konsep Glassmorphism + Gradient dengan tema ungu dan pink
"""

# Palet Warna
COLORS = {
    'primary': '#8B5CF6',      # Ungu vibrant
    'secondary': '#EC4899',    # Pink
    'accent': '#F472B6',       # Pink lighter
    'dark': '#1F1F2E',         # Dark background
    'darker': '#0F0F1E',       # Darker background
    'glass_bg': 'rgba(255, 255, 255, 0.05)',
    'glass_border': 'rgba(255, 255, 255, 0.1)',
    'text_primary': '#FFFFFF',
    'text_secondary': '#E0E0E0',
    'success': '#10B981',
    'warning': '#F59E0B',
    'error': '#EF4444',
}

# Gradient Definitions
GRADIENTS = {
    'primary': 'linear-gradient(135deg, #8B5CF6 0%, #EC4899 100%)',
    'dark': 'linear-gradient(135deg, #1F1F2E 0%, #2D1B3D 100%)',
    'hover': 'linear-gradient(135deg, #A78BFA 0%, #F472B6 100%)',
}

# Global Stylesheet untuk seluruh aplikasi
GLOBAL_STYLESHEET = """
* {
    margin: 0;
    padding: 0;
    border: none;
}

QWidget {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #1F1F2E, stop:1 #2D1B3D);
    color: #FFFFFF;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 10pt;
}

/* ==================== MAIN WINDOW ==================== */
QMainWindow {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #1F1F2E, stop:1 #2D1B3D);
}

/* ==================== BUTTONS ==================== */
QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 8px 16px;
    font-weight: bold;
    font-size: 10pt;
    min-height: 40px;
    transition: all 0.3s ease;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #A78BFA, stop:1 #F472B6);
    transform: translateY(-2px);
}

QPushButton:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #7C3AED, stop:1 #DB2777);
}

QPushButton:disabled {
    background: #404040;
    color: #808080;
}

/* ==================== LINE EDIT ==================== */
QLineEdit {
    background: rgba(255, 255, 255, 0.08);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 10pt;
    selection-background-color: #8B5CF6;
}

QLineEdit:focus {
    background: rgba(255, 255, 255, 0.12);
    border: 2px solid #8B5CF6;
    outline: none;
}

QLineEdit::placeholder {
    color: rgba(255, 255, 255, 0.5);
}

/* ==================== LABEL ==================== */
QLabel {
    color: #FFFFFF;
    font-size: 10pt;
}

QLabel#title {
    color: #FFFFFF;
    font-size: 24pt;
    font-weight: bold;
    margin-bottom: 20px;
}

QLabel#subtitle {
    color: #E0E0E0;
    font-size: 14pt;
    font-weight: 600;
    margin-bottom: 10px;
}

QLabel#hint {
    color: rgba(255, 255, 255, 0.7);
    font-size: 9pt;
}

/* ==================== COMBOBOX ==================== */
QComboBox {
    background: rgba(255, 255, 255, 0.08);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.15);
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

QComboBox::down-arrow {
    image: none;
}

QAbstractItemView {
    background: #2D1B3D;
    color: #FFFFFF;
    selection-background-color: #8B5CF6;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 8px;
}

/* ==================== SPINBOX ==================== */
QSpinBox, QDoubleSpinBox {
    background: rgba(255, 255, 255, 0.08);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 10px;
    padding: 6px 10px;
    font-size: 10pt;
}

QSpinBox:focus, QDoubleSpinBox:focus {
    border: 2px solid #8B5CF6;
    background: rgba(255, 255, 255, 0.12);
}

QSpinBox::up-button, QDoubleSpinBox::up-button {
    background: rgba(139, 92, 246, 0.3);
    border: none;
    border-radius: 5px;
}

QSpinBox::down-button, QDoubleSpinBox::down-button {
    background: rgba(139, 92, 246, 0.3);
    border: none;
    border-radius: 5px;
}

/* ==================== TEXTEDIT ==================== */
QTextEdit {
    background: rgba(255, 255, 255, 0.08);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 10pt;
    font-family: 'Segoe UI', Arial, sans-serif;
}

QTextEdit:focus {
    background: rgba(255, 255, 255, 0.12);
    border: 2px solid #8B5CF6;
}

/* ==================== TABLE ==================== */
QTableWidget, QTableView {
    background: rgba(255, 255, 255, 0.03);
    alternate-background-color: rgba(255, 255, 255, 0.06);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    gridline-color: rgba(255, 255, 255, 0.08);
    font-size: 9pt;
}

QTableWidget::item, QTableView::item {
    padding: 6px;
    border: none;
}

QTableWidget::item:selected, QTableView::item:selected {
    background: rgba(139, 92, 246, 0.4);
    color: #FFFFFF;
}

QHeaderView::section {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    color: #FFFFFF;
    padding: 8px;
    border: none;
    font-weight: bold;
    font-size: 10pt;
}

/* ==================== SCROLLBAR ==================== */
QScrollBar:vertical {
    background: rgba(255, 255, 255, 0.02);
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    border-radius: 5px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #A78BFA, stop:1 #F472B6);
}

QScrollBar:horizontal {
    background: rgba(255, 255, 255, 0.02);
    height: 10px;
    border-radius: 5px;
}

QScrollBar::handle:horizontal {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    border-radius: 5px;
    min-width: 20px;
}

QScrollBar::handle:horizontal:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #A78BFA, stop:1 #F472B6);
}

/* ==================== CHECKBOX ==================== */
QCheckBox {
    color: #FFFFFF;
    spacing: 8px;
    font-size: 10pt;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border: 2px solid rgba(255, 255, 255, 0.3);
    border-radius: 4px;
    background: transparent;
}

QCheckBox::indicator:hover {
    border: 2px solid #8B5CF6;
    background: rgba(139, 92, 246, 0.1);
}

QCheckBox::indicator:checked {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    border: 2px solid #8B5CF6;
}

/* ==================== RADIOBUTTON ==================== */
QRadioButton {
    color: #FFFFFF;
    spacing: 8px;
    font-size: 10pt;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border: 2px solid rgba(255, 255, 255, 0.3);
    border-radius: 9px;
    background: transparent;
}

QRadioButton::indicator:hover {
    border: 2px solid #8B5CF6;
    background: rgba(139, 92, 246, 0.1);
}

QRadioButton::indicator:checked {
    border: 2px solid #8B5CF6;
    background: radial-gradient(circle, #EC4899 0%, #8B5CF6 50%, transparent 80%);
}

/* ==================== DIALOG ==================== */
QDialog {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #1F1F2E, stop:1 #2D1B3D);
}

/* ==================== MESSAGEBOX ==================== */
QMessageBox {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #1F1F2E, stop:1 #2D1B3D);
}

QMessageBox QLabel {
    color: #FFFFFF;
}

QMessageBox QFrame {
    background: rgba(255, 255, 255, 0.05);
    border-radius: 8px;
}

/* ==================== TABS ==================== */
QTabWidget::pane {
    border: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(255, 255, 255, 0.02);
    border-radius: 8px;
}

QTabBar::tab {
    background: rgba(255, 255, 255, 0.08);
    color: #FFFFFF;
    padding: 8px 20px;
    margin-right: 2px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-bottom: none;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    font-weight: 500;
}

QTabBar::tab:selected {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-bottom: 2px solid #EC4899;
}

QTabBar::tab:hover:!selected {
    background: rgba(139, 92, 246, 0.2);
}

/* ==================== GROUPBOX ==================== */
QGroupBox {
    color: #FFFFFF;
    border: 2px solid rgba(139, 92, 246, 0.3);
    border-radius: 10px;
    padding: 15px;
    padding-top: 30px;
    margin-top: 10px;
    font-weight: 600;
    font-size: 11pt;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0px 6px;
    color: #A78BFA;
}

/* ==================== FRAME ==================== */
QFrame {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
}

QFrame#glass {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 15px;
}

QFrame#card {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 15px;
    padding: 20px;
}

/* ==================== STATUSBAR ==================== */
QStatusBar {
    background: rgba(255, 255, 255, 0.05);
    color: #FFFFFF;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}

QStatusBar::item {
    border: none;
}

/* ==================== PROGRESSBAR ==================== */
QProgressBar {
    background: rgba(255, 255, 255, 0.08);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 8px;
    height: 8px;
    text-align: center;
}

QProgressBar::chunk {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    border-radius: 8px;
}

/* ==================== SLIDER ==================== */
QSlider::groove:horizontal {
    background: rgba(255, 255, 255, 0.1);
    height: 6px;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #8B5CF6, stop:1 #EC4899);
    width: 16px;
    margin: -5px 0;
    border-radius: 8px;
}

QSlider::handle:horizontal:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                               stop:0 #A78BFA, stop:1 #F472B6);
}
"""


def get_gradient_stylesheet(widget_type='button'):
    """Mendapatkan stylesheet gradient untuk tipe widget tertentu"""
    if widget_type == 'button':
        return """
        QPushButton {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                       stop:0 #8B5CF6, stop:1 #EC4899);
            color: #FFFFFF;
            border: none;
            border-radius: 12px;
            padding: 10px 20px;
            font-weight: bold;
            font-size: 11pt;
            min-height: 45px;
        }
        QPushButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                       stop:0 #A78BFA, stop:1 #F472B6);
        }
        """
    elif widget_type == 'card':
        return """
        QFrame {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 15px;
        }
        """
    return ""


def get_glass_effect_stylesheet():
    """Mendapatkan stylesheet untuk efek glassmorphism"""
    return """
    QFrame {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 15px;
    }
    """
