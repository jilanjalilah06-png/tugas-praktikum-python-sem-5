"""Soal 1: Rata-rata gaji per jabatan dengan csv.DictReader."""
import csv
import math
from pathlib import Path

FILE = Path("karyawan.csv")


def buat_contoh():
    if FILE.exists():
        return
    with FILE.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerows([
            ["NIP", "Nama", "Jabatan", "Gaji"],
            ["001", "Andi", "Programmer", 8000000],
            ["002", "Budi", "Programmer", 9000000],
            ["003", "Citra", "Analis", 7500000],
            ["004", "Dewi", "Analis", 8500000],
            ["005", "Eka", "Manajer", 15000000],
        ])


def rata_rata_gaji(path):
    data = {}
    with path.open(newline="", encoding="utf-8") as f:
        for no, baris in enumerate(csv.DictReader(f), start=2):
            try:
                jabatan = baris["Jabatan"].strip()
                gaji = float(baris["Gaji"])
                if not jabatan or not math.isfinite(gaji) or gaji < 0:
                    raise ValueError
            except (ValueError, TypeError, AttributeError):
                print(f"Baris {no} dilewati: data tidak valid")
                continue
            data.setdefault(jabatan, []).append(gaji)
    return {j: sum(g) / len(g) for j, g in data.items()}


if __name__ == "__main__":
    buat_contoh()
    try:
        hasil = rata_rata_gaji(FILE)
    except (OSError, UnicodeDecodeError, csv.Error, KeyError) as e:
        print(f"Gagal membaca file: {e}")
    else:
        print("Rata-rata gaji per jabatan")
        for jabatan, rata in hasil.items():
            print(f"{jabatan:<12} Rp {rata:>14,.2f}")