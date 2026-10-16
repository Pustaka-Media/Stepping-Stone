"""Jalur tunggal pembangunan Blueprint.

    spec.json -> validasi spec -> render buku -> sisip ke berkas -> validasi berkas
              -> (hanya jika tidak ada temuan BARU) tulis atomik

Temuan yang sudah ada di berkas sebelum perubahan dilaporkan sebagai
'lama' dan tidak menghalangi penulisan. Hanya temuan baru yang menolak.
"""

from __future__ import annotations

import os
import re
import tempfile
from typing import Dict, List, Optional, Tuple

from . import rules
from .model import Blueprint, Buku, SpecError, blueprint_to_dict, letter, load_spec
from .parse import ParseError, parse_segment, split_file
from .render import render_file, render_header
from .validate import ERROR, INFO, WARN, Issue, check_file_text, check_spec, errors


_RE_NOMOR_BERKAS = re.compile(r"Blueprint Buku (\d+)\.md$")


def nomor_dari_nama(target: str) -> Optional[int]:
    """Nomor buku yang tersirat pada nama berkas per-buku, atau None.

    Layout Operator 2026-10-16 tidak menuliskan nomor buku di dalam berkas satu
    buku, jadi nomornya dibaca dari nama berkas `Blueprint Buku NN.md`.
    """
    m = _RE_NOMOR_BERKAS.search(os.path.basename(target))
    return int(m.group(1)) if m else None


def baca_buku_target(target: str, nomor: Optional[int]):
    """Baca berkas target menjadi (judul, {nomor: Buku}, multi). Segmen kosong dilewati.

    Mengembalikan (None, {}, False) bila berkas belum ada.
    """
    if not os.path.exists(target):
        return None, {}, False
    with open(target, encoding="utf-8") as fh:
        text = fh.read()
    layout = split_file(text, nomor)
    books: Dict[int, Buku] = {}
    for n, awal, akhir in layout.segments:
        try:
            books[n] = parse_segment(text, awal, akhir, nomor=n, judul=layout.title)
        except ParseError:
            # Segmen belum memuat bab (berkas baru berheader). Tidak ada isi yang
            # perlu dipertahankan, jadi dilewati tanpa mengubah apa pun.
            continue
    return layout.title, books, layout.multi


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

    if len(bp.books) > 1 and not (bp.file_title or "").strip():
        # Penjaga yang dipulihkan pada 1.1.0 (amar A-17). Pada berkas satu buku judul
        # berkas adalah judul buku itu sendiri, jadi `file_title` boleh kosong; pada
        # spec multi-buku judul berkas tidak dapat ditebak dan wajib dinyatakan.
        out(f"[ERROR] spec: memuat {len(bp.books)} buku tetapi 'file_title' kosong; "
            f"judul berkas warisan multi-buku tidak dapat ditebak.")
        return 2

    nomor = nomor_dari_nama(target)
    try:
        judul_lama, buku_lama, multi = baca_buku_target(target, nomor)
    except ParseError as exc:
        out(f"[ERROR] berkas target: {exc}")
        return 2

    if multi:
        # Penjaga baru 1.1.0 (amar A-17). Pada berkas warisan multi-buku nomor buku
        # dibaca dari URUTAN kemunculan (parse.py), bukan dari isi berkas, sehingga
        # peleburan berdasar nomor tidak dapat dipercaya: menyisipkan buku bernomor
        # baru menomori ulang buku lama dan diam-diam menghilangkan isinya. Karena
        # itu penggantian hanya diizinkan bila judul buku pada segmen bernomor itu
        # SAMA dengan judul buku di spec (identitas dipastikan lewat judul), dan
        # penyisipan ditolak. Sejak layout Operator 2026-10-16 buku baru wajib masuk
        # berkas per-buku `Blueprint Buku NN.md`; ini sekaligus penjaga mesin atas
        # berkas katalog warisan yang dilindungi Operator dari suntingan.
        for book in sorted(bp.books, key=lambda b: b.number):
            lama = buku_lama.get(book.number)
            if lama is None:
                out(f"[ERROR] berkas target warisan multi-buku tidak memuat buku bernomor "
                    f"{book.number}; nomor buku di berkas semacam itu dibaca dari urutan "
                    f"kemunculan, jadi menyisipkannya akan menomori ulang buku yang sudah "
                    f"ada. Tulis ke berkas per-buku `Blueprint Buku NN.md`. "
                    f"Berkas target tidak diubah.")
                return 2
            if lama.title.strip() != book.title.strip():
                out(f"[ERROR] berkas target warisan multi-buku: segmen bernomor {book.number} "
                    f"berjudul '{lama.title}', sedangkan spec berjudul '{book.title}'. Nomor "
                    f"buku di berkas semacam itu dibaca dari urutan kemunculan, bukan dari "
                    f"isi, sehingga penggantian ini tidak dapat dipastikan tidak menimpa buku "
                    f"lain. Berkas target tidak diubah.")
                return 2

    if os.path.exists(target):
        with open(target, encoding="utf-8") as fh:
            base_text = fh.read()
        base_issues, _ = check_file_text(base_text, nomor)
    else:
        base_text = render_header(bp.file_title or (bp.books[0].title if bp.books else ""))
        base_issues = []

    # Lebur: buku dari spec mengganti buku bernomor sama, buku lain dipertahankan.
    gabung: Dict[int, Buku] = dict(buku_lama)
    for book in bp.books:
        gabung[book.number] = book
    urutan = [gabung[n] for n in sorted(gabung)]
    if len(urutan) == 1:
        # Satu berkas satu buku: judul berkas adalah judul buku itu sendiri,
        # jadi file_title sengaja dikosongkan dan render_file memakai book.title.
        judul_berkas = None
    else:
        # Berkas warisan multi-buku: pertahankan judul berkas yang sudah ada.
        judul_berkas = judul_lama or bp.file_title
    text = render_file(Blueprint(books=urutan, file_title=judul_berkas))

    try:
        new_issues, _ = check_file_text(text, nomor)
    except ParseError as exc:
        out(f"[ERROR] hasil render tidak valid: {exc}")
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
    nomor = nomor_dari_nama(target)
    layout = split_file(text, nomor)
    books = []
    for n, start, end in layout.segments:
        if numbers and n not in numbers:
            continue
        try:
            books.append(parse_segment(text, start, end, nomor=n, judul=layout.title))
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
    book = Buku(number=number, title=title)
    for c in range(1, bab_count + 1):
        bab = Bab(number=c, title="", catatan="")
        for s in range(subbab_counts[c - 1]):
            bab.subbab.append(Subbab(title="", catatan="",
                                     brief={label: "" for label in rules.BRIEF_LABELS}))
        book.bab.append(bab)
    return Blueprint(books=[book], file_title=file_title)
