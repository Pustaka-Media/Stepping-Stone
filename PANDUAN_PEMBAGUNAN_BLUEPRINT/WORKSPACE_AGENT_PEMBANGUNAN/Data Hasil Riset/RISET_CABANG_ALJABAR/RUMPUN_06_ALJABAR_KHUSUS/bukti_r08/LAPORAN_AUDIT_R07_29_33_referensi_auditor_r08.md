# Laporan Audit Dua Lensa — Rumpun 06 Aljabar Khusus (Buku 29–33), Putaran R07

KRITIS: 0
TINGGI: 3
SEDANG: 4
RENDAH: 3

Snapshot yang diaudit : `1100d555657b3988b5fde0e9a150253d5bf1658f` (R07 Executor)
Snapshot pembanding   : `98916e31fca51c1ac65a6ed4c29106aeecd9f9ee` (R06 yang diaudit pada putaran sebelumnya)
Audit R06 (rujukan)   : `89f181b491975be554da8a1aab3c2231f0f96f0b`
Branch produk         : `arena/b05be8bf-panduan-kerja-arena-agent`
Branch audit          : `arena/c120a18b-panduan-kerja-arena-agent`
Baseline pembangunan  : `566f37591e9c1fab7e333119f3db7fc337e51127` (skeleton 29–33, **bukan** objek audit)
Cakupan               : 100 Bab / **505 Brief baru dibaca penuh 505/505** (B29 91, B30 96, B31 101, B32 106, B33 111),
                        tujuh label + `Catatan` Bab + `Catatan` Subbab + seluruh blok `Contoh & latihan` R06→R07.
Boundary              : 95 Brief Buku28 — byte-identik dengan baseline (`3619e762…`), **tidak diaudit** dan **tidak ditutup** laporan ini.

Ringkas satu kalimat: **R07 benar-benar memperbaiki mesin Brief — 6 dari 10 temuan R06 tertutup dan semua uji
mekanis lulus — tetapi perbaikan itu menghasilkan tiga cacat baru berskala besar pada isi `Contoh & latihan`,
`Tujuan`, dan kewajaran graf, sehingga Buku 29–33 belum lulus.**

```text
TEMUAN YANG WAJIB DIPERBAIKI
============================

[1] R07-L2-01 — TINGGI (P1) — Lensa 2 (generik: contoh dipakai ulang lintas unit)
Lokasi  : Buku 29, Bab 1 Subbab A — B29-01A blok `Contoh & latihan`; pola sama pada B29-01C, B29-01D,
          B29-03C, B29-03E, dan 249 unit lain.
Kutipan : B29-01A: `b(x, y)=xᵀAy pada k². Pada Q², b(x, y)=x1y2 memberi b((2, 3), (4, 5))=10.
          Jika x diganti 3x, hasil30; jika kedua inputs ditambah, empat cross terms muncul.
          Hitung residual linearitas gabungan pada x=y=(1, 1).`
          B29-01C (unit tensor, bukan bentuk bilinear): tiga kalimat terakhir identik kata-per-kata.
Masalah : Kalimat contoh tidak ditulis per unit, melainkan ditempel dari satu unit ke unit lain.
          296 fragmen (>=12 karakter) muncul di lebih dari satu unit, menjangkau 255/505 unit dan 93/100 Bab;
          satu fragmen dipakai 5 unit. Dari 999 fragmen baru R07, 601 tidak berbagi satu kata pun dengan
          `Poin bahasan`/judul/`Definisi & notasi` unit pemiliknya (282 unit), dan 446 di antaranya tetap
          memuat >=2 kata isi — jadi ini bukan sekadar rumus pendek tanpa kata.
          Akibatnya unit tensor B29-01C memakai contoh bentuk bilinear yang tidak dipakai di unit itu.
Saksi   : `bukti/ukur_amplifikasi.txt` §3 (296 fragmen, 255 unit, maks 5 unit/fragmen), §2 (999 fragmen baru,
          601 tanpa irisan, 282 unit, 446 fragmen berkata isi); `skrip/ukur_amplifikasi_r07.py`.
Dampak  : Mahasiswa membaca contoh yang tidak menyentuh objek unit; dosen tidak bisa memakai blok contoh
          sebagai soal latihan atau cek pemahaman karena isinya milik unit lain.
Perbaikan: Larang pemakaian ulang fragmen `Contoh & latihan` lintas Brief (uji: setiap fragmen >=12 karakter
          hanya boleh muncul di satu Brief). Tulis ulang B29 Bab1, B29 Bab16, B30 Bab5/11/12/17 dan B31 Bab2/4/10/15
          lebih dulu karena di situ pengulangan paling padat (12 fragmen duplikat per Bab).
Verifikasi: `python3 -B skrip/ukur_amplifikasi_r07.py /tmp/r06old.json /tmp/r07.json` harus melaporkan
          "fragmen dipakai >1 unit: 0".

[2] R07-L2-02 — TINGGI (P1) — Lensa 2 (generik: perbaikan hanya menjangkau 71% unit)
Lokasi  : 145 Brief yang blok `Contoh & latihan`-nya tidak berubah dari R06, mis. B29-04D, B29-04E,
          B29-05F, B29-07D, B29-08D, B31-12D, B32-12D, B33-13B.
Kutipan : B29-05F: `e1⊗2f1=2e1⊗f1.` (5 kata)
          B32-12D: `Φ1=X.` (3 kata, 5 karakter)
          B29-04D: `v⊗w↦f(v)⊗g(w) belum sah tanpa pemeriksaan.`
Masalah : Klaim Executor "259 unit mendapat calculation Bab" dan "contoh <=6 kata 340→42" benar sebagai
          hitungan, tetapi tidak menyebut bahwa 145/505 unit (28,7%) sama sekali tidak disentuh: median
          panjangnya 52 karakter, semuanya di bawah 120 karakter, tidak satu pun mendapat blok `Batas` atau
          langkah tambahan. Lima contoh masih berupa fragmen 3–5 kata yang bukan soal.
          Cakupan per buku: B29 68/91, B30 70/96, B31 67/101, B32 76/106, B33 79/111.
Saksi   : `bukti/ukur_amplifikasi.txt` §1 (360 berubah / 145 tetap; median 204,5 vs 52 karakter;
          total 21.416→69.478 karakter = 3,24x); `bukti/cek_struktur.txt` §12 (42 contoh <=6 kata).
Dampak  : Buku terbaca tidak rata: sekitar tujuh dari sepuluh unit punya contoh yang bisa dipakai, tiga dari
          sepuluh masih hanya label. Dosen yang menyusun silabus per Bab akan menemukan Bab yang seluruh
          unitnya belum berubah (B31 Bab20 0/5, B31 Bab1 1/5) dan banyak Bab yang hanya sebagian diperbaiki
          (B31 Bab2 3/5, B31 Bab7 3/5, B31 Bab12 3/5).
Perbaikan: Isi 145 unit yang tersisa dengan pola yang sama seperti unit yang sudah diperbaiki; hapus kalimat
          meta dan ganti dengan satu contoh konkret + satu latihan.
Verifikasi: "unit C+ tidak berubah: 0" dan "contoh <=6 kata: 0" pada `ukur_amplifikasi_r07.py` dan
          `cek_struktur_r07.py` §12.

[3] R07-L2-03 — TINGGI (P1) — Lensa 2 (generik: graf keterkaitan tidak informatif)
Lokasi  : `graf_keterkaitan_r06_29_33.json` (1698 edge) dan slot `Keterkaitan` 505 Brief.
Kutipan : B29-09A `Alat: B29-01D, B29-02B, B29-05A, …; Pemakai: B29-09B, …; Orientasi: Pemeriksaan Bab pada B29-09E`
          B33-22E `Alat: … 8 ID …` (paling banyak 8 alat dalam satu Brief).
Masalah : (a) 798/1698 edge (47%) tidak berbagi satu kata pun antara judul unit-alat dan teks unit-konsumen;
          pemeriksaan leksikal ini proksi, tetapi 93/100 Bab juga memuat fragmen contoh yang sama, jadi
          indikasi "edge dari kedekatan Bab, bukan dari ketergantungan isi" konsisten di dua ukuran.
          (b) 912 edge intra-Bab dan 354 edge berjarak tepat satu unit (rantai berurutan) dengan jarak
          indeks maksimum 256: pola "A memakai A-1" lebih menyerupai urutan baca daripada dependensi.
          (c) 70 unit berlabel `Pemakai: tidak dicatat`; 49 di antaranya unit terakhir Bab (wajar), tetapi
          21 adalah unit tengah yang masih punya penerus di Bab yang sama (B29-02C, B29-09C, B30-03D, …).
          (d) 6 unit menulis `Alat: bekal metadata buku` — bukan ID, jadi alatnya tidak dapat dilacak.
Saksi   : `bukti/cek_graf.txt` §2–§4 (`edge tanpa irisan leksikal: 798`; `intra-Bab: 912`;
          `edge berjarak tepat 1 unit: 354`; `Pemakai 'tidak dicatat' padahal dipakai unit lain: 0`),
          ditambah rekomputasi audit: 21 unit tengah berlabel "tidak dicatat".
Dampak  : Peta prasyarat yang dipakai dosen untuk urutan pengajaran tidak dapat dipercaya pada separuh edge;
          mahasiswa yang mengikuti tautan "Alat" akan sering mendarat di unit yang tidak memuat objek itu.
Perbaikan: Turunkan edge ke dependensi yang dapat dibuktikan dari isi (lemma/notasi yang benar-benar dipakai),
          tandai edge intra-Bab berurutan sebagai "urutan baca" bukan "prasyarat", isi 21 unit tengah,
          dan ganti `bekal metadata buku` dengan ID nyata atau hapus slotnya.
Verifikasi: `cek_graf_r07.py` harus melaporkan `edge tanpa irisan leksikal` jauh di bawah 798 dan
          `Brief tanpa Alat: 0` untuk B29–33.

[4] R07-L2-04 — SEDANG (P2) — Lensa 2 (slot contoh dipakai sebagai slot batas)
Lokasi  : 51 Brief; contoh paling jelas B33-13B, B32-12C, B32-12E, B29-04B, B29-07E.
Kutipan : B33-13B: `Witness strict N5 akan diuji. Dalam Q², ambil A=span e1, …`
          B32-12C: `Koreksi typographic join/meet pada proof sumber. Atom map pada P({p, q}) …`
          B29-07E: `Tidak mengutip equality simbolik tanpa map.`
Masalah : 45 unit membuka `Contoh & latihan` dengan kalimat negasi/meta ("Tidak …", "Jangan …", "Tanpa …"),
          dan 51 unit memuat catatan proses. Dua di antaranya catatan authoring mentah yang menyebut
          "proof sumber" dan "akan diuji" — jejak perbaikan internal yang tidak boleh dibaca mahasiswa.
          Isi peringatan ini juga menduplikasi label `Batas & asumsi` yang sudah ada.
Saksi   : pencarian terprogram atas 505 `Contoh & latihan` (45 awal negasi; 51 memuat
          `akan diuji|Koreksi|Tidak membuka|Tidak mengklaim|…`); contoh kutipan verbatim di atas.
Dampak  : Mahasiswa membaca catatan editor, bukan contoh; dosen kehilangan satu slot latihan karena isinya
          dipakai untuk peringatan.
Perbaikan: Pindahkan semua kalimat batas ke `Batas & asumsi`, hapus dua catatan authoring, dan sisakan
          minimal satu contoh + satu latihan per unit.
Verifikasi: 0 unit dengan awalan negasi pada `Contoh & latihan`; 0 kemunculan "proof sumber"/"akan diuji".

[5] R07-L2-05 — SEDANG (P2) — Lensa 2 (Tujuan formulaik menggantikan Tujuan duplikat)
Lokasi  : 346 Brief, mis. B33-12A, B33-13B, B30-07A, B31-13A.
Kutipan : `Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Tiap term≤a dan≤b∨c” pada “Inequality universal”.`
Masalah : Klaim R06 "goal = butir Poin pertama 418/600 → 0/600" tercapai, tetapi defect-nya berpindah:
          343/505 Tujuan memuat teks langkah `Rumus & prosedur` nomor 1 secara verbatim di dalam tanda
          kutip, dan 346 memakai satu pola kalimat yang sama. 497/505 Tujuan memakai kutip lengkung
          (kutipan) alih-alih kalimat tujuan sendiri; 48 memuat klausa tempel "; "; 40 memuat kata Inggris.
Saksi   : `bukti/cek_struktur.txt` §10; `bukti/ukur_prosedur.txt`.
Dampak  : Tujuan pembelajaran tidak menyatakan kemampuan akhir, hanya mengulang langkah; dosen tidak bisa
          memakainya sebagai capaian pembelajaran, mahasiswa tidak tahu apa yang harus bisa dilakukan.
Perbaikan: Tulis tujuan sebagai kemampuan yang dapat diuji ("membuktikan … dengan …"), tanpa menyalin
          langkah; batasi pola tunggal ke <=20% populasi.
Verifikasi: `cek_struktur_r07.py` §10: pola tunggal <100/505; "Tujuan memuat langkah R-1 verbatim: 0".

[6] R07-L2-06 — SEDANG (P2) — Lensa 2 (Definisi menyusut, Batas masih salah tempat)
Lokasi  : 505 `Definisi & notasi`; 73 Bab dengan `Batas & asumsi` identik di semua unit.
Kutipan : B29-01A `Definisi & notasi`: `Notasi lokal: b_v(w)=b(v, w), b^w(v)=b(v, w).`
          Batas B29 Bab3 (identik untuk 5 unit): `k field; ruang input berdimensi hingga, kecuali free space konstruksi; …`
Masalah : Perbaikan "Definisi identik intra-Bab 100→0" dicapai dengan menyeragamkan semua definisi menjadi
          `Notasi lokal: …` (505/505), median 5 kata, 307 definisi <=5 kata, dan hanya 501 unik (4 dobel
          persis, mis. `Notasi lokal: P basis-change invertible.`). Definisi matematis objek tidak lagi ada
          di unit; ia hanya ada di `Catatan` Bab. Sementara itu `Batas & asumsi` masih identik untuk 73/100
          Bab (top: 92x, 82x, 79x), jadi batas yang sama tetap dibaca unit yang tidak memerlukannya.
Saksi   : `bukti/cek_struktur.txt` §9 (`Definisi unik: 501`; `Definisi lokal <=5 kata: 307`;
          `Bab dengan Batas identik: 73`).
Dampak  : Mahasiswa harus melompat ke Catatan Bab untuk tahu definisi yang dipakai; dosen tidak dapat
          memakai label definisi sebagai rujukan cepat saat mengajar.
Perbaikan: Kembalikan satu definisi objek utama per unit (1–2 kalimat) sebelum notasi lokal; pindahkan batas
          yang relevan per unit sehingga Bab identik turun di bawah 20.
Verifikasi: `cek_struktur_r07.py` §9: median kata definisi >12; `Definisi lokal <=5 kata` <50;
          `Bab dengan Batas identik` <20.

[7] R07-L2-07 — SEDANG (P2) — Lensa 2 (prosedur dua langkah masih tipis)
Lokasi  : 42–72 unit; mis. B29-01B, B29-07A, B29-10B, B30-17D.
Kutipan : B29-01B `Rumus & prosedur`: `1) Ekspansi b(v+v′, w+w′) menghasilkan empat suku.
          2) Kurangi b(v, w)+b(v′, w′); b(v, w′)+b(v′, w) adalah penghalang linearitas gabungan.`
Masalah : Semua 505 unit tepat 2 langkah (1010 langkah, 1010 unik) — jadi "bukan penomoran ulang Poin"
          terbukti, tetapi 42 unit tidak memuat satu pun simbol matematis atau angka di kedua langkahnya,
          53 langkah <30 karakter, dan 72 unit tidak berbagi kata dengan butir `Poin`-nya (0 unit dengan
          Jaccard >=0,5; 11 unit di 0,3–0,5). Langkah ada, tetapi tidak dapat dijalankan sebagai prosedur.
Saksi   : `bukti/cek_struktur.txt` §8; `bukti/ukur_prosedur.txt`; `bukti/ukur_restate.txt`
          (0 unit >=0,5; 11 unit 0,3–0,5; 72 unit tanpa irisan).
Dampak  : Penulis naskah tetap harus mengarang bukti; mahasiswa tidak bisa mengikuti langkah sebagai petunjuk
          belajar mandiri.
Perbaikan: Wajibkan setiap langkah memuat ekspresi matematis yang dioperasikan (bukan hanya "Terapkan …"),
          dan naikkan jumlah langkah ke 2–4 untuk unit pembuktian panjang.
Verifikasi: "unit yang SEMUA langkahnya tanpa simbol: 0"; median panjang langkah >90 karakter.

[8] R07-L3-01 — RENDAH (P3) — Lensa 2 (tipografi: spasi hilang sebelum angka)
Lokasi  : 75 Brief, 123 kejadian; mis. B29-01A (`hasil30`), B29-05A (`ialah3e1⊗f1`),
          B29-06A (`dimension2`), B30-01A (`Jacobi0`).
Kutipan : `Jika x diganti 3x, hasil30; jika kedua inputs ditambah, …`
Masalah : Klaim R06 "pattern `[A-Za-z]{2,},[A-Za-z]{2,}` 838→0" hanya menutup spasi setelah koma; spasi
          hilang sebelum angka masih ada: 35x `dan`, 18x `menjadi`, 12x `dengan`, 10x `ialah`.
Saksi   : `bukti/ukur_prosedur.txt` (75 unit, 123 kejadian).
Dampak  : Salah baca angka hasil (30 vs 3^0/3x) pada contoh perhitungan; terbaca sebagai salah ketik.
Perbaikan: Normalisasi `kata+angka` -> `kata angka` di `prose()` dan tambahkan uji regresi.
Verifikasi: 0 kemunculan pola kata-fungsi+digit.

[9] R07-L3-02 — RENDAH (P3) — Lensa 2 (istilah Inggris dalam prosa Indonesia)
Lokasi  : 187 Brief (40 di `Tujuan`), mis. B29-01A `inputs`, `cross terms`; B33-13A `three distinct lines`,
          `distributivity fails`.
Kutipan : `Untuk three distinct lines U, V, W, distributivity fails U∩(V+W)=U sedangkan intersections sum0.`
Masalah : Kalimat campur bahasa pada label yang dibaca mahasiswa; sebagian tidak dapat dipahami tanpa
          menerjemahkan sendiri (`fails`, `intersections sum0`, `inputs`, `order`).
Saksi   : `bukti/cek_struktur.txt` §10 (`Tujuan memuat kata Inggris: 40`); hitung audit atas seluruh field: 187.
Dampak  : Menghambat pemahaman dan mengurangi kualitas naskah akhir.
Perbaikan: Terjemahkan istilah standar (inputs → masukan, order → urutan) kecuali nama baku (span, tensor).
Verifikasi: hitung ulang <40 unit.

[10] R07-L3-03 — RENDAH (P3) — Lensa 2 (Catatan/Orientasi Bab dipakai ulang identik)
Lokasi  : 100/100 Bab, mis. B32 Bab11 (semua unit mendapat blok `Batas` sama) dan 100 `Catatan` Bab.
Kutipan : `Orientasi: Pemeriksaan Bab pada B29-09E` (dipakai 4 unit dalam satu Bab); `Orientasi: Integrasi hasil dan batas Bab: …`
Masalah : Klaim "Catatan relasi satu string 505 unit → 100 catatan Bab berbeda" dan "Orientasi = ID unit
          berikut 504→0" tercapai, tetapi hasilnya 100/100 Bab dengan `Catatan` identik di semua unit dan
          hanya 200 string `Orientasi` unik (100 di antaranya menunjuk unit *E terminal). Tidak ada
          informasi navigasi tambahan per unit.
Saksi   : `bukti/cek_struktur.txt` §7 (`Bab dengan Catatan identik semua unit: 100/100`;
          `Orientasi string unik: 200`).
Dampak  : Pembaca Brief kehilangan petunjuk "unit ini melanjutkan ke mana" yang spesifik.
Perbaikan: Tulis Orientasi per unit (bukan per Bab) dan pindahkan catatan bersama ke `Catatan Bab` eksplisit.
Verifikasi: `Orientasi string unik` >= 480 dan `Bab dengan Catatan identik` = 0.
```

## 1. Cakupan dan metode

### 1.1 Yang dibaca

Seluruh 505 Brief B29–B33 (91/96/101/106/111) dibaca penuh: tujuh label (`Tujuan`, `Poin bahasan`,
`Definisi & notasi`, `Rumus & prosedur`, `Contoh & latihan`, `Batas & asumsi`, `Keterkaitan`),
`Catatan` Bab, dan `Catatan` Subbab. Pembacaan dilakukan dengan membandingkan R06 (`98916e3`) dan R07
(`1100d55`) berdampingan, sehingga setiap perubahan dapat diatribusikan ke putaran ini.

Buku28 (95 Brief) tidak dibaca dan tidak dinilai: hash byte-identik dengan baseline, dan Executor menyatakan
tidak menyentuhnya — klaim itu diverifikasi (10 artefak B28 cocok, 95 Brief, target `3619e762…`).

### 1.2 Yang dihitung mandiri (tidak memakai kode Executor)

| Skrip | Keluaran | Bukti |
|---|---|---|
| `skrip/parse_r07.py` | 600 Brief menjadi `/tmp/r07.json` (snapshot R06 untuk diff) | — |
| `skrip/cek_struktur_r07.py` | 13 seksi ukuran struktur, exit 0 | `bukti/cek_struktur.txt` |
| `skrip/cek_graf_r07.py` | rekonstruksi 1922 edge, kewajaran edge, exit 0 | `bukti/cek_graf.txt` |
| `skrip/cek_artefak_r07.py` | 68 cek artefak/hash/klaim | `bukti/cek_artefak.txt` (68 PASS, 0 FAIL) |
| `skrip/verifikasi_r07_69.py` | 111 cek numerik `fractions` (B29–B33) | `bukti/verifikasi_69.txt` (111/111 PASS) |
| `skrip/ukur_restate_r07.py` | Jaccard langkah `R` vs butir `Poin` | `bukti/ukur_restate.txt` |
| `skrip/ukur_amplifikasi_r07.py` | cakupan, fragmen baru, duplikasi `Contoh & latihan` | `bukti/ukur_amplifikasi.txt` |
| `skrip/ukur_prosedur_r07.py` | langkah, Tujuan, Definisi, gluing tipografi | `bukti/ukur_prosedur.txt` |
| `../AUDIT_RUMPUN_06_R06/skrip/cek_artefak_r06.py` | pembanding silang artefak R06 vs tree R07 | `bukti/cek_artefak_pembanding_r06.txt` (97 PASS, 2 FAIL) |

Dua FAIL pembanding **bukan kerusakan artefak**: (a) checker R06 mengharapkan 5 kasus berbentuk
`dict Fraction` yang justru sudah diperbaiki di R07; (b) checker R06 mengharapkan string status review lama
yang sudah diganti `BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R07`. Tidak ada PASS yang diubah manual.

### 1.3 Batas klaim

111 cek numerik adalah **sampel terpilih**, bukan verifikasi seluruh 1010 langkah bukti dan bukan penilaian
kebenaran matematis menyeluruh. Tidak ada Sage/GAP/Lean yang dijalankan; tidak ada sumber baru diunduh pada
R07. Uji numerik memeriksa hasil hitung yang dinyatakan di Brief, bukan keabsahan argumen.

## 2. Reproduksi

Snapshot `1100d55` dikloning ke `/tmp/r07clone`, lalu dijalankan rantai bangun milik Executor.

| Tahap | Hasil |
|---|---|
| `validate` / `build` / `uji` | PASS |
| 5 hash target | cocok dengan klaim (`78c78c77…`, `7ad6430c…`, `a0afabc8…`, `fefa91db…`, `c8b4faad…`) |
| tree setelah build | bersih (tidak ada berkas berubah) |
| mutan negatif | 56/56 ditolak |
| idempotensi | 16 berkas stabil |
| berkas lindung | 1026 utuh |

Kesimpulan reproduksi: hasil Executor dapat dibangun ulang, dan artefak yang diserahkan konsisten dengan
klaim hash-nya. Ini **tidak** sama dengan "Brief sudah benar"; lihat §3.

## 3. Lensa 1 — kebenaran matematis dan kecukupan bukti

### 3.1 Hasil pokok

- **111/111 cek numerik lulus** (B29 34, B30 20, B31 18, B32 22, B33 17). Contoh: `B29-01D` bilinearitas
  ditentukan 6 angka; `B29-08A` matriks dari `ε1⊗(1,2)+ε2⊗(3,4)`; `B30-07A` linearitas `ad`; `B31-14D`
  Gram berbobot; `B33-12E` dua komplemen; `B33-20D` saturasi prapeta.
- Tidak ditemukan kesalahan aritmetika, ketidakcocokan dimensi, atau penggunaan hipotesis yang tidak
  dinyatakan pada unit yang diperiksa. Klaim matematis inti per Bab (M3/N5, downset vs ideal, join-prime,
  representasi downset, kelengkapan kisi) terbaca benar.
- Pembacaan seluruh 505 unit tidak menemukan **kontradiksi matematis baru**; temuan R07 seluruhnya bersifat
  kelengkapan, kejelasan, dan kebersihan teks.
- Pemisahan hipotesis yang diminta R06 sudah dilakukan dan terverifikasi: B33-14A–C hanya M3, 14D–E hanya
  N5, 14F dua model berlabel; B33-16 menyatakan distributivity hanya untuk arah prime; B30-16C vs B31-05C
  membedakan minus infinitesimal dari invers grup.

### 3.2 Cacat isi yang tetap tercatat

1. **Contoh yang tidak berlaku untuk unitnya** (R07-L2-01): B29-01C (tensor) memakai contoh bentuk bilinear
   milik B29-01A; B32-01 semua unit mengulang contoh `M3`/powerset yang sama.
2. **Contoh sebagai catatan editor** (R07-L2-04): B33-13B diawali "Witness strict N5 akan diuji.";
   B32-12C diawali "Koreksi typographic join/meet pada proof sumber.".
3. **Definisi objek tidak ada di unit** (R07-L2-06): 505/505 hanya memuat `Notasi lokal: …`.
4. **Langkah prosedur tidak operasional** (R07-L2-07): 42 unit tanpa satu pun simbol matematis.

### 3.3 Delta terhadap temuan R06

| Temuan R06 | Status R07 | Bukti |
|---|---|---|
| R06-L2-01 `Rumus` = gabungan `Poin` (505/505) | **TERTUTUP (mesin)** | concat 0; 1010 langkah, 1010 unik; 0 langkah identik butir Poin |
| R06-L2-02 Definisi/Batas satu string per Bab (100/100) | **SEBAGIAN** | Definisi identik 100→0, Batas identik 100→73; tetapi definisi menyusut jadi notasi |
| R06-L2-03 Keterkaitan mekanis (Pemakai kosong 379, Catatan 505 identik) | **SEBAGIAN** | Pemakai kosong 379→70; Catatan 505→100 unik; tetapi 798/1698 edge tanpa irisan topik |
| R06-L3-01 Tujuan = Poin pertama (418/600) | **PINDAH TARGET** | 0/505 = Poin pertama, tetapi 343/505 menyalin langkah R-1 |
| R06-L3-02 Catatan default "Langkah akhir…" (495) | **TERTUTUP** | 0 |
| R06-L3-03 Entitas HTML `&gt;/&lt;` (73 pada 25 Brief) | **TERTUTUP** | 0 di B29–33 (7 sisa di B28, di luar cakupan) |
| R06-L3-04 Tujuan duplikat B30-16C = B31-05C | **TERTUTUP** | 0 duplikat |
| R06-L3-05 Spasi hilang setelah koma (838) | **TERTUTUP SEBAGIAN** | 1 kejadian (B28); tetapi spasi-hilang-sebelum-angka 123 kejadian |
| R06-L3-06 `dict Fraction` vs int (5/745) | **TERTUTUP** | 745/745 `actual == expected` langsung; 4 `Fraction` nonintegral sah |
| R06-L3-07 Contoh <=6 kata (340) | **SEBAGIAN** | 340→42; tetapi 145 unit tanpa perubahan apa pun |

Skor: **6 tertutup, 3 tertutup sebagian, 1 berpindah target, 0 regresi murni.** Ini kemajuan nyata dan harus
dicatat sebagai apresiasi sebelum tiga temuan TINGGI di bawah.

## 4. Lensa 2 — generik, duplikasi, format, konsistensi

### 4.1 Angka kunci R07 (dihitung ulang)

| Ukuran | R06 | R07 |
|---|---|---|
| Langkah `Rumus & prosedur` per unit | gabungan Poin | 2 (505 unit), 1010 langkah, 1010 unik |
| Langkah <30 karakter | — | 53 |
| Unit yang semua langkahnya tanpa simbol | — | 42 |
| Definisi unik / median kata | 195 / panjang | 501 / **5** |
| `Batas` identik intra-Bab | 100/100 | **73/100** |
| `Catatan` identik intra-Bab | 505 unit satu string | **100/100 Bab** |
| `Pemakai: tidak dicatat` | 379 | **70** (49 unit akhir Bab + 21 unit tengah) |
| Edge tanpa irisan leksikal | 824 edge, tidak diukur | **798/1698** |
| Median panjang `Contoh & latihan` (karakter) | 42 | **166** |
| Unit `Contoh` berubah | — | **360** dari 505 |
| Fragmen contoh dipakai >1 unit | — | **296** (255 unit, maks 5) |
| Contoh <=6 kata | 340 | **42** |

### 4.2 Matriks dampak

| Temuan | Dampak pada mahasiswa | Dampak pada dosen | Kuantifikasi |
|---|---|---|---|
| R07-L2-01 boilerplate contoh | Membaca contoh milik unit lain; salah mengira contoh tensor adalah bentuk bilinear | Tidak bisa memakai blok contoh sebagai latihan/kuis; harus menulis soal sendiri | 296 fragmen, 255 unit, 93/100 Bab |
| R07-L2-02 cakupan 71% | Tujuh dari sepuluh unit punya contoh; tiga dari sepuluh hanya label | Silabus per Bab tidak rata; 145 unit harus dilengkapi manual | 145 unit, median 52 karakter |
| R07-L2-03 graf lemah | Tautan prasyarat menyesatkan saat belajar mandiri | Urutan pengajaran berbasis graf tidak dapat dipertanggungjawabkan | 798/1698 edge; 354 rantai; 21 unit tengah |
| R07-L2-04 contoh = catatan editor | Membaca "akan diuji"/"proof sumber" — konteks authoring bocor | Harus menyaring 51 unit sebelum dipakai di kelas | 51 unit; 45 diawali negasi |
| R07-L2-05 Tujuan formulaik | Tidak tahu kemampuan akhir yang harus dikuasai | Tidak bisa dipakai sebagai capaian pembelajaran (CPL/CPMK) | 343/505 menyalin langkah; 346 satu pola |
| R07-L2-06 definisi menyusut | Harus melompat ke Catatan Bab untuk definisi objek | Definisi tidak bisa dirujuk cepat saat mengajar | 505 unit median 5 kata; 73 Bab batas identik |
| R07-L2-07 prosedur tipis | Tidak bisa mengikuti langkah sebagai panduan bukti | Tidak ada bahan scaffolding untuk tutorial | 42 unit tanpa simbol; 72 tanpa irisan Poin |
| R07-L3-01 gluing angka | Salah baca hasil hitung (`hasil30`) | Koreksi editorial tambahan | 123 kejadian di 75 unit |
| R07-L3-02 istilah Inggris | Menghambat pemahaman kalimat | Perlu glosarium tambahan | 187 unit, 40 di Tujuan |
| R07-L3-03 Orientasi/Catatan reuse | Tidak ada petunjuk "lanjut ke mana" per unit | Navigasi materi tidak informatif | 100/100 Bab; 200 string Orientasi |

### 4.3 Konsistensi artefak

- 5 hash target, `spec`↔`export`↔`target` (505 unit), registry 745 kasus, graf 1698 edge/505 Brief,
  baseline 1026 berkas: seluruhnya konsisten (68 PASS).
- `export_independent: false` dan `status: PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN` masih benar dan tidak
  dilebih-lebihkan oleh Executor; `review.status: BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R07` konsisten
  dengan laporan ini.
- `audit_status` Executor menyatakan keputusan ada di Auditor independen; laporan ini mengambil keputusan itu
  di §5.

## 5. Keputusan kelayakan (eksplisit)

| Objek | Keputusan | Alasan ringkas |
|---|---|---|
| Buku 29 | **BELUM LULUS** | 68/91 unit diperbaiki; Bab1 dan Bab16 adalah episentrum boilerplate contoh (12 fragmen duplikat/Bab); 2 unit ber-`Alat` non-ID (`bekal metadata buku`) |
| Buku 30 | **BELUM LULUS** | 70/96; Bab5/11/12/17 masing-masing 12 fragmen contoh dipakai lintas unit; tipografi gluing |
| Buku 31 | **BELUM LULUS** | 67/101 (cakupan terendah); 34 unit tanpa perubahan; definisi notasi saja |
| Buku 32 | **BELUM LULUS** | 76/106; Bab2/3/11 masing-masing 12 fragmen contoh dipakai lintas unit; `B32-12D` = `Φ1=X.` |
| Buku 33 | **BELUM LULUS** | 79/111; Bab5/17/20 masing-masing 12 fragmen contoh dipakai lintas unit; catatan editor bocor (B33-13B) |
| Rumpun 06 | **BELUM LULUS** | 3 TINGGI + 4 SEDANG; 3 TINGGI menyentuh 255/282/798 satuan (>50% unit) |

Kenaikan dari R06 tetap dicatat: R06 memiliki 10 temuan dengan maksimum SEDANG; R07 menutup 6 di antaranya
secara mesin dan menurunkan banyak metrik struktural (definisi identik, catatan default, HTML entities,
duplikat tujuan). Yang membuat R07 belum lulus bukan regresi struktural, melainkan **kualitas isi yang
dihasilkan oleh generator baru**: contoh ditempel, tujuan menyalin langkah, dan graf tidak informatif.

### 5.1 Syarat minimum untuk R08

1. Isi `Contoh & latihan` pada 145 unit yang belum berubah; hilangkan 42 contoh <=6 kata.
2. Larang fragmen `Contoh & latihan` dipakai lintas Brief (target: 0 fragmen duplikat).
3. Hapus 51 blok catatan proses/meta dari `Contoh & latihan`, termasuk dua catatan authoring mentah.
4. Tulis ulang `Tujuan` tanpa menyalin langkah `Rumus` (target: 0 verbatim, pola tunggal <100).
5. Kembalikan definisi objek per unit (median >12 kata) dan sebarkan `Batas` yang relevan (<20 Bab identik).
6. Turunkan edge graf ke dependensi yang dapat dibuktikan; isi 21 unit tengah; ganti `bekal metadata buku`.
7. Perbaiki 123 spasi hilang sebelum angka dan 187 unit istilah Inggris.

## 6. Batas audit ini (agar tidak dibaca melebihi bukti)

- Yang diaudit adalah **Brief** (kerangka penulisan), bukan naskah buku. Temuan tentang contoh dan tujuan
  adalah temuan tentang mutu kerangka, bukan tentang kebenaran isi buku yang belum ditulis.
- 111 cek numerik bukan pembuktian seluruh 1010 langkah; unit di luar sampel dinilai dengan pembacaan, bukan
  dengan eksekusi.
- Pemeriksaan kewajaran edge memakai proksi leksikal; proksi ini tidak membuktikan bahwa sebuah edge salah,
  hanya bahwa edge itu tidak didukung kata kunci bersama. Klaim "47% edge lemah" harus dibaca sebagai
  indikator, bukan putusan per edge.
- Ukuran duplikasi memakai fragmen >=12 karakter; ambang lain akan mengubah angka absolut, tetapi tidak
  mengubah arah temuan (contoh B29-01A/01C/01D identik kata-per-kata pada tiga kalimat penuh).
- Buku28 tidak dinilai sama sekali pada laporan ini.

## 7. Berkas deliverable

| Berkas | Isi |
|---|---|
| `LAPORAN_AUDIT_R07_29_33.md` | laporan ini |
| `metrik_audit_r07.json` | seluruh angka, status penutupan R06, keputusan |
| `skrip/parse_r07.py` | parser 600 Brief |
| `skrip/cek_struktur_r07.py` | 13 seksi ukuran struktur |
| `skrip/cek_graf_r07.py` | rekonstruksi + kewajaran 1922 edge |
| `skrip/cek_artefak_r07.py` | 68 cek artefak/hash/klaim |
| `skrip/verifikasi_r07_69.py` | 111 cek numerik `fractions` |
| `skrip/ukur_restate_r07.py` | Jaccard langkah vs Poin |
| `skrip/ukur_amplifikasi_r07.py` | cakupan + duplikasi `Contoh & latihan` |
| `skrip/ukur_prosedur_r07.py` | langkah, Tujuan, Definisi, tipografi |
| `skrip/tampil_r07.py`, `tampil_ringkas_r07.py`, `tampil_diff_r07.py` | penampil bab dan diff R06→R07 |
| `bukti/*.txt` | 9 berkas keluaran mentah (struktur, graf, artefak, numerik, restate, amplifikasi, prosedur, pembanding) |
