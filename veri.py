import subprocess
from pathlib import Path
import pandas as pd

KAGGLE_DATASET = "nasa/meteorite-landings"
HAM_KLASOR = Path("ham_veri")


def kaggle_indir():
    HAM_KLASOR.mkdir(exist_ok=True)
    subprocess.run(
        ["kaggle", "datasets", "download", "-d", KAGGLE_DATASET, "-p", str(HAM_KLASOR), "--unzip"],
        check=True,
    )
    csv_dosyalari = list(HAM_KLASOR.glob("*.csv"))
    if not csv_dosyalari:
        raise FileNotFoundError("Kaggle'dan indirilen klasörde CSV dosyası bulunamadı.")
    return csv_dosyalari[0]


def meteor_cek():
    dosya_yolu = kaggle_indir()
    return pd.read_csv(dosya_yolu)


def temizle(ham, baslangic_yili=1950, min_kutle=100, durum="Tümü"):
    df = ham[["name", "id", "recclass", "mass", "fall", "year", "reclat", "reclong"]].copy()
    df.columns = ["ad", "id", "tur", "kutle_gr", "durum", "yil", "enlem", "boylam"]

    df = df.dropna(subset=["kutle_gr", "yil", "enlem", "boylam", "tur"]).copy()
    df = df[(df["enlem"] != 0) | (df["boylam"] != 0)]
    df = df[(df["enlem"].between(-90, 90)) & (df["boylam"].between(-180, 180))]

    df["yil"] = pd.to_numeric(df["yil"], errors="coerce")
    df = df.dropna(subset=["yil"])
    df["yil"] = df["yil"].astype(int)

    df = df[(df["yil"] >= baslangic_yili) & (df["yil"] <= 2026)]
    df = df[df["kutle_gr"] >= min_kutle]

    if durum != "Tümü":
        df = df[df["durum"] == durum]

    df["donem"] = (df["yil"] // 10 * 10).astype(str) + "s"
    df["sinif"] = pd.cut(
        df["kutle_gr"],
        bins=[0, 1000, 10000, 100000, float("inf")],
        labels=["< 1 kg", "1-10 kg", "10-100 kg", "100+ kg"],
        right=False,
    )
    return df.reset_index(drop=True)
