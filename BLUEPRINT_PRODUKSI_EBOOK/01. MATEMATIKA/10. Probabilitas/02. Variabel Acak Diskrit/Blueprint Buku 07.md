<h1>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> satu variabel acak diskrit — fungsi massa peluang (PMF), fungsi sebaran kumulatif diskrit (CDF), fungsi survival, nilai harapan, hukum LOTUS, varian dan simpangan baku, sifat linier harapan dan penskalaan varian, momen dan momen pusat (kemencengan serta kurtosis), peubah indikator, latihan bertahap, tabel referensi, serta kajian kasus sebaran cacat per kotak; dua variabel acak bersama dan kovarians menjadi milik Buku 08, dan variabel acak kontinu menjadi milik rumpun 03.</p>

<details>
<summary><h2>Bab 1: Gagasan variabel acak</h2></summary>

<p><em>Konteks bab:</em> Bab 1 membahas <strong>Gagasan variabel acak</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Mengubah Hasil Acak Menjadi Bilangan Nyata</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka menjembatani teori peristiwa himpunan (rumpun 01) ke fungsi numerik yang dapat dirata-ratakan dan dianalisis secara aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan variabel acak sebagai fungsi dari ruang sampel Ω ke garis bilangan real ℝ.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep pemetaan X : Ω → ℝ; perbedaan antara hasil kualitatif (Angka/Gambar) dan nilai numerik X(ω); notasi huruf besar X untuk variabel dan huruf kecil x untuk nilai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X : Ω → ℝ; notasi peristiwa {X = x} ≡ {ω ∈ Ω : X(ω) = x}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan seluruh elemen ruang sampel ω ∈ Ω; tetapkan aturan numerik X(ω) untuk tiap elemen; kumpulkan semua nilai unik x yang mungkin terjadi sebagai ruang nilai (support).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar dua koin Ω = {AA, AG, GA, GG}, definisikan X = banyak sisi Angka. Pemetaannya: X(GG) = 0, X(AG) = X(GA) = 1, X(AA) = 2, sehingga support X adalah {0, 1, 2}. Latihan: definisikan Y = selisih mutlak dua mata dadu dan tentukan support Y.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada variabel acak skalar satu dimensi pada ruang sampel diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung Buku 01–06 (rumpun 01) sebagai pembuka rumpun 02 (Variabel Acak Diskrit). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan variabel acak X dengan nilai spesifik x, atau mengira X sendiri adalah sebuah angka tetap.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan Variabel Acak Diskrit dan Kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membedakan secara tegas nilai yang dapat dicacah (terhitung) dari nilai yang mengisi seluruh selang kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan variabel acak kehidupan nyata sebagai diskrit atau kontinu berdasarkan sifat himpunan nilainya.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan hingga atau tak hingga terhitung (ℕ₀) vs. selang real [a, b]; contoh cacat per kotak vs. waktu tunggu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X diskrit jika himpunan nilainya {x₁, x₂, ...} dapat didaftar; X kontinu jika nilainya mengisi suatu interval tanpa celah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Apakah di antara dua nilai yang berdekatan selalu ada nilai lain yang bermakna?' Jika tidak (terdapat loncatan satuan utuh), maka X diskrit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah pelanggan datang per jam ({0, 1, 2, ...}) adalah diskrit; tinggi badan atau durasi panggilan telepon ([0, ∞)) adalah kontinu. Latihan: klasifikasikan (a) jumlah sisi 6 dalam 10 lempar dadu, (b) massa paket dalam gram, (c) nomor lemparan hingga muncul 6 pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 07 membahas variabel acak diskrit saja; variabel acak kontinu dibahas pada rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan rumpun 02 terhadap rumpun 03 (Buku 12–16). Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira variabel yang tak berhingga nilainya (seperti banyak lemparan sampai berhasil {1, 2, 3, ...}) pasti kontinu; padahal tetap diskrit karena dapat dicacah.</p>

  </details>

  <details>
  <summary><h3>C. Membangun Ruang Nilai (Support) yang Tepat</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian mencantumkan seluruh nilai mungkin tanpa melewatkan nilai nol atau nilai batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan support X dan memetakan kembali setiap nilai x ke himpunan bagian peristiwa di Ω.</p>

  <h4>Poin bahasan</h4>
  <p>Pre-image X⁻¹({x}); partisi ruang sampel yang diinduksi oleh nilai-nilai X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peristiwa {X = x} dan {X = y} saling lepas untuk x ≠ y, dan ⋃_x {X = x} = Ω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji batas minimum dan maksimum dari hasil percobaan; periksa apakah setiap hasil mungkin di Ω memiliki tepat satu nilai x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari kotak berisi 2 bola merah dan 3 bola biru, diambil 2 bola tanpa pengembalian. Jika X = banyak merah terambil, support X = {0, 1, 2}. Jika yang tersedia hanya 1 merah, supportnya menyempit menjadi {0, 1}. Latihan: tentukan support X = banyak mobil merah di antara 4 mobil jika stok warna merah hanya 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada percobaan berhingga atau pola pencacahan jelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin syarat normalisasi Σ p(x) = 1 pada Bab 2 selalu lengkap. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai mustahil (misal x = 2 padahal stok merah cuma 1) atau lupa menyertakan x = 0.</p>

  </details>

  <details>
  <summary><h3>D. Notasi Ringkas Peristiwa dan Peluang</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca menulis peristiwa kompleks seperti {X ≤ 2} atau {1 < X ≤ 4} secara akurat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kalimat bahasa sehari-hari ('paling sedikit', 'paling banyak', 'kurang dari') ke ketaksamaan variabel acak.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan tegas '<' vs. '≤' dan '>' vs. '≥' pada data diskrit; aturan komplemen P(X ≥ 1) = 1 − P(X = 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X < k) = P(X ≤ k − 1) untuk X bernilai bilangan bulat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh bilangan bulat di support yang memenuhi kalimat soal sebelum menjumlahkan peluangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dadu X ∈ {1..6}, kalimat 'kurang dari 4' berarti {1, 2, 3} (P = 3/6 = 0,5), sedangkan 'paling banyak 4' berarti {1, 2, 3, 4} (P = 4/6 = 2/3). Latihan: tuliskan himpunan nilai X ∈ {0..5} untuk 'lebih dari 1 namun tidak melebihi 4'.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada support bilangan bulat; harus berhati-hati bila support memuat pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi Bab 3 (CDF) dan Bab 13 (latihan massa peluang). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan P(X < 3) dengan P(X ≤ 3) pada variabel diskrit sehingga kelebihan menghitung titik x = 3.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Awal: Merangkum Percobaan Menjadi Tabel Nilai</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan satu alur utuh dari percobaan acak, pemetaan nilai, hingga tabel distribusi sederhana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel pasangan nilai x dan peluang P(X = x) untuk satu eksperimen acak lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah: tentukan Ω → definisikan X → hitung peluang tiap nilai → verifikasi jumlah = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel distribusi 2 baris: baris x dan baris p(x) = P(X = x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan elemen Ω berdasarkan nilai x yang sama lalu jumlahkan peluang elemennya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar dua koin adil dengan X = banyak Angka: x = 0 (P = 0,25), x = 1 (P = 0,50), x = 2 (P = 0,25); jumlah = 1,00. Latihan: susun tabel distribusi untuk Y = jumlah mata dua dadu (nilai 2 sampai 12) atau selisih mutlaknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus satu variabel acak diskret; dua variabel bersama dibahas pada Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca langsung masuk ke definisi formal PMF di Bab 2. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang setiap nilai X dengan membagi 1 terhadap banyak nilai support (1/3), padahal tiap nilai belum tentu sama mungkin.</p>

  </details>

  <details>
  <summary><h3>F. Peta Jalan Buku 07 dan Batas Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan struktur 18 bab buku ini serta hubungannya dengan buku tetangga dalam rumpun Variabel Acak Diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi konsep PMF, CDF, harapan, varian, momen, dan indikator dalam rumpun 02.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga blok: sebaran (Bab 1–4), harapan/varian/momen/indikator (Bab 5–11), latihan &amp; kajian kasus (Bab 12–18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran akhir: menguasai analisis satu variabel acak diskret dari tabel PMF hingga evaluasi cacat per kotak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami Bab 2–4 untuk struktur peluang, Bab 5–11 untuk ukuran ringkasan distribusi, lalu uji pada Bab 12–18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika menganalisis sebaran cacat per kotak di Bab 18, pembaca akan menggabungkan PMF (Bab 2), harapan dan varian (Bab 5–7), serta tabel momen (Bab 17). Latihan: sebutkan perbedaan cakupan Buku 07 (1 variabel) dan Buku 08 (2 variabel bersama).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi bernama khusus secara mendalam (Bernoulli/Binomial/Poisson dibahas khusus di buku-buku berikutnya pada rumpun 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menautkan Buku 07 ke Buku 08 (Dua Variabel Acak Diskrit). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal rumus harapan dan varian tanpa memahami perbedaan PMF dan CDF.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi massa peluang</h2></summary>

<p><em>Konteks bab:</em> Bab 2 membahas <strong>Fungsi massa peluang</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi dan Dua Syarat Wajib PMF</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan fungsi massa peluang (PMF) p_X(x) sebagai aturan matematis yang memberi bobot peluang pada setiap nilai diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah rumus atau tabel memenuhi syarat sah sebagai fungsi massa peluang.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat nonnegativitas p_X(x) ≥ 0; syarat normalisasi Σ_x p_X(x) = 1; nilai p_X(x) = 0 di luar support.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X(x) = P(X = x), dengan p_X(x) ≥ 0 untuk semua x ∈ ℝ dan Σ_{x ∈ S} p_X(x) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi p(x) di setiap titik support untuk memastikan tidak ada angka negatif atau > 1; jumlahkan seluruh nilai dan pastikan tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p(x) = c·x untuk x ∈ {1, 2, 3, 4} menuntut c(1 + 2 + 3 + 4) = 10c = 1 ⇒ c = 0,1. Diperoleh p(1)=0,1; p(2)=0,2; p(3)=0,3; p(4)=0,4 (semua ≥ 0, jumlah = 1). Latihan: cari nilai konstanta c agar p(x) = c·x² pada {0, 1, 2, 3} menjadi PMF sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada PMF univariat diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Bab 3 (CDF), Bab 5 (Harapan), dan Bab 13 (latihan PMF). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji syarat nonnegativitas p(x) ≥ 0 ketika hanya memeriksa jumlah totalnya sama dengan 1.</p>

  </details>

  <details>
  <summary><h3>B. Representasi Tabel, Rumus, dan Diagram Batang PMF</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan tiga wajah PMF yang saling setara agar pembaca nyaman berpindah dari angka ke grafik dan rumus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar diagram batang (spike plot) PMF dari tabel maupun rumus dan membaca bentuk simetri atau kemencengannya.</p>

  <h4>Poin bahasan</h4>
  <p>Grafik garis vertikal (bukan histogram rapat kontinu); posisi puncak (modus); simetri vs. menceng kanan/kiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi setiap batang pada titik x tepat sama dengan nilai p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan nilai x di sumbu mendatar; gambar garis vertikal setinggi p_X(x) pada setiap x di support; amati titik tertinggi sebagai modus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: distribusi jumlah cacat per kotak: p(0)=0,50; p(1)=0,30; p(2)=0,15; p(3)=0,05 tampak jelas menceng ke kanan dengan modus di x = 0. Latihan: sketsa diagram batang untuk p(x) = (4 − |x − 3|)/9 pada {0, 1, 2, 3, 4, 5, 6} dan identifikasi modusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi grafis statis satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi visual terhadap nilai harapan (titik keseimbangan) pada Bab 5. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan puncak-puncak batang PMF dengan garis miring seolah ada peluang di titik x = 1,5.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Peluang Selang dan Peristiwa Majemuk dari PMF</h3></summary>

  <p><strong>Catatan:</strong> Melatih penjumlahan tepat suku-suku PMF untuk menjawab pertanyaan selang atau syarat gabungan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(a ≤ X ≤ b) dan P(X ≥ a) dengan benar dari tabel atau rumus PMF.</p>

  <h4>Poin bahasan</h4>
  <p>Additivitas peristiwa saling lepas; aturan komplemen untuk ekor panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a ≤ X ≤ b) = Σ_{a ≤ x ≤ b} p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan daftar eksplisit semua x ∈ support yang memenuhi syarat; jumlahkan nilai p_X(x) satu per satu; gunakan 1 − P(komplemen) bila lebih ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada p(x) = 0,1x untuk x ∈ {1, 2, 3, 4}, P(2 ≤ X < 4) = p(2) + p(3) = 0,2 + 0,3 = 0,5. Latihan: dari PMF cacat kotak subbab B, hitung P(X ≥ 1) memakai aturan komplemen dan P(1 ≤ X ≤ 2) langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjumlahan berhingga atau deret geometri sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan langsung pada latihan Bab 13 dan penghitungan risiko Bab 18. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan salah satu titik ujung saat menjumlahkan ketaksamaan '≤' vs. '<'.</p>

  </details>

  <details>
  <summary><h3>D. PMF Tak Berhingga Terhitung (Contoh Geometrik Sederhana)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan contoh klasik di mana support berupa seluruh bilangan asli {1, 2, 3, ...} namun jumlah peluangnya tetap 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi syarat normalisasi Σ_{x=1}^∞ p_X(x) = 1 memakai rumus deret geometri.</p>

  <h4>Poin bahasan</h4>
  <p>Deret geometri Σ_{k=0}^∞ r^k = 1/(1 − r) untuk |r| < 1; makna ekor tak hingga yang mengecil eksponensial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(x) = (1 − p)^{x−1} p untuk x = 1, 2, 3, ... dan 0 < p < 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan faktor konstan p; jumlahkan deret geometri dengan rasio r = 1 − p untuk membuktikan hasil = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lempar koin adil sampai muncul Angka pertama memberi p(x) = (1/2)^x untuk x = 1, 2, ...; jumlahnya adalah (1/2)/(1 − 1/2) = 1. Peluang butuh lebih dari 3 lemparan adalah 1 − (0,5 + 0,25 + 0,125) = 0,125. Latihan: buktikan c = 1/2 agar p(x) = c / 2^x pada {0, 1, 2, ...} menjadi PMF sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konseptual deret geometri saja; bahasan penuh distribusi Geometrik ada di buku berikutnya rumpun 02.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali konsep diskrit tak berhingga dari Bab 1B. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jumlah deret geometri sebagai 1/(1 − r) tanpa memastikan apakah suku pertamanya dimulai dari x = 0 atau x = 1.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Konstanta Normalisasi pada PMF Berparameter</h3></summary>

  <p><strong>Catatan:</strong> Melatih keterampilan aljabar mencari konstanta k ketika PMF diberikan dalam bentuk f(x) = k·g(x).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konstanta normalisasi k dan memastikan nilainya unik serta positif.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor skala k = 1 / Σ_x g(x); syarat g(x) ≥ 0 untuk seluruh support.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X(x) = g(x) / Σ_{t ∈ S} g(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah Z = Σ g(t) pada seluruh titik support; pastikan tidak ada g(t) negatif; bagi tiap g(x) dengan Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila g(x) = 1 / [x(x + 1)] pada x ∈ {1, 2, 3, 4}, gunakan pecahan parsial 1/x − 1/(x+1) sehingga jumlah teleskopiknya adalah 1 − 1/5 = 4/5 ⇒ k = 5/4 = 1,25. Latihan: cari k untuk g(x) = 2^x pada x ∈ {0, 1, 2, 3} (jumlah 15, k = 1/15).</p>

  <h4>Batas Cakupan</h4>
  <p>Aljabar penjumlahan diskret berhingga dan teleskopik sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mengantar langsung ke fungsi sebaran kumulatif (Bab 3). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai g(x) pada rentang yang salah (misal mulai x = 1 padahal soal menyertakan x = 0).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Fungsi sebaran kumulatif diskrit</h2></summary>

<p><em>Konteks bab:</em> Bab 3 membahas <strong>Fungsi sebaran kumulatif diskrit</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Fungsi Sebaran Kumulatif (CDF) F_X(x)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan ukuran peluang akumulatif dari −∞ sampai titik x yang berlaku seragam untuk semua bilangan real x.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi F_X(x) = P(X ≤ x) dan membedakannya dari PMF p_X(x).</p>

  <h4>Poin bahasan</h4>
  <p>Domain CDF adalah seluruh ℝ (bukan hanya support!); ketaksamaan inklusif '≤'; kontinuitas kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_X(x) = P(X ≤ x) = Σ_{t ≤ x} p_X(t) untuk setiap x ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap selang di antara dua titik support berturut-turut, jumlahkan seluruh bobot PMF yang berada di sebelah kiri atau tepat di titik tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk lempar 2 koin (X ∈ {0, 1, 2} dengan p = 0,25; 0,50; 0,25): F(x) = 0 (x < 0); 0,25 (0 ≤ x < 1); 0,75 (1 ≤ x < 2); 1 (x ≥ 2). Latihan: hitung F(1,5), F(1), dan F(−0,1) untuk distribusi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>CDF untuk variabel acak diskret berupa fungsi tangga.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan sebagai jembatan menuju CDF kontinu di rumpun 03. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan CDF hanya pada titik x ∈ {0, 1, 2} saja dan lupa menuliskan aturan pada interval real seperti 0 ≤ x < 1.</p>

  </details>

  <details>
  <summary><h3>B. Membaca dan Menggambar Grafik Fungsi Tangga</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemahaman visual titik tertutup (•) dan titik terbuka (○) pada lompatan CDF diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar grafik tangga F_X(x) secara akurat lengkap dengan penanda kontinuitas kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Tinggi loncatan = p_X(x_k); bagian datar antar titik support; konvensi bulatan penuh di ujung kiri setiap anak tangga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_X(x_k) = lim_{x → x_k⁺} F_X(x) (kontinu kanan) dan F_X(x_k⁻) = P(X < x_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis datar pada nilai F sebelum x₁ di tinggi 0; naikkan sebesar p(x_k) tepat di x_k dengan titik penuh di atas dan titik kosong di bawah; akhiri di tinggi 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada CDF dua koin subbab A, di x = 1 terdapat titik kosong pada (1; 0,25) dan titik penuh pada (1; 0,75), menandakan F(1) = 0,75 bukan 0,25. Latihan: gambar grafik tangga CDF untuk distribusi cacat kotak p = [0,50; 0,30; 0,15; 0,05] pada {0, 1, 2, 3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi satu variabel diskret berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas secara visual cara mengekstrak PMF dari CDF di Bab 4. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan bulatan penuh di ujung bawah loncatan (memakai definisi P(X < x) alih-alih P(X ≤ x)).</p>

  </details>

  <details>
  <summary><h3>C. Empat Sifat Universal CDF</h3></summary>

  <p><strong>Catatan:</strong> Merangkum ciri wajib setiap CDF agar pembaca dapat menguji apakah sebuah fungsi tangga sah sebagai CDF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi empat aksioma CDF: tak turun, batas 0 di −∞, batas 1 di +∞, dan kontinu kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Monoton tak turun (x₁ ≤ x₂ ⇒ F(x₁) ≤ F(x₂)); limit kiri 0; limit kanan 1; kontinuitas kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ F_X(x) ≤ 1; lim_{x→−∞} F_X(x) = 0; lim_{x→+∞} F_X(x) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keempat sifat satu per satu; bila ada bagian yang menurun atau melampaui 1, tolak fungsi tersebut sebagai CDF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi G(x) = 0 (x < 0), 0,6 (0 ≤ x < 1), 0,4 (1 ≤ x < 2), 1 (x ≥ 2) langsung ditolak karena turun dari 0,6 ke 0,4 di x = 1 (mengisyaratkan peluang negatif −0,2!). Latihan: cek keempat sifat pada F(x) = 1 − 2^{−⌊x⌋} untuk x ≥ 1 dan 0 untuk x < 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku umum untuk semua variabel acak (diskrit maupun kontinu).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori untuk seluruh rumpun 02 dan rumpun 03. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut fungsi tangga yang bernilai konstan 1 sejak awal sebagai 'tak sah' hanya karena datar; datar (tak turun) sepenuhnya sah.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Peluang Selang dari CDF</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan efisiensi menghitung P(a < X ≤ b) cukup dengan satu pengurangan F(b) − F(a).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keempat bentuk selang (a, b], [a, b], (a, b), dan [a, b) menggunakan F_X dan p_X.</p>

  <h4>Poin bahasan</h4>
  <p>P(a < X ≤ b) = F(b) − F(a); P(a ≤ X ≤ b) = F(b) − F(a⁻); P(X > a) = 1 − F(a).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a < X ≤ b) = F_X(b) − F_X(a) untuk setiap a < b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah titik ujung kiri a ikut masuk ke peristiwa; jika ikut, kurangkan F(a⁻) (nilai sebelum loncatan di a), bukan F(a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada CDF dua koin (F(0)=0,25; F(1)=0,75; F(2)=1), P(0 < X ≤ 2) = F(2) − F(0) = 0,75; sedangkan P(0 ≤ X ≤ 2) = F(2) − F(0⁻) = 1,00. Latihan: dari CDF cacat kotak, hitung P(1 ≤ X ≤ 2) dan P(1 < X ≤ 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Titik kunci yang mencegah galat batas paling umum pada variabel diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung rumus pemulihan PMF di Bab 4. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai F(b) − F(a) untuk menghitung P(a ≤ X ≤ b) sehingga bobot peluang tepat di x = a terbuang.</p>

  </details>

  <details>
  <summary><h3>E. Median dan Kuantil pada Variabel Acak Diskrit</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara membaca median dari grafik tangga CDF ketika garis mendatar 0,5 memotong tangga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan median dan kuartil dari tabel maupun grafik CDF diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi median m: P(X ≤ m) ≥ 0,5 dan P(X ≥ m) ≥ 0,5; kasus unik vs. interval datar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Median adalah nilai x terkecil sedemikian sehingga F_X(x) ≥ 0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis mendatar pada tinggi y = 0,5 di grafik CDF; catat titik loncatan pertama yang melewati atau tepat menyentuh garis 0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cacat kotak (F(0)=0,50; F(1)=0,80; F(2)=0,95; F(3)=1), nilai x terkecil dengan F(x) ≥ 0,5 adalah m = 0. Latihan: tentukan kuartil ketiga Q₃ (titik pertama F(x) ≥ 0,75) untuk distribusi tersebut (hasil Q₃ = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar kuantil dasar tanpa interpolasi kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran pemusatan sebelum membahas nilai harapan di Bab 5. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira median selalu terletak di tengah rentang support (1,5) alih-alih titik pertama dengan CDF ≥ 0,5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Hubungan massa dan kumulatif</h2></summary>

<p><em>Konteks bab:</em> Bab 4 membahas <strong>Hubungan massa dan kumulatif</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Dari PMF ke CDF: Akumulasi Kiri ke Kanan</h3></summary>

  <p><strong>Catatan:</strong> Memantapkan prosedur cepat mengubah tabel PMF menjadi tabel CDF lengkap melalui penjumlahan berjalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seluruh baris F_X(x) dari baris p_X(x) dengan metode penjumlahan kumulatif.</p>

  <h4>Poin bahasan</h4>
  <p>F(x_k) = F(x_{k−1}) + p(x_k); verifikasi nilai akhir tepat 1,00.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_X(x_k) = Σ_{i=1}^k p_X(x_i) untuk support terurut x₁ < x₂ < ... < x_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan support dari terkecil ke terbesar; salin nilai pertama p(x₁) ke F(x₁); tambahkan p(x_k) secara berurutan ke F sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p(1)=0,1; p(2)=0,2; p(3)=0,3; p(4)=0,4 menghasilkan F(1)=0,1; F(2)=0,3; F(3)=0,6; F(4)=1,0. Latihan: ubah PMF p(0)=0,2; p(2)=0,5; p(5)=0,3 menjadi fungsi tangga F(x) lengkap untuk semua x ∈ ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Support terurut berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan Bab 2 dan Bab 3 secara operasional. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai PMF tanpa mengurutkan support dari terkecil ke terbesar terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Dari CDF ke PMF: Besar Lompatan di Setiap Anak Tangga</h3></summary>

  <p><strong>Catatan:</strong> Membalik proses: mengekstrak bobot peluang tunggal p_X(x) dari fungsi tangga F_X(x).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan seluruh support dan nilai PMF hanya dari rumus potongan CDF.</p>

  <h4>Poin bahasan</h4>
  <p>p_X(x_k) = F_X(x_k) − F_X(x_k⁻); support adalah himpunan titik tempat F melompat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X(x) = F_X(x) − lim_{t → x⁻} F_X(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh titik batas interval tempat rumus F berubah; hitung nilai di kanan (F(x_k)) dikurangi nilai di kiri (F(x_k⁻)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika F(x) = 0 (x < 0); 0,3 (0 ≤ x < 2); 0,8 (2 ≤ x < 5); 1 (x ≥ 5), maka titik lompatnya {0, 2, 5} dengan p(0)=0,3; p(2)=0,5; p(5)=0,2. Latihan: ekstrak PMF dari F(x) = 0 (x < 1); 0,25 (1 ≤ x < 3); 0,25 (3 ≤ x < 4); 1 (x ≥ 4) — perhatikan tidak ada lompatan di x = 3!</p>

  <h4>Batas Cakupan</h4>
  <p>Titik tempat F tidak melompat memiliki p(x) = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Keterampilan kunci yang membedakan variabel diskrit (selisih) dari kontinu (turunan). Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap batas interval di rumus potongan pasti merupakan titik support meskipun tinggi tangganya tidak berubah.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Keduanya Memuat Informasi Identik (Korespondensi 1-1)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa PMF dan CDF adalah dua cara berbeda untuk menyajikan distribusi yang persis sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih mana yang lebih praktis: PMF (untuk nilai harapan dan titik tunggal) atau CDF (untuk selang dan simulasi).</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan PMF untuk E[X] dan modus; keunggulan CDF untuk P(a < X ≤ b), median, dan pembangkitan angka acak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi X ditentukan secara unik oleh p_X maupun oleh F_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan PMF saat soal menanyakan rata-rata atau nilai tepat; gunakan CDF saat soal menanyakan kumulatif 'paling banyak' atau perbandingan dua sebaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan peluang P(X ≤ 2) langsung terbaca 1 detik dari tabel CDF, sedangkan menghitung E[X] langsung terbaca dari tabel PMF. Latihan: pilih representasi tercepat untuk menjawab 3 pertanyaan berbeda pada sebaran cacat kotak.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan konseptual operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 2–4 dengan teknik hitung di Bab 5–7. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E[X] dengan mengalikan x × F(x) alih-alih x × p(x).</p>

  </details>

  <details>
  <summary><h3>D. Fungsi Kelangsungan Hidup (Tail / Survival Function)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan komplemen CDF S_X(x) = P(X > x) = 1 − F_X(x) yang sangat berguna dalam keandalan dan penjumlahan harapan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fungsi ekor P(X > x) dan menghubungkannya dengan rumus ekor harapan untuk bilangan bulat tak negatif.</p>

  <h4>Poin bahasan</h4>
  <p>S_X(x) = 1 − F_X(x); rumus cantik E[X] = Σ_{k=0}^∞ P(X > k) untuk X ∈ {0, 1, 2, ...}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X bernilai di {0, 1, 2, ...}: E[X] = Σ_{k=0}^∞ S_X(k) = Σ_{k=1}^∞ P(X ≥ k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan peluang ekor kanan pada tiap bilangan bulat k = 0, 1, 2, ... untuk memperoleh rata-rata tanpa mengalikan x dengan p(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cacat kotak p = [0,50; 0,30; 0,15; 0,05], diperoleh P(X ≥ 1) = 0,50; P(X ≥ 2) = 0,20; P(X ≥ 3) = 0,05. Jumlahnya = 0,50 + 0,20 + 0,05 = 0,75, tepat sama dengan E[X] = 0(0,50)+1(0,30)+2(0,15)+3(0,05) = 0,75! Latihan: buktikan kesamaan ini pada lempar dua koin.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ekor hanya berlaku untuk variabel acak bernilai bilangan bulat tak negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Trik super cepat yang memperkaya Bab 5 (nilai harapan diskrit). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Σ P(X ≥ k) untuk variabel acak yang bernilai negatif atau pecahan tak bulat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Singkat Konversi Dua Arah</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 4 dengan satu latihan cepat mengonversi PMF ↔ CDF ↔ Survival pada satu tabel lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel terpadu 4 kolom: x, p(x), F(x), dan S(x) = P(X > x).</p>

  <h4>Poin bahasan</h4>
  <p>Verifikasi F(x) + S(x) = 1 di setiap baris; cek selisih F(x_k) − F(x_{k−1}) = p(x_k).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas baris: F_X(x) + S_X(x) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi kolom kosong menggunakan hubungan selisih dan komplemen antar kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika x = 2 memiliki F(2) = 0,80 dan S(1) = 0,50, maka F(1) = 0,50 sehingga p(2) = 0,80 − 0,50 = 0,30. Latihan: lengkapi tabel 4 kolom untuk X ∈ {1, 2, 3, 4} dengan p = [0,1; 0,4; 0,3; 0,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan singkat sebelum masuk ke nilai harapan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok sebaran (Bab 1–4) dan membuka blok ukuran ringkasan (Bab 5–11). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara P(X ≥ x) dan P(X > x) saat mengisi kolom fungsi survival.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Nilai harapan diskrit</h2></summary>

<p><em>Konteks bab:</em> Bab 5 membahas <strong>Nilai harapan diskrit</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Nilai Harapan (Mean) sebagai Rata-rata Berbobot</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan ukuran pemusatan utama E[X] = Σ x·p_X(x) sebagai pusat massa atau titik keseimbangan grafik PMF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan dari tabel maupun rumus PMF serta menafsirkannya secara fisis.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi E[X] dan μ_X; analogi jungkat-jungkit (pusat massa); syarat konvergensi mutlak Σ |x|p(x) < ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = μ = Σ_{x ∈ S} x · p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap nilai x dengan peluangnya p(x); jumlahkan seluruh hasil kali tersebut; periksa bahwa hasilnya selalu berada di antara x_min dan x_maks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dadu adil enam sisi memberi E[X] = (1+2+3+4+5+6)/6 = 3,5. Nilai 3,5 tidak mungkin muncul dalam satu lemparan, tetapi merupakan rata-rata jangka panjangnya! Latihan: hitung E[X] untuk p = [0,50; 0,30; 0,15; 0,05] pada {0, 1, 2, 3} (hasil 0,75).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada jumlah berhingga atau deret konvergen mutlak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung Bab 6–10 dan soal cerita nilai hadiah undian Bab 15. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai harapan E[X] harus selalu merupakan salah satu nilai di dalam support X.</p>

  </details>

  <details>
  <summary><h3>B. Tafsiran Nilai Harapan sebagai Rata-rata Jangka Panjang</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan E[X] dengan frekuensi empiris saat percobaan diulang sangat banyak kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan intuitif antara rata-rata sampel x̄_n dan harapan teoritis μ.</p>

  <h4>Poin bahasan</h4>
  <p>Ilustrasi Hukum Bilangan Besar versi intuitif; perbedaan harapan satu kali main vs. total n kali main.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat n → ∞, rata-rata n ulangan bebas (X₁ + ... + X_n)/n cenderung mendekati E[X].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan E[X] dengan jumlah ulangan n untuk menaksir total kumulatif jangka panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila nilai harapan keuntungan bersih satu tiket undian adalah −Rp2.000, maka seseorang yang membeli 100 tiket diperkirakan mengalami rata-rata kerugian sekitar Rp200.000 dalam jangka panjang. Latihan: tafsirkan E[X] = 0,75 cacat per kotak untuk pengiriman 200 kotak.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuitif; pembuktian formal Hukum Bilangan Besar berada pada rumpun 04 (Teorema Batas).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar bagi Bab 16 (menaksir rata-rata jangka panjang). Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[X] = 0,75 menjamin setiap kotak berisi tepat 0 atau 1 cacat.</p>

  </details>

  <details>
  <summary><h3>C. Nilai Harapan pada Distribusi Simetris</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan jalan pintas geometris: jika PMF simetris terhadap titik c, maka E[X] = c tanpa perlu menghitung penjumlahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumbu simetri PMF untuk menemukan μ secara instan.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi simetri p_X(c − d) = p_X(c + d); contoh distribusi seragam diskrit {a, ..., b}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika distribusi simetris terhadap c dan E[|X|] < ∞, maka E[X] = c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesamaan peluang pasangan ujung kiri dan kanan (min dan maks); bila seluruh pasangan simetris terhadap titik tengah c, langsung tulis E[X] = c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah mata dua dadu X ∈ {2, ..., 12} simetris sempurna terhadap 7, sehingga E[X] = 7 tanpa harus menjumlahkan 11 suku. Latihan: tentukan nilai harapan distribusi seragam diskrit pada {10, 11, 12, 13, 14, 15, 16}.</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan pintas hanya sah bila simetri terpenuhi di seluruh support.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat waktu pada Bab 14 (latihan harapan dan varian). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai titik tengah (x_min + x_maks)/2 pada distribusi menceng seperti cacat kotak [0..3] (tengah 1,5 ≠ E[X] = 0,75).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Nilai Harapan Permainan dan Kontrak Asuransi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan E[X] pada masalah untung-rugi bersih dengan memperhitungkan biaya tiket atau premi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan bersih (pendapatan dikurangi biaya) untuk menilai keadilan suatu permainan.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi permainan adil (E[untung bersih] = 0); premi wajar (actuarially fair premium).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Bersih] = E[Hadiah] − Biaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun variabel acak hadiah kotor lalu kurangi harga tiket, atau langsung hitung tabel nilai bersih (negatif bila rugi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: asuransi barang senilai Rp10 juta dengan risiko rusak 2% dalam setahun memiliki nilai klaim harapan 0,02 × 10 juta = Rp200.000; itulah premi adil murni sebelum biaya administrasi dan laba perusahaan. Latihan: tentukan harga tiket adil untuk undian berhadiah utama Rp1 juta (peluang 0,01) dan hadiah hiburan Rp100 ribu (peluang 0,05).</p>

  <h4>Batas Cakupan</h4>
  <p>Model ekspektasi linier tanpa memperhitungkan penghindaran risiko (utilitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung menuju Bab 15 (soal cerita nilai hadiah undian). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan biaya tiket saat diminta menghitung nilai harapan keuntungan bersih.</p>

  </details>

  <details>
  <summary><h3>E. Catatan Kasus Tak Berhingga: Kapan E[X] Tidak Ada?</h3></summary>

  <p><strong>Catatan:</strong> Memberi wawasan singkat mengapa syarat konvergensi mutlak diperlukan dengan contoh paradoks klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi deret divergen seperti paradoks St. Petersburg di mana E[X] = ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Permainan gandakan taruhan dengan hadiah 2^k dan peluang 2^{−k}; suku jumlah 1 + 1 + 1 + ... = ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Σ_{x=1}^∞ 2^x · 2^{−x} = Σ 1 = ∞, maka nilai harapan tak berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah suku x·p(x) meluruh cukup cepat saat x → ∞ sebelum memanipulasi sifat linier E[X].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada paradoks St. Petersburg (lempar koin sampai muncul Angka pertama di lemparan ke-k dengan hadiah Rp2^k), tiap suku harapan bernilai Rp1 sehingga jumlah teoritisnya tak berhingga, walau dalam praktik terbatasi kekayaan bandar. Latihan: hitung harapan terbatas bila hadiah dipotong maksimum Rp1.024 (k ≥ 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengayaan konseptual satu subbab saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5A dengan syarat keberadaan momen pada Bab 10. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sifat E[X − X] = 0 ketika E[X] bernilai tak berhingga (∞ − ∞ tak terdefinisi).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Harapan fungsi peubah</h2></summary>

<p><em>Konteks bab:</em> Bab 6 membahas <strong>Harapan fungsi peubah</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Hukum Ahli Statistik Tak Sadar (LOTUS)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teorema praktis luar biasa yang memungkinkan menghitung E[g(X)] langsung dari PMF X tanpa perlu mencari PMF baru untuk Y = g(X).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus E[g(X)] = Σ g(x)·p_X(x) secara benar pada berbagai fungsi g(x).</p>

  <h4>Poin bahasan</h4>
  <p>Formulasi LOTUS; alasan matematis pengelompokan nilai y = g(x) yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[g(X)] = Σ_{x ∈ S} g(x) · p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu kolom nilai g(x) di bawah atau di samping tabel PMF X; kalikan g(x) dengan p_X(x); jumlahkan seluruh baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dadu adil, hitung E[X²] tanpa membuat tabel baru: E[X²] = (1²+2²+3²+4²+5²+6²)/6 = 91/6 ≈ 15,17. Perhatikan E[X²] = 15,17 ≠ (E[X])² = 3,5² = 12,25! Latihan: hitung E[|X − 3|] untuk dadu adil memakai LOTUS.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi skalar real g : ℝ → ℝ pada variabel diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi perhitungan E[X²] pada rumus varian Bab 7 dan momen Bab 10. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[g(X)] selalu sama dengan g(E[X]); kesamaan itu hanya dijamin untuk fungsi linier g(x) = ax + b.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung E[X²] dan Fungsi Polinomial</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca memakai LOTUS pada g(x) = x², x³, dan polinomial sederhana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[X²] dan E[aX² + bX + c] secara efisien dari satu tabel PMF.</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan E[X²] dengan rumus cepat varian; pemisahan koefisien konstanta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[aX² + bX + c] = a E[X²] + b E[X] + c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X] dan E[X²] sekali saja; substitusikan keduanya ke bentuk polinomial yang ditanyakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cacat kotak X ∈ {0..3} dengan p = [0,50; 0,30; 0,15; 0,05], diperoleh E[X] = 0,75 dan E[X²] = 0(0,5) + 1(0,3) + 4(0,15) + 9(0,05) = 1,35. Bila biaya denda per kotak adalah Y = 2X² + 5X, maka E[Y] = 2(1,35) + 5(0,75) = 6,45. Latihan: hitung E[(X − 1)²] dengan menguraikannya terlebih dahulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Polinomial derajat rendah hingga kubik.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan langsung pada rumus varian (Bab 7) dan kemencengan (Bab 10). Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan E[X²] dengan (E[X])² ketika menghitung biaya kuadratik.</p>

  </details>

  <details>
  <summary><h3>C. Ketidaksamaan Jensen untuk Fungsi Cembung (Sekilas)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual mengapa E[X²] ≥ (E[X])² selalu berlaku dan kapan tanda '=' terjadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali arah selisih antara E[g(X)] dan g(E[X]) untuk fungsi cembung seperti x², e^x, dan |x|.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi fungsi cembung (melengkung ke atas); E[X²] − (E[X])² ≥ 0 sebagai jaminan varian tak negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi cembung g: E[g(X)] ≥ g(E[X]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah grafik g(x) selalu berada di atas garis singgungnya (g''(x) ≥ 0); jika ya, rata-rata output selalu ≥ output dari rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dadu adil, E[1/X] = (1 + 1/2 + 1/3 + 1/4 + 1/5 + 1/6)/6 = 49/120 ≈ 0,4083, jelas lebih besar daripada 1/E[X] = 1/3,5 ≈ 0,2857 karena g(x) = 1/x cembung untuk x > 0! Latihan: bandingkan E[2^X] dengan 2^{E[X]} pada lempar satu koin {0, 1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif tanpa pembuktian analisis riil penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam mengapa varian tidak pernah bernilai negatif pada Bab 7. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan E[1/X] = 1/E[X] pada perhitungan kecepatan rata-rata atau rasio acak.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Harapan Biaya atau Diskon Berjenjang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekuatan LOTUS saat aturan g(x) berupa fungsi potongan (piecewise) seperti tarif progresif atau batas klaim.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan dari fungsi tangga/potongan yang sering muncul di bisnis dan teknik.</p>

  <h4>Poin bahasan</h4>
  <p>Deductible (biaya sendiri) asuransi g(x) = max(0, x − d); batas atas klaim g(x) = min(x, M).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[g(X)] = Σ_{x ∈ S} g(x) · p_X(x) tetap sah meskipun g(x) memiliki sudut patah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai g(x) di setiap baris tabel satu per satu sesuai aturan potongannya, lalu kalikan dengan p_X(x) dan jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila setiap kotak yang cacatnya > 1 dikenakan penalti denda Rp50 ribu per kelebihan cacat (g(x) = 50·max(0, x − 1)), untuk cacat kotak p = [0,50; 0,30; 0,15; 0,05] diperoleh g = [0; 0; 50; 100], sehingga E[denda] = 0,15(50) + 0,05(100) = 12,5 ribu rupiah per kotak. Latihan: hitung ulang jika penalti dikenakan Rp40 ribu untuk setiap cacat mulai cacat pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi diskret praktis satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori LOTUS dengan analisis biaya Bab 15 dan Bab 18. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi 50·max(0, E[X] − 1) = 0 yang secara fatal menyimpulkan denda rata-ratanya nol!</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan LOTUS dengan Mencari PMF Y = g(X) Dulu</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan kesamaan hasil kedua cara sambil menyoroti penghematan langkah dari LOTUS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[g(X)] dengan kedua metode pada satu contoh kecil untuk membangun keyakinan penuh.</p>

  <h4>Poin bahasan</h4>
  <p>Penggabungan nilai x berbeda yang menghasilkan y sama (many-to-one mapping).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y = X² untuk X ∈ {−1, 0, 1}, maka p_Y(1) = p_X(−1) + p_X(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[Y] dari PMF baru Y, lalu bandingkan dengan Σ x² p_X(x) langsung dari tabel X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X ∈ {−1, 0, 1} dengan p = [0,2; 0,5; 0,3] dan Y = X²: PMF baru Y memberi p_Y(0) = 0,5 dan p_Y(1) = 0,5 ⇒ E[Y] = 0,5. Dengan LOTUS langsung: (−1)²(0,2) + 0(0,5) + 1²(0,3) = 0,5. Identik! Latihan: ulangi perbandingan untuk g(X) = |X| pada support {−2, −1, 0, 1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup konseptual Bab 6 sebelum masuk ke ukuran sebaran Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan menautkan E[X²] langsung ke Bab 7 (Varian dan Simpangan Baku). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggabungkan peluang x = −1 dan x = +1 saat menyusun PMF Y = X².</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Varian dan simpangan baku</h2></summary>

<p><em>Konteks bab:</em> Bab 7 membahas <strong>Varian dan simpangan baku</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Varian sebagai Rata-rata Kuadrat Simpangan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan ukuran sebaran utama untuk membedakan dua distribusi yang rata-ratanya sama namun tingkat ketidakpastiannya berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Var(X) memakai definisi dasar E[(X − μ)²] dan menafsirkan artinya.</p>

  <h4>Poin bahasan</h4>
  <p>Simpangan terhadap rata-rata (X − μ); pengkuadratan agar positif dan negatif tidak saling meniadakan; notasi σ².</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = σ² = E[(X − μ)²] = Σ_{x ∈ S} (x − μ)² p_X(x) ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung μ = E[X] dulu; buat kolom (x − μ)²; kalikan dengan p_X(x); jumlahkan seluruh baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua permainan sama-sama berharapan 0: Game A (±1 dengan peluang 0,5) memberi Var = 1; Game B (±10 dengan peluang 0,5) memberi Var = 100 (jauh lebih berisiko!). Latihan: hitung Var(X) dari definisi dasar untuk lempar 1 koin {0, 1} (hasil 0,25).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada variabel acak diskret dengan E[X²] < ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung konsep E[g(X)] Bab 6. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata simpangan biasa E[X − μ] yang selalu bernilai 0 sehingga tak berguna mengukur sebaran.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Komputasi Cepat Var(X) = E[X²] − (E[X])²</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus pintas aljabar yang hampir selalu lebih cepat daripada definisi dasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan identitas Var(X) = E[X²] − μ² untuk perhitungan manual yang rapi.</p>

  <h4>Poin bahasan</h4>
  <p>Penjabaran (X − μ)² = X² − 2μX + μ²; sifat linier harapan; risiko galat pembatalan numerik bila μ sangat besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = E[X²] − (E[X])².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X] dan E[X²] dari tabel PMF; kurangkan kuadrat E[X] dari E[X²]; cek hasilnya wajib ≥ 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cacat kotak p = [0,50; 0,30; 0,15; 0,05] dengan E[X] = 0,75 dan E[X²] = 1,35, diperoleh Var(X) = 1,35 − 0,75² = 1,35 − 0,5625 = 0,7875. Untuk dadu adil: 91/6 − 3,5² = 35/12 ≈ 2,9167. Latihan: verifikasi hasil 0,7875 memakai definisi dasar Σ (x − 0,75)² p(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Hati-hati bila nilai X sangat besar dan rapat (misal 10.001, 10.002), gunakan pergeseran dulu (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus kerja utama untuk Bab 14, Bab 17, dan Bab 18. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung (E[X])² − E[X²] (terbalik) sehingga mendapat varian negatif.</p>

  </details>

  <details>
  <summary><h3>C. Simpangan Baku σ dan Kembalinya Satuan Asli</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa praktisi lebih suka melaporkan simpangan baku σ = √Var(X) ketimbang varian σ².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi varian ke simpangan baku dan menafsirkan besar sebarannya dalam satuan yang sama dengan data.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah satuan kuadrat (rupiah², kotak²) pada varian; akar kuadrat σ mengembalikan satuan asli (rupiah, kotak).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SD(X) = σ_X = √Var(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh Var(X) ≥ 0, tarik akar kuadratnya dan cantumkan satuan asli variabel X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cacat kotak, Var(X) = 0,7875 (cacat²) memberi SD(X) = √0,7875 ≈ 0,887 cacat per kotak. Artinya, fluktuasi khas di sekitar rata-rata 0,75 adalah sekitar ±0,89 cacat. Latihan: hitung simpangan baku dadu adil (√(35/12) ≈ 1,708).</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran dasar; batas peluang formal memakai σ (ketidaksamaan Chebyshev) dibahas di rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu komunikasi hasil analisis variabilitas di Bab 18. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis satuan varian sebagai satuan biasa tanpa tanda pangkat dua.</p>

  </details>

  <details>
  <summary><h3>D. Kapan Varian Bernilai Nol?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan sifat ketunggalan: satu-satunya variabel acak bervarian nol adalah variabel konstan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahwa Var(X) = 0 ⇔ P(X = c) = 1 untuk suatu konstanta c.</p>

  <h4>Poin bahasan</h4>
  <p>Ketidaksamaan nonnegatif setiap suku (x − μ)² p(x) ≥ 0; arti ketiadaan ketidakpastian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = 0 ⇔ X = c dengan peluang 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ini sebagai cek cepat: bila ada lebih dari satu nilai x berpeluang positif, varian wajib > 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah mesin selalu menghasilkan tepat 2 cacat per kotak (p(2) = 1), maka E[X] = 2, E[X²] = 4, dan Var(X) = 4 − 4 = 0. Latihan: buktikan mengapa tidak mungkin ada variabel acak diskret dengan Var(X) = 0 bila p(0) = 0,1 dan p(1) = 0,9.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat dasar kepastian vs. keacakan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah konseptual sebelum membahas penggeseran Bab 9. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira variabel yang punya nilai harapan 0 pasti memiliki varian 0.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Ukuran Pemusatan dan Sebaran</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan mean, modus, median, varian, dan simpangan baku pada satu contoh distribusi menceng.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kelima ukuran ringkasan sekaligus pada satu tabel PMF agar tampak perbedaannya secara konkret.</p>

  <h4>Poin bahasan</h4>
  <p>Profil lengkap distribusi cacat kotak: mean 0,75, median 0, modus 0, var 0,7875, SD 0,887.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan 5 angka inti satu distribusi diskret.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu lembar kerja ringkas yang memuat kolom x, p(x), F(x), x·p(x), dan x²·p(x) untuk menjawab seluruh ukuran sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada distribusi cacat kotak, menceng ke kanan tampak dari urutan modus (0) ≤ median (0) < mean (0,75). Latihan: hitung kelima ukuran tersebut untuk p = [0,1; 0,2; 0,4; 0,2; 0,1] pada {0, 1, 2, 3, 4} (simetris!).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan praktis tanpa derivasi baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke sifat aljabar linier pada Bab 8 dan Bab 9. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan rata-rata E[X] saat membandingkan dua proses pabrik tanpa menyebutkan simpangan bakunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sifat linier harapan</h2></summary>

<p><em>Konteks bab:</em> Bab 8 membahas <strong>Sifat linier harapan</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Aturan Transformasi Linier E[aX + b] = aE[X] + b</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan aturan paling sering dipakai dalam konversi satuan (misal dolar ke rupiah, Celsius ke Fahrenheit).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan dari variabel acak hasil penskalaan dan penggeseran tanpa membangun ulang tabel PMF.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti singkat dari LOTUS; faktor pengali a dan konstanta geser b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[aX + b] = a E[X] + b untuk setiap bilangan real a dan b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi nilai E[X]; kalikan dengan koefisien a; tambahkan konstanta b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika suhu harian X memiliki rata-rata 25°C, maka dalam Fahrenheit Y = 1,8X + 32 rata-ratanya langsung 1,8(25) + 32 = 77°F. Latihan: bila laba per unit terjual X (E[X] = 40 unit) adalah Y = 15.000X − 200.000 (biaya tetap), hitung laba harapannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat umum dan berlaku bahkan jika X tak terbatas asalkan E[|X|] < ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan sifat varian terhadap penggeseran di Bab 9. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penggeseran b ikut menghilang pada harapan seperti halnya pada varian.</p>

  </details>

  <details>
  <summary><h3>B. Penjumlahan Harapan: E[X + Y] = E[X] + E[Y] (Tanpa Syarat Bebas!)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti sifat paling ajaib dari nilai harapan: berlaku linier bahkan ketika X dan Y saling bergantung kuat!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kelinieran harapan untuk memecah masalah jumlah kompleks menjadi suku-suku kecil yang mudah dihitung.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi E[X₁ + X₂ + ... + X_n] = Σ E[X_i]; mengapa ketergantungan tidak memengaruhi rata-rata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Σ_{i=1}^n X_i] = Σ_{i=1}^n E[X_i] untuk sembarang variabel acak (independen maupun dependen!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah variabel acak total menjadi jumlah beberapa variabel komponen sederhana; hitung harapan tiap komponen; jumlahkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lempar 10 dadu adil sekaligus; rata-rata jumlah mata dadunya adalah 10 × 3,5 = 35. Bahkan bila dadu kedua selalu disetel sama dengan 7 − X₁ (bergantung sempurna!), jumlahnya tetap selalu 7 dan E[X₁] + E[X₂] = 3,5 + 3,5 = 7! Latihan: hitung harapan total kartu As saat menarik 5 kartu tanpa pengembalian (5 × 4/52 = 5/13).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal dua variabel dibahas penuh di Buku 08; di sini dipakai sebagai alat hitung kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung langsung bagi teknik peubah indikator di Bab 11. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Ragu menggunakan E[X + Y] = E[X] + E[Y] pada pengambilan tanpa pengembalian karena takut ketergantungan merusak rumus.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Kombinasi Linier untuk Biaya dan Pendapatan</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan sifat linier pada model keuangan sederhana: pendapatan minus biaya variabel minus biaya tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung harapan keuntungan bersih dari beberapa sumber aliran kas diskret sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>E[c₁X₁ + c₂X₂ − F] = c₁E[X₁] + c₂E[X₂] − F.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi laba Π = Σ p_i Q_i − Σ c_i Q_i − F memiliki E[Π] = Σ (p_i − c_i)E[Q_i] − F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata masing-masing volume produksi; kalikan dengan margin per unit; kurangi biaya tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: toko menjual kopi (rata-rata 50 gelas, margin Rp8 ribu) dan teh (rata-rata 30 gelas, margin Rp6 ribu) dengan biaya sewa tetap Rp300 ribu/hari. Laba harapan harian = 50(8) + 30(6) − 300 = Rp280 ribu. Latihan: hitung ulang jika margin kopi naik menjadi Rp10 ribu.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada nilai harapan saja; risiko varian penjumlahan dibahas di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8A–B dengan pengambilan keputusan praktis. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[X·Y] = E[X]·E[Y] sama bebasnya dengan penjumlahan (padahal perkalian butuh independensi!).</p>

  </details>

  <details>
  <summary><h3>D. Peringatan: Ketidaklinieran Perkalian dan Pembagian</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan batas tegas kelinieran: E[XY] ≠ E[X]E[Y] secara umum dan E[1/X] ≠ 1/E[X].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan operasi yang menjaga kelinieran (tambah, kurang, kali konstanta) dari yang tidak (kali antar-variabel, bagi, pangkat).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh tandingan sederhana X ∈ {−1, 1} dengan Y = X memberi E[XY] = E[X²] = 1 ≠ 0 = E[X]E[Y].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum: E[X/Y] ≠ E[X]/E[Y] dan E[X²] ≠ (E[X])².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memisahkan E[g(X, Y)], periksa apakah operasinya benar-benar penjumlahan linier atau ada perkalian antar-variabel acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X = −1 atau +1 (peluang 0,5), E[X] = 0. Jika Y = X, maka E[XY] = E[X²] = 1, jauh berbeda dari E[X]E[Y] = 0×0 = 0. Latihan: beri contoh tandingan serupa untuk menunjukkan E[X²] ≠ (E[X])².</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan aljabar kritis untuk mencegah kesalahan di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju konsep kovarians pada Buku 08. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis E[X²] = (E[X])² saat menyederhanakan ekspresi harapan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Cepat Penskalaan Satuan</h3></summary>

  <p><strong>Catatan:</strong> Melatih otomatisasi konversi harapan dari satu satuan ke satuan lain secara bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[aX + b] dengan cepat untuk skenario mata uang, suhu, dan sistem penilaian ujian.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi nilai ujian Y = 10X + 20; konversi kurs; bonus tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_Y = a μ_X + b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan langsung rata-rata lama μ_X ke rumus konversi linier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata nilai kuis X (skala 0–10) adalah 6,4. Dosen melakukan kurva nilai Y = 8X + 20; rata-rata baru otomatis menjadi 8(6,4) + 20 = 71,2. Latihan: tentukan nilai b agar rata-rata Y = 0,8X + b tepat bernilai 75 ketika E[X] = 80.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan singkat sebelum masuk ke Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan langsung mengantar perbandingan dengan sifat varian di Bab 9. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah konstanta b menjadi a·b karena keliru mengurung a(X + b).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat varian terhadap penggeseran</h2></summary>

<p><em>Konteks bab:</em> Bab 9 membahas <strong>Sifat varian terhadap penggeseran</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Invariansi Varian terhadap Penggeseran: Var(X + b) = Var(X)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara aljabar dan geometris mengapa menambah semua nilai dengan konstanta tetap b sama sekali tidak mengubah lebar sebaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa seluruh penyimpangan (X + b) − (μ + b) = X − μ tidak berubah sedikit pun.</p>

  <h4>Poin bahasan</h4>
  <p>Pergeseran kaku (rigid shift) grafik PMF ke kiri/kanan; penghapusan konstanta +b dalam varian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X + b) = Var(X) dan SD(X + b) = SD(X) untuk setiap konstanta b ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret setiap konstanta penambah atau pengurang di dalam tanda Var(·) sebelum mulai menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seluruh nilai ujian mahasiswa ditambah bonus 10 poin (Y = X + 10), rata-rata naik 10 poin, tetapi jika SD(X) = 8 maka SD(Y) tetap tepat 8! Latihan: gunakan sifat ini untuk menghitung varian {1001, 1002, 1003} secara instan dengan menggeser −1002 menjadi {−1, 0, 1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik penting untuk stabilitas numerik saat menghitung data ber-rata-rata besar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan langsung dengan sifat harapan E[X + b] = E[X] + b di Bab 8. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta b (atau b²) ke nilai varian saat menggeser data.</p>

  </details>

  <details>
  <summary><h3>B. Efek Penskalaan Kuadratik: Var(aX) = a² Var(X)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa mengalikan data dengan faktor a mengalikan variannya dengan a² (dan selalu positif bahkan jika a negatif!).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Var(aX + b) dan SD(aX + b) = |a| SD(X) secara tepat untuk sembarang a, b ∈ ℝ.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor kuadrat a² pada varian; nilai mutlak |a| pada simpangan baku; tanda minus pada −X tidak membalik tanda varian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(aX + b) = a² Var(X); SD(aX + b) = |a| SD(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buang konstanta b; keluarkan koefisien a dengan pangkat dua untuk Var atau dengan nilai mutlak |a| untuk SD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila SD(X) = 5°C dan diubah ke Fahrenheit Y = 1,8X + 32, maka SD(Y) = 1,8 × 5 = 9°F dan Var(Y) = 1,8² × 25 = 81 (°F)². Untuk Z = −2X + 10, Var(Z) = (−2)²(25) = 100 dan SD(Z) = |−2|(5) = 10! Latihan: hitung Var(3X − 7) dan SD(3X − 7) bila Var(X) = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan dasar aljabar varian satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan standardisasi Z = (X − μ)/σ pada subbab C. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis Var(−X) = −Var(X) atau menulis Var(3X) = 3Var(X) alih-alih 9Var(X).</p>

  </details>

  <details>
  <summary><h3>C. Standardisasi Variabel Acak: Skor Z</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan transformasi paling terkenal di statistika yang memaksa sembarang variabel acak memiliki rata-rata 0 dan varian 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk Z = (X − μ)/σ dan membuktikan E[Z] = 0 serta Var(Z) = 1.</p>

  <h4>Poin bahasan</h4>
  <p>Arti skor Z sebagai 'berapa simpangan baku di atas/bawah rata-rata'; transformasi bebas satuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (X − μ) / σ ⇒ E[Z] = 0 dan Var(Z) = 1 (dengan σ > 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan rata-rata μ lalu bagi dengan simpangan baku σ; gunakan skor Z untuk membandingkan posisi relatif dua nilai dari distribusi berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cacat kotak (μ = 0,75, σ ≈ 0,887), sebuah kotak berisi 3 cacat memiliki skor Z = (3 − 0,75)/0,887 ≈ +2,54 (cukup ekstrem, lebih dari 2,5 simpangan baku di atas rata-rata). Latihan: hitung skor Z untuk mata dadu 6 (μ = 3,5, σ ≈ 1,708).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan distribusi Normal; skor Z terdefinisi untuk semua distribusi bervarian hingga positif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi distribusi Normal baku di rumpun 03 dan Statistika. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan varian σ² alih-alih simpangan baku σ saat menghitung skor Z.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Varian Data Besar dengan Trik Penggeseran</h3></summary>

  <p><strong>Catatan:</strong> Mendemonstrasikan betapa nyamannya menghitung varian angka seperti {5001, 5002, 5003, 5004} dengan menggeser dulu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Y = X − c agar angka menjadi kecil sebelum mengkuadratkan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan titik pusat c dekat nilai tengah support; eliminasi angka raksasa dan galat pembulatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = Var(X − c) = E[(X − c)²] − (E[X − c])².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih c yang dekat dengan modus atau rata-rata kira-kira; kurangkan c dari semua x; hitung varian Y = X − c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X ∈ {1000, 1002, 1004} berpeluang [0,2; 0,5; 0,3], geser dengan c = 1002 → Y ∈ {−2, 0, 2}. Diperoleh E[Y] = 0,2 dan E[Y²] = 2,0, jadi Var(X) = Var(Y) = 2,0 − 0,04 = 1,96. Latihan: hitung Var(X) untuk {98, 99, 100, 101, 102} sama mungkin dengan c = 100 (hasil 2,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik hitung manual dan pencegahan catastrophic cancellation di komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat pembulatan yang diperingatkan pada Bab 7B. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan +c pada nilai harapan E[X] = E[Y] + c (padahal untuk varian memang tidak ditambah c).</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan Sifat Linier Harapan vs. Sifat Varian</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan aturan E[aX + b] dan Var(aX + b) dalam satu ringkasan visual tajam agar tidak pernah tertukar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjawab serangkaian soal cepat transformasi linier harapan, varian, dan simpangan baku sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan E[·], Var(·), dan SD(·) terhadap penggeseran +b dan penskalaan ×a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[aX+b] = aE[X]+b; Var(aX+b) = a²Var(X); SD(aX+b) = |a|SD(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga baris aturan tersebut sebagai cek refleks tiap kali menemukan transformasi Y = aX + b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X dengan μ = 10, σ = 3, transformasi Y = −4X + 50 menghasilkan E[Y] = −40 + 50 = 10, Var(Y) = 16 × 9 = 144, dan SD(Y) = 4 × 3 = 12. Latihan: lengkapi E[Y], Var(Y), dan SD(Y) untuk Y = 0,5X − 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum memasuki momen tingkat tinggi di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7–9 menjadi satu kesatuan aljabar yang utuh. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan aturan transformasi SD dengan aturan E[·] (lupa membuang +b dan lupa tanda mutlak pada a).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Momen dan momen pusat</h2></summary>

<p><em>Konteks bab:</em> Bab 10 membahas <strong>Momen dan momen pusat</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Momen Mentah ke-k: E[X^k]</h3></summary>

  <p><strong>Catatan:</strong> Memperluas konsep E[X] dan E[X²] menjadi barisan momen E[X^k] yang mencirikan seluruh bentuk distribusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen mentah orde pertama hingga keempat dari tabel PMF diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi μ'_k = E[X^k]; hubungan μ'_1 = μ dan μ'_2 = σ² + μ²; syarat keberadaan E[|X|^k] < ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>μ'_k = E[X^k] = Σ_{x ∈ S} x^k · p_X(x) untuk k = 1, 2, 3, ... .</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom x^k ke tabel PMF; kalikan dengan p_X(x) lalu jumlahkan; perhatikan bila ada nilai x negatif, tanda negatif bertahan pada k ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cacat kotak X ∈ {0..3} dengan p = [0,50; 0,30; 0,15; 0,05], diperoleh μ'_1 = 0,75, μ'_2 = 1,35, μ'_3 = 0 + 0,3 + 8(0,15) + 27(0,05) = 2,85. Latihan: hitung μ'_3 untuk dadu adil (hasil (1+8+27+64+125+216)/6 = 73,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Momen orde kecil k = 1..4; fungsi pembangkit momen (MGF) dibahas khusus di buku selanjutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5 (k=1) dan Bab 6–7 (k=2) dalam satu keluarga umum. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira μ'_3 selalu lebih besar daripada μ'_2 (gagal jika nilai X berada di antara 0 dan 1).</p>

  </details>

  <details>
  <summary><h3>B. Definisi Momen Pusat ke-k: E[(X − μ)^k]</h3></summary>

  <p><strong>Catatan:</strong> Menggeser pusat pengukuran ke titik rata-rata μ agar bentuk sebaran tidak terpengaruh oleh posisi penggeseran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen pusat μ_2, μ_3, dan μ_4 serta membuktikan μ_1 = 0 selalu.</p>

  <h4>Poin bahasan</h4>
  <p>μ_1 = 0; μ_2 = Var(X); invariansi seluruh momen pusat terhadap penggeseran X + b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_k = E[(X − μ)^k] = Σ_{x ∈ S} (x − μ)^k · p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deviasi d = x − μ untuk tiap titik support; pangkatkan dengan k; kalikan dengan p_X(x); jumlahkan seluruh baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cacat kotak (μ = 0,75), diperoleh μ_1 = 0, μ_2 = 0,7875, dan μ_3 = (−0,75)³(0,5) + (0,25)³(0,3) + (1,25)³(0,15) + (2,25)³(0,05) ≈ 0,65625. Latihan: buktikan bahwa untuk setiap distribusi simetris, μ_3 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada k = 1..4 untuk distribusi diskret berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan definisi kemencengan dan kurtosis di subbab C–D. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira momen pusat ganjil μ_3 harus selalu nonnegatif seperti halnya μ_2.</p>

  </details>

  <details>
  <summary><h3>C. Kemencengan (Skewness) dan Arti Arah Ekor</h3></summary>

  <p><strong>Catatan:</strong> Mengukur seberapa tidak simetris sebuah distribusi menggunakan rasio bebas satuan γ₁ = μ_3 / σ³.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skewness dan menafsirkan tanda positif (menceng kanan), nol (simetris), atau negatif (menceng kiri).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi γ₁ = E[Z³] = μ_3 / σ³; mengapa dibagi σ³ (agar bebas satuan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>γ₁ = μ_3 / σ³ (σ > 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung μ_3 dan σ = √μ_2; bagi μ_3 dengan σ³; perhatikan tanda positif menunjukkan ekor panjang di kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cacat kotak (μ_3 ≈ 0,65625, σ ≈ 0,8874, σ³ ≈ 0,6988), diperoleh skewness γ₁ ≈ +0,939 (menceng kanan sedang-kuat sesuai fakta banyak kotak 0 cacat dan sedikit kotak 3 cacat). Latihan: hitung skewness dadu adil (0, karena simetris).</p>

  <h4>Batas Cakupan</h4>
  <p>Satu ukuran ringkas; distribusi multimodal tetap perlu dilihat grafiknya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan bentuk visual PMF Bab 2B dengan angka kuantitatif. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi μ_3 dengan σ² alih-alih σ³ sehingga ukuran tidak lagi bebas satuan.</p>

  </details>

  <details>
  <summary><h3>D. Kurtosis sebagai Ukuran Berat Ekor</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan momen pusat baku keempat γ₂ = μ_4 / σ⁴ untuk mengukur seberapa sering nilai ekstrem muncul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kurtosis dan membandingkannya dengan patokan distribusi Normal (kurtosis = 3, excess kurtosis = 0).</p>

  <h4>Poin bahasan</h4>
  <p>Kurtosis biasa vs. excess kurtosis (γ₂ − 3); peran pangkat empat yang sangat memperbesar deviasi jauh dari rata-rata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurtosis = μ_4 / σ⁴ = E[Z⁴]; excess kurtosis = (μ_4 / σ⁴) − 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung μ_4 dan bagi dengan (σ²)² = μ_2²; tafsirkan apakah ekor lebih ringan atau lebih berat daripada distribusi Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar 1 koin {0, 1} adil (Z = ±1), diperoleh E[Z⁴] = 1 (sangat ringan/platykurtic, excess kurtosis = −2). Pada cacat kotak (μ_4 ≈ 1,8070, μ_2² ≈ 0,6202), kurtosis ≈ 2,91 (sedikit lebih ringan dari Normal). Latihan: hitung kurtosis distribusi seragam {1, 2, 3, 4} (hasil 1,64).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar interpretasi ekor tanpa teori statistik nonparametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan distribusi pada tabel momen Bab 17. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kurtosis rendah berarti varian kecil; kurtosis mengukur bentuk ekor relatif terhadap σ, bukan lebar σ itu sendiri.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan Konversi Antara Momen Mentah dan Momen Pusat</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus cepat menghitung μ_3 dari momen mentah μ'_1, μ'_2, μ'_3 menggunakan perluasan binomial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi μ'_k ke μ_k secara cepat saat nilai μ'_k sudah tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>Perluasan (X − μ)³ = X³ − 3μX² + 3μ²X − μ³.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_2 = μ'_2 − μ²; μ_3 = μ'_3 − 3μ μ'_2 + 2μ³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai μ, μ'_2, dan μ'_3 yang sudah dihitung ke rumus di atas; cocokkan dengan hasil definisi langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cacat kotak (μ = 0,75, μ'_2 = 1,35, μ'_3 = 2,85), diperoleh μ_3 = 2,85 − 3(0,75)(1,35) + 2(0,75)³ = 2,85 − 3,0375 + 0,84375 = 0,65625 — persis sama dengan subbab B! Latihan: verifikasi μ_3 = 0 pada dadu adil menggunakan μ = 3,5, μ'_2 = 91/6, dan μ'_3 = 73,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga orde ke-3 agar bebas kesalahan aljabar panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum memasuki trik paling ampuh di probabilitas: peubah indikator (Bab 11). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda suku terakhir (menulis −2μ³ alih-alih +2μ³).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Peubah indikator</h2></summary>

<p><em>Konteks bab:</em> Bab 11 membahas <strong>Peubah indikator</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Peubah Indikator I_A dan Jembatan Peluang-Harapan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan trik elegan yang mengubah peristiwa himpunan A menjadi variabel acak biner bernilai 1 jika A terjadi dan 0 jika tidak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis indikator I_A dan memanfaatkan sifat emas E[I_A] = P(A) serta Var(I_A) = P(A)(1 − P(A)).</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan I_A(ω) = 1 (ω ∈ A), 0 (ω ∉ A); identitas fundamental E[I_A] = P(A); sifat idempoten I_A² = I_A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[I_A] = P(A); E[I_A²] = E[I_A] = P(A); Var(I_A) = P(A)[1 − P(A)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali sebuah soal meminta 'nilai harapan banyaknya objek yang memenuhi sifat A', definisikan indikator I_i untuk objek ke-i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila peluang satu kotak rusak adalah p = 0,20, indikator I = 1 (rusak) atau 0 (baik) langsung memiliki E[I] = 0,20 dan Var(I) = 0,20 × 0,80 = 0,16. Latihan: buktikan bahwa I_{A ∩ B} = I_A · I_B dan I_{A^c} = 1 − I_A.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat dasar namun membuka jalan ke penyelesaian masalah kombinatorik sulit dalam 3 baris.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan secara brilian konsep kelinieran harapan Bab 8B dengan teori peristiwa rumpun 01. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa E[I_A] = P(A) hanya berlaku untuk nilai 0 dan 1 (bukan 1 dan 2).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Rata-rata Jumlah Kejadian (Tanpa Perlu PMF!)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan keajaiban teknik 'pecah menjadi indikator + jumlahkan harapan' pada masalah yang PMF-nya sangat rumit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[X] = Σ P(A_i) untuk masalah penarikan kartu, surat salah amplop, atau lemparan berulang.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi X = I₁ + I₂ + ... + I_n; pemanfaatan E[X] = Σ E[I_i] = Σ P(A_i) tanpa peduli ketergantungan antar I_i.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = Σ_{i=1}^n I_{A_i}, maka E[X] = Σ_{i=1}^n P(A_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan objek indikator ke-i; hitung peluang tunggal P(A_i) (seringkali sama karena simetri); kalikan dengan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah topi/surat klasik — n surat dimasukkan secara acak ke n amplop berlabel; berapa rata-rata surat yang masuk ke amplop benar? Tiap surat i memiliki P(benar) = 1/n, sehingga E[X] = n × (1/n) = 1 surat, berapa pun nilai n (bahkan n = 1.000!). Latihan: hitung rata-rata banyak pasangan lemparan koin berurutan yang keduanya Angka dalam 10 lemparan adil (9 × 0,25 = 2,25).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghitung nilai harapan saja; varian dari indikator dependen membutuhkan kovarians (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan pembaca ahli menyelesaikan soal harapan sulit secara instan. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira masalah surat salah amplop membutuhkan rumus inklusi-eksklusi panjang hanya untuk mencari rata-ratanya.</p>

  </details>

  <details>
  <summary><h3>C. Indikator pada Pengambilan Tanpa Pengembalian</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara tegas bahwa ketergantungan akibat tidak dikembalikan tidak menghalangi perhitungan rata-rata dengan indikator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata banyak item khusus dalam sampel ukuran n tanpa pengembalian dari populasi N berisi K item khusus.</p>

  <h4>Poin bahasan</h4>
  <p>Simetri peluang marjinal P(I_i = 1) = K/N untuk setiap urutan ke-i; pratinjau nilai harapan distribusi hipergeometrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = n × (K / N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan I_i = 1 bila pengambilan ke-i menghasilkan item khusus; karena semua posisi setara secara simetri, jumlahkan n kali K/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 20 buah lampu berisi 4 rusak, diambil 5 lampu tanpa pengembalian. Rata-rata lampu rusak terambil adalah 5 × (4/20) = 1,0 lampu — persis sama dengan pengambilan dengan pengembalian! Latihan: hitung rata-rata banyak kartu hati dalam 7 kartu acak dari dek 52 kartu (7 × 13/52 = 1,75).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk E[X]; varian tanpa pengembalian lebih kecil (dibahas di Buku 08 dan distribusi Hipergeometrik).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Bab 8B dan rumpun 02 lanjutan. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengalikan peluang bersyarat yang makin rumit untuk tiap posisi ke-2, ke-3, dan seterusnya padahal peluang marjinalnya tetap K/N.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Peluang Setidaknya Satu Kejadian dengan Simpangan Indikator</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan hubungan indikator dengan jumlah kejadian dan identitas himpunan 1 − I_{⋃ A_i} = ∏ (1 − I_{A_i}).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan indikator untuk memverifikasi rumus inklusi-eksklusi dua peristiwa secara aljabar sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>I_{A ∪ B} = I_A + I_B − I_A I_B; ambil nilai harapan kedua ruas untuk memulihkan P(A ∪ B) = P(A) + P(B) − P(A ∩ B).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I_{A ∪ B} = 1 − (1 − I_A)(1 − I_B) = I_A + I_B − I_{A ∩ B}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji identitas indikator pada 4 kombinasi nilai (0/1, 0/1) lalu terapkan E[·] di kedua ruas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika P(A) = 0,4, P(B) = 0,5, dan P(A ∩ B) = 0,2, maka E[I_{A ∪ B}] = 0,4 + 0,5 − 0,2 = 0,7. Latihan: jabarkan I_{A ∪ B ∪ C} = 1 − (1 − I_A)(1 − I_B)(1 − I_C) dan ambil nilai harapannya untuk memperoleh rumus inklusi-eksklusi 3 peristiwa.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi aljabar singkat dua sampai tiga peristiwa.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali rumpun 01 (prinsip inklusi-eksklusi) dengan kerangka harapan Buku 07. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis I_{A ∪ B} = I_A + I_B yang bernilai 2 saat keduanya terjadi bersamaan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Strategi 3 Langkah Peubah Indikator</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan resep ringkas agar pembaca langsung mengenali kapan soal dapat disederhanakan memakai peubah indikator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan resep: (1) definisikan I_i ∈ {0, 1}, (2) tulis X = Σ I_i, (3) evaluasi E[X] = Σ P(I_i = 1).</p>

  <h4>Poin bahasan</h4>
  <p>Tanda-tanda soal cocok memakai indikator: kata 'banyaknya', 'jumlah pasangan', 'rata-rata kecocokan'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = Σ_{i} P(sifat ke-i terpenuhi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan langsung membangun tabel PMF bila soal hanya meminta E[X]; selalu coba dekomposisi indikator dulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah kelas berisi 25 siswa; berapa rata-rata pasangan siswa yang berulang tahun di bulan yang sama (peluang 1/12)? Banyak pasangan = C(25, 2) = 300; jadi E[pasangan] = 300/12 = 25 pasangan! Latihan: hitung rata-rata banyak pasangan yang lahir di hari yang sama dalam seminggu (peluang 1/7) untuk 15 orang (C(15,2)/7 = 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh blok konsep &amp; ukuran ringkasan (Bab 1–11). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung banyak pasangan sebagai 25 × 24 = 600 alih-alih C(25, 2) = 300 (menghitung pasangan A–B dua kali).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum variabel acak diskrit</h2></summary>

<p><em>Konteks bab:</em> Bab 12 membahas <strong>Kesalahan umum variabel acak diskrit</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Salah Membaca Batas Ketaksamaan Diskrit (< vs. ≤)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kekeliruan mekanis paling sering pada soal PMF dan CDF: menggeser satu titik batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dengan tajam P(X < k), P(X ≤ k), P(X > k), dan P(X ≥ k) pada variabel bernilai bilangan bulat.</p>

  <h4>Poin bahasan</h4>
  <p>Terjemahan baku 'kurang dari', 'tidak lebih dari', 'minimal', 'lebih dari'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada support bilangan bulat: P(X ≥ k) = 1 − P(X ≤ k − 1) = 1 − F(k − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis himpunan angka eksplisitnya dalam kurung kurawal (misal {0, 1, 2}) sebelum menjumlahkan peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dadu adil, P(X ≥ 3) = 1 − F(2) = 4/6 = 2/3, sedangkan kesalahan menulis 1 − F(3) memberi 3/6 = 1/2 (kehilangan mata dadu 3). Latihan: perbaiki kesalahan serupa saat menghitung P(2 < X ≤ 5) dari tabel CDF.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung bagi latihan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 1D dan Bab 3D. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis P(X ≥ 3) = 1 − P(X ≤ 3) karena terbawa kebiasaan variabel kontinu.</p>

  </details>

  <details>
  <summary><h3>B. Menyamakan E[g(X)] dengan g(E[X])</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan salah paham umum bahwa nilai harapan dapat langsung 'masuk' ke dalam fungsi kuadrat, akar, atau kebalikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan selisih nyata antara E[X²] dan (E[X])² serta antara E[1/X] dan 1/E[X].</p>

  <h4>Poin bahasan</h4>
  <p>Kesalahan nonlinier: E[X²] ≠ (E[X])², E[√X] ≠ √E[X], E[max(0, X − d)] ≠ max(0, E[X] − d).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[g(X)] = g(E[X]) hanya dijamin bila g linier (ax + b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan selalu LOTUS (Σ g(x)p(x)) untuk fungsi tak linier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar 1 koin {0, 1} adil, E[X] = 0,5 sehingga (E[X])² = 0,25, padahal E[X²] = 0,50 (dua kali lipat!). Latihan: bandingkan E[X²] dan (E[X])² pada distribusi cacat kotak Bab 6B.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan aljabar utama dalam Bab 6–7.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali hukum LOTUS Bab 6A. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata biaya penalti kuadratik 10X² dengan mengganti X langsung menjadi E[X].</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Rumus Varian yang Salah Tanda atau Lupa Kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan tiga kekeliruan tersering dalam perhitungan varian: terbalik tanda, lupa kuadrat E[X], dan salah skala a vs. a².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit hasil varian agar selalu memenuhi Var(X) ≥ 0 dan transformasi Var(aX + b) = a²Var(X).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga salah klasik: (1) (E[X])² − E[X²]; (2) E[X²] − E[X]; (3) Var(aX + b) = aVar(X) + b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) wajib ≥ 0; Var(aX + b) = a² Var(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga hal tiap kali selesai menghitung varian: apakah hasilnya ≥ 0, apakah E[X] sudah dikuadratkan, dan apakah konstanta +b sudah dibuang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika Var(X) = 4, menulis Var(−3X + 5) = −12 + 5 = −7 jelas salah ganda; hasil benarnya adalah (−3)² × 4 = 36. Latihan: temukan dua kesalahan pada perhitungan Var(X) = 1,35 − 0,75 = 0,60 untuk cacat kotak (seharusnya 1,35 − 0,75² = 0,7875).</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung untuk Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 7B dan Bab 9B. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan varian dan simpangan baku secara bergantian tanpa menarik akar kuadrat.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Rata-rata Sederhana Tanpa Bobot Peluang</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan kebiasaan keliru menjumlahkan semua nilai x di support lalu membaginya dengan banyaknya nilai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rata-rata berbobot Σ x·p(x) dari rata-rata polos (Σ x)/k.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan (Σ x)/k sah (hanya jika distribusi seragam diskrit!) dan kapan menyesatkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = (Σ x)/k jika dan hanya jika p(x) = 1/k untuk seluruh k nilai support.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom peluang p(x) sebelum membagi dengan k; bila peluangnya berbeda-beda, wajib kalikan masing-masing x dengan p(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cacat kotak {0, 1, 2, 3} dengan p = [0,50; 0,30; 0,15; 0,05], rata-rata polos (0+1+2+3)/4 = 1,50 (salah dua kali lipat dari E[X] = 0,75!). Latihan: jelaskan kapan rata-rata polos tepat pada dadu adil vs. dadu berat.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan konsep paling mendasar bagi pemula.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5A dan Bab 5C. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap soal dadu atau kotak pasti memiliki bobot peluang yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Menyalahartikan Nilai Harapan Sebagai Nilai yang Dijamin Terjadi</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan ekspektasi keliru bahwa E[X] = 2 berarti 'pasti akan dapat 2' atau 'hasil paling sering adalah 2'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara jelas perbedaan antara mean (harapan), modus (paling sering), dan satu realisasi acak.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh dadu adil (E[X] = 3,5 tidak ada di support) dan undian berhadiah besar berpeluang kecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] adalah pusat keseimbangan jangka panjang, bukan ramalan pasti untuk satu percobaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sandingkan nilai harapan E[X] dengan simpangan baku σ atau peluang peristiwa ekstrem saat melapor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tiket undian seharga Rp10.000 dengan peluang 1% menang Rp1.000.000, nilai harapannya tepat Rp10.000 (impas), namun 99% pembeli pulang dengan Rp0! Latihan: tafsirkan mengapa seseorang tetap boleh memilih tidak membeli tiket impas tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Literasi risiko dan komunikasi probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 tepat sebelum latihan intensif Bab 13–14 dan soal cerita undian Bab 15. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat rencana anggaran hanya dari E[X] tanpa menyiapkan cadangan fluktuasi sebesar 1–2 simpangan baku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan massa peluang</h2></summary>

<p><em>Konteks bab:</em> Bab 13 membahas <strong>Latihan massa peluang</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Latihan Menentukan Konstanta Normalisasi c</h3></summary>

  <p><strong>Catatan:</strong> Melatih keterampilan aljabar memastikan Σ p_X(x) = 1 pada rumus PMF berparameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta c dan memverifikasi bahwa semua peluang bernilai nonnegatif.</p>

  <h4>Poin bahasan</h4>
  <p>PMF linier, kuadratik, dan pecahan sederhana; pemeriksaan tanda di tiap titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{x ∈ S} c · g(x) = 1 ⇒ c = 1 / Σ g(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan tiap nilai support ke g(x), jumlahkan seluruhnya, lalu bagi 1 dengan jumlah tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: p(x) = c(x + 1) untuk x ∈ {0, 1, 2, 3} memberi c(1 + 2 + 3 + 4) = 10c = 1 ⇒ c = 0,1. Latihan mandiri: cari c agar p(x) = c(5 − x) untuk x ∈ {1, 2, 3, 4} menjadi PMF sah dan hitung p(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Variasi soal tingkat dasar-menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 2A dan Bab 2E. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira x ∈ {0, 1, 2, 3} hanya memiliki 3 suku karena salah membaca indeks mulai dari 1.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Membangun PMF dari Percobaan Nyata</h3></summary>

  <p><strong>Catatan:</strong> Melatih menerjemahkan ruang sampel percobaan bola, dadu, atau koin menjadi tabel PMF yang terverifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel PMF lengkap dari eksperimen dengan dan tanpa pengembalian.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang sampel; kombinatorik sederhana C(n, k); verifikasi jumlah 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(x) = banyak hasil dengan X = x dibagi total hasil sama mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh kemungkinan terambilnya item khusus; hitung peluang tiap nilai x memakai rasio kombinasi atau pohon peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: dari 5 bola (3 merah, 2 putih) diambil 2 bola tanpa pengembalian; X = banyak merah. Diperoleh p(0) = C(2,2)/C(5,2) = 1/10; p(1) = C(3,1)C(2,1)/10 = 6/10; p(2) = C(3,2)/10 = 3/10 (total = 1). Latihan mandiri: susun PMF X bila pengambilan dilakukan dengan pengembalian.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksperimen kecil berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumpun 01 dengan format PMF Bab 2. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan peluang dengan pengembalian vs. tanpa pengembalian.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Menghitung Peluang Selang dan Komplemen</h3></summary>

  <p><strong>Catatan:</strong> Mengasah ketelitian pada batas ketaksamaan '<', '≤', '>', dan '≥'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berbagai kombinasi peluang selang dari satu tabel PMF yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan komplemen P(X ≥ 1) = 1 − P(X = 0); peluang bersyarat sederhana P(X ≥ 2 | X ≥ 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A | B) = P(A ∩ B) / P(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai baris tabel yang memenuhi syarat terlebih dahulu; jumlahkan peluangnya dengan teliti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: dari PMF bola merah subbab B (p = [0,1; 0,6; 0,3]), P(X ≥ 1) = 1 − 0,1 = 0,9 dan P(X = 2 | X ≥ 1) = 0,3/0,9 = 1/3. Latihan mandiri: hitung P(0 < X < 2) dan P(0 ≤ X ≤ 1) dari tabel yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Melibatkan konsep peluang bersyarat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1D dan Bab 2C. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi P(X = 2) dengan total 1 alih-alih P(X ≥ 1) saat ditanya peluang bersyarat.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Konversi PMF ke CDF dan Sebaliknya</h3></summary>

  <p><strong>Catatan:</strong> Memastikan pembaca lancar bergerak bolak-balik antara fungsi massa dan fungsi tangga kumulatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun F_X lengkap dari p_X serta mengekstrak p_X dari potongan F_X.</p>

  <h4>Poin bahasan</h4>
  <p>Format potongan F(x) lengkap untuk semua x ∈ ℝ; ekstraksi lompatan F(x_k) − F(x_k⁻).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X(x_k) = F_X(x_k) − F_X(x_k⁻).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek silang: jumlahkan kembali seluruh hasil ekstraksi PMF untuk memastikan totalnya tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: jika F(x) = 0 (x < −1); 0,2 (−1 ≤ x < 2); 0,7 (2 ≤ x < 4); 1 (x ≥ 4), maka support = {−1, 2, 4} dengan p = [0,2; 0,5; 0,3]. Latihan mandiri: ubah PMF p(1)=0,15; p(2)=0,45; p(5)=0,40 menjadi fungsi tangga F(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada variabel diskret berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 3–4. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis nilai F(x) secara terbalik dari kanan ke kiri.</p>

  </details>

  <details>
  <summary><h3>E. Latihan PMF Geometrik Tak Berhingga</h3></summary>

  <p><strong>Catatan:</strong> Menguji keterampilan menangani deret geometri dalam menghitung konstanta c dan peluang ekor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung c, P(X ≤ 3), dan P(X > 3) untuk PMF dengan support {1, 2, 3, ...}.</p>

  <h4>Poin bahasan</h4>
  <p>Deret geometri; rumus ekor P(X > k) = (1 − p)^k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{x=1}^∞ (1 − p)^{x−1} p = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat komplemen untuk menghitung ekor kanan P(X > k) dalam satu langkah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk p(x) = (2/3)^{x−1}(1/3) pada x = 1, 2, ..., P(X ≤ 2) = 1/3 + 2/9 = 5/9 dan P(X > 2) = (2/3)² = 4/9. Latihan mandiri: hitung P(X ≥ 4) untuk p(x) = 0,5^x pada x = 1, 2, ... .</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan deret geometri sebelum buku khusus distribusi Geometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan menguji kembali Bab 2D. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis P(X > 2) sebagai (2/3)³ alih-alih (2/3)².</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan harapan dan varian</h2></summary>

<p><em>Konteks bab:</em> Bab 14 membahas <strong>Latihan harapan dan varian</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Latihan Lengkap Lima Kolom: Mean, Varian, dan SD</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan latihan standar untuk menghitung seluruh ukuran inti dari satu tabel PMF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi tabel x, p(x), x·p(x), x²·p(x) lalu mengekstrak E[X], E[X²], Var(X), dan SD(X).</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan sistematis; pengecekan ulang memakai definisi E[(X − μ)²].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = E[X²] − (E[X])²; SD(X) = √Var(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah kolom x·p(x) dan x²·p(x); evaluasi Var dan tarik akar untuk SD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: X ∈ {1, 2, 3} dengan p = [0,2; 0,5; 0,3]. E[X] = 0,2 + 1,0 + 0,9 = 2,1; E[X²] = 0,2 + 2,0 + 2,7 = 4,9; Var(X) = 4,9 − 4,41 = 0,49; SD(X) = √0,49 = 0,7! Latihan mandiri: ulangi untuk X ∈ {0, 2, 4} dengan p = [0,25; 0,50; 0,25].</p>

  <h4>Batas Cakupan</h4>
  <p>Angka bulat dan desimal rapi agar mudah diverifikasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 5–7. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan dengan benar atau lupa mengkuadratkan 2,1 menjadi 4,41.</p>

  </details>

  <details>
  <summary><h3>B. Latihan LOTUS untuk Fungsi Kuadrat dan Biaya Potongan</h3></summary>

  <p><strong>Catatan:</strong> Melatih evaluasi E[g(X)] ketika fungsi g tidak linier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[X² − 2X + 5] dan E[max(0, X − 2)] dari satu PMF yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi baris per baris untuk fungsi potongan; pemakaian kelinieran untuk polinomial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[g(X)] = Σ g(x) p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua cara untuk polinomial: langsung lewat kolom g(x) vs. substitusi E[X] dan E[X²].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: memakai data subbab A (E[X]=2,1, E[X²]=4,9), E[X² − 2X + 5] = 4,9 − 4,2 + 5 = 5,7. Untuk g(x) = max(0, x − 2), nilai g = [0; 0; 1] sehingga E[g] = 0,3. Latihan mandiri: hitung E[1/X] untuk data subbab A dan bandingkan dengan 1/2,1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi satu peubah diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 6A–6D. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi max(0, 2,1 − 2) = 0,1 alih-alih nilai benar 0,3.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Transformasi Linier Y = aX + b</h3></summary>

  <p><strong>Catatan:</strong> Menguji otomatisasi pemakaian sifat E[aX+b], Var(aX+b), dan SD(aX+b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata, varian, dan simpangan baku variabel baru Y dari statistik X yang diketahui.</p>

  <h4>Poin bahasan</h4>
  <p>Penskalaan positif dan negatif; penggeseran konstanta; konversi satuan uang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Y] = aE[X] + b; Var(Y) = a²Var(X); SD(Y) = |a|SD(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan pasangan (a, b) secara eksplisit lalu terapkan ketiga rumus secara berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: jika E[X] = 2,1 dan SD(X) = 0,7 (Var = 0,49), maka Y = −10X + 50 memberi E[Y] = 29, Var(Y) = 49, dan SD(Y) = 7. Latihan mandiri: tentukan konstanta a > 0 dan b sehingga E[aX + b] = 100 dan SD(aX + b) = 14.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan aljabar cepat satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 8A dan Bab 9A–9B. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis SD(−10X + 50) = −7 alih-alih +7.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Membandingkan Dua Alternatif dengan Mean dan SD</h3></summary>

  <p><strong>Catatan:</strong> Melatih pengambilan keputusan intuitif antara opsi stabil (SD kecil) dan opsi berisiko (SD besar).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua strategi investasi/operasional yang memiliki E[X] hampir sama tetapi Var(X) sangat berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Trade-off return vs. risiko; koefisien variasi CV = SD / |E[X]|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CV = σ / |μ| (untuk μ ≠ 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X], SD(X), dan CV untuk kedua alternatif; jelaskan siapa yang memilih alternatif mana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: Proyek A (Rp10 juta pasti: μ = 10, σ = 0). Proyek B (Rp0 atau Rp22 juta sama kuat: μ = 11, σ = 11, CV = 1,0). Proyek B punya rata-rata lebih tinggi namun risiko sangat besar. Latihan mandiri: bandingkan dua mesin packing dengan rata-rata cacat sama 1,0 tetapi SD 0,5 vs. 1,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar analisis risiko kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran varian dengan dunia bisnis nyata. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memilih opsi dengan E[X] terbesar tanpa melihat lonjakan simpangan bakunya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Trik Penggeseran dan Peubah Indikator</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan dua trik penghemat waktu terkuat dalam satu set latihan penutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan varian data besar dan harapan jumlah pasangan tanpa tabel panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Pergeseran c = 1000 pada varian; indikator untuk E[X] jumlah kartu/lemparan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = Var(X − c) dan E[Σ I_i] = Σ P(I_i = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pergeseran bila support berupa angka besar berjarak dekat; gunakan indikator bila ditanya rata-rata banyaknya kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: hitung E[X] dan Var(X) untuk {5001, 5002, 5003} sama mungkin. Geser −5002 → {−1, 0, 1} memberi E[Y]=0, Var(Y)=2/3, sehingga E[X]=5002 dan Var(X)=2/3. Latihan mandiri: hitung rata-rata banyak sisi dadu genap dalam 12 lemparan memakai indikator (hasil 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup latihan teknis sebelum masuk ke soal cerita Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 9D dan Bab 11. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan +5002 pada E[X] saat menggunakan trik penggeseran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita nilai hadiah undian</h2></summary>

<p><em>Konteks bab:</em> Bab 15 membahas <strong>Soal cerita nilai hadiah undian</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Menghitung Nilai Harapan Kotor dan Bersih Tiket Undian</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan konsep E[X] pada skenario paling akrab: undian berhadiah dengan satu hadiah utama dan beberapa hadiah hiburan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[hadiah] kotor, E[untung bersih], dan menilai apakah tiket tersebut adil atau merugikan pembeli.</p>

  <h4>Poin bahasan</h4>
  <p>Harga tiket C; jumlah tiket beredar N; daftar hadiah; perbandingan E[hadiah] vs. harga tiket.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Bersih] = (Total Dana Hadiah / N) − Harga Tiket.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peluang masing-masing hadiah (jumlah pemenang / N); kalikan dengan nominal hadiah; jumlahkan lalu kurangi harga tiket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panitia menjual 1.000 tiket seharga Rp10.000 (total omzet Rp10 juta). Hadiah: 1 hadiah Rp3 juta, 4 hadiah Rp500 ribu, 20 hadiah Rp50 ribu. Total hadiah = Rp6 juta. Maka E[hadiah] = Rp6.000 dan E[untung bersih] = −Rp4.000 per tiket! Latihan: hitung ulang bila total hadiah dinaikkan menjadi Rp8 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Edukasi probabilitas konsumen; bukan ajakan atau analisis perjudian komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5D secara konkret dan jelas. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang hadiah tanpa membagi dengan jumlah total tiket terjual N.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Panitia Tidak Pernah Menjual Tiket 'Adil'?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan selisih E[tiket] − E[hadiah] sebagai margin operasional atau dana amal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bagian pendapatan panitia dan persentase pengembalian (payout ratio) kepada peserta.</p>

  <h4>Poin bahasan</h4>
  <p>Payout ratio = E[hadiah] / harga tiket; margin pengelola = 1 − payout ratio.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk contoh subbab A: payout ratio = 6.000 / 10.000 = 60%, dana amal/operasional = 40% (Rp4 juta).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi total hadiah dengan total penjualan tiket untuk melihat seberapa besar nilai kembali rata-rata per tiket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah kupon memiliki payout ratio 50% dan harga Rp20.000, maka rata-rata pembeli langsung kehilangan Rp10.000 per kupon dalam jangka panjang. Latihan: tentukan harga tiket minimum agar panitia memperoleh dana bersih Rp5 juta dengan total hadiah Rp7 juta dari 1.000 tiket (Rp12.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis aritmatika sederhana tanpa memperhitungkan pajak hadiah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat literasi finansial dasar menggunakan konsep harapan. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira adanya pemenang hadiah utama Rp3 juta berarti rata-rata pembeli untung.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Variasi Besar (Simpangan Baku) pada Undian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa undian berhadiah sangat berisiko: E[X] rendah namun σ sangat besar dibanding harga tiket.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Var(X) dan SD(X) untuk skema undian subbab A guna melihat lebar fluktuasinya.</p>

  <h4>Poin bahasan</h4>
  <p>Peluang kecil × hadiah besar² mendominasi E[X²]; perbandingan SD vs. mean.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X) = E[X²] − (E[X])².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kontribusi hadiah² × peluang untuk tiap tingkat hadiah (dalam satuan ribuan rupiah); kurangkan kuadrat rata-rata kotor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada undian subbab A (satuan ribu rupiah, μ = 6): E[X²] = (3000²×1 + 500²×4 + 50²×20)/1000 = (9.000.000 + 1.000.000 + 50.000)/1000 = 10.050. Var(X) = 10.050 − 36 = 10.014 ⇒ SD(X) ≈ Rp100.070 (lebih dari 10× lipat harga tiket!). Latihan: periksa apakah menambah biaya tiket mengubah SD(X) (tidak berubah karena hanya penggeseran!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan secara kuantitatif mengapa hadiah besar menghasilkan distribusi sangat menceng kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7B dan Bab 9A (penggeseran harga tiket). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan nominal hadiah saat menghitung E[X²] sehingga SD tampak jauh terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan Dua Skema Hadiah: Satu Besar vs. Banyak Kecil</h3></summary>

  <p><strong>Catatan:</strong> Menbandingkan efek psikologis dan matematis antara 1 hadiah Rp6 juta vs. 60 hadiah Rp100 ribu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan mean (identik!) dan simpangan baku (jauh berbeda!) dari dua struktur hadiah beranggaran sama.</p>

  <h4>Poin bahasan</h4>
  <p>Keduanya memiliki E[hadiah] = Rp6.000 per tiket; perbedaan mencolok pada peluang menang dan SD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema A: P(menang) = 0,1%, SD besar; Skema B: P(menang) = 6%, SD jauh lebih kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung P(menang ≥ Rp1) dan SD(X) untuk masing-masing skema menggunakan rumus subbab C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 1.000 tiket, Skema A (1×Rp6 juta) memberi μ = Rp6.000, E[X²] = 36.000, SD ≈ Rp189.600. Skema B (60×Rp100 ribu) memberi μ = Rp6.000, E[X²] = 600, SD ≈ Rp23.700 (8× lebih tenang!). Latihan: hitung peluang sama sekali tidak menang pada kedua skema.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan statis dua distribusi ber-mean sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pelajaran Bab 14D tentang pentingnya melaporkan SD bersama mean. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua undian dengan total hadiah sama pasti memiliki profil risiko yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Membeli Banyak Tiket Tanpa Pengembalian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa membeli beberapa tiket sekaligus menaikkan harapan secara linier namun tidak mengubah sifat merugikannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan total bila seseorang membeli k tiket sekaligus memakai sifat linier harapan.</p>

  <h4>Poin bahasan</h4>
  <p>E[k tiket] = k × E[1 tiket]; pengurangan keuntungan bersih semakin besar seiring naiknya k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E[bersih 1 tiket] = −Rp4.000, maka E[bersih 10 tiket] = −Rp40.000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan langsung E[bersih] dengan jumlah tiket k (berlaku bahkan tanpa pengembalian karena kelinieran harapan!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membeli 50 tiket seharga Rp10.000 pada undian subbab A meningkatkan peluang menang hadiah utama menjadi 5%, tetapi harapan kerugian bersih ikut membesar menjadi 50 × (−Rp4.000) = −Rp200.000. Latihan: berapa harapan kerugian bersih bila seseorang memborong seluruh 1.000 tiket (tepat Rp4 juta, tanpa variasi!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dan menjadi contoh kuat kelinieran harapan Bab 8B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 15 langsung ke penaksiran rata-rata jangka panjang Bab 16. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membeli lebih banyak tiket pada undian merugikan suatu saat akan membuat nilai harapannya berubah menjadi positif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir rata-rata jangka panjang</h2></summary>

<p><em>Konteks bab:</em> Bab 16 membahas <strong>Menaksir rata-rata jangka panjang</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Menghubungkan Rata-rata Teoritis μ dengan Pengamatan Sampel</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara praktis mengapa rata-rata dari 10 lemparan masih sering melenceng jauh dari 3,5 namun rata-rata dari 1.000 lemparan sangat dekat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir penyimpangan wajar antara rata-rata sampel x̄_n dan nilai harapan teoritis μ saat n membesar.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep galat baku rata-rata SE = σ / √n; hukum akar kuadrat n (untuk memangkas galat separuh, sampel harus 4× lipat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SD(x̄_n) = σ / √n (untuk n ulangan independen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil σ dari satu percobaan; bagi dengan √n untuk menaksir seberapa jauh rata-rata n percobaan biasanya bergeser dari μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dadu adil (μ = 3,5, σ ≈ 1,708), pada n = 4 lemparan SE = 1,708/2 ≈ 0,85; pada n = 100 lemparan SE ≈ 0,17; pada n = 10.000 lemparan SE ≈ 0,017. Latihan: hitung SE rata-rata cacat per kotak untuk sampel n = 25 dan n = 100 kotak (σ ≈ 0,887).</p>

  <h4>Batas Cakupan</h4>
  <p>Penaksiran intuitif tanpa pembuktian formal CLT (dibahas di rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi Bab 5B menjadi taksiran kuantitatif. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah sampel 2× lipat akan memangkas galat rata-rata menjadi setengah (padahal harus 4× lipat).</p>

  </details>

  <details>
  <summary><h3>B. Menaksir Total Kumulatif dalam N Percobaan</h3></summary>

  <p><strong>Catatan:</strong> Memindahkan fokus dari rata-rata per kotak menjadi total cacat dalam satu pengiriman truk berisi N = 400 kotak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[Total] = N·μ dan SD(Total) = √N·σ untuk perencanaan cadangan stok atau anggaran.</p>

  <h4>Poin bahasan</h4>
  <p>Pertumbuhan mean sebanding dengan N vs. pertumbuhan simpangan baku sebanding dengan √N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_N = X₁ + ... + X_N ⇒ E[S_N] = N μ dan SD(S_N) = √N · σ (untuk ulangan independen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan μ dengan N untuk pusat taksiran; kalikan σ dengan √N untuk taksiran fluktuasi; gunakan μ_tot ± 2·SD_tot sebagai kisaran aman praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cacat kotak (μ = 0,75, σ ≈ 0,887), dalam 100 kotak independen: E[total] = 75 cacat dan SD(total) = 10 × 0,887 ≈ 8,9 cacat. Kisaran wajar (±2 SD) sekitar 57 hingga 93 cacat. Latihan: hitung E[total] dan SD(total) untuk 400 kotak.</p>

  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan kotak saling bebas; bila ada kerusakan mesin bersama, fluktuasi nyata akan lebih besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bekal praktis langsung bagi kajian kasus Bab 18. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis SD(total) = N·σ alih-alih √N·σ sehingga menaksir kisaran stok terlalu besar secara berlebihan.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Frekuensi Empiris untuk Menaksir E[X] Sementara</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menaksir μ ketika PMF teoritis belum diketahui dengan mencatat tabel frekuensi hasil pengamatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata sampel x̄ dari data tabel frekuensi pengamatan lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Penggantian p_X(x) dengan frekuensi relatif f_x / N; kesadaran akan fluktuasi sampling pada N kecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>μ̂ = Σ x · (f_x / N) = (Σ x · f_x) / N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah hitungan frekuensi menjadi proporsi dengan membagi N; kalikan tiap x dengan proporsinya lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspeksi awal 50 kotak menemukan 22 kotak (0 cacat), 16 kotak (1 cacat), 9 kotak (2 cacat), dan 3 kotak (3 cacat). Rata-rata empirisnya adalah (0 + 16 + 18 + 9)/50 = 43/50 = 0,86 cacat/kotak (cukup dekat dengan μ teoritis 0,75). Latihan: hitung varians empiris sederhana dan bandingkan dengan σ² = 0,7875.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan intuitif ke statistika deskriptif; pembahasan penuh estimasi berada di bidang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori probabilitas maju (Bab 5) dengan pengamatan data nyata. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran empiris dari N = 50 kotak sudah persis sama dengan nilai harapan populasi sejati.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Peluang Kejadian Ekstrem Secara Konservatif (Markov)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan batas cepat ketidaksamaan Markov ketika hanya nilai harapan E[X] yang diketahui untuk X ≥ 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan P(X ≥ a) ≤ E[X]/a sebagai batas atas paling sederhana tanpa mengetahui PMF lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat mutlak X ≥ 0 dan a > 0; sifat batas longgar namun selalu dijamin benar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X ≥ 0 dan a > 0: P(X ≥ a) ≤ E[X] / a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi nilai harapan dengan ambang a; ingat hasilnya hanya batas maksimum (peluang aslinya biasanya jauh lebih kecil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika rata-rata cacat per kotak adalah E[X] = 0,75 (X ≥ 0), batas Markov menjamin P(X ≥ 3) ≤ 0,75/3 = 0,25 (nilai eksak di distribusi kita adalah 0,05 ≤ 0,25). Latihan: gunakan Markov untuk membatasi P(X ≥ 5) dari rata-rata 0,75.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ringan satu paragraf; kajian lengkap ketidaksamaan Markov-Chebyshev berada di rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alat cek cepat yang aman ketika hanya rata-rata yang diberikan. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan ketidaksamaan Markov pada variabel yang boleh bernilai negatif seperti laba rugi bersih.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perencanaan Berbasis Rata-rata dan Kisaran</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 16 dengan kebiasaan kerja baik: selalu laporkan E[total] bersama kisaran aman √N·σ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan rekomendasi stok atau anggaran dengan mempertimbangkan rata-rata jangka panjang sekaligus fluktuasi normal.</p>

  <h4>Poin bahasan</h4>
  <p>Template 3 angka: rata-rata per unit, total harapan N unit, dan margin cadangan ±2 SD_total.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cadangan praktis ≈ 2 √N σ di atas nilai harapan total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun laporan singkat tiga angka untuk setiap persoalan perencanaan berbasis sampel diskret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk pengiriman 100 kotak (μ = 0,75, σ = 0,887), sediakan suku cadang pengganti sebesar 75 + 2(8,9) ≈ 93 unit agar cukup dalam sebagian besar pengiriman. Latihan: susun rekomendasi cadangan untuk pengiriman 225 kotak.</p>

  <h4>Batas Cakupan</h4>
  <p>Pedoman praktis operasional tanpa asumsi Normal ketat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan pembaca ke tabel rujukan Bab 17. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyediakan 75 unit pengganti sesuai rata-rata, sehingga sekitar separuh pengiriman akan kekurangan suku cadang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel sebaran dan momen</h2></summary>

<p><em>Konteks bab:</em> Bab 17 membahas <strong>Tabel sebaran dan momen</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Tabel Referensi Pola Diskrit Dasar</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun empat pola distribusi diskrit paling sederhana sebagai kamus cepat sebelum melangkah ke buku-buku lanjutan rumpun 02.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca rumus PMF, E[X], dan Var(X) untuk titik konstan, indikator Bernoulli, seragam diskrit, dan geometrik dasar.</p>

  <h4>Poin bahasan</h4>
  <p>Konstan c; Bernoulli(p); Seragam Diskrit {1, ..., n}; Geometrik(p) pada {1, 2, ...}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bernoulli(p): E = p, Var = p(1−p); Seragam {1..n}: E = (n+1)/2, Var = (n²−1)/12; Geometrik(p): E = 1/p, Var = (1−p)/p².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah percobaan cocok dengan salah satu dari empat pola; ambil rumus E dan Var langsung; uji pada satu angka kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dadu adil (Seragam {1..6}, n = 6), rumus memberi E = (6+1)/2 = 3,5 dan Var = (36−1)/12 = 35/12 ≈ 2,9167 — persis sama dengan hitungan manual Bab 7B! Latihan: hitung E dan Var lempar koin hingga Angka pertama (Geometrik, p = 0,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Kamus ringkas tanpa penurunan panjang; detail distribusi bernama dibahas di buku berikutnya pada rumpun 02.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan terpadu bagi seluruh latihan Bab 13–18. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Seragam (n² − 1)/12 untuk rentang umum {a, ..., b} dengan salah memasukkan nilai b alih-alih n = b − a + 1.</p>

  </details>

  <details>
  <summary><h3>B. Tabel Konversi Momen Mentah ke Pusat dan Baku</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan satu tabel rujukan bersih yang menghubungkan μ'_k, μ_k, dan momen baku γ_k.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengakses rumus konversi momen orde 1 sampai 4 tanpa kesalahan tanda.</p>

  <h4>Poin bahasan</h4>
  <p>μ_1 = 0; μ_2 = μ'_2 − μ²; μ_3 = μ'_3 − 3μμ'_2 + 2μ³; skewness γ₁ = μ_3/σ³; kurtosis γ₂ = μ_4/σ⁴.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh momen pusat μ_k tidak berubah jika X digeser oleh konstanta +b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung μ'_k dulu (atau geser data ke dekat rata-rata); baca baris rumus yang dibutuhkan dari tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X ∈ {0, 1} Bernoulli(p), μ'_k = p untuk semua k ≥ 1; substitusi langsung memberi μ_2 = p − p² = p(1−p) dan μ_3 = p − 3p² + 2p³ = p(1−p)(1−2p). Latihan: uji rumus skewness Bernoulli(0,2) = (1 − 0,4)/√0,16 = +1,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman referensi dari Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan analisis bentuk sebaran pada kajian kasus Bab 18. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan kurtosis biasa (γ₂ = 3 untuk Normal) dengan excess kurtosis (γ₂ − 3 = 0).</p>

  </details>

  <details>
  <summary><h3>C. Tabel Aturan Aljabar E[·], Var(·), dan SD(·)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh sifat transformasi linier dan penjumlahan dalam satu kotak referensi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa keabsahan setiap langkah aljabar harapan dan varian saat menyelesaikan soal.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan konstanta, penggeseran, penskalaan, penjumlahan umum, dan syarat independensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[aX+b] = aE[X]+b; Var(aX+b) = a²Var(X); SD(aX+b) = |a|SD(X); E[X+Y] = E[X]+E[Y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai aturan yang tidak memerlukan syarat bebas (E[X+Y]) vs. yang memerlukan syarat bebas (Var(X+Y) = Var(X)+Var(Y)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Y = 2X + 10 dengan E[X]=3 dan SD(X)=4, tabel langsung memberi E[Y]=16, Var(Y)=64, dan SD(Y)=8. Latihan: identifikasi aturan mana di tabel yang gagal bila X dan Y saling bergantung.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional tanpa derivasi baru.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 8–9 dan menjadi jembatan menuju kovarians di Buku 08. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Var(X + Y) = Var(X) + Var(Y) pada kasus Y = −X (di mana sebenarnya Var(X − X) = 0!).</p>

  </details>

  <details>
  <summary><h3>D. Tabel Perbandingan Bentuk Distribusi dari Tanda Skewness</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan tanda γ₁, urutan (modus, median, mean), dan ciri fisik grafik PMF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca indikasi awal arah kemencengan distribusi hanya dari membandingkan mean dan median.</p>

  <h4>Poin bahasan</h4>
  <p>Menceng kanan (γ₁ > 0): biasanya mean > median; Simetris (γ₁ = 0): mean = median; Menceng kiri (γ₁ < 0): biasanya mean < median.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan cepat: selisih (mean − median) yang besar dibandingkan σ menandakan kemencengan nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga nilai pemusatan dari hasil hitung untuk mengonfirmasi konsistensi dengan tanda γ₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: distribusi cacat kotak (mean 0,75 > median 0,0) dan distribusi undian (mean Rp6.000 > median Rp0) sama-sama menceng kanan tajam dengan γ₁ > 0. Latihan: klasifikasikan arah kemencengan sebuah distribusi dengan mean = 4,2, median = 5,0, dan modus = 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan praktis yang berlaku pada sebagian besar distribusi unimodal (ada pengecualian langka).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3E, Bab 5C, dan Bab 10C. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan mean > median > modus merupakan teorema mutlak tanpa pengecualian.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Sebelum Memakai Rumus dari Tabel</h3></summary>

  <p><strong>Catatan:</strong> Melatih disiplin cek 5 detik terhadap support, syarat nonnegatif, dan konvensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada rumus tabel yang diterapkan pada support yang berbeda (misal {0..n} vs. {1..n}).</p>

  <h4>Poin bahasan</h4>
  <p>Empat cek wajib: (1) titik mulai support (0 atau 1); (2) batas atas berhingga/tak hingga; (3) parameter p ∈ (0, 1); (4) satuan output.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu uji rumus tabel pada kasus terkecil (misal n = 2 atau p = 0,5) bila ragu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan definisi variabel di soal terhadap kolom Support di tabel sebelum menyalin rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Geometrik versi {1, 2, ...} memiliki E[X] = 1/p, sedangkan versi {0, 1, ...} (jumlah gagal sebelum sukses pertama) memiliki E[Y] = (1 − p)/p! Latihan: verifikasi selisih 1 di antara kedua definisi tersebut untuk p = 0,25 (4 vs. 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 tepat sebelum kajian kasus penutup Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jaring pengaman terakhir bagi studi kasus Bab 18. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rumus E[X] = (1 − p)/p untuk menghitung banyak lemparan total sampai sukses pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus sebaran cacat per kotak</h2></summary>

<p><em>Konteks bab:</em> Bab 18 membahas <strong>Kajian kasus sebaran cacat per kotak</strong> dalam buku <em>Variabel Acak Diskrit: Sebaran, Harapan, dan Varian</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada verifikasi PMF/CDF, hukum LOTUS, sifat linier harapan dan varian, momen, peubah indikator, serta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Merumuskan PMF dan CDF Sebaran Cacat per Kotak</h3></summary>

  <p><strong>Catatan:</strong> Membuka studi kasus penutup komprehensif menggunakan data inspeksi kemasan produksi nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel terpadu PMF, CDF, dan Survival untuk jumlah cacat per kotak X ∈ {0, 1, 2, 3}.</p>

  <h4>Poin bahasan</h4>
  <p>Support {0, 1, 2, 3}; PMF p = [0,50; 0,30; 0,15; 0,05]; verifikasi syarat sah PMF.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F(0)=0,50; F(1)=0,80; F(2)=0,95; F(3)=1,00; S(0)=0,50; S(1)=0,20; S(2)=0,05; S(3)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel 4 kolom (x, p, F, S); pastikan jumlah p tepat 1; tandai peluang kotak sempurna P(X = 0) = 50% dan kotak cacat berat P(X ≥ 2) = 20%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 1.000 kotak yang diperiksa di gudang, sekitar 500 kotak bebas cacat, 300 kotak berisi 1 cacat ringan, 150 kotak berisi 2 cacat, dan 50 kotak berisi 3 cacat. Latihan: hitung peluang bersyarat sebuah kotak memiliki tepat 3 cacat bila diketahui kotak tersebut memiliki minimal 2 cacat (0,05/0,20 = 25%).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis edukasional satu variabel acak diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–17 dalam satu proyek analisis kualitas lengkap. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca F(2) = 0,95 sebagai peluang tepat 2 cacat (padahal itu peluang ≤ 2 cacat).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Profil Momen Lengkap (Mean, Var, SD, Skewness)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis pusat sebaran, lebar fluktuasi, dan arah kemencengan dari data cacat kotak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan profil kuantitatif lengkap distribusi X menggunakan tabel kerja 5 kolom.</p>

  <h4>Poin bahasan</h4>
  <p>μ = 0,75; μ'_2 = 1,35; Var = 0,7875; SD ≈ 0,887; μ_3 ≈ 0,656; skewness γ₁ ≈ +0,939.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = 0,75 cacat/kotak; SD(X) ≈ 0,887 cacat/kotak; γ₁ ≈ +0,939 (menceng kanan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi ulang mean memakai rumus ekor Bab 4D: 0,50 + 0,20 + 0,05 = 0,75.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena median = 0 dan modus = 0 sementara mean = 0,75, manajer mutu tidak boleh menyimpulkan proses sempurna hanya karena sebagian besar kotak memiliki 0 cacat; 50% kotak tetap punya minimal 1 cacat! Latihan: hitung pula kurtosis distribusi ini (≈ 2,91).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis deskriptif-probabilistik satu lini produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5, Bab 7, dan Bab 10 sekaligus. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan modus 0 cacat sehingga menyembunyikan keberadaan 20% kotak dengan ≥ 2 cacat.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir Biaya Denda dan Rework per Kotak (LOTUS)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah distribusi cacat menjadi distribusi biaya riil yang harus ditanggung pabrik menggunakan LOTUS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua skema penalti biaya perbaikan (linier vs. berjenjang) untuk melihat mana yang lebih menekan anggaran.</p>

  <h4>Poin bahasan</h4>
  <p>Skema A linier: Rp25 ribu per cacat; Skema B berjenjang: Rp0 untuk ≤1 cacat, Rp80 ribu untuk 2 cacat, Rp200 ribu untuk 3 cacat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[C_A] = 25 × E[X] = Rp18.750/kotak; E[C_B] = 0,15(80) + 0,05(200) = Rp22.000/kotak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi biaya tiap baris untuk Skema A dan Skema B; kalikan dengan p_X(x) lalu jumlahkan; jangan evaluasi fungsi berjenjang di x = 0,75!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang analis keliru memasukkan μ = 0,75 ke Skema B, ia mendapat biaya Rp0 (sangat fatal!). Perhitungan LOTUS yang benar menunjukkan Skema B justru Rp3.250 lebih mahal per kotak daripada Skema A (Rp22.000 vs. Rp18.750). Latihan: hitung simpangan baku biaya untuk Skema A (25 × 0,887 ≈ Rp22.185).</p>

  <h4>Batas Cakupan</h4>
  <p>Model biaya per kotak independen.</p>

  <h4>Keterkaitan</h4>
  <p>Mendemonstrasikan nilai bisnis nyata hukum LOTUS Bab 6D dan transformasi linier Bab 8–9. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi skema denda berjenjang memakai rata-rata E[X] = 0,75 sehingga melewatkan lonjakan biaya ekor.</p>

  </details>

  <details>
  <summary><h3>D. Perencanaan Pengiriman N = 100 Kotak dan Pengujian Perbaikan</h3></summary>

  <p><strong>Catatan:</strong> Menaksir total cacat dan anggaran perbaikan untuk satu kontainer berisi 100 kotak independen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[total], SD(total), serta mengevaluasi penghematan bila kualitas diperbaiki menjadi p_baru = [0,70; 0,20; 0,08; 0,02].</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan N = 100 kotak: E[total] = 75, SD(total) ≈ 8,87; perbandingan sebelum vs. sesudah perbaikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skenario perbaikan: μ_baru = 0(0,70)+1(0,20)+2(0,08)+3(0,02) = 0,42 cacat/kotak (turun 44%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih biaya per kotak antara sebelum dan sesudah perbaikan, lalu kalikan dengan 100 kotak per kontainer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Skema A (Rp25 ribu/cacat), perbaikan mutu memangkas biaya rata-rata per kotak dari Rp18.750 menjadi Rp10.500 — menghemat Rp825.000 untuk setiap kontainer 100 kotak! Latihan: hitung penghematan per kontainer di bawah Skema B berjenjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kotak saling bebas dalam satu kontainer.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 16B pada keputusan operasional nyata. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perbaikan 20% pada kotak 0-cacat akan menurunkan biaya total tepat 20% tanpa menghitung ulang seluruh baris PMF.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Temuan dan Transisi ke Buku 08</h3></summary>

  <p><strong>Catatan:</strong> Menutup seluruh Buku 07 dengan menyintesis alur kerja analisis satu variabel acak diskret dan membuka pintu ke dua variabel bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum daftar periksa analisis satu variabel diskret dan mengidentifikasi pertanyaan lanjutan yang membutuhkan Buku 08.</p>

  <h4>Poin bahasan</h4>
  <p>Alur lengkap: Support → PMF → CDF/Survival → E[X] &amp; LOTUS → Var/SD/Momen → Perencanaan N unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang belum bisa dijawab Buku 07: bagaimana jika kita menganalisis dua variabel (cacat ringan X dan cacat berat Y) yang saling berkorelasi?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan studi kasus ini sebagai templat baku analisis risiko dan kualitas satu dimensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila kotak yang memiliki banyak cacat ringan cenderung juga memiliki cacat berat, kita perlu PMF bersama p_{X,Y}(x, y) dan kovarians di Buku 08. Latihan: sebutkan satu pasangan variabel acak diskret di bidang Anda yang perlu dianalisis bersama pada Buku 08.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak membahas distribusi bersama atau kovarians.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 07 dan menyerahkan estafet langsung ke Buku 08 (Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan X dan Y saling bebas tanpa menguji distribusi bersamanya di Buku 08.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (Edisi ke-2). Belmont, MA: Athena Scientific.</li>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
  <li>Feller, W. (1968). <em>An Introduction to Probability Theory and Its Applications</em> (Vol. 1, Edisi ke-3). New York: Wiley.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (Edisi ke-10, Global Edition). Hoboken, NJ: Pearson.</li>
</ul>
