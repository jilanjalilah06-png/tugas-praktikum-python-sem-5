"""Soal 4: Merge data mahasiswa dan nilai, IPK, top 10."""
from pathlib import Path
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

f_mhs, f_nilai = Path("data_mahasiswa.csv"), Path("data_nilai.csv")
rng = np.random.default_rng(42)
nim = np.arange(2301001, 2301061)
if not f_mhs.exists():
    pd.DataFrame({
        "NIM": nim,
        "Nama": [f"Mahasiswa {i}" for i in range(1, 61)],
        "Prodi": rng.choice(["Sistem Informasi", "Informatika", "Manajemen"], 60),
    }).to_csv(f_mhs, index=False)
if not f_nilai.exists():
    pd.DataFrame({
        "NIM": np.repeat(nim, 6),
        "Kode_MK": [f"MK{i}" for i in range(1, 7)] * 60,
        "Nilai": rng.integers(50, 101, 360),
    }).to_csv(f_nilai, index=False)


def ke_bobot(nilai):
    # Asumsi konversi: >=85 = 4, >=70 = 3, >=55 = 2, >=40 = 1, sisanya 0
    return np.select([nilai >= 85, nilai >= 70, nilai >= 55, nilai >= 40], [4, 3, 2, 1], 0)


df = pd.read_csv(f_mhs).merge(pd.read_csv(f_nilai), on="NIM", how="inner")
df["Bobot"] = ke_bobot(df["Nilai"])
ipk = (df.groupby(["NIM", "Nama", "Prodi"], as_index=False)["Bobot"].mean()
         .rename(columns={"Bobot": "IPK"}))
ipk["IPK"] = ipk["IPK"].round(2)

print("Top 10 mahasiswa berdasarkan IPK:")
print(ipk.sort_values(["IPK", "NIM"], ascending=[False, True]).head(10).to_string(index=False))

plt.figure(figsize=(10, 5))
sns.boxplot(data=ipk, x="Prodi", y="IPK")
sns.stripplot(data=ipk, x="Prodi", y="IPK", color="black", alpha=0.5)
plt.title("Distribusi IPK per Prodi")
plt.tight_layout()
plt.savefig("hasil_soal4.png", dpi=120)
plt.show()