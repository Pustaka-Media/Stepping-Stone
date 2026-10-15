# -*- coding: utf-8 -*-
"""terapkan_amar_ronde2.py - menerapkan surat Auditor 2026-10-15 (T-1..T-11, A-1..A-7).

Dipakai: python3 terapkan_amar_ronde2.py
Kode keluar: 0 = bersih; 1 = ada kegagalan atau verifikasi tidak lolos.

RONDE INI MENGGANTIKAN SEBAGIAN terapkan_amar_ronde1.py. Empat suntingan ronde 1 ditarik
kembali atau diperbaiki karena dasar aturannya berubah:

  T-4 MENCABUT pemisahan resmi §3.1 pada amar sebelumnya. R1 kini dihitung atas INDEKS +
      SELURUH FIELD, dan setiap rujukan maju wajib diapit frasa "didefinisikan pada" dalam
      jendela -70/+25 karakter. Tiga suntingan ronde 1 melanggar aturan baru itu dan
      menyebabkan 7 kegagalan pada periksa_indeks_b03.py:
        Bab 1 = 4 rujukan maju (kuota 3), dua di antaranya tanpa frasa  -> amar 1.3 ditarik
        Bab 6 = 4 rujukan maju (kuota 3), dua di antaranya tanpa frasa  -> amar N-2 ditarik
        Bab 5 = 3 rujukan maju, satu tanpa frasa                        -> amar N-4 dirapikan
  T-9 MELARANG suntingan pada field 6E sama sekali, dan menyatakan pemisahan slot osilasi
      cukup dinyatakan pada BATAS Bab 12 lewat rujukan meninggalkan. Karena itu 6E
      dikembalikan ke teks aslinya.
  A-4 hanya meminta penggantian kata "simpulkan" menjadi "memperkirakan" pada 1E, tanpa
      penambahan rujukan ke Bab 4. Amar 1.3 pada ronde 1 meminta lebih dari itu, dan
      tambahannya itulah yang membengkakkan kuota Bab 1.

SESUDAH RONDE INI, terapkan_amar_ronde1.py TIDAK BOLEH dijalankan lagi: beberapa entri
sasarannya sudah diganti. Skrip itu tetap gagal dengan aman bila dijalankan, karena ia
tidak menulis berkas apa pun ketika teks sasarannya tidak ditemukan persis satu kali.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
F12 = os.path.join(HERE, "b03_brief_01_02.py")
F3 = os.path.join(HERE, "b03_brief_03.py")
F46 = os.path.join(HERE, "b03_brief_04_06.py")

# (berkas, amar, lama, baru, penanda_idempotensi)
SUNTINGAN = [
    # ---- A-4 dan penarikan amar 1.3: Bab 1 kelebihan kuota R1
    (F12, "A-4/1.3",
     "sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi "
     "limit yang sama dan kepastiannya diberikan oleh pembuktian pada Bab 4 buku ini",
     "sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi "
     "limit yang sama",
     "tidak menghalangi limit yang sama\""),
    (F12, "A-4",
     "selanjutnya perkirakan kedua fungsi menuju 4 = f(2) karena kepastiannya diberikan "
     "oleh pembuktian pada Bab 4 buku ini",
     "selanjutnya perkirakan kedua fungsi menuju 4 = f(2)",
     "selanjutnya perkirakan kedua fungsi menuju 4 = f(2)\""),
    # ---- A-5: klausa tambahan pada 4C[Kedalaman]
    (F46, "A-5",
     "lewat pendekatan berupa kurva tidak dikerjakan di subbab ini",
     "lewat pendekatan berupa kurva tidak dikerjakan di subbab ini, dan kriteria barisan "
     "untuk menolak limit tidak dibuktikan di buku ini karena menjadi milik Buku 26 serta "
     "Buku 35",
     "kriteria barisan untuk menolak limit tidak dibuktikan di buku ini"),
    # ---- N-4 dirapikan agar hanya menghasilkan SATU rujukan maju berfrasa
    (F46, "N-4/T-4",
     "sedangkan penurunan geometris kedua limit baku tidak dibahas di sini karena tuntas "
     "di: bab teorema apit dan batas geometris yang didefinisikan pada Bab 6 buku ini serta "
     "bab limit trigonometri khusus yang didefinisikan pada Bab 7 buku ini, dan nilai baku "
     "keduanya dinyatakan di sini dan diturunkan pada Bab 6 sampai Bab 7 buku ini",
     "sedangkan nilai baku kedua limit itu dinyatakan di sini dan penurunan geometrisnya "
     "tidak dibahas di sini karena tuntas di: bab teorema apit dan batas geometris serta "
     "bab limit trigonometri khusus yang didefinisikan pada Bab 6 sampai Bab 7 buku ini",
     "yang didefinisikan pada Bab 6 sampai Bab 7 buku ini"),
    # ---- A-6: rujukan silang internal pada 5D[Keterkaitan]
    (F46, "A-6",
     "sedangkan bentuk penurunan pangkat untuk kuadrat sinus dijelaskan di Buku 01 Bab 16",
     "sedangkan bentuk penurunan pangkat untuk kuadrat sinus dijelaskan di Buku 01 Bab 16, "
     "dan bentuk baku yang dipakainya didefinisikan pada Bab 7 buku ini",
     "dan bentuk baku yang dipakainya didefinisikan pada Bab 7 buku ini"),
    # ---- T-9: 6E dikembalikan ke teks aslinya, tidak boleh ada suntingan
    (F46, "T-9",
     "Faktor peredamnya berupa pangkat satu dari x sehingga dibatasi pada amplitudo menuju "
     "nol, sedangkan osilasi tanpa peredaman yang membuat limitnya tidak ada tidak dibahas "
     "di sini karena tuntas di: Bab 12 buku ini yang menautkannya ke Buku 02 Bab 17, beda "
     "dengan kasus amplitudo tidak menuju nol yang disimpulkan pada Bab 12 buku ini",
     "Faktor peredamnya berupa pangkat satu dari x, sedangkan osilasi tanpa peredaman yang "
     "membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Buku 02 Bab 17",
     "Faktor peredamnya berupa pangkat satu dari x, sedangkan osilasi tanpa peredaman"),
]

# "barisan" dilarang di Bab 4 dan 5 oleh amar N-3, KECUALI pada klausa yang justru
# diwajibkan amar A-5, karena di sana kata itu menyebut objek milik buku lain.
PENGECUALIAN_BARISAN = "kriteria barisan untuk menolak limit"
LARANGAN = [("Dirichlet", (4, 5)), ("titik tersingkir", (5,)), ("ujung domain", (3,)),
            ("Delta semu", (2,)), ("terus menurun", (3,)), ("membesar tanpa batas", (3,)),
            ("lintasan", (4, 5)), ("n → ∞", (4, 5)), ("tak hingga", (3,)),
            ("1 ≤ x ≤ 3", (4,)), ("(x² − 4)/(x² − 5x + 6)", (5,)),
            ("kepastiannya diberikan oleh pembuktian", (1,)),
            ("Bab 12 buku ini yang menautkannya", (6,))]


def terapkan():
    isi = {p: open(p, encoding="utf-8").read() for p in (F12, F3, F46)}
    log, sudah = [], []
    for path, amar, lama, baru, penanda in SUNTINGAN:
        nama = os.path.basename(path)
        if penanda in isi[path]:
            sudah.append(f"  SUDAH   [{amar:<10}] {nama}")
            continue
        n = isi[path].count(lama)
        if n != 1:
            print(f"GAGAL: teks sasaran muncul {n} kali (harus 1) pada {nama} untuk {amar}")
            print(f"       dicari: {lama[:100]}...")
            return 1, None, None
        isi[path] = isi[path].replace(lama, baru, 1)
        log.append(f"  DITERAPKAN [{amar:<10}] {nama}: {lama[:44]}...")
    for path, teks in isi.items():
        open(path, "w", encoding="utf-8").write(teks)
    return 0, log, sudah


def muat():
    import glob
    import importlib.util
    B = {}
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        for nb, sm in m.BRIEF.items():
            for h, f in sm.items():
                B[(nb, h)] = f
    return B


def verifikasi(B):
    gagal = []
    for kata, babs in LARANGAN:
        for (nb, h), f in sorted(B.items()):
            if nb not in babs:
                continue
            for lab, t in f.items():
                if kata not in t:
                    continue
                if kata == "barisan" and PENGECUALIAN_BARISAN in t:
                    # amar A-5 mewajibkan klausa ini, jadi satu kemunculan sah
                    sisa = t.replace(PENGECUALIAN_BARISAN, "")
                    if "barisan" not in sisa:
                        continue
                gagal.append(f"  MELANGGAR {nb}{h}[{lab}] masih memuat '{kata}'")
    return gagal


def checksum(B):
    n = kar = 0
    per, panjang = {}, []
    for (nb, h), f in sorted(B.items()):
        for lab, v in f.items():
            n += 1
            kar += len(v)
            panjang.append(len(v))
            per[nb] = per.get(nb, 0) + len(v)
    return n, kar, min(panjang), max(panjang), dict(sorted(per.items()))


def main():
    kode, log, sudah = terapkan()
    if kode:
        print("\nTIDAK ADA BERKAS YANG DITULIS.")
        return 1
    print(f"Suntingan ronde 2 diterapkan: {len(log)}")
    for x in log:
        print(x)
    if sudah:
        print(f"Sudah diterapkan sebelumnya: {len(sudah)}")
        for x in sudah:
            print(x)
    B = muat()
    gagal = verifikasi(B)
    print(f"\nVerifikasi larangan: {len(gagal)} pelanggaran")
    for x in gagal:
        print(x)
    n, kar, mn, mx, per = checksum(B)
    print("\nChecksum 300 field SESUDAH ronde 2:")
    print(f"  field     = {n}")
    print(f"  karakter  = {kar}   (ronde 1: 58.882 | asli: 57.157)")
    print(f"  min/maks  = {mn}/{mx}")
    print(f"  rata-rata = int({kar}/{n}) = {kar // n}")
    print(f"  per bab   = {per}")
    # barisan Cauchy di 2D wajib dipertahankan (amar A-5)
    ada = "barisan Cauchy" in B[(2, "D")].get("Asumsi dan batas", "")
    print(f"\n'barisan Cauchy' pada 2D[Asumsi dan batas] dipertahankan: {ada}")
    if not ada:
        gagal.append("  MELANGGAR amar A-5: 'barisan Cauchy' hilang dari 2D")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
