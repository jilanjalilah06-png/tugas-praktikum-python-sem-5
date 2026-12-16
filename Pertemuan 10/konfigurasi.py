"""Soal 2: Membaca, memodifikasi, dan menyimpan konfigurasi JSON."""
import json
from pathlib import Path

FILE = Path("config.json")


def ubah_konfigurasi(path, key, nilai):
    try:
        with path.open(encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"Error: file '{path}' tidak ditemukan.")
        return False
    except json.JSONDecodeError as e:
        print(f"Error: JSON tidak valid (baris {e.lineno}, kolom {e.colno}).")
        return False

    if not isinstance(config, dict) or key not in config:
        print(f"Error: key '{key}' tidak ada dalam konfigurasi.")
        return False

    lama, config[key] = config[key], nilai
    with path.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=4, ensure_ascii=False)
    print(f"'{key}' diubah: {lama} -> {nilai}")
    return True


if __name__ == "__main__":
    if not FILE.exists():
        with FILE.open("w", encoding="utf-8") as f:
            json.dump({"app": "SI Akademik", "port": 8080, "tema": "terang"}, f, indent=4)
    ubah_konfigurasi(FILE, "tema", "gelap")
    print(FILE.read_text(encoding="utf-8"))

    print("\nUji file tidak ada:")
    ubah_konfigurasi(Path("tidak_ada.json"), "tema", "gelap")

    print("Uji JSON rusak:")
    rusak = Path("rusak.json")
    rusak.write_text('{"tema": "terang",}', encoding="utf-8")
    ubah_konfigurasi(rusak, "tema", "gelap")