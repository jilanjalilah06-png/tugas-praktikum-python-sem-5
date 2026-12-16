"""Soal 5: Menggabungkan data mahasiswa dan nilai berdasarkan NIM."""
import csv
import json
import math
from pathlib import Path


def baca_csv(path, kolom_wajib):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        kurang = set(kolom_wajib) - set(reader.fieldnames or [])
        if kurang:
            raise ValueError(f"{path.name}: kolom {sorted(kurang)} tidak ditemukan")
        return list(reader)


def gabungkan(file_mhs, file_nilai, file_hasil):
    hasil = {}
    for b in baca_csv(file_mhs, ["NIM", "Nama", "Prodi"]):
        nim, nama, prodi = ((b[k] or "").strip() for k in ("NIM", "Nama", "Prodi"))
        if not (nim and nama and prodi):
            print(f"Peringatan: data mahasiswa tidak lengkap {b}")
        elif nim in hasil:
            print(f"Peringatan: NIM {nim} duplikat, baris diabaikan")
        else:
            hasil[nim] = {"NIM": nim, "Nama": nama, "Prodi": prodi, "nilai": []}

    for b in baca_csv(file_nilai, ["NIM", "MataKuliah", "Nilai"]):
        nim, mk = (b["NIM"] or "").strip(), (b["MataKuliah"] or "").strip()
        if nim not in hasil:
            print(f"Peringatan: NIM {nim} tidak ada di data mahasiswa")
            continue
        try:
            nilai = float(b["Nilai"])
        except (ValueError, TypeError):
            nilai = math.nan
        if not mk or not 0 <= nilai <= 100:
            print(f"Peringatan: nilai '{b['Nilai']}' ({nim}, {mk}) tidak valid")
            continue
        hasil[nim]["nilai"].append({"MataKuliah": mk, "Nilai": nilai})

    with file_hasil.open("w", encoding="utf-8") as f:
        json.dump(list(hasil.values()), f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    mhs, nilai, out = Path("mahasiswa.csv"), Path("nilai.csv"), Path("hasil_gabung.json")
    if not mhs.exists():
        mhs.write_text("NIM,Nama,Prodi\n2301,Andi,Sistem Informasi\n2302,Sari,Sistem Informasi\n",
                       encoding="utf-8")
    if not nilai.exists():
        nilai.write_text("NIM,MataKuliah,Nilai\n2301,Python,88\n2302,Python,92\n"
                         "2301,Basis Data,150\n2399,Python,75\n", encoding="utf-8")
    try:
        gabungkan(mhs, nilai, out)
    except FileNotFoundError as e:
        print(f"File tidak ditemukan: {e.filename}")
    except PermissionError as e:
        print(f"Tidak ada izin akses: {e.filename}")
    except UnicodeDecodeError:
        print("Encoding file bukan UTF-8")
    except (ValueError, csv.Error, OSError) as e:
        print(f"Proses gagal: {e}")
    else:
        print(out.read_text(encoding="utf-8"))