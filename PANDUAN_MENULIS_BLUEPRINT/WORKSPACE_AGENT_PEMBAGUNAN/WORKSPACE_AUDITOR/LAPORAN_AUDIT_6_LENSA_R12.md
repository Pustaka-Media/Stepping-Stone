# LAPORAN AUDIT ENAM LENSA — BUKU 01, 02, 03 (RONDE 12)

Auditor: `WORKSPACE_AUDITOR` pada cabang ini. Tanggal: 2026-10-17 (Asia/Jakarta).

Objek audit: cabang Eksekutor `arena/b937de1c-panduan-kerja-arena-agent` pada commit `e218354`
("Tutup ronde 11: isi 150 field pertama Buku 02, betulkan manifes dan pengukur status").
Berkas yang diaudit: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan
Kalkulus Diferensial/Blueprint Buku 01.md`, `... Buku 02.md`, `... Buku 03.md`; spec
`calc_b1.json`, `calc_b2.json`, `calc_b3.json`, `gabung_13.json`, `gabung_123.json`;
perkakas `PANDUAN_PEMBAGUNAN_BLUEPRINT/TOLS_BAGUN_BLUEPRINT` (versi paket `1.0.7`);
`PANDUAN_PEMBAGUNAN_BLUEPRINT.md`; artefak Eksekutor di
`PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/`.

Cara kerja: setiap angka di bawah dibangkitkan ulang dari berkas pada arsip `e218354`
(saya ekstrak dengan `git archive` ke luar repo, lalu menjalankan perintah Lampiran C di
sana). Tidak ada angka surat yang saya terima. Salinan berkas repo tidak saya tempel ke
percakapan (Pasal 40): yang dibutuhkan Eksekutor ada di berkas ini, dan setiap butir
menunjuk path + Lokasi yang dapat dibuka.

Status kepatuhan Pasal 40 laporan ini: berkas audit, bukan salinan; rujukan memakai
path + branch + hash + penunjuk lokasi; perintah reproduksi di Lampiran C.

---

## Bagian 0 — Putusan ringkas

| Lensa | Buku 01 | Buku 02 | Buku 03 |
| --- | --- | --- | --- |
| 1 Kebenaran materi | 1 MATERIAL (T1-1, 4 butir ikutannya) | bersih (T1-3) | 2 MATERIAL (T1-1, T1-2) |
| 2 Q8a–k | 0 temuan Q8; 48 memblokir R1 | 0 temuan pada 150 field terisi | 1 memblokir Q8i (T2-1) |
| 3 R1–R4 + Q12 | R1: 48 memblokir (tercatat ledger) | R3 sah; 2 delegasi terverifikasi | R1 0; R2/R3/R4 lulus; Q12 → ledger belum ada |
| 4 Angka & S-3 | tidak ada bank angka buku ini | tidak dapat di-render (950 ERROR) | acuan cocok; cakupan rehitung 10/2.408 |
| 5 Keunikan 4 kolam | lulus | lulus (0 tabrakan pada 150 field) | lulus |
| 6 Kesetiaan indeks & struktur | lulus; Catatan 24/120 terisi | struktur 22 bab DITERIMA BERSYARAT | indeks→spec→render cocok byte |

**Tidak ada satu buku pun yang saya nyatakan LAYAK DITUTUP pada ronde ini.** Gerbang
penutupannya ada di Bagian 10. Buku 02 memang belum pada tahap penutupan (950 field
kosong oleh rancangan), dan itu bukan cacat.

Empat hal yang saya nyatakan **lulus penuh dan tertutup**: keterulangan render (S-3 untuk
B01+B03), provenance rantai-B03, uji keunikan lintas buku, dan kelengkapan daftar "8 bab
terkunci" Buku 02.

---

## Bagian 1 — Lensa 1: kebenaran materi

### T1-1 · MATERIAL · delegasi ke pemilik yang tidak ada di katalog
Bukti lokus (7 butir, hasil `grep -c` dan pemindaian label atas `calc_b1.json`,
`calc_b3.json`, `gabung_123.json` pada `e218354`): frasa `berkas Trigonometri` muncul
4 kali di `calc_b1.json` dan 3 kali di `calc_b3.json` (7 di `gabung_123.json`); di
berkas target tercetak pada `Blueprint Buku 01.md` (1 baris) dan `Blueprint Buku 03.md`
(2 baris). Letak: `B1` = META batas cakupan, `B1/14D [Keterkaitan]`, `B1` Bab 15
`Batas bab`, `B1` Bab 16 `Batas bab`; `B3` = META batas cakupan, `B3/7B [Asumsi dan
batas]`, `B3` Bab 7 `Batas bab`. Satu lagi varian ejaan kecil ada di `B3/6C [Asumsi dan
batas]` (`Trigonometri buku 04 sampai 07`, huruf kecil) — itu yang kini berada di baris
indeks-render `Blueprint Buku 03.md` bagian Subbab C Bab 6.

Isi rujukan: pembuktian menyeluruh identitas trigonometri didelegasikan ke "Buku 04
sampai Buku 07". Dalam katalog Calculus, rentang itu bukan trigonometri: `INDEKS_B03_
PENETAPAN_ULANG_2.md` baris 43 (indeks yang **saya** terbitkan) menetapkan Buku 04 dan
Buku 07 = turunan dan aturan diferensiasi, Buku 05 = penerapan turunan pada ekstrem dan
optimasi, Buku 06 = asimtot dan penggambaran kurva. Pemilik yang benar untuk "identitas
trigonometri kerja kalkulus" ada di dalam Kluster 1 dan terverifikasi dari berkas:
`calc_b1.json` Bab 15 = "Trigonometri radian, lingkaran satuan, dan nilai fungsi",
Bab 16 = "Identitas trigonometri kerja kalkulus".

Penyebab: warisan penomoran masa sebelum pemekaran seri, plus drift ejaan (tiga varian:
`Trigonometri buku 04 sampai 07`, `berkas Trigonometri Buku 04 sampai Buku 07`,
`berkas Trigonometri buku 04 sampai buku 07`). Tidak ada mesin yang menangkapnya:
`Buku \d+ Bab \d+` tidak cocok (tidak ada nomor bab), `Q8j` hanya menuntut "ada kalimat
delegasi", `R3` hanya memeriksa rentang bila nomor bab disebut, `validate` memberi INFO.

Asal-usul temuan ini **Auditor**: teksnya lahir dari indeks saya, lalu disalin ke field.
Karena menyentuh penomoran lintas seri — yang berada di bawah keputusan Operator ("rujukan
Buku 10→14 tetap, tanpa renumbering") — saya **tidak** memerintahkan suntingan sekarang.
Yang saya perintahkan: (a) normalisasi bentuk ke pola kanonik supaya terlihat mesin;
(b) pendaftaran di ledger (A-13); (c) pengajuan perkara ke Operator (Bagian 11 perkara
P-1) dengan dua opsi: `Buku 01 Bab 15 sampai Bab 16`, atau biarkan rentang lintas-seri
tetapi catat sebagai rujukan-pratinjam di ledger.

### T1-2 · MATERIAL · satu alamat rujukan keliru di Buku 03
Lokasi: `calc_b3.json` → `B15E [Keterkaitan]` (Bab 15, Subbab E, `Blueprint Buku 03.md`,
bagian "Kasus batas: akar bersarang yang nilainya bilangan bulat"). Frasa: "operasi akar
dan pangkat yang dipakai untuk menyaring akarnya disediakan di **Buku 01 Bab 21**".
Sasaran sejati: `calc_b1.json` Bab 21 = "Fungsi rasional: faktor sekutu dan titik lubang
terhapuskan" (lima subbabnya semua tentang faktor sekutu dan lubang). Untuk "operasi akar
dan pangkat / menyaring akar" yang tepat Bab 4 = "Eksponen rasional, sifat radikal, dan
rasionalisasi konjugat", subbab B "Menyederhankan akar dan syarat basis nonnegatif" dan
subbab D "Sekawan akar pangkat tiga dan pola jumlah pangkat".
Amar: A-14 — ganti `Buku 01 Bab 21` → `Buku 01 Bab 4` (penggantian, bukan penambahan,
supaya Q8i `Keterkaitan` tetap 2: `Bab 14 buku ini` + 1 keluar).

Cara temuan: pemeriksaan mandiri 10 % sampel (bagian bawah T2-4). Catatan kejujuran
metode: penapis leksikal yang saya jalankan atas **seluruh** 105 rujukan `Buku 01 Bab M`
di Buku 03 menghasilkan **0** kandidat, jadi ia terlalu lemah untuk dianggap penegak —
lihat K-2 di Bagian 10.

### T1-3 · LULUS · angka dan klaim materi yang saya hitung ulang sendiri
- `B3/5E` (empat field hasil N-1): `Q(x) = (x+2)/(x−3)`; `Q(1) = −1,5`; `Q(−1) = −0,25`;
  `Q(1,01) = −1,512563`; `Q(−1,01) = −0,246883`; domain `p` menolak {−1, 1, 3}, `q`
  menolak {3} → dua titik terhapus. Semua saya hitung ulang dan cocok.
- `B3/4B [Persamaan atau metode]`: `1 < x < 3 ⟹ 1 < x² < 9 ⟹ −4 < x²−4 < 5 ⟹
  |x²−4| < 5`, lalu `|x²−4| = |x+2||x−2|` dengan `|x+2| < 5`; `δ = min(1; ε/5)`;
  `ε = 0,1 → 0,02`; `ε = 4 → 0,8`; `ε = 10 → 1`. Cocok semua; selang terbuka (bukan `≤`)
  sesuai amar.
- `B3/2E [Contoh penerapan]`: `2,049² = 4,198401` (selisih `0,198401 > 0,1`) dan
  `2,00195² = 4,0078038025` (selisih `0,0078038 < 0,01`) — saya hitung dengan `Decimal`,
  keduanya tepat. Yang masih kurang hanya bentuk klaimnya: lihat A-9/T4-2 (saksi tunggal
  tidak membuktikan "untuk setiap x"); amarnya ada di Bagian 10, bukan cacat aritmetika.
- `B3/6E [Persamaan atau metode]`: `−|x| ≤ x sin(1/x) ≤ |x|`; `x = 0,1 → −0,05440211`
  (saya hitung `0,1 · sin(10)`) — cocok.
- `B3/2A`: `f(x) = 2x+3` di `a = 1`, `δ = 0,05`; `g(x) = x²` di `a = 2` pada `[1; 3]`,
  `δ = 0,02` — cocok dengan `min(1; ε/5)`.
- `Bab 7` trigonometri: `uji_trig_b07.py` → 169 kejadian angka, 29 pernyataan dihitung
  ulang (29 tertulis, 0 meleset), 14 kesamaan pada 5 identitas, 0 gagal. Saya jalankan,
  keluaran persis begitu.
- Buku 02, 150 field pertama: 0 pelanggaran wilayah materi. Pemindai kata kunci milik
  saya atas 150 field menemukan 5 hit; setelah dibaca: `B3A [Tujuan]` dan
  `B3A [Kedalaman]` justru **mengecualikan** (`tanpa menyelesaikan pertidaksamaan apa
  pun`, `tanpa menurunkan domain alami`), `B3A [Asumsi dan batas]` mendelegasikan ke
  `Buku 01 Bab 11` yang benar (`calc_b1.json` Bab 11 = "Pemetaan fungsi: definisi,
  notasi, domain, dan range", subbab C "Domain alami dari penyebut, akar, dan
  logaritma"), `B2B [Asumsi dan batas]` mendelegasikan ke `Buku 01 Bab 23` yang benar
  ("Laju perubahan rata-rata dan hasil bagi beda hingga"), dan hit ke-5 (`apit` di
  `B2B [Persamaan atau metode]`) adalah kata "mengapit" (menjepit pada skala), bukan
  teorema apit. Kesimpulan: **0 temuan**, dan ini sekaligus peringatan metode: penyaring
  kata kunci memberi 5 positif palsu dari 5 — jangan pernah menjadikannya penegak.

### T1-4 · TATA-USAHA · ledger yang basi lebih berbahaya daripada ledger kosong
Lokasi: `daftar_tunggu_kluster1.md` (129 baris, sha256 `54d0286502e5fbefa468af6eb5bb6c7f
8c5d03dc07ebebb499cdea0144d1f119`), bagian `## Buku 03`. Berkas itu masih memuat empat
pernyataan yang salah pada `e218354`: (i) `calc_b3.json` "tidak pernah di-commit dan
hilang bersama scratch" — padahal ada dan tereproduksi (T4-4); (ii) baris indeks Bab 1–17
"tidak tersimpan di mana pun dalam repo" — padahal ada di folder Auditor
(`INDEKS_B03_PENETAPAN_ULANG_2.md`, sha berkas `65791e8400c78fd1…`); (iii) "300 field
Bab 1-6 lolos `cek_sendiri.py`" — padahal 850/850 field terisi dan `cek_sendiri.py
calc_b3.json 3` memberi `0 temuan, 0 memblokir`; (iv) "N-1 … belum menerima amar" — padahal
amar N-1 ada di `AMAR_AUDITOR_B03_RONDE1.md` baris 84 dan sudah diterapkan di 5E.
Bagian Buku 01 berkas itu **benar** dan cocok dengan pengukuran saya (403 temuan /
48 memblokir; kelas Q8b 59, Q8c 1, Q8d 2, Q8e 96, Q8j 120, Q8k 77, R1 kuota 5,
R1 frasa 43 → jumlah 403). Amar: A-15 (gerbang kesegaran ledger).

### T1-5 · TATA-USAHA · manifes dan berkas gabungan menyimpan angka prosa yang basi
- `MANIFES_ARTEFAK.md` baris 294 mencatat `validate` untuk `calc_b3.json` = "500 ERROR,
  0 WARN, 60 INFO"; ukuran saya pada `e218354` = `0 ERROR, 0 WARN, 153 INFO`. Baris 324
  mencatat hal sama untuk `gabung_13.json` ("500 ERROR, 0 WARN, 105 INFO").
- `gabung_13.json` yang di-commit (sha `1ba9bbbd1dd9bad93f5b8a2f…`) **tidak sama** dengan
  keluaran rantai bangun (sha `bb2230f6f585186582b05bf5…`). Uji keunikan lintas buku yang
  dijalankan atas `gabung_123.json` (Bagian 5) tidak terpengaruh secara hasil — 0 temuan
  di kedua jalur — tetapi berkas itu sendiri usang.
Amar: angka hasil perintah wajib ditulis sebagai keluaran perintah (beserta sha berkas
masukan), bukan sebagai prosa; dan `gabung_*` wajib dibangun ulang pada ronde yang sama
sebelum dipakai (A-15).

### T1-6 · INFO · surat vs berkas, dua selisih pembukuan
(a) `INSTRUKSI_AUDIT_6_LENSA_B01_B02_B03.md` §10 baris yang membahas 1.2(d) menyatakan
"saksi numeriknya dipertahankan apa adanya"; berkas menunjukkan `2E` kini memakai
`x = 2,00195` — perintah amar saya yang diterapkan. Berkas menang; surat perlu koreksi
satu baris. (b) §10 menyatakan dua rujukan telanjang "`Buku 15` pada 4C dan `Buku 29`
pada 4B wajib tetap tercatat" di `daftar_tunggu_kluster1.md`; berkas itu memuat **0**
kemunculan `Buku 15`/`Buku 29` — lihat T3-4, janji belum diimplementasi (dan memang tidak
bisa: `bangun_daftar_tunggu.py` baris 28 hanya mengenali kelas berformat `[BLOKIR|catatan]`).

---

## Bagian 2 — Lensa 2: Q8a sampai Q8k

Terhadap 2.050 field Brief terisi + 150 field Buku 02: hasil `cek_sendiri.py` =
B03 `0 temuan / 0 memblokir`; B02 `950 temuan / 950 memblokir` dan seluruhnya kelas
"label kosong" (Bab 4–22 memang belum digarap); B01 `403 temuan / 48 memblokir`. Hasil
`cek_field_b03.py` = 85 subbab, 850 field, 1.331 klausul diuji terhadap 2.249 klausul
kolam Buku 01, **1 temuan**. Hasil `cek_field_b02.py` = 15 subbab, 150 field, 252 klausul
diuji terhadap 3.705 klausul kolam Buku 01+Buku 03, **0 temuan**.

### T2-1 · MEMBLOKIR · Q8i menelan amar Auditor (perkara A-6) — putusan
Temuan mesin: `[Q8i jumlah rujukan != 2] B5/D | internal=2, keluar=1`. Teks kini
`Keterkaitan` 5D memuat tiga rujukan: `Subbab A di bab ini` (internal), `Buku 01 Bab 16`
(keluar), `Bab 7 buku ini` (internal). Penyebab: amar saya N-4 + A-6 menuntut
**penambahan** rujukan maju internal, sementara `cek_field_b03.py` baris 152–161 menuntut
**tepat 2 total** (`internal + keluar != 2`). Saya putuskan: **A-6 dilaksanakan dengan
mengganti, bukan menambah** — hapus klausa `Subbab A di bab ini` dari `Keterkaitan` 5D,
sehingga tersisa `Buku 01 Bab 16` + `Bab 7 buku ini` = 2. Dampak R1: nol, karena
rujukan bentuk `Subbab X di bab ini` tidak dihitung `RUJUK_MAJU`; kuota Bab 5 tetap
2 dari maksimal 3 (dikonfirmasi `periksa_indeks_b03.py` butir 7 baris `5 | 0 | 2 | 2`).
Panjang field hasil pengurangan tetap > 60 karakter dan tidak menciptakan duplikat.
Perintah suntingan: sunting `b03_brief_04_06.py` (sumber field 5D), lalu rantai
`bangun_spec_b03.py; suntik.py; bangun_catatan_bab.py; bangun_catatan_subbab.py;
suntik.py`, lalu `cek_field_b03.py` wajib `0 temuan`.
Kaidah baru **K-1** (berlaku untuk semua buku Kluster 1): Q8i = TEPAT dua rujukan di
`Keterkaitan`, minimal satu internal dan minimal satu keluar; maka setiap permintaan
Auditor yang menambah rujukan wajib menyebut rujukan mana yang digantikan. Amar Auditor
yang tidak menyebut pengganti cacat secara pelaksanaan dan boleh ditolak Eksekutor dengan
rujukan ke kaidah ini.

### T2-2 · STRUKTURAL · Q8g tanpa penegak (tuduhan Eksekutor §10 **DITERIMA**)
Bukti kode: `cek_sendiri.py` menegakkan Q8f di baris 175 (`Q8f subbab E bukan kasus
batas`) dan tabrakan topik di baris 203, tetapi tidak ada satu pun pemeriksaan untuk
"17 kelompok topik wajib / bab sintesis"; `cek_field_b03.py` baris 16 dan
`cek_field_b02.py` baris 26–27 menyatakan sendiri bahwa Q8f/Q8g bukan tugasnya.
Status saat ini: 227 dari 227 judul Subbab E di ketiga buku berawalan `Kasus batas:`
(B01 120, B03 85, B02 22; saya periksa langsung) — jadi Q8f lulus, tetapi Q8g untuk
Bab 17 Buku 03 dan Bab 22 Buku 02 berstatus **BELUM DIPERIKSA**, bukan lulus. Amar:
A-12 (sidecar topik + pemeriksaan cakupan). Saya menolak menetapkan ambang baru sepihak;
sumber normatif daftar 17 kelompok topik tetap `PANDUAN_PEMBAGUNAN_BLUEPRINT.md`.

### T2-3 · TATA-USAHA · `cek_sendiri.py` tidak membaca field `catatan` (tuduhan §10 **DITERIMA**, dampak nol)
Bukti: `grep -n "catatan" cek_sendiri.py` hanya menghasilkan baris 225 (kata "catatan"
sebagai nama tingkat temuan). Populasi yang tak teriksa: 246 field `catatan`
(B01 24 bab + 120 subbab = 144; B03 17 + 85 = 102). Saya periksa sendiri dengan pengukuran
mandiri: 0 field < 60 karakter, 0 fragmen terlarang (`…`, `...`, `$`, `\`, `](`), 0 CJK,
0 angka desimal bertitik, 0 swa-rujuk ke babnya sendiri, 0 rujukan maju
(`Bab M buku ini` dengan `M > bab sendiri`) sehingga tidak ada penyelundupan kuota R1;
keunikan Catatan sudah ditegakkan `validate.py` baris 208/221 dan lulus (0 temuan pada
`gabung_123.json`). Amar: A-12 memasukkan `catatan` ke periksa universal tersebut —
**tanpa** memperluas Q8i ke `catatan` (keputusan sadar: Q8i adalah aturan `Keterkaitan`;
meneruskannya ke Catatan akan menciptakan ambang baru, dan itu ranah Operator).

### T2-4 · LULUS · sampel acak 10 % Buku 03 saya periksa ulang seluruhnya
`SAMPEL_ACAK_RONDE3.md`: populasi 850 field, benih `20261018`, terpilih 85 =
`round(850 × 10/100)`, pengulangan `python3 buat_sampel_acak.py 3 20261018`. Pengukuran
saya atas 85 entri ternormalisasi: 85/85 jumlah karakter pada judul cocok dengan isi;
41 field memuat angka; 0 temuan mekanik; 128 klausul > 30 karakter, 0 duplikat internal.
Dari 12 field berangka yang saya buka nilainya, 11 benar dan 1 salah alamat (T1-2).

### T2-5 · STRUKTURAL · lingkup sampel lebih sempit dari lingkup ronde
Populasi ronde = 2.050 field Brief (B01 1.200 + B03 850) ditambah 150 field Buku 02 yang
sudah terisi, dan 246 field Catatan; yang disampel hanya 85 field Buku 03. Amar A-11:
per buku, sampel `round(n_terisi × 10/100)` ke atas → B01 120 (`buat_sampel_acak.py 1
20261018`), B02 15 (`... 2 20261018`), B03 85 (sudah ada) = 220 field = 10,0 % dari 2.050
Brief; **seluruh Catatan bab** (24 + 17 + 22 = 63 field) diperiksa tuntas tanpa sampling
karena jumlahnya kecil dan pintu masuknya baru; Catatan subbab ikut dalam sampel biasa.
Ini menutup celah yang justru memproduksi T1-2: rujukan salah alamat hanya terlihat lewat
mata, jadi mata harus dibagi rata ke tiga buku.

### T2-6 · positif
Tidak ada satu pun temuan Q8a–Q8k pada 850 field Buku 03 selain T2-1, dan tidak ada pada
150 field Buku 02. Ambang Q8 tidak saya longgarkan dan tidak saya minta dilonggarkan.

---

## Bagian 3 — Lensa 3: R1, R2, R3, R4, Q12

### T3-1 · LULUS · R1 Buku 03 dan kuota per bab
`periksa_indeks_b03.py --brief . --b1 ./calc_b1.json` → HASIL: BERSIH. Tabel butir 7
(indeks | field | total | tersedia): 1|1|1|2|1 · 2|1|1|2|1 · 3|1|1|2|1 · 4|1|1|2|1 ·
5|0|2|2|1 · 6|1|1|2|1 · 7|0|2|2|1 · 8|1|0|1|2 · 9|1|0|1|2 · 10|0|0|0|3 · 11|1|0|1|2 ·
12|0|0|0|3 · 13|1|0|1|2 · 14–17|0|0|0|3. Maksimum per bab 2 dari 3. Butir 3 (larangan
bentuk), 4 (validate), 5 (Q8f), 6 (Q8h, pembanding 2.323 kalimat dari `calc_b1.json`)
semua 0. Rujukan maju selalu bersama `didefinisikan pada` ditegakkan `cek_sendiri.py`
(kelas `R1 rujukan maju tanpa frasa 'didefinisikan pada'`) dan 0 temuan di B03 → T-4 utuh.
Perhatikan: tabel ini **mencatat 2 untuk Bab 5** karena A-6 sudah berjalan; setelah T2-1
dijalankan (penghapusan `Subbab A di bab ini`) angkanya tetap 2, karena rujukan subbab
tidak dihitung. Artinya suntingan T2-1 aman terhadap R1 — itu yang saya cek lebih dulu.

### T3-2 · MEMBLOKIR (buku lama) · R1 Buku 01 dan klaim "nol"
`cek_sendiri.py calc_b1.json 1` → `403 temuan, 48 memblokir`, perincian:
`R1 rujukan internal maju melebihi tiga per bab` 5 bab (B1/1 = 6 rujukan maju, B1/2 = 4,
B1/8 = 4, B1/11 = 5, B1/14 = 4) dan `R1 rujukan maju tanpa frasa 'didefinisikan pada'` 43.
Angka ini cocok **persis** dengan yang dicetak `daftar_tunggu_kluster1.md`. Karena itu saya
tolak pernyataan apa pun bahwa "buku lama T nol" pada `e218354`; dan karena D-12
(non-retroaktivitas) berlaku, 48 butir itu tetap di daftar tunggu, bukan pelanggaran ronde
ini. Kewajibannya hanya satu: surat dan ledger tidak boleh bertentangan (T1-6).

### T3-3 · LULUS · R2, R3, R4
`validate` `calc_b1.json` = `0 ERROR / 0 WARN / 125 INFO`; `calc_b3.json` =
`0 / 0 / 153`. Tidak ada rujukan Bab ke luar rentang (`periksa_indeks_b03.py` butir 8:
"seluruh rujukan Buku NN Bab M menunjuk dalam rentang penetapan Kluster 1"). R4 (tidak ada
rujukan Bab menggantung di indeks B03) lulus; `Buku NN` tanpa bab tidak melanggar Q12 dan
sudah saya tetapkan begitu di `AMAR_AUDITOR_B03_RONDE1.md` baris 61 (butir 3.5).

### T3-4 · STRUKTURAL · ledger rujukan silang belum ada, dan ukurannya besar
Pemindaian saya atas `calc_b1.json` dan `calc_b3.json`: **423** rujukan `Buku NN Bab M`
ke buku lain (B03 → 208, B01 → 215). Yang menuju buku **berindeks** (hanya Buku 01 dan
Buku 03): 171 → B03→B01 130 (bab 1–23), B1→B03 41 (bab 1,2,3,4,5,8,9,10). Sisanya
**252 rujukan (59,6 % = 252/423) menyebut nomor bab yang tidak dapat diverifikasi siapa
pun**. Per sasaran: Buku 35 = 48 (bab 1–5), Buku 06 = 46 (2–8), Buku 04 = 46 (1–7),
Buku 02 = 25 (1,2,3,5,6,12,13,17), Buku 07 = 19, Buku 20 = 11, Buku 26 = 11,
Buku 11 = 10, Buku 13 = 8, Buku 30 = 5, Buku 36 = 4, Buku 09 = 3, Buku 15 = 2,
Buku 31 = 2, Buku 05 = 9, Buku 08/10/18 = 1 masing-masing.
Dua contoh konkret yang menyentuh putusan saya sendiri: `B3/15E [Asumsi dan batas]` dan
`B3/16B [Asumsi dan batas]` menyebut `Buku 35 Bab 4` dan `Buku 35 Bab 3`, sementara indeks
B03 (saya) hanya menetapkan `Buku 35 Bab 1 sampai Bab 3` untuk aksioma lapangan,
konstruksi bilangan real, dan sifat kelengkapan; `B1` memakai `Buku 35 Bab 1` dan
`Buku 35 Bab 5`. Angka bab 4 dan 5 itu tidak lahir dari penetapan mana pun.
Amar: **A-13** `LEDGER_RUJUKAN_LINTAS_BUKU.md` (dibangkitkan `bangun_ledger_rujukan.py`;
one row per rujukan: perujuk `Bb/L [label]`, sasaran, nomor bab asserted, padan bentuk,
status `TERVERIFIKASI | DI LUAR PENETAPAN | TAK TERVERIFIKASI`) + gerbang: rujukan ke buku
tanpa indeks tidak boleh menyebut nomor bab kalau tidak terdaftar dan tidak didukung
penetapan Auditor; dua rujukan telanjang (`Buku 15` pada 4C, `Buku 29` pada 4B) wajib
masuk berkas yang sama. Auditor ikut mendaftarkan miliknya (baris indeks `Buku 35 Bab 1
sampai Bab 3`, `Buku 06 Bab 6 sampai Bab 8`) supaya ledger itu mengikat dua arah.

### T3-5 · K-2 · kaidah padan deskriptor
Rujukan `Buku NN Bab M` wajib mengulang kata kunci judul bab sasaran (mis. "…derajat dan
koefisien utama … Buku 01 Bab 5" ↔ judul "Struktur polinomial, pembagian, dan teorema
sisa"). Penegak yang saya sarankan: `cek_field_b03.py` menambah kelas `K2 padan deskrip-
tor` yang **mencetak daftar** (bukan menilai benar/salah), satu baris per rujukan, agar
Auditor menilai per butir. Saya eksplisit **melarang** penggunaan ambang tumpang-tindih
leksikal seperti yang saya coba hari ini (0 dari 105 tersaring; ia melewatkan T1-2), dan
melarang menutup kelas ini dengan `validate` 0/0.

Adjudikasi 3.3 (tuduhan bahwa amar saya "merusak rujukan R3 yang sah") ada di Bagian 8:
saya tolak, dengan bukti kode dan berkas.

---

## Bagian 4 — Lensa 4: angka, acuan, keterulangan

### T4-1 · LULUS · acuan Buku 03 dibangkitkan ulang dan cocok
`python3 bangun_acuan.py` → `bab=17 subbab=85 kejadian_angka=2408 nilai_berbeda=228
kandidat_uji=10`, `rincian jenis: {'dua sisi': 1, 'kebalikan': 1, 'kiri': 4, 'kanan': 4}`,
`angka_acuan_b03.md ditulis: 2987 baris`, `kandidat_angka_b03.json ditulis: 10 ruas`.
Angka surat §7 cocok semua (saya tidak memakai surat sebagai dasar).
`python3 rehitung_b03.py` → 85 subbab, 2.408 kejadian, 10 ruas ditemukan pengekstrak,
10 lolos, 0 meleset, 0 tak dapat diputuskan, 0 desimal titik, 0 CJK, 0 fragmen terlarang,
PUTUSAN: BERSIH.

### T4-2 · MATERIAL (cakupan) · 10 dari 2.408: metrik itu mengukur pengekstrak, bukan isi
Rasio yang mereka cetak sendiri: "Cakupan: 10 pernyataan dari 2408 kejadian angka" =
0,41 %. Lingkup amar 4.1 saya adalah label `Contoh penerapan` + `Persamaan atau metode`:
dengan regex `-?\d+(?:[.,]\d+)?` atas 850 field B03, kejadiannya 1.645 (per bab:
1:127, 2:126, 3:107, 4:168, 5:164, 6:107, 7:109, 8:88, 9:78, 10:61, 11:69, 12:57, 13:55,
14:88, 15:81, 16:83, 17:77), nilai berbeda 212, dan 75 dari 85 field `Contoh penerapan`
memuat klausa hasil (`memberi|menghasilkan|sehingga`). Jadi populasinya jauh lebih besar
dari 10, dan perumusan "setiap token bilangan wajib muncul di rehitung" tidak dapat
dipenuhi mesin generik mana pun. Konsekuensi nyata: galat aritmetika **tidak** akan
tertangkap oleh sana; ia tertangkap oleh mata Auditor (T1-2) dan oleh `uji_trig_b07.py`.
**Amar 4.1 saya amandemen** (Bagian 9 butir K-4) menjadi aturan berbasis ledger:
- **A-8**: `bangun_acuan.py` menambah keluaran `klausa_hasil_b03.json` — satu catatan per
  klausa hasil (ekspresi, nilai yang diklaim, lokasi `Bb/L [label]`); ekstraksi murni
  struktural, tidak memerlukan matematika.
- **A-9**: `rehitung_b03.py` wajib menguji **setiap** catatan; yang tidak dapat dinilai
  dinomori `PERLU_EKSPRESI`, tidak boleh hilang. Gerbang: `teruji ≥ 25 pernyataan per bab`
  untuk bab komputasional (Bab 1–9), dan `0 meleset`; bab konseptual boleh di bawah itu
  dengan alasan satu baris per bab di berkas yang sama. Pola yang terbukti menghasilkan
  kepadatan: `uji_trig_b07.py` (29 angka + 14 identitas pada satu bab) → wajib
  digeneralisasi menjadi `uji_bab_b03.py --bab N` dan dijalankan 17 kali.
- **A-9b**: field `B3/2E [Contoh penerapan]` wajib menyebutkan batas seragam, bukan hanya
  saksi: `untuk setiap x dengan |x−2| < 0,002 selisihnya < 4δ+δ² = 0,008004 < 0,01`, dan
  saksi `x = 2,00195` (di dalam selang, `|x−2| = 0,00195`) diberi label "saksi dekat
  ujung", karena supremum `0,008004` tidak tercapai. Contoh numerik kedua tetap ada →
  Q8d tidak terganggu.

### T4-3 · LULUS · S-3 keterulangan dan kesetiaan render
`run` dijalankan dua kali per buku di salinan luar repo: `Blueprint Buku 01.md`
`dcee2d7e1f15ae9f…` pada kedua jalur dan sama dengan berkas commit; `Blueprint Buku 03.md`
`da9370936f0bdfa2…` pada kedua jalur dan sama dengan berkas commit. Keluaran run:
`Peringatan (WARN): 0; INFO (rujukan belum dapat diverifikasi): 125` (B01) dan `153`
(B03). Jadi `render(spec)` = berkas target, deterministik, dan target tidak disunting
tangan. `ukur_status_katalog.py`: B01 24 bab / 120 subbab / 1.200 field, Catatan 24/120;
B03 17 / 85 / 850, Catatan 17/85; B02 target 0 bab, spec 150/1.100, Catatan 0/22 dan
0/110; total dibangun 63 bab / 315 subbab / 2.200 field terhadap target 41 / 205 / 2.050;
36 berkas target 0 ERROR, 34 WARN, 278 INFO; `Aljabar.md` 24 buku / 360 bab / 1.802
subbab / 18.020 field, sha `e88bcd307274632d…`; `Calculus.md` sudah dihapus. Tabel §1
surat mereka cocok dengan semua ini.
Buku 02 tidak dapat di-render (950 ERROR pada spec) → S-3 untuk B02 **terbuka oleh
rancangan**, bukan cacat.

### T4-4 · LULUS · provenance spec Buku 03 dan Buku 02
- B03: rantai **lima** langkah `bangun_spec_b03.py; suntik.py; bangun_catatan_bab.py;
  bangun_catatan_subbab.py; suntik.py` menghasilkan `calc_b3.json` 298.614 B, sha
  `7587664b9e2aa84c875c334b…` — **identik byte dengan yang di-commit**. Empat langkah saja
  menghasilkan 253.325 B (17/17 bab berbeda pada isi `catatan`), dan itu sebabnya urutan
  wajib ditulis. `MANIFES_ARTEFAK.md` baris 294 hanya menyebut dua langkah; baris 246 milik
  `bangun_catatan_subbab.py` sendiri yang mengingatkan langkah kelima. Amar A-15: catat
  urutan penuh di MANIFES + `git diff --exit-code` atas `calc_b3.json` sebagai gerbang.
- B02: `bangun_spec_b02.py` saja menulis `calc_b2.json` 81.712 B, bukan 121.360 B yang
  di-commit; 150 field diisi `suntik_b02.py` (MANIFES baris 290 sudah menyatakan ini).
  Skrip bangun mencetak `sha256 blok indeks : 2590c6e27e14a03eba4e667d33eb5a5a1960e60a
  992cf51010aaebd36cc886e4`, `baris isi 231 (25212 karakter)`, `bab 22`, `subbab 110`,
  `field Brief 1100`, `topik Subbab E unik: 22`. Saya hitung ulang blok itu dari berkas
  indeks: **cocok** (231 baris non-kosong, 25.212 karakter, sha sama).

---

## Bagian 5 — Lensa 5: keunikan di empat kolam

Keempat kolam dan hasil:

| Kolam | Isi | Uji | Hasil |
| --- | --- | --- | --- |
| 1 | B01 1.200 field | `validate calc_b1.json` | 0 ERROR / 0 WARN / 125 INFO |
| 2 | B03 850 field | `validate calc_b3.json` | 0 / 0 / 153 |
| 3 | B02 150 field terisi | `cek_field_b02.py` | 252 klausul vs 3.705 pembanding, 0 temuan |
| 4 | `gabung_123.json` 2.200 field | `validate` | 950 / 132 / 127, **0** butir duplikat atau tidak-unik |

Butir kunci kolam 4: 950 ERROR seluruhnya "field kosong" milik Buku 02 (Bab 4–22), dan
penghitung saya atas kata `duplikat|tidak unik` pada keluaran `gabung_123.json` =
**0**. Artinya uji keunikan lintas buku (kalimat Brief identik antar buku, `Catatan bab`
24+17, `Catatan subbab` 120+85) **lulus pada gabungan tiga buku**, termasuk pasangan yang
paling mungkin bertabrakan (B01 Bab 21 vs B03 Bab 5 sama-sama soal pembatalan faktor dan
titik lubang). Teks `B3/5E` saya bandingkan dengan `B1/21`: tidak ada kalimat > 30
karakter yang sama. `cek_field_b03.py` memberi 0 tabrakan Q8h pada 1.331 klausul terhadap
2.249 klausul B01. 132 WARN `gabung_123.json` = Catatan kosong Buku 02 sesuai putusan
Operator `kosong_dulu` → bukan cacat, jangan dihitung sebagai temuan.
Satu peringatan (T1-5): `gabung_13.json` usang; `gabung_123.json` harus dibangun ulang
oleh `suntik_b02.py` pada ronde yang sama sebelum kolam 4 dianggap sah.

---

## Bagian 6 — Lensa 6: kesetiaan indeks, struktur, dan pengesahan Buku 02

### T6-1 · LULUS · indeks B03 → spec → render tidak menyimpang
Blok kanonik `INDEKS_B03_PENETAPAN_ULANG_2.md` = 181 baris, 24.198 karakter, sha
`3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30`; berkas penuh sha
`65791e8400c78fd1…`. Salinan di folder Eksekutor **identik** (saya bandingkan sha berkas
per blob). Struktur tercetak: 10 label META, 17 `BAB`, JUDUL/FOKUS/CAPAIAN/BATAS 17/17,
subbab A–E 5 per bab; penanda `[F]` Bab 1–6 dan `[B]` Bab 7–17 sesuai penetapan;
Bab 16 = EVT dan kekontinuan seragam, Bab 17 = sintesis — tidak ada bab yang tertukar
dengan penetapan ulang.

### T6-2 · LULUS · kepatuhan layout 2026-10-16 pada tiga berkas target
`Catatan` ada di `validate.py` baris 208 (bab) dan 221 (subbab), plus pemeriksaan
rujukan di Catatan bab (baris 98) dan Catatan subbab (baris 120); `rules.py` memuat
`CATATAN_LABEL = "Catatan"`, `MIN_BAB_PER_BUKU = 15`, `MIN_SUBBAB_PER_BAB = 5`, dan
`MIN_BUKU_PER_FILE` **dihapus**. Terpenuhi: B01 24/120 dan B03 17/85 Catatan terisi
(`ukur_status_katalog.py`), 0 ERROR. `Aljabar.md` tidak tersentuh (sha `e88bcd30…`,
24 buku / 360 bab / 1.802 subbab / 18.020 field) — dan memang tidak boleh disunting.

### T6-3 · PENGESAHAN STRUKTUR BUKU 02: **DITERIMA BERSYARAT**
Dasar: `INDEKS_B02_RANCANGAN_EKSEKUTOR.md` (344 baris; blok kanonik 231 baris /
25.212 karakter / sha `2590c6e2…`, dihitung ulang dan cocok; penanda `MENUNGGU PENGESAHAN
AUDITOR` ada di judul). Yang saya periksa dan lulus: 22 bab ≥ lantai 15; 110 subbab
= 22 × 5; 1.100 field; topik Subbab E 22/22 unik dan seluruhnya berawalan `Kasus batas:`
(daftar lengkap saya baca; misal Bab 22 = "Kasus batas: grafik yang seluruh transformasinya
saling meniadakan"); **delapan bab terkunci lengkap** — himpunan nomor bab yang benar-benar
dirujuk B01+B03 = {1,2,3,5,6,12,13,17} dari 25 rujukan, sama persis dengan tabel §2
mereka; dan tiga bab yang sudah ditulis benar-benar memuat topik yang diwajibkan
perujuknya (kata kunci wajib `kurva bidang|pemetaan`, `kalibrasi`, `range` semuanya ada di
`Capaian` + judul subbab + field). Batas wilayah §3 tidak dilanggar (T1-3).
Struktur 19 bab bebas mereka **saya sahkan sebagai rancangan** (bukan sebagai teks final).

Syarat yang mengikat penutupan: (i) 19 bab berikutnya wajib lolos `cek_field_b02.py` dan
`validate` sebelum render; (ii) `bangun_spec_b02.py` lalu `suntik_b02.py` wajib dijalankan
berurutan dan sha `calc_b2.json` + `gabung_123.json` dicatat pada ronde yang sama;
(iii) penanda `MENUNGGU PENGESAHAN AUDITOR` di berkas indeks wajib diganti
`DISAHKAN AUDITOR 2026-10-17 (bersyarat)` **hanya** setelah (i)–(ii) — dan karena berkas
itu milik Eksekutor, suntingannya tugas Eksekutor, bukan Auditor.

### T6-4 · STRUKTURAL · pengesahan tidak ditegakkan mesin mana pun
`bangun_spec_b02.py` memuat `PENANDA_TUNDA` (baris 43) tetapi tetap menulis
`calc_b2.json` dan hanya mencetak banner (baris 203): spec buku yang belum disahkan dapat
langsung di-`run`. Saat ini yang menghalangi hanyalah kebetulan 950 ERROR "label kosong"
— begitu 19 bab diisi, `run` akan menulis berkas target tanpa satu pun pemeriksaan bahwa
strukturnya sudah disahkan. Amar: **A-16** `bangun_spec_b02.py` wajib berhenti dengan
`exit != 0` selama penanda tunda ada (atau menulis ke `calc_b2.json.TUNDA`), dan
`INDEKS_B02_RANCANGAN_EKSEKUTOR.md` wajib menaiki status hanya lewat suntingan yang
tercatat.

### T6-5 · deviasi struktur Buku 02 — saya laporkan terbuka, bukan saya sembunyikan
Enam lensa ini berasal dari putusan Operator `enam_arsip`, yang menyimpang dari
`PANDUAN_PEMBAGUNAN_BLUEPRINT.md` Bagian 8.E.3 baris 823; dan struktur Buku 02 adalah
rancangan Eksekutor **tanpa indeks Auditor**, atas perintah tegas Operator ronde 11.
Konsekuensi yang saya catat sebagai milik Auditor, bukan Eksekutor: (a) tidak ada blok
indeks Auditor yang menjadi rujukan tertinggi untuk B02, jadi sahkan saya di T6-3 adalah
pengesahan pertama (dan karena itu bisa dibatalkan Operator); (b) `periksa_indeks_b03.py`
tidak dapat dipakai untuk B02 karena ia terikat bentuk indeks Auditor → untuk B02 hanya
`cek_field_b02.py` + `validate` yang bekerja (itu sebabnya T2-1 style tabrakan aturan
baru muncul di B03, bukan di B02); (c) bila Operator ingin mengembalikan urutan normal,
yang harus ditulis lebih dulu adalah indeks Auditor untuk B02, bukan suntingan Eksekutor.

### T6-6 · koreksi pada berkas Auditor sendiri
`JUMLAH_BAB_36_BUKU.md` baris 1 masih menyebut `Calculus.md` sebagai sumber, padahal
berkas itu dihapus di `686ed59`; dan berkas itu tidak memuat **judul** buku, sehingga
tidak ada registri yang membuat `Buku 04 sampai Buku 07` (T1-1) atau `Buku 35 Bab 4`
(T3-4) dapat diuji "benar buku atau salah buku". Saya tidak akan mengarang judul 36 buku.
Tindakan saya sendiri, tercatat di sini: saya akan mengirim (1) ralat baris sumber ke
`git show 0f09831:PANDUAN_.../Calculus.md` sebagai asal-usul, dan (2)
`DAFTAR_JUDUL_BUKU_KLUSTER1.md` **hanya** untuk buku yang judulnya benar-benar ada di
repo (Buku 01, 02, 03 dari `calc_b1/b2/b3.json`) dengan kolom `TIDAK TERDAFTAR` untuk
selebihnya, supaya "tidak ada registri" menjadi fakta yang terlihat, bukan kekosongan
yang disamarkan.

---

## Bagian 7 — Penegakan perkakas dan panduan (lensa lintas-6)

### T7-1 · MATERIAL · suite uji TOLS MERAH
`python3 -m unittest discover -s tests` di `PANDUAN_PEMBAGUNAN_BLUEPRINT/TOLS_BAGUN_BLUEPRINT`
→ `Ran 34 tests … FAILED (failures=8, errors=2)`. Nama yang gagal:
`test_real_repo_books_that_are_canonical_roundtrip` (`[1..24] != []`),
`test_rules_constants_match_guide` (ERROR: `MIN_BUKU_PER_FILE` tidak ada lagi),
`test_synthetic_book_roundtrip_is_identical` (ERROR), `test_insert_keeps_numeric_order`,
`test_legacy_errors_do_not_block_new_book`, `test_new_file_requires_file_title`
(`0 != 2`), `test_parse_error_points_to_line`, `test_duplicate_batas_bab_rejected`,
`test_file_check_flags_noncanonical_and_reports_warn`, `test_fokus_equal_capaian_rejected`.
Selama suite merah, **tidak ada satu pun** hasil `validate`/`run` yang boleh dipakai untuk
menyatakan buku layak: yang hijau bisa berarti peralatannya yang berubah, bukan bukunya.

### T7-2 · MATERIAL · penarikan penegakan di sisi TOLS tanpa putusan Operator
`git diff --stat b2b7a32:<TOLS> origin/ex4:<TOLS>` = 400 insertions / 229 deletions pada
`model`, `parse`, `pipeline`, `render`, `rules`, `validate`, `tests/test_roundtrip.py`.
Di dalamnya: `MIN_BUKU_PER_FILE` dihapus; pemeriksaan identitas dan keunikan per berkas
untuk `Fokus`/`Capaian`/`Batas bab` tidak ada lagi di `validate.py` (grep atas nama-nama
label itu pada jalur pemeriksaan nihil); sedangkan `validate.py` baris 81–82 tetap
menegakkan lantai bab 15 dan baris 208/221 keunikan Catatan. Ini pelonggaran penegakan di
sisi perkakas — area yang D.8/T-4 larang saya longgarkan dan yang tidak bisa saya setujui
diam-diam. Amar: kembalikan pemeriksaan identitas/keunikan `Fokus`/`Capaian`/`Batas bab`
**atau** ajukan pencabutannya sebagai keputusan Operator tertulis (Bagian 11 P-2).
Versi paket masih `1.0.7` (`__init__.py`) meskipun 400+/229− → **Amar A-17**: naikkan ke
`1.1.0` + `CATATAN_PERUBAHAN.md`, karena `MANIFES_ARTEFAK.md` dan `ukur_status_katalog.py`
mengutip perkakas tanpa pembeda versi.

### T7-3 · STRUKTURAL · panduan bertentangan dengan dirinya sendiri
`PANDUAN_PEMBAGUNAN_BLUEPRINT.md`: baris 153 mencabut Pasal 5, tetapi baris 163–184,
210, 947, dan 1076 masih mewajibkan "minimal 12 buku per file"; `rules.py` sudah tidak
menegakkannya; `test_rules_constants_match_guide` masih mengharapkan `12`. Tiga sumber
(panduan, kode, uji) saling bertentangan → hanya Operator yang memutuskan (P-2).
Selama belum diputuskan, Eksekutor **tidak** boleh menjadikan salah satu pihak sebagai
alasan penolakan temuan.

### T7-4 · STRUKTURAL · uji roundtrip katalog lama tidak mungkin lulus lagi
`tests/test_roundtrip.py::test_real_repo_books_that_are_canonical_roundtrip` menuntut
`Aljabar.md` buku 1–24 roundtrip identik. `render_book` kini menyisipkan paragraf
`**Catatan:**` sedangkan `Aljabar.md` dilindungi dari suntingan → kegagalan itu adalah
konsekuensi logis layout baru, bukan kerusakan katalog. Amar: kecualikan berkas katalog
terkunci secara **tertulis** di uji (mis. `skipUnless` dengan alasan + nomor putusan
Operator), jangan menyunting `Aljabar.md`, jangan pula membuat uji itu selalu hijau tanpa
syarat.

---

## Bagian 8 — Adjudikasi enam tuduhan cacat atas amar Auditor (`INSTRUKSI_..._B01_B02_B03.md` §10)

| Tuduhan | Bukti yang saya kumpulkan | Putusan |
| --- | --- | --- |
| 3.3 merusak rujukan R3 yang sah (6B) | `B6B [Keterkaitan]` kini berbunyi "…suku, koefisien, dan derajat polinomial … `Buku 01 Bab 5`", dan `calc_b1.json` Bab 5 = "Struktur polinomial, pembagian, dan teorema sisa" ✓ cocok dengan deskriptor; alamat lama `Buku 01 Bab 6` = "Faktorisasi lanjut dan akar kompleks konjugat" ✗. Q8i 6B = 1 internal + 1 keluar ✓. `Bab 20` ("Perilaku grafik: akar, multiplisitas, dan ujung kurva") adalah pemilik untuk **perilaku ujung**, bukan untuk "suku, koefisien, derajat" — ia baru benar bila deskriptornya diubah, dan itu tidak diminta siapa pun | **DITOLAK**. Konsekuensi: K-2 (padan deskriptor) dijadikan kaidah, supaya debat "bab mana yang memiliki" dapat diputus dari teks |
| 2.6 salah lokasi (`Trigonometri buku 04 sampai 07` ada di 6C, bukan 5D) | `git grep` pada `e218354`: frasa berada di `Blueprint Buku 03.md` baris 568 = `Asumsi dan batas` milik **6C**; `5D [Keterkaitan]` justru memuat penggantian yang saya perintahkan | **DITERIMA** untuk lokasi; hasil suntingan 5D tetap benar. Frasa di 6C kini menjadi temuan baru saya (T1-1) |
| N-1 slip `Q(0,99)` | Amar saya menulis `Q(0,99) = 2,99/(−4,01)`; penyebut yang benar `−2,01`. Nilai `−1,487562` pada amar saya **benar** (`2,99/2,01`), dan `−4,01` memang penyebut untuk `Q(−1,01)` | **DITERIMA** sebagai salah salin di amar saya; tidak ada field yang terdampak (kelima nilai 5E terverifikasi) |
| 1.2(d) galat `0,0078038` | Amar saya mencetak `0,0078003`; dengan `Decimal`: `2,00195² = 4,0078038025`, selisih `0,0078038025` → field Eksekutor **benar**, amar saya yang salah. Amar saya juga menulis "supremum `2δ`"; yang benar `4δ+δ² = 0,008004` (`δ = 0,002`), simpulan "δ = 0,002 memenuhi" tetap sah | **DITERIMA** dua selip di amar saya. Catatan balik (T1-6): surat §10 menyatakan saksi "dipertahankan apa adanya" padahal berkas sudah memakai `2,00195` — berkas menang |
| 1.2(f) merantai yang tak pernah ditulis | `git log -S"x²+4 ≤ 13" origin/ex4` → commit `839d48b` ("Terapkan amar Auditor ronde Buku 03 Bab 1-6 pada 300 field") mengubah jumlah kemunculan rantai itu: rantai **pernah ada** dan **dihapus saat amar saya diterapkan**. Teks 4B kini persis jalur yang saya prescribed (`1 < x < 3 ⟹ 1 < x² < 9 ⟹ −4 < x²−4 < 5 ⟹ |x²−4| < 5`) | **DITOLAK**. Yang mereka baca adalah berkas pasca-perbaikan. Butir 1.2(f) saya nyatakan **selesai dan terverifikasi**, bukan cacat |
| 3.1 konflik dengan frasa wajibnya sendiri | `cek_field_b03.py` baris 152–161 menghitung Q8i **hanya** pada `Keterkaitan`; `periksa_indeks_b03.py` memisahkan kolom `indeks` vs `field`; `AMAR_AUDITOR_B03_RONDE1.md` baris 57 memang memisahkan rujukan tingkat `Batas bab` dari hitungan R1 | **DITOLAK** sebagai konflik: kedua clauses komplementer. Yang benar: rumusan saya kabur, jadi saya terbitkan **K-1** dan **K-3** (Bagian 10) agar tidak perlu diperdebatkan lagi |

## Bagian 9 — Koreksi atas Amar Auditor (dua arah, Bagian 6.3)

K-4 · Ralat yang saya akui, wajib dibaca bersama `AMAR_AUDITOR_B03_RONDE1.md`:
1. butir 2.6 — lokasi `6C`, bukan `5D` (T6/Bagian 8).
2. butir N-1 — penyebut `Q(0,99)` = `−2,01`; nilai akhir benar.
3. butir 1.2(d) — galat yang benar `0,0078038025`; batas seragam `4δ+δ² = 0,008004`, bukan `2δ`.
4. butir 1.2(d) sebagai amar — angka saksi di field mereka benar; amar saya yang salah kutip.
5. butir 3.3 — kalimat bukti yang mengutip `Aljabar.md` Bab 6 tidak relevan untuk repo ini;
   simpulannya tetap benar dan kini berdiri sendiri di atas `calc_b1.json`.
6. **Amandemen amar 4.1**: "setiap token bilangan di `Contoh penerapan` wajib muncul di
   `rehitung_b03.py`" → "setiap **klausa hasil** wajib tercatat di `klausa_hasil_b03.json`
   dan direhitung" (A-8/A-9). Alasan: rumusan token tidak tercapai mesin dan menghasilkan
   metrik 10/2.408 yang mengukur pengekstrak (T4-2).
7. `INDEKS_B03_PENETAPAN_ULANG_2.md` baris 43 dan `JUMLAH_BAB_36_BUKU.md` baris 1 memuat
   rujukan yang harus saya perbaiki sendiri (T1-1 asal-usul, T6-6). Saya **tidak**
   mengubah blok kanonik 181 baris yang sudah menjadi acuan sha; perubahan saya letakkan
   sebagai addendum + berkas ralat baru, dan sha blok lama saya nyatakan tetap sebagai
   acuan historis `e218354`.

## Bagian 10 — Amar untuk Eksekutor (urutan eksekusi wajib)

| Amar | Isi | Perintah / gerbang |
| --- | --- | --- |
| A-6 (putusan) | hapus klausa `Subbab A di bab ini` dari `Keterkaitan` 5D; `Buku 01 Bab 16` + `Bab 7 buku ini` tetap | sunting `b03_brief_04_06.py`; rantai 5 langkah; `cek_field_b03.py` wajib `0 temuan`; `periksa_indeks_b03.py` wajib BERSIH |
| A-8 | `klausa_hasil_b03.json` dari `bangun_acuan.py` (satu catatan per klausa hasil, label `Contoh penerapan`, `Persamaan atau metode`, `Kesalahan umum`) | `python3 bangun_acuan.py` → jumlah catatan wajib ≈ 75 field B03 + padanannya di B01; jangan saring dengan kata kunci |
| A-9 | `rehitung_b03.py` menguji semua catatan; `PERLU_EKSPRESI` eksplisit; `uji_bab_b03.py --bab N` hasil generalisasi `uji_trig_b07.py` | gerbang: `≥ 25 pernyataan teruji per bab komputasional`, `0 meleset`; `0` butir hilang tanpa label |
| A-9b | `B3/2E [Contoh penerapan]` + `[Persamaan atau metode]` memuat batas seragam `4δ+δ² = 0,008004 < 0,01`; saksi diberi label "saksi dekat ujung" | panjang field tetap ≥ 60; Q8d dua contoh tetap ada |
| A-11 | sampel 10 % per buku + seluruh `Catatan bab` | `python3 buat_sampel_acak.py 1 20261018` (120), `... 2 20261018` (15), `... 3 20261018` (85); simpan ketiga berkasnya dan sebut sha-nya di MANIFES |
| A-12 | `cek_sendiri.py`: baca field `catatan` untuk 4 periksa universal (panjang, fragmen/CJK/desimal, swa-rujuk, kuota R1); Q8g lewat sidecar `topik_sintesis_b0N.json` | **dilarang** menyentuh ambang Q8 dan Q8i; **dilarang** pelonggaran apa pun (`T-4`); uji baru wajib punya uji paket di `TOLS_BAGUN_BLUEPRINT/tests` |
| A-13 | `bangun_ledger_rujukan.py` → `LEDGER_RUJUKAN_LINTAS_BUKU.md`; 252 rujukan bernomor tak terverifikasi + 2 rujukan telanjang wajib terdaftar | gerbang: rujukan ke buku tanpa indeks = `nomor bab hanya bila tercatat`; ledger dicetak dari spec, bukan tangan |
| A-14 | `B3/15E [Keterkaitan]`: `Buku 01 Bab 21` → `Buku 01 Bab 4` | cek ulang `cek_field_b03.py` (tetap 0) + `periksa_indeks_b03.py` butir 8 (rentang) |
| A-15 | MANIFES & ledger tidak boleh memuat angka prosa basi; `gabung_*` dan `calc_b3.json` wajib `git diff --exit-code` sesudah rantai | catat sha keluaran rantai; hapus/panjang bagian basi `daftar_tunggu_kluster1.md` §Buku 03 (T1-4) |
| A-16 | `bangun_spec_b02.py` menolak menulis selama `MENUNGGU PENGESAHAN AUDITOR` ada (atau tulis `calc_b2.json.TUNDA`) | `exit != 0` + pesan yang menyebut T6-3 |
| A-17 | TOLS: `1.0.7` → `1.1.0` + `CATATAN_PERUBAHAN.md`; suite wajib hijau; pulihkan atau ajukan pencabutan periksa `Fokus`/`Capaian`/`Batas bab`; kecualikan `Aljabar.md` dari uji roundtrip secara tertulis | `python3 -m unittest discover -s tests` → `OK`; jangan menyentuh `Aljabar.md`, `suntik.py`, `suntik_b02.py` |

Kaidah pendamping (berlaku untuk seluruh Kluster 1): **K-1** Q8i tepat 2 di `Keterkaitan`
hanya; menambah = wajib mengganti. **K-2** rujukan lintas buku wajib mengulang kata kunci
judul bab sasaran; penegaknya daftar cetakan, bukan ambang. **K-3** rujukan maju tingkat
`Batas bab`/indeks tidak dihitung R1 (putusan §3.1), dan rujukan subbab
(`Subbab X di bab ini`) tidak dihitung `RUJUK_MAJU`; yang dihitung adalah `Bab M buku ini`
dan `Buku NN Bab M` di label Brief.

## Bagian 11 — Perkara yang harus diputus Operator (bukan wewenang Auditor atau Eksekutor)

- **P-1** · pemilik "pembuktian menyeluruh identitas trigonometri" (7 butir, T1-1):
  opsi A `Buku 01 Bab 15 sampai Bab 16` (terverifikasi di repo, 1 seri), opsi B tetap
  `Buku 04 sampai Buku 07` dengan status rujukan-pratinjam terdaftar di ledger. Butuh
  keputusan karena menyentuh penomoran lintas seri yang sudah pernah Operator kunci.
- **P-2** · Pasal 5 "minimal 12 buku per file": baris 153 mencabut, baris 163–184/210/947/1076
  masih mewajibkan, `rules.py` menghapus, uji masih mengharapkan 12 (T7-3). Butuh satu
  teks normatif.
- **P-3** · penghapusan pemeriksaan identitas/keunikan `Fokus`/`Capaian`/`Batas bab` dari
  `validate.py` (T7-2): dicabut sah, tetapi harus tertulis sebagai putusan + masuk versi
  perkakas; tanpa itu setiap ronde berikutnya bisa mengklaim "peralatan sudah berubah".
- **P-4** · status pengesahan struktur Buku 02: saya menerima **bersyarat** (T6-3). Bila
  Operator menghendaki indeks Auditor lebih dulu (urutan normal 8.E.3), perintah cukup
  dibalik dan saya tulis indeksnya; tidak ada suntingan Eksekutor yang diperlukan.
- **P-5 (info)** · `Calculus.md` dihapus (686ed59) tanpa pengganti → tidak ada registri
  judul 36 buku (T6-6). Butuh keputusan: pulihkan sebagai `DAFTAR_JUDUL_36_BUKU.md` di
  folder Auditor, atau nyatakan tak ada (maka semua rujukan lintas buku bernomor bab
  di luar Kluster 1 berstatus tak terverifikasi secara tetap).

## Bagian 12 — Yang tetap TUNDA dan keterbatasan audit

TUNDA resmi (teks aslinya tidak ada di repo; saya tidak mengarang): **Q-C**, **I-1**, **I-2**,
**I-3**, **I-4**, **D-13**. Untuk Amar ronde 1–7 tidak ada lagi yang hilang: seluruhnya
utuh di `AMAR_AUDITOR_B03_RONDE1.md` (114 baris) dan bisa dirujuk baris per baris.

Keterbatasan yang wajib dibaca bersama putusan apa pun di atas:
1. Audit ini pada arsip `e218354`, bukan pada worktree Eksekutor; bila `e218354` bukan
   HEAD cabang mereka, butir yang bergantung angka harus dijalankan ulang (Lampiran C).
2. Saya tidak menjalankan `run` untuk Buku 02 (950 ERROR menolak) → S-3 B02 belum dapat
   diuji siapa pun; itu bukan bukti kepatuhan maupun ketidakpatuhan.
3. `validate` 0/0/0 tidak saya pakai sebagai pengganti audit isi; dan `cek_field_*`/
   `cek_sendiri` tidak menegakkan Q8g (T2-2), jadi klaim "bab sintesis lengkap" tidak ada
   yang bisa saya benarkan hari ini.
4. Daftar 17 kelompok topik saya perlakukan sebagai norma panduan, bukan angka yang saya
   tetapkan sendiri; sidecar A-12 harus menyalinnya dari panduan, bukan dari laporan ini.
5. Pemeriksaan semantik rujukan lintas buku (K-2) saya lakukan dengan pembacaan 12 field
   sampel, bukan seluruh 423 butir; cakupan pembacaan manusia = 12/423 ≈ 2,8 %.
   Karena 1 dari 12 itu salah alamat, angka ini justru alasan A-11 dan K-2, bukan alasan
   untuk menyatakan "rujukan silang bersih".
6. `INSTRUKSI_AUDIT_6_LENSA_B01_B02_B03.md` — berkas perintah audit ini sendiri — 0 byte
   pada `44439f3` maupun `e218354` di cabang `arena/67ca756a…` yang dapat saya jangkau;
   isi §10 dan §11 yang saya kutip berasal dari salinan `/tmp/e4`, jadi kutipan nomor
   bagian bisa bergeser bila berkas itu dikirim ulang.

## Lampiran C — Perintah reproduksi (semua angka di laporan ini dari sini)

```
# arsip luar repo, jangan di worktree Eksekutor
git fetch --depth=60 origin arena/b937de1c-panduan-kerja-arena-agent:refs/remotes/origin/ex4
git archive origin/ex4 | tar -x -C /tmp/e4 && cd /tmp/e4
E=PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR
cd $E
python3 ukur_status_katalog.py
python3 -m unittest discover -s ../../TOLS_BAGUN_BLUEPRINT/tests        # 8F + 2E dari 34
(cd ../../TOLS_BAGUN_BLUEPRINT && for f in calc_b1 calc_b2 calc_b3 gabung_123; do \
   python3 -m blueprint_tools validate $E/$f.json; done)               # via $E juga sah
python3 -m unittest discover -s tests        # di TOLS_BAGUN_BLUEPRINT
python3 cek_field_b03.py ; python3 cek_field_b02.py
python3 cek_sendiri.py calc_b3.json 3 ; python3 cek_sendiri.py calc_b1.json 1
python3 cek_sendiri.py calc_b2.json 2
python3 periksa_indeks_b03.py --brief . --b1 ./calc_b1.json
python3 bangun_acuan.py ; python3 rehitung_b03.py ; python3 uji_trig_b07.py
python3 buat_sampel_acak.py 3 20261018
python3 bangun_spec_b02.py ; python3 bangun_spec_b03.py ; python3 suntik.py
python3 bangun_catatan_bab.py ; python3 bangun_catatan_subbab.py ; python3 suntik.py
git -C /home/user/PANDUAN_KERJA_ARENA_AGENT diff --stat b2b7a32:...(TOLS lama) origin/ex4:...(TOLS baru)
# keterulangan render: jalankan dua kali, lalu bandingkan sha256sum dengan berkas commit
python3 -m blueprint_tools run $E/calc_b1.json --target "<...>/Blueprint Buku 01.md"
python3 -m blueprint_tools run $E/calc_b3.json --target "<...>/Blueprint Buku 03.md"
sha256sum $E/daftar_tunggu_kluster1.md     # 54d0286502e5fbefa468af6eb5bb6c7f…
```

sha256 artefak acuan: `daftar_tunggu_kluster1.md` `54d0286502e5fbefa468af6eb5bb6c7f
8c5d03dc07ebebb499cdea0144d1f119` (129 baris); blok kanonik indeks B03
`3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30` (181 baris,
24.198 karakter); `INDEKS_B02_RANCANGAN_EKSEKUTOR.md` blok `2590c6e27e14a03eba4e667d33eb5a5a1960e60a992cf51010aaebd36cc886e4`
(231 baris, 25.212 karakter); render B01 `dcee2d7e1f15ae9f…`, B03 `da9370936f0bdfa2…`;
`calc_b3.json` hasil rantai `7587664b9e2aa84c…` (= commit); `gabung_13.json` hasil rantai
`bb2230f6f5851865…` (≠ commit `1ba9bbbd1dd9bad9…`).
