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
    A("4. Buku 03 dan seterusnya TIDAK masuk daftar ini; aturan berlaku penuh baginya.")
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
    A("## Buku 03")
    A("")
    A("Bagian Buku 03 pada daftar ini **tidak dapat dibangun** sampai Auditor mengirim ulang")
    A("indeks Bagian 3. Alasannya: `calc_b3.json` tidak pernah di-commit dan hilang bersama")
    A("scratch, sedangkan baris indeks fokus, capaian, dan batas untuk Bab 1 sampai 17")
    A("beserta 85 judul subbabnya tidak tersimpan di mana pun dalam repo. Pemeriksaan")
    A("`git log --all`, `git fsck --lost-found`, dan `git reflog` semuanya kosong.")
    A("")
    A("Yang sudah pasti untuk Buku 03 dan tidak masuk daftar tunggu: 300 field Bab 1-6 lolos")
    A("`cek_sendiri.py` tanpa satu pun temuan Q8, R1, R3, maupun duplikasi Q8h terhadap")
    A("1.200 field Buku 01. Yang masih menggantung untuk Buku 03 adalah cacat materi N-1")
    A("pada Bab 5 Subbab E, plus N-2 sampai N-8 dan pertanyaan Q-A, Q-B, Q-C yang sudah")
    A("dilaporkan sendiri kepada Auditor dan belum menerima amar.")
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
    print(f"daftar_tunggu_kluster1.md ditulis: {baris} baris")
    json.dump({"total": total[0], "memblokir": total[1],
               "kelas": {n: k["jumlah"] for n, k in kelas.items()}},
              open(os.path.join(HERE, "ringkasan_tunggu_b1.json"), "w",
                   encoding="utf-8"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
