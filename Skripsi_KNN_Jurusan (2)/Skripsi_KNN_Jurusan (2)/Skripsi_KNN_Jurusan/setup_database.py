"""
🔧 Database Setup Utility - Auto Setup Database Schema
Jalankan ini untuk membuat/fix database schema secara otomatis
"""

import pymysql
from pymysql import Error

def setup_database():
    """Setup database schema dengan struktur yang benar"""
    
    # Database connection info
    HOST = "localhost"
    USER = "root"
    PASSWORD = ""
    DATABASE = "rekomendasi_knn"
    
    try:
        print("\n" + "="*60)
        print("🔧 DATABASE SETUP UTILITY")
        print("="*60)
        
        # Connect to MySQL (without database first)
        print("\n⏳ Connecting to MySQL Server...")
        conn = pymysql.connect(
            host=HOST,
            user=USER,
            password=PASSWORD
        )
        cursor = conn.cursor()
        print("✅ Connected to MySQL Server")
        
        # Create database if not exists
        print(f"\n⏳ Checking/Creating database '{DATABASE}'...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")
        cursor.execute(f"USE {DATABASE}")
        print(f"✅ Database '{DATABASE}' ready")
        
        # SQL commands for table creation
        sql_commands = [
            # 1. Admin table
            """
            CREATE TABLE IF NOT EXISTS admin (
                id_admin INT PRIMARY KEY AUTO_INCREMENT,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(100) NOT NULL,
                nama_admin VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            
            # 2. Siswa table
            """
            CREATE TABLE IF NOT EXISTS siswa (
                id_siswa INT PRIMARY KEY AUTO_INCREMENT,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(100) NOT NULL,
                nama VARCHAR(100) NOT NULL,
                kelas VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            
            # 3. Nilai Akademik table
            """
            CREATE TABLE IF NOT EXISTS nilai_akademik (
                id_nilai INT PRIMARY KEY AUTO_INCREMENT,
                siswa_id INT NOT NULL,
                ipa FLOAT,
                ips FLOAT,
                mtk FLOAT,
                bahasa_indonesia FLOAT,
                bahasa_inggris FLOAT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
            )
            """,
            
            # 4. Kuesioner Minat table
            """
            CREATE TABLE IF NOT EXISTS kuesioner_minat (
                id_kuesioner INT PRIMARY KEY AUTO_INCREMENT,
                siswa_id INT NOT NULL,
                skor_ipa INT,
                skor_ips INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
            )
            """,
            
            # 5. Data Training table
            """
            CREATE TABLE IF NOT EXISTS data_training (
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
            )
            """,
            
            # 6. Data Testing table
            """
            CREATE TABLE IF NOT EXISTS data_testing (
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
            )
            """,
            
            # 7. Hasil Rekomendasi table
            """
            CREATE TABLE IF NOT EXISTS hasil_rekomendasi (
                id_hasil INT PRIMARY KEY AUTO_INCREMENT,
                siswa_id INT NOT NULL,
                rekomendasi_jurusan VARCHAR(10),
                k_value INT DEFAULT 5,
                akurasi FLOAT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (siswa_id) REFERENCES siswa(id_siswa)
            )
            """,
        ]
        
        # Execute all CREATE TABLE commands
        print("\n⏳ Creating tables...")
        for i, sql in enumerate(sql_commands, 1):
            try:
                cursor.execute(sql)
                print(f"   ✅ Table {i}/{len(sql_commands)} created/verified")
            except Error as err:
                print(f"   ⚠️  Table {i}/{len(sql_commands)}: {err}")
        
        # Insert demo data
        print("\n⏳ Inserting demo data...")
        
        # Clear existing data
        try:
            cursor.execute("DELETE FROM admin")
            cursor.execute("DELETE FROM siswa")
            cursor.execute("DELETE FROM data_training")
            print("   ✅ Cleared existing demo data")
        except:
            pass
        
        # Insert admin
        try:
            cursor.execute(
                "INSERT INTO admin (username, password, nama_admin) VALUES (%s, %s, %s)",
                ('admin', '123456', 'Administrator')
            )
            print("   ✅ Admin account created (username: admin, password: 123456)")
        except Error as err:
            print(f"   ⚠️  Admin: {err}")
        
        # Insert siswa
        try:
            cursor.execute(
                "INSERT INTO siswa (username, password, nama, kelas) VALUES (%s, %s, %s, %s)",
                ('siswa1', '123456', 'Siswa Satu', '11-IPA')
            )
            cursor.execute(
                "INSERT INTO siswa (username, password, nama, kelas) VALUES (%s, %s, %s, %s)",
                ('siswa2', '123456', 'Siswa Dua', '11-IPS')
            )
            print("   ✅ Siswa accounts created (username: siswa1/siswa2, password: 123456)")
        except Error as err:
            print(f"   ⚠️  Siswa: {err}")
        
        # Insert training data
        training_data = [
            ('Ahmad Reza', 85, 75, 90, 80, 85, 95, 80, 'IPA'),
            ('Budi Santoso', 78, 88, 75, 82, 88, 75, 98, 'IPS'),
            ('Citra Dewi', 92, 68, 95, 85, 82, 98, 72, 'IPA'),
            ('Dewi Lestari', 80, 85, 78, 86, 87, 90, 95, 'IPS'),
            ('Eka Putra', 89, 72, 93, 84, 80, 96, 75, 'IPA'),
            ('Fitra Andini', 82, 82, 88, 83, 84, 92, 92, 'IPA'),
            ('Gita Saputra', 75, 92, 72, 90, 91, 68, 99, 'IPS'),
            ('Hanif Rahman', 87, 70, 91, 78, 79, 95, 70, 'IPA'),
            ('Ina Wijaya', 81, 84, 80, 89, 86, 88, 94, 'IPS'),
            ('Joko Susanto', 90, 66, 92, 82, 81, 97, 68, 'IPA'),
        ]
        
        try:
            for data in training_data:
                cursor.execute(
                    "INSERT INTO data_training (nama, ipa, ips, mtk, bahasa_indonesia, bahasa_inggris, skor_ipa, skor_ips, jurusan) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    data
                )
            print(f"   ✅ {len(training_data)} training data records inserted")
        except Error as err:
            print(f"   ⚠️  Training data: {err}")
        
        # Commit all changes
        conn.commit()
        print("\n✅ Database setup completed successfully!")
        
        print("\n" + "="*60)
        print("📋 CREDENTIALS FOR LOGIN")
        print("="*60)
        print("\n👨‍💼 ADMIN:")
        print("   Username: admin")
        print("   Password: 123456")
        print("\n👨‍🎓 SISWA:")
        print("   Username: siswa1 (atau siswa2)")
        print("   Password: 123456")
        print("\n" + "="*60)
        
        conn.close()
        print("\n✅ Database connection closed")
        return True
        
    except Error as err:
        print(f"\n❌ Error: {err}")
        print("\n⚠️  Troubleshooting:")
        print("   1. Pastikan MySQL server sudah running")
        print("   2. Pastikan username/password MySQL benar (cek di database.py)")
        print("   3. Jika password berbeda, edit script ini:")
        print("      PASSWORD = 'your_password'")
        return False
    
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False


if __name__ == "__main__":
    success = setup_database()
    
    if success:
        print("\n🚀 Sekarang Anda bisa jalankan aplikasi dengan:")
        print("   python run_app.py")
        print("   atau double-click RUN.bat")
    else:
        print("\n❌ Setup gagal. Cek error message di atas.")
    
    input("\nTekan ENTER untuk exit...")
