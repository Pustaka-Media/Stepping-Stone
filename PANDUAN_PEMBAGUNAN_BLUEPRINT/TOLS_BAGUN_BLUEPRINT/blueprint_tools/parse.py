"""Parser Markdown Blueprint ke model. Kebalikan dari render.py.

Parser hanya menerima layout yang ditetapkan Operator 2026-10-16:

    # Judul buku

    <details>
    <summary><strong>Bab 1: judul bab</strong></summary>

    **Catatan:** satu paragraf

    <details>
    <summary><strong>A. judul subbab</strong></summary>

    **Catatan:** satu paragraf

    **Brief:**
    - **Tujuan:** ...

    </details>

    </details>

Layout lama (bagian `## DAFTAR JUDUL EBOOK`, pembungkus `<details>` per buku
dengan `Buku NN:`, metadata buku, serta `**Fokus bab:**`, `**Capaian bab:**`,
`**Batas bab:**`) sudah dicabut dan tidak diterima lagi.

Berkas warisan yang memuat lebih dari satu buku memakai heading tingkat-2 per
buku dan dipisahkan `---`. Nomor buku pada berkas semacam itu mengikuti urutan
kemunculannya. Pada berkas satu buku, nomor tidak tertulis di dalam berkas,
sehingga pemanggil dapat menyatakannya lewat `nomor_buku`, misalnya diambil
dari nama berkas `Blueprint Buku 03.md`.

Penyimpangan (komentar HTML, heading tambahan, toggle tidak seimbang, Brief
tanpa label lengkap) menghasilkan ParseError dengan posisi baris.
"""

from __future__ import annotations

import re

from . import rules
from .model import Bab, Blueprint, Buku, Subbab


class ParseError(ValueError):
    pass


_HEADER_RE = re.compile(r"# (?P<title>[^\n]+)\n\n")
_BOOK_HEAD_RE = re.compile(r"(?m)^## (?P<t>[^\n]+)\n\n")
_BAB_RE = re.compile(
    r"<details>\n<summary><strong>Bab (?P<n>\d+): (?P<t>[^\n]*?)</strong></summary>\n\n"
    r"(?:\*\*Batas bab:\*\*(?: (?P<b>[^\n]*))?\n\n)?"
    r"\*\*Catatan:\*\*(?: (?P<c>[^\n]*))?\n\n"
)
_SUB_RE = re.compile(
    r"<details>\n<summary><strong>(?P<l>[A-Z])\. (?P<t>[^\n]*?)</strong></summary>\n\n"
    r"\*\*Catatan:\*\*(?: (?P<c>[^\n]*))?\n\n"
    r"\*\*Brief:\*\*\n"
)
_ITEM_RE = re.compile(r"- \*\*(?P<k>[^*:\n]+?):\*\* (?P<v>[^\n]*)\n")
_SUB_CLOSE_RE = re.compile(r"\n</details>\n+")          # penutup subbab (Brief diakhiri baris kosong)
_CLOSE_RE = re.compile(r"</details>\n*")                # penutup bab
_PEMISAH_RE = re.compile(r"---\n*")                     # pemisah antar buku pada berkas warisan


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _fail(text: str, pos: int, msg: str):
    raise ParseError(f"baris {_line_of(text, pos)}: {msg}")


def _parse_bab_list(text: str, pos: int, akhir: int):
    """Parse deretan toggle Bab sampai `akhir`. Mengembalikan (daftar bab, pos)."""
    daftar = []
    while pos < akhir:
        bm = _BAB_RE.match(text, pos)
        if not bm:
            _fail(text, pos, "awal bab tidak dikenali (harus toggle Bab N lalu '**Catatan:**')")
        bab = Bab(number=int(bm.group("n")), title=bm.group("t"),
                  catatan=(bm.group("c") or ""), batas=(bm.group("b") or ""))
        pos = bm.end()
        while not text.startswith("</details>", pos):
            sm = _SUB_RE.match(text, pos)
            if not sm:
                _fail(text, pos, "awal subbab tidak dikenali (harus toggle huruf, '**Catatan:**', lalu '**Brief:**')")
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
            bab.subbab.append(Subbab(title=sm.group("t"), brief=brief,
                                     catatan=(sm.group("c") or "")))
        cm = _CLOSE_RE.match(text, pos)
        if not cm:
            _fail(text, pos, "penutup bab tidak ditemukan")
        pos = cm.end()
        daftar.append(bab)
    return daftar, pos


def _potong_pemisah(text: str, pos: int, akhir: int):
    """Buang pemisah `---` antar buku di ujung segmen."""
    sisa = text[pos:akhir]
    m = _PEMISAH_RE.fullmatch(sisa)
    return pos if m else None


class FileLayout:
    """Pemecahan berkas menjadi header dan segmen buku mentah.

    Setiap segmen menyimpan nomor buku serta batas awal dan akhirnya, sehingga
    buku yang tidak kanonik tetap dapat dipertahankan utuh.
    """

    def __init__(self, title: str, header_end: int, segments: list, multi: bool = False):
        self.title = title
        self.header_end = header_end
        self.segments = segments  # list of (number, start, end)
        self.multi = multi        # True bila berkas memuat lebih dari satu buku


def split_file(text: str, nomor_buku: int | None = None) -> FileLayout:
    hm = _HEADER_RE.match(text)
    if not hm:
        raise ParseError("header berkas harus '# Judul' sebagai baris pertama")
    judul = hm.group("title")
    heads = list(_BOOK_HEAD_RE.finditer(text, hm.end()))
    if not heads:
        return FileLayout(judul, hm.end(), [(nomor_buku or 1, hm.end(), len(text))], multi=False)
    segments = []
    for i, m in enumerate(heads):
        awal = m.start()
        akhir = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        segments.append((i + 1, awal, akhir))
    return FileLayout(judul, hm.end(), segments, multi=True)


def parse_segment(text: str, start: int, end: int, nomor: int | None = None,
                  judul: str | None = None) -> Buku:
    """Parse satu segmen buku secara ketat; melempar ParseError bila tidak kanonik."""
    pos = start
    m = _BOOK_HEAD_RE.match(text, pos)
    if m and m.end() <= end:
        judul_buku = m.group("t").strip()
        nomor_buku = nomor if nomor is not None else 1
        pos = m.end()
    else:
        if judul is None:
            raise ParseError("judul buku tidak diketahui: segmen tidak diawali '## ' dan judul berkas tidak diberikan")
        judul_buku = judul
        nomor_buku = nomor if nomor is not None else 1
    # Ujung segmen boleh berupa pemisah '---' milik buku berikutnya.
    batas = end
    pm = _PEMISAH_RE.match(text, max(pos, end - 5))
    if pm and pm.end() >= end:
        batas = pm.start()
    daftar, pos = _parse_bab_list(text, pos, batas)
    sisa = text[pos:end].strip()
    if sisa and sisa != "---":
        raise ParseError("ada teks yang tidak dikenali sesudah buku")
    return Buku(number=nomor_buku, title=judul_buku, bab=daftar)


def parse_file(text: str, nomor_buku: int | None = None) -> Blueprint:
    """Parse berkas Blueprint lengkap. Melempar ParseError bila layout menyimpang."""
    layout = split_file(text, nomor_buku)
    bp = Blueprint(books=[], file_title=layout.title)
    for nomor, awal, akhir in layout.segments:
        bp.books.append(parse_segment(text, awal, akhir, nomor=nomor, judul=layout.title))
    return bp


def parse_book_block(text: str, nomor: int = 1, judul: str = "") -> Buku:
    """Parse satu blok buku (tanpa header berkas)."""
    return parse_segment(text, 0, len(text), nomor=nomor, judul=judul or None)
