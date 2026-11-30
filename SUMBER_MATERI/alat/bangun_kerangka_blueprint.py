#!/usr/bin/env python3
"""
bangun_kerangka_blueprint.py — susun kerangka blueprint dari peta kurikulum
==========================================================================
Kerangka = bentuk dan tulang saja, TANPA Brief. Isinya:
  <h1> judul buku
  <h2> Daftar Bab Buku NN
  <details><summary><h2>Bab N: ...</h2></summary>      (18-24 bab)
    <details><summary><h3>A. ...</h3></summary>        (5-7 subbab, bervariasi)

Brief sengaja belum ditulis: Brief harus lahir dari bahan yang sudah ada di
BAHAN_PEMBANGUNAN_BLUEPRINT, bukan dikarang di sini. Selama Brief kosong,
audit akan menandai P8-01 — itu memang status "kerangka", bukan berkas jadi.

Pemakaian:
    python3 SUMBER_MATERI/alat/bangun_kerangka_blueprint.py \\
        "SUMBER_MATERI/00_registry/kurikulum_aritmatika_a.json" [--dry-run]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
BLUEPRINT = AKAR / "BLUEPRINT_PRODUKSI_EBOOK"

# jumlah subbab per bab dibuat bervariasi (Aturan 2 + pemeriksa P7-04)
POLA_SUBBAB = [6, 5, 7, 5, 6, 5, 7, 6, 5, 7, 5, 6, 5, 7, 6, 5, 6, 7, 5, 6, 7, 5, 6, 5]
HURUF = "ABCDEFG"


def lengkapi_subbab(sub: list[str], target: int, judul_bab: str) -> list[str]:
    """Cukupkan subbab sampai `target` tanpa mengulang topik yang sama."""
    hasil = list(dict.fromkeys(sub))
    inti = hasil[0] if hasil else judul_bab
    tambahan = [
        f"penerapan {inti} pada soal sehari-hari",
        f"pemeriksaan hasil pekerjaan tentang {inti}",
        f"penyusunan soal sendiri tentang {inti}",
    ]
    i = 0
    while len(hasil) < target and i < len(tambahan):
        if tambahan[i] not in hasil:
            hasil.append(tambahan[i])
        i += 1
    return hasil[:target]


def susun(jumlah_bab: int) -> list[int]:
    return [POLA_SUBBAB[i % len(POLA_SUBBAB)] for i in range(jumlah_bab)]


def rapi(teks: str) -> str:
    """Huruf awal kapital, sisanya apa adanya (istilah tetap terbaca)."""
    teks = teks.strip()
    return teks[:1].upper() + teks[1:] if teks else teks


def bangun(dasar: Path, nomor: int, judul: str, bab: list, pola: list[int],
           batas: str = "") -> str:
    baris = [f"<h1>{rapi(judul)}</h1>", "", f"<h2>Daftar Bab Buku {nomor:02d}</h2>", ""]
    if batas:
        baris += [f"<p><strong>Batas Cakupan:</strong> {batas}</p>", ""]
    for i, (judul_bab, subbab) in enumerate(bab):
        judul_bab = rapi(judul_bab)
        subbab = [rapi(x) for x in subbab]
        target = len(subbab) if 5 <= len(subbab) <= 7 else pola[i]
        sub = lengkapi_subbab(subbab, target, judul_bab)
        asli = [rapi(x) for x in subbab]
        kecil = lambda x: (x[:1].lower() + x[1:]) if x else x
        catatan = (
            f"Inti bab ini: {kecil(judul_bab)}. "
            f"Subbab {HURUF[0]}-{HURUF[len(sub) - 1]} menyusun dari {kecil(asli[0])} "
            f"sampai {kecil(asli[-1])}."
        )
        baris += [
            "<details>",
            f"<summary><h2>Bab {i + 1}: {judul_bab}</h2></summary>",
            "",
            f"<p><strong>Catatan:</strong> {catatan}</p>",
            "",
        ]
        for j, s in enumerate(sub):
            baris += [
                "<details>",
                f"<summary><h3>{HURUF[j]}. {s}</h3></summary>",
                "",
                "</details>",
                "",
            ]
        baris += ["</details>", ""]
    return "\n".join(baris)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    peta_path = Path(sys.argv[1])
    kering = "--dry-run" in sys.argv
    peta = json.loads(peta_path.read_text(encoding="utf-8"))
    dasar = BLUEPRINT / peta["bidang"] / peta["cabang"]
    if not dasar.is_dir():                      # folder blueprint tanpa nomor cabang
        inti = re.sub(r"^\d+\.\s*", "", peta["cabang"]).lower()
        cocok = [d for d in (BLUEPRINT / peta["bidang"]).iterdir()
                 if d.is_dir() and re.sub(r"^\d+\.\s*", "", d.name).lower() == inti]
        if not cocok:
            print(f"::error::Cabang tidak ditemukan: {dasar}")
            return 2
        dasar = cocok[0]

    total = {"rumpun": 0, "buku": 0, "bab": 0, "subbab": 0}
    for nama_rumpun, isi in peta["rumpun"].items():
        dir_rumpun = dasar / nama_rumpun
        if not dir_rumpun.is_dir():
            print(f"  ! rumpun tidak ada: {nama_rumpun}")
            continue
        total["rumpun"] += 1
        buku = isi["buku"]
        bab_rumpun = isi.get("bab")
        spesifik = isi.get("tulang")          # tulang khusus per buku (opsional)
        daftar_batas = isi.get("batas") or []  # catatan batas cakupan per buku (opsional)
        berkas = sorted(dir_rumpun.glob("Blueprint Buku *.md"))
        if len(buku) != len(berkas):
            print(f"  ! {nama_rumpun}: judul buku di peta {len(buku)} vs berkas {len(berkas)}")
        n_bab = n_sub = 0
        kembar = "tulang khusus" if spesifik else "tulang rumpun"
        for i, f in enumerate(berkas):
            mb = re.search(r"Buku\s+(\d+)", f.stem)
            nomor = int(mb.group(1)) if mb else i + 1
            judul = buku[i] if i < len(buku) else f.stem
            bab = (spesifik[i] if spesifik and i < len(spesifik) else bab_rumpun)
            if not bab:
                print(f"  ! {f.name}: tidak ada tulang bab")
                continue
            batas = daftar_batas[i] if i < len(daftar_batas) else ""
            teks = bangun(dir_rumpun, nomor, judul, bab, susun(len(bab)), batas)
            n_bab += len(bab)
            n_sub += teks.count("<summary><h3>")
            total["buku"] += 1
            total["bab"] += len(bab)
            total["subbab"] += n_sub if False else teks.count("<summary><h3>")
            if not kering:
                f.write_text(teks, encoding="utf-8")
        print(f"  {nama_rumpun:<40} buku={len(berkas):<2} bab={n_bab:<4} subbab={n_sub:<5} ({kembar})")

    print(f"\nTOTAL: rumpun={total['rumpun']} buku={total['buku']} bab={total['bab']} "
          f"subbab={total['subbab']}" + (" [dry-run]" if kering else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
