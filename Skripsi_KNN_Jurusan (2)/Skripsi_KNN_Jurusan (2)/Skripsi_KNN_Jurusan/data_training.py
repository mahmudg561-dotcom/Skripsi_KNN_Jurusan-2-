from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QFrame,
    QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from database import koneksi
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, ModernLineEdit,
    ModernComboBox, GlassFrame, get_secondary_button
)


class DataTraining(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Input Data Training")
        self.resize(700, 850)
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
        
        title = ModernLabel("Input Data Training", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Tambahkan data latih untuk model KNN", style="hint")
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
        
        # Nama
        label_nama = ModernLabel("Nama Siswa", style="header")
        form_layout.addWidget(label_nama)
        self.txtNama = ModernLineEdit("Masukkan nama siswa")
        form_layout.addWidget(self.txtNama)

        # IPA
        label_ipa = ModernLabel("Nilai IPA", style="header")
        form_layout.addWidget(label_ipa)
        self.txtIPA = ModernLineEdit("Masukkan nilai IPA (0-100)")
        form_layout.addWidget(self.txtIPA)

        # IPS
        label_ips = ModernLabel("Nilai IPS", style="header")
        form_layout.addWidget(label_ips)
        self.txtIPS = ModernLineEdit("Masukkan nilai IPS (0-100)")
        form_layout.addWidget(self.txtIPS)

        # MTK
        label_mtk = ModernLabel("Nilai Matematika", style="header")
        form_layout.addWidget(label_mtk)
        self.txtMTK = ModernLineEdit("Masukkan nilai MTK (0-100)")
        form_layout.addWidget(self.txtMTK)

        # Bahasa Indonesia
        label_bindo = ModernLabel("Nilai Bahasa Indonesia", style="header")
        form_layout.addWidget(label_bindo)
        self.txtBindo = ModernLineEdit("Masukkan nilai Indonesia (0-100)")
        form_layout.addWidget(self.txtBindo)

        # Bahasa Inggris
        label_bing = ModernLabel("Nilai Bahasa Inggris", style="header")
        form_layout.addWidget(label_bing)
        self.txtBing = ModernLineEdit("Masukkan nilai Inggris (0-100)")
        form_layout.addWidget(self.txtBing)

        # Skor IPA
        label_skor_ipa = ModernLabel("Skor Kuesioner IPA", style="header")
        form_layout.addWidget(label_skor_ipa)
        self.txtSkorIPA = ModernLineEdit("Masukkan skor kuesioner IPA")
        form_layout.addWidget(self.txtSkorIPA)

        # Skor IPS
        label_skor_ips = ModernLabel("Skor Kuesioner IPS", style="header")
        form_layout.addWidget(label_skor_ips)
        self.txtSkorIPS = ModernLineEdit("Masukkan skor kuesioner IPS")
        form_layout.addWidget(self.txtSkorIPS)

        # Jurusan
        label_jurusan = ModernLabel("Jurusan", style="header")
        form_layout.addWidget(label_jurusan)
        self.cmbJurusan = ModernComboBox()
        self.cmbJurusan.addItems(["IPA", "IPS"])
        form_layout.addWidget(self.cmbJurusan)
        
        content_layout.addWidget(form_frame)
        content_layout.addStretch()
        
        # ===== BUTTONS =====
        button_frame = QFrame()
        button_frame.setStyleSheet("background: transparent; border: none;")
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(0, 20, 0, 0)
        
        self.btnSimpan = GradientButton("💾 Simpan Data", size="large")
        self.btnSimpan.clicked.connect(self.simpan)
        button_layout.addWidget(self.btnSimpan)
        
        btn_cancel = get_secondary_button("❌ Batal")
        btn_cancel.setMinimumHeight(45)
        btn_cancel.setMinimumWidth(150)
        btn_cancel.clicked.connect(self.close)
        button_layout.addWidget(btn_cancel)
        
        content_layout.addWidget(button_frame)
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)
    
    def simpan(self):
        """Save data to database"""
        try:
            db = koneksi()
            cursor = db.cursor()
            
            cursor.execute("""
                INSERT INTO data_training 
                (nama, ipa, ips, mtk, bahasa_indonesia, bahasa_inggris, skor_ipa, skor_ips, jurusan)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                self.txtNama.text(),
                self.txtIPA.text(),
                self.txtIPS.text(),
                self.txtMTK.text(),
                self.txtBindo.text(),
                self.txtBing.text(),
                self.txtSkorIPA.text(),
                self.txtSkorIPS.text(),
                self.cmbJurusan.currentText()
            ))
            
            db.commit()
            db.close()
            
            QMessageBox.information(self, "Sukses", "Data training berhasil disimpan!")
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {str(e)}")
