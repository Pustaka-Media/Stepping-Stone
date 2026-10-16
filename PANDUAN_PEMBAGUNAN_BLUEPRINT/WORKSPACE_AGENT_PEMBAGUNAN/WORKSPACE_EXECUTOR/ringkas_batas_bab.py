# -*- coding: utf-8 -*-
"""ringkas_batas_bab.py - menyingkat kolom `Batas bab` agar layak dicetak (putusan P-3).

Dipakai: python3 ringkas_batas_bab.py [--dry-run]

DASAR PUTUSAN
    Operator menjawab pertanyaan P-3 pada 2026-10-17: ketiga kolom bab tampak penting dan
    sebaiknya tersedia di Blueprint, tetapi berkas jadi tidak rapi bila ketiganya dicetak,
    dan Brief per subbab tidak dapat sepenuhnya mengantikannya. Putusannya: **cetak kolom
    `Batas bab` saja, dan tulis dengan singkat**.

    Pengukuran yang melatarbelangi: kolom `Batas bab` memuat rujukan pemilik tingkat bab
    yang tidak ada di Brief mana pun, yaitu 18 rujukan pada Buku 01 (0 tercermin di Brief),
    33 pada Buku 02 (5 tercermin), dan 29 pada Buku 03 (9 tercermin). Kaidah K-3 menetapkan
    rujukan di tingkat `Batas bab` dan indeks TIDAK dihitung kuota R1, sedangkan rujukan pada
    label Brief DIHITUNG dengan maksimal tiga per bab, sehingga rujukan itu mustahil
    dipindahkan ke Brief.

APA YANG DIKERJAKAN
    Setiap teks `Batas bab` disingkat menjadi bentuk padat yang MEMPERTAHANKAN SELURUH
    rujukan pemilik beserta angka babnya, karena justru rujukan itulah yang tidak dapat
    digantikan Brief. Yang dibuang adalah klausa pengisi yang mengulang `Cakupan` bab,
    misalnya "sehingga yang digarap di sini hanyalah ..." pada Buku 02.

PENJAGA (skrip berhenti tanpa menulis bila satu saja gagal)
    1. setiap rujukan pada teks ASLI wajib ada pada teks baru, dan teks baru tidak boleh
       memuat rujukan yang tidak ada pada teks asli;
    2. panjang teks baru wajib 60 sampai 170 karakter; lantai 60 adalah ambang
       `cek_sendiri.py` bagi `indeks batas`;
    3. teks baru wajib unik di dalam bukunya DAN di seluruh spec gabungan, karena
       `validate.py` menegakkan keunikan `Batas bab` lintas buku dalam satu berkas;
    4. teks baru tidak boleh identik dengan `Fokus` atau `Capaian` bab yang sama;
    5. teks baru wajib satu baris, tanpa fragmen terlarang, tanpa CJK, tanpa desimal
       bertitik, dan tidak boleh memakai elipsis.

Idempoten: teks yang sudah singkat dilaporkan SUDAH dan skrip keluar dengan kode 0.
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = {1: "calc_b1.json", 2: "calc_b2.json", 3: "calc_b3.json"}

MIN_CHAR, MAKS_CHAR = 60, 170
RX_RUJUKAN = re.compile(
    r"Buku \d+ Bab \d+(?: sampai Bab \d+)?(?:, Subbab [A-Z])?|Bab \d+ buku ini"
    r"|berkas [A-Za-z]+ Buku \d+")
LARANGAN_FRAGMEN = ("…", "...", "$", "\\", "](", "<b>", "<i>", "<br")
CJK = re.compile(r"[\u3000-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
DESIMAL_TITIK = re.compile(r"\d\.\d")

# (nomor buku, nomor bab) -> teks ringkas. Rujukan disalin apa adanya dari teks asli.
RINGKAS = {
    # ---------------- Buku 01 ----------------
    (1, 1): "Tanpa aksioma lapangan dan pembuktian kelengkapan; landasan formalnya milik Buku 35 Bab 1 dan Buku 26 Bab 10.",
    (1, 2): "Hanya pertidaksamaan linear dan nilai mutlak linear; pertidaksamaan kuadrat dan rasional milik Bab 3, limit ε-δ tidak disentuh.",
    (1, 3): "Tanpa asimtot; pembuat nol penyebut hanya menandai interval yang dikecualikan. lubang fungsi rasional milik Bab 21; asimtot formal milik Buku 06 Bab 6 sampai Bab 8.",
    (1, 4): "Tanpa bilangan kompleks dan tanpa limit berbentuk akar; rasionalisasi dibatasi pada bentuk prasyarat, sedangkan bentuk tak tentu 0/0 milik Buku 03 Bab 5.",
    (1, 5): "Tanpa faktorisasi atas bilangan kompleks yang milik Bab 6 dan tanpa turunan polinomial; aturan tanda Descartes dipakai sebagai alat hitung, bukan dibuktikan.",
    (1, 6): "Tanpa penguraian pecahan parsial lengkap yang milik Bab 7 dan tanpa pembuktian teorema dasar aljabar; teorema itu hanya dinyatakan lalu dipakai.",
    (1, 7): "Tanpa grafik fungsi rasional yang milik Bab 21 dan tanpa limit; penguraian pecahan parsial untuk keperluan integrasi tidak dikerjakan di buku ini.",
    (1, 8): "Tanpa kurva; kemiringan garis ditempatkan sebagai pendahulu turunan, bukan sebagai turunannya. Irisan kerucut dikerjakan pada Bab 9 dan Bab 10.",
    (1, 9): "Tanpa eksentrisitas umum dan tanpa rotasi sumbu untuk mereduksi suku xy; penurunan sifat fokus-direktriks dirujuk ke berkas Geometri Buku 07.",
    (1, 10): "Tanpa penurunan sifat fokus-direktriks yang milik berkas Geometri Buku 07; garis bantu di sini hanya pasangan y = ±(b/a)x, bukan asimtot formal lewat limit.",
    (1, 11): "Tidak mengajarkan uji garis vertikal karena kriteria itu milik Bab 12; kekontinuan dan limit menjadi wewenang Buku 03 Bab 1 sampai Bab 10.",
    (1, 12): "Tanpa invers fungsional yang milik Bab 19 dan tanpa diferensiasi implisit di Buku 07 Bab 1; lingkaran dipakai sebagai contoh pemisahan cabang, bukan irisan kerucut.",
    (1, 13): "Tanpa turunan fungsi komposisi yang milik Buku 04 Bab 3 dan tanpa efek grafik akibat komposisi di Buku 02; domain komposisi ditentukan secara aljabar.",
    (1, 14): "Tanpa integral dan tanpa pembuktian kemonotonan melalui turunan; simetri dipakai sebagai alat baca grafik, bukan pengganti analisis kualitatif di Buku 06.",
    (1, 15): "Tanpa aturan sinus dan kosinus serta penyelesaian segitiga sembarang yang milik berkas Trigonometri Buku 13; identitas kerja dibahas pada Bab 16.",
    (1, 16): "Tanpa pembuktian menyeluruh identitas di luar yang dipakai kerja kalkulus; hanya identitas yang muncul pada kerja kalkulus yang diturunkan di sini.",
    (1, 17): "Tanpa turunan aˣ maupun ln x yang milik Buku 04 Bab 6 dan tanpa model logistik di Buku 30 Bab 4; limit yang mendefinisikan e diperkenalkan lewat nilai numerik.",
    (1, 18): "Tanpa definisi kekontinuan dan klasifikasi diskontinuitas yang milik Buku 03 Bab 9 sampai Bab 10; fungsi sepotong diperkenalkan sebagai aturan, bukan objek limit.",
    (1, 19): "Tanpa rumus turunan fungsi invers yang milik Buku 07 Bab 9 dan tanpa grafik invers sebagai bahasan utama; cabang utama invers trigonometri hanya disiapkan.",
    (1, 20): "Tanpa uji turunan pertama dan kedua yang milik Buku 06 Bab 3 sampai Bab 5 dan tanpa limit formal; perilaku ujung dijelaskan lewat tanda suku utama.",
    (1, 21): "Tanpa pembahasan asimtot datar, tegak, dan miring yang milik Buku 06 Bab 6 sampai Bab 8; nilai di lubang ditentukan lewat penyederhanaan aljabar.",
    (1, 22): "Tanpa panjang busur yang milik Buku 13 Bab 5 dan tanpa integral lipat pada koordinat kutub di Buku 20 Bab 3; konversi dibatasi pada kurva dasar.",
    (1, 23): "Tanpa mengambil batas h menuju 0 dan tanpa notasi turunan yang milik Buku 04 Bab 1; penyederhanaan berhenti pada bentuk yang h-nya sudah tercoret dengan syarat h ≠ 0.",
    (1, 24): "Tanpa optimasi melalui turunan yang milik Buku 05 Bab 3 dan tanpa laju berkaitan di Buku 04 Bab 7; model dibatasi pada satu peubah bebas.",
    # ---------------- Buku 02 ----------------
    (2, 1): "Definisi formal pemetaan dan domain alami tuntas di Buku 01 Bab 11; uji garis vertikal tuntas di Buku 01 Bab 12.",
    (2, 2): "Pengertian fungsi dan cara menghitung nilainya dari aturan tuntas di Buku 01 Bab 11.",
    (2, 3): "Domain alami dari aturan aljabar tuntas di Buku 01 Bab 11; domain pecahan aljabar tuntas di Buku 01 Bab 7.",
    (2, 4): "Penyusunan fungsi model dari kendala geometri atau fisis tuntas di Buku 01 Bab 24.",
    (2, 5): "Penulisan nilai mutlak sebagai fungsi sepotong tuntas di Buku 01 Bab 18; akibat kepotongan aturan pada kekontinuan digarap di Buku 03 Bab 10.",
    (2, 6): "Uji aljabar sifat genap dan ganjil beserta periodisitas tuntas di Buku 01 Bab 14.",
    (2, 7): "Operasi aljabar pada dua fungsi beserta domain irisannya tuntas di Buku 01 Bab 13.",
    (2, 8): "Penyelesaian persamaan dan pertidaksamaan yang mendasari penggantian masukan tuntas di Buku 01 Bab 2.",
    (2, 9): "Sifat perkalian bilangan real dan operasi aljabar pada fungsi tuntas di Buku 01 Bab 13.",
    (2, 10): "Penggantian peubah pada sebuah persamaan beserta penyelesaiannya tuntas di Buku 01 Bab 2.",
    (2, 11): "Dekomposisi sebuah fungsi menjadi komposisi dua fungsi tuntas di Buku 01 Bab 13.",
    (2, 12): "Operasi aljabar komposisi beserta dekomposisinya tuntas di Buku 01 Bab 13; pengulangan komposisi sebagai bentuk berulang digarap di Buku 03 Bab 15.",
    (2, 13): "Sifat aljabar nilai mutlak tuntas di Buku 01 Bab 2; penulisannya sebagai aturan sepotong tuntas di Buku 01 Bab 18.",
    (2, 14): "Nilai fungsi trigonometri dalam radian tuntas di Buku 01 Bab 15; identitas kerja kalkulus tuntas di Buku 01 Bab 16.",
    (2, 15): "Perilaku grafik berupa akar, multiplisitas, dan ujung kurva tuntas di Buku 01 Bab 20.",
    (2, 16): "Operasi aljabar fungsi beserta dekomposisinya secara simbolik tuntas di Buku 01 Bab 13.",
    (2, 17): "Keberadaan limit pada fungsi berosilasi beserta teorema apit tuntas di Buku 03 Bab 6; perilaku osilasi tanpa redaman tuntas di Buku 03 Bab 12.",
    (2, 18): "Titik lubang terhapuskan pada fungsi rasional tuntas di Buku 01 Bab 21; penggolongan jenis diskontinuitas digarap di Buku 03 Bab 9 dan Buku 03 Bab 10.",
    (2, 19): "Analisis kualitatif berupa kemonotonan, kecekungan, dan asimtot sebagai alat sketsa tuntas di Buku 06 Bab 3 sampai Buku 06 Bab 8.",
    (2, 20): "Akibat galat penyederhanaan tanpa syarat domain pada pecahan aljabar tuntas di Buku 01 Bab 7; pada titik lubang tuntas di Buku 01 Bab 21.",
    (2, 21): "Fungsi model dari kendala geometri atau fisis tuntas di Buku 01 Bab 24; pencocokan kuadrat terkecil beserta galat numeriknya tidak digarap di buku ini.",
    (2, 22): "Bab ini tidak menambah konsep baru dan tidak mengulang penurunan; bahan latihannya disusun dari Bab 1 sampai Bab 21 buku ini dan dari alat baca grafik Buku 01.",
    # ---------------- Buku 03 ----------------
    (3, 1): "Tanpa definisi epsilon-delta dan urutan kuantor; ketelitian gagasan ini didefinisikan pada Bab 2 buku ini, dan domain alami bentuk aljabar milik Buku 01 Bab 11.",
    (3, 2): "Konstruksi bilangan real dan sifat kelengkapannya tidak diulang karena tuntas di: Buku 35 Bab 1; penolakan limit melalui dua wilayah didefinisikan pada Bab 4 buku ini.",
    (3, 3): "Titik ujung domain diperlakukan sebagai batas wilayah; penggolongan kecacatan kurva didefinisikan pada Bab 9 buku ini, dan fungsi bertingkat milik Buku 01 Bab 18.",
    (3, 4): "Fungsi dua peubah dan perambatan galat pembulatan tuntas di: Buku 15 dan Buku 29; perilaku tak hingga didefinisikan pada Bab 12 buku ini.",
    (3, 5): "Aturan turunan sebagai alat hitung tuntas di: Buku 04; aljabar pembatalan faktor serta pola selisih dan jumlah pangkat tuntas di Buku 01 Bab 7 dan Buku 01 Bab 6.",
    (3, 6): "Teorema apit tidak dibuktikan dari kelengkapan di sini dan pembuktiannya tuntas di: Buku 35 Bab 1; limit trigonometri yang memakainya didefinisikan pada Bab 7 buku ini.",
    (3, 7): "Identitas trigonometri tidak diturunkan di sini karena penurunannya tuntas di: Buku 01 Bab 15 sampai Bab 16; penjepit geometrisnya disediakan oleh Bab 6 buku ini.",
    (3, 8): "Kekontinuan diterima sebagai syarat teorema; syarat itu didefinisikan pada Bab 9 buku ini, dan kepastian selang bersarang dituntaskan di Buku 35 Bab 1 sampai Bab 3.",
    (3, 9): "Kekontinuan per operasi fungsi dan kekontinuan fungsi elementer didefinisikan pada Bab 13 buku ini; kasus fungsi yang aturannya berganti diserahkan ke bab berikutnya.",
    (3, 10): "Notasi kurung kurawal serta grafik fungsi lantai dan aturan diterima sebagai bahan baca dari Buku 01 Bab 18; pengujian di titik ujung mengikuti Bab 9 buku ini.",
    (3, 11): "Bukti tiap hukum tidak diulang di sini dan alat buktinya didefinisikan pada Bab 4 buku ini; syarat kekontinuan fungsi luar didefinisikan pada Bab 13 buku ini.",
    (3, 12): "Penamaan asimtot dituntaskan di Buku 06 Bab 6 sampai Bab 8; osilasi tanpa redaman yang di Bab 6 buku ini hanya sebagai pembanding, bentuk penolakannya lengkap di sini.",
    (3, 13): "Dasar satu titik dan penggolongan kecacatannya sudah tuntas di Bab 8, Bab 9, dan Bab 10 buku ini; kekontinuan seragam didefinisikan pada Bab 16 buku ini.",
    (3, 14): "Teori kekonvergenan barisan dan seluruh uji deret dituntaskan di Buku 26 dan Buku 27; yang digarap di sini kemonotonan sebagai kriteria keberadaan limit satu sisi.",
    (3, 15): "Bukti umum kekonvergenan relasi berulang milik Buku 26, dan kriteria kemonotonan disediakan oleh Bab 14 buku ini; yang digarap adalah cara menemukan nilainya.",
    (3, 16): "Pembuktian kedua teorema tidak diulang di sini dan tuntas di: Buku 35 Bab 1 sampai Bab 3; kekontinuan yang dipakai sudah didefinisikan pada Bab 9 dan Bab 13 buku ini.",
    (3, 17): "Bab ini tidak menambah konsep baru dan tidak mengulang pembuktian; bahan latihannya disusun dari Bab 1 sampai Bab 16 buku ini, dengan rujukan keluar ke Buku 02 Bab 17.",
}


def rujukan(teks):
    return sorted(m.group(0) for m in RX_RUJUKAN.finditer(teks))


def main():
    dry = "--dry-run" in sys.argv
    print("=" * 78)
    print("RINGKAS BATAS BAB (putusan Operator P-3: cetak Batas bab saja, ditulis singkat)")
    print("=" * 78)

    # Muat ketiga spec lebih dulu; tulis hanya bila SELURUH penjaga lolos.
    spec = {}
    for nomor, nama in SPEC.items():
        jalur = os.path.join(HERE, nama)
        if not os.path.exists(jalur):
            sys.exit(f"{nama} tidak ada")
        with open(jalur, encoding="utf-8") as fh:
            spec[nomor] = json.load(fh)

    # Peta (buku, bab) -> objek bab, dan kumpulkan teks baru untuk uji keunikan global.
    peta, sudah, n_baru = {}, 0, 0
    for nomor, data in spec.items():
        for bk in data["books"]:
            for bab in bk["bab"]:
                peta[(nomor, bab["number"])] = bab

    hilang = [k for k in RINGKAS if k not in peta]
    if hilang:
        sys.exit(f"kunci tabel tidak ditemukan di spec: {sorted(hilang)}")
    belum = [k for k in peta if k not in RINGKAS]
    if belum:
        sys.exit(f"bab tanpa teks ringkas di tabel: {sorted(belum)}")

    rencana = {}
    for kunci, baru in RINGKAS.items():
        bab = peta[kunci]
        lama = bab.get("batas", "")
        if not lama.strip():
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: kolom batas kosong; tabel tidak cocok")
        if lama.strip() == baru.strip():
            sudah += 1
            continue
        # Penjaga 1: rujukan asli utuh, tidak ada rujukan baru yang dikarang.
        rl, rb = rujukan(lama), rujukan(baru)
        if set(rl) - set(rb):
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: rujukan ASLI hilang: {sorted(set(rl)-set(rb))}")
        if set(rb) - set(rl):
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: rujukan BARU tidak ada pada asli: {sorted(set(rb)-set(rl))}")
        # Penjaga 2: panjang.
        if not (MIN_CHAR <= len(baru) <= MAKS_CHAR):
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: panjang {len(baru)} di luar {MIN_CHAR}-{MAKS_CHAR}")
        # Penjaga 4: tidak identik dengan fokus atau capaian.
        for kolom in ("fokus", "capaian"):
            if bab.get(kolom, "").strip() == baru.strip():
                sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: teks baru identik dengan {kolom}")
        # Penjaga 5: bentuk teks.
        if "\n" in baru:
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: teks baru lebih dari satu baris")
        for frag in LARANGAN_FRAGMEN:
            if frag in baru:
                sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: memuat fragmen terlarang {frag!r}")
        if CJK.search(baru):
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: memuat karakter CJK")
        if DESIMAL_TITIK.search(baru):
            sys.exit(f"B{kunci[0]}/Bab {kunci[1]}: memuat desimal bertitik")
        rencana[kunci] = (lama, baru)
        n_baru += 1

    # Penjaga 3: keunikan global atas SELURUH teks baru (termasuk yang sudah singkat).
    semua = {k: (peta[k].get("batas", "").strip() if k in sudah_dummy(rencana, sudah) else RINGKAS[k])
             for k in RINGKAS}
    lihat = {}
    for kunci, teks in semua.items():
        lihat.setdefault(teks, []).append(kunci)
    bentrok = {t: ks for t, ks in lihat.items() if len(ks) > 1}
    if bentrok:
        for t, ks in bentrok.items():
            print(f"  [GAGAL] teks bentrok pada {ks}: {t[:70]}")
        sys.exit("keunikan Batas bab gagal; tidak ada berkas yang ditulis")

    for kunci, (lama, baru) in rencana.items():
        print(f"  [GANTI] B{kunci[0]}/Bab {kunci[1]}: {len(lama)} -> {len(baru)} karakter")
        print(f"          baru: {baru}")

    if dry:
        print("-" * 78)
        print(f"DRY-RUN: {n_baru} teks akan diringkas, {sudah} sudah ringkas. Tidak ada berkas ditulis.")
        return 0

    # Tetapkan nilai baru pada objek spec yang sudah dimuat, baru tulis.
    for kunci, (_, baru) in rencana.items():
        peta[kunci]["batas"] = baru
    for nomor, nama in SPEC.items():
        jalur = os.path.join(HERE, nama)
        with open(jalur, "w", encoding="utf-8") as fh:
            json.dump(spec[nomor], fh, ensure_ascii=False, indent=2)
        print(f"  DITULIS: {nama}")

    total_lama = sum(len(l) for l, _ in rencana.values())
    total_baru = sum(len(b) for _, b in rencana.values())
    print("-" * 78)
    print(f"teringkas : {n_baru} teks ({total_lama} -> {total_baru} karakter, "
          f"rata-rata {total_lama/max(1,n_baru):.0f} -> {total_baru/max(1,n_baru):.0f})")
    print(f"sudah     : {sudah} teks")
    print("Sesudah skrip ini: jalankan rantai bangun Buku 03, suntik.py, suntik_b02.py, lalu run.")
    return 0


def sudah_dummy(rencana, sudah):
    """Bab yang teksnya sudah ringkas, agar tidak dihitung dua kali dalam uji keunikan."""
    return {k for k in RINGKAS if k not in rencana}


if __name__ == "__main__":
    sys.exit(main())
