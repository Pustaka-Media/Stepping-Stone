#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Membangun Catatan subbab untuk Buku 01, 02, dan 03 lalu memasangnya ke spec.

Sejak layout Operator 2026-10-16 setiap subbab membawa satu paragraf
`**Catatan:**` di bawah judulnya. Putusan Operator pada ronde 11 (2026-10-16)
mencabut putusan lama `kosong_dulu` menjadi `isi_semua`, sehingga 205 Catatan
subbab (120 milik Buku 01 dan 85 milik Buku 03) dibangun sekarang.

Bahannya bukan tulisan bebas. Setiap paragraf disusun dari dua label Brief milik
subbab yang bersangkutan, yaitu `Tujuan` dan `Cakupan`. Kedua label itu dipilih
setelah disurvei: `Kedalaman` TIDAK dipakai karena pada tujuh subbab ia memuat
rujukan (`Buku 35`, `Buku 03`, `Buku 03 Bab 4`, `Bab 2 buku ini`, `Buku 26`,
`Bab 12 buku ini`) yang bila tersalin ke Catatan akan menambah INFO, menggerus
kuota R1, atau bahkan menjadi ERROR karena merujuk dirinya sendiri.

Dua keluarga kalimat dipakai karena bahan kedua buku berbeda bentuk:

* Buku 01  - seluruh `Tujuan` diawali kata "Pembaca", jadi kalimatnya berdiri
             sendiri lalu diikuti satu kalimat tentang bahannya.
* Buku 03  - seluruh `Tujuan` diawali kata kerja (Menetapkan, Menguji, ...), jadi
             kalimatnya diberi subjek "Subbab ini", "Yang dikerjakan di sini",
             atau "Bagian ini" secara bergilir.

Empat ketentuan yang dijaga skrip ini dan harus tetap dijaga bila isinya diganti:

1.  TANPA RUJUKAN. Catatan subbab tidak boleh memuat `Bab N buku ini`,
    `Subbab X di bab ini`, maupun `Buku NN`, sehingga kuota R1 dan jumlah INFO
    berkas target tidak berubah sama sekali.
2.  UNIK LINTAS SPEC. `validate.py` menguji keunikan Catatan subbab pada seluruh
    daftar `books`, dan `gabung_13.json` memuat Buku 01 bersama Buku 03. Karena
    itu keunikan diuji sekaligus atas 205 paragraf, bukan per buku.
3.  ISI LAMA HARUS UTUH. Sesudah pemasangan, spec dibandingkan dengan keadaan
    sebelumnya setelah field `catatan` dibuang dari keduanya. Bila satu byte pun
    berbeda di luar `catatan`, skrip menolak menulis.
4.  TIDAK ADA TEMUAN BARU. Validasi dijalankan sebelum dan sesudah. Penulisan
    hanya dilakukan bila ERROR tidak bertambah, INFO tidak berubah, dan WARN
    Catatan subbab kosong menjadi nol.

Berkas target tidak pernah disentuh skrip ini. Target ditulis oleh perintah
`python3 -m blueprint_tools run`, bukan oleh Markdown tangan.

Pemakaian:
    python3 bangun_catatan_subbab.py             # membangun dan menulis spec
    python3 bangun_catatan_subbab.py --dry-run   # memeriksa tanpa menulis
    python3 bangun_catatan_subbab.py --contoh 6  # mencetak contoh paragraf
"""

from __future__ import annotations

import json
import os
import re
import sys
from copy import deepcopy

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))

TARGET = [("calc_b1.json", 1), ("calc_b2.json", 2), ("calc_b3.json", 3), ("calc_b4.json", 4)]

CJK = re.compile(r"[\u3000-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
RUJUK_BAB = re.compile(r"Bab\s+\d+\s+buku\s+ini", re.IGNORECASE)
RUJUK_SUB = re.compile(r"Subbab\s+[A-Z]\s+di\s+bab\s+ini", re.IGNORECASE)
RUJUK_BUKU = re.compile(r"Buku\s+\d+", re.IGNORECASE)
DESIMAL = re.compile(r"\d\s*[.,]\s*\d")
LARANGAN = ("\u2026", "...", "$", "\\", "](", "<b>", "<i>", "<br")
BANNED_SENTENCES = (
    "Jelaskan konsep dasar.",
    "Bahas materi secara lengkap.",
    "Berikan contoh yang relevan.",
    "Jelaskan penerapan dalam kehidupan sehari-hari.",
    "Uraikan teori dan rumus.",
    "Bahas kelebihan dan kekurangan.",
)
BANNED_PHRASES = ("Definisikan objek dan domain yang benar-benar digunakan",)


def bersihkan(teks: str) -> str:
    """Buang fragmen yang memuat angka bertitik desimal atau rujukan.

    `Cakupan` dipecah pada titik koma seperti `klausul()` pada rules.py, lalu
    fragmen yang bermasalah dibuang dan sisanya dirangkai kembali. Hanya dua
    field di seluruh kedua spec yang terkena, yaitu Cakupan Bab 17 Subbab A dan
    B milik Buku 01 yang menyebut nilai e.
    """
    bagian = [b.strip() for b in teks.split(";")]
    baik = [b for b in bagian
            if b and not DESIMAL.search(b) and not RUJUK_BUKU.search(b)
            and not RUJUK_BAB.search(b) and not RUJUK_SUB.search(b)]
    if not baik:
        return ""
    out = "; ".join(baik)
    for tanda in (".", ";", ","):
        while out.endswith(tanda):
            out = out[: -len(tanda)].rstrip()
    return out


def kecil(teks: str) -> str:
    return teks[:1].lower() + teks[1:] if teks else teks


def susun(tujuan: str, cakupan: str, giliran: int) -> str:
    """Satu paragraf Catatan subbab dari `Tujuan` dan `Cakupan`."""
    t = tujuan.strip()
    while t.endswith("."):
        t = t[:-1].rstrip()
    c = bersihkan(cakupan)
    if not t:
        return ""
    if not c:
        return f"Subbab ini {kecil(t)}."
    cl = kecil(c)
    if t.split()[0].lower() == "pembaca":
        pola = (
            f"{t}. Bahannya {cl}.",
            f"{t}. Adapun bahan yang digarapnya {cl}.",
            f"{t}. Yang digarap di sini {cl}.",
        )
    else:
        pola = (
            f"Subbab ini {kecil(t)}, dengan bahan {cl}.",
            f"Yang dikerjakan di sini adalah {kecil(t)}, dan bahan yang digarapnya {cl}.",
            f"Bagian ini {kecil(t)}, sedangkan bahan yang digarapnya {cl}.",
        )
    return pola[giliran % 3]


def periksa_teks(di: str, teks: str, galat: list) -> None:
    """Uji mandiri setiap paragraf, memakai aturan validate.py dan rules.py."""
    if not teks:
        galat.append(f"{di}: paragraf kosong")
        return
    if "\n" in teks:
        galat.append(f"{di}: memuat baris baru, Catatan harus satu baris")
    if len(teks.strip()) < 25:
        galat.append(f"{di}: terlalu pendek ({len(teks.strip())} < 25 karakter)")
    for frag in LARANGAN:
        if frag in teks:
            galat.append(f"{di}: memuat fragmen terlarang {frag!r}")
    if CJK.search(teks):
        galat.append(f"{di}: memuat karakter CJK")
    if DESIMAL.search(teks):
        galat.append(f"{di}: memuat angka bertitik desimal {DESIMAL.search(teks).group(0)!r}")
    if RUJUK_BAB.search(teks):
        galat.append(f"{di}: memuat rujukan 'Bab N buku ini' yang menggerus kuota R1")
    if RUJUK_SUB.search(teks):
        galat.append(f"{di}: memuat rujukan 'Subbab X di bab ini'")
    if RUJUK_BUKU.search(teks):
        galat.append(f"{di}: memuat rujukan lintas buku yang akan menambah INFO")
    if teks.strip() in BANNED_SENTENCES:
        galat.append(f"{di}: kalimat templat terlarang")
    for frasa in BANNED_PHRASES:
        if frasa in teks:
            galat.append(f"{di}: memuat frasa templat terlarang")


def tanpa_catatan(spec: dict) -> dict:
    s = deepcopy(spec)
    for buku in s.get("books", []):
        for bab in buku.get("bab", []):
            bab.pop("catatan", None)
            for sub in bab.get("subbab", []):
                sub.pop("catatan", None)
    return s


def ringkas(issues) -> tuple:
    from blueprint_tools import validate

    n_err = len(validate.errors(issues))
    n_warn = sum(1 for i in issues if i.level == validate.WARN)
    return n_err, n_warn, len(issues) - n_err - n_warn


def warn_catatan_sub(issues) -> int:
    return sum(1 for i in issues
               if "Subbab" in str(i) and "Catatan" in str(i) and "belum diisi" in str(i))


def error_catatan(issues) -> list:
    from blueprint_tools import validate

    return [i for i in issues
            if i.level == validate.ERROR and "Catatan" in str(i)]


def main() -> int:
    dry = "--dry-run" in sys.argv
    n_contoh = 0
    if "--contoh" in sys.argv:
        n_contoh = int(sys.argv[sys.argv.index("--contoh") + 1])
    sys.path.insert(0, TOOLS)
    from blueprint_tools.model import dump_spec, load_spec
    from blueprint_tools.validate import check_spec

    print("=" * 74)
    print("BANGUN CATATAN SUBBAB - BUKU 01, 02, 03, DAN 04" + ("  [DRY-RUN]" if dry else ""))
    print("=" * 74)

    # ---- Tahap 1: susun seluruh paragraf, lalu uji mandiri dan uji keunikan.
    naskah = {}          # nama spec -> {(nomor bab, indeks subbab): teks}
    galat = []
    kolam = {}           # teks -> [letak], diuji lintas kedua spec
    contoh = []
    for nama, nomor in TARGET:
        jalur = os.path.join(HERE, nama)
        if not os.path.exists(jalur):
            print(f"\n{nama}: DITOLAK, spec tidak ada")
            return 1
        bp = load_spec(jalur)
        buku = bp.books[0]
        if buku.number != nomor:
            print(f"\n{nama}: DITOLAK, nomor buku {buku.number} bukan {nomor}")
            return 1
        peta = {}
        for bab in buku.bab:
            for si, sub in enumerate(bab.subbab):
                t = (sub.brief.get("Tujuan") or "").strip()
                c = (sub.brief.get("Cakupan") or "").strip()
                if not t:
                    galat.append(f"{nama} Bab {bab.number} Subbab {chr(65 + si)}: "
                                 "label Tujuan kosong, bahan Catatan tidak ada")
                    continue
                teks = susun(t, c, bab.number + si)
                di = f"{nama} Bab {bab.number} Subbab {chr(65 + si)}"
                periksa_teks(di, teks, galat)
                peta[(bab.number, si)] = teks
                kolam.setdefault(teks, []).append(di)
                if len(contoh) < 400:
                    contoh.append((di, teks))
        naskah[nama] = peta

    for teks, letak in kolam.items():
        if len(letak) > 1:
            galat.append(f"Catatan subbab tidak unik ({len(letak)} kali): {', '.join(letak)}")

    if galat:
        print(f"\nDITOLAK, {len(galat)} galat pada naskah Catatan:")
        for g in galat[:25]:
            print("   -", g)
        if len(galat) > 25:
            print(f"   ... dan {len(galat) - 25} galat lainnya")
        return 1

    total = sum(len(p) for p in naskah.values())
    panjang = [len(t) for p in naskah.values() for t in p.values()]
    print(f"Uji mandiri naskah : {total} paragraf lolos, semuanya unik lintas kedua spec")
    print(f"Panjang paragraf   : min {min(panjang)}, maks {max(panjang)}, "
          f"rata-rata {sum(panjang) // len(panjang)} karakter")
    for nama, _ in TARGET:
        print(f"   {nama}: {len(naskah[nama])} Catatan subbab")

    if n_contoh:
        print(f"\nContoh {n_contoh} paragraf (dipetik berjarak tetap):")
        langkah = max(1, len(contoh) // n_contoh)
        for di, teks in contoh[::langkah][:n_contoh]:
            print(f"   [{di}]\n   {teks}\n")

    # ---- Tahap 2: pasang, uji keutuhan dan temuan, lalu tulis.
    n_tulis = n_lewat = 0
    for nama, nomor in TARGET:
        jalur = os.path.join(HERE, nama)
        asal = json.load(open(jalur, encoding="utf-8"))
        bp = load_spec(jalur)
        buku = bp.books[0]
        peta = naskah[nama]

        issues0 = check_spec(bp)
        e0, w0, i0 = ringkas(issues0)
        c0 = warn_catatan_sub(issues0)

        baru = sama = 0
        for bab in buku.bab:
            for si, sub in enumerate(bab.subbab):
                teks = peta.get((bab.number, si))
                if teks is None:
                    continue
                if (sub.catatan or "").strip() == teks.strip():
                    sama += 1
                    continue
                sub.catatan = teks
                baru += 1

        issues1 = check_spec(bp)
        e1, w1, i1 = ringkas(issues1)
        c1 = warn_catatan_sub(issues1)
        err_baru = error_catatan(issues1)

        uji_utuh = (tanpa_catatan(asal)
                    == tanpa_catatan(json.loads(_dump_ke_str(bp, dump_spec))))

        print(f"\n{nama} (Buku {nomor:02d}, {len(buku.bab)} bab, "
              f"{sum(len(c.subbab) for c in buku.bab)} subbab)")
        print(f"   Catatan subbab dipasang : {baru} baru, {sama} sudah cocok")
        print(f"   validasi sebelum        : {e0} ERROR, {w0} WARN, {i0} INFO "
              f"(WARN Catatan subbab kosong: {c0})")
        print(f"   validasi sesudah        : {e1} ERROR, {w1} WARN, {i1} INFO "
              f"(WARN Catatan subbab kosong: {c1})")
        print(f"   ERROR pada Catatan      : {len(err_baru)}")
        print(f"   isi lama utuh           : {'YA' if uji_utuh else 'TIDAK'}")

        if not uji_utuh:
            print("   DITOLAK: isi spec berubah di luar field catatan")
            return 1
        if err_baru or e1 > e0:
            print("   DITOLAK: ada ERROR baru sesudah pemasangan Catatan")
            for e in err_baru[:10]:
                print("      ", e)
            return 1
        if i1 != i0:
            print(f"   DITOLAK: INFO berubah dari {i0} menjadi {i1}")
            return 1
        if c1 != 0:
            print(f"   DITOLAK: masih ada {c1} WARN Catatan subbab kosong")
            return 1
        if baru == 0:
            n_lewat += 1
            print("   SUDAH TERPASANG: tidak ada yang ditulis")
            continue
        if dry:
            n_tulis += 1
            print("   DRY-RUN: spec tidak ditulis")
            continue
        dump_spec(bp, jalur)
        n_tulis += 1
        print(f"   DITULIS: {nama}")

    print("\n" + "=" * 74)
    print(f"spec ditulis / akan ditulis : {n_tulis}")
    print(f"spec sudah terpasang        : {n_lewat}")
    if dry:
        print("DRY-RUN: tidak ada berkas yang ditulis.")
    else:
        print("Sesudah skrip ini, jalankan suntik.py agar gabung_13.json ikut memuat")
        print("Catatan subbab, lalu validasi ulang ketiga spec sebelum `run`.")
    return 0


def _dump_ke_str(bp, dump_spec) -> str:
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "x.json")
        dump_spec(bp, p)
        return open(p, encoding="utf-8").read()


if __name__ == "__main__":
    sys.exit(main())
