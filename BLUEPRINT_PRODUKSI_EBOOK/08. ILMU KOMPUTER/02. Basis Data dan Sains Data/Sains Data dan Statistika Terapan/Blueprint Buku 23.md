<h1>Probabilitas: Bayes dan Distribusi</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Sains Data dan Statistika Terapan</code> &rsaquo; <code>Blueprint Buku 23.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Probabilitas (teorema Bayes, distribusi: Normal, Binomial, Poisson, Eksponensial, Lognormal, Beta, Gamma; peluang bersyarat; nilai harapan); simulasi Monte Carlo; aplikasi (risiko, asuransi, AI). TIDAK membahas statistik detail (dibahas di Buku 18)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa ilmu komputer dan sains data, analis data, praktisi produk dan risiko, serta pembelajar mandiri yang memahami aljabar dasar dan Python elementer. Contoh API mengacu pada NumPy 1.26+/2.x dan SciPy scipy.stats stabil.</p>

<h2>Daftar Bab Buku 23</h2>

<details>
<summary><h2>Bab 1: Ruang Sampel, Aksioma Peluang, dan Penghitungan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun intuisi peluang dari ruang sampel hingga aksioma Kolmogorov, beserta kaidah pencacahan yang menjaga akurasi rasio kejadian.</p>

  <details>
  <summary><h3>A. Ruang sampel, kejadian, dan interpretasi peluang</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1A pada Bab 1 (Ruang Sampel, Aksioma Peluang, dan Penghitungan) adalah Ruang sampel, kejadian, dan interpretasi peluang.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1A, pembaca mampu membedakan interpretasi klasik, frekuensi relatif, dan subjektif (Bayesian) dalam memaknai angka peluang.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang sampel Omega, kejadian sebagai himpunan bagian A subset Omega, peluang frekuensi jangka panjang, dan peluang sebagai derajat keyakinan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A) berada pada selang tertutup [0, 1]; P(Omega) = 1; peluang komplemen P(A^c) = 1 - P(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan terlebih dahulu apa satu percobaan tunggalnya, tulis daftar hasil yang saling lepas dalam Omega, baru petakan kejadian A yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pelemparan dua dadu adil, |Omega| = 36. Kejadian jumlah mata dadu sama dengan 7 berisi 6 pasangan ((1,6) hingga (6,1)), sehingga P(jumlah=7) = 6/36 = 1/6 ≈ 0,1667. Latihan: Tentukan peluang jumlah mata dadu minimal 10 pada pelemparan dua dadu adil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ukuran Lebesgue dan aljabar sigma lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi peluang bersyarat (Bab 2) dan pembaruan Bayes (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua hasil pada ruang sampel selalu sama peluangnya padahal kasus dunia nyata sering berbobot tak seragam.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Aksioma Kolmogorov dan aturan penjumlahan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1B pada Bab 1 (Ruang Sampel, Aksioma Peluang, dan Penghitungan) adalah Aksioma Kolmogorov dan aturan penjumlahan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1B, pembaca mampu menurunkan sifat dasar gabungan dan irisan kejadian langsung dari tiga aksioma peluang.</p>

  <h4>Poin bahasan</h4>
  <p>Non-negativitas, normalisasi, aditivitas terhitung untuk kejadian saling lepas, serta prinsip inklusi-eksklusi untuk kejadian bertumpuk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A union B) = P(A) + P(B) - P(A intersect B). Jika A dan B saling lepas, P(A intersect B) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menjumlahkan dua peluang, periksa apakah keduanya mungkin terjadi bersamaan; kurangkan irisan jika ada tumpang tindih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sebuah portofolio nasabah, P(punya kartu kredit) = 0,40, P(punya KPR) = 0,25, dan P(punya keduanya) = 0,10. Maka P(punya minimal salah satu) = 0,40 + 0,25 - 0,10 = 0,55. Latihan: Mengapa klaim peluang gabungan 0,40 + 0,70 = 1,10 mustahil tanpa mengurangkan irisan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian kontinuitas ukuran peluang secara teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung dalam hukum peluang total pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan peluang dua kejadian yang tidak saling lepas lalu mendapatkan angka lebih dari 1.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Kaidah perkalian, permutasi, dan kombinasi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1C pada Bab 1 (Ruang Sampel, Aksioma Peluang, dan Penghitungan) adalah Kaidah perkalian, permutasi, dan kombinasi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1C, pembaca mampu menghitung ukuran ruang sampel diskrit secara benar baik ketika urutan diperhatikan maupun diabaikan.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip perkalian, faktorial n!, permutasi P(n, k), dan kombinasi C(n, k) untuk pemilihan tanpa pengembalian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C(n, k) = n! / (k!(n-k)!); P(n, k) = n! / (n-k)!.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal berurutan: apakah elemen boleh berulang, dan apakah urutan pemilihan mengubah hasil (permutasi vs kombinasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 3 petugas jaga dari 10 analis tanpa membedakan posisi memakai C(10, 3) = 120 cara; jika ada jabatan ketua, wakil, dan pencatat, gunakan P(10, 3) = 720 cara. Latihan: Berapa banyak pasangan server berbeda yang dapat dipilih dari 8 server?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi gamma atau permutasi Stirling lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bantu penghitungan probabilitas Binomial dan Hipergeometrik pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus permutasi ketika urutan tidak relevan sehingga membesar-besarkan penyebut ruang sampel sebesar k! kali.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Penghitungan ganda (overcounting) dan prinsip komplemen</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1D pada Bab 1 (Ruang Sampel, Aksioma Peluang, dan Penghitungan) adalah Penghitungan ganda (overcounting) dan prinsip komplemen.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1D, pembaca mampu menyederhanakan perhitungan peluang 'setidaknya satu' menggunakan komplemen 'tidak satu pun'.</p>

  <h4>Poin bahasan</h4>
  <p>Strategi P(minimal 1 sukses) = 1 - P(0 sukses), serta pengoreksian overcounting dengan membagi faktor simetri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n percobaan independen dengan peluang gagal q tiap percobaan, P(minimal 1 sukses) = 1 - q^n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali soal memuat frasa 'paling sedikit satu' atau 'minimal satu kejadian terjadi', hitung peluang kebalikannya lebih dulu lalu kurangkan dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika peluang satu node server gagal dalam setahun adalah 0,05 secara independen, peluang minimal 1 dari 4 node gagal adalah 1 - (0,95)^4 = 1 - 0,8145 = 0,1855 (18,55%). Latihan: Berapa jumlah percobaan minimal agar peluang minimal 1 sukses melebihi 50% bila p = 0,10?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi Bonferroni tingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering muncul pada analisis reliabilitas sistem dan risiko asuransi (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjumlahkan 0,05 x 4 = 0,20 yang mengabaikan irisan kegagalan ganda antar node.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>E. Simulasi Monte Carlo sederhana dengan Python</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1E pada Bab 1 (Ruang Sampel, Aksioma Peluang, dan Penghitungan) adalah Simulasi Monte Carlo sederhana dengan Python.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1E, pembaca mampu memverifikasi perhitungan peluang analitik lewat ribuan percobaan acak menggunakan NumPy.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum bilangan besar secara intuitif, np.random.default_rng(), proporsi kejadian sukses, dan galat Monte Carlo ~ 1/sqrt(N).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi peluang simulasi p_hat = (jumlah percobaan memenuhi syarat) / N_simulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan seed tetap, bangkitkan N &gt;= 50.000 sampel bervektor, hitung mean boolean mask, dan bandingkan hasilnya dengan rumus analitik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mensimulasikan masalah ulang tahun untuk 23 orang sebanyak 100.000 kali menghasilkan proporsi kecocokan sekitar 0,507, sesuai nilai eksak 50,73%. Latihan: Jelaskan berapa kali lebih banyak simulasi yang dibutuhkan agar galat Monte Carlo menyusut menjadi separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode MCMC lanjutan (Metropolis-Hastings) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh bab sebagai pemeriksa kewarasan rumus (sanity check).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya 100 simulasi lalu menyimpulkan rumus analitik keliru karena selisih 5% akibat derau sampel.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Peluang Bersyarat dan Independensi Kejadian</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana informasi baru menyusutkan ruang sampel, membedakan independensi dari saling lepas, dan membongkar jebakan logika invers.</p>

  <details>
  <summary><h3>A. Definisi peluang bersyarat dan penyusutan ruang sampel</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2A pada Bab 2 (Peluang Bersyarat dan Independensi Kejadian) adalah Definisi peluang bersyarat dan penyusutan ruang sampel.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2A, pembaca mampu menghitung peluang terjadinya A setelah diketahui informasi bahwa kejadian B telah terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi P(A | B), peran B sebagai ruang sampel baru, dan syarat P(B) &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A | B) = P(A intersect B) / P(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua angka eksplisit terlebih dahulu: peluang irisan A dan B serta peluang syarat B, lalu lakukan pembagian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000 transaksi, 200 adalah transaksi baru (B) dan 24 di antaranya terindikasi penipuan (A intersect B). Maka P(penipuan | transaksi baru) = 24 / 200 = 0,12 (12%). Latihan: Jika ada total 40 penipuan dari 1.000 transaksi, hitung P(transaksi baru | penipuan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kondisionalitas terhadap kejadian berpeluang nol secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pembuka langsung menuju Teorema Bayes di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar P(A | B) dengan P(B | A) meskipun penyebutnya sangat berbeda ukuran.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Aturan perkalian dan rantai peluang bersyarat</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2B pada Bab 2 (Peluang Bersyarat dan Independensi Kejadian) adalah Aturan perkalian dan rantai peluang bersyarat.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2B, pembaca mampu menghitung peluang serangkaian kejadian berurutan yang saling memengaruhi satu sama lain.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan perkalian P(A intersect B) = P(A | B) P(B) dan generalisasi aturan rantai (chain rule) untuk n kejadian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A_1, A_2, A_3) = P(A_1) P(A_2 | A_1) P(A_3 | A_1, A_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan diagram pohon keputusan ketika percobaan terdiri dari 2–3 tahap berurutan dan kalikan peluang sepanjang tiap cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kotak berisi 6 bola baik dan 4 cacat. Peluang mengambil 2 bola baik berturut-turut tanpa pengembalian adalah (6/10) x (5/9) = 30/90 = 1/3 ≈ 0,3333. Latihan: Hitung peluang keduanya cacat tanpa pengembalian.</p>

  <h4>Batas Cakupan</h4>
  <p>Rantai Markov berdurasi panjang dibahas terpisah pada mata kuliah proses stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung likelihood urutan kejadian dan risiko kegagalan beruntun.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan peluang marginal begitu saja pada pengambilan tanpa pengembalian.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Independensi dua dan banyak kejadian</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2C pada Bab 2 (Peluang Bersyarat dan Independensi Kejadian) adalah Independensi dua dan banyak kejadian.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2C, pembaca mampu menguji secara matematis apakah terjadinya satu kejadian memengaruhi peluang kejadian lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi P(A intersect B) = P(A)P(B), ekuivalensi P(A | B) = P(A), serta beda independensi berpasangan vs saling independen (mutually independent).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kejadian A, B, C saling independen hanya jika seluruh syarat berpasangan dan P(A intersect B intersect C) = P(A)P(B)P(C) terpenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah informasi B mengubah prediksi Anda terhadap A; jika tidak, uji kesamaan numerik P(A intersect B) terhadap P(A)P(B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam pelemparan dua koin adil, kejadian A (koin 1 angka), B (koin 2 angka), dan C (kedua koin sama) independen berpasangan (tiap irisan 1/4 = 1/2 x 1/2), tetapi tidak saling independen karena P(A intersect B intersect C) = 1/4 ≠ 1/8. Latihan: Mengapa asumsi independensi gagal saat menilai risiko gagal bayar KPR pada masa resesi?</p>

  <h4>Batas Cakupan</h4>
  <p>Independensi bersyarat antar variabel acak grafis dibahas ringkas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi asumsi inti model Naive Bayes (Bab 16) dan distribusi Binomial (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kejadian yang saling lepas pasti independen (padahal dua kejadian berpeluang positif yang saling lepas justru sangat bergantung).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Hukum peluang total dan strategi pengkondisian</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2D pada Bab 2 (Peluang Bersyarat dan Independensi Kejadian) adalah Hukum peluang total dan strategi pengkondisian.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2D, pembaca mampu menghitung peluang keseluruhan suatu kejadian dengan memecahnya menurut partisi skenario yang saling lepas.</p>

  <h4>Poin bahasan</h4>
  <p>Partisi B_1, ..., B_k yang saling lepas dan mencakup seluruh Omega; penjumlahan berbobot peluang bersyarat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A) = sum_{i=1}^k P(A | B_i) P(B_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih partisi B_i yang membuat peluang P(A | B_i) mudah dihitung, kalikan masing-masing dengan bobot P(B_i), lalu jumlahkan seluruh suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik memiliki 2 mesin: Mesin 1 memasok 60% produksi (tingkat cacat 2%) dan Mesin 2 memasok 40% (cacat 5%). Total peluang produk cacat = (0,60 x 0,02) + (0,40 x 0,05) = 0,012 + 0,020 = 0,032 (3,2%). Latihan: Hitung ulang jika porsi Mesin 2 naik menjadi 70%.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk integral kontinu dibahas secara ringkas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyusun penyebut (evidence) wajib pada rumus Teorema Bayes di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah bobot P(B_i) berjumlah tepat 1,0 sebelum menjumlahkan.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>E. Jebakan umum: prosecutor's fallacy dan base-rate neglect</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2E pada Bab 2 (Peluang Bersyarat dan Independensi Kejadian) adalah Jebakan umum: prosecutor's fallacy dan base-rate neglect.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2E, pembaca mampu mengenali kesalahan penalaran ketika manusia mengabaikan peluang awal atau menukar arah probabilitas.</p>

  <h4>Poin bahasan</h4>
  <p>Confusing P(data | hipotesis) dengan P(hipotesis | data), bias tingkat dasar (base-rate neglect), dan pembacaan pohon frekuensi alami.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun P(tes positif | sakit) = 99%, jika prevalensi penyakit P(sakit) sangat kecil (mis. 0,1%), nilai P(sakit | tes positif) bisa tetap di bawah 10%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan persen menjadi jumlah orang konkret (mis. dari 10.000 orang) dalam tabel 2x2 untuk membongkar intuisi yang meleset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 10.000 orang dengan prevalensi 0,1% (10 sakit, 9.990 sehat), tes berkeakuratan 99% memberi ~10 positif benar dan ~100 positif palsu. Maka peluang benar-benar sakit bila tes positif hanya 10/110 ≈ 9,1%. Latihan: Hitung berapa persen positif palsu jika prevalensi naik menjadi 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kajian psikologi kognitif heuristik secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi kuat sebelum perhitungan formal Teorema Bayes pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sensitivitas alat deteksi 99% berarti peluang pengguna positif benar-benar bermasalah juga 99%.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Teorema Bayes dan Pembaruan Keyakinan</h2></summary>

<p><strong>Catatan:</strong> Bab inti buku ini membedah cara memperbarui peluang secara matematis saat bukti baru masuk, baik menggunakan rumus analitik, odds ratio, maupun pendekatan tabel grid Python.</p>

  <details>
  <summary><h3>A. Anatomi Teorema Bayes: prior, likelihood, evidence, dan posterior</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3A pada Bab 3 (Teorema Bayes dan Pembaruan Keyakinan) adalah Anatomi Teorema Bayes: prior, likelihood, evidence, dan posterior.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3A, pembaca mampu memahami peran masing-masing komponen rumus Bayes dan bagaimana data memperbarui keyakinan awal.</p>

  <h4>Poin bahasan</h4>
  <p>Prior P(H), likelihood P(D | H), bukti marginal P(D), dan posterior P(H | D).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(H | D) = [P(D | H) x P(H)] / P(D), dengan P(D) dihitung lewat hukum peluang total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keempat komponen dalam tabel terpisah: hipotesis, prior, likelihood, perkalian (unnormalized posterior), lalu bagi masing-masing dengan jumlah kolom perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari kasus pabrik Bab 2 (Mesin 1: 60%, cacat 2%; Mesin 2: 40%, cacat 5%), bila satu produk ditemukan cacat, peluang ia berasal dari Mesin 2 adalah 0,020 / (0,012 + 0,020) = 0,020 / 0,032 = 0,625 (62,5%). Latihan: Hitung peluang produk cacat berasal dari Mesin 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi Bayesian hierarkis multi-level.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin konseptual utama pembaruan berurutan dan klasifikasi Naive Bayes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan prior dengan P(H | D) secara terbalik atau lupa menormalisasi penyebut.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>B. Bentuk odds (peluang berbanding) dan Bayes factor</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3B pada Bab 3 (Teorema Bayes dan Pembaruan Keyakinan) adalah Bentuk odds (peluang berbanding) dan Bayes factor.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3B, pembaca mampu menyederhanakan pembaruan Bayes menjadi perkalian langsung antara prior odds dan rasio likelihood.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi peluang ke odds O = p/(1-p), Bayes factor BF = P(D|H1)/P(D|H0), dan interpretasi kekuatan bukti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Posterior odds = Prior odds x Bayes factor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah prior ke rasio odds, kalikan dengan Bayes factor dari bukti baru, lalu konversi balik ke probabilitas p = O / (1 + O).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prior peluang penyakit 1:99 (odds 0,0101). Jika tes memiliki sensitivitas 90% dan false positive rate 5%, BF = 0,90/0,05 = 18. Posterior odds = 0,0101 x 18 = 0,1818, setara peluang 0,1818/1,1818 ≈ 15,4%. Latihan: Hitung posterior bila BF = 5 dan prior peluang 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skala ambang Jeffreys secara kaku tanpa konteks keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas cara menggabungkan beberapa tes diagnostik berturut-turut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan probabilitas langsung dengan Bayes factor tanpa mengubahnya ke odds terlebih dahulu.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>C. Pembaruan Bayesian berurutan (sequential updating)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3C pada Bab 3 (Teorema Bayes dan Pembaruan Keyakinan) adalah Pembaruan Bayesian berurutan (sequential updating).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3C, pembaca mampu menerapkan hasil posterior hari ini sebagai prior esok hari ketika bukti baru tiba bertahap.</p>

  <h4>Poin bahasan</h4>
  <p>Invariansi urutan bukti independen bersyarat, pembaruan sekaligus vs bertahap, dan kestabilan keyakinan saat data bertambah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(H | D1, D2) proporsional terhadap P(H) x P(D1 | H) x P(D2 | H) bila D1 dan D2 independen bersyarat terhadap H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan satu langkah pembaruan menggunakan tabel Bayes, lalu salin kolom posterior langsung menjadi kolom prior untuk pengamatan berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah koin diduga curang (P(gambar)=0,8) atau adil (0,5) dengan prior sama 50%. Setelah 1 lemparan muncul gambar, posterior koin curang naik menjadi 0,8/1,3 ≈ 61,5%; setelah gambar ke-2, naik lagi menjadi (0,615*0,8)/(0,615*0,8+0,385*0,5) ≈ 71,9%. Latihan: Berapa posterior jika lemparan ke-3 muncul angka?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter partikel pada aliran data real-time kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis A/B Bayesian dan pembaruan skor risiko asuransi di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ulang prior awal pada setiap langkah atau menggandakan bukti yang sama dua kali.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>D. Tabel Bayes (Grid Approximation) di pandas dan NumPy</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3D pada Bab 3 (Teorema Bayes dan Pembaruan Keyakinan) adalah Tabel Bayes (Grid Approximation) di pandas dan NumPy.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3D, pembaca mampu menyelesaikan masalah Bayes dengan banyak hipotesis atau parameter kontinu melalui diskritisasi grid.</p>

  <h4>Poin bahasan</h4>
  <p>Pembentukan grid nilai parameter, perhitungan vektor prior * likelihood, normalisasi dengan sum(), dan visualisasi kurva posterior.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Posterior_grid[i] = (prior[i] * likelihood[i]) / sum(prior * likelihood).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat array parameter dengan np.linspace(), hitung fungsi likelihood dengan scipy.stats atau rumus vektor, lalu normalisasi hasilnya agar berjumlah 1,0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memperkirakan tingkat konversi toko p pada grid 101 titik [0,00 .. 1,00] dengan prior seragam dan data 7 transaksi dari 20 pengunjung langsung menghasilkan puncak posterior tepat di p = 0,35. Latihan: Mengapa grid approximation tetap praktis untuk 1–2 parameter tetapi gagal pada 10 parameter?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma MCMC (PyMC/Stan) untuk ruang berdimensi tinggi berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara konkret konsep Bayes dengan keterampilan pandas dan NumPy.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi array hasil perkalian dengan jumlah totalnya sehingga tidak bisa dibaca sebagai probabilitas.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Studi kasus diagnostik medis dan deteksi spam/fraud</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3E pada Bab 3 (Teorema Bayes dan Pembaruan Keyakinan) adalah Studi kasus diagnostik medis dan deteksi spam/fraud.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3E, pembaca mampu membandingkan trade-off antara false positive dan false negative pada sistem klasifikasi berbasis Bayes.</p>

  <h4>Poin bahasan</h4>
  <p>Sensitivitas (TPR), spesifisitas (TNR), Positive Predictive Value (PPV), Negative Predictive Value (NPV), dan biaya asimetris kesalahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PPV = (TPR x prev) / [TPR x prev + (1 - TNR)(1 - prev)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PPV dan NPV secara terpisah lalu sandarkan ambang keputusan pada rasio biaya kesalahan (mis. memblokir transaksi sah vs meloloskan fraud).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Filter spam mendeteksi 95% spam (TPR=0,95) dan salah menandai 1% email sah (FPR=0,01). Jika 20% email masuk adalah spam, peluang email yang masuk folder spam benar-benar spam adalah (0,95*0,20)/(0,95*0,20+0,01*0,80) = 0,19/0,198 ≈ 95,96%. Latihan: Hitung PPV jika proporsi spam turun menjadi 2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik evaluasi kurva ROC-AUC lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan intuisi frekuensi alami dari Subbab 2E ke dalam metrik PPV/NPV serta keputusan biaya asimetris sebelum masuk ke variabel acak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas model deteksi fraud langka hanya dari akurasi keseluruhan 99%.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Variabel Acak Diskrit, PMF, dan CDF</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bahasa formal untuk memetakan hasil eksperimen acak ke bilangan nyata melalui fungsi massa peluang dan distribusi kumulatif.</p>

  <details>
  <summary><h3>A. Variabel acak: pemetaan hasil percobaan ke bilangan nyata</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4A pada Bab 4 (Variabel Acak Diskrit, PMF, dan CDF) adalah Variabel acak: pemetaan hasil percobaan ke bilangan nyata.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4A, pembaca mampu membedakan huruf besar X (variabel acak) dari huruf kecil x (nilai realisasi konkret).</p>

  <h4>Poin bahasan</h4>
  <p>Support variabel acak, variabel diskrit vs kontinu, dan bagaimana satu ruang sampel bisa melahirkan beberapa variabel acak berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X : Omega -&gt; R; kejadian {X = x} adalah himpunan semua hasil omega dengan X(omega) = x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan secara eksplisit arti bisnis variabel X, satuannya (mis. rupiah, jumlah klaim), dan daftar nilai yang mungkin diambil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat melempar 3 koin, X = 'jumlah sisi angka' adalah variabel acak diskrit dengan support {0, 1, 2, 3}. Nilai X = 2 terjadi pada 3 hasil sehingga P(X = 2) = 3/8 = 0,375. Latihan: Tentukan support variabel acak Y = jumlah klaim asuransi satu kendaraan dalam setahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang probabilitas terukur abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat teknis memahami distribusi khusus pada Bab 5–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis notasi P(x) alih-alih P(X = x) sehingga mengaburkan batas antara fungsi dan nilai realisasi.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Fungsi massa peluang (PMF) dan validasinya</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4B pada Bab 4 (Variabel Acak Diskrit, PMF, dan CDF) adalah Fungsi massa peluang (PMF) dan validasinya.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4B, pembaca mampu menyusun, memvalidasi, dan memvisualisasikan distribusi peluang variabel acak diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi p_X(x) = P(X = x), dua syarat sah PMF (non-negatif dan berjumlah 1), serta plot batang (bar/stem).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua x dalam support, p_X(x) &gt;= 0 dan sum_x p_X(x) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat merancang PMF empiris atau teoretis di Python, selalu jalankan asersi np.all(pmf &gt;= 0) and np.isclose(pmf.sum(), 1.0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Distribusi jumlah barang dibeli per transaksi: p(1)=0,50, p(2)=0,30, p(3)=0,15, p(4)=0,05. Jumlahnya 1,00 dan seluruh nilai non-negatif sehingga sah. Latihan: Berapa nilai k agar fungsi p(x) = k*x untuk x = {1, 2, 3, 4} menjadi PMF sah?</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi gabungan dua variabel acak dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi representasi utama pada perhitungan nilai harapan di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai histogram kontinu bertumpuk untuk variabel integer kecil alih-alih diagram batang terpisah.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>C. Fungsi distribusi kumulatif (CDF) dan sifat tangga</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4C pada Bab 4 (Variabel Acak Diskrit, PMF, dan CDF) adalah Fungsi distribusi kumulatif (CDF) dan sifat tangga.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4C, pembaca mampu menghitung peluang rentang P(a &lt; X &lt;= b) secara cepat menggunakan CDF diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi F_X(x) = P(X &lt;= x), sifat tak-menurun, batas 0 di -takhingga dan 1 di +takhingga, serta lompatan sebesar p_X(x).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a &lt; X &lt;= b) = F_X(b) - F_X(a); untuk diskrit, P(X &gt;= k) = 1 - F_X(k - 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan ketat tanda &lt;= vs &lt; pada variabel diskrit karena nilai di titik batas memiliki peluang positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari contoh jumlah barang (p(1)=0,50, p(2)=0,30, p(3)=0,15, p(4)=0,05), nilai F(2) = 0,80 sehingga peluang membeli minimal 3 barang adalah P(X &gt;= 3) = 1 - F(2) = 0,20. Latihan: Hitung F(1), F(2), F(3), dan F(4), lalu tentukan P(1 &lt; X &lt;= 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi kesintasan (survival) kontinu dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna di scipy.stats lewat metode .cdf() dan .sf() (survival function).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis P(X &gt;= 3) = 1 - F(3) pada variabel diskrit sehingga membuang peluang titik X = 3.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>D. Fungsi kuantil dan titik persentil (PPF)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4D pada Bab 4 (Variabel Acak Diskrit, PMF, dan CDF) adalah Fungsi kuantil dan titik persentil (PPF).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4D, pembaca mampu mencari nilai ambang x terkecil sehingga peluang kumulatif mencapai target tertentu seperti 95%.</p>

  <h4>Poin bahasan</h4>
  <p>Invers CDF umum (percent point function), penerapan pada batas stok pengaman dan kuota kapasitas, serta .ppf() di SciPy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Q(q) = inf {x : F_X(x) &gt;= q}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dist.ppf(0.95) di scipy.stats untuk mencari kapasitas minimum yang melayani setidaknya 95% permintaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari distribusi barang di atas, untuk memenuhi minimal 80% transaksi tanpa paket tambahan, kita butuh kapasitas 2 barang karena F(1)=0,50 &lt; 0,80 dan F(2)=0,80 &gt;= 0,80. Latihan: Tentukan nilai kuantil ke-90 pada distribusi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Perkiraan kuantil sampel dari data dibahas di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung Value at Risk (VaR) pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara .cdf(x) (memasukkan nilai x, keluar peluang) dan .ppf(q) (memasukkan peluang q, keluar nilai x).</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Transformasi sederhana variabel acak diskrit</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4E pada Bab 4 (Variabel Acak Diskrit, PMF, dan CDF) adalah Transformasi sederhana variabel acak diskrit.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4E, pembaca mampu menentukan distribusi baru Y = g(X) seperti pendapatan bersih setelah dikurangi biaya tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan support baru, penggabungan probabilitas bila dua nilai x berbeda menghasilkan nilai y yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_Y(y) = sum_{x : g(x) = y} p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel tiga kolom (x, p(x), y = g(x)), lalu kelompokkan dan jumlahkan kolom p(x) menurut nilai y yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika X dalam {-1, 0, 1} dengan peluang sama (1/3), maka Y = X^2 hanya mengambil {0, 1} dengan P(Y=0)=1/3 dan P(Y=1)=2/3. Latihan: Tentukan PMF Y = 10*X - 5 jika P(X=1)=0,6 dan P(X=2)=0,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi kontinu dengan metode Jacobian berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan menuju Hukum Statistikawan Tak Sadar (LOTUS) di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan transformasi kuadrat tetap menyisakan tiga nilai peluang masing-masing 1/3.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Distribusi Diskrit Utama: Bernoulli, Binomial, dan Hipergeometrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah distribusi diskrit untuk menghitung kejadian sukses-gagal, lengkap dengan syarat asumsi dan implementasi SciPy.</p>

  <details>
  <summary><h3>A. Distribusi Bernoulli dan indikator kejadian</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5A pada Bab 5 (Distribusi Diskrit Utama: Bernoulli, Binomial, dan Hipergeometrik) adalah Distribusi Bernoulli dan indikator kejadian.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5A, pembaca mampu memodelkan satu percobaan biner (ya/tidak, klik/tidak klik, gagal bayar/lancar).</p>

  <h4>Poin bahasan</h4>
  <p>Parameter p, PMF p^x (1-p)^{1-x}, mean p, variansi p(1-p), serta peran variabel indikator I_A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[I_A] = P(A) = p; Var(I_A) = p(1-p), mencapai nilai maksimum saat p = 0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan variabel indikator untuk memodelkan status satu transaksi atau satu pengguna sebelum menjumlahkannya menjadi hitungan total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tautan memiliki peluang klik p = 0,04. Mean indikator klik = 0,04 dan variansi = 0,04 x 0,96 = 0,0384 (std ≈ 0,196). Latihan: Buktikan pada nilai p berapa variansi Bernoulli mencapai angka 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model regresi logistik (dibahas di Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi atom penyusun distribusi Binomial dan Geometrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa variansi Bernoulli paling besar pada peluang 50/50, bukan saat p mendekati 1.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Distribusi Binomial: syarat asumsi dan perhitungan eksak</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5B pada Bab 5 (Distribusi Diskrit Utama: Bernoulli, Binomial, dan Hipergeometrik) adalah Distribusi Binomial: syarat asumsi dan perhitungan eksak.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5B, pembaca mampu menghitung peluang memperoleh tepat k sukses dari n percobaan independen berpeluang tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Empat syarat BINS (Binary, Independent, Fixed n, Same p), rumus PMF, dan scipy.stats.binom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = C(n, k) p^k (1-p)^{n-k}; E[X] = np; Var(X) = np(1-p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keempat syarat BINS sebelum memakai binom.pmf(k, n, p) atau binom.cdf(k, n, p); bila pengambilan tanpa pengembalian dari populasi kecil, pindah ke hipergeometrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari n = 10 email penawaran dengan peluang respons independen p = 0,20, peluang tepat 3 orang merespons adalah C(10,3)(0,2)^3(0,8)^7 ≈ 0,2013 (20,13%). Latihan: Hitung mean dan simpangan baku jumlah respons bila n = 400 dan p = 0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Inferensi selang kepercayaan proporsi Binomial dibahas di Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi uji A/B konversi (Buku 21) dan pemodelan konjugat Beta-Binomial (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Binomial pada data pengunjung yang sama berulang kali atau ketika peluang klik berubah drastis antar hari.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>C. Distribusi Hipergeometrik untuk sampling tanpa pengembalian</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5C pada Bab 5 (Distribusi Diskrit Utama: Bernoulli, Binomial, dan Hipergeometrik) adalah Distribusi Hipergeometrik untuk sampling tanpa pengembalian.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5C, pembaca mampu memodelkan jumlah sukses ketika sampel diambil tanpa pengembalian dari populasi terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter populasi N, jumlah sukses K, ukuran sampel n; kapan pendekatan Binomial masih sah (n &lt;= 0,05 N).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = [C(K, k) C(N-K, n-k)] / C(N, n); variansi memiliki faktor koreksi populasi terbatas (N-n)/(N-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan scipy.stats.hypergeom.pmf(k, M=N, n=K, N=n) saat ukuran sampel melebihi 5% dari total populasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gudang memiliki N = 20 komponen dengan K = 5 cacat. Jika diuji n = 4 komponen tanpa pengembalian, peluang menemukan tepat 2 cacat adalah [C(5,2)C(15,2)] / C(20,4) = 1.050 / 4.845 ≈ 0,2167. Latihan: Perhatikan urutan nama parameter pada scipy.stats.hypergeom agar tidak tertukar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sampling bertingkat (stratified sampling) survei nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan pada audit mutu pabrik dan inspeksi sampel dokumen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor penyusutan variansi saat populasi hanya 2–3 kali lebih besar dari sampel.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>D. Distribusi Geometrik dan waktu tunggu sukses pertama</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5D pada Bab 5 (Distribusi Diskrit Utama: Bernoulli, Binomial, dan Hipergeometrik) adalah Distribusi Geometrik dan waktu tunggu sukses pertama.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5D, pembaca mampu menghitung berapa banyak percobaan hingga kejadian sukses pertama tercapai.</p>

  <h4>Poin bahasan</h4>
  <p>Konvensi jumlah percobaan total vs jumlah kegagalan sebelum sukses, serta sifat tanpa memori (memoryless) diskrit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = jumlah percobaan sampai sukses pertama: P(X = k) = (1-p)^{k-1} p untuk k = 1, 2, ...; E[X] = 1/p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan konvensi library sebelum menghitung (scipy.stats.geom memakai jumlah total percobaan mulai dari 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika peluang satu panggilan penjualan menghasilkan deal adalah p = 0,10, rata-rata panggilan hingga deal pertama adalah 1/0,10 = 10 panggilan, dan peluang deal terjadi tepat pada panggilan ke-3 adalah (0,9)^2(0,1) = 0,081. Latihan: Hitung peluang butuh lebih dari 5 panggilan sebelum deal pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Binomial Negatif untuk r sukses hanya dibahas singkat sebagai perluasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi versi diskrit dari distribusi Eksponensial di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara konvensi 'jumlah percobaan termasuk sukses' dan 'jumlah kegagalan sebelum sukses'.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Pemilihan distribusi diskrit melalui pola masalah</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5E pada Bab 5 (Distribusi Diskrit Utama: Bernoulli, Binomial, dan Hipergeometrik) adalah Pemilihan distribusi diskrit melalui pola masalah.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5E, pembaca mampu mencocokkan deskripsi masalah dunia nyata dengan distribusi diskrit yang tepat secara cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks pembeda: jumlah sukses n tetap (Binomial), tanpa pengembalian populasi kecil (Hipergeometrik), tunggu sukses ke-1 (Geometrik), hitungan kejadian per interval waktu (Poisson).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identifikasi apakah besaran yang diamati berupa hitungan sukses terbatas, hitungan tak terbatas per interval, atau waktu tunggu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan tiga pertanyaan: (1) apakah yang dihitung jumlah kejadian atau percobaan ke-k, (2) apakah ada batas atas n tetap, (3) apakah independen dengan pengembalian?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Berapa banyak klaim banjir dalam 1 bulan di sebuah kota?' tidak memiliki n tetap sehingga cocok dengan Poisson, sedangkan 'berapa dari 50 polis yang mengajukan klaim?' cocok dengan Binomial. Latihan: Tentukan distribusi diskrit paling cocok untuk jumlah klik iklan per menit di halaman beranda.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Multinomial untuk 3+ kategori dibahas ringkas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan transisi langsung dari Bab 5 ke Bab 6–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan Binomial untuk kejadian langka tanpa batas atas n yang jelas.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Nilai Harapan, Variansi, dan Sifat Linearitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana meringkas distribusi melalui ekspektasi dan variansi serta kekuatan linearitas ekspektasi yang berlaku bahkan ketika variabel saling bergantung.</p>

  <details>
  <summary><h3>A. Nilai harapan (expected value) sebagai pusat massa distribusi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6A pada Bab 6 (Nilai Harapan, Variansi, dan Sifat Linearitas) adalah Nilai harapan (expected value) sebagai pusat massa distribusi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6A, pembaca mampu menghitung dan menafsirkan rata-rata jangka panjang sebuah variabel acak diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi E[X] = sum x * p(x), fakta bahwa E[X] tidak harus termasuk nilai yang mungkin muncul, dan rata-rata tertimbang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = mu = sum_x x P(X = x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap nilai x dengan peluangnya lalu jumlahkan; gunakan interpretasi titik keseimbangan (center of mass) saat memeriksa kewajaran hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pelemparan satu dadu adil, E[X] = (1+2+3+4+5+6)/6 = 3,5 meskipun angka 3,5 tidak pernah muncul di sisi dadu. Latihan: Sebuah tiket undian berharga Rp10.000 dengan peluang 1% menang Rp500.000 dan 99% dapat 0. Hitung nilai harapan keuntungan bersihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspektasi bersyarat E[X | Y] dibahas ringkas di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan premi asuransi dan keputusan berisiko di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan nilai harapan pasti terjadi pada satu percobaan tunggal.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Linearitas ekspektasi dan trik variabel indikator</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6B pada Bab 6 (Nilai Harapan, Variansi, dan Sifat Linearitas) adalah Linearitas ekspektasi dan trik variabel indikator.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6B, pembaca mampu memanfaatkan sifat E[aX + bY + c] = aE[X] + bE[Y] + c untuk memecahkan soal rumit secara singkat.</p>

  <h4>Poin bahasan</h4>
  <p>Linearitas berlaku tanpa syarat independensi; dekomposisi variabel hitungan menjadi jumlah indikator 0/1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[sum_{i=1}^n X_i] = sum_{i=1}^n E[X_i] untuk semua variabel acak X_i yang ekspektasinya terhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan besaran kompleks menjadi jumlah indikator sederhana, hitung peluang masing-masing indikator, lalu jumlahkan tanpa khawatir soal korelasi antar mereka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 50 pasang sepatu acak yang diaduk, peluang satu pasang tertentu kembali cocok adalah 1/50. Dengan linearitas, rata-rata jumlah pasangan yang cocok adalah 50 x (1/50) = 1 pasang. Latihan: Gunakan linearitas untuk menurunkan rumus mean Binomial E[X] = np dari variabel Bernoulli.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan bahwa sifat perkalian E[XY] = E[X]E[Y] hanya berlaku bila tak berkorelasi/independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perhitungan kerugian total portofolio asuransi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap linearitas gagal ketika dua kejadian saling bergantung, atau sebaliknya mengira E[XY] selalu sama dengan E[X]E[Y].</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Hukum Statistikawan Tak Sadar (LOTUS)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6C pada Bab 6 (Nilai Harapan, Variansi, dan Sifat Linearitas) adalah Hukum Statistikawan Tak Sadar (LOTUS).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6C, pembaca mampu menghitung E[g(X)] langsung dari distribusi X tanpa perlu membangun distribusi baru bagi g(X).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus LOTUS diskrit, perhitungan momen kedua E[X^2], dan fungsi biaya tidak linear seperti E[X^2] vs (E[X])^2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[g(X)] = sum_x g(x) P(X = x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan fungsi g() langsung pada tiap nilai x di support lalu timbang dengan probabilitas p(x) asalnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika X bernilai {-1, 0, 1} masing-masing berpeluang 1/3, maka E[X] = 0 tetapi E[X^2] = (-1)^2(1/3) + 0 + (1)^2(1/3) = 2/3. Latihan: Hitung E[2^X] untuk X pelemparan satu dadu adil.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk integral kontinu LOTUS dipakai secara konseptual pada Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan terus-menerus untuk menghitung variansi dan premi risiko nonlinear.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan E[g(X)] sama dengan g(E[X]) pada fungsi lengkung (melanggar ketaksamaan Jensen).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Variansi, simpangan baku, dan sifat penskalaan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6D pada Bab 6 (Nilai Harapan, Variansi, dan Sifat Linearitas) adalah Variansi, simpangan baku, dan sifat penskalaan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6D, pembaca mampu mengukur tingkat ketidakpastian di sekitar nilai harapan serta memahami perilaku variansi saat data digeser atau diskalakan.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Var(X) = E[(X - mu)^2], rumus cepat E[X^2] - (E[X])^2, sifat Var(aX + b) = a^2 Var(X), dan SD(X) = sqrt(Var(X)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X dan Y independen, Var(X + Y) = Var(X) + Var(Y) dan Var(X - Y) = Var(X) + Var(Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kembalikan satuan ke simpangan baku SD(X) saat menjelaskan risiko kepada audiens bisnis karena variansi bersatuan kuadrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika laba harian X memiliki mean Rp5 juta dan std Rp2 juta, menggandakan skala menjadi 2X - 1 juta menghasilkan mean Rp9 juta dan std Rp4 juta (konstanta -1 juta tidak mengubah sebaran). Latihan: Mengapa variansi selisih dua variabel independen tetap dijumlahkan, bukan dikurangkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kovariansi lengkap disajikan di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi diversifikasi risiko portofolio di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan simpangan baku dua variabel independen secara langsung alih-alih menjumlahkan variansinya lalu mengakarkan.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Ketaksamaan Jensen, Markov, dan Chebyshev</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6E pada Bab 6 (Nilai Harapan, Variansi, dan Sifat Linearitas) adalah Ketaksamaan Jensen, Markov, dan Chebyshev.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6E, pembaca mampu memberi batas atas peluang kejadian ekstrem bahkan ketika bentuk distribusi pastinya tidak diketahui.</p>

  <h4>Poin bahasan</h4>
  <p>Batas ekor Markov untuk X non-negatif, batas dua sisi Chebyshev berbasis mean dan std, serta intuisi konveksitas Jensen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Markov: P(X &gt;= a) &lt;= E[X]/a; Chebyshev: P(|X - mu| &gt;= k*sigma) &lt;= 1/k^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Chebyshev sebagai batas aman bebas distribusi (distribution-free bound) ketika data miring berat dan asumsi Normal tidak layak dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk distribusi apa pun dengan mean 100 dan std 10, paling banyak 1/3^2 = 1/9 ≈ 11,1% observasi berada di luar rentang [70, 130], dibandingkan 0,27% pada distribusi Normal. Latihan: Gunakan ketaksamaan Markov untuk membatasi peluang waktu tunggu &gt;= 60 menit bila rata-ratanya 15 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Chernoff lanjutan di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman risiko ekor berat pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua data harus mengikuti aturan empiris 68-95-99,7% padahal aturan itu khusus untuk distribusi Normal.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Distribusi Poisson dan Kedatangan Kejadian Langka</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas tuntas distribusi hitungan untuk kejadian langka dalam interval waktu atau ruang tertentu serta kaitannya dengan Binomial.</p>

  <details>
  <summary><h3>A. Parameter laju lambda dan fungsi massa Poisson</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7A pada Bab 7 (Distribusi Poisson dan Kedatangan Kejadian Langka) adalah Parameter laju lambda dan fungsi massa Poisson.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7A, pembaca mampu memodelkan jumlah kedatangan pelanggan, gangguan server, atau klaim asuransi dalam satu jendela waktu tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter laju lambda &gt; 0, sifat unik mean = variansi = lambda, serta implementasi scipy.stats.poisson.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = (e^{-lambda} lambda^k) / k! untuk k = 0, 1, 2, ...; E[X] = Var(X) = lambda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan waktu lambda konsisten dengan jendela yang ditanyakan (jika laju per jam 3, maka laju per 2 jam adalah 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pusat layanan menerima rata-rata lambda = 4 keluhan per jam. Peluang tidak ada keluhan sama sekali dalam 1 jam adalah e^{-4} ≈ 0,0183 (1,83%); peluang tepat 4 keluhan adalah 0,1954. Latihan: Hitung peluang menerima minimal 2 keluhan dalam 30 menit pada laju yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses Poisson non-homogen dengan laju berubah menurut jam tidak diturunkan secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan distribusi waktu antar-kedatangan Eksponensial di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan laju per jam untuk menghitung peluang kejadian dalam selang 15 menit tanpa menskalakan lambda menjadi lambda/4.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi Poisson terhadap distribusi Binomial</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7B pada Bab 7 (Distribusi Poisson dan Kedatangan Kejadian Langka) adalah Aproksimasi Poisson terhadap distribusi Binomial.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7B, pembaca mampu menyederhanakan perhitungan Binomial ketika n sangat besar dan peluang sukses p sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat praktis n &gt;= 50 dan p &lt;= 0,05 (atau lambda = np tetap moderat), serta perbandingan akurasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Binomial(n, p) mendekati Poisson(lambda = np) saat n menuju takhingga dan p menuju 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di Python modern, hitung langsung Binomial eksak bila memungkinkan; pahami aproksimasi Poisson untuk intuisi konseptual dan saat hanya angka rata-rata np yang tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 1.000 pengunjung dengan peluang error p = 0,002 (np = 2), P(X=0) Binomial = (0,998)^1000 ≈ 0,1351, sangat dekat dengan Poisson e^{-2} ≈ 0,1353. Latihan: Mengapa aproksimasi Poisson buruk untuk Binomial(n=10, p=0,5)?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan limit konvergensi teoretis formal berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa tingkat klik sangat rendah atau insiden langka sering dimodelkan dengan Poisson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Poisson saat mean jauh berbeda dari variansi data nyata.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Sifat aditif (superposisi) dan penipisan Poisson</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7C pada Bab 7 (Distribusi Poisson dan Kedatangan Kejadian Langka) adalah Sifat aditif (superposisi) dan penipisan Poisson.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7C, pembaca mampu menggabungkan dua aliran kedatangan independen atau memecah satu aliran menurut probabilitas kategori.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah dua Poisson independen Pois(l1) + Pois(l2) = Pois(l1 + l2); thinning dengan peluang p menghasilkan Pois(p*lambda).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika jumlah panggilan Pois(10/jam) dan 30% di antaranya komplain teknis, maka jumlah komplain teknis berdistribusi Pois(3/jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan laju hanya jika kedua sumber kedatangan benar-benar independen; gunakan thinning saat menyaring sub-tipe kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toko online menerima pesanan dari Jawa Pois(12/jam) dan luar Jawa Pois(5/jam) secara independen. Total pesanan berdistribusi Pois(17/jam). Latihan: Jika 20% total pesanan memakai pembayaran COD, tentukan distribusi jumlah pesanan COD per jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Poisson multivariat berkorelasi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung kapasitas gabungan call center dan beban server.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih dua variabel Poisson masih berdistribusi Poisson (padahal bisa bernilai negatif).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Mendeteksi overdispersion pada data hitungan nyata</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7D pada Bab 7 (Distribusi Poisson dan Kedatangan Kejadian Langka) adalah Mendeteksi overdispersion pada data hitungan nyata.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7D, pembaca mampu menguji apakah asumsi variansi sama dengan mean terpenuhi sebelum mempercayai prediksi Poisson.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio dispersi (variansi sampel / mean sampel), penyebab overdispersion (klasterisasi, heterogenitas), dan gambaran singkat Binomial Negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Poisson murni, Var(X) / E[X] ≈ 1. Jika rasio &gt;&gt; 1, data mengalami overdispersion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung mean dan variansi sampel data hitungan historis terlebih dahulu; bila variansi berkali-kali lipat melebihi mean, tandai bahwa model Poisson meremehkan risiko lonjakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rata-rata klaim harian adalah 5, tetapi karena hari hujan badai klaim melonjak ke 25 sehingga variansi sampel = 18 (rasio 3,6). Ekor risiko jauh lebih tebal dari prediksi Poisson(5). Latihan: Sebutkan 2 faktor bisnis yang memicu overdispersion pada jumlah transaksi per pengguna.</p>

  <h4>Batas Cakupan</h4>
  <p>Regresi Poisson dan regresi Binomial Negatif dibahas di buku pemodelan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan audit data EDA (Buku 22) dengan pemilihan distribusi risiko (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan prediksi persentil ke-99 Poisson pada data ber-overdispersion sehingga kehabisan kapasitas server.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Aplikasi Poisson: antrean, cacat produksi, dan klaim frekuensi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7E pada Bab 7 (Distribusi Poisson dan Kedatangan Kejadian Langka) adalah Aplikasi Poisson: antrean, cacat produksi, dan klaim frekuensi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7E, pembaca mampu menerjemahkan masalah operasional ke parameter lambda untuk menghitung peluang batas layanan.</p>

  <h4>Poin bahasan</h4>
  <p>Peluang melebihi kapasitas k: P(X &gt; k) = 1 - cdf(k), penentuan buffer staf, dan evaluasi anomali lonjakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas sistem kewalahan = poisson.sf(kapasitas, mu=lambda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kapasitas minimum k sedemikian sehingga peluang kewalahan di bawah toleransi risiko (mis. 5% atau 1%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah loket melayani maksimal 6 transaksi per 10 menit sementara kedatangan rata-rata lambda = 3,5. Peluang antrean melampaui kapasitas dalam 10 menit adalah poisson.sf(6, 3.5) ≈ 0,0653 (6,53%). Latihan: Berapa kapasitas minimum agar peluang melampaui kapasitas turun di bawah 2%?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori antrean multi-pelayan M/M/c dibahas pada buku riset operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi studi pendahuluan langsung untuk risiko klaim asuransi di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung untuk rata-rata lambda = 3,5 dan menyediakan tepat 4 kapasitas tanpa mempertimbangkan variasi acak.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Variabel Acak Kontinu, PDF, dan Distribusi Normal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengalihkan pemahaman dari peluang titik diskrit ke kepadatan peluang kontinu, lalu membedah distribusi Normal sebagai poros statistika klasik.</p>

  <details>
  <summary><h3>A. Fungsi kepadatan peluang (PDF) dan makna luas daerah</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8A pada Bab 8 (Variabel Acak Kontinu, PDF, dan Distribusi Normal) adalah Fungsi kepadatan peluang (PDF) dan makna luas daerah.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8A, pembaca mampu memahami mengapa pada variabel kontinu P(X = x) = 0 dan peluang selalu berupa integral luas di bawah kurva.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan PMF vs PDF (nilai kepadatan f(x) boleh &gt; 1), dua syarat sah PDF, dan hubungan PDF-CDF.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a &lt;= X &lt;= b) = integral_a^b f(x) dx = F(b) - F(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan .cdf(b) - .cdf(a) di scipy.stats untuk semua pertanyaan rentang kontinu; jangan menafsirkan f(x) sebagai persentase peluang langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk distribusi Uniform(0, 0.5), lebar rentang 0,5 sehingga tinggi PDF konstan f(x) = 2,0 (&gt; 1), namun total luasnya tetap 0,5 x 2,0 = 1,0. Latihan: Mengapa pada variabel kontinu P(X &lt;= 5) nilainya persis sama dengan P(X &lt; 5)?</p>

  <h4>Batas Cakupan</h4>
  <p>Kalkulus integral lanjutan hanya dipakai sebagai intuisi konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi distribusi Normal (subbab berikut) dan Eksponensial (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari peluang tepat 170,0 cm dengan memanggil norm.pdf(170, mu, sigma) alih-alih selisih CDF pada rentang.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Distribusi Normal (Gaussian) dan sifat simetrinya</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8B pada Bab 8 (Variabel Acak Kontinu, PDF, dan Distribusi Normal) adalah Distribusi Normal (Gaussian) dan sifat simetrinya.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8B, pembaca mampu mengenal parameter lokasi mu dan skala sigma serta aturan empiris 68–95–99,7%.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk lonceng simetris, mu = median = modus, simpangan baku sigma, dan scipy.stats.norm(loc=mu, scale=sigma).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sekitar 68,27% data berada dalam mu ± 1*sigma, 95,45% dalam mu ± 2*sigma, dan 99,73% dalam mu ± 3*sigma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu masukkan simpangan baku (bukan variansi) pada parameter scale= di scipy.stats.norm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skor tes berdistribusi N(70, 10^2). Peluang skor antara 60 dan 80 adalah ~68,3%; peluang skor di atas 90 adalah sekitar 2,28%. Latihan: Tentukan batas bawah dan atas yang memuat sekitar 95% populasi pada N(500, 25^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Normal multivariat hanya diperkenalkan secara intuitif pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada estimasi selang kepercayaan dan uji hipotesis (Buku 18–19).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai variansi 100 ke parameter scale= scipy.stats.norm sehingga menghasilkan sebaran 10 kali lebih lebar.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>C. Standarisasi z-score dan perbandingan lintas skala</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8C pada Bab 8 (Variabel Acak Kontinu, PDF, dan Distribusi Normal) adalah Standarisasi z-score dan perbandingan lintas skala.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8C, pembaca mampu mengubah distribusi Normal sembarang menjadi Normal baku Z ~ N(0, 1) untuk membandingkan posisi relatif.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus Z = (X - mu) / sigma, tabel/fungsi z-score, dan penafsiran skor positif vs negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z menunjukkan berapa banyak simpangan baku nilai x berada di atas atau di bawah rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standarisasi kedua nilai ke z-score sebelum membandingkan prestasi dari dua ujian atau dua cabang bervariabilitas berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai Matematika 82 pada N(70, 6^2) memberi z = +2,0, sedangkan nilai Bahasa 85 pada N(80, 5^2) memberi z = +1,0. Secara relatif Matematika lebih unggul. Latihan: Jika z = -1,5 pada distribusi N(120, 8^2), berapa nilai asli x?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode standarisasi robust berbasis IQR.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung konsep z-score di Buku 22 dengan probabilitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan skor mentah dari dua distribusi yang memiliki rata-rata dan sebaran berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Menilai apakah data nyata layak dimodelkan Normal</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8D pada Bab 8 (Variabel Acak Kontinu, PDF, dan Distribusi Normal) adalah Menilai apakah data nyata layak dimodelkan Normal.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8D, pembaca mampu memeriksa kesesuaian asumsi Normalitas menggunakan histogram, Q-Q plot, dan kesadaran batas ekor.</p>

  <h4>Poin bahasan</h4>
  <p>Simetri, kemencengan, kurtosis ekor berat, pembacaan visual Q-Q plot, serta kasus data non-negatif miring seperti gaji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Q-Q plot, titik data yang mengikuti garis diagonal lurus mengindikasikan kesesuaian terhadap distribusi Normal teoretis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa histogram dan Q-Q plot bersama; waspadai penyimpangan melengkung di kedua ujung ekor bila keputusan sensitif terhadap kejadian ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gaji karyawan tidak pernah negatif dan memiliki ekor kanan panjang sehingga Q-Q plot melengkung ke atas di ujung kanan — lebih cocok dimodelkan Lognormal daripada Normal. Latihan: Sebutkan 2 ciri visual Q-Q plot jika data memiliki ekor lebih berat daripada Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji formal Kolmogorov-Smirnov atau Anderson-Darling dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah pakai distribusi pada simulasi risiko di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan distribusi Normal pada waktu pengiriman atau nominal klaim sehingga menghasilkan prediksi peluang bernilai negatif.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Distribusi Lognormal dan perkalian efek acak</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8E pada Bab 8 (Variabel Acak Kontinu, PDF, dan Distribusi Normal) adalah Distribusi Lognormal dan perkalian efek acak.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8E, pembaca mampu memahami kapan data miring kanan seperti pendapatan, harga aset, atau ukuran sesi cocok dimodelkan dengan Lognormal.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan Y = exp(X) saat X ~ Normal, sifat selalu positif, dan interpretasi rata-rata vs median.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ln(Y) ~ N(mu, sigma^2), maka median(Y) = exp(mu) sedangkan mean(Y) = exp(mu + sigma^2 / 2) &gt; median(Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Transformasikan data positif miring dengan np.log(y) terlebih dahulu; bila hasil log tampak simetris seperti lonceng, model Lognormal layak dipertimbangkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ln(pendapatan) ~ N(1,5, 0,6^2), median = e^{1,5} ≈ 4,48 sedangkan mean = e^{1,5 + 0,18} ≈ 5,37 (sekitar 20% lebih tinggi). Latihan: Mengapa selisih mean dan median Lognormal semakin lebar ketika sigma membesar?</p>

  <h4>Batas Cakupan</h4>
  <p>Model keuangan Black-Scholes penuh tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif penting di samping distribusi Normal pada pemodelan risiko asuransi dan AI.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mu pada parameter lognormal scipy.stats.lognorm adalah rata-rata asli data sebelum di-log.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Distribusi Eksponensial, Waktu Tunggu, dan Sifat Tanpa Memori</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi pasangan Poisson–Eksponensial untuk memodelkan durasi waktu antar-kedatangan, umur komponen, dan reliabilitas sistem.</p>

  <details>
  <summary><h3>A. Parameter laju vs skala dan bentuk kurva Eksponensial</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9A pada Bab 9 (Distribusi Eksponensial, Waktu Tunggu, dan Sifat Tanpa Memori) adalah Parameter laju vs skala dan bentuk kurva Eksponensial.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9A, pembaca mampu menghitung peluang durasi waktu tunggu hingga kejadian berikutnya terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan laju lambda dan mean beta = 1/lambda, PDF/CDF, serta jebakan argumen scale=1/lambda di scipy.stats.expon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(t) = lambda e^{-lambda t} untuk t &gt;= 0; F(t) = 1 - e^{-lambda t}; P(T &gt; t) = e^{-lambda t}; E[T] = 1/lambda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan beta = 1/lambda terlebih dahulu sebelum memanggil expon(scale=beta) di Python.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika keluhan masuk rata-rata lambda = 4 per jam, rata-rata waktu antar-keluhan adalah 0,25 jam (15 menit). Peluang menunggu lebih dari 30 menit (0,5 jam) adalah e^{-4*0,5} = e^{-2} ≈ 0,1353 (13,53%). Latihan: Hitung peluang keluhan berikutnya tiba dalam 10 menit pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Weibull dan Gamma penuh hanya disinggung sebagai perluasan di subbab akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan waktu kontinu dari distribusi Poisson di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai laju lambda langsung ke argumen scale= scipy.stats.expon alih-alih 1/lambda.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>B. Sifat tanpa memori (memoryless property)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9B pada Bab 9 (Distribusi Eksponensial, Waktu Tunggu, dan Sifat Tanpa Memori) adalah Sifat tanpa memori (memoryless property).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9B, pembaca mampu memahami makna praktis bahwa distribusi Eksponensial 'melupakan' berapa lama waktu telah berlalu.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan P(T &gt; s + t | T &gt; s) = P(T &gt; t), dan mengapa sifat ini tidak cocok untuk mesin yang menua akibat aus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada distribusi kontinu positif, hanya distribusi Eksponensial yang memiliki sifat tanpa memori.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji asumsi fisika domain sebelum memakai Eksponensial: cocok untuk kegagalan acak (sambaran petir, klik iklan), tidak cocok untuk komponen aus seperti ban atau baterai tua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika waktu tunggu bus berdistribusi Eksponensial dengan mean 15 menit, seorang penumpang yang sudah menunggu 20 menit tetap memiliki sisa waktu tunggu rata-rata 15 menit lagi. Latihan: Jelaskan satu kasus nyata di industri IT yang melanggar sifat tanpa memori.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi hazard rate non-konstan secara matematis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan distribusi umur alat yang tepat pada analisis keandalan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model Eksponensial untuk memperkirakan umur kendaraan tua yang tingkat kerusakannya jelas meningkat seiring usia.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Hubungan ganda Poisson dan Eksponensial</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9C pada Bab 9 (Distribusi Eksponensial, Waktu Tunggu, dan Sifat Tanpa Memori) adalah Hubungan ganda Poisson dan Eksponensial.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9C, pembaca mampu berpindah dengan lancar antara pertanyaan 'berapa kejadian dalam t jam?' dan 'berapa jam sampai kejadian berikutnya?'.</p>

  <h4>Poin bahasan</h4>
  <p>Ekuivalensi {tidak ada kejadian dalam waktu t} = {waktu tunggu pertama &gt; t}, sehingga keduanya menghasilkan peluang e^{-lambda t}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N(t) ~ Poisson(lambda * t) jika dan hanya jika waktu antar-kedatangan T_i ~ Eksponensial(lambda) independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi jawaban di Python dengan membandingkan poisson.pmf(0, lam*t) dan expon.sf(t, scale=1/lam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan laju lambda = 2 transaksi/menit, peluang 0 transaksi dalam 3 menit (poisson.pmf(0, 6) ≈ 0,00248) persis sama dengan peluang waktu tunggu transaksi berikutnya &gt; 3 menit (expon.sf(3, scale=0.5) ≈ 0,00248). Latihan: Jika waktu tunggu rata-rata 20 menit, berapa nilai laju lambda per jam?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses perbaharuan (renewal theory) lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 7 dan Bab 9 menjadi satu kerangka proses kedatangan utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung laju Poisson per jam lalu salah menggunakan mean Eksponensial dalam satuan menit.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Minimum variabel Eksponensial dan keandalan sistem seri</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9D pada Bab 9 (Distribusi Eksponensial, Waktu Tunggu, dan Sifat Tanpa Memori) adalah Minimum variabel Eksponensial dan keandalan sistem seri.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9D, pembaca mampu menghitung laju kegagalan gabungan dari beberapa komponen independen yang harus menyala bersamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika T_i ~ Exp(lambda_i) independen, maka min(T_1, ..., T_n) ~ Exp(sum lambda_i).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n komponen identik ber-laju lambda, waktu sampai kegagalan pertama ber-mean 1 / (n * lambda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan laju kegagalan semua komponen dalam rangkaian seri untuk memperoleh laju kegagalan sistem secara keseluruhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu server punya waktu rata-rata antar-gangguan (MTBF) 100 hari (lambda = 0,01/hari). Jika sistem butuh 5 server independen menyala semua, laju gangguan sistem menjadi 0,05/hari sehingga MTBF sistem turun menjadi 20 hari. Latihan: Hitung peluang seluruh 5 server bebas gangguan selama 10 hari berturut-turut.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem redundansi paralel dengan perbaikan tidak dibahas secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk analisis SLA infrastruktur cloud dan rekayasa risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah komponen seri membuat sistem lebih tahan lama padahal justru memperpendek waktu hingga kegagalan pertama.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Kapan beralih ke distribusi Gamma dan Weibull</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9E pada Bab 9 (Distribusi Eksponensial, Waktu Tunggu, dan Sifat Tanpa Memori) adalah Kapan beralih ke distribusi Gamma dan Weibull.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9E, pembaca mampu mengenali keterbatasan Eksponensial dan kapan distribusi waktu tunggu lebih fleksibel dibutuhkan.</p>

  <h4>Poin bahasan</h4>
  <p>Gamma untuk waktu tunggu hingga kejadian ke-k (jumlah k Eksponensial identik), serta Weibull untuk laju kegagalan meningkat/menurun.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kejadian ke-k pada laju lambda, Gamma(alpha=k, rate=lambda) memiliki mean k/lambda dan variansi k/lambda^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa koefisien variasi CV = std/mean data durasi; pada Eksponensial nilainya selalu mendekati 1,0. Jika CV jauh berbeda dari 1, pertimbangkan Gamma atau Weibull.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waktu melayani 1 pelanggan bersifat Eksponensial (mean 3 menit, std 3 menit, CV=1). Waktu total melayani 4 pelanggan beruntun menjadi Gamma dengan mean 12 menit dan std 6 menit (CV=0,5). Latihan: Apa arti jika data waktu kerusakan mesin memiliki CV = 0,3?</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi parameter maximum likelihood Weibull dibahas di buku statistika lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan wawasan distribusi konjugat Gamma-Poisson untuk pemodelan Bayesian Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai distribusi Eksponensial untuk waktu penyelesaian total proyek multi-tahap padahal CV-nya jauh di bawah 1.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Distribusi Uniform, Transformasi Kontinu, dan Momen</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi pemahaman variabel kontinu melalui distribusi Uniform sebagai pembangkit angka acak universal, transformasi sederhana, dan ringkasan momen kemencengan serta kurtosis.</p>

  <details>
  <summary><h3>A. Distribusi Uniform kontinu dan peluang proporsional panjang</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10A pada Bab 10 (Distribusi Uniform, Transformasi Kontinu, dan Momen) adalah Distribusi Uniform kontinu dan peluang proporsional panjang.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10A, pembaca mampu memodelkan ketidakpastian penuh di dalam suatu rentang tertutup [a, b] tanpa nilai yang lebih disukai.</p>

  <h4>Poin bahasan</h4>
  <p>PDF konstan 1/(b-a), CDF linear (x-a)/(b-a), mean (a+b)/2, variansi (b-a)^2/12, dan scipy.stats.uniform(loc=a, scale=b-a).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(c &lt;= X &lt;= d) = (d - c) / (b - a) untuk a &lt;= c &lt;= d &lt;= b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat selalu bahwa parameter scale pada scipy.stats.uniform adalah lebar rentang (b - a), bukan batas atas b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika bus tiba seragam antara menit ke-0 sampai ke-20, peluang menunggu kurang dari 5 menit adalah 5/20 = 0,25. Di SciPy ditulis uniform.cdf(5, loc=0, scale=20). Latihan: Hitung mean dan simpangan baku waktu tunggu tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi Uniform pada ruang berdimensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar metode transformasi invers untuk simulasi Monte Carlo.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan batas atas b sebagai argumen scale= padahal yang diminta SciPy adalah lebar b - a.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>B. Transformasi Invers CDF (Universality of the Uniform)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10B pada Bab 10 (Distribusi Uniform, Transformasi Kontinu, dan Momen) adalah Transformasi Invers CDF (Universality of the Uniform).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10B, pembaca mampu membangkitkan sampel dari distribusi kontinu apa pun hanya dari bilangan acak Uniform(0, 1).</p>

  <h4>Poin bahasan</h4>
  <p>Jika U ~ Uniform(0, 1) dan F adalah CDF kontinu meningkat tegas, maka X = F^{-1}(U) mengikuti distribusi F.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Eksponensial(lambda): X = -(1/lambda) ln(1 - U).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sampel seragam U dengan rng.random(N), lalu umpankan ke fungsi .ppf(U) pada objek distribusi SciPy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan u = 0,75 dan lambda = 2/jam, transformasi invers memberi waktu tunggu t = -0,5 x ln(0,25) ≈ 0,693 jam (41,6 menit). Latihan: Tentukan nilai U yang menghasilkan median (persentil ke-50) dari sembarang distribusi kontinu.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma rejection sampling lanjutan tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mekanisme internal bagaimana fungsi .rvs() membangkitkan sampel acak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ln(0) saat nilai batas tepat U = 1,0 tanpa memakai 1 - U yang aman secara numerik.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>C. Hukum peluang total versi kontinu dan distribusi campuran</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10C pada Bab 10 (Distribusi Uniform, Transformasi Kontinu, dan Momen) adalah Hukum peluang total versi kontinu dan distribusi campuran.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10C, pembaca mampu memodelkan populasi yang merupakan gabungan beberapa segmen berbeda seperti pelanggan ritel dan grosir.</p>

  <h4>Poin bahasan</h4>
  <p>Mixture distribution: f(x) = w_1 f_1(x) + w_2 f_2(x) dengan bobot w_1 + w_2 = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata campuran = w_1 mu_1 + w_2 mu_2, sedangkan variansi campuran mencakup juga jarak antar rata-rata kedua segmen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasikan dua tahap: pilih komponen segmen menurut bobot w_i, lalu tarik nilai x dari distribusi komponen segmen tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waktu baca artikel terdiri dari 60% pembaca sekilas ~ N(30, 5^2) detik dan 40% pembaca mendalam ~ N(180, 30^2) detik. Rata-rata gabungan adalah 0,6(30) + 0,4(180) = 90 detik meski hampir tidak ada pembaca yang membaca tepat 90 detik. Latihan: Mengapa histogram distribusi campuran sering terlihat bermodus dua?</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi EM untuk Gaussian Mixture Model dibahas di buku pembelajaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan kontinu dengan segmentasi pelanggan dunia nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu distribusi Normal tunggal pada populasi campuran sehingga prediksi pusat justru mendarat di area kosong.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>D. Momen distribusi: skewness dan kurtosis secara probabilistik</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10D pada Bab 10 (Distribusi Uniform, Transformasi Kontinu, dan Momen) adalah Momen distribusi: skewness dan kurtosis secara probabilistik.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10D, pembaca mampu mengukur ketidaksimetrian dan ketebalan ekor distribusi teoretis melampaui mean dan variansi.</p>

  <h4>Poin bahasan</h4>
  <p>Momen pusat ke-3 (skewness) dan ke-4 (excess kurtosis), referensi kurtosis berlebih Normal = 0, dan distribusi berekor berat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skew = E[((X - mu)/sigma)^3]; Excess Kurtosis = E[((X - mu)/sigma)^4] - 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan momen teoretis .stats(moments='mvsk') di SciPy terhadap momen empiris data untuk menilai kecocokan bentuk ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Distribusi Normal memiliki skew = 0 dan excess kurtosis = 0, sedangkan Eksponensial memiliki skew = 2 dan excess kurtosis = 6 (jauh lebih miring dan berekor kanan panjang). Latihan: Apa tanda distribusi berekor lebih berat dibanding Normal?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian fungsi pembangkit momen (MGF) tidak diwajibkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemeriksaan asumsi Normalitas dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan excess kurtosis 0 dengan nilai kurtosis mentah 3 tanpa memeriksa konvensi fungsi Python.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Memahami skala, lokasi, dan transformasi linear X ke aX + b</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10E pada Bab 10 (Distribusi Uniform, Transformasi Kontinu, dan Momen) adalah Memahami skala, lokasi, dan transformasi linear X ke aX + b.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10E, pembaca mampu menerapkan aturan penskalaan dari Subbab 6D pada konversi satuan/mata uang, peregangan PDF kontinu, serta invariansi skewness untuk a &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi mata uang atau satuan waktu: E[aX+b] = aE[X]+b, Var(aX+b) = a^2 Var(X), skewness tidak berubah untuk a &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ~ N(mu, sigma^2), maka Y = aX + b ~ N(a*mu + b, a^2 sigma^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan konversi satuan langsung pada parameter lokasi dan skala distribusi agar tidak perlu menjalankan ulang simulasi besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila biaya dalam USD berdistribusi N(100, 15^2) dan kurs Rp16.000/USD, biaya dalam Rupiah berdistribusi N(1.600.000, 240.000^2). Latihan: Bagaimana pengaruh menambahkan biaya tetap Rp50.000 terhadap simpangan baku biaya total?</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi non-linear seperti exp(X) sudah dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah peralihan satuan lintas negara pada studi kasus risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengalikan variabel dengan faktor 10 ikut mengalikan variansinya dengan 10 (padahal dikalikan 10^2 = 100).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Distribusi Gabungan, Marginal, dan Kovariansi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas analisis dari satu variabel acak menjadi dua atau lebih variabel yang berinteraksi, termasuk cara mengukur ketergantungan linear lewat kovariansi dan korelasi.</p>

  <details>
  <summary><h3>A. Distribusi gabungan (joint) dan marginalisasi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11A pada Bab 11 (Distribusi Gabungan, Marginal, dan Kovariansi) adalah Distribusi gabungan (joint) dan marginalisasi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11A, pembaca mampu mengekstrak distribusi satu variabel tunggal dari tabel peluang gabungan dua variabel.</p>

  <h4>Poin bahasan</h4>
  <p>PMF gabungan p_{X,Y}(x, y), penjumlahan baris/kolom untuk memperoleh marginal p_X(x) dan p_Y(y), serta syarat total 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X(x) = sum_y p_{X,Y}(x, y); p_Y(y) = sum_x p_{X,Y}(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel kisi (x sebagai baris, y sebagai kolom), lalu jumlahkan ke samping untuk marginal X dan ke bawah untuk marginal Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel gabungan perangkat (Mobile/Desktop) dan status beli (Ya/Tidak): Mobile-Ya 0,20, Mobile-Tidak 0,40, Desktop-Ya 0,16, Desktop-Tidak 0,24. Marginal P(Mobile) = 0,60 dan P(Ya) = 0,36. Latihan: Hitung P(Ya | Mobile) dan P(Ya | Desktop) dari tabel yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Integral ganda kontinu tidak dibahas di luar intuisi luas volume.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi analisis tabel kontingensi dan korelasi risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan peluang gabungan P(X, Y) dengan peluang bersyarat P(X | Y).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Independensi variabel acak dan syarat faktorisasi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11B pada Bab 11 (Distribusi Gabungan, Marginal, dan Kovariansi) adalah Independensi variabel acak dan syarat faktorisasi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11B, pembaca mampu menguji apakah dua variabel acak tidak saling memengaruhi pada seluruh pasangan nilai.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat p_{X,Y}(x, y) = p_X(x) p_Y(y) untuk semua (x, y); konsekuensi E[XY] = E[X]E[Y].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu saja sel melanggar p_{X,Y}(x, y) = p_X(x) p_Y(y), maka X dan Y tidak independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai tabel gabungan aktual dengan perkalian marginal p_X(x) * p_Y(y) di Python menggunakan np.allclose().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel Subbab 11A, P(Mobile) x P(Ya) = 0,60 x 0,36 = 0,216, berbeda dari aktual P(Mobile, Ya) = 0,20. Jadi perangkat dan status beli tidak independen. Latihan: Mengapa P(X, Y) yang cocok pada satu sel belum cukup membuktikan independensi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji independensi sampel chi-square (dibahas di Buku 19).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat penyederhanaan variansi penjumlahan variabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tak berkorelasi (korelasi = 0) otomatis berarti independen pada hubungan melengkung.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Kovariansi dan korelasi Pearson secara probabilistik</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11C pada Bab 11 (Distribusi Gabungan, Marginal, dan Kovariansi) adalah Kovariansi dan korelasi Pearson secara probabilistik.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11C, pembaca mampu mengukur arah serta kekuatan keterkaitan linear antara dua variabel acak.</p>

  <h4>Poin bahasan</h4>
  <p>Cov(X, Y) = E[(X - mu_X)(Y - mu_Y)] = E[XY] - E[X]E[Y]; korelasi rho = Cov(X, Y) / (SD(X) SD(Y)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang korelasi teoretis selalu -1 &lt;= rho &lt;= 1; nilai |rho| = 1 hanya terjadi bila Y = aX + b sempurna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kovariansi untuk menghitung variansi jumlah portofolio, dan korelasi rho untuk komunikasi lintas satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika E[X] = 0, E[Y] = 0, X seragam pada {-1, 0, 1}, dan Y = X^2, maka Cov(X, Y) = E[X^3] - 0 = 0 meskipun Y ditentukan penuh oleh X. Latihan: Hitung Var(X + Y) bila Var(X)=4, Var(Y)=9, dan rho=0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks kovariansi berdimensi tinggi dibahas ringkas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang manfaat diversifikasi risiko pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku 2*Cov(X, Y) saat menghitung variansi total dua aset yang bergerak bersama.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Ekspektasi bersyarat dan Hukum Ekspektasi Total</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11D pada Bab 11 (Distribusi Gabungan, Marginal, dan Kovariansi) adalah Ekspektasi bersyarat dan Hukum Ekspektasi Total.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11D, pembaca mampu menghitung rata-rata variabel rumit dengan terlebih dahulu mengkondisikan pada skenario antara.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi E[X | Y = y], Hukum Iterasi Ekspektasi (Adam's Law): E[E[X | Y]] = E[X].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = sum_y E[X | Y = y] P(Y = y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi variabel pengacau atau tipe pelanggan Y yang membuat rata-rata X mudah dihitung dalam tiap sub-grup, lalu rata-ratakan berbobot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toko memiliki 70% pengunjung biasa (rata-rata belanja Rp50.000) dan 30% member (rata-rata Rp150.000). Ekspektasi belanja pengunjung acak = 0,7(50.000) + 0,3(150.000) = Rp80.000. Latihan: Gunakan Adam's Law untuk menghitung rata-rata total klaim bila jumlah klaim N ~ Pois(3) dan rata-rata nilai satu klaim Rp2 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum variansi total (Eve's Law) hanya diperkenalkan sebagai rumus praktis tanpa pembuktian panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk model agregat klaim asuransi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata sederhana dari dua sub-grup tanpa menimbangnya dengan proporsi masing-masing grup.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>E. Pengenalan singkat distribusi Multinomial dan Normal Multivariat</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11E pada Bab 11 (Distribusi Gabungan, Marginal, dan Kovariansi) adalah Pengenalan singkat distribusi Multinomial dan Normal Multivariat.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11E, pembaca mampu mengenal perluasan alami Binomial (2 kategori) menjadi K kategori serta Normal 1D menjadi vektor berkorelasi.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter (n, p_1..p_K) pada Multinomial; vektor mean dan matriks kovariansi pada Normal Multivariat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Multinomial, sum_{j=1}^K p_j = 1 dan komponen X_i, X_j berkorelasi negatif Cov(X_i, X_j) = -n p_i p_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan scipy.stats.multinomial untuk memodelkan survei multi-pilihan dan multivariate_normal untuk simulasi aset berkorelasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam n = 100 pengunjung, 50 memilih Paket A (p=0,5), 30 Paket B (p=0,3), dan 20 Paket C (p=0,2). Ekspektasi masing-masing adalah 50, 30, dan 20 dengan korelasi negatif antar jumlah pilihan. Latihan: Mengapa jumlah pilihan A dan B pada sampel tetap n selalu berkorelasi negatif?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori aljabar linear dekomposisi Cholesky berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi pemodelan AI generatif dan portofolio multi-aset.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap K kategori hitungan pada ukuran sampel tetap n saling independen.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Distribusi Konjugat dan Inferensi Bayesian Praktis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan Teorema Bayes dengan pasangan distribusi prior-likelihood yang menghasilkan posterior bentuk tertutup sehingga pembaruan parameter berlangsung dalam satu baris rumus.</p>

  <details>
  <summary><h3>A. Distribusi Beta sebagai model ketidakpastian peluang</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12A pada Bab 12 (Distribusi Konjugat dan Inferensi Bayesian Praktis) adalah Distribusi Beta sebagai model ketidakpastian peluang.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12A, pembaca mampu memodelkan keyakinan tentang suatu proporsi p dalam rentang [0, 1] secara fleksibel.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter bentuk alpha (hitung sukses semu) dan beta (hitung gagal semu), Beta(1, 1) = Uniform(0, 1), mean, dan scipy.stats.beta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[p] = alpha / (alpha + beta); modus = (alpha - 1) / (alpha + beta - 2) untuk alpha, beta &gt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih prior Beta(alpha_0, beta_0) yang merepresentasikan pengetahuan awal sebelum data dikumpulkan, lalu periksa kuantil 5% dan 95% dengan beta.ppf().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prior Beta(2, 8) menggambarkan keyakinan awal bahwa tingkat konversi berkisar di sekitar 2/10 = 20% dengan bobot setara 10 pengamatan awal. Latihan: Hitung mean dan modus Beta(12, 38).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi Beta tak lengkap secara analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prior alami bagi distribusi Binomial pada pembaruan tingkat konversi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih Beta(0, 0) tanpa memeriksa apakah posteriornya sah saat belum ada satu pun data sukses atau gagal.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>B. Pasangan konjugat Beta-Binomial untuk tingkat konversi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12B pada Bab 12 (Distribusi Konjugat dan Inferensi Bayesian Praktis) adalah Pasangan konjugat Beta-Binomial untuk tingkat konversi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12B, pembaca mampu memperbarui estimasi proporsi p secara eksak begitu data k sukses dari n percobaan diterima.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan pembaruan (alpha_0, beta_0) -&gt; (alpha_0 + k, beta_0 + n - k), peran bobot prior vs data, dan penyusutan ketidakpastian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p ~ Beta(alpha, beta) dan k | p ~ Binomial(n, p), maka p | k ~ Beta(alpha + k, beta + n - k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup tambahkan jumlah sukses k ke alpha dan jumlah gagal (n-k) ke beta; semakin besar n, pengaruh prior semakin memudar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan prior lemah Beta(1, 1), setelah melihat 18 pembelian dari 100 pengunjung, posterior menjadi Beta(19, 83) dengan mean 19/102 ≈ 18,6%. Latihan: Bandingkan mean posterior jika prior awal yang dipakai sangat kuat Beta(20, 80).</p>

  <h4>Batas Cakupan</h4>
  <p>Hierarki Empirical Bayes multi-produk hanya disinggung singkat sebagai perluasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung A/B testing Bayesian dan estimasi CTR iklan di Bab 15–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai prior sangat kuat tanpa dasar bisnis sehingga data baru ratusan observasi gagal menggeser estimasi.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Pasangan konjugat Gamma-Poisson untuk laju kejadian</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12C pada Bab 12 (Distribusi Konjugat dan Inferensi Bayesian Praktis) adalah Pasangan konjugat Gamma-Poisson untuk laju kejadian.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12C, pembaca mampu memperbarui estimasi laju kedatangan lambda (mis. klaim per bulan atau klik per jam) secara tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter Gamma(alpha, beta_rate) sebagai total kejadian awal dan total paparan waktu awal; aturan pembaruan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Posterior: lambda | data ~ Gamma(alpha_0 + total_kejadian, beta_0 + total_waktu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa scipy.stats.gamma memakai parameter scale = 1 / beta_rate, sehingga selalu lakukan konversi eksplisit sebelum memanggil fungsinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prior Gamma(alpha=2, rate=1) (mean 2 klaim/bulan). Setelah diamati 15 klaim selama 5 bulan, posterior menjadi Gamma(17, rate=6) dengan mean 17/6 ≈ 2,83 klaim/bulan. Latihan: Tentukan nilai parameter scale yang harus dimasukkan ke scipy.stats.gamma untuk posterior tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Gamma-Poisson hierarkis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami antara Poisson (Bab 7) dan penetapan tarif risiko asuransi (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara parameter rate (beta) dan parameter scale (1/beta) pada fungsi gamma SciPy.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>D. Selang kredibel Bayesian (Credible Interval) vs selang kepercayaan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12D pada Bab 12 (Distribusi Konjugat dan Inferensi Bayesian Praktis) adalah Selang kredibel Bayesian (Credible Interval) vs selang kepercayaan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12D, pembaca mampu menyusun rentang ketidakpastian parameter dan menafsirkannya secara jujur tanpa tercampur istilah frequentist.</p>

  <h4>Poin bahasan</h4>
  <p>Equal-tailed interval (persentil 2,5%–97,5%), Highest Density Interval (HDI) untuk distribusi miring, dan beda makna dengan confidence interval.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kredibel 95% [L, U] menyatakan langsung bahwa P(L &lt;= theta &lt;= U | data) = 0,95 berdasarkan model dan prior yang dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di Python, hitung selang kredibel equal-tailed memakai dist.ppf([0.025, 0.975]) pada objek distribusi posterior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada posterior Beta(19, 83), beta.ppf([0.025, 0.975], 19, 83) menghasilkan selang kredibel 95% sekitar [11,7%, 26,7%]. Latihan: Mengapa HDI lebih sempit daripada equal-tailed interval ketika distribusi posterior sangat menceng?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pengujian hipotesis frequentist rinci dibahas di Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan ketidakpastian pada pengambilan keputusan bisnis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut selang kepercayaan frequentist 95% memiliki makna 'peluang 95% parameter ada di rentang ini' tanpa asumsi prior Bayesian.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>E. Distribusi prediktif posterior dan pengambilan keputusan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12E pada Bab 12 (Distribusi Konjugat dan Inferensi Bayesian Praktis) adalah Distribusi prediktif posterior dan pengambilan keputusan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12E, pembaca mampu memprediksi hasil pengamatan masa depan sambil memperhitungkan ketidakpastian parameter theta.</p>

  <h4>Poin bahasan</h4>
  <p>Integrasi parameter posterior ke likelihood masa depan; simulasi dua tahap (tarik theta dari posterior, lalu tarik data baru).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X_baru | data) = integral P(X_baru | theta) P(theta | data) d_theta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simulasi Python: ambil 20.000 sampel theta dari distribusi posterior, lalu umpankan array theta tersebut ke rng.binomial() atau rng.poisson().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memprediksi jumlah pembelian pada 50 pengunjung besok dari posterior p ~ Beta(19, 83), simulasi 20.000 sampel menghasilkan rentang prediksi jauh lebih lebar daripada jika p diasumsikan pasti 0,186. Latihan: Mengapa mengabaikan ketidakpastian parameter selalu meremehkan risiko ekstrem?</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi analitik distribusi Beta-Binomial prediktif tidak diwajibkan untuk praktik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan inferensi parameter ke perhitungan ekspektasi kerugian di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan rata-rata posterior ke rumus prediksi sehingga membuang seluruh ketidakpastian estimasi.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>F. Perbandingan singkat: pendekatan Bayesian vs Frequentist</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12F pada Bab 12 (Distribusi Konjugat dan Inferensi Bayesian Praktis) adalah Perbandingan singkat: pendekatan Bayesian vs Frequentist.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12F, pembaca mampu memilih paradigma analisis yang paling cocok dengan sifat masalah, ketersediaan prior, dan ukuran data.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan prior objektif/informatif membantu (sampel kecil, masalah langka), kapan keduanya memberi angka hampir sama (sampel sangat besar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat ukuran sampel N besar, kontribusi prior lemah mendekati nol sehingga estimasi Bayesian dan maximum likelihood konvergen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pendekatan Bayesian bila butuh pembaruan berurutan, keputusan berbasis kerugian (loss), atau data awal sedikit; patuhi protokol uji frequentist bila standar regulasi mewajibkannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eksperimen dengan 50.000 pengunjung per varian, estimasi konversi Beta(1,1) posterior dan proporsi sampel MLE berbeda kurang dari 0,01%. Latihan: Sebutkan 1 skenario di mana informasi prior historis sangat membantu pengambilan keputusan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perdebatan filsafat statistika secara panjang lebar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga pandangan seimbang antara buku ini, Buku 19 (Inferensi), dan Buku 21 (A/B Testing).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pendekatan Bayesian kebal terhadap bias karena selalu bergantung pada kualitas pilihan prior dan likelihood.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Hukum Bilangan Besar dan Teorema Limit Pusat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan dua teorema penopang utama statistika terapan: mengapa rata-rata sampel menstabil dan mengapa kurva Normal muncul di mana-mana.</p>

  <details>
  <summary><h3>A. Hukum Bilangan Besar (Law of Large Numbers)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13A pada Bab 13 (Hukum Bilangan Besar dan Teorema Limit Pusat) adalah Hukum Bilangan Besar (Law of Large Numbers).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13A, pembaca mampu memahami mengapa rata-rata sampel jangka panjang mendekati nilai harapan teoretis seiring bertambahnya ukuran sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Beda versi lemah (WLLN) dan intuisi versi kuat (SLLN), konvergensi bukan berarti 'giliran menang' (gambler's fallacy).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_bar_n = (1/n) sum X_i menuju mu saat n -&gt; takhingga, untuk sampel i.i.d. dengan mean terhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Visualisasikan lintasan running mean dari simulasi lemparan koin atau klaim asuransi untuk melihat penurunan simpangan bertahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 10 lemparan koin, proporsi angka sering meleset ke 0,30 atau 0,70; pada 10.000 lemparan, selisih dari 0,50 biasanya kurang dari 0,01. Latihan: Jelaskan mengapa gambler's fallacy keliru mengira 5 kali berturut-turut angka menaikkan peluang gambar pada lemparan ke-6.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi berekor sangat berat (Cauchy) yang tidak memiliki mean terhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keandalan simulasi Monte Carlo (Bab 1) dan premi rata-rata asuransi (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil masa lalu wajib 'dibalas' agar rata-rata kembali seimbang pada percobaan berikutnya.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.oreilly.com/library/view/introduction-to-probability/9781466575578/">Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Teorema Limit Pusat (Central Limit Theorem)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13B pada Bab 13 (Hukum Bilangan Besar dan Teorema Limit Pusat) adalah Teorema Limit Pusat (Central Limit Theorem).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13B, pembaca mampu menjelaskan mengapa distribusi rata-rata sampel mendekati Normal meskipun distribusi data asalnya miring atau diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat sampel i.i.d. dengan variansi terhingga, distribusi sampling X_bar_n ~ N(mu, sigma^2/n), dan peran ukuran sampel n &gt;= 30 sebagai aturan praktis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Standard Error (SE) = sigma / sqrt(n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan apakah distribusi asal sangat miring ekstrem; untuk data berekor sangat berat, butuh n jauh lebih besar daripada 30 agar rata-ratanya tampak Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waktu tunggu Eksponensial(mean=10, std=10) sangat miring kanan. Namun rata-rata dari n = 100 waktu tunggu mendekati N(10, 1^2) karena SE = 10/sqrt(100) = 1. Latihan: Berapa kali lipat sampel harus ditambah untuk memangkas standard error menjadi seperempatnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian melalui fungsi pembangkit momen (MGF) tidak diwajibkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung menuju selang kepercayaan di Buku 18–19.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara simpangan baku populasi sigma (sebaran individu) dan standard error sigma/sqrt(n) (sebaran rata-rata).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Simulasi konvergensi CLT di Python</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13C pada Bab 13 (Hukum Bilangan Besar dan Teorema Limit Pusat) adalah Simulasi konvergensi CLT di Python.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13C, pembaca mampu membangun bukti visual langsung bahwa penjumlahan sampel dari distribusi Uniform, Binomial, dan Eksponensial membentuk lonceng Normal.</p>

  <h4>Poin bahasan</h4>
  <p>Pembangkitan matriks (n_simulasi, n_sampel), rata-rata per baris, overlay kurva PDF Normal teoretis, dan inspeksi skewness.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skewness rata-rata sampel n observasi menyusut sebesar factor 1 / sqrt(n) dibanding skewness distribusi asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan histogram rata-rata sampel untuk n = 2, n = 10, n = 30, dan n = 100 dalam satu kisi 2x2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada distribusi Eksponensial (skew = 2,0), rata-rata sampel n = 4 memiliki skew ≈ 1,0, sedangkan pada n = 100 skew turun menjadi ≈ 0,20 sehingga tampak sangat simetris. Latihan: Mengapa rata-rata sampel dari distribusi Bernoulli(p=0,01) masih tampak miring pada n = 30?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode bootstrap nonparametrik secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi praktis menggunakan NumPy dari Buku 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan CLT sekali tanpa mengulanginya ribuan kali sehingga histogram tetap tampak kasar.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a>; <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Kapan CLT gagal atau lambat konvergen</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13D pada Bab 13 (Hukum Bilangan Besar dan Teorema Limit Pusat) adalah Kapan CLT gagal atau lambat konvergen.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13D, pembaca mampu mengenali risiko ketergantungan antar observasi dan ekor super berat yang merusak pendekatan Normal.</p>

  <h4>Poin bahasan</h4>
  <p>Ketergantungan deret waktu (autokorelasi), klasterisasi pengguna, serta distribusi berekor tebal (Pareto dengan alpha &lt;= 2).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika data memiliki korelasi positif antar observasi berturutan, variansi rata-rata sebenarnya jauh lebih besar daripada sigma^2/n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa independensi sumber data dan stabilitas variansi sebelum mempercayai batas normalitas 2 standard error.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gangguan jaringan massal, 1.000 klaim jatuh bersamaan dalam satu jam akibat satu kejadian bencana; menganggapnya 1.000 sampel independen membuat estimasi risiko keliru parah. Latihan: Sebutkan 2 situasi bisnis nyata di mana asumsi i.i.d. dilanggar.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode koreksi Newey-West dan teori nilai ekstrem (EVT) dibahas di buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga sikap kritis saat memodelkan risiko asuransi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung SE memakai rumus standar pada data berulang dari pelanggan yang sama.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Hukum akar kuadrat waktu dan implikasi praktis bagi sampel</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13E pada Bab 13 (Hukum Bilangan Besar dan Teorema Limit Pusat) adalah Hukum akar kuadrat waktu dan implikasi praktis bagi sampel.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13E, pembaca mampu mengukur trade-off biaya pengumpulan data terhadap penurunan ketidakpastian estimasi.</p>

  <h4>Poin bahasan</h4>
  <p>Penurunan galat proporsional terhadap 1/sqrt(n), implikasi hasil yang semakin mengecil (diminishing returns) pada penambahan sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memangkas setengah lebar interval ketidakpastian, ukuran sampel harus diperbesar 4 kali lipat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus biaya-manfaat sebelum menuntut sampel raksasa jika tambahan presisi kecil tidak lagi mengubah keputusan bisnis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan sampel survei dari n = 400 menjadi n = 1.600 menurunkan margin of error proporsi dari sekitar ±4,9% menjadi ±2,5%, tetapi membutuhkan 4 kali biaya. Latihan: Berapa sampel dibutuhkan untuk memangkas galat dari ±5% menjadi ±1%?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan power analisis A/B testing rinci dibahas di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi tolok ukur praktis pada desain riset dan pemodelan risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan menggandakan jumlah sampel akan memotong setengah ketidakpastian (padahal hanya memotong ~29%).</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Simulasi Probabilistik, Bootstrap, dan Resampling</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara memecahkan masalah peluang yang rumit secara analitik menggunakan simulasi komputer dan pustaka SciPy secara efisien.</p>

  <details>
  <summary><h3>A. Alur kerja simulasi Monte Carlo untuk keputusan bisnis</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14A pada Bab 14 (Simulasi Probabilistik, Bootstrap, dan Resampling) adalah Alur kerja simulasi Monte Carlo untuk keputusan bisnis.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14A, pembaca mampu menerjemahkan model ketidakpastian berantai menjadi simulasi ribuan skenario laba atau biaya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan distribusi input, pembangkitan sampel bervektor, evaluasi fungsi keluaran, dan pelaporan persentil risiko.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk N simulasi independen, peluang rugi diestimasi dengan mean(laba &lt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun prototipe deterministik dulu dengan angka rata-rata, baru ganti setiap variabel tak pasti dengan distribusi peluang di NumPy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laba peluncuran produk = (permintaan x margin) - biaya tetap. Jika permintaan ~ N(1000, 250^2), margin Rp50.000, dan biaya tetap Rp35 juta, simulasi 50.000 skenario menghitung peluang rugi ≈ 11,5%. Latihan: Bagaimana cara memasukkan korelasi antara harga jual dan jumlah permintaan dalam simulasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi portofolio stokastik lanjutan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada pemodelan kerugian total di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan model nilai rata-rata tunggal (flaw of averages) yang menutupi peluang rugi nyata.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>B. Pengenalan keluarga fungsi scipy.stats</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14B pada Bab 14 (Simulasi Probabilistik, Bootstrap, dan Resampling) adalah Pengenalan keluarga fungsi scipy.stats.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14B, pembaca mampu menguasai pola seragam API SciPy untuk setiap distribusi: pdf/pmf, cdf, sf, ppf, mean, var, dan rvs.</p>

  <h4>Poin bahasan</h4>
  <p>Objek distribusi beku (frozen distribution), konsistensi argumen loc dan scale, serta pengecekan dukungan numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dist = stats.norm(loc=mu, scale=sigma) membungkus parameter sekali agar bisa dipanggil berulang: dist.cdf(), dist.ppf(), dist.rvs(size=...).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi arti parameter pada dokumentasi resmi SciPy (terutama expon, gamma, dan lognorm) sebelum menjalankan perhitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membandingkan probabilitas ekor atas, gunakan dist.sf(x) alih-alih 1 - dist.cdf(x) guna menjaga presisi titik mengambang pada peluang sangat kecil seperti 10^{-8}. Latihan: Sebutkan fungsi SciPy yang tepat untuk mengambil sampel acak dari distribusi Binomial.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi MLE otomatis dist.fit() dibahas secara hati-hati di subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kotak perkakas komputasi standar bagi seluruh distribusi Bab 5–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerka-nerka urutan parameter posisional fungsi distribusi SciPy tanpa menyebut nama argumen.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>C. Mencocokkan distribusi teoretis ke data empiris</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14C pada Bab 14 (Simulasi Probabilistik, Bootstrap, dan Resampling) adalah Mencocokkan distribusi teoretis ke data empiris.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14C, pembaca mampu menguji kesesuaian beberapa kandidat distribusi terhadap data historis secara visual dan kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <p>Histogram ber-density=True vs PDF, Q-Q plot, serta penggunaan scipy.stats.fit secara sadar konteks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangan pernah memilih distribusi hanya dari skor kecocokan terkecil tanpa memikirkan sifat domain (positif, diskrit, ekor berat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saring kandidat sesuai domain dulu, overlay kurva PDF kandidat ke histogram data, dan periksa kesesuaian di area ekor keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan Normal vs Lognormal pada data klaim asuransi positif: kurva Normal meluber ke nilai negatif sementara Lognormal tepat berhenti di 0 dan mengikuti ekor kanan panjang. Latihan: Mengapa pemeriksaan ekor lebih krusial daripada puncak kurva pada manajemen risiko?</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria seleksi AIC/BIC lengkap dibahas di buku pemodelan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan parameter input realistis untuk studi kasus Bab 15–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih distribusi rumit berparameter banyak yang meniru derau sampel masa lalu secara berlebihan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>D. Metode resampling bootstrap untuk ketidakpastian empiris</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14D pada Bab 14 (Simulasi Probabilistik, Bootstrap, dan Resampling) adalah Metode resampling bootstrap untuk ketidakpastian empiris.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14D, pembaca mampu menaksir sebaran metrik tidak standar seperti median atau persentil ke-95 tanpa asumsi distribusi Normal.</p>

  <h4>Poin bahasan</h4>
  <p>Penarikan sampel ulang dengan pengembalian berukuran N yang sama, ribuan replikasi bootstrap, dan rentang persentil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang bootstrap persentil 95% diambil dari [quantile(0.025), quantile(0.975)] statistik replikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pengacakan ulang menghormati struktur kelompok (jika data berpasangan atau berkelompok per pelanggan, resample ID pelanggannya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 200 waktu pengiriman miring dengan median 3,4 hari, 5.000 kali bootstrap menghasilkan rentang 95% bagi median antara 3,1 dan 3,8 hari. Latihan: Mengapa ukuran sampel tiap replikasi bootstrap harus sama dengan ukuran dataset asli N?</p>

  <h4>Batas Cakupan</h4>
  <p>Bootstrap bias-corrected accelerated (BCa) hanya disinggung sebagai opsi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif fleksibel ketika rumus analitik standard error tidak tersedia.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan bootstrap pada sampel sangat kecil (mis. N = 6) dan mengira hasilnya mencakup seluruh variasi ekstrem populasi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>E. Uji sensitivitas asumsi dan analisis skenario</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14E pada Bab 14 (Simulasi Probabilistik, Bootstrap, dan Resampling) adalah Uji sensitivitas asumsi dan analisis skenario.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14E, pembaca mampu mengukur seberapa besar keluaran probabilistik berubah ketika prior atau parameter input digeser secara wajar.</p>

  <h4>Poin bahasan</h4>
  <p>Uji skenario dasar/optimis/pesimis, variasi parameter satu per satu, dan identifikasi input paling berpengaruh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model yang kokoh mempertahankan kesimpulan keputusan yang sama pada rentang asumsi wajar di sekitar estimasi utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan tabel sensitivitas yang menunjukkan peluang gagal atau nilai harapan saat parameter kunci diubah ±20%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika peluang klaim dinaikkan dari 3% menjadi 4%, cadangan risiko yang dibutuhkan melonjak 33% sehingga perusahaan perlu meninjau ulang tarif premi. Latihan: Buat rancangan uji sensitivitas sederhana bagi prior Beta pada Bab 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas global Sobol berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas dan kejujuran analisis risiko pada Bab 15–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan satu titik angka asumsi (mis. lambda = 4,0) sebagai kebenaran mutlak tanpa menguji deviasinya.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Probabilitas: Risiko, Asuransi, dan Keuangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori nilai harapan, distribusi Poisson, Lognormal, dan Bayes secara konkret pada pemodelan risiko bisnis dan industri asuransi.</p>

  <details>
  <summary><h3>A. Model frekuensi–severitas klaim asuransi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15A pada Bab 15 (Aplikasi Probabilitas: Risiko, Asuransi, dan Keuangan) adalah Model frekuensi–severitas klaim asuransi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15A, pembaca mampu memecah total kerugian portofolio menjadi dua komponen terpisah: berapa kali klaim terjadi dan seberapa besar tiap klaim.</p>

  <h4>Poin bahasan</h4>
  <p>Frekuensi N ~ Poisson/Binomial, severitas X_i ~ Lognormal/Gamma, dan total kerugian agregat S = sum_{i=1}^N X_i.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan asumsi independen: E[S] = E[N] E[X] dan Var(S) = E[N] Var(X) + Var(N) (E[X])^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi model frekuensi dan severitas secara terpisah menggunakan data historis, lalu gabungkan lewat simulasi Monte Carlo untuk melihat ekor kerugian total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio memiliki klaim tahunan N ~ Pois(10) dengan severitas rata-rata Rp15 juta dan std Rp20 juta. Total ekspektasi kerugian adalah 10 x Rp15 juta = Rp150 juta. Latihan: Hitung simpangan baku total kerugian menggunakan rumus Var(S) di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model kopula ketergantungan bencana ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Poisson (Bab 7), Lognormal (Bab 8), dan Adam's Law (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan rata-rata klaim dengan rata-rata severitas saja tanpa memodelkan variasi ekor kerugian ekstrem.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Penetapan premi murni dan manfaat hukum bilangan besar</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15B pada Bab 15 (Aplikasi Probabilitas: Risiko, Asuransi, dan Keuangan) adalah Penetapan premi murni dan manfaat hukum bilangan besar.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15B, pembaca mampu memahami mengapa pengumpulan risiko (risk pooling) membuat perusahaan asuransi mampu menanggung kerugian individu.</p>

  <h4>Poin bahasan</h4>
  <p>Premi murni (expected loss), margin biaya &amp; risiko, serta penurunan risiko per polis saat jumlah nasabah N membesar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku kerugian rata-rata per polis menyusut sebanding dengan 1 / sqrt(N) bila klaim antar nasabah independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan volatilitas rasio klaim pada portofolio kecil (N = 50 polis) vs portofolio besar (N = 5.000 polis) lewat simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu polis dengan peluang klaim 2% sebesar Rp100 juta memiliki ekspektasi Rp2 juta namun std Rp14 juta (7x premi). Dalam 10.000 polis independen, std per polis turun drastis menjadi Rp140.000 (7% premi). Latihan: Kapan manfaat risk pooling runtuh (mis. risiko gempa bumi satu kota)?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan tarif aktuaria regulasi formal berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Hukum Bilangan Besar (Bab 13) dengan ekonomi risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan jumlah polis pada wilayah yang sama lalu mengira risiko bencana massal ikut menghilang.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Value at Risk (VaR) dan Expected Shortfall (CVaR)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15C pada Bab 15 (Aplikasi Probabilitas: Risiko, Asuransi, dan Keuangan) adalah Value at Risk (VaR) dan Expected Shortfall (CVaR).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15C, pembaca mampu mengukur risiko ekor menggunakan kuantil kerugian ekstrem serta rata-rata kerugian di luar batas tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>VaR pada tingkat keyakinan 95%/99% (menggunakan PPF), keterbatasan VaR yang mengabaikan besarnya kerugian di atas ambang, dan CVaR/Expected Shortfall.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>VaR_alpha = kuantil ke-alpha dari distribusi kerugian L; ES_alpha = E[L | L &gt;= VaR_alpha].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari hasil simulasi 50.000 skenario kerugian, hitung VaR_95 = np.quantile(L, 0.95) dan ES_95 = L[L &gt;= VaR_95].mean().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika VaR 95% satu bulan adalah Rp50 juta namun ES 95% mencapai Rp95 juta, artinya pada 5% bulan terburuk rata-rata kerugian hampir dua kali lipat batas VaR. Latihan: Jelaskan mengapa dua produk dengan VaR 95% identik bisa memiliki risiko kebangkrutan sangat berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Kepatuhan perbankan Basel III di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung konsep kuantil (Bab 4) dan simulasi (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan VaR 95% = Rp50 juta sebagai 'kerugian terbesar yang mungkin terjadi' padahal masih ada 5% peluang melampauinya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>D. Diversifikasi risiko dan peran korelasi antar aset</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15D pada Bab 15 (Aplikasi Probabilitas: Risiko, Asuransi, dan Keuangan) adalah Diversifikasi risiko dan peran korelasi antar aset.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15D, pembaca mampu menunjukkan secara matematis bagaimana menggabungkan dua aset yang tidak berkorelasi sempurna menekan volatilitas total.</p>

  <h4>Poin bahasan</h4>
  <p>Portofolio berbobot w_1 dan w_2, rumus variansi portofolio dua aset, serta dampak rho = +1, 0, dan -1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(w_1 R_1 + w_2 R_2) = w_1^2 s_1^2 + w_2^2 s_2^2 + 2 w_1 w_2 rho s_1 s_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung simpangan baku gabungan untuk berbagai nilai korelasi rho untuk melihat kapan manfaat diversifikasi terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua aset independen (rho = 0) dengan std masing-masing 20% dan bobot 50/50 menghasilkan std portofolio sqrt(0,25*0,04 + 0,25*0,04) ≈ 14,1%, turun hampir 30% dibanding aset tunggal. Latihan: Berapa std portofolio bila rho = -1 pada contoh tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi frontier efisien Markowitz multi-aset dibahas di buku keuangan kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung kovariansi dan korelasi dari Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebar modal ke 10 aset yang sebenarnya semua bergerak searah (rho ≈ 0,95) dan mengira portofolio sudah terdiversifikasi.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>E. Pengambilan keputusan berbasis nilai harapan dan kerugian asimetris</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15E pada Bab 15 (Aplikasi Probabilitas: Risiko, Asuransi, dan Keuangan) adalah Pengambilan keputusan berbasis nilai harapan dan kerugian asimetris.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15E, pembaca mampu memilih tindakan optimal ketika biaya kesalahan positif palsu dan negatif palsu berbeda jauh.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks payoff/biaya keputusan, ambang probabilitas optimal (Bayes decision rule), dan intuisi utilitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih tindakan a yang meminimalkan ekspektasi kerugian E[Loss(a, theta) | data].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan biaya bisnis dari tiap skenario (mis. rugi Rp500.000 jika melewatkan fraud vs Rp10.000 jika verifikasi manual), lalu turunkan ambang peluang p*.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika memblokir transaksi sah merugikan Rp20.000 tetapi meloloskan fraud merugikan Rp1.000.000, ambang verifikasi optimal berada sekitar p* = 20.000 / 1.020.000 ≈ 1,96%, jauh di bawah 50%. Latihan: Bagaimana ambang berubah bila biaya verifikasi turun menjadi Rp5.000?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori utilitas von Neumann-Morgenstern penuh berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan posterior Bayes (Bab 3 &amp; 12) dengan aksi bisnis konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Secara otomatis menggunakan ambang batas 0,50 pada setiap keputusan risiko tanpa menghitung biaya kesalahan.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Probabilitas dalam AI dan Pembelajaran Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana konsep peluang, Bayes, dan distribusi menjadi fondasi teknis bagi algoritma AI sehari-hari mulai dari klasifikasi teks hingga evaluasi model.</p>

  <details>
  <summary><h3>A. Klasifikasi Naive Bayes dan asumsi independensi bersyarat</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16A pada Bab 16 (Aplikasi Probabilitas dalam AI dan Pembelajaran Mesin) adalah Klasifikasi Naive Bayes dan asumsi independensi bersyarat.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16A, pembaca mampu memahami cara kerja klasifikasi teks atau spam berbasis Teorema Bayes dengan fitur kata.</p>

  <h4>Poin bahasan</h4>
  <p>Skor log-posterior untuk mencegah underflow, asumsi independensi fitur bersyarat terhadap kelas, dan Laplacian smoothing.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(kelas | kata_1..kata_k) proporsional terhadap P(kelas) * prod_i P(kata_i | kelas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan penjumlahan logaritma probabilitas alih-alih perkalian langsung untuk mencegah angka menyusut menjadi 0,0 di komputer; tambahkan +1 smoothing untuk kata baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah kata tidak pernah muncul pada email sah (peluang = 0), perkalian langsung memusnahkan seluruh skor kelas; Laplace smoothing (alpha=1) menjaga peluang tetap positif kecil. Latihan: Mengapa asumsi independensi kata 'tidak' dan 'enak' dilanggar tetapi Naive Bayes tetap bekerja baik untuk banyak tugas klasifikasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi penuh library scikit-learn dibahas di buku pembelajaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Teorema Bayes (Bab 3) dan independensi bersyarat (Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan ratusan peluang kecil secara mentah sehingga mengalami floating-point underflow ke angka 0.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/naive_bayes.html">Dokumentasi Resmi scikit-learn: Naive Bayes</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>B. Penaksiran Maximum Likelihood (MLE) vs Maximum A Posteriori (MAP)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16B pada Bab 16 (Aplikasi Probabilitas dalam AI dan Pembelajaran Mesin) adalah Penaksiran Maximum Likelihood (MLE) vs Maximum A Posteriori (MAP).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16B, pembaca mampu membandingkan estimasi parameter murni dari data melawan estimasi yang diredam oleh prior.</p>

  <h4>Poin bahasan</h4>
  <p>Log-likelihood, peran prior sebagai regularisasi implisit, dan hubungan MAP dengan regularisasi Ridge/L2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MLE memaksimalkan P(data | theta); MAP memaksimalkan P(data | theta) * P(theta).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan MAP (atau prior lemah) ketika data fitur langka rentan menghasilkan estimasi ekstrem 0% atau 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada iklan baru dengan 2 klik dari 2 tayangan, MLE menaksir CTR = 100% (terlalu yakin). Dengan prior Beta(1, 19), estimasi MAP menjadi lebih realistis sekitar 10%. Latihan: Jelaskan hubungan antara prior Gaussian dan regularisasi L2 pada regresi linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan gradien optimasi MLE lanjutan dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan inferensi konjugat Bab 12 dengan pelatihan model AI.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka MLE dari sampel sangat kecil sudah mewakili performa jangka panjang sebuah model.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>C. Entropi, cross-entropy, dan ketidakpastian prediksi model</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16C pada Bab 16 (Aplikasi Probabilitas dalam AI dan Pembelajaran Mesin) adalah Entropi, cross-entropy, dan ketidakpastian prediksi model.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16C, pembaca mampu memahami mengapa loss function klasifikasi AI modern berbentuk log-loss (cross-entropy).</p>

  <h4>Poin bahasan</h4>
  <p>Entropi Shannon sebagai ukuran ketidakpastian, penalti tajam pada prediksi yakin namun salah, dan kalibrasi peluang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Log-loss satu observasi biner = -[y ln(p) + (1-y) ln(1-p)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi probabilitas keluaran model dengan log-loss atau Brier score selain akurasi agar kualitas keyakinan prediksi ikut terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kejadian sebenarnya y = 1, prediksi p = 0,9 memberi penalti -ln(0,9) ≈ 0,105, sedangkan prediksi terlalu yakin namun keliru p = 0,01 memberi penalti -ln(0,01) ≈ 4,605 (44x lebih berat). Latihan: Hitung log-loss jika model selalu menebak netral p = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pengkodean informasi Huffman tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani distribusi Bernoulli menuju evaluasi model AI modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa akurasi ambang 0,5 dan mengabaikan model yang terlalu percaya diri namun salah kalibrasi.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>D. Kalibrasi probabilitas keluaran model AI</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16D pada Bab 16 (Aplikasi Probabilitas dalam AI dan Pembelajaran Mesin) adalah Kalibrasi probabilitas keluaran model AI.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16D, pembaca mampu memastikan bahwa saat model memprediksi peluang 70%, kira-kira 70% dari kasus tersebut benar-benar terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Reliability diagram (kurva kalibrasi), under-confident vs over-confident, dan dampaknya pada keputusan berbasis expected value.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model terkalibrasi baik memenuhi P(Y = 1 | p_hat = q) ≈ q untuk seluruh rentang q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan skor prediksi ke dalam 10 bin kuantil, lalu plot rata-rata prediksi tiap bin melawan proporsi aktual kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model deteksi kredit memprediksi risiko gagal bayar 20% pada 500 pengajuan, namun aktual gagal bayar hanya 8% (terlalu pesimis). Memakainya langsung pada harga bunga akan membuat perusahaan kehilangan nasabah baik. Latihan: Sebutkan 1 tanda visual pada kurva kalibrasi jika model terlalu percaya diri.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode kalibrasi Platt scaling dan isotonic regression dibahas ringkas di buku ML.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan skor AI saat dipakai pada aturan keputusan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua skor output [0, 1] dari algoritma klasifikasi otomatis merupakan probabilitas terkalibrasi.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/calibration.html">Dokumentasi Resmi scikit-learn: Probability Calibration</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Multi-Armed Bandit dan eksplorasi-eksploitasi Bayesian</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16E pada Bab 16 (Aplikasi Probabilitas dalam AI dan Pembelajaran Mesin) adalah Multi-Armed Bandit dan eksplorasi-eksploitasi Bayesian.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16E, pembaca mampu memahami algoritma Thompson Sampling sebagai cara cerdas membagi trafik eksperimen secara adaptif.</p>

  <h4>Poin bahasan</h4>
  <p>Dilema eksplorasi vs eksploitasi, pembaruan Beta-Binomial untuk tiap opsi (lengan), dan pengambilan sampel acak dari posterior.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di setiap putaran, tarik satu sampel theta_j ~ Posterior_j untuk setiap opsi j lalu pilih opsi dengan nilai sampel tertinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan simulasi dua varian dengan konversi berbeda untuk mengamati bagaimana Thompson Sampling otomatis mengalirkan lebih banyak trafik ke varian unggul seiring waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kampanye dua desain spanduk, jika Varian A memiliki 12 klik/100 tayang dan Varian B 4 klik/100 tayang, sampel dari Beta(13,89) jauh lebih sering mengalahkan Beta(5,97) sehingga alokasi tayang bergeser alami ke Varian A. Latihan: Kapan A/B testing klasik tetap lebih tepat dipakai daripada bandit adaptif?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori regret bounds algoritmik UCB berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung pasangan Beta-Binomial (Bab 12) ke optimasi AI real-time.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih rata-rata tertinggi sejak hari pertama tanpa eksplorasi sehingga terjebak pada opsi yang awalnya beruntung.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu Penalaran Probabilistik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji seluruh konsep buku melalui dua studi kasus nyata end-to-end yang memadukan simulasi Python, pembaruan Bayes, dan analisis keputusan.</p>

  <details>
  <summary><h3>A. Studi kasus 1: analisis reliabilitas dan cadangan downtime layanan cloud</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17A pada Bab 17 (Studi Kasus Terpadu Penalaran Probabilistik) adalah Studi kasus 1: analisis reliabilitas dan cadangan downtime layanan cloud.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17A, pembaca mampu memodelkan frekuensi gangguan server, durasi perbaikan, dan peluang pelanggaran SLA bulanan.</p>

  <h4>Poin bahasan</h4>
  <p>Kedatangan gangguan Poisson, durasi perbaikan Lognormal/Eksponensial, simulasi 12 bulan, dan perhitungan denda ekspektasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total downtime bulanan = sum_{i=1}^N D_i, dengan N jumlah insiden dan D_i durasi insiden ke-i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangkitkan N insiden per bulan untuk 50.000 simulasi bulan, jumlahkan durasi tiap insiden, lalu hitung proporsi bulan yang melanggar SLA (mis. &gt; 43 menit untuk 99,9%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan rata-rata lambda = 1,5 insiden/bulan dan durasi rata-rata 20 menit per insiden, rata-rata downtime 30 menit terlihat lolos SLA 99,9% (43,2 menit), namun simulasi mengungkap ~31% bulan tetap melanggar SLA akibat variasi acak. Latihan: Bagaimana penurunan durasi perbaikan rata-rata menjadi 10 menit mengubah peluang pelanggaran SLA?</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur failover cloud dan SRE produksi dibahas di rumpun rekayasa sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan distribusi Poisson (Bab 7), Eksponensial (Bab 9), dan simulasi (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan rata-rata insiden x rata-rata durasi lalu menyimpulkan SLA pasti aman setiap bulan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 1: keputusan investasi redundansi berbasis expected loss</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17B pada Bab 17 (Studi Kasus Terpadu Penalaran Probabilistik) adalah Studi kasus 1: keputusan investasi redundansi berbasis expected loss.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17B, pembaca mampu membandingkan biaya menambah server cadangan melawan penurunan ekspektasi denda SLA.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurangan laju kegagalan, evaluasi selisih nilai harapan biaya total, dan analisis titik impas (break-even).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan layak jika (biaya tambahan redundansi) &lt; (penurunan E[denda SLA]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan ulang simulasi dengan parameter baru pasca-redundansi, bandingkan kedua distribusi total biaya, dan periksa pula persentil ke-95.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika server cadangan berbiaya Rp8 juta/bulan menurunkan ekspektasi denda dari Rp14 juta menjadi Rp3 juta/bulan, investasi menghemat rata-rata Rp3 juta/bulan bersih sekaligus memangkas risiko lonjakan. Latihan: Sebutkan 1 faktor non-finansial yang membuat perusahaan tetap memilih redundansi walau titik impasnya tipis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas depresiasi akuntansi dan pajak perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan pengambilan keputusan asimetris dari Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan penghematan denda di skenario terburuk sambil mengabaikan peluang terjadinya skenario tersebut.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 2: estimasi Bayesian tingkat retur produk baru</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17C pada Bab 17 (Studi Kasus Terpadu Penalaran Probabilistik) adalah Studi kasus 2: estimasi Bayesian tingkat retur produk baru.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17C, pembaca mampu memperkirakan tingkat retur produk e-commerce saat data penjualan minggu pertama masih sedikit.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan prior Beta informatif dari kategori historis, pembaruan berurutan harian, dan interval kredibel 95%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Posterior hari ke-t: Beta(alpha_0 + total_retur_t, beta_0 + total_kirim_t - total_retur_t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pergeseran mean posterior dan lebar selang kredibel dari hari ke-1 sampai hari ke-30 untuk memantau kapan ketidakpastian cukup sempit bagi keputusan stok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rata-rata kategori historis memiliki retur 8% sehingga prior diset Beta(4, 46). Pada minggu pertama terjadi 5 retur dari 20 kiriman (25% mentah); posterior naik menjadi Beta(9, 61) dengan mean ≈ 12,9% (tidak langsung panik ke 25%). Latihan: Hitung mean posterior bila 200 kiriman berikutnya mencatat 40 retur.</p>

  <h4>Batas Cakupan</h4>
  <p>Model kausal penyebab retur tidak dibahas di studi kasus ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3, Bab 12, dan kewaspadaan terhadap sampel kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghakimi performa produk baru langsung dari persentase mentah 5 hari pertama yang berukuran sampel mini.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 2: mendeteksi perubahan laju retur dengan uji prediktif</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17D pada Bab 17 (Studi Kasus Terpadu Penalaran Probabilistik) adalah Studi kasus 2: mendeteksi perubahan laju retur dengan uji prediktif.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17D, pembaca mampu menilai apakah lonjakan keluhan kualitas pada satu batch produksi merupakan kebetulan atau masalah nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan P(retur &gt;= k_aktual | model normal) memakai Binomial/Beta-Binomial prediktif dan pelaporan bukti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang ekor ekstrem kecil (mis. &lt; 1%) memberi sinyal kuat bahwa batch perlu ditahan dan diaudit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan angka retur batch baru terhadap distribusi prediksi dari batch normal masa lalu, termasuk ketidakpastian parameternya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batch 100 unit, jika model historis memprediksi tingkat retur 8%, peluang melihat &gt;= 18 retur secara kebetulan sangat kecil (~0,001 atau 0,1%) sehingga inspeksi mutu batch segera dibenarkan. Latihan: Mengapa angka 18 retur dari 100 unit lebih meyakinkan daripada 2 retur dari 10 unit (meski sama-sama ~20%)?</p>

  <h4>Batas Cakupan</h4>
  <p>Peta kendali mutu industri SPC dibahas mendalam di buku rekayasa kualitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan inferensi Bayesian ke pengendalian kualitas operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan ukuran sampel saat membandingkan tingkat retur antar batch.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>E. Audit kesalahan penalaran dan batasan model pada kedua studi kasus</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17E pada Bab 17 (Studi Kasus Terpadu Penalaran Probabilistik) adalah Audit kesalahan penalaran dan batasan model pada kedua studi kasus.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17E, pembaca mampu merangkum asumsi tersembunyi mana yang paling rentan meleset di lapangan sebelum rekomendasi diajukan.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar asumsi i.i.d., stasioneritas laju lambda, independensi severitas vs frekuensi, dan ketergantungan pada data historis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi risiko model mencegah ketergantungan buta terhadap keluaran angka komputer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu blok singkat 'Kapan model ini bisa salah?' untuk setiap rekomendasi berbasis simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model SLA mengasumsikan dua insiden independen, padahal saat penyedia jaringan utama putus, seluruh server di zona yang sama tumbang serentak. Latihan: Sebutkan satu asumsi paling rapuh pada studi kasus estimasi retur produk baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata kelola risiko model perbankan formal berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup reflektif sebelum sintesis keseluruhan di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka presisi desimal tinggi (mis. 31,482%) yang memberi kesan kepastian palsu pada model berparameter estimasi.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Probabilitas, Referensi Cepat, dan Peta Lanjut</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum peta seluruh distribusi yang dipelajari, kesalahan penalaran paling sering terjadi, serta jembatan belajar menuju visualisasi data dan pemodelan lanjutan.</p>

  <details>
  <summary><h3>A. Peta pemilihan distribusi: diskrit vs kontinu</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18A pada Bab 18 (Sintesis Probabilitas, Referensi Cepat, dan Peta Lanjut) adalah Peta pemilihan distribusi: diskrit vs kontinu.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18A, pembaca mampu menyediakan panduan satu halaman untuk mencocokkan fenomena bisnis ke distribusi peluang yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Bernoulli/Binomial (sukses biner), Hipergeometrik (tanpa pengembalian), Geometrik (tunggu ke-1), Poisson (hitungan interval), Eksponensial/Gamma (waktu tunggu), Normal/Lognormal, Beta (proporsi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan distribusi selalu dimulai dari support (diskrit/kontinu, batas bawah-atas) dan mekanisme pembangkit data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga saringan berurutan: jenis bilangan, keberadaan batas maksimum n tetap, dan kemencengan/ekor berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nominal transaksi positif miring -&gt; Lognormal; jumlah transaksi per jam -&gt; Poisson; tingkat klik [0,1] -&gt; Beta; selisih dua sampel besar -&gt; Normal. Latihan: Tentukan pasangan distribusi paling cocok untuk memodelkan jumlah klaim dan besar klaim asuransi kesehatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi khusus seperti Cauchy, t-Student, dan Chi-Square dibahas pada Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh Bab 4–12 menjadi lembar acuan praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih distribusi hanya karena paling familier (selalu Normal) tanpa memeriksa domain nilai variabel.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a></p>
  </details>

  <details>
  <summary><h3>B. Tujuh jebakan penalaran probabilitas paling mahal</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18B pada Bab 18 (Sintesis Probabilitas, Referensi Cepat, dan Peta Lanjut) adalah Tujuh jebakan penalaran probabilitas paling mahal.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18B, pembaca mampu mengulang daftar periksa kesalahan kognitif dan teknis yang sering mengacaukan keputusan berbasis data.</p>

  <h4>Poin bahasan</h4>
  <p>Tukar P(A|B) vs P(B|A), base-rate neglect, flaw of averages, gambler's fallacy, salah anggap independen, campur std vs SE, dan abai ekor berat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali satu jebakan penalaran sering kali jauh lebih berdampak bagi keputusan daripada menghafal rumus integral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa 7 poin ini sebagai audit wajib sebelum menyetujui angka peluang dalam presentasi atau model bisnis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika vendor mengklaim detektor anomali akurat 99%, tanyakan segera prevalensi anomali sesungguhnya (base rate) untuk menghitung PPV asli. Latihan: Pilih 2 jebakan dari daftar di atas yang paling sering Anda jumpai di berita atau pekerjaan sehari-hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bias kognitif di luar konteks penalaran peluang.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum benang merah peringatan dari Bab 2–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan intuisi cepat untuk masalah peluang bersyarat tanpa menggambar pohon atau tabel frekuensi.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>C. Kumpulan pola kode SciPy dan NumPy esensial</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18C pada Bab 18 (Sintesis Probabilitas, Referensi Cepat, dan Peta Lanjut) adalah Kumpulan pola kode SciPy dan NumPy esensial.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18C, pembaca mampu merangkum potongan kode simulasi dan distribusi yang paling sering dipakai ulang dalam analisis harian.</p>

  <h4>Poin bahasan</h4>
  <p>Konstruksi frozen dist, perbedaan cdf/sf/ppf, pembaruan Beta-Binomial &amp; Gamma-Poisson, serta simulasi Monte Carlo bervektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyimpan pola teruji dalam satu modul kecil mengurangi kesalahan penulisan argumen scale/rate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu pemeriksaan assertion sederhana (jumlah PMF = 1, parameter positif) di dalam skrip probabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memanggil stats.expon(scale=1/lam).sf(t) menjamin konsistensi makna parameter laju tanpa salah tukar scale. Latihan: Tulis 4 baris Python untuk menghitung mean, std, dan selang kredibel 90% dari posterior Beta(15, 35).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan referensi penuh dokumentasi resmi SciPy.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan praktis ke proyek Python pribadi pembaca.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus distribusi dari ingatan tanpa menguji titik batas atau membandingkan hasil dengan simulasi Monte Carlo.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

  <details>
  <summary><h3>D. Mengomunikasikan ketidakpastian kepada pembaca nonteknis</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18D pada Bab 18 (Sintesis Probabilitas, Referensi Cepat, dan Peta Lanjut) adalah Mengomunikasikan ketidakpastian kepada pembaca nonteknis.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18D, pembaca mampu menerjemahkan angka probabilitas, selang kredibel, dan skenario risiko menjadi bahasa keputusan yang jernih.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan frekuensi alami ('3 dari 100 kasus'), penyajian rentang alih-alih angka tunggal, dan grafik kepadatan yang bersih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa 'kemungkinan sekitar 20% hingga 35%' lebih jujur dan mudah ditindaklanjuti daripada 'probabilitas eksak 27,43%'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari jargon teknis berlebihan saat presentasi eksekutif; sajikan skenario tipikal, skenario buruk (persentil 90/95), serta tindakan mitigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah kalimat 'P(delay &gt; 3 hari) = 0,18' menjadi 'kira-kira 18 dari setiap 100 pengiriman berisiko terlambat lebih dari 3 hari' langsung memperjelas skala masalah operasional. Latihan: Terjemahkan hasil selang kredibel Beta 95% [11,7%, 26,7%] menjadi satu kalimat laporan untuk manajer produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik desain dashboard visual BI dibahas pada Buku 24–26.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan antara hitungan matematis dan dampak nyata di organisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan lebar ketidakpastian agar terdengar lebih yakin di hadapan pemangku kepentingan.</p>

  <p><strong>Sumber:</strong> <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a></p>
  </details>

  <details>
  <summary><h3>E. Peta belajar lanjutan di rumpun sains data</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18E pada Bab 18 (Sintesis Probabilitas, Referensi Cepat, dan Peta Lanjut) adalah Peta belajar lanjutan di rumpun sains data.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18E, pembaca mampu memilih buku berikutnya sesuai minat: visualisasi BI, pemodelan statistik, atau kecerdasan buatan.</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan ke Buku 18–21 (statistika, regresi, A/B testing), Buku 22 (Pandas &amp; NumPy), serta rumpun Visualisasi Data &amp; BI (Buku 24+).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fondasi probabilitas yang kokoh mempercepat pemahaman hampir seluruh algoritma pembelajaran mesin dan inferensi kausal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji penguasaan melalui satu proyek mini: pilih satu keputusan berisiko nyata, bangun simulasi Monte Carlo Python, sertakan pembaruan Bayes bila ada data baru, dan tulis laporan satu halaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang ingin menyajikan temuan probabilistik secara interaktif kepada tim bisnis dapat langsung melanjutkan ke Buku 24 pada rumpun Visualisasi Data dan Business Intelligence. Latihan: Tentukan 1 topik di buku ini yang ingin Anda terapkan minggu ini pada data pekerjaan atau hobi Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Silabus rinci buku rumpun berikutnya berada di dokumen blueprint masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 23 sekaligus menutup seluruh rangkaian inti Sains Data dan Statistika Terapan (Buku 18–23).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada pemahaman rumus teoretis tanpa pernah mensimulasikan atau menerapkannya pada satu kasus nyata.</p>

  <p><strong>Sumber:</strong> <a href="https://projects.iq.harvard.edu/stat110/home">Harvard Stat 110: Introduction to Probability (Blitzstein &amp; Hwang)</a>; <a href="https://allendowney.github.io/ThinkBayes2/">Think Bayes, 2nd Edition (Allen B. Downey)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/stats.html">Dokumentasi Resmi SciPy scipy.stats</a></p>
  </details>

</details>
