"""Praktik 3: Konfigurasi logging (RotatingFileHandler + Console)."""

import logging
from logging.handlers import RotatingFileHandler


def setup_logger(nama="si_app", file_log="si_app.log"):
    logger = logging.getLogger(nama)
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # (a) File handler berotasi: DEBUG ke atas
    fh = RotatingFileHandler(
        file_log, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)

    # (b) Console handler: WARNING ke atas
    ch = logging.StreamHandler()
    ch.setLevel(logging.WARNING)
    ch.setFormatter(fmt)  # (c) format sama: timestamp, level, nama, pesan

    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger


if __name__ == "__main__":
    log = setup_logger()
    log.debug("Query SQL: SELECT * FROM mahasiswa WHERE nim='2021001234'")
    log.info("User admin berhasil login")
    log.warning("Penggunaan memori mencapai 85%")
    log.error("Gagal mengirim email ke dosen@univ.ac.id")
    log.critical("Koneksi database utama terputus!")

    print("\n=== Isi file si_app.log (semua level) ===")
    with open("si_app.log", encoding="utf-8") as f:
        print(f.read())
