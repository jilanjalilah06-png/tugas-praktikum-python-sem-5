"""Praktik 2: Hierarki custom exception untuk SI Perpustakaan."""


class PerpustakaanError(Exception):
    """Base exception seluruh error SI Perpustakaan."""


class BukuNotFoundError(PerpustakaanError):
    def __init__(self, kode_buku):
        self.kode_buku = kode_buku
        super().__init__(f"Buku dengan kode '{kode_buku}' tidak ditemukan")


class BukuTidakTersediaError(PerpustakaanError):
    def __init__(self, judul):
        self.judul = judul
        super().__init__(f"Buku '{judul}' sedang tidak tersedia (stok 0)")


class AnggotaNotFoundError(PerpustakaanError):
    def __init__(self, id_anggota):
        self.id_anggota = id_anggota
        super().__init__(f"Anggota '{id_anggota}' tidak terdaftar")


BUKU = {
    "B001": {"judul": "Pemrograman Python", "stok": 2},
    "B002": {"judul": "Basis Data", "stok": 0},
}
ANGGOTA = {"A01": "Andi Pratama", "A02": "Budi Santoso"}


def pinjam_buku(id_anggota, kode_buku):
    """Meminjam buku; melempar exception sesuai kondisi."""
    if id_anggota not in ANGGOTA:
        raise AnggotaNotFoundError(id_anggota)
    if kode_buku not in BUKU:
        raise BukuNotFoundError(kode_buku)
    buku = BUKU[kode_buku]
    if buku["stok"] <= 0:
        raise BukuTidakTersediaError(buku["judul"])
    buku["stok"] -= 1
    return f"{ANGGOTA[id_anggota]} berhasil meminjam '{buku['judul']}'"


if __name__ == "__main__":
    skenario = [
        ("A01", "B001"),  # sukses
        ("A01", "B999"),  # buku tidak ada
        ("A01", "B002"),  # stok habis
        ("A99", "B001"),  # anggota tidak ada
    ]
    for anggota, buku in skenario:
        try:
            print("[OK]", pinjam_buku(anggota, buku))
        except BukuNotFoundError as e:
            print("[BUKU TIDAK ADA]", e)
        except BukuTidakTersediaError as e:
            print("[STOK HABIS]", e)
        except AnggotaNotFoundError as e:
            print("[ANGGOTA TIDAK ADA]", e)
        except PerpustakaanError as e:
            print("[ERROR PERPUSTAKAAN]", e)
