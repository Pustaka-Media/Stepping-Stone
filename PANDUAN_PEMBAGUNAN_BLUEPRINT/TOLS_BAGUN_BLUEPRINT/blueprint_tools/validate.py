"""Validasi spec dan berkas Blueprint.

Tingkat temuan:
  ERROR  melanggar aturan; pipeline menolak menulis berkas.
  WARN   tidak menghalangi, tetapi harus dicatat (mis. layout tidak kanonik).
  INFO   informasi (mis. jumlah subbab di atas sasaran 5-7).

Pemeriksaan dibagi tiga: per buku (struktur dan isi), lintas buku (rujukan,
duplikat, keunikan), dan berkas (header, layout, jumlah minimum buku).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from . import rules
from .model import Blueprint, Buku, letter
from .parse import ParseError, parse_segment, split_file
from .render import render_book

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

    for label in rules.META_REQUIRED:
        if label not in book.meta:
            issues.append(Issue(ERROR, bw, f"metadata '{label}' tidak ada"))
        else:
            _check_text(f"{bw} META {label}", book.meta[label], issues, minimum=1)
    for label, value in book.meta.items():
        if "\n" in value:
            issues.append(Issue(ERROR, f"{bw} META {label}", "nilai harus satu baris"))

    if not _nonempty(book.title):
        issues.append(Issue(ERROR, bw, "judul buku kosong"))

    n_bab = len(book.bab)
    if n_bab < rules.MIN_BAB_PER_BUKU:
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
        _check_text(f"{bbw} Fokus bab", bab.fokus, issues)
        _check_text(f"{bbw} Capaian bab", bab.capaian, issues)
        _check_text(f"{bbw} Batas bab", bab.batas, issues)
        if _nonempty(bab.fokus) and bab.fokus.strip() == bab.capaian.strip():
            issues.append(Issue(ERROR, bbw, "Fokus dan Capaian identik"))
        if _nonempty(bab.batas) and bab.batas.strip() in (bab.fokus.strip(), bab.capaian.strip()):
            issues.append(Issue(ERROR, bbw, "Batas identik dengan Fokus atau Capaian"))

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

    # Fokus, Capaian, dan Batas bab harus unik di seluruh berkas.
    for field_name, attr in (("Fokus bab", "fokus"), ("Capaian bab", "capaian"), ("Batas bab", "batas")):
        seen: Dict[str, List[str]] = {}
        for book in books:
            for bab in book.bab:
                seen.setdefault(getattr(bab, attr).strip(), []).append(f"Buku {book.number:02d} Bab {bab.number}")
        for text, locs in seen.items():
            if text and len(locs) > 1:
                issues.append(Issue(ERROR, "berkas", f"{field_name} tidak unik ({len(locs)} kali): {', '.join(locs)}"))
    return issues


def check_file_text(text: str) -> Tuple[List[Issue], Optional[str]]:
    """Pemeriksaan berkas Blueprint lengkap, termasuk buku yang tidak kanonik.

    Buku yang layout-nya tidak kanonik tidak diperiksa isinya, tetapi dicatat
    sebagai WARN agar pembaca tahu bagian mana yang belum tervalidasi.
    Mengembalikan (daftar temuan, judul berkas).
    """
    issues: List[Issue] = []
    try:
        layout = split_file(text)
    except ParseError as exc:
        return [Issue(ERROR, "header", str(exc))], None

    if len(re.findall(r"(?m)^# ", text)) != 1:
        issues.append(Issue(ERROR, "header", "harus tepat satu heading tingkat-1 (# )"))
    h2 = re.findall(r"(?m)^## (.*)$", text)
    if h2 != [rules.DAFTAR_HEADING]:
        issues.append(Issue(ERROR, "header", f"heading tingkat-2 harus tepat satu '## {rules.DAFTAR_HEADING}'"))
    if not layout.title.strip():
        issues.append(Issue(ERROR, "header", "judul berkas kosong"))

    canonical_books: List[Buku] = []
    for number, start, end in layout.segments:
        where = f"Buku {number:02d}"
        try:
            book = parse_segment(text, start, end)
        except ParseError as exc:
            issues.append(Issue(WARN, where, f"layout tidak kanonik, isi tidak diperiksa ({exc})"))
            continue
        if render_book(book) != text[start:end]:
            issues.append(Issue(WARN, where, "layout menyimpang dari standar (spasi/baris kosong antar blok)"))
        canonical_books.append(book)

    if len(layout.segments) < rules.MIN_BUKU_PER_FILE:
        issues.append(Issue(WARN, "berkas", f"{len(layout.segments)} buku, di bawah minimum {rules.MIN_BUKU_PER_FILE} per file (Pasal 5)"))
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
