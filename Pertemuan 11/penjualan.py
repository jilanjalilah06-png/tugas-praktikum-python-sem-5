"""Soal 3: Fungsi analisis_data(csv_path) dengan dashboard 2x2."""
from pathlib import Path
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def buat_contoh(path):
    rng = np.random.default_rng(42)
    n = 500
    df = pd.DataFrame({
        "Tanggal": rng.choice(pd.date_range("2026-01-01", "2026-06-30"), n),
        "Kategori": rng.choice(["Elektronik", "ATK", "Furnitur", "Makanan"], n),
        "Pendapatan": rng.integers(50, 2000, n) * 1000.0,
    })
    df.loc[rng.choice(n, 20, replace=False), "Pendapatan"] = np.nan
    pd.concat([df, df.sample(15, random_state=1)]).to_csv(path, index=False)


def analisis_data(csv_path):
    df = pd.read_csv(csv_path)
    awal = len(df)
    df = df.drop_duplicates()
    duplikat = awal - len(df)
    df["Tanggal"] = pd.to_datetime(df["Tanggal"], errors="coerce")
    df["Pendapatan"] = pd.to_numeric(df["Pendapatan"], errors="coerce")
    df = df.dropna(subset=["Tanggal", "Kategori"]).copy()
    kosong = df["Pendapatan"].isna().sum()
    df["Pendapatan"] = df["Pendapatan"].fillna(df["Pendapatan"].median())
    print(f"Baris awal: {awal} | Duplikat dihapus: {duplikat} | Pendapatan diisi median: {kosong}")

    df["Bulan"] = df["Tanggal"].dt.to_period("M").astype(str)
    bulanan = df.groupby("Bulan")["Pendapatan"].sum()
    kategori = df.groupby("Kategori")["Pendapatan"].sum().sort_values(ascending=False)
    print("\nTotal pendapatan per bulan:")
    print(bulanan.astype(int).to_string())
    print("\nTotal pendapatan per kategori:")
    print(kategori.astype(int).to_string())

    fig, ax = plt.subplots(2, 2, figsize=(14, 9))
    ax[0, 0].plot(bulanan.index, bulanan.values, marker="o")
    ax[0, 0].set_title("Pendapatan per Bulan")
    sns.barplot(x=kategori.index, y=kategori.values, ax=ax[0, 1])
    ax[0, 1].set_title("Pendapatan per Kategori")
    ax[1, 0].pie(kategori, labels=kategori.index, autopct="%1.1f%%")
    ax[1, 0].set_title("Proporsi Pendapatan")
    sns.boxplot(data=df, x="Kategori", y="Pendapatan", ax=ax[1, 1])
    ax[1, 1].set_title("Sebaran Nilai Penjualan")
    plt.tight_layout()
    plt.savefig("hasil_soal3.png", dpi=120)
    plt.show()
    return bulanan, kategori


if __name__ == "__main__":
    path = Path("penjualan.csv")
    if not path.exists():
        buat_contoh(path)
    analisis_data(path)