# -*- coding: utf-8 -*-
"""terapkan_p1_rujukan_trigonometri.py - menerapkan putusan Operator atas perkara P-1.

Dipakai: python3 terapkan_p1_rujukan_trigonometri.py

Sumber putusan: laporan audit enam lensa ronde 12 bagian 1 T1-1 dan bagian 11 P-1
(`WORKSPACE_AUDITOR/LAPORAN_AUDIT_6_LENSA_R12.md`), ralat Auditor
`RALAT_DAN_KAIDAH_AUDITOR_R12.md` bagian 1 butir 2, dan jawaban Operator 2026-10-17
yang memilih OPSI A: pemilik yang benar adalah `Buku 01 Bab 15 sampai Bab 16`
(terverifikasi dari `calc_b1.json`: Bab 15 "Trigonometri radian, lingkaran satuan, dan
nilai fungsi", Bab 16 "Identitas trigonometri kerja kalkulus").

Yang dikerjakan skrip ini, dan yang SENGAJA tidak dikerjakan:

1. Empat butir Buku 03 yang mendelegasikan penurunan identitas trigonometri ke
   "berkas Trigonometri Buku 04 sampai Buku 07" dialihkan ke pemilik terverifikasi.
   Dua butir berada di berkas brief (6C, 7B) dan dua butir berasal dari blok indeks
   Auditor (META Batas cakupan, Bab 7 batas); yang dari indeks dikoreksi oleh
   `bangun_spec_b03.py` lewat tabel KOREKSI_P1, karena berkas indeks adalah penetapan
   Auditor dan tidak boleh disunting Eksekutor (sha256 bloknya tetap diverifikasi).
2. Dua butir Buku 01 TIDAK dialihkan ke `Buku 01 Bab 15 sampai Bab 16`, dan alasannya
   dilaporkan, bukan disembunyikan: keduanya adalah batas milik Buku 01 sendiri.
   Bab 16 Buku 01 justru menyatakan bahwa pembuktian menyeluruh seluruh identitas
   TIDAK dikerjakan di sana, jadi menunjuk Bab 15 sampai Bab 16 sebagai pemilik
   pembuktian menyeluruh akan menciptakan rujukan yang menyangkal dirinya sendiri.
   Alamat lama yang tidak terverifikasi dihapus dari kedua butir itu, batas materinya
   tetap dinyatakan, dan penghapusan itu didaftarkan di ledger rujukan (amar A-13).
3. Dua butir Buku 01 lain yang menyebut "berkas Trigonometri Buku 13" (aturan sinus dan
   kosinus, penyelesaian segitiga sembarang) dan "berkas Trigonometri Buku 19" (deret
   fungsi periodik) TIDAK diubah nomornya: topiknya bukan identitas trigonometri, jadi
   opsi A tidak berlaku untuknya, dan tidak ada registri judul 36 buku di repo yang
   dapat memverifikasi alamat itu (perkara P-5). Keduanya didaftarkan di ledger sebagai
   TAK TERVERIFIKASI sesuai gerbang amar A-13.

Idempoten: substitusi yang sudah diterapkan dilaporkan SUDAH dan skrip berhenti dengan
kode 0. Setiap substitusi dijaga `count(lama) == 1`; bila teks sasaran tidak ditemukan
persis satu kali, skrip GAGAL dan tidak menulis berkas apa pun.
"""
import ast
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# (berkas, label laporan, teks lama, teks baru)
SUNTINGAN = [
    # --- Buku 03, berkas brief: 6C [Asumsi dan batas] ---
    ("b03_brief_04_06.py", "B3/6C [Asumsi dan batas]",
     "sedangkan pembuktian menyeluruh identitas trigonometri tidak dibahas di sini "
     "karena tuntas di: Trigonometri buku 04 sampai 07",
     "sedangkan penurunan identitas trigonometri kerja kalkulus yang dipakai sebagai "
     "alat tidak dibahas di sini karena tuntas di: Buku 01 Bab 15 sampai Bab 16"),

    # --- Buku 03, berkas brief: 7B [Asumsi dan batas] ---
    ("b03_brief_07.py", "B3/7B [Asumsi dan batas]",
     "sedangkan penurunan menyeluruh identitas trigonometri tidak dibahas di sini "
     "karena tuntas di: berkas Trigonometri buku 04 sampai buku 07",
     "sedangkan penurunannya dari identitas sudut rangkap tidak dibahas di sini "
     "karena tuntas di: Buku 01 Bab 16"),

    # --- Buku 01, META Batas cakupan: alamat tak terverifikasi dihapus ---
    ("calc_b1.json", "B1/META [Batas cakupan]",
     "pembuktian menyeluruh identitas trigonometri, aturan sinus dan kosinus di "
     "berkas Trigonometri Buku 04 sampai 07 dan 13",
     "aturan sinus dan kosinus serta penyelesaian segitiga sembarang di berkas "
     "Trigonometri Buku 13"),

    # --- Buku 01, Bab 16 batas: alamat tak terverifikasi dihapus ---
    ("calc_b1.json", "B1/Bab 16 [batas]",
     "Tanpa pembuktian menyeluruh seluruh identitas yang menjadi milik berkas "
     "Trigonometri Buku 04 sampai 07; hanya identitas",
     "Tanpa pembuktian menyeluruh seluruh identitas di luar yang dipakai kerja "
     "kalkulus; hanya identitas"),
]


def main() -> int:
    print("=" * 74)
    print("TERAPKAN PUTUSAN OPERATOR P-1 (OPSI A) ATAS RUJUKAN TRIGONOMETRI")
    print("=" * 74)

    # Muat semua berkas lebih dulu; hanya tulis bila SELURUH suntingan aman.
    isi = {}
    for nama, _, _, _ in SUNTINGAN:
        if nama not in isi:
            isi[nama] = io.open(os.path.join(HERE, nama), encoding="utf-8").read()

    n_baru = n_sudah = 0
    rencana = {}
    for nama, label, lama, baru in SUNTINGAN:
        teks = rencana.get(nama, isi[nama])
        c_lama, c_baru = teks.count(lama), teks.count(baru)
        if c_lama == 0 and c_baru >= 1:
            print(f"  [SUDAH]  {label} ({nama})")
            n_sudah += 1
            continue
        if c_lama != 1:
            print(f"  [GAGAL]  {label}: teks sasaran ditemukan {c_lama} kali di {nama} "
                  f"(harus persis 1); tidak ada berkas yang ditulis")
            return 1
        rencana[nama] = teks.replace(lama, baru, 1)
        print(f"  [GANTI]  {label} ({nama})")
        print(f"           lama : ...{lama[:78]}...")
        print(f"           baru : ...{baru[:78]}...")
        n_baru += 1

    for nama, teks in rencana.items():
        if nama.endswith(".py"):
            ast.parse(teks)                       # wajib tetap Python sah
        io.open(os.path.join(HERE, nama), "w", encoding="utf-8").write(teks)
        print(f"  DITULIS: {nama}")

    print("-" * 74)
    print(f"substitusi baru : {n_baru}")
    print(f"sudah diterapkan: {n_sudah}")
    print("TIDAK diubah (dilaporkan, didaftarkan di ledger A-13):")
    print("  - B1/Bab 15 [batas]  'berkas Trigonometri Buku 13'  (aturan sinus dan kosinus)")
    print("  - B1/14D [Keterkaitan] 'berkas Trigonometri Buku 19' (deret fungsi periodik)")
    print("  - B3/META [Batas cakupan] dan B3/Bab 7 [batas]: dikoreksi bangun_spec_b03.py")
    print("Sesudah skrip ini: python3 bangun_spec_b03.py; python3 suntik.py; "
          "python3 bangun_catatan_bab.py; python3 bangun_catatan_subbab.py; python3 suntik.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
