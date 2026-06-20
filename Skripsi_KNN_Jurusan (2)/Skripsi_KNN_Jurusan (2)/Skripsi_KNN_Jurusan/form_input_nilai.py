from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QFrame,
    QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from database import koneksi
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, ModernLineEdit,
    GlassFrame, get_secondary_button
)


class FormNilai(QWidget):
    def __init__(self, siswa_id):
        super().__init__()
        self.siswa_id = siswa_id

        self.setWindowTitle("Input Nilai Akademik")
        self.resize(600, 700)
        self.setStyleSheet(GLOBAL_STYLESHEET)
        
        # Center window
        geometry = self.frameGeometry()
        desktop_center = self.screen().availableGeometry().center()
        geometry.moveCenter(desktop_center)
        self.move(geometry.topLeft())

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # ===== HEADER =====
        header = GlassFrame()
        header.setMinimumHeight(100)
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(30, 25, 30, 25)
        header_layout.setSpacing(10)
        
        title = ModernLabel("Input Nilai Akademik", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Masukkan nilai-nilai mata pelajaran Anda", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
        content = QFrame()
        content.setStyleSheet("background: transparent; border: none;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(20)
        
        # Form Container
        form_frame = GlassFrame()
        form_layout = QVBoxLayout(form_frame)
        form_layout.setContentsMargins(30, 25, 30, 25)
        form_layout.setSpacing(18)
        
        # IPA
        label_ipa = ModernLabel("Nilai IPA", style="header")
        form_layout.addWidget(label_ipa)
        self.ipa = ModernLineEdit("Masukkan nilai IPA (0-100)")
        form_layout.addWidget(self.ipa)
        
        # IPS
        label_ips = ModernLabel("Nilai IPS", style="header")
        form_layout.addWidget(label_ips)
        self.ips = ModernLineEdit("Masukkan nilai IPS (0-100)")
        form_layout.addWidget(self.ips)
        
        # MTK
        label_mtk = ModernLabel("Nilai Matematika", style="header")
        form_layout.addWidget(label_mtk)
        self.mtk = ModernLineEdit("Masukkan nilai MTK (0-100)")
        form_layout.addWidget(self.mtk)
        
        # Indonesia
        label_indo = ModernLabel("Nilai Bahasa Indonesia", style="header")
        form_layout.addWidget(label_indo)
        self.indo = ModernLineEdit("Masukkan nilai Indonesia (0-100)")
        form_layout.addWidget(self.indo)
        
        # Inggris
        label_ing = ModernLabel("Nilai Bahasa Inggris", style="header")
        form_layout.addWidget(label_ing)
        self.ing = ModernLineEdit("Masukkan nilai Inggris (0-100)")
        form_layout.addWidget(self.ing)
        
        content_layout.addWidget(form_frame)
        content_layout.addStretch()
        
        # ===== BUTTONS =====
        button_frame = QFrame()
        button_frame.setStyleSheet("background: transparent; border: none;")
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(0, 20, 0, 0)
        
        btn_simpan = GradientButton("💾 Simpan Nilai", size="large")
        btn_simpan.clicked.connect(self.simpan)
        button_layout.addWidget(btn_simpan)
        
        btn_cancel = get_secondary_button("❌ Batal")
        btn_cancel.setMinimumHeight(45)
        btn_cancel.setMinimumWidth(150)
        btn_cancel.clicked.connect(self.close)
        button_layout.addWidget(btn_cancel)
        
        content_layout.addWidget(button_frame)
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)

    def simpan(self):
        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            INSERT INTO nilai_akademik 
            (siswa_id, ipa, ips, mtk, bahasa_indonesia, bahasa_inggris)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (
            self.siswa_id,
            self.ipa.text(),
            self.ips.text(),
            self.mtk.text(),
            self.indo.text(),
            self.ing.text()
        ))

        db.commit()
        QMessageBox.information(self, "OK", "Nilai tersimpan")
        self.close()