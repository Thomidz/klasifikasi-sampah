@echo off
title Aplikasi Klasifikasi Sampah
cd /d "%~dp0"

echo ==========================================
echo APLIKASI KLASIFIKASI SAMPAH
echo MobileNetV2 - Computer Vision
echo ==========================================

if not exist "venv\Scripts\python.exe" (
    echo Membuat virtual environment...
    python -m venv venv
    if errorlevel 1 goto error
)

if not exist "venv\installed.flag" (
    echo Menginstal library...
    venv\Scripts\python.exe -m pip install -r requirements.txt
    if errorlevel 1 goto error
    echo OK > "venv\installed.flag"
)

echo Menjalankan aplikasi...
venv\Scripts\python.exe -m streamlit run app.py
if errorlevel 1 goto error

pause
exit /b 0

:error
echo Terjadi kesalahan. Periksa instalasi Python dan library.
pause
exit /b 1
