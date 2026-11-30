#!/usr/bin/env python3
"""
audit_blueprint.py — Penjaga Gerbang Blueprint Stepping-Stone
=============================================================
Memeriksa file Blueprint Produksi Ebook terhadap aturan resmi
"Memori Induk Arena Agent AI" (Pasal 3A layout, Pasal 6, 7, 8, 10, 11).

Sifat robot ini: HANYA MEMERIKSA. Tidak pernah menulis atau mengubah
blueprint. Sesuai aturan Operator, penulisan tetap lewat
`python3 -m blueprint_tools run`.

Pemakaian:
    python3 audit_blueprint.py                       # audit seluruh folder blueprint
    python3 audit_blueprint.py "path/ke/Blueprint Buku 21.md"
    python3 audit_blueprint.py --changed-only        # hanya file yang berubah (dari git)
    python3 audit_blueprint.py --format json --out hasil.json
    python3 audit_blueprint.py --format md --out ringkasan.md

Kode keluar:
    0 = tidak ada pelanggaran ERROR (WARN tidak menghalangi merge)
    1 = ada pelanggaran ERROR  -> robot menolak merge
    2 = salah konfigurasi / folder tidak ditemukan
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------
# Aturan bawaan (boleh ditimpa lewat audit_rules.json)
# --------------------------------------------------------------------------

DEFAULT_RULES = {
    "root_blueprint": "BLUEPRINT_PRODUKSI_EBOOK",
    "bab_min": 18,
    "bab_max": 24,
    "subbab_min": 5,
    "subbab_max": 7,
    "min_byte_berkas": 1000,
    "label_wajib": [
        "Tujuan",
        "Poin bahasan",
        "Definisi & notasi",
        "Rumus & prosedur",
        "Contoh & latihan",
        "Batas Cakupan",
        "Keterkaitan",
    ],
    "label_opsional": "Kesalahan umum",
    "label_wajib_terisi": ["Tujuan", "Poin bahasan", "Batas Cakupan"],
    "label_alias": {
        "batas & asumsi": "batas cakupan",
        "batas dan asumsi": "batas cakupan",
        "asumsi & batas": "batas cakupan",
        "batas & ruang lingkup": "batas cakupan",
    },
    "format_lama_diizinkan": True,
    "cek_larangan": True,
    "panjang_shingle": 5,
    "ambang_kemiripan_brief_dalam_buku": 0.20,
    "ambang_kemiripan_antar_buku": 0.15,
    "ambang_tumpang_tindih_sumber": 0.30,
    "wajib_sumber_brief": True,
    "cek_judul_ganda_repo": True,
    "mode_tegas": False,
    "promosi_gerbang_tegas": ["B1-01", "G5-01", "G7-01", "G8-01", "G9-01", "G9-02", "P7-05"],
    "frasa_terlarang_blueprint": [
        "pada dasarnya",
        "secara umum dapat dikatakan",
        "sangat penting untuk dipahami",
        "mari kita jelajahi",
        "dalam dunia yang semakin",
        "tak dapat dipungkiri",
        "perlu diingat bahwa",
        "sebagai kesimpulan dapat dikatakan",
        "membuka wawasan",
        "menjadi kunci utama",
        "berperan penting dalam berbagai aspek",
        "seiring dengan perkembangan zaman",
        "tidak dapat dipisahkan dari",
        "merupakan hal yang esensial",
        "dapat disimpulkan bahwa secara garis besar",
    ],
    "frasa_brief_terlarang": [
        "jelaskan konsep dasar",
        "bahas materi secara lengkap",
        "berikan contoh yang relevan",
        "jelaskan penerapan dalam kehidupan sehari-hari",
        "uraikan teori dan rumus",
        "bahas kelebihan dan kekurangan",
    ],
    "wajib_variasi_bab_antar_buku": True,
    "wajib_variasi_subbab_dalam_buku": True,
    "aturan_tambahan": [],
}

POLA_H1 = re.compile(r"^#\s+(\S.*?)\s*$", re.M)
POLA_H2_BUKU = re.compile(r"^##\s+Daftar\s+Bab\s+Buku\s+(\d+)\s*$", re.M)
POLA_BAB = re.compile(
    r"<summary>\s*<strong>\s*Bab\s+(\d+)\s*[:.\-]\s*(.*?)\s*</strong>\s*</summary>",
    re.S | re.I,
)
POLA_SUBBAB = re.compile(
    r"<summary>\s*<strong>\s*([A-Z])\s*\.\s*(.*?)\s*</strong>\s*</summary>",
    re.S,
)
POLA_LABEL = re.compile(
    r"^[ \t]*[-*+]?[ \t]*\*\*([^*\n]{2,60}?):\*\*[ \t]*(.*)$", re.M
)
POLA_CATATAN = re.compile(r"\*\*Catatan:\*\*", re.I)
POLA_BRIEF = re.compile(r"\*\*Brief\s*:?\*\*|^\*\*Brief:\*\*", re.I | re.M)
POLA_NAMA_BERKAS = re.compile(r"Blueprint\s+Buku\s+(\d+)\.md$", re.I)

# --- bentuk baru: markup HTML (PANDUAN_PEMBAGUNAN_BLUEPRINT, Aturan 5 & 6) -----
POLA_H1_HTML = re.compile(r"^[ \t]*<h1[^>]*>\s*(.+?)\s*</h1>[ \t]*$", re.M | re.I)
POLA_H2_BUKU_HTML = re.compile(r"<h2[^>]*>\s*Daftar\s+Bab\s+Buku\s+(\d+)\s*</h2>", re.I)
POLA_BAB_HTML = re.compile(
    r"<summary>\s*<h2[^>]*>\s*Bab\s+(\d+)\s*[:.\-]\s*(.*?)\s*</h2>\s*</summary>", re.S | re.I
)
POLA_SUBBAB_HTML = re.compile(
    r"<summary>\s*<h3[^>]*>\s*([A-Z])\s*\.\s*(.*?)\s*</h3>\s*</summary>", re.S | re.I
)
POLA_LABEL_HTML = re.compile(r"<h4[^>]*>\s*([^<]{2,60}?)\s*</h4>(.*?)(?=<h4|\Z)", re.S | re.I)
POLA_CATATAN_HTML = re.compile(r"<strong>\s*Catatan\s*:?\s*</strong>", re.I)
POLA_BRIEF_MANA = re.compile(
    r"(\*\*Brief\s*:?\s*\*\*|<strong>\s*Brief\s*:?\s*</strong>)", re.I
)


def normal_label(text: str) -> str:
    """Samakan penulisan label: 'Definisi dan notasi' == 'Definisi &amp; notasi' == 'Definisi & notasi'."""
    t = html.unescape(text).strip().lower()
    t = t.replace(" dan ", " & ").replace(" and ", " & ")
    t = re.sub(r"[^a-z0-9&\s]", "", t)
    return re.sub(r"\s+", " ", t).strip()


KOSONG = {"", "-", "—", "–", "n/a", "na", "kosong", "tbd", "todo", "..."}


# --------------------------------------------------------------------------
# Struktur hasil
# --------------------------------------------------------------------------

@dataclass
class Temuan:
    tingkat: str          # "ERROR" atau "WARN"
    kode: str             # kode pendek, mis. P6-01
    pesan: str
    lokasi: str = ""      # Bab N / subbab A / baris


@dataclass
class HasilBerkas:
    path: str
    judul: str = ""
    nomor_berkas: str = ""
    nomor_h2: str = ""
    jumlah_bab: int = 0
    jumlah_subbab: int = 0
    jumlah_brief: int = 0
    ukuran: int = 0
    bab_detail: list = field(default_factory=list)   # [{nomor, judul, subbab}]
    temuan: list = field(default_factory=list)

    @property
    def error(self):
        return [t for t in self.temuan if t.tingkat == "ERROR"]

    @property
    def warn(self):
        return [t for t in self.temuan if t.tingkat == "WARN"]

    @property
    def lulus(self):
        return not self.error


# --------------------------------------------------------------------------
# Inti pemeriksaan satu berkas
# --------------------------------------------------------------------------

def audit_berkas(path: Path, rules: dict) -> HasilBerkas:
    mentah = path.read_text(encoding="utf-8", errors="replace")
    teks = html.unescape(mentah).replace("\xa0", " ")
    nama = path.name
    h = HasilBerkas(path=str(path), ukuran=len(mentah.encode("utf-8")))

    # Pada mode gerbang (--gerbang), sebagian peringatan dinaikkan menjadi
    # penolakan. Daftar kodenya ada di audit_rules.json -> promosi_gerbang_tegas.
    promosi = set(rules.get("promosi_gerbang_tegas", [])) if rules.get("mode_tegas") else set()

    def err(kode, pesan, lokasi=""):
        h.temuan.append(Temuan("ERROR", kode, pesan, lokasi))

    def warn(kode, pesan, lokasi=""):
        if kode in promosi:
            h.temuan.append(Temuan("ERROR", kode, pesan + " (gerbang tegas)", lokasi))
        else:
            h.temuan.append(Temuan("WARN", kode, pesan, lokasi))

    # --- identitas berkas -------------------------------------------------
    m = POLA_NAMA_BERKAS.search(nama)
    if m:
        h.nomor_berkas = m.group(1)
    else:
        err("P3A-01", f"Nama berkas '{nama}' tidak berpola 'Blueprint Buku NN.md'.")

    # --- H1 judul buku ----------------------------------------------------
    h1 = POLA_H1.findall(teks)
    if not h1:
        h1 = POLA_H1_HTML.findall(teks)
    if not h1:
        if re.search(r"<summary>\s*<h1>", teks, re.I):
            err("P3A-02", "Judul buku masih dibungkus <details><summary><h1> "
                          "(format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.")
        else:
            err("P3A-02", "Tidak ada H1 '# <judul buku>' di baris pertama.")
    else:
        h.judul = h1[0].strip()
        if len(h1) > 1:
            warn("P3A-03", f"Ada {len(h1)} H1; seharusnya hanya satu judul buku.")
        baris_berisi = [ln for ln in teks.splitlines() if ln.strip()]
        if baris_berisi and not (POLA_H1.match(baris_berisi[0]) or POLA_H1_HTML.match(baris_berisi[0])):
            warn("P3A-04", "Baris pertama bukan H1 judul buku.")

    # --- H2 Daftar Bab Buku NN -------------------------------------------
    h2 = POLA_H2_BUKU.findall(teks) or POLA_H2_BUKU_HTML.findall(teks)
    if not h2:
        err("P3A-05", "Tidak ada H2 'Daftar Bab Buku NN' — boleh '## Daftar Bab Buku NN' "
                      "atau '<h2>Daftar Bab Buku NN</h2>'.")
    else:
        h.nomor_h2 = h2[0]
        if len(h2) > 1:
            err("P3A-06", f"Ada {len(h2)} H2 'Daftar Bab Buku'; satu berkas = satu buku.")
        if h.nomor_berkas and h.nomor_h2 and h.nomor_berkas.lstrip("0") != h.nomor_h2.lstrip("0"):
            err("P3A-07", f"Nomor H2 ({h.nomor_h2}) tidak sama dengan nomor nama berkas ({h.nomor_berkas}).")

    # --- keseimbangan toggle ---------------------------------------------
    buka = len(re.findall(r"<details\b", teks))
    tutup = len(re.findall(r"</details>", teks))
    if buka != tutup:
        err("P11-01", f"Toggle tidak seimbang: <details> {buka} vs </details> {tutup}.")

    # --- ukuran / stub ----------------------------------------------------
    if h.ukuran < rules["min_byte_berkas"]:
        err("STUB", f"Berkas hanya {h.ukuran} byte (< {rules['min_byte_berkas']}). "
                    "Ini stub, bukan blueprint.")

    # --- daftar bab -------------------------------------------------------
    bab = sorted(
        list(POLA_BAB.finditer(teks)) + list(POLA_BAB_HTML.finditer(teks)),
        key=lambda m: m.start(),
    )
    h.jumlah_bab = len(bab)
    bentuk_baru = bool(POLA_BAB_HTML.search(teks))
    if h.jumlah_bab == 0:
        err("P6-01", "Tidak ada bab terdeteksi (pola '<summary><h2>Bab N: ...</h2></summary>' "
                     "atau bentuk lama '<summary><strong>Bab N: ...</strong></summary>').")
        return h
    if not bentuk_baru:
        warn("P7-05", "Berkas masih memakai bentuk lama '<summary><strong>'; bentuk wajib "
                      "sekarang <h2>/<h3>/<h4> sesuai Aturan 5-6.")

    nomor_bab = [int(b.group(1)) for b in bab]
    if nomor_bab != list(range(1, len(nomor_bab) + 1)):
        err("P6-02", f"Nomor bab tidak berurutan 1..{len(nomor_bab)}: {nomor_bab[:12]}"
                     f"{'...' if len(nomor_bab) > 12 else ''}")

    lo, hi = rules["bab_min"], rules["bab_max"]
    if not (lo <= h.jumlah_bab <= hi):
        err("P6-03", f"Jumlah bab {h.jumlah_bab}, di luar rentang {lo}–{hi} (Pasal 6).")

    jumlah_subbab_list = []
    label_subbab_terkumpul = []   # [(kode, {label: isi})] untuk cek kemiripan

    for idx, mb in enumerate(bab):
        no_bab = int(mb.group(1))
        judul_bab = re.sub(r"\s+", " ", mb.group(2)).strip()
        mulai = mb.start()
        selesai = bab[idx + 1].start() if idx + 1 < len(bab) else len(teks)
        blok = teks[mulai:selesai]
        label_bab = f"Bab {no_bab}"

        if "<" in judul_bab or ">" in judul_bab:
            err("P3A-08", "Judul bab mengandung tag; toggle rusak.", label_bab)

        # Catatan bab
        potong = blok[: blok.find("</details>")] if "</details>" in blok else blok
        n_catatan = len(POLA_CATATAN.findall(potong)) + len(POLA_CATATAN_HTML.findall(potong))
        if n_catatan == 0:
            err("P3A-09", "Bab tidak punya paragraf '**Catatan:**' tepat setelah judul bab.", label_bab)
        elif not _catatan_terisi(blok):
            warn("P3A-10", "Catatan bab kosong (masih '—' atau belum diisi).", label_bab)

        # Subbab
        subbab = sorted(
            list(POLA_SUBBAB.finditer(blok)) + list(POLA_SUBBAB_HTML.finditer(blok)),
            key=lambda m: m.start(),
        )
        jumlah_subbab_list.append(len(subbab))
        h.jumlah_subbab += len(subbab)
        h.bab_detail.append(
            {"nomor": no_bab, "judul": judul_bab, "subbab": len(subbab), "brief": 0}
        )

        if len(subbab) == 0:
            err("P7-01", "Bab tidak punya subbab.", label_bab)

        lo_s, hi_s = rules["subbab_min"], rules["subbab_max"]
        if subbab and not (lo_s <= len(subbab) <= hi_s):
            err("P7-02", f"{len(subbab)} subbab, di luar rentang {lo_s}–{hi_s} (Pasal 7).", label_bab)

        huruf = [s.group(1) for s in subbab]
        harap = [chr(65 + i) for i in range(len(huruf))]
        if huruf != harap:
            err("P7-03", f"Label subbab tidak berurutan A..{harap[-1] if harap else 'A'}: "
                         f"{''.join(huruf[:14])}", label_bab)

        for j, ms in enumerate(subbab):
            kode_sb = f"Bab {no_bab}/{ms.group(1)}"
            a = ms.start()
            b = subbab[j + 1].start() if j + 1 < len(subbab) else len(blok)
            blok_sb = blok[a:b]

            n_brief = len(POLA_BRIEF_MANA.findall(blok_sb))
            h.jumlah_brief += n_brief
            h.bab_detail[-1]["brief"] += n_brief

            if n_brief == 0:
                err("P8-01", "Subbab tanpa Brief.", kode_sb)
                continue
            if n_brief > 1:
                err("P8-02", f"Subbab punya {n_brief} Brief; harus tepat 1.", kode_sb)
                continue

            audit_brief(blok_sb, rules, kode_sb, err, warn)
            label_subbab_terkumpul.append((kode_sb, _label_subbab(blok_sb)))

    # variasi subbab dalam satu buku
    if rules["wajib_variasi_subbab_dalam_buku"] and len(jumlah_subbab_list) >= 3:
        if len(set(jumlah_subbab_list)) == 1:
            err("P7-04", f"Semua {len(jumlah_subbab_list)} bab berjumlah subbab sama "
                         f"({jumlah_subbab_list[0]}); Pasal 7 mewajibkan variasi.")

    # larangan dari PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md
    if rules.get("cek_larangan", True):
        cek_bentuk_html(teks, rules, err, warn)
        cek_frasa_generik(teks, rules, err, warn)
        cek_sumber_brief(label_subbab_terkumpul, rules, err, warn, path)
        cek_kemiripan_dalam_buku(label_subbab_terkumpul, rules, err, warn)
        cek_kemiripan_antar_buku(teks, path, h, rules, err, warn)
        cek_tumpang_tindih_sumber(path, rules, err, warn)

    # aturan tambahan dari audit_rules.json
    jalankan_aturan_tambahan(teks, rules, h, err, warn)

    return h


def _catatan_terisi(blok_bab: str) -> bool:
    m = re.search(r"\*\*Catatan:\*\*\s*(.+)", blok_bab, re.I)
    if not m:
        m = re.search(r"<strong>\s*Catatan\s*:?\s*</strong>\s*(.+)", blok_bab, re.I)
    if not m:
        return False
    isi = re.sub(r"<[^>]+>", " ", m.group(1)).strip()
    return isi.lower() not in KOSONG and len(isi) > 3


def audit_brief(blok_sb: str, rules: dict, kode_sb: str, err, warn):
    """Periksa label Brief: jumlah, urutan, kelengkapan isi, frasa terlarang."""
    m_brief = POLA_BRIEF_MANA.search(blok_sb)
    after = blok_sb[m_brief.end():] if m_brief else blok_sb

    # bentuk lama: '- **Label:** isi'  |  bentuk baru: '<h4>Label</h4><p>isi</p>'
    label = [(m.group(1).strip(), m.group(2).strip()) for m in POLA_LABEL.finditer(after)]
    label_html = [
        (m.group(1).strip(), re.sub(r"<[^>]+>", " ", m.group(2)).strip())
        for m in POLA_LABEL_HTML.finditer(after)
    ]
    if label_html:
        label = label_html

    alias = {normal_label(k): normal_label(v) for k, v in (rules.get("label_alias") or {}).items()}
    wajib = [normal_label(x) for x in rules["label_wajib"]]
    opsional = normal_label(rules.get("label_opsional") or "")
    mentah = [normal_label(l) for l, _ in label]
    ditemukan = [alias.get(d, d) for d in mentah]


    # Brief versi lama: daftar 10 komponen yang sudah DIHAPUS Pasal 8 (2026-10-18)
    lama = {"cakupan", "kedalaman", "istilah & definisi", "notasi",
            "persamaan atau metode", "contoh penerapan"}
    kena_lama = [d for d in mentah if d in lama]
    if kena_lama:
        err("P8-10", "Brief masih memakai daftar 10 komponen LAMA yang sudah dihapus Pasal 8 "
                     f"(ditemukan: {', '.join(sorted(set(kena_lama)))}). Ganti ke 7 label inti baru.", kode_sb)
        return

    # label wajib hilang
    hilang = [rules["label_wajib"][i] for i, w in enumerate(wajib) if w not in ditemukan]
    if hilang:
        err("P8-03", f"Label Brief hilang: {', '.join(hilang)}.", kode_sb)

    # label duplikat
    dup = [k for k, v in Counter(ditemukan).items() if v > 1]
    if dup:
        err("P8-04", f"Label Brief dobel: {', '.join(dup)}.", kode_sb)

    # label asing (bukan 7 wajib + 1 opsional)
    # 'Kesalahan umum' selalu dikenal walau pada berkas bentuk lama belum wajib.
    dikenal = set(wajib) | {normal_label("Kesalahan umum"), opsional}
    asing = [l for l, d in zip([x for x in label], ditemukan) if d not in dikenal]
    if asing:
        warn("P8-05", f"Label tak dikenal: {', '.join(a for a, _ in asing)}.", kode_sb)

    # urutan tetap
    urutan_aktual = [d for d in ditemukan if d in wajib]
    if not hilang and urutan_aktual != wajib:
        err("P8-06", "Urutan label Brief tidak sesuai Pasal 8.", kode_sb)

    # Kesalahan umum harus di akhir bila ada
    if opsional in ditemukan and ditemukan[-1] != opsional:
        warn("P8-07", "'Kesalahan umum' harus jadi label terakhir.", kode_sb)

    # isi wajib nyata
    peta = {}
    for nama, isi in label:
        kunci = normal_label(nama)
        peta.setdefault(alias.get(kunci, kunci), isi)
    for nama in rules["label_wajib_terisi"]:
        k = normal_label(nama)
        isi = peta.get(k, "")
        if isi.strip().lower() in KOSONG or len(isi.strip()) < 4:
            err("P8-08", f"Label '{nama}' wajib terisi nyata, bukan '—'.", kode_sb)

    # frasa Brief generik terlarang
    for nama, isi in label:
        bersih = re.sub(r"[\s*_.]+", " ", isi.lower()).strip(" .")
        for frasa in rules["frasa_brief_terlarang"]:
            if bersih == frasa or (len(bersih) < len(frasa) + 25 and frasa in bersih):
                err("P8-09", f"Brief generik di label '{nama}': \"{isi[:60]}\".", kode_sb)
                break


def jalankan_aturan_tambahan(teks: str, rules: dict, h: HasilBerkas, err, warn):
    """Aturan buatan Operator, didefinisikan di audit_rules.json -> aturan_tambahan."""
    for at in rules.get("aturan_tambahan", []):
        try:
            tipe = at["tipe"]
            pesan = at.get("pesan") or at.get("nama") or at["id"]
            tingkat = at.get("tingkat", "ERROR").upper()
            lapor = err if tingkat == "ERROR" else warn
            kode = f"OP-{at['id']}"

            if tipe == "larang_regex":
                m = re.search(at["pola"], teks, re.M | re.S)
                if m:
                    lapor(kode, f"{pesan} (ketemu: \"{m.group(0)[:60]}\")")
            elif tipe == "wajib_regex":
                if not re.search(at["pola"], teks, re.M | re.S):
                    lapor(kode, pesan)
            elif tipe == "larang_kata":
                for kata in at["kata"]:
                    if re.search(r"\b" + re.escape(kata) + r"\b", teks, re.I):
                        lapor(kode, f"{pesan} (kata: {kata})")
                        break
            elif tipe == "wajib_kata":
                kurang = [k for k in at["kata"] if not re.search(r"\b" + re.escape(k) + r"\b", teks, re.I)]
                if kurang:
                    lapor(kode, f"{pesan} (belum ada: {', '.join(kurang[:5])})")
            elif tipe == "min_kata":
                n = len(re.findall(r"\b\w+\b", teks))
                if n < int(at["nilai"]):
                    lapor(kode, f"{pesan} (baru {n} kata, minimal {at['nilai']})")
            else:
                warn(f"OP-{at.get('id','?')}", f"Tipe aturan tidak dikenal: {tipe}")
        except Exception as e:  # noqa: BLE001
            warn(f"OP-{at.get('id', '?')}", f"Aturan tambahan error: {e}")


# --------------------------------------------------------------------------
# Larangan: tumpang tindih, duplikat, generik
# (PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md, bagian Larangan)
# --------------------------------------------------------------------------

AKAR_NASKAH = Path("BLUEPRINT_PRODUKSI_EBOOK")
AKAR_BAHAN = Path("SUMBER_MATERI/BAHAN_PEMBANGUNAN_BLUEPRINT")
_CACHE_SHINGLE: dict = {}


def _norm_kata(teks: str) -> list:
    """Teks -> daftar kata kecil tanpa tag dan tanda baca."""
    t = re.sub(r"<[^>]+>", " ", teks).lower()
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    return t.split()


def _shingle(kata: list, n: int) -> set:
    if not kata:
        return set()
    if len(kata) <= n:
        return {tuple(kata)}
    return {tuple(kata[i:i + n]) for i in range(len(kata) - n + 1)}


def _jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def _label_subbab(blok_sb: str) -> dict:
    """{nama label ternormalisasi: isi} untuk satu subbab."""
    m_brief = POLA_BRIEF_MANA.search(blok_sb)
    after = blok_sb[m_brief.end():] if m_brief else blok_sb
    hasil = {}
    for m in POLA_LABEL.finditer(after):
        hasil.setdefault(normal_label(m.group(1)), re.sub(r"\s+", " ", m.group(2)).strip())
    for m in POLA_LABEL_HTML.finditer(after):
        isi = re.sub(r"<[^>]+>", " ", m.group(2))
        hasil.setdefault(normal_label(m.group(1)), re.sub(r"\s+", " ", isi).strip())
    return hasil


def _shingle_berkas(path: Path, n: int) -> set:
    """Shingle satu berkas, dengan singgahan supaya tidak dibaca berulang."""
    try:
        kunci = (str(path), os.path.getmtime(path), n)
    except OSError:
        return set()
    if kunci in _CACHE_SHINGLE:
        return _CACHE_SHINGLE[kunci]
    try:
        isi = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return set()
    hasil = _shingle(_norm_kata(isi), n)
    _CACHE_SHINGLE[kunci] = hasil
    return hasil


def cek_bentuk_html(teks: str, rules: dict, err, warn):
    """Aturan 5 & 6: wajib markup HTML, Bab=<h2>, Subbab=<h3>, Label=<h4>."""
    kurang = []
    if not POLA_H1_HTML.search(teks):
        kurang.append("judul buku bukan <h1>")
    if not POLA_H2_BUKU_HTML.search(teks):
        kurang.append("'Daftar Bab Buku NN' bukan <h2>")
    if not POLA_BAB_HTML.search(teks):
        kurang.append("judul bab bukan <summary><h2>")
    if not POLA_SUBBAB_HTML.search(teks):
        kurang.append("judul subbab bukan <summary><h3>")
    if not POLA_LABEL_HTML.search(teks):
        kurang.append("label Brief bukan <h4>")
    if kurang:
        warn("B1-01", "Bentuk bukan markup HTML sesuai Aturan 5-6: " + "; ".join(kurang) + ".")


def cek_frasa_generik(teks: str, rules: dict, err, warn):
    """Larangan 'Generik': daftar frasa pengisi wacana."""
    frasa = rules.get("frasa_terlarang_blueprint") or []
    if not frasa:
        return
    bersih = re.sub(r"<[^>]+>", " ", teks).lower()
    kena = []
    for f in frasa:
        n = bersih.count(f.lower())
        if n:
            kena.append((n, f))
    if kena:
        kena.sort(reverse=True)
        total = sum(n for n, _ in kena)
        contoh = ", ".join(f"\"{f}\" ({n}x)" for n, f in kena[:4])
        warn("G8-01", f"{total} frasa generik terlarang: {contoh}.")


def _bab_terlayani(path: Path) -> set:
    """Nomor bab yang sudah dilayani ≥1 rekaman pada berkas .bahan.json pendamping."""
    f = _bahan_untuk(path)
    if not f:
        return set()
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return set()
    hasil = set()
    for b in data.get("bab", []):
        if int(b.get("jumlah_rekaman", len(b.get("rekaman", []) or [])) or 0) >= 1:
            hasil.add(int(b.get("bab", 0)))
    return hasil


def cek_sumber_brief(subbab: list, rules: dict, err, warn, path=None):
    """Gerbang G7: setiap Brief punya sumber — ditulis di Brief, atau disiapkan
    di BAHAN_PEMBANGUNAN_BLUEPRINT untuk bab yang memayunginya."""
    if not subbab or not rules.get("wajib_sumber_brief", True):
        return
    pola = re.compile(
        r"(sumber\s*:|\[S[-\u2013]?\d|\bhlm\.|\bhal\.|doi\.org|\bISBN\b"
        r"|\([^)]*\b(?:19|20)\d{2}\b[^)]*\))",
        re.I,
    )
    terlayani = _bab_terlayani(path) if path is not None else set()
    tanpa = []
    for kode, isi in subbab:
        if pola.search(" ".join(isi.values())):
            continue
        mb = re.search(r"Bab\s+(\d+)", kode)
        if mb and int(mb.group(1)) in terlayani:
            continue
        tanpa.append(kode)
    if tanpa:
        contoh = ", ".join(tanpa[:6])
        ekor = " dan tanpa bahan" if terlayani else ""
        warn("G7-01", f"{len(tanpa)} dari {len(subbab)} subbab tanpa penanda sumber{ekor} "
                      f"({contoh}{'...' if len(tanpa) > 6 else ''}).")


def cek_kemiripan_dalam_buku(subbab: list, rules: dict, err, warn):
    """Larangan 'Tumpang tindih'/'Duplikat': kemiripan Brief antar-subbab satu buku."""
    if len(subbab) < 2:
        return
    ambang = float(rules.get("ambang_kemiripan_brief_dalam_buku", 0.20))
    n = int(rules.get("panjang_shingle", 5))

    # Satuan yang dibandingkan adalah SATU BRIEF UTUH (seluruh label digabung),
    # sesuai rumusan Larangan: kemiripan teks antar-Brief.
    siap = [(kode, _shingle(_norm_kata(" ".join(isi.values())), n)) for kode, isi in subbab]

    kena = []
    for i in range(len(siap)):
        for j in range(i + 1, len(siap)):
            v = _jaccard(siap[i][1], siap[j][1])
            if v > ambang:
                kena.append((v, siap[i][0], siap[j][0], "brief"))
    if not kena:
        return
    kena.sort(reverse=True)
    for v, a, b, _ in kena[:5]:
        warn("G9-01", f"Brief subbab {a} dan {b} mirip {v:.2f} (ambang {ambang:.2f}); "
                      f"salah satunya harus ditulis ulang.", a)
    if len(kena) > 5:
        warn("G9-01", f"... {len(kena) - 5} pasangan mirip lain di berkas ini.")


def cek_kemiripan_antar_buku(teks: str, path: Path, h, rules: dict, err, warn):
    """Larangan 'Tumpang tindih': kemiripan berkas dengan buku serumpun.
    Dijalankan juga pada kerangka tanpa Brief — dua kerangka yang sama persis
    tetap duplikat, dan itulah yang harus terlihat lebih awal."""
    if h.jumlah_bab == 0:
        return
    ambang = float(rules.get("ambang_kemiripan_antar_buku", 0.15))
    n = int(rules.get("panjang_shingle", 5))
    sendiri = _shingle(_norm_kata(teks), n)
    kena = []
    for kakak in sorted(path.parent.glob("Blueprint Buku *.md")):
        if kakak.resolve() == path.resolve():
            continue
        v = _jaccard(sendiri, _shingle_berkas(kakak, n))
        if v > ambang:
            kena.append((v, kakak.name))
    for v, nama in sorted(kena, reverse=True)[:3]:
        warn("G9-02", f"Berkas mirip {v:.2f} dengan '{nama}' di rumpun yang sama "
                      f"(ambang {ambang:.2f}).")


def _bahan_untuk(path: Path):
    """Cari berkas bahan pasangan sebuah blueprint (cermin bernomor)."""
    try:
        rel = path.relative_to(AKAR_NASKAH)
    except ValueError:
        return None
    if len(rel.parts) != 4:
        return None
    bidang, cabang, rumpun, nama = rel.parts
    folder_bidang = AKAR_BAHAN / bidang
    if not folder_bidang.is_dir():
        return None
    for kandidat in sorted(folder_bidang.glob("*")):
        if not kandidat.is_dir() or cabang not in kandidat.name:
            continue
        f = kandidat / rumpun / nama.replace(".md", ".bahan.json")
        if f.is_file():
            return f
    return None


def _sumber_bahan(path: Path) -> set:
    f = _bahan_untuk(path)
    if not f:
        return set()
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return set()
    return {x.get("id_rekaman") for x in (d.get("sumber_tersedia") or []) if x.get("id_rekaman")}


def cek_tumpang_tindih_sumber(path: Path, rules: dict, err, warn):
    """Gerbang G5: kemiripan himpunan sumber antar-buku serumpun (bila bahan ada)."""
    sendiri = _sumber_bahan(path)
    if not sendiri:
        return
    ambang = float(rules.get("ambang_tumpang_tindih_sumber", 0.30))
    for kakak in sorted(path.parent.glob("Blueprint Buku *.md")):
        if kakak.resolve() == path.resolve():
            continue
        lain = _sumber_bahan(kakak)
        if not lain:
            continue
        v = _jaccard(sendiri, lain)
        if v > ambang:
            warn("G5-01", f"Himpunan sumber mirip {v:.2f} dengan '{kakak.name}' "
                          f"(ambang {ambang:.2f}); buku ini wajib menambah sumber baru.")


def indeks_judul_repo(rules: dict) -> dict:
    """Peta judul -> daftar berkas, untuk mendeteksi judul ganda lintas repo."""
    root = Path(rules["root_blueprint"])
    if not root.is_dir():
        return {}
    index = defaultdict(list)
    for f in root.rglob("Blueprint Buku *.md"):
        try:
            with open(f, encoding="utf-8", errors="ignore") as fh:
                kepala = fh.read(400)
        except OSError:
            continue
        m = POLA_H1.search(kepala) or POLA_H1_HTML.search(kepala)
        if m:
            index[m.group(1).strip().lower()].append(str(f))
    return index


# --------------------------------------------------------------------------
# Pemeriksaan lintas berkas
# --------------------------------------------------------------------------

def audit_repo(hasil: list[HasilBerkas], rules: dict) -> list[Temuan]:
    temuan: list[Temuan] = []

    judul = defaultdict(list)
    for h in hasil:
        if h.judul:
            judul[h.judul.lower()].append(h.path)
    for t, paths in judul.items():
        if len(paths) > 1:
            temuan.append(Temuan("ERROR", "REPO-01",
                                 f"Judul buku duplikat di {len(paths)} berkas: \"{t}\"",
                                 "; ".join(Path(p).name for p in paths[:4])))

    # nomor buku hanya dicek di dalam satu subkategori yang sama,
    # karena tiap kategori memang memulai penomoran dari 01.
    nomor = defaultdict(list)
    for h in hasil:
        if h.nomor_berkas:
            kunci = (str(Path(h.path).parent), h.nomor_berkas.lstrip("0"))
            nomor[kunci].append(h.path)
    for (folder, n), paths in nomor.items():
        if len(paths) > 1:
            temuan.append(Temuan("WARN", "REPO-02",
                                 f"Nomor buku {n} dobel dalam satu folder ({Path(folder).name}).",
                                 "; ".join(Path(p).name for p in paths[:4])))

    # variasi jumlah bab antar buku (hanya buku yang struktur babnya sah)
    lengkap = [h for h in hasil if h.lulus and h.jumlah_bab >= rules["bab_min"]]
    if rules["wajib_variasi_bab_antar_buku"] and len(lengkap) >= 5:
        c = Counter(h.jumlah_bab for h in lengkap)
        if len(c) == 1:
            temuan.append(Temuan("ERROR", "REPO-03",
                                 f"Semua {len(lengkap)} buku berjumlah bab sama ({list(c)[0]}); "
                                 "Pasal 6 mewajibkan variasi antar buku."))
    return temuan


# --------------------------------------------------------------------------
# Pelaporan
# --------------------------------------------------------------------------

def ringkas_teks(hasil, repo_temuan, rules, max_detail=0):
    out = []
    total = len(hasil)
    gagal = [h for h in hasil if not h.lulus]
    lulus = total - len(gagal)
    n_error = sum(len(h.error) for h in hasil) + len([t for t in repo_temuan if t.tingkat == "ERROR"])
    n_warn = sum(len(h.warn) for h in hasil) + len([t for t in repo_temuan if t.tingkat == "WARN"])
    stub = [h for h in hasil if any(t.kode == "STUB" for t in h.error)]

    out.append("=" * 78)
    out.append("  AUDIT BLUEPRINT — STEPPING-STONE")
    out.append("=" * 78)
    out.append(f"  Berkas diperiksa : {total}")
    out.append(f"  LULUS            : {lulus}")
    out.append(f"  GAGAL            : {len(gagal)}")
    out.append(f"  Stub (<1000 B)   : {len(stub)}")
    out.append(f"  ERROR total      : {n_error}")
    out.append(f"  WARN total       : {n_warn}")
    out.append(f"  Putusan          : {'LULUS — boleh merge' if n_error == 0 else 'DITOLAK — perbaiki dulu'}")
    out.append("-" * 78)

    kode = Counter()
    for h in hasil:
        for t in h.error:
            kode[t.kode] += 1
    for t in repo_temuan:
        if t.tingkat == "ERROR":
            kode[t.kode] += 1
    if kode:
        out.append("  Pelanggaran terbanyak:")
        for k, v in kode.most_common(10):
            out.append(f"    {k:<8} {v:>4} berkas")
        out.append("-" * 78)

    if gagal:
        out.append("  Berkas bermasalah:")
        tampil = gagal if max_detail <= 0 else gagal[:max_detail]
        for h in tampil:
            out.append(f"\n  ✗ {h.path}")
            out.append(f"    judul: {h.judul[:60] or '(tidak ada)'} | bab: {h.jumlah_bab} | "
                       f"subbab: {h.jumlah_subbab} | brief: {h.jumlah_brief} | {h.ukuran} B")
            for t in h.error[:8]:
                lok = f" [{t.lokasi}]" if t.lokasi else ""
                out.append(f"      ERROR {t.kode:<7}{lok} {t.pesan}")
            sisa = len(h.error) - 8
            if sisa > 0:
                out.append(f"      ... {sisa} error lain")
        if max_detail > 0 and len(gagal) > max_detail:
            out.append(f"\n  ... {len(gagal) - max_detail} berkas gagal lainnya (pakai --format json untuk semua).")

    if repo_temuan:
        out.append("\n  Temuan lintas berkas:")
        for t in repo_temuan:
            out.append(f"    {t.tingkat} {t.kode}: {t.pesan}" + (f" [{t.lokasi}]" if t.lokasi else ""))
    out.append("=" * 78)
    return "\n".join(out)


def ringkas_markdown(hasil, repo_temuan, rules):
    gagal = [h for h in hasil if not h.lulus]
    n_error = sum(len(h.error) for h in hasil) + len([t for t in repo_temuan if t.tingkat == "ERROR"])
    n_warn = sum(len(h.warn) for h in hasil)
    ikon = "✅" if n_error == 0 else "❌"
    baris = [
        f"## {ikon} Audit Blueprint — {'LULUS' if n_error == 0 else 'DITOLAK'}",
        "",
        "| Ukuran | Nilai |",
        "|---|---|",
        f"| Berkas diperiksa | {len(hasil)} |",
        f"| Lulus | {len(hasil) - len(gagal)} |",
        f"| Gagal | {len(gagal)} |",
        f"| ERROR | {n_error} |",
        f"| WARN | {n_warn} |",
        "",
    ]
    if gagal:
        baris += ["### Berkas yang ditolak", "",
                  "| Berkas | Bab | Subbab | Masalah utama |", "|---|---|---|---|"]
        for h in gagal[:25]:
            masalah = "; ".join(f"{t.kode}: {t.pesan}" for t in h.error[:3])
            baris.append(f"| `{Path(h.path).name}` | {h.jumlah_bab} | {h.jumlah_subbab} | {masalah[:160]} |")
        if len(gagal) > 25:
            baris.append(f"| … | | | {len(gagal) - 25} berkas lain |")
        baris.append("")
    if repo_temuan:
        baris += ["### Lintas berkas", ""]
        for t in repo_temuan:
            baris.append(f"- **{t.tingkat} {t.kode}** — {t.pesan}")
        baris.append("")
    baris += ["", "_Diperiksa oleh `audit_blueprint.py` mengikuti Memori Induk Pasal 3A, 6, 7, 8._"]
    return "\n".join(baris)


def to_json(hasil, repo_temuan, rules):
    gagal = [h for h in hasil if not h.lulus]
    return json.dumps({
        "putusan": "LULUS" if not gagal and not [t for t in repo_temuan if t.tingkat == "ERROR"] else "DITOLAK",
        "aturan": {k: rules[k] for k in ("bab_min", "bab_max", "subbab_min", "subbab_max")},
        "ringkasan": {
            "berkas": len(hasil),
            "lulus": len(hasil) - len(gagal),
            "gagal": len(gagal),
            "error": sum(len(h.error) for h in hasil) + len([t for t in repo_temuan if t.tingkat == "ERROR"]),
            "warn": sum(len(h.warn) for h in hasil),
        },
        "berkas": [{
            "path": h.path, "judul": h.judul, "nomor": h.nomor_berkas,
            "bab": h.jumlah_bab, "subbab": h.jumlah_subbab, "brief": h.jumlah_brief,
            "ukuran": h.ukuran, "lulus": h.lulus,
            "error": [vars(t) for t in h.error],
            "warn": [vars(t) for t in h.warn],
        } for h in hasil],
        "lintas_berkas": [vars(t) for t in repo_temuan],
    }, ensure_ascii=False, indent=2)


# --------------------------------------------------------------------------
# Pemilih berkas
# --------------------------------------------------------------------------

def _kandidat_dasar():
    """Daftar titik pembanding git, dari yang paling tepat ke paling longgar."""
    kandidat = []
    cabang = (os.environ.get("GITHUB_BASE_REF") or "").strip()
    sebelum = (os.environ.get("GITHUB_BEFORE") or "").strip()
    if sebelum and set(sebelum) != {"0"}:
        kandidat.append(sebelum)
    if cabang:
        kandidat += [f"origin/{cabang}", cabang]
    kandidat += ["origin/main", "main", "HEAD~1"]
    keluaran = []
    for k in kandidat:
        if k not in keluaran:
            keluaran.append(k)
    return keluaran


def berkas_dari_git():
    """Ambil berkas blueprint yang berubah pada PR/push ini."""
    keluaran = set()
    for dasar in _kandidat_dasar():
        for pola in (f"{dasar}...HEAD", f"{dasar}..HEAD"):
            try:
                r = subprocess.run(
                    ["git", "diff", "--name-only", "--diff-filter=ACMR", pola],
                    capture_output=True, text=True, check=False,
                )
            except Exception:  # noqa: BLE001
                continue
            if r.returncode == 0 and r.stdout.strip():
                keluaran.update(r.stdout.splitlines())
                print(f"[gerbang] berkas berubah dihitung terhadap '{pola}' ({len(keluaran)} berkas)",
                      file=sys.stderr)
                return [x for x in keluaran if x.strip().endswith(".md") and "Blueprint" in x]
    # tidak ada dasar yang bisa dipakai: periksa perubahan pada working tree
    try:
        r = subprocess.run(["git", "diff", "--name-only", "--diff-filter=ACMR"],
                           capture_output=True, text=True, check=False)
        if r.returncode == 0:
            keluaran.update(r.stdout.splitlines())
    except Exception:  # noqa: BLE001
        pass
    if keluaran:
        print(f"[gerbang] memakai perubahan working tree ({len(keluaran)} berkas)", file=sys.stderr)
    return [x for x in keluaran if x.strip().endswith(".md") and "Blueprint" in x]


def kumpulkan(paths, rules, changed_only):
    if changed_only:
        dari_git = berkas_dari_git()
        return [Path(p) for p in dari_git if Path(p).exists()]
    if paths:
        hasil = []
        for p in paths:
            q = Path(p)
            if q.is_dir():
                hasil += sorted(q.rglob("Blueprint Buku *.md"))
            elif q.exists():
                hasil.append(q)
        return hasil
    root = Path(rules["root_blueprint"])
    if not root.exists():
        print(f"Folder '{root}' tidak ditemukan. Jalankan dari akar repo.", file=sys.stderr)
        sys.exit(2)
    return sorted(root.rglob("Blueprint Buku *.md"))


def muat_aturan(path_cfg):
    rules = json.loads(json.dumps(DEFAULT_RULES))
    if path_cfg and Path(path_cfg).exists():
        with open(path_cfg, encoding="utf-8") as f:
            rules.update(json.load(f))
    return rules


def main():
    ap = argparse.ArgumentParser(description="Audit Blueprint Produksi Ebook (Pasal 3A, 6, 7, 8)")
    ap.add_argument("paths", nargs="*", help="berkas atau folder yang diaudit")
    ap.add_argument("--changed-only", action="store_true", help="hanya berkas berubah (git diff)")
    ap.add_argument("--config", default="audit_rules.json", help="berkas aturan (default audit_rules.json)")
    ap.add_argument("--format", choices=["text", "json", "md"], default="text")
    ap.add_argument("--out", help="simpan hasil ke berkas")
    ap.add_argument("--max-detail", type=int, default=15, help="batasi jumlah berkas gagal yang ditampilkan")
    ap.add_argument("--gerbang", action="store_true",
                    help="Mode gerbang: kode pada promosi_gerbang_tegas menjadi penolakan (ERROR).")
    ap.add_argument("--lenient-empty", action="store_true",
                    help="JANGAN DIPAKAI: melonggarkan aturan dilarang oleh Operator.")
    args = ap.parse_args()

    if args.lenient_empty:
        print("Ditolak: melonggarkan validator dilarang oleh Memori Induk (Bagian 3A butir 17).",
              file=sys.stderr)
        sys.exit(2)

    rules = muat_aturan(args.config)
    if args.gerbang:
        rules["mode_tegas"] = True
    berkas = kumpulkan(args.paths, rules, args.changed_only)

    if not berkas:
        print("Tidak ada berkas blueprint untuk diperiksa. (LULUS secara default)")
        _tulis_out(args, "## ✅ Audit Blueprint — tidak ada berkas berubah\n")
        sys.exit(0)

    hasil = [audit_berkas(p, rules) for p in berkas]

    # Duplikat judul lintas repo: pada mode berkas-berubah, himpunan yang diaudit
    # kecil sehingga duplikat di luar himpunan tidak akan terlihat. Karena itu
    # judul setiap berkas berubah dibandingkan dengan indeks judul seluruh repo.
    if rules.get("cek_judul_ganda_repo", True) and args.changed_only:
        index = indeks_judul_repo(rules)
        for h in hasil:
            if not h.judul:
                continue
            sendiri = str(Path(h.path).resolve())
            lain = [x for x in index.get(h.judul.lower(), []) if str(Path(x).resolve()) != sendiri]
            if lain:
                h.temuan.append(Temuan(
                    "ERROR", "REPO-01",
                    f"Judul buku sudah dipakai berkas lain: \"{h.judul}\"",
                    "; ".join(Path(x).name for x in lain[:3])))

    repo_temuan = audit_repo(hasil, rules)

    if args.format == "json":
        teks = to_json(hasil, repo_temuan, rules)
    elif args.format == "md":
        teks = ringkas_markdown(hasil, repo_temuan, rules)
    else:
        teks = ringkas_teks(hasil, repo_temuan, rules, args.max_detail)

    print(teks)
    _tulis_out(args, teks)

    ada_error = any(not h.lulus for h in hasil) or any(t.tingkat == "ERROR" for t in repo_temuan)
    sys.exit(1 if ada_error else 0)


def _tulis_out(args, teks):
    if args.out:
        Path(args.out).write_text(teks, encoding="utf-8")
    ringkasan_gh = os.environ.get("GITHUB_STEP_SUMMARY")
    if ringkasan_gh and args.format != "md":
        Path(ringkasan_gh).write_text(teks + "\n", encoding="utf-8")
    elif ringkasan_gh and args.format == "md":
        Path(ringkasan_gh).write_text(teks + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
