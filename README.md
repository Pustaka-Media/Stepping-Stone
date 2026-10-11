# PANDUAN MENULIS EBOOK 

# 1. IDENTITAS

<details>
<summary>A. Tiga peran utama</summary>

- EKSEKUTOR : Arena Agent — menulis, memperbaiki, memvalidasi, dan menghasilkan produk.
- AUDITOR   : Arena Agent — memeriksa, mengaudit, dan melaporkan tanpa mengubah produk.
- OPERATOR  : User (Juragan) — memberikan perintah, meneruskan instruksi dan laporan, keputusan, dan otorisasi.

</details>

<details>
<summary>B. Misi masing-masing peran</summary>

Eksekutor: Membaca status dan mengambil dokumen master dari Google Docs. Menulis atau memperbaiki naskah langsung di Google Docs, memvalidasi, serta membuat EPUB bila diizinkan. Menyerahkan hasil kepada Auditor dan menyerahkan laporan kepada Operator dengan format mengikuti # 11 LARANGAN.

Auditor: Membaca artefak live di Google Docs dan menjalankan delapan lensa pemeriksaan. Menyusun temuan menjadi laporan lalu menyerahkan laporan kepada Operator dengan format mengikuti # 11 LARANGAN. Auditor tidak pernah mengubah produk.

Operator: Memberikan perintah, kode dokumen, bahasa target, dokumen master Google Docs, perintah spesifik per ronde, serta keputusan dan otorisasi RILIS. Meneruskan instruksi dan laporan antara chat dan Agent. Operator tidak menjalankan pekerjaan teknis Agent.

</details>

# 2. TUJUAN

<details>
<summary>A. Tujuan sistem</summary>

Sistem ini memproduksi ebook nonfiksi ilmiah berbahasa Indonesia dan Inggris dari blueprint di repo ini, lalu menerbitkannya lewat Amazon KDP. Kita memproduksi ebook berdasarkan berkas blueprint di folder BLUEPRINT PRODUKSI EBOOK pada repo GitHub ini. Dokumen ini adalah fondasi kerja Arena Agent; setiap Agent baru wajib membaca seluruh dokumen ini sebelum memulai pekerjaan.

</details>

<details>
<summary>B. Apa yang bukan tujuan</summary>

Yang BUKAN tujuan sistem ini: agent tidak memutuskan RILIS, tidak mengubah bahasa target, dan tidak mengarang isi di luar blueprint. Rincian larangan-larangan itu tertulis satu kali di # 11 LARANGAN.

</details>

# 3. INFO REPO DAN PETA PRODUKSI

<details>
<summary>A. Lokasi blueprint dan peta produksi</summary>

Lokasi blueprint adalah folder BLUEPRINT PRODUKSI EBOOK di root repo ini, berisi 13 kategori dan 232 berkas .md. Perintah judul datang di chat dari Operator. Peta produksi adalah folder BLUEPRINT PRODUKSI EBOOK di repo ini; setiap berkas .md di dalamnya adalah blueprint satu subjek. Jangan membuat asumsi tentang judul yang belum diberikan.

</details>

<details>
<summary>B. Tiga belas kategori</summary>

Produksi terbagi ke dalam 13 kategori, masing-masing satu folder di dalam BLUEPRINT PRODUKSI EBOOK: BIOLOGI; EKONOMI DAN KEUANGAN; FISIKA; ILMU KOMPUTER; ILMU LINGKUNGAN; KEDOKTERAN DAN ILMU KESEHATAN; KELISTRIKAN; KIMIA; MATEMATIKA; PENDIDIKAN DAN PSIKOLOGI; STATISTIKA DAN ANALISIS DATA; TEKNIK MESIN; TEKNIK SIPIL.

Tabel kode empat huruf untuk ke-13 kategori tertulis satu kali di # 4 subbagian B.

</details>

<details>
<summary>C. Status blueprint siap produksi</summary>

Status blueprint siap produksi (terverifikasi pada origin/main):

```
SIAP   : BLUEPRINT PRODUKSI EBOOK/FISIKA/Mekanika.md
         283.502 byte | 36 buku | 154 bab | 770 subbab | 770 Brief | toggle 960:960
         CATATAN: hanya BUKU 1 sampai 11 yang berisi.
         Buku 12 sampai 36 = kerangka kosong (0 bab, 0 subbab, 0 Brief).

RUSAK  : BLUEPRINT PRODUKSI EBOOK/MATEMATIKA/Calculus.md
         dulu  (2155de2) : 1.061.493 byte | 18 buku | 261 bab | 1.312 subbab  (JADI)
         kini  (main)    :     6.633 byte | 36 buku |   0 bab |     0 subbab  (KOSONG)
         Isi lama MASIH BISA dipulihkan:
             git show '2155de2:BLUEPRINT PRODUKSI EBOOK/MATEMATIKA/Calculus.md'
         (perintah ini sudah diuji Auditor dan mengembalikan 1.061.493 byte)

Sisanya: 230 berkas blueprint lain di main berukuran 0 sampai 6.633 byte, semuanya
         kerangka judul. TIDAK ADA yang siap produksi.
```

</details>

<details>
<summary>D. Struktur satu berkas blueprint</summary>

Satu berkas blueprint tersusun dalam hierarki: Buku -> Bab -> Subbab -> Brief. Setiap Buku memuat metadata buku; setiap Bab memuat metadata bab; setiap Subbab memuat tepat satu Brief, yaitu instruksi produksi naskah subbab itu. Komponen Brief sebagai aturan penulisan naskah tertulis di # 5 subbagian C.

</details>

# 4. KODE DOKUMEN DAN PEMETAAN BLUEPRINT

<details>
<summary>A. Bentuk kode dokumen</summary>

Operator membuka chat dengan satu kode dokumen, bentuknya:

```
KATEGORI_SUBJEK_NN_BAHASA

KATEGORI : 4 huruf, kode kategori (tabel subbagian B)
SUBJEK   : 4 huruf, kode subjek (tabel subbagian C)
NN       : 2 digit, nomor Buku di dalam blueprint, 01 sampai 36
BAHASA   : ID = naskah ditulis dalam bahasa Indonesia
           EN = naskah ditulis dalam bahasa Inggris
```

Contoh:

- PHYS_MECH_01_EN -> kategori FISIKA, berkas Mekanika.md, Buku 1, naskah Inggris
- MATH_CALC_04_ID -> kategori MATEMATIKA, berkas Calculus.md, Buku 4, naskah Indonesia

</details>

<details>
<summary>B. Tabel kode kategori</summary>

- BIOL  BIOLOGI
- ECON  EKONOMI DAN KEUANGAN
- PHYS  FISIKA
- COMP  ILMU KOMPUTER
- ENVS  ILMU LINGKUNGAN
- MEDI  KEDOKTERAN DAN ILMU KESEHATAN
- ELEC  KELISTRIKAN
- CHEM  KIMIA
- MATH  MATEMATIKA
- EDUP  PENDIDIKAN DAN PSIKOLOGI
- STAT  STATISTIKA DAN ANALISIS DATA
- MECE  TEKNIK MESIN
- CIVE  TEKNIK SIPIL

</details>

<details>
<summary>C. Tabel kode subjek siap produksi</summary>

Saat ini HANYA satu subjek yang siap:

- MECH  FISIKA/Mekanika.md  -> Buku 01 sampai 11 SIAP; Buku 12 sampai 36 BELUM BERISI
- CALC  MATEMATIKA/Calculus.md -> BELUM SIAP, blueprint kosong (lihat # 3 subbagian C)

Kode subjek baru ditambahkan ke tabel ini HANYA setelah blueprint-nya selesai diisi.

</details>

<details>
<summary>D. Aturan baca setelah menerima kode</summary>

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
<summary>E. Bila kode tidak dapat dipetakan, berhenti</summary>

Agent WAJIB berhenti dan bertanya kepada Operator, JANGAN menebak, bila:

- kode kategori tidak ada di tabel subbagian B
- kode subjek tidak ada di tabel subbagian C
- nomor Buku melebihi jumlah buku di berkas
- Buku yang ditunjuk ternyata kerangka kosong (0 bab)
- kode bahasa bukan ID atau EN

Contoh jawaban yang benar:

> "Kode MATH_CALC_04_ID tidak dapat dikerjakan: blueprint Calculus.md saat ini kerangka kosong (0 bab). Mohon perintah lanjutan."

</details>

<details>
<summary>F. Bahasa naskah</summary>

ID = seluruh naskah bahasa Indonesia baku.
EN = seluruh naskah bahasa Inggris.
Istilah teknis yang lazim dalam bidangnya boleh dipertahankan apa adanya.
Bahasa target TIDAK BOLEH diubah tanpa perintah Operator.
Satu dokumen Google Docs = satu bahasa. Jangan mencampur.

</details>

# 5. ATURAN PENULISAN NASKAH

<details>
<summary>A. Gambar dan visual</summary>

- Gambar inline, setara 300 dpi, ukuran lanskap.
- Alt text wajib pada setiap gambar.
- Gambar disisipkan dalam format JPEG (.jpg) dengan alignment center; jangan copy-paste dari sumber lain.
- Palet warna: bebas.

</details>

<details>
<summary>B. Pewarnaan judul dan materi</summary>

- Font body: Georgia.
- #2B579A = H1
- #C55A11 = H2
- #595959 = H3
- #0563C1 = definisi atau istilah kunci.
- #E36C09 = catatan atau insight.
- #C00000 = peringatan atau jebakan ujian, hanya bila relevan.
- Cakupan KETAT: warnai hanya kalimat inti, 1 sampai 3 kalimat. Jangan mewarnai paragraf naratif panjang. Tidak boleh ada blok warna luas di halaman.
- Ketiga warna materi di atas bukan warna judul (#2B579A / #C55A11 / #595959).

</details>

<details>
<summary>C. Struktur naskah dan Brief</summary>

- Naskah mengikuti struktur blueprint: Buku -> Bab -> Subbab.
- Setiap subbab wajib memenuhi Brief-nya, yaitu: Tujuan, Cakupan, Kedalaman, Notasi, Asumsi dan batas, Kesalahan umum, dan Keterkaitan.
- Pada naskah: H1 wajib didahului angka, H2 wajib didahului alfabet, H3 wajib didahului poin-poin.

</details>

<details>
<summary>D. EPUB</summary>

- EPUB reflowable, bukan fixed-layout.
- EPUB adalah artefak, bukan master; master tetap Google Docs sesuai # 8 subbagian A.

</details>

# 6. TARGET PANJANG NASKAH

<details>
<summary>A. Target mengikat</summary>

TARGET MENGIKAT: **4.800 kata per Bab.**

</details>

<details>
<summary>B. Turunan target</summary>

Turunan untuk blueprint yang memakai 14 bab dan 5 subbab per bab (Mekanika):

```
per subbab : 960 kata
per bab    : 4.800 kata
per buku   : 67.200 kata   (14 bab)
satu dokumen Google Docs = satu Buku = 67.200 kata
```

</details>

<details>
<summary>C. Cara menghitung</summary>

- Hitung dengan penghitung kata Google Docs pada dokumen master.
- Yang dihitung: seluruh teks naskah, termasuk subjudul bab dan subbab.
- Yang TIDAK dihitung: judul dokumen, catatan internal agent, komentar.

</details>

<details>
<summary>D. Aturan pemenuhan</summary>

- 4.800 kata per bab adalah LANTAI, bukan plafon. Boleh lebih.
- DILARANG mencapai angka itu dengan pengulangan, pengisian kosong, atau kalimat berputar. Konten berulang adalah pelanggaran KDP tingkat KRITIS.
- Panjang tambahan harus berasal dari pemenuhan Cakupan dan Kedalaman pada Brief subbab, contoh berangka, dan pembahasan kesalahan umum.
- Selisih di bawah 4.800 kata per bab = temuan dan wajib dilaporkan, bukan disembunyikan.

</details>

<details>
<summary>E. Pelaporan jumlah kata</summary>

Laporkan jumlah kata per bab di setiap penyerahan, apa adanya.

</details>

# 7. PANDUAN KERJA

<details>
<summary>A. Urutan kerja</summary>

1. Terima kode dokumen dari Operator.
2. Petakan kode menurut # 4. Bila tidak dapat dipetakan, berhenti dan bertanya.
3. Baca README.md.
4. Baca SATU berkas blueprint dan SATU Buku yang ditunjuk.
5. Ambil dokumen master Google Docs dari Operator.
6. Tulis naskah langsung di Google Docs, bab demi bab, memenuhi Brief tiap subbab.
7. Periksa jumlah kata per bab terhadap 4.800.
8. Periksa mandiri terhadap # 11 LARANGAN.
9. Serahkan kepada Auditor untuk diaudit.
10. Perbaiki bila ada temuan, lalu serahkan kembali.

</details>

<details>
<summary>B. Kondisi STANDBY</summary>

Bila Operator belum memberi kode dokumen: bangun toolkit dan workspace, lalu tunggu kode dokumen dan nama berkas target kerja dari Operator.

</details>

<details>
<summary>C. Golden reference</summary>

Buku yang sudah final dan lolos toko menjadi acuan struktur. Produksi baru MENYALIN struktur, format, dan keputusan dari golden reference.

</details>

<details>
<summary>D. Parking lot dan buku selesai</summary>

Ide atau aturan baru yang muncul di tengah produksi TIDAK dikerjakan di buku berjalan; dicatat untuk buku berikutnya. Buku selesai = selesai, kecuali ada ERROR, bukan ide baru.

</details>

# 8. GOOGLE DOCS

<details>
<summary>A. Prinsip kerja</summary>

- Seluruh penulisan dan penyuntingan naskah dilakukan LANGSUNG di Google Docs.
- Master naskah adalah Google Docs di Google Drive, bukan file lokal.
- Akses ke Google Docs dan Google Drive sudah tersedia secara native melalui integrasi Arena Agent.

</details>

<details>
<summary>B. Aturan dokumen</summary>

- Satu judul = satu dokumen master.
- Dokumen diberikan Operator di chat.
- Dokumen tidak boleh diganti tanpa perintah Operator.
- Jangan membuat dokumen baru hanya karena ronde berbeda.

</details>

<details>
<summary>C. EPUB sebagai artefak</summary>

EPUB adalah artefak produksi. EPUB boleh menjadi file kedua, tetapi hanya setelah naskah stabil dan Operator mengizinkan.

</details>

# 9. AUDIT DAN VALIDASI

<details>
<summary>A. Keputusan PASS / FAIL</summary>

### 1. FAIL

Ada KRITIS atau TINGGI, atau artifact tidak terverifikasi.

### 2. PASS TEKNIS — MENUNGGU KDP PRINT PREVIEWER DAN PLAY BOOKS PREVIEW

Isi dan paket lolos audit. Previewer toko belum diperiksa Operator.

### 3. RILIS

0 KRITIS/TINGGI, Previewer lolos, Operator approve. Agent tidak memutuskan RILIS sendiri.

</details>

<details>
<summary>B. Temuan generik</summary>

Temuan generik (frasa jangkar / meta-instruksi / kebocoran audiens) diklasifikasikan TINGGI jika jumlahnya mencapai atau melewati ambang, dan SEDANG jika di bawah ambang tetapi lebih dari 0. Keduanya wajib masuk laporan dengan lokasi persis.

</details>

# 10. ATURAN AMAZON KDP

<details>
<summary>A. Kualitas Konten KDP</summary>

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

### 10. Konten yang Mengecewakan

- DILARANG: konten yang dipasarkan sebagai langganan atau mengarahkan ke sumber eksternal untuk konten lengkap.
- DILARANG: konten yang tersedia gratis di web (kecuali Anda pemilik hak cipta atau public domain).
- DILARANG: konten yang tujuan utamanya mengiklan/mempromosikan, terlalu pendek, terjemahan buruk, bonus content sebelum konten utama.

</details>

<details>
<summary>B. Daftar Isi (Table of Contents)</summary>

Sumber: https://kdp.amazon.com/en_US/help/topic/G201605700

- Daftar Isi (TOC) WAJIB ada di setiap ebook.
- TOC WAJIB menggunakan hyperlink yang berfungsi dan mengarah ke chapter/bagian yang benar.
- Navigasi Go To (sampul, awal, TOC) WAJIB berfungsi di perangkat Kindle.
- Logical Table of Contents (NCX) tidak boleh hilang.
- Tautan di TOC WAJIB mengikuti urutan kronologis kemunculan konten dalam buku.
- Unnecessary/confusing hyperlinks atau TOC yang salah tempat dapat mengakibatkan buku dihapus dan mempengaruhi status akun.

</details>

# 11. LARANGAN

<details>
<summary>A. Larangan naskah</summary>

- 0 tabel di naskah, dalam bentuk apa pun: tabel data, grid, layout, maupun tabel yang dibuat dari simbol. Di EPUB reflowable tabel pecah dan tidak terbaca. Ganti dengan kalimat bernomor, senarai, atau gambar.
- 0 emoji di seluruh naskah.
- H4, H5, dan H6 dilarang.
- Dilarang menulis naskah dengan Markdown mentah.
- Dilarang menaruh nomor halaman inline di dalam berkas buku.
- Dilarang memaksa bold, italic, underline, atau hyperlink pada teks utama.
- Dilarang memakai teks putih paksa atau latar hitam paksa.
- Dilarang menyisipkan sampul ke dalam berkas naskah.

</details>

<details>
<summary>B. Larangan proses</summary>

- Dilarang membuat laporan atau instruksi sebagai berkas di workspace; laporan dan instruksi wajib disajikan dalam SATU blok kode di chat. Di chat dan laporan, tabel diperbolehkan.
- Dilarang mengubah bahasa target tanpa perintah Operator.
- Dilarang memutuskan RILIS sendiri.
- Dilarang membaca berkas blueprint di luar yang ditunjuk kode dokumen.
- Dilarang mengarang judul, bab, subbab, atau isi yang tidak ada di blueprint.
- Dilarang memutuskan sendiri hal yang membingungkan; wajib eskalasi ke Operator.

</details>
