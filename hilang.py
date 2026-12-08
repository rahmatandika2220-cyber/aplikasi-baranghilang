
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Barang Hilang",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Laporan Barang Hilang")
st.write("Silakan isi formulir jika kamu kehilangan barang.")

with st.form("form_hilang"):

    nama = st.text_input("Nama Barang")

    kategori = st.selectbox(
        "Kategori Barang",
        ["Elektronik", "Aksesoris", "Dokumen", "Peralatan", "Lainnya"]
    )

    lokasi = st.text_input("Lokasi Kehilangan")
    tanggal = st.date_input("Tanggal Kehilangan")
    deskripsi = st.text_area("Deskripsi Barang")
    kontak = st.text_input("Nomor Kontak")

    kirim = st.form_submit_button("Kirim Laporan")

    if kirim:
        if nama and lokasi and deskripsi and kontak:

            data = {
                "ID": len(st.session_state.barang) + 1,
                "Nama Barang": nama,
                "Kategori": kategori,
                "Jenis": "Hilang",
                "Lokasi": lokasi,
                "Tanggal": str(tanggal),
                "Deskripsi": deskripsi,
                "Status": "Belum ditemukan",
                "Kontak": kontak
            }

            st.session_state.barang.append(data)

            st.success("Laporan berhasil disimpan!")

        else:
            st.warning("Mohon lengkapi semua data.")

st.subheader("Daftar Barang Hilang")

df = pd.DataFrame(st.session_state.barang)

data_hilang = df[df["Jenis"] == "Hilang"]

st.dataframe(
    data_hilang[
        ["Nama Barang", "Kategori", "Lokasi", "Tanggal", "Status"]
    ],
    use_container_width=True,
    hide_index=True
)
