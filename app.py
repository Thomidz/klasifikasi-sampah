import json
import os

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps

st.set_page_config(page_title="Identifikasi Sampah", page_icon="♻️", layout="centered")

# ---------------- Konfigurasi ----------------
MODEL_PATH = "mobilenetv2_sampah.keras"
CLASS_PATH = "class_names.json"
IMG_SIZE = (224, 224)
THRESHOLD = 0.60     # di bawah nilai ini model dianggap kurang yakin
TEST_ACC = 95.2      # akurasi test set (ubah sesuai hasil Anda)
TEST_F1 = 93.2       # F1 macro test set (ubah sesuai hasil Anda)

# nama kelas di dataset -> (nama tampil, kategori, saran penanganan)
INFO = {
    "battery": ("Baterai", "Limbah B3 (berbahaya)",
                "Jangan dibuang bersama sampah biasa. Serahkan ke tempat pengumpulan limbah elektronik/B3."),
    "biological": ("Sampah organik", "Organik",
                   "Pisahkan sebagai sampah basah. Bisa diolah menjadi kompos."),
    "brown-glass": ("Kaca cokelat", "Anorganik (dapat didaur ulang)",
                    "Bilas dan pisahkan dari pecahan lain. Hati-hati pecahan tajam. Setor ke bank sampah atau pengepul."),
    "cardboard": ("Kardus", "Anorganik (dapat didaur ulang)",
                  "Lipat dan jaga tetap kering. Setor ke bank sampah atau pengepul."),
    "clothes": ("Pakaian", "Tekstil",
                "Jika masih layak, donasikan. Jika tidak, manfaatkan kembali sebagai kain lap."),
    "green-glass": ("Kaca hijau", "Anorganik (dapat didaur ulang)",
                    "Bilas dan pisahkan dari pecahan lain. Hati-hati pecahan tajam. Setor ke bank sampah atau pengepul."),
    "metal": ("Logam (kaleng)", "Anorganik (dapat didaur ulang)",
              "Kosongkan dan bilas, lalu setor ke bank sampah atau pengepul."),
    "paper": ("Kertas", "Anorganik (dapat didaur ulang)",
              "Jaga tetap kering dan bersih dari sisa makanan."),
    "plastic": ("Plastik", "Anorganik (dapat didaur ulang)",
                "Kosongkan dan bilas. Pisahkan berdasarkan jenis jika memungkinkan."),
    "shoes": ("Sepatu", "Tekstil / karet",
              "Jika masih layak, donasikan atau manfaatkan kembali."),
    "trash": ("Sampah residu", "Residu",
              "Sampah yang sulit didaur ulang. Buang ke tempat sampah residu."),
    "white-glass": ("Kaca bening", "Anorganik (dapat didaur ulang)",
                    "Bilas dan pisahkan dari pecahan lain. Hati-hati pecahan tajam. Setor ke bank sampah atau pengepul."),
}


@st.cache_resource(show_spinner="Memuat model...")
def load_model():
    if not (os.path.exists(MODEL_PATH) and os.path.exists(CLASS_PATH)):
        return None, None
    model = tf.keras.models.load_model(MODEL_PATH, compile=False)
    with open(CLASS_PATH, encoding="utf-8") as f:
        names = json.load(f)
    return model, names


def preprocess(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    # sama seperti saat training: resize bilinear, skala piksel 0-255
    x = tf.image.resize(np.asarray(img), IMG_SIZE).numpy()
    return x[None, ...]


model, class_names = load_model()

st.title("♻️ Identifikasi Jenis Sampah")
st.caption("Unggah atau ambil foto sampah, lalu model akan memprediksi jenisnya dari 12 kelas.")

if model is None:
    st.error(f"File model tidak ditemukan. Letakkan `{MODEL_PATH}` dan `{CLASS_PATH}` "
             "di folder yang sama dengan app.py.")
    st.stop()

tab_up, tab_cam = st.tabs(["📁 Unggah foto", "📷 Kamera"])
with tab_up:
    up = st.file_uploader("Pilih foto sampah", type=["jpg", "jpeg", "png"])
with tab_cam:
    cam = st.camera_input("Ambil foto sampah")
file = up if up is not None else cam

if file is None:
    st.info("Pilih atau ambil foto untuk memulai. Hasil terbaik: satu jenis sampah per foto, "
            "objek cukup dekat, dan latar tidak terlalu ramai.")
else:
    img = Image.open(file)
    probs = model.predict(preprocess(img), verbose=0)[0]
    order = probs.argsort()[::-1][:3]
    top = class_names[order[0]]
    conf = float(probs[order[0]])
    nama, kategori, saran = INFO.get(top, (top, "-", "-"))

    col1, col2 = st.columns(2)
    with col1:
        st.image(img, caption="Foto Anda")
    with col2:
        if conf >= THRESHOLD:
            st.success(f"**{nama}**  \n{conf * 100:.1f}% yakin")
            st.markdown(f"**Kategori:** {kategori}")
            st.markdown(f"**Saran:** {saran}")
        else:
            st.warning(f"Model kurang yakin (tebakan teratas: **{nama}**, {conf * 100:.1f}%). "
                       "Coba foto dengan pencahayaan lebih baik, objek lebih dekat, dan satu jenis sampah saja.")

    st.subheader("3 prediksi teratas")
    for i in order:
        n = INFO.get(class_names[i], (class_names[i],))[0]
        st.write(f"{n}: {probs[i] * 100:.1f}%")
        st.progress(float(probs[i]))

with st.expander("Tentang model dan keterbatasannya"):
    st.markdown(f"""
- Model: MobileNetV2 (transfer learning, bobot awal ImageNet) yang dilatih pada dataset Garbage Classification (12 kelas).
- Performa pada test set dataset: akurasi {TEST_ACC}% dan F1 macro {TEST_F1}%.
- Foto di lapangan bisa memberi hasil lebih rendah dari angka tersebut.
- Kelas yang paling sering tertukar: logam, plastik, dan kaca bening.
- Hasil prediksi hanyalah bantuan awal untuk memilah, bukan keputusan final.
""")
