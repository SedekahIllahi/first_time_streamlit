import streamlit as st
import pandas as pd

st.markdown("# Page 3")
st.sidebar.markdown("Halaman Ketiga")

st.write("Nahhhh, yang ini halaman ketiga, sekalian yang test buat dataframe stok minimarket!")

df = pd.DataFrame({
    'Nama Barang': ['Beras', 'Gula', 'Minyak Goreng', 'Telur', 'Tepung Terigu'],
    'Stok': [50, 30, 20, 100, 40],
    'Harga Satuan (Rp)': [12000, 15000, 14000, 2000, 8000]
})

df