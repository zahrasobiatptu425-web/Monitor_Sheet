import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

# Judul Halaman
st.set_page_config(page_title="Monitor Data Real-Time", layout="wide")

st.title("📊 Web Monitor Data Otomatis")
st.write("Data ini diambil langsung dari Google Sheets.")

# --- BAGIAN PENTING: GANTI LINK DI BAWAH INI ---
url = "https://script.google.com/macros/s/AKfycbw9QCxwJnGXkVmMyUlY9rgutzTSvF86rCreDTpi0UlwWLKhVmC-HyzjgsA3NLff2Ls_Gw/exec"

try:
    # Koneksi ke Google Sheets
    conn = st.connection("gsheets", type=GSheetsConnection)
    df = conn.read(spreadsheet=url)

    # Menampilkan 3 data terbaru dalam bentuk kotak (Metric)
    st.subheader("Update Terakhir")
    col1, col2 = st.columns(2)
    col1.metric("Total Baris Data", len(df))
    col2.info("Data otomatis diperbarui saat halaman di-refresh")

    # Menampilkan Tabel (10 data terakhir agar yang muncul yang paling baru)
    st.subheader("📋 10 Data Terakhir")
    st.dataframe(df.tail(10), use_container_width=True)

    # Membuat Grafik
    st.subheader("📈 Visualisasi Grafik")
    st.line_chart(df)

except Exception as e:
    st.error(f"Gagal memuat data. Pastikan link Google Sheet benar dan sudah di-share 'Anyone with the link'. Error: {e}")

# Tombol Refresh manual
if st.button('Refresh Data'):
    st.rerun()