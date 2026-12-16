"""Soal 3: Konversi CSV ke JSON (list of dictionary)."""
import csv
import json
from pathlib import Path


def convert_csv_to_json(csv_path, json_path):
    with Path(csv_path).open(newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    with Path(json_path).open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    return data


if __name__ == "__main__":
    sumber = Path("produk.csv")
    if not sumber.exists():
        sumber.write_text("kode,nama,harga\nP01,Buku Tulis,5000\nP02,Pulpen,3000\n",
                          encoding="utf-8")
    try:
        data = convert_csv_to_json(sumber, "produk.json")
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        print(f"Konversi gagal: {e}")
    else:
        print(f"{len(data)} baris berhasil dikonversi:")
        print(Path("produk.json").read_text(encoding="utf-8"))