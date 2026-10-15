"""Antarmuka baris perintah. Jalur tulis hanya satu: `run`.

  python -m blueprint_tools validate <spec.json | berkas.md>
  python -m blueprint_tools scaffold --buku N --judul "..." --bab K --subbab 5,6,7 --keluar spec.json
  python -m blueprint_tools run <spec.json> --target <berkas.md> [--dry-run]
  python -m blueprint_tools export <berkas.md> [--buku N,M] --keluar <spec.json>
  python -m blueprint_tools render <spec.json>
"""

from __future__ import annotations

import argparse
import json
import os
import sys

from . import __version__, pipeline, render, validate
from .model import SpecError, blueprint_to_dict, load_spec
from .parse import ParseError


def _int_list(text: str):
    return [int(x) for x in text.split(",") if x.strip()]


def cmd_validate(args) -> int:
    path = args.path
    if path.endswith(".json"):
        try:
            bp = load_spec(path)
        except SpecError as exc:
            print(f"[ERROR] {exc}")
            return 2
        issues = validate.check_spec(bp)
    else:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        try:
            issues, _ = validate.check_file_text(text, pipeline.nomor_dari_nama(path))
        except ParseError as exc:
            print(f"[ERROR] {exc}")
            return 2
    for issue in issues:
        print(issue)
    n_err = len(validate.errors(issues))
    n_warn = sum(1 for i in issues if i.level == validate.WARN)
    print(f"Ringkasan: {n_err} ERROR, {n_warn} WARN, {len(issues) - n_err - n_warn} INFO")
    return 1 if n_err else 0


def cmd_scaffold(args) -> int:
    counts = _int_list(args.subbab)
    try:
        bp = pipeline.scaffold(args.buku, args.judul, args.bab, counts, args.file_title)
    except SpecError as exc:
        print(f"[ERROR] {exc}")
        return 2
    from .model import dump_spec
    dump_spec(bp, args.keluar)
    total_sub = sum(len(c.subbab) for c in bp.books[0].bab)
    print(f"Kerangka Buku {args.buku:02d}: {args.bab} bab, {total_sub} subbab -> {args.keluar}")
    print("Isi semua kolom sebelum menjalankan `run`; kerangka kosong ditolak validasi.")
    return 0


def cmd_run(args) -> int:
    return pipeline.run(args.spec, args.target, dry_run=args.dry_run)


def cmd_export(args) -> int:
    return pipeline.export_books(args.target, _int_list(args.buku) if args.buku else None, args.keluar)


def cmd_render(args) -> int:
    try:
        bp = load_spec(args.spec)
    except SpecError as exc:
        print(f"[ERROR] {exc}")
        return 2
    sys.stdout.write(render.render_file(bp))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="blueprint_tools", description=f"Alat pembangun Blueprint v{__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    v = sub.add_parser("validate", help="periksa spec JSON atau berkas Blueprint .md (tanpa menulis)")
    v.add_argument("path")
    v.set_defaults(func=cmd_validate)

    s = sub.add_parser("scaffold", help="buat kerangka spec dengan jumlah bab dan subbab tertentu")
    s.add_argument("--buku", type=int, required=True)
    s.add_argument("--judul", required=True)
    s.add_argument("--bab", type=int, required=True, help="jumlah bab (minimal 15)")
    s.add_argument("--subbab", required=True, help="satu angka untuk semua bab, atau daftar per bab, mis. 5,6,7,5")
    s.add_argument("--file-title", default=None, help="judul berkas H1 (hanya untuk berkas baru)")
    s.add_argument("--keluar", required=True)
    s.set_defaults(func=cmd_scaffold)

    r = sub.add_parser("run", help="jalur tulis tunggal: validasi, sisip, validasi ulang, tulis")
    r.add_argument("spec")
    r.add_argument("--target", required=True, help="berkas Blueprint .md tujuan")
    r.add_argument("--dry-run", action="store_true", help="jalankan semua pemeriksaan tanpa menulis")
    r.set_defaults(func=cmd_run)

    e = sub.add_parser("export", help="ekspor buku dari berkas .md ke spec JSON")
    e.add_argument("target")
    e.add_argument("--buku", default=None, help="nomor buku, dipisah koma; kosong = semua")
    e.add_argument("--keluar", required=True)
    e.set_defaults(func=cmd_export)

    d = sub.add_parser("render", help="tampilkan Markdown hasil render spec ke stdout")
    d.add_argument("spec")
    d.set_defaults(func=cmd_render)
    return p


def _silence_stdout() -> None:
    """Cegah galat flush saat interpreter berhenti setelah pipa terputus."""
    devnull = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull, sys.stdout.fileno())


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        code = args.func(args)
        sys.stdout.flush()
        return code
    except BrokenPipeError:  # keluaran dipotong (mis. | head)
        _silence_stdout()
        return 0
    except OSError as exc:  # berkas tidak ada, tidak bisa dibaca/ditulis
        print(f"[ERROR] berkas: {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
