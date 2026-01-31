import streamlit as st
import pandas as pd

# Konfigurasi Halaman
st.set_page_config(page_title="Budget App Bulanan", page_icon="💰")

st.title("💰 Budget App: Catatan Pengeluaran")
st.markdown("Aplikasi sederhana untuk menghitung pengeluaran selama satu bulan.")

# Sidebar untuk Input Budget Awal
st.sidebar.header("Konfigurasi Budget")
budget_awal = st.sidebar.number_input("Masukkan Budget Bulanan (Rp):", min_value=0, value=1000000, step=50000)

# Form Input Pengeluaran
st.subheader("Tambah Pengeluaran Baru")
with st.form("budget_form", clear_on_submit=True):
    nama_item = st.text_input("Nama Barang/Kebutuhan:")
    kategori = st.selectbox("Kategori:", ["Makanan", "Transportasi", "Pendidikan", "Hiburan", "Lainnya"])
    harga = st.number_input("Harga/Biaya (Rp):", min_value=0, step=1000)
    
    submit_button = st.form_submit_button("Tambahkan")

# Inisialisasi Data (Menggunakan session_state agar data tidak hilang saat refresh di satu sesi)
if 'data_pengeluaran' not in st.session_state:
    st.session_state.data_pengeluaran = []

if submit_button:
    if nama_item and harga > 0:
        st.session_state.data_pengeluaran.append({"Item": nama_item, "Kategori": kategori, "Harga": harga})
        st.success(f"Berhasil menambahkan {nama_item}")
    else:
        st.error("Mohon isi nama barang dan harga!")

# Menampilkan Data dan Perhitungan
if st.session_state.data_pengeluaran:
    df = pd.DataFrame(st.session_state.data_pengeluaran)
    
    st.markdown("---")
    st.subheader("Daftar Pengeluaran Anda")
    st.table(df)
    
    # Perhitungan Total
    total_pengeluaran = df["Harga"].sum()
    sisa_saldo = budget_awal - total_pengeluaran
    
    # Tampilan Dashboard Kecil
    col1, col2, col3 = st.columns(3)
    col1.metric("Budget Awal", f"Rp{budget_awal:,}")
    col2.metric("Total Keluar", f"Rp{total_pengeluaran:,}", delta_color="inverse")
    col3.metric("Sisa Saldo", f"Rp{sisa_saldo:,}")

    if sisa_saldo < 0:
        st.warning("⚠️ Waduh, pengeluaran kamu sudah melebihi budget!")
else:
    st.info("Belum ada data pengeluaran. Silakan isi form di atas.")

st.markdown("---")
st.caption("Aplikasi Budget Bulanan v1.0 - Proyek Tugas Akhir")