"""Model data Blueprint dan konversi dari/ke spec JSON.

Spec JSON (ditulis agent, satu berkas per buku atau per kumpulan buku):

{
  "file_title": "Aljabar",                  (opsional; wajib bila berkas baru)
  "books": [
    {
      "number": 14,
      "title": "Teori Lapangan dan Ekstensi: ...",
      "bab": [
        {
          "number": 1,
          "title": "Lapangan dan sublapangan",
          "catatan": "satu paragraf yang dibangun Executor",
          "subbab": [
            {"title": "Definisi lapangan",
             "catatan": "satu paragraf",
             "brief": {"Tujuan": "...", "Cakupan": "...", ... 10 label ...}}
          ]
        }
      ]
    }
  ]
}

Jumlah bab dan jumlah subbab per bab bebas (lihat rules.py untuk minimum).

Field layout lama masih diterima dan disimpan: `meta` pada buku, serta `fokus`,
`capaian`, dan `batas` pada bab. Sejak Operator menetapkan layout baru 2026-10-16
`fokus` dan `capaian` tidak dirender lagi, tetapi tidak dibuang, supaya isi lama tetap
ada di spec dan dapat dipakai sebagai bahan membangun `catatan`. Kolom `batas` KEMBALI
dirender sejak putusan Operator P-3 pada 2026-10-17: satu baris `**Batas bab:**` di
bawah judul bab, hanya bila kolom itu tidak kosong, dan teksnya wajib singkat.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from . import rules


class SpecError(ValueError):
    """Spec JSON tidak dapat dibaca dengan struktur yang diharapkan."""


@dataclass
class Subbab:
    title: str
    brief: Dict[str, str]
    # Satu paragraf di bawah judul subbab, sebelum Brief (layout Operator 2026-10-16).
    # Boleh kosong selama masa migrasi; jumlahnya wajib dilaporkan sampai terisi.
    catatan: str = ""


@dataclass
class Bab:
    number: int
    title: str
    # Satu paragraf di bawah judul bab (layout Operator 2026-10-16). Karangan
    # Executor, diaudit Auditor.
    catatan: str = ""
    # fokus/capaian adalah field layout LAMA. Tidak dirender lagi sejak layout
    # Operator 2026-10-16, tetapi tetap diterima dan disimpan di spec supaya isi
    # lama tidak hilang dan dapat dipakai sebagai bahan membangun Catatan.
    fokus: str = ""
    capaian: str = ""
    # batas dirender kembali sebagai baris `**Batas bab:**` sejak putusan Operator
    # P-3 (2026-10-17), bila tidak kosong; lihat render.baris_batas.
    batas: str = ""
    subbab: List[Subbab] = field(default_factory=list)


@dataclass
class Buku:
    number: int
    title: str
    # meta adalah metadata buku layout LAMA (Fokus, Level, Posisi dalam seri, ...).
    # Tidak dirender lagi pada layout Operator 2026-10-16, tetapi tetap diterima
    # dan disimpan di spec supaya 5.706 karakter META Buku 01 dan 240 label META
    # Aljabar tidak hilang.
    meta: Dict[str, str] = field(default_factory=dict)
    bab: List[Bab] = field(default_factory=list)


@dataclass
class Blueprint:
    books: List[Buku]
    file_title: Optional[str] = None


def letter(index: int) -> str:
    """Label subbab: 0 -> A, 1 -> B, dst."""
    return chr(ord("A") + index)


def _need(obj: dict, key: str, where: str):
    if not isinstance(obj, dict) or key not in obj:
        raise SpecError(f"{where}: field '{key}' wajib ada")
    return obj[key]


def _str(value, where: str) -> str:
    if not isinstance(value, str):
        raise SpecError(f"{where}: harus berupa teks")
    return value


def blueprint_from_dict(data: dict) -> Blueprint:
    if not isinstance(data, dict):
        raise SpecError("akar spec harus berupa objek JSON")
    books_raw = _need(data, "books", "spec")
    if not isinstance(books_raw, list):
        raise SpecError("spec.books harus berupa daftar")
    books = []
    for bi, b in enumerate(books_raw):
        bw = f"books[{bi}]"
        number = _need(b, "number", bw)
        if not isinstance(number, int):
            raise SpecError(f"{bw}.number harus bilangan bulat")
        bw = f"Buku {number}"
        meta_raw = b.get("meta", {})
        if not isinstance(meta_raw, dict):
            raise SpecError(f"{bw}.meta harus objek")
        meta = {str(k): _str(v, f"{bw}.meta[{k}]") for k, v in meta_raw.items()}
        book = Buku(number=number, title=_str(_need(b, "title", bw), f"{bw}.title"), meta=meta)
        for ci, c in enumerate(_need(b, "bab", bw) or []):
            cw = f"{bw} bab[{ci}]"
            cnum = _need(c, "number", cw)
            cw = f"{bw} Bab {cnum}"
            bab = Bab(
                number=cnum,
                title=_str(_need(c, "title", cw), f"{cw}.title"),
                catatan=_str(c.get("catatan", ""), f"{cw}.catatan"),
                fokus=_str(c.get("fokus", ""), f"{cw}.fokus"),
                capaian=_str(c.get("capaian", ""), f"{cw}.capaian"),
                batas=_str(c.get("batas", ""), f"{cw}.batas"),
            )
            for si, s in enumerate(_need(c, "subbab", cw) or []):
                sw = f"{cw} subbab[{si}]"
                brief_raw = _need(s, "brief", sw)
                if not isinstance(brief_raw, dict):
                    raise SpecError(f"{sw}.brief harus objek berlabel")
                bab.subbab.append(Subbab(
                    title=_str(_need(s, "title", sw), f"{sw}.title"),
                    brief={str(k): _str(v, f"{sw}.brief[{k}]") for k, v in brief_raw.items()},
                    catatan=_str(s.get("catatan", ""), f"{sw}.catatan"),
                ))
            book.bab.append(bab)
        books.append(book)
    file_title = data.get("file_title")
    if file_title is not None and not isinstance(file_title, str):
        raise SpecError("spec.file_title harus teks")
    return Blueprint(books=books, file_title=file_title)


def blueprint_to_dict(bp: Blueprint) -> dict:
    out: dict = {}
    if bp.file_title is not None:
        out["file_title"] = bp.file_title
    out["books"] = []
    for b in bp.books:
        if b.meta:
            meta: Dict[str, str] = dict(b.meta)
        else:
            meta = {}
        bab_out = []
        for c in b.bab:
            satu = {"number": c.number, "title": c.title, "catatan": c.catatan}
            # field layout lama dipertahankan bila masih berisi, supaya ekspor
            # bolak-balik tidak membuang bahan untuk membangun Catatan.
            for nama in ("fokus", "capaian", "batas"):
                nilai = getattr(c, nama)
                if nilai:
                    satu[nama] = nilai
            satu["subbab"] = [
                {"title": s.title, "catatan": s.catatan, "brief": dict(s.brief)} for s in c.subbab
            ]
            bab_out.append(satu)
        buku_out = {"number": b.number, "title": b.title}
        if meta:
            buku_out["meta"] = meta
        buku_out["bab"] = bab_out
        out["books"].append(buku_out)
    return out


def load_spec(path: str) -> Blueprint:
    with open(path, encoding="utf-8") as fh:
        try:
            data = json.load(fh)
        except json.JSONDecodeError as exc:
            raise SpecError(f"{path}: JSON tidak valid ({exc})") from exc
    return blueprint_from_dict(data)


def dump_spec(bp: Blueprint, path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(blueprint_to_dict(bp), fh, ensure_ascii=False, indent=2)
        fh.write("\n")
