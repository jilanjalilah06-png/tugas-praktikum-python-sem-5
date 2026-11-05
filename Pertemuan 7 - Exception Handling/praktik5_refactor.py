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
