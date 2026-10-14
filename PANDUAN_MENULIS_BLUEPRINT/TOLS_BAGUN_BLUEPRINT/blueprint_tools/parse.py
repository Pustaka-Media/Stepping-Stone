"""Parser Markdown Blueprint ke model. Kebalikan dari render.py.

Parser hanya menerima layout yang dihasilkan render.py. Penyimpangan
(komentar HTML, heading tambahan, toggle tidak seimbang, Brief tanpa
label lengkap) menghasilkan ParseError dengan posisi baris.
"""

from __future__ import annotations

import re

from . import rules
from .model import Bab, Blueprint, Buku, Subbab


class ParseError(ValueError):
    pass


_HEADER_RE = re.compile(r"# (?P<title>[^\n]+)\n\n## DAFTAR JUDUL EBOOK\n\n")
_BOOK_RE = re.compile(r"<details>\n<summary><strong>Buku (?P<n>\d+): (?P<t>[^\n]*?)</strong></summary>\n\n")
_META_RE = re.compile(r"\*\*(?P<k>[^*\n]+?):\*\* (?P<v>[^\n]*)\n\n")
_BAB_RE = re.compile(
    r"<details>\n<summary><strong>Bab (?P<n>\d+): (?P<t>[^\n]*?)</strong></summary>\n\n"
    r"\*\*Fokus bab:\*\* (?P<f>[^\n]*)\n\n"
    r"\*\*Capaian bab:\*\* (?P<c>[^\n]*)\n\n"
    r"\*\*Batas bab:\*\* (?P<b>[^\n]*)\n\n"
)
_SUB_RE = re.compile(
    r"<details>\n<summary><strong>(?P<l>[A-Z])\. (?P<t>[^\n]*?)</strong></summary>\n\n\*\*Brief:\*\*\n"
)
_ITEM_RE = re.compile(r"- \*\*(?P<k>[^*\n]+?):\*\* (?P<v>[^\n]*)\n")
_SUB_CLOSE_RE = re.compile(r"\n</details>\n+")          # penutup subbab (Brief diakhiri baris kosong)
_CLOSE_RE = re.compile(r"</details>\n*")                    # penutup bab atau buku (toleran baris kosong)
_BOOK_CLOSE_RE = re.compile(r"</details>\n+---\n*")       # penutup buku + pemisah ---


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _fail(text: str, pos: int, msg: str):
    raise ParseError(f"baris {_line_of(text, pos)}: {msg}")


def _parse_book(text: str, pos: int):
    m = _BOOK_RE.match(text, pos)
    if not m:
        _fail(text, pos, "awal buku tidak dikenali")
    book = Buku(number=int(m.group("n")), title=m.group("t"), meta={})
    pos = m.end()
    # Metadata buku: baris **Label:** nilai sebelum bab pertama.
    while not text.startswith("<details>", pos):
        mm = _META_RE.match(text, pos)
        if not mm:
            _fail(text, pos, "metadata buku tidak dikenali")
        if mm.group("k") in book.meta:
            _fail(text, pos, f"label metadata ganda: {mm.group('k')}")
        book.meta[mm.group("k")] = mm.group("v")
        pos = mm.end()
    # Bab-bab sampai penutup buku.
    while True:
        if _BOOK_CLOSE_RE.match(text, pos):
            break
        bm = _BAB_RE.match(text, pos)
        if not bm:
            _fail(text, pos, "awal bab tidak dikenali (harus Bab N dengan Fokus, Capaian, Batas)")
        bab = Bab(number=int(bm.group("n")), title=bm.group("t"),
                  fokus=bm.group("f"), capaian=bm.group("c"), batas=bm.group("b"))
        pos = bm.end()
        # Subbab-subbab sampai penutup bab.
        while not text.startswith("</details>", pos):
            sm = _SUB_RE.match(text, pos)
            if not sm:
                _fail(text, pos, "awal subbab tidak dikenali")
            pos = sm.end()
            brief = {}
            for _ in rules.BRIEF_LABELS:
                im = _ITEM_RE.match(text, pos)
                if not im:
                    _fail(text, pos, "Brief tidak lengkap atau tidak berurutan")
                key = im.group("k")
                if key in brief:
                    _fail(text, pos, f"label Brief ganda: {key}")
                brief[key] = im.group("v")
                pos = im.end()
            if list(brief) != list(rules.BRIEF_LABELS):
                _fail(text, pos, "urutan label Brief tidak sesuai standar")
            sc = _SUB_CLOSE_RE.match(text, pos)
            if not sc:
                _fail(text, pos, "penutup subbab tidak ditemukan")
            pos = sc.end()
            bab.subbab.append(Subbab(title=sm.group("t"), brief=brief))
        cm = _CLOSE_RE.match(text, pos)
        pos = cm.end()
        book.bab.append(bab)
    bc = _BOOK_CLOSE_RE.match(text, pos)
    pos = bc.end()
    return book, pos


def parse_file(text: str) -> Blueprint:
    """Parse berkas Blueprint lengkap. Melempar ParseError bila layout menyimpang."""
    hm = _HEADER_RE.match(text)
    if not hm:
        raise ParseError("header berkas harus '# Judul' lalu '## DAFTAR JUDUL EBOOK'")
    bp = Blueprint(books=[], file_title=hm.group("title"))
    pos = hm.end()
    while pos < len(text):
        book, pos = _parse_book(text, pos)
        bp.books.append(book)
    return bp


def parse_book_block(text: str) -> Buku:
    """Parse satu blok buku (tanpa header berkas)."""
    book, pos = _parse_book(text, 0)
    if pos != len(text):
        raise ParseError("ada teks sesudah blok buku")
    return book


_BOOK_START_RE = re.compile(r"<details>\n<summary><strong>Buku (\d+): ")


class FileLayout:
    """Pemecahan berkas menjadi header dan segmen buku mentah.

    Setiap segmen menyimpan nomor buku dan teks aslinya, sehingga buku yang
    tidak kanonik tetap dapat dipertahankan utuh saat buku lain disisipkan.
    """

    def __init__(self, title: str, header_end: int, segments: list):
        self.title = title
        self.header_end = header_end
        self.segments = segments  # list of (number, start, end)


def split_file(text: str) -> FileLayout:
    hm = _HEADER_RE.match(text)
    if not hm:
        raise ParseError("header berkas harus '# Judul' lalu '## DAFTAR JUDUL EBOOK'")
    starts = [(m.start(), int(m.group(1))) for m in _BOOK_START_RE.finditer(text)]
    segments = []
    for i, (pos, number) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
        segments.append((number, pos, end))
    return FileLayout(hm.group("title"), hm.end(), segments)


def parse_segment(text: str, start: int, end: int) -> Buku:
    """Parse satu segmen buku secara ketat; melempar ParseError bila tidak kanonik."""
    book, pos = _parse_book(text[start:end], 0)
    if pos != end - start:
        raise ParseError("ada teks yang tidak dikenali sesudah buku")
    return book
