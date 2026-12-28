from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import grafikler

st.set_page_config(page_title="NASA Meteor Düşüşleri Analizi", layout="wide")

KLASOR = Path(__file__).parent if "__file__" in globals() else Path(".")
CSV = KLASOR / "meteorlar.csv"

@st.cache_data
def veri_yukle():
    df = pd.read_csv(CSV)
    return df

def goster(fig):
    st.pyplot(fig)
    plt.close(fig)

tum = veri_yukle()
st.title("NASA Meteor Düşüşleri Analizi")
st.caption(f"Veri: NASA Meteorite Landings (Kaggle) · {len(tum):,} meteor kaydı".replace(",", "."))

# ---- Kenar çubuğu ----
st.sidebar.header("Filtreler")
sinif_secenek = ["Tümü"] + list(tum["sinif"].value_counts().index)
sinif = st.sidebar.selectbox("Meteor sınıfı", sinif_secenek)

df = tum
if sinif != "Tümü":
    df = df[df["sinif"] == sinif]

# ---- Özet kartları ----
m = grafikler.ozet_metrikler(df)
k1, k2, k3 = st.columns(3)
k1.metric("Meteor sayısı", grafikler.sayi_tr(m["toplam"]))
k2.metric("Ortalama kütle (kg)", f"{m['ort_kutle_kg']:,.1f} kg")
k3.metric("En ağır kütle (kg)", f"{m['en_agir_kg']:,.1f} kg")
st.caption(f"En ağır meteor: {m['en_agir_ad']}")

# ---- Grafikler ----
st.subheader("Görsel Analizler")
goster(grafikler.grafik_donemlik(df))
goster(grafikler.grafik_kutle(df))

# --- Test Çalıştırma Bloğu ---
