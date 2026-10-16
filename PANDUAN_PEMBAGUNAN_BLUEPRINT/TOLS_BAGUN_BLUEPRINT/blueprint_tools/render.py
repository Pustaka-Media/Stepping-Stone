"""Render model Blueprint ke Markdown dengan layout Operator 2026-10-16.

Layout ini ditetapkan Operator menggantikan layout lama yang memakai bagian
`## DAFTAR JUDUL EBOOK` dan pembungkus `<details>` per buku. Polanya:

    # Judul buku

    <details>
    <summary><strong>Bab 1: judul bab</strong></summary>

    **Catatan:** satu paragraf yang dibangun Executor, diaudit Auditor

    <details>
    <summary><strong>A. judul subbab</strong></summary>

    **Catatan:** satu paragraf

    **Brief:**
    - **Tujuan:** ...
    ... sepuluh label Pasal 8 ...

    </details>

    </details>

Satu berkas memuat satu buku, jadi judul buku adalah heading tingkat-1 berkas
dan tidak ada lagi metadata buku di antara judul dan Bab 1. Berkas warisan yang
memuat lebih dari satu buku memakai heading tingkat-2 per buku dan dipisahkan
`---`, supaya isinya tetap dapat dipindahkan tanpa kehilangan apa pun.

parse.py memakai layout yang sama, sehingga `render(parse(teks)) == teks`
adalah uji konformansi layout.
"""

from __future__ import annotations

from . import rules
from .model import Blueprint, Buku, letter


def catatan(value: str) -> str:
    """Satu paragraf `**Catatan:**`. Nilai kosong dirender tanpa spasi gantung."""
    return f"**Catatan:** {value}\n\n" if value else "**Catatan:**\n\n"


def baris_batas(value: str) -> str:
    """Baris `**Batas bab:**` (putusan Operator P-3, 2026-10-17).

    Dicetak hanya bila kolom `batas` pada bab tidak kosong, sehingga berkas warisan
    seperti `Aljabar.md` tetap identik byte. Teks yang dicetak wajib singkat; rujukan
    pemilik tingkat bab yang tidak dapat digantikan Brief tetap dipertahankan.
    """
    return f"**Batas bab:** {value}\n\n" if value else ""


def render_bab(bab) -> str:
    out = [f"<details>\n<summary><strong>Bab {bab.number}: {bab.title}</strong></summary>\n\n"]
    out.append(baris_batas(bab.batas))
    out.append(catatan(bab.catatan))
    for index, sub in enumerate(bab.subbab):
        out.append(f"<details>\n<summary><strong>{letter(index)}. {sub.title}</strong></summary>\n\n")
        out.append(catatan(sub.catatan))
        out.append("**Brief:**\n")
        for label in rules.BRIEF_LABELS:
            out.append(f"- **{label}:** {sub.brief.get(label, '')}\n")
        out.append("\n</details>\n\n")
    out.append("</details>\n\n")
    return "".join(out)


def render_book(book: Buku) -> str:
    """Isi satu buku: bab demi bab, tanpa pembungkus dan tanpa metadata buku."""
    return "".join(render_bab(bab) for bab in book.bab)


def render_header(title: str) -> str:
    return f"# {title}\n\n"


def render_book_heading(book: Buku) -> str:
    return f"## {book.title}\n\n"


def render_file(bp: Blueprint) -> str:
    if not bp.books:
        return render_header(bp.file_title or "")
    if len(bp.books) == 1:
        book = bp.books[0]
        judul = bp.file_title or book.title
        return render_header(judul) + render_book(book)
    out = [render_header(bp.file_title or "")]
    for index, book in enumerate(bp.books):
        if index:
            out.append("---\n\n")
        out.append(render_book_heading(book))
        out.append(render_book(book))
    return "".join(out)
