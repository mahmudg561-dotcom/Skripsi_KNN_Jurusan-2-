"""
🎓 SISTEM REKOMENDASI JURUSAN SMA
Modern PyQt5 Application Launcher
"""

import sys
from PyQt5.QtWidgets import QApplication
from login_siswa import LoginSiswa


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginSiswa()
    window.show()
    sys.exit(app.exec_())
