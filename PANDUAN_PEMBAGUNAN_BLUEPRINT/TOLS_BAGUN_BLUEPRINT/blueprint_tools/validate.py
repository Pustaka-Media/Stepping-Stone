"""Validasi spec dan berkas Blueprint.

Tingkat temuan:
  ERROR  melanggar aturan; pipeline menolak menulis berkas.
  WARN   tidak menghalangi, tetapi harus dicatat (mis. Catatan yang belum terisi
         pada masa migrasi layout, atau segmen yang belum memuat bab).
  INFO   informasi (mis. jumlah subbab di atas sasaran 5-7).

Pemeriksaan dibagi tiga: per buku (struktur dan isi), lintas buku (rujukan,
duplikat, keunikan), dan berkas (header, layout, kesetiaan render ulang).

Sejak 1.1.0 pemeriksaan identitas dan keunikan `Fokus bab`, `Capaian bab`, dan
`Batas bab` dipulihkan (amar A-17 ronde 12, perkara P-3); keduanya berjalan atas
nilai yang terisi saja karena layout Operator 2026-10-16 tidak merender field itu.
Ambang minimum buku per file (Pasal 5 lama) TIDAK ditegakkan di sini: Operator memutus
perkara P-2 pada 2026-10-17 dengan CABUT, dan panduan diselaraskan pada ronde yang sama
(baris 153, banner pasal dicabut, butir 10 ketentuan jumlah bab, checklist Pemeriksaan
Struktural, dan instruksi kerja nomor 4). Satu berkas memuat satu buku.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from . import rules
from .model import Blueprint, Buku, letter
from .parse import ParseError, parse_segment, split_file
from .render import render_book, render_file

ERROR, WARN, INFO = "ERROR", "WARN", "INFO"


@dataclass(frozen=True)
class Issue:
    level: str
    where: str
    message: str

    def __str__(self) -> str:
        return f"[{self.level}] {self.where}: {self.message}"


_SELF_BAB = re.compile(r"Bab (\d+) buku ini(?:, Subbab ([A-Z]))?")
_SELF_SUB = re.compile(r"Subbab ([A-Z]) di bab ini")
_CROSS = re.compile(r"Buku (\d+) Bab (\d+)(?:, Subbab ([A-Z]))?")


def _nonempty(value: str) -> bool:
    return isinstance(value, str) and value.strip() != ""


def _check_text(where: str, value: str, issues: List[Issue], minimum: int = rules.MIN_TEXT_LEN):
    if not _nonempty(value):
        issues.append(Issue(ERROR, where, "belum diisi"))
        return
    if "\n" in value:
        issues.append(Issue(ERROR, where, "teks harus satu baris"))
    for frag in rules.FORBIDDEN_FRAGMENTS:
        if frag in value:
            issues.append(Issue(ERROR, where, f"mengandung '{frag}' (tidak boleh)"))
    if len(value.strip()) < minimum:
        issues.append(Issue(ERROR, where, f"terlalu pendek ({len(value.strip())} < {minimum} karakter)"))
    for sent in rules.BANNED_SENTENCES:
        if value.strip() == sent:
            issues.append(Issue(ERROR, where, f"kalimat Larangan Brief: '{sent}'"))
    for phrase in rules.BANNED_PHRASES:
        if phrase in value:
            issues.append(Issue(ERROR, where, f"frasa templat terlarang: '{phrase}'"))


def check_book(book: Buku, index: Dict[int, Buku]) -> List[Issue]:
    """Pemeriksaan struktur dan isi satu buku. `index` berisi buku lain untuk rujukan."""
    issues: List[Issue] = []
    bw = f"Buku {book.number:02d}"

    if not _nonempty(book.title):
        issues.append(Issue(ERROR, bw, "judul buku kosong"))

    n_bab = len(book.bab)
    if n_bab == 0:
        # Berkas yang baru berheader bukan buku yang kurang bab, melainkan kerangka
        # yang belum dimulai. Pasal 6 baru dapat diterapkan sesudah ada bab. Sejak
        # layout Operator 2026-10-16 berkas semacam ini terbaca parser, sedangkan
        # pada layout lama ia tidak terparse dan hanya menghasilkan WARN.
        issues.append(Issue(WARN, bw,
                            "masih kerangka kosong, belum ada bab; Pasal 6 belum dapat diterapkan"))
    elif n_bab < rules.MIN_BAB_PER_BUKU:
        issues.append(Issue(ERROR, bw, f"jumlah bab {n_bab} di bawah minimum {rules.MIN_BAB_PER_BUKU} (Pasal 6)"))
    seen_bab_titles = set()
    for pos, bab in enumerate(book.bab, start=1):
        bbw = f"{bw} Bab {bab.number}"
        if bab.number != pos:
            issues.append(Issue(ERROR, bbw, f"nomor bab harus {pos} (berurutan)"))
        if not _nonempty(bab.title):
            issues.append(Issue(ERROR, bbw, "judul bab kosong"))
        elif bab.title in seen_bab_titles:
            issues.append(Issue(ERROR, bbw, "judul bab ganda dalam buku"))
        seen_bab_titles.add(bab.title)
        # Fokus/Capaian/Batas bab adalah field layout lama. Sejak layout Operator
        # 2026-10-16 ketiganya tidak dirender, tetapi tetap disimpan di spec
        # (model.py: "tidak dibuang, supaya isi lama tetap ada"). Penegakan mutunya
        # dipulihkan pada 1.1.0 (amar A-17 ronde 12, perkara P-3): pemeriksaan
        # dijalankan atas nilai yang ADA, karena berkas hasil parse memang tidak
        # memuat field ini sehingga kekosongannya bukan cacat berkas.
        for nama_field, nilai in (("Fokus bab", bab.fokus),
                                  ("Capaian bab", bab.capaian),
                                  ("Batas bab", bab.batas)):
            if _nonempty(nilai):
                _check_text(f"{bbw} {nama_field}", nilai, issues)
        if _nonempty(bab.fokus) and bab.fokus.strip() == bab.capaian.strip():
            issues.append(Issue(ERROR, bbw, "Fokus dan Capaian identik"))
        if _nonempty(bab.batas) and bab.batas.strip() in (bab.fokus.strip(), bab.capaian.strip()):
            issues.append(Issue(ERROR, bbw, "Batas identik dengan Fokus atau Capaian"))
        if not _nonempty(bab.catatan):
            issues.append(Issue(WARN, f"{bbw} Catatan bab",
                                "belum diisi (masa migrasi layout Operator 2026-10-16)"))
        else:
            _check_text(f"{bbw} Catatan bab", bab.catatan, issues)
            _check_refs(f"{bbw} Catatan bab", bab.catatan, book, bab, "", index, issues)

        n_sub = len(bab.subbab)
        if n_sub < rules.MIN_SUBBAB_PER_BAB:
            issues.append(Issue(ERROR, bbw, f"jumlah subbab {n_sub} di bawah minimum {rules.MIN_SUBBAB_PER_BAB} (Pasal 7)"))
        elif n_sub > rules.MAX_SUBBAB_PER_BAB:
            issues.append(Issue(ERROR, bbw, f"jumlah subbab {n_sub} melebihi batas label {rules.MAX_SUBBAB_PER_BAB}"))
        elif n_sub > rules.TARGET_SUBBAB_MAX:
            issues.append(Issue(INFO, bbw, f"{n_sub} subbab di atas sasaran 5-7; pastikan pemisahan memang diperlukan"))
        seen_sub_titles = set()
        for si, sub in enumerate(bab.subbab):
            sw = f"{bbw} Subbab {letter(si)}"
            if not _nonempty(sub.title):
                issues.append(Issue(ERROR, sw, "judul subbab kosong"))
            elif sub.title in seen_sub_titles:
                issues.append(Issue(ERROR, sw, "judul subbab ganda dalam bab"))
            seen_sub_titles.add(sub.title)
            if not _nonempty(sub.catatan):
                issues.append(Issue(WARN, f"{sw} Catatan",
                                    "belum diisi (masa migrasi layout Operator 2026-10-16)"))
            else:
                _check_text(f"{sw} Catatan", sub.catatan, issues)
                _check_refs(f"{sw} Catatan", sub.catatan, book, bab, letter(si), index, issues)
            keys = list(sub.brief.keys())
            missing = [k for k in rules.BRIEF_LABELS if k not in sub.brief]
            extra = [k for k in keys if k not in rules.BRIEF_LABELS]
            if missing:
                issues.append(Issue(ERROR, sw, f"Brief kurang label: {', '.join(missing)}"))
            if extra:
                issues.append(Issue(ERROR, sw, f"Brief memuat label tidak dikenal: {', '.join(extra)}"))
            if not missing and not extra and keys != list(rules.BRIEF_LABELS):
                issues.append(Issue(ERROR, sw, "urutan label Brief tidak sesuai standar"))
            for label in rules.BRIEF_LABELS:
                if label in sub.brief:
                    value = sub.brief[label]
                    iw = f"{sw} Brief {label}"
                    _check_text(iw, value, issues)
                    _check_refs(iw, value, book, bab, letter(si), index, issues)

    return issues


def _check_refs(where: str, value: str, book: Buku, bab, own_letter: str,
                index: Dict[int, Buku], issues: List[Issue]):
    """Rujukan internal dan lintas-buku harus menunjuk target yang ada dan bukan diri sendiri."""
    for m in _SELF_BAB.finditer(value):
        n = int(m.group(1))
        if n == bab.number:
            issues.append(Issue(ERROR, where, f"swa-rujuk: 'Bab {n} buku ini' menunjuk bab sendiri"))
            continue
        target = next((c for c in book.bab if c.number == n), None)
        if target is None:
            issues.append(Issue(ERROR, where, f"rujukan ke Bab {n} buku ini yang tidak ada"))
            continue
        if m.group(2):
            if ord(m.group(2)) - ord("A") >= len(target.subbab):
                issues.append(Issue(ERROR, where, f"rujukan Bab {n} Subbab {m.group(2)} tidak ada"))
    for m in _SELF_SUB.finditer(value):
        if m.group(1) == own_letter:
            issues.append(Issue(ERROR, where, f"swa-rujuk: 'Subbab {m.group(1)} di bab ini' menunjuk subbab sendiri"))
        elif ord(m.group(1)) - ord("A") >= len(bab.subbab):
            issues.append(Issue(ERROR, where, f"rujukan Subbab {m.group(1)} di bab ini tidak ada"))
    for m in _CROSS.finditer(value):
        bn, cn = int(m.group(1)), int(m.group(2))
        if bn == book.number:
            # Rujukan 'Buku N' ke buku sendiri diperlakukan sebagai rujukan internal.
            if cn == bab.number:
                issues.append(Issue(ERROR, where, f"swa-rujuk: 'Buku {bn} Bab {cn}' menunjuk bab sendiri"))
            elif not any(c.number == cn for c in book.bab):
                issues.append(Issue(ERROR, where, f"rujukan Buku {bn} Bab {cn} tidak ada"))
            continue
        other = index.get(bn)
        if other is None:
            issues.append(Issue(INFO, where, f"rujukan Buku {bn} Bab {cn} tidak dapat diverifikasi (buku tidak ada di berkas ini)"))
        elif not any(c.number == cn for c in other.bab):
            issues.append(Issue(ERROR, where, f"rujukan Buku {bn} Bab {cn} tidak ada"))


def check_blueprint(books: List[Buku]) -> List[Issue]:
    """Pemeriksaan lintas buku: duplikat Brief, keunikan Fokus, Capaian, dan Batas bab."""
    issues: List[Issue] = []
    index = {b.number: b for b in books}
    if len(index) != len(books):
        issues.append(Issue(ERROR, "berkas", "nomor buku ganda"))
    for book in books:
        issues.extend(check_book(book, index))

    # Duplikat kalimat Brief (teks panjang) di seluruh berkas.
    locations: Dict[str, List[str]] = {}
    for book in books:
        for bab in book.bab:
            for sub in bab.subbab:
                for label, value in sub.brief.items():
                    if len(value.strip()) > rules.MIN_DUP_LEN:
                        locations.setdefault(value.strip(), []).append(
                            f"Buku {book.number:02d} Bab {bab.number} {sub.title} / {label}")
    for text, locs in locations.items():
        if len(locs) > 1:
            short = text if len(text) <= 60 else text[:57] + "..."
            issues.append(Issue(ERROR, "berkas", f"kalimat Brief duplikat ({len(locs)} kali) '{short}' di: {'; '.join(locs)}"))

    # Fokus, Capaian, dan Batas bab harus unik di seluruh berkas. Dipulihkan pada
    # 1.1.0 (amar A-17 ronde 12, perkara P-3) sesudah sempat tertarik keluar tanpa
    # putusan tertulis. Nilai kosong tidak pernah dilaporkan, jadi berkas warisan
    # yang sudah tidak memuat field ini (mis. hasil parse layout baru) tidak
    # mendapat temuan palsu.
    for field_name, attr in (("Fokus bab", "fokus"), ("Capaian bab", "capaian"), ("Batas bab", "batas")):
        seen_field: Dict[str, List[str]] = {}
        for book in books:
            for bab in book.bab:
                seen_field.setdefault(getattr(bab, attr).strip(), []).append(
                    f"Buku {book.number:02d} Bab {bab.number}")
        for text, locs in seen_field.items():
            if text and len(locs) > 1:
                issues.append(Issue(ERROR, "berkas",
                                    f"{field_name} tidak unik ({len(locs)} kali): {', '.join(locs)}"))

    # Catatan bab harus unik di seluruh berkas (yang sudah terisi saja).
    seen: Dict[str, List[str]] = {}
    for book in books:
        for bab in book.bab:
            teks = bab.catatan.strip()
            if teks:
                seen.setdefault(teks, []).append(f"Buku {book.number:02d} Bab {bab.number}")
    for teks, locs in seen.items():
        if len(locs) > 1:
            issues.append(Issue(ERROR, "berkas", f"Catatan bab tidak unik ({len(locs)} kali): {', '.join(locs)}"))

    # Catatan subbab juga harus unik (yang sudah terisi saja).
    seen_sub: Dict[str, List[str]] = {}
    for book in books:
        for bab in book.bab:
            for si, sub in enumerate(bab.subbab):
                teks = sub.catatan.strip()
                if teks:
                    seen_sub.setdefault(teks, []).append(
                        f"Buku {book.number:02d} Bab {bab.number} Subbab {letter(si)}")
    for teks, locs in seen_sub.items():
        if len(locs) > 1:
            issues.append(Issue(ERROR, "berkas", f"Catatan subbab tidak unik ({len(locs)} kali): {', '.join(locs)}"))
    return issues


def check_file_text(text: str, nomor_buku: Optional[int] = None) -> Tuple[List[Issue], Optional[str]]:
    """Pemeriksaan berkas Blueprint lengkap.

    Segmen yang belum memuat bab atau yang layout-nya menyimpang tidak diperiksa
    isinya, tetapi dicatat sebagai WARN agar pembaca tahu bagian mana yang belum
    tervalidasi. Mengembalikan (daftar temuan, judul berkas).

    `nomor_buku` menyatakan nomor buku pada berkas satu buku, karena layout baru
    tidak menuliskan nomor itu di dalam berkas. Bila tidak diberikan, nomor
    diambil dari nama berkas oleh pemanggil atau dianggap 1.
    """
    issues: List[Issue] = []
    try:
        layout = split_file(text, nomor_buku)
    except ParseError as exc:
        return [Issue(ERROR, "header", str(exc))], None

    if len(re.findall(r"(?m)^# ", text)) != 1:
        issues.append(Issue(ERROR, "header", "harus tepat satu heading tingkat-1 (# )"))
    h2 = re.findall(r"(?m)^## (.*)$", text)
    if layout.multi:
        if len(h2) != len(layout.segments):
            issues.append(Issue(ERROR, "header",
                                f"jumlah heading tingkat-2 ({len(h2)}) harus sama dengan jumlah buku ({len(layout.segments)})"))
    elif h2:
        issues.append(Issue(ERROR, "header",
                            "berkas satu buku tidak boleh memuat heading tingkat-2; judul buku adalah heading tingkat-1"))
    if not layout.title.strip():
        issues.append(Issue(ERROR, "header", "judul berkas kosong"))

    canonical_books: List[Buku] = []
    for number, start, end in layout.segments:
        where = f"Buku {number:02d}"
        try:
            book = parse_segment(text, start, end, nomor=number, judul=layout.title)
        except ParseError as exc:
            issues.append(Issue(WARN, where, f"belum dapat diperiksa isinya ({exc})"))
            continue
        if not layout.multi and book.title.strip() != layout.title.strip():
            issues.append(Issue(ERROR, "header",
                                f"judul berkas '{layout.title}' tidak sama dengan judul buku '{book.title}'"))
        canonical_books.append(book)

    if canonical_books:
        bp_uji = Blueprint(books=canonical_books, file_title=layout.title)
        if len(canonical_books) == len(layout.segments) and render_file(bp_uji) != text:
            issues.append(Issue(WARN, "berkas",
                                "layout menyimpang dari standar (render ulang tidak menghasilkan byte yang sama)"))
    issues.extend(check_blueprint(canonical_books))
    return issues, layout.title


def check_spec(bp: Blueprint) -> List[Issue]:
    """Pemeriksaan spec sebelum render. Spec hanya boleh berisi buku yang lengkap."""
    issues: List[Issue] = []
    if not bp.books:
        issues.append(Issue(ERROR, "spec", "tidak ada buku"))
    issues.extend(check_blueprint(bp.books))
    return issues


def errors(issues: List[Issue]) -> List[Issue]:
    return [i for i in issues if i.level == ERROR]
