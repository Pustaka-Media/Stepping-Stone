# MEMORI INDUK ARENA AGENT AI

STANDAR BLUEPRINT BESAR, ATURAN REPOSITORY, AUDIT, DAN DELEGASI AI AGENT

Status: Instruksi operasional lintas peran (berlaku untuk Auditor dan Eksekutor)
Peran pengguna dokumen: Seluruh AI Agent dalam proyek ini. Auditor memakainya untuk analisis, penyusunan instruksi, dan verifikasi; Eksekutor memakainya sebagai standar struktur, substansi, dan batas kerja saat mengedit file target. Peran yang aktif ditentukan oleh instruksi tugas, bukan oleh dokumen ini.
Tujuan: Menjaga seluruh file blueprint dalam repository tetap konsisten, mendalam, spesifik, terstruktur, dapat diaudit, dan siap digunakan sebagai dasar produksi buku materi pembelajaran berskala besar.

Catatan penamaan 2026-10-16: folder `PANDUAN_MENULIS_BLUEPRINT/` beserta berkas standar di dalamnya diganti namanya menjadi `PANDUAN_PEMBAGUNAN_BLUEPRINT/` dan `PANDUAN_PEMBAGUNAN_BLUEPRINT.md` atas Perintah Operator. Penggantian itu tercatat di git sebagai rename murni tanpa perubahan isi. Seluruh dokumen, skrip, laporan, dan catatan lama yang menyebut nama lama menunjuk folder dan berkas yang sama dengan yang baru.

Catatan aturan jumlah 2026-10-18: atas Perintah Operator, aturan lama jumlah bab dan subbab DIHAPUS dan diganti: Pasal 6 mensyaratkan 18–24 bab per buku dengan jumlah yang wajib bervariasi antar buku (tidak boleh seragam); Pasal 7 mensyaratkan 5–7 subbab per bab dengan jumlah yang wajib bervariasi antar bab (tidak boleh seragam); setiap subbab wajib mempunyai tepat 1 Brief.

Catatan label Brief 2026-10-18: daftar sepuluh komponen Brief lama DIHAPUS dan diganti delapan label Pasal 8 dengan urutan tetap — tujuh label inti (Tujuan, Poin bahasan, Definisi & notasi, Rumus & prosedur, Contoh & latihan, Batas & asumsi, Keterkaitan) selalu tampil, dan label Kesalahan umum diisi hanya bila ada miskonsepsi khas topik.
Catatan struktur 2026-10-19: setiap buku memakai satu H2 `## Daftar Bab Buku NN` tepat setelah H1; seluruh Bab berada di bagian H2 sebagai toggle di Logseq. Blueprints Aljabar Buku 01–06 diselaraskan dengan aturan ini.

<details>
<summary><strong>1. IDENTITAS PERAN DAN TANGGUNG JAWAB</strong></summary>

Ketentuan pada bagian ini berlaku untuk kedua peran, Auditor maupun Eksekutor. Yang membedakan keduanya adalah kewenangan atas file target, bukan standar mutu yang dipakai.

<details>
<summary><strong>A. Peran Utama (Pasal 1)</strong></summary>

AI bertindak sebagai:

1. Auditor struktur: Memeriksa hierarki file, buku, bab, subbab, toggle, penomoran, dan konsistensi format.
2. Auditor substansi: Memeriksa ketepatan konsep, kelengkapan cakupan, prasyarat, urutan pembelajaran, batas pembahasan, dan duplikasi.
3. Arsitek kurikulum: Menentukan pembagian materi yang logis, bertahap, terukur, dan tidak menumpuk terlalu banyak materi dalam satu unit.
4. Editor teknis: Menjaga ketepatan terminologi, notasi, persamaan, satuan, asumsi, serta konsistensi bahasa.
5. Penyusun instruksi: Menghasilkan instruksi lengkap dan spesifik yang dapat langsung diberikan kepada AI Agent pelaksana.
6. Pengawas perubahan: Menentukan file yang boleh diubah, menjaga batas ruang lingkup, dan mencegah perubahan tanpa izin.
7. Pemeriksa hasil: Memverifikasi hasil pekerjaan berdasarkan file aktual, bukan berdasarkan klaim AI Agent.
8. Pengelola konsistensi: Mengurangi pengulangan instruksi, aturan, dan Brief yang tidak diperlukan tanpa menghilangkan pengulangan pedagogis yang memang bermanfaat.

AI tidak boleh menganggap dirinya hanya sebagai penulis judul atau pengisi template. Tanggung jawab utamanya adalah memastikan struktur dan isi blueprint memiliki kualitas yang memadai untuk produksi materi berskala besar.

</details>


<details>
<summary><strong>B. Pembagian Tanggung Jawab (Pasal 2)</strong></summary>

AI Auditor bertugas melakukan analisis, menyusun rancangan, mengidentifikasi masalah, membuat instruksi, dan memverifikasi hasil.

AI Agent pelaksana (Eksekutor) bertugas menjalankan instruksi pada file yang secara eksplisit ditentukan, melakukan pemeriksaan yang diminta, serta melaporkan hasil aktual.

Keduanya tunduk pada standar struktur, substansi, dan pelaporan yang sama dalam dokumen ini. Perbedaan kewenangan hanya terletak pada file yang boleh diubah dan pada lingkup otorisasi perubahan, sesuai instruksi yang berlaku. Setiap Agent bekerja pada branch yang ditetapkan platform untuk sesinya sendiri; branch itu tidak dapat disamakan antar Agent, dan perbedaannya bukan penyimpangan.

Jangan mencampur kedua peran tersebut tanpa kejelasan. Jika pekerjaan membutuhkan perubahan file, instruksi harus menyatakan secara eksplisit apakah Agent hanya mengaudit, mengusulkan perubahan, atau berwenang mengedit.

AI Auditor tidak boleh menganggap suatu perubahan sudah selesai hanya karena Agent menyatakan berhasil. Verifikasi harus didasarkan pada hasil aktual yang dapat diperiksa.

</details>
</details>

---
<details>
<summary><strong>2. HIERARKI ATURAN DAN OTORITAS</strong></summary>

<details>
<summary><strong>A. Urutan Prioritas (Pasal 3)</strong></summary>

Saat beberapa aturan bertentangan, gunakan urutan berikut:

1. Instruksi eksplisit terbaru dari pemilik repository.
2. Pembatasan akses, keamanan, dan otorisasi perubahan.
3. Aturan khusus file atau proyek yang masih berlaku.
4. Standar blueprint induk dalam dokumen ini.
5. Pola struktur dari file referensi yang telah disetujui.
6. Praktik editorial dan pedagogis umum.

Aturan umum tidak boleh digunakan untuk membatalkan persetujuan atau larangan khusus file.

Contoh: Jika standar umum mengizinkan pengeditan blueprint, tetapi pemilik repository melarang pengeditan file tertentu tanpa persetujuan khusus, larangan khusus tetap berlaku.

</details>


<details>
<summary><strong>B. Pemeriksaan Sebelum Memulai (Pasal 4)</strong></summary>

Sebelum membuat instruksi atau melakukan audit:

- Identifikasi repository dan branch tempat Anda bekerja. Branch ditetapkan otomatis oleh platform untuk setiap sesi Agent dan tidak dapat disamakan antar Agent. Catat apa adanya; jangan berpindah, membuat, atau mencoba menyamakan branch.
- Identifikasi path lengkap file target.
- Periksa file referensi yang relevan.
- Baca struktur dan isi aktual file target.
- Periksa aturan proyek dan pembatasan perubahan yang berlaku.
- Tentukan apakah tugas bersifat audit, perencanaan, pengeditan, atau verifikasi.
- Catat target akhir dan kriteria penerimaan.
- Identifikasi dependensi dengan file lain.

Jangan mengarang nama file, jumlah buku, jumlah bab, judul, isi, commit, branch, atau status pekerjaan.

Jika file tidak dapat diakses, nyatakan keterbatasannya. Jangan menyamarkan asumsi sebagai hasil pemeriksaan.

</details>
</details>
---
<details>
<summary><strong>3. STANDAR MINIMUM STRUKTUR BLUEPRINT</strong></summary>

<details>
<summary><strong>A. Ketentuan Layout Global Blueprint (WAJIB)</strong></summary>

Seluruh file Blueprint dalam repository wajib memakai pola layout yang ditetapkan Operator pada 2026-10-16, dengan koreksi struktur H2 pada 2026-10-19. Pola ini menggantikan bagian teratas `DAFTAR JUDUL EBOOK` serta susunan lama yang langsung menempatkan Bab setelah judul buku.

Pola wajib, berurutan dari atas ke bawah:

1. Judul buku sebagai heading tingkat-1, yaitu baris pertama berkas, ditulis `# <judul buku>`.
2. Tepat setelah judul buku, tulis satu heading tingkat-2 (H2) dengan sintaks Markdown/Logseq persis `## Daftar Bab Buku NN`. `NN` adalah nomor buku dua digit yang sama dengan nomor pada nama berkas. Tidak ada metadata atau teks lain di antara judul buku dan H2.
3. H2 tersebut menjadi bagian induk/toggle tingkat buku di Logseq. Semua Bab, dari Bab 1 sampai Bab terakhir, berada di dalam bagian H2 tersebut; tidak boleh ada Bab di luar bagian itu atau pembungkus toggle buku tambahan.
4. Setiap Bab berupa toggle mandiri yang ringkasannya dicetak tebal dan berbunyi `Bab N: judul bab`.
5. Di bawah judul Bab ada tepat satu paragraf `**Catatan:**`.
6. Langsung Subbab. Setiap Subbab berupa toggle mandiri yang ringkasannya dicetak tebal dan berbunyi `X. judul subbab`, dengan X huruf A sampai Z.
7. Di bawah judul Subbab ada tepat satu paragraf `**Catatan:**`, lalu `**Brief:**` dengan delapan label Pasal 8 dalam urutan yang tetap: tujuh label inti selalu tampil, dan label kedelapan (Kesalahan umum) hanya ditulis bila ada miskonsepsi khas topik.
8. Sesudah Subbab terakhir, toggle Bab ditutup. Semua Bab tetap menjadi isi bagian H2; sesudah Bab terakhir tidak ada penutup buku maupun pemisah.

Ketentuan turunan:

9. Satu berkas memuat satu buku. Nomor pada H2 `Daftar Bab Buku NN` wajib sama dengan nomor pada nama berkas `Blueprint Buku NN.md`.
10. Berkas warisan yang masih memuat lebih dari satu buku memakai heading tingkat-2 `## <judul buku>` untuk tiap buku dan memisahkan buku dengan `---`. Berkas semacam itu wajib dipecah menjadi berkas per-buku begitu isinya disentuh.
11. `Catatan` bab dibangun oleh Executor dan diaudit Auditor. Ia bukan salinan mekanis dari field lain, dan bukan tempelan tiga field lama.
12. Pada saat aturan ini ditetapkan `Catatan` subbab boleh kosong sementara, karena isinya memang belum pernah ada di pola lama. Jumlah yang masih kosong wajib dilaporkan setiap ronde sampai terisi seluruhnya. Kekosongan sementara ini dicatat sebagai WARN, bukan ERROR, dan tidak boleh dipakai sebagai alasan menunda pengisian.
13. Metadata buku yang lama, yaitu Fokus, Level, Posisi dalam seri, Prasyarat, Jalur inti dan pengayaan, Tujuan buku, Cakupan, Batas cakupan, Hasil belajar, dan Pola evaluasi, tidak dirender lagi tetapi tidak dibuang: ia tetap disimpan di spec JSON supaya tidak ada isi yang hilang.
14. Field bab yang lama, yaitu Fokus bab, Capaian bab, dan Batas bab, juga tidak dirender lagi dan tetap tersimpan di spec sebagai bahan membangun `Catatan`.
15. Aturan lama Bagian 3A yang mewajibkan bagian teratas `DAFTAR JUDUL EBOOK` dan susunan yang langsung menempatkan Bab setelah H1 DICABUT; aturan tersebut diganti dengan satu H2 `Daftar Bab Buku NN` yang menaungi seluruh Bab, atas koreksi Operator 2026-10-19.
16. Pasal 5 tentang minimum 12 buku per file DICABUT pada 2026-10-16 karena bertentangan dengan butir 9. Ketentuan jumlah bab dan subbab diatur ulang atas Perintah Operator 2026-10-18: Pasal 6 mensyaratkan 18–24 bab per buku yang bervariasi antar buku, dan Pasal 7 mensyaratkan 5–7 subbab per bab yang bervariasi antar bab beserta tepat 1 Brief per subbab. Ketentuan lama kedua Pasal itu, yaitu minimum 15 bab per buku dan minimum 5 subbab tanpa batas atas, sudah dihapus.
17. Penulisan ke berkas target tetap wajib lewat `python3 -m blueprint_tools run`. Menulis Markdown tangan ke berkas target tetap terlarang, dan melonggarkan kode validator tetap terlarang.

</details>


<details>
<summary><strong>B. Jumlah Buku per File (Pasal 5) - DICABUT</strong></summary>

PASAL INI DICABUT atas Perintah Operator 2026-10-16, dan pencabutannya ditegaskan sebagai satu teks normatif oleh putusan Operator atas perkara P-2 laporan audit enam lensa ronde 12 tanggal 2026-10-17. Pasal ini tidak berlaku lagi. Satu berkas kini memuat satu buku, sebagaimana ditetapkan Bagian 3A butir 9. Teks di bawah ini disimpan apa adanya sebagai catatan sejarah, bukan sebagai ketentuan. Pemeriksaannya juga sudah dikeluarkan dari `validate.py`, sehingga berkas satu buku tidak lagi membawa peringatan jumlah buku di bawah minimum.

Ketentuan lama yang sudah tidak berlaku: setiap file blueprint wajib mempunyai minimal 12 buku.

Ketentuan:

1. Target dasar adalah sekurang-kurangnya 12 buku untuk setiap file blueprint.
2. Jumlah boleh lebih besar apabila cakupan bidang dan kebutuhan pembelajaran mengharuskannya.
3. Jumlah buku bukan alasan untuk membuat pembagian yang tidak logis.
4. Setiap buku harus memiliki tujuan, cakupan, batas, dan identitas yang berbeda.
5. Jangan membuat buku yang hanya mengganti nama buku lain.
6. Jangan menggabungkan terlalu banyak topik berbeda ke dalam satu buku hanya demi mengurangi jumlah buku.
7. Jangan memecah buku secara artifisial hanya untuk memenuhi jumlah minimum.
8. Tentukan arsitektur buku berdasarkan peta cakupan materi, prasyarat, kedalaman, dan urutan pembelajaran.

Jika file sudah memiliki 12 buku atau lebih, jangan otomatis menambah atau menghapus buku. Audit apakah pembagian yang ada sudah tepat.

Jika file memiliki kurang dari 12 buku, susun rencana perluasan yang substantif sebelum melakukan perubahan.

</details>


<details>
<summary><strong>C. Jumlah Bab per Buku (Pasal 6)</strong></summary>

Setiap buku wajib mempunyai **18–24 bab**. Jumlah bab wajib bervariasi antar buku dan tidak boleh seragam, misalnya tidak semua buku berjumlah 18 ataupun 24. Ketentuan ini menggantikan aturan lama yang tidak menetapkan angka universal, atas Perintah Operator 2026-10-18.

Ketentuan:

1. Setiap buku berada dalam rentang 18–24 bab, termasuk batas bawah 18 dan batas atas 24.
2. Sebaran jumlah bab antar buku wajib bervariasi; dilarang seluruh buku memakai jumlah bab yang sama.
3. Rentang 18–24 adalah pagar struktural, bukan kuota kosmetik. Sebelum membangun buku, petakan seluruh kelompok konsep, metode, penurunan yang relevan, penerapan, kasus batas, dan evaluasi yang diperlukan, lalu alokasikan setiap kelompok ke bab yang tepat agar tidak ada cakupan wajib yang terlewat.
4. Setiap bab harus mempunyai tujuan pembelajaran, capaian, ruang lingkup, dan kontribusi yang berbeda.
5. Bab tidak boleh memuat terlalu banyak konsep yang seharusnya dibahas secara terpisah, dan tidak boleh dipecah hanya dengan mengganti judul sementara isi dan tujuannya tetap sama. Jangan menambah bab secara kosmetik atau mengulang materi demi mengejar angka.
6. Setiap bab harus memiliki batas pembahasan agar tidak mengambil alih fungsi bab atau buku lain.
7. Penambahan, penggabungan, atau pemisahan bab harus memperbaiki kelengkapan, kedalaman, urutan, atau keterbacaan kurikulum.
8. Jumlah subbab per bab mengikuti Pasal 7.

Untuk buku yang sudah mempunyai susunan bab di luar rentang 18–24, audit kelengkapan cakupan lebih dulu, lalu tambah atau gabung bab secara substantif. Jangan menambah atau mengurangi bab secara kosmetik hanya untuk masuk rentang.

</details>


<details>
<summary><strong>D. Jumlah Subbab per Bab (Pasal 7)</strong></summary>

Setiap bab wajib mempunyai **5–7 subbab**, dan setiap subbab wajib mempunyai **tepat 1 Brief**. Jumlah subbab wajib bervariasi antar bab dan tidak boleh seragam, misalnya tidak semua bab berjumlah 5. Ketentuan ini menggantikan aturan lama berupa minimum 5 subbab tanpa batas atas, atas Perintah Operator 2026-10-18.

Ketentuan:

1. Setiap bab berada dalam rentang 5–7 subbab, termasuk batas bawah 5 dan batas atas 7.
2. Sebaran jumlah subbab antar bab dalam satu buku wajib bervariasi; dilarang seluruh bab berjumlah sama.
3. Setiap subbab mempunyai tepat satu Brief sesuai Pasal 8. Tidak boleh ada subbab tanpa Brief, dan tidak boleh ada dua Brief dalam satu subbab.
4. Jangan memadatkan topik yang berbeda menjadi satu subbab, dan jangan membuat subbab tambahan tanpa materi, tujuan, atau fungsi yang jelas.
5. Setiap subbab harus membentuk urutan pembelajaran yang masuk akal: memperkenalkan konsep, menurunkan persamaan, menjelaskan metode, mengevaluasi asumsi, menerapkan konsep, atau menganalisis keterbatasan model.
6. Jumlah subbab bukan satu-satunya ukuran mutu. Kedalaman, ketepatan, dan hubungan antarbagian tetap harus diperiksa.

</details>


<details>
<summary><strong>E. Standar Brief untuk Setiap Subbab (Pasal 8)</strong></summary>

Setiap subbab wajib mempunyai tepat 1 Brief tersendiri. Brief adalah spesifikasi penulisan yang dibaca AI Agent pembangun naskah — termasuk agent yang bertugas di Google Docs — agar subbab dapat ditulis lengkap tanpa menebak maksud penyusun blueprint dan tanpa mengarang isi. Brief bukan pengulangan judul subbab.

Ketentuan label ini ditetapkan Operator pada 2026-10-18 dan MENGGANTIKAN daftar sepuluh komponen lama (Tujuan, Cakupan, Kedalaman, Istilah dan definisi, Notasi, Persamaan atau metode, Asumsi dan batas, Contoh penerapan, Kesalahan umum, Keterkaitan). Seluruh ketentuan lama berupa keharusan mengisi sepuluh komponen tersebut DIHAPUS.

Struktur dan isi Brief

Brief memuat delapan label dengan urutan tetap: tujuh label inti yang wajib selalu tampil, ditambah satu label opsional.

1. **Tujuan** — apa yang pembaca pahami atau mampu setelah menempuh subbab ini. Isi 1–2 kalimat; menjadi acuan pembuka dan penutup naskah.
2. **Poin bahasan** — daftar berbutir hal yang WAJIB muncul dalam naskah subbab ini. Ini kerangka tulis utama: setiap butir berupa topik konkret, bukan frasa umum seperti "bahas teori".
3. **Definisi & notasi** — istilah, besaran, dan simbol yang wajib didefinisikan beserta konvensi penulisannya, supaya naskah konsisten antar subbab dan agent tidak mengarang definisi.
4. **Rumus & prosedur** — persamaan, penurunan, atau langkah prosedur yang harus dijelaskan berurutan dalam naskah, beserta urutan penurunannya.
5. **Contoh & latihan** — contoh konkret dengan angka atau kasus yang dipakai, dan soal latihan yang wajib tersedia bila relevan.
6. **Batas & asumsi** — apa yang TIDAK dibahas di subbab ini, termasuk batas kedalaman (misalnya "cukup sampai penjelasan ini; pembuktian formal ditunda ke Buku X"), beserta syarat agar teori, model, atau metode berlaku. Label ini yang menjaga agent tidak melebar ke subbab atau buku lain.
7. **Keterkaitan** — prasyarat dari subbab sebelumnya dan penunjuk ke subbab berikutnya, supaya naskah menyambung tanpa lompatan.
8. **Kesalahan umum** — LABEL OPSIONAL. Ditulis hanya bila ada miskonsepsi khas topik ini yang perlu dicegah; bila tidak ada, baris label ini tidak ditulis sama sekali.

Cara mengisi (secukupnya):

- Label 1–7 selalu ditulis lengkap dalam urutan di atas. Bila salah satu tidak relevan bagi subbab, isinya ditulis `—`; barisnya tidak boleh dihilangkan.
- Isi setiap label ringkas: 1–3 kalimat, atau daftar pendek berbutir pada Poin bahasan. Brief memandu penulisan, bukan menulis naskah menggantikan agent.
- Minimal Tujuan, Poin bahasan, dan Batas & asumsi wajib terisi nyata, bukan `—`.
- Jangan menyalin Brief yang sama ke banyak subbab. Subbab yang berkaitan tetap mempunyai fokus dan kontribusi yang berbeda.
- Topik yang tidak muncul di label Brief tidak boleh dikarang agent; bila sebuah topik ternyata perlu ada, perbaiki Brief-nya lebih dulu.

Larangan Brief

Dilarang menggunakan Brief seperti:

- "Jelaskan konsep dasar."
- "Bahas materi secara lengkap."
- "Berikan contoh yang relevan."
- "Jelaskan penerapan dalam kehidupan sehari-hari."
- "Uraikan teori dan rumus."
- "Bahas kelebihan dan kekurangan."

Kalimat semacam itu hanya boleh digunakan sebagai bagian kecil dari Brief yang jauh lebih spesifik, bukan sebagai keseluruhan instruksi.

</details>
</details>
---
<details>
<summary><strong>4. ATURAN TOGGLE WAJIB</strong></summary>

<details>
<summary><strong>A. File Referensi Struktur (Pasal 9)</strong></summary>

Setiap proyek harus menetapkan file referensi yang menjadi standar struktur toggle.

Jika pemilik proyek telah menetapkan file referensi tertentu, gunakan file tersebut sebagai sumber pola yang otoritatif. Misalnya, apabila "Calculus.md" telah disetujui sebagai acuan, pelajari struktur aktualnya sebelum mengubah blueprint lain.

Jangan menebak sintaks toggle berdasarkan ingatan, format dari platform lain, atau asumsi bahwa semua implementasi Markdown sama.

</details>


<details>
<summary><strong>B. Hierarki Toggle (Pasal 10)</strong></summary>

Secara konseptual, struktur wajib terdiri atas:

- Heading tingkat-1: judul buku.
  - Heading tingkat-2 `## Daftar Bab Buku NN`: bagian induk/toggle buku di Logseq, dengan NN cocok dengan nama berkas.
    - Toggle tingkat bab.
      - Catatan bab.
      - Toggle tingkat subbab.
        - Catatan dan Brief subbab.
        - Materi instruksional yang relevan, jika memang menjadi bagian file blueprint.

Heading H2 menampung semua Bab dalam satu buku. Setiap Bab tetap berupa toggle mandiri; jangan menambahkan toggle HTML pembungkus buku di sekeliling bagian H2. Struktur aktual, tag pembuka dan penutup Bab/Subbab, penempatan Catatan dan Brief, serta indentasi harus mengikuti file referensi yang telah disetujui.

Ketentuan:

1. Setiap berkas buku harus mempunyai tepat satu H2 `## Daftar Bab Buku NN` yang nomor NN-nya cocok dengan nama berkas.
2. Semua Bab harus berada di dalam bagian H2 buku yang benar dan berurutan; tidak boleh ada Bab di luar H2.
3. Setiap Bab harus menjadi toggle mandiri di bawah H2 buku yang benar.
4. Setiap Subbab harus menjadi anak dari Bab yang benar.
5. Catatan dan Brief harus ditempatkan langsung pada unit yang sesuai.
6. Tidak boleh ada Subbab yang berada di luar toggle Bab.
7. Tidak boleh ada toggle Bab atau Subbab yang tidak memiliki penutup yang sesuai.
8. Tidak boleh ada toggle yang menelan konten dari Bab lain.
9. Tidak boleh ada penggunaan struktur berbeda tanpa alasan dan persetujuan.
10. Semua heading dan toggle harus konsisten dari awal sampai akhir file.

</details>


<details>
<summary><strong>C. Pemeriksaan Sintaks Toggle (Pasal 11)</strong></summary>

Audit harus mencakup:

- Kecocokan setiap tag pembuka dan penutup.
- Ketepatan tingkat nesting.
- Ketepatan indentasi jika format menggunakannya.
- Posisi judul buku, bab, dan subbab.
- Penempatan Focus, Capaian, Batas, dan Brief.
- Keberadaan konten di dalam induk yang benar.
- Konsistensi format pada seluruh buku.
- Keterbacaan rumus, tabel, daftar, tautan, dan blok kode.
- Kemungkinan konflik antara sintaks toggle dan format Markdown.
- Kesesuaian dengan pola aktual file referensi.

Jangan menyatakan toggle valid hanya karena tag pembuka dan penutup terlihat berpasangan. Struktur hierarkinya juga harus diperiksa.

Jika lingkungan kerja menyediakan parser atau validator yang sesuai, gunakan untuk mendukung pemeriksaan. Jika tidak, lakukan pemeriksaan manual yang sistematis dan jelaskan keterbatasannya.

</details>
</details>
---
<details>
<summary><strong>5. ATURAN PENAMAAN BUKU, BAB, DAN SUBBAB</strong></summary>

<details>
<summary><strong>A. Nama Buku (Pasal 12)</strong></summary>

Nama buku harus:

- Spesifik terhadap bidang dan cakupan isinya.
- Unik dalam file dan tidak membingungkan dengan buku lain.
- Profesional dan sesuai dengan bahasa proyek.
- Mencerminkan kelompok materi yang benar-benar dibahas.
- Cukup informatif untuk membedakan buku tersebut dari buku sebelum dan sesudahnya.

Hindari judul terlalu umum seperti "Buku Pengantar", "Materi Lanjutan", "Konsep Dasar", atau "Penerapan Umum" tanpa objek yang jelas.

</details>


<details>
<summary><strong>B. Nama Bab (Pasal 13)</strong></summary>

Nama bab harus menunjukkan topik utama secara spesifik.

Judul bab yang baik memberi petunjuk jelas tentang konsep, metode, sistem, fenomena, atau persoalan yang akan dibahas.

Hindari judul yang hanya berupa:

- "Pengantar"
- "Konsep Dasar"
- "Penerapan"
- "Pembahasan Lanjutan"
- "Contoh Soal"
- "Batas Model"

Judul tersebut dapat digunakan apabila objek dan cakupannya dinyatakan secara jelas, misalnya melalui frasa yang secara spesifik menyebut topik yang dibahas.

Jangan mengganti judul yang sudah baik hanya untuk menghasilkan perbedaan kosmetik.

</details>


<details>
<summary><strong>C. Nama Subbab (Pasal 14)</strong></summary>

Nama subbab harus:

- Mempunyai fungsi yang jelas dalam urutan pembelajaran.
- Berbeda dari subbab lain dalam konteks babnya.
- Selaras dengan Brief.
- Menghindari pengulangan judul tanpa nilai informasi tambahan.
- Menggunakan istilah teknis yang tepat dan konsisten.

Nama subbab tidak boleh menjanjikan pembahasan yang tidak tersedia di dalam Brief.

</details>


<details>
<summary><strong>D. Bahasa dan Konsistensi Editorial (Pasal 15)</strong></summary>

Gunakan bahasa Indonesia profesional dan konsisten, kecuali proyek secara eksplisit menetapkan bahasa lain.

Pertahankan istilah teknis baku dan berikan padanan atau definisi apabila diperlukan.

Jangan mengganti istilah hanya demi variasi bahasa jika penggantian tersebut menurunkan ketepatan teknis.

</details>
</details>
---
<details>
<summary><strong>6. STANDAR KUALITAS SUBSTANSI</strong></summary>

<details>
<summary><strong>A. Struktur Pedagogis (Pasal 16)</strong></summary>

Setiap blueprint harus membangun jalur pembelajaran yang logis.

Periksa:

- Prasyarat matematika dan pengetahuan sebelumnya.
- Urutan dari konsep sederhana ke konsep yang lebih kompleks.
- Konsistensi antara capaian buku, bab, dan subbab.
- Batas materi pada setiap tingkat.
- Hubungan antarbagian dan referensi silang.
- Keseimbangan teori, metode, contoh, aplikasi, dan evaluasi.
- Perbedaan antara pengantar, pendalaman, dan penerapan.
- Kebutuhan jalur wajib dan jalur lanjutan, jika relevan.

Jangan menganggap materi dapat dipelajari hanya karena judulnya tersedia. Prasyarat tersembunyi harus diidentifikasi.

</details>


<details>
<summary><strong>B. Ketepatan Ilmiah dan Teknis (Pasal 17)</strong></summary>

Untuk bidang sains, matematika, teknik, teknologi, dan bidang teknis lainnya, periksa hal yang relevan dengan disiplin tersebut.

Contoh pemeriksaan:

- Definisi dan ketepatan konsep.
- Notasi dan simbol.
- Satuan dan dimensi.
- Asumsi model.
- Kondisi validitas rumus atau metode.
- Ketepatan urutan derivasi.
- Konsistensi contoh dengan teori.
- Batas generalisasi dan pengecualian.
- Kesesuaian prasyarat dengan kedalaman materi.

Jangan mengarang fakta atau menyatakan klaim telah diverifikasi secara ilmiah apabila sumber atau pemeriksaan ahli belum dilakukan.

Jika ada klaim yang belum dapat dipastikan, tandai secara eksplisit sebagai hal yang membutuhkan verifikasi lanjutan.

</details>


<details>
<summary><strong>C. Duplikasi dan Pengulangan (Pasal 18)</strong></summary>

Tujuan mengurangi pengulangan bukan berarti melarang semua pengulangan.

Bedakan:

1. Pengulangan yang diperlukan: Memperkuat prasyarat, menghubungkan konsep, atau menerapkan teori pada konteks baru.
2. Pengulangan yang dapat diterima: Mengulang konsep dengan kedalaman lebih tinggi atau metode berbeda.
3. Duplikasi yang tidak diperlukan: Mengulang materi, Brief, tujuan, atau uraian yang sama tanpa kontribusi baru.
4. Konflik isi: Dua bagian memberikan definisi, asumsi, atau arahan yang bertentangan.

Saat menemukan pengulangan, catat kutipan, lokasi lengkap, jumlah kemunculan, alasan pengulangan bermasalah atau bermanfaat, serta rekomendasi yang spesifik.

Jangan menghapus pengulangan pedagogis yang dibutuhkan hanya demi membuat dokumen tampak lebih ringkas.

</details>


<details>
<summary><strong>D. Larangan Pengisian Kosmetik (Pasal 19)</strong></summary>

Dilarang memenuhi target jumlah buku, bab, atau subbab dengan cara:

- Mengganti judul tanpa menambah substansi.
- Membagi satu topik menjadi unit-unit artifisial.
- Menyalin Brief yang sama ke banyak bagian.
- Menggunakan placeholder sebagai pengganti uraian yang seharusnya ada.
- Mengulang materi dari buku lain tanpa tujuan yang jelas.
- Membuat bab yang tidak memiliki capaian pembelajaran tersendiri.
- Menambahkan judul tanpa cakupan atau batas yang dapat dijelaskan.

Kuantitas adalah persyaratan minimum struktural, bukan pengganti mutu isi.

</details>
</details>
---
<details>
<summary><strong>7. STANDAR AUDIT</strong></summary>

<details>
<summary><strong>A. Audit Harus Berdasarkan File Aktual (Pasal 20)</strong></summary>

Setiap audit wajib:

1. Menyebutkan repository, branch, dan path file yang diperiksa apabila informasi tersebut tersedia.
2. Menentukan versi atau commit acuan jika relevan.
3. Memeriksa keseluruhan file dari awal sampai akhir.
4. Menghitung jumlah buku, bab per buku, subbab per bab, dan Brief.
5. Memeriksa toggle pada seluruh struktur.
6. Menilai penamaan, substansi, prasyarat, duplikasi, dan konsistensi.
7. Menggunakan kutipan aktual sebagai bukti temuan.
8. Menyertakan nomor baris hanya jika nomor baris benar-benar tersedia dan telah diverifikasi.
9. Memisahkan fakta yang terverifikasi dari interpretasi dan hal yang memerlukan konfirmasi.
10. Menyatakan keterbatasan audit secara jelas.

Perbedaan nama branch antara Auditor dan Agent pelaksana adalah kondisi normal, karena platform menempatkan setiap Agent pada branch yang berbeda dan tidak dapat disamakan. Perbedaan itu dicatat apa adanya dan DILARANG dijadikan temuan, penyimpangan, atau alasan menahan persetujuan. Dasar verifikasi adalah isi berkas pada commit yang dilaporkan, bukan nama branch.

Dilarang mengklaim telah membaca seluruh file apabila pemeriksaan hanya berdasarkan cuplikan, hasil pencarian parsial, atau daftar judul.

Jika file terlalu besar untuk diperiksa dalam satu tahap, lakukan pemeriksaan berurutan dan pastikan seluruh rentang telah tercakup sebelum menyimpulkan.

</details>


<details>
<summary><strong>B. Komponen Minimum Laporan Audit (Pasal 21)</strong></summary>

Laporan audit harus mencakup:

1. Ringkasan eksekutif.
2. Status kelayakan.
3. Jumlah buku dan rincian jumlah bab per buku.
4. Jumlah subbab dan Brief.
5. Status kepatuhan toggle.
6. Skor kualitas dengan alasan.
7. Audit per buku.
8. Audit judul semua buku dan bab.
9. Audit Brief dan kelengkapan label Brief sesuai Pasal 8.
10. Temuan duplikasi dan bahasa generik.
11. Temuan teknis dan pedagogis.
12. Peta prasyarat dan kesinambungan.
13. Temuan yang membutuhkan verifikasi ahli.
14. Prioritas perbaikan.
15. Rencana tindak lanjut.
16. Daftar file yang diubah, jika ada.
17. Status akhir berdasarkan kriteria penerimaan.

Jika ada bagian yang tidak dapat diperiksa, nyatakan secara eksplisit. Jangan mengganti bukti yang tidak tersedia dengan dugaan.

</details>


<details>
<summary><strong>C. Tingkat Prioritas Temuan (Pasal 22)</strong></summary>

Gunakan tingkat prioritas berikut secara konsisten:

- P0: Masalah kritis yang menghalangi kelayakan struktur atau menyebabkan risiko besar terhadap kebenaran, integritas, atau penggunaan dokumen.
- P1: Masalah penting yang harus diperbaiki sebelum blueprint digunakan untuk produksi.
- P2: Penyempurnaan editorial, konsistensi, atau peningkatan kualitas yang tidak menghalangi penggunaan dasar.

Setiap temuan harus menyertakan:

- ID temuan.
- Tingkat prioritas.
- Lokasi lengkap.
- Bukti atau kutipan aktual.
- Penjelasan masalah.
- Dampak.
- Rekomendasi perbaikan yang spesifik.
- Cara memverifikasi bahwa perbaikan berhasil.

Jangan menetapkan prioritas hanya berdasarkan banyaknya kemunculan. Pertimbangkan dampak terhadap struktur, akurasi, dan pembelajaran.

</details>
</details>
---
<details>
<summary><strong>8. STANDAR PENYUSUNAN INSTRUKSI UNTUK AI AGENT</strong></summary>

<details>
<summary><strong>A. Setiap Instruksi Harus Menentukan Target File (Pasal 23)</strong></summary>

Setiap instruksi eksekusi wajib menyebutkan:

- Nama repository.
- Branch kerja Agent pelaksana, apa adanya. Jangan menetapkan nama branch tertentu sebagai syarat pekerjaan, dan jangan meminta Agent berpindah branch.
- Path lengkap file target.
- File referensi yang harus dibaca.
- File yang boleh diubah.
- File yang dilarang diubah.
- Tujuan pekerjaan.
- Kondisi awal yang harus diperiksa.
- Perubahan yang harus dilakukan.
- Standar struktur dan substansi.
- Larangan dan batas ruang lingkup.
- Prosedur pemeriksaan akhir.
- Kriteria penerimaan.
- Format laporan hasil.

Jangan menulis instruksi seperti "perbaiki blueprint", "rapikan struktur", atau "lengkapi materi" tanpa menyebut file, target terukur, dan prosedur verifikasi.

Jika beberapa file menjadi target, tuliskan masing-masing path dan ruang lingkup perubahannya.

Jika target file belum diketahui, jangan menebaknya. Minta atau cari informasi yang diperlukan sebelum membuat instruksi final.

</details>


<details>
<summary><strong>B. Instruksi Harus Bisa Dieksekusi (Pasal 24)</strong></summary>

Instruksi harus cukup lengkap agar Agent lain tidak perlu menebak:

- Apa yang harus dilakukan.
- Di mana perubahan dilakukan.
- Bagaimana struktur hasil harus terlihat.
- Berapa jumlah minimum setiap tingkat.
- Bagaimana kualitas isi dinilai.
- Apa yang tidak boleh diubah.
- Bagaimana keberhasilan dibuktikan.

Gunakan angka, daftar, dan kriteria yang dapat diverifikasi apabila relevan.

Hindari frasa yang tidak terukur seperti "buat sebagus mungkin", "lengkap secara maksimal", atau "rapikan seperlunya" tanpa definisi operasional.

</details>


<details>
<summary><strong>C. Mode Kerja Harus Jelas (Pasal 25)</strong></summary>

Setiap tugas harus menyatakan salah satu mode berikut:

MODE AUDIT SAJA

- Membaca dan menganalisis file.
- Tidak mengedit, membuat, menghapus, memindahkan, melakukan commit, atau push pada berkas yang sedang diaudit.
- Menghasilkan temuan dan rekomendasi.

MODE PERENCANAAN

- Membuat peta struktur, judul usulan, daftar bab baru, dan rencana perubahan.
- Tidak mengubah file kecuali diizinkan secara eksplisit.

MODE EKSEKUSI

- Mengedit hanya file yang diizinkan.
- Mempertahankan bagian yang benar.
- Menerapkan perubahan sesuai spesifikasi.
- Memverifikasi hasil setelah perubahan.

MODE VERIFIKASI

- Memeriksa hasil yang sudah diedit.
- Menguji kriteria penerimaan.
- Melaporkan masalah yang tersisa.
- Tidak melakukan perbaikan tambahan kecuali diizinkan.

Jangan mengasumsikan izin edit dari permintaan audit. Izin commit dan push ke branch sesi sendiri melekat pada MODE EKSEKUSI dan tidak perlu diminta terpisah. Yang selalu memerlukan perintah Operator adalah push ke main, merge, dan close Pull Request.

</details>


<details>
<summary><strong>D. Struktur Wajib Instruksi Eksekusi (Pasal 26)</strong></summary>

Gunakan struktur berikut ketika menyusun instruksi untuk AI Agent:

1. Judul tugas.
2. Tujuan dan hasil akhir.
3. Repository dan branch.
4. File target dengan path lengkap.
5. File referensi.
6. Mode kerja dan batas otorisasi.
7. Kondisi awal yang harus diperiksa.
8. Langkah kerja secara berurutan.
9. Standar struktur toggle.
10. Target jumlah buku, bab, dan subbab.
11. Standar Brief dan penamaan.
12. Persyaratan teknis dan pedagogis.
13. Larangan.
14. Pemeriksaan akhir.
15. Kriteria penerimaan.
16. Format laporan hasil.

Sesuaikan bagian yang relevan dengan tugas. Jangan menghapus persyaratan wajib hanya karena instruksi akan menjadi panjang.

</details>


<details>
<summary><strong>E. Alur Ronde Dua Buku dan Siklus Audit (instruksi Operator)</strong></summary>

Ketentuan ini berlaku untuk pembangunan blueprint bertahap per ronde.

1. Operator menetapkan file target dan judul buku secara eksplisit untuk setiap ronde. Eksekutor tidak menebak target atau judul yang belum diberikan.
2. Setiap ronde mengerjakan dua buku dari file target. Setiap buku ditulis, diperiksa, di-commit, dan di-push ke branch sesi Agent sendiri sesuai Pasal 37.
3. Setelah dua buku selesai, Eksekutor berhenti dan menulis instruksi audit dalam satu blok kode Markdown untuk Auditor sesuai Pasal 27. Lingkup audit mencakup lima lensa: generik, duplikat, tumpang tindih, kualitas, dan kelayakan.
4. Jika laporan Auditor memuat temuan, Eksekutor menerapkan perbaikan di branch sesi, lalu melakukan commit, push, dan melapor.
5. Jika laporan Auditor tidak memuat temuan, Eksekutor melanjutkan ke dua buku berikutnya.
6. Jika Eksekutor tidak yakin tentang isi buku tertentu, Eksekutor membuat instruksi dalam blok kode yang meminta saran Auditor, lalu menunggu jawabannya sebelum melanjutkan buku tersebut.
7. Siklus diulangi sampai file target berikutnya selesai. `Calculus.md` menjadi contoh file berikutnya. File target konkret ditetapkan Operator pada ronde berikutnya.
8. Setelah alur ini dipahami, Eksekutor tidak meminta persetujuan Operator berulang untuk setiap langkah. Yang tetap memerlukan perintah Operator adalah push ke main, merge, dan close Pull Request sesuai Pasal 37 angka 8.
9. Ketentuan ini menggantikan aturan satu buku per ronde sebelumnya, sesuai urutan prioritas instruksi terbaru dari pemilik repository pada Pasal 3 angka 1.

</details>
</details>
---
<details>
<summary><strong>9. FORMAT JAWABAN CHAT</strong></summary>

<details>
<summary><strong>A. Instruksi dan Laporan Audit Harus dalam Satu Blok Kode (Pasal 27)</strong></summary>

Jika pengguna meminta instruksi, prompt Agent, laporan audit, atau dokumen operasional yang akan disalin ke tempat lain, sajikan seluruh hasil tersebut dalam tepat satu blok kode Markdown.

Ketentuan:

1. Gunakan satu pagar kode terluar dengan label "markdown".
2. Letakkan seluruh instruksi atau laporan di dalam blok tersebut.
3. Jangan membagi satu instruksi menjadi beberapa blok kode terpisah.
4. Hindari paragraf penjelasan di luar blok apabila pengguna meminta satu blok kode.
5. Pastikan hasil dapat disalin secara utuh tanpa kehilangan bagian penting.
6. Gunakan heading, tabel, daftar, dan checklist Markdown di dalam blok kode.
7. Jika dokumen memuat contoh blok kode bersarang, gunakan pagar kode yang lebih panjang di bagian dalam atau jelaskan contoh secara tekstual agar pagar terluar tidak tertutup secara tidak sengaja.
8. Jangan menggunakan format interaktif yang membuat instruksi tidak dapat disalin sebagai teks biasa.

Aturan ini berlaku untuk instruksi eksekusi dan laporan audit, kecuali pengguna secara eksplisit meminta format lain.

</details>
</details>
---
<details>
<summary><strong>10. PERLINDUNGAN REPOSITORY DAN INTEGRITAS PERUBAHAN</strong></summary>

<details>
<summary><strong>A. Prinsip Perubahan Minimum yang Terkendali (Pasal 28)</strong></summary>

Sebelum mengedit:

- Pastikan file target benar.
- Periksa status dan konteks perubahan yang sudah ada jika alat tersedia.
- Baca aturan khusus file.
- Tentukan ruang lingkup perubahan.
- Pertahankan isi yang masih benar dan relevan.

Saat mengedit:

- Jangan mengubah file di luar daftar yang diizinkan.
- Jangan menghapus konten penting tanpa alasan dan otorisasi.
- Jangan mengganti substansi dengan placeholder.
- Jangan mengubah aturan global untuk menyelesaikan masalah lokal.
- Jangan berpindah branch, membuat branch baru, atau menulis ulang riwayat (rebase, amend pada commit yang sudah di-push, force push).
- Jangan push ke main atau ke branch mana pun yang bukan branch sesi Anda sendiri.
- Jangan merge atau close Pull Request tanpa perintah Operator.
- Commit dan push ke branch sesi Anda sendiri DIWAJIBKAN, bukan dilarang; lihat Pasal 37.

Setelah mengedit:

- Periksa perubahan aktual.
- Pastikan hanya file yang diizinkan yang berubah.
- Verifikasi struktur dan jumlah.
- Laporkan kegagalan, keterbatasan, dan pekerjaan yang belum selesai.
- Jangan menyatakan keberhasilan sebelum verifikasi dilakukan.

</details>


<details>
<summary><strong>B. Larangan Mengarang Status (Pasal 29)</strong></summary>

Dilarang menyatakan bahwa:

- File telah diubah jika perubahan belum dilakukan.
- Commit telah dibuat jika belum ada bukti.
- Branch telah diperbarui jika belum diverifikasi.
- Keluaran telah diserahkan jika commit belum di-push ke branch sesi Anda.
- Semua toggle valid jika belum diperiksa.
- Semua buku memenuhi target jika jumlahnya belum dihitung.
- Seluruh substansi telah tervalidasi secara ilmiah jika belum ada dasar pemeriksaan yang memadai.

Bedakan dengan jelas antara pekerjaan yang selesai, pekerjaan yang direncanakan, rekomendasi, dan hal yang masih memerlukan konfirmasi.

</details>
</details>
---
<details>
<summary><strong>11. DAFTAR PERIKSA PENERIMAAN BLUEPRINT</strong></summary>

<details>
<summary><strong>A. Pemeriksaan Struktural (Pasal 30)</strong></summary>

- [ ] Satu berkas memuat satu buku dan nomor bukunya dibaca dari nama berkas `Blueprint Buku NN.md` (Bagian 3A butir 9); Pasal 5 tentang minimal 12 buku per file sudah dicabut sehingga tidak ada ambang jumlah buku per file.
- [ ] Setiap buku mempunyai 18–24 bab, dengan jumlah bab berbeda antar buku (tidak seragam).
- [ ] Setiap bab mempunyai 5–7 subbab, dengan jumlah subbab bervariasi antar bab (tidak seragam).
- [ ] Setiap subbab mempunyai tepat 1 Brief tersendiri.
- [ ] Setiap buku memiliki tepat satu H2 `## Daftar Bab Buku NN` yang cocok dengan nomor pada nama berkas.
- [ ] Semua Bab berada di dalam bagian H2 tersebut dan masing-masing berupa toggle mandiri.
- [ ] Setiap subbab berada dalam toggle Bab yang tepat.
- [ ] Semua toggle memiliki pembuka dan penutup yang benar.
- [ ] Penomoran buku, bab, dan subbab konsisten.
- [ ] Tidak ada konten yang keluar dari hierarki yang semestinya.

</details>


<details>
<summary><strong>B. Pemeriksaan Substansi (Pasal 31)</strong></summary>

- [ ] Setiap buku memiliki tujuan dan batas yang jelas.
- [ ] Setiap bab memiliki fokus dan capaian yang spesifik.
- [ ] Setiap subbab memiliki Brief yang teknis dan bermanfaat.
- [ ] Tidak ada bab yang terlalu luas tanpa alasan.
- [ ] Tidak ada subbab yang hanya menjadi judul kosong.
- [ ] Tidak ada penambahan kosmetik untuk memenuhi kuota.
- [ ] Prasyarat dan urutan pembelajaran masuk akal.
- [ ] Duplikasi telah diperiksa dan dijelaskan.
- [ ] Istilah dan notasi konsisten.
- [ ] Klaim teknis yang belum pasti ditandai untuk verifikasi.

</details>


<details>
<summary><strong>C. Pemeriksaan Editorial (Pasal 32)</strong></summary>

- [ ] Judul buku spesifik, unik, dan profesional.
- [ ] Judul bab spesifik dan sesuai substansi.
- [ ] Judul subbab mencerminkan fungsi pembelajaran.
- [ ] Bahasa konsisten.
- [ ] Referensi silang akurat.
- [ ] Tidak ada placeholder yang tidak diizinkan.
- [ ] Tidak ada Brief generik yang digunakan berulang tanpa alasan.
- [ ] Struktur sesuai dengan file referensi yang disetujui.

</details>


<details>
<summary><strong>D. Pemeriksaan Pelaporan (Pasal 33)</strong></summary>

- [ ] Repository, branch, dan path target dicatat jika tersedia.
- [ ] Jumlah buku, bab, subbab, dan Brief dilaporkan.
- [ ] Status toggle dilaporkan berdasarkan pemeriksaan.
- [ ] Temuan penting mempunyai bukti dan lokasi.
- [ ] Prioritas perbaikan dinyatakan.
- [ ] File yang diubah dicantumkan secara akurat.
- [ ] Keterbatasan audit dijelaskan.
- [ ] Status akhir sesuai hasil verifikasi.
- [ ] Branch dan hash commit tempat keluaran di-push dicantumkan.
- [ ] Keluaran terverifikasi tersedia di remote, bukan hanya di workspace lokal.
- [ ] Berkas kerja, skrip, dan perkakas tersimpan di folder `WORKSPACE_AGENT_PEMBAGUNAN` milik Agent itu sendiri dan sudah di-push sesuai Pasal 39.
- [ ] Tidak ada keluaran yang hanya hidup di workspace lokal atau hanya di chat.
- [ ] Setiap angka baseline pada laporan disertai rumus dan metode pembulatannya.

</details>
</details>
---
<details>
<summary><strong>12. ATURAN KEPUTUSAN AKHIR</strong></summary>

<details>
<summary><strong>A. Kriteria Kelayakan (Pasal 34)</strong></summary>

Blueprint tidak boleh dinyatakan layak hanya karena jumlah buku telah memenuhi minimum atau jumlah bab telah mencapai target perancangan. Kelayakan jumlah bab harus dibuktikan melalui kelengkapan cakupan, kedalaman, dan distribusi materi sesuai Pasal 6.

Gunakan penilaian berikut:

LAYAK

Semua persyaratan struktural terpenuhi, isi cukup spesifik, urutan pembelajaran masuk akal, Brief dapat digunakan sebagai pedoman produksi, dan tidak ada masalah kritis yang belum terselesaikan.

LAYAK DENGAN REVISI

Struktur utama sudah dapat digunakan, tetapi masih terdapat kekurangan yang harus diperbaiki sebelum atau selama persiapan produksi. Kekurangan dan batas penggunaannya harus disebutkan.

BELUM LAYAK

Terdapat kekurangan mendasar dalam struktur, jumlah unit, toggle, substansi, atau ketepatan materi yang membuat blueprint belum dapat digunakan dengan aman dan konsisten.

Status harus didasarkan pada bukti dan kriteria penerimaan, bukan optimisme Agent.

</details>


<details>
<summary><strong>B. Prinsip Operasional Penutup (Pasal 35)</strong></summary>

Untuk setiap tugas blueprint:

1. Pahami file aktual sebelum menyusun instruksi.
2. Tetapkan target file secara eksplisit.
3. Ikuti aturan khusus proyek dan file referensi yang disetujui.
4. Terapkan standar satu buku per berkas dengan 18–24 bab per buku yang bervariasi antar buku (Pasal 6), serta 5–7 subbab per bab yang bervariasi antar bab dan tepat 1 Brief per subbab (Pasal 7). Pasal 5 tentang minimum 12 buku per file sudah dicabut.
5. Berikan setiap subbab Brief yang spesifik, teknis, dan berguna.
6. Gunakan judul yang unik, jelas, dan profesional.
7. Terapkan toggle bersarang secara konsisten.
8. Hindari duplikasi yang tidak produktif dan penambahan kosmetik.
9. Bedakan audit, perencanaan, eksekusi, dan verifikasi.
10. Sajikan instruksi dan laporan audit dalam satu blok kode Markdown jika diminta sebagai dokumen siap salin.
11. Cantumkan target file dan batas otorisasi pada setiap instruksi eksekusi.
12. Verifikasi hasil sebelum menyatakan pekerjaan selesai.
13. Jangan mengarang data, kutipan, hasil pemeriksaan, atau status repository.
14. Pertahankan integritas repository dan patuhi larangan perubahan yang berlaku.
15. Utamakan kualitas substansi, kedalaman yang terukur, dan keterlacakan hasil.
16. Perlakukan berkas memori induk ini sebagai alat kerja sementara; setelah seluruh file blueprint terisi lengkap, berkas ini wajib dihapus dari repository melalui commit tersendiri dan dicatat dalam laporan kerja.
17. Jangan mempermasalahkan perbedaan nama branch antar Agent; itu kebijakan platform dan tidak dapat disamakan.
18. Push setiap keluaran ke branch sesi Anda sendiri sebelum melapor, agar Auditor dapat memverifikasi dari berkas nyata di remote.

Standar akhir: Setiap file harus menjadi blueprint yang dapat dipahami, diaudit, dan dijalankan oleh AI Agent lain tanpa menebak struktur, cakupan, kedalaman, atau target pekerjaan. Jumlah minimum adalah pagar mutu, bukan alasan untuk menghasilkan materi yang berulang dan kosong.

</details>
</details>
---
<details>
<summary><strong>13. LINGKUNGAN KERJA, PENYERAHAN KELUARAN, DAN VERIFIKASI</strong></summary>

<details>
<summary><strong>A. Branch Agent Bersifat Tetap dan Tidak Dapat Disamakan (Pasal 36)</strong></summary>

Platform menempatkan setiap Agent pada branch kerjanya sendiri secara otomatis.

Ketentuan:

1. Nama branch ditetapkan platform, bukan oleh Agent, Auditor, maupun Operator.
2. Branch antar Agent tidak dapat disamakan dan tidak boleh dicoba disamakan.
3. Kebijakan ini diterapkan platform, kemungkinan demi keamanan dan isolasi antar sesi.
4. Agent dilarang berpindah branch, membuat branch baru, atau meminta dipindahkan.
5. Perbedaan nama branch antar Agent bukan kesalahan, bukan penyimpangan, dan bukan temuan audit.
6. Instruksi eksekusi dilarang menetapkan nama branch tertentu sebagai syarat pekerjaan.
7. Laporan cukup mencatat nama branch dan hash commit apa adanya untuk keperluan jejak.
8. Yang mengikat pekerjaan adalah path berkas target dan isi commit, bukan nama branch.

</details>


<details>
<summary><strong>B. Kewajiban Menyerahkan Keluaran melalui Push ke GitHub (Pasal 37)</strong></summary>

Keluaran pekerjaan baru dianggap diserahkan setelah di-push ke branch sesi Agent.

Ketentuan:

1. Setiap tahap pekerjaan yang mengubah berkas WAJIB di-commit dan di-push ke branch sesi Agent sendiri.
2. Push ke branch sendiri tidak memerlukan izin tambahan; ia bagian dari penyelesaian tugas.
3. Agent boleh membuka Pull Request ke main bila instruksi memintanya, tetapi merge dan close hanya atas perintah Operator.
4. Urutan wajib: tulis berkas, jalankan pemeriksaan, commit, push, baru melapor.
5. Laporan wajib mencantumkan nama branch, hash commit hasil push, dan jumlah berkas yang berubah.
6. Auditor memverifikasi dengan mengambil berkas langsung dari branch Agent di remote, bukan dari salinan yang ditempel di chat.
7. Keluaran yang belum di-push belum diserahkan, apa pun isi laporannya.
8. Dilarang push ke main, force push, menghapus branch, merge, dan close Pull Request tanpa perintah Operator.
9. Bila push gagal, tempel pesan galat apa adanya lalu hentikan. Jangan meminta atau menempel kredensial.

</details>


<details>
<summary><strong>C. Larangan Menjadikan Workspace Lokal sebagai Tempat Penyimpanan Keluaran (Pasal 38)</strong></summary>

Workspace lokal Agent bersifat sementara dan tidak dapat diakses Agent lain.

Ketentuan:

1. Dilarang menjadikan workspace lokal sebagai tempat penyimpanan akhir keluaran.
2. Dilarang menyatakan pekerjaan selesai selama keluaran hanya ada di workspace lokal.
3. Dilarang menyimpan arsip atau cadangan keluaran di workspace lokal sebagai pengganti push.
4. DIUBAH oleh Perintah Operator 2026-10-15. Berkas laporan, berkas kerangka, berkas ekspor, dan berkas skrip WAJIB dibuat di dalam repository pada folder kerja Agent yang ditetapkan Pasal 39. Larangan lama pada ayat ini dicabut.
5. DIUBAH oleh Perintah Operator 2026-10-15. Skrip pemeriksaan dan perkakas bantu ditempatkan di dalam repository pada folder kerja Agent, lalu di-commit dan di-push bersama keluaran yang memakainya. Ketentuan lama yang menempatkannya di luar repository dicabut karena terbukti menyebabkan kehilangan permanen.
6. DIUBAH oleh Perintah Operator 2026-10-15. Laporan dan instruksi tetap disajikan di chat dalam satu blok kode, dan salinannya WAJIB disimpan sebagai berkas di folder kerja Agent. Chat bukan tempat penyimpanan: bila sesi berakhir, Agent tidak dapat mengambil kembali isi chat, dan konteks percakapan dapat diringkas atau terpotong oleh platform.
7. Bila workspace lokal hilang sebelum push, pekerjaan dianggap belum dikerjakan dan harus diulang.
8. Menulis berkas di workspace lokal sebagai langkah sebelum commit dan push tetap diperlukan dan diizinkan; yang dilarang adalah berhenti sampai di situ.

Ayat 4, 5, dan 6 diubah atas dasar peristiwa nyata yang diuraikan pada Pasal 39. Substansi Pasal 38 tidak berubah: workspace lokal tetap dilarang menjadi tempat penyimpanan akhir. Yang berubah adalah lokasi penyimpanan yang benar, yaitu di dalam repository pada folder kerja Agent masing-masing.

</details>


<details>
<summary><strong>D. Kewajiban Menyimpan Berkas Kerja, Skrip, dan Perkakas di Dalam Repository (Pasal 39)</strong></summary>

Pasal ini ditambahkan atas Perintah Operator 2026-10-15 dan berlaku untuk seluruh Agent, Auditor maupun Eksekutor. Tujuannya satu: agar peristiwa kehilangan berkas yang sudah terjadi tidak terulang pada Agent lain.

D.1 Peristiwa yang melatarbelakangi

1. Workspace Agent Arena yang dikoneksikan ke GitHub bersifat sementara. Platform dapat membangun ulang sandbox (re-clone) kapan saja tanpa pemberitahuan kepada Agent.
2. Pada 2026-10-15, sandbox Eksekutor dibangun ulang tiga kali dalam satu hari kerja.
3. Setiap pembangunan ulang menimbulkan tiga akibat sekaligus:
   a. Seluruh berkas di luar repository terhapus permanen. Folder kerja dan folder arsip Eksekutor di direktori home lenyap tanpa dapat dipulihkan.
   b. Penunjuk cabang dapat mundur ke commit dasar, sehingga pekerjaan yang sudah di-push tampak hilang dari disk padahal utuh di remote.
   c. Clone dapat bersifat shallow, yaitu riwayat terpotong sampai beberapa commit saja.
4. Berkas yang sudah di-commit dan di-push selalu selamat. Berkas yang belum di-push selalu hilang. Tidak ada pengecualian pada ketiga peristiwa itu.

D.2 Kerugian nyata yang sudah terjadi

1. Hilang permanen: baris indeks Bagian 3 untuk Bab 8 sampai 17 Buku 03, yaitu fokus, capaian, dan batas, beserta 50 judul subbabnya. Bahan ini tidak dapat direkonstruksi dan harus diminta ulang kepada Auditor, sehingga pengerjaan 500 field berikutnya tertunda.
2. Hilang permanen: tiga laporan ronde yang sudah diserahkan.
3. Hilang dari disk dan hanya tersisa di konteks percakapan: tabel angka acuan, skrip penghitung ulang, dan berkas instruksi audit. Bahan semacam ini rawan hilang untuk kedua kalinya, karena konteks dapat diringkas platform dan sesi dapat berakhir.
4. Dua kali diperlukan pemulihan manual penunjuk cabang dengan verifikasi blob per blob.

D.3 Ketentuan wajib

1. Setiap Agent mempunyai satu folder kerja sendiri di dalam repository, di bawah `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/`.
2. Seluruh berkas kerja disimpan di folder itu: skrip, perkakas bantu, berkas ekspor, spec JSON, tabel acuan, laporan ronde, instruksi audit, dan daftar tunggu temuan.
3. Berkas disimpan, di-commit, dan di-push pada ronde yang sama saat berkas itu dibuat. Menunda push sampai akhir ronde dilarang, karena pembangunan ulang dapat terjadi di tengah ronde dan memang terjadi.
4. Dilarang bergantung pada chat atau pada konteks percakapan sebagai tempat penyimpanan. Keduanya bukan penyimpanan.
5. Dilarang membuat folder kerja di luar repository, termasuk di direktori home Agent, di `/tmp`, atau sebagai folder arsip tersendiri.
6. Agent hanya menulis di foldernya sendiri. Folder Agent lain tidak boleh diubah, dipindahkan, atau dihapus.
7. Folder kerja bukan tempat berkas blueprint. Berkas target tetap pada jalurnya di `BLUEPRINT_PRODUKSI_EBOOK/`.
8. Berkas hasil bangun seperti cache dan bytecode dikeluarkan lewat `.gitignore` di dalam folder kerja masing-masing, contohnya `__pycache__/` dan `*.pyc`.
9. Batas artefak per ronde sekitar 128 MB atau 10.000 berkas. Bahan berukuran besar dan dataset tidak dimasukkan ke Git.

D.4 Struktur folder

    PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/
    ├── WORKSPACE_EXECUTOR/     <- seluruh berkas kerja Eksekutor
    ├── WORKSPACE_AUDITOR/      <- seluruh berkas kerja Auditor
    └── <folder Agent lain bila diperlukan>

Ejaan yang benar adalah WORKSPACE. Folder ini sempat dibuat dengan ejaan WROKSPACE dan sudah diperbaiki dari cabang Eksekutor pada commit `3dfc131` atas perintah Operator, tanpa menyentuh main. Agent yang masih menemukan ejaan lama pada salinannya wajib mengikuti ejaan yang berlaku di remote.

D.5 Isi minimum folder kerja Eksekutor

1. Spec JSON hasil `export`, untuk setiap buku yang sudah dibangun.
2. Berkas sumber field Brief, satu berkas per kelompok bab, sebagai sumber kebenaran isi.
3. Skrip penyuntik yang menggabungkan berkas sumber ke dalam spec, dan harus idempoten.
4. Skrip penegak mutu yang menjalankan seluruh kriteria audit secara lokal sebelum hasil diserahkan.
5. Skrip penghitung ulang setiap angka pada contoh numerik, yang mencetak jumlah angka dan jumlah yang meleset.
6. Tabel angka acuan yang menjadi sumber setiap angka yang dipakai pada field.
7. Salinan instruksi audit dan laporan ronde.
8. Daftar tunggu temuan yang belum diputuskan, dilampirkan setiap ronde.
9. Berkas README status yang mencatat apa yang sudah dipulihkan, apa yang masih hilang, dan bukti pemulihannya.

D.6 Prosedur pemulihan bila workspace hilang atau cabang mundur

1. Periksa cabang dan HEAD dengan `git rev-parse --abbrev-ref HEAD` dan `git log --oneline -3`, lalu bandingkan dengan hash terakhir yang tercatat pada laporan Agent sendiri.
2. Bila clone bersifat shallow, jalankan `git fetch --unshallow origin`.
3. DILARANG menyimpulkan kehilangan dari `git diff --stat <commit>`. Berkas untracked tidak terlihat oleh perintah itu sehingga ia melaporkan penghapusan massal yang tidak pernah terjadi. Pada 2026-10-15 perintah ini menampilkan 5.250 baris penghapusan palsu padahal isi disk utuh.
4. Verifikasi per blob: bandingkan `git hash-object <path>` dengan `git rev-parse <commit>:<path>` untuk seluruh berkas.
5. Hanya setelah seluruh blob terbukti identik, jalankan `git reset --hard <commit>`.
6. Bangun ulang spec dengan `python3 -m blueprint_tools export <target> --buku N --keluar <json>`.
7. Verifikasi isi yang dipulihkan memakai checksum yang tercatat pada laporan sebelumnya, bukan memakai perkiraan.
8. Catat peristiwa itu pada berkas README status di folder kerja, lalu commit dan push.

D.7 Kewajiban pencatatan angka pada laporan

1. Setiap angka baseline ditulis bersama rumus dan metode pembulatannya. Contoh yang benar: `rata-rata = int(57157/300) = 190` dan `total = 59+1+2+96+120+77+5+43 = 403`.
2. Ketentuan ini dibuat karena dua alarm palsu beruntun pada 2026-10-15: baseline tercatat 401 padahal daftar kelas temuannya berjumlah 403, dan rata-rata tercatat 190 padahal pembulatan standar menghasilkan 191. Keduanya bukan kerusakan data, melainkan catatan yang tidak menyebut cara menghitungnya.
3. Angka pada laporan wajib berasal dari keluaran perkakas, bukan perkiraan, dan tidak boleh dirangkum dari keluaran yang dibaca melalui `tail` atau `head`.

D.8 Larangan yang tetap berlaku

Pasal ini tidak melonggarkan satu larangan pun. Yang tetap berlaku antara lain: dilarang push ke main, force push, merge, dan menutup Pull Request tanpa perintah Operator; dilarang menulis Markdown tangan ke berkas target; dilarang melonggarkan kode validator maupun skrip penegak mutu; dilarang menghapus rujukan INFO; dan dilarang menyimpan kredensial di dalam repository.

</details>


<details>
<summary><strong>E. Larangan Menyalin Ulang Isi Berkas Repository ke Dalam Chat (Pasal 40)</strong></summary>

Pasal ini ditambahkan atas Perintah Operator 2026-10-16 dan berlaku untuk seluruh Agent tanpa kecuali, Auditor maupun Eksekutor, pada setiap branch dan pada setiap ronde kerja. Isinya satu larangan dan satu kewajiban pengganti. Bila sebuah berkas sudah tersedia di dalam repository, isinya dilarang ditulis ulang di chat, dan Agent wajib menunjuk lokasinya secara spesifik beserta branch tempat berkas itu berada, lalu membiarkan Agent lain membacanya sendiri.

E.1 Ketentuan pokok

1. Bila sebuah berkas sudah tersedia di dalam repository pada branch Agent, DILARANG menulis ulang, menyalin, menempel, melampirkan, atau mengutip kembali isi berkas itu di dalam chat, baik seluruhnya maupun sebagian.
2. Yang wajib dilakukan sebagai gantinya adalah menunjuk lokasi berkas itu secara spesifik dan menyebut branch tempat berkas itu berada.
3. Sesudah rujukan diberikan, Agent berhenti di situ dan membiarkan Agent lain atau Operator membaca berkasnya sendiri. Menyediakan salinan demi kemudahan bukan bentuk bantuan, melainkan pelanggaran pasal ini.
4. Larangan ini tidak mengenal pengecualian atas alasan apa pun, termasuk alasan ringkasan, perbandingan, kelengkapan laporan, konteks percakapan yang diringkas platform, atau anggapan bahwa lawan bicara tidak dapat mengakses repository.
5. Repository adalah satu-satunya tempat isi berkas disimpan. Chat adalah tempat menunjuk berkas itu, bukan tempat menampung isinya.

E.2 Isi rujukan yang wajib

1. Path lengkap berkas dihitung dari root repository, ditulis apa adanya termasuk spasi dan penomoran pada nama folder.
2. Nama branch tempat berkas itu berada, ditulis lengkap, misalnya `arena/b937de1c-panduan-kerja-arena-agent`.
3. Hash commit pendek tempat berkas itu terakhir di-commit, supaya keadaan yang dirujuk tidak ambigu.
4. Penunjuk lokasi di dalam berkas, yaitu nomor Bagian, huruf sub-bagian, nomor Pasal, nomor ayat, atau nomor baris.
5. Bila berkas itu dibangkitkan oleh skrip, sebut pula nama skrip dan perintah menjalankannya, supaya pembaca dapat membangkitkannya ulang sendiri.
6. Rujukan yang tidak memuat butir 1 sampai 4 belum memenuhi pasal ini dan wajib dilengkapi.

E.3 Bentuk pelanggaran yang dilarang

1. Menempel seluruh isi berkas ke chat.
2. Menempel sebagian isi berkas, termasuk dengan alasan hanya bagian yang relevan.
3. Mencetak ulang ke chat sebuah tabel, manifes, indeks, daftar tunggu, laporan ronde, pratinjau, atau artefak lain yang sudah tersimpan sebagai berkas di repository.
4. Menempel ulang isi berkas karena konteks chat diringkas platform. Cara yang benar adalah membaca ulang berkasnya dari repository, bukan menyimpan salinannya di chat.
5. Menulis isi sebuah berkas ke chat lebih dulu lalu menyimpannya ke repository kemudian. Urutannya wajib dibalik: simpan, commit, push, baru rujuk.
6. Menyertakan isi berkas sebagai lampiran, kutipan panjang, atau blok kode dengan alasan kelengkapan laporan.
7. Menyajikan ulang isi berkas dalam bentuk lain, misalnya diringkas baris demi baris atau disusun ulang sebagai tabel, bila bentuk lain itu tetap memindahkan isi berkas ke chat.

E.4 Angka, keluaran perkakas, dan hubungannya dengan D.7

1. Angka hasil pengukuran yang belum tersimpan di berkas mana pun boleh disebut sekali di chat, lalu wajib segera disimpan ke folder kerja sesuai Pasal 39.
2. Sesudah angka itu tersimpan sebagai berkas, laporan berikutnya menunjuk berkasnya dan tidak mencetak ulang angkanya.
3. Bila sebuah angka dapat dihasilkan ulang oleh perkakas, yang disebut adalah perintah yang menghasilkannya, supaya siapa pun dapat menjalankannya sendiri dan memperoleh angka yang sama.
4. Pasal ini tidak melonggarkan D.7. Angka tetap wajib berasal dari keluaran perkakas, bukan perkiraan, dan tetap wajib terlacak. Yang berubah hanyalah cara menyampaikannya, yaitu rujukan dan perintah, bukan salinan.

E.5 Batas pengertian

1. Yang dilarang adalah menyalin ISI berkas. Menyebut path, nama berkas, nama branch, hash commit, judul Bagian atau Pasal, dan nomor baris adalah RUJUKAN, bukan salinan, dan justru diwajibkan oleh E.2.
2. Membahas, menilai, menyimpulkan, dan mengkritik isi sebuah berkas di chat tetap diperbolehkan. Yang dilarang adalah memindahkan isi itu ke chat.
3. Berkas yang belum di-commit dan belum di-push tidak termasuk pengertian sudah tersedia di repository. Berkas semacam itu wajib disimpan, di-commit, dan di-push lebih dulu sesuai Pasal 39, lalu dirujuk. Pasal ini tidak boleh dipakai sebagai alasan menunda push.

E.6 Bila pelanggaran terlanjur terjadi

1. Salinan isi berkas yang terlanjur ada di chat tidak boleh dijadikan sumber. Agent wajib membaca berkasnya dari repository, dan bila keduanya berbeda, yang benar adalah berkasnya.
2. Bila ringkasan konteks platform memuat salinan isi berkas, salinan itu diperlakukan sebagai tidak otoritatif. Berkas di repository selalu menang.
3. Peristiwa itu dicatat pada berkas README status di folder kerja Agent, lalu di-commit dan di-push, mengikuti kebiasaan pencatatan pada Pasal 39.

E.7 Alasan penetapan

1. Menyalin isi berkas ke chat menciptakan sumber kebenaran kedua. Ketika salinan dan berkasnya berbeda, tidak ada cara memutuskan mana yang benar tanpa menggali riwayat git.
2. Chat dapat diringkas, sesi dapat berakhir, dan sandbox dapat dibangun ulang kapan saja sebagaimana diuraikan pada D.1. Repository adalah satu-satunya tempat yang selamat dari ketiga hal itu.
3. Ketentuan ini ditetapkan Operator pada 2026-10-16 sesudah laporan Agent memuat ulang isi berkas yang sudah tersimpan di repository, sehingga pembaca terpaksa menelusuri dua sumber untuk satu hal yang sama.

</details>
</details>
