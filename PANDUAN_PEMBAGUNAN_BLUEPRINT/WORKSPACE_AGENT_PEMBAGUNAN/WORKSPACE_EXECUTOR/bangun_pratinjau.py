# -*- coding: utf-8 -*-
"""bangun_pratinjau.py - merender field yang sudah ditulis menjadi Markdown untuk dibaca.

Dipakai: python3 bangun_pratinjau.py [bab_terakhir]      (bawaan: 7)
Keluaran: PRATINJAU_RENDER_B03_BAB1_<N>.md di folder ini.

MENGAPA BERKAS INI ADA
    Perintah `run` menolak menulis berkas target selama spec masih memuat ERROR, dan
    `calc_b3.json` memuat ERROR sebanyak field Brief yang masih kosong, yaitu 350 ERROR
    untuk Bab 11-17 sesudah Bab 1-10 selesai dibangun. Jalur lain, yaitu
    membangun spec parsial berisi Bab 1-7 saja, juga ditolak: validate.py baris 82-83
    menegakkan rules.MIN_BAB_PER_BUKU 15 sebagai ERROR (Pasal 6), dan lima rujukan maju
    pada Bab 3, 4, 6, dan 7 menjadi menggantung karena bab tujuannya tidak ikut terbawa.
    Jadi berkas target memang TIDAK DAPAT ditulis sebelum seluruh 850 field ada. Itu sifat
    perkakasnya, bukan kelalaian, dan keduanya dibuktikan dengan --dry-run.

    PEMBARUAN 2026-10-16: Operator memutuskan keluaran Buku 03 diarahkan ke berkas
    per-buku dari struktur katalog baru di main, yaitu TARGET di bawah, bukan Calculus.md
    monolitik. Berkas per-buku itu dari main hanya memuat satu baris judul sehingga
    ditolak parse.py; header kanoniknya dipasang oleh siapkan_target_b03.py. Sesudah itu
    validate atas berkas target memberi 0 ERROR, jadi satu-satunya penghalang yang tersisa
    adalah 500 field Bab 8-17 yang masih kosong.

    Sementara itu field Bab 1-7 sudah lengkap dan perlu dapat dibaca. Berkas ini
    merendernya memakai mesin render yang sama dengan yang dipakai `run`, yaitu
    blueprint_tools.render, sehingga bentuk Markdownnya identik dengan yang kelak masuk
    berkas target. Keluarannya ditaruh di folder kerja Executor dan BUKAN di
    BLUEPRINT_PRODUKSI_EBOOK/, agar tidak ada yang membacanya sebagai berkas target.

UJI ROUND-TRIP (alasan berkas ini tidak berhenti pada render)
    Render saja tidak membuktikan apa pun tentang kesetiaan isi. Karena itu hasil render
    diekspor kembali dengan blueprint_tools.pipeline.export_books, lalu seluruh fieldnya
    dibandingkan byte-per-byte dengan calc_b3.json. Bila pratinjau ini kehilangan atau
    mengubah satu karakter pun, uji itu gagal dan berkas ini keluar dengan kode 1.

    Perkakas blueprint_tools dipakai apa adanya lewat sys.path; tidak ada satu pun
    berkasnya yang disunting.
"""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))
SPEC = os.path.join(HERE, "calc_b3.json")
# Target yang ditetapkan Operator 2026-10-16, relatif terhadap root repo.
TARGET = ("BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/"
          "01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md")
LAB = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
       "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
       "Kesalahan umum", "Keterkaitan")


def petakan_field(buku_dict):
    """{(nomor bab, huruf subbab, label): nilai} untuk seluruh field yang tidak kosong."""
    peta = {}
    for c in buku_dict["bab"]:
        for i, x in enumerate(c["subbab"]):
            for L in LAB:
                v = x["brief"].get(L, "")
                if v.strip():
                    peta[(c["number"], chr(65 + i), L)] = v
    return peta


def main():
    akhir = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    if not os.path.exists(SPEC):
        print(f"SPEC TIDAK ADA: {SPEC}")
        return 2
    if not os.path.isdir(TOOLS):
        print(f"FOLDER PERKAKAS TIDAK ADA: {TOOLS}")
        return 2
    sys.path.insert(0, TOOLS)
    from blueprint_tools.model import load_spec
    from blueprint_tools.render import render_file
    from blueprint_tools import pipeline

    spec = json.load(open(SPEC, encoding="utf-8"))
    buku = spec["books"][0]
    if buku["number"] != 3:
        print(f"buku pertama pada spec bernomor {buku['number']}, seharusnya 3")
        return 2

    asal = petakan_field(buku)
    total_bab = len(buku["bab"])
    # Dihitung sebelum pemotongan, karena buku["bab"] dipangkas di tempat pada
    # baris berikutnya dan daftar bab yang belum ditulis akan ikut hilang.
    belum = [c["number"] for c in buku["bab"]
             if not any(str(v).strip() for s in c["subbab"] for v in s["brief"].values())]
    buku["bab"] = [c for c in buku["bab"] if c["number"] <= akhir]
    if not buku["bab"]:
        print("tidak ada bab terisi sampai nomor itu")
        return 2
    terpilih = petakan_field(buku)

    keluar_md = os.path.join(HERE, f"PRATINJAU_RENDER_B03_BAB1_{akhir}.md")
    with tempfile.TemporaryDirectory() as tmp:
        spec_sementara = os.path.join(tmp, "spec_parsial.json")
        json.dump(spec, open(spec_sementara, "w", encoding="utf-8"), ensure_ascii=False)
        bp = load_spec(spec_sementara)

        # Layout Operator 2026-10-16 tidak lagi menyisakan wilayah yang diabaikan
        # parser: seluruh teks sesudah '# judul' adalah segmen satu buku, sehingga
        # catatan penjelas tidak dapat disesapkan di dalam berkas pratinjau tanpa
        # merusak uji round-trip. Catatannya ditulis ke berkas pendamping.
        catatan = (
            f"# Catatan pratinjau render Buku 03 Bab 1-{akhir}\n\n"
            f"PRATINJAU HASIL RENDER - BUKAN BERKAS TARGET.\n\n"
            f"Dibangun oleh `bangun_pratinjau.py` dari `calc_b3.json` memakai mesin render\n"
            f"`blueprint_tools` yang sama dengan perintah `run`. Memuat Buku 03 Bab 1 sampai\n"
            f"Bab {akhir}, yaitu {len(terpilih)} field dari {len(asal)} field terisi seluruh buku.\n"
            f"Berkas target belum boleh ditulis sebelum seluruh 850 field ada.\n"
            f"Berkas pratinjaunya `PRATINJAU_RENDER_B03_BAB1_{akhir}.md`; jangan disunting\n"
            f"tangan, jalankan ulang `python3 bangun_pratinjau.py {akhir}`.\n"
        )
        open(os.path.join(HERE, f"PRATINJAU_RENDER_B03_BAB1_{akhir}_CATATAN.md"),
             "w", encoding="utf-8").write(catatan)
        teks = render_file(bp)
        # Uji round-trip membaca nomor buku dari nama berkas 'Blueprint Buku NN.md',
        # jadi pratinjau diekspor balik dari salinan bernama demikian di folder sementara.
        jalur_ekspor = os.path.join(tmp, "Blueprint Buku 03.md")
        open(jalur_ekspor, "w", encoding="utf-8").write(teks)
        open(keluar_md, "w", encoding="utf-8").write(teks)

        # Uji round-trip: ekspor pratinjau kembali menjadi spec, bandingkan byte-per-byte.
        spec_balik = os.path.join(tmp, "hasil_ekspor.json")
        kode = pipeline.export_books(jalur_ekspor, [3], spec_balik)
        if kode != 0:
            print("EKSPOR BALIK GAGAL: pratinjau tidak dapat diparse kembali")
            return 1
        balik = json.load(open(spec_balik, encoding="utf-8"))
        peta_balik = petakan_field(balik["books"][0])

    beda = []
    for k in sorted(set(terpilih) | set(peta_balik)):
        a, b = terpilih.get(k), peta_balik.get(k)
        if a != b:
            beda.append(f"{'/'.join(str(x) for x in k)}: spec {len(a) if a else 0} karakter, "
                        f"round-trip {len(b) if b else 0} karakter")

    baris = len(teks.splitlines())
    print("=" * 74)
    print(f"PRATINJAU RENDER BUKU 03 BAB 1-{akhir}")
    print("=" * 74)
    print(f"Bab dirender            : {len(buku['bab'])} dari {total_bab} bab pada spec")
    print(f"Field terender          : {len(terpilih)}")
    ket = (f"Bab {belum[0]}-{belum[-1]} belum ditulis" if belum
           else "seluruh bab sudah ditulis")
    print(f"Field terisi seluruh buku: {len(asal)} dari {total_bab * 5 * 10} ({ket})")
    print(f"Berkas ditulis          : {os.path.basename(keluar_md)}, {baris} baris, "
          f"{os.path.getsize(keluar_md)} byte")
    print(f"Uji round-trip          : {len(peta_balik)} field diekspor balik, "
          f"{len(beda)} berbeda")
    for b in beda[:10]:
        print(f"    BEDA {b}")
    if beda:
        print("PUTUSAN: PRATINJAU TIDAK SETIA PADA SPEC")
        return 1
    print("PUTUSAN: PRATINJAU SETIA - seluruh field identik byte-per-byte setelah "
          "render lalu ekspor balik")
    return 0


if __name__ == "__main__":
    sys.exit(main())
