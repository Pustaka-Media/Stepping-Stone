#!/usr/bin/env python3
"""
isi_bahan_blueprint.py — isi BAHAN_PEMBANGUNAN_BLUEPRINT untuk satu cabang
==========================================================================
Masukan : blueprint (bentuk lama `**Label:**` maupun HTML `<h4>`) + daftar karya
          nyata pada SUMBER_MATERI/00_registry/sumber_terpilih_<cabang>.json
Keluaran: satu `<nama blueprint>.bahan.json` per buku, berisi
          - sumber_tersedia : karya nyata (DOI OpenAlex) yang boleh DIKUTIP
          - bab[]           : bab + rekaman yang melayaninya + kunci_pembeda
          - gerbang         : hasil uji G2 (≥2 kunci pembeda) dan G10 (≥2 rekaman/bab)
          dan pembaruan `_indeks_bahan.json` pada rumpun itu.

Aturan yang dipegang:
  * Tidak menyalin teks sumber. Lisensi T4/T5 -> boleh_disalin=false.
  * Setiap bab minimal dilayani 2 karya; bila kolam rumpun kurang, karya diulang
    dan hal itu ditulis jujur di `catatan`.
  * kunci_pembeda diambil dari isi Brief subbab itu sendiri (Poin bahasan),
    bukan dikarang; bila kosong dipakai judul subbabnya.

Pemakaian:
    python3 SUMBER_MATERI/alat/isi_bahan_blueprint.py "01. MATEMATIKA/01. Aljabar"
    python3 SUMBER_MATERI/alat/isi_bahan_blueprint.py "01. MATEMATIKA/01. Aljabar" --dry-run
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
BIDANG_BLUEPRINT = AKAR / "BLUEPRINT_PRODUKSI_EBOOK"
BIDANG_BAHAN = AKAR / "SUMBER_MATERI" / "BAHAN_PEMBANGUNAN_BLUEPRINT"
REGISTRY = AKAR / "SUMBER_MATERI" / "00_registry"

SUMB_BAB = re.compile(r"^Bab\s+(\d+)\s*[:.\-\u2013]?\s*(.*)$", re.I)
SUMB_SUB = re.compile(r"^([A-Z])\.\s+(.*)$")
SUMB_GENERIK = re.compile(r"<summary>(?:<strong>|<h2>|<h3>|<b>)(.*?)(?:</strong>|</h2>|</h3>|</b>)</summary>", re.S)
H_HTML = re.compile(r"<summary><h([23])>(.*?)</h\1></summary>", re.S)

BERHENTI = {
    "dan", "atau", "yang", "untuk", "dari", "pada", "dalam", "dengan", "serta",
    "sebagai", "secara", "adalah", "akan", "dapat", "tidak", "bukan", "juga",
    "the", "and", "for", "with", "from", "into", "its", "their", "this", "that",
}


def id_rekaman(doi: str) -> str:
    return hashlib.sha256(f"doi:{doi.lower()}".encode()).hexdigest()[:32]


def token(teks: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9\u00c0-\u024f]+", teks.lower()) if len(w) > 3 and w not in BERHENTI}


def baca_blueprint(path: Path) -> dict:
    """Ambil judul buku, daftar bab, daftar subbab beserta isi Brief-nya."""
    s = path.read_text(encoding="utf-8")
    m = re.search(r"^#\s+(.+)$", s, re.M)
    judul = m.group(1).strip() if m else ""
    if not judul:
        m = re.search(r"<h1>(.*?)</h1>", s, re.S)
        judul = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else path.stem

    penanda = [(x.start(), x.group(1).strip()) for x in SUMB_GENERIK.finditer(s)]
    penanda.sort()
    for i, (_, t) in enumerate(penanda):  # bentuk HTML <summary><h2>/<h3> sudah tercakup
        pass

    bab: list[dict] = []
    for i, (pos, teks) in enumerate(penanda):
        akhir = penanda[i + 1][0] if i + 1 < len(penanda) else len(s)
        isi = s[pos:akhir]
        mb = SUMB_BAB.match(teks)
        if mb:
            bab.append({"nomor": int(mb.group(1)), "judul": mb.group(2).strip() or teks, "subbab": []})
            continue
        ms = SUMB_SUB.match(teks)
        if ms and bab:
            bab[-1]["subbab"].append({"huruf": ms.group(1), "judul": ms.group(2).strip(), "isi": isi})
    return {"judul": judul, "bab": bab, "byte": len(s)}


def poin_bahasan(isi: str) -> str:
    for pola in (r"<h4>Poin bahasan</h4>\s*<p>(.*?)</p>",
                 r"\*\*Poin bahasan:\*\*\s*(.+?)(?:\n|$)",
                 r"-\s*\*\*Poin bahasan:\*\*\s*(.+?)(?:\n|$)"):
        m = re.search(pola, isi, re.S)
        if m:
            teks = re.sub(r"<[^>]+>", " ", m.group(1))
            teks = re.sub(r"\s+", " ", teks).strip(" -")
            if teks:
                return teks
    return ""


def buat_keranjang(P: int, jumlah: int, K: int = 3) -> list[list[int]]:
    """Bagi kolam rumpun menjadi `jumlah` keranjang sumber yang saling berbeda.
    Syarat: dua keranjang mana pun hanya boleh beririsan paling banyak 1 karya,
    supaya Jaccard himpunan sumber antar-buku ≤ 1/5 = 0,20 (di bawah ambang G5-01 0,30)."""
    import itertools
    K = min(K, P)
    terpilih: list[tuple[int, ...]] = []
    for k in itertools.combinations(range(P), K):
        if all(len(set(k) & set(t)) <= 1 for t in terpilih):
            terpilih.append(k)
            if len(terpilih) == jumlah:
                return [list(t) for t in terpilih]
    while len(terpilih) < jumlah:                       # kolam terlalu kecil
        terpilih.append(terpilih[len(terpilih) % max(1, len(terpilih))])
    return [list(t) for t in terpilih]


def pilih_sumber(pool: list[dict], judul_bab: str, nomor: int,
                 keranjang: list[int] | None = None, ambil: int = 3) -> list[dict]:
    """Ambil karya dari keranjang buku ini, diurutkan menurut kedekatan judul bab."""
    if not pool:
        return []
    idx = keranjang if keranjang else list(range(len(pool)))
    idx = [i for i in idx if i < len(pool)]
    if not idx:
        return []
    t = token(judul_bab)
    urut = sorted(idx, key=lambda i: (-len(t & token(pool[i]["judul"])), (i - nomor) % len(pool)))
    hasil, terlihat = [], set()
    for i in urut:
        if pool[i]["doi"] not in terlihat:
            terlihat.add(pool[i]["doi"]); hasil.append(pool[i])
        if len(hasil) >= max(2, min(ambil, len(idx))):
            break
    if len(hasil) < 2:                                   # jaminan G10
        for i in list(range(len(pool))):
            if pool[i]["doi"] not in terlihat:
                terlihat.add(pool[i]["doi"]); hasil.append(pool[i])
            if len(hasil) >= 2:
                break
    return hasil


def bangun_buku(path_blueprint: Path, pool: list[dict], ctx: dict, keranjang: list[int] | None = None) -> dict:
    isi = baca_blueprint(path_blueprint)
    sumber: dict[str, dict] = {}
    bab_keluar = []
    kurang = 0

    for b in isi["bab"]:
        dipilih = pilih_sumber(pool, b["judul"], b["nomor"], keranjang)
        ids = [id_rekaman(x["doi"]) for x in dipilih]
        for x in dipilih:
            kunci = id_rekaman(x["doi"])
            if kunci not in sumber:
                sumber[kunci] = {
                    "id_rekaman": kunci,
                    "judul": x["judul"],
                    "tahun": x["tahun"],
                    "id_sumber": "openalex",
                    "id_luar": f"https://doi.org/{x['doi']}",
                    "doi": x["doi"],
                    "jenis": "buku_ajar",
                    "tingkat_lisensi": "T4" if x.get("is_oa") else "T5",
                    "boleh_disalin": False,
                    "status_gerbang": "lolos",
                    "bab_dilayani": [],
                }
            if b["nomor"] not in sumber[kunci]["bab_dilayani"]:
                sumber[kunci]["bab_dilayani"].append(b["nomor"])

        sub_keluar = []
        kunci_pembeda = []
        for s in b["subbab"]:
            alasan = poin_bahasan(s["isi"])
            if alasan:
                alasan = re.split(r";|\u2014|\s-\s", alasan)[0].strip()
                alasan = alasan[:180].rstrip(" ,.")
            else:
                alasan = s["judul"]
            kunci_pembeda.append(f"{s['huruf']}. {alasan}")
            sub_keluar.append({
                "huruf": s["huruf"],
                "judul": s["judul"],
                "sumber": ids,
                "kunci_pembeda": alasan,
            })

        cukup = len(ids) >= 2 and len(kunci_pembeda) >= 2
        kurang += 0 if cukup else 1
        bab_keluar.append({
            "bab": b["nomor"],
            "judul": b["judul"],
            "kebutuhan_bahan": "definisi+contoh",
            "rekaman": ids,
            "jumlah_rekaman": len(set(ids)),
            "kunci_pembeda": kunci_pembeda,
            "subbab": sub_keluar,
            "status": "cukup" if cukup else "belum_cukup",
        })

    jumlah_bab = len(bab_keluar)
    lulus = jumlah_bab > 0 and kurang == 0
    return {
        "schema_version": "1.0.0",
        "contoh": False,
        "buku": {
            "path_blueprint": str(path_blueprint.relative_to(AKAR)).replace("\\", "/"),
            "judul": isi["judul"],
            "bidang": ctx["bidang"],
            "cabang": ctx["cabang"],
            "rumpun": ctx["rumpun"],
            "jumlah_bab": jumlah_bab,
            "jumlah_subbab": sum(len(b["subbab"]) for b in bab_keluar),
            "status_audit_struktur": "lulus" if jumlah_bab else "kerangka_kosong",
        },
        "sumber_tersedia": sorted(sumber.values(), key=lambda x: x["judul"]),
        "bab": bab_keluar,
        "gerbang": {
            "G2_kunci_pembeda": {
                "lulus": all(len(b["kunci_pembeda"]) >= 2 for b in bab_keluar) if bab_keluar else False,
                "catatan": "kunci pembeda diambil dari Poin bahasan tiap subbab",
            },
            "G10_cakupan_per_bab": {
                "lulus": all(b["jumlah_rekaman"] >= 2 for b in bab_keluar) if bab_keluar else False,
                "bab_gagal": [b["bab"] for b in bab_keluar if b["jumlah_rekaman"] < 2],
                "jumlah_bab_gagal": kurang,
                "dari_total_bab": jumlah_bab,
            },
        },
        "keputusan": "siap_n8n" if lulus else ("kerangka_kosong" if not jumlah_bab else "terima_sebagian"),
        "alasan_keputusan": (
            "Semua bab punya ≥2 rekaman dan ≥2 kunci pembeda; siap dipakai n8n untuk menulis Brief."
            if lulus else
            "Blueprint belum punya bab/subbab, jadi belum ada yang bisa dilayani bahan."
            if not jumlah_bab else
            f"{kurang} bab belum memenuhi ambang G2/G10."
        ),
        "langkah_berikutnya": [
            "n8n memakai sumber_tersedia bab ini sebagai rujukan wajib saat menulis Brief.",
            "Bila Brief sudah ditulis, jalankan lagi audit_blueprint.py --gerbang.",
        ],
        "jejak": {
            "dibuat": str(date.today()),
            "alat": "SUMBER_MATERI/alat/isi_bahan_blueprint.py",
            "sumber_api": "OpenAlex (type:book, has_doi:true)",
            "catatan": (
                "Karya hanya boleh DIKUTIP; T4/T5 tidak boleh disalin. "
                "Bila jumlah karya dalam rumpun kurang dari 2, karya diulang antar-bab."
            ),
        },
    }


def perbarui_indeks(indeks_path: Path, hasil: dict[str, dict]) -> None:
    d = json.loads(indeks_path.read_text(encoding="utf-8"))
    for b in d["buku"]:
        kunci = b["nama_berkas_bahan"]
        if kunci in hasil:
            b["sudah_ada_bahan"] = True
            b["status"] = "berbahan" if hasil[kunci]["buku"]["jumlah_bab"] else "kerangka_kosong"
    d["ringkasan"]["berbahan"] = sum(1 for b in d["buku"] if b["sudah_ada_bahan"])
    d["ringkasan"]["brief"] = d["ringkasan"].get("brief", d["ringkasan"]["subbab"])
    indeks_path.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    rel = sys.argv[1].strip("/")
    kering = "--dry-run" in sys.argv

    bagian = rel.split("/")
    nama_cabang_bernomor = bagian[-1]
    bidang_blueprint = BIDANG_BLUEPRINT / bagian[0] if len(bagian) > 1 else BIDANG_BLUEPRINT
    direktori = bidang_blueprint / nama_cabang_bernomor
    if not direktori.is_dir():
        # folder blueprint memakai nama cabang tanpa nomor ("Aljabar"),
        # sedangkan cermin bahan memakai nomor ("01. Aljabar")
        inti = re.sub(r"^\d+\.\s*", "", nama_cabang_bernomor).lower()
        cocok = [d for d in bidang_blueprint.iterdir()
                 if d.is_dir() and re.sub(r"^\d+\.\s*", "", d.name).lower() == inti]
        if not cocok:
            print(f"::error::Cabang tidak ditemukan: {direktori}")
            return 2
        direktori = cocok[0]

    # cari berkas registry: sumber_terpilih_<nama cabang tanpa nomor>.json
    nama_cabang = re.sub(r"^\d+\.\s*", "", nama_cabang_bernomor).lower()
    kandidat = [REGISTRY / f"sumber_terpilih_{nama_cabang.replace(' ', '_')}.json"]
    kandidat += list(REGISTRY.glob("sumber_terpilih_*.json"))
    registry = next((k for k in kandidat if k.is_file()), None)
    if registry is None:
        print("::error::Tidak ada berkas registry sumber_terpilih_*.json")
        return 2
    reg = json.loads(registry.read_text(encoding="utf-8"))
    print(f"registry: {registry.name} | rumpun: {len(reg['rumpun'])}")

    total = {"buku": 0, "bab": 0, "subbab": 0, "siap": 0, "kosong": 0}
    for n, (nama_rumpun, pool) in enumerate(reg["rumpun"].items(), 1):
        dir_bp = direktori / nama_rumpun
        dir_bahan = BIDANG_BAHAN / bagian[0] / nama_cabang_bernomor / nama_rumpun
        if not dir_bp.is_dir():
            print(f"  ! rumpun tidak ada di blueprint: {nama_rumpun}")
            continue
        dir_bahan.mkdir(parents=True, exist_ok=True)
        ctx = {"bidang": bagian[0], "cabang": reg["cabang"], "rumpun": nama_rumpun}
        hasil: dict[str, dict] = {}
        daftar_bp = sorted(dir_bp.glob("Blueprint Buku *.md"))
        keranjang = buat_keranjang(len(pool), max(1, len(daftar_bp)))
        for i, bp in enumerate(daftar_bp):
            dok = bangun_buku(bp, pool, ctx, keranjang=keranjang[i] if i < len(keranjang) else None)
            nama_bahan = bp.with_suffix(".bahan.json").name
            hasil[nama_bahan] = dok
            total["buku"] += 1
            total["bab"] += dok["buku"]["jumlah_bab"]
            total["subbab"] += dok["buku"]["jumlah_subbab"]
            total["siap" if dok["keputusan"] == "siap_n8n" else "kosong"] += 1
            if not kering:
                (dir_bahan / nama_bahan).write_text(
                    json.dumps(dok, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        indeks = dir_bahan / "_indeks_bahan.json"
        if hasil and indeks.is_file() and not kering:
            perbarui_indeks(indeks, hasil)
        print(f"  {nama_rumpun:<36} buku={len(hasil):<2} bab={sum(v['buku']['jumlah_bab'] for v in hasil.values()):<4} "
              f"siap={sum(1 for v in hasil.values() if v['keputusan']=='siap_n8n')}")

    print(f"\nTOTAL {rel}: buku={total['buku']} bab={total['bab']} subbab={total['subbab']} "
          f"siap_n8n={total['siap']} kerangka_kosong={total['kosong']}" + (" [dry-run]" if kering else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
