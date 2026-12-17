"""Soal 6: Pipeline data lengkap dengan generate_report()."""
from pathlib import Path
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def buat_contoh(path):
    rng = np.random.default_rng(42)
    n = 200
    harga = rng.integers(10, 500, n) * 1000.0
    qty = rng.integers(1, 20, n)
    df = pd.DataFrame({
        "Kategori": rng.choice(["Elektronik", "ATK", "Furnitur"], n),
        "Harga": harga, "Kuantitas": qty, "Total": harga * qty,
    })
    df.loc[rng.choice(n, 10, replace=False), "Harga"] = np.nan
    pd.concat([df, df.head(8)]).to_csv(path, index=False)


def generate_report(data_path, output_dir):
    try:
        df = pd.read_csv(data_path)
        if df.empty:
            raise ValueError("data kosong")
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)

        awal = len(df)
        df = df.drop_duplicates().copy()
        duplikat = awal - len(df)
        missing = int(df.isna().sum().sum())
        for k in df.select_dtypes(exclude="number"):
            angka = pd.to_numeric(df[k], errors="coerce")
            if angka.notna().sum() == df[k].notna().sum():
                df[k] = angka
        num = df.select_dtypes("number").columns.tolist()
        cat = df.select_dtypes(exclude="number").columns.tolist()
        if len(num) < 2:
            raise ValueError("minimal dibutuhkan 2 kolom numerik")
        df[num] = df[num].fillna(df[num].median())
        df[cat] = df[cat].fillna("Tidak diketahui")

        deskriptif = df[num].describe().round(2)
        korelasi = df[num].corr()

        plt.figure(figsize=(7, 5))
        sns.heatmap(korelasi, annot=True, fmt=".2f", cmap="RdBu_r", center=0)
        plt.title("Heatmap Korelasi")
        plt.tight_layout()
        plt.savefig(out / "heatmap_korelasi.png", dpi=120)
        plt.close()

        grid = sns.pairplot(df[num])
        grid.savefig(out / "pairplot.png", dpi=100)
        plt.close("all")

        teks = [
            "RINGKASAN LAPORAN",
            f"Baris awal: {awal}",
            f"Duplikat dihapus: {duplikat}",
            f"Missing values ditangani: {missing}",
            f"Baris akhir: {len(df)}",
            "\nStatistik deskriptif:", deskriptif.to_string(),
            "\nKorelasi:", korelasi.round(2).to_string(),
        ]
        if cat:
            grup = df.groupby(cat[0])[num[-1]].mean().sort_values(ascending=False)
            teks += [f"\nRata-rata {num[-1]} per {cat[0]}:", grup.round(2).to_string()]
            plt.figure(figsize=(8, 5))
            sns.barplot(x=grup.index, y=grup.values)
            plt.title(f"Rata-rata {num[-1]} per {cat[0]}")
            plt.tight_layout()
            plt.savefig(out / "barplot_agregasi.png", dpi=120)
            plt.close()

        ringkasan = "\n".join(teks)
        (out / "summary.txt").write_text(ringkasan, encoding="utf-8")
        print(ringkasan)
        print(f"\nLaporan tersimpan di folder '{out}'")
        return True
    except FileNotFoundError:
        print(f"Error: file '{data_path}' tidak ditemukan.")
    except pd.errors.EmptyDataError:
        print("Error: file CSV kosong.")
    except (ValueError, pd.errors.ParserError, OSError) as e:
        print(f"Error: {e}")
    return False


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    path = base_dir / "data_laporan.csv"
    if not path.exists():
        buat_contoh(path)
    generate_report(path, base_dir / "laporan")
    print("\nUji error handling:")
    generate_report(base_dir / "tidak_ada.csv", base_dir / "laporan")