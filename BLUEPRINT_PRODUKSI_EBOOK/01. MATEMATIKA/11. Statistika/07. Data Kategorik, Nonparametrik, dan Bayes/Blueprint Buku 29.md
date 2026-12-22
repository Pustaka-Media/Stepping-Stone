<h1>Regresi Logistik dan Model Linier Terumumkan</h1>
<h2>Daftar Bab Buku 29</h2>
<p><strong>Batas Cakupan:</strong> regresi logistik, model log-linear, regresi Poisson, dan pengantar model linier terumumkan. Regresi kuadrat terkecil menjadi milik rumpun 05, teori maksimum likelihood menjadi milik Buku 10, pembelajaran mesin berat menjadi milik bidang Ilmu Komputer.</p>
<details>
<summary><h2>Bab 1: Gagasan regresi untuk respon biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan regresi linier biasa tidak memadai untuk respon biner (0/1) dan memotivasi kerangka regresi logistik (Agresti, 2013, Ch. 4.2 & 5.1).</p>
  <details>
  <summary><h3>A. Hasil dua kategori</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sifat acak Bernoulli pada respon biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur respon biner Y in {0, 1} dan batas model probabilitas linier.</p>
  <h4>Poin bahasan</h4><p>Skala dikotomi, nilai harapan E[Y|X] = P(Y=1|X) = p(X), variansi Bernoulli p(1-p) yang heteroskedastik, serta pelanggaran rentang [0, 1] pada regresi linier biasa (Agresti, 2018, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Y in {0, 1}; p(x) = P(Y = 1 | X = x); Var(Y | X = x) = p(x)(1 - p(x)); beta_0, beta_1 parameter model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan kode 1 untuk kejadian target dan 0 untuk bukan target; (2) periksa variansi p(1-p) yang berubah terhadap x; (3) uji apakah garis lurus melampaui [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model linier p(x) = 0,10 + 0,25x untuk x = 0 sampai 4 jam belajar, prediksi di x = 4 adalah 1,10 (mustahil sebagai peluang). Latihan: Hitung x maksimum agar prediksi linier tetap di bawah 1,00. Kunci: x = 3,6 jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas respon biner; respon multinomial ( lebih dari 2 kategori) dan data ordinal berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: konsep peubah acak Bernoulli (Probabilitas) dan regresi linier sederhana (rumpun 05). Menjadi dasar Bab 2 (odds dan logit).</p>
  <h4>Kesalahan umum</h4><p>Memakai garis regresi kuadrat terkecil biasa tanpa membatasi rentang prediksi peluang pada [0, 1].</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kasus nyata kelulusan ujian dan kegagalan mesin ke respon biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan variabel respon dan prediktor dari data observasi dua kategori.</p>
  <h4>Poin bahasan</h4><p>Studi kasus awal: status lulus (Y=1) vs tidak lulus (Y=0) terhadap jam belajar harian x, serta status mesin gagal (Y=1) vs normal (Y=0) terhadap suhu operasi T (Agresti, 2013, Ch. 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>n ukuran sampel; n_1 jumlah kejadian Y=1; n_0 = n - n_1; proporsi sampel p_hat = n_1 / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel frekuensi per kelompok prediktor: hitung p_hat_j = y_j / m_j dan amati pola kenaikan monoton berbentuk huruf S.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari n = 100 siswa, 62 lulus dan 38 belum lulus sehingga p_hat = 62/100 = 0,62 dengan variansi Bernoulli p_hat(1-p_hat) = 0,2356. Latihan: Jika 15 dari 50 mesin mengalami gangguan, hitung p_hat dan variansi Bernoulli. Kunci: p_hat = 0,30; variansi = 0,2100.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengambilan keputusan intervensi atau penentuan ambang klasifikasi operasional (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi Bernoulli dari Subbab 1A dan menjadi konteks bagi Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan hubungan sebab-akibat langsung dari proporsi sampel observasional tanpa kontrol perancu.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kewajaran proporsi dan batas prediksi pada model biner awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi prediksi di luar [0, 1] dan heteroskedastisitas pada model probabilitas linier.</p>
  <h4>Poin bahasan</h4><p>Kriteria kewajaran: batas 0 ≤ p_hat(x) ≤ 1, perubahan variansi di sekitar p = 0,5 (maksimum 0,25) vs p = 0,05 (0,0475), serta sisaan biner yang hanya bernilai 1-p atau -p (Agresti, 2018, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>e_i = y_i - p_hat(x_i) sisaan mentah; max Var(Y|x) = 0,25 saat p = 0,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_hat(x_min) dan p_hat(x_max); bila salah satu kurang dari 0 atau lebih dari 1, tandai model linier tidak layak dan alihkan ke transformasi logit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 0,50, variansi = 0,2500; pada p = 0,90, variansi = 0,0900 (turun 64%). Latihan: Hitung rasio variansi pada p = 0,80 dibanding p = 0,20. Kunci: sama-sama 0,1600 (rasio 1,00).</p>
  <h4>Batas Cakupan</h4><p>Uji formal kebaikan suai Deviance dan Hosmer-Lemeshow belum dibahas di sini (dirujuk ke Bab 7).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan data Subbab 1B dan mengantar kebutuhan skala logit di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisaan respon biner berdistribusi normal dan homoskedastik seperti pada regresi linier.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan simpulan awal mengapa fungsi penghubung nonlinier dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat matematis fungsi transformasi peluang ke garis riil tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan fungsi monotone naik dari (0, 1) ke (-tak hingga, +tak hingga) sehingga efek prediktor dapat dimodelkan secara linier tanpa melanggar batas peluang (Agresti, 2013, Ch. 4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>g(p) fungsi penghubung (link function); domain p in (0, 1), kodomain R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan domain prediksi linear eta = beta_0 + beta_1 x in R dengan kodomain peluang [0, 1]; pilih transformasi logit g(p) = ln(p/(1-p)).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat x bergerak dari 0 ke 100, eta dapat melampaui 5 sementara p(eta) = 1/(1+e^{-eta}) tetap di dalam (0, 1): untuk eta = 5, p = 0,9933. Latihan: Hitung p untuk eta = -5. Kunci: 0,0067.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau penghubung logit; perbandingan rinci dengan probit dan cloglog di luar cakupan buku ringkas ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan awal Subbab 1A-1C dan membuka Bab 2 tentang odds dan logit.</p>
  <h4>Kesalahan umum</h4><p>Memilih fungsi transformasi tak monotone yang membalik urutan peluang terhadap prediktor.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Melatih perumusan notasi model peluang biner dari deskripsi masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun definisi respon Y, prediktor X, dan bentuk fungsi p(X) secara tertulis.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kejadian sukses (Y=1), pemilihan satuan prediktor, penentuan arah hipotesis beta_1 ( lebih dari 0 atau kurang dari 0), serta penulisan E[Y|X] = p(X) (Agresti, 2018, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>p(X) = P(Y = 1 | X); X matriks prediktor; arah efek tanda(beta_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis: (1) definisi Y; (2) definisi dan satuan X; (3) dugaan tanda beta_1; (4) alasan perlunya link nonlinier.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus keterlambatan kirim (Y=1 bila terlambat lebih dari 2 jam) terhadap jarak tempuh x (km): diduga beta_1 lebih dari 0 karena jarak jauh menaikkan risiko terlambat. Latihan: Tentukan tanda beta_1 jika x adalah jumlah kurir cadangan. Kunci: beta_1 kurang dari 0.</p>
  <h4>Batas Cakupan</h4><p>Belum melakukan pendugaan numerik parameter beta_0 dan beta_1 (dibahas di Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 1A-1D dan menjadi latihan prasyarat Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menukar kode Y=0 dan Y=1 di tengah analisis sehingga tanda koefisien terbalik saat ditafsirkan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan data awal sebelum masuk ke pemodelan logit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kecukupan variasi Y dan kemungkinan pemisahan sempurna pada data biner.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan proporsi kelas minoritas, deteksi data konstan (semua 0 atau semua 1), serta konsep aturan praktis Events Per Variable (EPV ≥ 10) (Agresti, 2013, Ch. 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>EPV = min(n_1, n_0) / k, dengan k jumlah prediktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung min(n_1, n_0); bagi dengan k; jika EPV kurang dari 10, beri peringatan risiko taksiran tak stabil atau pemisahan kuasi-sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel n = 120 dengan n_1 = 24 gagal mesin dan k = 2 prediktor memberi EPV = 24/2 = 12 (≥ 10, layak). Latihan: Hitung EPV jika prediktor ditambah menjadi 4. Kunci: EPV = 6 ( kurang dari 10, rawan overfitting).</p>
  <h4>Batas Cakupan</h4><p>Teknik penalti Firth untuk pemisahan sempurna hanya disinggung sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 dan menjadi gerbang pemeriksaan sebelum masuk ke Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan terlalu banyak prediktor pada sampel dengan kejadian langka sehingga model mengalami pemisahan sempurna.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Hubungan peluang dan logaritma odds</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonversi antara skala peluang p, odds, dan logaritma odds (logit) secara aljabar maupun numerik (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <details>
  <summary><h3>A. Odds dan logit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan peluang p dengan rasio odds dan logit alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan odds dan logit serta menurunkan inversinya secara eksak.</p>
  <h4>Poin bahasan</h4><p>Definisi odds = p/(1-p), logit(p) = ln(odds), fungsi invers sigmoid p = e^{logit}/(1+e^{logit}), dan simetri logit(1-p) = -logit(p) (Agresti, 2013, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>odds = p/(1-p) in (0, +tak hingga); logit(p) = ln(p/(1-p)) in (-tak hingga, +tak hingga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari p hitung odds = p/(1-p), lalu z = ln(odds). Untuk kembali: hitung e^z, lalu p = e^z/(1+e^z).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 0,80: odds = 0,80/0,20 = 4,00 dan logit = ln(4) = 1,3863. Untuk p = 0,20: odds = 0,25 dan logit = -1,3863. Latihan: Hitung odds dan logit untuk p = 0,75. Kunci: odds = 3,00; logit = 1,0986.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan logaritma natural (basis e), bukan logaritma basis 10 atau 2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1 tentang rentang peluang. Menjadi dasar langsung Bab 3 (bentuk model logistik).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai odds (misal 4) dengan peluang (4 kali lebih tinggi tidak berarti 400%).</p>
  </details>
  <details>
  <summary><h3>B. Contoh mengubah peluang ke logit</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel konversi peluang ke odds dan logit secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah nilai peluang ekstrem maupun tengah ke skala odds dan logit tanpa galat pembulatan.</p>
  <h4>Poin bahasan</h4><p>Konversi pada titik acuan p = 0,10; 0,25; 0,50; 0,75; 0,90; 0,95 serta pengamatan perilaku nonlinear dekat 0 dan 1 (Agresti, 2013, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>p_k titik peluang; o_k = p_k/(1-p_k); z_k = ln(o_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel tiga kolom (p, odds, logit) dan cek pasangan simetris p dan 1-p bahwa z(p) + z(1-p) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>p = 0,10 → odds = 0,1111, logit = -2,1972; p = 0,50 → odds = 1,0000, logit = 0,0000; p = 0,90 → odds = 9,0000, logit = 2,1972. Latihan: Hitung logit untuk p = 0,95. Kunci: odds = 19,0000; logit = 2,9444.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi probit Phi^{-1}(p).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Subbab 2A dan dipakai sebagai tabel referensi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan p = 0 atau p = 1 ke rumus ln(p/(1-p)) yang menghasilkan nilai tak terhingga.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa rentang logit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sifat pemetaan bijektif antara (0, 1) dan garis riil R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas saat p → 0+ dan p → 1- serta memeriksa sifat kemiringan logit.</p>
  <h4>Poin bahasan</h4><p>Limit logit(p) → -tak hingga saat p → 0+, +tak hingga saat p → 1-, dan turunan d(logit p)/dp = 1/[p(1-p)] yang minimum di p = 0,5 (nilai 4) (Agresti, 2013, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>d(logit p)/dp = 1/(p(1-p)) ≥ 4 untuk semua p in (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi turunan di p = 0,5 dan p = 0,1 untuk menunjukkan perubahan logit membesar tajam di ekor distribusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Di p = 0,50, kemiringan logit adalah 1/0,25 = 4,00. Di p = 0,10, kemiringan melonjak menjadi 1/0,09 = 11,11. Latihan: Hitung kemiringan logit di p = 0,95. Kunci: 1/0,0475 = 21,05.</p>
  <h4>Batas Cakupan</h4><p>Derivasi analisis riil penuh tentang kekontinuan dan bijeksi diringkas pada level aplikasi S1.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis mengapa efek perubahan peluang di Bab 5 tidak konstan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih logit sebesar 0,5 selalu menghasilkan kenaikan peluang yang sama di semua titik.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan tafsiran logit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum makna tanda dan besaran logit terhadap posisi peluang relatif terhadap 0,5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan logit negatif, nol, dan positif dalam konteks risiko kejadian.</p>
  <h4>Poin bahasan</h4><p>Tanda logit: logit kurang dari 0 berarti p kurang dari 0,5 (kejadian kurang mungkin); logit = 0 berarti p = 0,5 (peluang seimbang); logit lebih dari 0 berarti p lebih dari 0,5 (Agresti, 2018, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>z = logit(p); z lebih dari 0 ⇔ odds lebih dari 1 ⇔ p lebih dari 0,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah z ke odds = e^z dan p = e^z/(1+e^z) sebelum menyampaikan ringkasan non-teknis kepada pembaca awam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika logit risiko gagal = -1,60, maka odds = e^{-1,60} = 0,2019 dan p = 0,1680 (16,8%). Latihan: Tafsirkan logit = +0,40. Kunci: odds = 1,4918; p = 0,5987 (59,9%, lebih mungkin terjadi).</p>
  <h4>Batas Cakupan</h4><p>Tafsiran kausal prediktor tidak disimpulkan dari satu nilai logit tunggal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 2A-2C dengan tafsiran koefisien regresi logistik di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka logit mentah (misal -1,60) seolah-olah merupakan probabilitas negatif.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi hasil konversi peluang-odds-logit menggunakan cek balik invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi dua arah antara p, odds, dan z dengan toleransi galat pembulatan.</p>
  <h4>Poin bahasan</h4><p>Uji konsistensi: p → z → p_cek harus memenuhi |p - p_cek| kurang dari 0,001; uji proporsi nol/satu dengan koreksi Haldane (+0,5) bila diperlukan (Agresti, 2013, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>p_cek = 1/(1 + e^{-z}); toleransi |p - p_cek| ≤ 0,001.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai z hasil pembulatan 4 desimal, hitung balik p_cek, dan bandingkan terhadap p awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Awal p = 0,40 → z = -0,4055; cek balik p_cek = 1/(1 + e^{0,4055}) = 0,4000 (selisih kurang dari 0,0001). Latihan: Lakukan cek balik untuk odds = 2,50. Kunci: p = 0,7143; z = 0,9163; p_cek = 0,7143.</p>
  <h4>Batas Cakupan</h4><p>Hanya memvalidasi konversi aljabar, bukan validitas data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan memastikan ketepatan hitung sebelum masuk Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai odds negatif atau mengabaikan pembulatan berantai yang membuat cek balik meleset.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Bentuk model logistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan persamaan linier pada skala logit dan kurva sigmoid S pada skala peluang (Agresti, 2013, Ch. 5.1).</p>
  <details>
  <summary><h3>A. Bentuk linear pada skala logit</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan persamaan logistik biner satu dan banyak prediktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan model logistik pada dua bentuk ekuivalen: skala logit dan skala peluang.</p>
  <h4>Poin bahasan</h4><p>Bentuk logit: logit(p(x)) = beta_0 + beta_1 x; bentuk peluang: p(x) = exp(beta_0 + beta_1 x) / [1 + exp(beta_0 + beta_1 x)] (Agresti, 2013, Ch. 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>eta(x) = beta_0 + beta_1 x; p(x) = 1 / (1 + e^{-eta(x)}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan prediktor linier eta(x), kemudian masukkan ke fungsi sigmoid untuk memperoleh peluang p(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Model kelulusan: logit(p) = -2,0 + 0,8x. Pada x = 3 jam, eta = 0,40 dan p = 0,5987 (59,9%). Latihan: Hitung eta dan p pada x = 4 jam. Kunci: eta = 1,20; p = 0,7685 (76,9%).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada model linier dalam parameter; interaksi dan suku kuadratik hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi logit Bab 2 dan menjadi dasar pendugaan MLE Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis p(x) = beta_0 + beta_1 x alih-alih logit(p(x)) = beta_0 + beta_1 x.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kurva logistik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun titik-titik kurva sigmoid untuk model kelulusan siswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tabel nilai p(x) pada serangkaian nilai x untuk memetakan bentuk huruf S.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kurva pada x = 0, 1, 2, 3, 4, 5, 6; lokasi titik tengah p = 0,5 pada x_0 = -beta_0 / beta_1; kemiringan maksimum di x_0 sebesar beta_1 / 4 (Agresti, 2013, Ch. 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>x_0 = -beta_0 / beta_1 (titik belok); dp/dx = beta_1 p(x)(1 - p(x)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p(x) untuk 5 titik di sekitar x_0 dan catat perubahan Delta p tiap kenaikan 1 unit x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk logit(p) = -2,0 + 0,8x, titik tengah x_0 = 2,0/0,8 = 2,50 jam (p = 0,50). Pada x = 2: 0,4013; x = 3: 0,5987; x = 4: 0,7685. Latihan: Hitung kemiringan maksimum di x_0. Kunci: 0,8/4 = 0,20 peluang/jam.</p>
  <h4>Batas Cakupan</h4><p>Kurva dibangun untuk satu prediktor kontinu; visualisasi permukaan 3D tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Memperkaya Subbab 3A dan menjadi referensi bagi soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan peluang dari x = 0 ke 1 sama besar dengan dari x = 2 ke 3.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa bentuk kurva</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh tanda dan besar koefisien beta_1 terhadap kecuraman kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak perubahan beta_0 (geser horizontal) dan beta_1 (kecuraman dan arah) pada kurva S.</p>
  <h4>Poin bahasan</h4><p>Jika beta_1 lebih dari 0 kurva naik, beta_1 kurang dari 0 kurva turun, beta_1 = 0 kurva mendatar pada p konstan; perubahan beta_0 menggeser posisi x_0 = -beta_0/beta_1 (Agresti, 2013, Ch. 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Asimtot bawah: y = 0; asimtot atas: y = 1; laju maksimum: |beta_1|/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua model dengan beta_1 berbeda pada x_0 yang sama untuk mengamati ketajaman transisi peluang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beta_1 naik dari 0,8 menjadi 1,6 (pada x_0 = 2,5), kemiringan di titik tengah berlipat dua dari 0,20 menjadi 0,40 per jam. Latihan: Jika beta_0 berubah dari -2,0 ke -3,2 (beta_1 = 0,8), di mana x_0 baru? Kunci: x_0 = 4,0 jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau perubahan parametrik satu variabel tanpa membahas multikolinearitas (lihat Bab 12).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus Subbab 3B dan mengantar interpretasi rasio odds Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan beta_0 menentukan tinggi kurva secara vertikal di seluruh rentang x seperti pada garis lurus.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan bentuk model</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri utama model logistik dibandingkan model linier biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan karakteristik kurva logistik dalam satu ringkasan operasional yang siap diterapkan.</p>
  <h4>Poin bahasan</h4><p>Kelinieran pada skala logit, nonlinieran berbentuk S pada skala peluang, keterbatasan asimtot (0, 1), serta koefisien aditif pada logit yang multiplikatif pada odds (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>odds(x + 1) = e^{beta_1} * odds(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ketiga sifat pada persamaan akhir sebelum menyajikan model ke pemangku kepentingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Model logit(p) = -2,0 + 0,8x memiliki odds dasar x=0 sebesar e^{-2} = 0,1353 dan pengali odds per jam e^{0,8} = 2,2255. Latihan: Hitung odds pada x = 2 jam langsung dari rumus pengali. Kunci: 0,1353 * 2,2255^2 = 0,6703.</p>
  <h4>Batas Cakupan</h4><p>Asumsi linieritas prediktor terhadap logit perlu diuji secara empiris (dirujuk ke Bab 7).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3 dan mempersiapkan konsep pendugaan parameter di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan persamaan p = -2,0 + 0,8x tanpa menulis fungsi logit atau fungsi eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format pelaporan persamaan model logistik secara rapi dan reprodusibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan definisi Y, satuan X, parameter model, serta titik tengah x_0 secara baku.</p>
  <h4>Poin bahasan</h4><p>Format catatan: kode Y=1, nama dan satuan prediktor, persamaan skala logit, persamaan skala peluang, serta rentang data x yang teramati (Agresti, 2013, Ch. 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang valid: x in [x_min, x_max]; x_0 = -beta_0/beta_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi templat catatan lima baris tanpa menghilangkan satuan prediktor maupun kondisi acuan X = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Y=1 (lulus), x = jam belajar harian (0,5 sampai 5 jam), logit(p) = -2,0 + 0,8x, x_0 = 2,50 jam. Latihan: Mengapa prediksi di x = 12 jam harus diberi catatan peringatan? Kunci: ekstrapolasi jauh di luar rentang data [0,5; 5].</p>
  <h4>Batas Cakupan</h4><p>Belum mencantumkan galat baku atau nilai p karena pendugaan belum dilakukan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan dipakai kembali saat menyusun laporan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis persamaan model tanpa menyebutkan kejadian mana yang diberi kode 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Pendugaan koefisien logistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kemungkinan maksimum (MLE) untuk menduga beta_0 dan beta_1 tanpa menurunkan algoritma Newton-Raphson penuh (Agresti, 2013, Ch. 4.4 & 5.2).</p>
  <details>
  <summary><h3>A. Kemungkinan maksimum untuk respon biner</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi likelihood dan log-likelihood untuk data Bernoulli bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan fungsi log-likelihood logistik l(beta_0, beta_1) dari data biner.</p>
  <h4>Poin bahasan</h4><p>Likelihood L = prod p_i^{y_i} (1-p_i)^{1-y_i}; log-likelihood l = sum [y_i ln p_i + (1-y_i) ln(1-p_i)]; alasan MLE dipakai karena tidak ada solusi bentuk tertutup OLS (Agresti, 2013, Ch. 4.4).</p>
  <h4>Definisi &amp; notasi</h4><p>l(beta) = sum_{i=1}^n [y_i eta_i - ln(1 + e^{eta_i})].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung eta_i dan p_i untuk kandidat (beta_0, beta_1), kemudian jumlahkan y_i ln p_i + (1-y_i) ln(1-p_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika untuk 1 amatan y=1 diprediksi p=0,80, kontribusi log-likelihood adalah ln(0,80) = -0,2231; jika diprediksi p=0,20, kontribusinya -1,6094 (jauh lebih buruk). Latihan: Hitung kontribusi jika y=0 dan p=0,10. Kunci: ln(0,90) = -0,1054.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matriks informasi Fisher dan iterasi Newton-Raphson penuh diserahkan ke Buku 10 (Probabilitas/Teori MLE).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: fungsi peluang Bab 3. Menjadi dasar uji Wald Bab 6 dan Deviance Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencoba meminimalkan jumlah kuadrat sisaan biasa alih-alih memaksimalkan log-likelihood.</p>
  </details>
  <details>
  <summary><h3>B. Contoh taksiran satu peubah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keluaran taksiran MLE satu prediktor secara numerik dan membandingkan kandidat beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pasangan koefisien yang lebih baik berdasarkan nilai log-likelihood tertinggi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan log-likelihood beberapa kandidat parameter pada dataset kelulusan n = 80 siswa dan pembacaan tabel keluaran statistik standar (Agresti, 2013, Ch. 4.4 & 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>beta_hat_0, beta_hat_1 taksiran MLE; SE galat baku; l_max nilai log-likelihood maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai l(beta) antar kandidat; pilih pasangan dengan l paling besar (paling dekat ke nol dari sisi negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Misal kandidat A memberi l = -48,52 dan kandidat B memberi l = -53,10; karena -48,52 lebih dari -53,10, kandidat A lebih cocok. Latihan: Mengapa l(beta) selalu ≤ 0 untuk data biner? Kunci: karena 0 kurang dari p_i kurang dari 1 sehingga ln(p_i) kurang dari 0.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan iteratif numerik dilakukan perangkat lunak; buku hanya melatih evaluasi dan pembacaan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4A dan menyiapkan contoh perhitungan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih model dengan nilai log-likelihood paling kecil (paling negatif) karena mengira harus diminimalkan.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil taksiran logistik</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konvergensi, tanda koefisien, dan kewajaran galat baku hasil MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi tanda kegagalan konvergensi atau taksiran meledak dari tabel keluaran.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan jumlah iterasi ( kurang dari 20 biasanya wajar), tanda SE yang tidak membengkak ekstrem (SE lebih dari 10 menandakan quasi-separation), dan kesesuaian arah beta_hat dengan tabel proporsi deskriptif (Agresti, 2013, Ch. 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio |beta_hat| / SE; indikator masalah: SE lebih dari lebih dari |beta_hat| dengan |beta_hat| lebih dari 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek secara berurutan: (1) status konvergen; (2) besaran SE; (3) arah tanda dibanding proporsi sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika keluaran menunjukkan beta_hat_1 = 18,4 dengan SE = 2400, ini ciri pemisahan sempurna akibat salah satu sel bernilai nol. Latihan: Jika beta_hat_1 = 0,80 dan SE = 0,25, apakah wajar? Kunci: ya, stabil dan terdefinisi baik.</p>
  <h4>Batas Cakupan</h4><p>Metode perbaikan seperti regresi logistik penalti Firth berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran Subbab 4B dengan pembahasan kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menafsirkan koefisien besar hasil pemisahan sempurna sebagai efek yang sangat kuat.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan sifat taksiran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat asimtotik MLE: konsisten, tak bias asimtotik, dan normal asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan mengapa sampel besar diperlukan bagi ketepatan taksiran dan galat baku MLE.</p>
  <h4>Poin bahasan</h4><p>Sifat sampel besar MLE: beta_hat ~ N(beta, SE^2), bias kecil pada sampel terbatas (overestimation ringan), dan variansi menurun sebanding 1/n (Agresti, 2013, Ch. 16.4).</p>
  <h4>Definisi &amp; notasi</h4><p>beta_hat_j ~approxeq N(beta_j, Var(beta_hat_j)) untuk n besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ukuran sampel dan EPV sebelum mengandalkan pendekatan normal untuk selang kepercayaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika n dilipatempatkan dari 100 ke 400 dengan komposisi sama, SE menyusut sekitar faktor 1/sqrt(4) = 0,50 (setengahnya). Latihan: Jika SE awal 0,40 pada n = 100, taksir SE pada n = 400. Kunci: sekitar 0,20.</p>
  <h4>Batas Cakupan</h4><p>Teorema pembuktian asimtotik penuh tidak dibuktikan; hanya digunakan sebagai landasan inferensi.</p>
  <h4>Keterkaitan</h4><p>Menutup teori pendugaan Bab 4 dan mendasari uji Wald Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap taksiran MLE tetap tak bias persis pada sampel sangat kecil (n kurang dari 20).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan persamaan model terestimasi lengkap dari tabel keluaran MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan tabel parameter menjadi persamaan logit dan peluang yang dapat dihitung.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi intersep, kemiringan, dan galat baku dari keluaran statistik serta substitusi dua nilai uji x (Agresti, 2013, Ch. 4.4 & 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>logit(p_hat) = beta_hat_0 + beta_hat_1 x; p_hat = 1/(1 + e^{-logit}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin beta_hat_0 dan beta_hat_1 dengan 3-4 desimal, tulis persamaan, dan hitung p_hat untuk dua skenario.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui beta_hat_0 = -1,85 dan beta_hat_1 = 0,65. Pada x = 2: logit = -0,55, p_hat = 0,3659. Latihan: Hitung p_hat pada x = 4. Kunci: logit = 0,75; p_hat = 0,6792.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup penyusunan selang kepercayaan koefisien (dibahas di Bab 5 dan Bab 6).</p>
  <h4>Keterkaitan</h4><p>Mengulang alur praktis Bab 3 dengan parameter empiris dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan beta_hat_1 terlalu awal (misal 0,65 menjadi 0,7) sehingga prediksi bergeser jauh.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kembali apakah data dan taksiran memenuhi syarat sebelum masuk tafsiran rasio odds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar cek akhir bab: konvergensi, nilai l_max, dan ketiadaan sel kosong ekstrem.</p>
  <h4>Poin bahasan</h4><p>Cek silang proporsi teramati rata-rata vs rata-rata prediksi p_hat_i (sifat wajib MLE berintersep: sum y_i = sum p_hat_i) (Agresti, 2013, Ch. 4.4 & 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>sum_{i=1}^n y_i = sum_{i=1}^n p_hat_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh prediksi peluang pada data latih; nilainya harus sama persis dengan banyaknya kejadian Y = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari n = 100 amatan dengan 38 kejadian Y=1, jumlah seluruh prediksi p_hat_i dari model logistik berintersep wajib sama dengan 38,00. Latihan: Jika jumlah prediksi hanya 31,20, apa penyebabnya? Kunci: kemungkinan model tanpa intersep atau iterasi belum konvergen.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengecek kalibrasi rata-rata global, bukan diskriminasi lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang penutup Bab 4 menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek sum(y_i) = sum(p_hat_i) ketika menyalin koefisien dari keluaran.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Tafsiran rasio odds</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan koefisien beta_1 ke rasio odds (OR = e^{beta_1}) serta selang kepercayaannya (Agresti, 2013, Ch. 5.1 & 5.2).</p>
  <details>
  <summary><h3>A. Rasio odds dari koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan matematis OR = e^{beta_1} untuk kenaikan 1 unit prediktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan rasio odds beserta perubahan persentase odds.</p>
  <h4>Poin bahasan</h4><p>Pembuktian logit(x+1) - logit(x) = beta_1 sehingga odds(x+1)/odds(x) = e^{beta_1}; untuk kenaikan k unit, OR_k = e^{k beta_1} (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>OR = e^{beta_1}; perubahan persen odds = (OR - 1) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil eksponensial dari beta_1; untuk selang kepercayaan 95%: exp(beta_hat_1 +- 1,96 * SE).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beta_hat_1 = 0,80 dan SE = 0,25: OR = e^{0,80} = 2,2255 (odds naik 122,6% per jam). SK 95% beta_1: [0,31; 1,29] → SK 95% OR: [1,3634; 3,6328]. Latihan: Hitung OR untuk kenaikan 2 jam belajar. Kunci: e^{1,60} = 4,9530.</p>
  <h4>Batas Cakupan</h4><p>OR bukan risiko relatif (RR); keduanya hanya hampir sama bila kejadian tergolong langka (p kurang dari 0,10).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: taksiran beta_1 di Bab 4. Digunakan intensif pada Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan (1,96 * SE) langsung ke OR alih-alih menghitung SK di skala beta lalu dieksponensialkan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh tafsir rasio odds</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh kalimat tafsiran OR yang akurat pada konteks biner dan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis kalimat tafsiran rasio odds yang tepat tanpa menyamakannya dengan peluang.</p>
  <h4>Poin bahasan</h4><p>Pola kalimat baku untuk prediktor dikotomi (kategori 1 vs acuan 0) dan prediktor kontinu (per kenaikan 1 unit), dengan syarat ceteris paribus pada model berganda (Agresti, 2013, Ch. 5.1 & 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>OR = odds(x=1) / odds(x=0); satuan perubahan Delta x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan: (1) arah efek; (2) besar OR; (3) satuan perubahan x; (4) kejadian Y=1 yang dibandingkan; (5) catatan peubah lain konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model gagal mesin, koefisien getaran tinggi V=1 adalah beta = 0,90 → OR = e^{0,90} = 2,4596. Artinya odds gagal mesin pada getaran tinggi adalah 2,46 kali lipat dibanding getaran normal pada suhu yang sama. Latihan: Tafsirkan beta = -0,50. Kunci: OR = 0,6065 (odds turun 39,3% per 1 unit x).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim hubungan sebab-akibat tanpa desain eksperimen atau kontrol perancu memadai.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Subbab 5A dan langsung melatih gaya bahasa Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan 'peluang gagal naik 2,46 kali lipat' padahal yang naik 2,46 kali adalah odds.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa arah rasio odds</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tiga posisi nilai OR terhadap nilai netral 1,00.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan efek positif, netral, dan protektif dari nilai OR serta SK 95%.</p>
  <h4>Poin bahasan</h4><p>OR lebih dari 1 (beta_1 lebih dari 0, menaikkan odds), OR = 1 (beta_1 = 0, tidak ada asosiasi), 0 kurang dari OR kurang dari 1 (beta_1 kurang dari 0, menurunkan odds); evaluasi apakah SK 95% memuat angka 1 (Agresti, 2013, Ch. 5.1 & 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai nol asosiasi: beta_1 = 0 ⇔ OR = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas bawah dan batas atas SK 95% OR terhadap 1,00: bila seluruhnya lebih dari 1 atau kurang dari 1, efek bermakna pada taraf 5%.</p>
  <h4>Contoh &amp; latihan</h4><p>SK 95% OR = [0,82; 1,45] memuat nilai 1 sehingga belum cukup bukti menolak H_0: beta_1 = 0. Latihan: Bagaimana dengan SK 95% OR = [0,35; 0,88]? Kunci: seluruhnya di bawah 1, efek penurunan odds bermakna pada taraf 5%.</p>
  <h4>Batas Cakupan</h4><p>Asimetri rentang OR (0,5 berlawanan besar dengan 2,0, bukan 1,5) harus selalu diperhatikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju uji signifikansi Wald pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira OR = 0 atau negatif dapat terjadi pada model logistik yang valid.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan tafsiran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan OR dapat mendekati rasio risiko (RR) dan kapan tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan OR terhadap RR pada kejadian langka vs kejadian sering.</p>
  <h4>Poin bahasan</h4><p>Hubungan OR = RR * (1 - p_0)/(1 - p_1); bila p_0 dan p_1 kecil ( kurang dari 10%), OR ≈ RR; bila p umum (misal 40% vs 60%), OR membesar jauh melampaui RR (Agresti, 2013, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>RR = p_1 / p_0; OR = [p_1/(1-p_1)] / [p_0/(1-p_0)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua besaran OR dan RR jika nilai peluang dasar p_0 diketahui, agar pembaca tidak salah persepsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika p_0 = 0,40 dan p_1 = 0,60, maka RR = 0,60/0,40 = 1,50, tetapi OR = 1,50/0,6667 = 2,25 (jauh lebih besar dari RR). Latihan: Hitung OR dan RR untuk p_0 = 0,04 dan p_1 = 0,08. Kunci: RR = 2,00; OR = 2,087 (hampir sama).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyoroti perbandingan OR dan RR pada satu faktor risiko tanpa regresi log-binomial penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 5B-5C dan mencegah kesalahan tafsir yang dibahas ulang di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan OR = 2,25 untuk menyimpulkan risiko kejadian meningkat 125% ketika p_0 sudah tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi matematis antara beta_1, OR, SK 95%, dan satuan prediktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi hasil tafsiran dengan memeriksa kesimetrian ln(OR) dan kewajaran skala unit.</p>
  <h4>Poin bahasan</h4><p>Uji silang: ln(OR) harus sama dengan beta_1; batas SK pada skala log harus simetris terhadap beta_1; skala unit kecil (misal rupiah vs juta rupiah) mengubah besaran OR (Agresti, 2013, Ch. 5.1 & 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>ln(OR_atas) - beta_1 = beta_1 - ln(OR_bawah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata ln(SK_bawah) dan ln(SK_atas); hasilnya harus sama dengan beta_hat_1.</p>
  <h4>Contoh &amp; latihan</h4><p>SK 95% OR = [1,3634; 3,6328]: ln(1,3634) = 0,3100 dan ln(3,6328) = 1,2900; rata-ratanya (0,31+1,29)/2 = 0,8000 = beta_hat_1 (cocok). Latihan: Jika beta = 0,05 per 1 derajat C, berapa OR untuk kenaikan 10 derajat C? Kunci: e^{0,50} = 1,6487.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi bias Firth untuk rasio odds ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan fondasi uji hipotesis Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan OR untuk kenaikan 1 satuan terkecil (misal 1 rupiah) sehingga OR terlihat 1,0000 meski bermakna.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Uji keberartian koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan uji Wald dan perbandingan sekilas dengan uji rasio likelihood (LRT) untuk satu koefisien logistik (Agresti, 2013, Ch. 5.2).</p>
  <details>
  <summary><h3>A. Uji Wald koefisien logistik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hipotesis nol dan statistik uji Wald z serta khi-kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan statistik uji Wald z dan W = z^2 beserta sebaran asimtotiknya.</p>
  <h4>Poin bahasan</h4><p>H_0: beta_j = 0 vs H_1: beta_j != 0; z = beta_hat_j / SE(beta_hat_j) ~ N(0,1); W = z^2 ~ chi^2_1 (Agresti, 2013, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>z = beta_hat_j / SE(beta_hat_j); W = z^2; kritis alpha = 0,05: |z| lebih dari 1,96 atau W lebih dari 3,841.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi taksiran koefisien dengan galat bakunya, kuadratkan bila memakai chi^2_1, lalu bandingkan dengan nilai kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beta_hat_1 = 0,80 dan SE = 0,25: z = 3,20, W = 10,24 ( lebih dari 3,841), p-value ≈ 0,0014 sehingga H_0 ditolak pada taraf 5%. Latihan: Hitung z dan W jika beta_hat_1 = 0,40 dan SE = 0,25. Kunci: z = 1,60; W = 2,56 (gagal tolak H_0).</p>
  <h4>Batas Cakupan</h4><p>Uji simultan banyak koefisien sekaligus dengan matriks kovarians penuh tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat normal asimtotik Bab 4D. Berkaitan dengan LRT Deviance di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kritis sebaran t dengan derajat bebas kecil tanpa menyadari standar Wald memakai N(0,1).</p>
  </details>
  <details>
  <summary><h3>B. Contoh uji satu koefisien</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan uji Wald langkah demi langkah untuk model kelulusan dan gagal mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keputusan statistik tolak/gagal tolak H_0 dari tabel parameter.</p>
  <h4>Poin bahasan</h4><p>Perhitungan lengkap z, W, keputusan pada alpha = 0,05 dan alpha = 0,01, serta kesesuaiannya dengan selang kepercayaan 95% OR (Agresti, 2013, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>p-value dua sisi = 2 * P(Z ≥ |z|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis H_0 dan H_1, hitung z, cari peluang ekor dua sisi, lalu nyatakan keputusan dalam bahasa konteks.</p>
  <h4>Contoh &amp; latihan</h4><p>Model gagal mesin: beta_V = 0,90, SE = 0,38 → z = 0,90/0,38 = 2,368, W = 5,61, p-value ≈ 0,018 ( kurang dari 0,05, tolak H_0). Latihan: Apakah beta_V bermakna pada alpha = 0,01? Kunci: tidak (p = 0,018 lebih dari 0,01).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi perbandingan ganda (Bonferroni/FDR) bila menguji banyak prediktor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Subbab 6A dan memvalidasi SK 95% dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung p-value satu sisi padahal hipotesis ditulis dua sisi (beta_1 != 0).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa nilai Wald</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kelemahan uji Wald (efek Hauck-Donner) pada koefisien sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan uji Wald dapat gagal dan mengapa LRT lebih diandalkan.</p>
  <h4>Poin bahasan</h4><p>Efek Hauck-Donner: saat |beta_hat| membesar ekstrem akibat pemisahan, SE membesar lebih cepat sehingga nilai z malah turun mendekati 0 (Agresti, 2013, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>LRT G = -2 * [l(model tanpa beta_j) - l(model lengkap)] ~ chi^2_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika |beta_hat| lebih dari 5 atau SE membengkak tak wajar, jangan percaya p-value Wald; lakukan uji LRT.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu model memberi z Wald = 0,02 tetapi selisih log-likelihood menghasilkan G = 14,80 (p = 0,0001), patuhi hasil LRT. Latihan: Mengapa G = 41,58 jauh lebih kuat daripada uji Wald tunggal? Kunci: LRT menilai seluruh permukaan likelihood, bukan kelengkungan lokal saja.</p>
  <h4>Batas Cakupan</h4><p>Uji skor Rao hanya disebut sebagai alternatif ketiga selain Wald dan LRT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengecekan SE Bab 4C dengan penilaian kelayakan Deviance Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghapus prediktor yang sangat menentukan hanya karena p-value Wald terlihat besar akibat efek Hauck-Donner.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan keberartian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan signifikansi statistik dari signifikansi praktis pada regresi logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun simpulan koefisien yang menggabungkan nilai p, OR, dan ukuran sampel.</p>
  <h4>Poin bahasan</h4><p>Sampel besar dapat membuat OR = 1,03 memiliki p kurang dari 0,01 meski efek praktis sangat kecil; sebaliknya sampel kecil dapat membuat OR = 2,50 tak bermakna (Agresti, 2013, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran efek utama: OR beserta SK 95%; bukti statistik: z, W, p-value.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu laporkan pasangan OR + SK 95% + p-value secara berdampingan dalam simpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n = 50.000, beta_1 = 0,02 (OR = 1,02) bisa memberi p = 0,002, namun efek praktis hampir nol. Latihan: Mana yang lebih informatif dilaporkan: 'p = 0,002' atau 'OR = 1,02 (SK 95%: 1,01-1,03), p = 0,002'? Kunci: yang kedua.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan ambang efek praktis universal karena bergantung pada domain riset.</p>
  <h4>Keterkaitan</h4><p>Menutup alur inferensi Bab 6 dan mengantar evaluasi model menyeluruh di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan p kurang dari 0,05 dengan bukti bahwa prediktor pasti penting secara praktis.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun baris tabel ringkasan inferensi koefisien siap publikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan beta, SE, z/W, p-value, dan OR (SK 95%) dalam satu format tabel baku.</p>
  <h4>Poin bahasan</h4><p>Standar pelaporan tabel: Peubah | beta | SE | Wald z | p-value | OR | SK 95% OR (Agresti, 2013, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi desimal: beta/SE 3 desimal, z 2 desimal, OR 2-3 desimal, p-value 3-4 desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin setiap angka dari sumber yang sama dan cek ulang hubungan z = beta/SE serta OR = e^beta.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris tabel: Jam belajar | 0,800 | 0,250 | 3,20 | 0,0014 | 2,23 | [1,36; 3,63]. Latihan: Verifikasi apakah OR cocok dengan e^{0,800}. Kunci: e^{0,800} = 2,2255 ≈ 2,23 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Format catatan khusus untuk model Poisson dan log-linear dijelaskan di Bab 9 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung sebagai templat pengisian Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai p = 0,000 tanpa menyatakan batas p kurang dari 0,001.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Menilai kelayakan model logistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan Deviance, uji rasio likelihood (G), AIC, pseudo R-kuadrat, dan matriks klasifikasi (Agresti, 2013, Ch. 6.1-6.3).</p>
  <details>
  <summary><h3>A. Ukuran kelayakan model logistik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Deviance, statistik G, AIC, dan pseudo R-kuadrat McFadden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi setiap metrik kelayakan: kecocokan relatif, penalti kompleksitas, dan daya jelas relatif.</p>
  <h4>Poin bahasan</h4><p>Deviance D = -2 l_model; statistik G = D_null - D_model ~ chi^2_k; AIC = 2p - 2 l_model; McFadden R^2 = 1 - l_model / l_null (Agresti, 2013, Ch. 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>D = -2 l; G = D_0 - D_M; AIC = 2p - 2l; R^2_MF = 1 - (l_M / l_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung l_0 (model intersep saja) dan l_M (model penuh), lalu turunkan G, R^2_MF, dan AIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika l_0 = -69,31 dan l_M = -48,52 dengan p = 2 parameter: D_0 = 138,62, D_M = 97,04, G = 41,58, R^2_MF = 0,3000, AIC = 101,04. Latihan: Hitung AIC jika model diperluas menjadi p = 5 namun l_M hanya naik ke -47,90. Kunci: AIC = 10 + 95,80 = 105,80 (lebih buruk).</p>
  <h4>Batas Cakupan</h4><p>R^2_MF tidak sama dengan persentase variansi terjelaskan seperti OLS; rentang 0,20 sampai 0,40 sudah tergolong sangat baik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: log-likelihood Bab 4. Menjadi antitesis kesalahan memakai R^2 biasa di Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan AIC dua model yang dilatih pada dataset atau ukuran sampel yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Contoh penilaian kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua kandidat model logistik menggunakan G, AIC, dan kurva ROC ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model terbaik secara objektif dengan menyeimbangkan kecocokan dan kesederhanaan.</p>
  <h4>Poin bahasan</h4><p>Studi perbandingan Model 1 (suhu saja) vs Model 2 (suhu + getaran) pada kasus kegagalan mesin, termasuk interpretasi selisih Delta AIC (Agresti, 2013, Ch. 6.1–6.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta AIC = AIC_i - AIC_min; Delta G = D_1 - D_2 ~ chi^2_{Delta p}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah penambahan variabel menurunkan Deviance minimal sebesar kritis chi^2 dan menurunkan AIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Model 1 (p=2): l = -51,40, AIC = 106,80. Model 2 (p=3): l = -48,52, AIC = 103,04. Selisih Delta G = 2*(51,40 - 48,52) = 5,76 ( lebih dari 3,841, bermakna) dan Delta AIC = -3,76 (membaik). Latihan: Jika Model 3 (p=4) memberi l = -48,10, apakah layak dipilih? Kunci: Delta G = 0,84 ( kurang dari 3,841), AIC = 104,20 (lebih buruk, jangan dipilih).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan validasi silang k-fold secara komputasional (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Subbab 7A dan menyiapkan analisis kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih model paling rumit semata-mata karena memiliki log-likelihood sedikit lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa kecocokan model</h3></summary>
  <p><strong>Catatan:</strong> Mengecek sisaan Deviance, pola terkelompok, dan uji Hosmer-Lemeshow secara konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi ketidaksesuaian lokal (lack of fit) yang tidak tampak dari metrik global.</p>
  <h4>Poin bahasan</h4><p>Sisaan Deviance d_i, pengelompokan desil peluang pada uji Hosmer-Lemeshow, dan pemeriksaan pencilan berpengaruh (Agresti, 2013, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>H-L chi^2 = sum (O_g - E_g)^2 / [E_g (1 - E_g/n_g)] dengan df = G - 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan data menurut desil peluang prediksi, bandingkan cacah kejadian teramati O_g vs ekspektasi E_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada salah satu desil berisi n_g = 20 dengan E_g = 10,0 dan O_g = 16, kontribusi ke H-L adalah (16-10)^2 / (10*0,5) = 7,20 (cukup besar). Latihan: Hitung kontribusi jika O_g = 11. Kunci: 1^2 / 5 = 0,20 (cocok baik).</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas uji Hosmer-Lemeshow terhadap jumlah kelompok membuatnya diposisikan sebagai uji diagnostik pelengkap.</p>
  <h4>Keterkaitan</h4><p>Memperluas cek global Subbab 7A-7B ke level pengamatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap p-value H-L lebih dari 0,05 sebagai bukti mutlak bahwa model sudah sempurna dan bebas error.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penilaian kelayakan dari sisi statistik, prediktif, dan parsimoni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah model layak dipakai untuk prediksi atau perlu diperbaiki lebih lanjut.</p>
  <h4>Poin bahasan</h4><p>Integrasi tiga pilar: signifikansi global G, perbandingan informasi AIC, serta akurasi klasifikasi / ketiadaan lack of fit lokal (Agresti, 2013, Ch. 6.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas = TP/(TP+FN); Spesifisitas = TN/(TN+FP).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika G bermakna, AIC terendah, dan sisaan stabil tanpa pencilan ekstrem, nyatakan model layak untuk tahap prediksi Bab 8.</p>
  <h4>Contoh &amp; latihan</h4><p>Model dengan G = 41,58 (p kurang dari 0,001), R^2_MF = 0,30, Sensitivitas = 78%, Spesifisitas = 82% dinilai baik. Latihan: Mengapa model dengan akurasi 95% pada data kejadian 5% bisa menipu? Kunci: tebakan selalu 0 sudah memberi akurasi 95% tetapi sensitivitas 0%.</p>
  <h4>Batas Cakupan</h4><p>Kurva presisi-recall untuk kelas sangat timpang hanya dirujuk sebagai lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 7 dan menjadi dasar ambang klasifikasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan akurasi total semata untuk menilai model pada data biner yang sangat tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Melatih seleksi antara dua spesifikasi model peluang menggunakan Deviance dan AIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung G, Delta AIC, dan R^2_MF dari tiga nilai log-likelihood yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Latihan evaluasi berurutan mulai dari model null, model satu prediktor, hingga model dua prediktor (Agresti, 2013, Ch. 6.1–6.3).</p>
  <h4>Definisi &amp; notasi</h4><p>R^2_MF = 1 - (l_M/l_0); G_12 = 2(l_2 - l_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan model yang menampilkan kolom p, l, Deviance, G vs null, AIC, dan R^2_MF.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi l_0 = -100,0; l_1 = -75,0 (p=2); l_2 = -73,5 (p=3). R^2_MF model 1 = 0,250, AIC_1 = 154,0; AIC_2 = 153,0 (Delta G = 3,0 kurang dari 3,841). Latihan: Model mana yang lebih hemat menurut LRT alpha = 5%? Kunci: Model 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas BIC atau regularisasi Lasso/Ridge (topik lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menyatukan latihan Bab 4 dan metrik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali 2 pada rumus G = 2(l_2 - l_1) dan AIC = 2p - 2l.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit singkat terhadap metrik kelayakan sebelum dipakai memprediksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kesalahan tanda pada Deviance dan kesesuaian jumlah parameter p.</p>
  <h4>Poin bahasan</h4><p>Uji sanity check: D_M ≤ D_0 harus selalu berlaku pada model bersarang; 0 ≤ R^2_MF ≤ 1; nilai p mencakup intersep (Agresti, 2013, Ch. 6.1–6.3).</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ R^2_MF kurang dari 1; D_0 - D_M ≥ 0 untuk model bersarang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ulang apakah p mencakup beta_0 dan pastikan selisih G tidak pernah bernilai negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika model bersarang lebih kompleks melaporkan D_M = 102,4 sementara model lebih sederhana D_0 = 98,0, pasti terjadi salah hitung atau beda dataset. Latihan: Berapa nilai p untuk model logit dengan 3 prediktor + intersep? Kunci: p = 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengecek konsistensi numerik metrik internal.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju Bab 8 (ramalan peluang).</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah parameter p tanpa memasukkan intersep beta_0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Ramalan peluang dengan model</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menghasilkan ramalan peluang titik, selang kepercayaan prediksi, dan aturan klasifikasi ambang batas (Agresti, 2013, Ch. 6.3).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ramalan peluang baru untuk profil siswa dan mesin di luar sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan prediksi peluang titik p_hat(x*) beserta label kelas pada ambang c.</p>
  <h4>Poin bahasan</h4><p>Substitusi profil prediktor baru x* ke persamaan logit, konversi ke peluang sigmoid, dan aturan klasifikasi y_hat = 1 jika p_hat ≥ c (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>eta* = beta_hat_0 + sum beta_hat_j x*_j; p_hat* = 1/(1 + e^{-eta*}); ambang c in (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung eta* dulu secara lengkap, eksponensialkan, konversi ke p_hat*, lalu bandingkan terhadap c.</p>
  <h4>Contoh &amp; latihan</h4><p>Model gagal mesin (logit = -3,5 + 0,05 T + 0,9 V): pada T = 20 (80 C) dan V = 1 (getaran tinggi), eta* = -1,60 dan p_hat* = 0,1680 (16,8%). Latihan: Hitung p_hat* saat T = 40 (100 C) dan V = 1. Kunci: eta* = -0,60; p_hat* = 0,3543 (35,4%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi ambang berbasis kurva biaya-manfaat dinamis penuh.</p>
  <h4>Keterkaitan</h4><p>Menggunakan model tervalidasi dari Bab 7 dan menjadi dasar simulasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai ambang default c = 0,50 secara kaku untuk kejadian langka berisiko tinggi (seperti gagal mesin).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah input x* berada dalam rentang domain data latih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah galat ekstrapolasi dan memeriksa ketepatan selang kepercayaan prediksi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara interpolasi (dalam jangkauan data) dan ekstrapolasi (di luar jangkauan), serta transformasi SK prediksi dari skala logit ke peluang (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>SK 95% p_hat* = [expit(eta* - 1,96 SE_eta*), expit(eta* + 1,96 SE_eta*)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap x*_j apakah berada dalam [x_min, x_max], lalu hitung batas bawah dan atas pada skala logit sebelum diinverskan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika eta* = -0,60 dan SE_eta* = 0,30, SK 95% logit = [-1,188; -0,012], sehingga SK 95% peluang = [0,2336; 0,4970]. Latihan: Mengapa SK 95% peluang tidak simetris di sekitar p_hat* = 0,3543? Kunci: karena fungsi expit bersifat nonlinier.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prediksi untuk data klaster atau model efek acak.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A dan menjaga disiplin Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan margin +-1,96 SE langsung pada peluang sehingga batas bawah menjadi negatif atau atas lebih dari 1.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan ramalan peluang menjadi rekomendasi kategori risiko operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keputusan operasional dari pasangan ramalan p_hat*, SK 95%, dan ambang c.</p>
  <h4>Poin bahasan</h4><p>Pembagian pita risiko (misal rendah kurang dari 0,10, sedang 0,10-0,25, tinggi lebih dari 0,25) dan konsekuensi salah positif (FP) vs salah negatif (FN) (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>FP: ramal 1 aktual 0; FN: ramal 0 aktual 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan ambang c lebih rendah bila biaya FN jauh lebih besar daripada biaya FP (misal kerusakan mesin fatal).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin memiliki p_hat* = 0,168 (SK 95%: 0,09-0,29) dan ambang inspeksi ditetapkan c = 0,15, maka mesin wajib dijadwalkan pemeriksaan preventif. Latihan: Apa keputusan bila c dinaikkan ke 0,30? Kunci: belum diinspeksi, tetapi tetap dipantau karena batas atas SK mendekati 0,30.</p>
  <h4>Batas Cakupan</h4><p>Biaya finansial rinci pemeliharaan tidak dihitung dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran Subbab 8A-8B ke kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan p_hat* = 0,354 sebagai kepastian bahwa mesin pasti tidak akan gagal.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan prediksi untuk beberapa skenario pembanding dalam tabel terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan skenario dasar, moderat, dan ekstrem beserta peluang serta label keputusannya.</p>
  <h4>Poin bahasan</h4><p>Struktur tabel skenario: ID Profil | Nilai Prediktor | Logit eta* | p_hat* | SK 95% | Kategori Risiko (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi format: p_hat* dalam 3 desimal atau 1 desimal persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan versi model, tanggal data, dan nilai ambang c langsung di bawah tabel prediksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil dasar (T=20, V=0): eta* = -2,50, p_hat* = 0,0759 (7,6%, rendah). Profil tinggi (T=40, V=1): eta* = -0,60, p_hat* = 0,3543 (35,4%, tinggi). Latihan: Isi profil antara (T=20, V=1). Kunci: eta* = -1,60; p_hat* = 16,8% (sedang).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyusun laporan statis, bukan API deployment.</p>
  <h4>Keterkaitan</h4><p>Menjadi templat laporan bagi Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan label biner (Lulus/Gagal) tanpa mencantumkan angka peluang di belakangnya.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi urutan prediksi monoton terhadap perubahan prediktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tidak ada anomali tanda atau salah ketik koefisien saat memprediksi.</p>
  <h4>Poin bahasan</h4><p>Uji monotonisitas: bila beta_T lebih dari 0 dan suhu naik dari 20 ke 40, p_hat* harus naik; uji koefisien V=1 vs V=0 harus menghasilkan rasio odds tetap e^{0,90} = 2,46 (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>odds(T=20, V=1) / odds(T=20, V=0) = e^{beta_V}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih dua profil yang berbeda tepat 1 prediktor; cek rasio odds prediksinya sama dengan exp(beta_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T=20: odds(V=1) = 0,2019; odds(V=0) = 0,0821; rasio = 2,4596 = e^{0,90} (tepat). Latihan: Cek ulang apakah odds(T=40, V=1) lebih dari odds(T=20, V=1). Kunci: 0,5488 lebih dari 0,2019 (ya, konsisten).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengecek kebenaran hitungan rumus prediksi.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian inti regresi logistik (Bab 1-8) sebelum beralih ke data cacah Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan satuan (misal memasukkan suhu absolut 80 C padahal model mendefinisikan T = suhu - 60).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Regresi Poisson untuk data cacah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pemikiran model nonlinier ke data cacah tak terbatas Y in {0, 1, 2, ...} melalui fungsi penghubung log (Agresti, 2013, Ch. 4.3).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan model log-linier Poisson untuk cacah cacat produksi per hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan regresi Poisson dan menafsirkan koefisien sebagai Incidence Rate Ratio (IRR).</p>
  <h4>Poin bahasan</h4><p>Distribusi Y ~ Poisson(mu(x)), penghubung ln(mu(x)) = beta_0 + beta_1 x, sifat rata-rata sama dengan variansi E[Y] = Var(Y) = mu, dan pengali laju IRR = e^{beta_1} (Agresti, 2013, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>mu(x) = e^{beta_0 + beta_1 x}; IRR = e^{beta_1}; offset ln(t) bila waktu/eksposur berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung prediksi laju cacah mu = exp(eta); tafsirkan exp(beta_1) sebagai faktor pengali rata-rata kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Model cacat harian: ln(mu) = -1,20 + 0,40 s (s = 1 shift malam, 0 siang). Shift siang: mu_0 = 0,3012; malam: mu_1 = 0,4493; IRR = 1,4918 (naik 49,2%). Latihan: Hitung perkiraan total cacat untuk 10 hari shift malam. Kunci: 10 * 0,4493 = 4,49 ≈ 4 sampai 5 cacat.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas data cacah dengan eksposur seragam atau offset sederhana; model zero-inflated di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 3-5 (respon biner) ke kerangka GLM umum Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan koefisien Poisson beta_1 sebagai tambahan cacah absolut alih-alih pengali eksponensial e^{beta_1}.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa asumsi equidispersion (Var(Y|X) = E[Y|X]) pada regresi Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi overdispersi menggunakan rasio Pearson chi-kuadrat terhadap derajat bebas.</p>
  <h4>Poin bahasan</h4><p>Indeks dispersi phi_hat = chi^2_P / df; bila phi_hat ≈ 1 asumsi terpenuhi, bila phi_hat lebih dari 1,5 indikasi overdispersi yang mengecilkan SE secara semu (Agresti, 2013, Ch. 4.7).</p>
  <h4>Definisi &amp; notasi</h4><p>phi_hat = X^2_Pearson / (n - p); X^2 = sum (y_i - mu_hat_i)^2 / mu_hat_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Deviance atau Pearson X^2 dibagi df = n - p; bila lebih dari 1,5 sarankan quasi-Poisson atau Binomial Negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 102 hari (p = 2, df = 100), diperoleh Pearson X^2 = 185,0 sehingga phi_hat = 1,85 ( lebih dari 1,5, overdispersi jelas). Latihan: Berapa faktor koreksi pengali SE quasi-Poisson? Kunci: sqrt(1,85) = 1,36.</p>
  <h4>Batas Cakupan</h4><p>Model regresi Binomial Negatif penuh hanya disebutkan sebagai alternatif utama saat overdispersi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 9A dan sejajar dengan cek kelayakan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan overdispersi sehingga p-value terlihat terlalu kecil (salah positif tinggi).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan efek prediktor terhadap laju kejadian per unit eksposur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan hasil regresi Poisson memakai IRR dan selang kepercayaan 95% secara jelas.</p>
  <h4>Poin bahasan</h4><p>Konversi beta_hat +- 1,96 SE ke skala IRR, pengecekan nilai netral IRR = 1, serta penggunaan offset waktu t (Agresti, 2013, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>IRR = e^{beta_1}; netral: IRR = 1; laju per t unit: mu/t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan waktu atau area eksposur selalu disebut saat menyimpulkan rata-rata cacah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan beta_s = 0,40 dan SE = 0,15: SK 95% beta = [0,106; 0,694] → SK 95% IRR = [1,112; 2,002] (bermakna lebih dari 1). Latihan: Jika ada shift sore dengan beta = 0,10 dan SE = 0,16, apakah bermakna? Kunci: tidak, SK 95% IRR memuat 1,00.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim hubungan kausal tanpa rancangan penelitian terkontrol.</p>
  <h4>Keterkaitan</h4><p>Mengikuti pola tafsiran Bab 5 dan menyiapkan Bab 10 (log-linear).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan jumlah cacah mentah dua mesin yang memiliki jam operasi berbeda tanpa offset ln(jam).</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun catatan model Poisson lengkap dengan satuan eksposur dan indeks dispersi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan persamaan ln(mu), IRR, SK 95%, nilai phi_hat, dan Deviance.</p>
  <h4>Poin bahasan</h4><p>Format catatan wajib: definisi Y, satuan eksposur t, persamaan log-linier, nilai phi_hat, serta keputusan kelayakan asumsi Poisson (Agresti, 2013, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>mu_hat = t * exp(beta_hat_0 + sum beta_hat_j x_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan nilai mu_0 untuk acuan dasar dan cek rasio mu_1/mu_0 = IRR.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Y = cacat/hari (t=1 hari), ln(mu) = -1,20 + 0,40 s, phi_hat = 1,08 (equidispersion wajar), mu_0 = 0,3012, IRR = 1,4918. Latihan: Apa tanda bahaya jika phi_hat = 3,4? Kunci: overdispersi berat, wajib pakai quasi-Poisson atau Binomial Negatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keluaran perangkat lunak spesifik.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan format dokumentasi Bab 8D dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pencatatan phi_hat sehingga pembaca tak dapat menilai validitas galat baku Poisson.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan peluang cacah spesifik P(Y = k) dari nilai mu_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang Poisson eksak P(Y = 0) dan P(Y ≥ 1) dari model regresi.</p>
  <h4>Poin bahasan</h4><p>Substitusi mu_hat ke fungsi massa peluang Poisson e^{-mu} mu^k / k! untuk menilai risiko nol cacat vs minimal satu cacat (Agresti, 2013, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>P(Y = k) = e^{-mu} mu^k / k!; P(Y ≥ 1) = 1 - e^{-mu}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung mu terlebih dahulu dari exp(eta), baru masukkan ke PMF Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk shift siang (mu_0 = 0,3012): P(Y=0) = e^{-0,3012} = 0,7399 (74,0%), sehingga P(Y ≥ 1) = 26,0%. Latihan: Hitung P(Y=0) untuk shift malam (mu_1 = 0,4493). Kunci: 0,6381 (63,8%, peluang ada cacat naik ke 36,2%).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi k = 0, 1, 2; sifat proses Poisson waktu kontinu menjadi milik cabang Probabilitas Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran model Poisson dengan cabang Probabilitas dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung exp(beta_0 + beta_1 x) langsung dan mengiranya sebagai peluang P(Y=1).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Model log-linear untuk tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan model log-linear untuk menganalisis asosiasi dan kebebasan pada tabel kontingensi dua dan tiga arah (Agresti, 2013, Ch. 9).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan frekuensi sel mu_{ij} pada tabel kontingensi dua arah sebagai logaritma aditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan model kebebasan dan model jenuh log-linear pada tabel 2x2.</p>
  <h4>Poin bahasan</h4><p>Model kebebasan: ln(mu_{ij}) = lambda + lambda^X_i + lambda^Y_j; model jenuh menambah suku interaksi lambda^{XY}_{ij} yang setara dengan rasio odds (Agresti, 2013, Ch. 9.1).</p>
  <h4>Definisi &amp; notasi</h4><p>ln(mu_{ij}) = lambda + lambda^X_i + lambda^Y_j + lambda^{XY}_{ij}; OR = exp(lambda^{XY}_{22}) (dummy coding).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah seluruh variabel diperlakukan simetris (tidak ada satu respon khusus) sebelum memilih log-linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 2x2 dengan sel (20, 30; 40, 10) n=100: ekspektasi kebebasan sel (1,1) adalah (50*60)/100 = 30,00 sehingga ln(mu_{11}) = 3,4012. Latihan: Hitung OR sampel dari tabel tersebut. Kunci: (20*10)/(30*40) = 0,1667.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tabel dua arah dan konsep dasar tiga arah; grafik independensi bersyarat lanjut di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan fungsi penghubung log dari Bab 9 dan menghubungkan uji chi-kuadrat dari Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Memakai model log-linear padahal salah satu peubah jelas merupakan respon tunggal yang lebih pas memakai regresi logistik.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kecocokan model log-linear melalui Deviance G^2 dan derajat bebas sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suku interaksi perlu dipertahankan dengan uji Deviance G^2.</p>
  <h4>Poin bahasan</h4><p>Statistik G^2 = 2 sum O_{ij} ln(O_{ij} / E_{ij}) ~ chi^2_{df}, dengan df = jumlah sel - jumlah parameter bebas (Agresti, 2013, Ch. 10.2).</p>
  <h4>Definisi &amp; notasi</h4><p>G^2 = 2 sum_{i,j} n_{ij} ln(n_{ij} / mu_hat_{ij}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_{ij} di bawah model kebebasan, lalu jumlahkan 2 O ln(O/E) dan bandingkan terhadap kritis chi^2_1 = 3,841.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel (20, 30; 40, 10) dengan E = (30, 20; 30, 20): G^2 = 2*[20 ln(20/30) + 30 ln(30/20) + 40 ln(40/30) + 10 ln(10/20)] = 17,26 ( lebih dari 3,841, model kebebasan ditolak). Latihan: Berapa nilai G^2 untuk model jenuh? Kunci: tepat 0,00 (df = 0).</p>
  <h4>Batas Cakupan</h4><p>Koreksi sel nol dengan penambahan 0,5 hanya disinggung untuk tujuan diagnostik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik Deviance Bab 7 ke data tabel kontingensi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model dengan G^2 = 0 (model jenuh) selalu merupakan model terbaik meski tanpa derajat bebas.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan makna interaksi log-linear dalam bahasa asosiasi dua atau tiga peubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ketiadaan suku interaksi dengan kebebasan statistik dan kolapsibilitas.</p>
  <h4>Poin bahasan</h4><p>Jika lambda^{XY}_{ij} = 0, peubah X dan Y bebas; pada tabel tiga arah (X, Y, Z), hilangnya interaksi tiga arah menghasilkan asosiasi bersyarat homogen (Agresti, 2013, Ch. 9.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Model asosiasi homogen: (XY, XZ, YZ); model kebebasan bersyarat: (XZ, YZ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan struktur asosiasi menggunakan notasi singkat himpunan generator (misal [XY] untuk jenuh 2 arah).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena G^2 = 17,26 menolak model (X, Y), kita menyimpulkan terdapat asosiasi signifikan antara baris dan kolom dengan OR = 0,167. Latihan: Apa arti model (XZ, YZ) pada tabel tiga arah? Kunci: X dan Y saling bebas bila Z dikontrol.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan paradoks Simpson secara penuh (sudah dibahas pada rumpun dasar kategorik).</p>
  <h4>Keterkaitan</h4><p>Menutup penalaran model asosiasi dan mengantar penyatuan kerangka GLM di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua variabel saling bebas hanya karena nilai p tabel tergabung terlihat besar tanpa memeriksa peubah kontrol Z.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan model log-linear bersarang dalam satu tabel ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan notasi model, G^2, df, p-value, dan AIC secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Kolom standar: Model (Generator) | G^2 | df | p-value | AIC; penandaan model paling parsimoni yang cocok (p lebih dari 0,05) (Agresti, 2013, Ch. 9.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kecocokan model log-linear: G^2 kecil (p lebih dari 0,05) terhadap model jenuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berbeda dari uji Wald, pada model log-linear kita mencari model sesederhana mungkin yang tidak ditolak terhadap model jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel: (X, Y) | G^2 = 17,26 | df = 1 | p kurang dari 0,001 | Ditolak; (XY) | G^2 = 0,00 | df = 0 | - | Jenuh. Latihan: Mengapa G^2 kecil justru diinginkan di uji kecocokan? Kunci: menandakan frekuensi prediksi dekat dengan frekuensi teramati.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk tabel frekuensi silang berukuran kecil hingga menengah.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan penyusunan tabel kelayakan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Terbalik menafsirkan p kurang dari 0,05 pada uji kecocokan sebagai tanda model sudah cocok.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Mengubah parameter log-linear menjadi rasio odds kondisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesetaraan antara model log-linear tabel 2x2 dan regresi logistik biner.</p>
  <h4>Poin bahasan</h4><p>Untuk tabel 2x2 dengan dummy coding (X=1, Y=1), selisih dua persamaan log-linear menghasilkan logit P(Y=1|X) = (lambda^Y_1 - lambda^Y_0) + lambda^{XY}_{11} X (Agresti, 2013, Ch. 9.1).</p>
  <h4>Definisi &amp; notasi</h4><p>beta_0 = lambda^Y_1 - lambda^Y_0; beta_1 = lambda^{XY}_{11}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan ln(mu_{i,1}) - ln(mu_{i,0}) untuk melihat munculnya persamaan regresi logistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lambda^{XY}_{11} = -1,7918, maka OR = exp(-1,7918) = 0,1667, identik dengan OR langsung tabel (20*10)/(30*40). Latihan: Jika model adalah (X, Y) sehingga lambda^{XY} = 0, berapa beta_1? Kunci: beta_1 = 0 (OR = 1).</p>
  <h4>Batas Cakupan</h4><p>Transformasi ke model multinomial polytomous hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3 (logistik) dan Bab 10 (log-linear) ke dalam payung Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua model menghasilkan angka rasio odds yang berbeda untuk tabel 2x2 yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa syarat frekuensi harapan minimum untuk keabsahan pendekatan chi-kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sel berfrekuensi kecil (E kurang dari 5) yang melemahkan aproksimasi G^2.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis: tidak boleh ada sel harapan bernilai 0 dan maksimal 20% sel memiliki E_{ij} kurang dari 5 (Agresti, 2013, Ch. 3.5).</p>
  <h4>Definisi &amp; notasi</h4><p>E_{ij} = (n_{i.} * n_{.j}) / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh nilai E_{ij} sebelum membaca p-value G^2 atau Pearson X^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 2x2 (1, 9; 5, 15) n=30, E_{11} = (10*6)/30 = 2,0 ( kurang dari 5, sudah 25% dari 4 sel). Latihan: Uji apa yang lebih tepat dipakai? Kunci: uji eksak Fisher.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan uji eksak Fisher mendalam berada di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju sintesis GLM di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan p-value G^2 asimtotik pada tabel yang sangat jarang (banyak sel 0 atau 1).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Gagasan model linier terumumkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan regresi linier, logistik, dan Poisson ke dalam satu kerangka Generalized Linear Model (GLM) (Agresti, 2013, Ch. 4.1).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga jenis respon (kontinu, biner, cacah) ke tiga komponen GLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen acak, komponen sistematis, dan fungsi penghubung untuk tiga model utama.</p>
  <h4>Poin bahasan</h4><p>Tiga komponen GLM: (1) sebaran keluarga eksponensial (Normal, Binomial, Poisson); (2) prediktor linier eta = X beta; (3) fungsi penghubung g(mu) = eta (identitas, logit, log) (Agresti, 2013, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>g(E[Y|X]) = eta = beta_0 + beta_1 x_1 + ... + beta_k x_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sebaran acak sesuai tipe data Y, tetapkan penghubung kanoniknya, lalu bentuk prediktor linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu tempuh kontinu → Normal + Identitas; status terlambat 0/1 → Binomial + Logit; cacah komplain/hari → Poisson + Log. Latihan: Tentukan komponen GLM untuk data jumlah klaim asuransi per polis per tahun. Kunci: Poisson + Log (dengan offset eksposur jika durasi berbeda).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tiga anggota inti GLM; keluarga Gamma dan Tweedie hanya disebut sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan rumpun 05 (linier), Bab 1-8 (logistik), dan Bab 9-10 (Poisson/log-linear).</p>
  <h4>Kesalahan umum</h4><p>Memakai penghubung identitas (Normal) untuk data biner atau cacah kecil tanpa memeriksa batas domain.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hubungan rata-rata-variansi di ketiga keluarga GLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran fungsi variansi V(mu) dalam membedakan regresi linier, logistik, dan Poisson.</p>
  <h4>Poin bahasan</h4><p>Normal: V(mu) = sigma^2 (konstan); Binomial: V(mu) = p(1-p) (bergantung p); Poisson: V(mu) = mu (sebanding rata-rata) (Agresti, 2013, Ch. 4.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Var(Y|X) = phi * V(mu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sebaran sisaan empiris membesar mengikuti pola V(mu) teoritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Poisson dengan mu naik dari 2 ke 18, SD teoritis naik dari sqrt(2)=1,41 ke sqrt(18)=4,24 (tiga kali lipat). Latihan: Pada Bernoulli, kapan V(p) mencapai nilai maksimum? Kunci: pada p = 0,50 (nilai 0,25).</p>
  <h4>Batas Cakupan</h4><p>Fungsi quasi-likelihood umum hanya dibahas konseptual.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 1C dan Bab 9B dalam satu bahasa terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan variansi sisaan konstan (homoskedastik) pada model logistik dan Poisson.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kesatuan prosedur inferensi (MLE, Wald, Deviance/LRT, AIC) lintas GLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan analis cukup menguasai satu alur pemodelan untuk banyak jenis respon.</p>
  <h4>Poin bahasan</h4><p>Prinsip inferensi universal: pendugaan MLE/IRLS, uji Wald z, selisih Deviance antar model bersarang, dan perbandingan AIC (Agresti, 2018, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>D = 2 [l(model jenuh) - l(model)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan urutan kerja baku: pilih keluarga GLM → duga parameter → uji Wald/LRT → cek sisaan & dispersi → tafsirkan exp(beta).</p>
  <h4>Contoh &amp; latihan</h4><p>Baik pada logistik maupun Poisson, koefisien diinterpretasikan pada skala eta dan ditransformasi via exp(beta) untuk menjadi OR atau IRR. Latihan: Untuk GLM identitas (Normal), apa tafsir beta tanpa transformasi? Kunci: perubahan rata-rata aditif per 1 unit x.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma Iteratively Reweighted Least Squares (IRLS) secara matriks penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup teori inti buku sebelum masuk Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap jenis regresi membutuhkan paradigma uji hipotesis yang benar-benar terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pemetaan spesifikasi GLM sebagai dokumentasi proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan tipe respon, keluarga sebaran, link function, parameter dispersi, dan tafsir efek.</p>
  <h4>Poin bahasan</h4><p>Templat ringkas 5 kolom: Nama Model | Tipe Y | Sebaran & Link | Skala Efek (beta / OR / IRR) | Ukuran Fit (Agresti, 2013, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Link kanonik: Normal→identitas, Binomial→logit, Poisson→log.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan offset atau bobot sampel apabila digunakan pada data Binomial/Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Model gagal mesin: Y biner | Binomial + Logit | OR = exp(beta) | Deviance & AIC. Latihan: Lengkapi baris untuk model cacat harian. Kunci: Y cacah | Poisson + Log | IRR = exp(beta) | Deviance, phi_hat, & AIC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumentasi kode produksi.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai peta referensi bagi seluruh sisa bab.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyebutkan fungsi penghubung saat melaporkan tabel koefisien GLM.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kecocokan pilihan keluarga GLM terhadap dukungan domain data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ulang keluarga GLM jika ditemukan ketidakcocokan domain atau dispersi ekstrem.</p>
  <h4>Poin bahasan</h4><p>Cek domain Y (kontinu R, {0,1}, cacah N_0), cek dispersi phi_hat, dan cek linieritas pada skala eta (Agresti, 2013, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Normal: Y in R; Binomial: Y in {0,1}; Poisson: Y in {0,1,2,...}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan dukungan nilai data teramati terhadap keluarga yang dipilih; jika Y cacah namun phi_hat lebih dari 2, ganti ke quasi-Poisson/NB.</p>
  <h4>Contoh &amp; latihan</h4><p>Data lama tunggu positif miring kanan (1,2; 3,8; 25,4 jam) tidak cocok dengan Binomial maupun Poisson; lebih tepat transformasi log-Normal atau Gamma GLM. Latihan: Apa keluarga tepat untuk jumlah klik iklan per 1.000 tayangan? Kunci: Poisson + Log dengan offset ln(tayangan/1000).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan mendalam tentang Gamma GLM diserahkan ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan menyiapkan checklist kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan data kontinu non-negatif ke regresi Poisson karena nilainya semua positif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum regresi logistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum empat kekeliruan paling sering terjadi saat memodelkan dan menafsirkan regresi logistik beserta perbaikannya (Agresti, 2013, Ch. 5-6).</p>
  <details>
  <summary><h3>A. Menafsirkan koefisien sebagai perubahan peluang</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi salah kaprah yang menyamakan beta_1 atau OR dengan selisih peluang linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bukti numerik bahwa efek marginal pada peluang bergantung pada titik awal x.</p>
  <h4>Poin bahasan</h4><p>Kesalahan menyamakan beta_1 = 0,80 dengan '+80% peluang' atau OR = 2,23 dengan 'peluang naik 2,23 kali'; turunan sebenarnya adalah beta_1 * p * (1-p) (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 4–5).</p>
  <h4>Definisi &amp; notasi</h4><p>dp/dx = beta_1 * p(1 - p); maks di p = 0,50.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung selisih p(x+1) - p(x) pada nilai x spesifik jika ingin melaporkan perubahan peluang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada logit(p) = -2,0 + 0,8x: dari x=0 ke x=1, p naik dari 0,1192 ke 0,2315 (+11,2 poin persen); dari x=2 ke x=3, p naik dari 0,4013 ke 0,5987 (+19,7 poin persen). Latihan: Hitung kenaikan dari x=5 ke x=6. Kunci: 0,8808 ke 0,9427 (+6,2 poin persen).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan tafsir peluang vs odds pada satu prediktor.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang konsep Bab 3C dan Bab 5D dalam format koreksi langsung.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan efek marginal di rata-rata (MEM) sebagai angka tetap yang berlaku di seluruh rentang x.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan kolinearitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak multikolinearitas antar prediktor terhadap SE dan kestabilan tanda koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kolinearitas dengan Variance Inflation Factor (VIF) dan matriks korelasi.</p>
  <h4>Poin bahasan</h4><p>Dua prediktor berkorelasi tinggi (misal |r| lebih dari 0,85) membuat SE membengkak, uji Wald gagal tolak H_0 meski LRT signifikan, dan tanda koefisien bisa berbalik (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 4–5).</p>
  <h4>Definisi &amp; notasi</h4><p>VIF_j = 1 / (1 - R^2_j); batas peringatan VIF lebih dari 5 (kritis lebih dari 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung korelasi berpasangan dan VIF; hapus atau gabungkan salah satu prediktor yang redundan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jam belajar dan jumlah soal latihan berkorelasi r = 0,92, maka R^2 ≈ 0,846 sehingga VIF ≈ 6,5 ( lebih dari 5). Latihan: Jika r = 0,95, taksir VIF. Kunci: 1/(1 - 0,9025) ≈ 10,26 (kritis).</p>
  <h4>Batas Cakupan</h4><p>Metode ridge/regularisasi L2 hanya disinggung sebagai jalan keluar lanjutan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemeriksaan SE Bab 4C dan pemilihan model Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan dua variabel ukuran yang sama (misal suhu dalam C dan suhu dalam F) ke satu model.</p>
  </details>
  <details>
  <summary><h3>C. Memakai R-kuadrat biasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan R^2 kuadrat terkecil tidak berlaku untuk regresi logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran alternatif yang tepat (McFadden R^2, AIC, Deviance, dan AUC).</p>
  <h4>Poin bahasan</h4><p>Pada data biner y in {0, 1}, residu tidak berdistribusi normal dan tidak meminimalkan SSE; akibatnya R^2 biasa dapat bernilai rendah meski model memisahkan kelas dengan baik (Agresti, 2013, Ch. 6.3).</p>
  <h4>Definisi &amp; notasi</h4><p>R^2_MF = 1 - (l_M / l_0) != 1 - (SSE / SST).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti pelaporan R^2 OLS dengan pasangan McFadden R^2, Deviance G, serta AIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Model logistik sangat baik sering hanya memiliki McFadden R^2 = 0,25 sampai 0,35, bukan 0,85 seperti regresi linier. Latihan: Mengapa membandingkan R^2_MF = 0,28 langsung dengan R^2 OLS = 0,80 tidak adil? Kunci: skala dan fungsi tujuannya (likelihood vs SSE) berbeda.</p>
  <h4>Batas Cakupan</h4><p>Variasi pseudo R^2 lain seperti Nagelkerke dan Cox-Snell hanya disebut singkat.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang Bab 7A dengan contoh kesalahan praktis.</p>
  <h4>Kesalahan umum</h4><p>Menolak model logistik yang baik hanya karena angka pseudo R^2 di bawah 0,50.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur perbaikan sistematis untuk setiap kesalahan di Subbab A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tindakan korektif konkret pada analisis logistik bermasalah.</p>
  <h4>Poin bahasan</h4><p>Daftar koreksi: (1) laporkan OR + SK 95% + contoh peluang; (2) cek VIF dan sederhanakan prediktor; (3) ganti R^2 dengan G, AIC, dan AUC; (4) gunakan LRT saat efek Hauck-Donner muncul (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 4–5).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist: EPV ≥ 10, VIF kurang dari 5, LRT vs Wald, G & AIC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kembali model bermasalah memakai keempat langkah koreksi secara berurutan, lalu catat perubahannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Model awal dengan 5 prediktor (EPV = 4, VIF = 12) disederhanakan menjadi 2 prediktor utama (EPV = 10, VIF = 1,4), membuat SE turun drastis dan AIC membaik. Latihan: Sebutkan koreksi cepat jika p_0 = 0,40 dan penulis menulis OR = 2,25 sebagai RR. Kunci: hitung dan laporkan RR = 1,50 atau koreksi kalimat menjadi odds.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur rekonstruksi data mentah di lapangan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh perbaikan Bab 12 untuk latihan Bab 13-18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti narasi laporan tanpa mengestimasi ulang model yang mengandung kolinearitas berat.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan audit kesalahan dan bukti perbaikan model secara transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat log koreksi sebelum-sesudah yang dapat diperiksa rekan sejawat.</p>
  <h4>Poin bahasan</h4><p>Format log: Jenis Kesalahan | Bukti Numerik Sebelum | Tindakan Perbaikan | Hasil Sesudah (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 4–5).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan Delta AIC dan perubahan VIF/SE sebelum vs sesudah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan kedua keluaran (sebelum dan sesudah) agar alasan penghapusan prediktor dapat dipertanggungjawabkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Log: Kolinearitas | VIF = 10,3, SE beta_1 = 1,45 | Hapus prediktor redundan | VIF = 1,3, SE = 0,25, AIC turun 2,8. Latihan: Mengapa dokumentasi penghapusan variabel penting? Kunci: menjaga transparansi dan mencegah p-hacking.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterlacakan analitis tingkat buku pegangan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar blok latihan terapan Bab 13-18.</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan proses seleksi model sehingga pembaca tidak mengetahui mengapa variabel tertentu dikeluarkan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan odds dan logit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal-soal terhitung berjenjang dari peluang dasar hingga model satu prediktor lengkap dengan kunci jawaban.</p>
  <details>
  <summary><h3>A. Soal dua kategori</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengubah frekuensi tabel dua kategori menjadi peluang, odds, dan logit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung p, odds, dan logit dari data cacah sederhana dengan teliti.</p>
  <h4>Poin bahasan</h4><p>Konversi proporsi n_1/n ke odds n_1/n_0 dan logit ln(n_1/n_0) beserta pemeriksaan tanda (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>odds = n_1 / n_0; logit = ln(n_1 / n_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n_0 = n - n_1 terlebih dahulu, lalu bentuk rasio n_1/n_0 dan ambil logaritma naturalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 40 paket, 12 datang terlambat (n_0 = 28): p = 0,30, odds = 12/28 = 0,4286, logit = -0,8473. Latihan: Dari 80 transaksi, 60 sukses. Hitung p, odds, dan logit. Kunci: p = 0,75; odds = 3,00; logit = 1,0986.</p>
  <h4>Batas Cakupan</h4><p>Belum melibatkan peubah penjelas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2A-2B.</p>
  <h4>Kesalahan umum</h4><p>Membagi n_1 dengan n (total) alih-alih n_0 (bukan kejadian) saat menghitung odds.</p>
  </details>
  <details>
  <summary><h3>B. Soal satu peubah penjelas</h3></summary>
  <p><strong>Catatan:</strong> Latihan membandingkan odds dan logit di antara dua kelompok nilai x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan selisih logit sebagai logaritma rasio odds antar dua kelompok.</p>
  <h4>Poin bahasan</h4><p>Menghitung p_1, p_0, odds_1, odds_0, logit_1, logit_0, serta memverifikasi logit_1 - logit_0 = ln(OR) (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>ln(OR) = logit(p_1) - logit(p_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung logit masing-masing kelompok, kurangkan, lalu eksponensialkan untuk memperoleh OR.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelompok X=1 (18/30 → p=0,60, logit=0,4055); Kelompok X=0 (9/30 → p=0,30, logit=-0,8473). Selisih = 1,2528 → OR = 3,5001. Latihan: Verifikasi OR langsung dari (18*21)/(12*9). Kunci: 378/108 = 3,5000 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Hanya satu prediktor biner.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2 ke Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan peluang p_1 - p_0 lalu mengeksponensialkannya untuk mencari OR.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan bolak-balik antara nilai logit, odds, dan peluang prediksi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal terbalik (mencari x yang menghasilkan target peluang p*).</p>
  <h4>Poin bahasan</h4><p>Penyelesaian aljabar x* = (logit(p*) - beta_0) / beta_1 untuk perencanaan target kebijakan atau ambang batas (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>x* = [ln(p*/(1-p*)) - beta_0] / beta_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah target peluang p* ke skala logit, kurangi beta_0, lalu bagi dengan beta_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Model logit(p) = -2,0 + 0,8x: berapa jam belajar x* agar peluang lulus tepat 80%? logit(0,80) = 1,3863 → x* = (1,3863 + 2,0)/0,8 = 4,23 jam. Latihan: Cari x* untuk target peluang lulus 90%. Kunci: logit(0,90) = 2,1972 → x* = 5,25 jam.</p>
  <h4>Batas Cakupan</h4><p>Model diasumsikan sudah lolos cek kelayakan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan Bab 2, Bab 3, dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah target p* = 0,80 ke logit(0,80) sebelum mengurangkan beta_0.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Membedah langkah penyelesaian dan sumber selisih pembulatan pada Subbab A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kesalahan aljabar atau pembulatan saat menyelesaikan soal logit.</p>
  <h4>Poin bahasan</h4><p>Audit langkah demi langkah: verifikasi tanda negatif pada logit saat p kurang dari 0,5, pemeriksaan cek silang OR dari tabel silang 2x2 (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>delta_galat = |hasil_hitung - cek_balik| ≤ 0,001.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis semua langkah antara dengan 4 desimal dan bulatkan hanya pada jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab C, pembulatan logit(0,80) menjadi 1,40 menggeser x* dari 4,23 ke 4,25 jam (selisih kecil namun penting pada presisi ketat). Latihan: Cek ulang p(x* = 4,2329) pada model. Kunci: expit(-2,0 + 0,8*4,2329) = 0,8000.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan teori baru.</p>
  <h4>Keterkaitan</h4><p>Memeriksa seluruh kunci latihan Subbab 13A-13C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan terlalu dini di tahap konversi odds.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Latihan membentuk persamaan logistik langsung dari dua titik (x, p) yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan beta_0 dan beta_1 dari dua pasangan titik peluang teramati.</p>
  <h4>Poin bahasan</h4><p>Sistem dua persamaan linier pada skala logit: z_1 = beta_0 + beta_1 x_1 dan z_2 = beta_0 + beta_1 x_2 (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>beta_1 = (z_2 - z_1) / (x_2 - x_1); beta_0 = z_1 - beta_1 x_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi kedua peluang ke logit, hitung kemiringan beta_1, lalu substitusikan untuk mencari beta_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada x=1 peluang 0,25 (z=-1,0986) dan pada x=4 peluang 0,75 (z=+1,0986), maka beta_1 = 2,1972/3 = 0,7324 dan beta_0 = -1,8310. Latihan: Prediksi p pada x = 2,5. Kunci: eta = 0,0000; p = 0,5000.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua titik ideal (interpolasi deterministik, bukan MLE data berderau).</p>
  <h4>Keterkaitan</h4><p>Memperdalam intuisi bentuk linier logit Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kemiringan langsung dari (p_2 - p_1)/(x_2 - x_1) alih-alih (z_2 - z_1)/(x_2 - x_1).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi semua jawaban Bab 13 dengan cek silang domain dan invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada peluang kurang dari 0 atau lebih dari 1 serta tanda konsisten dengan narasi.</p>
  <h4>Poin bahasan</h4><p>Verifikasi: setiap odds lebih dari 0, setiap p in (0, 1), cek balik expit(eta*) = p* (Agresti, 2018, Ch. 2.3 & 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>0 kurang dari expit(eta) kurang dari 1; odds lebih dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji balik tiga langkah pada jawaban akhir setiap soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Subbab E, cek x=1: -1,8310 + 0,7324 = -1,0986 → expit = 0,2500 (cocok). Latihan: Cek apakah p(x=4) = 0,7500. Kunci: -1,8310 + 2,9296 = +1,0986 → expit = 0,7500 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi aritmetika latihan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 menuju Bab 14 (latihan rasio odds).</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil peluang = 1,05 atau odds negatif tanpa pemeriksaan ulang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan tafsiran rasio odds</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah keterampilan menerjemahkan angka beta, SE, dan OR dari berbagai konteks satu dan dua prediktor.</p>
  <details>
  <summary><h3>A. Soal sederhana</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengubah satu koefisien beta_1 dan SE menjadi OR, perubahan persen, dan SK 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan merumuskan kalimat tafsiran OR satu prediktor.</p>
  <h4>Poin bahasan</h4><p>Konversi OR = exp(beta_1), persen = (OR - 1)*100%, serta batas SK 95% OR (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>OR = e^{beta_1}; SK 95% = [e^{b-1,96SE}, e^{b+1,96SE}].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung SK di skala beta terlebih dahulu, lalu eksponensialkan kedua batasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi beta = 0,55, SE = 0,20: OR = e^{0,55} = 1,7333 (naik 73,3%), SK 95% beta = [0,158; 0,942], SK 95% OR = [1,171; 2,565]. Latihan: Hitung OR dan SK 95% untuk beta = -0,35, SE = 0,12. Kunci: OR = 0,7047 (turun 29,5%); SK 95% = [0,557; 0,891].</p>
  <h4>Batas Cakupan</h4><p>Satu prediktor tanpa variabel kontrol.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5A-5B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung OR +- 1,96 * SE secara langsung pada skala rasio.</p>
  </details>
  <details>
  <summary><h3>B. Soal dua peubah</h3></summary>
  <p><strong>Catatan:</strong> Latihan menafsirkan koefisien teradjusted (partial effect) pada model dua prediktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan klausa 'dengan peubah lain konstan' secara tepat pada tafsiran OR.</p>
  <h4>Poin bahasan</h4><p>Pemisahan efek prediktor biner dan kontinu secara bersamaan, serta contoh penggabungan perubahan dua prediktor (e^{beta_1 + beta_2}) (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>OR gabungan = exp(beta_1 Delta x_1 + beta_2 Delta x_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsirkan setiap beta satu per satu dengan menganggap variabel lain tetap; untuk perubahan serentak, jumlahkan dulu di skala logit.</p>
  <h4>Contoh &amp; latihan</h4><p>Model logit = -3,5 + 0,05 T + 0,9 V: naik T 10 derajat (Delta eta = 0,50) dan V dari 0 ke 1 (Delta eta = 0,90) memberi OR gabungan = e^{1,40} = 4,0552. Latihan: Mengapa OR gabungan tidak sama dengan e^{0,50} + e^{0,90}? Kunci: karena eksponensial mengubah penjumlahan menjadi perkalian (1,6487 * 2,4596 = 4,0552).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup suku interaksi X_1 * X_2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan kasus multivariabel Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan OR kedua prediktor alih-alih mengalikannya untuk perubahan bersama.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan membedakan signifikansi statistik dari besar efek OR dan membandingkan OR terhadap RR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah klaim teks media/laporan ilmiah sudah tepat menggunakan istilah odds vs risiko.</p>
  <h4>Poin bahasan</h4><p>Identifikasi salah tafsir umum pada laporan nyata, pemeriksaan SK 95% terhadap angka 1,00, dan koreksi bahasa (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>RR = p_1/p_0; OR = [p_1/(1-p_1)] / [p_0/(1-p_0)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai p_0 dasar; bila tinggi, hitung ulang RR untuk menilai apakah narasi membesar-besarkan risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan menyebut 'OR = 3,00 berarti peluang 3 kali lipat' saat p_0 = 0,50. Kenyataannya p_1 = 0,75 sehingga RR = 1,50 (hanya 1,5 kali lipat). Latihan: Kapan klaim tersebut hampir benar? Kunci: saat kejadian langka (p_0 kurang dari 0,10).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi narasi dua kelompok tanpa kovariat.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5D dan Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menilai kalimat berdasarkan angka OR saja tanpa memeriksa peluang dasar p_0.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pembahasan rinci dan cek silang aljabar untuk seluruh soal Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi ketepatan hitungan eksponensial dan ketepatan kalimat interpretasi.</p>
  <h4>Poin bahasan</h4><p>Tinjauan jawaban Subbab A-C, khususnya perbedaan penjumlahan vs perkalian pada OR gabungan dan asimetri SK 95% (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>exp(a + b) = exp(a) * exp(b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kembali setiap batas SK: ln(batas_atas) - ln(batas_bawah) = 3,92 * SE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A, ln(2,565) - ln(1,171) = 0,942 - 0,158 = 0,784 = 3,92 * 0,20 (cocok). Latihan: Verifikasi lebar log SK untuk beta = -0,35, SE = 0,12. Kunci: 3,92 * 0,12 = 0,4704.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi perhitungan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi latihan Subbab 14A-14C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan uji kesimetrian lebar log SK saat memeriksa salah ketik.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan daftar periksa akhir untuk setiap kalimat tafsiran rasio odds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh 5 unsur tafsiran OR hadir lengkap dan bebas istilah rancu.</p>
  <h4>Poin bahasan</h4><p>Unsur wajib: (1) kata 'odds' (bukan peluang), (2) arah & angka OR, (3) satuan Delta x, (4) definisi Y=1, (5) klausa peubah lain tetap (Agresti, 2018, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Status: 5/5 unsur lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Centang kelima unsur pada draf kalimat laporan sebelum dipublikasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalimat lengkap: 'Tiap kenaikan 1 jam belajar menaikkan odds lulus sebesar 122,6% (OR = 2,23; SK 95%: 1,36-3,63), dengan variabel lain konstan.' Latihan: Unsur mana yang hilang jika ditulis 'OR = 2,23 berarti lebih mudah lulus'? Kunci: satuan Delta x, kata 'odds', dan SK 95%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menilai gaya bahasa sastra di luar presisi teknis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 menuju soal cerita terintegrasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka OR tanpa mencantumkan selang kepercayaannya.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita model kelulusan siswa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alur pemodelan regresi logistik pada satu soal cerita utuh: kelulusan ujian siswa.</p>
  <details>
  <summary><h3>A. Membaca data kelulusan</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak variabel, ukuran sampel, dan proporsi lulus dari skenario sekolah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan data deskriptif dan menghitung EPV awal kasus kelulusan.</p>
  <h4>Poin bahasan</h4><p>Studi kasus n = 120 siswa, Y = 1 (lulus, n_1 = 78) dan Y = 0 (belum lulus, n_0 = 42), prediktor x = jam belajar/hari (rentang 0,5 sampai 5 jam) (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 1–2).</p>
  <h4>Definisi &amp; notasi</h4><p>p_hat = 78/120 = 0,65; EPV = min(78, 42)/1 = 42.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat proporsi dasar, rentang prediktor, dan pastikan tidak ada sel kosong ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Proporsi lulus keseluruhan 65,0%; EPV = 42 (jauh melampaui ambang minimum 10). Latihan: Hitung odds dasar kelulusan tanpa prediktor. Kunci: 78/42 = 1,8571 (logit = +0,6190).</p>
  <h4>Batas Cakupan</h4><p>Data disederhanakan untuk latihan tangan; tidak mencakup faktor sosial ekonomi.</p>
  <h4>Keterkaitan</h4><p>Memakai kembali konteks Bab 1B dan Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung EPV dari n total (120) alih-alih kelas minoritas (42).</p>
  </details>
  <details>
  <summary><h3>B. Menyusun model logistik kelulusan</h3></summary>
  <p><strong>Catatan:</strong> Menulis persamaan model terestimasi dan menguji keberartian koefisien jam belajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji Wald dan menghitung rasio likelihood G terhadap model null.</p>
  <h4>Poin bahasan</h4><p>Keluaran model: beta_hat_0 = -2,00 (SE = 0,62), beta_hat_1 = 0,80 (SE = 0,25), l_null = -77,69, l_model = -62,15 (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 1–2).</p>
  <h4>Definisi &amp; notasi</h4><p>G = 2*(l_model - l_null); z = beta_hat_1 / SE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung z, W, G, AIC, dan R^2_MF dari angka keluaran model.</p>
  <h4>Contoh &amp; latihan</h4><p>z = 0,80/0,25 = 3,20 (p = 0,0014); G = 2*(77,69 - 62,15) = 31,08 (p kurang dari 0,001); R^2_MF = 1 - 62,15/77,69 = 0,2000; AIC = 4 + 124,30 = 128,30. Latihan: Apakah jam belajar bermakna pada taraf 1%? Kunci: ya (p = 0,0014 kurang dari 0,01).</p>
  <h4>Batas Cakupan</h4><p>Model tunggal tanpa variabel kontrol absensi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4, Bab 6, dan Bab 7 sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Melupakan intersep saat menghitung jumlah parameter p pada AIC = 2p - 2l.</p>
  </details>
  <details>
  <summary><h3>C. Menafsirkan rasio odds kelulusan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan menafsirkan OR beserta SK 95% untuk jam belajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tafsiran operasional OR untuk guru dan orang tua siswa.</p>
  <h4>Poin bahasan</h4><p>OR per 1 jam belajar dan per 30 menit (0,5 jam), lengkap dengan selang kepercayaan 95% (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 1–2).</p>
  <h4>Definisi &amp; notasi</h4><p>OR_1 = e^{0,80}; OR_0,5 = e^{0,40}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah koefisien ke dua satuan waktu yang mudah dipahami siswa.</p>
  <h4>Contoh &amp; latihan</h4><p>OR per 1 jam = 2,2255 (SK 95%: [1,36; 3,63]). Per 30 menit tambahan: OR = e^{0,40} = 1,4918 (odds naik 49,2%). Latihan: Jika seorang siswa belajar 2 jam lebih lama, berapa kali lipat odds lulusnya? Kunci: e^{1,60} = 4,95 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Asumsi hubungan linier pada skala logit di seluruh rentang 0,5 sampai 5 jam.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan Bab 14 pada data kasus.</p>
  <h4>Kesalahan umum</h4><p>Menyebut kenaikan 1 jam belajar pasti menggandakan persentase kelulusan di semua titik.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan peluang lulus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung prediksi peluang lulus pada profil 1, 2, 3, dan 4 jam belajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jam belajar minimum agar siswa mencapai target peluang lulus 75%.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kurva peluang dan penyelesaian terbalik target p* = 0,75 (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 1–2).</p>
  <h4>Definisi &amp; notasi</h4><p>x* = [logit(0,75) + 2,00] / 0,80.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan daftar peluang 4 profil dan bandingkan terhadap target 75%.</p>
  <h4>Contoh &amp; latihan</h4><p>x=1: 0,2315; x=2: 0,4013; x=3: 0,5987; x=4: 0,7685. Target 75%: logit(0,75) = 1,0986 → x* = 3,0986/0,80 = 3,87 jam/hari. Latihan: Berapa peluang lulus bila x = 2,5 jam? Kunci: tepat 50,0%.</p>
  <h4>Batas Cakupan</h4><p>Prediksi berlaku sebagai rata-rata kelompok, bukan jaminan individu.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prosedur Bab 8A dan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi hasil ke x = 10 jam/hari di luar data latih.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan satu halaman hasil kajian kelulusan siswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan persamaan, uji G, OR, prediksi utama, dan batasan studi dalam format rapi.</p>
  <h4>Poin bahasan</h4><p>Struktur laporan: Data → Model & Fit → Efek OR → Simulasi Profil → Catatan Keterbatasan (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 1–2).</p>
  <h4>Definisi &amp; notasi</h4><p>Format baku pelaporan kasus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup catatan dengan rekomendasi jam belajar realistis dan pengingat bahwa korelasi bukan kausalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Simpulan: setiap tambahan 1 jam belajar berasosiasi dengan OR = 2,23 (p = 0,0014); siswa perlu sekitar 3,9 jam untuk estimasi peluang lulus 75%. Latihan: Sebutkan 1 variabel perancu potensial yang belum masuk model. Kunci: misalnya nilai awal/kemampuan dasar atau kehadiran kelas.</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa ringkasan teknis kasus.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menyiapkan studi perbandingan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan rekomendasi tanpa menyebut batasan tidak adanya variabel kontrol.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir peluang kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih estimasi dan perbandingan peluang kejadian dari beberapa kombinasi skenario prediktor.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua skenario ekstrem dan satu skenario tengah pada model yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih peluang absolut (risk difference) dan rasio peluang (RR) antar profil.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara ukuran relatif (OR, RR) dan ukuran absolut (RD = p_1 - p_0) dalam komunikasi risiko (Agresti, 2013, Ch. 2.2 & 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>RD = p_1 - p_0; RR = p_1 / p_0; OR = [p_1/(1-p_1)] / [p_0/(1-p_0)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_0 dan p_1 dari model logistik, lalu turunkan RD, RR, dan OR untuk kedua profil.</p>
  <h4>Contoh &amp; latihan</h4><p>Model gagal mesin: T=20, V=0 (p_0 = 0,0759); T=40, V=1 (p_1 = 0,3543). Maka RD = +0,2785 (+27,8 poin persen), RR = 4,6711, OR = 6,6859. Latihan: Hitung RD antara (T=20, V=0) dan (T=20, V=1). Kunci: 0,1680 - 0,0759 = +0,0921 (+9,2 poin persen).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis biaya kegagalan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A dan Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan OR = 6,68 sebagai 'peluang naik 6,68 kali' padahal rasio peluang sebenarnya RR = 4,67.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi urutan RD, RR, dan OR pada setiap pasangan profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sifat matematis OR ≥ RR ≥ 1 bila p_1 lebih dari p_0.</p>
  <h4>Poin bahasan</h4><p>Aturan kewajaran: ketika p_1 lebih dari p_0, maka RD lebih dari 0, RR lebih dari 1, dan OR lebih dari RR selalu berlaku (Agresti, 2013, Ch. 2.2 & 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>p_1 lebih dari p_0 = lebih dari OR lebih dari RR lebih dari 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga angka secara berurutan untuk mendeteksi salah ketik aritmetika.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A: RD = +0,278 lebih dari 0, RR = 4,67 lebih dari 1, OR = 6,68 lebih dari 4,67 (semua konsisten). Latihan: Jika seseorang melaporkan p_0 = 0,20, p_1 = 0,40, RR = 2,00, OR = 1,80, di mana salahnya? Kunci: OR seharusnya 2,67 ( lebih dari RR = 2,00).</p>
  <h4>Batas Cakupan</h4><p>Uji konsistensi aljabar internal.</p>
  <h4>Keterkaitan</h4><p>Mendukung kualitas angka Subbab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi p_0 dan p_1 saat membagi sehingga RR kurang dari 1 padahal RD lebih dari 0.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan profil paling berisiko dan dampak penurunan prediktor yang paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan intervensi prioritas berdasarkan penurunan RD terbesar.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efektivitas menurunkan suhu T sebesar 20 C vs meredam getaran V dari 1 ke 0 pada kondisi mesin panas (Agresti, 2013, Ch. 2.2 & 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta RD_intervensi = p_awal - p_setelah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satu faktor dalam satu waktu dari kondisi risiko tinggi untuk melihat penurunan RD paling besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari (T=40, V=1) p=0,354: menurunkan V ke 0 memberi p=0,182 (turun 17,2 poin persen); menurunkan T ke 20 memberi p=0,168 (turun 18,6 poin persen). Latihan: Mana yang sedikit lebih efektif? Kunci: menurunkan suhu T sebesar 20 derajat (selisih 1,4 poin persen).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan biaya teknis kedua intervensi setara.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan logistik dengan keputusan manajemen risiko Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih intervensi hanya berdasarkan besaran beta mentah tanpa memperhatikan satuan skala variabel.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks perbandingan profil lengkap dengan RD dan RR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel pembandingan risiko siap baca untuk tim nonteknis.</p>
  <h4>Poin bahasan</h4><p>Kolom: Profil | eta | p_hat | RD vs Dasar | RR vs Dasar | OR vs Dasar (Agresti, 2013, Ch. 2.2 & 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Basis pembanding selalu dinyatakan eksplisit (baris pertama = profil dasar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh angka pada baris dasar bertanda 0 (RD) atau 1,00 (RR dan OR).</p>
  <h4>Contoh &amp; latihan</h4><p>Baris dasar (T=20, V=0): p=0,076 | RD=0,000 | RR=1,00 | OR=1,00. Latihan: Mengapa RD sangat disukai manajemen operasional? Kunci: langsung menyatakan berapa kasus tambahan per 100 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan laporan statistik penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan perbandingan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengubah profil acuan di tengah tabel tanpa keterangan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan peluang rata-rata pada skenario campuran (bobot populasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir ekspektasi jumlah kejadian pada armada campuran 100 mesin.</p>
  <h4>Poin bahasan</h4><p>Aturan ekspektasi total: E[Y_tot] = sum n_j p_hat_j untuk beberapa subkelompok profil (Agresti, 2013, Ch. 2.2 & 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>E[kejadian] = sum_{j} n_j p_hat_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan jumlah unit tiap kategori dengan p_hat_j, lalu jumlahkan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Armada 100 mesin terdiri dari 70 unit (T=20, V=0; p=0,0759) dan 30 unit (T=40, V=1; p=0,3543). Ekspektasi gagal = 70*0,0759 + 30*0,3543 = 5,31 + 10,63 = 15,94 ≈ 16 unit. Latihan: Hitung proporsi gagal total armada. Kunci: 15,9%.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan kegagalan antar mesin saling bebas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat nilai harapan Bernoulli Bab 1A pada skala armada.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan p_0 dan p_1 tanpa bobot (50/50) padahal komposisinya 70/30.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa batas ekstrem penaksiran peluang total armada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi hasil bobot populasi agar berada di antara p_min dan p_max.</p>
  <h4>Poin bahasan</h4><p>Batas logis: n * min(p_j) ≤ E[Y_tot] ≤ n * max(p_j) (Agresti, 2013, Ch. 2.2 & 5.1).</p>
  <h4>Definisi &amp; notasi</h4><p>min(p_j) ≤ p_armada ≤ max(p_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah rata-rata berbobot lebih dekat ke kategori dengan jumlah unit paling besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 15,9% berada di antara 7,6% dan 35,4% serta lebih dekat ke 7,6% karena proporsi 70% (masuk akal). Latihan: Jika ada 50 unit p=0,10 dan 50 unit p=0,30, berapa E[Y_tot]? Kunci: 20 unit (20,0%).</p>
  <h4>Batas Cakupan</h4><p>Cek batas numerik sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 menuju templat tabel Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kembali dengan total armada n saat melaporkan persentase.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Tabel koefisien dan rasio odds</h2></summary>
<p><strong>Catatan:</strong> Bab ini menstandardisasi struktur tabel keluaran akhir regresi logistik agar lengkap, rapi, dan siap audit.</p>
  <details>
  <summary><h3>A. Kolom peubah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan penamaan variabel, satuan, dan kategori acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kolom nama peubah yang bebas ambiguitas bagi pembaca.</p>
  <h4>Poin bahasan</h4><p>Aturan: cantumkan nama deskriptif, satuan untuk variabel kontinu, serta kategori acuan (Ref) untuk variabel kategorik (Agresti, 2018, Ch. 4.4–4.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Format: Nama Peubah (satuan) atau Kategori vs Acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis baris khusus intersep (Konstanta) secara terpisah dan beri tanda acuan OR = 1,00 untuk kategori pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baik: 'Suhu di atas 60 C (per 1 C)', 'Getaran tinggi (Ref: normal)'. Latihan: Mengapa menulis hanya 'T' dan 'V' kurang layak? Kunci: pembaca tidak tahu satuan suhu maupun kode 0/1 getaran.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur tata bahasa label tabel.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan dokumentasi Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan kategori acuan (reference group) untuk variabel kategorik.</p>
  </details>
  <details>
  <summary><h3>B. Kolom koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kolom numerik inti: beta, SE, Wald z, p-value, OR, dan SK 95% OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan presisi angka yang konsisten antar baris dalam satu tabel.</p>
  <h4>Poin bahasan</h4><p>Keseragaman desimal: beta dan SE (3 desimal), z (2 desimal), p-value (3-4 desimal), OR dan SK 95% (2-3 desimal) (Agresti, 2018, Ch. 4.4–4.5).</p>
  <h4>Definisi &amp; notasi</h4><p>OR = exp(beta); SK = [exp(beta - 1,96 SE), exp(beta + 1,96 SE)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan catatan kaki tabel yang menyebut ukuran sampel n, jumlah kejadian n_1, Deviance, dan AIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan kaki wajib: 'n = 150 (n_1 = 28 gagal), D_M = 112,4, G = 24,6 (p kurang dari 0,001), AIC = 118,4, R^2_MF = 0,18.' Latihan: Sebutkan 1 informasi yang perlu ditambahkan bila memakai Poisson. Kunci: nilai indeks dispersi phi_hat.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci tata letak visual CSS/LaTeX.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6E dan Bab 7A ke satu tampilan.</p>
  <h4>Kesalahan umum</h4><p>Mencampur presisi desimal acak (misal 0,8 di baris satu dan 0,05214 di baris dua).</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh tabel lengkap hasil model kegagalan mesin siap salin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi seluruh baris tabel dari koefisien yang sudah diverifikasi secara numerik.</p>
  <h4>Poin bahasan</h4><p>Baris lengkap: Konstanta (-3,500), Suhu T (0,050; SE 0,018), Getaran V (0,900; SE 0,380) (Agresti, 2018, Ch. 4.4–4.5).</p>
  <h4>Definisi &amp; notasi</h4><p>T: z = 2,78, OR = 1,051; V: z = 2,37, OR = 2,460.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dan isi setiap sel satu per satu, lalu jalankan cek balik eksponensial dan Wald.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu T (per 1 C): beta = 0,050, SE = 0,018, z = 2,78, p = 0,0055, OR = 1,051, SK 95% = [1,015; 1,089]. Getaran V (Ref: normal): beta = 0,900, SE = 0,380, z = 2,37, p = 0,0179, OR = 2,460, SK 95% = [1,168; 5,180]. Latihan: Hitung OR untuk kenaikan 10 C dari baris Suhu T. Kunci: 1,0513^10 = 1,649.</p>
  <h4>Batas Cakupan</h4><p>Angka di atas dipakai sebagai kasus ilustrasi standar buku.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan sebagai tabel utama pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan nilai OR pada baris konstanta sebagai rasio efek padahal konstanta adalah odds dasar saat semua x = 0.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit aritmetika baris demi baris terhadap tabel Subbab 17C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan salin antar kolom pada tabel koefisien.</p>
  <h4>Poin bahasan</h4><p>Cek silang: z == beta/SE, OR == exp(beta), SK_bawah kurang dari OR kurang dari SK_atas, dan p kurang dari 0,05 ⇔ |z| lebih dari 1,96 ⇔ SK tidak memuat 1,00 (Agresti, 2018, Ch. 4.4–4.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi 4 arah: z, p-value, SK 95% beta, dan SK 95% OR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil kalkulator/skrip dan verifikasi setiap baris sebelum naskah dicetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek baris V: 0,900/0,380 = 2,368 ≈ 2,37; p = 0,0179 kurang dari 0,05; SK OR = [1,168; 5,180] tidak memuat 1,00 (4 arah cocok). Latihan: Jika suatu baris punya p = 0,08 namun SK 95% OR = [1,05; 2,10], apa artinya? Kunci: pasti ada salah hitung atau salah salin.</p>
  <h4>Batas Cakupan</h4><p>Cek internal tabel tanpa melihat data mentah.</p>
  <h4>Keterkaitan</h4><p>Melindungi kualitas pelaporan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tabel dari keluaran perangkat lunak berbeda sehingga nilai p dan SK tidak sinkron.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kelengkapan konteks pelaporan tabel sebelum diserahkan ke pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi catatan kaki, kode Y=1, satuan, dan status audit asumsi.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa: judul informatif, definisi Y=1, kategori acuan, metrik fit global (G, AIC, R^2_MF), dan keterangan batas ekstrapolasi (Agresti, 2018, Ch. 4.4–4.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan 5 komponen dokumentasi tabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembaca dapat merekonstruksi persamaan logit hanya dari tabel tanpa membuka teks lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari tabel Subbab 17C, pembaca langsung dapat menulis logit(p) = -3,500 + 0,050 T + 0,900 V. Latihan: Mengapa kode Y=1 wajib tertulis di judul atau catatan kaki? Kunci: agar pembaca tahu tabel memprediksi gagal mesin, bukan mesin normal.</p>
  <h4>Batas Cakupan</h4><p>Checklist penyajian akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus pamungkas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan tabel koefisien tanpa menyebut kode Y=1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus model kejadian gagal mesin</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh siklus analisis regresi logistik dari pembacaan data hingga laporan keputusan pemeliharaan mesin.</p>
  <details>
  <summary><h3>A. Membaca data kegagalan mesin</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dataset operasional 150 mesin beserta sebaran suhu dan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pertanyaan bisnis, definisi kejadian gagal, dan pemeriksaan EPV awal.</p>
  <h4>Poin bahasan</h4><p>Populasi n = 150 mesin, n_1 = 28 gagal (18,7%), n_0 = 122 normal; prediktor T = suhu di atas 60 C (0 sampai 45 C) dan V = status getaran tinggi (0 normal, 1 tinggi); EPV = 28/2 = 14 (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>p_bar = 28/150 = 0,1867; EPV = 14 (≥ 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ringkasan deskriptif, cek data hilang, dan pastikan tidak ada sel nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Odds gagal dasar = 28/122 = 0,2295 (logit = -1,4718). Latihan: Mengapa jumlah prediktor sebaiknya dibatasi maksimal 2 pada dataset ini? Kunci: agar EPV tetap ≥ 10 (dengan 3 prediktor EPV turun menjadi 9,3).</p>
  <h4>Batas Cakupan</h4><p>Hanya satu siklus inspeksi potong-lintang; kegagalan berbasis waktu survival berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 1B, Bab 1F, dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan banyak sensor berkorelasi tinggi pada data n_1 = 28 sehingga model overfitting.</p>
  </details>
  <details>
  <summary><h3>B. Menganalisis model kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan evaluasi statistik lengkap terhadap model dua prediktor kegagalan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa signifikansi global, uji Wald tiap variabel, VIF, dan kelayakan Deviance.</p>
  <h4>Poin bahasan</h4><p>Integrasi metrik: G = 24,6 (df=2, p kurang dari 0,001), AIC = 118,4, R^2_MF = 0,18, VIF(T,V) = 1,15, serta uji Wald Bab 17C (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>logit(p) = -3,500 + 0,050 T + 0,900 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit berurutan: (1) uji global G; (2) VIF; (3) Wald tiap prediktor; (4) cek sisaan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua prediktor bermakna pada alpha = 5% (p_T = 0,0055; p_V = 0,0179) dengan kolinearitas sangat rendah (VIF = 1,15). Latihan: Jika model tanpa V memberi AIC = 122,1, berapa Delta AIC setelah menambah V? Kunci: 118,4 - 122,1 = -3,7 (membaik jelas).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji kurva ROC multi-ambang penuh secara komputasional.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4, 6, 7, dan 12 dalam satu analisis utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji kolinearitas antara suhu dan getaran.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan laju kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan estimasi peluang gagal di empat kuadran kondisi operasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kombinasi suhu dan getaran paling kritis serta dampak pencegahan.</p>
  <h4>Poin bahasan</h4><p>Pemetaan 4 kuadran: (T=20, V=0), (T=20, V=1), (T=40, V=0), dan (T=40, V=1) beserta rekomendasi ambang inspeksi c = 0,15 (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang tindakan preventif: c = 0,15 (15%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_hat pada keempat kuadran, tandai kuadran dengan p_hat ≥ c untuk inspeksi prioritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kuadran 1 (T=20, V=0): 0,0759 (7,6%, aman). Kuadran 2 (T=20, V=1): 0,1680 (16,8%, inspeksi). Kuadran 3 (T=40, V=0): 0,1824 (18,2%, inspeksi). Kuadran 4 (T=40, V=1): 0,3543 (35,4%, kritis). Latihan: Jika ambang dinaikkan ke 0,25, kuadran mana saja yang diinspeksi? Kunci: hanya Kuadran 4.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi berlaku pada rentang T = 0 sampai 45 C.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8 dan Bab 16 ke kasus akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mesin pada Kuadran 1 (7,6%) mustahil rusak.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Merangkai temuan analisis ke dalam laporan eksekutif teknis satu halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil secara terstruktur bagi teknisi dan manajer pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Isi laporan: tujuan, ringkasan data (n=150, 28 gagal), tabel koefisien dan OR (Bab 17C), peta 4 kuadran risiko, dan batas penerapan (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga angka utama manajemen: OR_T = 1,051/C; OR_V = 2,46; p_kritis = 35,4%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahasa peluang dan poin persen (bukan istilah logit) pada bagian rekomendasi manajerial.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan eksekutif: mesin dengan suhu 100 C (T=40) dan getaran tinggi memiliki peluang gagal 35,4% (4,7 kali lipat dibanding kondisi dasar 7,6%) sehingga wajib mendapat jadwal pendinginan dan inspeksi getaran. Latihan: Mengapa angka 4,7 kali (RR) lebih aman dipakai daripada OR = 6,68 di laporan eksekutif? Kunci: menghindari salah paham OR sebagai risiko relatif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur komunikasi hasil teknis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh hasil Bab 18A-18C.</p>
  <h4>Kesalahan umum</h4><p>Memenuhi ringkasan eksekutif dengan simbol matriks dan istilah Deviance tanpa terjemahan operasional.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus blueprint dengan catatan arsip reprodusibilitas dan rujukan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan versi model, asumsi utama, dan pintu sambung ke buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Arsip: definisi kode Y/X, parameter model, nilai G/AIC/R^2_MF, batasan observasional, serta rujukan lanjutan ke Buku 30 (Metode Nonparametrik) dan Buku 31 (Resampling) (Hosmer, Lemeshow, & Sturdivant, 2013, Ch. 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Metadata arsip: n = 150, n_1 = 28, p = 3, c = 0,15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan spesifikasi model dan catatan audit agar model dapat diuji ulang pada data periode berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Arsip Buku 29 ditutup dengan cek lengkap: 18 bab, 96 subbab, seluruh contoh terhitung diverifikasi secara numerik, rujukan Agresti (2013; 2018). Latihan: Sebutkan topik Buku 30 sebagai kelanjutan rumpun 07. Kunci: Metode Nonparametrik (uji tanda, Wilcoxon, Mann-Whitney, Kruskal-Wallis).</p>
  <h4>Batas Cakupan</h4><p>Penutup buku; analisis deret waktu kegagalan dan pemodelan survival diserahkan ke cabang lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 29 dan mengaitkan ke Buku 30 pada Rumpun 07.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hasil akhir tanpa mencatat asumsi ambang c dan rentang valid data suhu.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Agresti, A. (2013). <em>Categorical Data Analysis</em> (3rd ed., Ch. 2, 4, 5, 6, 9, 10, 16). John Wiley &amp; Sons. ISBN 978-0-470-46363-5.</li>
<li>Hosmer, D. W., Lemeshow, S., &amp; Sturdivant, R. X. (2013). <em>Applied Logistic Regression</em> (3rd ed., Ch. 1, 2, 4, 5, 6). John Wiley &amp; Sons. ISBN 978-0-470-58247-3.</li>
<li>Agresti, A. (2018). <em>An Introduction to Categorical Data Analysis</em> (3rd ed., Ch. 2, 3, 4, 5). John Wiley &amp; Sons. ISBN 978-1-119-40526-9.</li>
</ul>
