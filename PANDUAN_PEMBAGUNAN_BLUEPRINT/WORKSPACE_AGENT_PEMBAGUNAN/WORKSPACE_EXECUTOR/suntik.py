# -*- coding: utf-8 -*-
"""suntik.py - menggabungkan seluruh b03_brief_*.py ke dalam calc_b3.json.

Dipakai: python3 suntik.py
Idempoten: field yang sudah terisi ditulis ulang dari sumber data, jadi sumber
kebenaran tetap berkas b03_brief_*.py dan bukan spec JSON.

Berkas ini juga membangun ulang gabung_13.json (Buku 01 + Buku 03) supaya uji
keunikan Q8h dan uji R3 dijalankan lintas buku, bukan hanya di dalam Buku 03.

PENGAMAN: suntikan menolak berjalan bila indeks bab masih memuat penanda
"PENDING_INDEKS_DARI_AUDITOR", yaitu fokus/capaian/batas atau judul subbab untuk
Bab 8-17 yang hilang bersama scratch dan belum dikirim ulang oleh Auditor.
"""
import glob
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(HERE, "calc_b3.json")
GABUNG = os.path.join(HERE, "gabung_13.json")
B1 = os.path.join(HERE, "calc_b1.json")
PENANDA = "PENDING_INDEKS_DARI_AUDITOR"


def muat(path):
    util = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(util)
    util.loader.exec_module(mod)
    return mod.BRIEF


def main():
    if not os.path.exists(SPEC):
        raise SystemExit(f"spec tidak ada: {SPEC}")
    spec = json.load(open(SPEC, encoding="utf-8"))
    buku = spec["books"][0]
    assert buku["number"] == 3, "buku pertama pada spec harus Buku 03"

    # Pengaman: jangan suntik bila indeks masih menunggu kiriman ulang Auditor.
    cacat = []
    for bab in buku["bab"]:
        for w in ("fokus", "capaian", "batas"):
            if PENANDA in bab.get(w, ""):
                cacat.append(f"Bab {bab['number']} {w}")
        for i, sub in enumerate(bab["subbab"]):
            if PENANDA in sub.get("title", ""):
                cacat.append(f"Bab {bab['number']} Subbab {chr(65 + i)} title")
    if cacat:
        raise SystemExit("SUNTIKAN DITOLAK - indeks belum lengkap: " + ", ".join(cacat[:12])
                         + (" ..." if len(cacat) > 12 else ""))

    sumber = sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py")))
    if not sumber:
        raise SystemExit("tidak ada berkas b03_brief_*.py")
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

    if os.path.exists(B1):
        b1 = json.load(open(B1, encoding="utf-8"))["books"][0]
        json.dump({"file_title": "Calculus", "books": [b1, buku]},
                  open(GABUNG, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("gabung_13.json diperbarui (Buku 01 + Buku 03)")
    else:
        print(f"PERINGATAN: {B1} tidak ada; gabung_13.json tidak dibangun ulang")


if __name__ == "__main__":
    main()
