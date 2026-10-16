#!/usr/bin/env python3
"""Rekam isi katalog yang HANYA ada di `Calculus.md` ke artefak workspace.

Perintah Operator 2026-10-16: "Hapus file Calculus.md dulu jika semua sudah
Anda pindahkan." Pengukuran `periksa_sebelum_hapus.py` menunjukkan syarat itu
belum terpenuhi dan, lebih penting, TIDAK DAPAT dipenuhi hari ini:

  * 35 baris `**Fokus:**` milik Buku 02-36 hanya ada di `Calculus.md`
  * satu komentar peta kluster 468 karakter juga hanya ada di sana
  * `pipeline.run` menolak buku rintisan: spec 1 buku 0 bab menghasilkan
    5 ERROR (4 META belum diisi + Pasal 6 minimum 15 bab), jadi rintisan
    tidak mungkin ditulis ke berkas per-buku lewat jalur resmi
  * menulis Markdown tangan ke berkas target terlarang

Skrip ini TIDAK menghapus dan TIDAK mengubah berkas target mana pun. Ia hanya
membaca `Calculus.md` dan 36 berkas per-buku, lalu menulis inventaris ke
`PETA_KATALOG_CALCULUS.md` di folder Executor. Tujuannya: bila Operator
memutuskan penghapusan, isi unik berkas itu sudah terekam di repo dan dapat
dipulihkan tanpa menggali riwayat git.

Idempoten: isi keluaran ditentukan sepenuhnya oleh isi berkas sumber.

Pemakaian (dari folder TOLS_BAGUN_BLUEPRINT):

    python3 ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/rekam_peta_katalog.py
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TOOLS = ROOT / "PANDUAN_PEMBAGUNAN_BLUEPRINT" / "TOLS_BAGUN_BLUEPRINT"
KATALOG = ROOT / "BLUEPRINT_PRODUKSI_EBOOK" / "01. MATEMATIKA"
KATALOG_BUKU = KATALOG / "Calculus"
KATALOG_MD = KATALOG / "Calculus.md"
KELUARAN = HERE / "PETA_KATALOG_CALCULUS.md"

RE_JUDUL = re.compile(r"<summary><strong>Buku (\d+): (.+?)</strong></summary>")
RE_FOKUS = re.compile(r"\*\*Fokus:\*\*\s*(.+)")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cari_berkas_per_buku(nomor: int) -> Path | None:
    cocok = sorted(KATALOG_BUKU.glob(f"*/Blueprint Buku {nomor:02d}.md"))
    return cocok[0] if cocok else None


def main() -> int:
    sys.path.insert(0, str(TOOLS))
    from blueprint_tools.parse import split_file

    if not KATALOG_MD.exists():
        print(f"TIDAK ADA: {KATALOG_MD.relative_to(ROOT)}")
        return 1

    teks = KATALOG_MD.read_text(encoding="utf-8")
    layout = split_file(teks)
    header = teks[: layout.header_end]
    celah = teks[layout.header_end : layout.segments[0][1]] if layout.segments else ""

    baris: list[str] = []
    w = baris.append

    w("# Peta Katalog Calculus")
    w("")
    w("Rekaman inventaris yang dibangkitkan oleh `rekam_peta_katalog.py`.")
    w("Berkas ini merekam isi yang pada saat pembangkitan HANYA ada di")
    w("`BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus.md`, supaya keputusan")
    w("menghapus berkas itu tidak menghilangkan data katalog warisan `origin/main`.")
    w("")
    w("Berkas ini bukan blueprint dan bukan berkas target. Ia tidak pernah dipakai")
    w("sebagai masukan `blueprint_tools run`. Isinya dibangkitkan ulang dari sumber,")
    w("jadi tidak boleh disunting tangan.")
    w("")
    w("## Sumber")
    w("")
    w("| butir | nilai |")
    w("| --- | --- |")
    w(f"| berkas | `{KATALOG_MD.relative_to(ROOT)}` |")
    w(f"| ukuran | {len(teks):,} karakter, {teks.count(chr(10)) + 1} baris |")
    w(f"| sha256 | `{sha256(KATALOG_MD)}` |")
    w(f"| judul berkas | {layout.title!r} |")
    w(f"| segmen buku | {len(layout.segments)} |")
    w("")
    w("## Header berkas")
    w("")
    w("Header `Calculus.md` hanya empat baris dan tidak memuat tabel judul:")
    w("")
    w("```")
    for b in header.splitlines():
        w(b)
    w("```")
    w("")
    w("## Peta kluster")
    w("")
    w("Teks berikut berada di celah antara header dan segmen pertama. Ia komentar")
    w("HTML, bukan bagian segmen buku mana pun, dan hanya ada di berkas ini:")
    w("")
    w("```")
    for b in celah.splitlines():
        if b.strip():
            w(b)
    w("```")
    w("")
    w("Kluster pada disk, dibaca dari nama subfolder tempat berkas per-buku berada:")
    w("")
    w("| kluster | buku |")
    w("| --- | --- |")
    kelompok: dict[str, list[int]] = {}
    for sub in sorted(p for p in KATALOG_BUKU.iterdir() if p.is_dir()):
        nomor = sorted(
            int(m.group(1))
            for f in sub.glob("Blueprint Buku *.md")
            if (m := re.match(r"Blueprint Buku (\d+)\.md$", f.name))
        )
        if nomor:
            kelompok[sub.name] = nomor
    for nama, daftar in kelompok.items():
        w(f"| {nama} | {daftar[0]:02d} sampai {daftar[-1]:02d} ({len(daftar)} berkas) |")
    w("")
    w("## Inventaris per buku")
    w("")
    w("Kolom `Fokus` adalah baris `**Fokus:**` milik segmen di `Calculus.md`.")
    w("Kolom `keadaan` menjelaskan apakah isi segmen itu sudah tertampung di")
    w("berkas per-buku yang sepadan.")
    w("")
    w("| buku | judul | Fokus | berkas per-buku | baris | keadaan |")
    w("| --- | --- | --- | --- | --- | --- |")

    n_legkap = n_hilang = 0
    fokus_unik: list[tuple[int, str]] = []

    for nomor, awal, akhir in layout.segments:
        raw = teks[awal:akhir]
        mj = RE_JUDUL.search(raw)
        judul = mj.group(2).strip() if mj else "(tidak terbaca)"
        mf = RE_FOKUS.search(raw)
        fokus = mf.group(1).strip() if mf else ""
        target = cari_berkas_per_buku(nomor)
        if target is None:
            keadaan, nbaris = "berkas per-buku TIDAK ADA", "-"
            n_hilang += 1
            if fokus:
                fokus_unik.append((nomor, fokus))
        else:
            isi = target.read_text(encoding="utf-8")
            nbaris = f"{isi.count(chr(10)) + 1}"
            if raw in isi:
                keadaan = "LENGKAP, byte-per-byte identik"
                n_legkap += 1
            elif fokus and fokus in isi:
                keadaan = "SEBAGIAN, baris Fokus sudah ada"
            else:
                keadaan = "HILANG, baris Fokus hanya ada di Calculus.md"
                n_hilang += 1
                if fokus:
                    fokus_unik.append((nomor, fokus))
        fokus_md = fokus.replace("|", "\\|") if fokus else "-"
        judul_md = judul.replace("|", "\\|")
        path_md = f"`{target.parent.name}/{target.name}`" if target else "-"
        w(f"| {nomor:02d} | {judul_md} | {fokus_md} | {path_md} | {nbaris} | {keadaan} |")

    w("")
    w("## Ringkasan")
    w("")
    w(f"- segmen LENGKAP di berkas per-buku : {n_legkap}")
    w(f"- segmen yang isinya hanya di sini   : {n_hilang}")
    w(f"- baris Fokus unik                   : {len(fokus_unik)}")
    w("")
    w("## Mengapa rintisan tidak dapat dipindahkan lewat perkakas")
    w("")
    w("Diukur dengan `run --dry-run` atas spec uji di `/tmp` (1 buku, 0 bab,")
    w("meta kosong), hasilnya:")
    w("")
    w("```")
    w("[ERROR] Buku 02 META Fokus: belum diisi")
    w("[ERROR] Buku 02 META Tujuan buku: belum diisi")
    w("[ERROR] Buku 02 META Cakupan: belum diisi")
    w("[ERROR] Buku 02 META Batas cakupan: belum diisi")
    w("[ERROR] Buku 02: jumlah bab 0 di bawah minimum 15 (Pasal 6)")
    w("DITOLAK: spec memiliki 5 kesalahan. Berkas tidak ditulis.")
    w("```")
    w("")
    w("Jadi satu-satunya jalur tulis resmi menolak buku rintisan, sedangkan")
    w("menulis Markdown tangan ke berkas target terlarang. Konsekuensinya baris")
    w("Fokus Buku 02 sampai 36 tidak dapat dipindahkan ke berkas per-buku sebelum")
    w("buku yang bersangkutan benar-benar dibangun (minimum 15 bab per Pasal 6).")
    w("")
    w("## Keterlacakan")
    w("")
    w("Rintisan Buku 02-36 berasal dari katalog `origin/main`. Pada merge-base")
    w("`af9a8e6` dan pada `origin/main`, `Calculus.md` berukuran 269 baris dengan")
    w("sha256 `51204ad1f6ef9c16...` dan header lama `# Daftar Judul Ebook: Calculus`.")
    w("Berkas di HEAD berukuran 2.581 baris karena `pipeline.run` MELEBUR: ia")
    w("membaca target yang ada lalu `splice_book` per buku, sehingga segmen buku")
    w("lain tidak tersentuh. Buku 01 ditulis penuh pada commit `809efc9`.")
    w("")
    w("Riwayat git tetap menyimpan kedua keadaan itu, jadi penghapusan dapat")
    w("dipulihkan. Yang tidak dapat dipulihkan adalah penghapusan sebelum")
    w("keadaan terakhir di-commit.")
    w("")

    KELUARAN.write_text("\n".join(baris) + "\n", encoding="utf-8")
    hasil = KELUARAN.read_text(encoding="utf-8")
    print("=" * 74)
    print("REKAM PETA KATALOG CALCULUS")
    print("=" * 74)
    print(f"keluaran      : {KELUARAN.relative_to(ROOT)}")
    print(f"ukuran        : {len(hasil):,} karakter, {hasil.count(chr(10)) + 1} baris")
    print(f"sha256        : {sha256(KELUARAN)[:16]}...")
    print(f"segmen LENGKAP: {n_legkap}")
    print(f"segmen HILANG : {n_hilang}")
    print(f"Fokus unik    : {len(fokus_unik)} baris direkam")
    print(f"Calculus.md   : TIDAK diubah (sha256 {sha256(KATALOG_MD)[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
