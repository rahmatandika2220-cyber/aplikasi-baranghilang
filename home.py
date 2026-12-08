
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="FIND IT",
    page_icon="🔎",
    layout="wide"
)

# Data barang
if "barang" not in st.session_state:
    st.session_state.barang = [
        {
            "ID": 1,
            "Nama Barang": "Dompet Hitam",
            "Kategori": "Aksesoris",
            "Jenis": "Hilang",
            "Lokasi": "Kantin Kampus",
            "Tanggal": "2026-12-01",
            "Deskripsi": "Dompet berwarna hitam",
            "Status": "Belum ditemukan",
            "Kontak": "081234567890"
        },
        {
            "ID": 2,
            "Nama Barang": "Botol Minum",
            "Kategori": "Peralatan",
            "Jenis": "Temuan",
            "Lokasi": "Ruang Kelas",
            "Tanggal": "2026-12-02",
            "Deskripsi": "Botol minum warna biru",
            "Status": "Menunggu pemilik",
            "Kontak": "082345678901"
        }
    ]

# Halaman Home
def halaman_home():

    st.title("🔎 Selamat Datang di FIND IT")
    st.write("Aplikasi untuk membantu mahasiswa menemukan barang hilang dan barang temuan.")

    df = pd.DataFrame(st.session_state.barang)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Barang", len(df))
    col2.metric("Barang Hilang", len(df[df["Jenis"] == "Hilang"]))
    col3.metric("Barang Temuan", len(df[df["Jenis"] == "Temuan"]))

    st.subheader("Informasi Aplikasi")

    st.info("FIND IT membantu mahasiswa melaporkan barang yang hilang maupun barang yang ditemukan.")

    st.subheader("Daftar Barang Terbaru")

    st.dataframe(
        df[["Nama Barang", "Jenis", "Lokasi", "Status"]],
        use_container_width=True,
        hide_index=True
    )

# Navigasi halaman
halaman = st.navigation(
    [
        st.Page(halaman_home, title="Home", icon="🏠", default=True),
        st.Page("hilang.py", title="Barang Hilang", icon="📦"),
        st.Page("temuan.py", title="Barang Temuan", icon="🔍"),
        st.Page("detail.py", title="Detail Barang", icon="📋")
    ]
)

halaman.run()
