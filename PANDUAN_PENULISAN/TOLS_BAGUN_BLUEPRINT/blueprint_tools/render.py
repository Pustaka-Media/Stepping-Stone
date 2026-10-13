"""Render model Blueprint ke Markdown dengan layout yang sama dengan Aljabar.md.

Layout ini harus identik byte per byte dengan berkas referensi. parse.py
memakai layout yang sama, sehingga render(parse(teks)) == teks adalah uji
konformansi layout.
"""

from __future__ import annotations

from . import rules
from .model import Blueprint, Buku, letter


def render_book(book: Buku) -> str:
    out = [f"<details>\n<summary><strong>Buku {book.number:02d}: {book.title}</strong></summary>\n\n"]
    for label, value in book.meta.items():
        out.append(f"**{label}:** {value}\n\n")
    for bab in book.bab:
        out.append(f"<details>\n<summary><strong>Bab {bab.number}: {bab.title}</strong></summary>\n\n")
        out.append(
            f"**Fokus bab:** {bab.fokus}\n\n"
            f"**Capaian bab:** {bab.capaian}\n\n"
            f"**Batas bab:** {bab.batas}\n\n"
        )
        for index, sub in enumerate(bab.subbab):
            out.append(
                f"<details>\n<summary><strong>{letter(index)}. {sub.title}</strong></summary>\n\n"
                "**Brief:**\n"
            )
            for label in rules.BRIEF_LABELS:
                out.append(f"- **{label}:** {sub.brief.get(label, '')}\n")
            out.append("\n</details>\n\n")
        out.append("</details>\n\n")
    out.append("</details>\n\n---\n\n")
    return "".join(out)


def render_header(file_title: str) -> str:
    return f"# {file_title}\n\n## {rules.DAFTAR_HEADING}\n\n"


def render_file(bp: Blueprint) -> str:
    if bp.file_title is None:
        raise ValueError("file_title wajib untuk merender berkas penuh")
    return render_header(bp.file_title) + "".join(render_book(b) for b in bp.books)
