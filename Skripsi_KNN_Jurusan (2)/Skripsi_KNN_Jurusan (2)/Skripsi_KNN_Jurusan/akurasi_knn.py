from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QPushButton
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor, QBrush

from database import koneksi
from collections import Counter
import random
import math
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GlassFrame, ModernDataTable,
    get_secondary_button
)


class AkurasiKNN(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Evaluasi Model KNN")
        self.resize(1000, 650)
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
        
        title = ModernLabel("Evaluasi Model KNN", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Hasil evaluasi dengan berbagai nilai K menggunakan 80/20 split", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
        content = QFrame()
        content.setStyleSheet("background: transparent; border: none;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(20)
        
        # Table Container
        table_frame = GlassFrame()
        table_layout = QVBoxLayout(table_frame)
        table_layout.setContentsMargins(20, 15, 20, 15)
        table_layout.setSpacing(15)
        
        # Table title
        table_title = ModernLabel("📊 Metrik Evaluasi", style="subtitle")
        table_layout.addWidget(table_title)
        
        # Table
        self.table = QTableWidget()
        self.table.setMaximumHeight(350)
        self.table.setStyleSheet("""
            QTableWidget {
                background: rgba(255, 255, 255, 0.03);
                alternate-background-color: rgba(255, 255, 255, 0.06);
                color: white;
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 8px;
                gridline-color: rgba(255, 255, 255, 0.08);
                font-size: 9pt;
            }
            QTableWidget::item {
                padding: 8px;
                border: none;
            }
            QTableWidget::item:selected {
                background: rgba(139, 92, 246, 0.4);
                color: white;
            }
            QHeaderView::section {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                                           stop:0 #8B5CF6, stop:1 #EC4899);
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 10pt;
            }
        """)
        
        table_layout.addWidget(self.table)
        content_layout.addWidget(table_frame)
        
        # Legend section
        legend_frame = GlassFrame()
        legend_layout = QVBoxLayout(legend_frame)
        legend_layout.setContentsMargins(20, 15, 20, 15)
        legend_layout.setSpacing(10)
        
        legend_title = ModernLabel("📖 Penjelasan Metrik", style="subtitle")
        legend_layout.addWidget(legend_title)
        
        legend_text = QLabel(
            "• Accuracy (Akurasi): Persentase prediksi yang benar dari total data\n"
            "• Precision: Persentase prediksi positif yang benar\n"
            "• Recall: Persentase dari kasus positif yang berhasil diprediksi\n"
            "• F1 Score: Rata-rata harmonis dari Precision dan Recall"
        )
        legend_text.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 9pt;
                line-height: 1.8;
                font-family: 'Segoe UI';
            }
        """)
        legend_layout.addWidget(legend_text)
        
        content_layout.addWidget(legend_frame)
        content_layout.addStretch()
        
        # ===== BUTTONS =====
        button_frame = QFrame()
        button_frame.setStyleSheet("background: transparent; border: none;")
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(0, 15, 0, 0)
        
        button_layout.addStretch()
        
        btn_tutup = get_secondary_button("❌ Tutup")
        btn_tutup.setMinimumHeight(45)
        btn_tutup.setMinimumWidth(150)
        btn_tutup.clicked.connect(self.close)
        button_layout.addWidget(btn_tutup)
        
        content_layout.addWidget(button_frame)
        
        main_layout.addWidget(content)
        self.setLayout(main_layout)

        self.hitung_akurasi()

    def knn_predict(self, training, testing_data, k):

        daftar_jarak = []

        for train in training:

            jarak = math.sqrt(

                (testing_data[0] - train[0]) ** 2 +
                (testing_data[1] - train[1]) ** 2 +
                (testing_data[2] - train[2]) ** 2 +
                (testing_data[3] - train[3]) ** 2 +
                (testing_data[4] - train[4]) ** 2 +
                (testing_data[5] - train[5]) ** 2 +
                (testing_data[6] - train[6]) ** 2

            )

            daftar_jarak.append(
                (jarak, train[7])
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

        return hasil

    def hitung_akurasi(self):

        conn = koneksi()
        cursor = conn.cursor()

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

        data = list(
            cursor.fetchall()
        )

        conn.close()
        random.seed(42)
        random.shuffle(data)

        batas = int(
            len(data) * 0.8
        )

        training = data[:batas]
        testing = data[batas:]

        daftar_k = [1, 3, 5, 7, 9]

        hasil_tabel = []

        for k in daftar_k:

            TP = 0
            TN = 0
            FP = 0
            FN = 0

            for row in testing:

                fitur = row[:7]
                aktual = row[7]

                prediksi = self.knn_predict(
                    training,
                    fitur,
                    k
                )

                if aktual == "IPA" and prediksi == "IPA":
                    TP += 1

                elif aktual == "IPS" and prediksi == "IPS":
                    TN += 1

                elif aktual == "IPS" and prediksi == "IPA":
                    FP += 1

                elif aktual == "IPA" and prediksi == "IPS":
                    FN += 1

            total = TP + TN + FP + FN

            accuracy = (
                (TP + TN) / total * 100
            ) if total > 0 else 0

            precision = (
                TP / (TP + FP) * 100
            ) if (TP + FP) > 0 else 0

            recall = (
                TP / (TP + FN) * 100
            ) if (TP + FN) > 0 else 0

            f1 = (
                2 * precision * recall /
                (precision + recall)
            ) if (precision + recall) > 0 else 0

            hasil_tabel.append([
                k,
                round(accuracy, 2),
                round(precision, 2),
                round(recall, 2),
                round(f1, 2)
            ])

        self.table.setRowCount(
            len(hasil_tabel)
        )

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "K",
            "Accuracy (%)",
            "Precision (%)",
            "Recall (%)",
            "F1 Score (%)"
        ])

        for baris, row in enumerate(
            hasil_tabel
        ):

            for kolom, nilai in enumerate(
                row
            ):

                self.table.setItem(
                    baris,
                    kolom,
                    QTableWidgetItem(
                        str(nilai)
                    )
                )