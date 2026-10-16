#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""suntik_b04.py - menggabungkan seluruh b04_brief_*.py ke dalam calc_b4.json.

Dipakai: python3 suntik_b02.py

Berkas ini juga membangun ulang `gabung_1234.json` (Buku 01 + Buku 02 + Buku 03) supaya
uji duplikasi kalimat Brief, uji keunikan Catatan bab, dan uji keunikan Catatan subbab
dijalankan `validate.py` atas ketiga buku sekaligus. Ketiga buku itu berada dalam satu
kluster dan satu katalog Calculus, dan `validate.py` menguji ketiga hal tersebut pada
seluruh isi satu berkas spec, jadi menggabungkan ketiganya adalah uji yang paling dekat
dengan keadaan katalog yang sebenarnya.

BEDA DARI suntik.py (versi Buku 03):
1.  Spec tujuan `calc_b4.json`, nomor buku yang dituntut 2, sumber `b04_brief_*.py`.
2.  Pengaman `PENDING_INDEKS_DARI_AUDITOR` diganti pengaman yang menuntut berkas
    `INDEKS_B04_RANCANGAN_EKSEKUTOR.md` masih memuat penanda
    `MENUNGGU PENGESAHAN AUDITOR`. Strukturnya memang rancangan Executor sendiri, jadi
    penanda itu tidak boleh hilang diam-diam dari berkas indeksnya.
3.  Berkas gabungan yang dibangun memuat tiga buku, bukan dua.

Skrip ini hanya menulis field `brief` dan field `catatan` tidak pernah disentuh,
sehingga Catatan yang sudah dipasang oleh bangun_catatan_bab.py atau
bangun_catatan_subbab.py tetap utuh sesudah suntikan.
"""
import glob
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(HERE, "calc_b4.json")
B1 = os.path.join(HERE, "calc_b1.json")
B2 = os.path.join(HERE, "calc_b2.json")
B3 = os.path.join(HERE, "calc_b3.json")
GABUNG = os.path.join(HERE, "gabung_1234.json")
INDEKS = os.path.join(HERE, "INDEKS_B04_RANCANGAN_EKSEKUTOR.md")
PENANDA = "MENUNGGU PENGESAHAN AUDITOR"


def muat(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.BRIEF


def main():
    if not os.path.exists(SPEC):
        raise SystemExit(f"spec tidak ada: {SPEC}")
    spec = json.load(open(SPEC, encoding="utf-8"))
    buku = spec["books"][0]
    assert buku["number"] == 4, "buku pertama pada spec harus Buku 04"

    if not os.path.exists(INDEKS):
        raise SystemExit(f"berkas indeks tidak ada: {INDEKS}")
    if PENANDA not in open(INDEKS, encoding="utf-8").read():
        raise SystemExit(f"SUNTIKAN DITOLAK - penanda {PENANDA!r} hilang dari berkas indeks; "
                         "status rancangan Executor wajib tetap terbaca")

    sumber = sorted(glob.glob(os.path.join(HERE, "b04_brief_*.py")))
    if not sumber:
        raise SystemExit("tidak ada berkas b04_brief_*.py")
    terisi = 0
    for path in sumber:
        brief = muat(path)
        for nb, sub_map in brief.items():
            bab = next((c for c in buku["bab"] if c["number"] == nb), None)
            if bab is None:
                raise SystemExit(f"bab {nb} tidak ada di spec")
            for huruf, field in sub_map.items():
                idx = ord(huruf) - 65
                if idx >= len(bab["subbab"]):
                    raise SystemExit(f"subbab {huruf} tidak ada di bab {nb}")
                sub = bab["subbab"][idx]
                for label, nilai in field.items():
                    if label not in sub["brief"]:
                        raise SystemExit(f"label tak dikenal: {label} di {nb}{huruf}")
                    if "\n" in nilai:
                        raise SystemExit(f"{nb}{huruf} [{label}] lebih dari satu baris")
                    sub["brief"][label] = nilai
                    terisi += 1
    json.dump(spec, open(SPEC, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    kosong = sum(1 for c in buku["bab"] for s in c["subbab"]
                 for v in s["brief"].values() if not v.strip())
    total = sum(len(s["brief"]) for c in buku["bab"] for s in c["subbab"])
    bab_lengkap = sorted({nb for path in sumber for nb in muat(path)})
    print(f"sumber: {len(sumber)} berkas | field ditulis: {terisi}")
    print(f"bab yang sudah digarap: {bab_lengkap}")
    print(f"field terisi: {total - kosong} dari {total} | masih kosong: {kosong}")

    if os.path.exists(B1) and os.path.exists(B2) and os.path.exists(B3):
        b1 = json.load(open(B1, encoding="utf-8"))["books"][0]
        b2 = json.load(open(B2, encoding="utf-8"))["books"][0]
        b3 = json.load(open(B3, encoding="utf-8"))["books"][0]
        json.dump({"file_title": "Calculus", "books": [b1, b2, b3, buku]},
                  open(GABUNG, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("gabung_1234.json diperbarui (Buku 01 + Buku 02 + Buku 03 + Buku 04)")
    else:
        print("PERINGATAN: satu dari calc_b1/b2/b3.json tidak ada; "
              "gabung_1234.json tidak dibangun ulang")


if __name__ == "__main__":
    main()
