# -*- coding: utf-8 -*-
"""buat_sampel_acak.py - sampel acak 10 persen field per buku + seluruh Catatan bab (amar A-11).

Dipakai:
    python3 buat_sampel_acak.py 1 20261018        # Buku 01 -> SAMPEL_ACAK_B1_RONDE12.md
    python3 buat_sampel_acak.py 2 20261018        # Buku 02 -> SAMPEL_ACAK_B2_RONDE12.md
    python3 buat_sampel_acak.py 3 20261018        # Buku 03 -> SAMPEL_ACAK_B3_RONDE12.md
    python3 buat_sampel_acak.py semua 20261018    # ketiganya berurutan
    python3 buat_sampel_acak.py catatan-bab       # seluruh Catatan bab, tanpa sampling

MENGAPA BERKAS INI ADA
    Kewajiban laporan per ronde (Bagian 13.4 bersama Perintah 6.4 dan 6.5) menuntut
    disertakannya sampel acak 10 persen field agar Auditor dapat melakukan spot-check Q8
    tanpa membaca seluruh field. Sampel yang dipilih sendiri bukan sampel acak, jadi
    pemilihannya harus dapat direproduksi pihak lain: benihnya dicetak pada berkas keluaran
    bersama jumlah field populasi dan jumlah field terpilih.

PERUBAHAN RONDE 12 (amar A-11, laporan audit enam lensa ronde 12 T2-5)
    Argumen pertama kini NOMOR BUKU (1, 2, 3, atau `semua`), bukan nomor ronde; sebelumnya
    berkas ini membaca `b03_brief_*.py` saja sehingga `buat_sampel_acak.py 1 20261018`
    menghasilkan sampel Buku 03, bukan Buku 01. Populasi kini diambil dari spec produksi
    `calc_b<n>.json`, karena Buku 01 tidak punya berkas brief (isinya hasil migrasi) dan
    Buku 02 baru terisi sebagian. Urutan populasi tetap (bab menaik, subbab A-E, sepuluh
    label berurutan) supaya sampel Buku 03 dengan benih yang sama terpilih sama seperti
    sebelumnya. Versi ronde 11 disimpan sebagai `buat_sampel_acak.py.ronde11`.

    Lingkup sampel juga diperbaiki: A-11 menuntut 10 persen PER BUKU atas field yang terisi
    (B01 120, B02 15, B03 85 = 220 field) dan pemeriksaan TUNTAS seluruh Catatan bab tanpa
    sampling, karena jumlahnya kecil dan pintu masuknya baru.

    Benih ditetapkan dari tanggal, bukan dari jam, supaya Auditor yang menjalankan ulang
    pada hari yang sama memperoleh sampel yang sama persis.
"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LABEL = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
         "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
         "Kesalahan umum", "Keterkaitan")
PERSEN = 10
RONDE = 12
BENIH_BAKU = 20261018


def muat_spec(nomor):
    jalur = os.path.join(HERE, f"calc_b{nomor}.json")
    if not os.path.exists(jalur):
        sys.exit(f"{os.path.basename(jalur)} tidak ada")
    return json.load(open(jalur, encoding="utf-8")), jalur


def populasi_brief(spec, nomor):
    """(bab, huruf, label, nilai) atas field Brief yang TERISI, urutan tetap."""
    out = []
    for bk in spec["books"]:
        if bk["number"] != nomor:
            continue
        for bab in bk["bab"]:
            for i, sb in enumerate(bab["subbab"]):
                for lab in LABEL:
                    nilai = sb["brief"].get(lab, "")
                    if nilai.strip():
                        out.append((bab["number"], chr(65 + i), lab, nilai))
    return out


def populasi_catatan(spec, nomor):
    """Catatan bab dan subbab, terisi maupun belum, untuk laporan jumlah."""
    bab_isi = bab_kosong = sub_isi = sub_kosong = 0
    daftar = []
    for bk in spec["books"]:
        if bk["number"] != nomor:
            continue
        for bab in bk["bab"]:
            if bab.get("catatan", "").strip():
                bab_isi += 1
                daftar.append((f"Bab {bab['number']}", bab["title"], bab["catatan"]))
            else:
                bab_kosong += 1
                daftar.append((f"Bab {bab['number']}", bab["title"], ""))
            for i, sb in enumerate(bab["subbab"]):
                if sb.get("catatan", "").strip():
                    sub_isi += 1
                else:
                    sub_kosong += 1
    return daftar, (bab_isi, bab_kosong, sub_isi, sub_kosong)


def tulis_sampel(nomor, benih):
    spec, jalur = muat_spec(nomor)
    pop = populasi_brief(spec, nomor)
    daftar_catatan, hitung = populasi_catatan(spec, nomor)
    if not pop:
        print(f"Buku {nomor:02d}: tidak ada field Brief terisi; sampel tidak dibuat")
        return None
    ambil = max(1, round(len(pop) * PERSEN / 100))
    acak = random.Random(benih)
    kunci = [(b, h, l) for b, h, l, _ in pop]
    pilih = sorted(acak.sample(kunci, ambil))
    nilai = {(b, h, l): v for b, h, l, v in pop}

    keluar = os.path.join(HERE, f"SAMPEL_ACAK_B{nomor}_RONDE{RONDE}.md")
    L = []
    A = L.append
    A(f"# SAMPEL ACAK {PERSEN} PERSEN FIELD BUKU {nomor:02d} - RONDE {RONDE}")
    A("")
    A("Dibangun oleh `buat_sampel_acak.py` (amar A-11 laporan audit enam lensa ronde 12).")
    A("Sampel ini untuk spot-check Q8 Auditor; isi field disalin apa adanya dari spec")
    A("produksi supaya yang diuji adalah teks yang sesungguhnya terpakai.")
    A("")
    A(f"- Sumber populasi : `{os.path.basename(jalur)}`")
    A(f"- Populasi        : {len(pop)} field Brief TERISI pada "
      f"{len(set(b for b, _, _, _ in pop))} bab")
    A(f"- Benih           : {benih} (ditetapkan dari tanggal, bukan dari jam)")
    A(f"- Jumlah terpilih : {ambil} field = round({len(pop)} x {PERSEN}/100)")
    A(f"- Cara mengulang  : `python3 buat_sampel_acak.py {nomor} {benih}`")
    A(f"- Catatan         : bab terisi {hitung[0]}, bab kosong {hitung[1]}, "
      f"subbab terisi {hitung[2]}, subbab kosong {hitung[3]}")
    A("")
    per_bab = {}
    for b, h, l in pilih:
        per_bab[b] = per_bab.get(b, 0) + 1
    A("Sebaran sampel per bab: " + ", ".join(f"Bab {b} = {per_bab[b]}" for b in sorted(per_bab)))
    A("")
    for b, h, l in pilih:
        v = nilai[(b, h, l)]
        A(f"## B{nomor}/{b}{h} [{l}] - {len(v)} karakter")
        A("")
        A(v)
        A("")
    open(keluar, "w", encoding="utf-8").write("\n".join(L))
    print(f"{os.path.basename(keluar)} ditulis: {len(L)} baris | populasi {len(pop)} | "
          f"benih {benih} | terpilih {ambil}")
    return keluar


def tulis_catatan_bab():
    """A-11: seluruh Catatan bab diperiksa tuntas, tanpa sampling."""
    keluar = os.path.join(HERE, f"CATATAN_BAB_SEMUA_BUKU_RONDE{RONDE}.md")
    L = []
    A = L.append
    A(f"# SELURUH CATATAN BAB - RONDE {RONDE} (tanpa sampling, amar A-11)")
    A("")
    A("Dibangun oleh `buat_sampel_acak.py catatan-bab`. A-11 menuntut seluruh Catatan bab")
    A("diperiksa tuntas karena jumlahnya kecil dan pintu masuknya baru; Catatan subbab ikut")
    A("sampel biasa per buku.")
    A("")
    total_isi = total_kosong = 0
    for nomor in (1, 2, 3, 4):
        spec, _ = muat_spec(nomor)
        daftar, hitung = populasi_catatan(spec, nomor)
        total_isi += hitung[0]
        total_kosong += hitung[1]
        A(f"## Buku {nomor:02d} - Catatan bab terisi {hitung[0]}, kosong {hitung[1]}; "
          f"Catatan subbab terisi {hitung[2]}, kosong {hitung[3]}")
        A("")
        for lokasi, judul, teks in daftar:
            if teks:
                A(f"### {lokasi}: {judul} ({len(teks)} karakter)")
                A("")
                A(teks)
                A("")
            else:
                A(f"### {lokasi}: {judul} — BELUM DIBANGUN")
                A("")
    A("---")
    A("")
    A(f"Jumlah seluruh Catatan bab: terisi {total_isi}, belum dibangun {total_kosong}, "
      f"total {total_isi + total_kosong}.")
    open(keluar, "w", encoding="utf-8").write("\n".join(L))
    print(f"{os.path.basename(keluar)} ditulis: {len(L)} baris | Catatan bab terisi "
          f"{total_isi}, belum dibangun {total_kosong}")
    return keluar


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "semua"
    benih = int(sys.argv[2]) if len(sys.argv) > 2 else BENIH_BAKU
    if arg == "catatan-bab":
        tulis_catatan_bab()
        return 0
    buku = (1, 2, 3) if arg == "semua" else (int(arg),)
    for n in buku:
        tulis_sampel(n, benih)
    return 0


if __name__ == "__main__":
    sys.exit(main())
