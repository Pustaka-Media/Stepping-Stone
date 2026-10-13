"""Model data Blueprint dan konversi dari/ke spec JSON.

Spec JSON (ditulis agent, satu berkas per buku atau per kumpulan buku):

{
  "file_title": "Aljabar",                  (opsional; wajib bila berkas baru)
  "books": [
    {
      "number": 14,
      "title": "Teori Lapangan dan Ekstensi: ...",
      "meta": {"Fokus": "...", "Tujuan buku": "...", "Cakupan": "...", "Batas cakupan": "..."},
      "bab": [
        {
          "number": 1,
          "title": "Lapangan dan sublapangan",
          "fokus": "...", "capaian": "...", "batas": "...",
          "subbab": [
            {"title": "Definisi lapangan",
             "brief": {"Tujuan": "...", "Cakupan": "...", ... 10 label ...}}
          ]
        }
      ]
    }
  ]
}

Jumlah bab dan jumlah subbab per bab bebas (lihat rules.py untuk minimum).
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


@dataclass
class Bab:
    number: int
    title: str
    fokus: str
    capaian: str
    batas: str
    subbab: List[Subbab] = field(default_factory=list)


@dataclass
class Buku:
    number: int
    title: str
    meta: Dict[str, str]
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
        meta_raw = _need(b, "meta", bw)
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
                fokus=_str(_need(c, "fokus", cw), f"{cw}.fokus"),
                capaian=_str(_need(c, "capaian", cw), f"{cw}.capaian"),
                batas=_str(_need(c, "batas", cw), f"{cw}.batas"),
            )
            for si, s in enumerate(_need(c, "subbab", cw) or []):
                sw = f"{cw} subbab[{si}]"
                brief_raw = _need(s, "brief", sw)
                if not isinstance(brief_raw, dict):
                    raise SpecError(f"{sw}.brief harus objek berlabel")
                bab.subbab.append(Subbab(
                    title=_str(_need(s, "title", sw), f"{sw}.title"),
                    brief={str(k): _str(v, f"{sw}.brief[{k}]") for k, v in brief_raw.items()},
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
        out["books"].append({
            "number": b.number,
            "title": b.title,
            "meta": dict(b.meta),
            "bab": [
                {
                    "number": c.number,
                    "title": c.title,
                    "fokus": c.fokus,
                    "capaian": c.capaian,
                    "batas": c.batas,
                    "subbab": [{"title": s.title, "brief": dict(s.brief)} for s in c.subbab],
                }
                for c in b.bab
            ],
        })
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
