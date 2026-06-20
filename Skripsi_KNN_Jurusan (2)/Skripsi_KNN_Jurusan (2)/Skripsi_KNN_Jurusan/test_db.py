from database import koneksi

try:
    conn = koneksi()
    print("Koneksi berhasil")
    conn.close()
except Exception as e:
    print("Error:", e)