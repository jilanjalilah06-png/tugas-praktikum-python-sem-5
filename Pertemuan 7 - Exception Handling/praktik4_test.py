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
