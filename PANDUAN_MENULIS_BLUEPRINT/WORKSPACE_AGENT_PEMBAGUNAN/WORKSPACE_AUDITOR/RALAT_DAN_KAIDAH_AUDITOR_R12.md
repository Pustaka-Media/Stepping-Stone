# RALAT DAN KAIDAH AUDITOR — RONDE 12 (2026-10-17)

Berkas ini mencatat (a) koreksi atas produk Auditor sendiri, (b) kaidah yang berlaku untuk
seluruh Kluster 1, (c) status salinan yang tidak otoritatif. Laporan utuh ronde 12 ada di
`LAPORAN_AUDIT_6_LENSA_R12.md` pada folder yang sama. Tidak ada isi berkas repo yang
disalin ke percakapan (Pasal 40); yang butuh teks lengkap dibuka dari sini.

## 1. Ralat pada berkas Auditor

1. `JUMLAH_BAB_36_BUKU.md` baris 1 menyebut `Calculus.md` sebagai sumber. Berkas itu
   dihapus pada commit `686ed59` dan masih dapat dibaca di
   `git show 0f09831:BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/Calculus.md`.
   Sampai ada putusan Operator (perkara P-5 di laporan), **tidak ada registri judul
   36 buku** di repo; karena itu (i) sha berkas `JUMLAH_BAB_36_BUKU.md` saya biarkan apa
   adanya supaya salinan Eksekutor tetap dapat dibandingkan, dan (ii) setiap rujukan
   `Buku NN Bab M` ke luar Kluster 1 berstatus *tak terverifikasi alamatnya*, bukan
   *benar*. Judul yang benar-benar terverifikasi di repo hanyalah Buku 01, 02, 03
   (dari `calc_b1.json`, `calc_b2.json`, `calc_b3.json`).
2. `INDEKS_B03_PENETAPAN_ULANG_2.md` baris 43 (label `META Batas cakupan`) memuat
   `berkas Trigonometri Buku 04 sampai Buku 07`. Dalam katalog Calculus rentang itu
   adalah turunan (Buku 04, Buku 07), penerapan turunan (Buku 05), asimtot dan penggambaran
   kurva (Buku 06) — bukan trigonometri. Frasa yang sama mengalir ke 7 butir field
   (`B1` META, `B1/14D`, `B1` Bab 15 dan 16 `Batas bab`; `B3` META, `B3/7B`, `B3` Bab 7
   `Batas bab`) dan satu varian huruf kecil di `B3/6C`. **Asal-usul temuan ini Auditor,
   bukan Eksekutor.** Blok kanonik 181 baris (sha256 `3dcef0473586e8fd11e8ad0cbdf290bfd52dda
   085ee5b10eb3a26ec9b1e85c30`) **tidak saya ubah**: perbaikannya menunggu putusan
   Operator atas P-1, dan addendum inilah tempat pencatatannya.
3. Amar yang saya ralat diri sendiri: 2.6 (lokasi `6C`, bukan `5D`); N-1 (penyebut
   `Q(0,99)` = `−2,01`; nilai `−1,487562` benar); 1.2(d) (galat `2,00195² − 4 =
   0,0078038025`; batas seragam `4δ + δ² = 0,008004`, bukan `2δ`); 3.3 (kalimat bukti yang
   mengutip katalog Aljabar tidak relevan, simpulan tetap sah); 4.1 (lihat butir 2 §2 di
   bawah). Tuduhan Eksekutor bahwa 1.2(f) "merantai yang tak pernah ditulis" **saya tolak**
   dengan bukti `git log -S"x²+4 ≤ 13"` → commit `839d48b` menghapus rantai itu justru saat
   amar saya diterapkan. Rincian dan bukti: `LAPORAN_AUDIT_6_LENSA_R12.md` Bagian 8–9.

## 2. Kaidah baru yang berlaku untuk seluruh Kluster 1

- **K-1 (Q8i).** `Keterkaitan` memuat **tepat dua** rujukan: minimal satu internal
  (`Bab M buku ini` atau `Subbab X di bab ini`) dan minimal satu keluar
  (`Buku NN Bab M`); penengahnya `cek_field_b03.py` baris 152–161
  (`internal + keluar != 2`). Maka **setiap amar yang menambah rujukan wajib menyebut
  rujukan mana yang digantikan**. Amar yang tidak menyebut pengganti boleh ditolak
  Eksekutor dengan rujukan ke kaidah ini, dan Auditor wajib memperbaikinya, bukan
  mengulang perintahnya.
- **K-2 (padan deskriptor).** Rujukan lintas buku wajib mengulang kata kunci judul bab
  sasaran. Penegaknya berupa **daftar cetakan** satu baris per rujukan
  (`Bb/L [label] → Buku NN Bab M → judul sasaran`), dinilai manusia per butir;
  **dilarang** memakai ambang tumpang-tindih leksikal sebagai penentu lulus/tidak —
  percobaan pada ronde 12 menyaring 0 dari 105 sementara satu rujukan salah nyata ada di
  dalamnya. Dugaan salah alamat yang tertangkap oleh pembacaan sampel: `B3/15E` menunjuk
  `Buku 01 Bab 21` ("Fungsi rasional: faktor sekutu dan titik lubang terhapuskan") untuk
  "operasi akar dan pangkat"; pemiliknya `Buku 01 Bab 4` ("Eksponen rasional, sifat
  radikal, dan rasionalisasi konjugat"). Amar: A-14.
- **K-3 (hitungan rujukan).** Rujukan maju tingkat `Batas bab`/indeks **tidak** dihitung
  kuota R1 (lanjutan putusan §3.1 pada `AMAR_AUDITOR_B03_RONDE1.md` baris 57); yang
  dihitung hanya `Bab M buku ini` dan `Buku NN Bab M` pada label Brief. Rujukan
  `Subbab X di bab ini` tidak dihitung `RUJUK_MAJU`. Konsekuensi K-1 di 5D aman: kuota
  Bab 5 tetap 2 dari 3.
- **K-4 (cakupan rehitung).** Rumus lama "setiap token bilangan wajib direhitung" saya
  cabut dan ganti: **setiap klausa hasil** wajib tercatat di ledger lalu direhitung.
  Denominator yang benar untuk Buku 03 (diukur dari spec, `regex -?\d+(?:[.,]\d+)?` atas
  `Contoh penerapan` + `Persamaan atau metode`): 1.645 kejadian angka, 212 nilai berbeda,
  75 dari 85 field `Contoh penerapan` memuat klausa hasil; alat saat ini menguji
  10 dari 2.408 kejadian seluruh label = 0,41 %. Kepadatan yang terbukti tercapai:
  29 angka + 14 identitas pada satu bab (`uji_trig_b07.py`). Gerbang: ≥ 25 pernyataan
  teruji per bab komputasional, 0 meleset (A-8/A-9).
- **K-5 (ledger lebih tinggi dari surat).** Angka hasil perintah disimpan di berkas dan
  **tidak** dikutip sebagai prosa di berkas lain; berkas status/ledger wajib dibangkitkan
  ulang pada ronde yang sama dengan artefaknya, dan wajib diuji `git diff --exit-code`
  sesudah rantai bangun dijalankan. Ronde 12 menemukan dua ledger yang basi
  (`daftar_tunggu_kluster1.md` bagian Buku 03; `gabung_13.json`) sementara `MANIFES_
  ARTEFAK.md` masih mencetak `500 ERROR` untuk spec yang kini `0 ERROR` (A-15).
- **K-6 (salinan tidak otoritatif).** Kutipan berkas yang beredar di ringkasan konteks
  percakapan **bukan** sumber; yang mengikat hanya berkas pada commit tertentu. Ronde 12
  juga membuktikan kebutuhan Pasal 39 D.6: sandbox ini sempat di-clone ulang sehingga
  commit Auditor `3c79656` "menghilang"; pemulihan dilakukan dengan membandingkan
  `git hash-object` terhadap `git rev-parse <commit>:<path>` per blob (4/4 identik)
  sebelum `git reset --hard`.

## 3. Status pemeriksaan (singkat)

Laporan lengkap: `LAPORAN_AUDIT_6_LENSA_R12.md` (12 bagian + Lampiran C berisi perintah
reproduksi). Ringkasnya: Buku 01 **belum layak ditutup** (48 memblokir R1 pada
`cek_sendiri.py`; tercantum ledger); Buku 03 **belum layak ditutup** (1 memblokir Q8i
yang terselesaikan oleh K-1, 2 temuan MATERIAL T1-1/T1-2, cakupan rehitung
0,41 %); Buku 02 **belum pada tahap penutupan** (950 field kosong oleh rancangan;
struktur 22 bab saya sahkan **bersyarat**, T6-3 syarat i–iii). Yang lulus penuh dan
saya nyatakan tertutup: keterulangan render B01+B03 dan kesetiaannya pada spec (S-3),
provenance `calc_b3.json` (rantai lima langkah, sha sama dengan commit), uji keunikan
lintas tiga buku (0 butir duplikat/tidak-unik pada `gabung_123.json`), dan kelengkapan
daftar "8 bab terkunci" Buku 02 (himpunan nomor bab rujukan = himpunan yang mereka kunci).

Perkakas: suite `TOLS_BAGUN_BLUEPRINT` **MERAH** (8 kegagalan + 2 galat dari 34 uji) dan
versi paket tidak dinaikkan meskipun `400 insertions / 229 deletions`; tiga di antaranya
akibat pencabutan `MIN_BUKU_PER_FILE` dan penghapusan periksa `Fokus`/`Capaian`/`Batas bab`
di `validate.py`. Selama suite merah, `validate` 0/0 tidak dapat dipakai untuk menyatakan
buku layak (T7-1/T7-2, perkara P-2/P-3).
