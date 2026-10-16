# -*- coding: utf-8 -*-
"""bangun_manifes.py - membangun MANIFES_ARTEFAK.md untuk dibaca Auditor.

Dipakai: python3 bangun_manifes.py

Sejak Pasal 39 disahkan, artefak kerja Executor berada di dalam repo sehingga Auditor dapat
membacanya langsung dari branch sesi Executor di remote. Manifes ini mencatat tiap berkas:
ukuran, sha256, jumlah baris, status keasliannya, dan perintah menjalankannya. Tujuannya
agar Auditor tidak perlu menebak berkas mana yang asli, mana yang rekonstruksi, dan mana
yang dihasilkan oleh skrip.

sha256 dicatat penuh, bukan dipotong, supaya kecocokan dapat dipastikan tanpa keraguan.
"""
import glob
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KELUAR = os.path.join(HERE, "MANIFES_ARTEFAK.md")

# status: ASLI = tidak pernah hilang | PULIH = dipulihkan dan teruji identik
#         REKONSTRUKSI = dibangun ulang dari bahan di repo, bukan byte-per-byte
#         BERSUMBER = sumber kebenaran isi yang keutuhannya terbukti checksum
STATUS = {
    "b03_brief_01_02.py": ("BERSUMBER", "100 field Brief Bab 1-2. Isi terbukti byte-exact lewat checksum, tetapi docstring pemulihannya ditambah sesudah kehilangan sehingga hash berkas berbeda dari sebelum hilang."),
    "b03_brief_03.py": ("BERSUMBER", "50 field Brief Bab 3. Seperti di atas. Docstringnya satu-satunya tempat judul bab verbatim tersisa di repo."),
    "b03_brief_04_06.py": ("BERSUMBER", "150 field Brief Bab 4-6. Seperti di atas. Docstringnya memuat catatan cacat N-1 pada Bab 5 Subbab E dan anggaran R1 yang kini tidak dapat diverifikasi."),
    "calc_b1.json": ("PULIH", "Spec Buku 01, dibangun ulang dengan export --buku 1 lalu disunting lewat perkakas tercatat. Angka validate-nya ada di bagian Pengukuran (amar A-15); pada ronde 12 spec ini disentuh terapkan_p1_rujukan_trigonometri.py untuk putusan Operator P-1."),
    "cek_sendiri.py": ("PULIH", "Penegak Q8 a-k, R1, R3, dan panjang baris indeks. Teruji identik: mereproduksi sembilan kelas temuan Buku 01 dengan angka yang sama persis."),
    "suntik.py": ("PULIH", "Penyuntik idempoten b03_brief_*.py ke calc_b3.json. Ditambah pengaman: menolak berjalan selama penanda PENDING_INDEKS_DARI_AUDITOR masih ada."),
    "bangun_acuan.py": ("REKONSTRUKSI", "Pengekstrak angka dari seluruh field yang ada (kini 500 field Bab 1-10). Enam galat versi awal dicatat pada RIWAYAT_GALAT di dalam berkasnya. Bagian input manual penulis kini memuat §15 untuk Bab 5 Subbab E dan §16 untuk angka trigonometri Bab 7."),
    "angka_acuan_b03.md": ("REKONSTRUKSI", "Tabel acuan hasil ekstraksi. BUKAN pemulihan 278 baris §1-§14 yang hilang. Jangan disunting tangan; jalankan ulang bangun_acuan.py. Jumlah baris dan kejadian angkanya berubah setiap kali field berubah, jadi angkanya tidak ditulis di sini (amar A-15); lihat keluaran bangun_acuan.py dan bagian Pengukuran."),
    "kandidat_angka_b03.json": ("REKONSTRUKSI", "10 ruas aritmetika yang dapat diuji mesin, masukan bagi rehitung_b03.py."),
    "rehitung_b03.py": ("REKONSTRUKSI", "Penguji ulang angka ruas delta dan epsilon. Cakupannya dicetak sendiri oleh skripnya dan tidak disalin ke sini (amar A-15); laporan audit ronde 12 T4-2 menilai cakupan itu terlalu sempit, sehingga amar A-8 dan A-9 menambah klausa_hasil_b03.json dan uji_bab_b03.py. Angka Bab 7 tidak terjangkau skrip ini karena Bab 7 tidak memuat delta maupun epsilon; celah itu ditutup uji_trig_b07.py yang kini dipakai ulang uji_bab_b03.py."),
    "bangun_daftar_tunggu.py": ("REKONSTRUKSI", "Penurun daftar tunggu dari calc_b1.json lewat cek_sendiri.py."),
    "daftar_tunggu_kluster1.md": ("REKONSTRUKSI", "Artefak wajib tiap ronde (M-4). 403 temuan, 48 memblokir, 8 kelas pada Buku 01. Jangan disunting tangan."),
    "ringkasan_tunggu_b1.json": ("REKONSTRUKSI", "Ringkasan mesin dari daftar tunggu, untuk pembandingan cepat antar ronde."),
    "indeks_b03.py": ("REKONSTRUKSI", "Inventaris indeks Buku 03 dalam tiga golongan: terbukti dari repo, dari memori sesi yang diuji silang, dan hilang."),
    "indeks_b03_inventaris.json": ("REKONSTRUKSI", "Keluaran mesin indeks_b03.py, termasuk daftar 20 alamat lintas buku yang benar-benar tertulis pada field."),
    "PERMINTAAN_INDEKS_BUKU_03.md": ("ASLI", "Permintaan pengiriman ulang indeks kepada Auditor, disusun ronde ini."),
    "README_STATUS_PEMULIHAN.md": ("ASLI", "Catatan status pemulihan, koreksi atas catatan Executor sendiri, dan riwayat enam galat perkakas."),
    "MANIFES_ARTEFAK.md": ("REKONSTRUKSI", "Berkas ini. Dihasilkan oleh bangun_manifes.py, jangan disunting tangan."),
    "bangun_manifes.py": ("ASLI", "Pembangun berkas ini. Mencatat ukuran, sha256 penuh, jumlah baris, status keaslian, dan perintah menjalankan tiap berkas. Berkas keluarannya tidak ikut didaftar karena hash sebuah berkas tidak dapat memuat hash dirinya sendiri."),
    # --- Berkas Auditor yang disalin apa adanya pada commit 28cfa18 (jangan disunting Executor)
    "INDEKS_B03_PENETAPAN_ULANG_2.md": ("ASLI", "Berkas Auditor dari branch arena/efbcc74e commit 3c79656, disalin apa adanya pada commit 28cfa18. Sejak T-1 ini satu-satunya sumber indeks Buku 03 yang berlaku. Blok indeksnya 181 baris, 24198 karakter, sha256 3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30, sudah diverifikasi cocok sebelum dipakai."),
    "periksa_indeks_b03.py": ("ASLI", "Pemeriksa mekanik Auditor atas blok indeks dan field. Mencetak tabel kuota R1 pada bagian 7 dan R3 pada bagian 8, dan keluar dengan kode 1 bila ada kegagalan. Disalin apa adanya; Executor tidak boleh menyuntingnya."),
    "JUMLAH_BAB_36_BUKU.md": ("ASLI", "Tabel Auditor yang menetapkan 624 bab untuk 36 buku. Menggantikan hitungan 223 bab yang dinyatakan TIDAK SAH oleh T-2 karena rules.MIN_BAB_PER_BUKU 15 ditegakkan sebagai ERROR."),
    "AMAR_AUDITOR_B03_RONDE1.md": ("ASLI", "Rekaman amar Auditor atas Bab 1-6 yang Executor tulis dari suratnya. Sebagian butirnya kemudian dicabut oleh surat 2026-10-15: T-4 mencabut pemisahan resmi §3.1, dan T-7 menyatakan 6B, 5D, 4B, serta 2E sudah diterapkan sehingga tidak boleh diulang."),
    # --- Perkakas dan artefak yang dibangun Executor pada ronde 2 dan ronde 3
    "bangun_spec_b03.py": ("ASLI", "Pembangun calc_b3.json dari blok indeks penetapan ulang. Menolak menulis bila sha256 blok tidak cocok, bila jumlah butir tidak persis 17 bab dan 85 subbab dan 850 field, atau bila ada baris indeks di bawah 60 karakter."),
    "calc_b3.json": ("REKONSTRUKSI", "Spec Buku 03. Dibangun oleh bangun_spec_b03.py lalu diisi suntik.py dari b03_brief_*.py, kemudian Catatan bab dan Catatan subbab dipasang dan suntik.py dijalankan ulang (rantai lima langkah). Sejak T-11a spec wajib di-commit pada ronde yang sama ketika ia dibangun. Angka validate-nya TIDAK ditulis di sini karena angka prosa terbukti basi (amar A-15); lihat bagian Pengukuran."),
    "gabung_13.json": ("REKONSTRUKSI", "Gabungan Buku 01 dan Buku 03, dibangun ulang oleh suntik.py supaya uji keunikan Q8h dan uji R3 berjalan lintas buku. Angka validate-nya ada di bagian Pengukuran, bukan di sini (amar A-15: berkas ini pernah tercatat 500 ERROR padahal keadaannya sudah 0 ERROR)."),
    "cek_field_b03.py": ("ASLI", "Penegak mutu tingkat field yang bekerja tanpa spec, membaca b03_brief_*.py langsung: Q8 a sampai Q8 k, R1, dan larangan karakter. Ambangnya dipetik dari amar §2; menurunkan ambang adalah temuan terhadap audit. Saat ini melaporkan tepat satu temuan, yaitu Q8i pada B5/D akibat amar A-6."),
    "terapkan_amar_ronde1.py": ("ASLI", "Penerap suntingan amar ronde 1 dengan pengaman idempotensi. Kini historis: tiga suntingannya ditarik kembali pada ronde 2 karena T-4 mencabut §3.1, dan menjalankannya ulang gagal secara aman tanpa menulis apa pun."),
    "terapkan_amar_ronde2.py": ("ASLI", "Penerap enam suntingan amar ronde 2: A-4, penarikan 1.3 dua kali, A-5, perapian N-4, A-6, dan pengembalian 6E sesuai T-9. Memuat daftar LARANGAN dan klausul PENGECUALIAN_BARISAN yang menyelamatkan frasa barisan Cauchy pada 2D."),
    "ANGGARAN_R1_B03.md": ("REKONSTRUKSI", "Tabel kuota rujukan maju R1 per bab beserta aturan T-4 dan perkara terbuka A-6 melawan Q8i. Jangan disunting tangan."),
    "bangun_anggaran_r1.py": ("ASLI", "Pembangun ANGGARAN_R1_B03.md yang menjalankan periksa_indeks_b03.py lalu menyalin tabel kuota bagian 7 apa adanya. Dibuat karena T-3 melarang kuota diingat, dan karena tabel salinan tangan terbukti basi sesudah Bab 7 ditulis."),
    "b03_brief_08.py": ("ASLI", "50 field Brief Bab 8 Teorema nilai antara dan keberadaan akar, dibangun pada ronde 9 dari indeks penetapan ulang baris 124-133. Seluruh angkanya dihitung ulang dengan python3 sebelum ditulis: f(x) = x² − 2 beserta lima langkah bagi dua, p(x) = x³ + 2x + 1, q(x) = x³ − 3x + 1, g(x) = 1/x, dan h(x) = (x − 1)². Memakai nol rujukan maju sehingga kuota R1 Bab 8 tetap 1 dari 3."),
    "b03_brief_09.py": ("ASLI", "50 field Brief Bab 9 Kekontinuan satu titik dan klasifikasi diskontinuitas, dibangun pada ronde 9 dari indeks penetapan ulang baris 135-144. Nilai fungsi Thomae dihitung dengan fractions.Fraction supaya pecahannya disederhanakan lebih dulu, karena nilainya satu dibagi penyebut dan bukan p dibagi q; satu galat penulisan 3/4 sebagai 0,75 ditemukan dan dibetulkan menjadi 0,25 sebelum berkas ini ditulis. Memakai nol rujukan maju sehingga kuota R1 Bab 9 tetap 1 dari 3."),
    "b03_brief_10.py": ("ASLI", "50 field Brief Bab 10 Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak, dibangun pada ronde 9 dari indeks penetapan ulang baris 146-155. Fungsi lantai dihitung dengan math.floor. Memakai nol rujukan maju sehingga kuota R1 Bab 10 tetap 0 dari 3."),
    "PRATINJAU_RENDER_B03_BAB1_10.md": ("REKONSTRUKSI", "Pratinjau Buku 03 Bab 1-10, 500 field, 1.022 baris dan 127.828 byte pada layout Operator 2026-10-16, memuat 10 Catatan bab yang sudah dibangun. Menggantikan PRATINJAU_RENDER_B03_BAB1_7.md sebagai pratinjau terbaru. Uji round-trip memberi 0 field berbeda sehingga isinya terbukti setia pada spec. Jangan disunting tangan; jalankan ulang bangun_pratinjau.py 10."),
    "PRATINJAU_RENDER_B03_BAB1_10_CATATAN.md": ("REKONSTRUKSI", "Berkas pendamping pratinjau Bab 1-10, berisi keterangan bahwa pratinjau bukan berkas target. Dipisahkan karena layout Operator 2026-10-16 tidak menyisakan wilayah yang diabaikan parser."),
    "b03_brief_07.py": ("ASLI", "50 field Brief Bab 7, ditulis pada ronde 3 dari indeks penetapan ulang. Belum pernah ada sebelumnya sehingga tidak mungkin hilang. Seluruh angkanya dihitung ulang oleh uji_trig_b07.py, dan 300 field Bab 1-6 terbukti tetap byte-identik sesudah berkas ini masuk."),
    "uji_trig_b07.py": ("ASLI", "Penghitung ulang angka trigonometri Bab 7 langsung dari math.sin, math.cos, math.tan, dan math.pi. Menguji dua arah: nilainya dihitung lalu stringnya dicari pada field yang disebut, sehingga suntingan angka tanpa hitung ulang akan gagal. Dibuat karena rehitung_b03.py tidak menjangkau Bab 7 yang tidak memuat delta maupun epsilon."),
    "buat_sampel_acak.py": ("ASLI", "Pengambil sampel acak 10 persen field untuk spot-check Q8 Auditor yang diwajibkan laporan per ronde. Benihnya dicetak pada keluaran supaya Auditor dapat mereproduksi sampel yang sama persis."),
    "SAMPEL_ACAK_RONDE3.md": ("REKONSTRUKSI", "Sampel ronde 3: 35 field dari populasi 350, benih 20261018, tersebar di Bab 1 sampai Bab 7. Isi fieldnya disalin apa adanya, bukan diringkas."),
    "bangun_pratinjau.py": ("ASLI", "Perender field yang sudah ditulis menjadi Markdown memakai blueprint_tools.render, yaitu mesin yang sama dengan perintah run. Dibuat karena berkas target tidak dapat ditulis sebelum seluruh 850 field ada. Keluarannya ditaruh di folder kerja, bukan di BLUEPRINT_PRODUKSI_EBOOK/, dan diuji round-trip: hasil render diekspor balik lalu dibandingkan byte-per-byte dengan calc_b3.json."),
    "migrasi_buku01.py": ("ASLI", "Pemindah Buku 01 dari Calculus.md ke berkas per-buku atas perintah Operator 2026-10-16. Penulisan isi dilakukan oleh blueprint_tools run, bukan oleh skrip ini; skrip hanya memasang header kanonik lewat render_header. Intinya adalah uji kesetiaan: segmen Buku 01 dipotong dari Calculus.md memakai parse.split_file sebelum migrasi lalu dibandingkan byte-per-byte dengan segmen pada target sesudahnya. Idempoten: run kedua beralih ke mode verifikasi dan tidak menulis apa pun."),
    "siapkan_target_b03.py": ("ASLI", "Pemasang header kanonik pada berkas target per-buku Blueprint Buku 03.md yang ditetapkan Operator 2026-10-16. Header dibangun oleh blueprint_tools.render.render_header, bukan ditulis tangan, dan judulnya dibaca dari baris JUDUL BUKU pada blok indeks Auditor lalu dicocokkan dengan baris pertama berkas; bila tidak sama persis skrip menolak menulis. Idempoten: run kedua melaporkan SUDAH SIAP dan tidak menulis apa pun."),
    "PRATINJAU_RENDER_B03_BAB1_7.md": ("REKONSTRUKSI", "Pratinjau Buku 03 Bab 1-7, 350 field, 716 baris dan 87.876 byte pada layout Operator 2026-10-16, sudah memuat 7 Catatan bab yang dibangun. BUKAN berkas target dan bukan pengganti Calculus.md. Uji round-trip memberi 0 field berbeda, jadi isinya terbukti setia pada spec. Catatan penjelasnya tidak lagi disesapkan di dalam berkas karena layout baru tidak menyisakan wilayah yang diabaikan parser; catatan itu kini berkas pendamping PRATINJAU_RENDER_B03_BAB1_7_CATATAN.md. Jangan disunting tangan; jalankan ulang bangun_pratinjau.py."),
    "aljabar_layout_lama.json": ("REKONSTRUKSI", "Cadangan isi Aljabar.md yang diekspor SEBELUM perkakas diubah ke layout Operator 2026-10-16, karena sesudah refactor ekspor setia dari berkas berlayout lama tidak mungkin lagi. Isinya 24 buku, 360 bab, 1.802 subbab, 18.020 field Brief, 240 label META, dan 1.080 field bab lama dalam 2.873.093 byte. Inilah satu-satunya tempat field Fokus bab, Capaian bab, Batas bab, dan META milik Aljabar masih lengkap, jadi berkas ini tidak boleh dihapus. Sudah dimigrasi menambah field catatan kosong oleh migrasi_spec_catatan.py."),
    "ukur_status_katalog.py": ("ASLI", "Pengukur status field seluruh Blueprint Buku di folder Calculus plus Aljabar.md, dibangun pada ronde 10 atas permintaan Operator. Melaporkan dua sumber secara terpisah dan tidak mencampurnya, yaitu berkas target yang dilihat pembaca katalog dan spec yang menjadi sumber kebenaran bagi perintah run, sebab sebuah buku dapat sudah dibangun di spec tetapi belum terrender ke target selama run masih menolak karena ERROR. Mengukur judul, bab, subbab, field Brief terisi, Catatan bab dan subbab terisi, hasil validasi, jumlah baris, dan sha256 tiap berkas. Pemetaan spec ke nomor buku ditulis tegas dan bukan dipindai otomatis, karena aljabar_layout_lama.json memuat buku bernomor 1 sampai 24 milik Aljabar.md yang nomornya bertabrakan dengan katalog Calculus. Hanya membaca, tidak menulis berkas target."),
    "STATUS_FIELD_KATALOG_CALCULUS.md": ("REKONSTRUKSI", "Keluaran ukur_status_katalog.py: tabel 36 berkas per-buku beserta status field masing-masing, dua blok jumlah yang dipisah antara yang sudah dibangun dan yang benar-benar ada pada berkas target, serta baris Aljabar.md dan keterangan bahwa Calculus.md sudah dihapus. Jangan disunting tangan; bangkitkan ulang dengan python3 ukur_status_katalog.py."),
    "b03_brief_11_13.py": ("BERSUMBER", "Naskah Brief Buku 03 Bab 11 sampai 13, 150 field. Judul bab dan subbab disalin dari blok indeks Auditor yang sha256-nya terverifikasi, seluruh angkanya dihitung ulang dengan python3 sebelum ditulis, dan memakai nol rujukan maju."),
    "b03_brief_14_16.py": ("BERSUMBER", "Naskah Brief Buku 03 Bab 14 sampai 16, 150 field. Tidak merujuk Buku 15 dan Buku 29 karena nomor bab keduanya belum diterbitkan dan Bagian 6 angka 3 indeks melarang mengarang nomor."),
    "b03_brief_17.py": ("BERSUMBER", "Naskah Brief Buku 03 Bab 17, 50 field bab sintesis. Kelima subbab memakai Buku 02 Bab 17 sebagai satu-satunya rujukan keluar, mematuhi BATAS Bab 17 pada indeks Auditor."),
    "INDEKS_B02_RANCANGAN_EKSEKUTOR.md": ("ASLI", "Rancangan indeks Buku 02, 22 bab dan 110 subbab; penandanya sudah dinaikkan menjadi DISAHKAN AUDITOR oleh sahkan_struktur_b02.py sesudah seluruh gerbang T6-3 terpenuhi. Menyimpang dari standar baris 821 atas perintah tegas Operator ronde 11; delapan bab terkunci oleh rujukan yang sudah ada di calc_b1.json dan calc_b3.json."),
    "bangun_spec_b02.py": ("ASLI", "Pembangun calc_b2.json dari blok indeks Buku 02. Menolak menulis bila penanda pengesahan tertunda hilang, jumlah bab bukan 22, label META atau Brief tidak persis sepuluh, ada baris indeks di bawah 60 karakter, atau ada judul Subbab E yang tidak diawali Kasus batas."),
    "calc_b2.json": ("REKONSTRUKSI", "Spec Buku 02 lengkap: 22 bab, 110 subbab, 1.100 field Brief terisi, 22 Catatan bab dan 110 Catatan subbab terpasang; validate 0 ERROR, 0 WARN, 163 INFO dan cek_sendiri 0 temuan. Dirender ke berkas target Blueprint Buku 02.md dengan sha256 yang stabil lintas dua run."),
    "b02_brief_01_03.py": ("BERSUMBER", "Naskah Brief Buku 02 Bab 1 sampai 3, 150 field. Subbab 1D dan 1E hanya menggarap ciri visual kurva dan mendelegasikan uji garis vertikal ke Buku 01 Bab 12 karena uji itu bukan milik buku ini."),
    "cek_field_b02.py": ("ASLI", "Penegak mutu tingkat field Buku 02. Ambang dan regex disalin apa adanya dari cek_field_b03.py yang tidak disunting sama sekali, dengan dua beda: sumbernya b02_brief_*.py dan kolam pembanding keunikannya Buku 01 DAN Buku 03 sekaligus."),
    "suntik_b02.py": ("ASLI", "Penyuntik naskah b02_brief_*.py ke calc_b2.json dan pembangun gabung_123.json. Pengaman PENDING_INDEKS diganti penuntutan penanda MENUNGGU PENGESAHAN AUDITOR pada berkas indeks Buku 02."),
    "INDEKS_B04_RANCANGAN_EKSEKUTOR.md": ("ASLI", "Rancangan indeks Buku 04, 17 bab dan 85 subbab; tujuh bab pertama terkunci oleh 32 rujukan dari Buku 01, 02, dan 03. Penandanya sudah dinaikkan menjadi DISAHKAN AUDITOR oleh sahkan_struktur_b04.py sesudah seluruh gerbang preseden T6-3 terpenuhi."),
    "bangun_spec_b04.py": ("ASLI", "Pembangun calc_b4.json dari blok indeks Buku 04. Menahan hasil ke calc_b4.json.TUNDA selama penanda masih MENUNGGU PENGESAHAN AUDITOR dan menolak menulis bila jumlah bab bukan 17 atau label META dan Brief tidak persis sepuluh."),
    "sahkan_struktur_b04.py": ("ASLI", "Satu-satunya jalan menaikkan status pengesahan struktur Buku 04, mengikuti preseden gerbang T6-3 Buku 02: sha blok indeks, cek_field_b04 bersih atas 850 field, validate 0 ERROR, kecocokan struktur .TUNDA, dan kelengkapan field."),
    "cek_field_b04.py": ("ASLI", "Penegak mutu tingkat field Buku 04 tanpa calc_b4.json. Ambang dan regex sama dengan versi Buku 02; kolam pembanding keunikannya Buku 01, 02, dan 03 sekaligus (5.499 klausul) dan sumber naskahnya b04_brief_*.py."),
    "suntik_b04.py": ("ASLI", "Penyuntik naskah b04_brief_*.py ke calc_b4.json dan pembangun gabung_1234.json. Menuntut penanda status pada berkas indeks Buku 04 tetap terbaca sebelum menyuntik."),
    "calc_b4.json": ("REKONSTRUKSI", "Spec Buku 04 lengkap: 17 bab, 85 subbab, 850 field Brief terisi, 17 Catatan bab dan 85 Catatan subbab terpasang; validate 0 ERROR, 0 WARN, 73 INFO dan cek_sendiri 0 temuan dengan Q8g 17 dari 17. Dirender ke Blueprint Buku 04.md dengan sha256 stabil lintas dua run."),
    "calc_b4.json.TUNDA": ("REKONSTRUKSI", "Hasil bangun_spec_b04.py selama struktur masih tertahan. Bukan masukan run; disimpan sebagai pembanding gerbang struktur sahkan_struktur_b04.py."),
    "gabung_1234.json": ("REKONSTRUKSI", "Spec gabungan Buku 01, 02, 03, dan 04 hasil suntik_b04.py, untuk menguji duplikasi kalimat dan keunikan Catatan lintas empat buku sekaligus."),
    "b04_brief_01_02.py": ("ASLI", "100 field Brief Buku 04 Bab 1 sampai 2 (definisi turunan dan garis singgung; turunan dari definisi untuk pangkat dan akar)."),
    "b04_brief_03_04.py": ("ASLI", "100 field Brief Buku 04 Bab 3 sampai 4 (aturan penjumlahan, hasil kali, dan rantai; garis singgung dan garis normal)."),
    "b04_brief_05_06.py": ("ASLI", "100 field Brief Buku 04 Bab 5 sampai 6 (aturan hasil bagi dan fungsi rasional; turunan trigonometri, eksponensial, dan logaritma)."),
    "b04_brief_07_08.py": ("ASLI", "100 field Brief Buku 04 Bab 7 sampai 8 (turunan parametrik dan laju berkaitan; turunan tingkat tinggi)."),
    "b04_brief_09_10.py": ("ASLI", "100 field Brief Buku 04 Bab 9 sampai 10 (diferensiasi implisit; turunan fungsi invers)."),
    "b04_brief_11_12.py": ("ASLI", "100 field Brief Buku 04 Bab 11 sampai 12 (diferensiasi logaritmik; keterdiferensialan dan turunan sepihak)."),
    "b04_brief_13_14.py": ("ASLI", "100 field Brief Buku 04 Bab 13 sampai 14 (diferensial dan aproksimasi linear; fungsi sepotong dan nilai mutlak)."),
    "b04_brief_15_16.py": ("ASLI", "100 field Brief Buku 04 Bab 15 sampai 16 (teorema Rolle dan nilai rata-rata; strategi diferensiasi)."),
    "b04_brief_17.py": ("ASLI", "50 field Brief Buku 04 Bab 17, bab sintesis yang Cakupan Subbab A-nya menyebut ketujuh belas kelompok konsep wajib sehingga Q8g mencatat 17 dari 17 terliput."),
    "bangun_catatan_bab_b04.py": ("ASLI", "Pembangun 17 Catatan bab Buku 04 dari fokus, capaian, dan batas tiap bab, dengan penjaga yang sama seperti versi Buku 02: tanpa rujukan, isi lama di luar catatan utuh, dan tidak ada ERROR baru. Idempoten."),
    "ukur_maju_b04.py": ("ASLI", "Pengukur rujukan maju R1 per bab pada calc_b4.json, salinan terarah dari pengukur Buku 02."),
    "perbaiki_r1_b04.py": ("ASLI", "Penertib anggaran R1 Buku 04: memasang frasa didefinisikan pada pada rujukan maju yang dipertahankan dan mengalihkan kelebihan kuota pada field Kedalaman dan Asumsi menjadi sebutan deskriptif. Idempoten."),
    "topik_sintesis_b04.json": ("ASLI", "Sidecar Q8g Buku 04: 17 topik dari daftar bernomor di META[Cakupan], bab sintesis Bab 17."),
    "SAMPEL_ACAK_B4_RONDE12.md": ("ASLI", "Sampel acak 10 persen field Buku 04 yang terisi (amar A-11): 85 dari 850 field, benih 20261018."),
    "b02_brief_05_06.py": ("ASLI", "100 field Brief Buku 02 Bab 5 sampai 6 (fungsi sepotong termasuk fungsi lantai; simetri grafik dan bentuk tangga)."),
    "b02_brief_07_08.py": ("ASLI", "100 field Brief Buku 02 Bab 7 sampai 8 (pergeseran tegak dan mendatar)."),
    "b02_brief_09_10.py": ("ASLI", "100 field Brief Buku 02 Bab 9 sampai 10 (skala tegak dan mendatar)."),
    "b02_brief_11_12.py": ("ASLI", "100 field Brief Buku 02 Bab 11 sampai 12 (gabungan transformasi; komposisi fungsi dan pengulangan komposisi)."),
    "b02_brief_13_14.py": ("ASLI", "100 field Brief Buku 02 Bab 13 sampai 14 (pencerminan dan nilai mutlak; transformasi grafik trigonometri)."),
    "b02_brief_15_16.py": ("ASLI", "100 field Brief Buku 02 Bab 15 sampai 16 (menyusun persamaan dari gambar; operasi grafik titik demi titik)."),
    "b02_brief_17_18.py": ("ASLI", "100 field Brief Buku 02 Bab 17 sampai 18 (pembacaan grafik berosilasi; penandaan lubang dan loncatan pada grafik)."),
    "b02_brief_19_22.py": ("ASLI", "200 field Brief Buku 02 Bab 19 sampai 22 (sketsa gabungan; grafik sebagai alat periksa; pencocokan bentuk pada sebaran titik; bab sintesis yang Q8g-nya menyebut 20 topik wajib)."),
    "bangun_catatan_bab_b02.py": ("ASLI", "Pembangun 22 Catatan bab Buku 02 dari fokus, capaian, dan batas versi singkat milik tiap bab, dengan penjaga yang sama seperti bangun_catatan_bab.py: tanpa rujukan, isi lama di luar catatan utuh, dan tidak ada ERROR baru. Idempoten."),
    "ukur_maju_b02.py": ("ASLI", "Pengukur rujukan maju R1 per bab pada calc_b2.json: menghitung rujukan Bab N buku ini yang lebih besar dari bab perujuk dan memeriksa frasa didefinisikan pada pada rentang -70/+25 karakter."),
    "perbaiki_r1_b02.py": ("ASLI", "Penertib anggaran R1 Buku 02: memasang frasa didefinisikan pada, mengalihkan rujukan maju berlebih menjadi delegasi deskriptif atau rujukan mundur, dan membedakan klausul Q8h. Menolak bila satu jangkar tidak ditemukan tepat satu kali. Idempoten."),
    "b02_brief_04.py": ("ASLI", "50 field Brief Buku 02 Bab 4 (empat representasi fungsi dan perpindahan antar-representasi). Judul bab dan kelima judul subbab disalin dari blok indeks Buku 02 yang disahkan Auditor bersyarat pada T6-3. Docstring-nya mencatat setiap angka beserta cara menghitungnya, anggaran rujukan maju R1 bab itu, dan nomor bab sasaran yang dicocokkan dengan judul babnya sesuai kaidah K-2."),
    "LEDGER_RUJUKAN_LINTAS_BUKU.md": ("ASLI", "Ledger rujukan lintas buku (amar A-13). Satu baris per kejadian rujukan dengan perujuk, sasaran, nomor bab yang diakui, padan bentuk untuk kaidah K-2, dan status TERVERIFIKASI, DI LUAR PENETAPAN, TAK TERVERIFIKASI, atau TANPA NOMOR BAB. Dicetak dari spec oleh bangun_ledger_rujukan.py, tidak pernah ditulis tangan. Memuat registri penetapan dua arah, termasuk penetapan milik Auditor (Buku 35 Bab 1-3 dan Buku 06 Bab 6-8), serta bagian tersendiri untuk dua rujukan telanjang Buku 15 di 4C dan Buku 29 di 4B."),
    "bangun_ledger_rujukan.py": ("ASLI", "Pembangkit LEDGER_RUJUKAN_LINTAS_BUKU.md (amar A-13). Mencetak regex dan korpusnya di kepala berkas keluaran supaya dapat dihitung ulang, dan melaporkan selisihnya dengan angka laporan audit T3-4 apa adanya."),
    "ringkas_batas_bab.py": ("ASLI", "Pemendek kolom `Batas bab` atas putusan Operator P-3 (2026-10-17: cetak Batas bab saja, ditulis singkat). Menyingkat 63 teks bab pada ketiga spec dari rata-rata 193 menjadi 139 karakter dengan lima penjaga: seluruh rujukan asli wajib ada pada teks baru dan tidak boleh ada rujukan baru yang dikarang, panjang 60-170 karakter, unik di dalam buku dan lintas spec gabungan, tidak identik dengan Fokus atau Capaian, serta bebas fragmen terlarang, CJK, dan desimal bertitik. Idempoten; teks yang sudah ringkas dilaporkan SUDAH dan tidak ada berkas yang ditulis. Jalankan SEBELUM suntik.py dan suntik_b02.py."),
    "bangun_topik_sintesis.py": ("ASLI", "Pembangkit sidecar topik wajib untuk Q8g (amar A-12). Mengambil daftar dari META[Cakupan] spec, bukan dari panduan dan bukan dari laporan audit, karena panduan tidak memuat daftar itu; selisih alamat sumbernya dicatat di dalam berkas ini dan di docstring-nya."),
    "topik_sintesis_b01.json": ("ASLI", "Sidecar Q8g Buku 01: 24 kelompok konsep wajib dari META[Cakupan], bab_sintesis null karena tidak ada bab berjudul Sintesis, jadi Q8g dilaporkan TIDAK BERLAKU untuk buku ini."),
    "topik_sintesis_b02.json": ("ASLI", "Sidecar Q8g Buku 02: 20 topik dari META[Cakupan] berbentuk daftar koma (spec Buku 02 tidak memuat daftar bernomor), bab sintesis Bab 22."),
    "topik_sintesis_b03.json": ("ASLI", "Sidecar Q8g Buku 03: 17 kelompok konsep wajib bernomor dari META[Cakupan], bab sintesis Bab 17. Inilah daftar 17 topik yang disebut laporan audit ronde 12 T2-2."),
    "klausa_hasil_b03.json": ("ASLI", "Ledger klausa hasil Buku 03 (amar A-8, kaidah K-4). Satu catatan per klausa pada tiga label Contoh penerapan, Persamaan atau metode, dan Kesalahan umum yang memuat sedikitnya satu angka dan satu tanda relasi. Ekstraksi struktural tanpa penyaringan kata kunci; pemecah klausanya melindungi notasi selang seperti (1,9; 2)."),
    "uji_bab_b03.py": ("ASLI", "Generalisasi uji_trig_b07.py menjadi penghitung ulang per bab (amar A-9). Memakai tabel Bab 7 dengan mengimpornya supaya hanya ada satu sumber kebenaran, menjalankan rehitung_b03.py sebagai subprocess, dan membaca tabel tambahan dari tabel_uji_bab_b03.py bila ada. Klausa yang tidak tercetak ekspresinya tetap bernomor sebagai PERLU_EKSPRESI. Gerbang A-9 (>=25 pernyataan teruji per bab komputasional) dicetak apa adanya termasuk bab yang belum memenuhinya, dan kode keluarnya 1 selama gerbang itu gagal."),
    "cakupan_rehitung_b03.json": ("ASLI", "Keluaran uji_bab_b03.py: cakupan per bab, daftar klausa bernomor dengan status TERUJI atau PERLU_EKSPRESI, dan alasan satu baris untuk tiap bab di bawah gerbang atau bab konseptual."),
    "terapkan_p1_rujukan_trigonometri.py": ("ASLI", "Penerap putusan Operator atas perkara P-1 (opsi A). Idempoten, dijaga count(lama)==1, dan mencetak dua butir Buku 01 yang SENGAJA tidak dialihkan beserta alasannya: keduanya batas milik Buku 01 sendiri sehingga rujukan ke Buku 01 Bab 15-16 akan menyangkal dirinya sendiri."),
    "sahkan_struktur_b02.py": ("ASLI", "Satu-satunya jalan menaikkan status pengesahan struktur Buku 02 (amar A-16, syarat T6-3 iii). Menjalankan lima gerbang lebih dulu, mencetak angka yang diukurnya, menolak tanpa menulis bila satu gerbang gagal, lalu menulis Bagian 7 catatan pengesahan dan memverifikasi ulang bahwa sha256 blok indeks 231 baris tidak berubah."),
    "SAMPEL_ACAK_B1_RONDE12.md": ("ASLI", "Sampel acak 10 persen field Buku 01 yang TERISI (amar A-11). Populasi dari calc_b1.json, benih tercetak di berkasnya."),
    "SAMPEL_ACAK_B2_RONDE12.md": ("ASLI", "Sampel acak 10 persen field Buku 02 yang terisi (amar A-11); populasinya masih 150 field Bab 1-3."),
    "SAMPEL_ACAK_B3_RONDE12.md": ("ASLI", "Sampel acak 10 persen field Buku 03 (amar A-11). Memilih 85 field yang SAMA PERSIS dengan pembangkit ronde 11 pada benih yang sama, jadi reproduksibilitas terjaga meskipun sumber populasinya pindah dari berkas brief ke spec."),
    "CATATAN_BAB_SEMUA_BUKU_RONDE12.md": ("ASLI", "Seluruh Catatan bab tiga buku tanpa sampling, seperti yang diminta amar A-11 karena jumlahnya kecil dan pintu masuknya baru. Menyatakan dengan terus terang berapa yang belum dibangun."),
    "buat_sampel_acak.py.ronde11": ("PULIH", "Salinan pembangkit sampel versi ronde 11, disimpan sebagai pembanding reproducibility. Argumen pertamanya nomor ronde dan populasinya hanya b03_brief_*.py."),
    "cek_sendiri.py.ronde11": ("PULIH", "Salinan cek_sendiri.py sebelum amar A-12, yaitu versi yang tidak membaca field catatan. Disimpan supaya selisih perilakunya dapat diukur, bukan diingat."),
    "calc_b2.json.TUNDA": ("ASLI", "Spec Buku 02 hasil bangun_spec_b02.py selama status struktur belum disahkan (amar A-16). Berkas ini BUKAN masukan run; ia dipakai sahkan_struktur_b02.py untuk membuktikan spec produksi benar-benar berasal dari blok indeks."),
    "gabung_123.json": ("REKONSTRUKSI", "Spec gabungan Buku 01, 02, dan 03 hasil suntik_b02.py. Dipakai untuk menguji duplikasi kalimat Brief serta keunikan Catatan bab dan Catatan subbab lintas tiga buku sekaligus, karena validate.py mengujinya atas seluruh isi satu berkas."),
    "bangun_catatan_subbab.py": ("ASLI", "Pembangun 205 Catatan subbab, 120 milik Buku 01 dan 85 milik Buku 03, dari label Tujuan dan Cakupan tiap subbab dengan tiga pola kalimat bergilir. Label Kedalaman sengaja tidak dipakai karena pada tujuh subbab memuat rujukan. Pengamannya: isi lama utuh di luar field catatan, ERROR tidak bertambah, INFO tidak berubah, dan WARN Catatan subbab kosong menjadi nol."),
    "INSTRUKSI_AUDIT_6_LENSA_B01_B02_B03.md": ("ASLI", "Instruksi audit untuk Auditor atas ketiga Blueprint, tepat satu blok kode Markdown berlabel markdown sesuai Pasal 27 dan Bagian 9 huruf A, tanpa paragraf penjelasan di luar blok. Enam lensa atas putusan Operator ronde 11."),
    "bangun_catatan_bab.py": ("ASLI", "Pembangun Catatan bab untuk Buku 01 dan Buku 03, yaitu 41 paragraf yang disimpan sebagai data di dalam skrip lalu dipasang ke spec lewat model.dump_spec, bukan ditulis tangan ke berkas target. Bahannya field fokus, capaian, dan batas milik tiap bab yang tetap tersimpan di spec. Skrip ini menguji sendiri tiap paragraf sebelum memasang: satu baris, minimal 25 karakter, tanpa fragmen terlarang, tanpa CJK, tanpa angka bertitik desimal, tanpa rujukan Bab N buku ini supaya kuota R1 tidak tergerus, tanpa rujukan lintas buku supaya jumlah INFO tidak berubah, dan unik se-berkas. Sesudah memasang, ia membuktikan isi spec di luar field catatan identik dengan sebelumnya dan menolak menulis bila ada ERROR baru. Idempoten."),
    "migrasi_spec_catatan.py": ("ASLI", "Pemindah spec JSON ke layout Operator 2026-10-16 dengan menambahkan field catatan kosong pada tiap bab dan subbab. Tidak menghapus meta buku maupun fokus, capaian, dan batas bab, dan tidak membangun Catatan. Membuktikan isi lama utuh dengan membandingkan jumlah buku, bab, subbab, Brief terisi, META, dan field bab lama sebelum dan sesudah, lalu menolak menulis bila satu pun berubah. Keempat spec dilaporkan AMAN."),
    "PRATINJAU_RENDER_B03_BAB1_7_CATATAN.md": ("REKONSTRUKSI", "Berkas pendamping pratinjau, berisi keterangan bahwa pratinjau bukan berkas target dan dibangun oleh bangun_pratinjau.py. Dipisahkan karena layout Operator 2026-10-16 tidak lagi menyisakan wilayah yang diabaikan parser, sehingga catatan tidak dapat disesapkan di dalam berkas pratinjau tanpa merusak uji round-trip."),
    "periksa_sebelum_hapus.py": ("ASLI", "Penguji syarat sebelum penghapusan Calculus.md. Membandingkan tiap segmen katalog dengan berkas per-buku yang sepadan dan melaporkan LENGKAP, SEBAGIAN, atau HILANG, plus header dan celah sebelum segmen pertama. Hasil terakhirnya 1 LENGKAP dan 35 HILANG, yaitu 35 baris Fokus sepanjang 1.884 karakter serta komentar peta kluster 468 karakter yang hanya ada di katalog. Sejak Calculus.md dihapus skrip ini mencetak TIDAK ADA dan keluar dengan kode 1; ia disimpan sebagai rekaman cara syarat itu diuji."),
    "rekam_peta_katalog.py": ("ASLI", "Perekam isi katalog yang hanya ada di Calculus.md sebelum penghapusan. Membaca 36 segmen, judul, baris Fokus, header, komentar peta kluster, dan kluster pada disk, lalu menulis PETA_KATALOG_CALCULUS.md. Tidak menghapus dan tidak mengubah berkas target mana pun. Sejak Calculus.md dihapus skrip ini tidak dapat dibangkitkan ulang."),
    "pasang_header_katalog.py": ("ASLI", "Pemasang header kanonik Pasal 3A pada 34 berkas per-buku rintisan warisan origin/main, atas putusan Operator pasang_semua 2026-10-16. Header dibangun render_header, bukan ditulis tangan; tidak ada field Brief yang ditulis. Pengamannya: lewati yang sudah kanonik, tolak berkas yang isinya bukan tepat satu baris judul, cocokkan judul dengan segmen Calculus.md selagi berkas itu masih ada, dan wajib 0 ERROR sesudah ditulis. Idempoten: run kedua melewati 36 berkas. Aljabar.md dan Calculus.md dicetak sha256-nya sebelum dan sesudah untuk membuktikan keduanya tidak tersentuh."),
    "PETA_KATALOG_CALCULUS.md": ("REKONSTRUKSI", "Rekaman beku inventaris Calculus.md sebelum dihapus: 136 baris, 11.663 karakter, sha256 24f104daf4e0a930.... Memuat header empat baris, komentar peta kluster 468 karakter, kluster pada disk, dan 36 baris inventaris dengan judul serta baris Fokus tiap buku. 35 baris Fokus itu TIDAK dapat dipindahkan ke berkas per-buku karena run menolak buku rintisan dengan 5 ERROR, jadi rekaman ini satu-satunya salinannya di pohon kerja selain riwayat git. TIDAK dapat dibangkitkan ulang sesudah penghapusan; jangan disunting tangan."),
}

PERINTAH = {
    "cek_sendiri.py": "python3 cek_sendiri.py calc_b1.json 1",
    "bangun_acuan.py": "python3 bangun_acuan.py",
    "rehitung_b03.py": "python3 rehitung_b03.py",
    "bangun_daftar_tunggu.py": "python3 bangun_daftar_tunggu.py",
    "indeks_b03.py": "python3 indeks_b03.py",
    "suntik.py": "python3 suntik.py   (pengamannya sudah lepas sejak indeks penetapan ulang diterima)",
    "bangun_manifes.py": "python3 bangun_manifes.py",
    "bangun_spec_b03.py": "python3 bangun_spec_b03.py",
    "periksa_indeks_b03.py": "python3 periksa_indeks_b03.py --brief . --b1 ./calc_b1.json",
    "cek_field_b03.py": "python3 cek_field_b03.py",
    "bangun_anggaran_r1.py": "python3 bangun_anggaran_r1.py",
    "uji_trig_b07.py": "python3 uji_trig_b07.py",
    "buat_sampel_acak.py": "python3 buat_sampel_acak.py 3",
    "siapkan_target_b03.py": "python3 siapkan_target_b03.py   (--batalkan untuk melihat tanpa menulis)",
    "migrasi_buku01.py": "python3 migrasi_buku01.py   (--batalkan untuk melihat tanpa menulis)",
    "bangun_pratinjau.py": "python3 bangun_pratinjau.py 10   (argumennya nomor bab terakhir; 7 untuk pratinjau lama)",
    "terapkan_amar_ronde2.py": "python3 terapkan_amar_ronde2.py   (historis; sudah diterapkan pada commit 4840e4c)",
    "ukur_status_katalog.py": "python3 ukur_status_katalog.py   (dukung --cetak untuk tidak menulis berkas)",
    "bangun_catatan_bab.py": "python3 bangun_catatan_bab.py   (dukung --dry-run; sudah dijalankan pada ronde 8)",
    "migrasi_spec_catatan.py": "python3 migrasi_spec_catatan.py   (idempoten; sudah dijalankan pada ronde 7)",
    "periksa_sebelum_hapus.py": "python3 periksa_sebelum_hapus.py   (kini mencetak TIDAK ADA; sumbernya sudah dihapus)",
    "rekam_peta_katalog.py": "python3 rekam_peta_katalog.py   (kini mencetak TIDAK ADA; sumbernya sudah dihapus)",
    "pasang_header_katalog.py": "python3 pasang_header_katalog.py   (--dry-run melihat tanpa menulis; --batalkan mengembalikan ke rintisan satu baris)",
    "bangun_spec_b02.py": "python3 bangun_spec_b02.py   (menulis calc_b2.json; menolak bila penanda MENUNGGU PENGESAHAN AUDITOR hilang)",
    "cek_field_b02.py": "python3 cek_field_b02.py   (sudah dijalankan ronde 11: 15 subbab, 150 field, BERSIH)",
    "suntik_b02.py": "python3 suntik_b02.py   (menyuntik calc_b2.json lalu membangun ulang gabung_123.json)",
    "b02_brief_04.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "bangun_ledger_rujukan.py": "python3 bangun_ledger_rujukan.py   (membangun LEDGER_RUJUKAN_LINTAS_BUKU.md dari empat spec)",
    "ringkas_batas_bab.py": "python3 ringkas_batas_bab.py   (mendukung --dry-run; jalankan sebelum suntik.py dan suntik_b02.py)",
    "bangun_topik_sintesis.py": "python3 bangun_topik_sintesis.py [1 2 3]   (membangun topik_sintesis_b0N.json dari META[Cakupan] spec)",
    "uji_bab_b03.py": "python3 uji_bab_b03.py   atau   python3 uji_bab_b03.py --bab 7   (laporan cakupan rehitung per bab + cakupan_rehitung_b03.json)",
    "terapkan_p1_rujukan_trigonometri.py": "python3 terapkan_p1_rujukan_trigonometri.py   (idempoten; sesudahnya jalankan rantai lima langkah Buku 03)",
    "sahkan_struktur_b02.py": "python3 sahkan_struktur_b02.py   (menolak dan tidak menulis bila satu gerbang T6-3 gagal)",
    "buat_sampel_acak.py": "python3 buat_sampel_acak.py semua 20261018   dan   python3 buat_sampel_acak.py catatan-bab",
    "b02_brief_05_06.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_07_08.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_09_10.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_11_12.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_13_14.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_15_16.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_17_18.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "b02_brief_19_22.py": "tidak dijalankan langsung; dibaca suntik_b02.py dan diuji cek_field_b02.py",
    "bangun_catatan_bab_b02.py": "python3 bangun_catatan_bab_b02.py   (dukung --dry-run; memasang 22 Catatan bab Buku 02)",
    "ukur_maju_b02.py": "python3 ukur_maju_b02.py   (pengukur rujukan maju R1 per bab Buku 02)",
    "perbaiki_r1_b02.py": "python3 perbaiki_r1_b02.py   (idempoten; penertib anggaran R1 Buku 02)",
    "b04_brief_01_02.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_03_04.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_05_06.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_07_08.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_09_10.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_11_12.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_13_14.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_15_16.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "b04_brief_17.py": "tidak dijalankan langsung; dibaca suntik_b04.py dan diuji cek_field_b04.py",
    "bangun_catatan_subbab.py": "python3 bangun_catatan_subbab.py   (dukung --dry-run dan --contoh N; TARGET kini memuat Buku 01, 02, 03, dan 04)",
    "bangun_spec_b04.py": "python3 bangun_spec_b04.py   (menulis calc_b4.json; selama status tunda hasilnya dialihkan ke calc_b4.json.TUNDA)",
    "cek_field_b04.py": "python3 cek_field_b04.py   (memeriksa naskah b04_brief_*.py terhadap kolam Buku 01, 02, dan 03)",
    "suntik_b04.py": "python3 suntik_b04.py   (menyuntik calc_b4.json lalu membangun ulang gabung_1234.json)",
    "sahkan_struktur_b04.py": "python3 sahkan_struktur_b04.py   (menolak dan tidak menulis bila satu gerbang preseden T6-3 gagal)",
    "bangun_catatan_bab_b04.py": "python3 bangun_catatan_bab_b04.py   (dukung --dry-run; memasang 17 Catatan bab Buku 04)",
    "perbaiki_r1_b04.py": "python3 perbaiki_r1_b04.py   (idempoten; penertib anggaran R1 Buku 04)",
    "ukur_maju_b04.py": "python3 ukur_maju_b04.py   (pengukur rujukan maju R1 per bab Buku 04)",
}


TOLS = os.path.abspath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))
TARGET_DIR = os.path.abspath(os.path.join(
    HERE, "..", "..", "..", "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Calculus",
    "01. Fondasi dan Kalkulus Diferensial"))
ALJABAR = os.path.abspath(os.path.join(
    HERE, "..", "..", "..", "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Aljabar.md"))


def ringkas_validate(jalur):
    """Jalankan `blueprint_tools validate` dan kembalikan baris Ringkasan apa adanya."""
    if not os.path.exists(jalur):
        return "berkas tidak ada"
    r = subprocess.run([sys.executable, "-m", "blueprint_tools", "validate", jalur],
                       cwd=TOLS, capture_output=True, text=True)
    for baris in reversed((r.stdout + r.stderr).splitlines()):
        if baris.startswith("Ringkasan:"):
            return baris.strip()
    return f"tidak ada baris Ringkasan (kode keluar {r.returncode})"


def suite_tols():
    r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                       cwd=TOLS, capture_output=True, text=True)
    ekor = [b for b in (r.stderr or "").splitlines() if b.strip()]
    return (ekor[-1] if ekor else "tanpa keluaran") + f" | kode keluar {r.returncode}"


def pengukuran():
    """Bagian terukur manifes: seluruh angka di sini adalah keluaran perintah (A-15, K-5)."""
    L = []
    A = L.append
    A("## Pengukuran pada saat manifes ini dibuat (amar A-15, kaidah K-5)")
    A("")
    A("Seluruh angka di bagian ini adalah **keluaran perintah yang dijalankan saat manifes")
    A("dibangun**, bukan prosa yang disalin dari ronde lama. Bila sebuah angka di bagian lain")
    A("manifes ini bertentangan dengan bagian ini, bagian ini yang menang dan angka prosa itu")
    A("wajib dibuang pada pembangunan berikutnya.")
    A("")
    A("### Validasi spec dan berkas target")
    A("")
    A("| Berkas | Keluaran `validate` |")
    A("| --- | --- |")
    for nama in ("calc_b1.json", "calc_b2.json", "calc_b3.json", "calc_b4.json",
                 "gabung_13.json", "gabung_123.json", "gabung_1234.json"):
        A(f"| `{nama}` | {ringkas_validate(os.path.join(HERE, nama))} |")
    for n in (1, 2, 3, 4):
        jalur = os.path.join(TARGET_DIR, f"Blueprint Buku {n:02d}.md")
        A(f"| `Blueprint Buku {n:02d}.md` (target) | {ringkas_validate(jalur)} |")
    A(f"| `Aljabar.md` (dilindungi Operator) | {ringkas_validate(ALJABAR)} |")
    A("")
    A("### Penegak dan perkakas")
    A("")
    for perintah, label in ((["cek_sendiri.py", "calc_b1.json", "1"], "cek_sendiri Buku 01"),
                            (["cek_sendiri.py", "calc_b2.json", "2"], "cek_sendiri Buku 02"),
                            (["cek_sendiri.py", "calc_b3.json", "3"], "cek_sendiri Buku 03"),
                            (["cek_field_b03.py"], "cek_field_b03"),
                            (["cek_field_b02.py"], "cek_field_b02"),
                            (["cek_sendiri.py", "calc_b4.json", "4"], "cek_sendiri Buku 04"),
                            (["cek_field_b04.py"], "cek_field_b04"),
                            (["uji_bab_b03.py"], "uji_bab_b03 (gerbang A-9)")):
        r = subprocess.run([sys.executable, *perintah], cwd=HERE, capture_output=True, text=True)
        baris = [b.strip() for b in (r.stdout + r.stderr).splitlines() if b.strip()]
        kunci = [b for b in baris if b.startswith(("Ringkasan", "PUTUSAN", "HASIL", "BERSIH",
                                                   "total pernyataan", "gagal_gerbang"))]
        ringkas = "; ".join(kunci[-2:]) if kunci else (baris[-1] if baris else "tanpa keluaran")
        A(f"- `{label}`: {ringkas} (kode keluar {r.returncode})")
    A(f"- suite uji TOLS_BAGUN_BLUEPRINT: `{suite_tols()}`")
    A("")
    A("### Artefak terukur lain")
    A("")
    for nama, kunci in (("klausa_hasil_b03.json", "jumlah"),
                        ("cakupan_rehitung_b03.json", "total_teruji"),
                        ("LEDGER_RUJUKAN_LINTAS_BUKU.md", None),
                        ("topik_sintesis_b03.json", "jumlah_topik"),
                        ("topik_sintesis_b02.json", "jumlah_topik"),
                        ("topik_sintesis_b01.json", "jumlah_topik"),
                        ("topik_sintesis_b04.json", "jumlah_topik")):
        jalur = os.path.join(HERE, nama)
        if not os.path.exists(jalur):
            A(f"- `{nama}`: TIDAK ADA")
            continue
        if kunci and nama.endswith(".json"):
            with open(jalur, encoding="utf-8") as fh:
                d = json.load(fh)
            A(f"- `{nama}`: {kunci} = {d.get(kunci)}")
        else:
            with open(jalur, encoding="utf-8") as fh:
                isi = fh.read()
            A(f"- `{nama}`: {len(isi.splitlines())} baris")
    for n in (1, 2, 3):
        nama = f"SAMPEL_ACAK_B{n}_RONDE12.md"
        jalur = os.path.join(HERE, nama)
        if os.path.exists(jalur):
            with open(jalur, encoding="utf-8") as fh:
                isi = fh.read()
            A(f"- `{nama}`: {isi.count(chr(10) + '## B')} field tersampel")
    A("")
    return L


def info_repo():
    def j(*a):
        return subprocess.run(["git"] + list(a), capture_output=True, text=True,
                              cwd=os.path.dirname(HERE)).stdout.strip()
    return {
        "branch": j("rev-parse", "--abbrev-ref", "HEAD"),
        "head": j("rev-parse", "HEAD"),
        "remote": j("ls-remote", "--heads", "origin",
                    j("rev-parse", "--abbrev-ref", "HEAD")).split("\t")[0],
        "bersih": "bersih" if not j("status", "--short") else "ADA PERUBAHAN BELUM DI-COMMIT",
    }


def main():
    repo = info_repo()
    berkas = sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, "*"))
                    if os.path.isfile(p) and not p.endswith((".pyc",)))
    out = []
    A = out.append
    A("# MANIFES ARTEFAK WORKSPACE EXECUTOR")
    A("")
    A("Dihasilkan oleh `bangun_manifes.py`. **Jangan disunting tangan**; jalankan ulang skripnya.")
    A("")
    A("## Tempat dan keadaan")
    A("")
    A(f"- Folder: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/`")
    A(f"- Branch: `{repo['branch']}`")
    A(f"- HEAD saat manifes dibuat: `{repo['head']}`")
    A(f"- Remote: `{repo['remote']}`")
    A(f"- Pohon kerja saat manifes dibuat: {repo['bersih']}")
    A("")
    A("HEAD di atas adalah **induk** dari commit yang memuat manifes ini, karena manifes")
    A("merekam keadaan repo sebelum ia sendiri di-commit. Kolom pohon kerja karena itu wajar")
    A("berisi `ADA PERUBAHAN BELUM DI-COMMIT` pada saat dibuat, dan bukan tanda ada pekerjaan")
    A("yang tertinggal. Untuk memastikan tidak ada yang tertinggal, periksa `git status` pada")
    A("commit yang memuat berkas ini, bukan pada baris di atas.")
    A("")
    A("Auditor membaca artefak ini langsung dari remote sesuai Pasal 37 angka 6, yaitu dari")
    A("branch sesi Executor, bukan dari salinan yang ditempel di chat. Manifes ini dibuat")
    A("karena sejak Pasal 39 disahkan artefak Executor berada di dalam repo dan dapat dibaca")
    A("Auditor, sedangkan sebelumnya berada di luar repo dan tidak dapat diakses.")
    A("")
    A("## Arti kolom Status")
    A("")
    A("| Status | Artinya |")
    A("| --- | --- |")
    A("| ASLI | Dibuat pada ronde ini atau sesudahnya; tidak pernah hilang |")
    A("| BERSUMBER | Sumber kebenaran isi; keutuhan isinya terbukti checksum, meski hash berkasnya bisa berbeda dari sebelum kehilangan karena docstring pemulihan ditambah |")
    A("| PULIH | Hilang lalu dipulihkan, dan pemulihannya teruji memberi hasil identik dengan baseline |")
    A("| REKONSTRUKSI | Hilang lalu dibangun ulang dari bahan di repo. **Bukan** byte-per-byte; cakupan dan batasannya dinyatakan pada berkasnya sendiri |")
    A("")
    A("## Daftar berkas")
    A("")
    A("| Berkas | Baris | Byte | sha256 | Status |")
    A("| --- | ---: | ---: | --- | --- |")
    for b in berkas:
        if b == "MANIFES_ARTEFAK.md":
            # Hash dirinya sendiri tidak mungkin benar: berkas ini ditulis sesudah tabelnya.
            continue
        p = os.path.join(HERE, b)
        data = open(p, "rb").read()
        h = hashlib.sha256(data).hexdigest()
        baris = data.decode("utf-8", "replace").count("\n")
        st = STATUS.get(b, ("?", ""))[0]
        A(f"| `{b}` | {baris} | {len(data)} | `{h}` | {st} |")
    A("")
    A("`MANIFES_ARTEFAK.md` sendiri tidak ikut didaftar, karena hash sebuah berkas tidak dapat")
    A("memuat hash dirinya sendiri: berkas ini ditulis sesudah tabelnya selesai.")
    A("")
    A("## Keterangan tiap berkas")
    A("")
    for b in berkas:
        if b in STATUS:
            st, ket = STATUS[b]
            A(f"### `{b}` - {st}")
            A("")
            A(ket)
            if b in PERINTAH:
                A("")
                A(f"Menjalankan: `{PERINTAH[b]}`")
            A("")
    A("## Yang TIDAK ada di folder ini")
    A("")
    A("1. `INSTRUKSI_AUDIT_6_LENSA_B03.md`. Hilang dan belum disusun ulang karena isinya sudah")
    A("   berada di tangan Auditor; enam lensanya adalah Lensa 1 kebenaran materi, Lensa 2 Q8")
    A("   a-k, Lensa 3 R1-R4 dan Q12, Lensa 4 angka dan keterlacakan S-3, Lensa 5 keunikan dan")
    A("   anti duplikasi, Lensa 6 kesetiaan indeks dan struktur.")
    A("2. Berkas target, semuanya di luar folder kerja dan tidak boleh disunting tangan.")
    A("   `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus.md` SUDAH DIHAPUS atas perintah")
    A("   Operator 2026-10-16, sesudah isi uniknya direkam ke `PETA_KATALOG_CALCULUS.md`.")
    A("   Sebelum dihapus berkas itu memuat 36 segmen: Buku 01 lengkap 24 bab dan 1.200 field,")
    A("   Buku 02 sampai 36 berupa rintisan judul dan satu baris Fokus, serta komentar peta")
    A("   kluster 468 karakter. Sha256 terakhirnya 59218501afbb2022... dan keadaannya dapat")
    A("   dipulihkan dari riwayat git commit 0f09831.")
    A("   Katalog kini seluruhnya berupa 36 berkas per-buku pada")
    A("   `Calculus/<kluster>/Blueprint Buku NN.md`. Angka validasi dan pengisian field TIDAK")
    A("   ditulis sebagai prosa di sini lagi: bagian Pengukuran di bawah mencetak keluaran")
    A("   `validate` untuk tiap berkas target dan `ukur_status_katalog.py` mencetak jumlah")
    A("   field serta Catatan yang terisi (amar A-15, kaidah K-5). Prosa lama di tempat ini")
    A("   pernah menyatakan Buku 03 berisi 500 field Bab 1-10, dan itu sudah tidak benar sejak")
    A("   ronde 11.")
    A("   `Aljabar.md` dilindungi Operator dari penghapusan, tetapi ikut dikonversi ke layout")
    A("   baru sesuai putusan `semua_berkas`. Isinya terbukti tidak berkurang: 24 buku, 360 bab,")
    A("   1.802 subbab, dan 18.020 field Brief sama persis seperti sebelumnya. Sha256 berubah")
    A("   dari e97f80693588113e... menjadi e88bcd307274632d... Seluruh WARN-nya adalah Catatan")
    A("   kosong; jumlahnya dicetak bagian Pengukuran dan oleh ukur_status_katalog.py, bukan")
    A("   ditulis sebagai prosa di sini (amar A-15). Baseline lama 0 ERROR 0 WARN 0 INFO GUGUR")
    A("   dan tidak boleh lagi dipakai sebagai acuan. Berkas ini tidak boleh disunting: uji")
    A("   paket tests/test_roundtrip.py membacanya dan membuktikan 24 bukunya kanonik.")
    A("3. `__pycache__/`. Dikeluarkan oleh `.gitignore` folder ini sesuai Pasal 39 huruf D.3")
    A("   angka 8.")
    A("")
    A("## Yang dahulu tidak ada dan kini sudah ada")
    A("")
    A("`calc_b3.json` dan `gabung_13.json` pernah tercatat pada bagian di atas sebagai tidak")
    A("dapat dibangun karena baris indeks Buku 03 hilang. Sejak Auditor menerbitkan")
    A("`INDEKS_B03_PENETAPAN_ULANG_2.md` dan Executor menyalinnya apa adanya pada commit")
    A("`28cfa18`, keduanya dibangun oleh `bangun_spec_b03.py` lalu diisi `suntik.py`, dan")
    A("sejak T-11a wajib di-commit pada ronde yang sama ketika dibangun. Bagian ini ditulis")
    A("supaya manifes ronde lama tidak lagi dibaca sebagai keadaan yang berlaku.")
    A("`PERMINTAAN_INDEKS_BUKU_03.md` tetap disimpan sebagai rekaman bahwa permintaan itu")
    A("pernah diajukan dan sudah dijawab Auditor.")
    A("")
    out.extend(pengukuran())
    open(KELUAR, "w", encoding="utf-8").write("\n".join(out))
    terdaftar = set(STATUS)
    belum = sorted(set(berkas) - terdaftar)
    print(f"MANIFES_ARTEFAK.md ditulis: {len(out)} baris, "
          f"{len(terdaftar)} entri status, {len(berkas)} berkas di folder")
    if belum:
        print(f"PERINGATAN: {len(belum)} berkas di folder belum punya entri status: "
              + ", ".join(belum[:8]) + (" ..." if len(belum) > 8 else ""))
    else:
        print("Setiap berkas di folder memiliki entri status.")
    print(f"HEAD: {repo['head'][:12]} | pohon kerja: {repo['bersih']}")


if __name__ == "__main__":
    main()
