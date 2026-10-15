# -*- coding: utf-8 -*-
"""rehitung_b03.py - penghitung ulang angka pada field Brief Buku 03.

Dipakai: python3 rehitung_b03.py
Kode keluar: 0 = seluruh uji lolos; 1 = ada yang meleset atau melanggar; 2 = masukan tak terbaca.

MASUKAN
    kandidat_angka_b03.json   dihasilkan oleh bangun_acuan.py
    b03_brief_*.py            diperiksa langsung untuk uji kedisiplinan

BEDANYA DENGAN rehitung_b03.py YANG HILANG
    Versi asli memuat 116 pernyataan aritmetika yang ditulis tangan dari angka_acuan_b03.md
    §1-§14 dan selalu keluar dengan "meleset: 0". Versi asli itu hilang bersama scratch dan
    tidak pernah di-commit. Versi ini TIDAK menyalin 116 pernyataan itu karena sumbernya
    sudah tidak ada; versi ini menurunkan pernyataannya dari isi field sendiri, sehingga
    setiap pernyataan dapat dibuktikan berasal dari berkas yang ada di repo. Jumlahnya
    berbeda dari 116 dan TIDAK BOLEH dibandingkan dengannya.

    CAKUPAN JUJUR: field Buku 03 Bab 1-6 memuat 1123 kejadian angka. Skrip ini hanya
    menguji ulang ruas yang putusannya dapat diturunkan mesin dari teks fieldnya sendiri,
    yaitu selang yang dibangun dari sebuah pusat dan sebuah lebar, serta kebalikan 1/x yang
    hasilnya tertulis. Angka lain, misalnya alasan memilih sebuah nilai delta, tidak dapat
    diuji tanpa penurunan yang tidak lagi tersedia. Angka cakupan dicetak pada keluaran
    supaya tidak ada yang membacanya sebagai "seluruh 1123 angka sudah diuji".

    Perbandingan dinyatakan lolos secara sadar-pembulatan: nilai harapan dikuantumkan dulu
    ke jumlah desimal yang benar-benar tertulis pada field. Tanpa ini, klaim yang benar pada
    enam desimal terbaca sebagai kegagalan; galat itu pernah saya alami sendiri pada
    1/1,09 = 0,9174311926...
"""
import glob
import importlib.util
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
KANDIDAT = os.path.join(HERE, "kandidat_angka_b03.json")

LARANGAN = ("…", "...")
CJK = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
DESIMAL_TITIK = re.compile(r"\d+\.\d+")
ANGKA = re.compile(r"-?\d+(?:,\d+)?")


def muat_brief():
    gabung = {}
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for nb, sm in mod.BRIEF.items():
            gabung.setdefault(nb, {})
            gabung[nb].update(sm)
    return gabung


def desimal(txt):
    """Jumlah desimal yang benar-benar tertulis: '1,9' -> 1, '2' -> 0, '0,917431' -> 6."""
    return len(txt.split(",")[1]) if "," in txt else 0


def kuantum(nilai, ndes):
    q = Decimal(1).scaleb(-ndes) if ndes else Decimal(1)
    return float(Decimal(repr(nilai)).quantize(q, rounding=ROUND_HALF_UP))


def uji_ruas(k):
    """Kembalikan None bila tidak dapat diputuskan, [] bila lolos, atau daftar galat."""
    if k["jenis"] == "perlu ditelaah":
        return None
    if k["jenis"] == "kebalikan":
        x, y = k["ujung"]
        if abs(x) < 1e-12:
            return ["pembagi nol pada uji kebalikan"]
        nd = desimal(k["ujung_txt"][1])
        if kuantum(1 / x, nd) != kuantum(y, nd):
            return [f"1/{k['ujung_txt'][0]} tertulis {k['ujung_txt'][1]}, "
                    f"seharusnya {kuantum(1 / x, nd)}"]
        return []
    p, w = k["pusat"], k["lebar"]
    if k["jenis"] == "kiri":
        harap = [p - w, p]
    elif k["jenis"] == "kanan":
        harap = [p, p + w]
    elif k["jenis"] == "dua sisi":
        harap = [p - w, p + w]
    else:
        return None
    salah = []
    for i, sisi in ((0, "kiri"), (1, "kanan")):
        nd = desimal(k["ujung_txt"][i])
        if kuantum(harap[i], nd) != kuantum(k["ujung"][i], nd):
            salah.append(f"ujung {sisi} tertulis {k['ujung_txt'][i]}, seharusnya "
                         f"{kuantum(harap[i], nd)} dari pusat {k['pusat_txt']} "
                         f"dan lebar {k['lebar_txt']} ({k['asal_lebar']})")
    return salah


def main():
    if not os.path.exists(KANDIDAT):
        print(f"MASUKAN TIDAK ADA: {KANDIDAT}\nJalankan dulu: python3 bangun_acuan.py")
        return 2
    try:
        kand = json.load(open(KANDIDAT, encoding="utf-8"))
        brief = muat_brief()
    except Exception as e:
        print(f"MASUKAN TAK TERBACA: {e}")
        return 2

    diuji = meleset = ditelaah = 0
    rincian = []
    for k in kand:
        hasil = uji_ruas(k)
        identitas = (f"B{k['bab']}/{k['subbab']} [{k['label']}] {k['macam']} "
                     f"sumbu={k['sumbu']}")
        if hasil is None:
            ditelaah += 1
            rincian.append(f"  DITELAAH  {identitas} pusat={k['pusat_txt']} "
                           f"lebar={k['lebar_txt']} "
                           f"selang=({k['ujung_txt'][0]}; {k['ujung_txt'][1]}) -> pola "
                           f"tidak cocok dengan pusat dan lebar mana pun")
            continue
        diuji += 1
        if hasil:
            meleset += 1
            for h in hasil:
                rincian.append(f"  MELESET   {identitas} {h}")

    langgar = []
    n_titik = n_cjk = n_larangan = n_angka = 0
    for nb in sorted(brief):
        for huruf in sorted(brief[nb]):
            for label, teks in brief[nb][huruf].items():
                n_angka += len(ANGKA.findall(teks))
                for m in DESIMAL_TITIK.finditer(teks):
                    n_titik += 1
                    langgar.append(f"  MELESET   B{nb}/{huruf} [{label}] desimal titik "
                                   f"'{m.group(0)}'; harus koma")
                for m in CJK.finditer(teks):
                    n_cjk += 1
                    langgar.append(f"  MELESET   B{nb}/{huruf} [{label}] karakter CJK "
                                   f"'{m.group(0)}'")
                for frag in LARANGAN:
                    if frag in teks:
                        n_larangan += 1
                        langgar.append(f"  MELESET   B{nb}/{huruf} [{label}] fragmen "
                                       f"terlarang '{frag}'")

    n_sub = sum(len(v) for v in brief.values())
    print("=" * 74)
    print("REHITUNG B03 - penghitung ulang angka field Brief Buku 03")
    print("=" * 74)
    print(f"Field diperiksa          : {n_sub} subbab pada {len(brief)} bab")
    print(f"Kejadian angka di field  : {n_angka}")
    print(f"Ruas ditemukan pengekstrak: {len(kand)}")
    print(f"  diuji ulang dan lolos  : {diuji - meleset}")
    print(f"  diuji ulang dan meleset: {meleset}")
    print(f"  tidak dapat diputuskan : {ditelaah}")
    print(f"Cakupan                  : {diuji} pernyataan dari {n_angka} kejadian angka")
    print(f"Desimal titik (larangan) : {n_titik}")
    print(f"Karakter CJK (larangan)  : {n_cjk}")
    print(f"Fragmen terlarang        : {n_larangan}")
    if rincian or langgar:
        print("\nRincian:")
        for r in rincian + langgar:
            print(r)
    total_meleset = meleset + len(langgar)
    print(f"\nTotal {diuji} pernyataan direhitung | meleset: {total_meleset} | "
          f"tidak dapat diputuskan: {ditelaah}")
    if total_meleset:
        print("PUTUSAN: ADA YANG MELESET - perbaiki sebelum diserahkan ke Auditor")
        return 1
    if ditelaah:
        print(f"PUTUSAN: BERSIH, tetapi {ditelaah} ruas perlu ditelaah manusia; "
              f"jangan dilaporkan sebagai sudah diuji semuanya")
        return 0
    print("PUTUSAN: BERSIH")
    return 0


if __name__ == "__main__":
    sys.exit(main())
