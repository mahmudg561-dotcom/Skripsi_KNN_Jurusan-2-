# 🎓 Sistem Rekomendasi Jurusan SMA - K-Nearest Neighbor

![Python](https://img.shields.io/badge/python-3.6%2B-blue)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15%2B-green)
![MySQL](https://img.shields.io/badge/MySQL-5.7%2B-orange)
![License](https://img.shields.io/badge/license-MIT-blue)

Aplikasi desktop modern untuk rekomendasi pemilihan jurusan SMA menggunakan algoritma **K-Nearest Neighbor (KNN)** dengan antarmuka yang elegan dan futuristik.

---

## ✨ Fitur Utama

### 👨‍🎓 Untuk Siswa
- **Login Siswa**: Akses personal untuk setiap siswa
- **Input Nilai Akademik**: Masukkan nilai 5 mata pelajaran (IPA, IPS, Matematika, B.Indonesia, B.Inggris)
- **Isi Kuesioner**: Menjawab 30 pertanyaan tentang minat dan bakat
- **Rekomendasi Jurusan**: Dapatkan rekomendasi jurusan (IPA/IPS) berdasarkan analisis KNN

### 👨‍💼 Untuk Admin
- **Manajemen Data Training**: Input atau upload data latih dari CSV
- **Manajemen Data Testing**: Upload data testing untuk evaluasi
- **Proses KNN**: Jalankan algoritma KNN dengan berbagai nilai K
- **Evaluasi Model**: Lihat metrik akurasi, precision, recall, dan F1-score

### 🎨 Desain UI/UX
- **Glassmorphism Effect**: Efek transparansi dan blur yang modern
- **Gradient Theme**: Dominasi warna ungu dan pink yang konsisten
- **Responsive Layout**: Antarmuka yang menyesuaikan dengan ukuran window
- **Smooth Animations**: Transisi dan hover effect yang halus
- **Modern Components**: Custom widgets dengan styling premium

---

## 🚀 Quick Start

### Instalasi Dependencies
```bash
pip install -r requirements.txt
```

### Menjalankan Aplikasi

**Login Siswa:**
```bash
python login_siswa.py
```

**Login Admin:**
```bash
python main.py
```

### Database Setup
1. Buat database MySQL: `rekomendasi_jurusan`
2. Update konfigurasi di `database.py`
3. Buat tabel-tabel yang diperlukan

---

## 📁 Struktur Proyek

```
Skripsi_KNN_Jurusan/
├── main.py                      # Entry point login admin
├── login_siswa.py              # Entry point login siswa
├── database.py                 # Konfigurasi database
├── theme.py                    # Tema global dan styling
├── ui_components.py            # Custom widgets
├── dashboard_siswa.py          # Dashboard siswa
├── dashboard_admin.py          # Dashboard admin
├── form_input_nilai.py         # Form input nilai
├── form_kuesioner.py           # Form kuesioner
├── data_training.py            # Input data training
├── upload_training.py          # Upload CSV training
├── upload_testing.py           # Upload CSV testing
├── hasil_rekomendasi.py        # Tampilan hasil KNN
├── proses_knn.py              # Eksekusi KNN
├── akurasi_knn.py             # Evaluasi model
├── requirements.txt            # Dependencies
├── DOKUMENTASI_REDESIGN.md     # Dokumentasi UI/UX
├── PANDUAN_PENGGUNAAN.md       # Panduan lengkap
└── README.md                   # File ini
```

---

## 🎨 Palet Warna

| Elemen | Warna | Hex |
|--------|-------|-----|
| Primary | Ungu | #8B5CF6 |
| Secondary | Pink | #EC4899 |
| Background | Dark | #1F1F2E |
| Accent | Lighter Ungu | #A78BFA |
| Text | White | #FFFFFF |
| Text Secondary | Gray | #E0E0E0 |

---

## 🧠 Algoritma K-Nearest Neighbor

### Prinsip Kerja
1. **Perhitungan Jarak**: Menggunakan Euclidean Distance antara data testing dan training
2. **Pencarian Tetangga**: Menemukan K data training terdekat
3. **Voting**: Menentukan class berdasarkan mayoritas tetangga
4. **Rekomendasi**: Output jurusan IPA atau IPS

### Formula Jarak
```
d = √[(x₁-x₂)² + (y₁-y₂)² + ... + (z₁-z₂)²]
```

### Parameter yang Digunakan
- Nilai IPA (0-100)
- Nilai IPS (0-100)
- Nilai Matematika (0-100)
- Nilai Bahasa Indonesia (0-100)
- Nilai Bahasa Inggris (0-100)
- Skor Kuesioner IPA (0-150)
- Skor Kuesioner IPS (0-150)

---

## 📊 Evaluasi Model

Aplikasi menampilkan 4 metrik evaluasi:

### Accuracy (Akurasi)
Persentase keseluruhan prediksi yang benar
```
(TP + TN) / Total × 100%
```

### Precision
Keakuratan prediksi positif (IPA)
```
TP / (TP + FP) × 100%
```

### Recall
Sensitivitas terhadap kasus IPA
```
TP / (TP + FN) × 100%
```

### F1-Score
Rata-rata harmonis Precision dan Recall
```
2 × (Precision × Recall) / (Precision + Recall)
```

---

## 🗄️ Database Schema

### Tabel: siswa
```sql
CREATE TABLE siswa (
  id_siswa INT PRIMARY KEY AUTO_INCREMENT,
  nama VARCHAR(100),
  username VARCHAR(50) UNIQUE,
  password VARCHAR(100)
);
```

### Tabel: admin
```sql
CREATE TABLE admin (
  id_admin INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) UNIQUE,
  password VARCHAR(100)
);
```

### Tabel: nilai_siswa
```sql
CREATE TABLE nilai_siswa (
  id_nilai INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT,
  ipa FLOAT,
  ips FLOAT,
  mtk FLOAT,
  indo FLOAT,
  ing FLOAT,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);
```

### Tabel: kuesioner
```sql
CREATE TABLE kuesioner (
  id_kuesioner INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT,
  skor_ipa INT,
  skor_ips INT,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);
```

### Tabel: data_training
```sql
CREATE TABLE data_training (
  id_training INT PRIMARY KEY AUTO_INCREMENT,
  nama VARCHAR(100),
  ipa FLOAT,
  ips FLOAT,
  mtk FLOAT,
  bahasa_indonesia FLOAT,
  bahasa_inggris FLOAT,
  skor_ipa INT,
  skor_ips INT,
  jurusan VARCHAR(10)
);
```

### Tabel: data_testing
```sql
CREATE TABLE data_testing (
  id_testing INT PRIMARY KEY AUTO_INCREMENT,
  nama VARCHAR(100),
  ipa FLOAT,
  ips FLOAT,
  mtk FLOAT,
  bahasa_indonesia FLOAT,
  bahasa_inggris FLOAT,
  skor_ipa INT,
  skor_ips INT,
  rekomendasi_jurusan VARCHAR(10)
);
```

---

## 🔐 Kredensial Default

### Admin
- Username: `admin`
- Password: `123456`

### Siswa (Contoh)
- Username: `siswa1`
- Password: `123456`

*⚠️ Catatan: Ubah password default saat production!*

---

## 📋 Format File CSV

### Data Training
```csv
nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips;jurusan
Ahmad Reza;85;75;90;80;85;95;80;IPA
Budi Santoso;78;88;75;82;88;75;98;IPS
```

### Data Testing
```csv
nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips
Citra Dewi;92;68;95;85;82;98;72
Dewi Lestari;80;85;78;86;87;90;95
```

---

## 🛠️ Teknologi yang Digunakan

| Komponen | Teknologi |
|----------|-----------|
| UI Framework | PyQt5 |
| Database | MySQL |
| Language | Python 3.6+ |
| Algorithm | K-Nearest Neighbor |
| Styling | QSS (Qt Style Sheets) |

---

## 📱 Kompatibilitas

- ✅ Windows 7+
- ✅ macOS 10.12+
- ✅ Linux (Ubuntu 16.04+)
- ✅ Python 3.6+

---

## 📚 Dokumentasi

- [DOKUMENTASI_REDESIGN.md](DOKUMENTASI_REDESIGN.md) - Detail desain UI/UX
- [PANDUAN_PENGGUNAAN.md](PANDUAN_PENGGUNAAN.md) - Panduan lengkap aplikasi

---

## 🤝 Kontribusi

Kontribusi, bug reports, dan saran perbaikan sangat diterima!

---

## 📝 Lisensi

Proyek ini dilisensikan di bawah MIT License - lihat file LICENSE untuk detail.

---

## 👤 Author

Developed with ❤️ for educational purposes

**Sistem Rekomendasi Jurusan SMA - K-Nearest Neighbor Algorithm**

---

## 📞 Support & Contact

Untuk pertanyaan atau bantuan teknis, silakan hubungi administrator.

---

## 🎯 Roadmap

- [x] Implementasi algoritma KNN
- [x] Desain UI dengan glassmorphism
- [x] Fungsi login siswa & admin
- [x] Form input nilai & kuesioner
- [x] Upload data CSV
- [x] Evaluasi model KNN
- [ ] Integrasi API eksternal
- [ ] Mobile version
- [ ] Cloud synchronization

---

**Terima kasih telah menggunakan Sistem Rekomendasi Jurusan!** 🎓✨
