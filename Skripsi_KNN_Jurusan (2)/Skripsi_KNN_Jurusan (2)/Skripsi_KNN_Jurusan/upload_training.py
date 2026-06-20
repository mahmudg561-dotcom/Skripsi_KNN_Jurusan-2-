import csv
import os

from PyQt5.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QFileDialog,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QProgressBar
)
from PyQt5.QtCore import Qt

from database import koneksi
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, GlassFrame,
    get_secondary_button
)


class UploadTraining(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Upload Data Training")
        self.resize(700, 500)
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
        
        title = ModernLabel("Upload Data Training", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Import data training dari file CSV", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
        content = QFrame()
        content.setStyleSheet("background: transparent; border: none;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(25)
        
        # Info section
        info_section = GlassFrame()
        info_layout = QVBoxLayout(info_section)
        info_layout.setContentsMargins(25, 20, 25, 20)
        info_layout.setSpacing(15)
        
        info_title = ModernLabel("Format File CSV", style="subtitle")
        info_layout.addWidget(info_title)
        
        info_text = QLabel(
            "File CSV harus memiliki format dengan kolom berikut (dipisahkan dengan tanda titik koma):\n"
            "nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips;jurusan\n\n"
            "Contoh:\n"
            "Ahmad Reza;85;75;90;80;85;95;80;IPA"
        )
        info_text.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 9pt;
                font-family: 'Courier New';
                line-height: 1.6;
            }
        """)
        info_text.setWordWrap(True)
        info_layout.addWidget(info_text)
        
        content_layout.addWidget(info_section)
        
        content_layout.addSpacing(20)
        
        # Upload button
        upload_frame = QFrame()
        upload_frame.setStyleSheet("background: transparent; border: none;")
        upload_layout = QVBoxLayout(upload_frame)
        upload_layout.setContentsMargins(0, 0, 0, 0)
        upload_layout.setSpacing(15)
        
        self.btnUpload = GradientButton("📂 Pilih File CSV", size="large")
        self.btnUpload.setMinimumHeight(50)
        self.btnUpload.clicked.connect(self.upload_csv)
        upload_layout.addWidget(self.btnUpload)
        
        # Progress bar
        self.progress = QProgressBar()
        self.progress.setStyleSheet("""
            QProgressBar {
                background: rgba(255, 255, 255, 0.08);
                color: white;
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 8px;
                height: 20px;
                text-align: center;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                                           stop:0 #8B5CF6, stop:1 #EC4899);
                border-radius: 8px;
            }
        """)
        self.progress.setVisible(False)
        upload_layout.addWidget(self.progress)
        
        # Status label
        self.status_label = QLabel()
        self.status_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.7);
                font-size: 9pt;
                text-align: center;
            }
        """)
        self.status_label.setAlignment(Qt.AlignCenter)
        upload_layout.addWidget(self.status_label)
        
        content_layout.addWidget(upload_frame)
        content_layout.addStretch()
        
        # ===== BUTTONS =====
        button_frame = QFrame()
        button_frame.setStyleSheet("background: transparent; border: none;")
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(0, 20, 0, 0)
        
        button_layout.addStretch()
        
        btn_cancel = get_secondary_button("❌ Batal")
        btn_cancel.setMinimumHeight(45)
        btn_cancel.setMinimumWidth(150)
        btn_cancel.clicked.connect(self.close)
        button_layout.addWidget(btn_cancel)
        
        content_layout.addWidget(button_frame)
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)

    def upload_csv(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Pilih File CSV",
            "",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        if not os.path.exists(file_path):
            QMessageBox.critical(self, "Error", "File tidak ditemukan!")
            return

        file_size = os.path.getsize(file_path)
        if file_size > 10 * 1024 * 1024:
            QMessageBox.critical(self, "Error", "Ukuran file terlalu besar (max 10MB)!")
            return

        try:
            self.btnUpload.setEnabled(False)
            self.status_label.setText("Sedang memproses...")
            self.progress.setVisible(True)
            self.progress.setValue(0)

            conn = koneksi()
            cursor = conn.cursor()

            with open(
                file_path,
                mode="r",
                encoding="utf-8-sig"
            ) as file:
                csv_reader = csv.reader(file, delimiter=';')
                rows = list(csv_reader)

            if len(rows) < 2:
                QMessageBox.critical(self, "Error", "File kosong atau tidak ada data!")
                conn.close()
                self.btnUpload.setEnabled(True)
                self.progress.setVisible(False)
                self.status_label.setText("")
                return

            header = rows[0]
            data_rows = rows[1:]
            total_rows = len(data_rows)

            jumlah = 0
            for row in data_rows:
                if len(row) < 9:
                    continue

                try:
                    float(row[1])
                    float(row[2])
                    float(row[3])
                    float(row[4])
                    float(row[5])
                    float(row[6])
                    float(row[7])
                except ValueError:
                    continue

                cursor.execute("""
                    INSERT INTO data_training
                    (nama, ipa, ips, mtk, bahasa_indonesia, bahasa_inggris, skor_ipa, skor_ips, jurusan)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, (row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8]))

                jumlah += 1
                self.progress.setValue(int((jumlah / total_rows) * 100))

            conn.commit()
            conn.close()

            self.progress.setValue(100)
            self.status_label.setText(f"✅ {jumlah} data training berhasil diupload")
            
            QMessageBox.information(self, "Sukses", f"{jumlah} data training berhasil diupload!")
            
            self.btnUpload.setEnabled(True)
            self.progress.setVisible(False)
            self.status_label.setText("")

        except Exception as e:
            if 'conn' in locals() and conn.open:
                conn.rollback()
                conn.close()
            self.btnUpload.setEnabled(True)
            self.progress.setVisible(False)
            self.status_label.setText("❌ Terjadi kesalahan")
            QMessageBox.critical(self, "Error", str(e))


