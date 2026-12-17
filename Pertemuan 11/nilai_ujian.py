"""Soal 1: Simulasi 10.000 nilai ujian berdistribusi normal."""
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
nilai = np.clip(np.random.normal(75, 10, 10_000), 0, 100)

kategori = {
    "A (>85)": nilai > 85,
    "B (70-85)": (nilai >= 70) & (nilai <= 85),
    "C (55-70)": (nilai >= 55) & (nilai < 70),
    "D (<55)": nilai < 55,
}
print(f"Rata-rata: {nilai.mean():.2f} | Standar deviasi: {nilai.std():.2f}")
for nama, mask in kategori.items():
    print(f"{nama:<10}: {mask.mean() * 100:6.2f}%")

plt.figure(figsize=(9, 5))
plt.hist(nilai, bins=40, edgecolor="white")
for batas in (55, 70, 85):
    plt.axvline(batas, color="red", linestyle="--")
plt.title("Distribusi 10.000 Nilai Ujian")
plt.xlabel("Nilai")
plt.ylabel("Frekuensi")
plt.tight_layout()
plt.savefig("hasil_soal1.png", dpi=120)
plt.show()