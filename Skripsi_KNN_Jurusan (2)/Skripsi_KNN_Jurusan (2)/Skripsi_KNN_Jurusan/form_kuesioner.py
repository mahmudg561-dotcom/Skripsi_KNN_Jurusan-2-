from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QFrame,
    QScrollArea,
    QComboBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from database import koneksi
from hasil_rekomendasi import HasilRekomendasi
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, ModernComboBox,
    GlassFrame, get_secondary_button
)


class FormKuesioner(QWidget):
    def __init__(self, siswa_id):
        super().__init__()
        self.siswa_id = siswa_id
        
        self.setWindowTitle("Kuesioner Minat dan Bakat")
        self.resize(700, 800)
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
        
        title = ModernLabel("Kuesioner Minat dan Bakat", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Jawab pertanyaan berikut untuk mengetahui minat dan bakat Anda", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT WITH SCROLL =====
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                background: transparent;
                border: none;
            }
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
        """)
        
        content_widget = QWidget()
        content_widget.setStyleSheet("background: transparent;")
        self.layout = QVBoxLayout(content_widget)
        self.layout.setContentsMargins(40, 30, 40, 30)
        self.layout.setSpacing(25)
        
        self.questions = []
        self.inputs = []

        def add_question(text):
            question_frame = GlassFrame()
            question_layout = QVBoxLayout(question_frame)
            question_layout.setContentsMargins(15, 12, 15, 12)
            question_layout.setSpacing(8)
            
            label = ModernLabel(text, style="subtitle")
            label.setWordWrap(True)
            question_layout.addWidget(label)
            
            combo = ModernComboBox()
            combo.addItems(["1 - Sangat Tidak Setuju", "2 - Tidak Setuju", 
                           "3 - Netral", "4 - Setuju", "5 - Sangat Setuju"])
            combo.setMinimumHeight(40)
            question_layout.addWidget(combo)
            
            self.layout.addWidget(question_frame)
            self.inputs.append(combo)

        # IPA
        section_ipa = ModernLabel("📊 MINAT IPA", style="subtitle")
        section_ipa.setStyleSheet("color: #A78BFA; margin-top: 10px;")
        self.layout.addWidget(section_ipa)
        
        ipa_soal = [
            "Saya tertarik dengan mata pelajaran Matematika",
            "Saya menyukai percobaan dan praktikum IPA",
            "Saya ingin mempelajari Fisika lebih dalam",
            "Saya senang dengan mata pelajaran Biologi",
            "Saya tertarik dengan Kimia dan reaksi kimia"
        ]
        for q in ipa_soal:
            add_question(q)

        # IPS
        section_ips = ModernLabel("📈 MINAT IPS", style="subtitle")
        section_ips.setStyleSheet("color: #F472B6; margin-top: 20px;")
        self.layout.addWidget(section_ips)
        
        ips_soal = [
            "Saya tertarik dengan Ekonomi dan bisnis",
            "Saya menyukai pelajaran Sejarah",
            "Saya senang diskusi tentang isu sosial",
            "Saya tertarik dengan Geografi dan peta",
            "Saya menyukai pelajaran tentang organisasi sosial"
        ]
        for q in ips_soal:
            add_question(q)

        # Kemampuan Akademik
        section_akademik = ModernLabel("🧠 KEMAMPUAN AKADEMIK", style="subtitle")
        section_akademik.setStyleSheet("color: #A78BFA; margin-top: 20px;")
        self.layout.addWidget(section_akademik)
        
        akademik = [
            "Saya mahir dalam perhitungan matematika",
            "Saya bagus dalam materi yang bersifat hafalan",
            "Saya terampil dalam analisis dan berpikir logis",
            "Saya mahir menyelesaikan soal-soal hitungan",
            "Saya cepat memahami materi melalui membaca dan menghafal"
        ]
        for q in akademik:
            add_question(q)

        # Minat Bakat
        section_bakat = ModernLabel("⭐ MINAT & BAKAT", style="subtitle")
        section_bakat.setStyleSheet("color: #F472B6; margin-top: 20px;")
        self.layout.addWidget(section_bakat)
        
        bakat = [
            "Saya bercita-cita bekerja di bidang sains atau teknologi",
            "Saya bercita-cita bekerja di bidang sosial atau bisnis",
            "Saya senang dengan angka, logika, dan pemecahan masalah",
            "Saya pandai berkomunikasi dengan orang lain",
            "Saya tertarik dengan penemuan ilmiah dan inovasi"
        ]
        for q in bakat:
            add_question(q)
        
        self.layout.addStretch()
        
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)
        
        # ===== BUTTONS =====
        footer = QFrame()
        footer.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.05);
                border-top: 1px solid rgba(255, 255, 255, 0.1);
            }
        """)
        footer.setMinimumHeight(70)
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(40, 15, 40, 15)
        footer_layout.setSpacing(15)
        
        btn_proses = GradientButton("✅ Proses Hasil", size="large")
        btn_proses.clicked.connect(self.proses)
        footer_layout.addWidget(btn_proses)
        
        btn_cancel = get_secondary_button("❌ Batal")
        btn_cancel.setMinimumHeight(45)
        btn_cancel.setMinimumWidth(150)
        btn_cancel.clicked.connect(self.close)
        footer_layout.addWidget(btn_cancel)
        
        main_layout.addWidget(footer)
        
        self.setLayout(main_layout)

    def proses(self):
        # Extract rating number (1-5) from text like "5 - Sangat Setuju"
        values = [int(i.currentText()[0]) for i in self.inputs]

        # ===== split skor =====
        skor_ipa = sum(values[0:5]) + sum(values[10:15]) + sum(values[20:25])
        skor_ips = sum(values[5:10]) + sum(values[15:20]) + sum(values[25:30])

        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            INSERT INTO kuesioner_minat (siswa_id, skor_ipa, skor_ips)
            VALUES (%s,%s,%s)
        """, (self.siswa_id, skor_ipa, skor_ips))

        db.commit()

        self.hasil = HasilRekomendasi(self.siswa_id)
        self.hasil.show()
        self.close()