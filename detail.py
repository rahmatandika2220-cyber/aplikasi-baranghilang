
import streamlit as st
import pandas as pd

st.title("📋 Detail Barang")
st.write("Lihat informasi barang yang sudah dilaporkan.")

df = pd.DataFrame(st.session_state.barang)

if len(df) > 0:

    pilihan = st.selectbox(
        "Pilih Barang",
        df["ID"].tolist(),
        format_func=lambda x: f'{x} - {df[df["ID"] == x]["Nama Barang"].iloc[0]}'
    )

    detail = df[df["ID"] == pilihan].iloc[0]

    st.subheader("Informasi Barang")

    st.write("Nama Barang:", detail["Nama Barang"])
    st.write("Kategori:", detail["Kategori"])
    st.write("Jenis:", detail["Jenis"])
    st.write("Lokasi:", detail["Lokasi"])
    st.write("Tanggal:", detail["Tanggal"])
    st.write("Deskripsi:", detail["Deskripsi"])
    st.write("Kontak:", detail["Kontak"])
    st.write("Status:", detail["Status"])

    daftar_status = [
        "Belum ditemukan",
        "Menunggu pemilik",
        "Sudah ditemukan",
        "Sudah dikembalikan"
    ]

    status = st.selectbox(
        "Ubah Status",
        daftar_status,
        index=daftar_status.index(detail["Status"])
    )

    if st.button("Simpan Status"):

        for barang in st.session_state.barang:
            if barang["ID"] == pilihan:
                barang["Status"] = status

        st.success("Status berhasil diubah!")
        st.rerun()

else:
    st.info("Belum ada barang yang dilaporkan.")
