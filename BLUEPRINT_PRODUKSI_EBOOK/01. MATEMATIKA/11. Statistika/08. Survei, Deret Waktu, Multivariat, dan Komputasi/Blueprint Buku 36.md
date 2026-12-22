<h1>Komputasi Statistika: Simulasi, Peragaan, dan Perangkat Bantu</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> simulasi Monte Carlo, peragaan statistika, dan perangkat bantu hitung setingkat S1. Pemrograman, basis data, dan algoritma menjadi milik bidang Ilmu Komputer, simulasi Monte Carlo untuk model terapan menjadi milik cabang Matematika Terapan Buku 34, dan proses stokastik menjadi milik cabang Probabilitas.</p>

<details>
<summary><h2>Bab 1: Gagasan komputasi statistika</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan peran simulasi Monte Carlo dan perangkat bantu hitung untuk memverifikasi konsep statistika S1.</p>

  <details>
  <summary><h3>A. Perhitungan berulang untuk menjawab pertanyaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Perhitungan berulang untuk menjawab pertanyaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 1.1 mencakup kecakapan menguji aspek Perhitungan berulang untuk menjawab pertanyaan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Penjelasan merinci peran Perhitungan berulang untuk menjawab pertanyaan dalam kerangka Gagasan komputasi statistika menurut (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Perhitungan berulang untuk menjawab pertanyaan sehingga setiap pembaca dapat mereproduksi angka Gagasan komputasi statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Perhitungan berulang untuk menjawab pertanyaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 1.1: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Perhitungan berulang untuk menjawab pertanyaan.</p>
  <h4>Keterkaitan</h4><p>Kerangka Perhitungan berulang untuk menjawab pertanyaan menyatukan definisi awal dengan persoalan terpadu di cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Perhitungan berulang untuk menjawab pertanyaan tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 1.2 mencakup kecakapan membuktikan aspek Contoh kasus tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengilustrasikan peran Contoh kasus dalam kerangka Gagasan komputasi statistika menurut (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Format tidy data pada Contoh kasus mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 1.2: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Contoh kasus diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Tahap Contoh kasus memperkuat konsistensi notasi antarunit sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Contoh kasus sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 1.3, mahasiswa dapat menaksir Memeriksa hasil di lingkungan Gagasan komputasi statistika.</p>
  <h4>Poin bahasan</h4><p>Bahasan membandingkan Memeriksa hasil di Gagasan komputasi statistika, disertai rujukan ringkas (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil sehingga setiap pembaca dapat mereproduksi angka Gagasan komputasi statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 1.3: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Memeriksa hasil mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa hasil memberi jembatan logis dari pengantar menuju pendalaman pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Memeriksa hasil sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menganalisis Menyimpulkan pada Gagasan komputasi statistika secara tepat (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengaitkan langkah kerja Menyimpulkan pada soal Gagasan komputasi statistika (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Konsep Menyimpulkan dalam Gagasan komputasi statistika memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 1.4: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Menyimpulkan diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Hasil Menyimpulkan menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Menyimpulkan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 1.5: mengevaluasi gagasan Latihan menjalankan simulasi guna mendukung Gagasan komputasi statistika.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi memperkuat sifat inti Latihan menjalankan simulasi untuk kebutuhan Gagasan komputasi statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Format tidy data pada Latihan menjalankan simulasi mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Latihan menjalankan simulasi stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 1.5: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Latihan menjalankan simulasi terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Prinsip Latihan menjalankan simulasi memberi jembatan logis dari pengantar menuju pendalaman pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Latihan menjalankan simulasi.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 1.6, mahasiswa dapat menyusun Memeriksa hasil ulangan di lingkungan Gagasan komputasi statistika.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut membedakan langkah kerja Memeriksa hasil ulangan pada soal Gagasan komputasi statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil ulangan sehingga setiap pembaca dapat mereproduksi angka Gagasan komputasi statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 1.6: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Memeriksa hasil ulangan menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa hasil ulangan memberi jembatan logis dari pengantar menuju pendalaman pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Lupa mencatat nilai seed acak pada Memeriksa hasil ulangan membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Simulasi untuk memeriksa sebaran sampel</h2></summary>
<p><strong>Catatan:</strong> Menggunakan simulasi berulang guna memetakan sebaran sampling rata-rata dan proporsi sampel.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 2.1: menguji gagasan Contoh kasus guna mendukung Simulasi untuk memeriksa sebaran sampel.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut membandingkan langkah kerja Contoh kasus pada soal Simulasi untuk memeriksa sebaran sampel (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Simulasi Monte Carlo pada Contoh kasus menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 2.1: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Contoh kasus membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Hasil Contoh kasus menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Contoh kasus sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 2.2: menyusun gagasan Memeriksa hasil guna mendukung Simulasi untuk memeriksa sebaran sampel.</p>
  <h4>Poin bahasan</h4><p>Penjelasan merinci peran Memeriksa hasil dalam kerangka Simulasi untuk memeriksa sebaran sampel menurut (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Memeriksa hasil pada Simulasi untuk memeriksa sebaran sampel (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 2.2: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Memeriksa hasil mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Memeriksa hasil sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 2.3: merumuskan gagasan Menyimpulkan guna mendukung Simulasi untuk memeriksa sebaran sampel.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjelaskan peran Menyimpulkan dalam kerangka Simulasi untuk memeriksa sebaran sampel menurut (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Menyimpulkan pada Simulasi untuk memeriksa sebaran sampel (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 2.3: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Gagasan Menyimpulkan melanjutkan Bab 1 dan langsung dipakai pada pengerjaan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menyusun Mencatat hasil pada Simulasi untuk memeriksa sebaran sampel secara tepat (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Bahasan menyelidiki Mencatat hasil di Simulasi untuk memeriksa sebaran sampel, disertai rujukan ringkas (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Simulasi Monte Carlo pada Mencatat hasil menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Mencatat hasil stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 2.4: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Mencatat hasil diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Mencatat hasil melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Lupa mencatat nilai seed acak pada Mencatat hasil membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 2.5 mencakup kecakapan menentukan aspek Memeriksa hasil ulangan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bahasan menjelaskan Memeriksa hasil ulangan di Simulasi untuk memeriksa sebaran sampel, disertai rujukan ringkas (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Memeriksa hasil ulangan pada Simulasi untuk memeriksa sebaran sampel (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 2.5: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Memeriksa hasil ulangan.</p>
  <h4>Keterkaitan</h4><p>Latihan Memeriksa hasil ulangan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat nilai seed acak pada Memeriksa hasil ulangan membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Simulasi untuk memeriksa pengaruh ukuran contoh</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana kenaikan ukuran contoh n mempersempit simpangan baku sebaran sampel.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 3.1 menuntut kemampuan menguraikan Contoh kasus secara runtut.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menegaskan struktur Contoh kasus serta kaitannya pada Simulasi untuk memeriksa pengaruh ukuran contoh (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Daya uji empiris pada Contoh kasus dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 3.1: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Penerapan Contoh kasus memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 3.2, mahasiswa dapat memverifikasi Memeriksa hasil di lingkungan Simulasi untuk memeriksa pengaruh ukuran contoh.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjabarkan langkah kerja Memeriksa hasil pada soal Simulasi untuk memeriksa pengaruh ukuran contoh (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Konsep Memeriksa hasil dalam Simulasi untuk memeriksa pengaruh ukuran contoh memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 3.2: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Latihan Memeriksa hasil menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 3.3, mahasiswa dapat merumuskan Menyimpulkan di lingkungan Simulasi untuk memeriksa pengaruh ukuran contoh.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menegaskan peran Menyimpulkan dalam kerangka Simulasi untuk memeriksa pengaruh ukuran contoh menurut (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Konsep Menyimpulkan dalam Simulasi untuk memeriksa pengaruh ukuran contoh memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 3.3: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Menyimpulkan menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Menyimpulkan berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 3.4 menuntut kemampuan memverifikasi Mencatat hasil secara runtut.</p>
  <h4>Poin bahasan</h4><p>Diskusi menjelaskan contoh konkret Mencatat hasil sesuai panduan (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Mencatat hasil pada Simulasi untuk memeriksa pengaruh ukuran contoh (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 3.4: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Mencatat hasil menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Mencatat hasil mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 3.5: menguraikan gagasan Latihan menjalankan simulasi guna mendukung Simulasi untuk memeriksa pengaruh ukuran contoh.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi memperkuat sifat inti Latihan menjalankan simulasi untuk kebutuhan Simulasi untuk memeriksa pengaruh ukuran contoh (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya uji empiris pada Latihan menjalankan simulasi dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Latihan menjalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 3.5: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Latihan menjalankan simulasi membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Gagasan Latihan menjalankan simulasi melanjutkan Bab 2 dan langsung dipakai pada pengerjaan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Latihan menjalankan simulasi sehingga rata-rata menjadi bias.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Simulasi daya uji</h2></summary>
<p><strong>Catatan:</strong> Menaksir daya uji (power) serta peluang salah jenis I secara empiris melalui percobaan simulasi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menjelaskan Contoh kasus pada Simulasi daya uji secara tepat (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengukur peran Contoh kasus dalam kerangka Simulasi daya uji menurut (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Daya uji empiris pada Contoh kasus dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Contoh kasus stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 4.1: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup Contoh kasus berhenti pada validasi numerik skala kecil yang bisa dicek ulang.</p>
  <h4>Keterkaitan</h4><p>Konsep Contoh kasus mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 4.2, mahasiswa dapat menentukan Memeriksa hasil di lingkungan Simulasi daya uji.</p>
  <h4>Poin bahasan</h4><p>Diskusi membedakan contoh konkret Memeriksa hasil sesuai panduan (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Daya uji empiris pada Memeriksa hasil dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 4.2: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Hasil Memeriksa hasil menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat nilai seed acak pada Memeriksa hasil membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menaksir Menyimpulkan pada Simulasi daya uji secara tepat (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Diskusi menjabarkan contoh konkret Menyimpulkan sesuai panduan (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Simulasi Monte Carlo pada Menyimpulkan menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Menyimpulkan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 4.3: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Menyimpulkan membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Kerangka Menyimpulkan menyatukan definisi awal dengan persoalan terpadu di cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Menyimpulkan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 4.4: menghitung gagasan Mencatat hasil guna mendukung Simulasi daya uji.</p>
  <h4>Poin bahasan</h4><p>Diskusi mengkritisi contoh konkret Mencatat hasil sesuai panduan (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Daya uji empiris pada Mencatat hasil dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 4.4: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Mencatat hasil mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Tahap Mencatat hasil memperkuat konsistensi notasi antarunit sejak Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Mencatat hasil sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 4.5 mencakup kecakapan memverifikasi aspek Latihan menjalankan simulasi tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bahasan memeriksa Latihan menjalankan simulasi di Simulasi daya uji, disertai rujukan ringkas (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Simulasi Monte Carlo pada Latihan menjalankan simulasi menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Latihan menjalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 4.5: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Latihan menjalankan simulasi membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Latihan menjalankan simulasi berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Latihan menjalankan simulasi tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 4.6, mahasiswa dapat merumuskan Memeriksa hasil ulangan di lingkungan Simulasi daya uji.</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengaitkan struktur Memeriksa hasil ulangan serta kaitannya pada Simulasi daya uji (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Konsep Memeriksa hasil ulangan dalam Simulasi daya uji memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil ulangan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 4.6: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Memeriksa hasil ulangan dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Memeriksa hasil ulangan mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil ulangan tanpa melakukan audit silang manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Simulasi untuk memeriksa kesahihan model</h2></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan asumsi normalitas, homogenitas ragam, dan ketahanan uji lewat data bangkitan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 5.1: membuktikan gagasan Contoh kasus guna mendukung Simulasi untuk memeriksa kesahihan model.</p>
  <h4>Poin bahasan</h4><p>Diskusi membedakan contoh konkret Contoh kasus sesuai panduan (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Format tidy data pada Contoh kasus mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 5.1: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Contoh kasus menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Konsep Contoh kasus mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat nilai seed acak pada Contoh kasus membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 5.2: menghitung gagasan Memeriksa hasil guna mendukung Simulasi untuk memeriksa kesahihan model.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi merinci sifat inti Memeriksa hasil untuk kebutuhan Simulasi untuk memeriksa kesahihan model (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil sehingga setiap pembaca dapat mereproduksi angka Simulasi untuk memeriksa kesahihan model (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 5.2: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa hasil terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Gagasan Memeriksa hasil melanjutkan Bab 4 dan langsung dipakai pada pengerjaan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Lupa mencatat nilai seed acak pada Memeriksa hasil membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguji Menyimpulkan pada Simulasi untuk memeriksa kesahihan model secara tepat (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi memeriksa sifat inti Menyimpulkan untuk kebutuhan Simulasi untuk memeriksa kesahihan model (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Konsep Menyimpulkan dalam Simulasi untuk memeriksa kesahihan model memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 5.3: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Menyimpulkan membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Lupa mencatat nilai seed acak pada Menyimpulkan membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menghitung Mencatat hasil untuk kasus Simulasi untuk memeriksa kesahihan model (5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengaitkan struktur Mencatat hasil serta kaitannya pada Simulasi untuk memeriksa kesahihan model (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Konsep Mencatat hasil dalam Simulasi untuk memeriksa kesahihan model memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 5.4: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Mencatat hasil dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Mencatat hasil membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat nilai seed acak pada Mencatat hasil membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 5.5 menuntut kemampuan membandingkan Memeriksa hasil ulangan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bahasan mengaitkan Memeriksa hasil ulangan di Simulasi untuk memeriksa kesahihan model, disertai rujukan ringkas (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Memeriksa hasil ulangan pada Simulasi untuk memeriksa kesahihan model (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil ulangan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 5.5: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa hasil ulangan terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Memeriksa hasil ulangan berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Memeriksa hasil ulangan sehingga rata-rata menjadi bias.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Peragaan teorema batas melalui simulasi</h2></summary>
<p><strong>Catatan:</strong> Memperagakan Hukum Bilangan Besar dan Teorema Limit Pusat secara visual lewat ribuan replikasi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Contoh kasus untuk kasus Peragaan teorema batas melalui simulasi (6.1).</p>
  <h4>Poin bahasan</h4><p>Diskusi membandingkan contoh konkret Contoh kasus sesuai panduan (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Simulasi Monte Carlo pada Contoh kasus menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 6.1: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Contoh kasus berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menjelaskan Memeriksa hasil pada Peragaan teorema batas melalui simulasi secara tepat (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian ini membedakan struktur Memeriksa hasil serta kaitannya pada Peragaan teorema batas melalui simulasi (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil sehingga setiap pembaca dapat mereproduksi angka Peragaan teorema batas melalui simulasi (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 6.2: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Memeriksa hasil diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Memeriksa hasil berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup mengevaluasi Menyimpulkan pada Peragaan teorema batas melalui simulasi secara tepat (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Diskusi membedakan contoh konkret Menyimpulkan sesuai panduan (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Menyimpulkan pada Peragaan teorema batas melalui simulasi (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 6.3: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Menyimpulkan diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Penerapan Menyimpulkan memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 6.4: menyusun gagasan Mencatat hasil guna mendukung Peragaan teorema batas melalui simulasi.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjelaskan peran Mencatat hasil dalam kerangka Peragaan teorema batas melalui simulasi menurut (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Format tidy data pada Mencatat hasil mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Mencatat hasil stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 6.4: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Mencatat hasil menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Penerapan Mencatat hasil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Mencatat hasil sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 6.5, mahasiswa dapat menganalisis Latihan menjalankan simulasi di lingkungan Peragaan teorema batas melalui simulasi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengkritisi sifat inti Latihan menjalankan simulasi untuk kebutuhan Peragaan teorema batas melalui simulasi (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Konsep Latihan menjalankan simulasi dalam Peragaan teorema batas melalui simulasi memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Latihan menjalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 6.5: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Latihan menjalankan simulasi terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil Latihan menjalankan simulasi menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Latihan menjalankan simulasi tanpa melakukan audit silang manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Peragaan kekeliruan penalaran</h2></summary>
<p><strong>Catatan:</strong> Mendemonstrasikan kekeliruan penalaran seperti p-hacking dan abai peluang dasar melalui eksperimen komputer.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 7.1, mahasiswa dapat menaksir Contoh kasus di lingkungan Peragaan kekeliruan penalaran.</p>
  <h4>Poin bahasan</h4><p>Uraian ini membedakan struktur Contoh kasus serta kaitannya pada Peragaan kekeliruan penalaran (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Contoh kasus pada Peragaan kekeliruan penalaran (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 7.1: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Contoh kasus diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Prinsip Contoh kasus memberi jembatan logis dari pengantar menuju pendalaman pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Contoh kasus tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 7.2: menguji gagasan Memeriksa hasil guna mendukung Peragaan kekeliruan penalaran.</p>
  <h4>Poin bahasan</h4><p>Diskusi mengaitkan contoh konkret Memeriksa hasil sesuai panduan (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Format tidy data pada Memeriksa hasil mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 7.2: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Memeriksa hasil berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 7.3, mahasiswa dapat menguraikan Menyimpulkan di lingkungan Peragaan kekeliruan penalaran.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menegaskan peran Menyimpulkan dalam kerangka Peragaan kekeliruan penalaran menurut (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Konsep Menyimpulkan dalam Peragaan kekeliruan penalaran memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 7.3: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Menyimpulkan terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Penerapan Menyimpulkan memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Menyimpulkan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 7.4, mahasiswa dapat menentukan Mencatat hasil di lingkungan Peragaan kekeliruan penalaran.</p>
  <h4>Poin bahasan</h4><p>Uraian ini membedakan struktur Mencatat hasil serta kaitannya pada Peragaan kekeliruan penalaran (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Simulasi Monte Carlo pada Mencatat hasil menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 7.4: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup Mencatat hasil berhenti pada validasi numerik skala kecil yang bisa dicek ulang.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Mencatat hasil melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Mencatat hasil sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 7.5 menuntut kemampuan mengevaluasi Latihan menjalankan simulasi secara runtut.</p>
  <h4>Poin bahasan</h4><p>Uraian ini memperkuat struktur Latihan menjalankan simulasi serta kaitannya pada Peragaan kekeliruan penalaran (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Latihan menjalankan simulasi sehingga setiap pembaca dapat mereproduksi angka Peragaan kekeliruan penalaran (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Latihan menjalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 7.5: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Latihan menjalankan simulasi dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Kerangka Latihan menjalankan simulasi menyatukan definisi awal dengan persoalan terpadu di cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Lupa mencatat nilai seed acak pada Latihan menjalankan simulasi membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 7.6 mencakup kecakapan memetakan aspek Memeriksa hasil ulangan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengkritisi sifat inti Memeriksa hasil ulangan untuk kebutuhan Peragaan kekeliruan penalaran (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Daya uji empiris pada Memeriksa hasil ulangan dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 7.6: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Memeriksa hasil ulangan berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Memeriksa hasil ulangan melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Memeriksa hasil ulangan sehingga rata-rata menjadi bias.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Perangkat bantu hitung statistika</h2></summary>
<p><strong>Catatan:</strong> Membandingkan fungsi dasar perangkat bantu hitung statistika (kalkulator ilmiah, spreadsheet, dan R).</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 8.1 mencakup kecakapan menaksir aspek Contoh kasus tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjelaskan langkah kerja Contoh kasus pada soal Perangkat bantu hitung statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Notasi seed acak memastikan keterulangan eksperimen Contoh kasus sehingga setiap pembaca dapat mereproduksi angka Perangkat bantu hitung statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 8.1: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup Contoh kasus berhenti pada validasi numerik skala kecil yang bisa dicek ulang.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Contoh kasus mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Contoh kasus sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menganalisis Memeriksa hasil untuk kasus Perangkat bantu hitung statistika (8.2).</p>
  <h4>Poin bahasan</h4><p>Penjelasan menelaah peran Memeriksa hasil dalam kerangka Perangkat bantu hitung statistika menurut (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Memeriksa hasil pada Perangkat bantu hitung statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 8.2: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Memeriksa hasil membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Latihan Memeriksa hasil menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup membandingkan Menyimpulkan pada Perangkat bantu hitung statistika secara tepat (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Diskusi menyelidiki contoh konkret Menyimpulkan sesuai panduan (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Format tidy data pada Menyimpulkan mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 8.3: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Menyimpulkan dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Gagasan Menyimpulkan melanjutkan Bab 7 dan langsung dipakai pada pengerjaan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 8.4: menjelaskan gagasan Mencatat hasil guna mendukung Perangkat bantu hitung statistika.</p>
  <h4>Poin bahasan</h4><p>Bahasan menegaskan Mencatat hasil di Perangkat bantu hitung statistika, disertai rujukan ringkas (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Notasi seed acak memastikan keterulangan eksperimen Mencatat hasil sehingga setiap pembaca dapat mereproduksi angka Perangkat bantu hitung statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 8.4: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Mencatat hasil menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Hasil Mencatat hasil menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 8.5, mahasiswa dapat menghitung Memeriksa hasil ulangan di lingkungan Perangkat bantu hitung statistika.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menyelidiki sifat inti Memeriksa hasil ulangan untuk kebutuhan Perangkat bantu hitung statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil ulangan sehingga setiap pembaca dapat mereproduksi angka Perangkat bantu hitung statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 8.5: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa hasil ulangan terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa hasil ulangan memperkuat konsistensi notasi antarunit sejak Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil ulangan tanpa melakukan audit silang manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Menata data agar siap diolah</h2></summary>
<p><strong>Catatan:</strong> Menata struktur data rapi (tidy data: satu baris satu pengamatan, satu kolom satu variabel) sebelum diolah.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menghitung Contoh kasus untuk kasus Menata data agar siap diolah (9.1).</p>
  <h4>Poin bahasan</h4><p>Bahasan mengukur Contoh kasus di Menata data agar siap diolah, disertai rujukan ringkas (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Konsep Contoh kasus dalam Menata data agar siap diolah memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Contoh kasus stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 9.1: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Contoh kasus mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Contoh kasus tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup memverifikasi Memeriksa hasil pada Menata data agar siap diolah secara tepat (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengilustrasikan struktur Memeriksa hasil serta kaitannya pada Menata data agar siap diolah (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Monte Carlo pada Memeriksa hasil menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 9.2: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Memeriksa hasil berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Kerangka Memeriksa hasil menyatukan definisi awal dengan persoalan terpadu di cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Memeriksa hasil sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menaksir Menyimpulkan untuk kasus Menata data agar siap diolah (9.3).</p>
  <h4>Poin bahasan</h4><p>Diskusi menelaah contoh konkret Menyimpulkan sesuai panduan (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Menyimpulkan pada Menata data agar siap diolah (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Menyimpulkan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 9.3: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Menyimpulkan mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Hasil Menyimpulkan menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Menyimpulkan sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 9.4: memverifikasi gagasan Mencatat hasil guna mendukung Menata data agar siap diolah.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menjabarkan struktur Mencatat hasil serta kaitannya pada Menata data agar siap diolah (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Konsep Mencatat hasil dalam Menata data agar siap diolah memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 9.4: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Mencatat hasil berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Mencatat hasil mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Mencatat hasil tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 9.5 mencakup kecakapan menaksir aspek Latihan menjalankan simulasi tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Penjelasan membandingkan peran Latihan menjalankan simulasi dalam kerangka Menata data agar siap diolah menurut (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Notasi seed acak memastikan keterulangan eksperimen Latihan menjalankan simulasi sehingga setiap pembaca dapat mereproduksi angka Menata data agar siap diolah (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Latihan menjalankan simulasi stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 9.5: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Latihan menjalankan simulasi dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Penerapan Latihan menjalankan simulasi memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Latihan menjalankan simulasi tanpa melakukan audit silang manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memeriksa hasil perangkat bantu</h2></summary>
<p><strong>Catatan:</strong> Melakukan audit silang keluaran perangkat lunak terhadap hitungan manual sampel kecil.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menganalisis Contoh kasus pada Memeriksa hasil perangkat bantu secara tepat (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Bahasan menyelidiki Contoh kasus di Memeriksa hasil perangkat bantu, disertai rujukan ringkas (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Daya uji empiris pada Contoh kasus dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 10.1: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Contoh kasus berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Contoh kasus mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Contoh kasus tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 10.2 menuntut kemampuan menguji Memeriksa hasil secara runtut.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengilustrasikan sifat inti Memeriksa hasil untuk kebutuhan Memeriksa hasil perangkat bantu (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Daya uji empiris pada Memeriksa hasil dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 10.2: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup Memeriksa hasil berhenti pada validasi numerik skala kecil yang bisa dicek ulang.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa hasil memperkuat konsistensi notasi antarunit sejak Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 10.3 menuntut kemampuan menguji Menyimpulkan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengilustrasikan sifat inti Menyimpulkan untuk kebutuhan Memeriksa hasil perangkat bantu (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Notasi seed acak memastikan keterulangan eksperimen Menyimpulkan sehingga setiap pembaca dapat mereproduksi angka Memeriksa hasil perangkat bantu (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 10.3: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Menyimpulkan menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Konsep Menyimpulkan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 10.4: menyusun gagasan Mencatat hasil guna mendukung Memeriksa hasil perangkat bantu.</p>
  <h4>Poin bahasan</h4><p>Penjelasan membandingkan peran Mencatat hasil dalam kerangka Memeriksa hasil perangkat bantu menurut (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Simulasi Monte Carlo pada Mencatat hasil menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 10.4: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Mencatat hasil diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Gagasan Mencatat hasil melanjutkan Bab 9 dan langsung dipakai pada pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Mencatat hasil tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 10.5 menuntut kemampuan menyusun Latihan menjalankan simulasi secara runtut.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menjelaskan struktur Latihan menjalankan simulasi serta kaitannya pada Memeriksa hasil perangkat bantu (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Format tidy data pada Latihan menjalankan simulasi mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Latihan menjalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 10.5: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Latihan menjalankan simulasi berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Latihan menjalankan simulasi berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Latihan menjalankan simulasi sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup memetakan Memeriksa hasil ulangan pada Memeriksa hasil perangkat bantu secara tepat (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Bahasan mengukur Memeriksa hasil ulangan di Memeriksa hasil perangkat bantu, disertai rujukan ringkas (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Memeriksa hasil ulangan pada Memeriksa hasil perangkat bantu (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 10.6: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup Memeriksa hasil ulangan berhenti pada validasi numerik skala kecil yang bisa dicek ulang.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa hasil ulangan memberi jembatan logis dari pengantar menuju pendalaman pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Memeriksa hasil ulangan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel pekerjaan dan alat bantu</h2></summary>
<p><strong>Catatan:</strong> Merangkum pemetaan tugas statistika terhadap perangkat bantu yang paling tepat dan hemat waktu.</p>

  <details>
  <summary><h3>A. Kolom pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Kolom pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 11.1: menjelaskan gagasan Kolom pekerjaan guna mendukung Tabel pekerjaan dan alat bantu.</p>
  <h4>Poin bahasan</h4><p>Diskusi mengukur contoh konkret Kolom pekerjaan sesuai panduan (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Kolom pekerjaan sehingga setiap pembaca dapat mereproduksi angka Tabel pekerjaan dan alat bantu (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Kolom pekerjaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 11.1: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Kolom pekerjaan membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Kolom pekerjaan membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Kolom pekerjaan sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>B. Kolom alat yang sesuai</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Kolom alat yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 11.2: merumuskan gagasan Kolom alat yang sesuai guna mendukung Tabel pekerjaan dan alat bantu.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjelaskan peran Kolom alat yang sesuai dalam kerangka Tabel pekerjaan dan alat bantu menurut (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Konsep Kolom alat yang sesuai dalam Tabel pekerjaan dan alat bantu memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Kolom alat yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 11.2: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Kolom alat yang sesuai diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Kolom alat yang sesuai melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Kolom alat yang sesuai tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menaksir Contoh pengisian pada Tabel pekerjaan dan alat bantu secara tepat (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengaitkan sifat inti Contoh pengisian untuk kebutuhan Tabel pekerjaan dan alat bantu (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Simulasi Monte Carlo pada Contoh pengisian menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Contoh pengisian.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 11.3: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Contoh pengisian mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh pengisian menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Contoh pengisian sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 11.4, mahasiswa dapat menguji Memeriksa hasil di lingkungan Tabel pekerjaan dan alat bantu.</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengaitkan struktur Memeriksa hasil serta kaitannya pada Tabel pekerjaan dan alat bantu (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil sehingga setiap pembaca dapat mereproduksi angka Tabel pekerjaan dan alat bantu (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 11.4: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Memeriksa hasil diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memeriksa hasil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membandingkan Memeriksa hasil ulangan untuk kasus Tabel pekerjaan dan alat bantu (11.5).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menjelaskan sifat inti Memeriksa hasil ulangan untuk kebutuhan Tabel pekerjaan dan alat bantu (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Memeriksa hasil ulangan pada Tabel pekerjaan dan alat bantu (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 11.5: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Memeriksa hasil ulangan mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Konsep Memeriksa hasil ulangan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil ulangan tanpa melakukan audit silang manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum komputasi statistika</h2></summary>
<p><strong>Catatan:</strong> Membedah kesalahan umum komputasi statistika seperti salah seed, jumlah ulangan terlalu sedikit, atau bias data.</p>

  <details>
  <summary><h3>A. Memakai keluaran tanpa memeriksa asumsi</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Memakai keluaran tanpa memeriksa asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 12.1, mahasiswa dapat memverifikasi Memakai keluaran tanpa memeriksa asumsi di lingkungan Kesalahan umum komputasi statistika.</p>
  <h4>Poin bahasan</h4><p>Penjelasan merinci peran Memakai keluaran tanpa memeriksa asumsi dalam kerangka Kesalahan umum komputasi statistika menurut (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Notasi seed acak memastikan keterulangan eksperimen Memakai keluaran tanpa memeriksa asumsi sehingga setiap pembaca dapat mereproduksi angka Kesalahan umum komputasi statistika (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Memakai keluaran tanpa memeriksa asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 12.1: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Memakai keluaran tanpa memeriksa asumsi.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memakai keluaran tanpa memeriksa asumsi memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memakai keluaran tanpa memeriksa asumsi tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Salah menata data</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Salah menata data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 12.2: menganalisis gagasan Salah menata data guna mendukung Kesalahan umum komputasi statistika.</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengukur peran Salah menata data dalam kerangka Kesalahan umum komputasi statistika menurut (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya uji empiris pada Salah menata data dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Salah menata data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 12.2: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Salah menata data.</p>
  <h4>Keterkaitan</h4><p>Penerapan Salah menata data memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Salah menata data sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap banyak ulangan menyembuhkan data buruk</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Menganggap banyak ulangan menyembuhkan data buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 12.3 mencakup kecakapan menguraikan aspek Menganggap banyak ulangan menyembuhkan data buruk tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Diskusi mengukur contoh konkret Menganggap banyak ulangan menyembuhkan data buruk sesuai panduan (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Notasi seed acak memastikan keterulangan eksperimen Menganggap banyak ulangan menyembuhkan data buruk sehingga setiap pembaca dapat mereproduksi angka Kesalahan umum komputasi statistika (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Menganggap banyak ulangan menyembuhkan data buruk.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 12.3: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Uraian Menganggap banyak ulangan menyembuhkan data buruk menghindari optimasi kode paralel dan berfokus pada interpretasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Gagasan Menganggap banyak ulangan menyembuhkan data buruk melanjutkan Bab 11 dan langsung dipakai pada pengerjaan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Lupa mencatat nilai seed acak pada Menganggap banyak ulangan menyembuhkan data buruk membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Cara memperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 12.4: memverifikasi gagasan Cara memperbaiki guna mendukung Kesalahan umum komputasi statistika.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengaitkan langkah kerja Cara memperbaiki pada soal Kesalahan umum komputasi statistika (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Cara memperbaiki pada Kesalahan umum komputasi statistika (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Cara memperbaiki stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 12.4: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Cara memperbaiki berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Prinsip Cara memperbaiki memberi jembatan logis dari pengantar menuju pendalaman pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Cara memperbaiki.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menentukan Mencatat hasil pada Kesalahan umum komputasi statistika secara tepat (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian ini menelaah struktur Mencatat hasil serta kaitannya pada Kesalahan umum komputasi statistika (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Daya uji empiris pada Mencatat hasil dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 12.5: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Mencatat hasil diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Konsep Mencatat hasil mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Mencatat hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan simulasi sebaran</h2></summary>
<p><strong>Catatan:</strong> Paket latihan merancang simulasi distribusi sampling rata-rata, median, dan proporsi.</p>

  <details>
  <summary><h3>A. Soal rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 13.1 mencakup kecakapan memetakan aspek Soal rata-rata tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bahasan menjabarkan Soal rata-rata di Latihan simulasi sebaran, disertai rujukan ringkas (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Soal rata-rata pada Latihan simulasi sebaran (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Soal rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 13.1: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Soal rata-rata berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Hasil Soal rata-rata menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Soal rata-rata tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Soal proporsi</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal proporsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 13.2, mahasiswa dapat mengevaluasi Soal proporsi di lingkungan Latihan simulasi sebaran.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi memeriksa sifat inti Soal proporsi untuk kebutuhan Latihan simulasi sebaran (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Simulasi Monte Carlo pada Soal proporsi menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Soal proporsi stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 13.2: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Soal proporsi.</p>
  <h4>Keterkaitan</h4><p>Prinsip Soal proporsi memberi jembatan logis dari pengantar menuju pendalaman pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Soal proporsi tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menaksir Soal campuran untuk kasus Latihan simulasi sebaran (13.3).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi membedakan sifat inti Soal campuran untuk kebutuhan Latihan simulasi sebaran (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Format tidy data pada Soal campuran mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Soal campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 13.3: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Soal campuran membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Soal campuran membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Lupa mencatat nilai seed acak pada Soal campuran membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguji Pembahasan pada Latihan simulasi sebaran secara tepat (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian ini memeriksa struktur Pembahasan serta kaitannya pada Latihan simulasi sebaran (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Daya uji empiris pada Pembahasan dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Pembahasan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 13.4: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Pembahasan membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Pembahasan melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Pembahasan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 13.5 menuntut kemampuan menguji Latihan menjalankan simulasi secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memperkuat langkah kerja Latihan menjalankan simulasi pada soal Latihan simulasi sebaran (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Daya uji empiris pada Latihan menjalankan simulasi dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Latihan menjalankan simulasi stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 13.5: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Latihan menjalankan simulasi.</p>
  <h4>Keterkaitan</h4><p>Latihan Latihan menjalankan simulasi menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Latihan menjalankan simulasi tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih merumuskan Memeriksa hasil ulangan untuk kasus Latihan simulasi sebaran (13.6).</p>
  <h4>Poin bahasan</h4><p>Bahasan menelaah Memeriksa hasil ulangan di Latihan simulasi sebaran, disertai rujukan ringkas (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Format tidy data pada Memeriksa hasil ulangan mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 13.6: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa hasil ulangan terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep Memeriksa hasil ulangan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Memeriksa hasil ulangan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan simulasi daya</h2></summary>
<p><strong>Catatan:</strong> Paket latihan menaksir daya uji satu sampel dan dua sampel dengan berbagai ukuran efek.</p>

  <details>
  <summary><h3>A. Soal ukuran contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal ukuran contoh kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 14.1, mahasiswa dapat menaksir Soal ukuran contoh kecil di lingkungan Latihan simulasi daya.</p>
  <h4>Poin bahasan</h4><p>Diskusi memeriksa contoh konkret Soal ukuran contoh kecil sesuai panduan (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Konsep Soal ukuran contoh kecil dalam Latihan simulasi daya memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Soal ukuran contoh kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 14.1: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Soal ukuran contoh kecil terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil Soal ukuran contoh kecil menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Soal ukuran contoh kecil tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>B. Soal ukuran contoh besar</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal ukuran contoh besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup membandingkan Soal ukuran contoh besar pada Latihan simulasi daya secara tepat (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Bahasan memperkuat Soal ukuran contoh besar di Latihan simulasi daya, disertai rujukan ringkas (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Format tidy data pada Soal ukuran contoh besar mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Soal ukuran contoh besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 14.2: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Soal ukuran contoh besar terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep Soal ukuran contoh besar mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Soal ukuran contoh besar sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 14.3 menuntut kemampuan mengevaluasi Soal campuran secara runtut.</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengkritisi peran Soal campuran dalam kerangka Latihan simulasi daya menurut (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Simulasi Monte Carlo pada Soal campuran menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Soal campuran stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 14.3: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Soal campuran terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Latihan Soal campuran menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Soal campuran sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Pembahasan untuk kasus Latihan simulasi daya (14.4).</p>
  <h4>Poin bahasan</h4><p>Diskusi menegaskan contoh konkret Pembahasan sesuai panduan (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi seed acak memastikan keterulangan eksperimen Pembahasan sehingga setiap pembaca dapat mereproduksi angka Latihan simulasi daya (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 14.4: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Pembahasan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Pembahasan membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Pembahasan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 14.5 menuntut kemampuan menguji Memeriksa hasil ulangan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjabarkan peran Memeriksa hasil ulangan dalam kerangka Latihan simulasi daya menurut (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil ulangan sehingga setiap pembaca dapat mereproduksi angka Latihan simulasi daya (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil ulangan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 14.5: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup Memeriksa hasil ulangan berhenti pada validasi numerik skala kecil yang bisa dicek ulang.</p>
  <h4>Keterkaitan</h4><p>Hasil Memeriksa hasil ulangan menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Memeriksa hasil ulangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita memeriksa hasil hitung</h2></summary>
<p><strong>Catatan:</strong> Soal cerita memverifikasi kejanggalan laporan hasil hitung otomatis perangkat lunak.</p>

  <details>
  <summary><h3>A. Membaca keluaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 15.1, mahasiswa dapat menguji Membaca keluaran di lingkungan Soal cerita memeriksa hasil hitung.</p>
  <h4>Poin bahasan</h4><p>Penjelasan merinci peran Membaca keluaran dalam kerangka Soal cerita memeriksa hasil hitung menurut (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Membaca keluaran sehingga setiap pembaca dapat mereproduksi angka Soal cerita memeriksa hasil hitung (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Membaca keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 15.1: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Membaca keluaran mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Gagasan Membaca keluaran melanjutkan Bab 14 dan langsung dipakai pada pengerjaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Membaca keluaran.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memeriksa kewajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 15.2, mahasiswa dapat menguji Memeriksa kewajaran di lingkungan Soal cerita memeriksa hasil hitung.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menjabarkan sifat inti Memeriksa kewajaran untuk kebutuhan Soal cerita memeriksa hasil hitung (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep Memeriksa kewajaran dalam Soal cerita memeriksa hasil hitung memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa kewajaran stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 15.2: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Memeriksa kewajaran mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa kewajaran memberi jembatan logis dari pengantar menuju pendalaman pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Memeriksa kewajaran.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 15.3: menganalisis gagasan Menyimpulkan guna mendukung Soal cerita memeriksa hasil hitung.</p>
  <h4>Poin bahasan</h4><p>Diskusi menjelaskan contoh konkret Menyimpulkan sesuai panduan (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Menyimpulkan pada Soal cerita memeriksa hasil hitung (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 15.3: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Konsep Menyimpulkan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Lupa mencatat nilai seed acak pada Menyimpulkan membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Memeriksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 15.4: menjelaskan gagasan Memeriksa guna mendukung Soal cerita memeriksa hasil hitung.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menyelidiki sifat inti Memeriksa untuk kebutuhan Soal cerita memeriksa hasil hitung (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Simulasi Monte Carlo pada Memeriksa menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Memeriksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 15.4: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Memeriksa berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Gagasan Memeriksa melanjutkan Bab 14 dan langsung dipakai pada pengerjaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Mencatat hasil untuk kasus Soal cerita memeriksa hasil hitung (15.5).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memeriksa langkah kerja Mencatat hasil pada soal Soal cerita memeriksa hasil hitung (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Mencatat hasil pada Soal cerita memeriksa hasil hitung (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 15.5: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Mencatat hasil dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Kerangka Mencatat hasil menyatukan definisi awal dengan persoalan terpadu di cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Mencatat hasil sehingga rata-rata menjadi bias.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir kebutuhan ulangan simulasi</h2></summary>
<p><strong>Catatan:</strong> Menghitung jumlah replikasi B yang diperlukan agar galat Monte Carlo berada di bawah target ε.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Contoh pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 16.1: menguji gagasan Contoh pembanding guna mendukung Menaksir kebutuhan ulangan simulasi.</p>
  <h4>Poin bahasan</h4><p>Diskusi merinci contoh konkret Contoh pembanding sesuai panduan (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Simulasi Monte Carlo pada Contoh pembanding menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Contoh pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 16.1: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Contoh pembanding diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Contoh pembanding mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Contoh pembanding.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 16.2, mahasiswa dapat mengevaluasi Memeriksa kewajaran di lingkungan Menaksir kebutuhan ulangan simulasi.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengaitkan langkah kerja Memeriksa kewajaran pada soal Menaksir kebutuhan ulangan simulasi (Moore et al., 2021, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Notasi seed acak memastikan keterulangan eksperimen Memeriksa kewajaran sehingga setiap pembaca dapat mereproduksi angka Menaksir kebutuhan ulangan simulasi (Moore et al., 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa kewajaran stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 16.2: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Memeriksa kewajaran.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memeriksa kewajaran memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Memeriksa kewajaran sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Menyimpulkan untuk kasus Menaksir kebutuhan ulangan simulasi (16.3).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjelaskan langkah kerja Menyimpulkan pada soal Menaksir kebutuhan ulangan simulasi (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Notasi seed acak memastikan keterulangan eksperimen Menyimpulkan sehingga setiap pembaca dapat mereproduksi angka Menaksir kebutuhan ulangan simulasi (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 16.3: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Menyimpulkan dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Menyimpulkan berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 16.4 mencakup kecakapan menguraikan aspek Mencatat hasil tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjelaskan peran Mencatat hasil dalam kerangka Menaksir kebutuhan ulangan simulasi menurut (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Notasi seed acak memastikan keterulangan eksperimen Mencatat hasil sehingga setiap pembaca dapat mereproduksi angka Menaksir kebutuhan ulangan simulasi (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 16.4: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Mencatat hasil membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Mencatat hasil membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Mencatat hasil sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan menjalankan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 16.5 mencakup kecakapan menyusun aspek Latihan menjalankan simulasi tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bahasan membedakan Latihan menjalankan simulasi di Menaksir kebutuhan ulangan simulasi, disertai rujukan ringkas (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Latihan menjalankan simulasi sehingga setiap pembaca dapat mereproduksi angka Menaksir kebutuhan ulangan simulasi (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Latihan menjalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 16.5: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Latihan menjalankan simulasi.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Latihan menjalankan simulasi mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Latihan menjalankan simulasi.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 16.6 menuntut kemampuan menguraikan Memeriksa hasil ulangan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memperkuat langkah kerja Memeriksa hasil ulangan pada soal Menaksir kebutuhan ulangan simulasi (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Format tidy data pada Memeriksa hasil ulangan mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 16.6: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Memeriksa hasil ulangan diarahkan pada pembacaan tabel, galat baku, serta diagnostik dasar.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa hasil ulangan memperkuat konsistensi notasi antarunit sejak Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Memeriksa hasil ulangan tanpa melakukan audit silang manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Komputasi dan pengajaran statistika</h2></summary>
<p><strong>Catatan:</strong> Menguraikan peran komputasi interaktif dalam mempercepat intuisi mahasiswa saat belajar statistika.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menaksir Contoh kasus pada Komputasi dan pengajaran statistika secara tepat (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menegaskan sifat inti Contoh kasus untuk kebutuhan Komputasi dan pengajaran statistika (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Konsep Contoh kasus dalam Komputasi dan pengajaran statistika memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 17.1: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Contoh kasus dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Contoh kasus membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 17.2, mahasiswa dapat menentukan Memeriksa hasil di lingkungan Komputasi dan pengajaran statistika.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi merinci sifat inti Memeriksa hasil untuk kebutuhan Komputasi dan pengajaran statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Konsep Memeriksa hasil dalam Komputasi dan pengajaran statistika memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 17.2: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa hasil terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Latihan Memeriksa hasil menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 17.3, mahasiswa dapat memverifikasi Menyimpulkan di lingkungan Komputasi dan pengajaran statistika.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menelaah sifat inti Menyimpulkan untuk kebutuhan Komputasi dan pengajaran statistika (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Format tidy data pada Menyimpulkan mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 17.3: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Coba sendiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Menyimpulkan mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Penerapan Menyimpulkan memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Menyimpulkan sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 17.4 mencakup kecakapan mengevaluasi aspek Mencatat hasil tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menyelidiki peran Mencatat hasil dalam kerangka Komputasi dan pengajaran statistika menurut (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Notasi seed acak memastikan keterulangan eksperimen Mencatat hasil sehingga setiap pembaca dapat mereproduksi angka Komputasi dan pengajaran statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 17.4: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Mencatat hasil membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Prinsip Mencatat hasil memberi jembatan logis dari pengantar menuju pendalaman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model valid hanya karena satu percobaan acak kebetulan sesuai harapan pada Mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menentukan Memeriksa hasil ulangan pada Komputasi dan pengajaran statistika secara tepat (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Bahasan mengaitkan Memeriksa hasil ulangan di Komputasi dan pengajaran statistika, disertai rujukan ringkas (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Notasi seed acak memastikan keterulangan eksperimen Memeriksa hasil ulangan sehingga setiap pembaca dapat mereproduksi angka Komputasi dan pengajaran statistika (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Gunakan jumlah ulangan B = 10.000 saat menaksir peluang ekor kecil agar hasil Memeriksa hasil ulangan stabil hingga tiga desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 17.5: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Memeriksa hasil ulangan berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Memeriksa hasil ulangan melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Memeriksa hasil ulangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus simulasi program bantuan sosial</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus simulasi ketepatan sasaran program bantuan sosial pada berbagai skenario galat data.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 18.1 menuntut kemampuan menguji Membaca data secara runtut.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menjabarkan sifat inti Membaca data untuk kebutuhan Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Notasi seed acak memastikan keterulangan eksperimen Membaca data sehingga setiap pembaca dapat mereproduksi angka Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Membaca data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 18.1: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka perangkat lunak di luar Membaca data berada pada ranah rekayasa sistem.</p>
  <h4>Keterkaitan</h4><p>Prinsip Membaca data memberi jembatan logis dari pengantar menuju pendalaman pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Membaca data sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>B. Mensimulasikan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Mensimulasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih memverifikasi Mensimulasikan untuk kasus Kajian kasus simulasi program bantuan sosial (18.2).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjabarkan langkah kerja Mensimulasikan pada soal Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Mensimulasikan pada Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Mensimulasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 18.2: Pada simulasi 3000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Tugas mandiri: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Mensimulasikan membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Latihan Mensimulasikan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mencampur antara simpangan baku data (s) dan galat baku Monte Carlo (s/√B) pada laporan Mensimulasikan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 18.3, mahasiswa dapat menganalisis Menyimpulkan di lingkungan Kajian kasus simulasi program bantuan sosial.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut membandingkan langkah kerja Menyimpulkan pada soal Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Notasi seed acak memastikan keterulangan eksperimen Menyimpulkan sehingga setiap pembaca dapat mereproduksi angka Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan parameter populasi, bangkitkan B sampel berukuran n, hitung statistik tiap ulangan, lalu rangkum proporsi atau rata-ratanya pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 18.3: Pada simulasi 4000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Menyimpulkan membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Tahap Menyimpulkan memperkuat konsistensi notasi antarunit sejak Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mempercayai keluaran spreadsheet atau perangkat lunak untuk Menyimpulkan tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menjelaskan Menyusun laporan pada Kajian kasus simulasi program bantuan sosial secara tepat (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Bahasan mengaitkan Menyusun laporan di Kajian kasus simulasi program bantuan sosial, disertai rujukan ringkas (Rizzo, 2019, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Notasi seed acak memastikan keterulangan eksperimen Menyusun laporan sehingga setiap pembaca dapat mereproduksi angka Kajian kasus simulasi program bantuan sosial (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perangkat bantu dengan data kecil buatan yang jawabannya telah diketahui secara manual untuk memvalidasi Menyusun laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 18.4: Pada simulasi 5000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.35 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Menyusun laporan dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Menyusun laporan melengkapi keseluruhan rangkaian materi menuju cabang Teori Bilangan (Buku 01).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Menyusun laporan sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 18.5: menentukan gagasan Mencatat hasil guna mendukung Kajian kasus simulasi program bantuan sosial.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjelaskan peran Mencatat hasil dalam kerangka Kajian kasus simulasi program bantuan sosial menurut (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Monte Carlo pada Mencatat hasil menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 18.5: Pada simulasi 6000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.40 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Fokus Mencatat hasil terbatas pada komputasi statistika S1; algoritma pemrograman lanjut menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Mencatat hasil berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Lupa mencatat nilai seed acak pada Mencatat hasil membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Membandingkan hasil simulasi dengan rumus</h2></summary>
<p><strong>Catatan:</strong> Membandingkan nilai hampiran simulasi Monte Carlo terhadap rumus analitik eksak serta mengukur selisihnya.</p>

  <details>
  <summary><h3>A. Dua jalur hitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.1 — Dua jalur hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguji Dua jalur hitung pada Membandingkan hasil simulasi dengan rumus secara tepat (unit 19.1).</p>
  <h4>Poin bahasan</h4><p>Bahasan membandingkan Dua jalur hitung di Membandingkan hasil simulasi dengan rumus, disertai rujukan ringkas (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Format tidy data pada Dua jalur hitung mensyaratkan setiap baris mewakili satu unit observasi dan tiap kolom satu peubah (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Hitung galat baku simulasi SE_MC = √[p̂(1−p̂)/B] guna menilai apakah jumlah ulangan B sudah cukup untuk Dua jalur hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 19.1: Pada simulasi 7000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.05 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Model Bayesian hierarkis penuh tidak dimasukkan dalam kajian Dua jalur hitung.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Dua jalur hitung mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Dua jalur hitung sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>B. Contoh satu kasus sebaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.2 — Contoh satu kasus sebaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 19.2 mencakup kecakapan menguraikan aspek Contoh satu kasus sebaran tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengaitkan sifat inti Contoh satu kasus sebaran untuk kebutuhan Membandingkan hasil simulasi dengan rumus (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Konsep Contoh satu kasus sebaran dalam Membandingkan hasil simulasi dengan rumus memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Contoh satu kasus sebaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 19.2: Pada simulasi 8000 ulangan rata-rata sampel (n=20, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.354 dibanding hasil empiris mendekati angka tersebut. Soal uji: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.10 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Contoh satu kasus sebaran membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Prinsip Contoh satu kasus sebaran memberi jembatan logis dari pengantar menuju pendalaman pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran spreadsheet atau perangkat lunak untuk Contoh satu kasus sebaran tanpa melakukan audit silang manual.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa selisih hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.3 — Memeriksa selisih hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 19.3, mahasiswa dapat memverifikasi Memeriksa selisih hasil di lingkungan Membandingkan hasil simulasi dengan rumus.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memperkuat langkah kerja Memeriksa selisih hasil pada soal Membandingkan hasil simulasi dengan rumus (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya uji empiris pada Memeriksa selisih hasil dihitung sebagai proporsi simulasi di mana H₀ ditolak saat H₁ benar (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Memeriksa selisih hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 19.3: Pada simulasi 9000 ulangan rata-rata sampel (n=25, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.000 dibanding hasil empiris mendekati angka tersebut. Latihan cepat: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.15 diperoleh dari B = 1200 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Simulasi model stokastik terapan di luar cakupan Memeriksa selisih hasil dirujuk ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa selisih hasil memberi jembatan logis dari pengantar menuju pendalaman pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sel kosong terisi nol secara otomatis saat membersihkan data Memeriksa selisih hasil sehingga rata-rata menjadi bias.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan keandalan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.4 — Menyimpulkan keandalan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup memetakan Menyimpulkan keandalan simulasi pada Membandingkan hasil simulasi dengan rumus secara tepat (unit 19.4).</p>
  <h4>Poin bahasan</h4><p>Diskusi mengilustrasikan contoh konkret Menyimpulkan keandalan simulasi sesuai panduan (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Monte Carlo pada Menyimpulkan keandalan simulasi menggunakan B ulangan acak independen untuk menghampiri nilai ekspektasi atau peluang (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Menyimpulkan keandalan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 19.4: Pada simulasi 10000 ulangan rata-rata sampel (n=30, μ=100, σ=15), simpangan baku teoritis σ/√n = 2.739 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.20 diperoleh dari B = 1600 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Menyimpulkan keandalan simulasi membatasi diri pada metode Monte Carlo dasar dan pengujian asumsi klasik.</p>
  <h4>Keterkaitan</h4><p>Hasil Menyimpulkan keandalan simulasi menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat nilai seed acak pada Menyimpulkan keandalan simulasi membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat selisih terkecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.5 — Mencatat selisih terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 19.5: menganalisis gagasan Mencatat selisih terkecil guna mendukung Membandingkan hasil simulasi dengan rumus.</p>
  <h4>Poin bahasan</h4><p>Bahasan mengkritisi Mencatat selisih terkecil di Membandingkan hasil simulasi dengan rumus, disertai rujukan ringkas (Wasserman, 2004, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Galat baku Monte Carlo MCSE = s_sim / √B mengukur presisi hasil simulasi terkait Mencatat selisih terkecil pada Membandingkan hasil simulasi dengan rumus (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Susun tabel verifikasi dua kolom: nilai analitik eksak dibanding nilai simulasi, lalu evaluasi selisih absolutnya pada Mencatat selisih terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 19.5: Pada simulasi 1000 ulangan rata-rata sampel (n=10, μ=100, σ=15), simpangan baku teoritis σ/√n = 4.743 dibanding hasil empiris mendekati angka tersebut. Uji pemahaman: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.25 diperoleh dari B = 400 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Kajian Mencatat selisih terkecil mengutamakan verifikasi rumus dan reproduktibilitas hasil hitung dengan seed tetap.</p>
  <h4>Keterkaitan</h4><p>Gagasan Mencatat selisih terkecil melanjutkan Bab 18 dan langsung dipakai pada pengerjaan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memakai jumlah ulangan terlalu kecil (misalnya B = 50) pada Mencatat selisih terkecil sehingga estimasi peluang ekor meleset jauh.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil ulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.6 — Memeriksa hasil ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 19.6, mahasiswa dapat menghitung Memeriksa hasil ulangan di lingkungan Membandingkan hasil simulasi dengan rumus.</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengukur peran Memeriksa hasil ulangan dalam kerangka Membandingkan hasil simulasi dengan rumus menurut (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Konsep Memeriksa hasil ulangan dalam Membandingkan hasil simulasi dengan rumus memisahkan parameter populasi sejati (θ) dari statistik hasil sampel ulang (θ̂*) (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Rapikan header tunggal, hapus sel gabungan (merged cells), dan tandai nilai hilang konsisten sebelum mengolah Memeriksa hasil ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 19.6: Pada simulasi 2000 ulangan rata-rata sampel (n=15, μ=100, σ=15), simpangan baku teoritis σ/√n = 3.873 dibanding hasil empiris mendekati angka tersebut. Latihan: Hitung galat baku Monte Carlo bila peluang empiris p̂ = 0.30 diperoleh dari B = 800 ulangan acak.</p>
  <h4>Batas Cakupan</h4><p>Teori pembangkitan bilangan acak kriptografis tidak dibahas pada unit Memeriksa hasil ulangan.</p>
  <h4>Keterkaitan</h4><p>Hasil Memeriksa hasil ulangan menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Lupa mencatat nilai seed acak pada Memeriksa hasil ulangan membuat eksperimen simulasi gagal direproduksi ulang.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Efron, B., &amp; Tibshirani, R. J. (1994). <em>An Introduction to the Bootstrap</em>. Boca Raton, FL: CRC Press.</li>
<li>Givens, G. H., &amp; Hoeting, J. A. (2013). <em>Computational Statistics</em> (Edisi ke-2). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Rizzo, M. L. (2019). <em>Statistical Computing with R</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
<li>Wasserman, L. (2004). <em>All of Statistics: A Concise Course in Statistical Inference</em>. New York: Springer.</li>
</ul>
