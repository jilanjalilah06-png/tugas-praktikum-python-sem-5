"""Soal 2: Analisis data 50 karyawan."""
from datetime import date
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)
n = 50
df = pd.DataFrame({
    "NIP": [f"K{i:03}" for i in range(1, n + 1)],
    "Nama": [f"Karyawan {i}" for i in range(1, n + 1)],
    "Departemen": np.random.choice(["IT", "HRD", "Keuangan", "Pemasaran"], n),
    "Gaji": np.random.randint(50, 200, n) * 100_000,
    "Tahun_Masuk": np.random.randint(2010, 2026, n),
})
df["Masa_Kerja"] = date.today().year - df["Tahun_Masuk"]

rata = df.groupby("Departemen")["Gaji"].mean().sort_values(ascending=False)
print("Rata-rata gaji per departemen:")
print(rata.round(0).astype(int).to_string())
print("\nKaryawan dengan gaji tertinggi:")
print(df[df["Gaji"] == df["Gaji"].max()].to_string(index=False))
print("\nDistribusi masa kerja (tahun):")
print(df["Masa_Kerja"].describe().round(2).to_string())

fig, ax = plt.subplots(1, 2, figsize=(14, 5))
sns.barplot(data=df, x="Departemen", y="Gaji", errorbar=None, ax=ax[0])
ax[0].set_title("Rata-rata Gaji per Departemen")
sns.boxplot(data=df, x="Departemen", y="Masa_Kerja", ax=ax[1])
ax[1].set_title("Distribusi Masa Kerja per Departemen")
plt.tight_layout()
plt.savefig("hasil_soal2.png", dpi=120)
plt.show()