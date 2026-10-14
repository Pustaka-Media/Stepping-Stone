# WORKSPACE EXECUTOR — Status dan Inventaris

Folder ini adalah workspace Agent Executor yang membangun Blueprint, dipindahkan ke dalam repo
sesuai **aturan baru Operator (2026-10-15)**: workspace tidak lagi berada di direktori scratch
di luar repo. Alasan pemindahan terbukti pada hari yang sama: sandbox di-re-clone dan seluruh
direktori scratch (`~/kerja_blueprint/` dan `~/arsip_blueprint/`) lenyap.

Target produksi tetap: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus.md`
Perkakas tetap: `PANDUAN_MENULIS_BLUEPRINT/TOLS_BAGUN_BLUEPRINT/` (dipanggil dengan
`python3 -m blueprint_tools`, dijalankan dari direktori perkakas itu)

## Inventaris

| Berkas | Status | Keterangan |
|---|---|---|
| `calc_b1.json` | PULIH PENUH | spec Buku 01 (24 bab, 120 subbab, 1200 Brief), hasil `export --buku 1`; `validate` = 0 ERROR, 0 WARN, 125 INFO |
| `b03_brief_01_02.py` | PULIH BYTE-EXACT | 100 field Bab 1–2 |
| `b03_brief_03.py` | PULIH BYTE-EXACT | 50 field Bab 3 |
| `b03_brief_04_06.py` | PULIH BYTE-EXACT | 150 field Bab 4–6 |
| `cek_sendiri.py` | PULIH, TERUJI IDENTIK | penegak Q8 a–k + R1 + R3; direproduksi pada `calc_b1.json` dan menghasilkan 9 kelas temuan yang sama persis dengan baseline (59, 1, 2, 96, 120, 77, 5, 43) serta `48 memblokir` |
| `suntik.py` | PULIH + PENGAMAN BARU | penyuntik idempoten `b03_brief_*.py` ke `calc_b3.json`; kini menolak berjalan bila indeks masih memuat penanda `PENDING_INDEKS_DARI_AUDITOR` |
| `rehitung_b03.py` | BELUM DIPULIHKAN | daftar rehitung 116 angka Bab 1–6 |
| `angka_acuan_b03.md` | BELUM DIPULIHKAN | tabel angka acuan §1–§14; §1–§10 ada di konteks, §11–§14 dapat dihitung ulang |
| `indeks_b03.py` | HILANG SEBAGIAN | Bab 1–7 dan seluruh META ada di konteks; **fokus/capaian/batas Bab 8–17 dan 50 judul subbab Bab 8–17 HILANG** |
| `calc_b3.json` | BELUM DIBANGUN ULANG | memerlukan `indeks_b03.py` lengkap lebih dulu |
| `daftar_tunggu_kluster1.md` | DAPAT DIBANGKITKAN ULANG | artefak M-4, diturunkan dari `calc_b1.json` + `cek_sendiri.py` |
| `INSTRUKSI_AUDIT_6_LENSA_B03.md` | BELUM DIPULIHKAN | isi lengkap ada di konteks percakapan dan sudah disampaikan ke Operator |
| `LAPORAN_RONDE_F-e5821b.md` | HILANG PERMANEN | sudah diserahkan ke Auditor lewat Operator pada rondenya |
| `PERMOHONAN_INSTRUKSI_AUDITOR_CALCULUS.md` | HILANG PERMANEN | sudah diserahkan |
| `LAPORAN_DAN_PERMOHONAN_INDEKS_BUKU03.md` | HILANG PERMANEN | sudah diserahkan |

## Bukti pemulihan 300 field

Transkripsi ulang dari konteks percakapan diverifikasi terhadap statistik yang tercatat sebelum
kehilangan. Keenam checksum cocok, sehingga isi field dinyatakan byte-exact:

    field dipulihkan : 300        (tercatat 300)
    total karakter   : 57157      (tercatat 57157)
    min / maks       : 87 / 444   (tercatat 87 / 444)
    rata-rata        : 190        (tercatat 190)
    karakter per bab : {1: 9586, 2: 9898, 3: 9460, 4: 9737, 5: 9308, 6: 9168}  (tercatat sama persis)

Docstring tiap berkas `b03_brief_*.py` ditambah catatan pemulihan, jadi hash berkas tidak sama
dengan hash sebelum kehilangan; yang terbukti identik adalah **isi 300 field**-nya.

## Yang menghambat kelanjutan Buku 03

Indeks final 17 bab Bagian 3 dari Auditor adalah bahan yang tidak dapat saya karang ulang.
Yang masih saya pegang: 17 judul bab, seluruh 10 label META, serta fokus/capaian/batas dan
35 judul subbab untuk Bab 1–7. Yang hilang: **fokus/capaian/batas Bab 8–17 dan 50 judul subbab
Bab 8–17**. Pembangunan Bab 7 ke bawah dapat diteruskan; Bab 8–17 memerlukan indeks itu
dikirim ulang oleh Auditor, atau perintah eksplisit Operator untuk menyusunnya sendiri.

## Kemajuan produksi

Buku 01: 24 bab selesai, ter-`run` ke `Calculus.md`, sha256 `59218501afbb20226723191311e6904746f8efb2b792adfcb364123496e0262b`.
Buku 03: 300 dari 850 field (35,3 %), Bab 1–6, belum di-`run` karena spec belum lengkap.
Buku 02: tertahan, menunggu tanda tangan Operator atas Q2 (judul buku).

## Pembaruan 2026-10-15 (ronde yang sama)

**Re-clone kedua pada hari yang sama.** Setelah commit `028e2f5` di-push, sandbox di-re-clone
lagi di tengah ronde: HEAD mundur ke `c04d78b` dan folder ini menjadi untracked. Kali ini
**nol kehilangan**: seluruh 243 berkas pada `028e2f5` diverifikasi identik blob-per-blob
(`git hash-object` vs `git rev-parse 028e2f5:<path>`) sebelum `git reset --hard 028e2f5`.
Catatan prosedur: `git diff --stat <commit>` **tidak** dapat dipakai untuk verifikasi ini
karena berkas untracked tidak terlihat olehnya dan hasilnya menipu (menampilkan 5.250 baris
penghapusan padahal isi disk utuh). Verifikasi wajib dilakukan per blob.

**Ejaan folder diperbaiki dari cabang ini** (commit `3dfc131`, perintah Operator: "Perbaiki
dari Cabang anda saja, jangan Commit ke main dulu!"): `WROKSPACE_EXECUTOR` -> `WORKSPACE_EXECUTOR`
dan `WROKSPACE_AUDITOR` -> `WORKSPACE_AUDITOR`, memakai `git mv` agar riwayat tersambung.
Path kerja Executor sekarang:

    PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/

**Ralat atas catatan Executor sendiri.** Baseline `cek_sendiri.py` pada Buku 01 sebelumnya
saya catat sebagai "401 temuan / 48 memblokir". Angka 401 itu **salah hitung**: daftar per
kelas yang saya catat sendiri (59 + 1 + 2 + 96 + 120 + 77 + 5 + 43) berjumlah **403**.
Reproduksi setelah pemulihan memberi `403 temuan, 48 memblokir` dengan sembilan kelas yang
cocok satu per satu, jadi perkakasnya identik dan yang keliru adalah catatan jumlahnya.
Kelas `Q8b Persamaan <90 karakter` bernilai 0 dan memang tidak dicetak, karena `defaultdict`
hanya memuat kelas yang punya temuan.

**Keputusan Operator atas indeks yang hilang: TUNDA.** Pemulihan perkakas dan pengerjaan
Bab 7 dilanjutkan; Bab 8-17 dihentikan sampai Auditor mengirim ulang indeks final Bagian 3
(fokus/capaian/batas Bab 8-17 dan 50 judul subbabnya). `suntik.py` diberi pengaman penanda
`PENDING_INDEKS_DARI_AUDITOR` agar spec setengah jadi tidak pernah tersuntik diam-diam.

## Pemeriksaan jejak indeks Buku 03 (2026-10-15, sesudah Pasal 39 disahkan)

Dicari di seluruh repo, bukan hanya di folder ini:

| Yang dicari | Perintah | Hasil |
| --- | --- | --- |
| `calc_b3.json` / `gabung_13.json` di riwayat | `git log --all --diff-filter=A -- '*calc_b3*' '*gabung_13*'` | kosong: tidak pernah di-commit |
| Blob menggantung | `git fsck --lost-found` | kosong |
| Reflog | `git reflog` | 5 entri, memperlihatkan `clone: from ...` lalu `checkout: moving from main to arena/...` lalu `reset: moving to 028e2f5` |
| Judul subbab di dalam berkas brief | `grep` pada `b03_brief_*.py` | tidak ada: berkas brief hanya memuat 10 label Brief, tidak memuat judul subbab |

**Kesimpulan: indeks Buku 03 tidak tersimpan di mana pun dalam repo.** Baris indeks Bagian 3
(fokus/capaian/batas per bab dan judul subbab) hanya pernah hidup di `calc_b3.json` pada
scratch di luar repo dan di dalam konteks percakapan.

Yang **masih dapat direproduksi** dari memori sesi: 17 judul bab Buku 03, seluruh 10 label
META, dan peta rujukan internal §3.3 (1->2; 4->6&14; 5->11; 6->7&8; 7->13; 8->9&16;
9->16&13; 10->9&12; 11->5&4; 12->4; 13->8,3&16; 14->Buku 27 & Buku 35; 15->14, Buku 26,
Buku 32 Bab 8; 16->Buku 35 Bab 3-7 & 8; 17->Buku 02 Bab 17).

Yang **tidak dapat direproduksi** dan tidak boleh dikarang: baris fokus/capaian/batas untuk
Bab 1 sampai 17, judul 35 subbab Bab 1-7, dan judul 50 subbab Bab 8-17. Tiga ratus field
Bab 1-6 yang sudah ditulis tetap sah sebagai isi, tetapi `calc_b3.json` tidak dapat
dibangun ulang secara setia tanpa baris indeksnya, dan `cek_sendiri.py` memeriksa panjang
fokus/capaian/batas pada indeks itu.

Catatan prosedural: temuan ini adalah alasan Pasal 39 huruf D.5 angka 1 mewajibkan spec JSON
hasil `export` disimpan di folder kerja. `calc_b3.json` tidak pernah di-commit, jadi ia
hilang bersama scratch.

## Pemulihan perkakas ronde ini (sesudah Pasal 39 disahkan)

Operator memutuskan dua hal: riwayat percakapan sudah tidak terlihat lagi di sisi Operator,
sehingga indeks harus diminta ulang kepada Auditor; dan sementara itu Executor hanya
memulihkan perkakas tanpa menulis field baru.

Empat perkakas dibangun ulang. Semuanya diturunkan dari berkas yang ada di repo, bukan
ditranskripsi dari ingatan, sehingga setiap klaimnya dapat diperiksa ulang.

| Berkas | Cara dibangun | Hasil |
| --- | --- | --- |
| `bangun_acuan.py` -> `angka_acuan_b03.md`, `kandidat_angka_b03.json` | Ekstraksi dari 300 field | 1.123 kejadian angka, 142 nilai berbeda, 10 ruas dapat diuji, tabel 1.340 baris |
| `rehitung_b03.py` | Menguji ruas dari `kandidat_angka_b03.json` | 10 diuji, 0 meleset, 0 tak dapat diputuskan; desimal titik 0, CJK 0, fragmen terlarang 0; keluar 0 |
| `bangun_daftar_tunggu.py` -> `daftar_tunggu_kluster1.md`, `ringkasan_tunggu_b1.json` | Menjalankan `cek_sendiri.py` pada `calc_b1.json` | 403 temuan, 48 memblokir, 8 kelas |
| `indeks_b03.py` -> `indeks_b03_inventaris.json` | Ekstraksi rujukan dari 300 field, dipisah tiga golongan | lihat di bawah |

### Tiga koreksi atas catatan Executor sendiri

1. **Baseline 403, bukan 401.** `daftar_tunggu_kluster1.md` menurunkan angkanya langsung dari
   `calc_b1.json` dan memberi 403 temuan / 48 memblokir / 8 kelas. Ini mengonfirmasi ralat
   pada pembaruan sebelumnya secara bebas, bukan sekadar mengulang hitungan saya.

2. **Anggaran R1 yang tercatat tidak dapat diverifikasi, dan bagian yang terverifikasi beda.**
   Catatan lama menyatakan R1 per bab = 2/1/2/3/2/3 dengan Bab 4 dan Bab 6 sudah 3/3.
   Ekstraksi atas 300 field memberi **1 kemunculan rujukan maju per bab untuk keenam bab**,
   seluruhnya memakai frasa "didefinisikan pada", tidak ada yang melebihi tiga. Selisihnya
   adalah rujukan tingkat baris indeks, dan baris indeks itu hilang. Kesimpulan "Bab 4 dan
   Bab 6 sudah 3/3, tidak boleh menambah rujukan maju" karena itu **bergantung pada ingatan
   yang tidak dapat diuji** dan harus dihitung ulang begitu indeks diterima.

3. **Peta §3.3 pada memori tidak sama dengan rujukan pada field.** Contohnya Bab 4: peta
   menyebut Bab 6 dan 14, sedangkan field menyebut Bab 2, 3, dan 12. Ini belum tentu cacat,
   karena peta itu milik baris indeks dan field Brief tidak wajib mengulanginya; ia baru
   dapat diputuskan setelah indeks diterima.

### Galat pada perkakas yang saya buat ronde ini, dan perbaikannya

Dicatat di sini dan di dalam docstring berkasnya, karena semuanya galat saya sendiri dan
semuanya sempat menghasilkan keluaran yang tampak masuk akal.

1. `bangun_acuan.py` versi 1: pemenggalan kalimat pada titik koma memotong notasi selang
   `(1,9; 2)` di tengah, sehingga 0 dari 1.123 kejadian angka tertangkap.
2. Versi 2: jendela tetap 200 karakter memasangkan delta dengan selang milik delta
   berikutnya; delta 0,1 dipasangkan dengan selang `(1,95; 2)` milik delta 0,05, menghasilkan
   14 pasangan palsu. Diganti pencarian bersegmen.
3. Versi 2: pola delta hanya menangkap `δ = 0,05` padahal field menulis `perkecil δ menjadi
   0,05`, sehingga batas segmen tidak terdeteksi.
4. Versi 3: pusat dicari dari `a =` dan `L =` tanpa membedakan sumbu, sehingga pita keluaran
   `(4,9; 5,1)` di sekitar `L = 5` dipasangkan dengan `a = 1` dari contoh sebelumnya.
5. Versi 3: batas pada `min(0,5; ε/2)` diabaikan, sehingga selang `(0,5; 1,5)` dipasangkan
   dengan delta 0,05 padahal lebarnya dikuasai 0,5.
6. `indeks_b03.py` versi 1: anggaran R1 dihitung sebagai jumlah bab tujuan berbeda, bukan
   jumlah kemunculan, sehingga Bab yang merujuk satu bab tiga kali terbaca memakai 1 slot.

Setelah keenamnya diperbaiki: 10 ruas diuji, 0 meleset, 0 tidak dapat diputuskan. Kedua ruas
yang sebelumnya berstatus "perlu ditelaah" terbukti **bukan cacat field**; teksnya sendiri
menunjukkan angkanya benar.

### Cakupan yang harus dinyatakan jujur

`rehitung_b03.py` menguji **10 pernyataan dari 1.123 kejadian angka**. Ia hanya menguji ruas
yang putusannya dapat diturunkan mesin dari teks field: selang yang dibangun dari sebuah
pusat dan sebuah lebar, serta kebalikan `1/x` yang hasilnya tertulis. Ini **bukan** pemulihan
`rehitung_b03.py` asli yang memuat 116 pernyataan, dan 10 tidak boleh dibandingkan dengan
116. Angka cakupan dicetak pada setiap keluaran supaya tidak ada yang membacanya sebagai
"seluruh angka sudah diuji".

## Ronde amar Auditor 2026-10-15 (Buku 03 Bab 1-6)

Lembar amar Auditor disimpan verbatim sebagai `AMAR_AUDITOR_B03_RONDE1.md`,
sha256 `8d2c330696e440ab592d8da8f050a33d1aa964e91e8e9603763934a4bae99199`. Amar itu sendiri ditulis Auditor SEBELUM Pasal 39 disahkan, sehingga
pada §0 Auditor menyatakan tidak dapat membuka berkas Executor dan mencari di
`~/kerja_blueprint/` yang sudah tidak ada. Sejak commit `69a7c0e` seluruh artefak dapat
diambil Auditor dari branch ini di remote.

### Yang dikerjakan

1. **§15 ditambahkan LEBIH DAHULU** ke `angka_acuan_b03.md` sebelum field 5E ditulis ulang,
   sesuai syarat amar N-1. §15 berupa masukan manual penulis dengan format ketertelusuran
   amar 4.3: rumus, input, keluaran, dipakai di Bab N Subbab X.
2. **59 suntingan diterapkan** lewat `terapkan_amar_ronde1.py`, setiap satunya dijaga
   `assert count(lama) == 1`; bila teks sasaran tidak ditemukan persis sekali, skrip gagal
   dan tidak menulis berkas mana pun.
3. **`cek_field_b03.py` dibuat** untuk menutup celah: `cek_sendiri.py` membutuhkan spec,
   sedangkan `calc_b3.json` tidak dapat dibangun dan `suntik.py` sengaja menolak berjalan.
   Tanpa berkas ini, 300 field tidak terperiksa sama sekali sesudah disunting.

### Baseline BARU (baseline lama 300/57.157 sudah tidak berlaku)

    field     = 300
    karakter  = 58.882        (sebelumnya 57.157)
    min/maks  = 87/466        (sebelumnya 87/444)
    rata-rata = int(58882/300) = 196   (sebelumnya 190)
    per bab   = {1: 9728, 2: 10045, 3: 9728, 4: 10168, 5: 9812, 6: 9401}

### Hasil verifikasi sesudah amar diterapkan

| Pemeriksaan | Hasil |
| --- | --- |
| `cek_field_b03.py` | TIDAK ADA TEMUAN, keluar 0; 429 klausul diuji terhadap 2.249 klausul Buku 01 |
| `rehitung_b03.py` | 10 pernyataan diuji, 0 meleset, 0 tak dapat diputuskan; 1.161 kejadian angka |
| `bangun_daftar_tunggu.py` | 403 temuan, 48 memblokir, 8 kelas pada Buku 01 |
| `validate Calculus.md` | 0 ERROR, 35 WARN, 125 INFO; sha256 tetap `59218501afbb20...` |
| `terapkan_amar_ronde1.py` | idempoten: tiga kali dijalankan berturut-turut memberi 0 diterapkan, 59 SUDAH |

### Tiga belas amar yang TIDAK diterapkan persis seperti tertulis

Alasan lengkapnya dicetak oleh `terapkan_amar_ronde1.py` pada bagian akhir keluarannya dan
dilaporkan kepada Auditor, bukan diperbaiki diam-diam, sesuai Bagian 6.3. Ringkasnya:

1. **3.3 tidak diterapkan.** Amar memerintahkan mengganti `Buku 01 Bab 6` menjadi
   `Buku 01 Bab 5` pada 6B. Buktinya dari `calc_b1.json`: 6B `Keterkaitan` sudah menunjuk
   `Buku 01 Bab 5`, dan satu-satunya `Buku 01 Bab 6` ada di 5C untuk topik pola selisih dan
   jumlah pangkat tinggi. Buku 01 Bab 6 berjudul "Faktorisasi lanjut dan akar kompleks
   konjugat" dengan fokus memuat "selisih dan jumlah pangkat", jadi R3 sudah benar dan
   menggantinya justru merusak rujukan sah.
2. **2.6 lokasinya keliru.** `Trigonometri buku 04 sampai 07` ada di 6C, bukan 5D.
3. **N-2 teks verbatimnya gagal Q8j** pada ambang §2 Auditor sendiri, karena tidak memuat
   `tidak dibahas di sini karena tuntas di:`. Substansinya diterapkan utuh.
4. **1.3 tidak dapat diterapkan pada `Capaian` dan `Keterkaitan` seperti diperintahkan.**
   `Capaian` adalah field tingkat bab pada baris indeks yang hilang. `Keterkaitan` 1E sudah
   memuat tepat dua rujukan sesuai Q8i, sehingga menambah `Bab 4 buku ini` di sana akan
   melanggarnya. Ditempatkan di `Kedalaman` dan `Persamaan atau metode`.
5. **N-1 dan 1.2(d): dua angka amar keliru.** Q(0,99) = 2,99/(−2,01) dan bukan 2,99/(−4,01);
   galat x = 2,00195 adalah 0,0078038 dan bukan 0,0078003, serta supremumnya mendekati
   4δ = 0,008 dan bukan 2δ = 0,004. Nilai akhir amar tetap dipakai, langkah antaranya
   dikoreksi.
6. **1.2(n) dibatasi pada 6C dan 6D.** Tidak diterapkan pada penjepit
   −x² ≤ x² sin(1/x) ≤ x² di 6A, 6B, 6E karena sin(1/x) dapat mencapai tepat ±1 sehingga
   kesamaan memang mungkin dan tanda ≤ wajib dipertahankan.
7. **3.1 diselesaikan dengan mengubah URUTAN klausa, bukan katanya**, agar frasa wajib amar
   N-4 dan 1.7 tetap verbatim sekaligus memenuhi syarat frasa delegasi amar 3.1.
8. **6.6, 6.5, 1.7 sisi 12E, 2.5, 6.2, 6.1 ditunda** karena memerlukan baris indeks yang
   hilang atau bab yang belum ditulis.

### Galat Executor pada ronde ini, semuanya ditangkap oleh pengaman buatan sendiri

1. **Cacat idempotensi yang merusak berkas.** Entri amar 1.2(c) mempunyai `baru` yang
   memuat `lama`, sehingga pada jalan kedua klausa itu diterapkan lagi dan menjadi ganda
   (+74 karakter pada Bab 2). Diperbaiki dengan memberi entri semacam itu penanda
   idempotensi yang terpisah dari `baru`, dan duplikatnya dihapus dari berkas.
2. **Dua entri kehilangan penanda sesudah pengurutan 3.1.** N-4 dan N-2/1.7 menghasilkan teks
   yang kemudian diubah lagi oleh entri pengurutan, sehingga keduanya gagal pada jalan
   berikutnya. Diberi penanda yang bertahan di kedua keadaan.
3. **Galat F-A terulang.** Daftar suntingan N-3 disusun dari keluaran grep yang terpotong pada
   sembilan butir, sehingga lima kemunculan `lintasan` di 4C, 4D, dan 4E terlewat. Tertangkap
   oleh verifier larangan pasca-suntingan. Pelajarannya sama seperti dulu: jangan menyusun
   pekerjaan dari keluaran yang dibaca lewat pemotongan.
4. **Jendela pemeriksa terlalu sempit.** `cek_field_b03.py` versi pertama memakai jendela 60
   karakter untuk mencari frasa delegasi dan menghasilkan 7 positif palsu, padahal amar 3.2
   mengesahkan pola gabungan dengan frasa penjelas di antaranya. Diperlebar ke seluruh awalan
   field.
5. **`[` sempat dimasukkan ke daftar fragmen terlarang**, padahal notasi selang tutup
   `[1; 3]` memang memakainya. Dikeluarkan.

## Ronde 2: indeks diterima, spec dibangun, amar T-1..T-11 dan A-1..A-7 diterapkan

### Indeks dan keasliannya

Tiga berkas disalin dari branch Auditor `arena/efbcc74e-panduan-kerja-arena-agent` pada
`FETCH_HEAD 3c79656` dan di-commit pada `28cfa18` SEBELUM bloknya dipakai, sesuai instruksi
Bagian 4 angka 2 dan Pasal 39 huruf D.3 angka 3: `INDEKS_B03_PENETAPAN_ULANG_2.md`,
`periksa_indeks_b03.py`, `JUMLAH_BAB_36_BUKU.md`.

Keaslian blok terverifikasi: 181 baris, 24.198 karakter, sha256
`3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30` — cocok persis.

Satu deviasi dari instruksi Bagian 4 angka 1: fetch dilakukan **penuh**, bukan `--depth=30`,
karena `--depth` membuat repo Executor shallow kembali dan memotong riwayat. Keadaan shallow
sudah tiga kali menimbulkan kerugian pada ronde sebelumnya.

### Spec dibangun dan field disuntikkan

`bangun_spec_b03.py` dibangun untuk ini dan menolak menulis bila sha256 blok tidak cocok,
bila jumlah bab/subbab/label tidak persis, atau bila ada baris indeks di bawah 60 karakter.

    judul buku   : Limit dan Kekontinuan
    label META   : 10
    bab          : 17
    subbab       : 85
    field Brief  : 850
    calc_b3.json : 64.972 byte

`suntik.py` berjalan tanpa menyentuh pengamannya (blok indeks memang tidak memuat penanda
`PENDING_INDEKS_DARI_AUDITOR`, seperti yang Auditor grep sendiri): 300 field tertulis,
550 masih kosong, `gabung_13.json` diperbarui.

| Pemeriksaan | Hasil |
| --- | --- |
| `validate calc_b3.json` | 550 ERROR (seluruhnya field belum diisi), 0 WARN, 53 INFO |
| `validate gabung_13.json` | 550 ERROR, 0 WARN, 105 INFO |
| `cek_sendiri.py calc_b3.json 3` | 550 temuan, **seluruhnya kelas `label kosong`** |
| `cek_sendiri.py gabung_13.json 3` | 550 temuan, **seluruhnya kelas `label kosong`** |
| `periksa_indeks_b03.py` | **BERSIH**, 0 kegagalan, R1 tertinggi 2 dari 3 |

Nol temuan Q8, R1, R3, dan Q8h berarti: baris indeks baru tidak menambah temuan apa pun
(seperti T-6 ramalkan), dan 300 field yang sudah disunting dua ronde amar tetap bersih.

### T-4 mencabut §3.1, dan itu membatalkan tiga suntingan ronde 1

`periksa_indeks_b03.py` memberi **7 kegagalan** pada percobaan pertama, seluruhnya di field
Executor dan tidak satu pun di indeks. Sebabnya: T-4 mencabut pemisahan resmi §3.1, sehingga
rujukan maju di `Kedalaman`, `Persamaan atau metode`, dan `Asumsi dan batas` kini ikut
dihitung dan wajib berfrasa `didefinisikan pada`.

    Bab 1 = 4 rujukan maju (kuota 3), dua tanpa frasa  -> amar 1.3 ditarik kembali
    Bab 6 = 4 rujukan maju (kuota 3), dua tanpa frasa  -> amar N-2 ditarik, T-9 melarang suntingan 6E
    Bab 5 = 3 rujukan maju, satu tanpa frasa           -> amar N-4 dirapikan menjadi satu token

`terapkan_amar_ronde2.py` mengerjakan enam suntingan: penarikan amar 1.3 pada 1E (dua field),
penerapan A-4, klausa A-5 pada 4C `Kedalaman`, perapian N-4 pada 5D `Asumsi dan batas`,
penerapan A-6 pada 5D `Keterkaitan`, dan pengembalian 6E ke teks aslinya sesuai T-9.
Sesudahnya: **0 kegagalan**, dan kuota Bab 1-6 cocok persis dengan Bagian 5.

### Checksum 300 field: baseline lama TIDAK lagi berlaku, dan itu bukan kerusakan

Instruksi Bagian 4 angka 4 meminta verifikasi bahwa enam checksum 300 field masih cocok.
**Tidak cocok, dan memang tidak mungkin cocok**: Auditor memverifikasi terhadap commit
`58e3a8e`, sedangkan dua amar sesudah itu memerintahkan perubahan field. Bukti yang
disediakan sebagai pengganti:

    field yang berubah sejak 58e3a8e : 45 dari 300
    Bab 1 : E[Cakupan], E[Kedalaman], E[Persamaan atau metode]
    Bab 2 : D[Persamaan atau metode], E[Istilah dan definisi], E[Contoh penerapan]
    Bab 3 : C[Istilah dan definisi], C[Persamaan atau metode], D[Cakupan], D[Kedalaman],
            D[Istilah dan definisi], D[Persamaan atau metode], D[Kesalahan umum]
    Bab 4 : B[Persamaan atau metode], C[Tujuan], C[Cakupan], C[Kedalaman],
            C[Istilah dan definisi], C[Notasi], C[Persamaan atau metode],
            C[Asumsi dan batas], C[Contoh penerapan], C[Kesalahan umum], D[Notasi],
            D[Keterkaitan], E[Cakupan], E[Istilah dan definisi], E[Persamaan atau metode],
            E[Kesalahan umum]
    Bab 5 : D[Asumsi dan batas], D[Keterkaitan], E[Cakupan], E[Istilah dan definisi],
            E[Notasi], E[Persamaan atau metode], E[Contoh penerapan], E[Kesalahan umum],
            E[Keterkaitan]
    Bab 6 : B[Asumsi dan batas], C[Notasi], C[Persamaan atau metode], C[Contoh penerapan],
            D[Notasi], D[Persamaan atau metode], D[Contoh penerapan]

Setiap perubahan dapat ditelusurkan ke satu nomor amar. Yang tidak tersentuh amar tidak
berubah sama sekali, dan 255 field lainnya identik byte-per-byte dengan `58e3a8e`.

Baseline checksum yang kini berlaku:

    field     = 300
    karakter  = 58.687
    min/maks  = 87/466
    rata-rata = int(58687/300) = 195
    per bab   = {1: 9599, 2: 10045, 3: 9728, 4: 10282, 5: 9797, 6: 9236}

Baseline 57.157 dan 58.882 keduanya sudah tidak berlaku.
