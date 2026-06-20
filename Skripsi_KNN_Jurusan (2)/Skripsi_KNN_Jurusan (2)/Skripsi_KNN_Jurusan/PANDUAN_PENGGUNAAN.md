# 📖 PANDUAN PENGGUNAAN APLIKASI SISTEM REKOMENDASI JURUSAN

## 🚀 Memulai Aplikasi

### Opsi 1: Login Siswa
```bash
python login_siswa.py
```

Gunakan untuk siswa yang ingin mendapatkan rekomendasi jurusan.

**Alur untuk Siswa:**
1. Login dengan username dan password siswa
2. Dashboard Siswa muncul dengan 3 pilihan menu:
   - 📊 **Input Nilai Akademik**: Masukkan nilai IPA, IPS, MTK, B.Indo, B.Inggris
   - 📝 **Isi Kuesioner**: Jawab 30 pertanyaan tentang minat dan bakat
   - 🎯 **Lihat Hasil Rekomendasi**: Lihat rekomendasi jurusan berdasarkan algoritma KNN
   - 🚪 **Logout**: Keluar dari aplikasi

### Opsi 2: Login Admin
```bash
python main.py
```

Gunakan untuk admin yang ingin mengelola data training dan testing.

**Alur untuk Admin:**
1. Login dengan username dan password admin
2. Dashboard Admin muncul dengan beberapa pilihan:

#### 📊 Manajemen Data
- **Input Data Training**: Masukkan data latih secara manual
- **Upload Data Training CSV**: Import data dari file CSV

#### 🧠 Pemrosesan Model
- **Proses KNN**: Jalankan algoritma KNN untuk data testing
- **Hasil Rekomendasi**: Lihat hasil rekomendasi

#### 📈 Evaluasi Model
- **Akurasi KNN**: Evaluasi performa model dengan berbagai nilai K

---

## 📋 Format File CSV

### Data Training CSV
File CSV harus memiliki format berikut (gunakan delimiter `;`):

```
nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips;jurusan
Ahmad Reza;85;75;90;80;85;95;80;IPA
Budi Santoso;78;88;75;82;88;75;98;IPS
Citra Dewi;92;68;95;85;82;98;72;IPA
```

**Penjelasan Kolom:**
- `nama`: Nama siswa
- `ipa`: Nilai mata pelajaran IPA (0-100)
- `ips`: Nilai mata pelajaran IPS (0-100)
- `mtk`: Nilai Matematika (0-100)
- `bahasa_indonesia`: Nilai Bahasa Indonesia (0-100)
- `bahasa_inggris`: Nilai Bahasa Inggris (0-100)
- `skor_ipa`: Skor kuesioner IPA (0-150)
- `skor_ips`: Skor kuesioner IPS (0-150)
- `jurusan`: Kategori jurusan (IPA atau IPS)

### Data Testing CSV
File CSV testing hampir sama, tapi tanpa kolom `jurusan`:

```
nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips
Dewi Lestari;80;85;78;86;87;90;95
Eka Putra;89;72;93;84;80;96;75
```

---

## 🎨 Interface Design

### Color Scheme
Aplikasi menggunakan tema **Glassmorphism + Gradient** dengan palet warna:

- **Ungu**: #8B5CF6 (Primary)
- **Pink**: #EC4899 (Secondary)
- **Dark Background**: #1F1F2E - #2D1B3D
- **Text**: White (#FFFFFF)

### Visual Elements

#### 🔹 Glassmorphic Cards
Efek transparansi dengan blur yang memberikan kesan "kaca" untuk setiap card dan container.

#### 🔹 Gradient Buttons
Tombol dengan gradient dari ungu ke pink yang smooth dengan hover effect.

#### 🔹 Modern Input Fields
Input field dengan rounded corners dan focus effect yang menarik.

#### 🔹 Header & Footer
Setiap halaman memiliki header yang konsisten dengan subtitle informatif.

---

## 💾 Struktur Database

Aplikasi menggunakan tabel-tabel berikut:

### siswa
```sql
- id_siswa (PK)
- nama
- username
- password
```

### admin
```sql
- id_admin (PK)
- username
- password
```

### nilai_siswa
```sql
- id_nilai (PK)
- siswa_id (FK)
- ipa
- ips
- mtk
- indo
- ing
```

### kuesioner
```sql
- id_kuesioner (PK)
- siswa_id (FK)
- skor_ipa
- skor_ips
```

### data_training
```sql
- id_training (PK)
- nama
- ipa, ips, mtk
- bahasa_indonesia
- bahasa_inggris
- skor_ipa
- skor_ips
- jurusan
```

### data_testing
```sql
- id_testing (PK)
- nama
- ipa, ips, mtk
- bahasa_indonesia
- bahasa_inggris
- skor_ipa
- skor_ips
- rekomendasi_jurusan (hasil prediksi)
```

---

## ⚙️ Konfigurasi Database

File `database.py` berisi fungsi koneksi ke MySQL:

```python
def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rekomendasi_jurusan"
    )
```

Sesuaikan dengan konfigurasi MySQL Anda.

---

## 🔍 Algoritma K-Nearest Neighbor (KNN)

### Cara Kerja

1. **Perhitungan Jarak**: Menggunakan Euclidean Distance
   ```
   distance = sqrt((x1-x2)² + (y1-y2)² + ... + (z1-z2)²)
   ```

2. **K Tetangga Terdekat**: Memilih K data training terdekat

3. **Voting**: Menentukan class berdasarkan mayoritas K tetangga

### Nilai K yang Tersedia
- K=1: Sensitivity tinggi, rentan noise
- K=3: Balanced
- K=5: **Rekomendasi** (Default)
- K=7: Lebih stabil
- K=9: Sangat stabil

---

## 🧪 Evaluasi Model

Aplikasi menampilkan 4 metrik evaluasi:

### 1. **Accuracy (Akurasi)**
Persentase prediksi yang benar dari total data.
```
Accuracy = (TP + TN) / (TP + TN + FP + FN) × 100%
```

### 2. **Precision**
Persentase prediksi positif (IPA) yang benar.
```
Precision = TP / (TP + FP) × 100%
```

### 3. **Recall**
Persentase kasus IPA yang berhasil diprediksi.
```
Recall = TP / (TP + FN) × 100%
```

### 4. **F1 Score**
Rata-rata harmonis dari Precision dan Recall.
```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

---

## 🐛 Troubleshooting

### Aplikasi tidak dapat terhubung ke database
**Solusi:**
1. Pastikan MySQL server berjalan
2. Periksa konfigurasi di `database.py`
3. Pastikan database `rekomendasi_jurusan` sudah dibuat

### Error pada upload CSV
**Solusi:**
1. Pastikan format CSV benar (delimiter `;`)
2. Pastikan jumlah kolom sesuai (9 untuk training, 8 untuk testing)
3. Pastikan file encoded UTF-8

### Hasil rekomendasi tidak muncul
**Solusi:**
1. Pastikan data training sudah diupload
2. Pastikan siswa sudah mengisi nilai dan kuesioner
3. Pastikan skor kuesioner dalam range yang valid

---

## 📚 File-File Penting

### Core Files
- `main.py` - Entry point untuk login admin
- `login_siswa.py` - Entry point untuk login siswa
- `database.py` - Koneksi database

### UI Components
- `theme.py` - Tema dan styling global
- `ui_components.py` - Custom widgets

### Halaman Aplikasi
- `dashboard_siswa.py` - Dashboard siswa
- `dashboard_admin.py` - Dashboard admin
- `form_input_nilai.py` - Form input nilai
- `form_kuesioner.py` - Form kuesioner
- `data_training.py` - Input data training
- `upload_training.py` - Upload data training
- `upload_testing.py` - Upload data testing
- `hasil_rekomendasi.py` - Tampilan hasil
- `proses_knn.py` - Proses KNN
- `akurasi_knn.py` - Evaluasi model

---

## 💡 Tips Penggunaan

1. **Default K=5**: Gunakan K=5 untuk hasil yang balanced
2. **Data Quality**: Semakin banyak dan berkualitas data training, semakin akurat prediksi
3. **Normalisasi Data**: Pastikan data dalam range yang sama (0-100 untuk nilai, 0-150 untuk skor)
4. **Backup Database**: Lakukan backup database secara berkala
5. **Admin Password**: Jangan bagikan password admin ke orang lain

---

## 📞 Support

Untuk pertanyaan atau masalah, silakan hubungi administrator sistem.

---

**Terima kasih telah menggunakan Sistem Rekomendasi Jurusan KNN!** 🎓
