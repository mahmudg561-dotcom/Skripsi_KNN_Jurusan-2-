import csv

from PyQt5.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QFileDialog,
    QMessageBox
)

from database import koneksi


class UploadTesting(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Upload Data Testing")
        self.setGeometry(500, 200, 500, 200)

        self.lblInfo = QLabel(
            "Pilih file CSV Data Testing",
            self
        )
        self.lblInfo.move(150, 40)

        self.btnUpload = QPushButton(
            "Upload CSV",
            self
        )
        self.btnUpload.move(180, 90)
        self.btnUpload.resize(120, 40)

        self.btnUpload.clicked.connect(
            self.upload_csv
        )

    def upload_csv(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Pilih File CSV",
            "",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        try:
            conn = koneksi()
            cursor = conn.cursor()

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                csv_reader = csv.DictReader(file)

                for row in csv_reader:

                    sql = """
                    INSERT INTO data_testing
                    (
                        nama,
                        ipa,
                        ips,
                        mtk,
                        bahasa_indonesia,
                        bahasa_inggris,
                        skor_ipa,
                        skor_ips,
                        jurusan
                    )
                    VALUES
                    (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                    """

                    cursor.execute(sql, (
                        row["nama"],
                        row["ipa"],
                        row["ips"],
                        row["mtk"],
                        row["bahasa_indonesia"],
                        row["bahasa_inggris"],
                        row["skor_ipa"],
                        row["skor_ips"],
                        row["jurusan"]
                    ))

            conn.commit()
            conn.close()

            QMessageBox.information(
                self,
                "Berhasil",
                "Data Testing Berhasil Diupload"
            )

        except Exception as e:

            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )