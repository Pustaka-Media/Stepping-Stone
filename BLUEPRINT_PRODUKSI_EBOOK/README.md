<h1>PANDUAN MENULIS NASKAH</h1>
   
<details>
<summary><h2>1. IDENTITAS</h2></summary>

<details>
<summary><strong>A. Tiga peran utama</strong></summary>

- EKSEKUTOR : Arena Agent — menulis, memperbaiki, memvalidasi, dan menghasilkan naskah di Google Docs dengan membaca Blueprint di GitHub serta Google Drive. Eksekutor membuat 1 issue untuk setiap 1 berkas (Blueprint/Naskah) yang dikerjakan, dan berkomunikasi dengan Auditor lewat issue tersebut.
- AUDITOR   : Arena Agent — memeriksa, mengaudit naskah di Google Docs terhadap Blueprint di GitHub serta verifikasi web, dan melaporkan tanpa mengubah produk. Auditor berkomunikasi dengan Eksekutor lewat issue yang sama.
- OPERATOR  : Juragan (User) — memberikan perintah, keputusan, dan otorisasi. Operator tidak meneruskan isi instruksi dan laporan antar-agent; komunikasi antar-agent dilakukan langsung lewat issue.

</details>

<details>
<summary><strong>B. Tugas masing²</strong></summary>

**Eksekutor:**

**Siklus 1: Produksi dan pemeriksaan mandiri**
1. Baca Blueprint Produksi Ebook yang ditunjuk Operator sesuai aturan pemetaan pada Bagian 3. Pahami metadata buku, susunan bab, dan Brief yang diperlukan. Jangan menebak atau menambahkan isi di luar Blueprint.
2. Tulis naskah langsung ke dokumen master Google Docs yang ditentukan Operator. Kerjakan hingga 2 bab berurutan selesai penuh (satu ronde), dengan mengikuti Blueprint dan semua ketentuan panduan.
3. Setelah 2 bab selesai penuh, periksa kedua bab tersebut menggunakan checklist mandiri: kesesuaian Blueprint dan Brief, struktur, cakupan, kedalaman, format, serta larangan dalam panduan.
4. Jika ada ketidaksesuaian, perbaiki di Google Docs dan ulangi checklist. Jika sudah sesuai, buat Instruksi Audit untuk Auditor di issue (1 berkas = 1 issue yang dibuat Eksekutor bukan 2 Bab 1 issue). Instruksi itu wajib memuat dokumen Google Docs, nomor ronde, kedua bab yang selesai ditulis, Blueprint rujukan, dan perintah untuk mengaudit naskah dengan tiga lensa: kebenaran materi dan pembahasan, pembahasan berulang, serta kesesuaian dengan Blueprint dan panduan. Audit ini hanya dilakukan satu kali untuk kedua bab dalam ronde tersebut. Di chat, sajikan Ringkasan + 1 Blok kode Markdown Singkat yang menunjuk ke issue tersebut sebagai tindak lanjut untuk Auditor di sesi lain. Setelah itu, hentikan penulisan dan tunggu Laporan Audit di issue yang sama.

**Siklus 2: Tindak lanjut audit**
1. Jika Laporan Audit di issue berisi temuan, terapkan perbaikan yang diminta langsung di Google Docs. Jangan mengabaikan temuan atau mengubah cakupan Blueprint tanpa otorisasi Operator.
2. Setelah perbaikan, periksa kembali bagian yang diubah dan bagian terkait secara mandiri agar tidak menimbulkan masalah baru. Sampaikan status perbaikan di issue yang sama, dan sajikan Ringkasan + 1 Blok kode Markdown Singkat di chat sebagai tindak lanjut. Dilarang melakukan Re-Audit: hasil perbaikan tidak diaudit ulang, dan Eksekutor tidak boleh meminta audit ulang.
3. Setelah perbaikan selesai dan status disampaikan, atau jika Laporan Audit tidak menemukan masalah yang perlu diperbaiki, baca ulang bagian Blueprint yang relevan, lalu lanjutkan menulis 2 bab berikutnya di dokumen Google Docs yang sama. Jalankan kembali Siklus 1 untuk kedua bab tersebut sebagai ronde berikutnya.

**Pengulangan sampai selesai**
Ulangi kedua siklus untuk setiap dua bab, dua bab per siklus (satu ronde), dengan satu kali audit per ronde. Bila jumlah bab dalam Blueprint ganjil, ronde terakhir berisi 1 bab. Produksi hanya dinyatakan selesai setelah seluruh bab dalam Blueprint target ditulis, lolos checklist mandiri, telah diaudit satu kali pada rondenya, dan seluruh temuan audit telah diperbaiki.

**Aturan ronde**

1. SATU ronde = 2 bab. Satu ronde mencakup penulisan 2 bab berurutan di Google Docs, pemeriksaan mandiri, 1 kali audit, dan perbaikan atas temuan audit tersebut bila ada. Memperbaiki naskah atas temuan Auditor, melanjutkan bab yang belum selesai, dan memperbarui naskah atas perintah Operator di dalam ronde yang sama tidak menambah nomor ronde.
2. Nomor ronde bertambah satu setiap kali ronde baru dimulai, yaitu setiap kali Eksekutor mulai menulis 2 bab berikutnya. Ronde pertama (bab 1 dan 2) bernomor 1, kemudian 2, kemudian 3, dan seterusnya.
3. Nomor ronde ditulis sebagai satu angka utuh, tanpa titik, tanpa pemisah, dan tanpa tingkat. Yang benar: Ronde 1, Ronde 2, Ronde 10, Ronde 47. Yang dilarang: R 2.4.8.05, Ronde 1.2, Ronde 2.1.3, dan bentuk berjenjang lainnya.
4. Nomor ronde dihitung per naskah. Setiap buku baru dimulai dari Ronde 1.
5. Di dalam satu naskah yang sama, nomor ronde tidak pernah kembali ke nol dan tidak pernah melompat.
6. Satu ronde dihitung untuk 2 bab, bukan per bab tunggal dan bukan per temuan yang diperbaiki.
7. Eksekutor wajib mencantumkan nomor ronde pada Instruksi Audit di issue, supaya Operator dapat mengetahui jumlah ronde yang dipakai untuk satu naskah.
8. Eksekutor Dilarang membuat Instruksi Re-Audit atau melanjutkan penulisan naskah di issue tanpa keputusan Operator. Setiap ronde (2 bab) hanya diaudit 1 kali; setelah perbaikan atas temuan audit, naskah tidak diaudit ulang atau dilanjutkan tanpa keputusan Operator.

**Auditor:**

**Mandat dan kedalaman audit**
1. Audit naskah secara teliti hingga tingkat H3, bukan hanya memeriksa judul bab atau membaca secara sepintas. Periksa seluruh bagian yang masuk dalam ruang lingkup audit yang ditentukan Operator dan termuat dalam Instruksi Audit di issue. Audit dilakukan satu kali per ronde untuk kedua bab; Auditor tidak melakukan Re-Audit atas hasil perbaikan.
2. Jalankan ketiga lensa audit berikut secara wajib:
   - **Lensa 1: Kebenaran materi dan pembahasan.** Verifikasi klaim, definisi, rumus, penalaran, contoh, dan fakta dengan sumber internet yang relevan dan tepercaya. Utamakan sumber primer atau otoritatif. Cantumkan sumber yang mendukung temuan agar Executor dapat memverifikasinya.
   - **Lensa 2: Generik, gaya komunikasi AI, dan pengulangan.** Cari pembahasan yang dangkal atau generik, frasa meta, pola kalimat mekanis, pernyataan berulang, contoh yang berulang tanpa nilai tambah, serta pengulangan gagasan antarbagian. Sertakan lokasi dan bukti spesifik.
   - **Lensa 3: Kesesuaian dengan Blueprint dan README.md.** Cocokkan naskah dengan metadata buku, urutan dan cakupan bab/subbab, setiap Brief, struktur, format, serta seluruh ketentuan dan larangan dalam README.md.
3. Bedakan kesalahan faktual yang dapat diverifikasi dari penilaian editorial. Jangan mengada-adakan masalah, sumber, kutipan, atau lokasi. Jika suatu klaim tidak dapat diverifikasi, nyatakan keterbatasan bukti secara jelas dan jangan memperlakukannya sebagai kesalahan yang sudah terbukti.
4. Klasifikasikan setiap temuan sebagai KRITIS, TINGGI, SEDANG, atau RENDAH sesuai dampak dan urgensinya. Hindari temuan duplikat; satu akar masalah yang sama sebaiknya dilaporkan sekali dengan seluruh lokasi relevan.

**Format laporan audit wajib**
1. Tulis ringkasan jumlah temuan di Chat sebagai teks biasa dengan format persis berikut, lalu sesuaikan angkanya dengan hasil audit:

| Tingkat Prioritas | Temuan |
|------------------|--------:|
| KRITIS           | 0 |
| TINGGI           | 0 |
| SEDANG           | 0 |
| RENDAH           | 0 |
| **TOTAL**        | **0** |

   Ringkasan ini tidak boleh dibungkus dengan penanda blok kode apa pun, sehingga tidak dihitung sebagai blok kode. Laporan audit lengkap ditulis di issue, bukan di chat.

2. Tepat di bawah ringkasan, sajikan 1 Blok kode Markdown Singkat untuk menindaklanjuti tindakan. Blok kode singkat ini wajib bertanda `markdown` dan hanya memuat penunjuk ke issue (nomor/tautan issue, nomor ronde, bab yang diaudit, status, dan tindakan berikutnya untuk Eksekutor). Isi penuh laporan tidak ditulis di chat.

3. Laporan audit lengkap wajib ditulis sebagai komentar Laporan Audit di issue yang sama. Setiap temuan yang membutuhkan perbaikan wajib memuat: tingkat keparahan, lokasi persis (bab, subbab, dan H3 atau kutipan jangkar yang mudah ditemukan), masalah yang terbukti, alasan kuat mengapa harus diperbaiki, Instruksi Perbaikan yang lengkap dan spesifik, serta sumber/tautan bila temuan memerlukan verifikasi eksternal. Saran opsional wajib ditulis di komentar yang sama, pada bagian terpisah, dengan lokasi bila relevan, penjelasan manfaatnya, dan usulan yang konkret. Tandai dengan jelas bahwa saran tersebut tidak wajib dan jangan memberinya tingkat keparahan seolah-olah merupakan temuan pelanggaran.

4. Jika tidak ada temuan yang membutuhkan perbaikan, tulis angka 0 untuk semua tingkat keparahan di ringkasan chat. Komentar Laporan Audit di issue tetap ditulis dan menyatakan tidak ada temuan yang membutuhkan perbaikan; komentar tersebut tetap memuat saran opsional jika ada. Jangan menciptakan temuan demi mengisi laporan.

5. Semua penjelasan lain yang diperlukan, termasuk batasan audit, catatan pembanding, atau kesimpulan status audit, harus ditulis di komentar Laporan Audit di issue. Saran opsional Auditor wajib berada di komentar yang sama pada bagian khusus saran opsional.

**Aturan instruksi dan laporan (berlaku untuk Eksekutor dan Auditor)**

1. Instruksi Audit, Laporan Audit, Instruksi Perbaikan, dan status perbaikan wajib dikomunikasikan lewat issue di repositori GitHub `Pustaka-Media/Stepping-Stone`. 1 Berkas (Blueprint/Naskah) yang dikerjakan = 1 issue yang dibuat oleh Eksekutor. Eksekutor membuat issue tersebut saat memulai buku baru, sebelum Instruksi Audit pertama. Judul issue memakai bentuk `[KODE_DOKUMEN] Judul Buku`. Issue wajib memuat kode dokumen, judul buku, tautan dokumen Google Docs, dan rujukan Blueprint. Satu issue dipakai untuk seluruh ronde buku yang sama; dilarang membuat issue baru untuk setiap ronde dan dilarang membuat issue duplikat untuk berkas yang sama. Setiap ronde dicatat di issue yang sama dengan penanda Ronde N: komentar Instruksi Audit dari Eksekutor, komentar Laporan Audit dari Auditor, dan komentar status perbaikan dari Eksekutor. Issue tetap terbuka sampai produksi buku selesai.
2. Di chat, sajikan Ringkasan + 1 Blok kode Markdown Singkat sebagai penunjuk ke issue dan tindak lanjut untuk agent di sesi lain. Isi penuh instruksi dan laporan tidak ditulis di chat; agent wajib membuka issue untuk membaca isi lengkapnya sebelum bertindak.
3. Di chat hanya boleh ada 1 Blok kode Markdown Singkat. Tidak boleh ada dua blok kode atau lebih di dalam satu penyajian chat. Blok kode singkat itu wajib bertanda `markdown`. Blok kode `txt`, blok kode polos tanpa penanda bahasa, dan bentuk lain tidak diterima. Blok kode singkat hanya memuat penunjuk ke issue (nomor/tautan issue, nomor ronde, bab terkait, status, dan tindakan berikutnya).
4. Ringkasan di chat ditulis sebagai teks biasa di luar blok kode, pada bagian atas penyajian, dan tidak dihitung sebagai blok kode. Auditor menulis ringkasan jumlah temuan sesuai Format laporan audit wajib. Eksekutor menulis ringkasan status (ronde, bab yang selesai, status checklist, dan tindakan berikutnya).
5. Segala isi penuh selain ringkasan, yaitu Instruksi Audit, temuan, Instruksi Perbaikan, saran opsional, batasan audit, dan kesimpulan, wajib berada di issue. Dilarang menulis isi penuh hanya di chat atau hanya di blok kode singkat.
6. Operator tidak meneruskan isi instruksi dan laporan antar-agent. Agent berkomunikasi langsung lewat issue; Operator hanya memberikan perintah, keputusan, dan otorisasi.
7. Yang tidak mengikuti aturan issue ini ditolak dan wajib disajikan ulang dengan benar: isi penuh di issue, Ringkasan + 1 Blok kode Markdown Singkat di chat.

**Bentuk Blok kode Markdown Singkat di chat**

Blok kode singkat adalah penunjuk ke issue, bukan tempat isi penuh. Bentuk baku yang wajib dipakai (satu blok per penyajian chat; baris `Status` dan `Tindakan` disesuaikan dengan keadaan ronde):

```markdown
# Ronde 1 — Bab 1 dan 2
Issue: #12 — https://github.com/Pustaka-Media/Stepping-Stone/issues/12
Status: Instruksi Audit siap
Tindakan: Auditor membuka issue, menulis Laporan Audit sebagai komentar.
```

Operator: 

</details>

</details>

___

<details>
<summary><h2>2. TUJUAN</h2></summary>

Memproduksi ebook nonfiksi ilmiah berdasarkan berkas blueprint di folder BLUEPRINT PRODUKSI EBOOK berbahasa Inggris American (en-US) di Google Docs, lalu menerbitkannya lewat Amazon KDP & Google Play Book. Dokumen ini adalah fondasi kerja Eksekutor dan Auditor; setiap AI atau agen yang bertugas wajib membaca seluruh dokumen ini sebelum memulai pekerjaan.

</details>

___



<details>
<summary><h2>3. KODE DOKUMEN DAN PEMETAAN BLUEPRINT</h2></summary>

<details>
<summary><strong>A. Bentuk kode dokumen</strong></summary>

Operator membuka chat dengan satu kode dokumen, bentuknya:

```
KATEGORI_SUBJEK_NN

KATEGORI : 4 huruf, kode kategori (tabel subbagian B)
SUBJEK   : 4 huruf, kode subjek (tabel subbagian C)
NN       : 2 digit, nomor Buku di dalam blueprint, 01 sampai 36. Bukan nomor Rumpun.
           
```

Contoh:

- PHYS_MECH_01 -> kategori FISIKA, berkas Mekanika, Buku 1
- MATH_CALC_04 -> kategori MATEMATIKA, berkas Calculus, Buku 4

</details>

<details>
<summary><strong>B. Tabel kode kategori</strong></summary>

| Kode | Kategori |
|---|---|
| `BIOL` | BIOLOGI |
| `PHYS` | FISIKA |
| `COMP` | ILMU KOMPUTER |
| `ENVS` | ILMU LINGKUNGAN |
| `MEDI` | KEDOKTERAN DAN ILMU KESEHATAN |
| `ELEC` | KELISTRIKAN |
| `CHEM` | KIMIA |
| `MATH` | MATEMATIKA |
| `EDUC` | PENDIDIKAN |
| `PSYC` | PSIKOLOGI |
| `MECE` | TEKNIK MESIN |
| `CIVE` | TEKNIK SIPIL |

</details>

<details>
<summary><strong>C. Aturan baca setelah menerima kode</strong></summary>

Setelah menerima kode dokumen, agent HANYA membaca:

1. README.md (berkas ini), dan
2. SATU berkas blueprint hasil pemetaan kode, dan HANYA bagian Buku yang disebut NN.

MEMBACA BERKAS BLUEPRINT LAIN = MEMBUANG WAKTU DAN KONTEKS. DILARANG.

Rinciannya:

a. Petakan KATEGORI ke folder, SUBJEK ke nama berkas, NN ke nomor Buku.
b. Baca seluruh metadata buku itu: Fokus, Posisi dalam seri, Prasyarat, Jalur inti dan pengayaan, Capaian pembelajaran, Batas cakupan.
c. Baca seluruh Bab dan Brief subbab pada Buku itu saja.
d. DILARANG membuka Buku lain di berkas yang sama kecuali Prasyarat menyebutnya, dan bila perlu cukup baca metadata bukunya, bukan seluruh isinya.
e. DILARANG membuka berkas blueprint subjek lain dengan alasan apa pun.

</details>

<details>
<summary><strong>D. Bila kode tidak dapat dipetakan, berhenti</strong></summary>

Agent WAJIB berhenti dan bertanya kepada Operator, JANGAN menebak, bila:

- kode kategori tidak ada di tabel subbagian B
- kode subjek tidak dapat dipetakan ke nama berkas blueprint
- nomor Buku melebihi jumlah buku di berkas
- Buku yang ditunjuk ternyata kerangka kosong (0 bab)

Contoh jawaban yang benar:

> "Kode MATH_CALC_04 tidak dapat dikerjakan: blueprint Calculus saat ini kerangka kosong (0 bab). Mohon perintah lanjutan."

</details>

<details>
<summary><strong>E. Bahasa naskah</strong></summary>

Seluruh naskah bahasa Inggris American (en-US).

Ketentuan ejaan dan angka yang wajib dipakai di seluruh naskah:

- Sebutan bidang: math, bukan maths.
- Ejaan American: color, center, organize, berakhiran -ize.
- Pemisah desimal memakai titik, pemisah ribuan memakai koma. Contoh: 1,234.56.
- Ukuran kertas rujukan: Letter, 8,5 x 11 inci.
- Tanda kutip ganda untuk kutipan langsung.

Istilah teknis yang lazim dalam bidangnya boleh dipertahankan apa adanya.
Bahasa target TIDAK BOLEH diubah tanpa perintah Operator.
Satu dokumen Google Docs = satu bahasa. Jangan mencampur.
Ketentuan ini berlaku hanya untuk isi naskah, bukan untuk percakapan kerja dengan Operator.

</details>

</details>

___

<details>
<summary><h2>4. ATURAN PENULISAN NASKAH</h2></summary>

<details>
<summary><strong>A. Gambar dan visual</strong></summary>

- Setiap bab wajib memiliki 2 sampai 7 visual yang membantu pembaca memahami materi pelajaran. Eksekutor wajib membuat dan menyisipkan visual tersebut bersamaan dengan penulisan naskah bab, sebelum bab dinyatakan selesai.
- Visual tidak boleh hanya berisi teks, angka, atau rumus. Sertakan unsur visual yang menjelaskan materi, seperti diagram, grafik, ilustrasi, atau representasi geometris; teks, angka, dan rumus boleh digunakan sebagai label atau penjelas yang mendukung unsur visual tersebut.
- Gambar inline, setara 300 dpi, ukuran lanskap.
- Gambar disisipkan dalam format JPG (.jpg / .jpeg) atau PNG (.png) dengan alignment center; jangan copy-paste dari sumber lain.
- Palet warna bebas, tetapi tampilan visual harus terang; jangan gunakan latar atau tema gelap. Gunakan warna teks dan garis yang cukup kontras terhadap latar. Ketentuan warna teks naskah pada bagian 4.B tidak membatasi palet di dalam gambar.
- Teks dalam visual wajib jelas, tajam, dan mudah dibaca pada ukuran gambar saat disisipkan. Teks yang terlalu kecil, samar, atau buram dilarang. Periksa keterbacaan setelah penyisipan dan pada hasil ekspor; perbaiki sebelum visual dinyatakan selesai.
- Ukuran setiap file gambar maksimal 72 KB (72.000 byte), termasuk gambar yang tertanam pada hasil ekspor. Pastikan batas ini terpenuhi tanpa mengorbankan ketajaman, keterbacaan, atau resolusi setara 300 dpi.

</details>

<details>
<summary><strong>B. Tipografi, pewarnaan judul dan materi</strong></summary>

- Font body: Georgia, dipakai di seluruh naskah, termasuk judul dan badan teks.

**Ukuran huruf**

- Ukuran wajib mengikuti anak tangga berikut dan tidak boleh menyimpang:
  - Judul buku: 18 pt.
  - H1: 16 pt.
  - H2 (judul bab): 14 pt.
  - H3 (judul subbab): 12 pt.
  - Badan teks: 11 pt.
- Judul buku adalah teks terbesar di naskah. Tidak ada teks lain yang boleh sama besar atau lebih besar daripadanya.
- Judul bab wajib tetap lebih kecil daripada judul buku. Judul bab yang terlalu besar akan pecah menjadi beberapa baris pada layar kecil dan mengacaukan Daftar Isi, sehingga ukuran yang melebihi 14 pt pada H2 merupakan pelanggaran.
- Seluruh badan teks wajib satu ukuran, yaitu 11 pt. Badan teks yang tercampur antara dua ukuran merupakan pelanggaran walaupun selisihnya kecil.

**Warna**

- #2B579A = H1
- #C55A11 = H2
- #595959 = H3
- #0563C1 = definisi atau istilah kunci. Perhatikan dua digit terakhir: C1. Kode #056361 berwarna hijau kebiruan dan BUKAN warna palet, meski empat digit pertamanya sama.
- #E36C09 = catatan atau insight.
- #C00000 = peringatan atau jebakan ujian, hanya bila relevan.
- Keenam kode di atas adalah satu-satunya warna yang dibenarkan di naskah. Warna lain, termasuk warna yang nyaris sama dengan salah satu kode di atas, merupakan pelanggaran.
- Cakupan KETAT: warnai hanya kalimat inti, 1 sampai 3 kalimat. Jangan mewarnai paragraf naratif panjang. Tidak boleh ada blok warna luas di halaman.
- Ketiga warna materi di atas bukan warna judul (#2B579A / #C55A11 / #595959).

**Paragraf naratif**

- Paragraf naratif, yaitu seluruh paragraf isi yang bukan judul, wajib berukuran 11 pt pada tingkat badan teks biasa, tanpa warna khusus kecuali bila memuat definisi, catatan, atau peringatan menurut aturan cakupan di atas.
- Paragraf naratif dilarang memakai tingkat judul H1, H2, atau H3. Paragraf yang terseret ke tingkat judul akan tampil tebal, berwarna, dan berukuran besar, sehingga menghasilkan blok warna luas pada halaman.

</details>

<details>
<summary><strong>C. Struktur naskah dan Brief</strong></summary>

- Naskah mengikuti struktur blueprint: Buku -> Bab -> Subbab.
- Setiap bab wajib memiliki 4.800 sampai 7.000 kata.
- Setiap materi wajib dijelaskan secara teknis, terstruktur, rinci, dan mudah dipahami.
- Setiap subbab wajib memenuhi 8 label Brief pada Blueprint-nya, yaitu: Tujuan, Poin bahasan, Definisi & notasi, Rumus & prosedur, Contoh & latihan, Batas Cakupan, Keterkaitan, dan Kesalahan umum (opsional, bila tercantum pada Blueprint).
- Pada naskah: H1 memuat nama elemen tanpa nomor, H2 memuat judul bab dan didahului angka, H3 memuat judul subbab dan didahului nomor bab lalu huruf urut subbab, misalnya 1.A., 1.B., 2.A. Tingkat keempat tidak memakai judul, melainkan senarai berbutir.

</details>

<details>
<summary><strong>D. EPUB</strong></summary>

- EPUB reflowable, bukan fixed-layout.
- EPUB adalah artefak, bukan master; master tetap Google Docs sesuai # 5 subbagian A.
- Seluruh bagian pada EPUB wajib mengikuti naskah secara persis: urutan unsur wajib, urutan bab, judul bab, tingkat judul, penomoran, ukuran huruf, dan warna tidak boleh berbeda dari naskah. Konversi bukan kesempatan untuk memperbaiki, menambah, atau mengurangi isi.
- Daftar isi pada EPUB wajib memuat kumpulan bab yang sama dengan daftar isi pada naskah, dalam urutan yang sama, tanpa subbab dan tanpa unsur lain, dan setiap entri wajib tetap dapat menavigasi ke bab yang bersangkutan.

</details>

</details>

___

<details>
<summary><h2>5. GOOGLE DOCS</h2></summary>

Bagian ini mengatur struktur naskah di dalam dokumen Google Docs. Seluruh buku wajib mengikuti urutan dan aturan di bagian ini tanpa kecuali.

<details>
<summary><strong>A. Urutan wajib naskah</strong></summary>

Naskah disusun dengan urutan tetap berikut:

1. Halaman judul — Title Page.
2. Halaman hak cipta — Copyright.
3. Kata pengantar — Preface.
4. Cara menggunakan buku ini — How to Use This Book.
5. Daftar simbol dan notasi — Symbols and Notation.
6. Daftar isi — Contents.
7. Isi: seluruh bab sesuai Blueprint, dari bab pertama sampai bab terakhir — Chapters.
8. Kunci jawaban latihan — Answer Key.
9. Daftar rumus penting — Key Formulas.
10. Glosarium — Glossary.
11. Daftar pustaka — References.
12. Umpan balik dan koreksi — Feedback and Corrections.

Nomor pada senarai di atas hanya untuk penomoran di dalam dokumen panduan ini. Nomor itu tidak boleh ditulis di dalam naskah. Nama unsur yang ditulis sebagai H1 di dalam naskah adalah nama bahasa Inggris di sebelah kanan; nama bahasa Indonesia di sebelah kiri hanya untuk pembacaan panduan ini. Nama unsur tidak boleh diterjemahkan sendiri oleh Agent.

</details>

<details>
<summary><strong>B. Aturan tiap elemen</strong></summary>

**1. Halaman judul**

Berisi judul buku, klasifikasi tiga tingkat, nama penerbit **Pustaka Media**, serta keterangan edisi dan tahun. Tidak boleh memuat nama perorangan dalam bentuk apa pun kecuali atas Perintah Operator. Nama penulis tidak ditulis di dalam dokumen ini dan tidak ditulis di dalam naskah; nama itu diisi pada saat unggah ke etalase toko dan wajib tertulis sama persis pada field metadata maupun pada sampul.

**Judul buku wajib ditulis selengkap-lengkapnya**, memakai pola:

**Judul utama: rincian cakupan**

Rincian cakupan menyebutkan pokok bahasan yang tercakup di dalam buku, dipisahkan dengan koma. Judul pendek yang hanya menyebut nama bidang dilarang.

- Benar: Prerequisite Calculus: Functions, Algebra, and Analytic Geometry
- Salah: Calculus
- Salah: Calculus 01

Panjang judul utama tidak boleh lebih dari 200 karakter dan panjang rincian cakupan tidak boleh lebih dari 200 karakter, mengikuti batas Amazon KDP.

**Di bawah judul buku wajib dicantumkan klasifikasi tiga tingkat**, memakai pola:

**Kategori of Cabang: Rumpun**

Ketiga tingkat itu diambil dari lokasi berkas blueprint naskah bersangkutan di dalam folder BLUEPRINT_PRODUKSI_EBOOK:

- Kategori berasal dari folder tingkat pertama, misalnya 01. MATEMATIKA menjadi Mathematics.
- Cabang berasal dari folder tingkat kedua, misalnya Calculus.
- Rumpun berasal dari folder tingkat ketiga, misalnya 01. Fondasi dan Kalkulus Diferensial menjadi Foundations and Differential Calculus.

Nomor urut pada nama folder tidak ditulis ke dalam naskah.

Contoh halaman judul yang benar:

Prerequisite Calculus: Functions, Algebra, and Analytic Geometry
Mathematics of Calculus: Foundations and Differential Calculus

**2. Halaman hak cipta**

Berisi tanda hak cipta beserta tahun dan nama penerbit, ISBN tidak boleh ada jejak di Naskah, pernyataan hak cipta, dan catatan penyusunan naskah. Catatan penyusunan menyebutkan bahwa seluruh perhitungan di dalamnya telah diperiksa secara komputasi. Naskah dilarang memuat penyebutan atau pengungkapan penggunaan kecerdasan buatan (AI) dalam bentuk apa pun, termasuk pada catatan penyusunan, dan tidak boleh ada petunjuk sekecil apa pun bahwa naskah disusun dengan bantuan AI. Pengungkapan AI kepada platform penerbit (misalnya Amazon KDP atau Google Play Books) adalah tanggung jawab Operator sepenuhnya pada saat unggah dan bukan bagian dari naskah maupun dari tanggung jawab Eksekutor.

Kebijakan identifier buku Pustaka Media (berlaku untuk seluruh naskah; jangan ditanyakan lagi):

- Operator tidak membeli ISBN berbayar. ISBN diperoleh Operator secara gratis dari situs publishing (layanan ISBN gratis), tulis halaman hak cipta tanpa nomor ISBN dan jangan sampai ada jejak ISBN di elemen ini.
- Identifier edisi di etalase adalah ASIN (Amazon KDP) dan Google Play Books key ("GGKEY"), yang ditetapkan otomatis oleh masing-masing platform pada saat unggah. Keduanya tidak ditulis di dalam naskah karena belum ada saat naskah ditulis.
.
**3. Kata pengantar**

Menjelaskan alasan buku ini ditulis, kepada siapa buku ini ditujukan, dan apa yang dapat dilakukan pembaca setelah menyelesaikannya. Tidak lebih dari dua halaman.

**4. Cara menggunakan buku ini**

Berisi prasyarat, cara membaca buku ini, konvensi penulisan yang dipakai, serta keterangan tingkat kesulitan latihan bila dipergunakan.

**5. Daftar simbol dan notasi**

Memuat seluruh lambang yang dipakai di dalam buku beserta artinya, disusun sebagai senarai berbutir. Dilarang menyajikannya dalam bentuk tabel.

**6. Daftar isi**

Memuat daftar bab saja, yaitu seluruh judul bab sebagaimana tertulis pada naskah, lengkap dengan nomor urutnya, dari bab pertama sampai bab terakhir sesuai urutan pada Blueprint.

- Isi daftar isi terbatas pada judul bab (H2). Subbab dilarang dicantumkan dalam bentuk apa pun, termasuk subbab yang ditulis sebaris mengikuti judul bab maupun subbab yang ditulis sebagai senarai berbutir di bawahnya.
- Unsur apa pun selain bab dilarang dicantumkan: tidak ada catatan, keterangan, ringkasan, pranala tambahan, nomor halaman, dan tidak ada pula unsur depan atau belakang seperti Preface, Symbols and Notation, Glossary, maupun Answer Key.
- Judul bab pada daftar isi wajib sama persis dengan judul bab pada naskah, huruf demi huruf, termasuk nomor dan tanda bacanya.
- Urutan entri wajib sama persis dengan urutan kemunculan bab di dalam naskah, tidak boleh melompat dan tidak boleh mengganda.

**Navigasi daftar isi**

- Setiap entri wajib berupa tautan yang berfungsi dan mengarah ke judul bab yang bersangkutan di dalam naskah. Daftar isi yang hanya berupa teks tanpa tautan, atau yang tautannya mengarah ke tempat lain, merupakan pelanggaran.
- Tautan diwujudkan pada naskah sebagai tautan internal Google Docs ke judul bab bersangkutan, bukan sebagai teks biasa yang diketik menyerupai tautan.
- Ketentuan ini berlaku juga setelah naskah dikonversi ke EPUB. Daftar isi pada EPUB wajib memuat kumpulan bab yang sama, dalam urutan yang sama, dengan judul yang sama, dan setiap entri wajib tetap dapat menavigasi ke bab yang bersangkutan.

**7. Isi**

Seluruh bab sesuai Blueprint, dari bab pertama sampai bab terakhir. Judul bab memuat nomor urut bab. Setiap bab terdiri atas empat bagian dengan aturan berikut:

- Pembuka bab: satu paragraf yang menyatakan tujuan bab. Bukan judul.
- Subbab materi: memakai tingkat judul H3 dengan nomor bab diikuti huruf urut subbab, dan mengikuti Brief pada Blueprint. Yang lebih rinci daripada subbab disajikan sebagai senarai berbutir, bukan sebagai judul.
- Rangkuman bab: satu paragraf penutup yang merangkum bab. Bukan judul.
- Latihan bab: senarai soal untuk bab bersangkutan. Bukan judul.

Jumlah unit materi per bab, yaitu gabungan judul subbab (H3) dan poin pada senarai berbutir, wajib 5 sampai dengan 7.

**8. Kunci jawaban latihan**

Memuat jawaban seluruh latihan. Jawaban dikelompokkan menurut nomor dan judul bab. Judul bab pada bagian ini ditulis sebagai teks tebal, bukan sebagai tingkat judul. Nomor jawaban wajib sama dengan nomor soal latihan pada bab bersangkutan. Seluruh jawaban wajib diverifikasi secara komputasi sebelum naskah dinyatakan selesai.

**9. Daftar rumus penting**

Memuat rumus utama yang dipakai di dalam buku, dikelompokkan menurut bab.

**10. Glosarium**

Memuat istilah beserta artinya, disusun menurut urutan abjad.

**11. Daftar pustaka**

Memuat seluruh sumber yang dipakai untuk memverifikasi materi. Sumber yang tidak dipakai untuk verifikasi dilarang dicantumkan.

**12. Umpan balik dan koreksi**

Berisi ajakan kepada pembaca untuk melaporkan kesalahan, disertai sarana pelaporan yang ditentukan Operator.

Sarana pelaporan resmi yang ditentukan Operator (berlaku untuk seluruh buku Pustaka Media; jangan diganti dengan alamat lain tanpa perintah Operator): pembaca melaporkan kesalahan dan koreksi ke **pusaka.media.id@gmail.com**. Kotak masuk ini terhubung ke kanal Gmail tim produksi dan dibaca oleh agen AI yang bertugas menindaklanjuti laporan, memperbaiki naskah, dan membalas bila diperlukan.

Pada naskah, elemen ini hanya menampilkan ajakan pelaporan dan alamat surel tersebut beserta langkah dasar pelaporan (misalnya menyebut bab dan gambar yang dipermasalahkan). Proses internal penindakan laporan — termasuk keberadaan agen AI, alur kerja, atau sistem di balik kotak masuk — dilarang ditulis di dalam naskah.

</details>

<details>
<summary><strong>C. Aturan tingkat judul</strong></summary>

- H1 dipakai untuk nama setiap elemen pada urutan wajib naskah, tanpa nomor dalam bentuk apa pun. Contoh: Preface, Symbols and Notation, Glossary.
- H2 dipakai untuk judul bab, didahului nomor urut bab. Contoh: Chapter 1. Limits and Continuity.
- H3 dipakai untuk judul subbab, ditulis dengan nomor bab diikuti huruf urut subbab. Contoh: 1.A. Definition of a Limit. Huruf mulai ulang dari A pada setiap bab.
- Huruf urut subbab wajib didahului nomor bab. Judul subbab yang ditulis hanya dengan huruf, misalnya "A. Definition of a Limit", merupakan pelanggaran; yang benar "1.A. Definition of a Limit". Bacaan ini berlaku pada seluruh naskah, termasuk Daftar Isi bila suatu saat Operator memerintahkan subbab dicantumkan.
- H4, H5, dan H6 tidak dipakai sebagai tingkat judul. Isi yang lebih rinci daripada subbab disajikan sebagai senarai berbutir di dalam subbab.
- Paragraf naratif apa pun dilarang memakai tingkat judul apa pun. Larangan ini mencakup pembuka bab, rangkuman bab, latihan bab, paragraf pengantar subbab, dan paragraf penjelasan di tengah subbab. Semuanya ditulis sebagai badan teks 11 pt pada tingkat badan teks biasa, bukan sebagai H1, H2, atau H3, dan dinyatakan dengan kalimat pembuka pada paragraf pertama, bukan dengan judul.

</details>

<details>
<summary><strong>D. Penomoran</strong></summary>

Penomoran DILARANG pada seluruh elemen struktur naskah. Setiap elemen dinyatakan dengan judulnya saja, tanpa nomor di depannya.

- Salah: 5. Symbols and Notation
- Benar: Symbols and Notation

Yang dilarang itu mencakup angka berjenjang, kata bilangan, huruf berjenjang, dan angka Romawi pada judul elemen, misalnya 1, 1.1, Bagian Pertama, A, A.1, I, IV.3.

Penomoran DIBENARKAN HANYA pada dua tempat:

- judul bab
- judul subbab

Bentuk baku yang dipakai:

- judul bab: Chapter 1. Limits and Continuity
- judul subbab: 1.A. Definition of a Limit

Daftar isi memuat judul bab saja sebagaimana tertulis pada naskah, tanpa judul subbab. Nomor bab tampil di daftar isi karena nomor itu bagian dari judulnya, bukan karena daftar isi diberi nomor.

Kunci jawaban dikelompokkan menurut nomor dan judul bab, misalnya:

**Chapter 3. Derivatives and Rates of Change**

1. 4x³
2. -2/x²

Judul bab pada contoh di atas ditulis sebagai teks tebal, bukan sebagai tingkat judul, karena H3 dipakai hanya untuk subbab materi.

Nomor bab dan nomor subbab wajib mengikuti urutan pada Blueprint, tidak boleh melompat, dan tidak boleh mengganda.

</details>

<details>
<summary><strong>E. Larangan struktur</strong></summary>

- Dilarang menambahkan elemen di luar urutan wajib naskah tanpa Perintah Operator.
- Dilarang mengubah urutan elemen.
- Dilarang menggabungkan dua elemen menjadi satu.
- Dilarang mengosongkan salah satu elemen tanpa Perintah Operator.
- Dilarang menyajikan bagian mana pun dalam bentuk tabel, termasuk daftar simbol, daftar rumus, glosarium, dan kunci jawaban.
- Dilarang memberi nomor pada judul elemen mana pun. Penomoran hanya dibenarkan pada judul bab dan judul subbab.

</details>

</details>

___



<details>
<summary><h2>6. ATURAN AMAZON KDP</h2></summary>

<details>
<summary><strong>A. Kualitas Konten KDP</strong></summary>

Seluruh aturan di bagian ini bersumber dari panduan resmi Amazon KDP. Agent WAJIB mematuhi aturan ini agar ebook tidak dihapus dari penjualan atau dikenai quality warning.

Sumber: https://kdp.amazon.com/en_US/help/topic/G200952510

KDP memiliki kebijakan zero-tolerance untuk konten yang bertujuan mengiklan, mempromosikan, menyesatkan, atau yang tidak menggambarkan isi buku secara akurat.

### 1. Tingkat Masalah Kualitas

- KRITIS: Buku langsung DIHAPUS dari penjualan. Contoh: konten tidak lengkap/tidak bisa dibaca, chapter berulang salah label, teks utama hilang lebih dari frasa pendek.
- DESTRUKTIF: Mencegah pembaca memahami makna yang dimaksud penulis.
- MENGANGGU: Sesaat mengalihkan perhatian pembaca. Jika berlebihan, buku bisa dikenai quality warning.

### 2. Kesalahan Ketik (Typos)

- Angka menggantikan huruf (5arasota seharusnya Sarasota).
- Huruf menggantikan angka (1o66 seharusnya 1066).
- Tanda baca salah, soft hyphens, huruf hilang, tag HTML menggantikan karakter, karakter sampah.
- Periksa SELURUH teks karena satu typo biasanya menandakan ada typo serupa di tempat lain.

### 3. Masalah Metadata

- Judul, nama seri, edisi, subtitle, volume, atau kontributor di file WAJIB cocok dengan metadata yang diinput.
- Metadata TIDAK BOLEH mengandung: URL, keyword, deskripsi genre, promosi, referensi buku lain, atau typo.
- Keyword dan kategori WAJIB sesuai dengan isi buku.

### 4. Karakter Tidak Didukung

- Jika teks muncul sebagai karakter berantakan atau kotak tanda tanya di Kindle Previewer, ada karakter/aksen yang tidak didukung.
- Gunakan fungsi search di Kindle Previewer untuk menemukan semua instance.
- KRITIS: Konten dalam bahasa yang tidak didukung akan ditolak atau dihapus.

### 5. Masalah Sampul (Cover)

- Sampul tidak boleh ada ruang kosong berlebih di margin atau terlalu besar hingga tidak tampil penuh.
- Sampul tidak boleh buram, hilang, atau dimasukkan ke file naskah (menyebabkan error).
- Sampul TIDAK BOLEH mengandung referensi iklan atau promosi (misal: free).

### 6. Kualitas Gambar

- Gambar WAJIB jelas dan teks di dalamnya WAJIB terbaca di Kindle.
- Gambar tidak boleh buram.
- KRITIS: Buku yang seluruhnya berupa scan akan ditolak atau dihapus (pembaca tidak bisa mengubah ukuran teks).
- Pengecualian: manga, komik, buku anak bergambar. Sejumlah kecil teks scan diperbolehkan selama terbaca.

### 7. Masalah Format (Critical)

- Teks utama yang tampil sebagai bold, italic, underline, atau hyperlink secara paksa.
- Margin padding teks lebih dari 1/4 lebar layar.
- Orientasi landscape tanpa disclaimer di halaman detail.
- Teks utama bukan warna default.
- Teks putih paksa atau latar hitam paksa yang menyebabkan teks tidak terbaca.
- Nomor halaman inline dalam file buku (memutus alur baca).

### 8. Masalah Tautan (Links)

- Semua tautan WAJIB berfungsi dan mengarah ke lokasi yang diharapkan pembaca.
- Menu Go To (sampul, awal, Daftar Isi) WAJIB bisa dinavigasi.
- DILARANG: tautan eksternal ke pornografi, toko ebook selain Amazon, web form yang meminta info pelanggan, konten ilegal/berbahaya, tautan berbahaya (virus, phishing).
- KRITIS: Jangan menaruh bonus content di awal buku atau menggunakan tautan yang mengarahkan pembaca ke buku sebenarnya di akhir.

### 9. Konten Berulang, Hilang, dan Salah

- KRITIS: Chapter berulang yang juga salah label.
- KRITIS: Lebih dari frasa pendek yang hilang; gambar hilang yang seharusnya ada; konten utama hanya bisa diakses melalui tautan eksternal.

</details>

<details>
<summary><strong>B. Daftar Isi (Table of Contents)</strong></summary>

Sumber: https://kdp.amazon.com/en_US/help/topic/G201605700

- Daftar Isi (TOC) WAJIB ada di setiap ebook.
- TOC WAJIB menggunakan hyperlink yang berfungsi dan mengarah ke chapter/bagian yang benar.
- Isi TOC terbatas pada daftar bab. Subbab, catatan, dan unsur apa pun selain bab dilarang dicantumkan, baik pada naskah maupun pada EPUB hasil konversi.
- TOC wajib dapat menavigasi pembaca ke setiap bab. TOC yang hanya berupa teks tanpa tautan, atau yang tautannya tidak berfungsi, merupakan pelanggaran.
- Navigasi Go To (sampul, awal, TOC) WAJIB berfungsi di perangkat Kindle.
- Logical Table of Contents (NCX) tidak boleh hilang.
- Tautan di TOC WAJIB mengikuti urutan kronologis kemunculan konten dalam buku.
- Unnecessary/confusing hyperlinks atau TOC yang salah tempat dapat mengakibatkan buku dihapus dan mempengaruhi status akun.

</details>

</details>

___

<details>
<summary><h2>7. LARANGAN</h2></summary>

<details>
<summary><strong>A. Larangan naskah</strong></summary>

- 0 tabel di naskah, dalam bentuk apa pun: tabel data, grid, layout, maupun tabel yang dibuat dari simbol. Di EPUB reflowable tabel pecah dan tidak terbaca. Ganti dengan kalimat bernomor, senarai, atau gambar.
- 0 emoji di seluruh naskah.
- H4, H5, dan H6 tidak dipakai sebagai tingkat judul. Isi yang lebih rinci daripada subbab disajikan sebagai senarai berbutir.
- Dilarang menulis naskah dengan Markdown mentah.
- Dilarang menaruh nomor halaman inline di dalam berkas buku.
- Dilarang memaksa bold, italic, underline, atau hyperlink pada teks utama.
- Dilarang memakai teks putih paksa atau latar hitam paksa.
- Dilarang mencantumkan nama penulis atau nama lain tanpa perintah Operator.
- Dilarang memberi nomor pada judul elemen struktur naskah. Penomoran hanya dibenarkan pada judul bab dan judul subbab, sesuai Bagian 5 butir D.
- Dilarang memakai ukuran huruf di luar anak tangga pada Bagian 4 butir B, termasuk membuat judul bab lebih besar daripada judul buku.
- Dilarang memakai warna teks di luar keenam kode pada Bagian 4 butir B. Khusus definisi, dilarang menulis #056361; kode yang benar adalah #0563C1.
- Dilarang mencantumkan subbab, catatan, atau unsur apa pun selain bab pada daftar isi, baik di naskah maupun di EPUB.
- Dilarang membuat daftar isi tanpa tautan yang berfungsi ke setiap bab.
- Jangan meminta, mengarang atau  ber urusan dengan ISBN/ASIN di Copyright.
- DILARANG: konten yang dipasarkan sebagai langganan atau mengarahkan ke sumber eksternal untuk konten lengkap.
- DILARANG: konten yang tujuan utamanya mengiklan/mempromosikan, terlalu pendek, terjemahan buruk, bonus content sebelum konten utama.
- Dilarang memuat penyebutan atau pengungkapan penggunaan kecerdasan buatan (AI) atau sebutan sejenisnya di mana pun dalam naskah, termasuk pada elemen Copyright dan Feedback and Corrections. Pengungkapan AI kepada platform penerbit adalah tanggung jawab Operator pada saat unggah, bukan bagian dari naskah.

</details>

<details>
<summary><strong>B. Larangan proses</strong></summary>

- Dilarang menyampaikan Instruksi Audit, Laporan Audit, Instruksi Perbaikan, atau status perbaikan dalam bentuk lengkap di chat. Isi penuh instruksi dan laporan wajib berada di issue; di chat hanya boleh ada Ringkasan + 1 Blok kode Markdown Singkat sebagai penunjuk ke issue. Dua blok kode atau lebih di chat, serta blok kode txt, tidak diterima. Di chat dan issue, tabel diperbolehkan.
- Dilarang membuat laporan atau instruksi sebagai berkas di workspace; laporan dan instruksi wajib berada di issue GitHub.
- Dilarang mengubah bahasa target tanpa perintah Operator.
- Dilarang membaca berkas blueprint di luar yang ditunjuk kode dokumen.
- Dilarang menulis naskah dengan Python, karena naskah yang ditulis dengan Python menghasilkan banyak sekali kesalahan dan pembahasan berulang.

</details>

</details>

___

<details>
<summary><h2>8. MEMBACA NASKAH YANG TERPOTONG (PEMECAHAN MASALAH)</h2></summary>

<details>
<summary><strong>A. Gejala</strong></summary>

- `get_document_text` dan `get_document` (connector Google Docs) mengembalikan hasil yang terpotong di tengah, dengan penanda `...[middle of result omitted]...`. Ini terjadi pada naskah satu buku yang panjangnya sekitar 500 KB karakter.
- Bagian tengah naskah tidak bisa dibaca dengan alat itu. Memanggil ulang dengan argumen yang sama menghasilkan hasil yang sama.
- Alat itu tidak menyediakan paginasi atau rentang untuk membaca satu bab saja.
- Akibatnya, Auditor atau Eksekutor tidak bisa memeriksa seluruh naskah dalam satu panggilan.

Masalah ini adalah keterbatasan teknis pembacaan. Ini BUKAN aturan ronde. Satu ronde tetap berisi dua bab dengan satu audit (Bagian 5.B, Aturan ronde).

</details>

<details>
<summary><strong>B. Penyebab</strong></summary>

- Hasil connector dipotong oleh batas ukuran respons. Bagian awal dan akhir tetap dikembalikan, bagian tengah hilang.
- `get_document` mengambil seluruh tab. Alat ini tidak bisa membatasi rentang indeks.
- Sandbox tidak bisa mengakses `docs.google.com` atau `googleapis.com` secara langsung. Akses internet sandbox hanya ke github, npm, dan pypi, sehingga `curl` ke Google tidak berhasil.

</details>

<details>
<summary><strong>C. Solusi: ekspor naskah lewat connector Google Drive</strong></summary>

**Langkah:**

1. Panggil `export_file` pada connector `google_drive` dengan `file_id` master naskah. Lakukan dua ekspor sesuai kebutuhan:
   - Teks, untuk membaca isi naskah:
     `{"input": {"file_id": "<ID>", "mime_type": "text/plain"}}`
   - DOCX, untuk memeriksa gambar, warna, gaya, dan tingkat judul:
     `{"input": {"file_id": "<ID>", "mime_type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document"}}`
2. Hasil ekspor otomatis tersimpan di workspace, di folder `google_drive/`, dengan nama dokumen. Segera pindahkan berkas itu ke luar repository, misalnya ke `/tmp/audit/`, lalu hapus folder `google_drive/` yang kosong.
   - Jangan biarkan berkas ekspor di dalam repository. Ukurannya besar dan berisi naskah utuh.
3. Baca berkas ekspor hanya untuk analisis (read-only), misalnya memecah teks per bab dengan baris berawalan `Chapter N. `, menghitung kata, atau mencari pola.
4. Catat tanggal dan jam ekspor di laporan atau issue. Naskah bisa berubah setelah ekspor.
5. Jika berkas di `/tmp` sudah tidak ada, ulangi ekspor. `/tmp` tidak bertahan lintas sesi.

**Catatan:**

- Ekspor hanya membaca. Dokumen tidak berubah.
- Ekspor teks tidak membawa gambar, warna, huruf tebal atau miring, tingkat judul, tautan, atau senarai asli. Untuk pemeriksaan itu gunakan ekspor DOCX.
- Ukuran ekspor kira-kira: teks sekitar 0,5 MB, DOCX sekitar 5 MB.
- Ekspor tidak dipakai untuk mengedit. Pengeditan tetap lewat alat Google Docs, sesuai Siklus 1 dan 2 Eksekutor.
- Jika ekspor gagal karena izin, laporkan ke Operator di issue. Jangan mencoba jalur lain yang tidak disetujui.

</details>

<details>
<summary><strong>D. Pemeriksaan DOCX secara read-only</strong></summary>

DOCX adalah berkas zip. Bagian yang berguna:

- `word/document.xml`: isi naskah, gaya paragraf, warna, dan gambar.
- `word/media/`: berkas gambar. Batasnya 72.000 byte per gambar (Bagian 4.A).
- `word/styles.xml`: definisi gaya. Warna yang diatur di sini tidak terlihat di `document.xml`, jadi periksa keduanya.

Pemeriksaan yang bisa dilakukan:

- Jumlah gambar per bab: hitung `<w:drawing>` di antara paragraf `Heading2` (judul bab). Target 2 sampai 7 per bab.
- Ukuran gambar: bandingkan ukuran tiap berkas di `word/media/` dengan 72.000 byte.
- Warna: hitung nilai `<w:color w:val="...">` dan bandingkan dengan enam kode di Bagian 4.B. Warna di luar palet adalah pelanggaran. Warna tautan dari sistem bisa berbeda; tandai sebagai perlu verifikasi, jangan langsung dinyatakan pelanggaran.
- Subbab: hitung `Heading3` per bab. Target 5 per bab, dan 6 untuk Bab 19 dan 24.
- Tabel: hitung `<w:tbl>`. Hasilnya harus 0 (Bagian 7.A).

Python boleh dipakai untuk analisis berkas ekspor. Larangan menulis naskah dengan Python (Bagian 7.B) tetap berlaku.

</details>

<details>
<summary><strong>E. Batasan yang tetap berlaku</strong></summary>

- Ronde tetap berisi dua bab dengan satu audit per ronde. Membaca naskah penuh tidak mengubah aturan ronde.
- Auditor tetap menulis Laporan Audit di issue, bukan sebagai berkas di workspace (Bagian 6.B).
- Ekspor hanya dipakai di sandbox. Jangan mengunggah isi naskah ke layanan pihak ketiga, dan jangan memakai URL unduhan sementara di luar sandbox.
- Di chat, kutip naskah seperlunya. Isi lengkap tetap berada di issue atau di berkas kerja sandbox.

</details>

<details>
<summary><strong>F. Langkah untuk Agent yang menemui masalah ini</strong></summary>

1. Jangan menyimpulkan bahwa bagian tengah naskah kosong atau tidak ada. Itu hanya pemotongan hasil.
2. Jalankan ekspor teks sesuai Bagian C untuk membaca isi.
3. Jalankan ekspor DOCX jika perlu memeriksa gambar, warna, atau gaya.
4. Catat di issue bahwa pembacaan memakai ekspor, dengan tanggal, format, dan ukuran berkas.
5. Jika ekspor gagal, catat di issue dan minta keputusan Operator.

</details>

</details>
