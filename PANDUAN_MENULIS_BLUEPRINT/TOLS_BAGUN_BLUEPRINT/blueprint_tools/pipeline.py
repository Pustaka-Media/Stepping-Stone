"""Jalur tunggal pembangunan Blueprint.

    spec.json -> validasi spec -> render buku -> sisip ke berkas -> validasi berkas
              -> (hanya jika tidak ada temuan BARU) tulis atomik

Temuan yang sudah ada di berkas sebelum perubahan dilaporkan sebagai
'lama' dan tidak menghalangi penulisan. Hanya temuan baru yang menolak.
"""

from __future__ import annotations

import os
import tempfile
from typing import Dict, List, Optional, Tuple

from . import rules
from .model import Blueprint, Buku, SpecError, blueprint_to_dict, letter, load_spec
from .parse import ParseError, parse_segment, split_file
from .render import render_book, render_header
from .validate import ERROR, INFO, WARN, Issue, check_file_text, check_spec, errors


def splice_book(text: str, block: str, number: int) -> str:
    """Ganti buku bernomor `number` dengan `block`, atau sisipkan urut menurut nomor.

    Buku lain tidak disentuh sama sekali (byte per byte).
    """
    layout = split_file(text)
    for n, start, end in layout.segments:
        if n == number:
            return text[:start] + block + text[end:]
    later = [start for n, start, _ in layout.segments if n > number]
    if later:
        pos = min(later)
        return text[:pos] + block + text[pos:]
    if layout.segments:
        pos = layout.segments[-1][2]
        return text[:pos] + block + text[pos:]
    return text + block


def _key(issue: Issue) -> Tuple[str, str, str]:
    return (issue.level, issue.where, issue.message)


def _write_atomic(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".tmp-", suffix=".md")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def summarize(books: List[Buku]) -> List[str]:
    lines = []
    for b in books:
        n_sub = sum(len(c.subbab) for c in b.bab)
        n_brief = n_sub * len(rules.BRIEF_LABELS)
        lines.append(f"  Buku {b.number:02d}: {len(b.bab)} bab, {n_sub} subbab, {n_brief} Brief")
    return lines


def run(spec_path: str, target: str, dry_run: bool = False, out=print) -> int:
    """Kembalikan kode keluar: 0 berhasil, 1 ditolak validasi, 2 kesalahan spec/berkas."""
    try:
        bp = load_spec(spec_path)
    except SpecError as exc:
        out(f"[ERROR] spec: {exc}")
        return 2

    spec_issues = check_spec(bp)
    for issue in spec_issues:
        if issue.level != INFO:
            out(str(issue))
    if errors(spec_issues):
        out(f"DITOLAK: spec memiliki {len(errors(spec_issues))} kesalahan. Berkas tidak ditulis.")
        return 1

    if os.path.exists(target):
        with open(target, encoding="utf-8") as fh:
            base_text = fh.read()
        try:
            base_issues, _ = check_file_text(base_text)
        except ParseError as exc:
            out(f"[ERROR] berkas target: {exc}")
            return 2
    else:
        if not bp.file_title:
            out("[ERROR] berkas target belum ada: spec wajib memuat file_title")
            return 2
        base_text = render_header(bp.file_title)
        base_issues = []

    text = base_text
    for book in sorted(bp.books, key=lambda b: b.number):
        text = splice_book(text, render_book(book), book.number)

    try:
        new_issues, _ = check_file_text(text)
    except ParseError as exc:
        out(f"[ERROR] hasil sisipan tidak valid: {exc}")
        return 1

    known = {_key(i) for i in base_issues}
    fresh = [i for i in new_issues if i.level == ERROR and _key(i) not in known]
    legacy = [i for i in new_issues if i.level == ERROR and _key(i) in known]
    warnings = [i for i in new_issues if i.level == WARN]
    n_info = sum(1 for i in new_issues if i.level == INFO)

    out("Buku yang disisipkan:")
    for line in summarize(sorted(bp.books, key=lambda b: b.number)):
        out(line)
    out(f"Temuan ERROR lama (sudah ada sebelumnya, tidak memblokir): {len(legacy)}")
    out(f"Peringatan (WARN): {len(warnings)}; INFO (rujukan belum dapat diverifikasi): {n_info}")
    for issue in warnings:
        out("  " + str(issue))
    if fresh:
        out(f"DITOLAK: {len(fresh)} temuan ERROR baru. Berkas tidak ditulis.")
        for issue in fresh:
            out("  " + str(issue))
        return 1

    if dry_run:
        out("DRY-RUN: berkas tidak ditulis.")
        return 0
    _write_atomic(target, text)
    out(f"DITULIS: {target}")
    return 0


def export_books(target: str, numbers: Optional[List[int]], out_spec: str, file_title_default: Optional[str] = None) -> int:
    """Ekspor buku dari berkas Blueprint ke spec JSON (dapat disunting lalu dijalankan lagi)."""
    from .model import dump_spec
    with open(target, encoding="utf-8") as fh:
        text = fh.read()
    layout = split_file(text)
    books = []
    for n, start, end in layout.segments:
        if numbers and n not in numbers:
            continue
        try:
            books.append(parse_segment(text, start, end))
        except ParseError as exc:
            print(f"[WARN] Buku {n:02d} dilewati: layout tidak kanonik ({exc})")
    if numbers and len(books) != len(numbers):
        print("[ERROR] sebagian buku yang diminta tidak ditemukan atau tidak kanonik")
        return 2
    bp = Blueprint(books=books, file_title=layout.title or file_title_default)
    dump_spec(bp, out_spec)
    print(f"Diekspor {len(books)} buku ke {out_spec}")
    return 0


def scaffold(number: int, title: str, bab_count: int, subbab_counts: List[int],
             file_title: Optional[str] = None) -> Blueprint:
    """Kerangka spec dengan jumlah bab dan subbab yang ditentukan. Isi dikosongkan.

    Kerangka sengaja tidak lolos validasi sampai setiap kolom diisi, sehingga
    tidak ada placeholder yang bisa lolos ke berkas.
    """
    if len(subbab_counts) == 1:
        subbab_counts = subbab_counts * bab_count
    if len(subbab_counts) != bab_count:
        raise SpecError(f"jumlah nilai subbab ({len(subbab_counts)}) harus sama dengan jumlah bab ({bab_count})")
    from .model import Bab, Subbab
    book = Buku(number=number, title=title, meta={label: "" for label in rules.META_REQUIRED})
    for c in range(1, bab_count + 1):
        bab = Bab(number=c, title="", fokus="", capaian="", batas="")
        for s in range(subbab_counts[c - 1]):
            bab.subbab.append(Subbab(title="", brief={label: "" for label in rules.BRIEF_LABELS}))
        book.bab.append(bab)
    return Blueprint(books=[book], file_title=file_title)
