
import streamlit as st
import pandas as pd
from datetime import date

st.title("🔍 Barang Temuan")
st.write("Laporkan barang yang kamu temukan.")

with st.form("form_temuan"):

    nama = st.text_input("Nama Barang")

    kategori = st.selectbox(
        "Kategori",
        ["Elektronik", "Aksesoris", "Dokumen", "Peralatan", "Pakaian", "Lainnya"]
    )

    lokasi = st.text_input("Lokasi Barang Ditemukan")
    tanggal = st.date_input("Tanggal Ditemukan", value=date.today())
    deskripsi = st.text_area("Deskripsi Barang")
    kontak = st.text_input("Nomor Kontak Penemu")

    kirim = st.form_submit_button("Simpan Barang Temuan")

    if kirim:
        if nama and lokasi and deskripsi and kontak:

            data = {
                "ID": max([b["ID"] for b in st.session_state.barang], default=0) + 1,
                "Nama Barang": nama,
                "Kategori": kategori,
                "Jenis": "Temuan",
                "Lokasi": lokasi,
                "Tanggal": str(tanggal),
                "Deskripsi": deskripsi,
                "Status": "Menunggu pemilik",
                "Kontak": kontak
            }

            st.session_state.barang.append(data)
            st.success("Barang temuan berhasil disimpan!")

        else:
            st.warning("Mohon lengkapi semua data.")

st.subheader("Daftar Barang Temuan")

df = pd.DataFrame(st.session_state.barang)
data = df[df["Jenis"] == "Temuan"]

st.dataframe(
    data[["ID", "Nama Barang", "Kategori", "Lokasi", "Tanggal", "Status"]],
    use_container_width=True,
    hide_index=True
)
