from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from data_training import DataTraining
from upload_training import UploadTraining
from upload_testing import UploadTesting
from proses_knn import ProsesKNN
from hasil_rekomendasi import HasilRekomendasi
from akurasi_knn import AkurasiKNN
from theme import GLOBAL_STYLESHEET
from ui_components import (
    ModernLabel, GradientButton, GlassFrame,
    get_secondary_button, StatCard
)


class DashboardAdmin(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Dashboard Admin - Sistem Rekomendasi Jurusan")
        self.resize(1200, 800)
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
        header_layout.setContentsMargins(40, 25, 40, 25)
        header_layout.setSpacing(10)
        
        title = ModernLabel("Dashboard Admin", style="title")
        header_layout.addWidget(title)
        
        subtitle = ModernLabel("Kelola data training, testing, dan evaluasi model KNN", style="hint")
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header)
        
        # ===== CONTENT =====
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
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(40, 30, 40, 40)
        content_layout.setSpacing(30)
        
        # ===== SECTION 1: DATA MANAGEMENT =====
        section1_title = ModernLabel("📊 Manajemen Data", style="subtitle")
        content_layout.addWidget(section1_title)
        
        grid1 = QGridLayout()
        grid1.setSpacing(20)
        
        # Data Training Button
        btn_training = self.create_action_card(
            "📥 Input Data Training",
            "Masukkan data latih untuk model KNN"
        )
        btn_training.clicked.connect(self.buka_training)
        grid1.addWidget(btn_training, 0, 0)
        
        # Upload Training Button
        btn_upload_training = self.create_action_card(
            "⬆️ Upload Data Training CSV",
            "Import data training dari file CSV"
        )
        btn_upload_training.clicked.connect(self.buka_upload_training)
        grid1.addWidget(btn_upload_training, 0, 1)
        
        # Upload Testing Button
        btn_upload_testing = self.create_action_card(
            "⬆️ Upload Data Testing CSV",
            "Import data testing dari file CSV"
        )
        btn_upload_testing.clicked.connect(self.buka_upload_testing)
        grid1.addWidget(btn_upload_testing, 1, 0)
        
        content_layout.addLayout(grid1)
        
        # ===== SECTION 2: MODEL PROCESSING =====
        section2_title = ModernLabel("🧠 Pemrosesan Model", style="subtitle")
        content_layout.addWidget(section2_title)
        
        grid2 = QGridLayout()
        grid2.setSpacing(20)
        
        # KNN Processing Button
        btn_knn = self.create_action_card(
            "⚙️ Proses KNN",
            "Jalankan algoritma K-Nearest Neighbor"
        )
        btn_knn.clicked.connect(self.buka_knn)
        grid2.addWidget(btn_knn, 0, 0)
        
        # Hasil Rekomendasi Button
        btn_hasil = self.create_action_card(
            "📋 Hasil Rekomendasi",
            "Lihat hasil rekomendasi jurusan"
        )
        btn_hasil.clicked.connect(self.buka_hasil)
        grid2.addWidget(btn_hasil, 0, 1)
        
        content_layout.addLayout(grid2)
        
        # ===== SECTION 3: EVALUATION =====
        section3_title = ModernLabel("📈 Evaluasi Model", style="subtitle")
        content_layout.addWidget(section3_title)
        
        grid3 = QGridLayout()
        grid3.setSpacing(20)
        
        # Akurasi KNN Button
        btn_akurasi = self.create_action_card(
            "📊 Akurasi KNN",
            "Evaluasi performa model dengan berbagai nilai K"
        )
        btn_akurasi.clicked.connect(self.buka_akurasi)
        grid3.addWidget(btn_akurasi, 0, 0)
        
        content_layout.addLayout(grid3)
        
        content_layout.addStretch()
        
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)
        
        # ===== FOOTER =====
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
        
        logout_btn = get_secondary_button("🚪 Keluar")
        logout_btn.setMinimumHeight(45)
        logout_btn.setMinimumWidth(150)
        logout_btn.clicked.connect(self.logout)
        footer_layout.addStretch()
        footer_layout.addWidget(logout_btn)
        
        main_layout.addWidget(footer)
        
        self.setLayout(main_layout)
    
    def create_action_card(self, title, description):
        """Membuat action card dengan title dan description"""
        card = GlassFrame()
        card.setMinimumHeight(120)
        card.setCursor(Qt.PointingHandCursor)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(8)
        
        title_label = ModernLabel(title, style="subtitle")
        layout.addWidget(title_label)
        
        desc_label = QLabel(description)
        desc_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.7);
                font-size: 9pt;
                font-family: 'Segoe UI';
            }
        """)
        layout.addWidget(desc_label)
        
        layout.addStretch()
        
        # Hover effect via stylesheet
        card.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 15px;
            }
            QFrame:hover {
                background: rgba(255, 255, 255, 0.12);
                border: 2px solid rgba(139, 92, 246, 0.5);
            }
        """)
        
        btn = QPushButton(card)
        btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                padding: 0px;
            }
        """)
        btn.setGeometry(0, 0, 400, 120)
        
        # Create a wrapper button that calls the connected slot
        wrapper = QPushButton(card)
        wrapper.setGeometry(0, 0, 400, 120)
        wrapper.setStyleSheet("background: transparent; border: none;")
        
        # Return button instead of card for connecting slots
        card._button = wrapper
        
        # Override the clicked signal
        original_mousePressEvent = card.mousePressEvent
        def mousePressEvent(event):
            wrapper.clicked.emit()
            return original_mousePressEvent(event)
        card.mousePressEvent = mousePressEvent
        
        # Return the wrapper button for connection
        return wrapper
    
    def buka_training(self):
        self.formTraining = DataTraining()
        self.formTraining.show()

    def buka_upload_training(self):
        self.formUploadTraining = UploadTraining()
        self.formUploadTraining.show()

    def buka_upload_testing(self):
        self.formUploadTesting = UploadTesting()
        self.formUploadTesting.show()

    def buka_knn(self):
        self.formKNN = ProsesKNN()
        self.formKNN.show()

    def buka_hasil(self):
        self.formHasil = HasilRekomendasi(None)
        self.formHasil.show()

    def buka_akurasi(self):
        self.formAkurasi = AkurasiKNN()
        self.formAkurasi.show()

    def logout(self):
        from login_siswa import LoginSiswa

        self.login = LoginSiswa()
        self.login.show()
        self.close()