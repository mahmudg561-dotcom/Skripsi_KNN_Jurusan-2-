import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QLabel,
    QFrame
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import QTimer

from database import koneksi
from dashboard_siswa import DashboardSiswa
from dashboard_admin import DashboardAdmin
from theme import GLOBAL_STYLESHEET
from ui_components import ModernLineEdit, GradientButton, ModernLabel, GlassFrame


class LoginSiswa(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sistem Rekomendasi Jurusan - Login")
        self.resize(1000, 600)
        self.setStyleSheet(GLOBAL_STYLESHEET)
        
        # Center window
        geometry = self.frameGeometry()
        desktop_center = QApplication.desktop().availableGeometry().center()
        geometry.moveCenter(desktop_center)
        self.move(geometry.topLeft())

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left side - Branding
        left_frame = QFrame()
        left_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                           stop:0 #8B5CF6, stop:1 #EC4899);
                border: none;
            }
        """)
        left_frame.setMinimumWidth(400)
        left_layout = QVBoxLayout(left_frame)
        left_layout.setContentsMargins(40, 40, 40, 40)
        left_layout.setAlignment(Qt.AlignCenter)
        
        # Branding text
        title_label = QLabel("Sistem Rekomendasi")
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 28pt;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
        """)
        left_layout.addWidget(title_label, alignment=Qt.AlignCenter)
        
        subtitle_label = QLabel("K-Nearest Neighbor")
        subtitle_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.9);
                font-size: 18pt;
                font-weight: 500;
                font-family: 'Segoe UI';
                margin-top: 10px;
            }
        """)
        left_layout.addWidget(subtitle_label, alignment=Qt.AlignCenter)
        
        desc_label = QLabel("Masuk untuk mengakses sistem rekomendasi jurusan SMA")
        desc_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 11pt;
                font-family: 'Segoe UI';
                margin-top: 20px;
            }
        """)
        desc_label.setWordWrap(True)
        left_layout.addWidget(desc_label, alignment=Qt.AlignCenter)
        left_layout.addStretch()
        
        main_layout.addWidget(left_frame)
        
        # Right side - Login form
        right_frame = GlassFrame()
        right_frame.setMinimumWidth(600)
        right_layout = QVBoxLayout(right_frame)
        right_layout.setContentsMargins(60, 80, 60, 80)
        right_layout.setSpacing(20)
        
        # Form title
        form_title = ModernLabel("Login", style="title")
        right_layout.addWidget(form_title)
        
        form_subtitle = ModernLabel("Masukkan username dan password Anda", style="hint")
        right_layout.addWidget(form_subtitle)
        
        right_layout.addSpacing(20)
        
        # Username
        username_label = ModernLabel("Username", style="header")
        right_layout.addWidget(username_label)
        self.username = ModernLineEdit("Masukkan username")
        right_layout.addWidget(self.username)
        
        # Password
        password_label = ModernLabel("Password", style="header")
        right_layout.addWidget(password_label)
        self.password = ModernLineEdit("Masukkan password")
        self.password.setEchoMode(QLineEdit.Password)
        right_layout.addWidget(self.password)
        
        right_layout.addSpacing(10)
        
        # Login button
        btn_login = GradientButton("Masuk", size="large")
        btn_login.clicked.connect(self.login)
        right_layout.addWidget(btn_login)
        
        # Info text
        info_label = QLabel(
            "Demo: Siswa (siswa1 / 123456)  |  Admin (admin / 123456)"
        )
        info_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.6);
                font-size: 9pt;
                font-family: 'Segoe UI';
                margin-top: 10px;
            }
        """)
        info_label.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(info_label)
        
        right_layout.addStretch()
        
        main_layout.addWidget(right_frame)
        self.setLayout(main_layout)

    def validasi_input(self):
        username = self.username.text().strip()
        password = self.password.text().strip()

        if not username or not password:
            return False, "Username dan password tidak boleh kosong!"

        return True, None

    def login(self):
        valid, pesan = self.validasi_input()
        if not valid:
            QMessageBox.warning(self, "Validasi Input", pesan)
            return

        username = self.username.text().strip()
        password = self.password.text().strip()

        db = None
        try:
            db = koneksi()
            cursor = db.cursor()

            cursor.execute("""
                SELECT id_admin
                FROM admin
                WHERE username=%s
                AND password=%s
            """, (username, password))
            admin = cursor.fetchone()

            if admin:
                self.dashboard = DashboardAdmin()
                self.dashboard.show()
                self.close()
                return

            cursor.execute("""
                SELECT id_siswa, nama
                FROM siswa
                WHERE username=%s
                AND password=%s
            """, (username, password))
            siswa = cursor.fetchone()

            if siswa:
                self.dashboard = DashboardSiswa(
                    siswa[0],
                    siswa[1]
                )
                self.dashboard.show()
                self.close()
                return

            QMessageBox.warning(
                self,
                "Login Gagal",
                "Username atau password salah!"
            )
            self.password.clear()
            self.password.setFocus()

        except Exception as e:
            pesan_error = str(e)
            if "Can't connect to MySQL server" in pesan_error or "2003" in pesan_error:
                QMessageBox.critical(
                    self,
                    "Koneksi Database Gagal",
                    "Tidak dapat terhubung ke MySQL.\n\n"
                    "Pastikan MySQL/XAMPP sudah dijalankan:\n"
                    "1. Buka XAMPP Control Panel\n"
                    "2. Klik Start pada MySQL\n"
                    "3. Coba login kembali"
                )
            else:
                QMessageBox.critical(
                    self,
                    "Error",
                    pesan_error
                )
        finally:
            if db is not None:
                db.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = LoginSiswa()
    window.show()

    sys.exit(app.exec_())