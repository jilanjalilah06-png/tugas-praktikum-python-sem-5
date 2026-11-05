"""Praktik 1: Membaca data mahasiswa dari CSV dengan exception handling lengkap."""

import csv


def baca_mahasiswa(path):
    """Baca CSV (nim,nama,ipk). Mengembalikan list dict, atau None jika gagal."""
    f = None
    data = None
    try:
        f = open(path, newline="", encoding="utf-8")
        reader = csv.DictReader(f, strict=True)
        data = []
        for baris in reader:
            data.append(
                {
                    "nim": baris["nim"],
                    "nama": baris["nama"],
                    "ipk": float(baris["ipk"]),  # bisa ValueError
                }
            )
    except FileNotFoundError:
        print(f"[ERROR] File '{path}' tidak ditemukan.")
        data = None
    except csv.Error as e:
        print(f"[ERROR] Format CSV rusak: {e}")
        data = None
    except ValueError as e:
        print(f"[ERROR] Nilai IPK tidak valid: {e}")
        data = None
    else:
        print("[OK] File berhasil dibaca.")
        print(f"Jumlah mahasiswa : {len(data)}")
        if data:
            rata = sum(m["ipk"] for m in data) / len(data)
            tertinggi = max(data, key=lambda m: m["ipk"])
            print(f"Rata-rata IPK    : {rata:.2f}")
            print(
                f"IPK tertinggi    : {tertinggi['nama']} ({tertinggi['ipk']})"
            )
    finally:
        if f is not None:
            f.close()
            print("[INFO] File ditutup.")
    return data


if __name__ == "__main__":
    with open("mahasiswa.csv", "w", encoding="utf-8") as g:
        g.write(
            "nim,nama,ipk\n2021001234,Andi Pratama,3.5\n"
            "2021001235,Budi Santoso,3.2\n2021001236,Citra Dewi,3.8\n"
        )
    with open("mahasiswa_rusak.csv", "w", encoding="utf-8") as g:
        g.write("nim,nama,ipk\n2021001234,Andi,tiga koma lima\n")

    print("--- Kasus 1: file valid ---")
    baca_mahasiswa("mahasiswa.csv")
    print("\n--- Kasus 2: file tidak ada ---")
    baca_mahasiswa("tidak_ada.csv")
    print("\n--- Kasus 3: IPK tidak valid ---")
    baca_mahasiswa("mahasiswa_rusak.csv")
