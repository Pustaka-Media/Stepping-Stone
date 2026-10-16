"""Pembangun data uji sintetis. Teks unik per item, hanya untuk uji (bukan isi Blueprint)."""

import os
import sys

TOOLS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from blueprint_tools import rules  # noqa: E402
from blueprint_tools.model import Bab, Blueprint, Buku, Subbab  # noqa: E402

REPO_ALJABAR = os.path.abspath(os.path.join(
    TOOLS_DIR, "..", "..", "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Aljabar.md"))

# Katalog per-buku Calculus (layout Operator 2026-10-16): satu berkas satu buku,
# nomor buku dibaca dari nama berkas `Blueprint Buku NN.md`.
REPO_CALCULUS = os.path.abspath(os.path.join(
    TOOLS_DIR, "..", "..", "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Calculus",
    "01. Fondasi dan Kalkulus Diferensial"))


def make_book(number: int, sub_counts, tag: str = "") -> Buku:
    """Buku sintetis dengan jumlah bab = len(sub_counts) dan subbab per bab sesuai daftar."""
    book = Buku(number=number, title=f"Judul uji buku {number}",
                meta={"Fokus": f"Fokus uji buku {number} {tag}".strip(),
                      "Tujuan buku": f"Tujuan uji buku {number} {tag}".strip(),
                      "Cakupan": f"Cakupan uji buku {number} {tag}".strip(),
                      "Batas cakupan": f"Batas uji buku {number} {tag}".strip()})
    for c, n_sub in enumerate(sub_counts, start=1):
        bab = Bab(number=c, title=f"Bab uji {c} buku {number} {tag}".strip(),
                  fokus=f"Fokus bab {c} buku {number} {tag} membahas topik nomor {c}.",
                  capaian=f"Capaian bab {c} buku {number} {tag}: pembaca memahami topik nomor {c}.",
                  batas=f"Batas bab {c} buku {number} {tag}: hanya topik nomor {c} saja.")
        for s in range(n_sub):
            brief = {}
            for k, label in enumerate(rules.BRIEF_LABELS):
                text = (f"Uraian unik buku {number} bab {c} subbab {s} item {k} {tag}: "
                        f"pembahasan spesifik untuk {label.lower()} dengan detail nomor {c}-{s}-{k}.").replace("  ", " ")
                brief[label] = text
            # Keterkaitan merujuk bab lain yang valid (bukan diri sendiri).
            other = 1 if c != 1 else 2
            if len(sub_counts) >= 2:
                brief["Keterkaitan"] = (f"Bab {other} buku ini, Subbab A untuk prasyarat topik nomor {other}; "
                                        f"unik untuk buku {number} bab {c} subbab {s} {tag}.").replace("  ", " ")
            bab.subbab.append(Subbab(title=f"Subbab uji {s} bab {c} buku {number} {tag}".strip(), brief=brief))
        book.bab.append(bab)
    return book


def make_blueprint(books, file_title="Uji") -> Blueprint:
    return Blueprint(books=list(books), file_title=file_title)
