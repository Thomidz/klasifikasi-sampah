<div align="center">

# ♻️ LastDance — Klasifikasi Sampah

**Klasifikasi Jenis Sampah Rumah Tangga Menggunakan Transfer Learning MobileNetV2 dengan ResNet50 sebagai Model Pembanding**

Proyek Mata Kuliah Computer Vision · 2026  
Program Studi S1 Ilmu Komputer  
FASILKOM-TI, Universitas Sumatera Utara

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Local_Demo-FF4B4B?logo=streamlit&logoColor=white)
![Model](https://img.shields.io/badge/Model-MobileNetV2-2E7D32)
![Classes](https://img.shields.io/badge/Kategori-12-555555)

</div>

---

## 📖 Tentang Proyek

LastDance merupakan prototipe aplikasi klasifikasi jenis sampah berbasis web yang dikembangkan menggunakan **Streamlit** dan model **MobileNetV2** dengan pendekatan *transfer learning*. Model mampu mengklasifikasikan citra ke dalam 12 kategori sampah dengan akurasi **95,99%** pada dataset pengujian penelitian.

ResNet50 digunakan sebagai model pembanding dalam penelitian, sedangkan MobileNetV2 diintegrasikan ke aplikasi demonstrasi.

## ✨ Fitur Aplikasi

- Unggah citra sampah dari perangkat.
- Ambil citra secara langsung menggunakan kamera.
- Klasifikasi ke dalam 12 kategori sampah.
- Tampilkan tiga prediksi dengan probabilitas tertinggi (*Top-3 Prediction*).
- Tampilkan kategori, tingkat keyakinan, dan saran penanganan sampah.
- Berikan peringatan apabila probabilitas prediksi tertinggi di bawah 60%.

## 📊 Informasi dan Perbandingan Model

| Informasi | MobileNetV2 | ResNet50 |
| :--- | :---: | :---: |
| Akurasi test set | 95,99% | **96,68%** |
| Peran | Model aplikasi | Model pembanding |

| Konfigurasi | Keterangan |
| :--- | :--- |
| Metode | Transfer Learning |
| Ukuran input | 224 × 224 × 3 piksel |
| Jumlah kelas | 12 kategori |
| Jumlah data pengujian | 2.318 citra |
| Framework aplikasi | Streamlit |
| Akses demo | Lokal (`localhost:8501`) |

**Dataset:** [Garbage Classification (12 Classes) — Kaggle](https://www.kaggle.com/datasets/mostafaabla/garbage-classification)

## 💻 Persyaratan Sistem

- Windows.
- Python 3.12 (direkomendasikan; sesuaikan dengan versi dependensi pada `requirements.txt`).
- Koneksi internet untuk instalasi library pertama kali.
- Browser, seperti Google Chrome atau Microsoft Edge.
- Kamera laptop atau webcam untuk menggunakan fitur kamera.

## 📁 Struktur File

```text
07_Prototype_Demo/
├── app.py
├── class_names.json
├── mobilenetv2_sampah.keras
├── requirements.txt
├── run.bat
└── README.md
```

| File | Keterangan |
| :--- | :--- |
| `app.py` | Source code utama aplikasi |
| `class_names.json` | Daftar label kategori sampah |
| `mobilenetv2_sampah.keras` | Model MobileNetV2 hasil pelatihan |
| `requirements.txt` | Daftar library yang diperlukan |
| `run.bat` | Instalasi dan menjalankan aplikasi secara otomatis |
| `README.md` | Dokumentasi dan panduan penggunaan |

## 🚀 Cara Menjalankan Aplikasi

Unduh repository melalui **Code → Download ZIP**, lalu ekstrak file ZIP. Jika menggunakan folder pengumpulan proyek, buka folder `07_Prototype_Demo`. Pastikan seluruh file aplikasi tersedia dalam satu folder.

### Opsi A — Otomatis (direkomendasikan)

1. Pastikan Python sudah terinstal.
2. Klik dua kali file `run.bat`.
3. Pada penggunaan pertama, program akan membuat virtual environment dan menginstal library secara otomatis.
4. Setelah instalasi selesai, aplikasi akan dijalankan.

### Opsi B — Manual melalui CMD

Buka CMD pada folder yang berisi `app.py`, kemudian jalankan perintah berikut secara berurutan.

**1. Buat virtual environment**

```cmd
python -m venv venv
```

**2. Aktifkan virtual environment**

```cmd
venv\Scripts\activate
```

**3. Instal dependensi**

```cmd
python -m pip install -r requirements.txt
```

**4. Jalankan aplikasi**

```cmd
python -m streamlit run app.py
```

### Akses aplikasi

Setelah aplikasi berjalan, buka browser dan akses:

**[http://localhost:8501](http://localhost:8501)**

Alamat ini hanya dapat diakses secara lokal pada perangkat yang menjalankan aplikasi. Jika virtual environment dan dependensi sudah tersedia, cukup aktifkan environment dan jalankan perintah Streamlit.

## 📸 Cara Menggunakan Aplikasi

1. Buka halaman aplikasi klasifikasi sampah.
2. Unggah citra sampah atau ambil gambar melalui kamera.
3. Model akan memproses citra dan menampilkan hasil klasifikasi.
4. Periksa tiga prediksi teratas, tingkat keyakinan, kategori, dan saran penanganan.
5. Perhatikan peringatan apabila tingkat keyakinan prediksi tertinggi di bawah 60%.

Untuk menghentikan aplikasi, tekan `Ctrl + C` pada jendela CMD yang menjalankan Streamlit.

## 📝 Catatan Penggunaan

- Model telah dilatih sebelumnya sehingga pengguna tidak perlu melakukan training ulang.
- Internet diperlukan untuk instalasi library pertama kali. Setelah dependensi terinstal, inferensi dapat dilakukan secara lokal selama aplikasi tidak menggunakan layanan eksternal.
- Akurasi yang dicantumkan merupakan hasil evaluasi pada test set penelitian, bukan jaminan akurasi untuk setiap citra baru.
- Aplikasi ini merupakan prototipe demonstrasi proyek Computer Vision, bukan layanan klasifikasi yang telah divalidasi di lapangan.

---

<div align="center">

**LastDance — Computer Vision Project**  
S1 Ilmu Komputer · FASILKOM-TI · Universitas Sumatera Utara  
2026

</div>
