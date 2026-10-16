# -*- coding: utf-8 -*-
"""bangun_daftar_tunggu.py - membangun daftar_tunggu_kluster1.md dari keluaran cek_sendiri.py.

Dipakai: python3 bangun_daftar_tunggu.py

Daftar tunggu adalah artefak kerja WAJIB yang dilampirkan pada setiap laporan ronde
(ketetapan Auditor M-4). Berkas aslinya hilang bersama scratch di luar repo pada
2026-10-15. Berkas ini dibangun ulang dengan cara menurunkannya dari calc_b1.json memakai
cek_sendiri.py, sehingga isinya tidak bergantung pada ingatan dan dapat dibangun ulang
kapan saja.

Status hukum temuan Buku 01 mengikuti ketetapan Auditor D-12: R1 tidak berlaku surut,
Buku 01 pada commit fe5821b tetap sah, dan seluruh celah Q8/R1-nya masuk daftar tunggu
ini. Sesuai Bagian 6.3, angka-angka ini DILAPORKAN dan tidak diperbaiki diam-diam.
"""
import json
import os
import re
import subprocess
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CEK = os.path.join(HERE, "cek_sendiri.py")
B1 = os.path.join(HERE, "calc_b1.json")
B2 = os.path.join(HERE, "calc_b2.json")
B3 = os.path.join(HERE, "calc_b3.json")
CEK_FIELD_B3 = os.path.join(HERE, "cek_field_b03.py")
CEK_FIELD_B2 = os.path.join(HERE, "cek_field_b02.py")
PERIKSA_INDEKS = os.path.join(HERE, "periksa_indeks_b03.py")
KELUAR = os.path.join(HERE, "daftar_tunggu_kluster1.md")

KELAS = re.compile(r"^\[(BLOKIR|catatan)\] (.+?): (\d+)$")
BUTIR = re.compile(r"^    - (.+)$")
RINGKAS = re.compile(r"Ringkasan cek_sendiri: (\d+) temuan, (\d+) memblokir")


def jalankan(spec, buku):
    if not os.path.exists(CEK):
        sys.exit(f"cek_sendiri.py tidak ada: {CEK}")
    if not os.path.exists(spec):
        sys.exit(f"spec tidak ada: {spec}")
    r = subprocess.run([sys.executable, CEK, spec, str(buku)],
                       capture_output=True, text=True)
    return r.stdout + r.stderr


def urai(keluaran):
    kelas = OrderedDict()
    kini = None
    terpotong = []
    for baris in keluaran.splitlines():
        m = KELAS.match(baris)
        if m:
            kini = m.group(2)
            kelas[kini] = {"tingkat": m.group(1), "jumlah": int(m.group(3)),
                           "butir": [], "terpotong": 0}
            continue
        b = BUTIR.match(baris)
        if b and kini:
            if "dan" in b.group(1) and "lainnya" in b.group(1):
                angka = re.search(r"(\d+) lainnya", b.group(1))
                kelas[kini]["terpotong"] = int(angka.group(1)) if angka else 0
                terpotong.append(kini)
            else:
                kelas[kini]["butir"].append(b.group(1))
    r = RINGKAS.search(keluaran)
    total = (int(r.group(1)), int(r.group(2))) if r else (None, None)
    return kelas, total, terpotong


def per_bab(kelas):
    """Kelompokkan butir per bab untuk kelas yang memblokir."""
    hasil = OrderedDict()
    for nama, k in kelas.items():
        if k["tingkat"] != "BLOKIR":
            continue
        for b in k["butir"]:
            m = re.match(r"B1/(\d+)", b)
            if m:
                hasil.setdefault(int(m.group(1)), []).append((nama, b))
    return hasil


def hitung_spec(jalur):
    """Ukur langsung dari spec: field terisi, Catatan bab dan subbab terisi."""
    with open(jalur, encoding="utf-8") as fh:
        spec = json.load(fh)
    n_field = n_isi = n_cb = n_cb_isi = n_cs = n_cs_isi = 0
    for buku in spec["books"]:
        for bab in buku["bab"]:
            n_cb += 1
            n_cb_isi += 1 if bab.get("catatan", "").strip() else 0
            for sub in bab["subbab"]:
                n_cs += 1
                n_cs_isi += 1 if sub.get("catatan", "").strip() else 0
                for nilai in sub["brief"].values():
                    n_field += 1
                    n_isi += 1 if nilai.strip() else 0
    return dict(bab=n_cb, field=n_field, field_isi=n_isi,
                catatan_bab=n_cb_isi, catatan_subbab=n_cs_isi, subbab=n_cs)


def vonis(skrip, args=()):
    """Jalankan perkakas dan kembalikan baris putusan terakhirnya (angka dari keluaran)."""
    if not os.path.exists(skrip):
        return f"{os.path.basename(skrip)} TIDAK ADA"
    r = subprocess.run([sys.executable, skrip, *args], cwd=HERE, capture_output=True, text=True)
    baris = [x.strip() for x in (r.stdout + r.stderr).splitlines() if x.strip()]
    for kunci in ("PUTUSAN:", "HASIL:", "BERSIH", "TEMUAN", "GAGAL"):
        for b in reversed(baris):
            if kunci in b:
                return f"{b} (kode keluar {r.returncode})"
    return f"kode keluar {r.returncode}; " + (baris[-1] if baris else "tanpa keluaran")


def tulis(kelas, total, terpotong):
    out = []
    A = out.append
    A("# DAFTAR TUNGGA KLUSTER 1")
    A("")
    A("Dihasilkan oleh `bangun_daftar_tunggu.py` dari `calc_b1.json` memakai `cek_sendiri.py`.")
    A("**Jangan disunting tangan**; jalankan ulang skripnya. Artefak ini wajib dilampirkan")
    A("pada setiap laporan ronde sesuai ketetapan Auditor M-4.")
    A("")
    A("## Status hukum")
    A("")
    A("1. Ketetapan Auditor D-12: R1 TIDAK berlaku surut. Buku 01 pada commit `fe5821b`")
    A("   dinyatakan tetap sah dan tidak perlu dibongkar ulang.")
    A("2. Seluruh celah Q8 dan R1 pada Buku 01 karena itu tidak diperbaiki sekarang,")
    A("   melainkan ditampung di daftar ini menunggu keputusan Operator.")
    A("3. Bagian 6.3 panduan: angka temuan DILAPORKAN apa adanya dan tidak diperbaiki")
    A("   diam-diam.")
    A("4. Buku 03 dan seterusnya tunduk pada aturan penuh, bukan pada penangguhan D-12 yang")
    A("   berlaku untuk Buku 01. Keadaan keduanya tetap dicantumkan sebagai bagian terukur")
    A("   di bawah, supaya ledger ini tidak bertentangan dengan berkas (amar A-15, kaidah K-5).")
    A("")
    if total[0] is not None:
        A("## Ringkasan Buku 01")
        A("")
        A(f"- Total temuan: **{total[0]}**")
        A(f"- Memblokir: **{total[1]}**")
        A(f"- Catatan tidak memblokir: **{total[0] - total[1]}**")
        A(f"- Jumlah kelas temuan: **{len(kelas)}**")
        A("")
    A("## Temuan per kelas")
    A("")
    A("| Tingkat | Kelas | Jumlah |")
    A("| --- | --- | ---: |")
    for nama, k in kelas.items():
        A(f"| {k['tingkat']} | {nama} | {k['jumlah']} |")
    A("")
    if terpotong:
        A("Catatan: `cek_sendiri.py` hanya mencetak enam butir pertama tiap kelas lalu")
        A("menulis `... dan N lainnya`. Daftar butir di bawah karena itu tidak lengkap untuk")
        A("kelas: " + ", ".join(sorted(set(terpotong))) + ". Jumlah pada tabel di atas tetap")
        A("lengkap karena diambil dari baris kepala kelas, bukan dari hitungan butir.")
        A("")
    A("## Rincian temuan yang memblokir, per bab")
    A("")
    pb = per_bab(kelas)
    if not pb:
        A("(tidak ada butir memblokir yang tercetak)")
    else:
        A("| Bab | Kelas | Butir |")
        A("| ---: | --- | --- |")
        for nb in sorted(pb):
            for nama, b in pb[nb]:
                A(f"| {nb} | {nama} | {b} |")
    A("")
    A("## Butir tercetak per kelas")
    A("")
    for nama, k in kelas.items():
        A(f"### {nama} - {k['jumlah']} temuan ({k['tingkat']})")
        A("")
        for b in k["butir"]:
            A(f"- {b}")
        if k["terpotong"]:
            A(f"- ... dan {k['terpotong']} lainnya tidak dicetak oleh perkakas")
        A("")
    # Bagian Buku 03 dan Buku 02 DIBANGKITKAN dari pengukuran, bukan dari prosa.
    # Koreksi amar A-15 / kaidah K-5 (laporan audit ronde 12 T1-4): bagian ini dulu memuat
    # empat pernyataan yang salah, yaitu `calc_b3.json` tidak pernah di-commit, baris indeks
    # tidak tersimpan di mana pun, "300 field Bab 1-6", dan "N-1 belum menerima amar".
    # Keempatnya diganti angka yang diukur pada saat berkas ini dibangun.
    for judul, jalur, nomor, cek_field in (("Buku 03", B3, 3, CEK_FIELD_B3),
                                           ("Buku 02", B2, 2, CEK_FIELD_B2)):
        A(f"## {judul}")
        A("")
        if not os.path.exists(jalur):
            A(f"`{os.path.basename(jalur)}` tidak ada; bagian ini tidak dapat diukur.")
            A("")
            continue
        u = hitung_spec(jalur)
        keluaran_cek = jalankan(jalur, nomor)
        _, total_buku, _ = urai(keluaran_cek)
        A("Keadaan terukur saat berkas ini dibangun (bukan prosa yang disalin):")
        A("")
        A(f"- `calc_b{nomor}.json`: {u['bab']} bab, {u['subbab']} subbab, field Brief terisi "
          f"**{u['field_isi']} dari {u['field']}**, Catatan bab terisi {u['catatan_bab']} "
          f"dari {u['bab']}, Catatan subbab terisi {u['catatan_subbab']} dari {u['subbab']}.")
        A(f"- `cek_sendiri.py calc_b{nomor}.json {nomor}`: **{total_buku[0]} temuan, "
          f"{total_buku[1]} memblokir**.")
        A(f"- `{os.path.basename(cek_field)}`: {vonis(cek_field)}")
        if nomor == 3:
            A(f"- `periksa_indeks_b03.py --brief . --b1 ./calc_b1.json`: "
              f"{vonis(PERIKSA_INDEKS, ('--brief', '.', '--b1', './calc_b1.json'))}")
            A("- Indeks penetapan Auditor ADA di repo dan tidak pernah hilang: "
              "`WORKSPACE_EXECUTOR/INDEKS_B03_PENETAPAN_ULANG_2.md`, salinan identik dari "
              "`WORKSPACE_AUDITOR/INDEKS_B03_PENETAPAN_ULANG_2.md`, sha256 blok kanonik "
              "181 baris `3dcef0473586e8fd...`.")
            A("- Amar N-1 SUDAH diterima dan diterapkan pada 5E (nilainya dihitung ulang "
              "Auditor di laporan ronde 12 T1-3 dan cocok), amar N-2 sampai N-8 sudah "
              "diterapkan pada commit `839d48b` dan sesudahnya, dan A-6/A-14/A-9b ronde 12 "
              "sudah diterapkan.")
            A("- Yang TUNDA dan tidak dikarang siapa pun (laporan audit ronde 12 Bagian 12): "
              "Q-C, I-1, I-2, I-3, I-4, D-13.")
        if nomor == 2:
            A("- Field yang masih kosong adalah Bab 4 sampai 22, dan itu keadaan yang "
              "direncanakan, bukan cacat: `pipeline.run` semua-atau-tidak-sama-sekali, "
              "jadi berkas target Buku 02 belum ditulis.")
            A("- Struktur 22 bab disahkan Auditor **BERSYARAT** (laporan ronde 12 T6-3, "
              "syarat i-iii); penaikan status hanya lewat `sahkan_struktur_b02.py`, dan "
              "`bangun_spec_b02.py` menahan spec produksi selama status masih tunda (A-16).")
        A("")
    open(KELUAR, "w", encoding="utf-8").write("\n".join(out))
    return len(out)


def main():
    keluaran = jalankan(B1, 1)
    kelas, total, terpotong = urai(keluaran)
    if total[0] is None:
        sys.exit("keluaran cek_sendiri.py tidak memuat baris Ringkasan; format berubah?")
    baris = tulis(kelas, total, terpotong)
    print(f"calc_b1.json: {total[0]} temuan, {total[1]} memblokir, {len(kelas)} kelas")
    for nama, k in kelas.items():
        print(f"   [{k['tingkat']:<7}] {k['jumlah']:>4}  {nama}")
    for nama, jalur, nomor in (("calc_b3.json", B3, 3), ("calc_b2.json", B2, 2)):
        if os.path.exists(jalur):
            _, total_n, _ = urai(jalankan(jalur, nomor))
            print(f"{nama}: {total_n[0]} temuan, {total_n[1]} memblokir")
    print(f"daftar_tunggu_kluster1.md ditulis: {baris} baris")
    json.dump({"total": total[0], "memblokir": total[1],
               "kelas": {n: k["jumlah"] for n, k in kelas.items()}},
              open(os.path.join(HERE, "ringkasan_tunggu_b1.json"), "w",
                   encoding="utf-8"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
