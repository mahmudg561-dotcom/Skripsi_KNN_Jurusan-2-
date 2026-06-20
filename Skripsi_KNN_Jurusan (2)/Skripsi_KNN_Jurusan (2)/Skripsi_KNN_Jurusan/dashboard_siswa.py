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

from form_input_nilai import FormNilai
from form_kuesioner import FormKuesioner
from hasil_rekomendasi import HasilRekomendasi
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, GlassFrame,
    create_welcome_header, get_secondary_button
)


class DashboardSiswa(QWidget):

    def __init__(self, siswa_id, nama):
        super().__init__()

        self.siswa_id = siswa_id
        self.nama = nama

        self.setWindowTitle(f"Dashboard Siswa - {nama}")
        self.resize(1000, 700)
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
        header.setMinimumHeight(120)
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(40, 30, 40, 30)
        header_layout.setSpacing(10)
        
        welcome = ModernLabel("Selamat Datang!", style="title")
        header_layout.addWidget(welcome)
        
        name_label = ModernLabel(f"Halo, {nama} 👋", style="subtitle")
        header_layout.addWidget(name_label)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
        content = QFrame()
        content.setStyleSheet("background: transparent; border: none;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(20)
        
        # Info section
        info_section = GlassFrame()
        info_layout = QVBoxLayout(info_section)
        info_layout.setContentsMargins(20, 20, 20, 20)
        info_layout.setSpacing(10)
        
        info_title = ModernLabel("Langkah Berikutnya", style="subtitle")
        info_layout.addWidget(info_title)
        
        info_text = QLabel(
            "Ikuti proses ini untuk mendapatkan rekomendasi jurusan yang tepat:\n"
            "1. Masukkan nilai akademik Anda\n"
            "2. Isi kuesioner minat dan bakat\n"
            "3. Lihat hasil rekomendasi jurusan"
        )
        info_text.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 10pt;
                line-height: 1.6;
                font-family: 'Segoe UI';
            }
        """)
        info_layout.addWidget(info_text)
        
        content_layout.addWidget(info_section)
        
        # Action buttons
        buttons_frame = QFrame()
        buttons_frame.setStyleSheet("background: transparent; border: none;")
        buttons_layout = QVBoxLayout(buttons_frame)
        buttons_layout.setContentsMargins(0, 20, 0, 0)
        buttons_layout.setSpacing(15)
        
        # Button 1
        btn_nilai_layout = QHBoxLayout()
        btn_nilai = GradientButton("📊 Input Nilai Akademik", size="large")
        btn_nilai.setMinimumHeight(50)
        btn_nilai.clicked.connect(self.open_nilai)
        btn_nilai_layout.addWidget(btn_nilai)
        buttons_layout.addLayout(btn_nilai_layout)
        
        # Button 2
        btn_kuesioner_layout = QHBoxLayout()
        btn_kuesioner = GradientButton("📝 Isi Kuesioner", size="large")
        btn_kuesioner.setMinimumHeight(50)
        btn_kuesioner.clicked.connect(self.open_kuesioner)
        btn_kuesioner_layout.addWidget(btn_kuesioner)
        buttons_layout.addLayout(btn_kuesioner_layout)
        
        # Button 3
        btn_hasil_layout = QHBoxLayout()
        btn_hasil = GradientButton("🎯 Lihat Hasil Rekomendasi", size="large")
        btn_hasil.setMinimumHeight(50)
        btn_hasil.clicked.connect(self.open_hasil)
        btn_hasil_layout.addWidget(btn_hasil)
        buttons_layout.addLayout(btn_hasil_layout)
        
        # Button 4
        btn_logout_layout = QHBoxLayout()
        btn_logout = get_secondary_button("🚪 Keluar")
        btn_logout.setMinimumHeight(45)
        btn_logout.clicked.connect(self.logout)
        btn_logout_layout.addWidget(btn_logout)
        buttons_layout.addLayout(btn_logout_layout)
        
        content_layout.addWidget(buttons_frame)
        content_layout.addStretch()
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)

    def open_nilai(self):
        self.form = FormNilai(
            self.siswa_id
        )
        self.form.show()

    def open_kuesioner(self):
        self.form = FormKuesioner(
            self.siswa_id
        )
        self.form.show()

    def open_hasil(self):
        self.form = HasilRekomendasi(
            self.siswa_id
        )
        self.form.show()

    def logout(self):
        from login_siswa import LoginSiswa

        self.login = LoginSiswa()
        self.login.show()

        self.close()