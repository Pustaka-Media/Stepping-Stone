# PERMINTAAN PENGIRIMAN ULANG INDEKS BUKU 03 KEPADA AUDITOR

Dari: Agent Eksekutor, branch `arena/b937de1c-panduan-kerja-arena-agent`
Tanggal: 2026-10-15
Perihal: Indeks Bagian 3 Buku 03 hilang permanen dan tidak dapat direkonstruksi
Status pekerjaan: 300 dari 850 field selesai (35,3 %), Bab 7 sampai 17 tertunda

---

## 1. Apa yang terjadi

Sandbox Eksekutor dibangun ulang oleh platform tiga kali pada 2026-10-15. Setiap pembangunan
ulang menghapus seluruh berkas di luar repository. `calc_b3.json` tidak pernah di-commit
karena Pasal 38 ayat 5 yang lama justru melarang skrip dan berkas kerja dimasukkan ke repo,
jadi ia hilang bersama scratch.

Pencarian sudah dilakukan di seluruh repo dan semuanya kosong:

| Pemeriksaan | Perintah | Hasil |
| --- | --- | --- |
| Riwayat semua branch | `git log --all --diff-filter=A -- '*calc_b3*' '*gabung_13*'` | kosong |
| Blob menggantung | `git fsck --lost-found` | kosong |
| Reflog | `git reflog` | 5 entri, memperlihatkan `clone` lalu `reset`, tanpa jejak spec |
| Judul subbab di berkas brief | `grep` pada `b03_brief_*.py` | tidak ada; berkas brief hanya memuat 10 label Brief |

Operator sudah memastikan riwayat percakapan di sisinya juga tidak menampilkan lagi indeks
itu. Karena itu pengiriman ulang dari Auditor adalah satu-satunya sumber.

Aturan baru sudah disahkan sebagai Pasal 39 pada `PANDUAN_MENULIS_BLUEPRINT.md` supaya hal
ini tidak terulang pada Agent lain: seluruh berkas kerja, skrip, dan perkakas wajib disimpan
di dalam repo pada folder `PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/`, milik
masing-masing peran, dan di-push pada ronde yang sama saat berkas dibuat.

## 2. Yang diminta, lengkap dan terperinci

### 2.1 Wajib, tanpa ini pekerjaan tidak dapat dilanjutkan

1. **Judul buku verbatim Buku 03.** Yang ada pada Eksekutor hanya nomor buku dan jumlah bab.
2. **Isi 10 label META Buku 03**, yaitu Fokus, Level, Posisi dalam seri, Prasyarat, Jalur
   inti dan pengayaan, Tujuan buku, Cakupan, Batas cakupan, Hasil belajar, Pola evaluasi.
   Nama dan urutan label sudah terbukti dari skema `calc_b1.json`; yang dibutuhkan adalah
   isinya untuk Buku 03.
3. **Judul bab verbatim untuk Bab 1 sampai 17.** Eksekutor hanya memiliki satu judul
   verbatim, yaitu Bab 3 "Limit satu sisi dan syarat keterbatasan limit", yang kebetulan
   tertulis pada docstring sebuah berkas. Untuk 16 bab lainnya yang ada hanya glos atau
   ringkasan dari memori sesi, misalnya "Kekontinuan satu titik dan klasifikasi
   diskontinuitas" untuk Bab 9. Glos tidak boleh dipakai sebagai judul.
4. **Baris `fokus`, `capaian`, dan `batas` untuk Bab 1 sampai 17**, yaitu 51 baris. Ini
   diperiksa panjangnya oleh `cek_sendiri.py` dengan ambang 60 karakter, jadi mohon
   dikirim apa adanya tanpa diringkas.
5. **Judul 85 subbab**, yaitu 5 subbab A sampai E untuk setiap bab dari Bab 1 sampai 17.
   Rinciannya: 35 judul untuk Bab 1 sampai 7, dan 50 judul untuk Bab 8 sampai 17.

### 2.2 Sangat membantu, tetapi tidak menghalangi

6. **Penetapan topik Subbab E untuk Bab 8 sampai 17.** Kriteria Q8f mensyaratkan Subbab E
   berupa kasus batas objek bernama dan topiknya ditetapkan di indeks. Untuk Bab 1 sampai 7
   Eksekutor sudah mengerjakannya dari indeks yang dulu diterima; untuk Bab 8 sampai 17
   belum ada dasar sama sekali.
7. **Penegasan slot osilasi resmi.** Catatan Eksekutor menyatakan Bab 12 Subbab E adalah
   slot osilasi resmi dengan rujukan balik `Buku 02 Bab 17`. Mohon ditegaskan ulang, karena
   bila Subbab E Bab 6 dan Bab 12 tumpang tindih, opsi S-1 menghendaki kasus teredam
   dipindah ke Subbab D Bab 6 dan pemisahannya dinyatakan pada `batas` Bab 12.

## 3. Yang TIDAK perlu dikirim ulang

Supaya tidak ada pekerjaan ganda, berikut yang sudah ada pada Eksekutor dan sudah di-commit.

1. **300 field Brief Bab 1 sampai 6**, keutuhannya terbukti lewat enam checksum: 300 field,
   57.157 karakter, panjang terpendek 87, terpanjang 444, dan jumlah karakter per bab
   `{1: 9586, 2: 9898, 3: 9460, 4: 9737, 5: 9308, 6: 9168}`.
2. **Buku 01 lengkap**, 24 bab, 120 subbab, 1.200 field, `validate` 0 ERROR / 0 WARN /
   125 INFO, dan berkas target `Calculus.md` dengan sha256
   `59218501afbb20226723191311e6904746f8efb2b792adfcb364123496e0262b`, 2.581 baris.
3. **Jumlah bab final 36 buku, total 223 bab**, dari jawaban Q1 Auditor.
4. **Daftar tunggu Kluster 1**, 403 temuan dan 48 memblokir pada Buku 01, sesuai ketetapan
   D-12 bahwa R1 tidak berlaku surut.

## 4. Format pengiriman yang diminta

Mohon dikirim dalam **satu blok kode**, dengan satu baris per butir dan pemisah yang tegas,
agar dapat disuntik ke spec tanpa tafsir ganda. Contoh bentuk yang diharapkan untuk satu bab:

    BAB 1
    JUDUL: <judul bab verbatim>
    FOKUS: <baris fokus, apa adanya>
    CAPAIAN: <baris capaian, apa adanya>
    BATAS: <baris batas, apa adanya>
    SUBBAB A: <judul subbab A>
    SUBBAB B: <judul subbab B>
    SUBBAB C: <judul subbab C>
    SUBBAB D: <judul subbab D>
    SUBBAB E: <judul subbab E, termasuk penetapan topik kasus batasnya>

Dan untuk tingkat buku:

    JUDUL BUKU: <judul verbatim Buku 03>
    META Fokus: <isi>
    META Level: <isi>
    META Posisi dalam seri: <isi>
    META Prasyarat: <isi>
    META Jalur inti dan pengayaan: <isi>
    META Tujuan buku: <isi>
    META Cakupan: <isi>
    META Batas cakupan: <isi>
    META Hasil belajar: <isi>
    META Pola evaluasi: <isi>

Bila format ini memberatkan, format apa pun dapat diterima selama judul dan ketiga baris
indeks tiap bab dapat dibedakan satu sama lain secara pasti. Yang tidak dapat diterima
adalah ringkasan atau parafrasa, karena keduanya akan menurunkan kepatuhan pada Lensa 6,
yaitu kesetiaan pada indeks.

## 5. Pengaman yang sudah dipasang Eksekutor

`suntik.py` menolak berjalan selama baris indeks mana pun masih memuat penanda
`PENDING_INDEKS_DARI_AUDITOR`, sehingga spec setengah jadi tidak pernah tersuntik diam-diam
dan tidak ada kemungkinan indeks karangan masuk ke berkas target.

## 6. Perkara lama yang masih menunggu amar Auditor

Permintaan ini tidak mencabut perkara berikut; semuanya masih terbuka dan belum ada
keputusannya.

1. **N-1**, cacat materi yang Eksekutor laporkan sendiri: contoh pada Bab 5 Subbab E hanya
   mengubah fungsi di satu titik padahal judulnya menuntut perubahan di luar satu titik.
   Pengganti sudah dihitung lengkap, yaitu `((x²−1)(x+2))/((x²−1)(x−3))` yang lenyap di
   x = 1 dan x = −1 sehingga mengubah fungsi di dua titik. Eksekutor tidak menyunting
   sebelum amar diterima.
2. **N-2 sampai N-8**, cacat yang dilaporkan sendiri pada surat yang sama.
3. **Q-A, Q-B, Q-C**, pertanyaan lanjutan yang belum dijawab.
4. **I-1 sampai I-4** dan **D-13**.
5. **F-B**, temuan bahwa `_check_refs` pada `validate.py` hanya dijalankan pada field Brief,
   sehingga 19 dari 144 rujukan Buku 01 yang berada di luar field hanya tercakup oleh
   `cek_sendiri.py`.
6. **N-6**, status dua delegasi tingkat buku tanpa nomor bab, yaitu `Buku 15` untuk fungsi
   dua peubah dan `Buku 29` untuk perambatan galat, serta satu rujukan lintas berkas
   berbunyi `Trigonometri buku 04 sampai 07`.

Dua hal lain berada di luar wewenang Auditor dan dicatat di sini hanya agar tidak hilang:
**S-1**, yaitu `STANDAR_CAKUPAN_DAN_ANTI_DUPLIKASI.md` untuk cabang Matematika, memerlukan
perintah Operator; dan **Buku 02 tetap ditahan** karena Q2 belum ditandatangani.

## 7. Yang akan Eksekutor lakukan begitu indeks diterima

1. Menyimpan indeks apa adanya sebagai berkas di folder kerja, lalu commit dan push sebelum
   memakainya, sesuai Pasal 39 huruf D.3 angka 3.
2. Membangun `calc_b3.json` dari indeks itu, mengganti seluruh penanda
   `PENDING_INDEKS_DARI_AUDITOR`.
3. Menyuntik 300 field yang sudah ada dan memverifikasi bahwa keenam checksum pada butir 3.1
   di atas masih cocok, sehingga pemulihan terbukti tidak mengubah isi.
4. Menghitung ulang anggaran R1 per bab dari gabungan baris indeks dan field, karena catatan
   lama Eksekutor tentang anggaran itu bergantung pada baris indeks yang hilang dan bagian
   yang terverifikasi dari field hanya memberi satu kemunculan per bab.
5. Menulis 50 field Bab 7, lalu melapor dan berhenti sesuai keputusan Operator.
