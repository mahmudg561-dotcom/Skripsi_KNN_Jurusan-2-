# ⚡ QUICK START GUIDE

## 🚀 Langkah Pertama (5 Menit)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Setup Database MySQL
```bash
# Buat database baru
mysql> CREATE DATABASE rekomendasi_jurusan;

# Gunakan database
mysql> USE rekomendasi_jurusan;

# Import SQL schema (jika ada file)
mysql> source schema.sql;
```

### 3️⃣ Update Konfigurasi Database
Edit file `database.py`:
```python
def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="your_username",      # Ubah sesuai MySQL Anda
        password="your_password",  # Ubah sesuai MySQL Anda
        database="rekomendasi_jurusan"
    )
```

### 4️⃣ Jalankan Aplikasi
```bash
# Untuk Siswa
python login_siswa.py

# Untuk Admin
python main.py
```

---

## 🔐 Akun Default

### Admin Access
```
URL: Login Admin (python main.py)
Username: admin
Password: 123456
```

### Siswa Access
```
URL: Login Siswa (python login_siswa.py)
Username: siswa1
Password: 123456
```

---

## 📊 Alur Penggunaan

### Sebagai Siswa 👨‍🎓

```
1. Jalankan: python login_siswa.py
        ↓
2. Login dengan username & password
        ↓
3. Dashboard Siswa muncul dengan 4 menu:
   ├─ 📊 Input Nilai Akademik
   │  └─ Masukkan 5 nilai mata pelajaran
   │
   ├─ 📝 Isi Kuesioner
   │  └─ Jawab 30 pertanyaan tentang minat & bakat
   │
   ├─ 🎯 Lihat Hasil Rekomendasi
   │  └─ Lihat hasil KNN prediction
   │
   └─ 🚪 Logout
      └─ Keluar dari aplikasi
```

### Sebagai Admin 👨‍💼

```
1. Jalankan: python main.py
        ↓
2. Login dengan username & password admin
        ↓
3. Dashboard Admin muncul dengan sections:
   ├─ 📊 Manajemen Data
   │  ├─ Input Data Training (manual)
   │  └─ Upload Data Training CSV
   │
   ├─ 🧠 Pemrosesan Model
   │  ├─ Proses KNN (select K value)
   │  └─ Hasil Rekomendasi
   │
   └─ 📈 Evaluasi Model
      └─ Akurasi KNN (hasil evaluasi)
```

---

## 📁 File CSV Template

### Template Data Training
Simpan sebagai `training.csv` dengan format:
```
nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips;jurusan
Ahmad Reza;85;75;90;80;85;95;80;IPA
Budi Santoso;78;88;75;82;88;75;98;IPS
Citra Dewi;92;68;95;85;82;98;72;IPA
Dewi Lestari;80;85;78;86;87;90;95;IPS
Eka Putra;89;72;93;84;80;96;75;IPA
```

### Template Data Testing
Simpan sebagai `testing.csv` dengan format:
```
nama;ipa;ips;mtk;bahasa_indonesia;bahasa_inggris;skor_ipa;skor_ips
Fitra Andini;82;82;88;83;84;92;92
Gita Saputra;75;92;72;90;91;68;99
Hanif Rahman;87;70;91;78;79;95;70
```

---

## 🧪 Testing Checklist

Setelah instalasi, lakukan testing berikut:

- [ ] Aplikasi lancar saat startup
- [ ] Login admin berhasil
- [ ] Login siswa berhasil
- [ ] Input nilai form berfungsi
- [ ] Upload CSV berhasil
- [ ] Proses KNN berjalan
- [ ] Hasil rekomendasi muncul
- [ ] Evaluasi model ditampilkan
- [ ] Database insert/update berhasil
- [ ] Error handling berfungsi

---

## 🐛 Troubleshooting Cepat

### Error: ModuleNotFoundError
```bash
# Solusi: Install dependencies
pip install -r requirements.txt
```

### Error: Connection to MySQL failed
```bash
# Solusi: 
# 1. Pastikan MySQL running
# 2. Check username/password di database.py
# 3. Pastikan database sudah dibuat
```

### Error: CSV upload fails
```bash
# Solusi:
# 1. Gunakan delimiter ; (semicolon)
# 2. Pastikan jumlah kolom benar
# 3. Gunakan encoding UTF-8
```

### UI terlihat aneh/tidak standard
```bash
# Solusi: Update PyQt5
pip install --upgrade PyQt5
```

---

## 📝 SQL Schema

Buat tabel dengan script berikut:

```sql
-- Tabel Siswa
CREATE TABLE siswa (
  id_siswa INT PRIMARY KEY AUTO_INCREMENT,
  nama VARCHAR(100) NOT NULL,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL
);

-- Tabel Admin
CREATE TABLE admin (
  id_admin INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL
);

-- Tabel Nilai Siswa
CREATE TABLE nilai_siswa (
  id_nilai INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT NOT NULL,
  ipa FLOAT NOT NULL,
  ips FLOAT NOT NULL,
  mtk FLOAT NOT NULL,
  indo FLOAT NOT NULL,
  ing FLOAT NOT NULL,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);

-- Tabel Kuesioner
CREATE TABLE kuesioner (
  id_kuesioner INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT NOT NULL,
  skor_ipa INT NOT NULL,
  skor_ips INT NOT NULL,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);

-- Tabel Data Training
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

-- Tabel Data Testing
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

-- Insert sample data
INSERT INTO siswa VALUES 
(1, 'Siswa Satu', 'siswa1', '123456'),
(2, 'Siswa Dua', 'siswa2', '123456');

INSERT INTO admin VALUES 
(1, 'admin', '123456');
```

---

## 🎯 Next Steps

1. **Baca Dokumentasi**: Lihat [README.md](README.md)
2. **Lihat Desain Detail**: Lihat [DOKUMENTASI_REDESIGN.md](DOKUMENTASI_REDESIGN.md)
3. **Panduan Lengkap**: Lihat [PANDUAN_PENGGUNAAN.md](PANDUAN_PENGGUNAAN.md)
4. **Checklist**: Lihat [CHECKLIST_REDESIGN.md](CHECKLIST_REDESIGN.md)

---

## 💡 Tips

1. **Gunakan K=5** untuk hasil terbaik (balanced accuracy)
2. **Backup data training** sebelum eksperimen
3. **Gunakan data yang sama** untuk test consistency
4. **Check database** sesudah upload CSV
5. **Test dengan data kecil** dulu sebelum besar

---

## 📞 Help

Jika ada masalah:
1. Cek error message di console
2. Baca file troubleshooting di PANDUAN_PENGGUNAAN.md
3. Pastikan database sudah terkoneksi
4. Pastikan dependencies ter-install

---

**Happy using! 🎉**
