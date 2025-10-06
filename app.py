import streamlit as st
from PIL import Image
import numpy as np
import pandas as pd

# ===============================
# ⚙️ KONFIGURASI HALAMAN
# ===============================
st.set_page_config(page_title="Image RGB Matrix Viewer", layout="wide")

# ===============================
# 🧩 CSS CUSTOM STYLE
# ===============================
st.markdown("""
    <style>
    /* ======= GENERAL ======= */
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
        max-width: 1200px !important;
    }

    /* ======= TITLE ======= */
    .main-title {
        text-align: center;
        color: #111;
        font-weight: 800;
        font-size: 30px;
        margin-bottom: -5px;
    }
    .sub-title {
        text-align: center;
        color: #555;
        font-size: 15px;
        margin-bottom: 25px;
    }

    /* ======= IMAGE + INPUT SIDE BY SIDE ======= */
    .image-box, .input-box {
        display: inline-block;
        vertical-align: top;
    }
    .image-box img {
        border-radius: 10px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
    }
    .input-box {
        background: #f8f9fa;
        border-radius: 10px;
        border: 1px solid #ddd;
        padding: 15px 18px;
        margin-left: 15px;
        width: 300px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }

    /* ======= SELECTED RGB BOX ======= */
    .rgb-box {
        border-radius: 8px;
        margin-top: 12px;
        padding: 10px 14px;
        font-weight: 600;
        color: #222;
    }

    /* ======= DATAFRAME ======= */
    .stDataFrame table td, .stDataFrame table th {
        font-size: 11px !important;
        padding: 2px 4px !important;
    }
    </style>
""", unsafe_allow_html=True)

# ===============================
# 🧩 HEADER
# ===============================
st.markdown("<h1 class='main-title'>🎨 Image RGB Matrix Viewer</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'><b>Elvincent Fernandez</b> — 50422465</p>", unsafe_allow_html=True)

# ===============================
# 📤 UPLOAD GAMBAR
# ===============================
uploaded_file = st.file_uploader("📁 Pilih gambar", type=["jpg", "jpeg", "png", "bmp", "webp"])

if uploaded_file:
    # Konversi ke RGB
    image = Image.open(uploaded_file).convert("RGB")
    rgb_array = np.array(image)

    # ===============================
    # 🖼️ IMAGE + INPUT DALAM SATU BARIS
    # ===============================
    col1, col2 = st.columns([1.5, 1], gap="small")

    with col1:
        st.image(image, caption=None, use_container_width=False, width=350)

    with col2:
        st.markdown("<h4 style='margin-top:0; color:#333;'>🧭 Pilih Koordinat</h4>", unsafe_allow_html=True)

        c1, c2 = st.columns([1, 1], gap="small")
        with c1:
            x_val = st.number_input("X", min_value=0, max_value=image.width - 1, value=0, step=1)
        with c2:
            y_val = st.number_input("Y", min_value=0, max_value=image.height - 1, value=0, step=1)

        selected_rgb = rgb_array[int(y_val), int(x_val)]
        r, g, b = selected_rgb

        st.markdown(f"""
            <div class='rgb-box' style='background-color:rgba({r},{g},{b},0.15);
                                        border-left:6px solid rgb({r},{g},{b});'>
                🎯 <b>R:</b> {r}, <b>G:</b> {g}, <b>B:</b> {b}
            </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # ===============================
    # 📊 TABEL RGB TANPA TEKS ALAY
    # ===============================
    st.markdown("<hr style='margin:20px 0;'>", unsafe_allow_html=True)

    max_rows, max_cols = 625, 625
    sample_rgb = rgb_array[:max_rows, :max_cols, :]
    df_rgb = pd.DataFrame([[f"{r},{g},{b}" for r, g, b in row] for row in sample_rgb])

    st.dataframe(df_rgb, use_container_width=True, height=450, hide_index=True)

else:
    st.info("⬆️ Silakan upload gambar terlebih dahulu untuk melihat hasil RGB Matrix.")
