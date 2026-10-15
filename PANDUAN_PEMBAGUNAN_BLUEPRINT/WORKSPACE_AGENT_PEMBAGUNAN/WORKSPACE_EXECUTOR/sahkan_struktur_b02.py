# -*- coding: utf-8 -*-
"""sahkan_struktur_b02.py - satu-satunya jalan menaikkan status pengesahan struktur Buku 02.

Dipakai: python3 sagahkan_struktur_b02.py

Dasar: laporan audit enam lensa ronde 12 (`WORKSPACE_AUDITOR/LAPORAN_AUDIT_6_LENSA_R12.md`)
T6-3 "PENGESAHAN STRUKTUR BUKU 02: DITERIMA BERSYARAT" dengan syarat (i)-(iii), T6-4
("pengesahan tidak ditegakkan mesin mana pun"), dan amar A-16. Putusan Operator 2026-10-17
atas perkara P-4: struktur rancangan Eksekutor dipakai dan 19 bab berikutnya diisi.

Skrip ini ada supaya penaikan status tidak mungkin dilakukan sebagai suntingan tangan
yang tidak tercatat. Ia menjalankan sendiri syarat (i) dan (ii), mencetak setiap angka
yang diukurnya, menolak bila satu saja gerbang gagal, dan sesudah menulis ia memeriksa
ulang bahwa blok kanonik 231 baris tidak berubah sha256-nya.

Gerbang yang dijalankan (semua wajib lolos):
  1. sha256 blok indeks == 2590c6e2... (blok penetapan tidak boleh berubah);
  2. `cek_field_b02.py` keluar 0, mencetak TIDAK ADA TEMUAN, dan memeriksa 1100 field
     (bukan sebagian), sehingga syarat (i) tidak dapat lolos dengan 3 bab saja;
  3. `validate` atas `calc_b2.json` memberi 0 ERROR (syarat (i) bagian kedua);
  4. `calc_b2.json.TUNDA` (hasil `bangun_spec_b02.py` saat status masih tunda) cocok
     struktur dengan `calc_b2.json`: judul buku, 10 label META, 22 judul bab beserta
     fokus/capaian/batas, dan 110 judul subbab. Ini bukti spec produksi benar-benar
     berasal dari blok indeks, bukan hasil suntingan tangan;
  5. seluruh 1100 field Brief terisi dan 22 topik Subbab E unik berawalan `Kasus batas:`.

Sesudah pengesahan, rantai wajib dijalankan ulang berurutan (syarat (ii)) dan sha
`calc_b2.json` + `gabung_123.json` dicatat pada ronde yang sama:
    python3 bangun_spec_b02.py; python3 suntik_b02.py; \
    python3 bangun_catatan_bab_b02.py; python3 bangun_catatan_subbab.py; python3 suntik_b02.py

Idempoten: bila status sudah sah, skrip melaporkan SUDAH dan berhenti dengan kode 0.
"""
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOLS = os.path.abspath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))
INDEKS = os.path.join(HERE, "INDEKS_B02_RANCANGAN_EKSEKUTOR.md")
SPEC = os.path.join(HERE, "calc_b2.json")
TUNDA = SPEC + ".TUNDA"
GABUNG = os.path.join(HERE, "gabung_123.json")

SHA256_BLOK = "2590c6e27e14a03eba4e667d33eb5a5a1960e60a992cf51010aaebd36cc886e4"
BARIS_BLOK = 231
KARAKTER_BLOK = 25212
JUMLAH_BAB = 22
JUMLAH_SUBBAB = 110
JUMLAH_FIELD = 1100
PENANDA_TUNDA = "MENUNGGU PENGESAHAN AUDITOR"
PENANDA_SAHAH = "DISAHKAN AUDITOR"
TEKS_SAHAH = "DISAHKAN AUDITOR 2026-10-17 (bersyarat)"
TANGGAL = "2026-10-17"

# Tiga suntingan yang dinaikkan statusnya. Masing-masing wajib cocok tepat satu kali.
JUDUL_LAMA = "# INDEKS BUKU 02 — RANCANGAN EKSEKUTOR, **MENUNGGU PENGESAHAN AUDITOR**"
JUDUL_BARU = f"# INDEKS BUKU 02 — RANCANGAN EKSEKUTOR, **{TEKS_SAHAH.upper()}**"
STATUS_LAMA = "Status: **RANCANGAN, BELUM DISAHKAN**. Lihat Bagian 1 sebelum memakai berkas ini."
PROSA_LAMA = ("Skrip itu menolak menulis `calc_b2.json` bila: penanda `MENUNGGU PENGESAHAN "
              "AUDITOR` tidak")
PROSA_BARU = ("Sejak amar A-16 skrip itu menahan spec produksi selama status masih tunda: "
              "hasilnya dialihkan ke `calc_b2.json.TUNDA` dan ia keluar dengan kode 3. "
              "Status hanya dapat dinaikkan oleh `sahkan_struktur_b02.py`. Penanda lama "
              "`MENUNGGU PENGESAHAN AUDITOR` tidak")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def blok_indeks(teks):
    isi = teks.split("=== MULAI INDEKS ===", 1)[1].split("=== AKHIR INDEKS ===", 1)[0]
    baris = [x.strip() for x in isi.splitlines() if x.strip()]
    gabung = "\n".join(baris)
    return hashlib.sha256(gabung.encode()).hexdigest(), len(baris), len(gabung)


def gagal(pesan):
    print(f"  [GAGAL] {pesan}")
    print("-" * 74)
    print("PENGESAHAN DITOLAK: tidak ada berkas yang ditulis.")
    return 1


def struktur(spec):
    """Ringkasan struktur yang diperbandingkan antara spec tunda dan spec produksi."""
    buku = spec["books"][0]
    return {
        "judul": buku["title"],
        "meta": {k: v for k, v in buku.get("meta", {}).items()},
        "bab": [(c["number"], c["title"], c.get("fokus", ""), c.get("capaian", ""),
                 c.get("batas", "")) for c in buku["bab"]],
        "subbab": [(c["number"], s["title"]) for c in buku["bab"] for s in c["subbab"]],
    }


def main():
    print("=" * 74)
    print("PENGESAHAN STRUKTUR BUKU 02 - SYARAT T6-3 (i)-(iii), AMAR A-16")
    print("=" * 74)

    teks = open(INDEKS, encoding="utf-8").read()
    kepala = "\n".join(teks.splitlines()[:10])
    if PENANDA_SAHAH in kepala:
        print(f"SUDAH: status berkas sudah '{PENANDA_SAHAH}'; tidak ada yang diubah.")
        return 0
    if PENANDA_TUNDA not in kepala:
        return gagal(f"status tidak terbaca di kepala {os.path.basename(INDEKS)}")

    # Gerbang 1: blok penetapan tidak berubah.
    h, n_baris, n_char = blok_indeks(teks)
    print(f"1. blok indeks      : {n_baris} baris, {n_char} karakter, sha256 {h[:16]}...")
    if (h, n_baris, n_char) != (SHA256_BLOK, BARIS_BLOK, KARAKTER_BLOK):
        return gagal(f"blok indeks berubah (sha256 {h[:16]}... != {SHA256_BLOK[:16]}...); "
                     "blok penetapan Auditor tidak boleh disunting")

    # Gerbang 2: cek_field_b02.py atas SELURUH field.
    proc = subprocess.run([sys.executable, os.path.join(HERE, "cek_field_b02.py")],
                          cwd=HERE, capture_output=True, text=True)
    keluaran = proc.stdout + proc.stderr
    n_field_cek = None
    for baris in keluaran.splitlines():
        if baris.startswith("Field diperiksa"):
            n_field_cek = int("".join(ch for ch in baris.split(":")[-1] if ch.isdigit()) or 0)
    print(f"2. cek_field_b02.py : kode {proc.returncode}, field diperiksa {n_field_cek}, "
          f"temuan {'TIDAK ADA' if 'TIDAK ADA TEMUAN' in keluaran else 'ADA'}")
    if proc.returncode != 0:
        return gagal("cek_field_b02.py tidak keluar 0 (syarat T6-3 i)")
    if "TIDAK ADA TEMUAN" not in keluaran:
        return gagal("cek_field_b02.py masih melaporkan temuan (syarat T6-3 i)")
    if n_field_cek != JUMLAH_FIELD:
        return gagal(f"cek_field_b02.py baru memeriksa {n_field_cek} dari {JUMLAH_FIELD} "
                     "field; syarat (i) menuntut 19 bab berikutnya ikut teruji")

    # Gerbang 3 dan 5: validate 0 ERROR, field lengkap, topik Subbab E unik.
    if not os.path.exists(SPEC):
        return gagal(f"{os.path.basename(SPEC)} tidak ada")
    sys.path.insert(0, TOLS)
    from blueprint_tools.model import load_spec            # noqa: E402
    from blueprint_tools import validate as V              # noqa: E402
    spec = load_spec(SPEC)
    issues = V.check_spec(spec)
    n_error = len(V.errors(issues))
    n_warn = sum(1 for i in issues if i.level == V.WARN)
    n_info = sum(1 for i in issues if i.level == V.INFO)
    buku = spec.books[0]
    n_field = sum(1 for c in buku.bab for s in c.subbab for v in s.brief.values())
    n_isi = sum(1 for c in buku.bab for s in c.subbab for v in s.brief.values() if v.strip())
    topik_e = [c.subbab[-1].title for c in buku.bab]
    n_e_benar = sum(1 for t in topik_e if t.startswith("Kasus batas:"))
    print(f"3. validate spec    : {n_error} ERROR, {n_warn} WARN, {n_info} INFO")
    print(f"5. field terisi     : {n_isi} dari {n_field}; topik Subbab E berawalan "
          f"'Kasus batas:' {n_e_benar} dari {len(topik_e)}; topik unik {len(set(topik_e))}")
    if n_error:
        return gagal(f"validate masih {n_error} ERROR (syarat T6-3 i)")
    if (len(buku.bab), n_field, n_isi) != (JUMLAH_BAB, JUMLAH_FIELD, JUMLAH_FIELD):
        return gagal(f"struktur belum lengkap: bab {len(buku.bab)}/{JUMLAH_BAB}, "
                     f"field {n_isi}/{n_field}")
    if n_e_benar != len(topik_e) or len(set(topik_e)) != len(topik_e):
        return gagal("topik Subbab E tidak lengkap atau tidak unik (Q8f/Q8g)")

    # Gerbang 4: spec produksi benar-benar berasal dari blok indeks.
    if not os.path.exists(TUNDA):
        return gagal(f"{os.path.basename(TUNDA)} tidak ada; jalankan lebih dulu "
                     "`python3 bangun_spec_b02.py` (selama status tunda ia menulis ke sana)")
    a, b = struktur(json.load(open(TUNDA, encoding="utf-8"))), struktur(json.load(open(SPEC, encoding="utf-8")))
    beda = [k for k in a if a[k] != b[k]]
    print(f"4. struktur .TUNDA  : {'cocok' if not beda else 'BERBEDA pada ' + ', '.join(beda)} "
          f"({len(a['bab'])} bab, {len(a['subbab'])} subbab)")
    if beda:
        return gagal(f"spec produksi menyimpang dari blok indeks pada: {', '.join(beda)}")

    # Syarat (ii): sha yang dicatat pada ronde yang sama.
    sha_spec = sha256(SPEC)
    sha_gabung = sha256(GABUNG) if os.path.exists(GABUNG) else "TIDAK ADA"
    print(f"   sha256 calc_b2.json     : {sha_spec}")
    print(f"   sha256 gabung_123.json  : {sha_gabung}")

    # Naikkan status dengan tiga suntingan tercatat, lalu tambahkan catatan pengesahan.
    for lama, baru, label in ((JUDUL_LAMA, JUDUL_BARU, "judul"),
                              (STATUS_LAMA, f"Status: **{TEKS_SAHAH.upper()}** — syarat T6-3 (i) dan (ii) "
                                            f"terpenuhi terukur; lihat Bagian 7.", "baris Status"),
                              (PROSA_LAMA, PROSA_BARU, "prosa Bagian 5")):
        if teks.count(lama) != 1:
            return gagal(f"suntingan {label}: teks sasaran ditemukan {teks.count(lama)} kali (harus 1)")
        teks = teks.replace(lama, baru, 1)

    catatan = f"""
## 7. Catatan pengesahan struktur (ditulis mesin oleh `sahkan_struktur_b02.py`)

Tanggal pengesahan: {TANGGAL}. Dasar: `LAPORAN_AUDIT_6_LENSA_R12.md` T6-3 (DITERIMA
BERSYARAT), T6-4, amar A-16, dan putusan Operator atas perkara P-4 (struktur rancangan
Eksekutor dipakai, 19 bab berikutnya diisi).

Angka di bawah adalah keluaran gerbang yang dijalankan skrip ini pada saat pengesahan,
bukan prosa yang disalin (kaidah K-5):

- blok indeks: {n_baris} baris, {n_char} karakter, sha256 `{SHA256_BLOK}` — tidak berubah.
- `cek_field_b02.py`: kode keluar 0, TIDAK ADA TEMUAN, {n_field_cek} field diperiksa.
- `validate` atas `calc_b2.json`: {n_error} ERROR, {n_warn} WARN, {n_info} INFO.
- struktur: {JUMLAH_BAB} bab, {JUMLAH_SUBBAB} subbab, field terisi {n_isi} dari {n_field}.
- topik Subbab E: {n_e_benar} dari {len(topik_e)} berawalan `Kasus batas:`, seluruhnya unik.
- `calc_b2.json.TUNDA` cocok struktur dengan `calc_b2.json` pada judul buku, label META,
  judul bab beserta fokus/capaian/batas, dan judul subbab.
- sha256 `calc_b2.json` saat pengesahan: `{sha_spec}`.
- sha256 `gabung_123.json` saat pengesahan: `{sha_gabung}`.

Status ini BERSYARAT, bukan final. Yang masih mengikat sesudah pengesahan:

1.  syarat (ii) T6-3: rantai `bangun_spec_b02.py; suntik_b02.py; bangun_catatan_bab_b02.py;
    bangun_catatan_subbab.py; suntik_b02.py` wajib dijalankan ulang berurutan dan sha
    `calc_b2.json` + `gabung_123.json` yang baru dicatat pada ronde yang sama;
2.  19 bab yang strukturnya disahkan di sini adalah rancangan Eksekutor tanpa indeks
    Auditor (penyimpangan dari Bagian 8.E.3 panduan, atas perintah tegas Operator ronde 11
    dan dilaporkan Auditor di T6-5). Bila Operator mengembalikan urutan normal, indeks
    Auditor untuk Buku 02 ditulis lebih dulu dan bagian yang bertentangan dengannya
    direvisi pada buku yang merujuk, bukan dengan menghapus rujukan;
3.  Catatan bab (22) dan Catatan subbab (110) Buku 02 belum dibangun pada saat status ini
    dinaikkan bila berkas ini menyebut WARN di atas; keduanya wajib dibangun sebelum
    `run` dinyatakan menutup Buku 02;
4.  pengesahan ini dapat dibatalkan Operator (T6-5 butir a), dan pembatalannya dicatat di
    bagian ini, bukan dengan menghapus catatan ini.
"""
    teks = teks.rstrip("\n") + "\n" + catatan
    open(INDEKS, "w", encoding="utf-8").write(teks)

    # Verifikasi sesudah menulis: blok tidak berubah dan status kini terbaca sah.
    teks2 = open(INDEKS, encoding="utf-8").read()
    h2, n2, c2 = blok_indeks(teks2)
    kepala2 = "\n".join(teks2.splitlines()[:10])
    print("-" * 74)
    print(f"sesudah ditulis: blok {n2} baris / {c2} karakter / sha256 {h2[:16]}... "
          f"({'TETAP' if h2 == SHA256_BLOK else 'BERUBAH - GAGAL'})")
    print(f"status kepala berkas: {'SAH' if PENANDA_SAHAH in kepala2 else 'MASIH TUNDA - GAGAL'}")
    if h2 != SHA256_BLOK or PENANDA_SAHAH not in kepala2:
        return 1
    print(f"DITULIS: {os.path.basename(INDEKS)} ({len(teks2.splitlines())} baris)")
    print("Langkah berikutnya (syarat ii): jalankan ulang rantai bangun Buku 02 dan catat sha baru.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
