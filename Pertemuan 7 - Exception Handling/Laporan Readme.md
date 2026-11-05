# Jawaban Tugas Modul Pemrograman Python
Exception Handling, Debugging, Logging, Unit Testing, Clean Code, dan Code Review

---

# A. Soal Teori

## 1. Perbedaan syntax error dan exception

**Syntax error** terjadi saat parser Python membaca kode yang melanggar aturan sintaks. Program tidak bisa dijalankan sama sekali sebelum diperbaiki. **Exception** terjadi saat program berjalan (runtime) walaupun sintaksnya benar, karena ada kondisi yang tidak diharapkan. Exception bisa ditangkap dengan `try-except`; syntax error tidak bisa.

| | Syntax Error | Exception |
|---|---|---|
| Waktu terjadi | Sebelum program berjalan (saat parsing) | Saat program berjalan (runtime) |
| Penyebab | Pelanggaran aturan sintaks | Kondisi tak terduga pada kode yang sintaksnya benar |
| Bisa ditangkap `try-except` | Tidak | Ya |

Contoh syntax error:
1. `print("Hello"` (tanda kurung tidak ditutup)
2. `if x == 1` tanpa tanda titik dua `:` atau indentasi yang salah

Contoh exception:
1. `10 / 0` menimbulkan `ZeroDivisionError`
2. `int("abc")` menimbulkan `ValueError` (atau `[1,2,3][10]` menimbulkan `IndexError`)

## 2. Perbedaan blok `else` dan `finally`

- **`else`** dijalankan **hanya jika tidak ada exception** di blok `try`. Cocok untuk kode yang hanya boleh berjalan jika operasi berhasil, misalnya menampilkan hasil.
- **`finally`** dijalankan **selalu**, baik ada exception maupun tidak (bahkan jika ada `return`). Cocok untuk pembersihan sumber daya seperti menutup file atau koneksi database.

Contoh alurnya: jika `try` sukses, urutannya `try` lalu `else` lalu `finally`. Jika terjadi exception yang tertangani, urutannya `try` (terhenti) lalu `except` lalu `finally`, dan `else` dilewati.

## 3. Mengapa urutan blok `except` penting

Python memeriksa blok `except` dari atas ke bawah dan menjalankan **yang pertama cocok**. Exception membentuk hierarki pewarisan, sehingga `except Exception` juga cocok untuk semua subclass-nya (`ValueError`, `KeyError`, dst.).

Jika exception umum ditulis lebih dulu, exception umum itu akan menangkap semuanya dan blok `except` spesifik di bawahnya **tidak akan pernah dijalankan** (unreachable). Akibatnya penanganan khusus hilang dan bug bisa tersembunyi. Karena itu, tangani exception **spesifik dulu**, baru yang umum.

## 4. Keuntungan hierarki custom exception

1. **Penanganan bertingkat.** `except` pada superclass menangkap seluruh turunannya, `except` pada subclass menangani kasus khusus.
2. **Bermakna secara domain.** Nama exception menjelaskan masalah bisnis (mis. `NIMFormatError`), bukan hanya masalah teknis.
3. **Membawa informasi tambahan** (atribut seperti `nim`, kode error) untuk logging dan pesan ke pengguna.
4. **Mudah dipelihara.** Hierarki berbasis domain lebih stabil saat implementasi teknis berubah.
5. **Memisahkan error aplikasi dari error bawaan Python**, sehingga `except SIAkademikError` tidak ikut menelan bug seperti `TypeError`.

Contoh SI Akademik:

```python
class SIAkademikError(Exception): ...
class MahasiswaError(SIAkademikError): ...
class NIMFormatError(MahasiswaError): ...
class NIMDuplikatError(MahasiswaError): ...
class MatakuliahError(SIAkademikError): ...
```

Lapisan antarmuka bisa menangkap `SIAkademikError` secara umum, sedangkan lapisan bisnis menangani `NIMDuplikatError` secara khusus.

## 5. Debugging dengan `print` vs `pdb`

| | `print` statement | `pdb` |
|---|---|---|
| Cara kerja | Menambah baris cetak lalu menjalankan ulang | Menghentikan eksekusi di breakpoint, program diperiksa secara interaktif |
| Kelebihan | Sangat cepat dan sederhana, tanpa alat tambahan | Bisa melihat variabel apa pun, melangkah per baris (`n`, `s`), melihat call stack (`w`) |
| Kekurangan | Harus mengedit dan menjalankan ulang, kode jadi kotor, sulit untuk bug kompleks | Perlu mengetahui perintahnya, memblokir eksekusi |
| Cocok untuk | Bug sederhana, alur singkat, pengecekan nilai cepat | Bug sulit dilacak, logika bercabang kompleks, perlu inspeksi state saat error |

`print` cocok untuk pemeriksaan cepat. `pdb` (atau `breakpoint()`) cocok saat perlu menelusuri alur eksekusi. Di produksi jangan meninggalkan `pdb.set_trace()`; gunakan logging.

## 6. Lima level logging standar

| Level | Nilai | Kegunaan | Contoh pesan SI |
|---|---|---|---|
| DEBUG | 10 | Informasi diagnostik detail | `Query SQL: SELECT * FROM mahasiswa WHERE nim='2021001'` |
| INFO | 20 | Konfirmasi operasi normal | `User admin berhasil login dari 192.168.1.10` |
| WARNING | 30 | Kondisi yang berpotensi masalah | `Penggunaan memori mencapai 85%` |
| ERROR | 40 | Error yang masih bisa ditangani | `Gagal mengirim notifikasi email ke dosen@univ.ac.id` |
| CRITICAL | 50 | Error fatal pada sistem | `Koneksi database utama terputus!` |

Hanya pesan dengan level sama atau lebih tinggi dari threshold yang direkam.

## 7. `setUp` vs `setUpClass`

- **`setUp`** adalah instance method yang dijalankan **sebelum setiap** test method. Dipakai agar setiap test mulai dari kondisi bersih dan independen, misalnya mengisi data awal.
- **`setUpClass`** adalah `@classmethod` yang dijalankan **sekali** sebelum semua test di kelas tersebut. Dipakai untuk setup mahal yang bisa dibagi, misalnya membuka koneksi database atau membuat tabel.

Pasangannya adalah `tearDown` (setelah tiap test) dan `tearDownClass` (sekali setelah semua test selesai).

## 8. Prinsip DRY

**DRY (Don't Repeat Yourself):** setiap pengetahuan atau logika dalam sistem harus punya satu representasi tunggal. Duplikasi berbahaya karena perubahan di satu salinan mudah lupa disinkronkan ke salinan lain sehingga menimbulkan bug.

Pelanggaran DRY:

```python
def proses_pendaftaran(data):
    if not data['nim'].isdigit() or len(data['nim']) != 10:
        raise ValueError("NIM tidak valid")

def update_mahasiswa(data):
    if not data['nim'].isdigit() or len(data['nim']) != 10:
        raise ValueError("NIM tidak valid")   # duplikasi
```

Refactoring (satu sumber kebenaran):

```python
def validasi_nim(nim):
    if not nim.isdigit() or len(nim) != 10:
        raise ValueError(f"NIM '{nim}' tidak valid")

def proses_pendaftaran(data):
    validasi_nim(data['nim'])

def update_mahasiswa(data):
    validasi_nim(data['nim'])
```

Jika aturan NIM berubah, cukup ubah satu fungsi.

## 9. Code smell umum dan refactoring-nya

| Code smell | Masalah | Teknik refactoring |
|---|---|---|
| Long Method | Fungsi terlalu panjang (> 20-30 baris), sulit dipahami dan diuji | Extract Method |
| Duplicate Code | Kode serupa di banyak tempat | Extract Method / Extract Class |
| Magic Number | Angka tanpa penjelasan, mis. `if status == 3` | Replace with Constant (`STATUS_LULUS = 3`) |
| Deep Nesting | `if` bersarang lebih dari 3 level, sulit dibaca | Guard Clause / Extract Method |
| Dead Code | Kode yang tidak pernah dijalankan | Remove Dead Code |
| God Class | Satu kelas menangani terlalu banyak tanggung jawab | Extract Class |

## 10. Peran static analysis tools dan integrasi CI/CD

**Peran dalam code review.** Static analysis memeriksa kode tanpa menjalankannya untuk mendeteksi bug potensial, pelanggaran gaya, dan celah keamanan secara otomatis:

- **pylint**: linting komprehensif dengan rating kode
- **flake8**: pelanggaran PEP 8, kompleksitas, import tak terpakai
- **black**: format kode otomatis agar konsisten
- **mypy**: pemeriksaan tipe data (type hints)
- (tambahan di modul: isort untuk mengurutkan import, bandit untuk scan keamanan)

**Manfaat integrasi ke CI/CD dan pre-commit.**
1. Masalah style dan bug sederhana tertangkap otomatis sebelum direview manusia.
2. Reviewer fokus pada hal yang butuh penilaian manusia: logika bisnis, arsitektur, desain.
3. Standar konsisten untuk semua anggota tim dan tidak bergantung pada kebiasaan reviewer.
4. Perubahan yang gagal lint/test ditolak lebih awal (pipeline merah), sehingga siklus review lebih cepat dan kualitas branch utama terjaga.

---

# B. Soal Praktik

Semua kode di bawah sudah dijalankan dan diuji. Keluaran asli program ditampilkan di bawah tiap kode.


## Praktik 1 — Membaca CSV dengan exception handling lengkap

File: `praktik1_csv.py`

```python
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
```

**Keluaran:**

```
--- Kasus 1: file valid ---
[OK] File berhasil dibaca.
Jumlah mahasiswa : 3
Rata-rata IPK    : 3.50
IPK tertinggi    : Citra Dewi (3.8)
[INFO] File ditutup.

--- Kasus 2: file tidak ada ---
[ERROR] File 'tidak_ada.csv' tidak ditemukan.

--- Kasus 3: IPK tidak valid ---
[ERROR] Nilai IPK tidak valid: could not convert string to float: 'tiga koma lima'
[INFO] File ditutup.
```

## Praktik 2 — Hierarki custom exception SI Perpustakaan

File: `praktik2_exception.py`

```python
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
```

**Keluaran:**

```
[OK] Andi Pratama berhasil meminjam 'Pemrograman Python'
[BUKU TIDAK ADA] Buku dengan kode 'B999' tidak ditemukan
[STOK HABIS] Buku 'Basis Data' sedang tidak tersedia (stok 0)
[ANGGOTA TIDAK ADA] Anggota 'A99' tidak terdaftar
```

## Praktik 3 — Konfigurasi logging

File: `praktik3_logging.py`

```python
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
```

**Keluaran:**

```
=== Isi file si_app.log (semua level) ===
2026-11-03 11:06:33 | DEBUG    | si_app | Query SQL: SELECT * FROM mahasiswa WHERE nim='2021001234'
2026-11-03 11:06:33 | INFO     | si_app | User admin berhasil login
2026-11-03 11:06:33 | WARNING  | si_app | Penggunaan memori mencapai 85%
2026-11-03 11:06:33 | ERROR    | si_app | Gagal mengirim email ke dosen@univ.ac.id
2026-11-03 11:06:33 | CRITICAL | si_app | Koneksi database utama terputus!
2026-11-03 11:06:56 | DEBUG    | si_app | Query SQL: SELECT * FROM mahasiswa WHERE nim='2021001234'
2026-11-03 11:06:56 | INFO     | si_app | User admin berhasil login
2026-11-03 11:06:56 | WARNING  | si_app | Penggunaan memori mencapai 85%
2026-11-03 11:06:56 | ERROR    | si_app | Gagal mengirim email ke dosen@univ.ac.id
2026-11-03 11:06:56 | CRITICAL | si_app | Koneksi database utama terputus!
2026-11-03 11:07:53 | DEBUG    | si_app | Query SQL: SELECT * FROM mahasiswa WHERE nim='2021001234'
2026-11-03 11:07:53 | INFO     | si_app | User admin berhasil login
2026-11-03 11:07:53 | WARNING  | si_app | Penggunaan memori mencapai 85%
2026-11-03 11:07:53 | ERROR    | si_app | Gagal mengirim email ke dosen@univ.ac.id
2026-11-03 11:07:53 | CRITICAL | si_app | Koneksi database utama terputus!

2026-11-03 11:07:53 | WARNING  | si_app | Penggunaan memori mencapai 85%
2026-11-03 11:07:53 | ERROR    | si_app | Gagal mengirim email ke dosen@univ.ac.id
2026-11-03 11:07:53 | CRITICAL | si_app | Koneksi database utama terputus!
```

## Praktik 4 — Unit test

File: `praktik4_test.py`

```python
"""Praktik 4: Unit test hitung_ipk, validasi_nim, konversi_nilai_huruf."""

import unittest


def hitung_ipk(nilai_list):
    if not nilai_list:
        return 0.0
    total_sks = sum(n["sks"] for n in nilai_list)
    if total_sks == 0:
        return 0.0
    return sum(n["bobot"] * n["sks"] for n in nilai_list) / total_sks


def validasi_nim(nim):
    return isinstance(nim, str) and len(nim) == 10 and nim.isdigit()


def konversi_nilai_huruf(angka):
    """Konversi 0-100 ke huruf. Melempar ValueError jika di luar rentang."""
    if isinstance(angka, bool) or not isinstance(angka, (int, float)):
        raise TypeError("Nilai harus berupa angka")
    if angka < 0 or angka > 100:
        raise ValueError("Nilai harus antara 0 dan 100")
    if angka >= 85:
        return "A"
    if angka >= 80:
        return "A-"
    if angka >= 75:
        return "B+"
    if angka >= 70:
        return "B"
    if angka >= 65:
        return "B-"
    if angka >= 60:
        return "C+"
    if angka >= 55:
        return "C"
    if angka >= 40:
        return "D"
    return "E"


class TestHitungIPK(unittest.TestCase):
    def test_normal(self):
        nilai = [
            {"bobot": 4.0, "sks": 3},
            {"bobot": 3.0, "sks": 2},
            {"bobot": 3.7, "sks": 3},
        ]
        # (4.0*3 + 3.0*2 + 3.7*3) / 8 = 29.1 / 8 = 3.6375
        self.assertAlmostEqual(hitung_ipk(nilai), 3.6375, places=4)

    def test_satu_mata_kuliah(self):
        self.assertEqual(hitung_ipk([{"bobot": 4.0, "sks": 3}]), 4.0)

    def test_list_kosong(self):
        self.assertEqual(hitung_ipk([]), 0.0)

    def test_total_sks_nol(self):
        self.assertEqual(hitung_ipk([{"bobot": 4.0, "sks": 0}]), 0.0)

    def test_key_hilang(self):
        with self.assertRaises(KeyError):
            hitung_ipk([{"bobot": 4.0}])


class TestValidasiNIM(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(validasi_nim("2021001234"))

    def test_terlalu_pendek(self):
        self.assertFalse(validasi_nim("202100123"))

    def test_terlalu_panjang(self):
        self.assertFalse(validasi_nim("20210012345"))

    def test_mengandung_huruf(self):
        self.assertFalse(validasi_nim("2021AB1234"))

    def test_string_kosong(self):
        self.assertFalse(validasi_nim(""))

    def test_bukan_string(self):
        self.assertFalse(validasi_nim(2021001234))


class TestKonversiNilaiHuruf(unittest.TestCase):
    def test_happy_path(self):
        kasus = {
            90: "A",
            82: "A-",
            77: "B+",
            72: "B",
            67: "B-",
            62: "C+",
            57: "C",
            45: "D",
            10: "E",
        }
        for angka, huruf in kasus.items():
            with self.subTest(angka=angka):
                self.assertEqual(konversi_nilai_huruf(angka), huruf)

    def test_batas(self):
        self.assertEqual(konversi_nilai_huruf(85), "A")
        self.assertEqual(konversi_nilai_huruf(84.9), "A-")
        self.assertEqual(konversi_nilai_huruf(100), "A")
        self.assertEqual(konversi_nilai_huruf(0), "E")

    def test_di_luar_rentang(self):
        for angka in (-1, 101):
            with self.subTest(angka=angka):
                with self.assertRaises(ValueError):
                    konversi_nilai_huruf(angka)

    def test_tipe_salah(self):
        for x in ("90", None, True):
            with self.subTest(x=x):
                with self.assertRaises(TypeError):
                    konversi_nilai_huruf(x)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

**Keluaran:**

```
test_key_hilang (__main__.TestHitungIPK.test_key_hilang) ... ok
test_list_kosong (__main__.TestHitungIPK.test_list_kosong) ... ok
test_normal (__main__.TestHitungIPK.test_normal) ... ok
test_satu_mata_kuliah (__main__.TestHitungIPK.test_satu_mata_kuliah) ... ok
test_total_sks_nol (__main__.TestHitungIPK.test_total_sks_nol) ... ok
test_batas (__main__.TestKonversiNilaiHuruf.test_batas) ... ok
test_di_luar_rentang (__main__.TestKonversiNilaiHuruf.test_di_luar_rentang) ... ok
test_happy_path (__main__.TestKonversiNilaiHuruf.test_happy_path) ... ok
test_tipe_salah (__main__.TestKonversiNilaiHuruf.test_tipe_salah) ... ok
test_bukan_string (__main__.TestValidasiNIM.test_bukan_string) ... ok
test_mengandung_huruf (__main__.TestValidasiNIM.test_mengandung_huruf) ... ok
test_string_kosong (__main__.TestValidasiNIM.test_string_kosong) ... ok
test_terlalu_panjang (__main__.TestValidasiNIM.test_terlalu_panjang) ... ok
test_terlalu_pendek (__main__.TestValidasiNIM.test_terlalu_pendek) ... ok
test_valid (__main__.TestValidasiNIM.test_valid) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.001s

OK
```

## Praktik 5 — Identifikasi code smell dan refactoring

File: `praktik5_refactor.py`

```python
"""Praktik 5: Kode ber-code-smell (SEBELUM) dan hasil refactoring (SESUDAH)."""

from typing import Optional

# ======================= SEBELUM (penuh code smell) =======================
# Smell: magic number, duplikasi, long method, deep nesting, dead code


def proses_transaksi_lama(t):
    if t:
        if t["tipe"] == 1:
            if t["status"] == 2:
                if t["jumlah"] > 0:
                    pajak = t["jumlah"] * 0.11  # magic number
                    if t["jumlah"] > 1000000:
                        diskon = t["jumlah"] * 0.05  # magic number
                    else:
                        diskon = 0
                    total = t["jumlah"] + pajak - diskon
                    print("Transaksi " + t["id"] + " total: " + str(total))
                    return total
    return None


def cetak_struk_lama(t):
    # duplikasi: logika hitung identik dengan fungsi di atas
    pajak = t["jumlah"] * 0.11
    if t["jumlah"] > 1000000:
        diskon = t["jumlah"] * 0.05
    else:
        diskon = 0
    total = t["jumlah"] + pajak - diskon
    print("STRUK", t["id"], total)


def fungsi_tidak_terpakai(x):  # dead code
    y = x * 2
    return y


# ======================= SESUDAH (refactoring) ============================
TIPE_PENJUALAN = 1
STATUS_DISETUJUI = 2
TARIF_PAJAK = 0.11
BATAS_DISKON = 1_000_000
TARIF_DISKON = 0.05


def hitung_total(jumlah: float) -> float:
    """Hitung total = jumlah + pajak - diskon (satu sumber logika, DRY)."""
    pajak = jumlah * TARIF_PAJAK
    diskon = jumlah * TARIF_DISKON if jumlah > BATAS_DISKON else 0.0
    return jumlah + pajak - diskon


def transaksi_valid(t: Optional[dict]) -> bool:
    """Guard clause: True jika transaksi layak diproses."""
    if not t:
        return False
    if t["tipe"] != TIPE_PENJUALAN:
        return False
    if t["status"] != STATUS_DISETUJUI:
        return False
    return t["jumlah"] > 0


def proses_transaksi(t: Optional[dict]) -> Optional[float]:
    """Proses transaksi dan kembalikan total, atau None jika tidak valid."""
    if not transaksi_valid(t):
        return None
    total = hitung_total(t["jumlah"])
    print(f"Transaksi {t['id']} total: {total:,.0f}")
    return total


def cetak_struk(t: dict) -> None:
    """Cetak struk memakai hitung_total (tanpa duplikasi)."""
    print(f"STRUK {t['id']}: {hitung_total(t['jumlah']):,.0f}")


if __name__ == "__main__":
    data = {"id": "TRX01", "tipe": 1, "status": 2, "jumlah": 2_000_000}
    assert proses_transaksi_lama(data) == proses_transaksi(data)
    cetak_struk(data)
    print("Hasil lama dan baru sama.")
```

**Keluaran:**

```
Transaksi TRX01 total: 2120000.0
Transaksi TRX01 total: 2,120,000
STRUK TRX01: 2,120,000
Hasil lama dan baru sama.
```

### Identifikasi code smell (Praktik 5)

| No | Code smell | Lokasi (kode lama) | Masalah | Refactoring |
|---|---|---|---|---|
| 1 | Magic number | `0.11`, `0.05`, `1000000`, `t["tipe"] == 1`, `t["status"] == 2` | Angka tidak menjelaskan maksud | Konstanta `TARIF_PAJAK`, `TARIF_DISKON`, `BATAS_DISKON`, `TIPE_PENJUALAN`, `STATUS_DISETUJUI` |
| 2 | Duplikasi | Hitung pajak dan diskon ada di `proses_transaksi_lama` dan `cetak_struk_lama` | Perubahan tarif harus diubah di dua tempat | Satu fungsi `hitung_total()` dipakai bersama |
| 3 | Long method | `proses_transaksi_lama` mengerjakan validasi, hitung, dan cetak sekaligus | Banyak tanggung jawab, sulit diuji | Dipecah menjadi `transaksi_valid()`, `hitung_total()`, `proses_transaksi()` |
| 4 | Deep nesting | Empat level `if` bersarang | Sulit dibaca | Guard clause di `transaksi_valid()` |
| 5 | Dead code | `fungsi_tidak_terpakai()` | Tidak pernah dipanggil | Dihapus pada versi baru |

Versi baru juga memakai docstring dan type hints. Program menjalankan `assert proses_transaksi_lama(data) == proses_transaksi(data)` untuk membuktikan perilaku tidak berubah.

## Praktik 6 — Konfigurasi pre-commit hooks

File: `.pre-commit-config.yaml`

```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.12.0
    hooks:
      - id: black
        args: [--line-length=79]
  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
        args: [--profile=black, --line-length=79]
  - repo: https://github.com/pycqa/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: [--max-line-length=79, --max-complexity=10]
```

**Cara memasang dan menjalankan:**

```bash
pip install pre-commit
pre-commit install          # memasang hook ke .git/hooks/pre-commit
pre-commit run --all-files  # opsional: cek seluruh file sekarang
```

**Demonstrasi.** Misalkan `jelek.py` berisi kode yang tidak rapi:

```python
import sys, os
def f( x ):
  y=x+1
  return   y
```

Saat `git commit`, hook menjalankan black, isort, dan flake8. Di lingkungan pengerjaan ini aku menjalankan **black dan flake8** secara langsung pada file tersebut (isort tidak bisa dipasang di sana, jadi tidak dijalankan; fungsinya hanya mengurutkan baris `import`). Hasil nyata:

```
$ black --check --line-length=79 jelek.py
would reformat jelek.py

Oh no! 💥 💔 💥
1 file would be reformatted.
$ flake8 --max-line-length=79 --max-complexity=10 jelek.py
jelek.py:1:1: F401 'sys' imported but unused
jelek.py:1:1: F401 'os' imported but unused
jelek.py:1:11: E401 multiple imports on one line
jelek.py:2:1: E302 expected 2 blank lines, found 0
jelek.py:2:7: E201 whitespace after '('
jelek.py:2:9: E202 whitespace before ')'
jelek.py:3:3: E111 indentation is not a multiple of 4
jelek.py:3:4: E225 missing whitespace around operator
jelek.py:4:3: E111 indentation is not a multiple of 4
jelek.py:4:9: E271 multiple spaces after keyword
$ black --line-length=79 jelek.py   # format otomatis; import tak terpakai dihapus manual
$ black --check --line-length=79 jelek.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ flake8 --max-line-length=79 jelek.py
(tidak ada pelanggaran)
```

Alur yang terjadi pada `git commit`: jika ada hook yang gagal (flake8 menemukan pelanggaran) atau memodifikasi file (black dan isort memformat ulang), commit **dibatalkan**. Developer memeriksa perubahan hasil format, menjalankan `git add` lagi, lalu commit ulang. Dengan begitu kode yang tidak memenuhi standar tidak bisa masuk ke repository.

> Catatan: `pre-commit` mengunduh hook dari GitHub saat pertama dijalankan, jadi perintah `pre-commit install` dan `pre-commit run` belum aku jalankan di sini. Coba di komputermu dan screenshot hasilnya untuk laporan.
