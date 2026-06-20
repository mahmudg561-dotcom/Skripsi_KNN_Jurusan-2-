# 📱 Dokumentasi Redesign UI/UX Sistem Rekomendasi Jurusan

## 🎨 Ringkasan Perubahan Desain

Seluruh antarmuka aplikasi telah didesain ulang dengan menerapkan konsep **Glassmorphism + Gradient Dashboard** yang modern, premium, dan futuristik. Desain mengikuti referensi visual dengan dominasi warna ungu dan pink yang konsisten di seluruh aplikasi.

---

## 🎯 Fitur Desain Utama

### 1. **Glassmorphism Effect**
- Transparansi dengan blur effect pada card, modal, dan frame
- Border dengan transparansi 15% untuk efek kaca
- Background semi-transparent rgba untuk depth

### 2. **Gradient Palette**
- **Primary Gradient**: Ungu (#8B5CF6) ke Pink (#EC4899)
- **Background Gradient**: #1F1F2E ke #2D1B3D (dark theme)
- **Hover Gradient**: Lebih terang dari primary untuk feedback visual

### 3. **Modern Typography**
- Font family: Segoe UI, Arial, sans-serif
- Size variants: 8pt (hint), 9pt (normal), 10pt (body), 11pt (header), 20pt+ (title)
- Font weight: Normal, 500 (medium), 600 (semi-bold), Bold

### 4. **Interactive Elements**
- Tombol dengan gradient background dan hover effect
- Smooth transitions dan animasi hover (0.3s ease)
- Focus states untuk input dengan border gradient
- Progress bars dengan gradient chunk

### 5. **Layout & Spacing**
- Margin konsisten: 30-40px di sisi utama
- Spacing antar elemen: 15-25px
- Border radius: 10-15px untuk rounded corners
- Shadow: Soft shadow dengan transparansi

---

## 📑 File-File Baru

### **theme.py**
File pusat untuk semua styling aplikasi. Berisi:
- Palet warna lengkap (COLORS, GRADIENTS)
- Global stylesheet untuk seluruh aplikasi
- Helper functions untuk styling tertentu

**Penggunaan:**
```python
from theme import GLOBAL_STYLESHEET
widget.setStyleSheet(GLOBAL_STYLESHEET)
```

### **ui_components.py**
Custom widgets dan komponen reusable dengan styling terpasang:

- **GlassFrame**: Frame dengan glassmorphism effect
- **GradientButton**: Button dengan gradient dan hover effect
- **ModernLineEdit**: Input field dengan desain modern
- **ModernComboBox**: ComboBox dengan styling modern
- **ModernLabel**: Label dengan variant style (title, subtitle, header, hint)
- **StatCard**: Card untuk menampilkan statistik
- **ModernDataTable**: Frame untuk membungkus tabel
- **ActionButtonGroup**: Frame untuk mengelompokkan tombol

**Penggunaan:**
```python
from ui_components import GradientButton, ModernLineEdit, GlassFrame

btn = GradientButton("Click Me", size="large")
input_field = ModernLineEdit("Placeholder")
frame = GlassFrame()
```

---

## 🖼️ Halaman-Halaman yang Diupdate

### 1. **Login Siswa** (login_siswa.py)
- Layout split: Branding di kiri, Form di kanan
- Gradient background di left section
- Glass effect form container di right
- Welcome message dengan emoji
- Info text untuk akses akun

### 2. **Login Admin** (main.py)
- Desain sama dengan login siswa
- Branding admin-specific
- Modern form dengan validation

### 3. **Dashboard Siswa** (dashboard_siswa.py)
- Header dengan welcome section
- 4 action cards: Input Nilai, Isi Kuesioner, Lihat Hasil, Logout
- Icon pada setiap button
- Glass effect containers
- Responsive layout

### 4. **Dashboard Admin** (dashboard_admin.py)
- Header dengan title dan subtitle
- 3 section: Manajemen Data, Pemrosesan Model, Evaluasi
- Grid layout dengan action cards (2x2, 2x1, 1x1)
- Hover effect pada cards
- Footer dengan logout button
- Scrollable content

### 5. **Input Nilai Akademik** (form_input_nilai.py)
- Header dengan gradient background
- Form container dengan glassmorphism
- 5 input fields untuk nilai mata pelajaran
- Styled buttons (Save + Cancel)
- Data persisten ke database

### 6. **Kuesioner Minat & Bakat** (form_kuesioner.py)
- Scroll area untuk 30 pertanyaan
- 4 section: Minat IPA, Minat IPS, Kemampuan Akademik, Minat & Bakat
- Color-coded section labels
- Combo box rating 1-5 untuk setiap pertanyaan
- Header dan footer yang konsisten

### 7. **Input Data Training** (data_training.py)
- Form lengkap untuk 9 parameter siswa
- Styled input fields dan combo box
- Fungsi save ke database
- Error handling yang proper

### 8. **Upload Data (Training/Testing)** (upload_training.py, upload_testing.py)
- File dialog untuk memilih CSV
- Info section dengan format help
- Progress bar untuk tracking
- Status label untuk feedback
- Info hints tentang CSV format

### 9. **Proses KNN** (proses_knn.py)
- K value selection dengan combo box
- Info section tentang rekomendasi K
- Progress bar dan status label
- Proper error handling

### 10. **Hasil Rekomendasi** (hasil_rekomendasi.py)
- Header informatif
- Data siswa dalam container glass
- Hasil rekomendasi dengan warna berbeda (IPA=hijau, IPS=oranye)
- Deskripsi hasil yang meaningful
- Clean layout

### 11. **Evaluasi Model** (akurasi_knn.py)
- Header dengan informasi evaluasi
- Tabel dengan styling modern (gradient header, alternating rows)
- Legend untuk menjelaskan metrik
- Results untuk K=1,3,5,7,9
- Professional layout

---

## 🎨 Color Reference

| Nama | Hex | Penggunaan |
|------|-----|-----------|
| Primary | #8B5CF6 | Button gradient, highlights |
| Secondary | #EC4899 | Button gradient, accents |
| Dark BG | #1F1F2E | Main background |
| Darker BG | #2D1B3D | Gradient stops |
| Text Primary | #FFFFFF | Main text |
| Text Secondary | #E0E0E0 | Secondary text |
| Success | #10B981 | Positive indicators |
| Warning | #F59E0B | Warnings |
| Error | #EF4444 | Errors |
| Glass BG | rgba(255,255,255,0.05) | Semi-transparent bg |
| Glass Border | rgba(255,255,255,0.15) | Glass border |

---

## 🔄 Fitur Interaktif

### Hover Effects
- Button: Warna lebih terang + transform translateY(-2px)
- Card: Background lebih terang + border highlight
- Input: Background lebih terang + border gradient
- Label: Smooth color transition

### Focus Effects
- Input fields: Border berubah menjadi gradient ungu
- Buttons: Background lebih gelap saat ditekan
- ComboBox: Border gradient saat focus

### Animations
- Smooth transitions: 0.3s ease
- Progress bar animation smooth
- Dialog box fade in

---

## 📱 Responsive Design

### Window Sizing
- Login forms: 1000x600px (landscape)
- Dashboards: 1200x800px minimum
- Forms: 600-700x600-850px
- Auto-center semua windows di center screen

### Layout
- VBoxLayout untuk vertical stacking
- HBoxLayout untuk horizontal arrangement
- Grid layouts untuk card arrangements
- Scroll area untuk konten panjang

---

## 🚀 Cara Menggunakan

### Menjalankan Aplikasi

**Login Siswa:**
```bash
python login_siswa.py
```

**Login Admin:**
```bash
python main.py
```

### Menggunakan Components

```python
from theme import GLOBAL_STYLESHEET
from ui_components import GradientButton, ModernLineEdit, GlassFrame

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(GLOBAL_STYLESHEET)
        
        # Create layout
        layout = QVBoxLayout()
        
        # Add glass frame
        frame = GlassFrame()
        frame_layout = QVBoxLayout(frame)
        
        # Add modern input
        input_field = ModernLineEdit("Masukkan data...")
        frame_layout.addWidget(input_field)
        
        # Add gradient button
        button = GradientButton("Simpan", size="large")
        frame_layout.addWidget(button)
        
        layout.addWidget(frame)
        self.setLayout(layout)
```

---

## ✅ Testing Checklist

- ✅ Semua window center di screen
- ✅ Gradient konsisten di seluruh app
- ✅ Hover effects smooth
- ✅ Input focus effects berfungsi
- ✅ Tombol dapat diklik dan responsive
- ✅ Tabel headers gradient
- ✅ Scroll area berfungsi dengan smooth
- ✅ Database operations tetap berfungsi
- ✅ Error messages ditampilkan dengan baik
- ✅ Transitions smooth dan tidak stuttering

---

## 📝 Catatan Penting

1. **Database**: Semua fungsi database tetap sama, hanya UI yang diubah
2. **Logic**: Tidak ada perubahan logic program, hanya styling
3. **Kompatibilitas**: Menggunakan PyQt5 standard, kompatibel dengan Python 3.6+
4. **Font**: Menggunakan system fonts (Segoe UI, Arial), tidak perlu font installation

---

## 🔗 Dependencies

- PyQt5 (untuk UI)
- MySQL Connector (untuk database)

**Install:**
```bash
pip install PyQt5 mysql-connector-python
```

---

**Desain selesai dengan konsistensi visual penuh, glassmorphism effects, dan modern gradient aesthetic.**
