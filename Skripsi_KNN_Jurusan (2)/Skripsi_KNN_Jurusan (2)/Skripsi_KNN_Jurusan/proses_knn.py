from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QMessageBox,
    QComboBox,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QProgressBar
)
from PyQt5.QtCore import Qt

from database import koneksi
from collections import Counter
import math
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, ModernComboBox,
    GlassFrame, get_secondary_button
)


class ProsesKNN(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Proses K-Nearest Neighbor")
        self.resize(700, 550)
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
        
        title = ModernLabel("Proses K-Nearest Neighbor", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Jalankan algoritma KNN untuk mendapatkan rekomendasi jurusan", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
        content = QFrame()
        content.setStyleSheet("background: transparent; border: none;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(25)
        
        # K Selection section
        k_section = GlassFrame()
        k_layout = QVBoxLayout(k_section)
        k_layout.setContentsMargins(25, 20, 25, 20)
        k_layout.setSpacing(15)
        
        k_title = ModernLabel("Pilih Nilai K", style="subtitle")
        k_layout.addWidget(k_title)
        
        k_desc = QLabel(
            "Nilai K menentukan jumlah tetangga terdekat yang digunakan dalam perhitungan. "
            "Nilai K yang lebih tinggi memberikan hasil yang lebih stabil."
        )
        k_desc.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.7);
                font-size: 9pt;
                line-height: 1.6;
            }
        """)
        k_desc.setWordWrap(True)
        k_layout.addWidget(k_desc)
        
        # K ComboBox
        self.cmbK = ModernComboBox()
        self.cmbK.addItems(["1", "3", "5", "7", "9"])
        self.cmbK.setCurrentIndex(2)  # Default K=5
        k_layout.addWidget(self.cmbK)
        
        content_layout.addWidget(k_section)
        
        # Info section
        info_section = GlassFrame()
        info_layout = QVBoxLayout(info_section)
        info_layout.setContentsMargins(25, 20, 25, 20)
        info_layout.setSpacing(10)
        
        info_title = ModernLabel("Rekomendasi", style="subtitle")
        info_layout.addWidget(info_title)
        
        info_text = QLabel(
            "💡 K=5 adalah pilihan yang direkomendasikan karena memberikan keseimbangan antara "
            "akurasi dan stabilitas prediksi.\n\n"
            "• K=1: Akurasi tinggi tapi rentan terhadap noise\n"
            "• K=3,5,7: Hasil yang seimbang\n"
            "• K=9: Hasil yang lebih stabil"
        )
        info_text.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 9pt;
                line-height: 1.6;
                font-family: 'Segoe UI';
            }
        """)
        info_layout.addWidget(info_text)
        
        content_layout.addWidget(info_section)
        
        # Progress section
        progress_section = GlassFrame()
        progress_layout = QVBoxLayout(progress_section)
        progress_layout.setContentsMargins(25, 20, 25, 20)
        progress_layout.setSpacing(12)
        
        self.progress_label = QLabel("Siap untuk dijalankan")
        self.progress_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.7);
                font-size: 9pt;
            }
        """)
        progress_layout.addWidget(self.progress_label)
        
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
        progress_layout.addWidget(self.progress)
        
        content_layout.addWidget(progress_section)
        
        content_layout.addStretch()
        
        # ===== BUTTONS =====
        button_frame = QFrame()
        button_frame.setStyleSheet("background: transparent; border: none;")
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(0, 20, 0, 0)
        
        self.btnProses = GradientButton("⚙️ Jalankan KNN", size="large")
        self.btnProses.setMinimumHeight(50)
        self.btnProses.clicked.connect(self.proses_knn)
        button_layout.addWidget(self.btnProses)
        
        btn_cancel = get_secondary_button("❌ Batal")
        btn_cancel.setMinimumHeight(50)
        btn_cancel.setMinimumWidth(150)
        btn_cancel.clicked.connect(self.close)
        button_layout.addWidget(btn_cancel)
        
        content_layout.addWidget(button_frame)
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)

    def proses_knn(self):

        try:

            k = int(
                self.cmbK.currentText()
            )

            conn = koneksi()
            cursor = conn.cursor()

            # DATA TRAINING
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

            # DATA TESTING
            cursor.execute("""
                SELECT
                    id_testing,
                    ipa,
                    ips,
                    mtk,
                    bahasa_indonesia,
                    bahasa_inggris,
                    skor_ipa,
                    skor_ips
                FROM data_testing
            """)

            testing = cursor.fetchall()

            jumlah_data = 0

            for test in testing:

                id_testing = test[0]

                t_ipa = float(test[1])
                t_ips = float(test[2])
                t_mtk = float(test[3])
                t_bindo = float(test[4])
                t_bing = float(test[5])
                t_skor_ipa = float(test[6])
                t_skor_ips = float(test[7])

                daftar_jarak = []

                for train in training:

                    tr_ipa = float(train[0])
                    tr_ips = float(train[1])
                    tr_mtk = float(train[2])
                    tr_bindo = float(train[3])
                    tr_bing = float(train[4])
                    tr_skor_ipa = float(train[5])
                    tr_skor_ips = float(train[6])

                    jurusan = train[7]

                    jarak = math.sqrt(

                        (t_ipa - tr_ipa) ** 2 +

                        (t_ips - tr_ips) ** 2 +

                        (t_mtk - tr_mtk) ** 2 +

                        (t_bindo - tr_bindo) ** 2 +

                        (t_bing - tr_bing) ** 2 +

                        (t_skor_ipa - tr_skor_ipa) ** 2 +

                        (t_skor_ips - tr_skor_ips) ** 2

                    )

                    daftar_jarak.append(
                        (jarak, jurusan)
                    )

                daftar_jarak.sort(
                    key=lambda x: x[0]
                )

                tetangga = daftar_jarak[:k]

                voting = []

                for item in tetangga:
                    voting.append(item[1])

                hasil = Counter(
                    voting
                ).most_common(1)[0][0]

                cursor.execute("""
                    UPDATE data_testing
                    SET rekomendasi_jurusan=%s
                    WHERE id_testing=%s
                """, (
                    hasil,
                    id_testing
                ))

                jumlah_data += 1

            conn.commit()
            conn.close()

            QMessageBox.information(
                self,
                "Berhasil",
                f"{jumlah_data} data berhasil diproses\n\nK = {k}"
            )

        except Exception as e:

            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )