"""Soal 6: Kelas FileManager dengan pathlib."""
import csv
import json
import shutil
from pathlib import Path


class FileManager:
    def __init__(self, folder="data"):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)

    def read_csv(self, nama):
        with (self.folder / nama).open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def write_csv(self, nama, data):
        if not data:
            raise ValueError("Data CSV tidak boleh kosong")
        path = self.folder / nama
        tmp = path.with_name(path.name + ".tmp")
        with tmp.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
        tmp.replace(path)  # file lama baru diganti setelah penulisan berhasil
        return path

    def read_json(self, nama):
        with (self.folder / nama).open(encoding="utf-8") as f:
            return json.load(f)

    def write_json(self, nama, data):
        path = self.folder / nama
        tmp = path.with_name(path.name + ".tmp")
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        tmp.replace(path)
        return path

    def backup(self, nama):
        path = self.folder / nama
        return shutil.copy2(path, path.with_name(path.name + ".bak"))

    def restore(self, nama):
        path = self.folder / nama
        return shutil.copy2(path.with_name(path.name + ".bak"), path)


if __name__ == "__main__":
    fm = FileManager()
    fm.write_csv("barang.csv", [{"nama": "Laptop", "stok": 10}, {"nama": "Mouse", "stok": 25}])
    print("read_csv  :", fm.read_csv("barang.csv"))
    fm.write_json("toko.json", {"toko": "Maju Jaya", "kota": "Bandung"})
    print("read_json :", fm.read_json("toko.json"))
    fm.backup("toko.json")
    fm.write_json("toko.json", {"toko": "DATA SALAH"})
    print("diubah    :", fm.read_json("toko.json"))
    fm.restore("toko.json")
    print("restore   :", fm.read_json("toko.json"))
    try:
        fm.read_json("tidak_ada.json")
    except FileNotFoundError:
        print("Error tertangani: file tidak ditemukan")