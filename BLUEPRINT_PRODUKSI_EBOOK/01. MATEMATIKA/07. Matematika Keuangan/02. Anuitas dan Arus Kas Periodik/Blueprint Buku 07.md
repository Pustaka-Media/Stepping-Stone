<h1>Anuitas di Muka dan Anuitas Ditunda</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> anuitas di muka (annuity-due) dan anuitas ditunda (deferred annuity) - termasuk rumus nilai sekarang, nilai akhir, pembayaran m-kali per tahun, penempatan pembayaran pertama pada k+1 periode setelah akhir penundaan, serta konversi antar jenis anuitas; anuitas level biasa (annuity-immediate) menjadi milik Buku 06, anuitas bertumbuh, variabel, dan perpetuitas menjadi milik Buku 08, penyeimbangan arus kas bertanggal menjadi milik Buku 09, dan konversi tingkat bunga murni menjadi milik Buku 03-04.</p>

<details>
<summary><h2>Bab 1: Pengantar Anuitas di Muka (Annuity-Due) dan Perbedaan Waktu Arus Kas</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi pembayaran yang dilakukan di awal setiap periode (t = 0, 1, ..., n-1) dibandingkan di akhir setiap periode pada anuitas biasa.</p>
  <details>
  <summary><h3>A. Anatomi arus kas anuitas di muka pada garis waktu</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi setiap pembayaran mulai dari t = 0 hingga t = n - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar garis waktu anuitas di muka n periode dan membedakannya dari anuitas biasa.</p>
  <h4>Poin bahasan</h4><p>Pembayaran pertama di t = 0; pembayaran terakhir di t = n - 1; akhir kontrak di t = n; tidak ada pembayaran di t = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Anuitas di muka (annuity-due) adalah rangkaian n pembayaran sama besar R pada waktu t = 0, 1, 2, ..., n - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai n titik pembayaran di awal tiap interval [t, t+1]. Rujukan: Kellison (2009) §3.3; Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Sewa apartemen Rp5.000.000 per bulan selama 12 bulan dibayar tiap awal bulan. Pembayaran terjadi di t = 0, 1, ..., 11 dan masa huni berakhir di t = 12. Latihan: gambarkan garis waktu premi asuransi tahunan selama 5 tahun yang dibayar di muka.</p>
  <h4>Batas Cakupan</h4><p>Anuitas biasa (pembayaran di t = 1, ..., n) telah dibahas tuntas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan visual seluruh perhitungan Bab 2 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pembayaran ke-n di t = n sehingga total menjadi n + 1 pembayaran.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kontrak nyata: sewa, premi asuransi, dan tabungan awal bulan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa model anuitas di muka sangat dominan di dunia bisnis dan keuangan pribadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kontrak mana yang memakai konvensi pembayaran di muka dan mana yang di akhir periode.</p>
  <h4>Poin bahasan</h4><p>Sewa properti/leasing kendaraan; premi asuransi jiwa dan kesehatan; setoran rutin awal bulan; cicilan kredit (biasanya akhir periode).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip penentuan: tanyakan apakah hak guna atau perlindungan baru berlaku setelah pembayaran pertama dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa teks kontrak untuk frasa payable in advance, at the beginning of each period, atau dibayar di muka. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Cicilan KPR biasanya di akhir bulan (annuity-immediate), sedangkan sewa kantor dan premi asuransi tahunan hampir selalu di awal periode (annuity-due). Latihan: klasifikasikan 4 skenario kontrak ke dalam annuity-due atau annuity-immediate.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi akuntansi sewa PSAK/IFRS secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melatih kepekaan membaca soal cerita di dunia nyata maupun ujian aktuaria.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua cicilan bulanan selalu bertipe anuitas biasa.</p>
  </details>
  <details>
  <summary><h3>C. Notasi aktuaria standar: ä_{n|} dan s̈_{n|}</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan simbol dua titik di atas (diaeresis) yang membedakan anuitas di muka dari anuitas biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menuliskan notasi aktuaria nilai sekarang dan nilai akhir anuitas di muka secara tepat.</p>
  <h4>Poin bahasan</h4><p>Makna ä_{n|i} (PV di t = 0) dan s̈_{n|i} (FV di t = n); tanggal valuasi masing-masing simbol.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|i} = PV di t = 0 untuk pembayaran 1 pada t = 0, ..., n-1; s̈_{n|i} = FV di t = n untuk pembayaran yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tanggal akhir valuasi s̈_{n|i} berada satu periode setelah pembayaran terakhir (di t = n). Rujukan: Kellison (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 pembayaran sebesar Rp1 di t = 0, 1, 2, 3: nilai di t = 0 adalah ä_{4|i}, dan nilai di t = 4 adalah s̈_{4|i}. Latihan: tuliskan notasi untuk nilai di t = 10 dari 10 setoran awal tahun Rp10 juta.</p>
  <h4>Batas Cakupan</h4><p>Notasi dengan pembayaran m-kali per tahun diperkenalkan di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa simbolik baku di seluruh buku ini dan Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengira s̈_{n|i} dievaluasi di t = n - 1 tepat saat pembayaran terakhir terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan langsung waktu tunggu dan hasil terhadap anuitas biasa</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan intuitif mengapa nilai sekarang dan nilai akhir anuitas di muka selalu lebih besar dari anuitas biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan faktor (1 + i) pada ä_{n|} dan s̈_{n|} secara verbal dan matematis.</p>
  <h4>Poin bahasan</h4><p>Setiap arus kas maju 1 periode lebih awal; nilai PV lebih tinggi karena diskonto 1 periode lebih singkat; nilai FV lebih tinggi karena bunga 1 periode lebih lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i positif dan n ≥ 1, berlaku ä_{n|i} = (1 + i)·a_{n|i} lebih besar dari a_{n|i} dan s̈_{n|i} = (1 + i)·s_{n|i} lebih besar dari s_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai di t = 0 dan t = n dari dua garis waktu yang sama-sama berisi n pembayaran. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a_{5|8%} = 3,992710, maka ä_{5|8%} = 3,992710 × 1,08 = 4,312127 (lebih besar tepat 8%). Latihan: jelaskan mengapa selisih absolut semakin membesar ketika suku bunga i naik.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan pembayaran level yang identik besarnya.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk penurunan rumus resmi di Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membagi a_{n|i} dengan (1 + i) alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh panjang periode n dan suku bunga i pada nilai anuitas di muka</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sensitivitas ä_{n|i} dan s̈_{n|i} saat parameter n atau i berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan arah perubahan nilai sekarang dan nilai akhir anuitas di muka tanpa kalkulator.</p>
  <h4>Poin bahasan</h4><p>Saat i naik: ä_{n|i} turun tetapi s̈_{n|i} naik; saat n naik: keduanya naik; kasus batas i = 0 memberi ä_{n|0} = s̈_{n|0} = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i = 0: ä_{n|0} = s̈_{n|0} = n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji batas i → 0 sebagai cek kewajaran rumus. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 10, ä_{10|0} = 10. Saat i = 5%, ä_{10|5%} = 8,107822 (turun di bawah 10), sedangkan s̈_{10|5%} = 13,206787 (naik di atas 10). Latihan: bandingkan ä_{10|8%} dan s̈_{10|8%} terhadap angka 10.</p>
  <h4>Batas Cakupan</h4><p>Kasus limit n → ∞ (perpetuitas) dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Membantu verifikasi cepat hasil kalkulator finansial di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ä_{n|i} tetap naik ketika suku bunga i meningkat.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip menggeser satu periode sebagai strategi universal anuitas</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan pola pikir bahwa anuitas di muka dapat dihitung dengan rumus anuitas biasa lalu digeser satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan teknik geser garis waktu untuk menghindari menghafal rumus baru secara membabi buta.</p>
  <h4>Poin bahasan</h4><p>Konversi nilai di t = -1 (seperti anuitas biasa) lalu akumulasi 1 periode ke t = 0; nilai di t = n - 1 lalu akumulasi 1 periode ke t = n.</p>
  <h4>Definisi &amp; notasi</h4><p>PV(t=0) = R · a_{n|i} · (1 + i); FV(t=n) = R · s_{n|i} · (1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika lupa rumus ä atau s̈, hitung nilai anuitas biasa satu periode sebelum titik pembayaran pertama lalu majukan satu periode. Rujukan: Kellison (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Anuitas di muka 3 tahun Rp10 juta di t = 0, 1, 2 pada i = 10%: anggap sebagai anuitas biasa dilihat dari t = -1 (PV = 10·a_{3|10%} = 24,86852 juta), lalu majukan ke t = 0: 24,86852 × 1,10 = Rp27,35537 juta. Latihan: ulangi untuk n = 5 pada i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Strategi yang sama nanti dipakai untuk anuitas ditunda di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan seluruh rumus Bab 2, Bab 3, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memajukan nilai dengan (1 + i)^n alih-alih (1 + i)^1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Nilai Sekarang Anuitas di Muka (ä_{n|})</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus tertutup nilai sekarang anuitas di muka menggunakan tingkat diskon d dan deret geometri, serta melatih perhitungan numerik presisi.</p>
  <details>
  <summary><h3>A. Penurunan rumus tertutup ä_{n|i} = (1 - v^n) / d</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus standar aktuaria nilai sekarang anuitas di muka dari deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ä_{n|i} = (1 - v^n) / d dan menggunakannya secara langsung.</p>
  <h4>Poin bahasan</h4><p>Jumlah deret 1 + v + v^2 + ... + v^{n-1}; identitas 1 - v = d; bentuk alternatif ä_{n|i} = [(1 - v^n)/i] · (1 + i).</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|i} = (1 - v^n) / d, dengan v = 1/(1+i) dan d = i/(1+i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus deret geometri suku awal 1, rasio v, sebanyak n suku. Rujukan: Kellison (2009) §3.3; Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6, i = 8%: v = 0,925926, v^6 = 0,630170, d = 0,08/1,08 = 0,074074. Maka ä_{6|8%} = (1 - 0,630170) / 0,074074 = 4,992710. Untuk R = Rp10 juta, PV = Rp49.927.100. Latihan: hitung ä_{8|5%} dengan rumus (1-v^n)/d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus kas yang berbeda besarnya antar periode.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung konsep diskon d dari Buku 04 ke teori anuitas.</p>
  <h4>Kesalahan umum</h4><p>Membagi (1 - v^n) dengan i alih-alih d saat menghitung ä_{n|i}.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk ekuivalen ä_{n|i} = 1 + a_{n-1|i}</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pembayaran pertama di t = 0 sudah bernilai sekarang penuh sebesar 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah anuitas di muka menjadi arus kas di t = 0 ditambah anuitas biasa berdurasi n - 1.</p>
  <h4>Poin bahasan</h4><p>Pemisahan suku pertama v^0 = 1; sisa n - 1 pembayaran di t = 1, ..., n-1 membentuk a_{n-1|i}.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|i} = 1 + a_{n-1|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke nilai anuitas biasa dengan jumlah periode berkurang satu. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh n = 6, i = 8%: a_{5|8%} = 3,992710. Maka ä_{6|8%} = 1 + 3,992710 = 4,992710 (persis sama dengan hasil Bab 2A!). Latihan: verifikasi identitas ini untuk n = 10, i = 7%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pembayaran yang konstan.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna ketika menyelesaikan soal menggunakan tabel anuitas biasa yang hanya memuat n - 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis ä_{n|i} = 1 + a_{n|i} (kelebihan satu pembayaran).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung nilai sekarang sewa dan kontrak cicilan di muka</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus ä_{n|i} pada evaluasi kontrak komersial berjangka menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan nilai sekarang tunai vs skema sewa/pembayaran di muka.</p>
  <h4>Poin bahasan</h4><p>Menghitung PV pembayaran sewa; perbandingan terhadap harga beli tunai; penentuan opsi lebih hemat.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = R · ä_{n|i} = R · (1 - v^n) / d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Identifikasi R, n, dan i per periode; (2) Hitung faktor ä_{n|i}; (3) Kalikan dengan R. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pabrik dapat dibeli tunai Rp220 juta atau disewa 5 tahun dengan biaya Rp50 juta di awal tiap tahun pada i = 10%. PV sewa = 50 × ä_{5|10%} = 50 × 4,169865 = Rp208,493 juta. Sewa lebih hemat dibanding beli tunai Rp220 juta (di luar nilai sisa). Latihan: hitung PV sewa jika biaya tahunan Rp54 juta.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan nilai residu aset atau pajak penghasilan.</p>
  <h4>Keterkaitan</h4><p>Contoh pengambilan keputusan sewa vs beli (lease vs buy).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyamakan periode i dengan frekuensi pembayaran sewa.</p>
  </details>
  <details>
  <summary><h3>D. Nilai sekarang anuitas di muka dengan daya bunga konstan δ</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan rumus ä_{n|} saat suku bunga dikutip dalam bentuk kontinu δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ä_{n|} langsung dari δ tanpa mengonversi secara manual ke i dulu.</p>
  <h4>Poin bahasan</h4><p>Substitusi v = e^{-δ} dan d = 1 - e^{-δ}; rumus tertutup (1 - e^{-nδ}) / (1 - e^{-δ}).</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|} = (1 - e^{-nδ}) / (1 - e^{-δ}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi e^{-nδ} di pembilang dan e^{-δ} di penyebut dengan presisi penuh. Rujukan: Kellison (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4, δ = 6%: e^{-0,24} = 0,786628, e^{-0,06} = 0,941765. Maka ä_{4|} = (1 - 0,786628) / (1 - 0,941765) = 3,663955. Latihan: hitung ä_{6|} untuk δ = 8%.</p>
  <h4>Batas Cakupan</h4><p>Anuitas dengan pembayaran kontinu (ā_{n|}) dibahas terpisah sebagai batas m → ∞.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan persamaan master 5 ruas dari Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyebut δ alih-alih (1 - e^{-δ}) sehingga rumus berubah menjadi ā_{n|}.</p>
  </details>
  <details>
  <summary><h3>E. Batas atas dan uji kewajaran nilai ä_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hasil hitungan ä_{n|i} dengan rentang matematis pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan hasil PV anuitas di muka berada di antara nilai wajarnya.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan a_{n|i} kurang dari ä_{n|i} kurang dari n (untuk i positif); batas bawah ä_{n|i} lebih dari 1 untuk n ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i positif dan n ≥ 2: 1 kurang dari ä_{n|i} kurang dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah nilai PV/R berada di bawah jumlah pembayaran nominal n. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 10 pembayaran Rp5 juta di muka (nominal total Rp50 juta) pada i = 6%, PV harus kurang dari Rp50 juta dan lebih besar dari PV anuitas biasa (Rp36,800 juta). Nilai tepat: Rp39,008 juta. Latihan: periksa kewajaran klaim bahwa ä_{8|5%} = 8,25.</p>
  <h4>Batas Cakupan</h4><p>Batas ini khusus untuk suku bunga positif i.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tekan tombol saat memakai kalkulator finansial.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil PV lebih besar dari total pembayaran nominal pada suku bunga positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nilai Akhir Anuitas di Muka (s̈_{n|})</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus nilai akhir anuitas di muka di t = n (satu periode setelah pembayaran terakhir) dan menerapkannya pada perencanaan tabungan rutin.</p>
  <details>
  <summary><h3>A. Penurunan rumus tertutup s̈_{n|i} = [(1 + i)^n - 1] / d</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus nilai akhir di t = n untuk n setoran di t = 0, 1, ..., n-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengaplikasikan s̈_{n|i} = [(1 + i)^n - 1] / d.</p>
  <h4>Poin bahasan</h4><p>Perkalian ä_{n|i} dengan (1 + i)^n; penyederhanaan (1 + i)^n · (1 - v^n) = (1 + i)^n - 1; bentuk ekuivalen s_{n|i}·(1 + i).</p>
  <h4>Definisi &amp; notasi</h4><p>s̈_{n|i} = [(1 + i)^n - 1] / d = (1 + i)^n · ä_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pembilang (1 + i)^n - 1, lalu bagi dengan d = i/(1+i). Rujukan: Kellison (2009) §3.3; Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabungan Rp5 juta di setiap awal tahun selama 5 tahun pada i = 8%: d = 0,08/1,08 = 0,074074, (1,08)^5 - 1 = 0,469328. Maka s̈_{5|8%} = 6,335929, sehingga FV di t = 5 adalah Rp31.679.645. Latihan: hitung s̈_{6|10%}.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada nilai saldo satu periode sesudah setoran terakhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan dari Bab 2A dan fondasi tabungan pendidikan/pensiun di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membagi [(1+i)^n - 1] dengan i sehingga mendapatkan nilai anuitas biasa yang kurang 1 periode bunga.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk ekuivalen s̈_{n|i} = s_{n+1|i} - 1</h3></summary>
  <p><strong>Catatan:</strong> Memahami trik menambahkan setoran bayangan di t = n lalu menguranginya kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung s̈_{n|i} menggunakan tabel anuitas biasa baris n + 1.</p>
  <h4>Poin bahasan</h4><p>Setoran di t = 0, 1, ..., n-1 ditambah setoran fiktif 1 di t = n membentuk anuitas biasa berdurasi n + 1; kurangkan 1 di t = n.</p>
  <h4>Definisi &amp; notasi</h4><p>s̈_{n|i} = s_{n+1|i} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai s_{n+1|i} dari rumus atau tabel, lalu kurangi tepat 1. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh n = 5, i = 8%: s_{6|8%} = [(1,08)^6 - 1] / 0,08 = 7,335929. Maka s̈_{5|8%} = 7,335929 - 1 = 6,335929 (cocok persis!). Latihan: verifikasi identitas ini untuk n = 4, i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Identitas ini sangat sering digunakan sebagai trik cepat di ujian.</p>
  <h4>Keterkaitan</h4><p>Berpasangan simetris dengan ä_{n|i} = 1 + a_{n-1|i}.</p>
  <h4>Kesalahan umum</h4><p>Menulis s̈_{n|i} = s_{n-1|i} + 1 (salah indeks dan arah).</p>
  </details>
  <details>
  <summary><h3>C. Membedakan saldo tepat saat setoran terakhir (t = n - 1) vs di t = n</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan umum soal tabungan: kapan saldo ditarik?</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung baik nilai di t = n - 1 maupun nilai di t = n secara tepat.</p>
  <h4>Poin bahasan</h4><p>Saldo di t = n - 1 (tepat setelah setoran terakhir masuk) sama dengan s_{n|i}; saldo di t = n (akhir tahun ke-n) sama dengan s̈_{n|i}.</p>
  <h4>Definisi &amp; notasi</h4><p>Saldo(t = n - 1) = R · s_{n|i}; Saldo(t = n) = R · s̈_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar garis waktu dan tandai titik penarikan dana yang diminta soal. Rujukan: Kellison (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp10 juta di awal tiap tahun selama 4 tahun (t = 0, 1, 2, 3) pada i = 6%. Tepat setelah setoran ke-4 (t = 3), saldo = 10·s_{4|6%} = Rp43.746.160. Satu tahun kemudian (t = 4), saldo = 10·s̈_{4|6%} = Rp46.370.930. Latihan: hitung keduanya untuk 5 setoran pada i = 7%.</p>
  <h4>Batas Cakupan</h4><p>Kasus penarikan ditunda lebih lama dibahas di Bab 6 dan Bab 12.</p>
  <h4>Keterkaitan</h4><p>Memecahkan kebingungan klasik antara kapan setoran berhenti dan kapan dana diambil.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan s̈_{n|i} padahal soal menanyakan saldo tepat sesaat setelah setoran ke-n.</p>
  </details>
  <details>
  <summary><h3>D. Membangun tabel jadwal tabungan (accumulation schedule) anuitas di muka</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan pertumbuhan saldo per periode secara transparan mulai t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel saldo awal, setoran di awal periode, bunga periode, dan saldo akhir untuk anuitas di muka.</p>
  <h4>Poin bahasan</h4><p>Perbedaan urutan kolom dibanding anuitas biasa: setoran ditambahkan dulu baru dihitung bunganya.</p>
  <h4>Definisi &amp; notasi</h4><p>Bunga periode k = (Saldo_awal_{k-1} + R) × i; Saldo_akhir_k = Saldo_awal_{k-1} + R + Bunga_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan saldo akhir pada baris ke-n persis sama dengan R · s̈_{n|i}. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran R = Rp10 juta di awal tahun selama 3 tahun pada i = 10%: Thn 1 (setor 10, bunga 1,0, akhir 11,0); Thn 2 (saldo+setor 21,0, bunga 2,1, akhir 23,1); Thn 3 (saldo+setor 33,1, bunga 3,31, akhir 36,41). Cek: 10·s̈_{3|10%} = Rp36,41 juta. Latihan: buat jadwal serupa untuk 4 tahun pada i = 5%.</p>
  <h4>Batas Cakupan</h4><p>Jadwal amortisasi pinjaman penuh dibahas pada cabang utang dan obligasi.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan secara konkret bagaimana bunga sudah bekerja sejak hari pertama.</p>
  <h4>Kesalahan umum</h4><p>Menghitung bunga dari saldo sebelum setoran R ditambahkan.</p>
  </details>
  <details>
  <summary><h3>E. Total bunga yang diperoleh selama horizon anuitas di muka</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi setoran pokok sendiri dari kontribusi bunga majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total bunga = R · (s̈_{n|i} - n).</p>
  <h4>Poin bahasan</h4><p>Perbandingan porsi pokok vs bunga pada berbagai durasi n; efek penggandaan bunga untuk tenor panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Bunga = FV - Total Setoran = R · (s̈_{n|i} - n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan total modal n·R dari nilai akhir R·s̈_{n|i}. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp5 juta di awal tahun selama 20 tahun pada i = 8%: total setoran Rp100 juta; FV = 5 × 49,422921 = Rp247.114.607. Total bunga = Rp147.114.607 (59,5% dari saldo akhir!). Latihan: hitung total bunga untuk n = 10 tahun pada i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan pajak atas bunga tabungan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian rumus dasar FV anuitas di muka sebelum masuk ke identitas Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira total bunga dihitung dari saldo akhir dikurangi R saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hubungan Aljabar antara Anuitas di Muka dan Anuitas Biasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan identitas konversi antar simbol a, s, ä, dan s̈ untuk mempermudah manipulasi soal tingkat menengah.</p>
  <details>
  <summary><h3>A. Empat identitas fundamental penghubung a, s, ä, dan s̈</h3></summary>
  <p><strong>Catatan:</strong> Merangkum relasi langsung antara keluarga nilai sekarang dan nilai akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi keempat simbol dasar satu sama lain tanpa melihat buku.</p>
  <h4>Poin bahasan</h4><p>ä_{n|} = (1+i)·a_{n|}; s̈_{n|} = (1+i)·s_{n|}; s̈_{n|} = (1+i)^n·ä_{n|}; 1/ä_{n|} - 1/s̈_{n|} = d.</p>
  <h4>Definisi &amp; notasi</h4><p>1 / ä_{n|i} - 1 / s̈_{n|i} = d (padanan 1 / a_{n|i} - 1 / s_{n|i} = i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan dari pembagian kedua sisi identitas s̈_{n|} = (1+i)^n·ä_{n|} oleh selisihnya. Rujukan: Kellison (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5, i = 8%: 1/ä_{5|8%} = 1/4,312127 = 0,231904; 1/s̈_{5|8%} = 1/6,335929 = 0,157830. Selisihnya = 0,074074 = d = 0,08/1,08! Latihan: verifikasi identitas 1/ä - 1/s̈ = d untuk n = 6, i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Identitas khusus untuk suku bunga konstan.</p>
  <h4>Keterkaitan</h4><p>Sering muncul pada soal pembuktian aljabar aktuaria dan sinking fund.</p>
  <h4>Kesalahan umum</h4><p>Menulis 1/ä_{n|} - 1/s̈_{n|} = i alih-alih d.</p>
  </details>
  <details>
  <summary><h3>B. Mencari suku bunga i dari rasio ä_{n|} / a_{n|}</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat rasio tetap ä_{n|} / a_{n|} = 1 + i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menghitung i dan d jika diketahui nilai PV anuitas di muka dan anuitas biasa.</p>
  <h4>Poin bahasan</h4><p>Pembuktian rasio ä_{n|}/a_{n|} = 1 + i; sifat independensi terhadap n; pencarian i dalam satu pengurangan.</p>
  <h4>Definisi &amp; notasi</h4><p>i = (ä_{n|i} / a_{n|i}) - 1 = (s̈_{n|i} / s_{n|i}) - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi nilai anuitas di muka dengan nilai anuitas biasa berdurasi sama, lalu kurangi 1. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a_{n|i} = 7,7217 dan ä_{n|i} = 8,1078, maka 1 + i = 8,1078 / 7,7217 = 1,0500, sehingga i = 5%. Latihan: tentukan i dan d jika s_{n|i} = 14,4866 dan s̈_{n|i} = 15,6455.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika n dan besar pembayaran R pada kedua anuitas identik.</p>
  <h4>Keterkaitan</h4><p>Salah satu trik penyelesaian tercepat dalam soal ujian profesi.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan i = (a / ä) - 1 sehingga menghasilkan angka negatif.</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi identitas pergeseran indeks: ä_{n|} = 1 + a_{n-1|} dan s̈_{n|} = s_{n+1|} - 1</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua identitas geser indeks untuk memecahkan soal n tak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi campuran yang memuat a_{n-1|} dan s_{n+1|}.</p>
  <h4>Poin bahasan</h4><p>Contoh eliminasi suku untuk mendapatkan n; perbandingan dengan a_{n|} = ä_{n+1|} - 1 dan s_{n|} = 1 + s̈_{n-1|}.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|} = 1 + a_{n-1|}; s̈_{n|} = s_{n+1|} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesetaraan ini untuk menyamakan semua suku ke satu jenis notasi sebelum menyelesaikan persamaan. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a_{9|i} = 6,515232 dan i = 7%, maka ä_{10|7%} = 1 + 6,515232 = 7,515232. Jika s_{11|7%} = 15,783599, maka s̈_{10|7%} = 14,783599. Latihan: cari ä_{15|6%} bila diketahui a_{14|6%} = 9,294984.</p>
  <h4>Batas Cakupan</h4><p>Untuk indeks n yang melibatkan pembayaran ditunda, dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian tanda +1 dan -1 pada operasi indeks.</p>
  <h4>Kesalahan umum</h4><p>Menulis s_{n|} = s̈_{n+1|} - 1 (salah posisi +1/-1).</p>
  </details>
  <details>
  <summary><h3>D. Relasi selisih ä_{n|} - a_{n|} = 1 - v^n</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara visual mengapa selisih dua deret anuitas hanya menyisakan dua ujung garis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menafsirkan efek teleskopik pengurangan ä_{n|} dan a_{n|}.</p>
  <h4>Poin bahasan</h4><p>Pembayaran di t = 1, ..., n-1 saling menghilangkan; tersisa +1 di t = 0 dan -v^n di t = n; analogi pada nilai akhir s̈_{n|} - s_{n|} = (1+i)^n - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|i} - a_{n|i} = 1 - v^n; s̈_{n|i} - s_{n|i} = (1 + i)^n - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengurangan langsung dari dua baris garis waktu untuk memperoleh 1 - v^n dalam satu langkah. Rujukan: Kellison (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ä_{n|i} - a_{n|i} = 0,418739 dan i = 8%, maka 1 - v^n = 0,418739 sehingga v^n = 0,581261. Maka a_{n|8%} = 0,418739 / 0,08 = 5,234238 dan ä_{n|8%} = 5,652977. Latihan: hitung s̈_{n|i} bila diketahui s̈_{n|i} - s_{n|i} = 1,158925 dan i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna ketika n tidak diberikan langsung dalam soal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan intuisi visual dengan aljabar ringkas.</p>
  <h4>Kesalahan umum</h4><p>Mengira selisih ä_{n|} - a_{n|} adalah 1 saja tanpa dikurangi v^n.</p>
  </details>
  <details>
  <summary><h3>E. Tabel referensi cepat faktor anuitas biasa vs di muka</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan praktis untuk berbagai pasangan (n, i) standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun dan mengaudit tabel faktor anuitas dua kolom (a, ä, s, s̈).</p>
  <h4>Poin bahasan</h4><p>Kolom n = 5, 10, 15, 20; perbandingan selisih relatif tepat sebesar i%; pengecekan identitas silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek kualitas: setiap baris harus memenuhi ä/a = 1+i, s̈/s = 1+i, dan s̈/ä = (1+i)^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat di spreadsheet atau hitung berurutan dan jalankan ketiga tes identitas tersebut. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 10, i = 6%: a = 7,360087, ä = 7,801692, s = 13,180795, s̈ = 13,971643. Cek: ä/a = 1,060000 dan s̈/ä = 1,790848 = (1,06)^{10}. Latihan: bangun baris serupa untuk n = 10, i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi kalkulator finansial di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat membaca bab-bab selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin kolom s ke ä saat membaca tabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mencari Pembayaran (PMT), Suku Bunga, dan Lama Periode pada Anuitas di Muka</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik rumus Bab 2 dan Bab 3 untuk memecahkan tiga variabel keputusan utama: R, n, dan i.</p>
  <details>
  <summary><h3>A. Menentukan besar pembayaran R dari PV atau FV anuitas di muka</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar cicilan sewa atau setoran awal periode untuk mencapai target dana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R = PV / ä_{n|i} dan R = FV / s̈_{n|i}.</p>
  <h4>Poin bahasan</h4><p>Perbandingan R_due terhadap R_immediate (R_due lebih kecil dengan rasio v = 1/(1+i)); efisiensi menabung di awal bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>R = PV / ä_{n|i} = PV · d / (1 - v^n); R = FV / s̈_{n|i} = FV · d / [(1 + i)^n - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor ä atau s̈ dengan presisi penuh, lalu bagi PV atau FV dengan faktor tersebut. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Target dana pendidikan Rp200 juta di akhir tahun ke-8 dengan setoran awal tahun pada i = 7%: s̈_{8|7%} = 10,977989. Maka R = 200.000.000 / 10,977989 = Rp18.218.273 per tahun (bandingkan dengan anuitas biasa Rp19.493.552). Latihan: cari sewa tahunan di muka atas aset PV Rp300 juta selama 5 tahun pada i = 9%.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan pembayaran terakhir tidak penuh (balloon payment).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung bagi perencana keuangan dan manajer leasing.</p>
  <h4>Kesalahan umum</h4><p>Membagi PV dengan a_{n|i} padahal pembayaran sewa dikutip di muka.</p>
  </details>
  <details>
  <summary><h3>B. Mencari jumlah periode n secara eksak dengan logaritma</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah berapa lama waktu menabung atau menyicil pada anuitas di muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung n dari persamaan PV = R·ä_{n|i} dan FV = R·s̈_{n|i}.</p>
  <h4>Poin bahasan</h4><p>Isolasi v^n = 1 - PV·d/R; syarat kelayakan PV·d kurang dari R; isolasi (1+i)^n = 1 + FV·d/R.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari PV: n = -ln(1 - PV·d / R) / ln(1 + i). Dari FV: n = ln(1 + FV·d / R) / ln(1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu bahwa R lebih besar dari PV·d pada kasus PV agar argumen logaritma positif. Rujukan: Kellison (2009) §3.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Target FV Rp150 juta dengan setoran Rp12 juta tiap awal tahun pada i = 8% (d = 0,074074): 1 + FV·d/R = 1 + (150×0,074074)/12 = 1,925926. Maka n = ln(1,925926)/ln(1,08) = 8,5161 tahun. Latihan: hitung n dari kasus PV = Rp100 juta, R = Rp15 juta di muka, i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Penanganan angka n non-bulat (drop payment vs balloon payment) dibahas di 5C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya pembatas kelayakan R lebih besar dari PV·d.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai d dan justru memasukkan i pada rumus PV·d/R.</p>
  </details>
  <details>
  <summary><h3>C. Menangani solusi n pecahan (drop payment dan balloon payment)</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi solusi n non-bulat agar sesuai dengan jadwal pembayaran diskret di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar pembayaran akhir penyesuaian (drop payment lebih kecil atau balloon payment lebih besar).</p>
  <h4>Poin bahasan</h4><p>Pembulatan ke bawah k = floor(n) (balloon payment pada pembayaran ke-k); pembulatan ke atas k+1 (drop payment lebih kecil pada periode tambahan).</p>
  <h4>Definisi &amp; notasi</h4><p>Susun persamaan nilai di t = 0 atau t = k untuk mencari sisa pembayaran penyesuaian X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung PV dari k pembayaran penuh R, kurangkan dari PV awal, lalu bawa selisihnya ke tanggal pembayaran penyesuaian. Rujukan: Broverman (2017) §2.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika solusi PV anuitas di muka menghasilkan n = 8,35, artinya 8 pembayaran penuh R di t = 0..7 ditambah satu pembayaran penyesuaian lebih kecil di t = 8 (drop payment), atau pembayaran ke-8 yang diperbesar di t = 7 (balloon payment). Latihan: selesaikan secara numerik untuk PV = Rp100 juta, R = Rp15 juta di muka, i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Khusus pembayaran penyesuaian satu kali.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil logaritma kontinu dengan praktik perbankan nyata.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan n = 8,35 menjadi 8 pembayaran penuh saja sehingga sisa utang tidak lunas.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir dan menghitung tingkat bunga implisit i dari anuitas di muka</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan interpolasi linear atau metode Newton-Raphson untuk mencari i pada ä_{n|i} dan s̈_{n|i}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan tingkat bunga implisit i suatu kontrak sewa atau tabungan di muka.</p>
  <h4>Poin bahasan</h4><p>Tidak ada rumus aljabar tertutup untuk i; penyusunan kurva f(i) = ä_{n|i} - PV/R; interpolasi linear antar dua tebakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cari i sehingga ä_{n|i} = PV / R (atau s̈_{n|i} = FV / R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung rasio target K = PV/R; (2) Cari dua suku bunga i_1 dan i_2 yang mengapit K; (3) Lakukan interpolasi linear atau iterasi. Rujukan: Kellison (2009) §3.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontrak sewa 4 tahun Rp28 juta per tahun di muka atas mesin senilai Rp100 juta: target ä_{4|i} = 3,571429. Pada i = 8%, ä = 3,577097; pada i = 9%, ä = 3,531295. Interpolasi memberi i ≈ 8,1238%. Latihan: cek nilai ä_{4|8,1237%} secara eksak.</p>
  <h4>Batas Cakupan</h4><p>Fitur solver otomatis kalkulator finansial dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melatih pencarian IRR sederhana pada arus kas seragam.</p>
  <h4>Kesalahan umum</h4><p>Mengira tingkat bunga sewa di muka dapat dihitung dengan membagi selisih total sewa dan harga tunai dengan jumlah tahun.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas perubahan i terhadap besar pembayaran R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan betapa besar dampak kenaikan suku bunga 100 bps pada cicilan di muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase kenaikan R saat i meningkat pada tenor pendek vs panjang.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tenor 3, 5, 10, dan 20 tahun; implikasi pada manajemen risiko anggaran rumah tangga dan korporasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan relatif = (R_baru - R_lama) / R_lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R pada i_lama dan i_baru lalu bandingkan keduanya. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aset PV Rp500 juta selama 20 tahun di muka: pada i = 6%, R = Rp41.124.791/thn; pada i = 7%, R = Rp44.108.844/thn (naik 7,26%). Bandingkan dengan tenor 5 tahun yang hanya naik sekitar 2%. Latihan: hitung kenaikan pada tenor 10 tahun dari 6% ke 7%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bunga mengambang (floating rate) multi-tahap.</p>
  <h4>Keterkaitan</h4><p>Memberi wawasan praktis sebelum masuk ke Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan suku bunga 1% hanya menaikkan cicilan sebesar 1%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Anuitas di Muka pada Tanggal Penilaian Sembarang (Mid-Period &amp; Beyond)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menilai sekumpulan pembayaran anuitas di muka pada tanggal selain t = 0 dan t = n.</p>
  <details>
  <summary><h3>A. Nilai anuitas di muka di t = n - 1 (tepat saat pembayaran terakhir)</h3></summary>
  <p><strong>Catatan:</strong> Memahami kesetaraan nilai di t = n - 1 dengan nilai akhir anuitas biasa s_{n|i}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung mengenali dan memakai identitas nilai di t = n - 1 = R · s_{n|i}.</p>
  <h4>Poin bahasan</h4><p>Pergeseran mundur 1 periode dari t = n: s̈_{n|i} · v = s_{n|i}; interpretasi praktis pada akhir pembayaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai di t = n - 1 untuk pembayaran di t = 0..n-1 adalah R · s_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai tanggal evaluasi; jika jatuh tepat pada pembayaran terakhir, gunakan s_{n|i}. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp5 juta di t = 0, 1, 2, 3, 4 pada i = 8%. Nilai tepat di t = 4 adalah 5 × s_{5|8%} = 5 × 5,866601 = Rp29.333.005 (setara 5 × s̈_{5|8%} / 1,08). Latihan: hitung nilai di t = 5 dan t = 4 untuk 6 setoran pada i = 7%.</p>
  <h4>Batas Cakupan</h4><p>Sangat sering menjadi titik jebakan soal tabungan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan s̈_{n|i} saat soal menanyakan saldo tepat di t = n - 1.</p>
  </details>
  <details>
  <summary><h3>B. Nilai anuitas di muka setelah t = n (terakumulasi tambahan k periode)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung saldo yang didiamkan selama k periode sesudah kontrak selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FV di t = n + k menggunakan R · s̈_{n|i} · (1 + i)^k.</p>
  <h4>Poin bahasan</h4><p>Akumulasi tambahan selama k periode; perbandingan dengan identitas s̈_{n+k|} - s̈_{k|}.</p>
  <h4>Definisi &amp; notasi</h4><p>Saldo di t = n + k = R · s̈_{n|i} · (1 + i)^k = R · (s̈_{n+k|i} - s̈_{k|i}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai di t = n dulu, lalu kalikan (1 + i)^k. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp10 juta di awal tahun selama 5 tahun (t = 0..4) lalu dibiarkan 3 tahun lagi tanpa setoran tambahan pada i = 8%. Saldo di t = 8 adalah 10·s̈_{5|8%}·(1,08)^3 = 63,35929 × 1,259712 = Rp79.814.458. Latihan: uji memakai rumus 10·(s̈_{8|8%} - s̈_{3|8%}).</p>
  <h4>Batas Cakupan</h4><p>Jika tidak ada setoran baru di masa depan, cukup kalikan (1 + i)^k.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan konsep masa tunggu yang terbalik arahnya di Bab 9-12.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan k langsung ke dalam indeks s̈ menjadi s̈_{n+k|i} tanpa mengurangkan s̈_{k|i}.</p>
  </details>
  <details>
  <summary><h3>C. Nilai anuitas di muka di tengah periode pembayaran (misal t = k)</h3></summary>
  <p><strong>Catatan:</strong> Memecah arus kas menjadi bagian masa lalu (diakumulasi) dan bagian masa depan (didiskontokan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan saldo kontrak sewa/tabungan di sembarang titik integer k antara 0 dan n.</p>
  <h4>Poin bahasan</h4><p>Bagian sudah dibayar (t = 0..k-1): R·s̈_{k|i}; bagian belum dibayar (t = k..n-1): R·ä_{n-k|i}.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai total di t = k = R · s̈_{k|i} + R · ä_{n-k|i} = R · ä_{n|i} · (1 + i)^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih cara paling ringkas: mengalikan PV di t = 0 dengan (1 + i)^k selalu menghasilkan angka identik. Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontrak 10 tahun Rp10 juta di muka (t = 0..9) pada i = 6%. Nilai tepat di t = 4 adalah 10·(s̈_{4|6%} + ä_{6|6%}) = 10·(4,637093 + 5,212364) = Rp98.494.567. Cek: 10·ä_{10|6%}·(1,06)^4 = Rp98.494.567. Latihan: hitung nilai di t = 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan bunga berjalan antar tanggal pembayaran.</p>
  <h4>Keterkaitan</h4><p>Sangat penting untuk valuasi buyout kontrak leasing di tengah jalan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembayaran di t = k termasuk ke dalam bagian masa lalu padahal masih akan terjadi di awal periode k.</p>
  </details>
  <details>
  <summary><h3>D. Pembayaran di muka pada waktu pecahan (t antara k dan k + 1)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi saldo di tengah interval pembayaran (misal setelah 4 bulan dalam kontrak tahunan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai kontrak pada waktu pecahan menggunakan pendekatan bunga majemuk murni.</p>
  <h4>Poin bahasan</h4><p>Geser dari titik integer terdekat dengan (1 + i)^f untuk 0 kurang dari f kurang dari 1; perbandingan dengan konvensi pro-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai di t = k + f = [Nilai di t = k] · (1 + i)^f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai di titik integer k dulu, lalu majukan f periode. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh Bab 6C (nilai di t = 4 adalah Rp98.494.567 pada i = 6%): nilai di t = 4,5 adalah 98.494.570 × (1,06)^{0,5} = Rp101.406.364. Latihan: hitung nilai di t = 4,25.</p>
  <h4>Batas Cakupan</h4><p>Diskonto praktis linear pada sisa periode mengikuti aturan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan tanggal penilaian dari Bab 6A sampai 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan (1 + f·i) padahal konteks soal meminta konvensi majemuk eksak.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip invariansi nilai terhadap tanggal pembanding</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca percaya diri memindahkan tanggal penilaian ke titik yang paling mudah dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa nilai di t_1 dan t_2 dihubungkan tepat oleh faktor (1 + i)^{t_2 - t_1}.</p>
  <h4>Poin bahasan</h4><p>Uji silang antar 3 tanggal berbeda (t = 0, t = k, t = n); efisiensi pemilihan focal date.</p>
  <h4>Definisi &amp; notasi</h4><p>V(t_2) = V(t_1) · (1 + i)^{t_2 - t_1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tanggal 1 periode sebelum pembayaran pertama untuk memakai a_{n|}, atau tepat pada pembayaran pertama untuk memakai ä_{n|}. Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 5 pembayaran Rp10 juta di t = 0..4 pada i = 8%: V(0) = Rp43.121.268, V(3) = Rp54.320.379, V(5) = Rp63.359.290. Cek: 43.121.268 × (1,08)^5 = 63.359.290. Latihan: buktikan V(5) / V(3) = (1,08)^2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila suku bunga i konstan sepanjang horizon.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama buku (anuitas di muka level) sebelum masuk ke frekuensi m-kali di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung pangkat (t_2 - t_1) karena tertukar titik awal pembayaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Anuitas di Muka dengan Pembayaran m-Kali per Tahun (ä_{n|}^{(m)} dan s̈_{n|}^{(m)})</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas anuitas di muka menjadi pembayaran berkala m kali dalam setahun (misalnya bulanan atau triwulanan) dengan total bayar Rp1 per tahun.</p>
  <details>
  <summary><h3>A. Definisi dan arti ä_{n|i}^{(m)} dan s̈_{n|i}^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa tiap pembayaran sebesar 1/m dilakukan di t = 0, 1/m, 2/m, ..., n - 1/m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan jumlah total pembayaran per tahun (Rp1) dan besar tiap cicilan subperiode (1/m).</p>
  <h4>Poin bahasan</h4><p>Notasi superscript (m); jadwal arus kas m·n kali; tanggal evaluasi PV di t = 0 dan FV di t = n.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|i}^{(m)} adalah PV di t = 0 dari m·n pembayaran sebesar 1/m yang jatuh di awal setiap 1/m tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan total pembayaran tahunan R_tahunan dengan ä_{n|i}^{(m)} (bukan pembayaran per bulan). Rujukan: Kellison (2009) §4.2; Broverman (2017) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sewa kantor Rp120 juta per tahun dibayar Rp10 juta setiap awal bulan selama 5 tahun: gunakan R_tahunan = Rp120 juta × ä_{5|i}^{(12)}, atau R_bulanan = Rp10 juta × ä_{60|j}. Latihan: nyatakan sewa triwulanan Rp15 juta selama 4 tahun dalam notasi ä^{(4)}.</p>
  <h4>Batas Cakupan</h4><p>Bila frekuensi pembayaran berbeda dari pemajemukan, dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Pasangan dari anuitas biasa m-kali di Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ä_{n|i}^{(12)} dengan pembayaran bulanan Rp10 juta sehingga hasilnya terlalu kecil 12 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Rumus tertutup ä_{n|i}^{(m)} = (1 - v^n) / d^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus elegan yang menggunakan tingkat diskon nominal d^{(m)} di penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ä_{n|i}^{(m)} secara akurat menggunakan d^{(m)} dari Buku 04.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari deret geometri m·n suku dengan rasio v^{1/m}; identitas m(1 - v^{1/m}) = d^{(m)}.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|i}^{(m)} = (1 - v^n) / d^{(m)} = [i / d^{(m)}] · a_{n|i} = [d / d^{(m)}] · ä_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung d^{(m)} = m·[1 - (1+i)^{-1/m}]; (2) Bagi (1 - v^n) dengan d^{(m)}. Rujukan: Kellison (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4, m = 12, i = 8%: v^4 = 0,735030, d^{(12)} = 12·[1 - (1,08)^{-1/12}] = 0,076715. Maka ä_{4|8%}^{(12)} = (1 - 0,735030)/0,076715 = 3,453953. Latihan: hitung ä_{5|6%}^{(4)}.</p>
  <h4>Batas Cakupan</h4><p>Jika m → ∞, rumus ini menuju anuitas kontinu ā_{n|} = (1 - v^n)/δ.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung konversi d^{(m)} dari Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Memakai i^{(m)} di penyebut (itu menghasilkan a_{n|i}^{(m)}, bukan ä_{n|i}^{(m)}).</p>
  </details>
  <details>
  <summary><h3>C. Rumus tertutup s̈_{n|i}^{(m)} = [(1 + i)^n - 1] / d^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus nilai akhir di t = n untuk pembayaran di muka m-kali setahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai akhir s̈_{n|i}^{(m)} dan membuktikan hubungannya dengan s_{n|i} dan s̈_{n|i}.</p>
  <h4>Poin bahasan</h4><p>Perkalian ä_{n|i}^{(m)} dengan (1+i)^n; faktor pengali s_{n|i}·(i/d^{(m)}) dan s̈_{n|i}·(d/d^{(m)}).</p>
  <h4>Definisi &amp; notasi</h4><p>s̈_{n|i}^{(m)} = [(1 + i)^n - 1] / d^{(m)} = (1 + i)^n · ä_{n|i}^{(m)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi [(1+i)^n - 1] dengan d^{(m)} yang sudah dihitung dengan presisi penuh. Rujukan: Vaaler &amp; Daniel (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan n = 4, m = 12, i = 8%: (1,08)^4 - 1 = 0,360489, d^{(12)} = 0,076715. Maka s̈_{4|8%}^{(12)} = 4,699068. Untuk total setoran Rp120 juta/tahun, FV di t = 4 = Rp563.888.160. Latihan: verifikasi dengan mengalikan ä_{4|8%}^{(12)} dengan (1,08)^4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus kas tidak seragam antar bulan.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung hasil tabungan gaji bulanan di awal bulan.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan d^{(12)} menjadi 2 desimal (7,67%) sebelum pembagian.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan urutan nilai: a_{n|} kurang dari a_{n|}^{(m)} kurang dari ā_{n|} kurang dari ä_{n|}^{(m)} kurang dari ä_{n|}</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan rantai ketaksamaan tingkat bunga Buku 04 langsung ke nilai anuitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil hitungan ä_{n|i}^{(m)} dengan kompas rantai ketaksamaan anuitas.</p>
  <h4>Poin bahasan</h4><p>Karena pembilang (1 - v^n) sama untuk semua, urutan besar anuitas berkebalikan persis dengan urutan penyebut i, i^{(m)}, δ, d^{(m)}, d.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i positif: a_{n|} kurang dari a_{n|}^{(12)} kurang dari ā_{n|} kurang dari ä_{n|}^{(12)} kurang dari ä_{n|}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu bahwa ä_{n|}^{(m)} berada di antara nilai kontinu ā_{n|} dan nilai tahunan di muka ä_{n|}. Rujukan: Kellison (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4, i = 8%: a_{4|} = 3,3121, a_{4|}^{(12)} = 3,4320, ā_{4|} = 3,4429, ä_{4|}^{(12)} = 3,4540, ä_{4|} = 3,5771. Semua selaras rapi! Latihan: susun rantai serupa untuk n = 5, i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Selisih semakin lebar saat suku bunga i tinggi.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kompas diagnostik Buku 04 untuk mencegah kesalahan rumus anuitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira ä_{n|}^{(12)} lebih besar daripada ä_{n|} karena dibayar lebih sering.</p>
  </details>
  <details>
  <summary><h3>E. Mencari jumlah pembayaran per subperiode menggunakan metode j</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pendekatan alternatif yang sering lebih cepat di kalkulator finansial: ubah i ke suku bunga efektif per subperiode j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesetaraan R_tahunan · ä_{n|i}^{(m)} = R_sub · ä_{m·n|j}.</p>
  <h4>Poin bahasan</h4><p>Substitusi j = (1+i)^{1/m} - 1 dan N = m·n; efisiensi saat memakai tombol PMT/PV kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>j = (1 + i)^{1/m} - 1; PV = R_sub · ä_{m·n|j}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung j per subperiode; (2) Kalikan N = m·n; (3) Gunakan rumus ä biasa dengan N dan j. Rujukan: Broverman (2017) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Total Rp120 juta/thn (Rp10 juta/bln) selama 4 tahun (N = 48 bulan) pada i = 8%: j = (1,08)^{1/12} - 1 = 0,00643403. Maka 10 juta × ä_{48|j} = Rp414.474.360 = 120 juta × 3,453953! Latihan: hitung FV dengan metode N = 48 dan j.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini juga menyelesaikan kasus p ≠ m di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk praktik kalkulator di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan i/12 alih-alih (1+i)^{1/12} - 1 ketika i adalah suku bunga efektif tahunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Frekuensi Pembayaran Berbeda dari Frekuensi Pemajemukan (p ≠ m) pada Anuitas di Muka</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas situasi praktis paling umum di perbankan: pembayaran bulanan sementara bunga dimajemukkan triwulanan atau semesteran.</p>
  <details>
  <summary><h3>A. Prosedur standar: samakan suku bunga ke efektif per periode pembayaran (j_bayar)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari rumus p/m rumit dengan selalu mengonversi tingkat bunga ke periode pembayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV dan FV anuitas di muka saat frekuensi pembayaran p berbeda dari frekuensi konversi bunga m.</p>
  <h4>Poin bahasan</h4><p>Rumus j_bayar = (1 + i^{(m)}/m)^{m/p} - 1; penggunaan N = p·n pada rumus ä_{N|j} dan s̈_{N|j}.</p>
  <h4>Definisi &amp; notasi</h4><p>j_bayar = [1 + i^{(m)} / m]^{m / p} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Konversi bunga ke efektif per 1 periode bayar (j_bayar); (2) Hitung total pembayaran N = p·n; (3) Hitung PV = R·ä_{N|j_bayar}. Rujukan: Vaaler &amp; Daniel (2009) §4.2; Broverman (2017) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran Rp2 juta di awal tiap bulan (p = 12) selama 3 tahun (N = 36) pada i^{(2)} = 10% (m = 2). j_bln = (1,05)^{2/12} - 1 = 0,00816485. Maka PV = 2 juta × ä_{36|j_bln} = Rp62.672.759. Latihan: hitung FV di t = 3 untuk skema yang sama.</p>
  <h4>Batas Cakupan</h4><p>Jika pembayaran lebih jarang dari pemajemukan (p kurang dari m), rumus eksponen m/p tetap berlaku sama persis.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode kerja paling aman untuk semua anuitas umum.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyimpan presisi penuh j_bln sehingga PV meleset puluhan ribu rupiah.</p>
  </details>
  <details>
  <summary><h3>B. Kasus khusus: pembayaran tahunan/tahap sementara bunga dikonversi bulanan</h3></summary>
  <p><strong>Catatan:</strong> Memahami aplikasi saat p kurang dari m (misalnya premi tahunan pada bunga bulanan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung premi atau sewa tahunan di muka dengan tingkat efektif tahunan i yang berasal dari i^{(12)}.</p>
  <h4>Poin bahasan</h4><p>Hitung i efektif tahunan = (1 + i^{(12)}/12)^{12} - 1; gunakan N = n tahun pada rumus ä_{n|i}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pembayaran tahunan di muka (p = 1): i = (1 + i^{(m)}/m)^m - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan i efektif tahunan terlebih dahulu, lalu aplikasikan rumus Bab 2 atau Bab 3. Rujukan: Kellison (2009) §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Premi asuransi Rp15 juta di awal tiap tahun selama 5 tahun pada i^{(12)} = 6%. Maka i = (1,005)^{12} - 1 = 6,167781%. PV = 15 juta × ä_{5|6,1678%} = Rp66.777.515. Latihan: hitung FV di akhir tahun ke-5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bunga yang berubah di tengah periode pembayaran.</p>
  <h4>Keterkaitan</h4><p>Kasus p kurang dari m sering muncul pada asuransi dan kontrak sewa tahunan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan i^{(12)} = 6% langsung sebagai suku bunga tahunan efektif.</p>
  </details>
  <details>
  <summary><h3>C. Kasus pembayaran kurang sering dari 1 tahun (k tahun sekali, p = 1/k)</h3></summary>
  <p><strong>Catatan:</strong> Menangani pengeluaran periodik seperti pemeliharaan gedung setiap 2 atau 3 tahun di muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi tingkat bunga menjadi tingkat efektif per k tahun.</p>
  <h4>Poin bahasan</h4><p>Substitusi j_k = (1 + i)^k - 1; total jumlah pembayaran N = total_tahun / k; pemetaan posisi pembayaran.</p>
  <h4>Definisi &amp; notasi</h4><p>j_k = (1 + i)^k - 1; PV = R · ä_{N|j_k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tingkat efektif untuk blok k tahun, lalu anggap setiap blok k tahun sebagai satu periode tunggal. Rujukan: Vaaler &amp; Daniel (2009) §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya servis Rp30 juta dibayar di awal setiap 2 tahun selama 10 tahun (5 kali pembayaran di t = 0, 2, 4, 6, 8) pada i = 6%. j_2 = (1,06)^2 - 1 = 12,36%. Maka PV = 30 juta × ä_{5|12,36%} = Rp120.433.890. Latihan: hitung PV jika biaya servis dibayar tiap 3 tahun.</p>
  <h4>Batas Cakupan</h4><p>Bila total tahun tidak habis dibagi k, hitung sisa arus kas terakhir secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kasus pemeliharaan berkala jangka panjang secara ringkas.</p>
  <h4>Kesalahan umum</h4><p>Membagi N dengan k namun tetap memakai suku bunga 1 tahunan i.</p>
  </details>
  <details>
  <summary><h3>D. Alternatif dengan diskon nominal d^{(p)} saat pembayaran di muka</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus ketika bunga juga dikutip dalam bentuk diskon d^{(m)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV langsung dari persamaan d^{(p)} terhadap d^{(m)}.</p>
  <h4>Poin bahasan</h4><p>Hubungan 1 - d^{(p)}/p = (1 - d^{(m)}/m)^{m/p}; PV = R_tahunan · (1 - v^n) / d^{(p)}.</p>
  <h4>Definisi &amp; notasi</h4><p>ä_{n|}^{(p)} = [1 - (1 - d^{(m)}/m)^{m·n}] / d^{(p)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan master 5 ruas Buku 04 untuk memperoleh d^{(p)}, lalu selesaikan PV. Rujukan: Kellison (2009) §4.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d^{(2)} = 8% dan pembayaran kuartalan di muka (p = 4) selama 3 tahun: 1 - d^{(4)}/4 = (0,96)^{0,5} = 0,979796, sehingga d^{(4)} = 0,080816. v^3 = (0,96)^6 = 0,782758. Maka ä_{3|}^{(4)} = (1 - 0,782758)/0,080816 = 2,688095. Latihan: uji jawaban dengan metode j_bayar.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna dalam soal ujian profesi yang mengutip d^{(m)}.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keahlian konversi Buku 04 dan anuitas di muka Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis pangkat (m/p) terbalik menjadi (p/m).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi silang metode j_bayar vs metode faktor aktuaria ä^{(p)}</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konsistensi dua jalur berbeda untuk menghindari kesalahan perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan cek silang mandiri saat menangani soal p ≠ m.</p>
  <h4>Poin bahasan</h4><p>Bandingkan hasil PV metode j_bayar dengan hasil rumus faktor R_tahunan·ä_{n|i}^{(p)}; toleransi selisih kurang dari Rp1.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih mutlak antara kedua jalur tidak boleh melebihi kesalahan pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode kedua sebagai audit independen untuk transaksi bernilai besar. Rujukan: Broverman (2017) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 8A (R_bln = Rp2 juta, p = 12, n = 3, i^{(2)} = 10%): i = 10,25%, d^{(12)} = 12[1 - (1,1025)^{-1/12}] = 0,097185, v^3 = (1,05)^{-6} = 0,746215. Maka R_thn·ä_{3|}^{(12)} = 24 juta × (1 - 0,746215)/0,097185 = Rp62.672.759 (identik hingga digit rupiah!). Latihan: lakukan cek silang untuk Bab 8C.</p>
  <h4>Batas Cakupan</h4><p>Kedua jalur memberi hasil matematis yang persis sama.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok bab anuitas di muka (Bab 1-8) sebelum masuk ke anuitas ditunda (Bab 9-15).</p>
  <h4>Kesalahan umum</h4><p>Berhenti di satu jalur saja padahal kesalahan konversi m/p sangat mudah terjadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Anuitas Ditunda (Deferred Annuity) dan Anatomi Garis Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka paruh kedua buku: anuitas yang pembayarannya baru dimulai setelah masa penundaan (grace period) selama k periode.</p>
  <details>
  <summary><h3>A. Anatomi masa penundaan k dan posisi pembayaran pertama</h3></summary>
  <p><strong>Catatan:</strong> Memahami dengan jernih perbedaan antara akhir masa tunda (t = k) dan saat pembayaran pertama (t = k + 1 untuk anuitas biasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan masa tunda k dan seluruh n pembayaran di garis waktu tanpa kesalahan off-by-one.</p>
  <h4>Poin bahasan</h4><p>Masa penundaan [0, k]; anuitas biasa ditunda k periode: bayar di t = k+1, k+2, ..., k+n; anuitas di muka ditunda k periode: bayar di t = k, k+1, ..., k+n-1.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi _{k|}a_{n|i} berarti pembayaran 1 di t = k+1, ..., k+n (tidak ada pembayaran di t = 0..k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tuliskan tanggal pembayaran pertama dan terakhir secara eksplisit sebelum memilih nilai k. Rujukan: Kellison (2009) §3.4; Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjaman pendidikan tidak dibayar selama 4 tahun pertama (t = 1..4), lalu dicicil 10 kali tiap akhir tahun mulai t = 5 hingga t = 14. Maka masa tunda k = 4 dan durasi cicilan n = 10: _{4|}a_{10|i}. Latihan: tentukan k dan n jika pembayaran pertama terjadi di t = 7 dan terakhir di t = 15.</p>
  <h4>Batas Cakupan</h4><p>Bunga tetap berjalan selama masa penundaan k kecuali kontrak menyatakan bebas bunga.</p>
  <h4>Keterkaitan</h4><p>Kesalahan paling fatal pada anuitas ditunda selalu berasal dari salah hitung k sebanyak 1 periode.</p>
  <h4>Kesalahan umum</h4><p>Menulis k = 5 padahal pembayaran pertama di t = 5 (seharusnya k = 4).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung nilai k yang tepat dari narasi kontrak nyata</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerjemahan frasa seperti ditunda 3 tahun atau pembayaran pertama dilakukan pada awal tahun ke-5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah kalimat cerita menjadi pasangan (k, n) yang tidak ambigu.</p>
  <h4>Poin bahasan</h4><p>Frasa akhir tahun ke-m → t = m; awal tahun ke-m → t = m - 1; pembayaran pertama t_1 → k = t_1 - 1 (untuk _{k|}a_{n|}) atau k = t_1 (untuk _{k|}ä_{n|}).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tipe _{k|}a_{n|}: k = t_pertama - 1 dan n = t_terakhir - t_pertama + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah pembayaran dengan rumus (t_terakhir - t_pertama + 1) untuk memastikan nilai n tepat. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Frasa pembayaran pertama di akhir tahun ke-6 sampai akhir tahun ke-15: t_pertama = 6, t_terakhir = 15, maka k = 5 dan n = 15 - 6 + 1 = 10 (_{5|}a_{10|}). Latihan: terjemahkan frasa pembayaran dimulai 3 bulan dari sekarang selama 24 bulan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi waktu diskret.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan ambiguitas sebelum masuk ke perhitungan PV di Bab 10 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah pembayaran dengan (t_terakhir - t_pertama) sehingga kurang 1 pembayaran.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa nilai PV anuitas ditunda lebih kecil dibanding anuitas tanpa tunda</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi ekonomi bahwa menunggu k periode menurunkan nilai sekarang sebesar faktor v^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara intuitif efek penundaan dan memprediksi perubahan PV saat k bertambah.</p>
  <h4>Poin bahasan</h4><p>Faktor diskonto v^k; semakin panjang masa tunda k atau semakin tinggi i, semakin kecil PV di t = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i} = v^k · a_{n|i} kurang dari a_{n|i} untuk k ≥ 1 dan i positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai PV pada k = 0, 2, 5, dan 10 untuk melihat penyusutan eksponensial. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 10, i = 8%: a_{10|} = 6,710081. Jika ditunda 5 tahun, _{5|}a_{10|} = (1,08)^{-5} × 6,710081 = 4,566769 (turun 31,9%). Jika ditunda 10 tahun, nilainya turun menjadi 3,108066. Latihan: hitung penurunan persentase saat k = 3 pada i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Analisis sebaliknya (akumulasi saldo saat grace period) dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi dasar penetapan harga dana pensiun.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan a_{n|i} dengan (1+i)^k alih-alih v^k.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan _{k|}a_{n|i} vs _{k+1|}ä_{n|i} (kesetaraan arus kas yang sama)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa deret pembayaran yang sama persis dapat ditulis dalam dua notasi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah notasi _{k|}a_{n|i} menjadi _{k+1|}ä_{n|i} dan sebaliknya tanpa mengubah nilai uang.</p>
  <h4>Poin bahasan</h4><p>Arus kas di t = k+1, ..., k+n dapat dipandang sebagai anuitas biasa ditunda k periode ATAU anuitas di muka ditunda k+1 periode.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i} = _{k+1|}ä_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesetaraan dengan menggeser kedua rumus ke t = 0: v^k·a_{n|} = v^{k+1}·(1+i)·a_{n|} = v^k·a_{n|}. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran di t = 5, 6, 7, 8, 9 dapat ditulis sebagai _{4|}a_{5|i} (nilai di t = 4 adalah a_{5|}, diskontokan 4 tahun) ATAU _{5|}ä_{5|i} (nilai di t = 5 adalah ä_{5|}, diskontokan 5 tahun). Keduanya identik! Latihan: tulis pembayaran di t = 3..10 dalam dua notasi berbeda.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan fleksibilitas notasi aktuaria.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan kebingungan saat dua buku teks memakai simbol berbeda untuk masalah sama.</p>
  <h4>Kesalahan umum</h4><p>Mengira _{4|}a_{5|} berbeda nilainya dari _{5|}ä_{5|}.</p>
  </details>
  <details>
  <summary><h3>E. Peran masa penundaan dalam produk asuransi dan pinjaman berjangka</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep teoritis ke empat aplikasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan contoh nyata anuitas ditunda dan menjelaskan mengapa pihak kontrak menyepakati masa tunda.</p>
  <h4>Poin bahasan</h4><p>Kredit mahasiswa (grace period); pensiun yang dibeli saat usia 35 dan mulai cair usia 60; cicilan mobil beli sekarang bayar 6 bulan lagi; obligasi dengan masa tenggang kupon.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam produk pensiun/investasi, masa tunda disebut accumulation phase dan masa pembayaran disebut payout phase.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa setiap aliran dana yang tidak mulai di t = 0 atau t = 1 adalah anuitas ditunda. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Seseorang menabung sekaligus Rp250 juta di usia 40 untuk menerima dana pensiun tahunan mulai usia 60 (k = 19 untuk tipe _{19|}a_{n|} atau k = 20 untuk tipe _{20|}ä_{n|}). Latihan: identifikasi fase akumulasi dan pencairan dari dua produk keuangan nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas probabilitas kematian (survival probability) yang dibahas pada cabang asuransi jiwa.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks motivasi sebelum mempelajari rumus lengkap Bab 10-12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunga yang terus terakumulasi selama masa tenggang pembayaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Nilai Sekarang Anuitas Biasa Ditunda (_{k|}a_{n|})</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami perhitungan nilai sekarang di t = 0 untuk anuitas biasa yang tertunda k periode melalui dua metode ekuivalen.</p>
  <details>
  <summary><h3>A. Metode dua langkah: PV di t = k lalu diskontokan v^k ke t = 0</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode paling intuitif dan paling tahan kesalahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV = R · v^k · a_{n|i} untuk sembarang kombinasi k, n, dan i.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tarik semua pembayaran ke t = k (satu periode sebelum bayar pertama) → R·a_{n|i}; Langkah 2: diskontokan dari t = k ke t = 0 → kali v^k.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i} = v^k · a_{n|i} = v^k · (1 - v^n) / i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar titik jangkar sementara di t = k, lalu tarik mundur k langkah ke t = 0. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran Rp10 juta pada t = 4, 5, 6, 7, 8 (k = 3, n = 5) pada i = 7%: Langkah 1, PV(3) = 10·a_{5|7%} = Rp41,001974 juta. Langkah 2, PV(0) = 41,001974 × (1,07)^{-3} = Rp33,469825 juta. Latihan: hitung PV di t = 0 untuk pembayaran Rp15 juta di t = 6..12 pada i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Khusus suku bunga konstan i.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode standar di sebagian besar buku teks dan ujian.</p>
  <h4>Kesalahan umum</h4><p>Mendiskontokan dengan v^{k+1} sehingga PV menjadi kurang 1 periode.</p>
  </details>
  <details>
  <summary><h3>B. Metode pengurangan: _{k|}a_{n|i} = a_{k+n|i} - a_{k|i}</h3></summary>
  <p><strong>Catatan:</strong> Memahami metode kedua yang memandang anuitas ditunda sebagai selisih dua anuitas penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus pengurangan a_{k+n|i} - a_{k|i} untuk cek silang cepat.</p>
  <h4>Poin bahasan</h4><p>Tambahkan k pembayaran fiktif di t = 1..k agar menjadi a_{k+n|i}, lalu kurangkan kembali pembayaran fiktif a_{k|i}.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i} = a_{k+n|i} - a_{k|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan nilai total periode (k + n) benar sebelum mengurangkan a_{k|i}. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh Bab 10A (k = 3, n = 5, i = 7%): a_{8|7%} = 5,971299, a_{3|7%} = 2,624316. Selisihnya = 3,346982. Dikalikan Rp10 juta = Rp33.469.823 (identik!). Latihan: verifikasi untuk k = 4, n = 6, i = 9%.</p>
  <h4>Batas Cakupan</h4><p>Sangat cepat bila membaca tabel anuitas biasa yang sudah tercetak.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan Bab 10A sebagai protokol verifikasi silang.</p>
  <h4>Kesalahan umum</h4><p>Menulis a_{n|i} - a_{k|i} (lupa menjumlahkan k + n pada suku pertama).</p>
  </details>
  <details>
  <summary><h3>C. Bentuk pecahan tertutup (v^k - v^{k+n}) / i</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perhitungan langsung dalam satu baris kalkulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menghitung _{k|}a_{n|i} dari selisih dua pangkat v.</p>
  <h4>Poin bahasan</h4><p>Aljabar v^k(1 - v^n)/i = (v^k - v^{k+n})/i; keuntungan efisiensi untuk perhitungan spreadsheet dan skrip.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i} = (v^k - v^{k+n}) / i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung v^k dan v^{k+n}, kurangkan, lalu bagi i. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k = 3, n = 5, i = 7%: v^3 = 0,816298, v^8 = 0,582009. Maka (0,816298 - 0,582009)/0,07 = 3,346982. Latihan: hitung untuk k = 5, n = 10, i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan satu kali pembagian dengan i.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemrograman rumus analitis tanpa fungsi anuitas bawaan.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada pembilang menjadi (v^{k+n} - v^k)/i.</p>
  </details>
  <details>
  <summary><h3>D. Penilaian anuitas biasa ditunda saat suku bunga berubah di masa tunda vs masa bayar</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus realistis ketika grace period memiliki suku bunga i_1 berbeda dari suku bunga cicilan i_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV = R · (1 + i_1)^{-k} · a_{n|i_2}.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas kedua periode: a_{n|} memakai i_2 (saat pembayaran terjadi), sedangkan diskonto v^k memakai i_1 (saat penundaan terjadi).</p>
  <h4>Definisi &amp; notasi</h4><p>PV(0) = R · (1 + i_1)^{-k} · a_{n|i_2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menggunakan metode pengurangan (a_{k+n} - a_k) jika i_1 ≠ i_2; wajib pakai metode dua langkah! Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran Rp20 juta di t = 4..8 (k = 3, n = 5). Bunga selama [0, 3] adalah i_1 = 6%, dan selama [3, 8] adalah i_2 = 9%. PV(3) = 20·a_{5|9%} = Rp77,7930 juta. PV(0) = 77,7930 × (1,06)^{-3} = Rp65,3165 juta. Latihan: hitung PV(0) jika i_1 = 8% dan i_2 = 6%.</p>
  <h4>Batas Cakupan</h4><p>Jika bunga berubah di tengah masa pembayaran, pecah lagi menjadi dua anuitas ditunda.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan metode dua langkah dibanding metode pengurangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus a_{k+n} - a_k ketika i_1 ≠ i_2.</p>
  </details>
  <details>
  <summary><h3>E. Menilai dua opsi anuitas ditunda dengan masa tunda berbeda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara adil dua tawaran investasi atau kewajiban yang berbeda waktu mulainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih opsi terbaik berdasarkan nilai sekarang di t = 0.</p>
  <h4>Poin bahasan</h4><p>Penyatuan semua opsi ke tanggal pembanding t = 0; analisis trade-off besar R vs lamanya masa tunda k.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan PV_A(0) dan PV_B(0); bagi penerima dana pilih PV terbesar, bagi pembayar pilih PV terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung PV masing-masing opsi dengan hati-hati pada nilai k dan n masing-masing. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 8%: Opsi A memberi Rp10 juta di t = 1..5 (PV = Rp39,927 juta); Opsi B memberi Rp13 juta di t = 4..8 (k = 3, n = 5, PV = 13 × 3,169542 = Rp41,204 juta). Penerima memilih Opsi B. Latihan: tentukan opsi terbaik pada i = 12%.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan faktor risiko kredit penerbit.</p>
  <h4>Keterkaitan</h4><p>Aplikasi pengambilan keputusan finansial nyata.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih nominal total R×n terbesar tanpa mendiskontokan masa tunda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Nilai Sekarang Anuitas di Muka Ditunda (_{k|}ä_{n|})</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas anuitas di muka yang pembayaran pertamanya jatuh tepat pada t = k (akhir masa tunda).</p>
  <details>
  <summary><h3>A. Metode dua langkah: PV = R · v^k · ä_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus nilai sekarang anuitas di muka yang ditunda k periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV di t = 0 untuk pembayaran di t = k, k+1, ..., k+n-1.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: evaluasi anuitas di muka tepat di t = k (saat pembayaran pertama jatuh) → R·ä_{n|i}; Langkah 2: diskontokan k periode ke t = 0 → kali v^k.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}ä_{n|i} = v^k · ä_{n|i} = v^k · (1 - v^n) / d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan titik jangkar sementara di tanggal pembayaran pertama t = k. Rujukan: Kellison (2009) §3.4; Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana pensiun Rp20 juta dibayar tiap awal tahun pada t = 5, 6, 7, 8, 9 (k = 5, n = 5) pada i = 7%: PV(5) = 20·ä_{5|7%} = Rp87,744225 juta. PV(0) = 87,744225 × (1,07)^{-5} = Rp62,560416 juta. Latihan: hitung PV(0) untuk pembayaran di t = 4..10 pada i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Khusus suku bunga konstan i.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan dari Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mendiskontokan dengan v^{k-1} (itu menghasilkan _{k-1|}ä_{n|i}, salah 1 periode).</p>
  </details>
  <details>
  <summary><h3>B. Metode pengurangan: _{k|}ä_{n|i} = ä_{k+n|i} - ä_{k|i}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk selisih dua anuitas di muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus pengurangan ä_{k+n|i} - ä_{k|i} untuk cek silang cepat.</p>
  <h4>Poin bahasan</h4><p>Pembayaran fiktif di t = 0..k-1 (sejumlah k pembayaran) membentuk ä_{k|i}; total t = 0..k+n-1 membentuk ä_{k+n|i}.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}ä_{n|i} = ä_{k+n|i} - ä_{k|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa k pembayaran fiktif dihilangkan tepat dari t = 0 hingga t = k - 1. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh Bab 11A (k = 5, n = 5, i = 7%): ä_{10|7%} = 7,515232, ä_{5|7%} = 4,387211. Selisih = 3,128021. Dikalikan Rp20 juta = Rp62.560.420 (identik!). Latihan: verifikasi untuk k = 3, n = 4, i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika suku bunga konstan sepanjang [0, k+n].</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung k karena konfirmasi silang dua jalur.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan ä_{k-1|i} sehingga pembayaran di t = k - 1 ikut terbawa.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk pecahan tertutup (v^k - v^{k+n}) / d</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan perhitungan dalam satu baris pecahan berbasis d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung _{k|}ä_{n|i} langsung menggunakan v dan d.</p>
  <h4>Poin bahasan</h4><p>Perbandingan langsung dengan (v^k - v^{k+n})/i untuk melihat faktor pengali (1 + i).</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}ä_{n|i} = (v^k - v^{k+n}) / d = (1 + i) · _{k|}a_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus ini bila ingin menghemat satu langkah perkalian di spreadsheet. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 5, n = 5, i = 7%: v^5 = 0,712986, v^{10} = 0,508349, d = 0,07/1,07 = 0,065421. Maka (0,712986 - 0,508349)/0,065421 = 3,128021. Latihan: cek bahwa 3,128021 / 1,07 = _{5|}a_{5|7%}.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk parameter konstan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi simetri dengan Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan i alih-alih d.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus k = 1: anuitas di muka ditunda satu periode = anuitas biasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan identitas elegan _{1|}ä_{n|i} = a_{n|i}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara visual mengapa pembayaran di t = 1..n adalah anuitas biasa.</p>
  <h4>Poin bahasan</h4><p>Pembayaran pertama tepat di t = 1 dan terakhir di t = n; kesetaraan rumus v·ä_{n|} = a_{n|}.</p>
  <h4>Definisi &amp; notasi</h4><p>_{1|}ä_{n|i} = a_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji identitas pada k = 1 sebagai cek konsistensi definisi. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontrak sewa 5 tahun dimulai 1 tahun dari sekarang (t = 1, 2, 3, 4, 5) sama persis dengan anuitas biasa 5 tahun a_{5|i}! Latihan: buktikan secara aljabar bahwa ä_{n+1|} - ä_{1|} = a_{n|}.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai jembatan konseptual paling bersih antara Buku 06 dan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh keluarga anuitas biasa dan di muka.</p>
  <h4>Kesalahan umum</h4><p>Melakukan diskonto ekstra pada anuitas yang sebenarnya sudah dimulai di t = 1.</p>
  </details>
  <details>
  <summary><h3>E. Penilaian anuitas di muka ditunda dengan suku bunga berbeda (i_1 dan i_2)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung PV ketika masa tunda memakai i_1 dan masa pencairan memakai i_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV = R · (1 + i_1)^{-k} · ä_{n|i_2}.</p>
  <h4>Poin bahasan</h4><p>Batas pergantian bunga tepat di t = k (saat pembayaran pertama dilakukan); penggunaan metode dua langkah wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>PV(0) = R · (1 + i_1)^{-k} · ä_{n|i_2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembayaran pertama di t = k sudah berada di rezim bunga i_2. Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana pensiun Rp30 juta di t = 5..14 (k = 5, n = 10). Selama [0, 5] bunga i_1 = 8%, dan selama [5, 14] bunga i_2 = 6%. PV(5) = 30·ä_{10|6%} = Rp234,0508 juta. PV(0) = 234,0508 × (1,08)^{-5} = Rp159,2910 juta. Latihan: hitung jika i_1 = 6% dan i_2 = 8%.</p>
  <h4>Batas Cakupan</h4><p>Jika bunga berganti di t = k + 2, pecah menjadi pembayaran t = k, k+1 dan sisa anuitas.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk perencanaan dana pensiun konservatif saat memasuki masa pensiun.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi i_1 dan i_2 pada rumus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Nilai Akhir Anuitas Ditunda dan Pengaruh Masa Penundaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjawab pertanyaan krusial: apakah masa penundaan k memengaruhi nilai akhir tepat di akhir masa pembayaran?</p>
  <details>
  <summary><h3>A. Teorema invariansi nilai akhir anuitas ditunda terhadap k</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika saldo dievaluasi di akhir masa pembayaran, nilai k tidak mengubah nilai akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan FV(t = k + n) = R · s_{n|i} untuk anuitas biasa ditunda dan R · s̈_{n|i} untuk anuitas di muka ditunda.</p>
  <h4>Poin bahasan</h4><p>Perkalian (1 + i)^{k+n} · v^k = (1 + i)^n; masa tunda kosong (tidak ada setoran) tidak menyumbang apa-apa ke nilai akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>FV(t = k + n) dari _{k|}a_{n|i} = R · s_{n|i}; FV(t = k + n) dari _{k|}ä_{n|i} = R · s̈_{n|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah setoran aktual n dan terapkan rumus nilai akhir standar tanpa memedulikan k. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp10 juta pada t = 6, 7, 8, 9, 10 (k = 5, n = 5) pada i = 8%. Nilai akhir di t = 10 adalah 10·s_{5|8%} = Rp58.666.010, persis sama dengan 5 setoran di t = 1..5 dievaluasi di t = 5! Latihan: hitung nilai di t = 10 jika setoran dilakukan di t = 5, 6, 7, 8, 9.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila tidak ada penundaan tambahan sesudah pembayaran terakhir.</p>
  <h4>Keterkaitan</h4><p>Sering mengejutkan mahasiswa dan sangat sering dijadikan soal konseptual.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan s_{n|i} dengan (1 + i)^k saat mengevaluasi di t = k + n.</p>
  </details>
  <details>
  <summary><h3>B. Kapan masa tunda memengaruhi FV: ketika ada dana awal yang disisihkan di t = 0</h3></summary>
  <p><strong>Catatan:</strong> Membedakan saldo hasil setoran tertunda vs saldo dana lump-sum di t = 0 yang mendanai masa tunda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung akumulasi utang atau dana awal selama masa tunda k sebelum cicilan dimulai.</p>
  <h4>Poin bahasan</h4><p>Dana awal P_0 di t = 0 tumbuh menjadi P_0·(1+i)^k di akhir masa tunda; efek kapitalisasi bunga masa tenggang pada kredit pendidikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Saldo utang di akhir grace period t = k adalah L_k = L_0 · (1 + i)^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Majukan pokok pinjaman selama k periode terlebih dahulu sebelum menghitung besar cicilan R. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjaman Rp100 juta diambil di t = 0 pada i = 8%. Tidak ada cicilan di t = 1, 2, 3 (grace period). Pada t = 3, utang tumbuh menjadi 100·(1,08)^3 = Rp125.971.200. Cicilan baru dihitung dari saldo ini! Latihan: hitung saldo di t = 4 jika grace period 4 tahun.</p>
  <h4>Batas Cakupan</h4><p>Bila bunga disubsidi pemerintah selama masa tunda, pokok tidak bertumbuh.</p>
  <h4>Keterkaitan</h4><p>Aplikasi paling nyata pada kredit mahasiswa (student loan) dan proyek infrastruktur.</p>
  <h4>Kesalahan umum</h4><p>Menghitung cicilan dari pokok awal Rp100 juta tanpa mengkapitalisasi bunga masa tunda.</p>
  </details>
  <details>
  <summary><h3>C. Nilai akhir anuitas ditunda dengan tambahan waktu tunggu m periode setelah selesai</h3></summary>
  <p><strong>Catatan:</strong> Menangani struktur lengkap: tunda k → bayar n → diam m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai di t = k + n + m dari rangkaian pembayaran tertunda.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: evaluasi di akhir pembayaran (t = k + n); Langkah 2: kalikan (1 + i)^m; tidak dipengaruhi oleh k.</p>
  <h4>Definisi &amp; notasi</h4><p>FV(t = k + n + m) = R · s_{n|i} · (1 + i)^m (atau R · s̈_{n|i} · (1 + i)^m untuk di muka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus hanya pada n (jumlah pembayaran) dan m (waktu diam sesudah bayar terakhir). Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp5 juta di t = 4, 5, 6, 7 (k = 3, n = 4) lalu didiamkan hingga t = 10 (m = 3) pada i = 6%. Nilai di t = 10 = 5·s_{4|6%}·(1,06)^3 = 21,87308 × 1,191016 = Rp26.051.188. Latihan: uji dengan menggeser dari PV(0).</p>
  <h4>Batas Cakupan</h4><p>Pastikan tanggal akhir m dihitung tepat dari akhir periode pembayaran ke-n.</p>
  <h4>Keterkaitan</h4><p>Melengkapi semua kemungkinan titik evaluasi pada garis waktu anuitas.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan (1 + i)^{k+m} padahal masa tunda k tidak memiliki dana yang mengendap.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan dua rencana tabungan dengan titik mulai berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsekuensi finansial nyata dari menunda mulai menabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung selisih kekayaan di usia pensiun antara penabung awal dan penabung terlambat.</p>
  <h4>Poin bahasan</h4><p>Ilustrasi kekuatan bunga majemuk; perbandingan jumlah total setoran vs saldo akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Penabung A (t = 1..10, diam 20 tahun) vs Penabung B (tunda 10 tahun, setor t = 11..30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Bab 12C untuk Penabung A dan Bab 12A untuk Penabung B. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 8%: A setor Rp10 juta/thn hanya 10 kali (t = 1..10) lalu diam 20 tahun → FV(30) = 10·s_{10|8%}·(1,08)^{20} = Rp675,21 juta. B setor Rp10 juta/thn 20 kali (t = 11..30) → FV(30) = 10·s_{20|8%} = Rp457,62 juta! A unggul Rp217,59 juta dengan setengah setoran! Latihan: cari R yang harus disetor B agar saldo akhirnya menyamai A.</p>
  <h4>Batas Cakupan</h4><p>Contoh edukasi keuangan klasik yang sangat kuat untuk ebook populer.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rumus teknis untuk menyampaikan wawasan hidup yang langsung terasa.</p>
  <h4>Kesalahan umum</h4><p>Mengira menyetor lebih banyak selama 20 tahun pasti mengalahkan 10 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Uji konsistensi bolak-balik PV(0) dan FV(k+n)</h3></summary>
  <p><strong>Catatan:</strong> Menutup analisis nilai akhir anuitas ditunda dengan pemeriksaan kesetaraan dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa PV(0) × (1 + i)^{k+n} = FV(k + n).</p>
  <h4>Poin bahasan</h4><p>Pengecekan tiga titik: t = 0, t = k, dan t = k + n.</p>
  <h4>Definisi &amp; notasi</h4><p>PV(0) · (1 + i)^{k+n} = PV(k) · (1 + i)^n = FV(k + n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji ini pada setiap soal multi-tahap untuk memastikan tidak ada kesalahan off-by-one. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada _{4|}a_{5|8%}: PV(0) = 2,934761; PV(4) = 3,992710; FV(9) = 5,866601. Cek: 2,934761 × (1,08)^9 = 5,866601 dan 3,992710 × (1,08)^5 = 5,866601. Semua cocok! Latihan: lakukan uji serupa untuk _{3|}ä_{6|7%}.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada suku bunga konstan i.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan siswa masuk ke identitas pengurangan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung eksponen (k + n) pada uji bolak-balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Identitas Pengurangan dan Pergeseran pada Anuitas Ditunda</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik manipulasi aljabar dan pemotongan garis waktu agar deret pembayaran yang memiliki celah (gap) atau blok berulang dapat diselesaikan cepat.</p>
  <details>
  <summary><h3>A. Menyelesaikan arus kas dengan celah pembayaran (skipped payments)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung PV dari anuitas panjang yang melewatkan beberapa periode pembayaran di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV arus kas berlubang memakai metode pengurangan a_{total} - _{k|}a_{gap}.</p>
  <h4>Poin bahasan</h4><p>Menghitung seolah-olah semua periode terbayar, lalu mengurangkan blok periode yang kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = R · (a_{N|i} - _{k|}a_{g|i}) = R · [a_{N|i} - (a_{k+g|i} - a_{k|i})].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan nilai k dan g dari celah pembayaran tepat sesuai garis waktu. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontrak 10 tahun membayar Rp10 juta di t = 1..10, tetapi tahun ke-4 dan ke-5 diliburkan (t = 4, 5 kosong). Pada i = 8%: PV = 10·(a_{10|8%} - _{3|}a_{2|8%}) = 10·(6,710081 - 1,415698) = Rp52.943.830. Latihan: uji dengan menjumlahkan a_{3|8%} + _{5|}a_{5|8%}.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna untuk analisis moratorium cicilan atau jadwal kupon libur.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dari rumus pengurangan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Mengira celah t = 4, 5 berarti k = 4 dan g = 2 (seharusnya k = 3, g = 2).</p>
  </details>
  <details>
  <summary><h3>B. Menggabungkan dua blok anuitas level berurutan (step-payment)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung PV ketika besar pembayaran berubah dari R_1 menjadi R_2 setelah beberapa tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun PV = R_1·a_{n_1|i} + R_2·_{n_1|}a_{n_2|i} atau versi lapisan.</p>
  <h4>Poin bahasan</h4><p>Metode blok berurutan vs metode lapisan dasar (R_1 selama penuh + selisih (R_2 - R_1) ditunda n_1 periode).</p>
  <h4>Definisi &amp; notasi</h4><p>PV = R_1 · a_{n_1 + n_2|i} + (R_2 - R_1) · _{n_1|}a_{n_2|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode lapisan bila R_2 lebih besar dari R_1 agar perhitungan lebih singkat. Rujukan: Broverman (2017) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran Rp5 juta di t = 1..5 dan Rp8 juta di t = 6..10 pada i = 6%. Metode lapisan: PV = 5·a_{10|6%} + 3·_{5|}a_{5|6%} = 36,800435 + 3·3,147323 = Rp46.242.404. Latihan: verifikasi memakai metode blok 5·a_{5|6%} + 8·v^5·a_{5|6%}.</p>
  <h4>Batas Cakupan</h4><p>Untuk kenaikan tetap tiap tahun (anuitas bertumbuh aritmetika), dipelajari di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjembatani anuitas level ke anuitas bertumbuh.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan R_2 penuh pada suku lapisan kedua alih-alih selisih (R_2 - R_1).</p>
  </details>
  <details>
  <summary><h3>C. Mengubah deret pembayaran tidak berawal di t = 1 dengan tiga lapis atau lebih</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur PV untuk kontrak 3 fase pembayaran (misal masa tunda, fase awal, fase penuh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah jadwal arus kas kompleks menjadi penjumlahan beberapa anuitas ditunda.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi garis waktu ke blok homogen; verifikasi batas sambung tiap blok.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = R_1 · _{k_1|}a_{n_1|i} + R_2 · _{k_2|}a_{n_2|i} + R_3 · _{k_3|}a_{n_3|i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan rentang waktu [t_awal, t_akhir] masing-masing blok sebelum mengonversi ke (k, n). Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontrak membayar Rp0 di t = 1..2, Rp10 juta di t = 3..5, dan Rp15 juta di t = 6..10 pada i = 7%: PV = 10·_{2|}a_{3|7%} + 15·_{5|}a_{5|7%} = 10(2,291727) + 15(2,923415) = Rp66.768.495. Latihan: hitung ulang dengan focal date t = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembayaran berubah setiap tahun secara acak.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan utama saat memodelkan proyek infrastruktur multi-tahap.</p>
  <h4>Kesalahan umum</h4><p>Salah menyambung k_2 sehingga satu pembayaran di t = 5 terhitung dua kali atau hilang.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan antara anuitas ditunda tak terbatas dan anuitas ditunda terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan intuisi awal bahwa _{k|}a_{n|i} adalah selisih dua aliran mulai t = k+1 dan t = k+n+1 (sebagai pengantar Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melihat pola pengurangan v^k/i - v^{k+n}/i = (v^k - v^{k+n})/i.</p>
  <h4>Poin bahasan</h4><p>Tampilan visual ekor tak hingga yang dipotong di t = k+n; jembatan langsung menuju perpetuitas di Buku 08.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i} = (v^k / i) - (v^{k+n} / i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas ini untuk memahami struktur matematis di balik rumus tertutup. Rujukan: Kellison (2009) §3.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 10%, aliran selamanya mulai t = 4 bernilai v^3/0,10 = 7,513148. Aliran selamanya mulai t = 9 bernilai v^8/0,10 = 4,665074. Selisihnya = 2,848074 = _{3|}a_{5|10%}. Latihan: uji identitas untuk k = 2, n = 4, i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Teori penuh perpetuitas dan limit formal berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Memberi transisi mulus menuju Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus ini dapat digunakan bila i = 0.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan silang dengan penjumlahan manual untuk kasus n kecil</h3></summary>
  <p><strong>Catatan:</strong> Membangun kepercayaan terhadap rumus ringkas melalui pembuktian suku demi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit formula anuitas ditunda dengan menjumlahkan C_t·v^t pada n ≤ 6.</p>
  <h4>Poin bahasan</h4><p>Daftar suku v^t yang dibayar; perbandingan hasil penjumlahan langsung dengan rumus tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>PV_cek = Σ R_t · v^t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi pemahaman soal cerita sulit, uji dengan n = 2 atau 3 secara manual. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 13A dengan celah t = 4, 5 (n total 6 saja): t = 1, 2, 3, 6 pada i = 8% memberi 10·(v + v^2 + v^3 + v^6) = 10·(0,925926 + 0,857339 + 0,793832 + 0,630170) = Rp32.072.670. Cek rumus: 10·(a_{6|} - _{3|}a_{2|}) = 10·(4,622880 - 1,415698) = Rp32.071.820 (selisih hanya karena pembulatan v^t). Latihan: uji presisi penuh untuk contoh 3 pembayaran.</p>
  <h4>Batas Cakupan</h4><p>Hanya praktis sebagai uji audit untuk n kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebiasaan diagnostik wajib saat memverifikasi hasil spreadsheet.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan rumus salah hanya karena selisih pembulatan kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Anuitas Ditunda dengan Pembayaran m-Kali per Tahun dan Konversi Lintas Tipe</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan paruh pertama (pembayaran m-kali setahun) dan paruh kedua (anuitas ditunda).</p>
  <details>
  <summary><h3>A. Rumus _{k|}a_{n|i}^{(m)} dan _{k|}ä_{n|i}^{(m)} pada satuan tahun</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti masa tunda k tahun diikuti pembayaran 1/m setiap 1/m tahun selama n tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV dari anuitas ditunda dengan pembayaran bulanan atau triwulanan.</p>
  <h4>Poin bahasan</h4><p>Masa tunda k tahun; pembayaran m·n kali; _{k|}a_{n|i}^{(m)} = v^k·a_{n|i}^{(m)}; _{k|}ä_{n|i}^{(m)} = v^k·ä_{n|i}^{(m)}.</p>
  <h4>Definisi &amp; notasi</h4><p>_{k|}a_{n|i}^{(m)} = v^k · (1 - v^n) / i^{(m)}; _{k|}ä_{n|i}^{(m)} = v^k · (1 - v^n) / d^{(m)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke satuan subperiode (K = m·k, N = m·n, j = (1+i)^{1/m}-1) atau pakai rumus v^k langsung. Rujukan: Kellison (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana pensiun Rp5 juta/bln (Rp60 juta/thn) dibayar tiap akhir bulan selama 15 tahun mulai setelah 10 tahun penundaan pada i = 7%: v^{10} = 0,508349, i^{(12)} = 0,067850, v^{15} = 0,362446. PV(0) = 60 juta × 0,508349 × (1 - 0,362446)/0,067850 = Rp286.603.980. Latihan: hitung untuk pembayaran tiap awal bulan.</p>
  <h4>Batas Cakupan</h4><p>Bila masa tunda k juga berbentuk pecahan tahun (mis. 6 bulan), ubah semuanya ke bulan.</p>
  <h4>Keterkaitan</h4><p>Standar aktuaria untuk valuasi manfaat pensiun bulanan.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan R bulanan Rp5 juta alih-alih R tahunan Rp60 juta saat memakai rumus ä^{(12)}.</p>
  </details>
  <details>
  <summary><h3>B. Masa tunda pecahan (misal ditunda 18 bulan untuk pembayaran bulanan)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus k tidak bulat tahun dengan memindahkan seluruh hitungan ke periode pembayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung K = jumlah periode tunda bulanan dan mengaplikasikan v_{bln}^K · a_{N|j}.</p>
  <h4>Poin bahasan</h4><p>Penyatuan satuan waktu ke bulan/triwulan; perhitungan j efektif per periode bayar.</p>
  <h4>Definisi &amp; notasi</h4><p>PV(0) = R_sub · (1 + j)^{-K} · a_{N|j} (atau ä_{N|j} untuk pembayaran di muka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Ubah masa tunda, durasi bayar, dan suku bunga ke basis frekuensi bayar; (2) Jalankan metode dua langkah. Rujukan: Broverman (2017) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Cicilan Rp3 juta per bulan selama 24 bulan dimulai pada bulan ke-7 (ditunda K = 6 bulan) pada i^{(12)} = 12% (j = 1%/bln): PV(6) = 3 juta × a_{24|1%} = Rp63.730.162. PV(0) = 63.730.162 × (1,01)^{-6} = Rp60.036.695. Latihan: hitung jika cicilan dimulai bulan ke-13 (K = 12).</p>
  <h4>Batas Cakupan</h4><p>Sangat sering muncul dalam promosi kartu kredit dan cicilan otomotif.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan betapa fleksibelnya metode konversi ke j.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan eksponen K = 0,5 tahun bersama suku bunga bulanan j = 1%.</p>
  </details>
  <details>
  <summary><h3>C. Konversi lintas tipe: mengubah anuitas biasa menjadi anuitas di muka yang ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar pembayaran pengganti R_baru jika sebuah kontrak berganti dari bayar akhir bulan menjadi bayar awal bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R_due = R_imm / (1 + j) dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Menjaga PV tetap sama: R_due · ä_{N|j} = R_imm · a_{N|j}; sifat independensi terhadap N.</p>
  <h4>Definisi &amp; notasi</h4><p>R_due = R_imm · v_sub = R_imm / (1 + j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi pembayaran anuitas biasa dengan (1 + j) untuk memperoleh pembayaran di muka yang setara. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Cicilan mobil Rp5 juta di akhir bulan pada j = 0,75%/bulan setara dengan cicilan di awal bulan sebesar 5.000.000 / 1,0075 = Rp4.962.779. Latihan: ubah sewa awal tahun Rp60 juta menjadi sewa akhir tahun pada i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika masa bayar dan suku bunga tidak berubah.</p>
  <h4>Keterkaitan</h4><p>Sering digunakan dalam negosiasi perubahan syarat sewa dan kredit.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan R_imm dengan (1 + j) alih-alih membaginya.</p>
  </details>
  <details>
  <summary><h3>D. Mengonversi cicilan tahunan menjadi cicilan bulanan ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Memecah premi atau sewa tahunan di muka menjadi 12 pembayaran bulanan di muka yang adil secara aktuaria.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R_bln = [R_thn / 12] · [d^{(12)} / d] yang lebih tinggi dari R_thn/12.</p>
  <h4>Poin bahasan</h4><p>Alasan mengapa perusahaan asuransi membebankan modal faktor lebih besar dari 1/12 (karena penundaan penerimaan kas).</p>
  <h4>Definisi &amp; notasi</h4><p>R_bln (di muka) = R_thn (di muka) · [d^{(12)} / d] / 12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kesetaraan: 12 × R_bln × ä_{1|}^{(12)} harus persis sama dengan R_thn × 1. Rujukan: Kellison (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Premi tahunan di muka Rp12.000.000 pada i = 8% (d = 0,074074, d^{(12)} = 0,076715): karena PV 12 premi bulanan di muka adalah R_bln × 12 × [d / d^{(12)}], maka R_bln = (12.000.000 / 12) × (0,076715 / 0,074074) = Rp1.035.649/bln (lebih tinggi 3,56% daripada Rp1.000.000/bln). Latihan: hitung R_bln pada i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya administrasi penagihan bulanan (expense loading).</p>
  <h4>Keterkaitan</h4><p>Salah satu rumus modal factor paling terkenal di industri asuransi jiwa.</p>
  <h4>Kesalahan umum</h4><p>Membagi premi tahunan langsung dengan 12 dan menganggapnya adil secara matematis.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung konversi dari anuitas ditunda ke anuitas langsung dengan R baru</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pembayaran bulanan ekuivalen jika grace period dibatalkan dan pembayaran langsung dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R_langsung = R_tunda · v^k.</p>
  <h4>Poin bahasan</h4><p>Prinsip penyamaan PV: R_langsung · a_{n|} = R_tunda · v^k · a_{n|}.</p>
  <h4>Definisi &amp; notasi</h4><p>R_langsung = R_tunda · (1 + i)^{-k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskontokan besar pembayaran tertunda selama k periode untuk memperoleh besar pembayaran tanpa tunda. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Cicilan Rp12 juta/thn selama 5 tahun yang ditunda 3 tahun pada i = 8% setara dengan cicilan langsung mulai tahun ke-1 sebesar 12 × (1,08)^{-3} = Rp9.525.987/thn. Latihan: ubah menjadi pembayaran di muka mulai t = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika durasi pembayaran n sama.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan biaya implisit yang tersembunyi di balik promo penundaan pembayaran.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembatalan grace period tidak mengubah besar cicilan yang adil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Mencari Masa Tunda (k), Durasi (n), dan Pembayaran (R) pada Anuitas Ditunda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik persamaan anuitas ditunda untuk menemukan variabel keputusan utama yang hilang.</p>
  <details>
  <summary><h3>A. Menghitung besar pembayaran R pada anuitas ditunda</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar penarikan dana pensiun atau cicilan pinjaman pasca grace period.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R = PV / (v^k·a_{n|i}) = PV·(1+i)^k / a_{n|i}.</p>
  <h4>Poin bahasan</h4><p>Akumulasi PV ke titik t = k menjadi L_k, lalu bagi dengan faktor anuitas a_{n|i} (atau ä_{n|i}).</p>
  <h4>Definisi &amp; notasi</h4><p>R = [PV · (1 + i)^k] / a_{n|i} (untuk biasa) atau [PV · (1 + i)^k] / ä_{n|i} (untuk di muka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Majukan pokok PV selama k periode; (2) Bagi hasil dengan faktor anuitas standar. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana Rp500 juta disimpan di t = 0 pada i = 8%, dibiarkan tumbuh 10 tahun, lalu ditarik 15 kali tiap awal tahun mulai t = 10. Saldo di t = 10 = 500·(1,08)^{10} = Rp1.079,462 juta. Maka R = 1.079,462 / ä_{15|8%} = 1.079,462 / 9,244237 = Rp116.771.400/thn. Latihan: hitung R jika penarikan mulai t = 11.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sisa warisan di akhir masa pencairan.</p>
  <h4>Keterkaitan</h4><p>Rumus inti dalam perencanaan dana pensiun pribadi.</p>
  <h4>Kesalahan umum</h4><p>Membagi PV awal Rp500 juta langsung dengan ä_{15|8%} tanpa menumbuhkannya 10 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Mencari lama masa penundaan k dari PV, R, n, dan i</h3></summary>
  <p><strong>Catatan:</strong> Menjawab berapa lama dana harus dibiarkan tumbuh sebelum mampu mendanai penarikan R selama n tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecahkan k menggunakan logaritma natural.</p>
  <h4>Poin bahasan</h4><p>Isolasi (1+i)^k = [R·a_{n|i}] / PV; syarat kelayakan R·a_{n|i} lebih dari PV.</p>
  <h4>Definisi &amp; notasi</h4><p>k = ln[ (R · a_{n|i}) / PV ] / ln(1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu nilai anuitas di awal pencairan (R·a_{n|i}), lalu hitung berapa tahun PV harus tumbuh untuk mencapainya. Rujukan: Kellison (2009) §3.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Seseorang punya dana Rp200 juta hari ini (i = 7%) dan ingin menarik Rp40 juta per tahun selama 10 tahun (akhir tahun). PV yang dibutuhkan saat mulai menarik adalah 40·a_{10|7%} = Rp280,943 juta. Maka k = ln(280,943/200)/ln(1,07) = 5,0228 tahun. Latihan: cari k jika i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Jika dana sekarang sudah melampaui R·a_{n|i}, penarikan dapat dimulai segera tanpa tunda.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk menghitung kapan seseorang boleh pensiun dini.</p>
  <h4>Kesalahan umum</h4><p>Salah membalik rasio di dalam logaritma sehingga memperoleh k negatif.</p>
  </details>
  <details>
  <summary><h3>C. Mencari durasi pembayaran n ketika masa tunda k sudah ditetapkan</h3></summary>
  <p><strong>Catatan:</strong> Menjawab berapa tahun dana pensiun mampu bertahan setelah melewati masa tunda k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung n dari saldo terakumulasi L_k = PV·(1+i)^k.</p>
  <h4>Poin bahasan</h4><p>Syarat dana bertahan selamanya: jika R ≤ L_k·i (atau L_k·d untuk di muka), dana tidak pernah habis (perpetuitas).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk biasa: n = -ln(1 - L_k·i / R) / ln(1 + i). Untuk di muka: n = -ln(1 - L_k·d / R) / ln(1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek terlebih dahulu apakah R lebih besar dari bunga tahunan L_k·i agar logaritma terdefinisi. Rujukan: Broverman (2017) §2.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana Rp300 juta ditunda 5 tahun pada i = 8% tumbuh menjadi L_5 = Rp440,798 juta. Bunga tahunan = Rp35,264 juta. Jika ditarik Rp60 juta tiap akhir tahun: 1 - 35,264/60 = 0,412269, maka n = -ln(0,412269)/ln(1,08) = 11,5134 tahun. Latihan: hitung n jika penarikan diperkecil menjadi Rp45 juta.</p>
  <h4>Batas Cakupan</h4><p>Bila penarikan tidak melebihi bunga tahunan, topik beralih ke perpetuitas (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 5B dan Bab 12B secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penarikan ≤ bunga membuat argumen ln() bernilai nol atau negatif.</p>
  </details>
  <details>
  <summary><h3>D. Mencari tingkat bunga implisit i dari anuitas ditunda</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan tingkat imbal hasil internal kontrak yang memiliki masa tunda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan f(i) = v^k·a_{n|i} - PV/R dan menaksir akar dengan interpolasi.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi terhadap i karena pangkat eksponensial v^k; penggunaan dua tebakan mengapit target.</p>
  <h4>Definisi &amp; notasi</h4><p>Cari i sehingga R · v^k · a_{n|i} = PV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tebakan awal yang masuk akal, evaluasi dua titik, lalu lakukan interpolasi linear. Rujukan: Kellison (2009) §3.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Bayar Rp100 juta hari ini untuk menerima Rp40 juta pada akhir tahun ke-4, 5, 6, 7 (k = 3, n = 4). Pada i = 10%, PV = 40·(1,1)^{-3}·a_{4|10%} = Rp95,263 juta (terlalu kecil). Pada i = 8%, PV = 40·(1,08)^{-3}·a_{4|8%} = Rp105,171 juta. Interpolasi linear memberi i ≈ 9,044%. Latihan: cek nilai PV di i = 9,044%.</p>
  <h4>Batas Cakupan</h4><p>Persamaan derajat tinggi tidak memiliki rumus aljabar tertutup.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung IRR pada produk asuransi endowmen dan pensiun.</p>
  <h4>Kesalahan umum</h4><p>Menaksir i dari selisih nominal (160-100)/100 dibagi 7 tahun tanpa bobot waktu.</p>
  </details>
  <details>
  <summary><h3>E. Analisis sensitivitas: mana lebih berdampak, menambah k 1 tahun atau memperpanjang n?</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh perubahan kecil pada masa tunda vs durasi pencairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efek finansial antara menunda pensiun 1 tahun vs menerima dana lebih lama.</p>
  <h4>Poin bahasan</h4><p>Menunda k + 1 tahun menurunkan kebutuhan modal hari ini sebesar faktor v; memperpanjang n di akhir hanya menambah v^{k+n+1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan modal dari menunda 1 tahun (k → k+1) jauh lebih besar daripada memangkas 1 tahun pembayaran terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai marginal v^k·R·a_{n|} vs v^{k+n+1}·R secara kuantitatif. Rujukan: Vaaler &amp; Daniel (2009) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R = Rp100 juta, k = 5, n = 10, i = 8%: PV awal = Rp456,677 juta. Menunda 1 tahun menurunkan PV menjadi Rp422,849 juta (hemat Rp33,828 juta). Sementara memangkas pembayaran terakhir (t = 15) hanya menghemat 100·v^{15} = Rp31,524 juta. Latihan: bandingkan pada k = 10, n = 15.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan aspek nilai waktu uang murni.</p>
  <h4>Keterkaitan</h4><p>Memberi insight strategis bernilai tinggi dalam perencanaan keuangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira memangkas 1 pembayaran di akhir selalu memberi penghematan yang sama dengan menunda 1 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Gabungan: Sewa Guna Usaha (Leasing), Premi Asuransi, dan Dana Pensiun</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan anuitas di muka dan anuitas ditunda pada tiga skenario profesional nyata.</p>
  <details>
  <summary><h3>A. Leasing kendaraan dengan uang muka (DP), sewa di muka, dan nilai sisa (residual)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung struktur pembayaran sewa yang memuat uang muka di t = 0 dan opsi beli di t = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan nilai: Harga_Tunai = DP + R·ä_{n|j} + RV·v^n.</p>
  <h4>Poin bahasan</h4><p>Perbedaan uang muka (DP) dan pembayaran sewa pertama; perlakuan nilai sisa (residual value) sebagai pembayaran tunggal di t = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Harga = DP + R · ä_{N|j} + RV · (1 + j)^{-N}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan apakah sewa pertama dibayar bersama DP di t = 0 (maka itu tipe anuitas di muka). Rujukan: Broverman (2017) §2.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil Rp400 juta disewa 36 bulan pada i^{(12)} = 9% (j = 0,75%/bln) dengan residual value Rp150 juta di t = 36 dan tanpa DP terpisah. PV yang didanai sewa = 400 - 150·(1,0075)^{-36} = Rp285,378 juta. Maka R = 285,378 / ä_{36|0,75%} = Rp9.007.378/bln. Latihan: hitung ulang jika ada DP Rp50 juta terpisah di luar sewa pertama.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan biaya asuransi kendaraan dan pajak pertambahan nilai.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Buku 01 (nilai sisa) dan Buku 07 (sewa di muka).</p>
  <h4>Kesalahan umum</h4><p>Menghitung sewa dari selisih (400 - 150) tanpa mendiskontokan nilai sisa Rp150 juta.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan premi tahunan di muka untuk mendanai dana pensiun ditunda</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah dua fase: menabung premi (fase akumulasi) untuk mendanai penarikan pensiun (fase pencairan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyamakan FV tabungan di t = k dengan PV pensiun di t = k.</p>
  <h4>Poin bahasan</h4><p>Gunakan focal date tepat di batas pensiun t = k: P · s̈_{k|i_1} = R · ä_{n|i_2}.</p>
  <h4>Definisi &amp; notasi</h4><p>P = [ R · ä_{n|i_2} ] / s̈_{k|i_1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung dana pensiun wajib di t = k; (2) Cari premi P di awal tiap tahun selama k tahun untuk mencapainya. Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pekerja menabung premi P tiap awal tahun selama 20 tahun (t = 0..19, i_1 = 8%) untuk menarik dana pensiun Rp120 juta tiap awal tahun selama 15 tahun (t = 20..34, i_2 = 6%). Dana wajib di t = 20 = 120·ä_{15|6%} = Rp1.235,398 juta. Maka P = 1.235,398 / s̈_{20|8%} = 1.235,398 / 49,422921 = Rp24.996.460/thn. Latihan: hitung P jika penarikan dimulai di t = 21 (akhir tahun).</p>
  <h4>Batas Cakupan</h4><p>Kasus murni finansial tanpa tabel mortalita aktuaria.</p>
  <h4>Keterkaitan</h4><p>Contoh paling lengkap yang menyatukan seluruh konsep Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Memakai s_{k|i_1} alih-alih s̈_{k|i_1} padahal premi dibayar di t = 0..k-1 dan dievaluasi di t = k.</p>
  </details>
  <details>
  <summary><h3>C. Kredit pendidikan dengan masa tenggang 4 tahun dan pelunasan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban cicilan sesudah mahasiswa lulus ketika bunga selama kuliah dikapitalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dua opsi: bayar bunga saja saat kuliah vs kapitalisasi penuh lalu cicil.</p>
  <h4>Poin bahasan</h4><p>Opsi A (kapitalisasi penuh): L_4 = L_0·(1+i)^4, R = L_4/a_{n|i}; Opsi B (bayar bunga saat kuliah): R_bunga = L_0·i, lalu cicil dari pokok L_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Total bunga Opsi A lebih tinggi karena bunga berbunga selama masa tenggang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total kas keluar dan cicilan bulanan kedua opsi untuk rekomendasi praktis. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjaman Rp100 juta pada i = 8%, masa tenggang 4 tahun, dicicil 10 tahun sesudah lulus. Opsi A: L_4 = Rp136,049 juta → R = Rp20,275 juta/thn (total bayar Rp202,75 juta). Opsi B: bayar Rp8 juta/thn di t = 1..4 (Rp32 juta) lalu cicil Rp14,903 juta/thn di t = 5..14 (total bayar Rp181,03 juta). Latihan: bandingkan pada i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghapusan utang berbasis pendapatan.</p>
  <h4>Keterkaitan</h4><p>Memberi nilai edukasi nyata mengenai bahaya kapitalisasi bunga masa tunda.</p>
  <h4>Kesalahan umum</h4><p>Mengira total pembayaran kedua opsi sama karena sama-sama melunasi pokok Rp100 juta.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan hadiah lotre: lump-sum hari ini vs anuitas di muka 20 tahun</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pilihan hadiah tunai yang dipotong terhadap cicilan tahunan di muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari tingkat bunga impas (breakeven yield) antara opsi tunai dan opsi cicilan.</p>
  <h4>Poin bahasan</h4><p>Persamaan L = R·ä_{n|i}; interpretasi bila investor dapat menghasilkan return lebih tinggi dari i_impas.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil lump-sum jika return investasi mandiri lebih besar dari i_impas; ambil anuitas jika lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio L/R = ä_{n|i}, lalu cari i_impas menggunakan interpolasi atau kalkulator. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hadiah nominal Rp20 miliar dibayar Rp1 miliar tiap awal tahun selama 20 tahun, atau ambil tunai Rp12 miliar hari ini. Target ä_{20|i} = 12,0000. Pada i = 6%, ä_{20|6%} = 12,1581; pada i = 6,5%, ä_{20|6,5%} = 11,7347. Interpolasi: i_impas ≈ 6,19%. Latihan: tentukan pilihan terbaik bila suku bunga aman bebas risiko 7%.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan perbedaan tarif pajak progresif antara penerimaan sekaligus vs bertahap.</p>
  <h4>Keterkaitan</h4><p>Studi kasus keputusan publik yang sangat mudah dipahami pembaca umum.</p>
  <h4>Kesalahan umum</h4><p>Memakai a_{20|i} padahal pembayaran pertama hadiah diberikan tepat saat menang (t = 0).</p>
  </details>
  <details>
  <summary><h3>E. Dana beasiswa sementara (term scholarship) dengan investasi awal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung modal awal yang harus disumbangkan donatur hari ini agar beasiswa berjalan mulai 2 tahun lagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan anuitas ditunda dan konversi pembayaran semesteran.</p>
  <h4>Poin bahasan</h4><p>Penentuan masa tunda semesteran; penghitungan biaya tahunan; penarikan dana tiap awal semester.</p>
  <h4>Definisi &amp; notasi</h4><p>PV_donasi = R_sem · (1 + j)^{-K} · ä_{N|j}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan j efektif per semester, lalu jumlahkan semester tunda K dan semester penyaluran N. Rujukan: Vaaler &amp; Daniel (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Donatur ingin mendanai beasiswa Rp25 juta tiap awal semester selama 6 tahun (N = 12 semester) mulai tepat 2 tahun lagi (K = 4 semester). Dengan i^{(2)} = 6% (j = 3%/semester): PV(4) = 25·ä_{12|3%} = Rp256,3156 juta. PV(0) = 256,3156 × (1,03)^{-4} = Rp227.733.093. Latihan: hitung ulang jika beasiswa dimulai 3 tahun lagi.</p>
  <h4>Batas Cakupan</h4><p>Untuk beasiswa abadi (selamanya), topik masuk ke perpetuitas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menutup bab studi kasus dengan masalah multi-parameter lengkap.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung K = 2 alih-alih 4 semester saat mengonversi 2 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Implementasi Kalkulator Finansial (Mode BGN vs END) dan Fungsi Spreadsheet</h2></summary>
<p><strong>Catatan:</strong> Bab ini mencegah kesalahan operasional paling umum di ruang kerja modern: salah mode tombol BGN/END dan argumen type di Excel/Google Sheets.</p>
  <details>
  <summary><h3>A. Mengoperasikan mode BGN pada kalkulator finansial (BA II Plus / HP 12C)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca tidak pernah lupa mengaktifkan dan menonaktifkan mode BGN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV, FV, PMT, N, dan I/Y pada anuitas di muka menggunakan kalkulator finansial.</p>
  <h4>Poin bahasan</h4><p>Pengaturan 2nd BGN → 2nd SET → tampilan BGN di layar; kebiasaan wajib mengembalikan ke END setelah selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Di kalkulator finansial: type/mode BGN = anuitas di muka; type/mode END = anuitas biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Aktifkan BGN; (2) Masukkan 4 variabel yang diketahui dengan konvensi tanda arus kas; (3) CPT variabel target; (4) Kembalikan ke END. Rujukan: Vaaler &amp; Daniel (2009) §0.3; Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>N = 5, I/Y = 8, PMT = -10000000, FV = 0, mode BGN → CPT PV menghasilkan +43.121.268. Jika lupa BGN (tetap END), keluar angka +39.927.100. Latihan: hitung PMT untuk N = 36, I/Y = 0,75, PV = 285378000, FV = 0 pada mode BGN.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan khusus kalkulator model lain tetap mengikuti konsep BGN vs END yang sama.</p>
  <h4>Keterkaitan</h4><p>Keterampilan teknis esensial untuk ujian CFA dan SOA FM.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan indikator BGN menyala sehingga seluruh soal anuitas biasa berikutnya ikut salah.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Excel/Google Sheets dengan argumen type = 1</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan fungsi bawaan =PV, =FV, =PMT, =NPER, dan =RATE secara tepat untuk anuitas di muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan semua variabel anuitas di muka ke sintaks fungsi spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Arti argumen kelima (type): 0 atau dikosongkan = biasa (END); 1 = di muka (BGN); konvensi tanda arus kas masuk (+) dan keluar (-).</p>
  <h4>Definisi &amp; notasi</h4><p>=PV(rate, nper, pmt, [fv], 1); =FV(rate, nper, pmt, [pv], 1); =PMT(rate, nper, pv, [fv], 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu isi parameter type secara eksplisit (1 untuk di muka, 0 untuk biasa) guna menghindari kesalahan baca rumus. Rujukan: Vaaler &amp; Daniel (2009) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>=PV(0.08, 5, -10000000, 0, 1) menghasilkan Rp43.121.268. =FV(0.08, 5, -5000000, 0, 1) menghasilkan Rp31.679.645. Latihan: tulis rumus =PMT untuk target FV Rp200 juta dalam 8 tahun pada i = 7% dengan setoran awal tahun.</p>
  <h4>Batas Cakupan</h4><p>Fungsi =NPV di Excel mengasumsikan arus kas mulai t = 1 (bukan t = 0).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat saat membangun model keuangan bisnis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan =NPV(rate, range) dengan memasukkan arus kas t = 0 ke dalam range.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung anuitas ditunda di spreadsheet (tanpa fungsi khusus bawaan)</h3></summary>
  <p><strong>Catatan:</strong> Mengombinasikan fungsi =PV ganda untuk memodelkan anuitas ditunda k periode secara dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat satu rumus Excel/Sheets dinamis yang menerima parameter k, n, R, dan i.</p>
  <h4>Poin bahasan</h4><p>Pola =PV(i, k, 0, -PV(i, n, -R, 0, type), 0); pengecekan otomatis untuk k = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus dinamis: =PV(i, k, 0, -PV(i, n, -R, 0, type), 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanda minus ganda di dalam dan luar seimbang agar hasil akhir bernilai positif. Rujukan: Broverman (2017) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 3, n = 5, R = 10000000, i = 0,07, type = 0: bagian dalam menghasilkan +41.001.974; bagian luar menghasilkan +33.469.823. Latihan: ubah type menjadi 1 dan bandingkan hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Alternatif lainnya adalah membuat kolom arus kas eksplisit per periode t = 0..k+n.</p>
  <h4>Keterkaitan</h4><p>Melatih pemodelan spreadsheet yang rapi dan mudah diaudit rekan kerja.</p>
  <h4>Kesalahan umum</h4><p>Salah menaruh argumen type = 1 pada fungsi =PV bagian luar.</p>
  </details>
  <details>
  <summary><h3>D. Menangani jadwal arus kas tak seragam dengan =NPV dan penambahan manual t = 0</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan arus kas di t = 0 (uang muka/premi pertama) dengan rangkaian t = 1..N di spreadsheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV kontrak anuitas di muka berlubang atau step-payment dengan =NPV.</p>
  <h4>Poin bahasan</h4><p>Struktur =CF_0 + NPV(rate, CF_1:CF_N); keuntungan audit visual per baris periode.</p>
  <h4>Definisi &amp; notasi</h4><p>PV_total = Sel_CF0 + NPV(rate, Sel_CF1:Sel_CFN).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah memasukkan sel t = 0 ke dalam argumen rentang fungsi =NPV. Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sewa di muka 4 tahun Rp10 juta (t = 0, 1, 2, 3) pada i = 8%: =10000000 + NPV(0.08, {10000000, 10000000, 10000000}) = Rp35.770.970. Latihan: uji dengan fungsi =PV(0.08, 4, -10000000, 0, 1).</p>
  <h4>Batas Cakupan</h4><p>Jika tanggal pembayaran tidak berjarak tepat sama, gunakan =XNPV.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 07 ke praktik pemodelan keuangan korporasi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai CF_0 ke dalam rentang NPV sehingga nilainya ikut terdiskontokan 1 periode.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa debugging saat angka kalkulator atau Excel terasa janggal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur 5 langkah melacak sumber kesalahan input di perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis dengan cepat kenapa hasil spreadsheet meleset faktor (1 + i) atau tanda minus.</p>
  <h4>Poin bahasan</h4><p>Lima cek: (1) Rasio hasil salah vs benar mendekati (1+i) → cek mode BGN/type; (2) Nilai negatif → cek tanda PMT/PV; (3) Meleset jauh → cek rate tahunan vs bulanan; (4) #NUM! → cek syarat R lebih besar dari PV·i; (5) P/Y dan C/Y kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio galat tepat sebesar (1 + i) adalah sidik jari pasti dari lupa mengaktifkan mode BGN / type = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai output dengan batas bawah/atas teoritis (misal ä harus lebih besar dari a dan kurang dari n). Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil PV muncul Rp39.927.100 padahal yang dicari Rp43.121.268 pada i = 8%, rasio 43.121.268/39.927.100 = 1,080000. Diagnostik instan: lupa type = 1! Latihan: diagnosis penyebab munculnya galat #NUM! pada =NPER(0.08, -5000000, 100000000, 0, 0).</p>
  <h4>Batas Cakupan</h4><p>Mencegah kesalahan operasional saat bekerja di bawah tenggat waktu ketat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman teori manual dengan praktik teknologi.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki rumus secara acak tanpa mengecek rasio kesalahan terhadap (1 + i).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Matriks Keputusan, Diagnostik Galat, dan Jembatan ke Anuitas Bertumbuh (Buku 08)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka memilih notasi yang tepat, audit kesalahan klasik, dan transisi kurikulum menuju anuitas bertumbuh serta perpetuitas.</p>
  <details>
  <summary><h3>A. Matriks keputusan pemilihan jenis anuitas (Ordinary vs Due vs Deferred)</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memetakan setiap deskripsi soal ke satu rumus utama tanpa ragu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tipe anuitas hanya dalam 10 detik dari titik pembayaran pertama dan terakhir.</p>
  <h4>Poin bahasan</h4><p>Pohon keputusan berdasarkan t_pertama (t = 0, t = 1, t lebih dari 1) dan titik evaluasi (t = 0 vs t = k+n).</p>
  <h4>Definisi &amp; notasi</h4><p>t_pertama = 0 → ä_{n|}; t_pertama = 1 → a_{n|}; t_pertama lebih dari 1 → _{t_1 - 1|}a_{n|} atau _{t_1|}ä_{n|}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar 3 titik pertama di garis waktu sebelum memutuskan simbol rumus. Rujukan: Kellison (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran mulai t = 0 selama 5 kali → ä_{5|}. Pembayaran mulai t = 1 selama 5 kali → a_{5|}. Pembayaran mulai t = 4 selama 5 kali → _{3|}a_{5|} atau _{4|}ä_{5|}. Latihan: klasifikasikan 6 skenario berbeda ke dalam matriks.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arus kas level; perubahan besar pembayaran masuk ke Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan isi Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis rumus tanpa menggambar titik pembayaran pertama di garis waktu.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan 10 kesalahan paling sering pada anuitas di muka dan ditunda</h3></summary>
  <p><strong>Catatan:</strong> Daftar waspada akhir agar seluruh jebakan klasik dapat dihindari secara permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan memperbaiki 10 kesalahan umum secara spontan.</p>
  <h4>Poin bahasan</h4><p>Lupa geser 1 periode (ä vs a); salah nilai k (off-by-one); memakai s̈ di t = n-1; mengira k mengubah FV(k+n); lupa kapitalisasi pokok selama masa tunda; memakai rumus pengurangan saat i_1 ≠ i_2; salah mengalikan R_bln dengan ä^{(12)}; lupa mengembalikan BGN ke END; memasukkan CF_0 ke =NPV; salah tanda logaritma pada k dan n.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kesalahan memiliki tanda diagnostik jelas berupa faktor (1 + i) atau batas tidak masuk akal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jawaban akhir dengan daftar periksa tiga titik: garis waktu, batas wajar, dan uji bolak-balik. Rujukan: Vaaler &amp; Daniel (2009) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Melupakan kapitalisasi bunga masa tunda membuat cicilan yang dihitung terlalu kecil tepat sebesar faktor v^k. Latihan: audit dua jawaban fiktif yang sengaja disisipi kesalahan k dan kesalahan BGN.</p>
  <h4>Batas Cakupan</h4><p>Dihususkan pada topik Buku 07.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai lembar ulasan cepat sebelum ujian.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi bolak-balik PV(0)·(1+i)^{k+n} = FV(k+n).</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa audit numerik 5 titik untuk setiap soal multi-tahap</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan alur pengecekan akhir sebelum menyerahkan laporan atau menjawab soal ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit 5 langkah secara disiplin pada kasus anuitas gabungan.</p>
  <h4>Poin bahasan</h4><p>Lima titik: (1) Hitung jumlah pembayaran n = t_akhir - t_awal + 1; (2) Cek kesesuaian periode i dan pembayaran; (3) Cek rentang a kurang dari ä kurang dari n; (4) Uji dua metode (dua langkah vs pengurangan); (5) Cek konsistensi PV dan FV.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi selisih antar dua metode harus kurang dari Rp10 pada kontrak ratusan juta rupiah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan presisi penuh selama perhitungan antara dan bulatkan hanya pada angka akhir. Rujukan: Broverman (2017) §2.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pada kasus dana pensiun Bab 16B: P·s̈_{20|8%} = Rp1.235,398 juta dan R·ä_{15|6%} = Rp1.235,398 juta. Selisih mendekati nol. Latihan: jalankan audit 5 titik pada kasus beasiswa Bab 16E.</p>
  <h4>Batas Cakupan</h4><p>Menjamin keandalan kalkulasi manual maupun spreadsheet.</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar kualitas seri Matematika Keuangan.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan faktor antara menjadi 3 desimal sebelum dikalikan nominal besar.</p>
  </details>
  <details>
  <summary><h3>D. Paket latihan sintesis terpadu Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan seluruh keterampilan buku lewat 5 soal berjenjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan kasus sewa di muka, konversi m-kali, anuitas ditunda dengan celah, pencarian k, dan kasus pensiun.</p>
  <h4>Poin bahasan</h4><p>Soal 1: ä vs s̈ dan tabel jadwal; Soal 2: p ≠ m (bulanan vs semesteran); Soal 3: celah pembayaran; Soal 4: pensiun dua fase dengan i_1 ≠ i_2; Soal 5: implementasi =PV ganda dan uji breakeven.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kelulusan mandiri: kelima soal lolos uji silang dua metode dengan selisih kurang dari 0,01%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan tanpa melihat catatan, lalu audit hasil memakai fungsi spreadsheet Bab 17. Rujukan: Kellison (2009) §3.6; Broverman (2017) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Soal 2 (R = Rp4 juta di awal bulan selama 2 tahun pada i^{(2)} = 8%): j_bln = (1,04)^{1/6} - 1 = 0,00655820, PV = 4 juta × ä_{24|j_bln} = Rp89.139.154. Cek dengan metode ä^{(12)}: hasil identik. Latihan: hitung FV di t = 2 tahun.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci disusun di lampiran buku produksi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembelajaran operasional Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan jawaban tanpa membandingkan dengan metode alternatif.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 08 (Anuitas Bertumbuh, Variabel, dan Perpetuitas)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh fondasi Buku 07 diperluas ketika pembayaran tidak lagi konstan atau berlangsung selamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dua ekstensi berikutnya: pembayaran meningkat (aritmetika/geometri) dan limit n → ∞.</p>
  <h4>Poin bahasan</h4><p>Pratinjau rumus (Ia)_{n|}, (Iä)_{n|}, anuitas bertumbuh geometrik g, dan perpetuitas ditunda _{k|}a_{∞|} = v^k/i.</p>
  <h4>Definisi &amp; notasi</h4><p>Perpetuitas di muka ä_{∞|i} = 1/d = 1 + 1/i; perpetuitas ditunda _{k|}a_{∞|i} = v^k / i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati bahwa seluruh rumus Buku 08 tetap memakai teknik geser garis waktu dan faktor v^k dari Buku 07. Rujukan: Kellison (2009) §3.7; Vaaler &amp; Daniel (2009) §3.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Beasiswa abadi Rp25 juta tiap awal tahun yang mulai diberikan 3 tahun lagi (k = 3) pada i = 5% bernilai 25/d = 25 × (1,05/0,05) = Rp525 juta di t = 3; didiskontokan v^3 memberi donasi hari ini Rp453,515 juta (setara _{2|}a_{∞|5%} = 25·v^2/0,05). Latihan: bandingkan dengan beasiswa terbatas 20 tahun.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh anuitas bertumbuh dan perpetuitas berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Mengunci kontinuitas kurikulum Rumpun 02 Matematika Keuangan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus perpetuitas biasa 1/i langsung di titik pembayaran pertama (seharusnya 1/d).</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Broverman, Samuel A. (2017).</strong> <em>Mathematics of Investment and Credit</em> (Ed. 7). New Hartford, CT: ACTEX Learning. ISBN 978-1-63588-221-6. (Bab 2: <em>Level Payment Annuities</em>, khususnya <em>annuity-due</em> dan <em>deferred annuity</em>).</li>
<li><strong>Kellison, Stephen G. (2009).</strong> <em>The Theory of Interest</em> (Ed. 3). Boston: McGraw-Hill/Irwin. (Bab 3: <em>Basic Annuities</em> §3.3-§3.7; Bab 4: <em>More General Annuities</em> §4.2-§4.4).</li>
<li><strong>Vaaler, Leslie Jane Federer, &amp; Daniel, James W. (2009).</strong> <em>Mathematical Interest Theory</em> (Ed. 2). Washington, DC: Mathematical Association of America (edisi 3, 2019). (Bab 3: <em>Annuities</em> §3.2-§3.6; Bab 4: <em>Annuities with Different Payment and Conversion Periods</em>).</li>
</ul>
