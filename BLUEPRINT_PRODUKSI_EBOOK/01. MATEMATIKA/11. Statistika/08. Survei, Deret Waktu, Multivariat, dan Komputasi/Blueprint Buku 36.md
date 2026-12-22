<h1>Komputasi Statistika: Simulasi, Peragaan, dan Perangkat Bantu</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> simulasi Monte Carlo, peragaan statistika, dan perangkat bantu hitung setingkat S1. Pemrograman, basis data, dan algoritma menjadi milik bidang Ilmu Komputer, simulasi Monte Carlo untuk model terapan menjadi milik cabang Matematika Terapan Buku 34, dan proses stokastik menjadi milik cabang Probabilitas.</p>

<details>
<summary><h2>Bab 1: Gagasan komputasi statistika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bagaimana pengulangan komputasi dengan bilangan acak terprogram menggantikan atau memvalidasi penurunan analitik pada persoalan statistika S1.</p>

  <details>
  <summary><h3>A. Perhitungan berulang untuk menjawab pertanyaan statistika</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Perhitungan berulang untuk menjawab pertanyaan statistika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran simulasi berulang ketika distribusi statistik sulit diturunkan secara tertutup.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan peran simulasi berulang ketika distribusi statistik sulit diturunkan secara tertutup; Taksiran Monte Carlo dinyatakan sebagai θ̂ = (1/B)·Σ g(X⁽ᵇ⁾) untuk b = 1 sampai B; waspadai: Menyamakan satu kali keluaran simulasi dengan nilai eksak populasi tanpa memeriksa fluktuasi acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Monte Carlo mengaproksimasi peluang atau ekspektasi E[g(X)] memakai rata-rata empiris B replikasi independen (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksiran Monte Carlo dinyatakan sebagai θ̂ = (1/B)·Σ g(X⁽ᵇ⁾) untuk b = 1 sampai B.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan B = 1.000 ulangan sampel normal (n = 25, μ = 100, σ = 15), rata-rata empiris tercatat 99.99 dan simpangan baku 2.91, sangat dekat ke teori σ/√25 = 3,00. Latihan: Ubah B menjadi 250 ulangan dan catat berapa jauh rata-rata empiris bergeser dari 100.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup Monte Carlo dasar tanpa metode rantai Markov lanjut (MCMC).</p>
  <h4>Keterkaitan</h4><p>Pembuka seluruh rangkaian komputasi Buku 36 sebelum masuk ke simulasi sebaran sampel di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satu kali keluaran simulasi dengan nilai eksak populasi tanpa memeriksa fluktuasi acak.</p>
  </details>

  <details>
  <summary><h3>B. Peran benih acak (seed) untuk reproduktibilitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Peran benih acak (seed) untuk reproduktibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penetapan seed agar eksperimen komputasi dapat diulang dengan angka persis sama.</p>
  <h4>Poin bahasan</h4><p>Menerapkan penetapan seed agar eksperimen komputasi dapat diulang dengan angka persis sama; Tetapkan seed tetap sebelum memanggil fungsi sampel acak, lalu catat nomor seed di samping tabel hasil; waspadai: Mengubah-ubah seed hingga menemukan angka yang kebetulan cocok dengan dugaan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembangkit bilangan acak semu (PRNG) menghasilkan barisan deterministik dari nilai awal seed yang dipilih pengguna (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan seed tetap sebelum memanggil fungsi sampel acak, lalu catat nomor seed di samping tabel hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai seed 101 pada B = 1.000 ulangan selalu menghasilkan rata-rata 99,98 dan SD 3,03 di setiap eksekusi ulang. Latihan: Jalankan dua replikasi memakai seed 202 dan seed 303 lalu bandingkan selisih rata-ratanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriptografi atau keamanan generator acak perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kerja wajib untuk semua simulasi di Bab 2 sampai Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengubah-ubah seed hingga menemukan angka yang kebetulan cocok dengan dugaan awal.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir galat baku Monte Carlo</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Menaksir galat baku Monte Carlo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur ketidakpastian hasil simulasi menggunakan simpangan baku antar-replikasi.</p>
  <h4>Poin bahasan</h4><p>Mengukur ketidakpastian hasil simulasi menggunakan simpangan baku antar-replikasi; Untuk peluang empiris p̂, gunakan MCSE = √(p̂(1−p̂)/B); untuk rata-rata sampel, pakai MCSE = s_B / √B; waspadai: Mengacaukan ukuran sampel data n dengan jumlah ulangan simulasi B di penyebut rumus MCSE.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat baku Monte Carlo (MCSE) mengukur seberapa jauh taksiran simulasi dapat bergeser akibat keterbatasan jumlah ulangan B (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk peluang empiris p̂, gunakan MCSE = √(p̂(1−p̂)/B); untuk rata-rata sampel, pakai MCSE = s_B / √B.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika p̂ = 0,20 dari B = 1.600 ulangan, MCSE = √(0,16/1600) = 0,010. Untuk B = 4.000 rata-rata di atas (s = 3.03), MCSE rata-rata = 0.048. Latihan: Hitung MCSE jika p̂ = 0,05 dan B = 1.000.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada replikasi independen, bukan deret berkorelasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan kebutuhan ulangan B pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan ukuran sampel data n dengan jumlah ulangan simulasi B di penyebut rumus MCSE.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan temuan simulasi secara terukur</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan temuan simulasi secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kesimpulan numerik berbasis interval ketidakpastian, bukan angka tunggal.</p>
  <h4>Poin bahasan</h4><p>Merumuskan kesimpulan numerik berbasis interval ketidakpastian, bukan angka tunggal; Bandingkan nilai teoritis terhadap rentang [θ̂ − 1,96·MCSE, θ̂ + 1,96·MCSE] untuk menilai konsistensi; waspadai: Menarik kesimpulan mutlak &#x27;terbukti sama persis&#x27; hanya karena selisih angka terlihat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval keyakinan Monte Carlo 95% bagi taksiran simulasi berbentuk θ̂ ± 1,96·MCSE (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai teoritis terhadap rentang [θ̂ − 1,96·MCSE, θ̂ + 1,96·MCSE] untuk menilai konsistensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan p̂ = 0,052 dan MCSE = 0,007 (B = 1.000), rentang 95% adalah [0,038; 0,066] sehingga nilai nominal α = 0,05 tercakup dengan wajar. Latihan: Tentukan apakah nilai nominal 0,10 tercakup oleh p̂ = 0,082 dengan B = 900.</p>
  <h4>Batas Cakupan</h4><p>Membatasi diri pada inferensi hasil eksperimen simulasi, bukan keputusan kebijakan riil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil mentah simulasi dengan pelaporan ringkas di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan mutlak &#x27;terbukti sama persis&#x27; hanya karena selisih angka terlihat kecil.</p>
  </details>

  <details>
  <summary><h3>E. Langkah merancang simulasi satu pertanyaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Langkah merancang simulasi satu pertanyaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur kerja terstruktur: parameter populasi, fungsi pembangkit, metrik ringkasan, dan B.</p>
  <h4>Poin bahasan</h4><p>Menyusun alur kerja terstruktur: parameter populasi, fungsi pembangkit, metrik ringkasan, dan B; Urutan: (1) definisikan H₀/model, (2) pilih n dan B, (3) generate data, (4) hitung statistik, (5) rangkum sebaran empiris; waspadai: Langsung menjalankan ribuan replikasi sebelum menguji jalannya fungsi pada 1 atau 2 contoh kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain eksperimen simulasi terdiri atas skenario tetap, statistik yang dihitung ulang, serta aturan penyimpanan hasil (Rizzo, 2019, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) definisikan H₀/model, (2) pilih n dan B, (3) generate data, (4) hitung statistik, (5) rangkum sebaran empiris.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji median sampel n = 9 dari sebaran Eksponensial(λ = 0,5), buat B = 1.000 vektor berpanjang 9, ambil nilai ke-5 terurut, lalu hitung rata-rata dari 1.000 median itu (teori mendekati ln(2)/0,5 = 1,386). Latihan: Rancang 5 langkah serupa untuk menguji kuartil atas (Q3) data Seragam(0, 10).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eksperimen satu faktor sederhana.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka kode dan tabel log bagi seluruh simulasi Bab 2 hingga Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan ribuan replikasi sebelum menguji jalannya fungsi pada 1 atau 2 contoh kecil.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi ulang replikasi independen</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Verifikasi ulang replikasi independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kestabilan kesimpulan dengan membandingkan dua kelompok ulangan terpisah.</p>
  <h4>Poin bahasan</h4><p>Mengecek kestabilan kesimpulan dengan membandingkan dua kelompok ulangan terpisah; Hitung statistik ringkas pada batch 1 (seed A) dan batch 2 (seed B), lalu periksa apakah |θ̂₁ − θ̂₂| kurang dari 2·√(MCSE₁² + MCSE₂²); waspadai: Menghitung ulang menggunakan seed yang identik sehingga dua batch hanya menyalin angka yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi antar-batch membagi B ulangan menjadi beberapa blok sama besar untuk memantau kestabilan rata-rata dan ragam (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung statistik ringkas pada batch 1 (seed A) dan batch 2 (seed B), lalu periksa apakah |θ̂₁ − θ̂₂| kurang dari 2·√(MCSE₁² + MCSE₂²).</p>
  <h4>Contoh &amp; latihan</h4><p>Batch 1 (B=1.000) memberi rata-rata 99.99 dan batch 2 (B=4.000) memberi 99.99; selisih 0.00 jauh lebih kecil dari 2·√(0.0107) = 0.21. Latihan: Cek konsistensi dua batch proporsi p̂₁ = 0,48 dan p̂₂ = 0,53 masing-masing B = 500.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan diagnosis konvergensi rantai MCMC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sekaligus membekali pembaca sebelum menyelidiki sebaran sampel di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang menggunakan seed yang identik sehingga dua batch hanya menyalin angka yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Simulasi untuk memeriksa sebaran sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan secara empiris bagaimana bentuk, pusat, dan penyebaran statistik sampel berubah mengikuti distribusi asal populasi.</p>

  <details>
  <summary><h3>A. Menurunkan sebaran empiris rata-rata dari data miring</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Menurunkan sebaran empiris rata-rata dari data miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan rata-rata sampel dari populasi Eksponensial untuk melihat kemiringan awal.</p>
  <h4>Poin bahasan</h4><p>Mensimulasikan rata-rata sampel dari populasi Eksponensial untuk melihat kemiringan awal; Ambil B = 2.000 sampel berukuran n dari Eksponensial(λ = 1), lalu hitung rata-rata dan simpangan baku ke-2.000 nilai x̄ tersebut; waspadai: Mengira sebaran sampel otomatis berbentuk normal meskipun ukuran sampel n masih sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran sampel adalah distribusi semua nilai statistik T(X₁,…,Xₙ) yang mungkin muncul pada pengambilan acak berulang (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil B = 2.000 sampel berukuran n dari Eksponensial(λ = 1), lalu hitung rata-rata dan simpangan baku ke-2.000 nilai x̄ tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5 (λ = 1), diperoleh rata-rata empiris 0.989 (teori 1,000) dan SD 0.452 (teori 1/√5 = 0.447). Latihan: Prediksi berapa SD teoritis untuk n = 16 pada sebaran yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan populasi berhingga ragamnya (eksistensi σ²).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan gagasan replikasi Bab 1 dan menjadi dasar analisis ukuran contoh Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebaran sampel otomatis berbentuk normal meskipun ukuran sampel n masih sangat kecil.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan pusat dan keragaman terhadap rumus baku</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Membandingkan pusat dan keragaman terhadap rumus baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi hasil simulasi E[x̄] = μ dan SD(x̄) = σ/√n secara berdampingan.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi hasil simulasi E[x̄] = μ dan SD(x̄) = σ/√n secara berdampingan; Hitung galat relatif |s_x̄ − σ/√n| / (σ/√n) × 100% sebagai tolok ukur akurasi simulasi; waspadai: Membagi simpangan baku empiris x̄ lagi dengan √B ketika maksudnya adalah membandingkannya dengan σ/√n.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan baku rata-rata mengukur penyebaran nilai x̄ antar-sampel berbeda pada ukuran n yang tetap (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat relatif |s_x̄ − σ/√n| / (σ/√n) × 100% sebagai tolok ukur akurasi simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 30 (B = 2.000, λ = 1), rata-rata empiris 1.003 dan s_x̄ = 0.181 dibanding teori 0.183 (galat relatif 1.09%). Latihan: Hitung galat relatif bila simulasi menghasilkan s_x̄ = 0,240 sementara teori adalah 0,250.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi populasi berhingga untuk penarikan tanpa pengembalian.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang saat meriksa tabel perbandingan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membagi simpangan baku empiris x̄ lagi dengan √B ketika maksudnya adalah membandingkannya dengan σ/√n.</p>
  </details>

  <details>
  <summary><h3>C. Menilai simetri dan ekor sebaran melalui kuantil</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Menilai simetri dan ekor sebaran melalui kuantil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi apakah distribusi statistik sudah simetris lewat kuartil dan persentil ekstrem.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi apakah distribusi statistik sudah simetris lewat kuartil dan persentil ekstrem; Bandingkan jarak (q_0,95 − q_0,50) terhadap (q_0,50 − q_0,05); kesetaraan jarak menandakan simetri; waspadai: Hanya memeriksa rata-rata dan simpangan baku tanpa melirik kemiringan atau ekor ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentil empiris q_p memetakan posisi ekor kiri dan ekor kanan sebaran sampel tanpa mengasumsikan kenormalan (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak (q_0,95 − q_0,50) terhadap (q_0,50 − q_0,05); kesetaraan jarak menandakan simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data miring kanan n = 5, jarak ekor kanan sering 1,4× sampai 1,8× lebih panjang dari ekor kiri, sedangkan pada n = 30 rasio tersebut turun mendekati 1,05–1,15. Latihan: Tentukan apakah distribusi dengan q_0,05 = 8, q_0,50 = 12, q_0,95 = 19 miring ke kiri atau ke kanan.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada diagnostik visual dan rasio kuantil dasar.</p>
  <h4>Keterkaitan</h4><p>Mengantar pemahaman konvergensi menuju normal di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa rata-rata dan simpangan baku tanpa melirik kemiringan atau ekor ekstrem.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun tabel ringkas sebaran sampel</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Menyusun tabel ringkas sebaran sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat parameter skenario, jumlah ulangan, rata-rata, SD, kuartil, dan selisih teori.</p>
  <h4>Poin bahasan</h4><p>Mencatat parameter skenario, jumlah ulangan, rata-rata, SD, kuartil, dan selisih teori; Simpan satu baris per kombinasi (distribusi, n) agar mudah dibandingkan antar-baris; waspadai: Menghapus kolom nilai parameter atau seed sehingga hasil tidak dapat dilacak kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi eksperimen yang rapi memuat nama distribusi, nilai parameter, n, B, seed, dan ringkasan lima angka (Wickham, 2014, hlm. 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu baris per kombinasi (distribusi, n) agar mudah dibandingkan antar-baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: Eksponensial(λ=1) | n=30 | B=2000 | seed=202 | mean=1,001 | SD=0,183 | teori=0,183. Latihan: Rancang header tabel serupa untuk simulasi median dari sebaran Seragam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format tabel hasil ringkas, bukan desain basis data SQL.</p>
  <h4>Keterkaitan</h4><p>Mendukung penataan data siap olah di Bab 9 dan tabel evaluasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kolom nilai parameter atau seed sehingga hasil tidak dapat dilacak kembali.</p>
  </details>

  <details>
  <summary><h3>E. Menguji ulang sebaran proporsi biner</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Menguji ulang sebaran proporsi biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur pemeriksaan sebaran sampel pada variabel dikotomis Bernoulli(p).</p>
  <h4>Poin bahasan</h4><p>Menerapkan alur pemeriksaan sebaran sampel pada variabel dikotomis Bernoulli(p); Simulasikan B kali jumlah sukses X ~ Binomial(n, p), lalu bagi dengan n untuk memperoleh distribusi p̂; waspadai: Menggunakan rumus simpangan baku rata-rata σ/√n tanpa mengganti σ dengan √(p(1−p)).</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi sampel p̂ memiliki nilai harapan p dan simpangan baku teoritis √(p(1−p)/n) (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan B kali jumlah sukses X ~ Binomial(n, p), lalu bagi dengan n untuk memperoleh distribusi p̂.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n = 40, p = 0,40, B = 2.000, diperoleh rata-rata p̂ = 0.399 dan SD = 0.076, dekat ke teori √(0,24/40) = 0.077. Latihan: Hitung SD teoritis p̂ untuk n = 100 dan p = 0,20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendekatan Poisson untuk kejadian sangat langka.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal langsung untuk soal latihan proporsi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus simpangan baku rata-rata σ/√n tanpa mengganti σ dengan √(p(1−p)).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Simulasi untuk memeriksa pengaruh ukuran contoh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan hukum akar kuadrat n: melipatempatkan ukuran contoh n hanya memangkas kesalahan baku menjadi separuhnya.</p>

  <details>
  <summary><h3>A. Efek melipatempatkan ukuran contoh n pada SD rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Efek melipatempatkan ukuran contoh n pada SD rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sebaran empiris x̄ pada n = 10, n = 40, dan n = 90.</p>
  <h4>Poin bahasan</h4><p>Membandingkan sebaran empiris x̄ pada n = 10, n = 40, dan n = 90; Hitung rasio SD(n₁) / SD(n₂) dan bandingkan terhadap √(n₂ / n₁); waspadai: Mengira menggandakan ukuran contoh n akan memangkas galat baku tepat setengahnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum penurunan galat baku menyatakan SD(x̄) berbanding terbalik dengan √n (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio SD(n₁) / SD(n₂) dan bandingkan terhadap √(n₂ / n₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan μ = 100, σ = 15, B = 2.000: SD(n=10) = 4.83, SD(n=40) = 2.39, SD(n=90) = 1.58. Rasio SD(10)/SD(40) = 2.02 (teori 2,00). Latihan: Berapa kali lipat n harus dinaikkan agar SD turun menjadi sepertiga nilai semula?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pengaruh n pada populasi homogen tanpa klaster.</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil Bab 2 menuju desain ukuran sampel pada daya uji Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan ukuran contoh n akan memangkas galat baku tepat setengahnya.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa lebar interval keyakinan terhadap n</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Memeriksa lebar interval keyakinan terhadap n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat penyempitan rata-rata lebar selang kepercayaan 95% ketika n diperbesar.</p>
  <h4>Poin bahasan</h4><p>Melihat penyempitan rata-rata lebar selang kepercayaan 95% ketika n diperbesar; Untuk setiap replikasi, hitung [x̄ − 1,96·s/√n, x̄ + 1,96·s/√n] dan rekam lebar serta cakupan μ; waspadai: Menganggap tingkat keyakinan 95% berarti peluang parameter bergerak masuk ke selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar selang z 95% adalah W = 2·1,96·σ/√n sehingga menciut seiring kenaikan √n (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap replikasi, hitung [x̄ − 1,96·s/√n, x̄ + 1,96·s/√n] dan rekam lebar serta cakupan μ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada σ = 15, lebar selang z turun dari 18,59 (n=10) menjadi 9,30 (n=40) dan 6,20 (n=90). Latihan: Hitung lebar selang z 95% jika σ = 12 dan n = 64.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas selang Bootstrap nonparametrik pada unit ini.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan evaluasi kesahihan selang di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tingkat keyakinan 95% berarti peluang parameter bergerak masuk ke selang.</p>
  </details>

  <details>
  <summary><h3>C. Menilai titik balik keuntungan penambahan contoh (diminishing returns)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Menilai titik balik keuntungan penambahan contoh (diminishing returns).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa peningkatan n dari 200 ke 400 memberi pengurangan galat jauh lebih kecil dibanding dari 20 ke 40.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa peningkatan n dari 200 ke 400 memberi pengurangan galat jauh lebih kecil dibanding dari 20 ke 40; Bandingkan ΔSD = SD(n_awal) − SD(n_akhir) untuk setiap penambahan Δn yang sama; waspadai: Memaksakan sampel sangat besar meski penurunan galat tidak lagi bermakna secara praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju perubahan marjinal galat baku d(σ/√n)/dn = −σ/(2n^(3/2)) mengecil cepat saat n besar (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ΔSD = SD(n_awal) − SD(n_akhir) untuk setiap penambahan Δn yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada σ = 15, naik dari n = 10 ke 30 menurunkan SD dari 4,74 menjadi 2,74 (turun 2,00 poin), sedangkan dari n = 110 ke 130 hanya turun dari 1,43 menjadi 1,32 (turun 0,11 poin). Latihan: Hitung penurunan SD dari n = 25 ke n = 45 untuk σ = 20.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya finansial per responden secara rinci.</p>
  <h4>Keterkaitan</h4><p>Membantu perencanaan sampel realistis di kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan sampel sangat besar meski penurunan galat tidak lagi bermakna secara praktis.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan log-log antara n dan SD empiris</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Mencatat hubungan log-log antara n dan SD empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kemiringan −0,5 pada plot ln(SD) terhadap ln(n) sebagai uji cepat kewajaran simulasi.</p>
  <h4>Poin bahasan</h4><p>Memeriksa kemiringan −0,5 pada plot ln(SD) terhadap ln(n) sebagai uji cepat kewajaran simulasi; Hitung kemiringan (ln SD₂ − ln SD₁) / (ln n₂ − ln n₁) untuk memeriksa apakah dekat dengan −0,50; waspadai: Menggunakan skala linear biasa saat membandingkan banyak orde besaran n.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena SD = σ·n^(−0,5), maka ln(SD) = ln(σ) − 0,5·ln(n) membentuk garis lurus bergradien −0,5 (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kemiringan (ln SD₂ − ln SD₁) / (ln n₂ − ln n₁) untuk memeriksa apakah dekat dengan −0,50.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari n = 10 ke n = 90: (ln 1.578 − ln 4.827) / (ln 90 − ln 10) = -0.509, sangat dekat ke −0,500. Latihan: Cek gradien bila SD(16) = 3,75 dan SD(64) = 1,88.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk statistik akar-n reguler, bukan taksiran tepi seperti max(X).</p>
  <h4>Keterkaitan</h4><p>Menjadi trik validasi cepat pada Bab 10 (Memeriksa hasil perangkat bantu).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skala linear biasa saat membandingkan banyak orde besaran n.</p>
  </details>

  <details>
  <summary><h3>E. Latihan merancang tangga ukuran contoh</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Latihan merancang tangga ukuran contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih barisan n (misal 10, 25, 50, 100, 200) untuk menggambarkan kurva konvergensi.</p>
  <h4>Poin bahasan</h4><p>Memilih barisan n (misal 10, 25, 50, 100, 200) untuk menggambarkan kurva konvergensi; Gunakan faktor pengali konstan sekitar 2× antar-titik simulasi untuk menghemat waktu hitung; waspadai: Memakai grid linear 10, 11, 12, 13, 14 sehingga perubahan galat sulit teramati.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan grid n berjarak proporsional (geometrik) meratakan kepadatan titik sepanjang kurva akar-n (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor pengali konstan sekitar 2× antar-titik simulasi untuk menghemat waktu hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Grid 10, 20, 40, 80, 160 memberi 5 titik tajam pada rentang galat baku 4,74 hingga 1,19 (σ=15). Latihan: Buat grid 5 titik antara n = 15 dan n = 240.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penentuan ukuran sampel adaptif bertahap.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke kurva daya uji di Bab 4 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai grid linear 10, 11, 12, 13, 14 sehingga perubahan galat sulit teramati.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Simulasi daya uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menaksir peluang menolak H₀ yang salah (daya uji 1 − β) serta memverifikasi laju galat jenis I (α) melalui simulasi berulang.</p>

  <details>
  <summary><h3>A. Merancang hipotesis nol, alternatif, dan ukuran efek</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Merancang hipotesis nol, alternatif, dan ukuran efek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan H₀, H₁, σ, α, dan selisih efek δ = |μ₁ − μ₀| sebelum menjalankan simulasi.</p>
  <h4>Poin bahasan</h4><p>Menetapkan H₀, H₁, σ, α, dan selisih efek δ = |μ₁ − μ₀| sebelum menjalankan simulasi; Nyatakan ukuran efek baku d = |μ₁ − μ₀| / σ untuk membandingkan skenario lintas satuan; waspadai: Menjalankan simulasi daya tanpa mendefinisikan nilai alternatif μ₁ secara tegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya uji (1 − β) adalah peluang menolak H₀ ketika nilai parameter sebenarnya berada di H₁ (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan ukuran efek baku d = |μ₁ − μ₀| / σ untuk membandingkan skenario lintas satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk skenario μ₀ = 50, μ₁ = 53, σ = 10, diperoleh ukuran efek d = 0,30 (kecil-sedang). Latihan: Hitung ukuran efek d bila μ₀ = 120, μ₁ = 128, dan σ = 16.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji satu sampel rata-rata dua arah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemilihan ukuran contoh Bab 3 ke pengujian hipotesis.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi daya tanpa mendefinisikan nilai alternatif μ₁ secara tegas.</p>
  </details>

  <details>
  <summary><h3>B. Memverifikasi galat jenis I (α empiris) saat H₀ benar</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Memverifikasi galat jenis I (α empiris) saat H₀ benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek bahwa prosedur uji menolak H₀ kira-kira 5% dari waktu ketika tidak ada efek nyata.</p>
  <h4>Poin bahasan</h4><p>Mengecek bahwa prosedur uji menolak H₀ kira-kira 5% dari waktu ketika tidak ada efek nyata; Hitung α̂ = (# penolakan saat H₀ benar) / B lalu cek apakah tercakup interval α ± 1,96·√(α(1−α)/B); waspadai: Lupa memverifikasi α empiris sehingga daya uji tampak tinggi padahal uji terlalu sering menolak secara keliru.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat signifikansi empiris adalah proporsi penolakan H₀ dalam B ulangan yang dibangkitkan di bawah μ = μ₀ (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung α̂ = (# penolakan saat H₀ benar) / B lalu cek apakah tercakup interval α ± 1,96·√(α(1−α)/B).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari B = 2.000 ulangan di bawah μ₀ = 50 (n = 25, σ = 10, α = 0,05), tercatat 113 penolakan sehingga α̂ = 0.057 (rentang wajar [0,040; 0,060]). Latihan: Hitung rentang wajar α̂ untuk B = 1.000 pada α = 0,01.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji kasus parametrik normal dengan σ diketahui.</p>
  <h4>Keterkaitan</h4><p>Wajib lulus sebelum mempercayai angka daya uji pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi α empiris sehingga daya uji tampak tinggi padahal uji terlalu sering menolak secara keliru.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung daya uji empiris terhadap efek kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Menghitung daya uji empiris terhadap efek kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir daya uji secara langsung sebagai proporsi ulangan yang menolak H₀ di bawah H₁.</p>
  <h4>Poin bahasan</h4><p>Menaksir daya uji secara langsung sebagai proporsi ulangan yang menolak H₀ di bawah H₁; Gunakan rumus daya_MC = (# tolak H₀) / B dengan MCSE = √(daya_MC·(1 − daya_MC)/B); waspadai: Membaca nilai p rata-rata alih-alih proporsi p-value yang lebih kecil dari α.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X₁,…,Xₙ dibangkitkan dari N(μ₁, σ²), fraksi |Z| lebih dari z_(1−α/2) merupakan taksiran tak bias dari daya uji (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus daya_MC = (# tolak H₀) / B dengan MCSE = √(daya_MC·(1 − daya_MC)/B).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk μ₀=50, μ₁=53, σ=10, n=25, α=0,05 (B=1.000): 324 ulangan menolak H₀ sehingga daya empiris = 0.324 (MCSE = 0.015). Latihan: Bandingkan daya empiris 0,312 dengan target daya baku 0,80.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi Bonferroni untuk uji berganda.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada variasi sampel kecil dan besar di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai p rata-rata alih-alih proporsi p-value yang lebih kecil dari α.</p>
  </details>

  <details>
  <summary><h3>D. Mengamati lonjakan daya akibat kenaikan ukuran sampel</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Mengamati lonjakan daya akibat kenaikan ukuran sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan daya uji n = 25 vs n = 64 pada ukuran efek yang identik.</p>
  <h4>Poin bahasan</h4><p>Membandingkan daya uji n = 25 vs n = 64 pada ukuran efek yang identik; Ulangi simulasi pada beberapa nilai n dengan μ₁, σ, dan α tetap, lalu catat titik saat daya melewati 0,80; waspadai: Mengira menambah B (ulangan simulasi) dapat menaikkan daya uji riil seperti menambah n.</p>
  <h4>Definisi &amp; notasi</h4><p>Naiknya n mengecilkan penyebut σ/√n sehingga statistik uji Z bergeser lebih jauh ke luar daerah kritis (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi simulasi pada beberapa nilai n dengan μ₁, σ, dan α tetap, lalu catat titik saat daya melewati 0,80.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat n dinaikkan dari 25 ke 64 (μ₁=53, σ=10, α=0,05), penolakan naik dari 324/1.000 (0.324) menjadi 659/1.000 (0.659). Latihan: Taksir berapa n minimum agar daya uji-z dua arah untuk d = 0,30 mencapai 0,80.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kurva daya satu arah/dua arah sederhana.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi hukum akar-n yang dibangun pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah B (ulangan simulasi) dapat menaikkan daya uji riil seperti menambah n.</p>
  </details>

  <details>
  <summary><h3>E. Mengamati pengaruh ukuran efek terhadap kurva daya</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Mengamati pengaruh ukuran efek terhadap kurva daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa efek besar (d = 0,60) lebih mudah terdeteksi dibanding efek kecil (d = 0,30).</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa efek besar (d = 0,60) lebih mudah terdeteksi dibanding efek kecil (d = 0,30); Simulasikan minimal 3 nilai δ (misal 0, 3, dan 6) pada n tetap lalu susun kurva daya; waspadai: Menyimpulkan tidak ada efek nyata hanya karena uji berdaya rendah gagal menolak H₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi daya π(δ) naik monoton terhadap jarak efek |δ| = |μ₁ − μ₀| dan simetris pada uji dua arah (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan minimal 3 nilai δ (misal 0, 3, dan 6) pada n tetap lalu susun kurva daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 25 tetap (σ = 10, α = 0,05), menaikkan μ₁ dari 53 ke 56 (d = 0,60) mendongkrak penolakan dari 324/1.000 (0.324) menjadi 848/1.000 (0.848). Latihan: Jelaskan mengapa pada δ = 0 tinggi kurva daya harus sama dengan α.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji nonparametrik Mann-Whitney pada bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan latihan campuran daya uji di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada efek nyata hanya karena uji berdaya rendah gagal menolak H₀.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan daya simulasi terhadap rumus analitik</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa ketepatan daya simulasi terhadap rumus analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil Monte Carlo terhadap rumus daya uji-z tertutup.</p>
  <h4>Poin bahasan</h4><p>Membandingkan hasil Monte Carlo terhadap rumus daya uji-z tertutup; Hitung selisih |daya_MC − daya_teori| lalu pastikan berada dalam ±2·MCSE; waspadai: Mengabaikan perbedaan antara uji-z (σ diketahui) dan uji-t (σ ditaksir s) saat n kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk uji-z dua arah, daya analitik = P(Z lebih dari z_crit − δ√n/σ) + P(Z kurang dari −z_crit − δ√n/σ) (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih |daya_MC − daya_teori| lalu pastikan berada dalam ±2·MCSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 0,30, n = 25, α = 0,05, teori memberi daya 0,323 dibanding simulasi 0.324 (selisih 0.001). Latihan: Cek apakah daya simulasi 0,645 masuk akal untuk teori 0,669 pada B = 1.000.</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai validasi kode simulasi pada kondisi ideal.</p>
  <h4>Keterkaitan</h4><p>Mengantar perbandingan jalur hitung ganda di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara uji-z (σ diketahui) dan uji-t (σ ditaksir s) saat n kecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Simulasi untuk memeriksa kesahihan model</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai simulasi untuk melihat seberapa tahan (robust) selang kepercayaan dan uji hipotesis ketika asumsi normalitas atau ragam sama dilanggar.</p>

  <details>
  <summary><h3>A. Menguji laju cakupan selang t pada data miring</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Menguji laju cakupan selang t pada data miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek apakah selang kepercayaan 95% benar-benar mencakup μ sejati sebesar 95% saat data berasal dari sebaran miring.</p>
  <h4>Poin bahasan</h4><p>Mengecek apakah selang kepercayaan 95% benar-benar mencakup μ sejati sebesar 95% saat data berasal dari sebaran miring; Bangkitkan B = 2.000 sampel Eksponensial(λ = 1), hitung selang t 95%, lalu hitung fraksi selang yang memuat nilai 1; waspadai: Menganggap label &#x27;95%&#x27; selalu berlaku tanpa memandang bentuk distribusi asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat cakupan empiris adalah proporsi dari B selang kepercayaan yang memuat parameter populasi sejati θ (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan B = 2.000 sampel Eksponensial(λ = 1), hitung selang t 95%, lalu hitung fraksi selang yang memuat nilai 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 10, cakupan empiris selang t untuk Eksponensial(1) turun di sekitar 90%–92% (bukan 95%) akibat kemiringan kuat; pada n = 50 cakupan membaik mendekati 94%. Latihan: Jelaskan mengapa galat cakupan paling sering terjadi di ekor bawah pada data miring kanan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketahanan selang satu sampel klasik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2 tentang kemiringan sampel menuju diagnosis asumsi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap label &#x27;95%&#x27; selalu berlaku tanpa memandang bentuk distribusi asal.</p>
  </details>

  <details>
  <summary><h3>B. Mengamati dampak ketidaksetaraan ragam pada uji dua sampel</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Mengamati dampak ketidaksetaraan ragam pada uji dua sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan uji-t Pooled vs uji-t Welch ketika σ₁ jauh berbeda dari σ₂.</p>
  <h4>Poin bahasan</h4><p>Mensimulasikan uji-t Pooled vs uji-t Welch ketika σ₁ jauh berbeda dari σ₂; Bandingkan α empiris kedua uji pada n₁ = 10, n₂ = 30 dengan σ₁ = 20, σ₂ = 5 di bawah μ₁ = μ₂; waspadai: Memilih uji-t Pooled secara otomatis hanya karena menu perangkat lunak menempatkannya paling atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji-t Welch menyesuaikan derajat bebas sehingga menjaga laju galat jenis I saat asumsi homoskedastisitas dilanggar (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan α empiris kedua uji pada n₁ = 10, n₂ = 30 dengan σ₁ = 20, σ₂ = 5 di bawah μ₁ = μ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika kelompok kecil memiliki ragam besar (n₁=10, σ₁=20 vs n₂=30, σ₂=5), uji Pooled sering menghasilkan α empiris sekitar 0,14–0,16 (jauh di atas 0,05), sementara uji Welch tetap dekat 0,05. Latihan: Apa yang terjadi sebaliknya bila kelompok besar yang memiliki ragam besar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji permutasi penuh pada subbab ini.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan peringatan memakai keluaran tanpa memeriksa asumsi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih uji-t Pooled secara otomatis hanya karena menu perangkat lunak menempatkannya paling atas.</p>
  </details>

  <details>
  <summary><h3>C. Mendeteksi dampak pencilan ekstrem pada rata-rata dan median</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Mendeteksi dampak pencilan ekstrem pada rata-rata dan median.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan 5% data kontaminasi (ragam besar) guna membandingkan ketahanan statistik pusat.</p>
  <h4>Poin bahasan</h4><p>Memasukkan 5% data kontaminasi (ragam besar) guna membandingkan ketahanan statistik pusat; Hitung MSE empiris rata-rata, rata-rata terpangkas 10%, dan median pada B = 1.000 ulangan; waspadai: Menghapus pencilan secara diam-diam tanpa melaporkannya dalam perbandingan model.</p>
  <h4>Definisi &amp; notasi</h4><p>Model campuran kontaminasi (1−ε)N(0,1) + εN(0,k²) meniru keberadaan pencilan dalam data lapangan (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung MSE empiris rata-rata, rata-rata terpangkas 10%, dan median pada B = 1.000 ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kontaminasi ε = 0,05 dengan k = 10 (n = 20), MSE rata-rata melonjak di atas 0,30 sementara MSE median tetap stabil di kisaran 0,08–0,10. Latihan: Hitung selisih rasio MSE antara rata-rata dan median jika MSE₁ = 0,32 dan MSE₂ = 0,09.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji kontaminasi simetris sederhana.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan menuju kajian data kotor di Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghapus pencilan secara diam-diam tanpa melaporkannya dalam perbandingan model.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa residual simulasi dengan plot kuantil</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Memeriksa residual simulasi dengan plot kuantil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan simulasi amplop normal (Q-Q envelope) untuk membedakan penyimpangan acak vs pelanggaran nyata.</p>
  <h4>Poin bahasan</h4><p>Menggunakan simulasi amplop normal (Q-Q envelope) untuk membedakan penyimpangan acak vs pelanggaran nyata; Urutkan residual, hitung kuantil normal teoritis, lalu amati apakah titik data keluar dari pita simulasi 95%; waspadai: Menolak asumsi normalitas hanya karena 1 titik ujung sedikit menjauh dari garis pada sampel n = 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplop Q-Q membangkitkan beberapa dataset normal berukuran sama sebagai pembanding visual terhadap residual nyata (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan residual, hitung kuantil normal teoritis, lalu amati apakah titik data keluar dari pita simulasi 95%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel normal n = 15 masih lazim menunjukkan sedikit lengkungan acak di ujung ekor; amplop simulasi mencegah kesimpulan palsu bahwa data tidak normal. Latihan: Mengapa n kecil membutuhkan batas toleransi visual lebih lebar di ujung Q-Q plot?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Box-Cox penuh.</p>
  <h4>Keterkaitan</h4><p>Membantu membaca keluaran diagnostik pada Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menolak asumsi normalitas hanya karena 1 titik ujung sedikit menjauh dari garis pada sampel n = 12.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun kesimpulan kesahihan berbasis sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Menyusun kesimpulan kesahihan berbasis sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat batas kondisi di mana metode klasik masih layak dipakai dan kapan harus beralih metode.</p>
  <h4>Poin bahasan</h4><p>Mencatat batas kondisi di mana metode klasik masih layak dipakai dan kapan harus beralih metode; Susun matriks ringkas: skenario | α atau cakupan | status layak/waspada | tindakan perbaikan; waspadai: Mengatakan &#x27;asumsi cukup terpenuhi&#x27; tanpa menunjukkan angka cakupan atau α empiris.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas memetakan performa prosedur statistik lintas skenario pelanggaran asumsi (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks ringkas: skenario | α atau cakupan | status layak/waspada | tindakan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila cakupan empiris turun di bawah 92% untuk target 95%, tandai status &#x27;waspada&#x27; dan pertimbangkan Bootstrap atau transformasi. Latihan: Buat rekomendasi singkat untuk uji dua sampel ber-n timpang dan rasio SD = 4.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ringkasan praktis untuk praktisi S1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan landasan teorema batas di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan &#x27;asumsi cukup terpenuhi&#x27; tanpa menunjukkan angka cakupan atau α empiris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Peragaan teorema batas melalui simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperagakan Hukum Bilangan Besar (LLN) dan Teorema Limit Pusat (CLT) secara langsung dari sebaran non-normal.</p>

  <details>
  <summary><h3>A. Peragaan Hukum Bilangan Besar (LLN) pada lemparan koin</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Peragaan Hukum Bilangan Besar (LLN) pada lemparan koin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat rata-rata berjalan (running mean) X̄ₙ mengerucut menuju peluang sejati p saat n membesar.</p>
  <h4>Poin bahasan</h4><p>Melihat rata-rata berjalan (running mean) X̄ₙ mengerucut menuju peluang sejati p saat n membesar; Bangkitkan 1.000 hasil Bernoulli(0,5), hitung Sₙ/n untuk n = 1..1000, lalu rekam jarak |Sₙ/n − 0,5|; waspadai: Mengira jumlah absolut sukses dan gagal harus kembali tepat imbang (kegagalan penjudi).</p>
  <h4>Definisi &amp; notasi</h4><p>LLN lemah menyatakan X̄ₙ konvergen dalam peluang menuju μ seiring n → ∞ (Wasserman, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan 1.000 hasil Bernoulli(0,5), hitung Sₙ/n untuk n = 1..1000, lalu rekam jarak |Sₙ/n − 0,5|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi lintasan tunggal, jarak dari 0,5 turun dari ~0,20 di n = 10 menjadi ~0,05 di n = 100 dan di bawah 0,02 pada n = 1.000. Latihan: Jelaskan perbedaan &#x27;rata-rata mengerucut&#x27; dengan mitos &#x27;hukum keseimbangan&#x27; pada selisih absolut Sₙ − n·p.</p>
  <h4>Batas Cakupan</h4><p>Membahas LLN lemah secara visual, bukan pembuktian ukuran-teoretis.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep konvergensi Bab 3 menuju CLT di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah absolut sukses dan gagal harus kembali tepat imbang (kegagalan penjudi).</p>
  </details>

  <details>
  <summary><h3>B. Konvergensi bentuk distribusi menuju normal (CLT)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Konvergensi bentuk distribusi menuju normal (CLT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan histogram x̄ dari Eksponensial(λ = 1) pada n = 2, n = 10, dan n = 40.</p>
  <h4>Poin bahasan</h4><p>Membandingkan histogram x̄ dari Eksponensial(λ = 1) pada n = 2, n = 10, dan n = 40; Standarkan B = 2.000 nilai rata-rata menjadi Z* = (x̄ − μ)/(σ/√n), lalu periksa rata-rata, SD, dan kemiringannya; waspadai: Mengira aturan n ≥ 30 menjamin kenormalan sempurna bahkan untuk data sangat miring.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Limit Pusat menyatakan √n(X̄ₙ − μ)/σ mendekati distribusi N(0,1) untuk n cukup besar (Wasserman, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Standarkan B = 2.000 nilai rata-rata menjadi Z* = (x̄ − μ)/(σ/√n), lalu periksa rata-rata, SD, dan kemiringannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Eksponensial(1), kemiringan (skewness) teoritis x̄ turun dari 2/√2 = 1,414 (n=2) menjadi 2/√10 = 0,632 (n=10) dan 2/√40 = 0,316 (n=40). Latihan: Hitung kemiringan teoritis x̄ untuk n = 100 pada Eksponensial(1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi variabel i.i.d. ber-ragam hingga.</p>
  <h4>Keterkaitan</h4><p>Memperjelas alasan angka n ≥ 30 sering dipakai sebagai patokan kasar, sekaligus batasnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira aturan n ≥ 30 menjamin kenormalan sempurna bahkan untuk data sangat miring.</p>
  </details>

  <details>
  <summary><h3>C. Menilai kecepatan konvergensi lintas distribusi asal</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Menilai kecepatan konvergensi lintas distribusi asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecepatan CLT pada Seragam(0,1) (simetris) vs Chi-kuadrat(1) (sangat miring).</p>
  <h4>Poin bahasan</h4><p>Membandingkan kecepatan CLT pada Seragam(0,1) (simetris) vs Chi-kuadrat(1) (sangat miring); Ukur deviasi maksimum antara CDF empiris Z* dan CDF normal baku pada nilai n yang sama; waspadai: Mengasumsikan seluruh distribusi asal mencapai bentuk lonceng pada ukuran contoh n yang persis sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan konvergensi CLT bergantung pada besar kemiringan dan kurtosis distribusi asal (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur deviasi maksimum antara CDF empiris Z* dan CDF normal baku pada nilai n yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Seragam(0,1), n = 12 sudah hampir tak terbedakan dari normal baku, sementara Chi-kuadrat(1) (skewness = 2,828) masih tampak miring bahkan pada n = 30. Latihan: Tentukan berapa n yang diperlukan agar skewness x̄ dari Chi-kuadrat(1) turun di bawah 0,30.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi Edgeworth atau batas Berry-Esseen formal.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan bahasan cakupan selang pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh distribusi asal mencapai bentuk lonceng pada ukuran contoh n yang persis sama.</p>
  </details>

  <details>
  <summary><h3>D. Peragaan kasus gagal CLT (distribusi Cauchy)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Peragaan kasus gagal CLT (distribusi Cauchy).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa rata-rata sampel distribusi Cauchy tidak pernah mengerucut meski n besar.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa rata-rata sampel distribusi Cauchy tidak pernah mengerucut meski n besar; Bangkitkan B = 1.000 rata-rata sampel n = 10 dan n = 500 dari Cauchy(0,1), lalu bandingkan rentang antarkuartilnya (IQR); waspadai: Mengabaikan syarat E[|X|] dan Var(X) hingga saat menerapkan rumus teorema batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi Cauchy tidak memiliki nilai harapan maupun ragam berhingga sehingga tidak memenuhi syarat LLN dan CLT (Rizzo, 2019, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan B = 1.000 rata-rata sampel n = 10 dan n = 500 dari Cauchy(0,1), lalu bandingkan rentang antarkuartilnya (IQR).</p>
  <h4>Contoh &amp; latihan</h4><p>Baik pada n = 10 maupun n = 500, IQR rata-rata sampel Cauchy tetap bertahan di sekitar 2,0 dengan lompatan ekstrem sesekali mencapai ratusan. Latihan: Bandingkan sifat median vs rata-rata pada distribusi berekor sangat berat.</p>
  <h4>Batas Cakupan</h4><p>Disajikan sebagai contoh tandingan batas berlakunya teorema.</p>
  <h4>Keterkaitan</h4><p>Menguatkan peringatan memeriksa asumsi distribusi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat E[|X|] dan Var(X) hingga saat menerapkan rumus teorema batas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membaca grafik dan tabel CLT</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan membaca grafik dan tabel CLT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil perbandingan n kecil vs besar dalam satu tabel diagnostik.</p>
  <h4>Poin bahasan</h4><p>Merangkum hasil perbandingan n kecil vs besar dalam satu tabel diagnostik; Isi tabel perbandingan untuk 3 nilai n, lalu berikan komentar batas praktis penerapannya; waspadai: Hanya mencantumkan rata-rata = 1,00 dan SD = 0,158 tanpa mengecek kuantil ekor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan peragaan CLT memuat rata-rata, SD, kemiringan, kurtosis, dan selisih kuantil 95% terhadap z = 1,96 (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tabel perbandingan untuk 3 nilai n, lalu berikan komentar batas praktis penerapannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Eksponensial(1) n = 40, kuantil 97,5% Z* ada di ~2,02 (sedikit di atas 1,96), sedangkan kuantil 2,5% di ~−1,84. Latihan: Buat satu kalimat kesimpulan jujur membandingkan dua kuantil tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi deskriptif kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Mengantar pemanfaatan simulasi pada peragaan kekeliruan penalaran di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencantumkan rata-rata = 1,00 dan SD = 0,158 tanpa mengecek kuantil ekor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Peragaan kekeliruan penalaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperagakan bagaimana praktik pengujian berganda (p-hacking), pengintipan data dini, dan kekeliruan penafsiran p-value menggelembungkan temuan palsu.</p>

  <details>
  <summary><h3>A. Menguji dampak uji berganda tanpa koreksi (p-hacking)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Menguji dampak uji berganda tanpa koreksi (p-hacking).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan k pengujian independen di bawah H₀ benar untuk melihat peluang minimal 1 hasil &#x27;signifikan&#x27;.</p>
  <h4>Poin bahasan</h4><p>Mensimulasikan k pengujian independen di bawah H₀ benar untuk melihat peluang minimal 1 hasil &#x27;signifikan&#x27;; Bangkitkan k nilai-p seragam (0,1) per ulangan, lalu hitung fraksi ulangan dengan min(p) kurang dari 0,05; waspadai: Melaporkan hanya variabel yang kebetulan memiliki p kurang dari 0,05 sambil menyembunyikan 19 uji lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju galat keluarga (FWER) untuk k uji independen pada taraf α adalah 1 − (1 − α)^k (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan k nilai-p seragam (0,1) per ulangan, lalu hitung fraksi ulangan dengan min(p) kurang dari 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari B = 2.000 ulangan di bawah H₀ benar: pada k = 5 tercatat 466 positif palsu (0.233, teori 0,226), dan pada k = 20 melonjak menjadi 1277 positif palsu (0.638, teori 0,642). Latihan: Hitung FWER teoritis untuk k = 10 pada α = 0,05.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada uji independen sebagai ilustrasi batas bawah intuisi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemahaman galat jenis I dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya variabel yang kebetulan memiliki p kurang dari 0,05 sambil menyembunyikan 19 uji lainnya.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa efektivitas koreksi Bonferroni</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Memeriksa efektivitas koreksi Bonferroni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulang simulasi uji berganda dengan ambang baru α* = α / k.</p>
  <h4>Poin bahasan</h4><p>Mengulang simulasi uji berganda dengan ambang baru α* = α / k; Ganti aturan penolakan menjadi min(p) kurang dari 0,05 / k, lalu ukur ulang FWER empiris dan daya uji; waspadai: Memakai ambang Bonferroni namun lupa bahwa daya uji ikut turun sehingga membutuhkan n lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi Bonferroni membagi tingkat signifikansi α dengan jumlah uji k guna menjaga FWER tidak melebihi α (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti aturan penolakan menjadi min(p) kurang dari 0,05 / k, lalu ukur ulang FWER empiris dan daya uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada k = 20, ambang Bonferroni turun ke α* = 0,05/20 = 0,0025 sehingga FWER teoritis kembali ke 1 − (0,9975)^20 = 0,0488. Latihan: Tentukan ambang α* untuk 8 perbandingan berpasangan pada taraf keluarga 0,05.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur Benjamini-Hochberg (FDR) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab A dengan satu solusi koreksi langsung.</p>
  <h4>Kesalahan umum</h4><p>Memakai ambang Bonferroni namun lupa bahwa daya uji ikut turun sehingga membutuhkan n lebih besar.</p>
  </details>

  <details>
  <summary><h3>C. Peragaan bahaya pengintipan data (optional stopping)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Peragaan bahaya pengintipan data (optional stopping).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa terus menambah data sambil berulang kali menguji p-value menaikkan positif palsu.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa terus menambah data sambil berulang kali menguji p-value menaikkan positif palsu; Simulasikan data normal nol, cek uji-z setiap tambahan 10 pengamatan hingga n = 100, dan hentikan segera bila p kurang dari 0,05; waspadai: Menganggap penambahan data selalu &#x27;aman&#x27; ketika hasil sementara belum signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan berulang (peeking) mengubah aturan henti sehingga sebaran nilai-p tidak lagi seragam di bawah H₀ (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan data normal nol, cek uji-z setiap tambahan 10 pengamatan hingga n = 100, dan hentikan segera bila p kurang dari 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mengintip 10 kali (n = 10, 20, …, 100) di bawah H₀ benar, laju positif palsu melompat dari 5% menjadi kisaran 19%–20%. Latihan: Jelaskan mengapa ukuran sampel n harus ditetapkan sebelum pengambilan data dimulai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian sekuensial resmi (alpha-spending).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan disiplin rancangan penelitian pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan data selalu &#x27;aman&#x27; ketika hasil sementara belum signifikan.</p>
  </details>

  <details>
  <summary><h3>D. Meluruskan salah tafsir nilai-p sebagai peluang H₀ benar</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Meluruskan salah tafsir nilai-p sebagai peluang H₀ benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai simulasi berbasis prevalensi efek nyata untuk membedakan P(data | H₀) dari P(H₀ | data).</p>
  <h4>Poin bahasan</h4><p>Memakai simulasi berbasis prevalensi efek nyata untuk membedakan P(data | H₀) dari P(H₀ | data); Hitung P(H₀ benar | signifikan) = (1−π₁)·α / [(1−π₁)·α + π₁·(1−β)]; waspadai: Menyatakan p = 0,04 berarti &#x27;peluang H₀ benar hanya 4%&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan Bayes menunjukkan laju penemuan palsu bergantung pada peluang awal efek nyata π₁, daya uji (1−β), dan α (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P(H₀ benar | signifikan) = (1−π₁)·α / [(1−π₁)·α + π₁·(1−β)].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hanya 10% hipotesis yang benar-benar berefek (π₁ = 0,10), daya uji 0,80, dan α = 0,05, maka dari 1.000 studi ada 45 positif palsu vs 80 positif sejati, sehingga P(H₀ | signifikan) = 45/125 = 36%. Latihan: Hitung persentase temuan palsu jika π₁ = 0,50.</p>
  <h4>Batas Cakupan</h4><p>Disajikan sebagai peragaan konseptual berbasis tabel frekuensi alami.</p>
  <h4>Keterkaitan</h4><p>Memperkaya interpretasi keluaran inferensi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan p = 0,04 berarti &#x27;peluang H₀ benar hanya 4%&#x27;.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mendeteksi bias seleksi publikasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan mendeteksi bias seleksi publikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan penyaringan hanya studi dengan p kurang dari 0,05 untuk melihat pembesaran semu ukuran efek.</p>
  <h4>Poin bahasan</h4><p>Mensimulasikan penyaringan hanya studi dengan p kurang dari 0,05 untuk melihat pembesaran semu ukuran efek; Simulasikan B = 1.000 studi dengan efek sejati kecil d = 0,20, lalu bandingkan rata-rata efek semua studi vs hanya yang signifikan; waspadai: Langsung mengutip ukuran efek tunggal dari studi ber-sampel kecil sebagai kebenaran tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias file-drawer terjadi saat efek nyata kecil hanya terbit bila fluktuasi acak mendorong taksiran melewati ambang kritis (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan B = 1.000 studi dengan efek sejati kecil d = 0,20, lalu bandingkan rata-rata efek semua studi vs hanya yang signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 25 dan efek sejati d = 0,20, rata-rata efek dari studi yang lolos p kurang dari 0,05 melonjak di atas d = 0,48 (lebih dari dua kali efek asli). Latihan: Mengapa studi berdaya rendah yang kebetulan signifikan cenderung melebih-lebihkan efek?</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup simulasi penyaringan ambang sederhana.</p>
  <h4>Keterkaitan</h4><p>Membangun sikap kritis saat membaca laporan statistik di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengutip ukuran efek tunggal dari studi ber-sampel kecil sebagai kebenaran tetap.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ulang laju positif palsu setelah koreksi</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa ulang laju positif palsu setelah koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji bahwa setelah mengunci hipotesis awal dan memakai koreksi yang tepat, α kembali terkendali.</p>
  <h4>Poin bahasan</h4><p>Menguji bahwa setelah mengunci hipotesis awal dan memakai koreksi yang tepat, α kembali terkendali; Bandingkan FWER sebelum dan sesudah penerapan koreksi Bonferroni pada B = 2.000 ulangan; waspadai: Menganggap hasil eksplorasi data yang menarik memiliki tingkat pembuktian sama dengan uji hipotesis tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Praregistrasi analisis mencegah eksplorasi pasca-data berubah menjadi klaim konfirmasi semu (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan FWER sebelum dan sesudah penerapan koreksi Bonferroni pada B = 2.000 ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sesudah koreksi k = 5 (α* = 0,01), laju penolakan palsu turun dari 22,6% menjadi ~4,9%. Latihan: Tuliskan satu aturan pelaporan hasil uji ganda yang jujur untuk laporan praktikum.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada disiplin statistik dasar S1.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian simulasi teori (Bab 1–7) sebelum masuk ke perangkat bantu hitung (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil eksplorasi data yang menarik memiliki tingkat pembuktian sama dengan uji hipotesis tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Perangkat bantu hitung statistika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan peran kalkulator ilmiah, lembar sebar (spreadsheet), dan perangkat lunak statistik (R/Python) dalam pekerjaan komputasi S1.</p>

  <details>
  <summary><h3>A. Membandingkan tiga kelas alat bantu hitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Membandingkan tiga kelas alat bantu hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kelebihan dan keterbatasan kalkulator, spreadsheet, dan bahasa statistik.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi kelebihan dan keterbatasan kalkulator, spreadsheet, dan bahasa statistik; Nilai tiga kriteria: (1) transparansi rumus/skrip, (2) kemudahan audit ulang, (3) batas kapasitas baris; waspadai: Memaksakan simulasi ribuan replikasi secara manual dengan salin-tempel baris di spreadsheet.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan perangkat bantu statistika mempertimbangkan ukuran data, kerumitan model, serta keterlacakan langkah hitung (Wickham, 2014, hlm. 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai tiga kriteria: (1) transparansi rumus/skrip, (2) kemudahan audit ulang, (3) batas kapasitas baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung rata-rata 8 angka, kalkulator cukup (10 detik); untuk anggaran 200 baris, spreadsheet ideal; untuk simulasi B = 10.000 ulangan, skrip R/Python jauh lebih cepat dan tahan salah salin. Latihan: Tentukan alat paling cocok untuk menghitung daya uji 5 skenario ukuran sampel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan merek dagang atau biaya lisensi perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep simulasi Bab 1–7 dengan eksekusi praktis.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan simulasi ribuan replikasi secara manual dengan salin-tempel baris di spreadsheet.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa presisi angka dan pemisah desimal</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Memeriksa presisi angka dan pemisah desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan koma/titik desimal serta pembulatan tampilan vs nilai tersimpan.</p>
  <h4>Poin bahasan</h4><p>Mengenali perbedaan koma/titik desimal serta pembulatan tampilan vs nilai tersimpan; Simpan angka penuh di memori selama perhitungan antara, lalu bulatkan hanya pada tabel laporan akhir; waspadai: Membulatkan hasil antara terlalu dini (misal membulatkan 1/3 menjadi 0,33) sebelum dikalikan 10.000.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi floating-point IEEE 754 dapat memunculkan galat pembulatan kecil sekitar 10^(−15) pada operasi desimal (Rizzo, 2019, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan angka penuh di memori selama perhitungan antara, lalu bulatkan hanya pada tabel laporan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Di banyak spreadsheet lokal, &#x27;1.250&#x27; bisa terbaca seribu dua ratus lima puluh atau satu koma dua lima tergantung setelan wilayah (locale), yang mengubah rata-rata hingga 1.000× lipat. Latihan: Periksa bagaimana teks &#x27;3,5&#x27; diperlakukan bila impor memakai format titik desimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur biner floating-point secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat impor yang berlanjut pada penataan data Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan hasil antara terlalu dini (misal membulatkan 1/3 menjadi 0,33) sebelum dikalikan 10.000.</p>
  </details>

  <details>
  <summary><h3>C. Membaca dokumentasi dan sintaks fungsi statistik</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Membaca dokumentasi dan sintaks fungsi statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan apakah fungsi bawaan memakai ragam sampel (n−1) atau ragam populasi (n).</p>
  <h4>Poin bahasan</h4><p>Memastikan apakah fungsi bawaan memakai ragam sampel (n−1) atau ragam populasi (n); Uji fungsi dengan data mini [2, 4, 6] (rata-rata = 4, ragam sampel = 4, ragam populasi = 8/3 ≈ 2,667); waspadai: Langsung memakai fungsi uji tanpa mengecek apakah p-value bersifat satu arah atau dua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perangkat bantu memiliki konvensi bawaan berbeda, misalnya VAR.S vs VAR.P di spreadsheet dan var() di R (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji fungsi dengan data mini [2, 4, 6] (rata-rata = 4, ragam sampel = 4, ragam populasi = 8/3 ≈ 2,667).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila perangkat mengeluarkan 2,667 untuk [2, 4, 6], berarti ia memakai pembagi n (populasi), bukan n−1 (sampel). Latihan: Verifikasi nilai simpangan baku sampel untuk data [10, 12, 14, 16].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi deskriptif dan uji dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol standar sebelum mempercayai perangkat di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai fungsi uji tanpa mengecek apakah p-value bersifat satu arah atau dua arah.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat jejak kerja komputasi agar dapat diaudit</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Mencatat jejak kerja komputasi agar dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan versi skrip/rumus, sumber data mentah, dan tanggal eksekusi dalam satu folder proyek.</p>
  <h4>Poin bahasan</h4><p>Menyimpan versi skrip/rumus, sumber data mentah, dan tanggal eksekusi dalam satu folder proyek; Buat struktur 3 bagian: data_mentah, kode_analisis, dan tabel_hasil beserta log singkat; waspadai: Menimpa langsung berkas data mentah sehingga tidak bisa mengecek ulang saat terjadi kekeliruan.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur kerja reproduksibel memisahkan berkas data mentah (read-only) dari berkas olahan dan kode analisis (Wickham, 2014, hlm. 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat struktur 3 bagian: data_mentah, kode_analisis, dan tabel_hasil beserta log singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan data_survei_asli.csv secara terpisah mencegah nilai asli tertimpa saat menghapus baris kosong. Latihan: Tuliskan 3 item metadata wajib pada baris teratas catatan analisis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem kontrol versi Git lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin reproduktibilitas seed dari Bab 1 ke level berkas.</p>
  <h4>Kesalahan umum</h4><p>Menimpa langsung berkas data mentah sehingga tidak bisa mengecek ulang saat terjadi kekeliruan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencocokkan tugas kecil dengan fungsi tepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Latihan mencocokkan tugas kecil dengan fungsi tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rumus atau fungsi yang tepat untuk ringkasan deskriptif, kuantil, dan uji dasar.</p>
  <h4>Poin bahasan</h4><p>Menentukan rumus atau fungsi yang tepat untuk ringkasan deskriptif, kuantil, dan uji dasar; Bandingkan keluaran kuartil data genap [1, 2, 3, 4, 5, 6] pada dua metode interpolasi umum; waspadai: Menganggap perbedaan desimal kecil pada kuartil pasti berasal dari kerusakan berkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kuantil berbeda definisi antar-perangkat lunak untuk sampel kecil (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keluaran kuartil data genap [1, 2, 3, 4, 5, 6] pada dua metode interpolasi umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk [1, 2, 3, 4, 5, 6], median selalu 3,5, sedangkan Q1 dapat bernilai 2,00 (metode eksklusif) atau 2,25 (interpolasi linear tipe-7). Latihan: Hitung Q1 dan Q3 untuk [4, 7, 9, 12, 15, 18, 20].</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesadaran perbedaan definisi fungsi antar-alat.</p>
  <h4>Keterkaitan</h4><p>Mengantar tabel pemetaan pekerjaan-alat pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan desimal kecil pada kuartil pasti berasal dari kerusakan berkas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Menata data agar siap diolah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip data rapi (tidy data): setiap variabel satu kolom, setiap pengamatan satu baris, dan setiap nilai satu sel.</p>

  <details>
  <summary><h3>A. Mengubah tabel melebar (wide) menjadi data rapi (long/tidy)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Mengubah tabel melebar (wide) menjadi data rapi (long/tidy).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan struktur ulang tabel rekap agar dapat langsung dihitung perangkat statistik.</p>
  <h4>Poin bahasan</h4><p>Mempraktikkan struktur ulang tabel rekap agar dapat langsung dihitung perangkat statistik; Pindahkan nama kolom nilai (misal Nilai_2024, Nilai_2025) menjadi satu kolom &#x27;Tahun&#x27; dan satu kolom &#x27;Nilai&#x27;; waspadai: Menggabungkan dua informasi berbeda dalam satu sel, seperti &#x27;85 (Lulus)&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Data rapi (tidy data) menempatkan satu variabel di tiap kolom, satu pengamatan di tiap baris, dan satu jenis unit di tiap tabel (Wickham, 2014, hlm. 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan nama kolom nilai (misal Nilai_2024, Nilai_2025) menjadi satu kolom &#x27;Tahun&#x27; dan satu kolom &#x27;Nilai&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel wide 3 siswa × 3 kolom (Nama, UTS, UAS) diubah menjadi tabel tidy 6 baris × 3 kolom (Nama, Ujian, Skor) agar mudah dihitung rata-rata per jenis ujian. Latihan: Berapa jumlah baris jika tabel 12 wilayah × 4 triwulan ditata menjadi format tidy?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas normalisasi basis data relasional tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pemilihan alat di Bab 8 dan menghindari galat Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua informasi berbeda dalam satu sel, seperti &#x27;85 (Lulus)&#x27;.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa tipe data, nilai hilang, dan spasi tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Memeriksa tipe data, nilai hilang, dan spasi tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membersihkan inkonsistensi kategori, teks angka, dan penanda nilai hilang yang beragam.</p>
  <h4>Poin bahasan</h4><p>Membersihkan inkonsistensi kategori, teks angka, dan penanda nilai hilang yang beragam; Audit kolom: cek jumlah sel kosong, standarkan label kategori (misal &#x27;Aceh&#x27; vs &#x27;aceh &#x27;), dan konversi teks numerik; waspadai: Membiarkan kode survei &#x27;999&#x27; atau &#x27;−99&#x27; (artinya tidak menjawab) ikut dirata-ratakan sebagai data asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai hilang harus dibedakan secara tegas dari angka nol karena nol mengubah rata-rata dan ragam secara nyata (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kolom: cek jumlah sel kosong, standarkan label kategori (misal &#x27;Aceh&#x27; vs &#x27;aceh &#x27;), dan konversi teks numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti 4 sel pendapatan kosong dengan angka 0 pada sampel 10 orang memangkas rata-rata pendapatan dari Rp5.000.000 menjadi Rp3.000.000 (salah sebesar 40%). Latihan: Identifikasi 3 perbedaan efek antara membiarkan sel kosong (NA) vs mengisi angka 0.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembersihan data tabel tabular dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum menjalankan pengujian hipotesis dan simulasi.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kode survei &#x27;999&#x27; atau &#x27;−99&#x27; (artinya tidak menjawab) ikut dirata-ratakan sebagai data asli.</p>
  </details>

  <details>
  <summary><h3>C. Menangani baris ganda dan kunci pengamatan unik</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Menangani baris ganda dan kunci pengamatan unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada pengamatan terhitung dua kali sebelum meringkas statistik.</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada pengamatan terhitung dua kali sebelum meringkas statistik; Periksa keunikan kunci gabungan (misal ID_Responden + Periode) lalu pisahkan duplikat asli vs pengukuran berulang; waspadai: Menghapus semua baris ber-ID sama tanpa memeriksa apakah tanggal pengukurannya berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Duplikasi baris memperkecil galat baku semu dan membiaskan rata-rata ke arah pengamatan yang terulang (Wickham, 2014, hlm. 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keunikan kunci gabungan (misal ID_Responden + Periode) lalu pisahkan duplikat asli vs pengukuran berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data 50 responden, 5 baris ganda yang tidak terdeteksi membuat n tampak 55 dan menggeser taksiran proporsi hingga 4–5 poin persentase. Latihan: Bagaimana membedakan baris ganda akibat salin-tempel vs siswa yang memang mengikuti ujian susulan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencocokan probabilistik record linkage.</p>
  <h4>Keterkaitan</h4><p>Mendukung ketelitian audit data pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghapus semua baris ber-ID sama tanpa memeriksa apakah tanggal pengukurannya berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Menuliskan kamus data (data dictionary) singkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Menuliskan kamus data (data dictionary) singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan arti setiap kolom, satuan ukur, rentang sah, dan kode nilai hilang.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan arti setiap kolom, satuan ukur, rentang sah, dan kode nilai hilang; Buat tabel 4 kolom: Nama_Variabel | Deskripsi | Satuan/Tipe | Rentang/Kode_NA; waspadai: Memakai singkatan kolom samar seperti &#x27;var1&#x27;, &#x27;x2_rev&#x27;, &#x27;tmp&#x27; tanpa catatan keterangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kamus data menjaga makna variabel tetap jelas saat tabel dibuka kembali atau dibagikan ke rekan lain (Wickham, 2014, hlm. 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel 4 kolom: Nama_Variabel | Deskripsi | Satuan/Tipe | Rentang/Kode_NA.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: tinggi_cm | Tinggi badan peserta | numerik (cm) | 100–220; NA = kosong. Latihan: Buat satu baris kamus data untuk kolom status_kehadiran berisi H/I/S/A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar metadata XML/JSON.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pencatatan log kerja pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai singkatan kolom samar seperti &#x27;var1&#x27;, &#x27;x2_rev&#x27;, &#x27;tmp&#x27; tanpa catatan keterangan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan merapikan tabel survei campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan merapikan tabel survei campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan seluruh prinsip Bab 9 pada satu tabel laporan bulanan berantakan.</p>
  <h4>Poin bahasan</h4><p>Menerapkan seluruh prinsip Bab 9 pada satu tabel laporan bulanan berantakan; Urutan: (1) buang baris judul/subtotal, (2) ratakan header jadi 1 baris, (3) pivot wide→long, (4) cek tipe dan NA; waspadai: Menyatukan tabel data mentah dan grafik hasil dalam satu lembar sheet tanpa batas jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Menghilangkan baris subtotal dan header ganda membuat tabel siap dibaca fungsi agregasi otomatis (Wickham, 2014, hlm. 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) buang baris judul/subtotal, (2) ratakan header jadi 1 baris, (3) pivot wide→long, (4) cek tipe dan NA.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel laporan 4 kota × 2 bulan + 1 baris &#x27;Total&#x27; diubah menjadi 8 baris data murni tanpa baris &#x27;Total&#x27; sehingga rata-rata tidak tercemar angka total. Latihan: Sebutkan 2 risiko bila baris &#x27;Total&#x27; tertinggal saat menghitung simpangan baku.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada persiapan data deskriptif dan inferensial dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup persiapan data sebelum memasuki pemeriksaan keluaran di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan tabel data mentah dan grafik hasil dalam satu lembar sheet tanpa batas jelas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memeriksa hasil perangkat bantu</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih kebiasaan skeptis sehat: memverifikasi keluaran komputer lewat hitung cepat manual, uji batas, dan pemeriksaan kewajaran.</p>

  <details>
  <summary><h3>A. Uji silang keluaran komputer dengan hitung manual kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Uji silang keluaran komputer dengan hitung manual kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rumus yang dipanggil perangkat lunak sudah sesuai definisi yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Memastikan rumus yang dipanggil perangkat lunak sudah sesuai definisi yang diinginkan; Jalankan fungsi statistik pada 4–5 bilangan bulat sederhana, lalu bandingkan dengan hitungan tangan; waspadai: Langsung menyalin angka ke laporan hanya karena dicetak rapi oleh komputer.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi unit (sanity check) memakai dataset sangat kecil berjawaban diketahui untuk menangkap salah sintaks (Rizzo, 2019, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan fungsi statistik pada 4–5 bilangan bulat sederhana, lalu bandingkan dengan hitungan tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data [2, 4, 4, 4, 5, 5, 7, 9], rata-rata = 5,0, simpangan baku sampel = 2,138 (√(32/7)), dan ragam sampel = 4,571. Latihan: Hitung manual rata-rata dan ragam sampel untuk [3, 6, 9, 12] guna menguji fungsi perangkat Anda.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi fungsi dasar, bukan pengujian perangkat lunak penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kesadaran konvensi fungsi dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin angka ke laporan hanya karena dicetak rapi oleh komputer.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa batas rentang nilai statistik</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa batas rentang nilai statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap kekeliruan seketika lewat batas matematis wajib (peluang di [0,1], ragam ≥ 0, |r| ≤ 1).</p>
  <h4>Poin bahasan</h4><p>Menangkap kekeliruan seketika lewat batas matematis wajib (peluang di [0,1], ragam ≥ 0, |r| ≤ 1); Cek daftar cepat: 0 ≤ p ≤ 1; s ≥ 0; −1 ≤ r ≤ 1; q₁ ≤ median ≤ q₃; min ≤ mean ≤ max; waspadai: Mengabaikan tanda minus pada statistik yang seharusnya selalu tak negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik baku memenuhi batasan domain mutlak sehingga pelanggaran kecil pun menandakan galat input atau salah rumus (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek daftar cepat: 0 ≤ p ≤ 1; s ≥ 0; −1 ≤ r ≤ 1; q₁ ≤ median ≤ q₃; min ≤ mean ≤ max.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila korelasi keluar r = 1,08 atau simpangan baku tercatat negatif, pasti ada kesalahan pengetikan rumus atau pembacaan kolom. Latihan: Temukan kejanggalan dari ringkasan n = 20, min = 12, mean = 9,5, max = 45.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemeriksaan invarian aljabar dasar.</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang dalam soal cerita memeriksa hasil hitung di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada statistik yang seharusnya selalu tak negatif.</p>
  </details>

  <details>
  <summary><h3>C. Uji perilaku ekstrem dan kasus tepi (edge cases)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Uji perilaku ekstrem dan kasus tepi (edge cases).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan data konstan, data terbalik, atau n kecil untuk memastikan kode tidak macet atau menyesatkan.</p>
  <h4>Poin bahasan</h4><p>Memasukkan data konstan, data terbalik, atau n kecil untuk memastikan kode tidak macet atau menyesatkan; Uji 3 kasus: semua data identik [5,5,5,5], data ber-NA satu buah, dan dua kelompok identik (beda rata-rata = 0, p = 1); waspadai: Hanya menguji kode memakai satu dataset acak yang hasilnya tampak &#x27;masuk akal&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian kasus batas memverifikasi bahwa saat semua nilai sama, simpangan baku tepat 0 (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 3 kasus: semua data identik [5,5,5,5], data ber-NA satu buah, dan dua kelompok identik (beda rata-rata = 0, p = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua kelompok sama [10, 12, 14] vs [10, 12, 14], uji-t harus menghasilkan t = 0 dan p = 1,000. Latihan: Apa keluaran yang seharusnya muncul untuk korelasi antara X dan −X?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fuzz testing otomatis.</p>
  <h4>Keterkaitan</h4><p>Menghindari bug diam-diam dalam simulasi daya Bab 4 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji kode memakai satu dataset acak yang hasilnya tampak &#x27;masuk akal&#x27;.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun daftar periksa kewajaran skala dan satuan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Menyusun daftar periksa kewajaran skala dan satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek apakah besaran angka cocok dengan satuan pengukuran nyata.</p>
  <h4>Poin bahasan</h4><p>Mengecek apakah besaran angka cocok dengan satuan pengukuran nyata; Bandingkan nilai mean dan SD terhadap batas fisik masuk akal objek yang diukur; waspadai: Memasukkan grafik atau tabel tanpa mencantumkan satuan ukur pada judul sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan skala (misal meter vs sentimeter, persen vs proporsi) mengubah rata-rata dan selang tepat sebesar faktor konversi (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai mean dan SD terhadap batas fisik masuk akal objek yang diukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Tinggi badan mahasiswa tercatat mean = 1,68 namun SD = 7,5 menunjukkan tercampurnya satuan meter (1,68) dan sentimeter (168). Latihan: Sebutkan penyebab paling mungkin jika rata-rata berat bayi lahir keluar 3.200 kg.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian satuan dasar.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pembersihan data pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan grafik atau tabel tanpa mencantumkan satuan ukur pada judul sumbu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mendiagnosis keluaran statistik yang mencurigakan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan mendiagnosis keluaran statistik yang mencurigakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kesalahan tersembunyi dari tabel ringkasan hasil regresi atau uji rata-rata.</p>
  <h4>Poin bahasan</h4><p>Menemukan kesalahan tersembunyi dari tabel ringkasan hasil regresi atau uji rata-rata; Untuk uji dua arah α = 0,05, p kurang dari 0,05 harus sejalan dengan selang kepercayaan 95% yang tidak memuat 0; waspadai: Tidak mencocokkan tanda statistik uji (t) dengan arah beda rata-rata (x̄₁ − x̄₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan konsistensi internal mengecek kecocokan antara nilai t, df, p-value, dan selang kepercayaan (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk uji dua arah α = 0,05, p kurang dari 0,05 harus sejalan dengan selang kepercayaan 95% yang tidak memuat 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan menampilkan selang 95% beda rata-rata [0,8; 4,2] namun tertulis p = 0,24 — dua angka ini saling bertentangan dan menandakan salah salin atau salah taraf α. Latihan: Jika selang 95% beda rata-rata adalah [−1,2; 3,5], apakah p mungkin bernilai 0,01?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsistensi antar-angka laporan.</p>
  <h4>Keterkaitan</h4><p>Melatih pembaca untuk tugas kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencocokkan tanda statistik uji (t) dengan arah beda rata-rata (x̄₁ − x̄₂).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ulang efek urutan dan pengurutan kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa ulang efek urutan dan pengurutan kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pergeseran baris tak sengaja saat mengurutkan satu kolom saja.</p>
  <h4>Poin bahasan</h4><p>Mencegah pergeseran baris tak sengaja saat mengurutkan satu kolom saja; Selalu periksa jumlah baris dan pasangan sampel acak 3 baris sebelum dan sesudah pengurutan; waspadai: Menekan tombol sort hanya pada satu kolom yang sedang disorot.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurutan terpisah (unsynced sorting) memutus pasangan pengamatan (xᵢ, yᵢ) sehingga menghancurkan korelasi sejati (Wickham, 2014, hlm. 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa jumlah baris dan pasangan sampel acak 3 baris sebelum dan sesudah pengurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurutkan kolom nilai ujian tanpa ikut mengurutkan kolom nama siswa membuat korelasi tinggi (misal r = 0,85) dengan jam belajar mendadak jatuh mendekati 0. Latihan: Sebutkan satu cek cepat setelah memfilter atau mengurutkan tabel di spreadsheet.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keselamatan manipulasi tabel dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum menyusun tabel pekerjaan-alat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol sort hanya pada satu kolom yang sedang disorot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel pekerjaan dan alat bantu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun matriks keputusan praktis untuk memetakan jenis pekerjaan statistika terhadap perangkat bantu yang paling efisien dan aman.</p>

  <details>
  <summary><h3>A. Merumuskan kolom pekerjaan statistika</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Merumuskan kolom pekerjaan statistika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan tugas harian ke kategori jelas: ringkasan kecil, pembersihan tabel, uji klasik, dan simulasi berulang.</p>
  <h4>Poin bahasan</h4><p>Mengelompokkan tugas harian ke kategori jelas: ringkasan kecil, pembersihan tabel, uji klasik, dan simulasi berulang; Susun baris tugas spesifik dari sederhana (menghitung rata-rata 5 nilai) hingga kompleks (B = 10.000 ulangan); waspadai: Menuliskan nama pekerjaan terlalu kabur seperti &#x27;olah data&#x27; tanpa merinci jumlah baris dan metodenya.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi tugas menurut ukuran data, kompleksitas hitungan, dan kebutuhan replikasi mempermudah pemilihan alat (Wickham, 2014, hlm. 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun baris tugas spesifik dari sederhana (menghitung rata-rata 5 nilai) hingga kompleks (B = 10.000 ulangan).</p>
  <h4>Contoh &amp; latihan</h4><p>Kategori contoh: (1) hitung cepat kelas, (2) bersih-bersih data survei 500 baris, (3) uji-t/ANOVA, (4) simulasi daya uji. Latihan: Tambahkan 2 tugas statistika kuliah Anda ke dalam kategori tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kurikulum statistika dasar S1.</p>
  <h4>Keterkaitan</h4><p>Merangkum kebutuhan kerja dari Bab 1 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan nama pekerjaan terlalu kabur seperti &#x27;olah data&#x27; tanpa merinci jumlah baris dan metodenya.</p>
  </details>

  <details>
  <summary><h3>B. Menetapkan kolom alat yang sesuai beserta alasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Menetapkan kolom alat yang sesuai beserta alasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tiap tugas ke kalkulator, spreadsheet, atau R/Python dengan pertimbangan risiko galat.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan tiap tugas ke kalkulator, spreadsheet, atau R/Python dengan pertimbangan risiko galat; Cantumkan alat utama, alat cadangan, dan risiko utama bila salah memilih alat; waspadai: Memilih alat hanya karena kebiasaan meski berisiko besar menimbulkan salah salin.</p>
  <h4>Definisi &amp; notasi</h4><p>Alat tepat guna meminimalkan langkah manual rawan salah sekaligus tetap menjaga keterbacaan bagi pembaca lain (Rizzo, 2019, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan alat utama, alat cadangan, dan risiko utama bila salah memilih alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk simulasi daya 20 skenario, R/Python terpilih karena skrip 15 baris selesai kurang dari 1 detik dan dapat diulang dengan seed tetap. Latihan: Jelaskan kapan spreadsheet justru lebih menguntungkan daripada menulis skrip panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempromosikan perangkat berbayar tertentu.</p>
  <h4>Keterkaitan</h4><p>Memperjelas panduan praktis yang diperkenalkan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih alat hanya karena kebiasaan meski berisiko besar menimbulkan salah salin.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian matriks lengkap lima baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian matriks lengkap lima baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan contoh tabel terisi utuh mencakup tugas, alat, keluaran, dan langkah cek.</p>
  <h4>Poin bahasan</h4><p>Menampilkan contoh tabel terisi utuh mencakup tugas, alat, keluaran, dan langkah cek; Format 4 kolom: Pekerjaan | Alat Utama | Bukti Reproduktibilitas | Cek Kewajaran; waspadai: Mengosongkan kolom verifikasi sehingga tabel hanya berisi daftar perangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kerja operasional memuat kolom Verifikasi agar setiap hasil alat tetap dicek silang (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format 4 kolom: Pekerjaan | Alat Utama | Bukti Reproduktibilitas | Cek Kewajaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: &#x27;Cek α empiris uji-t&#x27; | R/Python | skrip + seed=403 | α̂ dekat 0,05 ± 0,01. Latihan: Lengkapi baris ke-5 untuk pekerjaan &#x27;Mengubah tabel 30 wilayah × 12 bulan ke format tidy&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Berupa contoh kerangka kerja satu halaman.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi latihan simulasi di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan kolom verifikasi sehingga tabel hanya berisi daftar perangkat.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi matriks terhadap beban data</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa konsistensi matriks terhadap beban data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ulang pilihan alat ketika jumlah baris atau skenario membengkak 10 kali lipat.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi ulang pilihan alat ketika jumlah baris atau skenario membengkak 10 kali lipat; Uji pertanyaan: &#x27;Jika besok ada revisi 1 parameter, berapa menit ulangi semua tabel?&#x27;; waspadai: Mempertahankan alur manual yang rapuh saat deadline revisi semakin dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Skalabilitas kerja menilai apakah alat masih dapat diaudit saat data bertambah besar (Wickham, 2014, hlm. 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pertanyaan: &#x27;Jika besok ada revisi 1 parameter, berapa menit ulangi semua tabel?&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Bila revisi satu asumsi memakan waktu 2 jam salin-tempel ulang di spreadsheet, waktunya beralih ke skrip otomatis. Latihan: Tentukan ambang praktis pribadi Anda untuk beralih dari kalkulator ke skrip.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komputasi awan atau klaster terdistribusi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kelelahan teknis yang memicu kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan alur manual yang rapuh saat deadline revisi semakin dekat.</p>
  </details>

  <details>
  <summary><h3>E. Memperbarui catatan alat setelah uji coba</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memperbarui catatan alat setelah uji coba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat temuan kendala nyata (misal waktu jalan, memori, atau bug tampilan) untuk perbaikan berikutnya.</p>
  <h4>Poin bahasan</h4><p>Mencatat temuan kendala nyata (misal waktu jalan, memori, atau bug tampilan) untuk perbaikan berikutnya; Tambahkan kolom &#x27;Catatan Kendala&#x27; setelah tiap proyek selesai dikerjakan; waspadai: Mengulangi kesalahan pemakaian fungsi yang sama karena lupa mencatat solusi sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi berkala menjaga efisiensi alur kerja komputasi sepanjang semester (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kolom &#x27;Catatan Kendala&#x27; setelah tiap proyek selesai dikerjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh catatan: &#x27;Fungsi Excel T.TEST mengembalikan dua arah hanya bila tails=2 diisi tegas.&#x27; Latihan: Tulis satu pelajaran teknis dari perangkat yang paling sering Anda pakai.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kebiasaan dokumentasi mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum membedah kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengulangi kesalahan pemakaian fungsi yang sama karena lupa mencatat solusi sebelumnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum komputasi statistika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun jebakan paling sering dalam praktik komputasi statistika S1 beserta cara cepat mendeteksi dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Memakai keluaran tanpa memeriksa asumsi model</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Memakai keluaran tanpa memeriksa asumsi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahaya menerima angka p-value dari data miring, ragam timpang, atau sampel bergantung.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahaya menerima angka p-value dari data miring, ragam timpang, atau sampel bergantung; Sebelum melampirkan p-value, periksa tiga hal: bentuk distribusi, kesetaraan ragam, dan independensi; waspadai: Menganggap hasil otomatis perangkat lunak sudah otomatis memverifikasi asumsi data.</p>
  <h4>Definisi &amp; notasi</h4><p>Validitas inferensi bergantung pada kesesuaian kondisi data terhadap asumsi matematis uji (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum melampirkan p-value, periksa tiga hal: bentuk distribusi, kesetaraan ragam, dan independensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji-t Pooled pada dua kelompok timpang ragam dapat menghasilkan p = 0,012 palsu padahal uji Welch memberi p = 0,095. Latihan: Sebutkan satu diagnostik visual cepat untuk memeriksa kenormalan residual.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji parametrik klasik S1.</p>
  <h4>Keterkaitan</h4><p>Merangkum kembali temuan ketahanan model di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil otomatis perangkat lunak sudah otomatis memverifikasi asumsi data.</p>
  </details>

  <details>
  <summary><h3>B. Salah menata data sebelum dihitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Salah menata data sebelum dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dampak header ganda, baris total tertinggal, serta penggabungan teks dalam kolom numerik.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi dampak header ganda, baris total tertinggal, serta penggabungan teks dalam kolom numerik; Pastikan n pada keluaran fungsi sama persis dengan jumlah pengamatan riil tanpa baris judul/total; waspadai: Menyalin tabel publikasi langsung ke fungsi statistik tanpa membuang catatan kaki.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur tabel tidak rapi merusak perhitungan otomatis karena fungsi membaca baris subtotal atau header sebagai pengamatan (Wickham, 2014, hlm. 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan n pada keluaran fungsi sama persis dengan jumlah pengamatan riil tanpa baris judul/total.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris &#x27;Total = 1.000&#x27; yang tertinggal di bawah 10 baris ber-rata-rata 100 menaikkan mean menjadi 181,8 dan melipatgandakan SD secara drastis. Latihan: Hitung selisih mean 5 angka [10,10,10,10,10] jika angka total 50 ikut terhitung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesalahan rekayasa ETL skala industri.</p>
  <h4>Keterkaitan</h4><p>Berpijak langsung pada prinsip penataan data di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tabel publikasi langsung ke fungsi statistik tanpa membuang catatan kaki.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap banyak ulangan simulasi menyembuhkan data buruk</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Menganggap banyak ulangan simulasi menyembuhkan data buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peningkatan presisi simulasi (memperkecil MCSE) dari bias model atau data cacat.</p>
  <h4>Poin bahasan</h4><p>Membedakan peningkatan presisi simulasi (memperkecil MCSE) dari bias model atau data cacat; Ingat prinsip: bias tetap = bias asumsi; MCSE = galat numerik akibat B terbatas; waspadai: Menambah B hingga jutaan sambil membiarkan bug tanda minus di rumus pembangkit data.</p>
  <h4>Definisi &amp; notasi</h4><p>Menaikkan B hanya memangkas galat Monte Carlo menuju nilai ekspektasi model yang disimulasikan, termasuk jika modelnya salah (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat prinsip: bias tetap = bias asumsi; MCSE = galat numerik akibat B terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rata-rata populasi sebenarnya bias +5 akibat salah rumus, menaikkan B dari 1.000 ke 1.000.000 tetap menghasilkan bias tepat +5 dengan sangat presisi. Latihan: Jelaskan beda fungsi B (ulangan simulasi) dan n (ukuran sampel).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembedaan konseptual bias vs ragam numerik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pelajaran MCSE dari Bab 1 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menambah B hingga jutaan sambil membiarkan bug tanda minus di rumus pembangkit data.</p>
  </details>

  <details>
  <summary><h3>D. Protokol sistematis memperbaiki kesalahan komputasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Protokol sistematis memperbaiki kesalahan komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan langkah pelacakan terurut ketika angka akhir tampak tidak masuk akal.</p>
  <h4>Poin bahasan</h4><p>Menyediakan langkah pelacakan terurut ketika angka akhir tampak tidak masuk akal; Lakukan isolasi: uji kembali pada sampel n = 5 yang diketahui jawaban eksaknya; waspadai: Mengubah banyak baris kode sekaligus tanpa mencatat perubahan mana yang memperbaiki galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Debugging statistik berjalan mundur dari gejala → cek data → cek rumus/parameter → cek seed → bandingkan hitungan tangan (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan isolasi: uji kembali pada sampel n = 5 yang diketahui jawaban eksaknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat daya uji keluar 0,000, periksa apakah tandanya terbalik (|Z| lebih dari z vs kurang dari z) atau satuan α salah diketik (0,5 vs 0,05). Latihan: Buat urutan 4 langkah pelacakan bila cakupan selang 95% tiba-tiba turun jadi 20%.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada diagnosis logis dasar, bukan debugger IDE.</p>
  <h4>Keterkaitan</h4><p>Memadukan protokol cek kewajaran dari Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengubah banyak baris kode sekaligus tanpa mencatat perubahan mana yang memperbaiki galat.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat log kesalahan agar tidak terulang</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat log kesalahan agar tidak terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan catatan ringkas berisi gejala, akar penyebab, dan perbaikan yang berhasil.</p>
  <h4>Poin bahasan</h4><p>Menyimpan catatan ringkas berisi gejala, akar penyebab, dan perbaikan yang berhasil; Tulis format 3 kolom: Tanggal/Kasus | Penyebab Kesalahan | Cara Mencegah; waspadai: Langsung menghapus file gagal tanpa sempat memahami penyebab munculnya angka keliru.</p>
  <h4>Definisi &amp; notasi</h4><p>Log revisi menjaga integritas pelaporan sekaligus menjadi panduan belajar pribadi (Wickham, 2014, hlm. 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis format 3 kolom: Tanggal/Kasus | Penyebab Kesalahan | Cara Mencegah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh entri: &#x27;Salah cakupan 95% (keluar 45%)&#x27; | lupa membagi σ dengan √n | tambahkan uji kasus n = 100 teori. Latihan: Catat satu kesalahan hitung statistik yang pernah Anda temui dan cara mencegahnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kebiasaan kontrol mutu mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian kesalahan umum sebelum masuk ke blok latihan intensif (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Langsung menghapus file gagal tanpa sempat memahami penyebab munculnya angka keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan simulasi sebaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah untuk mensimulasikan dan memvalidasi sebaran rata-rata, proporsi, serta kombinasi statistik sederhana.</p>

  <details>
  <summary><h3>A. Soal latihan sebaran rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal latihan sebaran rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan pusat serta SD empiris x̄ dari populasi normal.</p>
  <h4>Poin bahasan</h4><p>Menghitung dan membandingkan pusat serta SD empiris x̄ dari populasi normal; Jalankan B = 1.500 ulangan untuk n = 20, μ = 60, σ = 8 lalu hitung selisih terhadap teori σ/√20 = 1,789; waspadai: Lupa membandingkan SD empiris terhadap σ/√n dan justru membandingkannya dengan σ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ N(μ, σ²), sebaran X̄ₙ tepat mengikuti N(μ, σ²/n) (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan B = 1.500 ulangan untuk n = 20, μ = 60, σ = 8 lalu hitung selisih terhadap teori σ/√20 = 1,789.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil acuan (seed 1301): rata-rata empiris = 60.00, SD = 1.765 (teori 1,789). Latihan: Ulangi untuk n = 64 dan perkirakan berapa SD yang seharusnya muncul.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada populasi normal dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan Bab 2 secara mandiri.</p>
  <h4>Kesalahan umum</h4><p>Lupa membandingkan SD empiris terhadap σ/√n dan justru membandingkannya dengan σ.</p>
  </details>

  <details>
  <summary><h3>B. Soal latihan sebaran proporsi</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal latihan sebaran proporsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji akurasi taksiran SD proporsi sampel √(p(1−p)/n) pada berbagai p.</p>
  <h4>Poin bahasan</h4><p>Menguji akurasi taksiran SD proporsi sampel √(p(1−p)/n) pada berbagai p; Simulasikan B = 1.500 nilai p̂ = X/n dengan X ~ Binomial(n, p); waspadai: Memasukkan nilai n tanpa mengambil akar kuadrat di penyebut rumus SD proporsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Varians proporsi p̂ maksimum saat p = 0,50 dan mengecil mendekati 0 atau 1 (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan B = 1.500 nilai p̂ = X/n dengan X ~ Binomial(n, p).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n = 50, p = 0,30 (seed 1302): rata-rata p̂ = 0.300, SD = 0.064 (teori √(0,21/50) = 0.065). Latihan: Hitung SD teoritis untuk n = 50 saat p = 0,50 dan bandingkan dengan p = 0,30.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendekatan Poisson langka.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan latihan proporsi dari Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai n tanpa mengambil akar kuadrat di penyebut rumus SD proporsi.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran: rata-rata vs median pada sebaran miring</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran: rata-rata vs median pada sebaran miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi empiris rata-rata dan median dari populasi Eksponensial.</p>
  <h4>Poin bahasan</h4><p>Membandingkan efisiensi empiris rata-rata dan median dari populasi Eksponensial; Ambil B = 1.000 sampel n = 25 dari Eksponensial(λ = 1); hitung SD rata-rata dan SD median; waspadai: Membandingkan rata-rata sampel dan median sampel tanpa menyesuaikan bahwa nilai ekspektasi Eksponensial berbeda (mean = 1, median = ln 2 ≈ 0,693).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ragam relatif (efisiensi) membandingkan SD² dua penaksir parameter pada sampel yang sama (Rizzo, 2019, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil B = 1.000 sampel n = 25 dari Eksponensial(λ = 1); hitung SD rata-rata dan SD median.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Eksponensial(1) n = 25, SD rata-rata mendekati 0,200 sedangkan SD median mendekati 0,200–0,215 (hampir seimbang). Latihan: Bandingkan pada distribusi Normal(0,1) di mana efisiensi median lebih rendah (SD median ≈ 1,253·SD rata-rata).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan dua ukuran pemusatan dasar.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ketahanan statistik Bab 5 dengan latihan numerik.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan rata-rata sampel dan median sampel tanpa menyesuaikan bahwa nilai ekspektasi Eksponensial berbeda (mean = 1, median = ln 2 ≈ 0,693).</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan kunci dan tolok ukur evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan kunci dan tolok ukur evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan rubrik pemeriksaan jawaban latihan sebaran berbasis toleransi MCSE.</p>
  <h4>Poin bahasan</h4><p>Menyediakan rubrik pemeriksaan jawaban latihan sebaran berbasis toleransi MCSE; Cek dua kriteria: (1) pusat tak bias, (2) SD dalam rentang wajar sekitar nilai analitik; waspadai: Menilai simulasi gagal hanya karena angka belakang koma berbeda sedikit dari teori.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran empiris dinyatakan sesuai bila berada dalam ±2·MCSE dari nilai teoritis eksaknya (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua kriteria: (1) pusat tak bias, (2) SD dalam rentang wajar sekitar nilai analitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada soal A (B = 1.500), selisih |60.00 − 60,00| = 0.00 masih di bawah 2·(1,789/√1500) = 0,092. Latihan: Tentukan batas toleransi 2·MCSE untuk rata-rata pada B = 400 dengan σ/√n = 2,0.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi kunci jawaban simulasi.</p>
  <h4>Keterkaitan</h4><p>Memandu pemeriksaan mandiri hasil Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menilai simulasi gagal hanya karena angka belakang koma berbeda sedikit dari teori.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menjalankan simulasi Bootstrap sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan menjalankan simulasi Bootstrap sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil sampel ulang dengan pengembalian dari satu dataset tetap untuk menaksir galat baku.</p>
  <h4>Poin bahasan</h4><p>Mengambil sampel ulang dengan pengembalian dari satu dataset tetap untuk menaksir galat baku; Dari data awal x₁..xₙ, tarik B sampel ulang berukuran n dengan pengembalian, hitung θ̂* tiap ulangan, lalu ambil simpangan baku θ̂*; waspadai: Melakukan pengambilan ulang tanpa pengembalian sehingga setiap ulangan hanyalah urutan acak data asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Bootstrap nonparametrik menaksir sebaran statistik langsung dari data sampel berukuran n dengan pengambilan ulang B kali (Efron dan Tibshirani, 1994, Bab 2 &amp; Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari data awal x₁..xₙ, tarik B sampel ulang berukuran n dengan pengembalian, hitung θ̂* tiap ulangan, lalu ambil simpangan baku θ̂*.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data kecil [12, 15, 18, 22, 25, 30] (n = 6, mean = 20,33), galat baku klasik s/√6 = 2,72; Bootstrap B = 1.000 umumnya memberi SE sekitar 2,40–2,55. Latihan: Jelaskan mengapa Bootstrap memakai faktor penarik berukuran tepat n, bukan n/2.</p>
  <h4>Batas Cakupan</h4><p>Hanya memperkenalkan Bootstrap galat baku dasar tanpa BCa.</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode parametrik klasik dengan resampling modern.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengambilan ulang tanpa pengembalian sehingga setiap ulangan hanyalah urutan acak data asli.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kestabilan hasil Bootstrap terhadap B</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa kestabilan hasil Bootstrap terhadap B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek perubahan SE Bootstrap ketika B dinaikkan dari 200 menjadi 2.000.</p>
  <h4>Poin bahasan</h4><p>Mengecek perubahan SE Bootstrap ketika B dinaikkan dari 200 menjadi 2.000; Bandingkan nilai SE Bootstrap pada B = 200, 1.000, dan 2.000 memakai seed berbeda; waspadai: Berhenti di B = 50 ketika tujuan analisisnya adalah mencari persentil ekstrem 2,5% dan 97,5%.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah ulangan B = 200 sering cukup untuk menaksir galat baku, namun persentil ekor membutuhkan B ≥ 1.000 (Efron dan Tibshirani, 1994, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai SE Bootstrap pada B = 200, 1.000, dan 2.000 memakai seed berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila SE(B=200) = 2,41 dan SE(B=2000) = 2,47, perbedaan 0,06 sudah memadai untuk estimasi galat baku awal. Latihan: Berapa B minimum yang disarankan untuk membentuk selang persentil 95% yang stabil?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Bootstrap terstratifikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan sebaran Bab 13 dan mengantar ke latihan daya Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di B = 50 ketika tujuan analisisnya adalah mencari persentil ekstrem 2,5% dan 97,5%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan simulasi daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajak pembaca menghitung dan membandingkan daya uji pada ukuran contoh kecil, besar, serta variasi efek nyata.</p>

  <details>
  <summary><h3>A. Soal simulasi daya ukuran contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal simulasi daya ukuran contoh kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur risiko gagal mendeteksi efek sedang saat sampel hanya n = 15.</p>
  <h4>Poin bahasan</h4><p>Mengukur risiko gagal mendeteksi efek sedang saat sampel hanya n = 15; Jalankan B = 1.000 ulangan uji-z dua arah (μ₀=100, μ₁=105, σ=12, n=15, α=0,05); waspadai: Menafsirkan hasil tidak signifikan pada n = 15 sebagai bukti tidak adanya efek sama sekali.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya rendah berarti peluang galat jenis II (β = 1 − daya) sangat tinggi sehingga studi rentan tidak konklusif (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan B = 1.000 ulangan uji-z dua arah (μ₀=100, μ₁=105, σ=12, n=15, α=0,05).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n = 15 (seed 1401), tercatat 375/1.000 penolakan (daya = 0.375, β = 0.625). Artinya lebih dari separuh eksperimen berisiko melewatkan efek nyata +5. Latihan: Hitung ukuran efek d = 5/12.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada uji satu sampel dua arah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Bab 4 dalam latihan terstruktur.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan hasil tidak signifikan pada n = 15 sebagai bukti tidak adanya efek sama sekali.</p>
  </details>

  <details>
  <summary><h3>B. Soal simulasi daya ukuran contoh besar</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal simulasi daya ukuran contoh besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa n = 80 mengangkat daya uji untuk efek yang persis sama melampaui 0,90.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa n = 80 mengangkat daya uji untuk efek yang persis sama melampaui 0,90; Pertahankan μ₀=100, μ₁=105, σ=12, α=0,05 dan naikkan n menjadi 80; waspadai: Mengabaikan relevansi praktis efek sangat kecil yang otomatis signifikan bila n sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan ukuran contoh meningkatkan rasio sinyal terhadap galat baku secara proporsional terhadap √n (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan μ₀=100, μ₁=105, σ=12, α=0,05 dan naikkan n menjadi 80.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat n = 80 (seed 1402), penolakan melonjak ke 959/1.000 (daya = 0.959). Latihan: Taksir berapa banyak biaya sampel terhemat jika target daya cukup 0,80 dibanding 0,95.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji ekuivalensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan langsung terhadap n kecil di subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan relevansi praktis efek sangat kecil yang otomatis signifikan bila n sangat besar.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran perubahan σ dan α</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran perubahan σ dan α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa pengaruh ragam populasi σ yang melebar serta pengetatan α ke 0,01 terhadap daya uji.</p>
  <h4>Poin bahasan</h4><p>Memeriksa pengaruh ragam populasi σ yang melebar serta pengetatan α ke 0,01 terhadap daya uji; Bandingkan skenario dasar (σ=12, α=0,05) terhadap skenario ketat (σ=12, α=0,01) dan bising (σ=18, α=0,05); waspadai: Mengubah α menjadi 0,10 semata-mata agar daya tampak tinggi tanpa mempertimbangkan lonjakan positif palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya uji turun bila ragam σ membesar atau taraf signifikansi α diperketat (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan skenario dasar (σ=12, α=0,05) terhadap skenario ketat (σ=12, α=0,01) dan bising (σ=18, α=0,05).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 50, μ₁ − μ₀ = 5, teori memberi daya ~0,837 pada (σ=12, α=0,05), turun menjadi ~0,645 saat α=0,01, dan merosot ke ~0,502 saat σ=18. Latihan: Cara praktis apa yang dapat menekan ragam σ tanpa menaikkan n?</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji perubahan satu faktor tiap perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman ukuran efek dan galat jenis I.</p>
  <h4>Kesalahan umum</h4><p>Mengubah α menjadi 0,10 semata-mata agar daya tampak tinggi tanpa mempertimbangkan lonjakan positif palsu.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi rumus daya analitik</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan dan verifikasi rumus daya analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan hasil simulasi dengan perhitungan z-score analitik.</p>
  <h4>Poin bahasan</h4><p>Mencocokkan hasil simulasi dengan perhitungan z-score analitik; Hitung z_geser = |μ₁ − μ₀| / (σ/√n), lalu hitung 1 − Φ(1,96 − z_geser) + Φ(−1,96 − z_geser); waspadai: Menggunakan z_crit = 1,645 (satu arah) ketika simulasi memakai uji dua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai daya analitik dua arah diperoleh dari fungsi distribusi normal baku Φ(·) pada titik batas bergeser (Moore, McCabe, dan Craig, 2021, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung z_geser = |μ₁ − μ₀| / (σ/√n), lalu hitung 1 − Φ(1,96 − z_geser) + Φ(−1,96 − z_geser).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 15 (z_geser = 5/(12/√15) = 1,614), daya teori = 0,366 dibanding simulasi 0.375. Untuk n = 80 (z_geser = 3,727), daya teori = 0,962 dibanding simulasi 0.959. Latihan: Cek daya teori untuk z_geser = 2,80 pada α = 0,05.</p>
  <h4>Batas Cakupan</h4><p>Dipakai sebagai alat verifikasi kode simulasi.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan validasi Bab 4.F dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan z_crit = 1,645 (satu arah) ketika simulasi memakai uji dua arah.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kestabilan hasil ulangan daya</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Evaluasi kestabilan hasil ulangan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan lebar interval Monte Carlo daya uji cukup sempit untuk pengambilan keputusan.</p>
  <h4>Poin bahasan</h4><p>Memastikan lebar interval Monte Carlo daya uji cukup sempit untuk pengambilan keputusan; Tampilkan daya empiris bersama rentang ±1,96·MCSE; waspadai: Melaporkan daya simulasi dengan 4 angka di belakang koma padahal MCSE sebesar 0,02.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena MCSE daya maksimum saat daya = 0,50 (yaitu 0,5/√B), B = 1.000 menjamin MCSE ≤ 0,016 (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan daya empiris bersama rentang ±1,96·MCSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = 1.000 dan daya = 0.375, MCSE = 0.015 sehingga rentang 95% adalah [0.345; 0.405]. Latihan: Berapa B agar MCSE maksimum selalu ≤ 0,01?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain simulasi sekuensial adaptif.</p>
  <h4>Keterkaitan</h4><p>Mengantar perhitungan ukuran B penuh pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan daya simulasi dengan 4 angka di belakang koma padahal MCSE sebesar 0,02.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita memeriksa hasil hitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kasus kontekstual untuk membaca keluaran laporan, menguji kewajaran angka, dan menulis simpulan jujur.</p>

  <details>
  <summary><h3>A. Membaca keluaran laporan survei kepuasan pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca keluaran laporan survei kepuasan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak n, rata-rata, SD, dan nilai-p dari potongan keluaran perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Mengekstrak n, rata-rata, SD, dan nilai-p dari potongan keluaran perangkat lunak; Cocokkan apakah label grup dan selisih rata-rata (x̄_A − x̄_B) selaras dengan tanda statistik t; waspadai: Melewatkan angka n sehingga mengira selisih besar otomatis berasal dari sampel memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpretasi laporan statistik dimulai dari identifikasi satuan, populasi sasaran, ukuran sampel, dan metode uji (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan apakah label grup dan selisih rata-rata (x̄_A − x̄_B) selaras dengan tanda statistik t.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluaran melaporkan skor layanan 1–5: Cabang A (n=40, x̄=4,2, s=0,5) vs Cabang B (n=40, x̄=3,8, s=0,6), beda +0,4, t = 3,24, p = 0,002. Latihan: Tentukan cabang mana yang lebih tinggi beserta besar bedanya dalam satuan skala.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan keluaran deskriptif dan uji beda rata-rata.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan verifikasi Bab 10 ke konteks bisnis/sosial.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan angka n sehingga mengira selisih besar otomatis berasal dari sampel memadai.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran angka pada laporan media</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memeriksa kewajaran angka pada laporan media.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kejanggalan seperti persentase di atas 100% atau perbandingan rata-rata tanpa ragam.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi kejanggalan seperti persentase di atas 100% atau perbandingan rata-rata tanpa ragam; Cek total jumlah kategori, kemungkinan tumpang tindih jawaban ganda, serta pembulatan; waspadai: Menyalin tabel laporan pihak ketiga ke presentasi tanpa menjumlahkan kolom persen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kewajaran menangkap salah hitung cepat sebelum angka disebarluaskan (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek total jumlah kategori, kemungkinan tumpang tindih jawaban ganda, serta pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah brosur menyebut &#x27;60% puas, 35% netral, 18% tidak puas&#x27; (total 113%) tanpa keterangan responden boleh memilih lebih dari satu. Latihan: Ajukan 2 pertanyaan verifikasi kepada penyusun brosur tersebut.</p>
  <h4>Batas Cakupan</h4><p>Disajikan sebagai latihan literasi data dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penting saat membaca laporan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tabel laporan pihak ketiga ke presentasi tanpa menjumlahkan kolom persen.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan temuan secara berimbang</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan temuan secara berimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan signifikansi statistik (p-value) dari signifikansi praktis (besar efek).</p>
  <h4>Poin bahasan</h4><p>Membedakan signifikansi statistik (p-value) dari signifikansi praktis (besar efek); Selalu sertakan selang kepercayaan besar efek di samping pernyataan nilai-p; waspadai: Menyamakan kata &#x27;signifikan&#x27; dalam statistik dengan arti &#x27;penting atau besar&#x27; sehari-hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sampel sangat besar, selisih kecil yang tak bermakna secara praktis mudah menghasilkan p kurang dari 0,001 (Wasserman, 2004, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan selang kepercayaan besar efek di samping pernyataan nilai-p.</p>
  <h4>Contoh &amp; latihan</h4><p>Survei n = 10.000 menemukan beda waktu tunggu 0,8 detik (p = 0,003); secara statistik signifikan namun secara layanan tidak bermakna. Latihan: Tulis 2 kalimat kesimpulan berimbang untuk hasil tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kejelasan komunikasi temuan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pelajaran daya dan ukuran sampel Bab 3 &amp; Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata &#x27;signifikan&#x27; dalam statistik dengan arti &#x27;penting atau besar&#x27; sehari-hari.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa ulang keabsahan perbandingan antar-kelompok</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Memeriksa ulang keabsahan perbandingan antar-kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perbandingan memakai periode, definisi, dan pembagi (denominator) yang setara.</p>
  <h4>Poin bahasan</h4><p>Memastikan perbandingan memakai periode, definisi, dan pembagi (denominator) yang setara; Periksa apakah persentase dihitung pada kelompok pembanding yang tepat dan cek pecahan subkelompok; waspadai: Membandingkan angka mentah (jumlah kejadian) dua kota berpenduduk sangat berbeda tanpa membagi jumlah populasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan pembagi (base-rate fallacy) atau efek Simpson dapat membalik arah kesimpulan agregat (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah persentase dihitung pada kelompok pembanding yang tepat dan cek pecahan subkelompok.</p>
  <h4>Contoh &amp; latihan</h4><p>Tingkat kelulusan naik dari 70% ke 75%, tetapi jumlah peserta yang mengundurkan diri tidak lagi dimasukkan ke pembagi. Latihan: Jelaskan bagaimana perubahan definisi pembagi bisa menciptakan kenaikan semu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian kausal penuh.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian analisis data lapangan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka mentah (jumlah kejadian) dua kota berpenduduk sangat berbeda tanpa membagi jumlah populasi.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat keputusan audit laporan secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat keputusan audit laporan secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum status hasil pemeriksaan: diterima, diterima dengan catatan, atau perlu hitung ulang.</p>
  <h4>Poin bahasan</h4><p>Merangkum status hasil pemeriksaan: diterima, diterima dengan catatan, atau perlu hitung ulang; Format memo singkat: (1) klaim utama, (2) angka tercek, (3) celah/risiko, (4) rekomendasi; waspadai: Hanya menulis &#x27;salah&#x27; tanpa menjelaskan angka atau asumsi mana yang memicu masalah.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan audit yang jujur menyebut bagian mana yang sudah terverifikasi dan data apa yang masih perlu diminta (Wickham, 2014, hlm. 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format memo singkat: (1) klaim utama, (2) angka tercek, (3) celah/risiko, (4) rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memo contoh: &#x27;Beda 0,4 poin terkonfirmasi (t=3,24), namun perlu konfirmasi apakah data berasal dari responden acak atau sukarela.&#x27; Latihan: Tulis 1 paragraf memo audit untuk kasus brosur 113% di subbab B.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format catatan singkat internal.</p>
  <h4>Keterkaitan</h4><p>Menutup blok studi kasus sebelum optimasi B di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis &#x27;salah&#x27; tanpa menjelaskan angka atau asumsi mana yang memicu masalah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir kebutuhan ulangan simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menentukan jumlah ulangan simulasi B yang cukup agar galat Monte Carlo (MCSE) memenuhi target ketelitian.</p>

  <details>
  <summary><h3>A. Menentukan B dari target galat baku Monte Carlo (proporsi)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Menentukan B dari target galat baku Monte Carlo (proporsi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai rumus ukuran ulangan B untuk menaksir peluang empiris seperti daya uji atau α.</p>
  <h4>Poin bahasan</h4><p>Memakai rumus ukuran ulangan B untuk menaksir peluang empiris seperti daya uji atau α; Jika p belum diketahui, gunakan batas atas konservatif p = 0,50 sehingga B ≥ 0,25 / ε²; waspadai: Menggunakan B = 100 untuk membedakan dua metode yang selisih dayanya hanya 0,02.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk target galat maksimum ε pada peluang p, diperlukan B ≥ p(1−p)/ε² (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika p belum diketahui, gunakan batas atas konservatif p = 0,50 sehingga B ≥ 0,25 / ε².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target MCSE ε = 0,005 pada p̂ = 0,05, diperlukan B = (0,05×0,95)/0,005² = 1.900 ulangan; bila pakai kasus terburuk p = 0,50, butuh B = 10.000. Latihan: Hitung B untuk target ε = 0,01 dengan dugaan awal p = 0,80.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk ulangan i.i.d. sederhana.</p>
  <h4>Keterkaitan</h4><p>Memformalkan konsep MCSE yang diperkenalkan di Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan B = 100 untuk membedakan dua metode yang selisih dayanya hanya 0,02.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran rasio waktu hitung vs presisi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran rasio waktu hitung vs presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa memangkas MCSE separuhnya menuntut kenaikan B sebesar 4 kali lipat.</p>
  <h4>Poin bahasan</h4><p>Menyadari bahwa memangkas MCSE separuhnya menuntut kenaikan B sebesar 4 kali lipat; Ukur waktu eksekusi untuk B = 1.000 (pilot), lalu kalikan secara proporsional ke B target; waspadai: Menjalankan B raksasa tanpa menjalankan uji pilot kecil lebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena MCSE sebanding dengan 1/√B, menekan galat 10× lebih kecil membutuhkan 100× lebih banyak ulangan (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu eksekusi untuk B = 1.000 (pilot), lalu kalikan secara proporsional ke B target.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pilot B = 1.000 berjalan 0,4 detik, maka B = 10.000 memakan ~4 detik, sedangkan B = 1.000.000 sekitar 400 detik (6,7 menit). Latihan: Hitung perkiraan waktu B = 25.000 bila B = 1.000 selesai 1,2 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik reduksi ragam (antithetic/control variates) lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan efisiensi kerja di matriks alat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan B raksasa tanpa menjalankan uji pilot kecil lebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir B untuk rata-rata dan selang persentil</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menaksir B untuk rata-rata dan selang persentil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan simpangan baku pilot s_pilot guna menentukan B bagi besaran kontinu.</p>
  <h4>Poin bahasan</h4><p>Menggunakan simpangan baku pilot s_pilot guna menentukan B bagi besaran kontinu; Jalankan pilot B₀ = 500 untuk memperoleh s_pilot, lalu hitung ulang B target; waspadai: Mengasumsikan s_pilot akan selalu persis sama di seluruh skenario n.</p>
  <h4>Definisi &amp; notasi</h4><p>B ≥ (s_pilot / ε)² menjaga galat baku taksiran rata-rata simulasi tetap di bawah ε (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pilot B₀ = 500 untuk memperoleh s_pilot, lalu hitung ulang B target.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika s_pilot = 3,00 dan target ε = 0,05, maka B ≥ (3,00/0,05)² = 3.600 ulangan. Latihan: Tentukan B jika s_pilot = 1,50 dan target ε = 0,03.</p>
  <h4>Batas Cakupan</h4><p>Untuk persentil ekor (misal q_0,99), disarankan B lebih besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan B proporsi pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan s_pilot akan selalu persis sama di seluruh skenario n.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat keputusan pemilihan B dalam laporan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat keputusan pemilihan B dalam laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara eksplisit mengapa nilai B tertentu dipilih beserta MCSE yang dicapai.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan secara eksplisit mengapa nilai B tertentu dipilih beserta MCSE yang dicapai; Sertakan kalimat baku: &#x27;B = ... ulangan dipakai sehingga MCSE maksimum ≤ ...&#x27;; waspadai: Hanya menulis &#x27;simulasi dijalankan berkali-kali&#x27; tanpa menyebut angka B.</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi target MCSE membantu pembaca menilai apakah selisih antar-metode nyata atau sekadar derau simulasi (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan kalimat baku: &#x27;B = ... ulangan dipakai sehingga MCSE maksimum ≤ ...&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh laporan: &#x27;Menggunakan B = 4.000 ulangan menghasilkan MCSE daya uji ≤ 0,008.&#x27; Latihan: Tuliskan kalimat laporan serupa bila Anda memilih B = 2.500 untuk taksiran α = 0,05.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kebiasaan pelaporan teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis &#x27;simulasi dijalankan berkali-kali&#x27; tanpa menyebut angka B.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih B pada tiga skenario nyata</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan memilih B pada tiga skenario nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan B untuk estimasi α = 0,05, daya 0,80, dan persentil ekstrem.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kebutuhan B untuk estimasi α = 0,05, daya 0,80, dan persentil ekstrem; Untuk p = 0,01 dan target galat relatif 10% (ε = 0,001), hitung B = 0,01×0,99 / 0,001² = 9.900; waspadai: Memakai ε = 0,01 yang sama untuk mengestimasi p = 0,01 (galat relatif 100%!).</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang sangat kecil di ekor (misal p = 0,01) membutuhkan ketelitian absolut ε jauh lebih ketat agar galat relatif tidak besar (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk p = 0,01 dan target galat relatif 10% (ε = 0,001), hitung B = 0,01×0,99 / 0,001² = 9.900.</p>
  <h4>Contoh &amp; latihan</h4><p>Estimasi α = 0,05 (ε = 0,005) butuh B = 1.900; daya 0,80 (ε = 0,01) butuh B = 1.600; ekor 0,01 (ε = 0,001) butuh B = 9.900. Latihan: Mengapa peluang langka justru jauh lebih mahal untuk disimulasikan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas importance sampling.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penaksiran akurat pada perbandingan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai ε = 0,01 yang sama untuk mengestimasi p = 0,01 (galat relatif 100%!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kestabilan bertahap saat B dinaikkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa kestabilan bertahap saat B dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau kurva nilai taksiran terhadap B untuk memastikan sudah mendatar sebelum berhenti.</p>
  <h4>Poin bahasan</h4><p>Memantau kurva nilai taksiran terhadap B untuk memastikan sudah mendatar sebelum berhenti; Catat nilai taksiran di B = 100, 500, 1.000, 2.000, dan 4.000 lalu amati penyempitan fluktuasi; waspadai: Berhenti di titik B tertentu semata karena hasilnya kebetulan sesuai harapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik konvergensi (trace plot kumulatif) memperlihatkan apakah taksiran telah stabil di sekitar nilai asimtotiknya (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai taksiran di B = 100, 500, 1.000, 2.000, dan 4.000 lalu amati penyempitan fluktuasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila perubahan dari B = 2.000 ke 4.000 hanya 0,003 (di bawah target ε = 0,01), simulasi dapat dihentikan dengan aman. Latihan: Apa yang harus dilakukan jika nilai masih melompat 0,04 antara B = 2.000 dan 4.000?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnostik konvergensi i.i.d.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum aplikasi pengajaran di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di titik B tertentu semata karena hasilnya kebetulan sesuai harapan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Komputasi dan pengajaran statistika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memakai simulasi singkat dan peragaan visual untuk menjembatani konsep abstrak statistika di kelas maupun belajar mandiri.</p>

  <details>
  <summary><h3>A. Merancang peragaan interaktif sebaran sampel untuk pemula</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Merancang peragaan interaktif sebaran sampel untuk pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah konsep abstrak &#x27;semua sampel yang mungkin&#x27; menjadi animasi atau tumpukan titik nyata.</p>
  <h4>Poin bahasan</h4><p>Mengubah konsep abstrak &#x27;semua sampel yang mungkin&#x27; menjadi animasi atau tumpukan titik nyata; Mulai dari 10 bola/kartu bernomor, ambil sampel 3 buah berulang, lalu bangun histogram rata-ratanya bertahap; waspadai: Langsung menampilkan rumus densitas normal tanpa memperlihatkan asal histogram x̄.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan berbasis simulasi mempercepat pemahaman intuisi sebaran sampel dibanding rumus aljabar murni (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari 10 bola/kartu bernomor, ambil sampel 3 buah berulang, lalu bangun histogram rata-ratanya bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan populasi mini {2, 4, 6, 8} (μ = 5), mengambil sampel n = 2 dengan pengembalian membentuk 16 pasangan rata-rata tepat simetris antara 2 dan 8. Latihan: Daftar 16 pasangan tersebut dan hitung rata-rata dari seluruh 16 x̄.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada alat bantu belajar tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 2 &amp; Bab 6 ke praktik komunikasi edukatif.</p>
  <h4>Kesalahan umum</h4><p>Langsung menampilkan rumus densitas normal tanpa memperlihatkan asal histogram x̄.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa pemahaman siswa lewat prediksi sebelum simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa pemahaman siswa lewat prediksi sebelum simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai teknik prediksi–amati–jelaskan (POE) agar peserta aktif menguji intuisinya.</p>
  <h4>Poin bahasan</h4><p>Memakai teknik prediksi–amati–jelaskan (POE) agar peserta aktif menguji intuisinya; Tanyakan: &#x27;Jika n naik dari 10 ke 40, apakah histogram x̄ menyempit 4× atau 2×?&#x27; lalu jalankan simulasi; waspadai: Menampilkan layar simulasi cepat tanpa jeda diskusi prediksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Meminta peserta menebak perubahan kurva sebelum tombol simulasi dijalankan menyingkap miskonsepsi lebih cepat (Moore, McCabe, dan Craig, 2021, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: &#x27;Jika n naik dari 10 ke 40, apakah histogram x̄ menyempit 4× atau 2×?&#x27; lalu jalankan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mayoritas pemula menebak 4× lipat; melihat hasil SD turun dari 4,74 ke 2,37 langsung memperbaiki intuisi hukum akar-n. Latihan: Buat satu pertanyaan POE serupa untuk membedakan efek menaikkan B vs menaikkan n.</p>
  <h4>Batas Cakupan</h4><p>Berupa strategi pengajaran konseptual.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pelajaran ukuran sampel Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan layar simulasi cepat tanpa jeda diskusi prediksi.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan pelajaran utama tanpa terjebak kode</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan pelajaran utama tanpa terjebak kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga fokus diskusi pada makna angka dan penalaran statistik, bukan sintaks pemrograman.</p>
  <h4>Poin bahasan</h4><p>Menjaga fokus diskusi pada makna angka dan penalaran statistik, bukan sintaks pemrograman; Akhiri setiap peragaan dengan 1 kalimat aturan emas bebas istilah kode; waspadai: Menghabiskan seluruh waktu kelas memperbaiki salah ketik sintaks alih-alih membahas grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>Perangkat bantu berfungsi sebagai laboratorium konsep, bukan tujuan utama mata kuliah statistika dasar (Rizzo, 2019, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Akhiri setiap peragaan dengan 1 kalimat aturan emas bebas istilah kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Aturan emas contoh: &#x27;Nilai-p mengukur keanehan data bila tidak ada efek, bukan peluang hipotesis benar.&#x27; Latihan: Tulis 1 kalimat aturan emas untuk Hukum Bilangan Besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurikulum pemrograman Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan pelurusan miskonsepsi di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan seluruh waktu kelas memperbaiki salah ketik sintaks alih-alih membahas grafik.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat pertanyaan miskonsepsi yang sering muncul</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat pertanyaan miskonsepsi yang sering muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun bank kecil contoh tandingan visual untuk pertanyaan sulit berulang.</p>
  <h4>Poin bahasan</h4><p>Membangun bank kecil contoh tandingan visual untuk pertanyaan sulit berulang; Pasangkan 1 miskonsepsi umum dengan 1 skenario simulasi 5 baris yang langsung membantahnya; waspadai: Hanya mengulang definisi buku teks saat peserta masih bingung.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh tandingan konkret (misal distribusi Cauchy untuk CLT atau uji berganda untuk p-value) sangat efektif meluruskan salah kaprah (Wasserman, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan 1 miskonsepsi umum dengan 1 skenario simulasi 5 baris yang langsung membantahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Miskonsepsi: &#x27;Uji 20 kali pasti aman jika masing-masing α = 0,05.&#x27; Bukti simulasi: positif palsu melonjak ke 64%. Latihan: Susun satu contoh tandingan serupa untuk klaim &#x27;menambah B akan menaikkan daya uji&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan bahan ajar ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman pedagogis sebelum kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengulang definisi buku teks saat peserta masih bingung.</p>
  </details>

  <details>
  <summary><h3>E. Menguji ulang kemudahan pakai lembar peragaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Menguji ulang kemudahan pakai lembar peragaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tabel dan instruksi peragaan dapat dijalankan ulang dalam kurang dari 5 menit.</p>
  <h4>Poin bahasan</h4><p>Memastikan tabel dan instruksi peragaan dapat dijalankan ulang dalam kurang dari 5 menit; Sederhanakan input ke 3 tuas utama saja (n, σ atau p, dan B); waspadai: Memenuhi lembar peragaan dengan puluhan parameter teknis yang membingungkan pemula.</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario belajar efektif memakai parameter bilangan bulat mudah dihitung manual sebagai titik masuk (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan input ke 3 tuas utama saja (n, σ atau p, dan B).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah μ = 100, σ = 15, n = 25 memberi SD bulat tepat 3,00 sehingga mudah dicek di kepala. Latihan: Pilih satu kombinasi (μ, σ, n) baru yang menghasilkan SD tepat 2,00.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ergonomi peragaan kelas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum memasuki kajian kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memenuhi lembar peragaan dengan puluhan parameter teknis yang membingungkan pemula.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus simulasi program bantuan sosial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan alur komputasi statistika utuh untuk menyimulasikan kesalahan sasaran (inclusion error dan exclusion error) pada program bantuan sosial.</p>

  <details>
  <summary><h3>A. Membaca data dan mendefinisikan kesalahan sasaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data dan mendefinisikan kesalahan sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan indikator warga layak (miskin) vs penerima bantuan dalam tabel kontingensi 2×2.</p>
  <h4>Poin bahasan</h4><p>Merumuskan indikator warga layak (miskin) vs penerima bantuan dalam tabel kontingensi 2×2; Misal populasi N = 1.000 rumah tangga dengan 300 layak sejati (30%) dan kuota bantuan 300 paket; waspadai: Menghitung satu angka akurasi total (misal 88%) yang menutupi besarnya warga layak yang terlewat.</p>
  <h4>Definisi &amp; notasi</h4><p>Inclusion error adalah proporsi penerima yang sebenarnya tidak layak; exclusion error adalah proporsi warga layak yang tidak menerima bantuan (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Misal populasi N = 1.000 rumah tangga dengan 300 layak sejati (30%) dan kuota bantuan 300 paket.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 240 paket tepat sasaran, terdapat 60 paket salah sasaran (inclusion error = 60/300 = 20%) dan 60 warga layak terlewat (exclusion error = 60/300 = 20%). Latihan: Hitung inclusion dan exclusion error jika 210 paket tepat sasaran dari 300 penerima dan 350 warga layak.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif berbasis data simulasi, bukan audit resmi instansi tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penataan data Bab 9 dan literasi tabel Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu angka akurasi total (misal 88%) yang menutupi besarnya warga layak yang terlewat.</p>
  </details>

  <details>
  <summary><h3>B. Mensimulasikan ketidakpastian akibat galat pengukuran skor</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Mensimulasikan ketidakpastian akibat galat pengukuran skor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan derau acak ε ~ N(0, τ²) pada skor kesejahteraan untuk melihat dampak pada salah sasaran.</p>
  <h4>Poin bahasan</h4><p>Menambahkan derau acak ε ~ N(0, τ²) pada skor kesejahteraan untuk melihat dampak pada salah sasaran; Bangkitkan skor sejati Y, tambahkan galat ukur Y* = Y + ε, beri bantuan ke 300 skor terendah, lalu ulangi B = 1.000 kali; waspadai: Menganggap skor survei lapangan bebas dari galat pendataan atau salah lapor.</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Monte Carlo memetakan bagaimana besar galat pendataan τ menaikkan inclusion dan exclusion error secara serentak (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan skor sejati Y, tambahkan galat ukur Y* = Y + ε, beri bantuan ke 300 skor terendah, lalu ulangi B = 1.000 kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Y ~ N(50, 10²) dengan kuota 30% terbawah: saat τ = 2 (akurasi pendataan tinggi), exclusion error hanya ~5%; saat τ = 6 (pendataan bising), error melonjak ke ~16%–18%. Latihan: Jelaskan mengapa memperbaiki kualitas data di lapangan sering lebih efektif daripada sekadar menambah jumlah sampel.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model aditif normal sederhana untuk intuisi kebijakan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan teknik simulasi Bab 1 &amp; Bab 4 dalam kasus sosial.</p>
  <h4>Kesalahan umum</h4><p>Menganggap skor survei lapangan bebas dari galat pendataan atau salah lapor.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan dampak kebijakan dari rentang simulasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan dampak kebijakan dari rentang simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua skenario: menaikkan kuota bantuan vs menurunkan galat pendataan.</p>
  <h4>Poin bahasan</h4><p>Membandingkan dua skenario: menaikkan kuota bantuan vs menurunkan galat pendataan; Susun tabel perbandingan: Skenario | Inclusion Error | Exclusion Error | Anggaran Relatif; waspadai: Hanya melaporkan satu jenis error untuk membuat kebijakan tampak sukses.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi kebijakan berbasis simulasi menampilkan trade-off antar-indikator beserta interval 95% hasil ulangan (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan: Skenario | Inclusion Error | Exclusion Error | Anggaran Relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah kuota dari 30% ke 40% memangkas exclusion error turun tajam (misal dari 17% ke 6%), tetapi menaikkan inclusion error karena lebih banyak warga tak layak ikut menerima. Latihan: Tulis 2 kalimat menjelaskan trade-off antara inclusion dan exclusion error bagi pengambil keputusan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evaluasi ekonometrika quasi-eksperimental.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan pelaporan berimbang di Bab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan satu jenis error untuk membuat kebijakan tampak sukses.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas bebas jargon teknis</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan ringkas bebas jargon teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas hasil tabel 2×2 dan rentang simulasi menjadi ringkasan satu halaman yang mudah dipahami.</p>
  <h4>Poin bahasan</h4><p>Mengemas hasil tabel 2×2 dan rentang simulasi menjadi ringkasan satu halaman yang mudah dipahami; Ganti &#x27;exclusion error 0,17&#x27; dengan &#x27;sekitar 51 dari setiap 300 keluarga layak berisiko terlewat&#x27;; waspadai: Menyertakan kode simulasi panjang di halaman depan tanpa ringkasan eksekutif.</p>
  <h4>Definisi &amp; notasi</h4><p>Komunikasi statistik yang baik menerjemahkan angka MCSE dan error menjadi frekuensi alami per 1.000 rumah tangga (Moore, McCabe, dan Craig, 2021, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti &#x27;exclusion error 0,17&#x27; dengan &#x27;sekitar 51 dari setiap 300 keluarga layak berisiko terlewat&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan contoh: &#x27;Dari simulasi 1.000 skenario pendataan, perbaikan verifikasi menurunkan keluarga layak terlewat dari ~51 menjadi ~18 rumah tangga per 1.000 penduduk.&#x27; Latihan: Ubah angka inclusion error 0,22 (kuota 400 paket) ke dalam kalimat frekuensi alami.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterbacaan laporan bagi pembaca non-teknis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip komunikasi edukatif dari Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan kode simulasi panjang di halaman depan tanpa ringkasan eksekutif.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat asumsi dan keterbatasan model bantuan sosial</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat asumsi dan keterbatasan model bantuan sosial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan seed, parameter galat ukur, dan batasan asumsi distribusi skor.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan seed, parameter galat ukur, dan batasan asumsi distribusi skor; Buat blok penutup berisi 4 poin: asumsi distribusi, nilai τ yang diuji, nilai B &amp; seed, serta hal yang belum dimodelkan; waspadai: Menyajikan hasil simulasi dengan nada pasti seolah-olah mencerminkan angka persis di seluruh daerah.</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi asumsi mencegah pembaca menyamakan hasil simulasi laboratorium dengan angka audit lapangan aktual (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat blok penutup berisi 4 poin: asumsi distribusi, nilai τ yang diuji, nilai B &amp; seed, serta hal yang belum dimodelkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh batasan: &#x27;Model mengasumsikan galat pendataan acak seragam; belum memodelkan bias sistematis wilayah terpencil.&#x27; Latihan: Sebutkan 1 faktor nyata lain yang perlu ditambahkan agar simulasi lebih realistis.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada etika dan keterbukaan pelaporan model.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus terpadu sebelum bab pembanding akhir (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil simulasi dengan nada pasti seolah-olah mencerminkan angka persis di seluruh daerah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Membandingkan hasil simulasi dengan rumus</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan jalur analitik dan jalur simulasi Monte Carlo untuk menguji selisih absolut, selisih relatif, dan keandalan komputasi.</p>

  <details>
  <summary><h3>A. Menjalankan dua jalur hitung secara berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.1 — Menjalankan dua jalur hitung secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besaran target menggunakan rumus eksak dan simulasi independen secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Menghitung besaran target menggunakan rumus eksak dan simulasi independen secara terpisah; Susun dua kolom hasil sejajar: Jalur Rumus (eksak) dan Jalur Simulasi (θ̂_MC ± 1,96·MCSE); waspadai: Memakai hasil rumus sebagai input pembangkit sehingga kedua jalur tidak benar-benar independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi silang analitik-komputasi memastikan tidak ada kesalahan penurunan rumus maupun bug kode (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun dua kolom hasil sejajar: Jalur Rumus (eksak) dan Jalur Simulasi (θ̂_MC ± 1,96·MCSE).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X̄ dari N(100, 18²) dengan n = 36: jalur rumus memberi SD = 18/√36 = 3.000; jalur simulasi (B=4.000) memberi 3.014. Latihan: Tuliskan dua jalur hitung serupa untuk peluang melempar 2 dadu berjumlah 7.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada besaran yang memiliki rumus tertutup sebagai tolok ukur.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur verifikasi dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil rumus sebagai input pembangkit sehingga kedua jalur tidak benar-benar independen.</p>
  </details>

  <details>
  <summary><h3>B. Contoh satu kasus sebaran lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.2 — Contoh satu kasus sebaran lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi perbandingan penuh pada sebaran rata-rata dan peluang ekor ekstrem.</p>
  <h4>Poin bahasan</h4><p>Mengeksekusi perbandingan penuh pada sebaran rata-rata dan peluang ekor ekstrem; Bandingkan nilai pusat, SD, serta peluang ekor P(Z lebih dari 2) = 0,0228; waspadai: Hanya membandingkan nilai rata-rata dan mengabaikan akurasi di bagian ekor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada peluang ekor (misal P(X̄ lebih dari 106)), galat relatif simulasi lebih peka dibanding rata-rata pusat (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai pusat, SD, serta peluang ekor P(Z lebih dari 2) = 0,0228.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi B = 4.000 (n=36, μ=100, σ=18) memberi rata-rata 99.941 (teori 100,000) dan SD 3.014 (teori 3.000). Latihan: Hitung peluang teoritis P(X̄ lebih dari 106) pada skenario ini.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk perbandingan tunggal yang lengkap.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan daya di Bab 14.D pada statistik sebaran.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan nilai rata-rata dan mengabaikan akurasi di bagian ekor.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa selisih absolut dan selisih relatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.3 — Memeriksa selisih absolut dan selisih relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kedekatan dua jalur menggunakan galat absolut |θ̂_MC − θ| dan galat relatif.</p>
  <h4>Poin bahasan</h4><p>Mengukur kedekatan dua jalur menggunakan galat absolut |θ̂_MC − θ| dan galat relatif; Periksa apakah Δ lebih kecil dari 2·MCSE untuk memastikan selisih hanya akibat fluktuasi acak; waspadai: Menganggap galat absolut 0,01 selalu kecil padahal nilai teoritisnya hanya 0,005 (galat relatif 200%).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat absolut dinyatakan sebagai Δ = |θ̂_MC − θ|, sedangkan galat relatif = (|θ̂_MC − θ| / |θ|) × 100% (Rizzo, 2019, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah Δ lebih kecil dari 2·MCSE untuk memastikan selisih hanya akibat fluktuasi acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data subbab B: Δ_SD = |3.014 − 3.000| = 0.014, atau galat relatif 0.47%. Latihan: Hitung galat absolut dan relatif bila teori = 0,050 dan simulasi = 0,054.</p>
  <h4>Batas Cakupan</h4><p>Hindari pembagian dengan nol saat nilai teori tepat 0.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan pemeriksaan kewajaran yang dimulai sejak Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat absolut 0,01 selalu kecil padahal nilai teoritisnya hanya 0,005 (galat relatif 200%).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan keandalan simulasi untuk kasus tanpa rumus</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.4 — Menyimpulkan keandalan simulasi untuk kasus tanpa rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun keyakinan terukur bahwa metode simulasi siap digunakan saat rumus tertutup tidak tersedia.</p>
  <h4>Poin bahasan</h4><p>Membangun keyakinan terukur bahwa metode simulasi siap digunakan saat rumus tertutup tidak tersedia; Tandai status &#x27;andal&#x27; bila galat dalam batas 2·MCSE di pusat maupun di ekor; waspadai: Langsung mempercayai skenario rumit tanpa lebih dulu menguji versi sederhananya.</p>
  <h4>Definisi &amp; notasi</h4><p>Lolosnya uji dua jalur pada kasus sederhana memberi bukti empiris bahwa struktur kode valid sebelum diperluas (Givens dan Hoeting, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai status &#x27;andal&#x27; bila galat dalam batas 2·MCSE di pusat maupun di ekor.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah kode lolos validasi normal (selisih kurang dari 0,5%), struktur yang sama dapat dipakai untuk sebaran campuran miring yang tak punya rumus eksak. Latihan: Sebutkan 1 bagian kode yang masih harus diuji ulang saat mengganti distribusi asal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin kebenaran ekstrapolasi jauh di luar skenario uji.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak evaluasi metode komputasi Buku 36.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai skenario rumit tanpa lebih dulu menguji versi sederhananya.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat selisih terkecil dan target B optimal</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.5 — Mencatat selisih terkecil dan target B optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan ambang B saat galat relatif turun di bawah 1%.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan ambang B saat galat relatif turun di bawah 1%; Rekam tabel 3 kolom: B | θ̂_MC | galat relatif (%); waspadai: Memilih satu titik B yang kebetulan paling dekat teori lalu menyembunyikan fluktuasi titik lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva penurunan selisih terhadap B memverifikasi laju konvergensi O(B^(−1/2)) di lapangan (Wasserman, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam tabel 3 kolom: B | θ̂_MC | galat relatif (%).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = 200 galat relatif SD sering ~5%; pada B = 1.000 turun ke ~2%; pada B = 4.000 menyusut di bawah 1%. Latihan: Taksir kira-kira berapa B agar galat relatif turun separuh dari level B = 4.000.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dokumentasi akhir eksperimen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan B dari Bab 16 dalam konteks validasi akhir.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu titik B yang kebetulan paling dekat teori lalu menyembunyikan fluktuasi titik lainnya.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi penutup dan rujukan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Unit 19.6 — Verifikasi penutup dan rujukan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan daftar periksa kualitas seluruh analisis komputasi Buku 36.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan daftar periksa kualitas seluruh analisis komputasi Buku 36; Lakukan audit akhir 5 butir: seed tercatat, data rapi, uji unit lulus, MCSE dilaporkan, kesimpulan jujur; waspadai: Menyerahkan laporan akhir tanpa menyertakan nilai B, seed, atau catatan batasan model.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan komputasi statistika siap pakai selalu memuat tujuan, parameter, seed, B, MCSE, diagnostik asumsi, dan kesimpulan terukur (Efron dan Tibshirani, 1994, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit akhir 5 butir: seed tercatat, data rapi, uji unit lulus, MCSE dilaporkan, kesimpulan jujur.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kelima butir terpenuhi, tabel dan grafik simulasi dapat diuji ulang pihak ketiga tanpa keraguan. Latihan: Evaluasi satu laporan statistika Anda sebelumnya memakai 5 butir audit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 36; untuk simulasi model stokastik terapan lanjutan dapat dilanjutkan ke Matematika Terapan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 36 Komputasi Statistika sebagai penutup rumpun Statistika sebelum melanjutkan ke cabang Matematika berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan laporan akhir tanpa menyertakan nilai B, seed, atau catatan batasan model.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Efron, B., &amp; Tibshirani, R. J. (1994). <em>An Introduction to the Bootstrap</em>. Chapman &amp; Hall/CRC.</li>
<li>Givens, G. H., &amp; Hoeting, J. A. (2013). <em>Computational Statistics</em> (Ed. 2). Wiley.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Ed. 10). W. H. Freeman.</li>
<li>Rizzo, M. L. (2019). <em>Statistical Computing with R</em> (Ed. 2). CRC Press. https://www.routledge.com/Statistical-Computing-with-R-Second-Edition/Rizzo/p/book/9781466553323</li>
<li>Wasserman, L. (2004). <em>All of Statistics: A Concise Course in Statistical Inference</em>. Springer.</li>
<li>Wickham, H. (2014). Tidy Data. <em>Journal of Statistical Software</em>, 59(10), 1–23. https://www.jstatsoft.org/article/view/v059i10</li>
</ul>
