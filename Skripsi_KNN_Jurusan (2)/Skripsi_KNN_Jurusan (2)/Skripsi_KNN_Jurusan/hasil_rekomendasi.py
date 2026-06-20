from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QPushButton
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

from database import koneksi
from collections import Counter
from theme import GLOBAL_STYLESHEET
from ui_components import ModernLabel, GlassFrame, get_secondary_button
import math


class HasilRekomendasi(QWidget):

    def __init__(self, siswa_id):
        super().__init__()

        self.siswa_id = siswa_id

        self.setWindowTitle("Hasil Rekomendasi Jurusan")
        self.resize(700, 750)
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
        
        title = ModernLabel("Hasil Rekomendasi Jurusan", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Berdasarkan hasil perhitungan K-Nearest Neighbor (K=5)", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
        content = QFrame()
        content.setStyleSheet("background: transparent; border: none;")
        self.layout = QVBoxLayout(content)
        self.layout.setContentsMargins(40, 30, 40, 30)
        self.layout.setSpacing(20)
        
        title_data = ModernLabel("📋 Data Siswa", style="subtitle")
        self.layout.addWidget(title_data)
        
        # Data container
        data_frame = GlassFrame()
        data_layout = QVBoxLayout(data_frame)
        data_layout.setContentsMargins(20, 15, 20, 15)
        data_layout.setSpacing(10)
        
        self.lblNilai = QLabel()
        self.lblNilai.setStyleSheet("""
            QLabel {
                color: #E0E0E0;
                font-size: 10pt;
                line-height: 1.8;
                font-family: 'Segoe UI';
            }
        """)
        data_layout.addWidget(self.lblNilai)
        
        self.layout.addWidget(data_frame)
        
        # Result container
        result_title = ModernLabel("🎯 Rekomendasi", style="subtitle")
        result_title.setStyleSheet("color: #A78BFA; margin-top: 20px;")
        self.layout.addWidget(result_title)
        
        self.result_frame = GlassFrame()
        self.result_frame.setMinimumHeight(180)
        result_layout = QVBoxLayout(self.result_frame)
        result_layout.setContentsMargins(30, 30, 30, 30)
        result_layout.setAlignment(Qt.AlignCenter)
        
        self.hasil_label = ModernLabel("", style="title")
        self.hasil_label.setAlignment(Qt.AlignCenter)
        result_layout.addWidget(self.hasil_label)
        
        self.deskripsi_label = QLabel()
        self.deskripsi_label.setAlignment(Qt.AlignCenter)
        self.deskripsi_label.setWordWrap(True)
        self.deskripsi_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 10pt;
                font-family: 'Segoe UI';
                margin-top: 10px;
            }
        """)
        result_layout.addWidget(self.deskripsi_label)
        
        self.layout.addWidget(self.result_frame)
        
        self.layout.addStretch()
        
        # Button
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        btn_tutup = get_secondary_button("❌ Tutup")
        btn_tutup.setMinimumHeight(45)
        btn_tutup.setMinimumWidth(150)
        btn_tutup.clicked.connect(self.close)
        button_layout.addStretch()
        button_layout.addWidget(btn_tutup)
        
        self.layout.addLayout(button_layout)
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)

        self.proses_knn()

    def proses_knn(self):

        conn = koneksi()
        cursor = conn.cursor()

        # ==========================
        # Ambil data nilai siswa
        # ==========================
        cursor.execute("""
            SELECT
                ipa,
                ips,
                mtk,
                bahasa_indonesia,
                bahasa_inggris
            FROM nilai_akademik
            WHERE siswa_id = %s
            ORDER BY id_nilai DESC
            LIMIT 1
        """, (self.siswa_id,))

        nilai = cursor.fetchone()

        # ==========================
        # Ambil skor kuesioner
        # ==========================
        cursor.execute("""
            SELECT
                skor_ipa,
                skor_ips
            FROM kuesioner_minat
            WHERE siswa_id = %s
            ORDER BY id_kuesioner DESC
            LIMIT 1
        """, (self.siswa_id,))

        kuesioner = cursor.fetchone()

        if not nilai or not kuesioner:

            self.layout.addWidget(
                QLabel("❌ Data siswa belum lengkap. Silakan isi nilai dan kuesioner terlebih dahulu.")
            )

            conn.close()
            return

        data_uji = [

            float(nilai[0]),      # ipa
            float(nilai[1]),      # ips
            float(nilai[2]),      # mtk
            float(nilai[3]),      # indo
            float(nilai[4]),      # ing
            float(kuesioner[0]),  # skor_ipa
            float(kuesioner[1])   # skor_ips

        ]

        # ==========================
        # Ambil data training
        # ==========================
        cursor.execute("""
            SELECT
                ipa,
                ips,
                mtk,
                bahasa_indonesia,
                bahasa_inggris,
                skor_ipa,
                skor_ips,
                jurusan
            FROM data_training
        """)

        training = cursor.fetchall()

        conn.close()

        daftar_jarak = []

        for train in training:

            jarak = math.sqrt(

                (data_uji[0] - float(train[0])) ** 2 +
                (data_uji[1] - float(train[1])) ** 2 +
                (data_uji[2] - float(train[2])) ** 2 +
                (data_uji[3] - float(train[3])) ** 2 +
                (data_uji[4] - float(train[4])) ** 2 +
                (data_uji[5] - float(train[5])) ** 2 +
                (data_uji[6] - float(train[6])) ** 2

            )

            daftar_jarak.append(
                (jarak, train[7])
            )

        daftar_jarak.sort(
            key=lambda x: x[0]
        )

        # K terbaik dari hasil akurasi
        k = 5

        tetangga = daftar_jarak[:k]

        voting = []

        for item in tetangga:
            voting.append(item[1])

        hasil = Counter(
            voting
        ).most_common(1)[0][0]

        # ==========================
        # Tampilkan hasil
        # ==========================

        nilai_text = f"""
Nilai Mata Pelajaran:
• IPA: {nilai[0]}
• IPS: {nilai[1]}
• Matematika: {nilai[2]}
• Bahasa Indonesia: {nilai[3]}
• Bahasa Inggris: {nilai[4]}

Skor Kuesioner:
• Skor IPA: {kuesioner[0]}
• Skor IPS: {kuesioner[1]}
        """

        self.lblNilai.setText(nilai_text)
        
        # Set hasil
        if hasil == "IPA":
            self.hasil_label.setText("🔬 IPA")
            self.hasil_label.setStyleSheet("""
                QLabel {
                    color: #10B981;
                    font-size: 32pt;
                    font-weight: bold;
                }
            """)
            self.deskripsi_label.setText(
                "Berdasarkan analisis data Anda, Anda sangat cocok mengambil jurusan IPA. "
                "Anda menunjukkan kemampuan yang baik dalam sains dan matematika."
            )
        else:
            self.hasil_label.setText("📊 IPS")
            self.hasil_label.setStyleSheet("""
                QLabel {
                    color: #F59E0B;
                    font-size: 32pt;
                    font-weight: bold;
                }
            """)
            self.deskripsi_label.setText(
                "Berdasarkan analisis data Anda, Anda sangat cocok mengambil jurusan IPS. "
                "Anda menunjukkan kemampuan yang baik dalam sosial dan humaniora."
            )