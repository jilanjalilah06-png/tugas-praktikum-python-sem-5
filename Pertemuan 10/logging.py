"""Soal 4: Logging sederhana dengan rotasi file harian."""
from datetime import datetime
from pathlib import Path


class SimpleLogger:
    LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

    def __init__(self, folder="logs"):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)

    def log(self, level, pesan, waktu=None):
        level = level.upper()
        if level not in self.LEVELS:
            raise ValueError(f"Level tidak dikenal: {level}")
        waktu = waktu or datetime.now()
        # Nama file memuat tanggal, sehingga hari baru = file baru
        path = self.folder / f"app_{waktu:%Y-%m-%d}.log"
        baris = f"[{waktu:%Y-%m-%d %H:%M:%S}] [{level}] {pesan}"
        with path.open("a", encoding="utf-8") as f:
            f.write(baris + "\n")
        return path


if __name__ == "__main__":
    logger = SimpleLogger()
    # Waktu dibuat tetap hanya untuk mendemonstrasikan rotasi antarhari
    logger.log("INFO", "User Jilan login", datetime(2026, 12, 15, 9, 30))
    logger.log("ERROR", "Koneksi database gagal", datetime(2026, 12, 15, 14, 5))
    logger.log("INFO", "Sistem dijalankan kembali", datetime(2026, 12, 16, 8, 0))
    for path in sorted(logger.folder.glob("app_*.log")):
        print(f"--- {path.name}")
        print(path.read_text(encoding="utf-8"), end="")