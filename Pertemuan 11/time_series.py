"""Soal 5: Analisis time-series transaksi harian."""
from pathlib import Path
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

path = Path("transaksi_harian.csv")
if not path.exists():
    rng = np.random.default_rng(42)
    jumlah = rng.integers(40, 120, 180)
    pd.DataFrame({
        "Tanggal": pd.date_range("2026-01-01", periods=180),
        "Jumlah_Transaksi": jumlah,
        "Total_Nilai": jumlah * rng.integers(80, 150, 180) * 1000,
    }).to_csv(path, index=False)

df = pd.read_csv(path, parse_dates=["Tanggal"]).set_index("Tanggal").sort_index()
kolom = ["Jumlah_Transaksi", "Total_Nilai"]
mingguan = df[kolom].resample("W").sum()
bulanan = df[kolom].resample("MS").sum()
df["MA_7"] = df["Total_Nilai"].rolling(7).mean()
std = df["Total_Nilai"].rolling(7).std()
margin = 2.447 * std / np.sqrt(7)  # t tabel 95%, df = 6

print("Resampling mingguan (5 minggu pertama):")
print(mingguan.head().to_string())
print("\nResampling bulanan:")
print(bulanan.to_string())

sns.set_theme(style="whitegrid")
plt.figure(figsize=(13, 5))
plt.plot(df.index, df["Total_Nilai"], alpha=0.35, label="Harian")
plt.plot(df.index, df["MA_7"], label="Moving average 7 hari")
plt.fill_between(df.index, df["MA_7"] - margin, df["MA_7"] + margin,
                 alpha=0.25, label="Confidence interval 95%")
plt.title("Tren Nilai Transaksi Harian")
plt.xlabel("Tanggal")
plt.ylabel("Total Nilai (Rp)")
plt.legend()
plt.tight_layout()
plt.savefig("hasil_soal5.png", dpi=120)
plt.show()