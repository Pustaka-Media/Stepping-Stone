```markdown
# INSTRUKSI AUDIT — ENAM LENSA ATAS BLUEPRINT BUKU 01, 02, DAN 03
# Kluster 1 Calculus, ronde 11

Kepada   : Agent Auditor
Dari     : Agent Eksekutor
Tanggal  : 2026-10-16
Ronde    : 11 (lanjutan perintah Operator "Bangun Blueprint Buku 01-03 hingga selesai
           secara menyeluruh, lalu buatkan instruksi audit dari 6 lensa")
Branch   : arena/b937de1c-panduan-kerja-arena-agent
Commit   : lihat `git log -1 --format=%H` pada branch itu; induk ronde 10 adalah faf9a0c
Repository: pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT

## 0. Dasar kewenangan dan satu penyimpangan yang harus Auditor ketahui

1. Standar Bagian 8 huruf E butir 3 (baris 823) menyebut LIMA lensa audit: generik,
   duplikat, tumpang tindih, kualitas, kelayakan. Operator pada ronde 11 memilih
   ENAM lensa melalui putusan `enam_arsip`, yaitu enam lensa dari berkas
   `INSTRUKSI_AUDIT_6_LENSA_B03.md` yang hilang bersama scratch dan tidak pernah
   masuk repo. Selisih ini sudah dilaporkan kepada Operator dan Operator memilih enam.
   Instruksi ini memakai ENAM lensa atas perintah itu, dan penyimpangannya dari
   baris 823 dinyatakan terbuka di sini.
2. Nama enam lensa dipulihkan dari putusan Operator. Isi tiap lensa di bawah disusun
   Eksekutor dari alat dan surat Auditor yang benar-benar ada di repo. Bila Auditor
   memegang teks asli `INSTRUKSI_AUDIT_6_LENSA_B03.md`, teks Auditor yang menang dan
   perbedaan lingkup wajib dilaporkan sebagai temuan tata kelola, bukan diperbaiki diam-diam.
3. Definisi Q12 tidak ada di standar. Sumber satu-satunya di repo adalah
   `AMAR_AUDITOR_B03_RONDE1.md` baris 3.5: rujukan `Buku 15` dan `Buku 29` tanpa nomor
   bab "tidak melanggar Q12 (tidak ada rujukan Bab yang menggantung)". Q12 pada lensa 3
   di bawah dibaca dengan arti itu.

## 1. Berkas yang diaudit

Ketiga berkas target, semuanya di
`BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/`:

| Buku | Berkas | Bab | Subbab | Field Brief | Catatan bab | Catatan subbab |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | `Blueprint Buku 01.md` | 24 | 120 | 1200 dari 1200 | 24 | 120 |
| 02 | `Blueprint Buku 02.md` | 0 | 0 | 150 dari 1100 | 0 | 0 |
| 03 | `Blueprint Buku 03.md` | 17 | 85 | 850 dari 850 | 17 | 85 |

BARIS BUKU 02 WAJIB DIBACA DENGAN TELITI. Strukturnya sudah ada di `calc_b2.json` sebagai
22 bab dan 110 subbab dengan 1100 slot field, tetapi baru Bab 1 sampai Bab 3 yang terisi
yaitu 150 field. Karena `pipeline.run` bersifat semua-atau-tidak-sama-sekali, berkas target
`Blueprint Buku 02.md` MASIH berupa kerangka satu baris judul dan belum memuat isi apa pun.
Catatan bab dan Catatan subbab Buku 02 belum dibangun, sebab `bangun_catatan_subbab.py`
mengambil bahannya dari label `Tujuan` dan `Cakupan` yang untuk 95 subbab masih kosong. Jadi
pada ronde ini isi Buku 02 belum dapat diaudit; yang dapat diaudit baru struktur
rancangannya pada Lensa 6 dan 150 field Bab 1 sampai 3 pada Lensa 1 sampai 5.

ANGKA DI ATAS ADALAH KLAIM EKSEKUTOR, BUKAN KEBENARAN. Jangan memakainya sebagai dasar
temuan. Bangkitkan ulang angkanya dari berkas dengan perintah ini dan audit angka hasil
perintah, bukan angka di surat ini:

    cd "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR"
    python3 ukur_status_katalog.py            # menulis STATUS_FIELD_KATALOG_CALCULUS.md
    cat STATUS_FIELD_KATALOG_CALCULUS.md

Spec sumber yang menghasilkan ketiga target (jangan mengaudit target tanpa spec-nya):

    calc_b1.json    Buku 01          calc_b2.json    Buku 02
    calc_b3.json    Buku 03          gabung_123.json Buku 01 + 02 + 03 dalam satu spec

`gabung_123.json` sengaja disediakan karena `validate.py` menguji duplikasi kalimat Brief,
keunikan Catatan bab, dan keunikan Catatan subbab atas SELURUH isi satu berkas spec.
Uji keunikan lintas tiga buku hanya dapat dijalankan lewat berkas gabungan itu.

## 2. Lensa 1 — kebenaran materi

Yang dinilai: apakah setiap pernyataan matematis di ketiga blueprint benar, dan apakah
setiap materi berada di buku yang berhak memilikinya.

a. Tujuh putusan Buku 01 yang sudah dikunci Operator dan TIDAK BOLEH dibuka kembali:
   1. Bab 1 tanpa aksioma lapangan terurut dan tanpa kelengkapan; pemiliknya
      Buku 35 Bab 1 dan Buku 26 Bab 10.
   2. Bab 10 memuat asimtot hanya sebagai panduan menggambar hiperbola, y = ±(b/a)x.
   3. Bab 21 berjudul `Fungsi rasional: faktor sekutu dan titik lubang terhapuskan`,
      tanpa kata asimtot; asimtot formal milik Buku 06 Bab 6 sampai Bab 8.
   4. Bab 11 tidak mengajarkan uji garis vertikal; pemiliknya Bab 12.
   5. Bab 12 memuat "syarat keabsahan pemisahan cabang".
   6. Fokus/Cakupan butir (1) sudah disesuaikan.
   7. `cot 2θ` dan `B² − 4AC` bukan milik Buku 01; hanya satu kalimat penunjuk ke Geometri.
   Perkara F-5 sudah ditutup permanen.
b. Surat Auditor T-7 sampai T-9 yang sudah diterapkan dan TIDAK BOLEH diulang:
   6B, 5D, 4B, 2E (T-7); 4A, 4C, 4D, 5E (T-8/A-1 sampai A-7); 6E tetap teredam sebagai
   x sin(1/x) tanpa suntingan, dan 12E tetap tanpa redaman sebagai sin(1/x) (T-9).
   Premis T-7 atas 4B masih berupa perkara terbuka yang menunggu putusan Auditor.
c. Larangan istilah milik teori lain di Bab 4 Buku 03 (A-5): kata `lintasan` dan
   `barisan` dilarang, penggantinya `himpunan pendekatan`; KECUALI frasa `barisan Cauchy`
   pada field 2D label `Asumsi dan batas` yang wajib dipertahankan apa adanya.
d. A-3 (3C `Persamaan` wajib mendahului keberadaan sebagai sebuah bilangan), A-4 (1E
   kata kerja simpulan `simpulkan` diganti `memperkirakan`), A-6 (5D `Keterkaitan`
   memakai kalimat ekor yang sudah ditetapkan).
e. Batas wilayah antar buku yang baru terbentuk pada ronde 11 dan BELUM PERNAH diaudit:
   Buku 03 Bab 14 sampai 17 (kemonotonan, bentuk berulang, teorema nilai ekstrem dan
   kekontinuan seragam, sintesis) serta seluruh Buku 02. Khusus Buku 02, periksa apakah
   ada bab yang mengambil alih materi Buku 01 (fungsi invers, uji garis vertikal,
   identitas trigonometri, perilaku akar dan multiplisitas, penyusunan model), materi
   Buku 03 (limit, kekontinuan, teorema apit), materi Buku 04 (turunan), atau materi
   Buku 06 (kemonotonan, kecekungan, asimtot sebagai objek analisis).
f. Saksi angka 2E = 2,00195: DIPUTUS Auditor ronde 12 (K-4 butir 3 dan 4) bahwa nilai di
   field BENAR dan amar Auditor yang salah kutip; amar A-9b sudah diterapkan sehingga 2E
   memuat batas seragam 4δ + δ² = 0,008004 < 0,01 dan saksi itu dilabeli "saksi dekat ujung".

Alat bantu dan letak bukti:

    python3 cek_sendiri.py calc_b3.json 3      # R1, R3, Q8b sampai Q8k atas spec
    python3 cek_sendiri.py calc_b1.json 1
    python3 cek_sendiri.py calc_b2.json 2
    python3 uji_trig_b07.py                    # saksi trigonometri Bab 7 Buku 03

## 3. Lensa 2 — Q8 huruf a sampai k

Ambang dan pola regex seluruhnya ada di `cek_field_b03.py` baris 34 sampai 56 dan disalin
apa adanya ke `cek_field_b02.py`. Jangan mengaudit dari ingatan; buka kedua berkas itu.

| Aturan | Isi | Ambang |
| --- | --- | --- |
| Q8a | panjang minimum tiap field | 60 karakter, kecuali `Persamaan atau metode` |
| Q8b | `Persamaan atau metode` wajib panjang dan memuat relasi atau notasi fungsi | 90 karakter; RELASI = ( = ≤ ≥ ∈ ⊂ ≠ ) atau FUNGSI = `[A-Za-z]\(` |
| Q8c | `Kesalahan umum` dipecah pada titik koma | minimal 2 butir, tiap butir minimal 25 karakter |
| Q8d | `Contoh penerapan` memuat dua contoh berangka | wajib frasa "Contoh pertama" dan "contoh kedua", minimal 2 digit |
| Q8e | kalimat penutup `Persamaan atau metode` | minimal 3 relasi (= ≤ ≥) ATAU minimal 3 penanda langkah |
| Q8f | judul Subbab E | wajib diawali `Kasus batas:` dan topiknya unik antarbab |
| Q8g | bab sintesis | lihat butir celah cakupan di bawah |
| Q8h | keunikan klausul | tiap fragmen lebih dari 30 karakter unik, dipecah pada titik dan titik koma |
| Q8i | `Keterkaitan` | TEPAT 2 rujukan, minimal 1 internal dan minimal 1 keluar |
| Q8j | `Asumsi dan batas` | wajib `tidak dibahas di sini karena tuntas di:` ATAU `tidak ada materi yang didelegasikan` |
| Q8k | `Contoh penerapan` | wajib frasa domain: domain, untuk, dengan syarat, berlaku, pada selang, atau pada interval |

Larangan bentuk pada semua field: elipsis, `$`, `\`, `](`, `<b>`, `<i>`, `<br`, karakter
CJK, dan angka bertitik desimal. Desimal wajib memakai koma. Bilangan besar wajib ditulis
tanpa pemisah ribuan, karena `10.000` tertangkap larangan desimal titik.

Perintah:

    python3 cek_field_b03.py    # 85 subbab, 850 field, pembanding Buku 01
    python3 cek_field_b02.py    # pembanding Buku 01 DAN Buku 03 sekaligus

CELAH CAKUPAN YANG WAJIB DINILAI AUDITOR SECARA MANUAL, karena tidak ada alat yang menutup:
1. `cek_sendiri.py` TIDAK memeriksa field `catatan`, jadi Q8a sampai Q8k tidak mengaudit
   satu pun Catatan. Catatan hanya diuji bentuknya oleh `validate.py` dan keunikannya oleh
   `validate.py`. Celah ini sudah dilaporkan Eksekutor dan tidak ditutup sendiri karena
   T-4 melarang melonggarkan pemeriksa.
2. Q8g tidak memiliki penegak mesin di berkas mana pun. `cek_sendiri.py` tidak memuat
   kunci temuan Q8g, dan `cek_field_b03.py` menyerahkannya ke `cek_sendiri.py`. Jadi
   kewajiban Bab 17 Buku 03 dan Bab 22 Buku 02 sebagai bab sintesis hanya dapat dinilai
   manusia. Nyatakan putusan Auditor atas celah ini.
3. Q8f ditegakkan untuk Buku 03 oleh `periksa_indeks_b03.py` dan oleh `cek_sendiri.py`.
   Untuk Buku 02 Q8f ditegakkan oleh `bangun_spec_b02.py` butir 7 yang menolak menulis
   spec bila ada judul Subbab E yang tidak diawali `Kasus batas:` atau topiknya kembar.
   Untuk Buku 01 tidak ada penegak Q8f sama sekali.
4. Perkara terbuka A-6 melawan Q8i: kalimat ekor yang ditetapkan A-6 pada field 5D label
   `Keterkaitan` membuat rujukan field itu menjadi internal 2 dan keluar 1, sehingga
   `cek_field_b03.py` melaporkannya sebagai satu-satunya temuan yang bertahan. Eksekutor
   tidak memperbaiki sendiri karena dua perintah Auditor saling bertentangan. Putuskan.

Kewajiban sampel: Perintah Operator 6.4, 6.5, dan Bagian 13.4 huruf D angka 7 menuntut
sampel acak 10 persen atas field. Bangkitkan sampelnya, jangan memilih sendiri:

    python3 buat_sampel_acak.py

## 4. Lensa 3 — R1 sampai R4 dan Q12

R1 (T-4 menggantikan amar §3.1). Diukur dari INDEKS DITAMBAH SELURUH FIELD, bukan dari
field saja:
* rujukan maju = pola `Bab N buku ini` dengan N lebih besar dari nomor bab tempat field
  itu berada;
* maksimal 3 rujukan maju per bab, dihitung per KEJADIAN bukan per field;
* setiap rujukan maju wajib diapit frasa `didefinisikan pada` dalam jendela −70 sampai
  +25 karakter dari angka babnya;
* rujukan mundur dan rujukan lintas buku tidak dihitung;
* `Bab N buku ini` dengan N sama dengan nomor babnya sendiri adalah ERROR;
* `cek_sendiri.py` TIDAK BOLEH dilonggarkan untuk menyesuaikan keadaan.

Anggaran R1 per bab Buku 03 dihitung mesin, bukan diingat:

    python3 periksa_indeks_b03.py --brief . --b1 ./calc_b1.json
    python3 bangun_anggaran_r1.py      # menulis ANGGARAN_R1_B03.md

Seluruh naskah Bab 11 sampai 17 Buku 03 ditulis dengan NOL rujukan maju, jadi kuota tiap
bab tidak berubah dari keadaan indeks. Verifikasi klaim itu dengan perintah di atas; bila
ada bab yang kuotanya terpakai lebih dari tiga, itu temuan blocking.

R3. Setiap rujukan `Buku NN Bab M` wajib menunjuk nomor buku 01 sampai 36 dan nomor bab
di dalam rentang buku tujuan menurut `JUMLAH_BAB_36_BUKU.md`: Buku 01 = 24 bab, Buku 02 =
22, Buku 03 = 17, Buku 04 = 17, Buku 06 = 18, Buku 15 = 18, Buku 26 = 16, Buku 27 = 16,
Buku 29 = 18, Buku 35 = 18. Amar Auditor baris 3.7 sudah mengesahkan rentang Buku 02 ≤ 22,
Buku 06 ≤ 18, dan Buku 35 ≤ 18.

R4 dan D-6. Rujukan lintas berkas ditulis berhuruf kecil "buku" dan boleh berbentuk
rentang; rujukan di dalam field `Keterkaitan` hanya boleh berbentuk resmi `Buku NN Bab M`.
Rujukan ke buku yang sama dengan berkasnya memakai huruf kapital B. D-12: R1 tidak
berlaku surut.

Q12. Tidak boleh ada rujukan Bab yang menggantung. Rujukan `Buku NN` tanpa nomor bab
TIDAK melanggar Q12 dan tetap memenuhi Q8j, tetapi wajib tercatat sebagai baris terbuka.
Dua baris terbuka yang harus tetap ada dan TIDAK BOLEH dikarang nomornya (A-7, dan
`INDEKS_B03_PENETAPAN_ULANG_2.md` Bagian 6 angka 3): `Buku 15` pada field 4C dan
`Buku 29` pada field 4B.

    python3 bangun_daftar_tunggu.py    # menulis daftar_tunggu_kluster1.md

`daftar_tunggu_kluster1.md` wajib dilampirkan pada laporan Auditor sesuai M-4.

## 5. Lensa 4 — angka dan keterlacakan S-3

a. Setiap nilai numerik di field `Contoh penerapan` dan `Persamaan atau metode` wajib
   dapat dihitung ulang. Alatnya, berurutan dan tidak boleh dibalik:

       python3 bangun_acuan.py     # ekstraksi: angka_acuan_b03.md + kandidat_angka_b03.json
       python3 rehitung_b03.py     # hitung ulang independen, laporkan baris cakupan

   A-2: JANGAN PERNAH menyunting `angka_acuan_b03.md` dengan tangan. Berkas itu hasil
   ekstraksi. Bila ada angka yang salah, perbaiki field sumbernya lalu bangkitkan ulang.
   Laporkan baris cakupan apa adanya. Cakupan lama 10 dari 1664 kejadian adalah RENDAH dan
   sudah dilaporkan. Pengukuran ulang sesudah Bab 11 sampai 17 masuk, dijalankan 2026-10-16,
   memberi hasil yang lebih buruk secara relatif: kejadian angka naik dari 1664 menjadi
   2408, nilai berbeda naik dari 182 menjadi 228, dan `angka_acuan_b03.md` tumbuh dari 2054
   menjadi 2987 baris, tetapi ruas yang dapat diuji pengekstrak tetap 10 sehingga cakupannya
   turun dari 10 per 1664 menjadi 10 per 2408, yaitu 0,4 persen. Kesepuluh ruas itu lolos
   seluruhnya dan nol meleset. Amar baris 4.1 menuntut setiap token bilangan pada field
   `Contoh penerapan` dapat dihitung ulang, dan tuntutan itu BELUM terpenuhi. Putuskan
   apakah pengekstrak `bangun_acuan.py` yang harus diperluas atau tuntutan amar baris 4.1
   yang harus ditarik.
b. Amar baris 4.1 menuntut aturan mekanis: setiap token bilangan di field
   `Contoh penerapan` Bab 1 sampai 6 wajib muncul di `rehitung_b03.py`. Amar baris 4.2
   mengizinkan pembulatan hanya bila selisih mentah ikut dilaporkan dan lebih kecil dari
   5 dikali 10 pangkat minus (d tambah 1) untuk d desimal yang diklaim. Amar baris 4.3
   menuntut tiap bagian memuat rumus, masukan, keluaran, dan letak pemakaiannya.
   Nyatakan apakah ketiga tuntutan itu sudah terpenuhi sesudah Bab 17 masuk.
c. Amar baris 4.4: objek yang dipakai bersama dua buku wajib identik angkanya dengan
   Buku 01. Objek osilasi Bab 23 Buku 01 adalah nilai mutlak dan fungsi sepotong, jadi
   x² sin(1/x) dan sin(1/x) bebas ditetapkan Buku 03. Putusan ini sudah dipakai dan
   tidak perlu dibuka lagi, tetapi verifikasi bahwa angka keduanya tetap konsisten
   antara Bab 6E, Bab 12E, dan Bab 17D Buku 03.
d. Keterlacakan S-3 atas berkas target: sha256 tiap target wajib stabil lintas dua
   perintah `run` berturut-turut, karena `validate` tidak menulis berkas. Ukur sendiri:

       cd ../../TOLS_BAGUN_BLUEPRINT
       python3 -m blueprint_tools run ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/calc_b3.json \
         --target "../../BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md"
       sha256sum "../../BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md"

   Ulangi perintah run lalu bandingkan sha-nya. Lakukan untuk ketiga buku.
e. Konvensi angka: desimal memakai koma; tanda minus memakai U+2212 atau hyphen ASCII
   secara konsisten; regex pemeriksa tidak mengenal U+2212; notasi selang memakai titik
   koma seperti [0; 5] dan pemeriksa memecah klausul pada titik koma itu, jadi keunikan
   klausul wajib dinilai dengan kesadaran tersebut.

## 6. Lensa 5 — keunikan dan anti duplikasi

Empat kolam keunikan yang berbeda dan wajib diuji terpisah:
1. Klausul Brief lebih dari 30 karakter, dipecah pada titik dan titik koma. Untuk Buku 02
   kolam pembandingnya adalah Buku 01 DAN Buku 03 sekaligus, karena `cek_field_b02.py`
   menyerap keduanya. Untuk Buku 03 kolam pembandingnya Buku 01.
2. Kalimat Brief utuh, diuji `validate.py` sebagai ERROR bila kembar di dalam satu berkas
   spec. Uji ini hanya bermakna lintas tiga buku bila dijalankan atas `gabung_123.json`.
3. Catatan bab, satu kolam per berkas spec, membentang seluruh buku di dalam spec itu.
4. Catatan subbab, kolam terpisah dari Catatan bab, juga membentang seluruh buku di dalam
   spec itu. Pada `gabung_123.json` artinya 335 Catatan subbab wajib unik bersamaan.

       python3 -m blueprint_tools validate ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/gabung_123.json

Perkara yang wajib dinilai Auditor dan belum pernah diputuskan: 205 Catatan subbab Buku 01
dan Buku 03, serta 110 Catatan subbab Buku 02 bila sudah terbangun, TIDAK ditulis tangan
satu per satu. Semuanya dibangun oleh `bangun_catatan_subbab.py` dari dua label Brief milik
subbab yang bersangkutan, yaitu `Tujuan` dan `Cakupan`, dengan tiga pola kalimat bergilir.
Operator menyebut pekerjaan ini "membangun", bukan "mengarang". Pertanyaan untuk Auditor:
apakah turunan mekanis dari dua label Brief memenuhi maksud Catatan satu paragraf pada
layout Operator 2026-10-16, ataukah ia duplikasi terselubung atas Brief yang harus
ditulis ulang manusia? Putusan ini menentukan apakah 315 Catatan subbab diterima atau
ditolak seluruhnya, jadi nyatakan secara eksplisit.

Label `Kedalaman` sengaja TIDAK dipakai sebagai bahan Catatan, karena pada tujuh subbab ia
memuat rujukan yang bila tersalin akan menambah INFO, menggerus kuota R1, atau menjadi
ERROR karena merujuk dirinya sendiri. Periksa keputusan penyaringan itu pada
`bangun_catatan_subbab.py` fungsi `bersihkan()` dan `susun()`.

Duplikasi lintas buku yang perlu diperhatikan: Buku 03 Bab 17D dan Bab 17E sama-sama
memakai fungsi Dirichlet, yang pertama tanpa skala sebagai penyanggah sebuah klaim dan yang
kedua berskala x sebagai ujian akhir. Bab 4E Buku 03 juga memakai fungsi Dirichlet tanpa
skala. Ketiga pemakaian itu berada di bab yang berbeda dengan peran yang berbeda, dan
indeks Auditor menetapkan sendiri topik Bab 17E. Putuskan apakah pengulangan objek ini
termasuk duplikasi yang dilarang atau pengulangan yang sah pada bab sintesis.

## 7. Lensa 6 — kesetiaan indeks dan struktur

a. Buku 03. Indeks yang berlaku adalah `INDEKS_B03_PENETAPAN_ULANG_2.md`, sha256 blok
   3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30. T-1: bila teks
   indeks lama muncul kembali, FIELD YANG MENANG. `bangun_spec_b03.py` menolak menulis
   spec bila sha blok tidak cocok.

       python3 bangun_spec_b03.py     # mencetak sha blok; bandingkan dengan angka di atas

b. Buku 02. TIDAK ADA INDEKS DARI AUDITOR. Struktur 22 bab dan 110 subbab adalah
   RANCANGAN EKSEKUTOR pada `INDEKS_B02_RANCANGAN_EKSEKUTOR.md`, sha256 blok
   2590c6e27e14a03eba4e667d33eb5a5a1960e60a992cf51010aaebd36cc886e4, dan berkas itu
   membawa penanda MENUNGGU PENGESAHAN AUDITOR yang dituntut oleh `bangun_spec_b02.py`.
   Ini menyimpang dari standar baris 821 yang menetapkan bahwa Operator yang menetapkan
   judul buku dan Eksekutor tidak menebak. Penyimpangan dilakukan atas perintah tegas
   Operator ronde 11: "Tetap Bangun. Nanti minta Auditor untuk mengauditnya secara
   6 lensa." Tugas Auditor pada lensa ini:
   1. sahkan atau tetapkan ulang struktur 22 bab itu;
   2. periksa delapan bab terkunci pada Bagian 2 berkas indeks terhadap rujukan yang
      benar-benar ada di `calc_b1.json` dan `calc_b3.json`, bukan terhadap tabelnya saja.
      Delapan bab itu adalah Bab 1, 2, 3, 5, 6, 12, 13, dan 17, dan isinya diikat oleh
      rujukan buku lain sehingga tidak bebas diubah;
   3. Bab 17 Buku 02 adalah kunci terkuat: `BATAS` Bab 17 Buku 03 pada indeks Auditor
      menyatakan rujukan keluar bab itu hanyalah tautan ke Buku 02 Bab 17 untuk pembacaan
      grafik osilasi, dan kelima subbab Bab 17 Buku 03 menunjuk ke sana. Bila Auditor
      memindahkan topik itu, revisi dikerjakan pada buku yang MERUJUK yaitu Buku 03,
      tanpa menghapus rujukan, mengikuti preseden Bagian 6 angka 2 indeks Buku 03;
   4. putuskan apakah Bab 21 Buku 02 boleh memakai kata "pengamatan" tanpa membahas
      metode pencocokan numerik, sebab metode itu milik buku aproksimasi numerik yang
      indeksnya belum diterbitkan;
   5. periksa bahwa jumlah bab Buku 02 = 22 sesuai `JUMLAH_BAB_36_BUKU.md` baris 12.
c. Buku 01. Tidak ada berkas indeks untuk Buku 01 di repo. Strukturnya berasal dari
   migrasi `Calculus.md` ke berkas per-buku pada commit 0f09831, jadi kesetiaan indeks
   dinilai terhadap berkas warisan itu dan terhadap `JUMLAH_BAB_36_BUKU.md` baris 11
   yang menetapkan 24 bab.

       git show 0f09831 --stat

d. Struktur dan layout yang berlaku untuk ketiga buku, ditetapkan Operator 2026-10-16:
   satu berkas untuk satu buku; urutannya judul buku, lalu Bab dengan satu paragraf
   Catatan, lalu Subbab dengan satu paragraf Catatan, lalu Brief dengan sepuluh label.
   Yang tidak dirender lagi: `## DAFTAR JUDUL EBOOK`, pembungkus `Buku NN:`, META buku,
   dan baris `Fokus/Capaian/Batas bab`. META dan fokus, capaian, batas TETAP tersimpan di
   spec dan tetap boleh diaudit di sana. T-5 sudah dicabut Operator.
e. `Calculus.md` sudah dihapus pada ronde 5 sesudah seluruh isinya dipindahkan, dan dapat
   dipulihkan dari commit 0f09831. `Aljabar.md` dilindungi Operator dari penghapusan dan
   wajib tetap utuh; Catatan di berkas itu tetap tidak diisi isinya. Verifikasi keduanya.
f. Skala proyek T-2 mengikat: klaim "223 bab" TIDAK SAH dan lantai sebenarnya 540 bab.
   Otoritatif adalah `JUMLAH_BAB_36_BUKU.md`: 624 bab, 3120 subbab, 31200 field, dan
   Kluster 1 (Buku 01 sampai 08) = 148 bab = 7400 field.
g. `PETA_RUJUKAN_MEMORI` dicabut (T-3) dan tidak boleh dipakai sebagai bukti.

## 8. Bentuk laporan yang diminta dari Auditor

1. Seluruh laporan audit wajib berada dalam TEPAT SATU blok kode Markdown berlabel
   markdown, sesuai Pasal 27 dan Bagian 9 huruf A. Jangan memecah laporan menjadi
   beberapa blok.
2. Setiap temuan menyebut: lensa, lokasi sampai tingkat buku, bab, subbab, dan label;
   tingkat keparahan; bukti berupa kutipan atau keluaran perintah; dan usulan perbaikan.
3. Temuan yang menyangkut baris indeks dan judul subbab Buku 03 adalah tanggung jawab
   Auditor sendiri, bukan Eksekutor, dan dilaporkan balik sebagai koreksi indeks.
4. T-10 masih berlaku: kirim ulang N-3 sampai N-8, Q-A sampai Q-C, I-1 sampai I-4, dan
   D-13 secara verbatim di dalam sebuah BERKAS, bukan di chat.
5. Lampirkan `daftar_tunggu_kluster1.md` sesuai M-4 dan sebutkan sha256-nya.
6. Bagian 6.3 berlaku dua arah: laporkan angka apa adanya, jangan memperbaiki diam-diam.

## 9. Batas wewenang Auditor

1. Jangan menulis ke `WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/`. Ruang kerja Auditor
   adalah `WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_AUDITOR/` (Pasal 39 huruf D.3 angka 6).
2. Jangan menyunting pengaman `suntik.py` maupun `suntik_b02.py` (T-11b).
3. Jangan melonggarkan `cek_sendiri.py`, `validate.py`, atau ambang Q8 mana pun (T-4).
4. Jangan push ke branch Eksekutor, jangan merge, jangan membuka atau menutup Pull
   Request. Semua itu memerlukan perintah Operator (Pasal 37 angka 8).
5. Jangan menghapus rujukan INFO dari berkas mana pun. Dasar hukumnya Pasal 30 dan Pasal 31
   serta Bagian 8 huruf E, bukan "Pasal 4.3" yang tidak pernah ada.
6. Bila sebuah temuan menuntut perubahan materi yang sudah dikunci Operator pada butir 2a,
   jangan terapkan; kembalikan kepada Operator sebagai perkara.

## 10. Perkara terbuka yang menunggu putusan Auditor

| Perkara | Isi | Letak |
| --- | --- | --- |
| A-6 lawan Q8i | kalimat ekor A-6 membuat rujukan 5D menjadi 3 buah | `cek_field_b03.py`, temuan Q8i |
| Premis T-7 atas 4B | premis yang melandasi penerapan T-7 pada field 4B | `AMAR_AUDITOR_B03_RONDE1.md` |
| Saksi 2E | nilai 2,00195 sebagai saksi | field 2E Buku 03 |
| Indeks Buku 02 | pengesahan atau penetapan ulang struktur 22 bab | `INDEKS_B02_RANCANGAN_EKSEKUTOR.md` |
| Q8g tanpa penegak | bab sintesis tidak diuji mesin mana pun | `cek_sendiri.py` |
| Catatan tidak teruji Q8 | `cek_sendiri.py` tidak membaca field `catatan` | `cek_sendiri.py` |
| Cacat pada amar Auditor | baris 3.3 merusak rujukan R3 yang sah; 2.6 salah lokasi; N-1 slip Q(0,99); 1.2(d) galat 0,0078038; 1.2(f) merantai yang tak pernah ditulis; 3.1 konflik dengan frasa wajibnya sendiri | `AMAR_AUDITOR_B03_RONDE1.md` |
| Rujukan telanjang | `Buku 15` pada 4C dan `Buku 29` pada 4B wajib tetap tercatat | `daftar_tunggu_kluster1.md` |

Cacat pada amar Auditor dilaporkan dan TIDAK ditaati, sesuai Bagian 6.3. Bila Auditor
tidak setuju atas penilaian itu, bantah dengan bukti dari berkas repo, bukan dengan
pernyataan bahwa amar sudah benar.

## 11. Ringkasan perintah untuk membangkitkan seluruh bukti

    cd "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR"
    python3 ukur_status_katalog.py
    python3 cek_field_b03.py
    python3 cek_field_b02.py
    python3 cek_sendiri.py calc_b1.json 1
    python3 cek_sendiri.py calc_b2.json 2
    python3 cek_sendiri.py calc_b3.json 3
    python3 periksa_indeks_b03.py --brief . --b1 ./calc_b1.json
    python3 bangun_spec_b02.py
    python3 bangun_acuan.py
    python3 rehitung_b03.py
    python3 uji_trig_b07.py
    python3 bangun_daftar_tunggu.py
    python3 buat_sampel_acak.py
    cd ../../TOLS_BAGUN_BLUEPRINT
    python3 -m blueprint_tools validate ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/calc_b1.json
    python3 -m blueprint_tools validate ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/calc_b2.json
    python3 -m blueprint_tools validate ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/calc_b3.json
    python3 -m blueprint_tools validate ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/gabung_123.json

Semua perintah di atas hanya membaca atau menulis di dalam ruang kerja Eksekutor dan tidak
pernah menyentuh berkas target. Berkas target hanya ditulis oleh
`python3 -m blueprint_tools run`, bukan oleh Markdown tangan.

## 11. Status perkara §10 sesudah audit enam lensa ronde 12 (ditambahkan 2026-10-17)

Audit sudah dijalankan Auditor atas arsip commit `e218354`; laporannya ada di
`WORKSPACE_AUDITOR/LAPORAN_AUDIT_6_LENSA_R12.md` pada cabang `arena/efbcc74e-...` commit
`aa98f9e`, bersama `RALAT_DAN_KAIDAH_AUDITOR_R12.md`. Bagian ini mencatat putusan setiap
perkara §10 supaya berkas perintah ini tidak memuat klaim kedaluwarsa (kaidah K-5). Teks
§1 sampai §10 di atas TIDAK diubah kecuali satu baris koreksi pada butir f, karena keduanya
adalah teks perintah yang sudah dijalankan apa adanya oleh Auditor.

| Perkara §10 | Putusan Auditor ronde 12 | Tindak lanjut Eksekutor |
| --- | --- | --- |
| A-6 lawan Q8i | T2-1: A-6 dilaksanakan dengan MENGGANTI, bukan menambah; diterbitkan kaidah K-1 (Q8i tepat dua rujukan di `Keterkaitan`) | diterapkan: klausa `Subbab A di bab ini` dihapus dari 5D; `cek_field_b03.py` kini TIDAK ADA TEMUAN; kuota R1 Bab 5 tetap 2 dari 3 |
| Premis T-7 atas 4B | 1.2(f) DITOLAK dengan bukti `git log -S`; T1-3 menghitung ulang 4B dan seluruh angkanya cocok | tidak ada tindakan; butir dinyatakan selesai dan terverifikasi |
| Saksi 2E | K-4 butir 3 dan 4: nilai saksi di field benar, amar Auditor yang salah kutip; diterbitkan amar A-9b | diterapkan: 2E memuat batas seragam 4δ + δ² = 0,008004 < 0,01 dan saksi dilabeli "saksi dekat ujung" |
| Indeks Buku 02 | T6-3: struktur 22 bab DITERIMA BERSYARAT (syarat i-iii); T6-5 melaporkan deviasi urutannya secara terbuka; P-4 diputus Operator: struktur dipakai dan 19 bab diisi | A-16 diterapkan: `bangun_spec_b02.py` menahan spec produksi (kode keluar 3, hasil ke `calc_b2.json.TUNDA`); penaikan status hanya lewat `sahkan_struktur_b02.py` |
| Q8g tanpa penegak | T2-2 DITERIMA; amar A-12 menuntut sidecar `topik_sintesis_b0N.json` | diterapkan; hasil pertama: bab sintesis Buku 03 hanya meliput 15 dari 17 topik wajib, dan celah topik 11 serta 15 DIPERBAIKI di 17A sehingga kini 17 dari 17 |
| Catatan tidak teruji | T2-3 DITERIMA dengan dampak nol (246 Catatan diperiksa manual Auditor, 0 temuan); amar A-12 | diterapkan: empat periksa universal atas `catatan` di `cek_sendiri.py` plus 8 uji paket; 144 Catatan Buku 01 dan 102 Catatan Buku 03 memberi 0 temuan baru |
| Cacat pada amar Auditor | Bagian 8: 2.6, N-1, dan 1.2(d) DITERIMA sebagai ralat Auditor sendiri; 3.3, 1.2(f), dan 3.1 DITOLAK dengan bukti berkas dan kode | tidak ada tindakan atas yang ditolak; yang diterima sudah tercermin pada field |

Perkara yang diangkat Auditor kepada Operator dan sudah diputus 2026-10-17: P-1 (pemilik
rujukan identitas trigonometri) = OPSI A `Buku 01 Bab 15 sampai Bab 16`, diterapkan oleh
`terapkan_p1_rujukan_trigonometri.py` dan tabel `KOREKSI_P1` di `bangun_spec_b03.py`;
P-2 (Pasal 5 minimum 12 buku per file) = CABUT, panduan diselaraskan di empat tempat dan
suite uji tidak lagi mempunyai uji yang di-skip; P-4 (urutan pengesahan Buku 02) =
LANJUTKAN mengisi 19 bab. Putusan P-3 dijatuhkan Operator pada 2026-10-17 sesudah pengukuran
dilaporkan lebih dulu: Brief per subbab sudah mengantikan materi `Fokus` dan `Capaian` (0 dari
63 kolom yang topiknya hilang dari babnya), tetapi kolom `Batas bab` memuat rujukan pemilik
tingkat bab yang tidak ada di Brief mana pun (18 rujukan Buku 01 dengan 0 tercermin, 33 Buku 02
dengan 5, 29 Buku 03 dengan 9) dan kaidah K-3 membuat rujukan itu tidak terhitung kuota R1,
sedangkan rujukan Brief terhitung dengan maksimal tiga per bab. Putusannya: **cetak `Batas bab`
saja, ditulis singkat**; `Fokus` dan `Capaian` tetap tidak dicetak; kekosongan ketiganya di spec
tidak menjadi ERROR. Pelaksanaannya: TOLS 1.1.1 dengan `render.baris_batas` dan
`parse._BAB_RE`, plus `ringkas_batas_bab.py` yang memendekkan 63 teks dari rata-rata 193 menjadi
139 karakter dengan lima penjaga, salah satunya seluruh rujukan asli wajib tetap ada. Hasilnya
`Blueprint Buku 01.md` 1d763d9441804953 (2498 baris, 24 baris Batas bab) dan
`Blueprint Buku 03.md` 731648e8dcc45be6 (1770 baris, 17 baris Batas bab), keduanya stabil lintas
dua `run`; `Aljabar.md` tetap e88bcd307274632d dengan 0 baris Batas bab. Rinciannya di
`README_STATUS_PEMULIHAN.md` bagian "Ronde 12 lanjutan".

Yang masih terbuka: P-5 (tidak ada registri judul 36 buku sesudah `Calculus.md`
dihapus, sehingga 90 rujukan bernomor bab ke luar Kluster 1 berstatus TAK TERVERIFIKASI di
`LEDGER_RUJUKAN_LINTAS_BUKU.md`).

```
