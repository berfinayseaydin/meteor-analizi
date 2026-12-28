import numpy as np
import matplotlib.pyplot as plt

LACIVERT, SARI, ACIK_MAVI = "#1B4181", "#FFB800", "#8FADE0"


def sayi_tr(n):
    return f"{n:,}".replace(",", ".")


def ozet_metrikler(df):
    en_agir = df.loc[df["kutle_gr"].idxmax()]
    return {
        "toplam": len(df),
        "en_agir_kg": en_agir["kutle_gr"] / 1000,
        "en_agir_ad": en_agir["ad"],
        "ort_kutle_kg": df["kutle_gr"].mean() / 1000,
        "medyan_kutle_gr": df["kutle_gr"].median(),
    }


def grafik_donemlik(df):
    sayim = df.groupby("donem").size()
    renkler = [LACIVERT] * len(sayim)
    if len(renkler) > 1:
        renkler[-1] = ACIK_MAVI

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(sayim.index, sayim.values, color=renkler)
    for x, y in enumerate(sayim.values):
        ax.text(x, y, str(y), ha="center", va="bottom", fontsize=8)
    ax.set_title("Dönemlere Göre Meteor Sayısı (açık renk: son dönem)")
    ax.set_xlabel("Dönem")
    ax.set_ylabel("Meteor sayısı")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_kutle(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    log_bins = np.logspace(np.log10(df["kutle_gr"].min()), np.log10(df["kutle_gr"].max()), 20)
    ax.hist(df["kutle_gr"], bins=log_bins, color=LACIVERT, edgecolor="white")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title("Kütle Dağılımı (log-log ölçek)")
    ax.set_xlabel("Kütle (gram - log)")
    ax.set_ylabel("Meteor sayısı (log)")
    fig.tight_layout()
    return fig


def grafik_yil_kutle(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df["yil"], df["kutle_gr"], s=14, alpha=0.45, color=LACIVERT)
    ax.set_yscale("log")
    ax.set_title("Yıllara Göre Kütle Dağılımı")
    ax.set_xlabel("Yıl")
    ax.set_ylabel("Kütle (gram - log)")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def grafik_harita(df):
    fig, ax = plt.subplots(figsize=(9, 4.8))
    log_kutle = np.log10(df["kutle_gr"])
    nokta = ax.scatter(
        df["boylam"], df["enlem"],
        c=log_kutle, cmap="YlOrRd", s=(log_kutle) ** 2 * 3,
        alpha=0.75, edgecolor="none",
    )
    fig.colorbar(nokta, ax=ax, label="Log10 Kütle (gr)")
    ax.set_title("Meteor Düşüş Konumları (Enlem - Boylam)")
    ax.set_xlabel("Boylam")
    ax.set_ylabel("Enlem")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def grafik_turler(df, n=10):
    en_cok = df["tur"].value_counts().head(n).sort_values()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(en_cok.index, en_cok.values, color=LACIVERT)
    ax.set_title(f"En Sık Görülen {n} Meteor Türü")
    ax.set_xlabel("Meteor sayısı")
    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig
