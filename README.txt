# PANDUAN MENJALANKAN APLIKASI KLASIFIKASI SAMPAH

Proyek Mata Kuliah Computer Vision
Program Studi S1 Ilmu Komputer
FASILKOM-TI, Universitas Sumatera Utara
2026

## 1. Deskripsi Aplikasi

Aplikasi ini merupakan prototipe klasifikasi jenis sampah berbasis website menggunakan Streamlit dan model MobileNetV2 dengan pendekatan Transfer Learning. Model mampu mengklasifikasikan citra ke dalam 12 kategori sampah dengan akurasi sebesar 95,99% pada dataset pengujian.

## 2. Persyaratan Sistem

- Sistem operasi Windows.
- Python 3.12 (direkomendasikan).
- Koneksi internet untuk instalasi library pertama kali.
- Browser, seperti Google Chrome atau Microsoft Edge.

## 3. Kelengkapan File

- app.py : Source code utama aplikasi.
- class_names.json : Daftar label kategori sampah.
- mobilenetv2_sampah.keras : Model hasil pelatihan.
- requirements.txt : Daftar library yang dibutuhkan.
- run.bat : Program untuk instalasi dan menjalankan aplikasi secara otomatis.
- README.txt : Panduan penggunaan aplikasi.

## 4. Cara Menjalankan Aplikasi Secara Otomatis

1. Unduh seluruh folder 07_Prototype_Demo.
2. Ekstrak folder apabila masih berbentuk ZIP.
3. Pastikan Python sudah terinstal.
4. Klik dua kali pada file run.bat.
5. Pada penggunaan pertama, program akan membuat virtual environment dan menginstal library secara otomatis.
6. Setelah instalasi selesai, aplikasi akan dijalankan.
7. Buka browser dan akses http://localhost:8501 apabila website tidak terbuka secara otomatis.

## 5. Cara Menjalankan Aplikasi Secara Manual

Apabila run.bat tidak dapat dijalankan, buka CMD pada folder aplikasi dan jalankan perintah berikut secara berurutan:

python -m venv venv

venv\Scripts\activate

python -m pip install -r requirements.txt

python -m streamlit run app.py

## 6. Cara Menggunakan Aplikasi

1. Buka halaman website klasifikasi sampah.
2. Unggah citra sampah atau gunakan kamera.
3. Model akan memproses citra dan menampilkan hasil klasifikasi.
4. Aplikasi menampilkan tiga prediksi dengan probabilitas tertinggi (Top-3 Prediction), kategori sampah, dan saran penanganan.
5. Apabila tingkat keyakinan prediksi tertinggi berada di bawah 60%, aplikasi akan menampilkan peringatan.

## 7. Cara Menghentikan Aplikasi

Tekan Ctrl + C pada jendela CMD yang menjalankan aplikasi.

## 8. Informasi Model

Model implementasi : MobileNetV2

Model pembanding : ResNet50

Metode : Transfer Learning

Ukuran input : 224 × 224 × 3 piksel

Jumlah kelas : 12 kategori

Jumlah data pengujian : 2.318 citra

Akurasi MobileNetV2 : 95,99%

Akurasi ResNet50 : 96,68%

Dataset : https://www.kaggle.com/datasets/mostafaabla/garbage-classification

## 9. Catatan

Model telah dilatih sebelumnya sehingga pengguna tidak perlu melakukan training ulang. Koneksi internet diperlukan untuk instalasi library pertama kali. Setelah seluruh dependensi terinstal, aplikasi dapat menjalankan inferensi secara lokal tanpa koneksi internet selama tidak menggunakan layanan eksternal.

Akurasi yang dicantumkan merupakan hasil evaluasi pada test set penelitian, bukan jaminan akurasi untuk setiap citra baru yang diunggah.