<h1>Tabel Kontingensi dan Uji Khi-Kuadrat</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas tabel kontingensi dan uji khi-kuadrat untuk ketepatan sebaran, kebebasan dua peubah, keseragaman beberapa kelompok, ukuran asosiasi (RD, RR, OR, φ, Cramér's V, λ, γ), sisaan sel, syarat kecukupan Cochran (1954), koreksi Yates, uji eksak Fisher, data berpasangan McNemar, dan stratifikasi tiga arah (CMH/paradoks Simpson). Regresi respons biner dan model logistik menjadi milik Buku 29, dasar teori peluang diskret menjadi milik cabang Probabilitas, serta analisis data kuantitatif kontinu menjadi milik rumpun 05.</p>

<details>
<summary><h2>Bab 1: Gagasan dan Arsitektur Tabel Kontingensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi representasi data kategorik ke dalam tabel kontingensi dua arah, membedakan peubah nominal dan ordinal, serta memetakan skema pengambilan sampel yang menentukan validitas inferensi pada bab-bab berikutnya.</p>
  <details>
  <summary><h3>A. Peubah kategorik nominal dan ordinal disilang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur skala nominal dan ordinal saat menyilang dua peubah kategorik menjadi tabel kontingensi r × c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan dua peubah kategorik, menyusun sel persilangan r × c, dan menentukan apakah urutan kategori memengaruhi metode analisis.</p>
  <h4>Poin bahasan</h4><p>Definisi skala nominal dan ordinal; matriks frekuensi teramati; orientasi baris sebagai peubah penjelas dan kolom sebagai peubah respons; pelabelan kategori yang saling lepas dan lengkap [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah X memiliki r kategori dan peubah Y memiliki c kategori. Sel (i, j) mencatat hitungan n_{ij} dengan total sampel n = Σ_i Σ_j n_{ij}. Kategori wajib saling lepas (mutually exclusive) dan tuntas (exhaustive).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) tetapkan unit observasi independen; (2) periksa eksklusivitas dan ketuntasan kategori; (3) tempatkan peubah penjelas pada baris dan respons pada kolom; (4) verifikasi jumlah baris n_{i+}, jumlah kolom n_{+j}, serta total ganda n = Σ n_{i+} = Σ n_{+j}.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 2 × 2 Pelatihan (Ya/Tidak) terhadap Kelulusan (Lulus/Belum) dengan n = 100 menghasilkan n_{11} = 32, n_{12} = 8, n_{21} = 20, n_{22} = 40. Latihan: susun ulang data survei 150 responden menurut 3 tingkat pendidikan dan 3 moda transportasi serta verifikasi kedua jumlah marginal.</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi tabel dua arah. Tabel tiga arah dan kontrol perancu diserahkan ke Bab 17; pemodelan logistik biner menjadi milik Buku 29.</p>
  <h4>Keterkaitan</h4><p>Prasyarat dari cabang Statistika Deskriptif (rumpun 01) mengenai distribusi frekuensi tunggal; menjadi landasan seluruh Bab 2–19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kategori yang tumpang tindih atau respons ganda per individu dapat langsung dimasukkan ke satu sel tanpa penyesuaian dependensi.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi bersama, marginal, dan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan membedakan tiga jenis proporsi dasar pada tabel kontingensi dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung dan membedakan tiga jenis proporsi dasar pada tabel kontingensi dua arah.</p>
  <h4>Poin bahasan</h4><p>Menghitung distribusi bersama, distribusi marginal, serta distribusi bersyarat baris dan kolom lalu memilih jenis proporsi yang sesuai pertanyaan riset.</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi bersama p_{ij} = n_{ij}/n; proporsi marginal baris p_{i+} = n_{i+}/n dan kolom p_{+j} = n_{+j}/n; proporsi bersyarat p_{j|i} = n_{ij}/n_{i+} dan p_{i|j} = n_{ij}/n_{+j} [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus p_{j|i} = n_{ij}/n_{i+} saat membandingkan distribusi respons Y antar-kelompok X. Pastikan Σ_j p_{j|i} = 1 untuk setiap baris i, dan Σ_i Σ_j p_{ij} = 1 untuk seluruh tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Pelatihan vs Lulus (n = 100): proporsi bersama sel (1,1) adalah 32/100 = 0,32; proporsi marginal peserta pelatihan p_{1+} = 40/100 = 0,40; proporsi bersyarat lulus di antara peserta pelatihan p_{1|1} = 32/40 = 0,80 dibanding non-peserta 20/60 = 0,333. Latihan: hitung p_{i|j} untuk tabel yang sama dan jelaskan perbedaannya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup proporsi deskriptif sampel; interval kepercayaan bagi selisih proporsi dan rasio peluang dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mengikuti Subbab 1A; dipakai langsung oleh Bab 2 untuk membentuk frekuensi harapan dan oleh Bab 8 untuk risiko relatif serta rasio peluang.</p>
  <h4>Kesalahan umum</h4><p>Menukar p_{j|i} dengan p_{i|j} (kekeliruan transposisi bersyarat) saat melaporkan temuan survei kepada pengambil keputusan.</p>
  </details>
  <details>
  <summary><h3>C. Skema pengambilan sampel: multinomial, binomial independen, dan Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana desain pengambilan sampel menentukan distribusi peluang di balik sel-sel tabel kontingensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan bagaimana desain pengambilan sampel menentukan distribusi peluang di balik sel-sel tabel kontingensi.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi skema sampling Poisson, multinomial tunggal, atau product-multinomial (binomial independen) dari deskripsi studi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Poisson (total n acak); model multinomial tunggal (n tetap, marginal baris/kolom acak); model product-multinomial (jumlah baris n_{i+} tetap oleh desain) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi batasan desain: jika tidak ada total yang dikunci sebelum data dikumpulkan, gunakan Poisson; jika hanya n total yang dikunci, gunakan multinomial; jika ukuran sampel tiap kelompok baris ditetapkan di awal, gunakan product-multinomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Studi uji coba yang merekrut tepat 40 peserta pelatihan dan 60 non-peserta mengikuti skema product-multinomial (binomial independen). Latihan: tentukan skema sampling untuk audit klaim asuransi selama 30 hari penuh tanpa kuota jumlah klaim.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi desain sampling dasar; derivasi fungsi likelihood model log-linear diserahkan ke tingkat lanjutan di Buku 29/30.</p>
  <h4>Keterkaitan</h4><p>Berakar pada teori sebaran diskret cabang Probabilitas; menjadi dasar pembedaan uji kebebasan (Bab 3) dan uji keseragaman (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menginterpretasikan estimasi peluang baris sebagai probabilitas populasi pada studi kasus-kontrol yang mengunci jumlah kolom.</p>
  </details>
  <details>
  <summary><h3>D. Tabel silang sebagai ringkasan data mentah dan verifikasi keutuhan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data mikro per individu menjadi tabel agregat sekaligus memeriksa kehilangan data dan anomali pencatatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menerjemahkan data mikro per individu menjadi tabel agregat sekaligus memeriksa kehilangan data dan anomali pencatatan.</p>
  <h4>Poin bahasan</h4><p>Melakukan agregasi data mentah ke tabel kontingensi, mendeteksi nilai hilang atau kode salah, dan mendokumentasikan aturan rekode.</p>
  <h4>Definisi &amp; notasi</h4><p>Data tingkat individu (microdata), frekuensi teramati n_{ij}, nilai hilang (missing value), rekode kategori jarang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit data: (1) hitung total baris data mentah N_0; (2) periksa nilai kosong/tidak sah; (3) bentuk tabel silang hanya dari observasi lengkap atau tampilkan kolom hilang terpisah; (4) verifikasi n + n_hilang = N_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 105 formulir peserta pelatihan, 5 tidak mengisi status kelulusan sehingga tabel analisis utama berisi n = 100 dengan catatan 4,8% data hilang. Latihan: susun log rekode untuk menggabungkan dua kategori pendapatan berfrekuensi sangat kecil tanpa merusak makna substantif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas imputasi berganda (multiple imputation) atau model missing-not-at-random.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1A–1C dan menjadi prasyarat teknis sebelum komputasi frekuensi harapan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris data hilang secara diam-diam tanpa melaporkan jumlah dan potensi bias seleksi terhadap proporsi sel.</p>
  </details>
  <details>
  <summary><h3>E. Membaca pola awal dan menentukan pertanyaan inferensi</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca memilih antara uji ketepatan sebaran, uji kebebasan, atau uji keseragaman berdasarkan pertanyaan penelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memilih antara uji ketepatan sebaran, uji kebebasan, atau uji keseragaman berdasarkan pertanyaan penelitian.</p>
  <h4>Poin bahasan</h4><p>Memetakan pertanyaan analitis ke jenis uji khi-kuadrat yang tepat sebelum menghitung statistik uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ketepatan sebaran (goodness-of-fit, tabel 1 × k); uji kebebasan (independence, multinomial r × c); uji keseragaman (homogeneity, product-multinomial r × c) [S1] [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur seleksi: (1) satu peubah kategorik dibandingkan proporsi teoretis → uji ketepatan (Bab 6); (2) dua peubah kategorik dengan sampel acak tunggal → uji kebebasan (Bab 3); (3) beberapa populasi dibandingkan distribusi satu peubah → uji keseragaman (Bab 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Membandingkan sebaran warna kemasan dengan rasio 40%:30%:20%:10% memakai uji ketepatan; membandingkan tingkat kelulusan di 3 cabang memakai uji keseragaman. Latihan: klasifikasikan 4 skenario riset kesehatan dan pendidikan ke dalam tiga jenis uji tersebut.</p>
  <h4>Batas Cakupan</h4><p>Sebatas pemilihan keluarga uji khi-kuadrat satu dan dua arah; regresi kategorik berada di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi peta navigasi ke Bab 2–7.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan uji kebebasan pada data survei dua gelombang responden yang sama (seharusnya diuji dengan uji McNemar, Bab 12).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Frekuensi Teramati, Frekuensi Harapan, dan Konsep Kebebasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan konsep kebebasan statistik menjadi rumus frekuensi harapan sel serta memeriksa sifat penyimpangan mentah sebelum distandarkan menjadi statistik uji khi-kuadrat.</p>
  <details>
  <summary><h3>A. Definisi kebebasan statistik pada tabel dua arah</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hipotesis nol kebebasan dalam bahasa peluang bersama dan peluang bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyatakan hipotesis nol kebebasan dalam bahasa peluang bersama dan peluang bersyarat.</p>
  <h4>Poin bahasan</h4><p>Menuliskan bentuk formal H_0 kebebasan statistik beserta implikasinya pada kesamaan profil baris dan profil kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang sel sejati π_{ij}, peluang marginal π_{i+} dan π_{+j}; kebebasan statistik π_{ij} = π_{i+} π_{+j} untuk seluruh (i, j) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah H_0 kebebasan: π_{ij} = π_{i+} π_{+j} setara dengan π_{j|1} = π_{j|2} = … = π_{j|r} = π_{+j}. Hipotesis alternatif H_1 menyatakan sedikitnya satu pasangan (i, j) memenuhi π_{ij} ≠ π_{i+} π_{+j}.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 40% sampel ikut pelatihan (π_{1+} = 0,40) dan 52% sampel lulus (π_{+1} = 0,52), maka di bawah kebebasan π_{11} = 0,40 × 0,52 = 0,208. Latihan: tunjukkan secara aljabar bahwa kesamaan seluruh rasio odds sama dengan 1 ekuivalen dengan π_{ij} = π_{i+} π_{+j} pada tabel 2 × 2.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan rumusan teoretis populasi; estimasi sampel E_{ij} dibahas pada Subbab 2B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi kebebasan dari cabang Probabilitas ke parameter tabel Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira kebebasan berarti seluruh sel dalam tabel harus memiliki jumlah frekuensi yang sama rata.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan frekuensi harapan E_{ij} dari estimator kemungkinan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus frekuensi harapan sel sebagai estimasi kemungkinan maksimum (MLE) di bawah H_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan rumus frekuensi harapan sel sebagai estimasi kemungkinan maksimum (MLE) di bawah H_0.</p>
  <h4>Poin bahasan</h4><p>Menghitung frekuensi harapan E_{ij} untuk sembarang tabel r × c dan membuktikan sifat kekekalan jumlah marginalnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi teramati O_{ij} (atau n_{ij}); frekuensi harapan E_{ij} = n_{i+} n_{+j} / n; estimator marginal p_{i+} = n_{i+}/n dan p_{+j} = n_{+j}/n [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah H_0 dengan marginal tak diketahui, MLE dari π_{i+} dan π_{+j} adalah n_{i+}/n dan n_{+j}/n. Oleh karena itu E_{ij} = n · (n_{i+}/n) · (n_{+j}/n) = (n_{i+} × n_{+j}) / n. Identitas kekekalan: Σ_j E_{ij} = n_{i+} dan Σ_i E_{ij} = n_{+j}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel Pelatihan vs Lulus (r1=40, r2=60, c1=52, c2=48, n=100): E_{11} = 40×52/100 = 20,8; E_{12} = 19,2; E_{21} = 31,2; E_{22} = 28,8. Jumlah baris pertama 20,8 + 19,2 = 40 tepat sama dengan n_{1+}. Latihan: hitung E_{ij} untuk tabel 3 × 3 pendidikan vs transportasi (n = 200).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembulatan E_{ij} untuk pelaporan akhir; E_{ij} selalu dipertahankan dengan presisi desimal selama komputasi uji.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2A dan menjadi masukan langsung bagi statistik Pearson (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan E_{ij} ke bilangan bulat terdekat sebelum menghitung (O_{ij} − E_{ij})^2 / E_{ij}, sehingga menimbulkan galat pembulatan besar pada sampel kecil.</p>
  </details>
  <details>
  <summary><h3>C. Deviasi mentah (O_{ij} − E_{ij}) dan sifat jumlah nol</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis selisih frekuensi teramati dan harapan serta mengapa penjumlahan langsung selalu nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menganalisis selisih frekuensi teramati dan harapan serta mengapa penjumlahan langsung selalu nol.</p>
  <h4>Poin bahasan</h4><p>Menghitung matriks deviasi D_{ij} = O_{ij} − E_{ij}, memverifikasi jumlah nol setiap baris dan kolom, serta menafsirkan tanda positif/negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi sel mentah D_{ij} = O_{ij} − E_{ij}; kendala linear Σ_j D_{ij} = 0 dan Σ_i D_{ij} = 0 [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tabel 2 × 2, keempat sel memiliki besar deviasi absolut yang identik: |O_{11} − E_{11}| = |O_{12} − E_{12}| = |O_{21} − E_{21}| = |O_{22} − E_{22}|, dengan tanda saling meniadakan dalam setiap baris dan kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2 (O_{11} = 32, E_{11} = 20,8): D_{11} = +11,2; D_{12} = −11,2; D_{21} = −11,2; D_{22} = +11,2. Latihan: periksa apakah Σ_j D_{ij} = 0 untuk tabel 3 × 3 pada Subbab 2B.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada deviasi mentah sebelum pembobotan ragam; standarisasi sisaan dibahas menyeluruh di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan E_{ij} (Subbab 2B) dengan motivasi pengkuadratan dan pembobotan di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menilai besarnya hubungan semata-mata dari nilai mutlak O_{ij} − E_{ij} tanpa memperhitungkan ukuran E_{ij}.</p>
  </details>
  <details>
  <summary><h3>D. Peran ukuran sampel dan efek penyekalaan pada sel tabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penggandaan ukuran sampel memengaruhi deviasi mentah, frekuensi harapan, dan kekuatan uji statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menunjukkan bagaimana penggandaan ukuran sampel memengaruhi deviasi mentah, frekuensi harapan, dan kekuatan uji statistik.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan dampak penskalaan faktor k terhadap O_{ij}, E_{ij}, dan statistik uji khi-kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor skala sampel k; kekuatan uji (statistical power); perbedaan signifikansi statistik dan signifikansi praktis [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika seluruh sel dikalikan konstanta k &gt; 0 (proporsi tetap sama), maka O'_{ij} = k O_{ij}, E'_{ij} = k E_{ij}, deviasi menjadi k D_{ij}, dan statistik Pearson X^2 menjadi k · X^2. Akibatnya, sampel raksasa dapat menghasilkan nilai p sangat kecil untuk deviasi praktis yang sepele.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2, X^2 = 20,9402 untuk n = 100. Jika seluruh frekuensi digandakan 10 kali (n = 1.000) dengan proporsi identik, X^2 melonjak menjadi 209,402 sementara proporsi lulus tetap 80% vs 33,3%. Latihan: hitung nilai X^2 bila n = 25 dengan proporsi identik.</p>
  <h4>Batas Cakupan</h4><p>Menyoroti fenomena penskalaan; ukuran asosiasi yang bebas ukuran sampel (Cramér's V, odds ratio) dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi kritis sebelum interpretasi nilai p pada Bab 3 dan ukuran efek pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa statistik X^2 = 200 otomatis menunjukkan asosiasi lebih kuat daripada X^2 = 20 tanpa membandingkan n.</p>
  </details>
  <details>
  <summary><h3>E. Asumsi independensi observasi dalam pengisian sel</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa setiap unit observasi hanya boleh menyumbang tepat satu hitungan pada satu sel tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menegaskan bahwa setiap unit observasi hanya boleh menyumbang tepat satu hitungan pada satu sel tabel.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi pelanggaran independensi observasi (data berpasangan, pengukuran berulang, klaster) pada rancangan studi.</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi observasi; data terklaster; tabel kontingensi berpasangan; pseudo-replikasi [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa independensi: (1) apakah setiap baris data mentah berasal dari subjek unik? (2) apakah satu individu diukur sebelum dan sesudah perlakuan? (3) apakah terdapat pengelompokan klaster (keluarga/kelas/cabang)? Jika ya, uji Pearson standar tidak sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang analis mencatat 100 pasien yang diperiksa 2 kali lalu membentuk tabel 2 × 2 berisi 200 observasi; ini melanggar independensi dan menggembungkan n dua kali lipat. Latihan: identifikasi pelanggaran independensi pada 3 skenario riset survei dan usulkan alternatif analisis.</p>
  <h4>Batas Cakupan</h4><p>Detail uji alternatif untuk data berpasangan 2 × 2 dibahas di Bab 12 (uji McNemar).</p>
  <h4>Keterkaitan</h4><p>Prasyarat validitas seluruh uji asimptotik pada Bab 3, 6, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung frekuensi jawaban 'pilih semua yang berlaku' sebagai satu tabel kontingensi biasa sehingga total hitungan melebihi jumlah responden.</p>
  </details>
  <details>
  <summary><h3>F. Matriks frekuensi harapan dalam penyajian tabel analitis</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata letak tabel kerja yang memuat O_{ij}, E_{ij}, persentase baris, dan kontribusi sel secara rapi dan mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun tata letak tabel kerja yang memuat O_{ij}, E_{ij}, persentase baris, dan kontribusi sel secara rapi dan mudah diaudit.</p>
  <h4>Poin bahasan</h4><p>Merancang tabel ringkasan kerja yang transparan untuk verifikasi manual maupun pelaporan teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel sel berlapis (stacked cell table); format audit O_{ij}, E_{ij}, dan kontribusi (O_{ij} − E_{ij})^2/E_{ij} [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap sel disarankan memuat secara berurutan: hitungan teramati O_{ij}, frekuensi harapan E_{ij} (1–2 desimal), persentase bersyarat baris p_{j|i}, dan kontribusi sel terhadap X^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Menampilkan sel (1,1) contoh 2 × 2 sebagai: O = 32 | E = 20,8 | 80,0% baris | kontribusi = 6,0308. Latihan: lengkapi format sel berlapis untuk tabel 2 × 3 Jurusan vs Jenis Kelamin (Bab 15).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format tabel kerja; visualisasi grafik mosaik dan sisaan dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mempersiapkan transisi ke pengujian formal di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan persentase baris tanpa mencantumkan basis hitungan n_{i+}, sehingga menyembunyikan sel dengan ukuran sangat kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Uji Kebebasan Dua Peubah Kategorik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan prosedur lengkap uji hipotesis kebebasan dua peubah kategorik pada tabel r × c, mulai dari perumusan hipotesis, pemilihan taraf signifikansi, wilayah kritis, nilai p, hingga penarikan kesimpulan yang bertanggung jawab.</p>
  <details>
  <summary><h3>A. Merumuskan H_0 dan H_1 untuk uji kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pasangan hipotesis nol dan alternatif baik dalam notasi verbal maupun notasi parameter peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun pasangan hipotesis nol dan alternatif baik dalam notasi verbal maupun notasi parameter peluang.</p>
  <h4>Poin bahasan</h4><p>Menulis hipotesis uji kebebasan secara presisi tanpa klaim kausalitas prematur.</p>
  <h4>Definisi &amp; notasi</h4><p>H_0: π_{ij} = π_{i+} π_{+j} (dua peubah bebas/independen); H_1: terdapat setidaknya satu (i, j) dengan π_{ij} ≠ π_{i+} π_{+j} [S1] [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan hipotesis pada tingkat populasi, bukan sampel. Gunakan istilah 'berasosiasi' atau 'tidak bebas' pada H_1; hindari kata 'menyebabkan' kecuali desain eksperimen acak mendukung inferensi kausal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk studi Pelatihan vs Kelulusan: H_0 menyatakan status kelulusan tidak bergantung pada keikutsertaan pelatihan di populasi sasaran; H_1 menyatakan distribusi kelulusan berbeda antara peserta dan non-peserta pelatihan. Latihan: rumuskan H_0 dan H_1 dalam kata-kata dan simbol untuk tabel 3 × 3 pendidikan vs moda transportasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji satu sisi pada tabel r × c umum karena statistik Pearson selalu non-negatif dan menguji penyimpangan ke semua arah.</p>
  <h4>Keterkaitan</h4><p>Meneruskan definisi kebebasan (Bab 2) ke dalam kerangka uji hipotesis resmi.</p>
  <h4>Kesalahan umum</h4><p>Menulis hipotesis mengenai sampel ('frekuensi teramati sama dengan harapan') alih-alih parameter populasi.</p>
  </details>
  <details>
  <summary><h3>B. Penetapan taraf signifikansi α, wilayah kritis, dan sifat ekor kanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa uji kebebasan Pearson selalu menggunakan wilayah kritis ekor kanan distribusi khi-kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan mengapa uji kebebasan Pearson selalu menggunakan wilayah kritis ekor kanan distribusi khi-kuadrat.</p>
  <h4>Poin bahasan</h4><p>Menentukan nilai kritis χ^2_{α; df} dan daerah penolakan H_0 untuk taraf signifikansi α yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Taraf signifikansi α (galat tipe I); distribusi referensi χ^2_{df}; nilai kritis χ^2_{α; df} dengan P(χ^2_{df} ≥ χ^2_{α; df}) = α [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena X^2 = Σ (O_{ij} − E_{ij})^2 / E_{ij} ≥ 0, penyimpangan dari H_0 (baik positif maupun negatif) selalu memperbesar X^2. Oleh sebab itu, H_0 ditolak hanya jika X^2 ≥ χ^2_{α; df}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 2 × 2 (df = 1) dengan α = 0,05, nilai kritis χ^2_{0,05; 1} = 3,8415. Pada tabel 3 × 3 (df = 4) dengan α = 0,05, nilai kritis χ^2_{0,05; 4} = 9,4877. Latihan: tentukan nilai kritis untuk tabel 2 × 4 dan 4 × 5 pada α = 0,01.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan distribusi χ^2 asimptotik; kasus frekuensi kecil dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan aturan keputusan sebelum perhitungan nilai p pada Subbab 3C dan derajat kebebasan formal pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi α menjadi α/2 (uji dua ekor) pada statistik Pearson karena mengira tabel 2 × 2 memerlukan uji dua arah terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Nilai p asimptotik dan perbandingan kekuatan bukti</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan nilai p sebagai probabilitas ekor kanan dan membedakannya dari probabilitas H_0 benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan nilai p sebagai probabilitas ekor kanan dan membedakannya dari probabilitas H_0 benar.</p>
  <h4>Poin bahasan</h4><p>Menghitung atau membaca nilai p = P(χ^2_{df} ≥ X^2_{hitung}) dan melaporkan besaran bukti secara informatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai p (p-value) = 1 − F_{χ^2_{df}}(X^2_{hitung}); pelaporan numerik eksak vs ambang biner α [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alih-alih hanya menulis 'signifikan (p &lt; 0,05)', laporkan statistik uji, derajat kebebasan, dan nilai p (mis. X^2 = 20,94; df = 1; p &lt; 0,0001). Jika nilai p dekat α (mis. 0,04–0,06), periksa sensitivitas asumsi dan ukuran efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk contoh 2 × 2, X^2 = 20,9402 pada df = 1 menghasilkan nilai p ≈ 4,7 × 10^{−6}, bukti sangat kuat melawan kebebasan. Latihan: tafsirkan hasil X^2 = 3,1500 pada df = 2 (p ≈ 0,207) tanpa menyatakan bahwa H_0 'terbukti benar'.</p>
  <h4>Batas Cakupan</h4><p>Nilai p eksak berbasis sebaran hipergeometrik dibahas pada Bab 10 (uji eksak Fisher).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 3B; melandasi pelaporan hasil pada Bab 13 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan p = 0,001 sebagai 'peluang H_0 benar hanya 0,1%' atau '99,9% yakin terdapat hubungan kausal'.</p>
  </details>
  <details>
  <summary><h3>D. Alur lengkap lima langkah uji kebebasan pada tabel 2 × 2</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh komponen uji kebebasan dalam satu contoh kerja utuh 2 × 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menggabungkan seluruh komponen uji kebebasan dalam satu contoh kerja utuh 2 × 2.</p>
  <h4>Poin bahasan</h4><p>Mengeksekusi uji kebebasan dari data mentah hingga kesimpulan substantif dalam lima langkah terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur lima langkah: (1) hipotesis, (2) α &amp; df, (3) syarat frekuensi harapan, (4) statistik uji &amp; nilai p, (5) kesimpulan kontekstual [S1] [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi E_{min} ≥ 5 (kriteria Cochran) sebelum memakai distribusi χ^2_1. Hitung X^2 = Σ (O_{ij} − E_{ij})^2/E_{ij} atau rumus cepat 2 × 2: X^2 = n(ad − bc)^2 / [(a+b)(c+d)(a+c)(b+d)].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tabel Pelatihan vs Lulus (32, 8; 20, 40; n=100): (1) H_0: independen; (2) α = 0,05, df = 1, χ^2_{kritis} = 3,8415; (3) E_{min} = 19,2 ≥ 5; (4) X^2 = 100×(32×40−8×20)^2/(40×60×52×48) = 20,9402, p &lt; 0,0001; (5) tolak H_0, tingkat kelulusan peserta pelatihan (80,0%) jauh lebih tinggi daripada non-peserta (33,3%). Latihan: kerjakan ulang rumus cepat untuk tabel 30, 20; 10, 40.</p>
  <h4>Batas Cakupan</h4><p>Koreksi kontinuitas Yates dibahas khusus pada Bab 10 agar alur dasar tetap jernih.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1–2 ke dalam satu kasus penuh; diperluas ke tabel umum r × c di Subbab 3E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan tolak H_0 hanya dari angka X^2 tanpa menyebutkan arah perbedaan proporsi yang muncul.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan uji kebebasan ke tabel r × c dan tindak lanjut pasca-uji</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penolakan H_0 pada tabel lebih besar dari 2 × 2 belum menunjuk sel spesifik mana yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan mengapa penolakan H_0 pada tabel lebih besar dari 2 × 2 belum menunjuk sel spesifik mana yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Menjalankan uji kebebasan omnibus pada tabel r × c dan merencanakan diagnosis pasca-uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji omnibus; derajat kebebasan (r − 1)(c − 1); perlunya sisaan terstandar (Bab 9) dan pemartisian (Bab 4) [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tabel r × c (r &gt; 2 atau c &gt; 2), hasil signifikan hanya menyatakan tidak semua profil sama. Tindak lanjuti dengan memeriksa kontribusi sel, sisaan Pearson terstandar yang disesuaikan (Bab 9), serta ukuran efek Cramér's V (Bab 8).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 3 × 3 pendidikan vs moda transportasi (n = 200), X^2 = 60,2551 dengan df = 4 dan χ^2_{0,05; 4} = 9,4877 sehingga H_0 ditolak sangat kuat. Selanjutnya sel (3,3) perlu diperiksa untuk melihat pendorong utama asosiasi. Latihan: sebutkan mengapa kita perlu koreksi perbandingan berganda saat memeriksa 9 sel sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Rincian komputasi sisaan disesuaikan dan koreksi Bonferroni ditunda ke Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjembatani uji 2 × 2 (Subbab 3D) ke teori derajat kebebasan umum (Bab 4) dan analisis sisaan (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji pasangan 2 × 2 berulang kali tanpa mengendalikan inflasi galat tipe I keluarga (family-wise error rate).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Derajat Kebebasan dan Geometri Kendala Tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan asal-usul matematis derajat kebebasan (r − 1)(c − 1) yang diperkenalkan R. A. Fisher (1922) dan memperluasnya ke uji ketepatan sebaran serta pemartisian khi-kuadrat.</p>
  <details>
  <summary><h3>A. Argumen kendala marginal Fisher (1922)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan mengapa tabel r × c dengan jumlah marginal tetap hanya memiliki (r − 1)(c − 1) sel yang bebas bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan mengapa tabel r × c dengan jumlah marginal tetap hanya memiliki (r − 1)(c − 1) sel yang bebas bergerak.</p>
  <h4>Poin bahasan</h4><p>Membuktikan rumus df = (r − 1)(c − 1) menggunakan hitungan parameter bebas dan kendala linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Total sel rc; kendala baris r; kendala kolom c; satu kendala redundan (Σ n_{i+} = Σ n_{+j} = n); jumlah kendala independen = r + c − 1 [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>df = jumlah sel − jumlah kendala linear independen = rc − (r + c − 1) = rc − r − c + 1 = (r − 1)(c − 1). Secara ekuivalen, ini sama dengan selisih dimensi parameter model jenuh (rc − 1) dikurangi parameter marginal yang diestimasi [(r − 1) + (c − 1)].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 2 × 3 terdapat 6 sel. Begitu 1 × 2 = 2 sel terisi bersama total baris dan kolom, 4 sel sisanya terkunci secara unik. Latihan: buktikan bahwa rumus df = (r − 1)(c − 1) berlaku pula dengan menghitung selisih parameter model jenuh dan model kebebasan.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian geometri ruang vektor penuh (proyeksi ortogonal) diringkas pada level intuitif tanpa kalkulus matriks lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara rigor angka df yang digunakan sejak Bab 3, merujuk langsung pada koreksi historis Fisher (1922) atas Pearson (1900) [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan df = rc − 1 untuk tabel kontingensi dua arah karena mengira seluruh jumlah marginal diketahui sebelum sampel diambil.</p>
  </details>
  <details>
  <summary><h3>B. Derajat kebebasan pada uji ketepatan sebaran dan estimasi parameter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan df = k − 1 − m ketika m parameter distribusi diestimasi dari data sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan aturan df = k − 1 − m ketika m parameter distribusi diestimasi dari data sampel.</p>
  <h4>Poin bahasan</h4><p>Menentukan df yang tepat pada uji ketepatan sebaran dengan parameter diketahui penuh maupun diestimasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kelas/kategori k; jumlah parameter distribusi yang diestimasi dari data m; df = k − 1 − m [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika peluang π_1, …, π_k ditetapkan murni oleh teori (m = 0), maka df = k − 1. Jika m parameter (seperti λ pada Poisson atau μ, σ pada Normal) diestimasi dari sampel memakai MLE, kurangi df sebesar m.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji ketepatan 4 kategori warna (rasio 40:30:20:10) memakai df = 4 − 1 − 0 = 3. Uji kecocokan sebaran Poisson dengan 6 kelas dan λ̂ diestimasi dari data memakai df = 6 − 1 − 1 = 4. Latihan: tentukan df untuk uji kecocokan Normal dengan 8 kelas di mana μ̂ dan σ̂ keduanya diestimasi dari sampel.</p>
  <h4>Batas Cakupan</h4><p>Estimasi parameter harus berasal dari metode MLE yang efisien pada data terkumpul; estimasi naif dari data mentah menghasilkan batas sebaran berbeda.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib bagi Bab 6 (uji ketepatan sebaran).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi m saat menguji distribusi Poisson atau Binomial sehingga ambang kritis terlalu tinggi (uji menjadi konservatif).</p>
  </details>
  <details>
  <summary><h3>C. Derajat kebebasan pada uji keseragaman beberapa populasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa uji keseragaman r populasi pada c kategori juga memiliki df = (r − 1)(c − 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menunjukkan mengapa uji keseragaman r populasi pada c kategori juga memiliki df = (r − 1)(c − 1).</p>
  <h4>Poin bahasan</h4><p>Menurunkan df untuk desain product-multinomial melalui jumlah parameter bebas di bawah H_1 dan H_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Model product-multinomial; parameter bebas tiap baris (c − 1); parameter gabungan H_0 (c − 1) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah H_1, masing-masing dari r populasi memiliki (c − 1) proporsi bebas sehingga total parameter adalah r(c − 1). Di bawah H_0 keseragaman, hanya ada (c − 1) proporsi bersama. Selisihnya: df = r(c − 1) − (c − 1) = (r − 1)(c − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 3 cabang yang diukur status kelulusannya (Lulus/Belum), r = 3 dan c = 2 sehingga df = (3 − 1)(2 − 1) = 2. Latihan: hitung df untuk membandingkan distribusi 4 tingkat kepuasan pada 5 wilayah cabang.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk perbandingan satu peubah respons kategorik antar-beberapa kelompok independen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Fisher (Subbab 4A) dengan uji keseragaman pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung df sebagai r × (c − 1) karena mengabaikan pengurangan parameter bersama pada H_0.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan distribusi khi-kuadrat terhadap jumlah kuadrat normal baku</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bagaimana df memengaruhi bentuk, nilai harapan, ragam, dan kecondongan sebaran χ^2_{df}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan secara konseptual bagaimana df memengaruhi bentuk, nilai harapan, ragam, dan kecondongan sebaran χ^2_{df}.</p>
  <h4>Poin bahasan</h4><p>Menghitung rataan dan simpangan baku teoretis sebaran χ^2_{df} serta menilai apakah nilai X^2 hitung jauh melebihi nilai harapan acak.</p>
  <h4>Definisi &amp; notasi</h4><p>E(χ^2_{df}) = df; Var(χ^2_{df}) = 2·df; pendekatan normal saat df besar (df &gt; 30) [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Z_1, …, Z_ν independen N(0,1), maka Σ Z_i^2 ~ χ^2_ν. Gunakan aturan cepat: statistik X^2 dekat dengan df mengindikasikan konsistensi dengan H_0, sedangkan X^2 &gt;&gt; df menandakan penyimpangan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada df = 4, nilai harapan di bawah H_0 adalah 4 dan simpangan baku adalah √8 ≈ 2,83. Nilai X^2 = 60,2551 (Bab 3E) berjarak hampir 20 simpangan baku di atas nilai harapan! Latihan: hitung rasio X^2/df untuk 3 tabel dan tafsirkan besarnya bukti.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan nilai p eksak dari tabel atau perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi interpretasi statistik uji di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai X^2 = 12 selalu besar tanpa memeriksa apakah df = 1 atau df = 15.</p>
  </details>
  <details>
  <summary><h3>E. Pemartisian derajat kebebasan dan statistik G^2 aditif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tabel r × c menjadi sub-tabel 2 × 2 independen menggunakan prinsip aditivitas derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menguraikan tabel r × c menjadi sub-tabel 2 × 2 independen menggunakan prinsip aditivitas derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>Merancang skema partisi bertingkat agar jumlah derajat kebebasan seluruh sub-tabel tepat sama dengan (r − 1)(c − 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi kontingensi orthogonal; sifat aditivitas pasti pada statistik rasio kemungkinan G^2 (tidak pasti pada Pearson X^2) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan partisi Lancaster/Irwin: setiap langkah menggabungkan baris/kolom yang telah dibandingkan pada sub-tabel sebelumnya sehingga df sub-tabel berjumlah (r − 1)(c − 1). Untuk pemartisian eksak, gunakan statistik G^2 = 2 Σ O_{ij} ln(O_{ij}/E_{ij}).</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 2 × 3 (df = 2) dapat dipartisi menjadi: (1) kolom 1 vs kolom 2 (df = 1), lalu (2) gabungan kolom (1+2) vs kolom 3 (df = 1). Total df = 1 + 1 = 2 dan G^2_{total} = G^2_1 + G^2_2. Latihan: rancang satu skema partisi yang sah untuk tabel 2 × 4 (df = 3).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada prinsip partisi; contoh penuh dilakukan pada Bab 14 dan 16.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara analitis mengapa G^2 (Bab 5) sering melengkapi Pearson X^2 dalam analisis kontingensi modern.</p>
  <h4>Kesalahan umum</h4><p>Mempartisi tabel dengan cara tumpang tindih (misalnya membandingkan kol 1 vs 2, kol 1 vs 3, dan kol 2 vs 3) lalu mengharapkan jumlah statistiknya sama dengan total tabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Statistik Uji Khi-Kuadrat Pearson dan Rasio Kemungkinan G^2</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua statistik uji utama dalam analisis tabel kontingensi—Pearson X^2 (1900) dan rasio kemungkinan G^2—beserta rumus cepat, ketahanan komputasi, dan kesetaraan asimptotiknya.</p>
  <details>
  <summary><h3>A. Formulasi dan sifat statistik Pearson X^2</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk umum statistik Pearson X^2 dan memeriksa kontribusi setiap sel secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyajikan bentuk umum statistik Pearson X^2 dan memeriksa kontribusi setiap sel secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menghitung Pearson X^2 secara manual dan memverifikasi bahwa setiap suku bernilai non-negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>X^2 = Σ_{i=1}^r Σ_{j=1}^c (O_{ij} − E_{ij})^2 / E_{ij}; alternatif ekuivalen X^2 = (Σ O_{ij}^2 / E_{ij}) − n [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung terlebih dahulu E_{ij} tanpa pembulatan dini, lalu selisih kuadrat (O_{ij} − E_{ij})^2, bagi dengan E_{ij}, dan jumlahkan seluruh rc sel. Nilai X^2 = 0 hanya jika O_{ij} = E_{ij} di setiap sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 3 × 3 pendidikan vs transportasi (n = 200), penjumlahan 9 kontribusi sel menghasilkan X^2 = 60,2551 (df = 4). Latihan: verifikasi identitas X^2 = (Σ O_{ij}^2/E_{ij}) − n pada tabel 2 × 2 (32, 8; 20, 40).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah secara asimptotik bila ukuran sampel dan E_{ij} mencukupi (dibahas tuntas di Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menggunakan E_{ij} dari Bab 2 dan df dari Bab 4; dibandingkan langsung dengan G^2 pada Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus alternatif tanpa mengurangi n di akhir perhitungan sehingga menghasilkan X^2 yang terlalu besar sebesar 100 atau 200.</p>
  </details>
  <details>
  <summary><h3>B. Rumus cepat aljabar untuk tabel 2 × 2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk tertutup statistik X^2 khusus tabel 2 × 2 langsung dari empat hitungan sel a, b, c, d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan bentuk tertutup statistik X^2 khusus tabel 2 × 2 langsung dari empat hitungan sel a, b, c, d.</p>
  <h4>Poin bahasan</h4><p>Menghitung X^2 tabel 2 × 2 secara cepat dengan galat pembulatan minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi sel baris 1 (a, b) dan baris 2 (c, d); determinan (ad − bc); X^2 = n(ad − bc)^2 / [(a+b)(c+d)(a+c)(b+d)] [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan diagonal utama ad dan diagonal sekunder bc, ambil selisihnya, kuadratkan, kalikan total n, lalu bagi dengan hasil kali keempat jumlah marginal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (32, 8; 20, 40): ad − bc = 1280 − 160 = 1120; pembilang 100 × 1120^2 = 125.440.000; penyebut 40 × 60 × 52 × 48 = 5.990.400; X^2 = 20,9402. Latihan: gunakan rumus cepat untuk tabel (15, 25; 25, 15) dan cek dengan rumus umum.</p>
  <h4>Batas Cakupan</h4><p>Rumus cepat hanya berlaku untuk tabel 2 × 2 tanpa koreksi kontinuitas Yates (versi Yates di Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menyediakan jalan pintas komputasi untuk Subbab 3D dan Latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Salah meletakkan tanda perkalian marginal sehingga terjadi integer overflow atau membagi dua kali dengan n.</p>
  </details>
  <details>
  <summary><h3>C. Statistik rasio kemungkinan (likelihood ratio) G^2</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif modern berbasis kemungkinan maksimum (G^2 atau deviance) beserta keunggulannya untuk pemodelan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung statistik rasio kemungkinan G^2 berbasis kemungkinan maksimum serta menjelaskan keunggulannya untuk pemodelan lanjutan.</p>
  <h4>Poin bahasan</h4><p>Menghitung G^2 menggunakan logaritma natural dan membandingkannya dengan Pearson X^2.</p>
  <h4>Definisi &amp; notasi</h4><p>G^2 = 2 Σ_{i,j} O_{ij} ln(O_{ij} / E_{ij}); konvensi 0·ln(0) = 0; distribusi asimptotik χ^2_{df} di bawah H_0 [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sel dengan O_{ij} &gt; 0, hitung O_{ij} · ln(O_{ij}/E_{ij}), jumlahkan seluruh sel, lalu kalikan 2. Sel bernilai nol memberikan kontribusi tepat 0 pada G^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2 (32, 8; 20, 40): G^2 = 22,0555 dibanding X^2 = 20,9402 (selisih tipis, keduanya p &lt; 0,0001). Pada contoh 3 × 3 (n = 200): G^2 = 59,7472 dibanding X^2 = 60,2551. Latihan: hitung G^2 untuk tabel 3 × 2 cabang (45,15; 36,24; 39,21).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan G^2 terbatas sebagai uji alternatif dan alat partisi; kerangka GLM/regresi logistik dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat aditivitas pada Subbab 4E dengan praktik analisis data kategorik modern [S1].</p>
  <h4>Kesalahan umum</h4><p>Memakai logaritma basis 10 (log10) alih-alih logaritma natural (ln), sehingga nilai G^2 menjadi kurang dari separuh nilai seharusnya.</p>
  </details>
  <details>
  <summary><h3>D. Kesetaraan asimptotik dan perbandingan sensitivitas X^2 vs G^2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi saat Pearson X^2 dan G^2 konvergen serta kapan keduanya dapat berbeda jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan kondisi saat Pearson X^2 dan G^2 konvergen serta kapan keduanya dapat berbeda jauh.</p>
  <h4>Poin bahasan</h4><p>Mendiagnosis tabel di mana perbedaan besar antara X^2 dan G^2 menjadi tanda peringatan frekuensi sel kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi Taylor orde kedua G^2 ≈ X^2; aturan praktis divergensi X^2 vs G^2 untuk tabel jarang (sparse) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah H_0 dengan n besar dan E_{ij} memadai, X^2 dan G^2 memiliki sebaran asimptotik yang sama. Jika X^2 dan G^2 menghasilkan kesimpulan berlawanan atau selisih relatif &gt; 15–20%, curigai frekuensi harapan kecil dan beralihlah ke uji eksak atau simulasi Monte Carlo.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 3 × 3 (n = 200, seluruh E_{ij} ≥ 15), selisih |X^2 − G^2| hanya 0,5079 (&lt; 1%). Latihan: bangun satu tabel 2 × 3 dengan satu sel nol dan bandingkan nilai X^2 serta G^2.</p>
  <h4>Batas Cakupan</h4><p>Simulasi daya uji (power analysis) komparatif untuk distribusi alternatif spesifik di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan diagnosis ke Bab 10 (syarat kecukupan frekuensi harapan).</p>
  <h4>Kesalahan umum</h4><p>Memilih statistik mana saja antara X^2 atau G^2 yang kebetulan menghasilkan nilai p &lt; 0,05 (p-hacking).</p>
  </details>
  <details>
  <summary><h3>E. Kontrol numerik dan verifikasi silang perhitungan manual vs perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur pemeriksaan cepat untuk memastikan hasil komputasi tidak terganggu kesalahan input atau pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menetapkan prosedur pemeriksaan cepat untuk memastikan hasil komputasi tidak terganggu kesalahan input atau pembulatan.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi keluaran perangkat lunak statistik (R, Python scipy.stats, Excel) melalui pemeriksaan marginal, df, dan penjumlahan kontribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur verifikasi silang (cross-check): n, E_{ij}, df, X^2, G^2, dan nilai p [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan (1) total n dari keluaran dengan data mentah; (2) df keluaran = (r−1)(c−1); (3) koreksi Yates default (ingat beberapa paket mengaktifkannya otomatis untuk tabel 2 × 2, seperti R chisq.test).</p>
  <h4>Contoh &amp; latihan</h4><p>Di R dan Python scipy.stats.chi2_contingency, parameter correction=True secara default mengembalikan X^2_Yates = 19,1122 pada contoh 2 × 2, bukan X^2 Pearson = 20,9402. Latihan: catat perbedaan keluaran default kedua paket tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman mendalam; hanya mencantumkan parameter verifikasi penting.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan kesiapan praktis sebelum melangkah ke variasi uji pada Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil koreksi Yates sebagai statistik Pearson biasa karena tidak memeriksa parameter default fungsi statistik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Uji Ketepatan Sebaran (Goodness-of-Fit)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan uji khi-kuadrat satu arah untuk menilai apakah data kategorik atau data diskret sampel sesuai dengan suatu distribusi peluang teoretis tertentu.</p>
  <details>
  <summary><h3>A. Uji kesesuaian terhadap proporsi seragam dan proporsi teoretis</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan uji ketepatan sebaran satu peubah kategorik dengan k kelas terhadap vektor peluang π_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu merumuskan uji ketepatan sebaran satu peubah kategorik dengan k kelas terhadap vektor peluang π_0.</p>
  <h4>Poin bahasan</h4><p>Menghitung frekuensi harapan E_i = n π_{0i}, statistik X^2, dan nilai p pada df = k − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>H_0: π_1 = π_{01}, …, π_k = π_{0k} (dengan Σ π_{0i} = 1); E_i = n π_{0i}; X^2 = Σ (O_i − E_i)^2 / E_i [S1] [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh peluang teoretis π_{0i} &gt; 0 dan berjumlah tepat 1. Hitung E_i = n π_{0i}, periksa kecukupan E_i, lalu evaluasi X^2 terhadap χ^2_{k−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel n = 100 preferensi kemasan menunjukkan O = [42, 28, 18, 12] dibanding target teoretis π_0 = [0,40; 0,30; 0,20; 0,10]. Diperoleh E = [40, 30, 20, 10] dan X^2 = 0,1000 + 0,1333 + 0,2000 + 0,4000 = 0,8333 (df = 3; gagal tolak H_0). Latihan: uji kewajaran dadu dari 120 lemparan dengan O = [26, 17, 22, 14, 19, 22].</p>
  <h4>Batas Cakupan</h4><p>Uji ketepatan hanya menilai kesesuaian proporsi global, bukan apakah data dikumpulkan secara acak berurutan (run test).</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep df = k − 1 dari Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio populasi yang tidak berjumlah 100% atau melupakan pembobotan ukuran sampel n saat membentuk E_i.</p>
  </details>
  <details>
  <summary><h3>B. Uji ketepatan sebaran pada rasio genetik dan distribusi diskret klasik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji ketepatan sebaran pada hukum proporsi klasik seperti rasio Mendel dan sebaran Binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menerapkan uji ketepatan sebaran pada hukum proporsi klasik seperti rasio Mendel dan sebaran Binomial.</p>
  <h4>Poin bahasan</h4><p>Mengonversi rasio teoretis (mis. 9:3:3:1) menjadi vektor peluang lalu menjalankan uji kecocokan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi rasio a_1:…:a_k menjadi π_{0i} = a_i / Σ a_j; distribusi Binomial B(m, p) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan rasio S = Σ a_j; (2) bentuk π_{0i} = a_i / S; (3) jika parameter p diestimasi dari sampel, kurangi df sebesar 1 sesuai aturan Subbab 4B.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persilangan dihibrid dengan rasio 9:3:3:1 (S = 16), vektor peluang adalah [9/16, 3/16, 3/16, 1/16]. Dari n = 320 pengamatan, E = [180, 60, 60, 20]. Latihan: uji apakah jumlah cacat per paket (0, 1, 2, ≥3) mengikuti distribusi Binomial dengan p diketahui 0,2.</p>
  <h4>Batas Cakupan</h4><p>Untuk data kontinu yang tidak dikelompokkan, uji Kolmogorov–Smirnov atau Anderson–Darling (rumpun nonparametrik) lebih efisien.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 6A ke pemodelan distribusi teoritis lintas disiplin.</p>
  <h4>Kesalahan umum</h4><p>Tidak menggabungkan kelas ekor pada Binomial/Poisson yang memiliki frekuensi harapan &lt; 1 sebelum menghitung X^2.</p>
  </details>
  <details>
  <summary><h3>C. Uji ketepatan sebaran Poisson dengan estimasi parameter</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penyesuaian derajat kebebasan dan penggabungan kelas ekor saat menguji data cacahan terhadap sebaran Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menunjukkan penyesuaian derajat kebebasan dan penggabungan kelas ekor saat menguji data cacahan terhadap sebaran Poisson.</p>
  <h4>Poin bahasan</h4><p>Mengestimasi λ̂ dari rataan sampel, menghitung E_i, menggabungkan kelas ekor kecil, dan menentukan df akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>P(X = x) = e^{−λ} λ^x / x!; estimator λ̂ = x̄; df = k_{akhir} − 1 − 1 = k_{akhir} − 2 [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung λ̂ = Σ (x_i O_i) / n. Bentuk probabilitas kelas x = 0, 1, …, c−1 dan gabungkan ekor atas P(X ≥ c) = 1 − Σ_{x&lt;c} P(X=x). Jika ada kelas dengan E_i &lt; 1–5, gabungkan kelas berdekatan sebelum menghitung X^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Data jumlah kedatangan pelanggan per 10 menit selama 100 interval dengan λ̂ = 2,1 menghasilkan penggabungan ekor '≥ 5' agar seluruh E_i ≥ 5. Dengan 6 kelas akhir, df = 6 − 1 − 1 = 4. Latihan: jelaskan mengapa estimasi λ̂ dari rataan sampel terkelompok dapat sedikit berbeda dari rataan data mentah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji overdispersi regresi Poisson (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung aturan df = k − 1 − m dari Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Tetap menggunakan df = k − 1 setelah mengestimasi λ̂ dari data, yang membuat nilai p tampak lebih besar dari sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pengelompokan data kontinu dan risiko pilihan batas kelas</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aturan praktis pembentukan kelas (binning) ketika uji khi-kuadrat dipakai untuk data kontinu seperti Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menguraikan aturan praktis pembentukan kelas (binning) ketika uji khi-kuadrat dipakai untuk data kontinu seperti Normal.</p>
  <h4>Poin bahasan</h4><p>Menyusun kelas berpeluang sama (equiprobable bins) agar frekuensi harapan seimbang dan mengurangi arbitraritas batas kelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode kelas kuantil/equiprobable; pengurangan df = k − 1 − m [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila menguji kenormalan dengan m = 2 parameter (μ, σ), pilih k kelas sehingga setiap E_i = n/k ≥ 5. Batas kelas ditentukan dari kuantil normal baku z_{j/k}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 120 dan k = 12 kelas equiprobable, setiap kelas memiliki E_i = 10 ≥ 5 dan df = 12 − 1 − 2 = 9. Latihan: bandingkan jumlah df jika kelas dipilih dengan lebar sama tetapi 2 kelas ekor harus digabung.</p>
  <h4>Batas Cakupan</h4><p>Catat bahwa uji khi-kuadrat memiliki daya uji lebih rendah daripada Shapiro–Wilk untuk kenormalan; selalu sebutkan alternatifnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas teknis penggunaan uji khi-kuadrat untuk data kontinu sebelum dikembalikan ke rumpun 05/nonparametrik.</p>
  <h4>Kesalahan umum</h4><p>Mengubah-ubah lebar dan jumlah batas kelas setelah melihat nilai p agar lolos atau gagal uji kenormalan.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis penyebab ketidaksesuaian melalui kontribusi kelas</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kelas mana yang paling menyumbang penyimpangan setelah uji ketepatan menolak H_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan kelas mana yang paling menyumbang penyimpangan setelah uji ketepatan menolak H_0.</p>
  <h4>Poin bahasan</h4><p>Menghitung sisaan terstandar satu arah z_i = (O_i − E_i) / √(E_i (1 − π_{0i})) untuk melokalisasi anomali.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisaan terstandar uji ketepatan z_i = (O_i − E_i) / √(E_i (1 − π_{0i})); kontribusi kuadrat (O_i − E_i)^2 / E_i [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan penyebut √(E_i (1 − π_{0i})) berbeda dari √E_i karena variasi binomial tiap kelas. Kelas dengan |z_i| &gt; 2 (atau ambang Bonferroni) menandakan penyimpangan menonjol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh kemasan (O = 42, E = 40, π_0 = 0,40), z_1 = 2 / √(40×0,60) = +0,408, jauh di bawah batas kritis. Latihan: hitung z_i untuk seluruh 6 sisi dadu pada latihan Subbab 6A.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan dasar intuisi sisaan satu arah sebelum perluasan dua arah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan latihan penuh Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyebutkan 'data tidak sesuai distribusi' tanpa menunjukkan kelas mana yang kelebihan atau kekurangan frekuensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Uji Keseragaman (Homogeneity) Beberapa Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan uji keseragaman dari uji kebebasan melalui desain pengambilan sampel product-multinomial, serta membahas perbandingan proporsi pada r ≥ 2 kelompok independen.</p>
  <details>
  <summary><h3>A. Perbedaan konseptual uji kebebasan dan uji keseragaman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesamaan rumus hitung sekaligus perbedaan fundamental desain sampel dan hipotesis antara kedua uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan kesamaan rumus hitung sekaligus perbedaan fundamental desain sampel dan hipotesis antara kedua uji.</p>
  <h4>Poin bahasan</h4><p>Membedakan hipotesis kesamaan distribusi bersyarat (homogeneity) dari ketidaktergantungan dua peubah (independence).</p>
  <h4>Definisi &amp; notasi</h4><p>H_0 keseragaman: π_{1|1} = π_{1|2} = … = π_{1|r}, …, π_{c|1} = … = π_{c|r}; skema product-multinomial [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara komputasi, kedua uji menggunakan E_{ij} = n_{i+}n_{+j}/n, X^2 = Σ (O_{ij}−E_{ij})^2/E_{ij}, dan df = (r−1)(c−1). Yang membedakan adalah rancangan data (jumlah baris tetap vs total n tetap) serta rumusan kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Survei terhadap tepat 60 responden di masing-masing dari 3 cabang bank (Cabang A, B, C) menguji keseragaman distribusi kepuasan (Puas/Tidak Puas). Latihan: ubah desain tersebut menjadi skema uji kebebasan dan jelaskan perubahan interpretasi peluang marginalnya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kelompok independen; sampel berpasangan dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Subbab 1C dan 4C dengan pelaksanaan uji formal.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'cabang dan kepuasan tidak independen' padahal ukuran tiap cabang dikunci secara artifisial oleh peneliti.</p>
  </details>
  <details>
  <summary><h3>B. Uji keseragaman dua proporsi dan kesetaraan dengan uji z</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa uji khi-kuadrat 2 × 2 untuk keseragaman dua kelompok independen identik dengan uji z gabungan dua ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan bahwa uji khi-kuadrat 2 × 2 untuk keseragaman dua kelompok independen identik dengan uji z gabungan dua ekor.</p>
  <h4>Poin bahasan</h4><p>Mengonversi statistik z dua proporsi menjadi X^2 melalui hubungan X^2 = z^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi gabungan p̂ = (n_{11}+n_{21})/n; z = (p̂_1 − p̂_2) / √[p̂(1−p̂)(1/n_1 + 1/n_2)]; X^2 = z^2 [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila H_1 berarah satu sisi (mis. p_1 &gt; p_2), gunakan uji z karena statistik X^2 tidak membedakan tanda selisih. Untuk H_1 dua sisi, nilai p dari uji z dan uji X^2 tanpa koreksi persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2 (32/40 = 0,80 vs 20/60 = 0,333; p̂ = 0,52), z = (0,80−0,333)/√(0,52×0,48×(1/40+1/60)) = 4,5760, dan z^2 = 20,9402 = X^2 tepat sama! Latihan: periksa apakah hubungan ini tetap berlaku bila koreksi Yates digunakan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku eksak untuk tabel 2 × 2 tanpa koreksi kontinuitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan materi uji dua proporsi dari rumpun 04 (Uji Hipotesis) ke tabel kontingensi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai p dari keluaran khi-kuadrat untuk klaim hipotesis satu arah tanpa membagi dua dan memeriksa arah selisih.</p>
  </details>
  <details>
  <summary><h3>C. Uji keseragaman r kelompok dengan k kategori respons</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji keseragaman umum pada desain beberapa cabang/kelompok perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjalankan uji keseragaman umum pada desain beberapa cabang/kelompok perlakuan.</p>
  <h4>Poin bahasan</h4><p>Menghitung tabel E_{ij}, X^2, df = (r−1)(c−1), dan membandingkan proporsi antar-kelompok secara terstruktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel r × c dengan n_{1+}, …, n_{r+} tetap; df = (r − 1)(c − 1) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proporsi baris p_{j|i} untuk setiap kelompok, verifikasi E_{ij} ≥ 5, hitung X^2 = Σ (O_{ij}−E_{ij})^2/E_{ij}, dan evaluasi terhadap χ^2_{(r−1)(c−1)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga cabang (n = 60 per cabang) mencatat Lulus/Belum: Cabang A (45, 15; 75%), Cabang B (36, 24; 60%), Cabang C (39, 21; 65%). Jumlah kolom [120, 60], E_i = [40, 20] untuk tiap cabang. X^2 = 3,1500 pada df = 2 (χ^2_{0,05; 2} = 5,9915; gagal tolak H_0). Latihan: hitung ulang bila Cabang B berubah menjadi (24, 36).</p>
  <h4>Batas Cakupan</h4><p>Uji keseragaman omnibus tidak mengurutkan peringkat kelompok secara langsung.</p>
  <h4>Keterkaitan</h4><p>Diperluas dengan perbandingan pasangan pasca-uji pada Subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan 'gagal tolak H_0' sebagai bukti bahwa tingkat kelulusan ketiga cabang pasti sama persis di populasi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan pasangan antar-kelompok dengan koreksi Bonferroni</h3></summary>
  <p><strong>Catatan:</strong> Mencegah inflasi galat tipe I ketika melakukan uji 2 × 2 berpasangan pasca-penolakan H_0 pada r &gt; 2 kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mencegah inflasi galat tipe I ketika melakukan uji 2 × 2 berpasangan pasca-penolakan H_0 pada r &gt; 2 kelompok.</p>
  <h4>Poin bahasan</h4><p>Menentukan taraf signifikansi terkoreksi α* = α / m untuk m perbandingan pasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak pasangan m = r(r−1)/2; koreksi Bonferroni α* = α / m atau p_{adj} = min(1, m · p) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan hanya setelah uji omnibus r × c menolak H_0. Untuk setiap pasangan kelompok, lakukan uji 2 × 2 lalu bandingkan p-value dengan α* = α/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika membandingkan 4 kelompok perlakuan, m = 4×3/2 = 6 pasangan. Pada α = 0,05 keluarga, ambang tiap pasangan adalah α* = 0,05/6 = 0,0083. Latihan: hitung α* bila kita membandingkan seluruh kelompok perlakuan terhadap 1 kelompok kontrol saja (m = r − 1).</p>
  <h4>Batas Cakupan</h4><p>Bonferroni bersifat konservatif; Holm–Bonferroni memberikan daya uji sedikit lebih tinggi dengan pengendalian galat tipe I yang sama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7C dan berpasangan dengan analisis sisaan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan 6 uji pasangan dengan α = 0,05 tanpa koreksi sehingga peluang minimal satu positif palsu membengkak menjadi sekitar 26,5%.</p>
  </details>
  <details>
  <summary><h3>E. Desain tak seimbang dan dampaknya terhadap daya uji</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akibat ukuran sampel kelompok yang sangat tidak merata terhadap frekuensi harapan minimum dan kekuatan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan akibat ukuran sampel kelompok yang sangat tidak merata terhadap frekuensi harapan minimum dan kekuatan uji.</p>
  <h4>Poin bahasan</h4><p>Mendiagnosis ketidakseimbangan alokasi sampel antar-kelompok sebelum mengumpulkan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasi seimbang vs tak seimbang; E_{min} pada kelompok kecil; daya uji (power) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ukuran sampel total n yang tetap, alokasi seimbang (n_1 ≈ n_2 ≈ … ≈ n_r) memaksimalkan E_{min} dan daya uji. Jika satu kelompok jauh lebih kecil (mis. 10% total), E_{ij} pada baris itu cepat jatuh di bawah 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kelompok dengan n = 100 terbagi 50:50 memberikan ketepatan jauh lebih tinggi daripada 90:10 untuk mendeteksi selisih proporsi 0,20. Latihan: periksa E_{min} apabila kolom kategori minoritas hanya 8% dan ukuran kelompok terkecil 15 orang.</p>
  <h4>Batas Cakupan</h4><p>Formula ukuran sampel eksak berbasis kurva daya chi-square non-sentral dibahas pada Buku 27/modul desain eksperimen.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 7 ke syarat kecukupan sel Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua cabang yang sangat berbeda karakteristiknya hanya untuk memenuhi ukuran sampel minimum.</p>
  </details>
  <details>
  <summary><h3>F. Menguji keseragaman ketika terdapat kategori ordinal (uji tren)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterbatasan uji omnibus yang mengabaikan urutan dan memperkenalkan sekilas uji tren proporsi Cochran–Armitage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menunjukkan keterbatasan uji omnibus yang mengabaikan urutan dan memperkenalkan sekilas uji tren proporsi Cochran–Armitage.</p>
  <h4>Poin bahasan</h4><p>Mengenali situasi di mana pemanfaatan urutan dosis/tingkat dapat meningkatkan daya uji secara tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor ordinal x_1 &lt; x_2 &lt; … &lt; x_r; statistik tren linear 1 derajat kebebasan (M^2) [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kategori baris merepresentasikan dosis atau tingkat pendidikan berurutan, uji Pearson (r−1) df menyebar daya ke seluruh arah. Uji tren Cochran–Armitage memfokuskan daya pada perubahan monoton (df = 1) [S1] [S5] (Agresti, 2019; Cochran, 1954).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian efektivitas 3 tingkat dosis obat (rendah, sedang, tinggi) terhadap kesembuhan, uji tren 1 df mampu mendeteksi peningkatan konsisten 40% → 55% → 70% jauh lebih kuat daripada uji omnibus 2 df. Latihan: tentukan apakah variabel warna kemasan cocok diuji dengan uji tren.</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap statistik korelasi Mantel–Haenszel M^2 diringkas pada Bab 8 dan 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menghubungkan konsep skala ordinal dari Subbab 1A.</p>
  <h4>Kesalahan umum</h4><p>Memakai uji tren linear pada kategori nominal murni (seperti jenis pekerjaan) sehingga hasil bergantung penuh pada urutan baris yang sembarang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ukuran Asosiasi dan Ukuran Efek pada Tabel Kontingensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeser fokus dari sekadar 'apakah ada hubungan' (nilai p) menuju 'seberapa kuat dan bermakna hubungan tersebut' menggunakan risiko relatif, rasio peluang, koefisien phi, Cramér's V, dan ukuran ordinal.</p>
  <details>
  <summary><h3>A. Selisih proporsi dan risiko relatif (RR)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besarnya asosiasi pada tabel 2 × 2 dalam satuan selisih absolut dan rasio probabilitas kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengukur besarnya asosiasi pada tabel 2 × 2 dalam satuan selisih absolut dan rasio probabilitas kejadian.</p>
  <h4>Poin bahasan</h4><p>Menghitung selisih risiko (RD), risiko relatif (RR), dan menafsirkannya secara klinis atau operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>p_1 = a/(a+b), p_2 = c/(c+d); RD = p_1 − p_2; RR = p_1 / p_2; nilai netral RD = 0 dan RR = 1 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan RD untuk menyatakan dampak absolut (jumlah kasus per 100 orang) dan RR untuk perbandingan relatif. Selalu cantumkan proporsi dasar agar rasio tidak menyesatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Pelatihan vs Lulus (p_1 = 32/40 = 0,80; p_2 = 20/60 = 0,333): RD = +0,4667 (+46,7 poin persentase) dan RR = 0,80/0,3333 = 2,40 (peserta pelatihan 2,4 kali lebih mungkin lulus). Latihan: hitung NNT = 1/RD (number needed to train) dan tafsirkan.</p>
  <h4>Batas Cakupan</h4><p>RR hanya bermakna valid pada desain kohort/eksperimen di mana proporsi baris mencerminkan peluang kejadian sejati; tidak sah untuk studi kasus-kontrol.</p>
  <h4>Keterkaitan</h4><p>Menggunakan proporsi bersyarat dari Bab 1B; dibandingkan langsung dengan odds ratio pada Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan RR = 2,0 sebagai peningkatan dramatis padahal kejadian hanya naik dari 0,1% menjadi 0,2% (RD = 0,1 poin persentase).</p>
  </details>
  <details>
  <summary><h3>B. Rasio peluang (odds ratio) dan selang kepercayaannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung odds ratio (OR) yang invarian terhadap skema sampling baris maupun kolom beserta interval kepercayaan Wald 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung odds ratio (OR) yang invarian terhadap skema sampling baris maupun kolom beserta interval kepercayaan Wald 95%.</p>
  <h4>Poin bahasan</h4><p>Menghitung OR = ad/(bc), galat baku ln(OR), dan mengonstruksi interval kepercayaan 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>Odds_1 = a/b, Odds_2 = c/d; OR = (a·d)/(b·c); SE[ln(OR)] = √(1/a + 1/b + 1/c + 1/d); IK 95% = exp(ln(OR) ± 1,96·SE) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai netral OR = 1. Bila ada sel bernilai nol, tambahkan koreksi Haldane–Anscombe 0,5 ke keempat sel untuk mencegah pembagian nol. Periksa apakah IK 95% memuat angka 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel (32, 8; 20, 40): OR = (32×40)/(8×20) = 1280/160 = 8,00; ln(OR) = 2,0794; SE = √(1/32+1/8+1/20+1/40) = 0,4809; IK 95% OR = [exp(1,1369), exp(3,0220)] = [3,12; 20,53]. Latihan: tunjukkan mengapa OR jauh lebih besar daripada RR (8,00 vs 2,40) saat kejadian cukup lazim (80%).</p>
  <h4>Batas Cakupan</h4><p>IK Wald bekerja paling baik pada sampel sedang–besar; sampel sangat kecil membutuhkan interval eksak atau profil likelihood.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1C (kasus-kontrol) dan menyiapkan parameter utama regresi logistik (Buku 29).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan OR = 8,0 sebagai '8 kali lebih mungkin lulus' (kekeliruan menyamakan odds ratio dengan risiko relatif).</p>
  </details>
  <details>
  <summary><h3>C. Koefisien phi (φ) dan Cramér's V untuk tabel r × c</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan statistik Pearson X^2 menjadi indeks kekuatan asosiasi tak bersatuan antara 0 dan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menstandarkan statistik Pearson X^2 menjadi indeks kekuatan asosiasi tak bersatuan antara 0 dan 1.</p>
  <h4>Poin bahasan</h4><p>Menghitung φ untuk tabel 2 × 2 dan Cramér's V untuk tabel r × c serta memahami perannya sebagai ukuran efek.</p>
  <h4>Definisi &amp; notasi</h4><p>φ = √(X^2 / n) untuk 2 × 2; V = √[X^2 / (n · min(r−1, c−1))] untuk r × c; rentang 0 ≤ V ≤ 1 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan φ khusus tabel 2 × 2 (identik dengan korelasi Pearson dua variabel biner 0/1). Untuk tabel lebih besar, gunakan Cramér's V agar nilai maksimum teoretis tetap 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2 (X^2 = 20,9402, n = 100): φ = √0,2094 = 0,4576. Pada contoh 3 × 3 (X^2 = 60,2551, n = 200, min=2): V = √(60,2551/400) = 0,3881. Latihan: hitung V untuk tabel 2 × 3 jurusan vs jenis kelamin (X^2 = 16,2424, n = 200).</p>
  <h4>Batas Cakupan</h4><p>Nilai ambang 'kecil/sedang/besar' bergantung pada df (mis. Cohen, 1988) dan konteks bidang; hindari kategori kaku tanpa konteks.</p>
  <h4>Keterkaitan</h4><p>Mengatasi masalah penskalaan ukuran sampel yang diperlihatkan pada Subbab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung koefisien kontingensi Pearson C tanpa menyadari batas atasnya selalu kurang dari 1 sehingga tidak dapat dibandingkan lintas ukuran tabel.</p>
  </details>
  <details>
  <summary><h3>D. Ukuran asosiasi nominal berbasis pengurangan galat (λ Goodman–Kruskal)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur proporsi pengurangan galat prediksi (PRE) ketika mengetahui peubah baris membantu menebak kategori kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengukur proporsi pengurangan galat prediksi (PRE) ketika mengetahui peubah baris membantu menebak kategori kolom.</p>
  <h4>Poin bahasan</h4><p>Menghitung lambda asimetris λ_{Y|X} dan memahami kapan λ bernilai nol meskipun X^2 signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>E_1 = n − max_j(n_{+j}); E_2 = Σ_i [n_{i+} − max_j(n_{ij})]; λ_{Y|X} = (E_1 − E_2) / E_1 [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lambda membandingkan galat tebakan modus tanpa informasi X (E_1) terhadap galat tebakan modus di dalam tiap kategori X (E_2). Jika semua baris memiliki kategori modus yang sama, λ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel (32, 8; 20, 40): tanpa mengetahui pelatihan, tebak Lulus (n_{+1}=52), galat E_1 = 48. Dengan mengetahui pelatihan, tebak Lulus untuk peserta (galat 8) dan Belum untuk non-peserta (galat 20), E_2 = 28. Maka λ = (48−28)/48 = 0,4167 (galat turun 41,7%). Latihan: bangun contoh tabel dengan X^2 signifikan tetapi λ = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak peka terhadap perubahan proporsi kecil yang belum menggeser kategori modus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Cramér's V dengan interpretasi prediktif yang mudah dipahami pembaca awam.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua peubah sepenuhnya independen hanya karena nilai λ = 0.</p>
  </details>
  <details>
  <summary><h3>E. Ukuran asosiasi ordinal: gamma (γ) dan tau-b Kendall</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan urutan kategori pada kedua peubah untuk mengukur arah (positif/negatif) dan kekuatan hubungan monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memanfaatkan urutan kategori pada kedua peubah untuk mengukur arah (positif/negatif) dan kekuatan hubungan monoton.</p>
  <h4>Poin bahasan</h4><p>Menghitung pasangan konkordan (C) dan diskordan (D) serta koefisien γ Goodman–Kruskal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan konkordan C dan diskordan D; γ = (C − D) / (C + D); rentang −1 ≤ γ ≤ +1 [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua observasi konkordan jika salah satu bernilai lebih tinggi pada kedua peubah sekaligus. Gunakan γ ketika mengabaikan ikatan (ties); gunakan tau-b Kendall bila banyak ikatan perlu diperhitungkan dalam penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 3 × 3 pendidikan vs transportasi ([[30,15,5],[20,35,15],[10,20,50]]), pasangan konkordan mendominasi sehingga γ bernilai positif kuat (pendidikan lebih tinggi sejalan dengan moda kategori lebih tinggi). Latihan: hitung C, D, dan γ dari tabel 2 × 2 sederhana dengan menganggap kedua kategori berurutan.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila kedua peubah minimal berskala ordinal.</p>
  <h4>Keterkaitan</h4><p>Mengaktifkan potensi informasi urutan dari Subbab 1A yang terbuang pada Cramér's V.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gamma atau tau-b pada peubah nominal seperti warna atau kota asal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tafsiran Sisaan Sel dan Diagnosis Pasca-Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan instrumen diagnostik untuk menemukan sel mana yang paling berperan mendorong penolakan H_0 pada tabel r × c sambil mengendalikan risiko positif palsu akibat pemeriksaan banyak sel.</p>
  <details>
  <summary><h3>A. Sisaan Pearson mentah dan keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sisaan Pearson e_{ij} sebagai akar kontribusi sel bertanda positif atau negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan sisaan Pearson e_{ij} sebagai akar kontribusi sel bertanda positif atau negatif.</p>
  <h4>Poin bahasan</h4><p>Menghitung sisaan Pearson e_{ij} = (O_{ij} − E_{ij}) / √E_{ij} dan memverifikasi Σ e_{ij}^2 = X^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisaan Pearson e_{ij} = (O_{ij} − E_{ij}) / √E_{ij}; hubungan identitas X^2 = Σ_{i,j} e_{ij}^2 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda positif menunjukkan observasi melebihi harapan di bawah kebebasan; tanda negatif menunjukkan kurang dari harapan. Namun varians asimptotik e_{ij} selalu lebih kecil dari 1 karena kendala marginal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2 sel (1,1): e_{11} = (32 − 20,8) / √20,8 = +2,4557, dan kuadratnya 6,0308 tepat sama dengan kontribusi sel ke X^2. Latihan: hitung e_{ij} untuk seluruh 4 sel tabel 2 × 2 dan verifikasi jumlah kuadratnya sama dengan 20,9402.</p>
  <h4>Batas Cakupan</h4><p>Jangan membandingkan |e_{ij}| secara langsung dengan nilai kritis normal z = 1,96 karena ragamnya lebih kecil dari 1.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan analisis deviasi mentah (Subbab 2C) ke skala kontribusi X^2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sel dengan e_{11} = 1,8 tidak signifikan padahal sisaan disesuaikan (adjusted residual) jauh melewati 2,0.</p>
  </details>
  <details>
  <summary><h3>B. Sisaan Pearson disesuaikan (adjusted standardized residuals)</h3></summary>
  <p><strong>Catatan:</strong> Membagi sisaan Pearson dengan simpangan baku asimptotiknya sehingga mengikuti sebaran normal baku N(0, 1) di bawah H_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu membagi sisaan Pearson dengan simpangan baku asimptotiknya sehingga mengikuti sebaran normal baku N(0, 1) di bawah H_0.</p>
  <h4>Poin bahasan</h4><p>Menghitung sisaan disesuaikan r_{ij} dan mengidentifikasi sel penyimpang pada ambang kritis normal baku.</p>
  <h4>Definisi &amp; notasi</h4><p>r_{ij} = (O_{ij} − E_{ij}) / √[E_{ij} (1 − p_{i+})(1 − p_{+j})] ~ N(0, 1) di bawah H_0 [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proporsi marginal baris p_{i+} = n_{i+}/n dan kolom p_{+j} = n_{+j}/n. Nilai |r_{ij}| &gt; 1,96 menandakan penyimpangan mencolok pada α = 0,05 tanpa koreksi berganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 2 × 2 sel (1,1) (p_{1+}=0,40, p_{+1}=0,52): r_{11} = 11,2 / √(20,8 × 0,60 × 0,48) = +4,5760. Perhatikan nilainya tepat sama dengan statistik z dua proporsi pada Subbab 7B! Latihan: verifikasi bahwa pada tabel 2 × 2 keempat sisaan r_{ij} memiliki besar mutlak yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku asimptotik pada E_{ij} cukup besar.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan sisaan Pearson (Subbab 9A) dan menjadi alat utama bedah kasus Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor (1 − p_{i+})(1 − p_{+j}) di bawah tanda akar sehingga menghasilkan skala sisaan yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi perbandingan berganda Bonferroni pada sisaan sel</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan galat tipe I ketika memeriksa seluruh r × c sisaan disesuaikan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengendalikan galat tipe I ketika memeriksa seluruh r × c sisaan disesuaikan sekaligus.</p>
  <h4>Poin bahasan</h4><p>Menghitung ambang kritis |z_{kritis}| = z_{α/(2rc)} untuk tabel r × c.</p>
  <h4>Definisi &amp; notasi</h4><p>Total uji sel m = r × c; taraf per sel α* = α / (r·c); ambang Bonferroni dua sisi z* = Φ^{−1}(1 − α/(2rc)) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan uji omnibus X^2 signifikan dulu; (2) hitung α* = 0,05 / (rc); (3) tandai hanya sel dengan |r_{ij}| ≥ z* sebagai sel penyimpang yang kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tabel 3 × 3 (rc = 9 sel) pada α = 0,05, α* = 0,00556 sehingga ambang z* ≈ 2,773 (bukan 1,96). Latihan: tentukan ambang Bonferroni untuk tabel 2 × 4 (8 sel) dan 4 × 4 (16 sel).</p>
  <h4>Batas Cakupan</h4><p>Pada tabel sangat besar, koreksi Bonferroni konservatif; false discovery rate (FDR) dapat dipertimbangkan sebagai alternatif eksploratif.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip koreksi berganda dari Subbab 7D ke tingkat sel individu.</p>
  <h4>Kesalahan umum</h4><p>Menyorot satu sel dengan r_{ij} = 2,05 di dalam tabel 5 × 5 (25 sel) sebagai temuan penting padahal ambang Bonferroni adalah ~3,09.</p>
  </details>
  <details>
  <summary><h3>D. Sisaan deviance untuk melengkapi analisis rasio kemungkinan G^2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kontribusi bertanda tiap sel terhadap statistik G^2 sehingga diagnosis konsisten dengan pemodelan deviance.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan kontribusi bertanda tiap sel terhadap statistik G^2 sehingga diagnosis konsisten dengan pemodelan deviance.</p>
  <h4>Poin bahasan</h4><p>Menghitung sisaan deviance d_{ij} dan membandingkannya dengan sisaan Pearson e_{ij}.</p>
  <h4>Definisi &amp; notasi</h4><p>d_{ij} = sign(O_{ij} − E_{ij}) · √[2 { O_{ij} ln(O_{ij}/E_{ij}) − (O_{ij} − E_{ij}) }]; dengan konvensi 0 ln(0) = 0 sehingga saat O_{ij} = 0 berlaku d_{ij} = −√(2 E_{ij}); identitas Σ d_{ij}^2 = G^2 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan suku −(O_{ij} − E_{ij}) menjamin ekspresi di dalam tanda akar selalu non-negatif baik ketika O_{ij} &gt; E_{ij} maupun O_{ij} &lt; E_{ij}, serta tetap memenuhi Σ d_{ij}^2 = G^2 karena Σ (O_{ij} − E_{ij}) = 0. Untuk sel nol (O_{ij} = 0), nilai 0 ln(0) = 0 menghasilkan d_{ij} = −√(2 E_{ij}).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel (1,1) contoh 2 × 2 (O=32, E=20,8): d_{11} = +√[2 (32 ln(32/20,8) − (32 − 20,8))] = +√[2 (13,7851 − 11,2)] = +√5,1701 = +2,2738 (dibanding e_{11} = +2,4557; keempat sisaan d_{ij} berturut-turut +2,2738, −2,8970, −2,1477, +1,9699 dengan jumlah kuadrat 22,0555). Latihan: periksa apakah kuadrat seluruh d_{ij} berjumlah tepat sama dengan G^2 = 22,0555.</p>
  <h4>Batas Cakupan</h4><p>Seperti e_{ij}, d_{ij} belum terstandar oleh faktor (1−p_{i+})(1−p_{+j}).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 5C dan 9A dalam satu paket diagnostik sel.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung |d_{ij}| terhadap batas 1,96 pada tabel 2 × 2 kecil tanpa penyesuaian ragam.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun narasi temuan dari pola sisaan sel</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tanda positif dan negatif sisaan disesuaikan menjadi kalimat substantif yang tajam bagi pembaca non-statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menerjemahkan tanda positif dan negatif sisaan disesuaikan menjadi kalimat substantif yang tajam bagi pembaca non-statistik.</p>
  <h4>Poin bahasan</h4><p>Menuliskan kesimpulan pola asosiasi dengan menyebut sel utama, arah penyimpangan, dan perbandingan proporsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan kombinasi: hasil omnibus + ukuran efek + sel dominan (r_{ij}, O_{ij} vs E_{ij}) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola kalimat: 'Uji menunjukkan asosiasi bermakna (X^2, df, p, V). Penyimpangan terutama didorong oleh sel X dengan frekuensi teramati O yang jauh lebih tinggi/rendah dari harapan E (r_{ij} = ...).'</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 3 × 3 pendidikan vs transportasi, narasi menyebut kelompok berpendidikan tinggi lebih cenderung memilih kategori 3 dibanding ekspektasi di bawah kebebasan. Latihan: tulis satu paragraf eksekutif berdasarkan pola sisaan pada kasus Jurusan vs Jenis Kelamin (Bab 15).</p>
  <h4>Batas Cakupan</h4><p>Hindari bahasa kausal pada data survei observasional.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan menyiapkan format pelaporan Bab 11, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan puluhan angka sisaan dalam tabel tanpa menunjuk pola besar yang menjadi inti cerita data.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Syarat Kecukupan Frekuensi Harapan dan Uji Alternatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas validitas pendekatan asimptotik χ^2 berdasarkan pedoman Cochran (1954) serta menyediakan tiga solusi resmi ketika sel jarang: koreksi Yates, uji eksak Fisher, dan penggabungan kategori/Monte Carlo.</p>
  <details>
  <summary><h3>A. Kriteria klasik Cochran (1954) untuk frekuensi harapan kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan ambang E_{ij} yang sah agar nilai p asimptotik χ^2 tetap akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa aturan ambang kecukupan frekuensi harapan E_{ij} agar nilai p asimptotik χ^2 tetap akurat.</p>
  <h4>Poin bahasan</h4><p>Memeriksa apakah sebuah tabel memenuhi aturan Cochran sebelum menggunakan uji Pearson standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan Cochran (1954): (1) tidak boleh ada sel dengan E_{ij} &lt; 1; (2) maksimal 20% sel boleh memiliki E_{ij} &lt; 5; (3) pada tabel 2 × 2, umumnya disarankan seluruh E_{ij} ≥ 5 [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa frekuensi HARAPAN (E_{ij}), bukan frekuensi teramati (O_{ij})! Pada tabel 2 × 2 (4 sel), satu sel saja dengan E &lt; 5 berarti 25% &gt; 20%, sehingga aturan klasik terlampaui.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 2 × 2 dengan n = 12 (5, 1; 1, 5) memiliki seluruh E_{ij} = 3 &lt; 5 sehingga melanggar aturan Cochran dan wajib memakai uji eksak Fisher. Latihan: evaluasi kelayakan aturan Cochran pada tabel 3 × 3 dengan vektor E = [1,8; 4,2; 12; 3,5; 8; 15; 7; 11; 20].</p>
  <h4>Batas Cakupan</h4><p>Pedoman ini konservatif untuk tabel besar dengan df tinggi, tetapi tetap menjadi standar rujukan utama buku ajar [S1] [S5].</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang keamanan wajib yang selalu dirujuk Bab 3, 6, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Menolak memakai uji khi-kuadrat hanya karena melihat ada sel O_{ij} = 2 padahal semua frekuensi harapan E_{ij} ≥ 7.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi kontinuitas Yates pada tabel 2 × 2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tujuan pengurangan 0,5 pada selisih absolut |ad − bc| − n/2 serta perdebatan tentang sifat terlalu konservatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan tujuan pengurangan 0,5 pada selisih absolut |ad − bc| − n/2 serta perdebatan tentang sifat terlalu konservatifnya.</p>
  <h4>Poin bahasan</h4><p>Menghitung X^2_Yates dan menafsirkan kapan penggunaannya dianjurkan atau dihindari.</p>
  <h4>Definisi &amp; notasi</h4><p>X^2_Yates = n (max(0, |ad − bc| − n/2))^2 / [(a+b)(c+d)(a+c)(b+d)] [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Yates mendekatkan sebaran diskret ke kurva kontinu χ^2_1. Namun riset modern (Agresti, 2019) mencatat Yates cenderung terlalu konservatif sehingga nilai p lebih besar dari uji eksak; bila komputer tersedia, uji eksak Fisher lebih disarankan untuk sampel kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel (32, 8; 20, 40; n=100): X^2_Yates = 100 × (1120 − 50)^2 / 5.990.400 = 19,1122 (lebih kecil dari X^2 Pearson = 20,9402). Latihan: hitung X^2_Yates untuk tabel (10, 5; 5, 10) dan bandingkan dengan X^2 biasa.</p>
  <h4>Batas Cakupan</h4><p>Koreksi Yates hanya didefinisikan untuk tabel 2 × 2 (df = 1), bukan tabel r × c.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan keluaran default R/Python pada Subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Memakai koreksi Yates secara refleks pada tabel n = 2.000 atau mengira koreksi ini lebih akurat daripada uji eksak Fisher.</p>
  </details>
  <details>
  <summary><h3>C. Uji eksak Fisher pada tabel 2 × 2 bersampel kecil</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan peluang hipergeometrik eksak bersyarat pada marginal tetap untuk menguji kebebasan tanpa asumsi sampel besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan peluang hipergeometrik eksak bersyarat pada marginal tetap untuk menguji kebebasan tanpa asumsi sampel besar.</p>
  <h4>Poin bahasan</h4><p>Menghitung peluang tabel teramati dan tabel lebih ekstrem untuk memperoleh nilai p eksak satu dan dua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi hipergeometrik: P(a) = [C(a+b, a)·C(c+d, c)] / C(n, a+c); jumlahkan seluruh tabel berpeluang ≤ P(a_obs) untuk p dua sisi [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan marginal tetap; (2) hitung P(a) untuk seluruh nilai a yang sah; (3) jumlahkan peluang tabel yang sama ekstrem atau lebih ekstrem dari tabel teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tabel (5, 1; 1, 5; n=12): P(a=5) = C(6,5)·C(6,1)/C(12,6) = 36/924 = 0,038961; tabel lebih ekstrem a=6 berpeluang 1/924 = 0,001082. Dengan simetri kedua ekor, p dua sisi eksak = 2 × (0,038961 + 0,001082) = 0,080087. Latihan: hitung P(a=4) pada marginal yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk segala ukuran sampel; pada n sangat besar, perhitungan faktorial memerlukan perangkat lunak atau pendekatan asimptotik.</p>
  <h4>Keterkaitan</h4><p>Solusi utama ketika syarat Cochran (Subbab 10A) gagal pada tabel 2 × 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira uji eksak Fisher menguji hipotesis yang berbeda dari uji kebebasan 2 × 2.</p>
  </details>
  <details>
  <summary><h3>D. Penggabungan kategori (collapsing) secara substantif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan syarat etis dan teoretis untuk menggabungkan kategori jarang pada tabel r × c tanpa memanipulasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menguraikan syarat etis dan teoretis untuk menggabungkan kategori jarang pada tabel r × c tanpa memanipulasi hasil.</p>
  <h4>Poin bahasan</h4><p>Merancang penggabungan kategori yang masuk akal secara konseptual dan memeriksa perubahan df.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan baris/kolom bersebelahan pada skala ordinal atau kelompok setara secara makna; df baru = (r' − 1)(c' − 1) [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penggabungan hanya jika (1) dua kategori memiliki arti substantif dekat, (2) dilakukan sebelum melihat nilai p hasil uji baru, dan (3) dilaporkan secara transparan pada catatan metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan kategori 'Sangat Tidak Puas' (E = 1,2) dan 'Tidak Puas' (E = 6,5) menjadi satu kategori 'Tidak Puas' mempertahankan urutan ordinal sekaligus memenuhi aturan Cochran. Latihan: beri contoh penggabungan kategori nominal yang tidak dapat dibenarkan secara teoretis.</p>
  <h4>Batas Cakupan</h4><p>Menghilangkan resolusi detail pada kategori minoritas; bila kategori langka justru menjadi fokus studi, gunakan simulasi Monte Carlo atau uji eksak.</p>
  <h4>Keterkaitan</h4><p>Alternatif struktural selain uji eksak pada Subbab 10C dan 10E.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kategori yang sangat berlawanan atau mencoba berbagai kombinasi kategori demi mencari nilai p &lt; 0,05.</p>
  </details>
  <details>
  <summary><h3>E. Uji eksak Freeman–Halton dan simulasi Monte Carlo untuk tabel r × c</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan opsi komputasi modern ketika tabel r × c (&gt; 2 × 2) memiliki banyak sel jarang namun kategori tidak boleh digabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan opsi komputasi modern ketika tabel r × c (&gt; 2 × 2) memiliki banyak sel jarang namun kategori tidak boleh digabung.</p>
  <h4>Poin bahasan</h4><p>Menentukan kapan memakai perluasan eksak Freeman–Halton atau p-value Monte Carlo berbasis B permutasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Monte Carlo dengan B = 10.000–100.000 replikasi tabel ber-marginal tetap; p_{MC} = (1 + jumlah(X^2_sim ≥ X^2_obs)) / (1 + B) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ruang permutasi eksak terlalu besar untuk dihitung analitik, gunakan simulasi Monte Carlo dengan seed acak terdokumentasi agar hasil dapat direproduksi sepenuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel 4 × 5 klinis dengan 6 sel memiliki E &lt; 5 (n = 45), opsi simulate.p.value=TRUE (B=100.000) pada perangkat lunak memberikan estimasi nilai p tanpa harus menggabungkan diagnosis penting. Latihan: hitung galat baku Monte Carlo untuk p = 0,05 saat B = 10.000 (√(0,05×0,95/10000) ≈ 0,0022).</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma Patefield untuk membangkitkan tabel kontingensi acak berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai solusi mutakhir untuk tabel r × c jarang.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi Monte Carlo dengan B terlalu kecil (mis. B = 200) sehingga nilai p tidak stabil di sekitar ambang 0,05.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penyajian Visual: Tabel Harapan, Peta Panas, dan Grafik Mosaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyajikan tabel kontingensi, proporsi bersyarat, frekuensi harapan, dan sisaan disesuaikan dalam bentuk tabel bersih serta visualisasi yang jujur secara proporsional.</p>
  <details>
  <summary><h3>A. Prinsip desain tabel kontingensi untuk laporan publikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel silang berstandar jurnal yang meminimalkan beban baca sambil memuat informasi audit lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun tabel silang berstandar jurnal yang meminimalkan beban baca sambil memuat informasi audit lengkap.</p>
  <h4>Poin bahasan</h4><p>Menata kolom total, persentase baris/kolom, catatan kaki statistik uji, dan pembulatan desimal konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar APA/jurnal: garis horizontal tipis saja, basis n tiap baris eksplisit, laporan X^2, df, p, ukuran efek pada catatan kaki [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 1 desimal untuk persentase dan E_{ij}, 2–3 desimal untuk X^2 dan V, serta tulis p &lt; 0,001 untuk nilai sangat kecil (hindari p = 0,000).</p>
  <h4>Contoh &amp; latihan</h4><p>Merapikan tabel Pelatihan vs Lulus dengan baris total n = 100 dan catatan kaki: 'X^2(1) = 20,94; p &lt; 0,001; φ = 0,46'. Latihan: sunting satu tabel kerja mentah 3 × 3 menjadi tabel siap publikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penataan tipografi perangkat lunak khusus (LaTeX/Word).</p>
  <h4>Keterkaitan</h4><p>Meningkatkan tabel kerja Subbab 2F ke standar komunikasi formal.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan p = 0,000 yang secara matematis tidak mungkin pada sebaran kontinu χ^2.</p>
  </details>
  <details>
  <summary><h3>B. Diagram batang bertumpuk 100% untuk proporsi bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan profil distribusi bersyarat antar-kelompok baris secara langsung tanpa bias ukuran kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memvisualisasikan profil distribusi bersyarat antar-kelompok baris secara langsung tanpa bias ukuran kelompok.</p>
  <h4>Poin bahasan</h4><p>Membuat dan membaca diagram batang bertumpuk 100% beserta label ukuran sampel n_{i+} tiap batang.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram batang bertumpuk 100% (100% stacked bar chart); anotasi n_{i+} [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan peubah penjelas pada sumbu kategori dan isi setiap batang hingga 100% dengan proporsi bersyarat p_{j|i}. Wajib cantumkan n_{i+} pada label agar pembaca tahu perbedaan ketepatan tiap batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang 'Pelatihan (n=40)' menampilkan 80% Lulus dan 20% Belum, sementara 'Non-Pelatihan (n=60)' menampilkan 33,3% Lulus dan 66,7% Belum. Latihan: gambar sketsa batang bertumpuk 100% untuk 3 cabang pada Subbab 7C.</p>
  <h4>Batas Cakupan</h4><p>Diagram batang 100% menyembunyikan perbedaan besarnya ukuran kelompok kecuali lebar batang disesuaikan (lihat grafik mosaik, Subbab 11C).</p>
  <h4>Keterkaitan</h4><p>Menyajikan visual intuitif untuk proporsi bersyarat Bab 1B dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai diagram batang jumlah mentah untuk membandingkan tingkat kelulusan dua cabang yang ukuran sampelnya sangat timpang.</p>
  </details>
  <details>
  <summary><h3>C. Grafik mosaik (mosaic plot) dan pewarnaan sisaan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan grafik mosaik yang sekaligus menampilkan proporsi marginal baris, proporsi bersyarat kolom, dan kekuatan sisaan Pearson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan grafik mosaik yang menampilkan proporsi marginal baris, proporsi bersyarat kolom, dan kekuatan sisaan Pearson.</p>
  <h4>Poin bahasan</h4><p>Menafsirkan lebar kolom, tinggi ubin, serta warna biru/merah pada grafik mosaik hasil uji kebebasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik mosaik (Hartigan &amp; Kleiner / Friendly): luas ubin ∝ frekuensi sel O_{ij}; warna ∝ sisaan Pearson/disesuaikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah kebebasan sempurna, garis horizontal antar-kolom akan membentuk satu garis lurus sejajar. Ubin biru menandakan O_{ij} &gt; E_{ij} secara mencolok (|r_{ij}| &gt; 2); ubin merah menandakan O_{ij} &lt; E_{ij}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada grafik mosaik Pelatihan vs Lulus, lonjakan tinggi ubin Lulus di kolom Pelatihan (80%) dibanding Non-Pelatihan (33,3%) terlihat seketika melalui patahan garis tengah. Latihan: tandai ubin mana yang akan berwarna paling pekat pada contoh 3 × 3 pendidikan vs transportasi.</p>
  <h4>Batas Cakupan</h4><p>Grafik mosaik menjadi padat dan sulit dibaca bila jumlah kategori melebihi 5–6 per sisi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan frekuensi (Bab 1), kebebasan (Bab 2), dan sisaan (Bab 9) dalam satu bidang gambar.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lebar kolom ketika membandingkan luas dua ubin pada grafik mosaik.</p>
  </details>
  <details>
  <summary><h3>D. Peta panas (heatmap) frekuensi harapan dan sisaan disesuaikan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skala warna divergen untuk menonjolkan pola penyimpangan pada tabel besar (mis. 5 × 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan skala warna divergen untuk menonjolkan pola penyimpangan pada tabel besar (mis. 5 × 5).</p>
  <h4>Poin bahasan</h4><p>Memilih palet warna divergen netral di titik nol dan menetapkan batas simetris untuk sisaan r_{ij}.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala warna divergen (biru–putih–merah) berpusat pada r_{ij} = 0; nilai tercantum di dalam setiap sel [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memakai peta panas pelangi (rainbow). Pastikan putih tepat berada pada r_{ij} = 0 dan beri label batas ambang Bonferroni (mis. tanda * pada sel |r_{ij}| ≥ z*).</p>
  <h4>Contoh &amp; latihan</h4><p>Menampilkan peta panas tabel 3 × 3 dengan anotasi angka r_{ij} di tengah sel agar pembaca buta warna tetap memperoleh informasi eksak. Latihan: rancang rentang skala warna simetris [−4, +4] untuk sebuah matriks sisaan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi statistik peta panas, bukan kode pustaka grafik spesifik.</p>
  <h4>Keterkaitan</h4><p>Solusi visual ketika grafik mosaik terlalu padat untuk tabel besar.</p>
  <h4>Kesalahan umum</h4><p>Memakai rentang warna asimetris yang membuat sisaan +1,5 tampak sepekat sisaan −4,0.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi komparatif: mengapa diagram pai berganda sulit diaudit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan perseptual mengapa diagram pai berganda dan grafik 3D harus dihindari dalam laporan statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menunjukkan alasan perseptual mengapa diagram pai berganda dan grafik 3D harus dihindari dalam laporan statistik.</p>
  <h4>Poin bahasan</h4><p>Mengkritisi grafik kategori buruk dan mengonversinya menjadi grafik batang terurut atau grafik mosaik.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi persepsi posisi/panjang vs sudut/luas; rasio tinta-ke-data [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ingin membandingkan proporsi ≥ 2 kelompok, selalu utamakan batang sejajar/bertumpuk 100% atau dot plot dibanding pai berganda atau grafik 3D yang mendistorsi perspektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua diagram pai berdampingan menyembunyikan selisih proporsi 46,7 poin persentase saat diputar pada sudut awal berbeda; konversi ke batang 100% membuat perbandingan seketika terbaca. Latihan: tulis 3 alasan konkret menolak grafik pai 3D untuk laporan eksekutif 5 cabang.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada efektivitas komunikasi tabel kontingensi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum masuk ke topik kesalahan metodologis Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan efek bayangan 3D dan perspektif miring demi alasan estetika sehingga mengubah rasio luas tampak kategori.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dan Jebakan Analisis Khi-Kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan yang paling sering merusak analisis tabel kontingensi di praktik nyata, termasuk data berpasangan (uji McNemar), perancu, dan penyalahgunaan data persentase.</p>
  <details>
  <summary><h3>A. Menjalankan uji khi-kuadrat pada angka persentase alih-alih hitungan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa mengubah frekuensi menjadi persentase menghilangkan informasi ukuran sampel dan merusak nilai X^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan mengapa mengubah frekuensi menjadi persentase menghilangkan informasi ukuran sampel dan merusak nilai X^2.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi dan mengoreksi kesalahan input tabel persentase pada perangkat lunak statistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala X^2 linier terhadap n: jika dimasukkan persentase (total = 100), nilai X^2 selalu terdistorsi dengan faktor 100/n [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu masukkan frekuensi cacahan bulat mentah (O_{ij}). Jika suatu jurnal hanya memuat persentase dan ukuran sampel n, kembalikan ke hitungan dengan O_{ij} ≈ (persen/100) × n terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Studi dengan n = 1.000 yang diuji memakai angka persen (total = 100) menghasilkan X^2 sepersepuluh dari nilai sebenarnya (potensi galat tipe II); sebaliknya studi n = 20 menghasilkan X^2 lima kali lipat terlalu besar (positif palsu). Latihan: pulihkan tabel frekuensi dari sebuah laporan survei n = 400 yang hanya mencantumkan persen baris.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan input ini sama fatalnya pada G^2 maupun uji eksak Fisher.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip penskalaan ukuran sampel dari Subbab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persentase rata-rata sudah mewakili kekuatan bukti tanpa memperhitungkan berapa banyak responden di belakangnya.</p>
  </details>
  <details>
  <summary><h3>B. Data berpasangan dan uji McNemar pada tabel 2 × 2</h3></summary>
  <p><strong>Catatan:</strong> Mengenali data sebelum–sesudah dari subjek yang sama dan mengganti uji Pearson dengan uji McNemar yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengenali data sebelum–sesudah dari subjek yang sama dan mengganti uji Pearson dengan uji McNemar yang sah.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel pasangan konkordan/diskordan dan menghitung statistik uji McNemar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sel diagonal (a, d) = tidak berubah; sel diskordan (b, c) = berubah; X^2_McNemar = (b − c)^2 / (b + c), df = 1; versi koreksi kontinuitas (|b−c|−1)^2 / (b+c) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji McNemar menguji hipotesis nol kesamaan proporsi marginal (H_0: π_{1+} = π_{+1}, setara π_{12} = π_{21}). Hanya pasangan yang berubah arah (b dan c) yang masuk ke rumus. Bila b + c &lt; 25, gunakan uji binomial eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 100 pemilih yang disurvei sebelum dan sesudah debat: 35 tetap mendukung (a), 35 tetap tidak mendukung (d), 22 beralih menjadi mendukung (b), 8 beralih tidak mendukung (c). X^2_McNemar = (22−8)^2/(22+8) = 196/30 = 6,5333 (p ≈ 0,0106); versi CC = 5,6333. Latihan: jelaskan mengapa uji Pearson biasa salah total untuk tabel ini.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke &gt; 2 kategori berpasangan memakai uji Bowker (simetri) atau Cochran's Q untuk &gt; 2 waktu biner (rumpun lanjut).</p>
  <h4>Keterkaitan</h4><p>Solusi formal atas pelanggaran independensi yang diperingatkan pada Subbab 1E dan 2E.</p>
  <h4>Kesalahan umum</h4><p>Menguji perubahan proporsi sebelum–sesudah dengan memperlakukan 100 responden sebagai 200 individu independen.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan peubah perancu dan kekeliruan kausalitas</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan bahwa asosiasi kuat pada tabel 2 × 2 observasional tidak otomatis membuktikan hubungan sebab-akibat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memperingatkan bahwa asosiasi kuat pada tabel 2 × 2 observasional tidak otomatis membuktikan hubungan sebab-akibat.</p>
  <h4>Poin bahasan</h4><p>Menyebutkan setidaknya dua penjelasan alternatif (perancu, kausalitas terbalik, bias seleksi) ketika menolak H_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Asosiasi statistik vs kausalitas; peubah perancu (confounder); stratifikasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa desain studi: hanya randomisasi yang melindungi dari perancu tak teramati. Pada data survei/observasional, selalu selidiki apakah ada peubah ketiga Z yang berhubungan dengan baris maupun kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Korelasi kuat antara minum kopi dan penyakit jantung di data historis ternyata dipengaruhi oleh perancu kebiasaan merokok. Latihan: usulkan satu peubah perancu potensial pada studi Pelatihan vs Kelulusan sukarela.</p>
  <h4>Batas Cakupan</h4><p>Analisis tabel terstratifikasi dibahas mendalam pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kehati-hatian tafsir sejak Bab 3 dan membuka jalan ke paradoks Simpson (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memberi rekomendasi kebijakan besar hanya dari satu nilai p &lt; 0,001 data observasional tanpa kontrol peubah perancu.</p>
  </details>
  <details>
  <summary><h3>D. Kekeliruan menafsirkan gagal tolak H_0 sebagai 'tidak ada hubungan'</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiadaan bukti dari bukti ketiadaan saat nilai p melebihi α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan ketiadaan bukti dari bukti ketiadaan saat nilai p melebihi α.</p>
  <h4>Poin bahasan</h4><p>Menilai apakah hasil tidak signifikan disebabkan kesetaraan sejati atau kurangnya daya uji akibat sampel kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tipe II (β); daya uji (1 − β); interval kepercayaan efek [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila p &gt; α, laporkan 'data belum menyediakan bukti yang cukup untuk menolak H_0', lalu sertakan selang kepercayaan odds ratio atau selisih risiko untuk menunjukkan rentang efek yang masih masuk akal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel kecil n = 12 (Fisher p = 0,0801), OR sampel sebenarnya cukup besar tetapi interval kepercayaannya sangat lebar. Latihan: tulis ulang kalimat 'uji membuktikan cabang A, B, dan C sama mutunya' menjadi rumusan ilmiah yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Uji ekuivalensi (TOST) untuk membuktikan kesetaraan praktis di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan nilai p (Subbab 3C) dan ukuran efek (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kelompok atau menghentikan pengawasan kualitas karena satu uji khi-kuadrat menunjukkan p = 0,07.</p>
  </details>
  <details>
  <summary><h3>E. Data klaster, pseudo-replikasi, dan pengabaian bobot survei</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pengambilan sampel bertingkat/klaster (seperti survei BPS atau kuesioner per kelas) terhadap statistik Pearson X^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dampak pengambilan sampel bertingkat/klaster (seperti survei BPS atau kuesioner per kelas) terhadap statistik Pearson X^2.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi kapan koreksi Rao–Scott diperlukan untuk data survei berbobot kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek desain (design effect, DEFF); koreksi Rao–Scott; independensi unit sampling primer [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengamatan di dalam satu klaster cenderung berkorelasi positif (DEFF &gt; 1), sehingga nilai X^2 naif membesar secara semu dan menghasilkan terlalu banyak positif palsu. Gunakan bobot dan koreksi Rao–Scott bila data berasal dari survei kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Survei kepuasan 300 siswa dari hanya 6 sekolah (50 siswa per sekolah) bukan 300 sampel acak sederhana. Latihan: beri contoh data kesehatan masyarakat yang rawan pseudo-replikasi bila analisis dilakukan per kunjungan, bukan per pasien.</p>
  <h4>Batas Cakupan</h4><p>Derivasi teknis koreksi Rao–Scott orde pertama/kedua menjadi materi survei kompleks tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian peringatan metodologis Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan data bobot survei nasional sebagai sampel acak sederhana saat menghitung uji khi-kuadrat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Uji Kebebasan dan Asosiasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan berjenjang dari tabel 2 × 2 hingga tabel r × c agar pembaca mahir mengeksekusi perhitungan manual, pemeriksaan syarat, dan interpretasi ukuran efek secara mandiri.</p>
  <details>
  <summary><h3>A. Latihan terbimbing tabel 2 × 2: program skrining dan deteksi dini</h3></summary>
  <p><strong>Catatan:</strong> Memandu pengerjaan penuh satu tabel 2 × 2 lengkap dengan frekuensi harapan, X^2, G^2, RR, OR, dan sisaan disesuaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengerjakan penuh satu tabel 2 × 2 lengkap dengan frekuensi harapan, X^2, G^2, RR, OR, dan sisaan disesuaikan.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan seluruh alur uji 2 × 2 langkah demi langkah dengan pemeriksaan silang mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi berurutan: marginal → E_{ij} → syarat Cochran → X^2 &amp; G^2 → nilai p → RD, RR, OR, φ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh angka dengan minimal 4 desimal selama proses, lalu bulatkan di tahap pelaporan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Data skrining n = 200 (Grup A: 40 positif, 60 negatif; Grup B: 20 positif, 80 negatif). Pembaca menghitung E = [30, 70; 30, 70], X^2 = 9,5238, OR = 2,6667, dan RR = 2,00. Latihan: tambahkan perhitungan IK 95% untuk ln(OR) dan periksa apakah memuat 0.</p>
  <h4>Batas Cakupan</h4><p>Kunci akhir dicantumkan sebagai alat audit diri, bukan menggantikan pengerjaan manual.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan terpadu Bab 2, 3, 5, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke rumus cepat tanpa terlebih dulu memeriksa apakah seluruh E_{ij} ≥ 5.</p>
  </details>
  <details>
  <summary><h3>B. Latihan mandiri tabel 2 × 3: shift kerja dan tingkat cacat produk</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca mengeksekusi uji kebebasan pada tabel persegi panjang 2 × 3 dan melakukan diagnosis pasca-uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengeksekusi uji kebebasan pada tabel persegi panjang 2 × 3 dan melakukan diagnosis pasca-uji.</p>
  <h4>Poin bahasan</h4><p>Menentukan df = 2, menghitung X^2, Cramér's V, dan sisaan disesuaikan r_{ij}.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 3 × 2 (3 shift: Pagi, Siang, Malam × 2 status: Baik, Cacat); df = 2 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila H_0 ditolak, lanjutkan dengan memeriksa sisaan disesuaikan |r_{ij}| terhadap ambang Bonferroni z* untuk 6 sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Shift Pagi (92, 8), Shift Siang (85, 15), Shift Malam (73, 27) dengan n = 300. Latihan: hitung X^2, V, dan identifikasi shift mana yang menjadi kontributor cacat terbesar secara statistik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi pola statistik; akar masalah operasional shift memerlukan investigasi teknis lapangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis sisaan Bab 9 pada masalah kendali mutu sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ada perbedaan antar-shift tetapi lupa menyebutkan bahwa Shift Malam yang mendorong deviasi.</p>
  </details>
  <details>
  <summary><h3>C. Latihan kasus bersampel kecil: uji eksak Fisher dan koreksi Yates</h3></summary>
  <p><strong>Catatan:</strong> Melatih keputusan peralihan dari uji asimptotik ke uji eksak saat aturan Cochran gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melatih keputusan peralihan dari uji asimptotik ke uji eksak saat aturan Cochran gagal.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi pelanggaran E &lt; 5, menghitung nilai p eksak hipergeometrik, dan membandingkannya dengan Pearson X^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji eksak Fisher (Subbab 10C) vs Pearson X^2 vs Yates (Subbab 10B) [S4] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung terlebih dahulu E_{min}; begitu E_{min} &lt; 5 pada tabel 2 × 2, jalankan uji eksak Fisher dan catat perbedaan kesimpulan terhadap uji Pearson biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji coba 16 pasien dengan hasil (7, 1; 3, 5). E_{ij} = [5, 3; 5, 3] sehingga dua sel (50%) di bawah 5. Latihan: hitung P(a=7) dan P(a=8) beserta nilai p dua sisi eksak.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut perhitungan faktorial di atas n = 30 secara manual.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pengambilan keputusan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tetap melaporkan nilai p Pearson dari E_{ij} = 3 padahal sampel terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Latihan tabel ordinal 3 × 3 dan perbandingan Cramér's V vs gamma</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan nilai tambah ukuran ordinal dibanding ukuran nominal murni pada data berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menunjukkan nilai tambah ukuran ordinal dibanding ukuran nominal murni pada data berurutan.</p>
  <h4>Poin bahasan</h4><p>Menghitung Pearson X^2, Cramér's V, dan membandingkannya dengan arah koefisien γ Goodman–Kruskal.</p>
  <h4>Definisi &amp; notasi</h4><p>Cramér's V (tanpa arah) vs γ = (C−D)/(C+D) (berarah) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan konkordan C dan diskordan D dari diagonal tabel terurut (kiri atas ke kanan bawah), lalu interpretasikan arah asosiasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tingkat pendapatan (Rendah/Sedang/Tinggi) terhadap tingkat literasi keuangan (Rendah/Sedang/Tinggi), n = 180. Latihan: hitung X^2, df = 4, V, dan γ serta jelaskan informasi tambahan apa yang diberikan γ.</p>
  <h4>Batas Cakupan</h4><p>Bila hubungan berbentuk U (non-monoton), γ bisa mendekati 0 sementara V tinggi.</p>
  <h4>Keterkaitan</h4><p>Membandingkan dua kelas ukuran efek dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan baris ke bawah tetapi kolom ke kanan dari tinggi ke rendah sehingga tanda γ terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit kesalahan pada laporan fiktif berisi jebakan</h3></summary>
  <p><strong>Catatan:</strong> Melatih daya kritis pembaca untuk menemukan galat metodologis dalam sebuah ringkasan riset tiruan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melatih daya kritis pembaca untuk menemukan galat metodologis dalam sebuah ringkasan riset tiruan.</p>
  <h4>Poin bahasan</h4><p>Menemukan dan memperbaiki minimal 4 kesalahan statistik dalam sebuah paragraf pelaporan uji khi-kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa audit: data mentah vs persen, independensi, df, syarat Cochran, nilai p, ukuran efek, dan klaim kausalitas [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca laporan secara sistematis terhadap tujuh butir daftar periksa di atas dan tuliskan versi perbaikan yang bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan mengklaim 'dari 40 karyawan yang diuji sebelum–sesudah pelatihan, uji Pearson pada angka persen menunjukkan p = 0,000 sehingga pelatihan menyebabkan penurunan stres'. Latihan: daftar semua cacat fatal pada kalimat tersebut dan revisi total.</p>
  <h4>Batas Cakupan</h4><p>Merangkum kewaspadaan dari Bab 12 dalam bentuk simulasi penyuntingan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan kemampuan telaah sejawat mandiri.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoreksi salah ketik angka tetapi membiarkan pelanggaran desain (seperti data berpasangan) lolos tanpa catatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Uji Ketepatan dan Keseragaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memuat latihan terfokus untuk uji ketepatan sebaran satu arah, uji keseragaman beberapa populasi, pemartisian sub-tabel, dan perbandingan berpasangan Bonferroni.</p>
  <details>
  <summary><h3>A. Latihan uji ketepatan proporsi tetap pada survei pasar</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengujian apakah pangsa pilihan konsumen berubah dari tolok ukur historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melatih pengujian apakah pangsa pilihan konsumen berubah dari tolok ukur historis.</p>
  <h4>Poin bahasan</h4><p>Menyusun E_i dari proporsi historis, menghitung X^2, dan melokalisasi kelas yang bergeser memakai sisaan z_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ketepatan satu arah (Bab 6A &amp; 6E) dengan df = k − 1 [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi Σ π_{0i} = 1, hitung E_i = n π_{0i}, evaluasi X^2, lalu hitung sisaan z_i bila H_0 ditolak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pangsa 4 merek kopi historis [0,35; 0,30; 0,20; 0,15] diuji pada sampel baru n = 400: O = [160, 108, 84, 48]. Latihan: hitung X^2, df = 3, dan tentukan merek mana yang naik/turun paling bermakna.</p>
  <h4>Batas Cakupan</h4><p>Uji ini tidak menjelaskan faktor penyebab pergeseran pangsa merek.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6A dan 6E.</p>
  <h4>Kesalahan umum</h4><p>Memakai total sampel baru yang berbeda tanpa mengalikan kembali vektor π_0.</p>
  </details>
  <details>
  <summary><h3>B. Latihan uji kecocokan distribusi Poisson dan penggabungan ekor</h3></summary>
  <p><strong>Catatan:</strong> Melatih estimasi λ̂, perhitungan probabilitas kelas, penggabungan ekor kecil, dan penyesuaian df = k − 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melatih estimasi λ̂, perhitungan probabilitas kelas, penggabungan ekor kecil, dan penyesuaian df = k − 2.</p>
  <h4>Poin bahasan</h4><p>Menjalankan uji ketepatan Poisson lengkap pada data cacahan klaim atau kerusakan mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>P(X=x) = e^{−λ}λ^x/x!; λ̂ = x̄; df = k_{akhir} − 2 [S1] [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk kelas hingga ekor P(X ≥ c) memiliki E ≥ 5; kurangi df sebesar 1 ekstra karena λ diestimasi dari sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah gangguan server harian selama 100 hari dengan frekuensi [22, 34, 24, 12, 8] untuk x = [0, 1, 2, 3, ≥4]. Latihan: hitung λ̂, probabilitas Poisson tiap kelas, E_i, dan statistik X^2 akhir.</p>
  <h4>Batas Cakupan</h4><p>Data dengan varians jauh melampaui rataan (overdispersi) akan cepat menolak Poisson.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengurangan df sebesar 1 setelah menghitung λ̂ dari sampel.</p>
  </details>
  <details>
  <summary><h3>C. Latihan uji keseragaman 4 populasi dengan uji lanjut Bonferroni</h3></summary>
  <p><strong>Catatan:</strong> Melatih pelaksanaan uji keseragaman diikuti perbandingan pasangan terkoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melatih pelaksanaan uji keseragaman diikuti perbandingan pasangan terkoreksi.</p>
  <h4>Poin bahasan</h4><p>Menjalankan uji omnibus 4 × 2, lalu melakukan 6 perbandingan 2 × 2 pada ambang α* = 0,05/6 = 0,0083.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji keseragaman (Bab 7C) + koreksi Bonferroni (Bab 7D) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hanya lanjutkan ke 6 pasangan jika uji omnibus menolak H_0. Susun matriks nilai p pasangan dan tandai yang &lt; 0,0083.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat metode pengajaran (n = 50 per metode) diukur tingkat ketuntasannya (Tuntas/Belum): [42/8, 38/12, 26/24, 24/26]. Latihan: hitung X^2 omnibus (df = 3) dan temukan pasangan metode mana yang berbeda signifikan setelah Bonferroni.</p>
  <h4>Batas Cakupan</h4><p>Bonferroni menjaga galat tipe I keluarga ≤ 0,05 namun lebih konservatif dibanding Holm.</p>
  <h4>Keterkaitan</h4><p>Latihan menyeluruh Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan pasangan dengan p = 0,03 sebagai berbeda bermakna tanpa menerapkan koreksi Bonferroni.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pemartisian statistik G^2 pada tabel 2 × 3</h3></summary>
  <p><strong>Catatan:</strong> Melatih teknik pemisahan orthogonal untuk mengurai sumber penyimpangan total pada tabel 2 × 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melatih teknik pemisahan orthogonal untuk mengurai sumber penyimpangan total pada tabel 2 × 3.</p>
  <h4>Poin bahasan</h4><p>Membagi tabel 2 × 3 menjadi dua sub-tabel 2 × 2 independen dan membuktikan G^2_{total} = G^2_1 + G^2_2.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip partisi Lancaster &amp; aditivitas G^2 (Subbab 4E &amp; 5C) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sub-tabel 1 membandingkan kolom 1 vs 2; sub-tabel 2 membandingkan gabungan (1+2) vs kolom 3. Hitung G^2 masing-masing dan jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan data 3 cabang pada Subbab 7C (atau versi modifikasi Bab 15). Latihan: verifikasi secara numerik bahwa G^2_1 + G^2_2 tepat sama dengan G^2_{total} sampai 4 desimal, lalu cek apakah X^2 juga tepat aditif (seharusnya tidak persis sama).</p>
  <h4>Batas Cakupan</h4><p>Pemartisian wajib ditentukan secara substantif sebelum melihat hasil, bukan berdasarkan pemilahan pasca-uji.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori df (Bab 4E) dengan komputasi G^2 (Bab 5C).</p>
  <h4>Kesalahan umum</h4><p>Menghitung sub-tabel dengan Pearson X^2 lalu heran mengapa jumlahnya meleset dari X^2 total.</p>
  </details>
  <details>
  <summary><h3>E. Latihan perancangan sampel minimum untuk mendeteksi selisih proporsi</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan target perbedaan proporsi praktis dengan kecukupan ukuran sampel agar uji keseragaman berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengaitkan target perbedaan proporsi praktis dengan kecukupan ukuran sampel agar uji keseragaman berdaya tinggi.</p>
  <h4>Poin bahasan</h4><p>Memahami pengaruh n terhadap kemampuan menolak H_0 pada selisih proporsi kecil vs besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan X^2 ≈ n · φ^2; perkiraan kasar n untuk uji df = 1 pada α = 0,05 (nilai kritis 3,84) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila target kekuatan kasar membutuhkan X^2_{harapan} ≈ 7,85 (daya ~80% pada α=0,05), maka n ≈ 7,85 / φ^2 sebagai taksiran awal perencanaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mendeteksi efek kecil φ = 0,10 dengan daya ~80% (α = 0,05), dibutuhkan n ≈ 7,85 / 0,01 = 785 subjek; untuk efek sedang φ = 0,30 hanya n ≈ 88 subjek. Latihan: hitung taksiran n untuk φ = 0,20.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak desain uji klinis wajib memakai fungsi daya non-sentral χ^2 pada perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan melengkapi intuisi perencanaan studi Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Merancang studi dengan n = 30 untuk mendeteksi peningkatan proporsi 5 poin persentase (sangat kekurangan daya).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terpadu: Jenis Kelamin dan Pilihan Jurusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh satu studi kasus pendidikan tinggi—hubungan jenis kelamin dan pilihan jurusan (n = 200)—dari data mentah hingga rekomendasi pelaporan yang bebas stereotip dan bias kausal.</p>
  <details>
  <summary><h3>A. Konteks studi, penyusunan tabel 2 × 3, dan eksplorasi awal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dataset fiktif terstruktur 200 mahasiswa baru pada tiga rumpun jurusan (Teknik, Sosial, Bahasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun dan mengeksplorasi tabel kontingensi 2 × 3 dari dataset 200 mahasiswa baru pada tiga rumpun jurusan (Teknik, Sosial, Bahasa).</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel frekuensi teramati, jumlah marginal, serta persentase bersyarat baris untuk membaca pola awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 2 × 3: Laki-laki [56, 24, 20] (n=100) dan Perempuan [28, 42, 30] (n=100); total kolom [84, 66, 50] [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketuntasan kategori, tidak ada observasi ganda (tiap mahasiswa 1 jurusan utama), serta perhatikan keseimbangan ukuran sampel baris (50:50).</p>
  <h4>Contoh &amp; latihan</h4><p>Proporsi memilih Teknik: Laki-laki 56,0% vs Perempuan 28,0%. Sosial: 24,0% vs 42,0%. Bahasa: 20,0% vs 30,0%. Latihan: hitung proporsi bersyarat kolom p(Laki-laki | Jurusan) untuk ketiga jurusan dan bandingkan tafsirnya.</p>
  <h4>Batas Cakupan</h4><p>Dataset ini digunakan khusus untuk latihan metodologi statistik dan bukan klaim demografi universal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penyusunan tabel Bab 1 pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketimpangan jumlah hanya dari satu kolom tanpa membandingkannya dengan rasio marginal.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi frekuensi harapan dan uji kebebasan omnibus</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pemeriksaan Cochran dan menghitung statistik uji Pearson X^2 beserta G^2 pada kasus 2 × 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjalankan pemeriksaan Cochran dan menghitung statistik uji Pearson X^2 beserta G^2 pada kasus 2 × 3.</p>
  <h4>Poin bahasan</h4><p>Menentukan E_{ij}, kontribusi sel, X^2, df = 2, nilai p, dan ukuran efek Cramér's V.</p>
  <h4>Definisi &amp; notasi</h4><p>E baris 1 = E baris 2 = [42,0; 33,0; 25,0]; df = (2−1)(3−1) = 2 [S1] [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi seluruh E_{ij} = 25,0 ≥ 5 (aturan Cochran terpenuhi dengan lega). Evaluasi X^2 terhadap χ^2_{0,05; 2} = 5,9915.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan menghasilkan X^2 = 16,2424 (p ≈ 0,0003) dan Cramér's V = √(16,2424 / 200) = 0,2850 (asosiasi sedang). Latihan: hitung statistik G^2 untuk tabel yang sama dan periksa kedekatannya terhadap 16,2424.</p>
  <h4>Batas Cakupan</h4><p>Belum menunjukkan pasangan jurusan mana yang paling mendorong perbedaan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2, 3, 5, dan 8 pada satu kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan asosiasi sangat kuat semata-mata karena p = 0,0003 tanpa melaporkan V = 0,285.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis sisaan disesuaikan dan pemartisian 2 × 2</h3></summary>
  <p><strong>Catatan:</strong> Melokalisasi jurusan mana yang menyimpang paling kuat memakai sisaan r_{ij} dengan ambang Bonferroni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu melokalisasi jurusan mana yang menyimpang paling kuat memakai sisaan r_{ij} dengan ambang Bonferroni.</p>
  <h4>Poin bahasan</h4><p>Menghitung r_{ij} keenam sel dan menjalankan partisi orthogonal Teknik vs Non-Teknik, lalu Sosial vs Bahasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang Bonferroni 6 sel (α = 0,05): z* ≈ 2,638; partisi orthogonal df = 1 + 1 = 2 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa |r_{ij}| terhadap 2,638 dan hitung uji 2 × 2 pada sub-tabel Teknik vs (Sosial+Bahasa) serta Sosial vs Bahasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sel Teknik: r_{11} = (56−42)/√(42×0,5×0,58) = +4,0115 (jauh melewati 2,638). Sedangkan perbandingan internal antara Sosial dan Bahasa cenderung tidak signifikan. Latihan: hitung r_{ij} untuk sel Sosial dan Bahasa lalu susun kesimpulan pemartisian.</p>
  <h4>Batas Cakupan</h4><p>Penggabungan Sosial dan Bahasa dalam partisi dilakukan untuk kontras STEM vs Non-STEM yang jelas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4E dan Bab 9 ke dalam studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan ketiga jurusan sama-sama 'menyimpang signifikan' tanpa melakukan kontrol Bonferroni.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung odds ratio untuk kontras pilihan Teknik vs Non-Teknik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan hasil kontras utama ke dalam metrik odds ratio dan risiko relatif yang mudah dipahami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menerjemahkan hasil kontras utama ke dalam metrik odds ratio dan risiko relatif yang mudah dipahami.</p>
  <h4>Poin bahasan</h4><p>Membentuk tabel 2 × 2 teragregasi (56, 44; 28, 72) lalu menghitung RR, OR, dan IK 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 2 × 2 Teknik vs Non-Teknik: a=56, b=44, c=28, d=72; RR = 0,56/0,28 = 2,00; OR = (56×72)/(44×28) = 3,2727 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan SE[ln(OR)] = √(1/56 + 1/44 + 1/28 + 1/72) dan IK 95% agar ketidakpastian estimasi terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Di sampel ini, mahasiswa laki-laki memiliki peluang relatif 2,00 kali (dan odds 3,27 kali) lebih tinggi memilih Teknik dibanding perempuan. Latihan: hitung IK 95% untuk OR dan periksa batas bawahnya terhadap nilai 1.</p>
  <h4>Batas Cakupan</h4><p>Ini adalah asosiasi deskriptif angkatan, bukan bukti perbedaan bakat atau kemampuan akademik.</p>
  <h4>Keterkaitan</h4><p>Menyajikan hasil terapan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai OR = 3,27 seolah-olah artinya '3,27 kali lebih banyak laki-laki memilih Teknik'.</p>
  </details>
  <details>
  <summary><h3>E. Penulisan ringkasan etis dan analisis keterbatasan perancu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan laporan akhir kasus tanpa melampaui batas bukti observasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu merumuskan laporan akhir kasus tanpa melampaui batas bukti observasional.</p>
  <h4>Poin bahasan</h4><p>Menulis ringkasan eksekutif 1 paragraf lengkap dengan statistik, ukuran efek, serta daftar perancu potensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen pelaporan: X^2, df, p, V, kontras utama (OR, IK 95%), dan catatan batas kausalitas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan variabel pengontrol yang belum tersedia (mis. minat IPA/IPS di SMA, nilai seleksi, dukungan beasiswa) sebagai agenda penelitian lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan menyatakan terdapat perbedaan proporsi pilihan jurusan yang didorong kontras Teknik vs Non-Teknik (X^2(2) = 16,24; p &lt; 0,001; V = 0,29), tanpa mengaitkannya dengan stereotip biologis atau kausalitas. Latihan: buat satu rekomendasi kebijakan berbasis bukti (seperti program orientasi jurusan inklusif) yang proporsional.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan regresi logistik multivariabel (dibahas di Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 15 sebagai model standar pelaporan.</p>
  <h4>Kesalahan umum</h4><p>Menyusun kesimpulan spekulatif tentang motivasi pribadi mahasiswa padahal kuesioner hanya mencatat jenis kelamin dan jurusan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir Asosiasi: Interval Kepercayaan dan Sensitivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkuat inferensi di luar uji signifikansi biner melalui konstruksi selang kepercayaan ukuran asosiasi (RD, RR, OR, V) dan analisis sensitivitas terhadap asumsi sel.</p>
  <details>
  <summary><h3>A. Selang kepercayaan untuk selisih dua proporsi (RD)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung margin galat dan batas bawah/atas bagi selisih risiko RD = p_1 − p_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung margin galat dan batas bawah/atas bagi selisih risiko RD = p_1 − p_2.</p>
  <h4>Poin bahasan</h4><p>Mengonstruksi IK 95% Wald untuk selisih proporsi serta memeriksa apakah selang memuat nilai 0.</p>
  <h4>Definisi &amp; notasi</h4><p>SE(p_1 − p_2) = √[p_1(1−p_1)/n_1 + p_2(1−p_2)/n_2]; IK 95% = (p_1 − p_2) ± 1,96·SE [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa SE untuk selang kepercayaan TIDAK memakai proporsi gabungan p̂ (berbeda dari uji hipotesis z pada Subbab 7B), karena tidak mengasumsikan H_0: p_1 = p_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Pelatihan vs Lulus (p_1 = 0,80, n_1 = 40; p_2 = 0,3333, n_2 = 60): SE = √(0,16/40 + 0,2222/60) = 0,0878; IK 95% RD = 0,4667 ± 0,1720 = [0,295; 0,639]. Latihan: interpretasikan mengapa batas bawah 29,5 poin persentase lebih informatif dari sekadar p &lt; 0,001.</p>
  <h4>Batas Cakupan</h4><p>Pada sampel kecil atau proporsi mendekati 0/1, metode skor Newcombe/Wilson lebih disarankan daripada Wald.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ukuran efek RD pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SE gabungan dari uji hipotesis saat membangun interval kepercayaan selisih proporsi.</p>
  </details>
  <details>
  <summary><h3>B. Selang kepercayaan untuk risiko relatif (RR) pada skala log</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa selang kepercayaan RR dibangun pada skala logaritma natural lalu ditransformasi balik dengan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan mengapa selang kepercayaan RR dibangun pada skala logaritma natural lalu ditransformasi balik dengan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Menghitung SE[ln(RR)] dan interval kepercayaan 95% RR yang selalu positif.</p>
  <h4>Definisi &amp; notasi</h4><p>SE[ln(RR)] = √[(1−p_1)/(n_1 p_1) + (1−p_2)/(n_2 p_2)] = √(1/a − 1/(a+b) + 1/c − 1/(c+d)); IK = exp(ln(RR) ± 1,96·SE) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan transformasi log karena distribusi rasio sangat menceng ke kanan, sedangkan ln(RR) jauh lebih simetris. Nilai batas bawah &gt; 1 menunjukkan peningkatan risiko bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Pelatihan vs Lulus (a=32, n_1=40; c=20, n_2=60): RR = 2,40, ln(RR) = 0,8755, SE = √(1/32−1/40+1/20−1/60) = 0,19896; IK 95% RR = [1,625; 3,545]. Latihan: bandingkan lebar IK RR dengan lebar IK OR (Subbab 8B).</p>
  <h4>Batas Cakupan</h4><p>Metode Katz log-transform tidak bekerja bila salah satu sel kejadian bernilai 0 tanpa koreksi kontinuitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8A dan 8B.</p>
  <h4>Kesalahan umum</h4><p>Membangun interval simetris RR ± 1,96·SE yang dapat menghasilkan batas bawah negatif yang tidak masuk akal.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Haldane–Anscombe untuk tabel dengan sel nol</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur standar saat terdapat sel nol (sampling zero) yang membuat estimasi OR atau SE[ln(OR)] menjadi tak terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menerapkan prosedur koreksi Haldane-Anscombe saat terdapat sel nol (sampling zero) yang membuat estimasi OR atau SE[ln(OR)] tak terdefinisi.</p>
  <h4>Poin bahasan</h4><p>Menerapkan penambahan 0,5 pada keempat sel tabel 2 × 2 secara konsisten dan menandai sifat estimasinya.</p>
  <h4>Definisi &amp; notasi</h4><p>a' = a+0,5; b' = b+0,5; c' = c+0,5; d' = d+0,5; OR* = (a'd')/(b'c') [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan sampling zero (tak teramati karena sampel kecil) dari structural zero (mustahil secara logis). Koreksi +0,5 hanya untuk sampling zero guna stabilisasi titik; untuk uji signifikansi tetap gunakan uji eksak Fisher.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tabel (6, 0; 2, 8) memiliki b = 0, OR mentah tak terhingga. Dengan koreksi Haldane–Anscombe (6,5, 0,5; 2,5, 8,5): OR* = (6,5×8,5)/(0,5×2,5) = 44,20. Latihan: hitung SE[ln(OR*)] dan perhatikan lebarnya interval kepercayaan.</p>
  <h4>Batas Cakupan</h4><p>Interval profil likelihood dan exact conditional OR memberikan hasil lebih akurat pada sel nol.</p>
  <h4>Keterkaitan</h4><p>Pelengkap penting bagi Bab 8B dan 10C.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 0,5 hanya pada sel nol saja dan membiarkan ketiga sel lainnya tetap utuh.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan konsistensi antara uji χ^2 dan interval kepercayaan OR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan uji Wald pada IK 95% OR dapat sedikit berbeda dari uji Pearson X^2 di sekitar ambang batas p ≈ 0,05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan kapan uji Wald pada IK 95% OR dapat sedikit berbeda dari uji Pearson X^2 di sekitar ambang batas p ≈ 0,05.</p>
  <h4>Poin bahasan</h4><p>Mendiagnosis hasil borderline antara uji score (Pearson), uji likelihood ratio (G^2), dan interval Wald (OR).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga uji asimptotik: Score (Pearson), Likelihood Ratio (G^2), Wald (ln OR / SE) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara teoretis ketiga metode setara untuk n → ∞, tetapi pada sampel kecil–sedang dapat memberi batas keputusan sedikit berbeda di sekitar p = 0,04–0,06. Utamakan uji eksak atau interval likelihood profile bila terjadi ketidakselarasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel n = 40 dengan OR = 3,5, mungkin IK Wald mencakup 0,98–12,5 (nyaris memuat 1) sementara G^2 memberi p = 0,047. Latihan: jelaskan mengapa perbedaan kecil di batas α = 0,05 seharusnya dilaporkan secara transparan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi praktis ketiga pendekatan asimptotik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 (Pearson vs G^2) dengan Bab 8B (Wald OR).</p>
  <h4>Kesalahan umum</h4><p>Menghapus interval kepercayaan dari laporan karena batas bawahnya 0,98 terlihat bertentangan dengan nilai p = 0,048.</p>
  </details>
  <details>
  <summary><h3>E. Analisis sensitivitas sederhana terhadap potensi salah klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa kokoh kesimpulan asosiasi tabel 2 × 2 apabila sebagian kecil observasi berpindah sel akibat galat pencatatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menguji seberapa kokoh kesimpulan asosiasi tabel 2 × 2 apabila sebagian kecil observasi berpindah sel akibat galat pencatatan.</p>
  <h4>Poin bahasan</h4><p>Menghitung ulang X^2 dan OR ketika 1–3 observasi dipindahkan ke skenario yang melemahkan asosiasi (fragility index).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kerapuhan (fragility index): jumlah minimum individu yang harus berpindah status kejadian agar uji berbalik dari p &lt; 0,05 menjadi p ≥ 0,05 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan satu demi satu kasus dari sel yang mendukung asosiasi ke sel berlawanan sambil mempertahankan total kelompok, lalu catat kapan p ≥ 0,05 [S1] (Agresti, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh (32, 8; 20, 40; X^2 = 20,94), diperlukan perpindahan banyak peserta sebelum hasil menjadi tidak signifikan (kesimpulan sangat kokoh). Sebaliknya, pada hasil p = 0,045 di sampel kecil, perpindahan 1 pasien saja dapat membalikkan keputusan. Latihan: hitung fragility index untuk tabel (14, 6; 7, 13).</p>
  <h4>Batas Cakupan</h4><p>Fragility index bukan ukuran efek pengganti, melainkan alat komunikasi ketangguhan hasil biner.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan kesadaran ketidakpastian yang matang.</p>
  <h4>Kesalahan umum</h4><p>Memandang hasil p = 0,049 pada sampel kecil memiliki ketangguhan kebijakan yang sama dengan p &lt; 0,0001 pada sampel besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Asosiasi Bersyarat, Tabel Tiga Arah, dan Kebijakan Publik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas cara pandang dari tabel dua arah ke tabel tiga arah (X, Y, Z) untuk mengungkap paradoks Simpson, memahami uji Cochran–Mantel–Haenszel, dan menerjemahkan bukti tabel ke keputusan kebijakan.</p>
  <details>
  <summary><h3>A. Struktur tabel tiga arah (X × Y × Z) dan tabel marginal vs parsial</h3></summary>
  <p><strong>Catatan:</strong> Menyusun data kategorik dengan satu peubah stratifikasi/kontrol Z ke dalam K buah strata tabel 2 × 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun data kategorik dengan satu peubah stratifikasi/kontrol Z ke dalam K buah strata tabel 2 × 2.</p>
  <h4>Poin bahasan</h4><p>Membedakan tabel parsial (berkondisi pada Z = k) dari tabel marginal (Z dijumlahkan/diabaikan).</p>
  <h4>Definisi &amp; notasi</h4><p>K strata tabel parsial 2 × 2 (indeks k = 1, …, K); tabel marginal diperoleh dengan Σ_k n_{ijk} [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa asosiasi di dalam setiap strata Z terlebih dahulu sebelum menggabungkan tabel menjadi satu tabel marginal.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan X = Perlakuan, Y = Kesembuhan, dan Z = Tingkat Keparahan (Ringan/Berat). Menggabungkan pasien ringan dan berat menghasilkan tabel marginal yang dapat menutupi efek sejati perlakuan. Latihan: hitung kembali tabel marginal dari dua buah tabel parsial 2 × 2 yang diketahui.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup satu peubah stratifikasi Z; kontrol multi-peubah secara simultan dibahas pada regresi logistik (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peringatan perancu pada Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data lintas strata tanpa menguji terlebih dahulu apakah Z bertindak sebagai perancu atau pemodifikasi efek.</p>
  </details>
  <details>
  <summary><h3>B. Paradoks Simpson: ketika arah asosiasi berbalik saat digabung</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan secara numerik bagaimana agregasi dua tabel parsial dapat membalik arah rasio peluang secara total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mendemonstrasikan secara numerik bagaimana agregasi dua tabel parsial dapat membalik arah rasio peluang secara total.</p>
  <h4>Poin bahasan</h4><p>Mengenali syarat terjadinya paradoks Simpson (ketidakseimbangan ukuran strata dan pengaruh kuat Z terhadap X dan Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Odds ratio parsial OR_{XY(k)} vs odds ratio marginal OR_{XY}; syarat perancu kuat [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tanda (arah &gt; 1 atau &lt; 1) seluruh OR parsial terhadap OR marginal. Jika keduanya berlawanan, periksa distribusi Z antar-kelompok X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus klasik penerimaan mahasiswa/pengobatan: Perlakuan A unggul di strata Ringan (90% vs 80%) DAN unggul di strata Berat (40% vs 30%), namun secara marginal tampak kalah karena mayoritas pasien Perlakuan A adalah kasus Berat. Latihan: verifikasi angka persentase pada contoh numerik 2 strata tersebut.</p>
  <h4>Batas Cakupan</h4><p>Keputusan memilih tabel parsial atau marginal tetap membutuhkan pemahaman kausal (apakah Z adalah perancu atau mediator).</p>
  <h4>Keterkaitan</h4><p>Salah satu wawasan paling krusial dalam literasi statistik kebijakan publik [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira paradoks Simpson adalah kesalahan hitung aritmetika, bukan konsekuensi bobot rata-rata tak seimbang.</p>
  </details>
  <details>
  <summary><h3>C. Uji Cochran–Mantel–Haenszel (CMH) untuk asosiasi bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan informasi dari K buah tabel parsial 2 × 2 untuk menguji independensi bersyarat X dan Y given Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menggabungkan informasi dari K buah tabel parsial 2 × 2 untuk menguji independensi bersyarat X dan Y given Z.</p>
  <h4>Poin bahasan</h4><p>Menghitung statistik uji CMH dan estimator odds ratio gabungan Mantel–Haenszel (OR_{MH}).</p>
  <h4>Definisi &amp; notasi</h4><p>CMH = [Σ_k (a_k − E(a_k))]^2 / Σ_k Var(a_k) ~ χ^2_1; OR_{MH} = Σ (a_k d_k / n_k) / Σ (b_k c_k / n_k) [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di tiap strata k, E(a_k) = r_{1k} c_{1k} / n_k dan Var(a_k) = r_{1k} r_{2k} c_{1k} c_{2k} / [n_k^2 (n_k − 1)]. CMH sangat kuat saat arah asosiasi konsisten di seluruh strata.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji CMH memungkinkan evaluasi efektivitas program pelatihan dengan mengontrol lokasi wilayah atau tingkat pendidikan awal sebagai strata Z. Latihan: hitung E(a_1) dan Var(a_1) untuk satu strata berisi (30, 10; 20, 40; n=100).</p>
  <h4>Batas Cakupan</h4><p>Jika arah asosiasi berlawanan tajam antar-strata (interaksi kuat), CMH bisa meniadakan diri dan uji homogenitas Breslow–Day perlu diperiksa.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat statistik resmi untuk mengatasi bias agregasi Subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Memakai OR_{MH} sebagai ringkasan tunggal saat nilai OR parsial pada strata 1 = 4,0 dan strata 2 = 0,25.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan perancu (confounding) dan modifikasi efek (interaksi)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua peran peubah ketiga Z saat menganalisis tabel terstratifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan dua peran peubah ketiga Z saat menganalisis tabel terstratifikasi.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi apakah OR antar-strata seragam (perancu) atau sangat berbeda (modifikasi efek).</p>
  <h4>Definisi &amp; notasi</h4><p>Homogenitas OR antar-strata (uji Breslow–Day); pelaporan OR terpisah bila terjadi interaksi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika OR parsial ≈ sama lintas strata namun berbeda jauh dari OR marginal, Z adalah perancu (laporkan OR_{MH}). Jika OR parsial berbeda tajam antar-strata, Z adalah pemodifikasi efek (laporkan OR masing-masing strata).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika program bimbingan belajar meningkatkan kelulusan dengan OR = 4,0 di sekolah pedesaan tetapi OR = 1,1 di sekolah perkotaan, kebijakan harus menargetkan wilayah pedesaan dan bukan merata-ratakan efeknya. Latihan: rangkum perbedaan implikasi kebijakan antara perancu dan interaksi.</p>
  <h4>Batas Cakupan</h4><p>Pengujian interaksi statistik formal multi-faktor diserahkan ke model log-linear dan logistik (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis CMH (Subbab 17C).</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua variabel ketiga sebagai 'interaksi' padahal sebenarnya hanya berbeda antara marginal dan gabungan.</p>
  </details>
  <details>
  <summary><h3>E. Menerjemahkan bukti tabel kontingensi ke keputusan kebijakan publik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis bagi analis kebijakan dalam menimbang besaran efek, biaya, keadilan, dan ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun panduan praktis bagi analis kebijakan dalam menimbang besaran efek, biaya, keadilan, dan ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Menilai apakah suatu perbedaan statistik layak menjadi dasar perubahan program atau intervensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka keputusan: signifikansi statistik (p) + signifikansi praktis (RD, RR, OR, V) + keterkaitan biaya &amp; ekuitas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa empat syarat sebelum membuat kebijakan: (1) validitas data dan independensi; (2) ketahanan terhadap perancu utama; (3) besarnya dampak absolut (RD/NNT); (4) transparansi keterbatasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perubahan prosedur layanan yang menurunkan keluhan sebesar RD = 0,5 poin persentase pada 50.000 pelanggan mungkin signifikan (p &lt; 0,01) tetapi perlu ditimbang terhadap biaya implementasi sistem baru. Latihan: tulis memo 150 kata menilai apakah intervensi dengan RD = 15% dan p = 0,002 layak diuji coba lebih lanjut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis biaya-manfaat ekonomi penuh (cost-benefit analysis).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum memasuki kajian kasus akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target kebijakan semata-mata dari 'nilai p harus &lt; 0,05' tanpa memeriksa RD atau interval kepercayaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Akhir: Tabel Silang Kepuasan Layanan Publik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh keterampilan buku—dari audit data, uji kebebasan, ukuran efek, sisaan, penggabungan kategori, hingga rekomendasi strategis—dalam satu kajian kasus kepuasan layanan publik (n = 400).</p>
  <details>
  <summary><h3>A. Profil survei kepuasan layanan dan audit kualitas data</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan latar belakang survei kepuasan pada 3 kanal layanan (Loket, Aplikasi, Telepon) dengan 4 tingkat kepuasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyajikan latar belakang survei kepuasan pada 3 kanal layanan (Loket, Aplikasi, Telepon) dengan 4 tingkat kepuasan.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel silang 3 × 4, memeriksa kehilangan data, serta memastikan keutuhan marginal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 3 × 4: kanal layanan (baris) vs kepuasan (Sangat Tidak Puas, Tidak Puas, Puas, Sangat Puas), n = 400 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan distribusi marginal tiap kanal dan pastikan responden tidak dihitung ganda jika memakai lebih dari satu kanal pada periode sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 420 kuesioner masuk, 20 tidak lengkap sehingga analisis dijalankan pada n = 400 (tingkat respons lengkap 95,2%). Latihan: susun daftar pertanyaan audit yang harus ditanyakan kepada tim pengumpul data terkait 20 responden yang tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi analisis kontingensi; perancangan kuesioner Likert berada di rumpun metodologi survei.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin pemeriksaan awal Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data responden yang sama dari kanal Loket dan Aplikasi seolah-olah dua orang terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi syarat Cochran dan keputusan penggabungan kategori</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah kategori 'Sangat Tidak Puas' berfrekuensi harapan terlalu kecil sehingga memerlukan pemeriksaan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa apakah kategori 'Sangat Tidak Puas' berfrekuensi harapan terlalu kecil sehingga memerlukan pemeriksaan ulang.</p>
  <h4>Poin bahasan</h4><p>Menghitung E_{ij} untuk tabel 3 × 4 dan membandingkan hasil sebelum vs sesudah penggabungan ordinal atau Monte Carlo.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan Cochran (Subbab 10A) vs penggabungan ordinal (Subbab 10D) vs Monte Carlo (Subbab 10E) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kategori 'Sangat Tidak Puas' menghasilkan beberapa sel E &lt; 5 (&gt; 20% sel), bandingkan nilai p Monte Carlo tabel 3 × 4 asli dengan uji Pearson tabel 3 × 3 hasil penggabungan 'Tidak Puas'.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan kategori ekstrem bawah pada skala kepuasan mempertahankan sifat ordinal dan memperbesar stabilitas seluruh E_{ij} ≥ 10. Latihan: laporkan kedua versi uji dalam catatan teknis agar tidak dituduh memanipulasi kategori.</p>
  <h4>Batas Cakupan</h4><p>Pertahankan data mentah 3 × 4 dalam lampiran untuk transparansi audit penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan kritis Bab 10 pada kasus dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris/kolom kategori 'Sangat Tidak Puas' dari dataset karena jumlahnya sedikit.</p>
  </details>
  <details>
  <summary><h3>C. Eksekusi uji keseragaman, G^2, Cramér's V, dan sisaan disesuaikan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan paket uji lengkap pada tabel kepuasan layanan dan menemukan kanal mana yang bermasalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menjalankan paket uji lengkap pada tabel kepuasan layanan dan menemukan kanal mana yang bermasalah.</p>
  <h4>Poin bahasan</h4><p>Menghitung X^2, G^2, df, nilai p, Cramér's V, dan sisaan disesuaikan r_{ij} dengan ambang Bonferroni.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 3 × 3 (df = 4) atau 3 × 4 (df = 6); ambang Bonferroni z* untuk 9 atau 12 sel [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan nilai |r_{ij}| dari terbesar ke terkecil dan tandai sel yang melampaui ambang z*.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil menunjukkan kanal Aplikasi unggul di kategori Puas/Sangat Puas, sedangkan kanal Telepon memiliki r_{ij} positif tinggi di kategori Tidak Puas (indikasi waktu tunggu atau kendala suara). Latihan: bandingkan visualisasi peta panas sisaan dengan diagram batang bertumpuk 100%.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyoroti hubungan kanal–kepuasan; belum mengontrol kompleksitas keluhan.</p>
  <h4>Keterkaitan</h4><p>Puncak integrasi Bab 5, 7, 8, 9, dan 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'kepuasan antar-kanal berbeda' tanpa menunjuk kanal spesifik dan arah perbedaannya.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan perancu: stratifikasi berdasarkan jenis urusan</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah rendahnya kepuasan pada kanal Telepon semata-mata karena warga menggunakannya untuk keluhan darurat/rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menguji apakah rendahnya kepuasan pada kanal Telepon semata-mata karena warga menggunakannya untuk keluhan darurat/rumit.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel parsial terpisah untuk urusan 'Informasi Sederhana' dan 'Keluhan Kompleks'.</p>
  <h4>Definisi &amp; notasi</h4><p>Stratifikasi (Bab 17A) dan evaluasi arah asosiasi per strata (Bab 17B–17D) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah profil kepuasan Aplikasi tetap mengungguli Telepon di dalam kedua strata jenis urusan secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada strata 'Keluhan Kompleks' kanal Telepon justru setara atau lebih baik dari Aplikasi, maka manajemen tidak boleh menutup jalur Telepon. Latihan: tuliskan risiko keputusan manajerial bila stratifikasi ini diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan mengapa analisis dua arah selalu perlu dicek terhadap konteks operasional.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kewaspadaan paradoks Simpson (Bab 17B).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengalihkan seluruh layanan Telepon ke Aplikasi hanya berdasarkan tabel marginal tanpa melihat jenis keluhan.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun laporan eksekutif dan lampiran teknis yang dapat diaudit</h3></summary>
  <p><strong>Catatan:</strong> Mengemas seluruh temuan kasus dalam dua lapis: ringkasan singkat untuk pimpinan dan lampiran tabel/rumus untuk auditor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu mengemas seluruh temuan kasus dalam dua lapis: ringkasan singkat untuk pimpinan dan lampiran tabel/rumus untuk auditor.</p>
  <h4>Poin bahasan</h4><p>Memisahkan narasi strategis berbasis dampak absolut dari rincian teknis X^2, G^2, dan sisaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur laporan: ringkasan eksekutif, metode &amp; batasan, hasil utama (visual + metrik efek), rekomendasi bertahap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahasa jelas tanpa jargon statistik berlebih di bagian depan; tempatkan E_{ij}, X^2, G^2, nilai p Monte Carlo, dan sisaan lengkap pada lampiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Menutup kasus dengan rekomendasi: lakukan perbaikan naskah panduan dan waktu tunggu di kanal Telepon khusus untuk urusan sederhana, serta pantau ulang kuartal berikutnya memakai uji homogenitas. Latihan: tulis ringkasan eksekutif 120 kata untuk direktur layanan.</p>
  <h4>Batas Cakupan</h4><p>Format ini dapat diadaptasi langsung untuk proyek portofolio analis data.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian studi kasus buku.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan keluaran mentah perangkat lunak ke halaman utama laporan eksekutif tanpa tafsir bisnis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Glosarium Terintegrasi, Peta Alur Keputusan, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta pemilihan uji kategorik, glosarium istilah baku Bahasa Indonesia–Inggris, serta daftar pustaka primer yang dirujuk secara konsisten di seluruh Bab 1–18.</p>
  <details>
  <summary><h3>A. Peta alur keputusan cepat pemilihan uji tabel kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan diagram teks terstruktur untuk memilih metode yang tepat dalam kurang dari satu menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan peta alur keputusan terstruktur untuk memilih metode uji tabel kontingensi yang tepat secara cepat.</p>
  <h4>Poin bahasan</h4><p>Menentukan uji resmi berdasarkan jumlah peubah, independensi observasi, skala ukur, ukuran sampel, dan syarat Cochran.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan cabang: 1 peubah (uji ketepatan) vs 2 peubah (kebebasan/keseragaman) vs berpasangan (McNemar) vs 3 arah (CMH) [S1] [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari (1) periksa independensi data; (2) periksa jumlah peubah; (3) periksa skala ordinal vs nominal; (4) periksa aturan Cochran (E_{ij}); (5) pilih statistik uji, ukuran efek, dan alat diagnosis sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 2 × 2 independen dengan E_{min} = 2,5 → langsung arahkan ke uji eksak Fisher + OR (dengan koreksi Haldane bila perlu). Latihan: uji peta alur ini pada 5 skenario acak dari buku kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Untuk respons biner dengan prediktor kontinu atau banyak prediktor sekaligus, beralihlah ke Buku 29 (Regresi Logistik).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–18 ke satu referensi cepat.</p>
  <h4>Kesalahan umum</h4><p>Memakai uji Pearson standar tanpa melewati simpul pemeriksaan independensi di langkah pertama.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium istilah baku Indonesia–Inggris dan simbol notasi</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan padanan istilah statistika kategorik beserta simbol notasi utama agar tidak terjadi ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menyeragamkan padanan istilah statistika kategorik beserta simbol notasi utama agar tidak terjadi ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Menggunakan notasi dan istilah yang konsisten di seluruh bab dan naskah turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol utama: O_{ij}, E_{ij}, n_{i+}, n_{+j}, n, π_{ij}, X^2, G^2, df, r_{ij}, RD, RR, OR, φ, V, λ, γ [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar istilah ini saat menerjemahkan keluaran perangkat lunak berbahasa Inggris (mis. observed/expected count, adjusted residual, continuity correction, likelihood ratio).</p>
  <h4>Contoh &amp; latihan</h4><p>Padanan baku: contingency table (tabel kontingensi), goodness-of-fit (ketepatan sebaran), homogeneity (keseragaman), degrees of freedom (derajat kebebasan), odds ratio (rasio peluang), confounding (perancu).</p>
  <h4>Batas Cakupan</h4><p>Istilah khusus regresi logistik (logit, deviance residual GLM) dirinci pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi editorial lintas cabang Statistika.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah 'rasio peluang' (odds ratio) dengan 'risiko relatif' (relative risk) dalam satu laporan.</p>
  </details>
  <details>
  <summary><h3>C. Panduan pelaporan standar APA dan reproduksibilitas komputasi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan templat singkat pelaporan statistik uji khi-kuadrat dan pemeriksaan reproduksibilitas skrip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memberikan templat singkat pelaporan statistik uji khi-kuadrat dan pemeriksaan reproduksibilitas skrip.</p>
  <h4>Poin bahasan</h4><p>Menulis kalimat laporan lengkap (statistik, df, n, p, ukuran efek, metode koreksi) beserta parameter perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Templat APA: χ^2(df, N = n) = X^2, p = ..., V = ...; dokumentasi seed Monte Carlo [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan catatan apakah koreksi Yates aktif, apakah nilai p dihitung eksak atau asimptotik, serta bagaimana data hilang ditangani.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kalimat standar: 'Uji kebebasan Pearson menunjukkan asosiasi yang bermakna antara keikutsertaan pelatihan dan kelulusan, χ^2(1, N = 100) = 20,94, p &lt; 0,001, φ = 0,46.' Latihan: tulis kalimat pelaporan standar untuk hasil kasus Bab 15.</p>
  <h4>Batas Cakupan</h4><p>Penyesuaian gaya jurnal spesifik mengikuti panduan penulis jurnal tujuan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek teknis penyajian Bab 11 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan 'p &lt; 0,05' tanpa mencantumkan statistik X^2, df, ukuran sampel N, maupun ukuran efek.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke buku lanjutan: regresi logistik dan analisis nonparametrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 28 di dalam rumpun 07 agar batas cakupan antar-buku tetap bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu memetakan posisi Buku 28 di dalam rumpun 07 agar batas cakupan antar-buku tetap bersih.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi kapan masalah data melampaui tabel kontingensi dan harus pindah ke Buku 29 atau metode nonparametrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta cakupan rumpun 07: tabel kontingensi (Buku 28) → regresi respons biner/logistik (Buku 29) → uji peringkat nonparametrik &amp; Bayes [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika prediktor bersifat kontinu (mis. usia atau pendapatan) atau terdapat banyak perancu sekaligus, gunakan regresi logistik (Buku 29) karena memotong peubah kontinu menjadi kategori membuang informasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah skor ujian 0–100 menjadi 'Tinggi/Rendah' hanya demi memakai uji khi-kuadrat mengurangi daya uji; lebih tepat memakai uji t atau regresi logistik dengan prediktor kontinu. Latihan: pilih buku lanjutan yang sesuai untuk 3 skenario riset baru.</p>
  <h4>Batas Cakupan</h4><p>Menghindari pengulangan materi Buku 29 dan rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menutup batas cakupan keseluruhan yang ditetapkan di awal berkas.</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh variabel numerik didiskretkan menjadi 2 kategori hanya agar dapat masuk tabel 2 × 2.</p>
  </details>
  <details>
  <summary><h3>E. Daftar pustaka primer dan keterlacakan sumber</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun seluruh rujukan primer yang mendukung teori, definisi, koreksi derajat kebebasan, dan pedoman praktik dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah menyelesaikan subbab ini, pembaca mampu menelusuri seluruh rujukan primer yang mendukung teori, definisi, koreksi derajat kebebasan, dan pedoman praktik dalam buku ini.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi identitas bibliografis (penulis, tahun, judul, penerbit/jurnal, ISBN/DOI, tautan) setiap sitasi [S1]–[S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kode rujukan [S1] Agresti (2019), [S2] Agresti (2013), [S3] Pearson (1900), [S4] Fisher (1922), [S5] Cochran (1954).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap klaim rumus dan ambang batas pada Bab 1–18 mengacu pada kode [S1]–[S5] yang dicantumkan lengkap di bawah ini tanpa tautan fiktif.</p>
  <h4>Contoh &amp; latihan</h4><p>[S1] Agresti, A. (2019). An Introduction to Categorical Data Analysis (3rd ed.). Wiley. ISBN 978-1-119-40526-9 (cetak/hardcover) / 978-1-119-40528-3 (e-book). https://www.wiley.com/en-us/shop/general-introductory-statistics/an-introduction-to-categorical-data-analysis-3rd-edition-p-9781119405283 — [S2] Agresti, A. (2013). Categorical Data Analysis (3rd ed.). Wiley. ISBN 978-0-470-46363-5. — [S3] Pearson, K. (1900). On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling. Philosophical Magazine, 50(302), 157–175. DOI: 10.1080/14786440009463897. — [S4] Fisher, R. A. (1922). On the interpretation of χ² from contingency tables, and the calculation of P. Journal of the Royal Statistical Society, 85(1), 87–94. DOI: 10.1111/j.2397-2335.1922.tb00768.x. — [S5] Cochran, W. G. (1954). Some methods for strengthening the common χ² tests. Biometrics, 10(4), 417–451. DOI: 10.2307/3001616.</p>
  <h4>Batas Cakupan</h4><p>Sumber sekunder blog tidak dipakai sebagai sandaran utama teori maupun rumus.</p>
  <h4>Keterkaitan</h4><p>Menyediakan fondasi keterlacakan bagi auditor AI dan penyunting naskah.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan daftar pustaka umum yang tidak pernah dirujuk di dalam subbab mana pun.</p>
  </details>
</details>

