#!/usr/bin/env python3
"""
Pembangun cermin struktur BLUEPRINT_PRODUKSI_EBOOK -> BAHAN_PEMBANGUNAN_BLUEPRINT.

Apa yang dibuat:
  1. Pohon folder 12 bidang / 95 cabang / 578 rumpun di dalam
     SUMBER_MATERI/BAHAN_PEMBANGUNAN_BLUEPRINT/, dengan setiap CABANG diberi
     nomor urut di depannya (01., 02., ... di dalam bidangnya).
  2. Satu berkas _indeks_bahan.json pada setiap rumpun: daftar buku, jumlah
     bab/subbab/Brief, dan nama berkas bahan yang harus diisi n8n.
  3. manifest.json di akar folder: peta lengkap 95 cabang (nomor per bidang dan
     nomor global 1-95), 578 rumpun, 3.663 buku.

Sifat: idempoten. Berkas bahan per buku (Blueprint Buku NN.bahan.json) yang
sudah ada TIDAK dihapus dan TIDAK ditimpa. Hanya _indeks_bahan.json dan
manifest.json yang ditulis ulang.

Jalankan dari akar repository:
    python3 SUMBER_MATERI/alat/bangun_bahan_folder.py
"""
import json
import os
import re
import sys

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SUMBER_BUKU = os.path.join(AKAR, "BLUEPRINT_PRODUKSI_EBOOK")
AKAR_BAHAN = os.path.join(AKAR, "SUMBER_MATERI", "BAHAN_PEMBANGUNAN_BLUEPRINT")
POLA_BUKU = "Blueprint Buku {nn:02d}.md"
POLA_BAHAN = "Blueprint Buku {nn:02d}.bahan.json"


def nomor_dari_nama(nama):
    """Ambil angka urut di depan nama folder, misal '01. Aljabar' -> 1."""
    cocok = re.match(r"^(\d+)\.\s*", nama)
    return int(cocok.group(1)) if cocok else None


def hitung_isi(path_berkas):
    """Hitung bab, subbab, dan Brief dari satu berkas blueprint."""
    try:
        with open(path_berkas, "r", encoding="utf-8", errors="ignore") as f:
            isi = f.read()
    except OSError:
        return 0, 0, 0
    semua_ringkasan = isi.count("<summary><strong>")
    bab = isi.count('<summary><strong>Bab ')
    return bab, semua_ringkasan - bab, isi.count("**Brief:**")


def status_buku(bab, subbab, brief):
    if brief > 0 and bab > 0:
        return "berbahan"
    if bab > 0:
        return "kerangka_bab"
    return "kerangka_kosong"


def main():
    if not os.path.isdir(SUMBER_BUKU):
        sys.exit(f"Tidak menemukan folder {SUMBER_BUKU}")

    os.makedirs(AKAR_BAHAN, exist_ok=True)

    bidang_keluar = []
    nomor_global = 0
    total_buku = 0
    total_rumpun = 0
    total_berkas_indeks = 0
    total_bahan_ada = 0

    for nama_bidang in sorted(os.listdir(SUMBER_BUKU)):
        jalur_bidang = os.path.join(SUMBER_BUKU, nama_bidang)
        if not os.path.isdir(jalur_bidang):
            continue

        cabang_keluar = []
        nomor_cabang_lokal = 0
        for nama_cabang in sorted(os.listdir(jalur_bidang)):
            jalur_cabang = os.path.join(jalur_bidang, nama_cabang)
            if not os.path.isdir(jalur_cabang):
                continue
            nomor_cabang_lokal += 1
            nomor_global += 1
            cabang_bernomor = f"{nomor_cabang_lokal:02d}. {nama_cabang}"
            jalur_cabang_bahan = os.path.join(AKAR_BAHAN, nama_bidang, cabang_bernomor)

            rumpun_keluar = []
            buku_cabang = 0
            for nama_rumpun in sorted(os.listdir(jalur_cabang)):
                jalur_rumpun = os.path.join(jalur_cabang, nama_rumpun)
                if not os.path.isdir(jalur_rumpun):
                    continue
                jalur_rumpun_bahan = os.path.join(jalur_cabang_bahan, nama_rumpun)
                os.makedirs(jalur_rumpun_bahan, exist_ok=True)

                daftar_buku = []
                jumlah = {"bab": 0, "subbab": 0, "brief": 0, "berbahan": 0, "kerangka_bab": 0, "kerangka_kosong": 0}
                for nama_berkas in sorted(os.listdir(jalur_rumpun)):
                    cocok = re.match(r"^Blueprint Buku (\d+)\.md$", nama_berkas)
                    if not cocok:
                        continue
                    nn = int(cocok.group(1))
                    bab, subbab, brief = hitung_isi(os.path.join(jalur_rumpun, nama_berkas))
                    st = status_buku(bab, subbab, brief)
                    nama_bahan = POLA_BAHAN.format(nn=nn)
                    sudah = os.path.exists(os.path.join(jalur_rumpun_bahan, nama_bahan))
                    if sudah:
                        total_bahan_ada += 1
                    daftar_buku.append(
                        {
                            "nomor_buku": nn,
                            "nama_blueprint": nama_berkas,
                            "nama_berkas_bahan": nama_bahan,
                            "sudah_ada_bahan": sudah,
                            "jumlah_bab": bab,
                            "jumlah_subbab": subbab,
                            "jumlah_brief": brief,
                            "status": st,
                        }
                    )
                    jumlah["bab"] += bab
                    jumlah["subbab"] += subbab
                    jumlah["brief"] += brief
                    jumlah[st] += 1

                buku_cabang += len(daftar_buku)
                indeks = {
                    "schema_version": "1.0.0",
                    "bidang": nama_bidang,
                    "nomor_cabang_dalam_bidang": nomor_cabang_lokal,
                    "nomor_cabang_global": nomor_global,
                    "cabang": nama_cabang,
                    "cabang_bernomor": cabang_bernomor,
                    "rumpun": nama_rumpun,
                    "path_blueprint": os.path.relpath(jalur_rumpun, AKAR).replace(os.sep, "/"),
                    "path_bahan": os.path.relpath(jalur_rumpun_bahan, AKAR).replace(os.sep, "/"),
                    "pola_berkas_bahan": POLA_BAHAN,
                    "jumlah_buku": len(daftar_buku),
                    "ringkasan": jumlah,
                    "buku": daftar_buku,
                }
                with open(os.path.join(jalur_rumpun_bahan, "_indeks_bahan.json"), "w", encoding="utf-8") as f:
                    json.dump(indeks, f, ensure_ascii=False, indent=1)
                    f.write("\n")
                total_berkas_indeks += 1
                total_rumpun += 1

                rumpun_keluar.append(
                    {
                        "rumpun": nama_rumpun,
                        "path_bahan": indeks["path_bahan"],
                        "jumlah_buku": len(daftar_buku),
                        "jumlah_brief": jumlah["brief"],
                    }
                )

            total_buku += buku_cabang
            cabang_keluar.append(
                {
                    "nomor_cabang_dalam_bidang": nomor_cabang_lokal,
                    "nomor_cabang_global": nomor_global,
                    "cabang": nama_cabang,
                    "folder_bahan": f"{nama_bidang}/{cabang_bernomor}",
                    "path_blueprint": os.path.relpath(jalur_cabang, AKAR).replace(os.sep, "/"),
                    "jumlah_rumpun": len(rumpun_keluar),
                    "jumlah_buku": buku_cabang,
                    "rumpun": rumpun_keluar,
                }
            )

        bidang_keluar.append(
            {
                "bidang": nama_bidang,
                "jumlah_cabang": len(cabang_keluar),
                "jumlah_buku": sum(c["jumlah_buku"] for c in cabang_keluar),
                "cabang": cabang_keluar,
            }
        )

    manifest = {
        "schema_version": "1.0.0",
        "dibangun_oleh": "SUMBER_MATERI/alat/bangun_bahan_folder.py",
        "cermin_dari": "BLUEPRINT_PRODUKSI_EBOOK",
        "aturan_nomor": (
            "Setiap CABANG diberi nomor urut di dalam bidangnya (01., 02., ...). "
            "Bidang sudah bernomor 01-12 dari aslinya, rumpun sudah bernomor di dalam cabang. "
            "Nomor global 1-95 (nomor_cabang_global) tetap disimpan agar n8n bisa mengantre "
            "dengan satu urutan lurus tanpa memandang bidang."
        ),
        "pola_berkas_bahan": POLA_BAHAN,
        "jumlah_bidang": len(bidang_keluar),
        "jumlah_cabang": nomor_global,
        "jumlah_rumpun": total_rumpun,
        "jumlah_buku": total_buku,
        "jumlah_berkas_indeks": total_berkas_indeks,
        "jumlah_berkas_bahan_sudah_ada": total_bahan_ada,
        "bidang": bidang_keluar,
    }
    with open(os.path.join(AKAR_BAHAN, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print(
        f"bidang={len(bidang_keluar)} cabang={nomor_global} rumpun={total_rumpun} "
        f"buku={total_buku} indeks={total_berkas_indeks} bahan_ada={total_bahan_ada}"
    )
    print(f"keluaran: {os.path.relpath(AKAR_BAHAN, AKAR)}")


if __name__ == "__main__":
    main()
