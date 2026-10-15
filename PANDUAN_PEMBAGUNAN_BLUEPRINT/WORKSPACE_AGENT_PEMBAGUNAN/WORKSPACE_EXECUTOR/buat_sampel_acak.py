# -*- coding: utf-8 -*-
"""buat_sampel_acak.py - mengambil sampel acak 10 persen field untuk spot-check Q8 Auditor.

Dipakai: python3 buat_sampel_acak.py [nomor_ronde]
Keluaran: SAMPEL_ACAK_RONDE<n>.md

MENGAPA BERKAS INI ADA
    Kewajiban laporan per ronde (Bagian 13.4 bersama Perintah 6.4 dan 6.5) menuntut
    disertakannya sampel acak 10 persen field agar Auditor dapat melakukan spot-check Q8
    tanpa membaca seluruh field. Sampel yang dipilih sendiri bukan sampel acak, jadi
    pemilihannya harus dapat direproduksi pihak lain: benihnya dicetak pada berkas keluaran
    bersama jumlah field populasi dan jumlah field terpilih.

    Benih ditetapkan dari tanggal dan nomor ronde, bukan dari jam, supaya Auditor yang
    menjalankan ulang berkas ini pada hari yang sama memperoleh sampel yang sama persis.
    Bila Auditor ingin sampel yang tidak dapat diduga Executor, benihnya dapat diganti
    lewat argumen ketiga dan hasilnya tetap tercetak.
"""
import glob
import importlib.util
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LABEL = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
         "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
         "Kesalahan umum", "Keterkaitan")
PERSEN = 10


def muat_brief():
    gabung = {}
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        u = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(u)
        u.loader.exec_module(m)
        for nb, sm in m.BRIEF.items():
            gabung.setdefault(nb, {})
            for h in sorted(sm):
                gabung[nb][h] = sm[h]
    return gabung


def main():
    ronde = sys.argv[1] if len(sys.argv) > 1 else "3"
    benih = int(sys.argv[2]) if len(sys.argv) > 2 else 20261015 + int(ronde)
    brief = muat_brief()

    populasi = [(nb, h, lab) for nb in sorted(brief) for h in sorted(brief[nb])
                for lab in LABEL if lab in brief[nb][h]]
    ambil = max(1, round(len(populasi) * PERSEN / 100))
    acak = random.Random(benih)
    sampel = sorted(acak.sample(populasi, ambil))

    keluar = os.path.join(HERE, f"SAMPEL_ACAK_RONDE{ronde}.md")
    L = []
    L.append(f"# SAMPEL ACAK {PERSEN} PERSEN FIELD - RONDE {ronde}")
    L.append("")
    L.append("Dibangun oleh `buat_sampel_acak.py`. Sampel ini untuk spot-check Q8 Auditor.")
    L.append("")
    L.append(f"- Populasi        : {len(populasi)} field pada {len(brief)} bab "
             f"(Bab {min(brief)} sampai {max(brief)})")
    L.append(f"- Benih           : {benih}  (ditetapkan dari tanggal 2026-10-15 + nomor ronde, "
             f"bukan dari jam)")
    L.append(f"- Jumlah terpilih : {ambil} field = round({len(populasi)} x {PERSEN}/100)")
    L.append(f"- Cara mengulang  : `python3 buat_sampel_acak.py {ronde} {benih}`")
    L.append("")
    L.append("Isi field disalin apa adanya dari `b03_brief_*.py` supaya yang diuji Auditor")
    L.append("adalah teks yang sesungguhnya terpakai, bukan ringkasannya.")
    L.append("")
    per_bab = {}
    for nb, h, lab in sampel:
        per_bab[nb] = per_bab.get(nb, 0) + 1
    L.append("Sebaran sampel per bab: "
             + ", ".join(f"Bab {nb} = {per_bab[nb]}" for nb in sorted(per_bab)))
    L.append("")
    for nb, h, lab in sampel:
        nilai = brief[nb][h][lab]
        L.append(f"## B{nb}/{h} [{lab}] - {len(nilai)} karakter")
        L.append("")
        L.append(nilai)
        L.append("")
    open(keluar, "w", encoding="utf-8").write("\n".join(L))

    print(f"{os.path.basename(keluar)} ditulis: {len(L)} baris")
    print(f"Populasi {len(populasi)} field | benih {benih} | terpilih {ambil} field "
          f"({PERSEN} persen)")
    print("Sebaran per bab: " + ", ".join(f"B{nb}={per_bab[nb]}" for nb in sorted(per_bab)))
    print("Daftar field terpilih:")
    for nb, h, lab in sampel:
        print(f"    B{nb}/{h} [{lab}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
