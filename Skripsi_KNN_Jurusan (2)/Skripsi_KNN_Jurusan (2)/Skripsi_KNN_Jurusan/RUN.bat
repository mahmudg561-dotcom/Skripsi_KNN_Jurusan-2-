@echo off
REM Start the KNN Recommendation System
REM This batch file will launch the Python application

echo.
echo ===============================================
echo  Sistem Rekomendasi Jurusan SMA
echo  Modern PyQt5 Application
echo ===============================================
echo.

cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe run_app.py
) else (
    python run_app.py
)

if errorlevel 1 (
    echo.
    echo Error: Failed to run application
    echo Please make sure Python and dependencies are installed
    echo Run: pip install -r requirements.txt
    echo.
    pause
)
