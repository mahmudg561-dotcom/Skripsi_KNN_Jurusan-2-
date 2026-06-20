-- =====================================================
-- SQL SCRIPT: Fix Database Schema untuk Rekomendasi KNN
-- =====================================================
-- Jalankan script ini di phpMyAdmin untuk fix database

USE rekomendasi_knn;

-- 1. DROP existing tables (OPTIONAL - jika ingin reset total)
-- DROP TABLE IF EXISTS data_testing;
-- DROP TABLE IF EXISTS data_training;
-- DROP TABLE IF EXISTS hasil_rekomendasi;
-- DROP TABLE IF EXISTS kuesioner_minat;
-- DROP TABLE IF EXISTS nilai_akademik;
-- DROP TABLE IF EXISTS siswa;
-- DROP TABLE IF EXISTS admin;
-- DROP TABLE IF EXISTS users;

-- 2. CREATE/ALTER admin table
DROP TABLE IF EXISTS admin;
CREATE TABLE admin (
  id_admin INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL,
  nama_admin VARCHAR(100),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. CREATE/ALTER siswa table
DROP TABLE IF EXISTS siswa;
CREATE TABLE siswa (
  id_siswa INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL,
  nama VARCHAR(100) NOT NULL,
  kelas VARCHAR(20),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. CREATE/ALTER nilai_akademik table
DROP TABLE IF EXISTS nilai_akademik;
CREATE TABLE nilai_akademik (
  id_nilai INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT NOT NULL,
  ipa FLOAT,
  ips FLOAT,
  mtk FLOAT,
  bahasa_indonesia FLOAT,
  bahasa_inggris FLOAT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);

-- 5. CREATE/ALTER kuesioner_minat table
DROP TABLE IF EXISTS kuesioner_minat;
CREATE TABLE kuesioner_minat (
  id_kuesioner INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT NOT NULL,
  skor_ipa INT,
  skor_ips INT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);

-- 6. CREATE/ALTER data_training table
DROP TABLE IF EXISTS data_training;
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

-- 7. CREATE/ALTER data_testing table
DROP TABLE IF EXISTS data_testing;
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

-- 8. CREATE/ALTER hasil_rekomendasi table
DROP TABLE IF EXISTS hasil_rekomendasi;
CREATE TABLE hasil_rekomendasi (
  id_hasil INT PRIMARY KEY AUTO_INCREMENT,
  siswa_id INT NOT NULL,
  rekomendasi_jurusan VARCHAR(10),
  k_value INT DEFAULT 5,
  akurasi FLOAT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
);

-- 9. CREATE/ALTER users table (optional backup)
DROP TABLE IF EXISTS users;
CREATE TABLE users (
  id INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL,
  role VARCHAR(20),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 10. INSERT demo data

-- Insert Admin (username: admin, password: 123456)
INSERT INTO admin (username, password, nama_admin) VALUES 
('admin', '123456', 'Administrator');

-- Insert Siswa (username: siswa1, password: 123456)
INSERT INTO siswa (username, password, nama, kelas) VALUES 
('siswa1', '123456', 'Siswa Satu', '11-IPA'),
('siswa2', '123456', 'Siswa Dua', '11-IPS');

-- Insert sample training data
INSERT INTO data_training (nama, ipa, ips, mtk, bahasa_indonesia, bahasa_inggris, skor_ipa, skor_ips, jurusan) VALUES 
('Ahmad Reza', 85, 75, 90, 80, 85, 95, 80, 'IPA'),
('Budi Santoso', 78, 88, 75, 82, 88, 75, 98, 'IPS'),
('Citra Dewi', 92, 68, 95, 85, 82, 98, 72, 'IPA'),
('Dewi Lestari', 80, 85, 78, 86, 87, 90, 95, 'IPS'),
('Eka Putra', 89, 72, 93, 84, 80, 96, 75, 'IPA'),
('Fitra Andini', 82, 82, 88, 83, 84, 92, 92, 'IPA'),
('Gita Saputra', 75, 92, 72, 90, 91, 68, 99, 'IPS'),
('Hanif Rahman', 87, 70, 91, 78, 79, 95, 70, 'IPA'),
('Ina Wijaya', 81, 84, 80, 89, 86, 88, 94, 'IPS'),
('Joko Susanto', 90, 66, 92, 82, 81, 97, 68, 'IPA');

-- =====================================================
-- 📋 SUMMARY
-- =====================================================
-- ✅ Admin table: username='admin', password='123456'
-- ✅ Siswa table: username='siswa1', password='123456'
-- ✅ Sample training data sudah diisi
-- ✅ Semua foreign keys sudah dikonfigurasi
-- ✅ Ready untuk login!
-- =====================================================

-- Verify tables
SHOW TABLES;
DESCRIBE admin;
DESCRIBE siswa;
