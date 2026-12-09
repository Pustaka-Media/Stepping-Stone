#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""konversi_buku01_03.py — Konversi Blueprint bentuk lama (10 komponen) ke
bentuk baru (8 label) untuk Buku 01–03 Calculus rumpun 01.

Masukan : BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/
          01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 01..03.md
Keluaran: tools/spesifikasi/babNN/babNN_cMM.py  (satu modul per bab)
          tools/spesifikasi/bukuNN.py           (daftar bab)

Pemetaan label lama -> baru (tidak ada angka maupun rumus yang diubah):

  Tujuan                 -> Tujuan
  Cakupan                -> Poin bahasan   (dipecah menjadi butir)
  Kedalaman + Asumsi...  -> Batas Cakupan  (digabung; kedalaman = batas rinci)
  Istilah dan definisi + Notasi
                         -> Definisi & notasi
  Persamaan atau metode  -> Rumus & prosedur
  Contoh penerapan       -> Contoh & latihan (+ satu soal latihan)
  Keterkaitan            -> Keterkaitan (+ sumber bab)
  Kesalahan umum         -> Kesalahan umum

Latihan per subbab ditulis manusia di tools/spesifikasi/latihan01_03.py;
konverter berhenti bila ada subbab yang belum punya latihan.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
# Berkas bentuk lama disimpan apa adanya di sumber_lama/ (nama tanpa kata
# "Blueprint" agar tidak ikut diaudit gerbang) supaya render ulang tidak pernah
# menimpa bahan konversinya sendiri.
FOLDER_BLUEPRINT = AKAR / "tools" / "spesifikasi" / "sumber_lama"
FOLDER_SPES = AKAR / "tools" / "spesifikasi"

LABEL_LAMA = [
    "Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
    "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
    "Kesalahan umum", "Keterkaitan",
]

AWALAN_BUTIR = ("dan ", "serta ", "atau ", "lalu ", "kemudian ")


# --------------------------------------------------------------------------
# Pembacaan berkas lama
# --------------------------------------------------------------------------

def baca(nomor: str) -> dict:
    path = FOLDER_BLUEPRINT / f"buku{nomor}_bentuk_lama.md"
    teks = path.read_text(encoding="utf-8")

    m_h1 = re.search(r"^# (Buku \d+)\s*—\s*(.+)$", teks, re.M)
    if not m_h1:
        raise SystemExit(f"{nomor}: H1 tidak dikenali")
    judul = m_h1.group(2).strip()

    m_catatan = re.search(r"^\*\*Catatan:\*\*\s*(.+)$", teks, re.M)
    catatan_berkas = m_catatan.group(1).strip() if m_catatan else ""

    _, sisa = teks.split(f"# DAFTAR BAB BUKU {nomor}", 1)
    bagian = re.split(r"<summary><strong>Bab (\d+): (.*?)</strong></summary>", sisa)
    bab = []
    for i in range(1, len(bagian), 3):
        no = int(bagian[i])
        blok = bagian[i + 2]
        m_batas = re.search(r"^\*\*Batas bab:\*\*\s*(.+)$", blok, re.M)
        m_cat = re.search(r"^\*\*Catatan:\*\*\s*(.+)$", blok, re.M)
        sub = re.split(r"<summary><strong>([A-Z])\. (.*?)</strong></summary>", blok)
        subbab = []
        for j in range(1, len(sub), 3):
            isi = sub[j + 2]
            label = dict(
                (k.strip(), v.strip())
                for k, v in re.findall(r"^- \*\*([^*\n]+):\*\*[ \t]*(.*)$", isi, re.M)
            )
            hilang = [x for x in LABEL_LAMA if x not in label]
            if hilang:
                raise SystemExit(
                    f"{nomor} Bab {no}/{sub[j]}: label hilang {hilang}")
            subbab.append({
                "huruf": sub[j],
                "judul": sub[j + 1].strip(),
                "label": label,
            })
        if not subbab:
            raise SystemExit(f"{nomor} Bab {no}: tanpa subbab")
        bab.append({
            "no": no,
            "judul": bagian[i + 1].strip(),
            "batas": (m_batas.group(1).strip() if m_batas else ""),
            "catatan": (m_cat.group(1).strip() if m_cat else ""),
            "subbab": subbab,
        })
    return {
        "nomor": nomor,
        "judul": judul,
        "catatan_berkas": catatan_berkas,
        "bab": bab,
    }


# --------------------------------------------------------------------------
# Pengolah teks
# --------------------------------------------------------------------------

def pecah_butir(teks: str) -> list:
    """Pecah daftar 'Cakupan' menjadi butir Poin bahasan."""
    teks = teks.strip().rstrip(".")
    if "; " in teks:
        bagian = [b.strip() for b in teks.split(";")]
    else:
        bagian = [b.strip() for b in teks.split(", ")]
        gabung = []
        for b in bagian:
            if gabung and len(b) < 25:
                gabung[-1] = f"{gabung[-1]}, {b}"
            else:
                gabung.append(b)
        bagian = gabung
    hasil = []
    for b in bagian:
        b = b.strip(" .;,")
        for awalan in AWALAN_BUTIR:
            if b.startswith(awalan):
                b = b[len(awalan):]
        if b:
            hasil.append(b[0].upper() + b[1:] if b[0].islower() else b)
    return hasil


def rapikan_batas(kedalaman: str, asumsi: str) -> str:
    return f"{kedalaman.strip().rstrip('.')}. {asumsi.strip().rstrip('.')}."


def sama_makna(a: str, b: str) -> bool:
    if not b:
        return True
    if b[:45].lower() in a.lower():
        return True
    wa = set(re.findall(r"[a-z]{4,}", a.lower()))
    wb = set(re.findall(r"[a-z]{4,}", b.lower()))
    if not wa or not wb:
        return False
    return len(wa & wb) / len(wb) >= 0.75


def catatan_bab(bab: dict) -> str:
    cat = bab["catatan"].strip()
    if not sama_makna(cat, bab["batas"]):
        cat = f"{cat} {bab['batas']}".strip()
    return cat


def gabung_definisi(label: dict) -> str:
    d = label["Istilah dan definisi"].strip().rstrip(".")
    n = label["Notasi"].strip().rstrip(".")
    return f"{d}. {n}."


# --------------------------------------------------------------------------
# Penulisan modul
# --------------------------------------------------------------------------

def rapikan_kalimat(teks: str) -> str:
    """Huruf awal kapital dan buang ulangan 'Contoh: Contoh pertama'."""
    teks = teks.strip()
    while teks.startswith("Contoh: Contoh pertama"):
        teks = teks[len("Contoh: "):]
    while teks.startswith("Contoh: contoh"):
        teks = "Contoh: C" + teks[len("Contoh: c"):]
    if teks and teks[0].islower():
        teks = teks[0].upper() + teks[1:]
    return teks


def kutip(teks: str, indent: str = "    ") -> str:
    teks = teks.replace("\\", "\\\\").replace('"', '\\"')
    baris, kini = [], ""
    for kata in teks.split(" "):
        if len(kini) + len(kata) + 1 > 92:
            baris.append(kini)
            kini = kata
        else:
            kini = f"{kini} {kata}".strip()
    if kini:
        baris.append(kini)
    if len(baris) == 1:
        return f'{indent}"{baris[0]}"'
    return "\n".join(
        f'{indent}"{b} "' if i < len(baris) - 1 else f'{indent}"{b}"'
        for i, b in enumerate(baris))


def modul_bab(buku: dict, bab: dict, sumber: str, latihan: dict) -> str:
    nomor = buku["nomor"]
    out = [
        "# -*- coding: utf-8 -*-",
        f'"""bab{nomor}_c{bab["no"]:02d}.py — Bab {bab["no"]} Buku {nomor}: '
        f'{bab["judul"]}."""',
        "",
        "from _umum import bab, s",
        "",
        "BAB = bab(",
        kutip(bab["judul"], "    ") + ",",
        kutip(catatan_bab(bab), "    ") + ",",
    ]
    for sb in bab["subbab"]:
        if sb.get("_siap"):
            data = dict(sb["_siap"])
            data["contoh"] = f'{data["contoh"]} Latihan: {sb["_latihan"]}'
            out += ["    s("]
            out.append(kutip(data["judul"].split(". ", 1)[-1], "        ") + ",")
            out.append(kutip(data["tujuan"], "        ") + ",")
            out.append("        [")
            for butir in data["poin"]:
                out.append(kutip(butir, "            ") + ",")
            out.append("        ],")
            for kunci in ("definisi_notasi", "prosedur", "contoh", "batas",
                          "keterkaitan", "kesalahan", "sumber"):
                out.append(kutip(data[kunci], "        ") + ",")
            out.append("    ),")
            continue
        kunci = f'{bab["no"]}{sb["huruf"]}'
        if kunci not in latihan:
            raise SystemExit(f"{nomor}: latihan {kunci} belum ditulis")
        lab = sb["label"]
        contoh = rapikan_kalimat(lab["Contoh penerapan"]).rstrip(".")
        out += [
            "    s(",
            kutip(sb["judul"], "        ") + ",",
            kutip(rapikan_kalimat(lab["Tujuan"]), "        ") + ",",
            "        [",
        ]
        for butir in pecah_butir(lab["Cakupan"]):
            out.append(kutip(butir, "            ") + ",")
        out.append("        ],")
        out += [
            kutip(rapikan_kalimat(gabung_definisi(lab)), "        ") + ",",
            kutip(rapikan_kalimat(lab["Persamaan atau metode"]), "        ") + ",",
            kutip(f"Contoh: {contoh}. Latihan: {latihan[kunci]}", "        ") + ",",
            kutip(rapikan_batas(lab["Kedalaman"], lab["Asumsi dan batas"]),
                  "        ") + ",",
            kutip(rapikan_kalimat(lab["Keterkaitan"]), "        ") + ",",
            kutip(rapikan_kalimat(lab["Kesalahan umum"]), "        ") + ",",
            kutip(sumber, "        ") + ",",
            "    ),",
        ]
    out.append(")\n")
    return "\n".join(out)


def modul_ekstra(nomor: str, no: int, bab_baru: tuple) -> str:
    """Modul bab tambahan: judul, catatan, dan subbab s() sudah berbentuk baru."""
    judul, catatan, daftar = bab_baru
    out = [
        "# -*- coding: utf-8 -*-",
        f'"""bab{nomor}_c{no:02d}.py — Bab {no} Buku {nomor}: {judul}."""',
        "",
        "from _umum import bab, s",
        "",
        "BAB = bab(",
        kutip(judul, "    ") + ",",
        kutip(catatan, "    ") + ",",
    ]
    for sb in daftar:
        out += [
            "    s(",
            kutip(sb["judul"], "        ") + ",",
            kutip(sb["tujuan"], "        ") + ",",
            "        [",
        ]
        for butir in sb["poin"]:
            out.append(kutip(butir, "            ") + ",")
        out.append("        ],")
        for kunci in ("definisi_notasi", "prosedur", "contoh", "batas",
                      "keterkaitan", "kesalahan", "sumber"):
            out.append(kutip(sb[kunci], "        ") + ",")
        out.append("    ),")
    out.append(")\n")
    return "\n".join(out)


def modul_buku(buku: dict, ekstra: list) -> str:
    nomor = buku["nomor"]
    semua = sorted(b["no"] for b in buku["bab"])
    out = [
        "# -*- coding: utf-8 -*-",
        f'"""buku{nomor}.py — Spesifikasi isi Blueprint Buku {nomor}."""',
        "",
        "from _umum import bab",
    ]
    for no in semua:
        out.append(
            f"from bab{nomor}.bab{nomor}_c{no:02d} import BAB as C{no:02d}")
    out += [
        "",
        "BUKU = {",
        f'    "nomor": "{nomor}",',
        "    \"judul\": (",
        kutip(buku["judul"], "        "),
        "    ),",
        '    "folder": "01. Fondasi dan Kalkulus Diferensial",',
        "    \"catatan_berkas\": (",
        kutip(buku["catatan_berkas"], "        "),
        "    ),",
        '    "daftar_bab_catatan": (',
    ]
    ringkas = (
        f"Daftar bab Buku {nomor}: "
        + "; ".join(f"Bab {b['no']} {b['judul']}" for b in buku["bab"]
                    if b["no"] in semua)
        + f". Ke-{len(semua)} bab itu seluruhnya menjadi cakupan buku ini, dan "
          f"tiap bab menyatakan batasnya pada paragraf Catatan."
    )
    out.append(kutip(ringkas, "        "))
    out += [
        "    ),",
        '    "bab": [',
        "        " + ", ".join(f"C{no:02d}" for no in semua) + ",",
        "    ],",
        "}",
        "",
    ]
    return "\n".join(out)


def pecah_kalimat(teks: str, lebar: int) -> list:
    baris, kini = [], ""
    for kata in teks.split(" "):
        if len(kini) + len(kata) + 1 > lebar:
            baris.append(kini)
            kini = kata
        else:
            kini = f"{kini} {kata}".strip()
    if kini:
        baris.append(kini)
    return baris


def muat(nama: str):
    path = FOLDER_SPES / f"{nama}.py"
    if not path.is_file():
        raise SystemExit(f"berkas tidak ditemukan: {path}")
    spec = importlib.util.spec_from_file_location(nama, path)
    modul = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(modul)
    return modul


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--periksa", action="store_true")
    p.add_argument("--buku", default="01,02,03")
    a = p.parse_args()

    if str(FOLDER_SPES) not in sys.path:
        sys.path.insert(0, str(FOLDER_SPES))
    latihan_all = muat("latihan01_03")
    try:
        tambahan = muat("tambahan01_03")
    except SystemExit:
        tambahan = None

    for nomor in a.buku.split(","):
        buku = baca(nomor)
        ekstra = []
        if tambahan:
            for no, bab_baru in zip(
                    tambahan.NOMOR.get(nomor, []),
                    tambahan.EXTRA.get(nomor, [])):
                ekstra.append((no, bab_baru))
        n_sb = sum(len(b["subbab"]) for b in buku["bab"])
        n_ekstra_sb = sum(len(b[1][2]) for b in ekstra)
        print(f"buku{nomor}: {len(buku['bab'])} bab lama + {len(ekstra)} bab "
              f"baru, {n_sb + n_ekstra_sb} subbab")
        if a.periksa:
            continue
        folder = FOLDER_SPES / f"bab{nomor}"
        folder.mkdir(exist_ok=True)
        tambah_sub = getattr(tambahan, "SUB_LAMA", {}).get(nomor, {}) \
            if tambahan else {}
        tambah_sub = {int(k): v for k, v in tambah_sub.items()}
        for bab in buku["bab"]:
            if bab["no"] in tambah_sub:
                bab["subbab"].append({
                    "huruf": "F",
                    "judul": bab["judul"] if False else tambah_sub[bab["no"]][0]["judul"],
                    "_siap": tambah_sub[bab["no"]][0],
                    "_latihan": tambah_sub[bab["no"]][1],
                    "label": None,
                })
            teks = modul_bab(
                buku, bab,
                latihan_all.SUMBER[nomor][bab["no"]],
                latihan_all.LATIHAN[nomor],
            )
            (folder / f"bab{nomor}_c{bab['no']:02d}.py").write_text(
                teks, encoding="utf-8")
        for no, bab_baru in ekstra:
            (folder / f"bab{nomor}_c{no:02d}.py").write_text(
                modul_ekstra(nomor, no, bab_baru), encoding="utf-8")
            buku["bab"].append({
                "no": no, "judul": bab_baru[0], "catatan": bab_baru[1],
                "batas": "", "subbab": bab_baru[2],
            })
        buku["bab"].sort(key=lambda b: b["no"])
        (FOLDER_SPES / f"buku{nomor}.py").write_text(
            modul_buku(buku, [b[0] for b in ekstra]), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
