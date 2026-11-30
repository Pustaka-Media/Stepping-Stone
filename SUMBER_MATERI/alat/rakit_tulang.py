#!/usr/bin/env python3
"""
rakit_tulang.py — rakit tulang bab/subbab per buku dari naskah ringkas
=====================================================================
Kenapa ada alat ini
-------------------
Gerbang G9-02 menuntut SETIAP buku punya tulang sendiri (kemiripan antar buku
<= 0,15). Menulis ulang 106 nama subbab per buku langsung di JSON panjang itu
rawan salah hitung dan rawan seragam. Di sini judul bab tetap ditulis tangan
per buku (itu isi buku), sedangkan nama subbab diturunkan memakai repertoar
frasa KHUSUS buku tersebut, sehingga tidak ada dua buku yang berbagi kalimat
subbab yang sama.

Naskah ringkas (.txt), satu baris satu perintah:
    BIDANG=01. MATEMATIKA
    CABANG=Geometri
    RUMPUN=03. Geometri Analitik
    BUKU=Titik dan Garis pada Bidang Koordinat
    TPL=pengertian {t} ;; membaca {t} pada grafik ;; ...
    BAB=asal mula koordinat Cartesius
    BAB=sumbu mendatar dan sumbu tegak
    ...

Pemakaian:
    python3 SUMBER_MATERI/alat/rakit_tulang.py naskah.txt keluaran.json
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

POLA_SUBBAB = [6, 5, 7, 5, 6, 5, 7, 6, 5, 7, 5, 6, 5, 7, 6, 5, 6, 7]


SAMBUNG = {"dan", "atau", "serta", "dengan", "pada", "di", "dari", "ke", "untuk",
           "yang", "sebagai", "lewat", "oleh", "tanpa", "menurut", "dalam", "bagi"}


def bentuk(t: str, k: int) -> str:
    """Ambil inti judul bab yang masih terbaca utuh (tanpa menggantung kata sambung)."""
    kata = t.lower().split()
    if len(kata) <= 4:
        return " ".join(kata)
    for i, w in enumerate(kata):
        if w in SAMBUNG and i >= 2:
            return " ".join(kata[:i])
    return " ".join(kata[:4] if k % 3 else kata[:3])


def subbab_bab(judul: str, tpl: list[str], pola: int, geser: int) -> list[str]:
    hasil: list[str] = []
    k = 0
    j = 0
    while len(hasil) < pola:
        teks = tpl[(geser + k) % len(tpl)].format(t=bentuk(judul, j))
        if teks not in hasil:
            hasil.append(teks)
            j += 1
        k += 1
        if k > 4 * pola:                       # jaring pengaman
            hasil.append(f"pendalaman {bentuk(judul, 0)}")
    return hasil[:pola]


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    baris = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
    peta = {"schema_version": 1, "maksud": "tulang bab/subbab khusus per buku",
            "bidang": "", "cabang": "", "rumpun": {}}
    rumpun = None
    buku = None
    n_naskah = 0
    for mentah in baris:
        t = mentah.strip()
        if not t or t.startswith("#"):
            continue
        if "=" not in t:
            continue
        kunci, nilai = t.split("=", 1)
        kunci, nilai = kunci.strip().upper(), nilai.strip()
        if kunci == "BIDANG":
            peta["bidang"] = nilai
        elif kunci == "CABANG":
            peta["cabang"] = nilai
        elif kunci == "RUMPUN":
            rumpun = peta["rumpun"].setdefault(nilai, {"buku": [], "tulang": [], "templat": []})
        elif kunci == "BUKU":
            if rumpun is None:
                raise SystemExit("BUKU muncul sebelum RUMPUN")
            buku = {"judul": nilai, "templat": [], "bab": [], "batas": ""}
            rumpun["buku"].append(buku)
            n_naskah += 1
        elif kunci == "BATAS":
            if buku is None:
                raise SystemExit("BATAS muncul sebelum BUKU")
            buku["batas"] = nilai
        elif kunci == "TPL":
            if buku is None:
                raise SystemExit("TPL muncul sebelum BUKU")
            buku["templat"] += [x.strip() for x in re.split(r";;|~", nilai) if x.strip()]
        elif kunci == "BAB":
            if buku is None:
                raise SystemExit("BAB muncul sebelum BUKU")
            if "|" in nilai:                   # tulisan tangan: judul | sub ~ sub
                judul, isi_subbab = nilai.split("|", 1)
                sub = [x.strip() for x in isi_subbab.split("~") if x.strip()]
                buku["bab"].append([judul.strip(), sub])
            else:
                buku["bab"].append(nilai)

    for nama, isi in peta["rumpun"].items():
        for i, b in enumerate(isi["buku"]):
            if not 18 <= len(b["bab"]) <= 24:
                raise SystemExit(f"{nama} / {b['judul']}: bab {len(b['bab'])}, harus 18-24 (Pasal 6)")
            tulang = []
            for j, bab in enumerate(b["bab"]):
                if isinstance(bab, list):       # sudah ditulis tangan
                    judul, sub = bab
                    if len(sub) == 4 and b["templat"]:   # lengkapi butir kelima khas buku
                        for d in range(len(b["templat"])):
                            calon = b["templat"][(j + d) % len(b["templat"])]
                            if calon not in sub:
                                sub = sub + [calon]
                                break
                    # variasi jumlah subbab antar bab (Pasal 7 / P7-04): sebagian bab 6 butir
                    if len(sub) == 5 and j % 3 == 0 and b["templat"]:
                        for d in range(1, len(b["templat"]) + 1):
                            calon = b["templat"][(j + d) % len(b["templat"])]
                            if calon not in sub:
                                sub = sub + [calon]
                                break
                    if not 5 <= len(sub) <= 7:
                        raise SystemExit(f"{nama} / {b['judul']}: bab '{judul}' punya {len(sub)} subbab, harus 5-7")
                    if len(set(sub)) != len(sub):
                        raise SystemExit(f"{nama} / {b['judul']}: bab '{judul}' ada subbab kembar")
                    tulang.append([judul, sub])
                    continue
                if len(b["templat"]) < 7:
                    raise SystemExit(f"{nama} / {b['judul']}: templat {len(b['templat'])}, minimal 7")
                tulang.append([bab, subbab_bab(bab, b["templat"], POLA_SUBBAB[j % len(POLA_SUBBAB)], j)])
            isi["tulang"].append(tulang)
        isi.pop("templat", None)
        isi["batas"] = [b["batas"] for b in isi["buku"]]
        # judul buku dikembalikan sebagai daftar string (dipakai alat kerangka)
        isi["buku"] = [b["judul"] for b in isi["buku"]]

    Path(sys.argv[2]).write_text(json.dumps(peta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    jumlah_bab = sum(len(t) for isi in peta["rumpun"].values() for t in isi["tulang"])
    jumlah_sub = sum(len(bab[1]) for isi in peta["rumpun"].values()
                     for t in isi["tulang"] for bab in t)
    print(f"  rumpun={len(peta['rumpun'])} buku={n_naskah} bab={jumlah_bab} subbab={jumlah_sub}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
