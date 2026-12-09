#!/usr/bin/env python3
"""bangun_blueprint.py — Penyusun berkas Blueprint dari spesifikasi isi.

Alat ini TIDAK menulis isi. Ia hanya merangkai spesifikasi yang ditulis
manusia (berkas di tools/spesifikasi/) menjadi bentuk wajib
PANDUAN_PEMBAGUNAN_BLUEPRINT: HTML, Bab=<h2>, Subbab=<h3>, Label=<h4>,
di dalam <details>.

Pemakaian:
    python3 tools/bangun_blueprint.py buku04          # tulis satu berkas
    python3 tools/bangun_blueprint.py --semua         # tulis semua spesifikasi
    python3 tools/bangun_blueprint.py buku04 --periksa # bandingkan tanpa menulis
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
FOLDER_SPES = AKAR / "tools" / "spesifikasi"
FOLDER_TARGET = AKAR / "BLUEPRINT_PRODUKSI_EBOOK" / "01. MATEMATIKA" / "Calculus"

LABEL = [
    ("Tujuan", "tujuan"),
    ("Poin bahasan", "poin"),
    ("Definisi &amp; notasi", "definisi_notasi"),
    ("Rumus &amp; prosedur", "prosedur"),
    ("Contoh &amp; latihan", "contoh"),
    ("Batas Cakupan", "batas"),
    ("Keterkaitan", "keterkaitan"),
    ("Kesalahan umum", "kesalahan"),
]


def esc(teks: str) -> str:
    """Escape ampersand telanjang agar markup tetap sah."""
    return teks.replace("&amp;", "&").replace("&", "&amp;")


def muat(nama_modul: str) -> dict:
    berkas = FOLDER_SPES / f"{nama_modul}.py"
    if not berkas.is_file():
        raise SystemExit(f"Spesifikasi tidak ditemukan: {berkas}")
    # _umum.py harus dapat diimpor oleh modul spesifikasi mana pun.
    if str(FOLDER_SPES) not in sys.path:
        sys.path.insert(0, str(FOLDER_SPES))
    if str(FOLDER_SPES.parent) not in sys.path:
        sys.path.insert(0, str(FOLDER_SPES.parent))
    spec = importlib.util.spec_from_file_location(nama_modul, berkas)
    modul = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(modul)
    return modul.BUKU


def render(buku: dict) -> str:
    baris: list[str] = []
    tulis = baris.append

    tulis(f"<h1>{esc(buku['judul'])}</h1>")
    tulis("")
    tulis(f"<p><strong>Catatan:</strong> {esc(buku['catatan_berkas'])}</p>")
    tulis("")
    tulis(f"<h2>Daftar Bab Buku {buku['nomor']}</h2>")
    tulis("")
    tulis(f"<p><strong>Batas Cakupan:</strong> {esc(buku['daftar_bab_catatan'])}</p>")
    tulis("")

    jumlah_bab = len(buku["bab"])
    for no, bab in enumerate(buku["bab"], start=1):
        subbab = bab["subbab"]
        huruf_akhir = chr(64 + len(subbab))
        tulis("<details>")
        tulis(f"<summary><h2>Bab {no}: {esc(bab['judul'])}</h2></summary>")
        tulis("")
        if bab.get("batas"):
            tulis(f"<p><strong>Batas bab:</strong> {esc(bab['batas'])}</p>")
            tulis("")
        tulis(f"<p><strong>Catatan:</strong> {esc(bab['catatan'])}</p>")
        tulis("")
        for pos, sb in enumerate(subbab):
            huruf = chr(65 + pos)
            tulis("  <details>")
            tulis(f"  <summary><h3>{huruf}. {esc(sb['judul'])}</h3></summary>")
            tulis("")
            tulis("  <p><strong>Brief:</strong></p>")
            tulis("")
            for nama_label, kunci in LABEL:
                isi = sb.get(kunci, "")
                # Label ke-8 (Kesalahan umum) opsional: dilewati bila tidak diisi.
                if kunci == "kesalahan" and not isi:
                    continue
                if kunci == "poin":
                    tulis(f"  <h4>{nama_label}</h4>")
                    tulis("  <ul>")
                    for butir in isi:
                        tulis(f"    <li>{esc(butir)}</li>")
                    tulis("  </ul>")
                else:
                    tulis(f"  <h4>{nama_label}</h4>")
                    tulis(f"  <p>{esc(isi)}</p>")
            tulis("")
            tulis("  </details>")
            tulis("")
        tulis(f"</details>{'' if no == jumlah_bab else chr(10)}")
    return "\n".join(baris).rstrip() + "\n"


def periksa(sb: dict, kode: str) -> list[str]:
    """Kewajaran isi: setiap label wajib terisi, tanpa kalimat pengisi."""
    masalah = []
    for nama, kunci in LABEL:
        if kunci == "kesalahan":
            continue  # label opsional
        isi = sb.get(kunci)
        if not isi:
            masalah.append(f"{kode}: label '{nama}' kosong")
        elif isinstance(isi, list) and len(isi) < 2:
            masalah.append(f"{kode}: 'Poin bahasan' kurang dari dua butir")
        elif isinstance(isi, str) and len(isi.strip()) < 40:
            masalah.append(f"{kode}: label '{nama}' terlalu pendek")
    if "sumber" not in sb:
        masalah.append(f"{kode}: tanpa penanda sumber")
    return masalah


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("modul", nargs="?")
    p.add_argument("--semua", action="store_true")
    p.add_argument("--periksa", action="store_true", help="hanya bandingkan, jangan menulis")
    a = p.parse_args()

    if a.semua:
        modul = sorted(f.stem for f in FOLDER_SPES.glob("buku*.py"))
    elif a.modul:
        modul = [a.modul]
    else:
        p.error("sebutkan nama modul atau --semua")
        return 2

    total_masalah = 0
    for nama in modul:
        mentah = muat(nama)
        buku = {
            "nomor": mentah["nomor"],
            "judul": mentah["judul"],
            "folder": mentah["folder"],
            "catatan_berkas": mentah["catatan_berkas"],
            "daftar_bab_catatan": mentah["daftar_bab_catatan"],
            "bab": [
                {"judul": x[0], "catatan": x[1],
                 "batas": (x[2] if len(x) == 4 else ""),
                 "subbab": x[-1]}
                for x in mentah["bab"]
            ],
        }
        masalah = []
        for no, bab in enumerate(buku["bab"], start=1):
            for pos, sb in enumerate(bab["subbab"]):
                kode = f"Bab {no}/{chr(65 + pos)}"
                masalah += periksa(sb, kode)
                # Penanda sumber disatukan pada Keterkaitan.
                if "sumber" in sb and not sb["keterkaitan"].rstrip().endswith("."):
                    sb["keterkaitan"] = sb["keterkaitan"].rstrip() + "."
                sb["keterkaitan"] = f"{sb['keterkaitan']} Sumber: {sb.get('sumber', '')}"
        total_masalah += len(masalah)
        for m in masalah:
            print("MASALAH", m)

        teks = render(buku)
        target = FOLDER_TARGET / buku["folder"] / f"Blueprint Buku {buku['nomor']}.md"
        lama = target.read_text(encoding="utf-8") if target.is_file() else ""
        n_bab = len(buku["bab"])
        n_sb = sum(len(b["subbab"]) for b in buku["bab"])
        print(
            f"{nama}: {n_bab} bab, {n_sb} subbab, {len(teks.encode('utf-8'))} bita "
            f"-> {target.relative_to(AKAR)}"
            f"{' (tetap)' if teks == lama else ' (berubah)'}"
        )
        if not a.periksa:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(teks, encoding="utf-8")
    return 1 if total_masalah else 0


if __name__ == "__main__":
    sys.exit(main())
