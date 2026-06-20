import pymysql

def koneksi():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="rekomendasi_knn",
        connect_timeout=5,
        charset="utf8mb4",
    )