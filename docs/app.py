from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import grafikler

st.set_page_config(page_title="NASA Meteor Düşüşleri Analizi", layout="wide")

# Colab'da CSV, app.py'nin yanındadır; tarayıcıda (stlite) dosyalar çalışma klasörüne bağlanır
KLASOR = Path(__file__).parent if "__file__" in globals() else Path(".")
CSV = KLASOR / "meteorlar.csv"


@st.cache_data
def veri_yukle():
    """CSV'yi bir kez okur; sonuç önbellekte (cache) tutulur."""
    return pd.read_csv(CSV)


def goster(fig):
    st.pyplot(fig)
    plt.close(fig)          # belleği boşalt; yoksa her etkileşimde grafikler birikir


tum = veri_yukle()
ilk_yil, son_yil = int(tum["yil"].min()), int(tum["yil"].max())

st.title("NASA Meteor Düşüşleri Analizi")
st.caption(
    f"Veri: NASA Meteorite Landings (Kaggle) · {ilk_yil} - {son_yil} · "
    f"{grafikler.sayi_tr(len(tum))} meteor kaydı"
)

# ---- Kenar çubuğu: kullanıcının değiştirebildiği filtreler ----
st.sidebar.header("Filtreler")

yil_araligi = st.sidebar.slider(
    "Yıl aralığı", ilk_yil, son_yil, (ilk_yil, son_yil), step=1
)

sinif_secenek = ["Tümü"] + list(tum["sinif"].value_counts().index)
sinif = st.sidebar.selectbox("Meteor sınıfı", sinif_secenek)

turler = ["Tümü"] + list(tum["tur"].value_counts().head(20).index)
tur = st.sidebar.selectbox("Meteor türü (İlk 20)", turler)

min_kutle_kg = st.sidebar.slider(
    "Minimum kütle (kg)", 0.0, 100.0, 0.0, step=0.5
)

df = tum[
    (tum["yil"] >= yil_araligi[0])
    & (tum["yil"] <= yil_araligi[1])
    & (tum["kutle_gr"] >= min_kutle_kg * 1000)
]
if sinif != "Tümü":
    df = df[df["sinif"] == sinif]
if tur != "Tümü":
    df = df[df["tur"] == tur]

if df.empty:
    st.warning("Bu filtrelerle eşleşen meteor kaydı yok. Filtreleri gevşetin.")
    st.stop()

# ---- Özet kartları ----
m = grafikler.ozet_metrikler(df)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Toplam meteor", grafikler.sayi_tr(m["toplam"]))
k2.metric("En ağır kütle", f"{m['en_agir_kg']:,.1f} kg".replace(",", "."))
k3.metric("Ortalama kütle", f"{m['ort_kutle_kg']:,.1f} kg".replace(",", "."))
k4.metric("Medyan kütle", f"{m['medyan_kutle_gr']:,.1f} gr".replace(",", "."))
st.caption(f"En ağır meteor: {m['en_agir_ad']}")

# ---- Sekmeler ----
sek1, sek2, sek3 = st.tabs(["Dönemlere göre", "Dağılımlar", "Harita ve tablo"])

with sek1:
    goster(grafikler.grafik_donemlik(df))

with sek2:
    sol, sag = st.columns(2)
    with sol:
        goster(grafikler.grafik_kutle(df))
    with sag:
        goster(grafikler.grafik_yil_kutle(df))
    goster(grafikler.grafik_turler(df))

with sek3:
    goster(grafikler.grafik_harita(df))
    st.map(df.dropna(subset=["enlem", "boylam"]), latitude="enlem", longitude="boylam")
    st.dataframe(
        df.nlargest(20, "kutle_gr")[["ad", "yil", "sinif", "tur", "kutle_gr", "enlem", "boylam"]]
    )

st.divider()
st.caption(
    "Eğitim amaçlı bir veri bilimi uygulamasıdır; "
    "NASA açık veri seti (Meteorite Landings) kullanılarak hazırlanmıştır."
)
