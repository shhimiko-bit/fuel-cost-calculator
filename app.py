
import streamlit as st

# ==================================
# KONFIGURASI HALAMAN
# ==================================

st.set_page_config(
    page_title="Kalkulator Biaya BBM",
    page_icon="⛽",
    layout="centered"
)

# ==================================
# TAMPILAN APLIKASI
# ==================================

st.title("⛽ Kalkulator Biaya BBM")
st.subheader("Estimasi Biaya Bahan Bakar Perjalanan")

st.write(
    "Aplikasi sederhana untuk menghitung kebutuhan "
    "bahan bakar dan estimasi biaya perjalanan."
)

st.divider()

# ==================================
# INPUT DATA PERJALANAN
# ==================================

st.header("📍 Data Perjalanan")

jarak = st.number_input(
    "Jarak perjalanan (KM)",
    min_value=1.0,
    value=100.0,
    step=1.0
)

kendaraan = st.selectbox(
    "Pilih jenis kendaraan",
    ["Motor", "Mobil"]
)

# Konsumsi BBM berdasarkan kendaraan
if kendaraan == "Motor":
    konsumsi_default = 40.0
else:
    konsumsi_default = 12.0

konsumsi = st.number_input(
    "Konsumsi BBM (KM per Liter)",
    min_value=0.1,
    value=konsumsi_default,
    step=0.5
)

# ==================================
# PILIHAN BAHAN BAKAR
# ==================================

st.header("⛽ Data Bahan Bakar")

jenis_bbm = st.selectbox(
    "Pilih jenis bahan bakar",
    [
        "Pertalite",
        "Pertamax",
        "Pertamax Turbo",
        "Solar",
        "Dexlite"
    ]
)

# Harga awal (dapat diubah pengguna)
daftar_harga = {
    "Pertalite": 10000,
    "Pertamax": 12000,
    "Pertamax Turbo": 13500,
    "Solar": 6800,
    "Dexlite": 14000
}

harga = st.number_input(
    "Harga BBM per Liter (Rp)",
    min_value=1,
    value=daftar_harga[jenis_bbm],
    step=500
)

st.divider()

# ==================================
# PROSES PERHITUNGAN
# ==================================

if st.button(
    "🧮 HITUNG BIAYA PERJALANAN",
    use_container_width=True
):

    # Menghitung kebutuhan liter BBM
    jumlah_liter = jarak / konsumsi

    # Menghitung total biaya
    total_biaya = jumlah_liter * harga

    # ==================================
    # HASIL PERHITUNGAN
    # ==================================

    st.success("Perhitungan berhasil dilakukan!")

    st.header("📊 Hasil Perhitungan")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Kebutuhan BBM",
            f"{jumlah_liter:.2f} Liter"
        )

    with col2:
        st.metric(
            "Total Biaya",
            f"Rp {total_biaya:,.0f}"
        )

    st.divider()

    st.subheader("📋 Rincian Perjalanan")

    st.write(f"**Jarak perjalanan:** {jarak:,.1f} KM")
    st.write(f"**Jenis kendaraan:** {kendaraan}")
    st.write(f"**Konsumsi BBM:** {konsumsi} KM/Liter")
    st.write(f"**Jenis BBM:** {jenis_bbm}")
    st.write(f"**Harga BBM:** Rp {harga:,.0f}/Liter")

    st.info(
        f"Untuk perjalanan sejauh {jarak:,.1f} KM, "
        f"Anda membutuhkan sekitar {jumlah_liter:.2f} liter "
        f"BBM dengan estimasi biaya sebesar "
        f"Rp {total_biaya:,.0f}."
    )

# ==================================
# FOOTER
# ==================================

st.divider()

st.caption(
    "Kalkulator Estimasi Biaya BBM | "
    "Aplikasi Pembelajaran Python dan Streamlit"
)
