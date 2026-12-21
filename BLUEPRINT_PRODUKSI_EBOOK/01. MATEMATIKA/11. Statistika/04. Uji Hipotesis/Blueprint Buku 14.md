<h1>Konsep Uji Hipotesis: Hipotesis Nol, Alternatif, dan Statistik Uji</h1>

<p><strong>Identitas Berkas:</strong> Bidang 01. Matematika &mdash; Cabang 11. Statistika &mdash; Kelompok 04. Uji Hipotesis &mdash; Blueprint Buku 14.</p>
<p><strong>Batas Cakupan:</strong> merumuskan hipotesis nol dan alternatif, memilih statistik uji, menentukan sebaran nol serta wilayah kritis, menjalankan prosedur pengujian tujuh langkah, menetapkan arah uji berdasarkan pertanyaan, serta mendiagnosis kesalahan perumusan melalui latihan dan kajian kasus terapan. Analisis formal kesalahan tipe I/tipe II, daya uji, dan penentuan ukuran sampel menjadi milik Buku 15; katalog prosedur uji rata-rata dan varians satu/dua sampel menjadi milik Buku 16; uji proporsi dan beda dua proporsi menjadi milik Buku 17; interpretasi mendalam nilai-<em>p</em>, signifikansi praktis, dan pengujian ganda menjadi milik Buku 18; penurunan analitis sebaran uji menjadi milik Buku 09.</p>

<h2>Daftar Bab Buku 14</h2>

<details>
<summary><h2>Bab 1: Gagasan uji hipotesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan kerangka berpikir uji hipotesis sebagai prosedur inferensi berbasis bukti sampel, sebelum masuk ke aturan formal perumusan hipotesis nol dan alternatif.</p>

  <details>
  <summary><h3>A. Logika pembuktian kontradiksi probabilistik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana uji hipotesis mengadaptasi bukti kontradiksi matematika ke dalam ketidakpastian sampel acak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mengapa klaim populasi tidak bisa dibuktikan langsung tanpa sensus, melainkan diuji lewat ketidakcocokan data terhadap asumsi sementara (Neyman & Pearson, 1933).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Perbedaan pembuktian deduktif absolut dengan inferensi induktif probabilistik.</li><li>Struktur penalaran: asumsikan klaim awal benar, amati penyimpangan sampel, evaluasi kelangkaannya.</li><li>Peran peluang ekor sebagai ukuran ketidakcocokan data terhadap model nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Hipotesis statistik</em> adalah pernyataan terukur mengenai parameter atau distribusi populasi. <em>Bukti sampel</em> direpresentasikan oleh vektor data acak $\mathbf{X} = (X_1, \dots, X_n)$ dari ruang sampel $\mathcal{X}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konseptual: (1) tetapkan dugaan awal $H_0$; (2) rumuskan model peluang $P_0$ ketika $H_0$ benar; (3) ukur penyimpangan realisasi $\mathbf{x}$; (4) simpulkan apakah $\mathbf{x}$ tergolong sangat langka di bawah $P_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji kekuatan tarik 25 sampel tali baja berlabel rata-rata 1.200 N. Jika rata-rata sampel 1.182 N dengan galat baku 7,5 N, penyimpangan $-2,40$ kali galat baku tergolong janggal apabila kekuatan sebenarnya tetap 1.200 N. Latihan: tuliskan penalaran kontradiksi serupa untuk uji umur pakai lampu LED berlabel 10.000 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas logika dasar inferensi uji. Perhitungan formal galat tipe I dan daya uji dibahas pada Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk menuju perumusan formal hipotesis nol pada Bab 2 dan seluruh buku ini. <em>Sumber rujukan:</em> Neyman &amp; Pearson (1933), hlm. 291–293 (prinsip bukti kontradiksi uji); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu sampel langka membuktikan secara mutlak bahwa klaim awal pasti salah; padahal peluang kecil hanya mengindikasikan ketidakcocokan data terhadap asumsi.</p>

  </details>

  <details>
  <summary><h3>B. Analogi pengadilan dan asas praduga tak bersalah</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan analogi hukum pidana untuk membedakan status quo dari bukti yang memberatkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi terdakwa tak bersalah ke status quo statistik sehingga pembaca memahami asimetri beban pembuktian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Padanan antara praduga tak bersalah dan asumsi awal yang dipertahankan hingga terbukti sebaliknya.</li><li>Padanan alat bukti di persidangan dengan observasi sampel acak terukur.</li><li>Mengapa putusan 'tidak terbukti bersalah' tidak identik dengan 'terbukti polos'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Asas asimetri pembuktian</em> menyatakan klaim status quo dilindungi sampai bukti sampel melampaui ambang keraguan wajar. Dalam notasi statistik, status awal dilambangkan $H_0$ dan tuntutan tandingan dilambangkan $H_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemetaan: identifikasi pihak pemegang status quo $\rightarrow$ tentukan pernyataan tuntutan baru $\rightarrow$ periksa apakah data melampaui ambang toleransi $\rightarrow$ putuskan menolak atau mempertahankan status quo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik baterai mengklaim rata-rata umur $\ge 12$ jam. Auditor bertindak sebagai penuntut yang harus mengumpulkan data bukti berlawanan sebelum menyimpulkan umur aktual kurang. Latihan: buat tabel pemetaan serupa untuk persetujuan obat baru terhadap plasebo.</p>

  <h4>Batas Cakupan</h4>
  <p>Analogi hukum berhenti pada intuisi beban pembuktian dan tidak mencakup fungsi kerugian finansial atau teori keputusan Bayesian.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 1A dan menjadi jembatan psikologis menuju penulisan formal $H_0$ di Bab 2. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.1 (kerangka keputusan awal); Neyman &amp; Pearson (1933), hlm. 297.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan putusan 'tidak cukup bukti menolak' dengan bukti positif bahwa klaim produsen benar sepenuhnya.</p>

  </details>

  <details>
  <summary><h3>C. Klaim populasi versus fakta sampel</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan pernyataan tentang parameter tak teramati dari angka ringkasan yang dihitung dari data.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian membedakan sasaran inferensi (parameter populasi) dari besaran observasi (statistik sampel) dalam kalimat masalah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Variabilitas sampel: mengapa rata-rata dua sampel independen hampir pasti berbeda.</li><li>Pemisahan simbol Yunani ($\mu, \sigma^2$) untuk populasi dan simbol Latin ($\bar{x}, s^2$) untuk sampel.</li><li>Risiko menarik kesimpulan populasi langsung dari perbandingan aritmetika sederhana tanpa uji.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter populasi $\theta \in \Theta$ bernilai tetap namun tidak diketahui, sedangkan statistik sampel $T(\mathbf{X})$ adalah peubah acak yang bergantung pada realisasi sampel $\mathbf{x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan klaim: (1) garis bawahi besaran yang menjadi objek klaim; (2) periksa apakah besaran tersebut merujuk seluruh populasi atau sebagian sampel; (3) terjemahkan ke simbol $\theta$ alih-alih $\hat{\theta}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang peneliti mengukur 30 mahasiswa dan mendapat rata-rata tinggi 168 cm, itu adalah fakta sampel $\bar{x}$, bukan parameter $\mu$. Latihan: klasifikasikan lima pernyataan berita ekonomi menjadi klaim parameter atau fakta sampel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pendugaan titik maupun selang kepercayaan yang telah dituntaskan pada rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan fondasi statistik deskriptif dan pendugaan sebagai pijakan langsung ke Bab 2 dan Bab 3. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.1 (parameter vs statistik); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hipotesis nol menggunakan $\bar{x}$ atau $\hat{p}$ karena bingung membedakan besaran terhitung dan parameter sasaran.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan uji hipotesis dengan pendugaan selang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan persoalan lebih tepat dijawab melalui uji keputusan dibandingkan rentang estimasi parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkontraskan tujuan inferensi biner (uji hipotesis) dengan kuantifikasi rentang nilai layak (selang kepercayaan) secara operasional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pertanyaan 'apakah berbeda dari target?' versus 'seberapa besar nilainya?'.</li><li>Keterkaitan dualitas antara selang kepercayaan dua arah dan uji dua sisi pada taraf $\alpha$ sama.</li><li>Kelebihan menyandingkan selang kepercayaan bersama hasil uji dalam laporan teknis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan tingkat $1-\alpha$ memuat semua nilai parameter $\theta_0$ yang tidak ditolak oleh uji dua arah bertaraf $\alpha$ (Casella & Berger, 2002, Bab 8–9).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih: pilih uji hipotesis bila keputusan biner terhadap standar tetap dibutuhkan (mis. lulus/gagal QC); pilih selang kepercayaan bila besarnya simpangan yang relevan bagi tindakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas kadar gula minuman 10 g per sajian. Selang kepercayaan 95% sebesar $[9,4; 10,8]$ g menunjukkan nilai 10 g masih berada dalam rentang wajar sehingga tidak ditolak pada uji dua arah $\alpha=0,05$. Latihan: tentukan inferensi paling tepat untuk tiga skenario teknik sipil dan pemasaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus konstruksi selang kepercayaan dari rumpun 03 maupun pembahasan mendalam ukuran efek di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif inferensi dari Buku 10–13 sebelum mengunci aturan uji formal pada Bab 6–8. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Bab 8–9 (dualitas uji &amp; selang kepercayaan); Montgomery &amp; Runger (2018), Seksi 9-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selang kepercayaan tidak berhubungan dengan uji hipotesis, padahal keduanya saling berkorespondensi pada taraf nyata yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Peran asumsi model probabilitas</h3></summary>

  <p><strong>Catatan:</strong> Menyadarkan pembaca bahwa setiap kesimpulan uji bergantung penuh pada validitas model data yang diasumsikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan komponen model peluang (pengambilan acak, independensi, keluarga distribusi) sebagai fondasi sahnya uji hipotesis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Syarat pengambilan sampel acak dan independensi antar-observasi ($X_i \perp X_j$).</li><li>Beda asumsi bentuk distribusi populasi dengan asumsi nilai parameter.</li><li>Implikasi bias seleksi dan autokorelasi terhadap keandalan nilai ambang uji.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji parametrik mengasumsikan $\mathbf{X} \sim F(\cdot; \theta)$ dengan keluarga $F$ diketahui (misalnya Normal) dan $\theta \in \Theta$ tidak diketahui (Montgomery & Runger, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek pra-uji: (1) periksa metode sampling; (2) periksa apakah observasi saling bebas; (3) tinjau histogram atau plot kuantil untuk mendeteksi pencilan ekstrem; (4) catat pelanggaran asumsi sebelum menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji rata-rata penjualan harian dari 30 hari berurutan dapat melanggar independensi bila terdapat pola musiman akhir pekan. Latihan: identifikasi satu potensi pelanggaran asumsi pada data survei daring sukarela.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian formal diagnostik normalitas dan metode nonparametrik diserahkan ke rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengawal mutu bagi seluruh perhitungan statistik uji pada Bab 4, Bab 5, dan Bab 8. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1 (asumsi model); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus distribusi Normal pada data yang diambil secara berkerumun atau sarat pencilan ekstrem tanpa pemeriksaan awal.</p>

  </details>

  <details>
  <summary><h3>F. Posisi buku ini di antara buku uji hipotesis lain</h3></summary>

  <p><strong>Catatan:</strong> Memetakan batas peran Buku 14 terhadap Buku 15, 16, 17, dan 18 agar pembaca mengikuti urutan belajar yang tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mengenali bagian mana yang diselesaikan di buku ini dan topik mana yang dilanjutkan di buku berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Buku 14: konsep dasar, perumusan $H_0$/$H_1$, pemilihan statistik uji, sebaran nol, wilayah kritis, prosedur 7 langkah.</li><li>Buku 15: galat tipe I/II, daya uji, dan ukuran sampel; Buku 16–17: katalog uji rata-rata, varians, dan proporsi.</li><li>Buku 18: tafsir mendalam nilai-$p$, signifikansi praktis, dan pengujian ganda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta dependensi: $\text{Buku 09 (sebaran)} \rightarrow \text{Buku 14 (konsep uji)} \rightarrow \text{Buku 15 (daya)} \rightarrow \text{Buku 16–17 (uji khusus)} \rightarrow \text{Buku 18 (tafsir)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai buku: selesaikan Bab 1–12 secara berurutan, latih Bab 13–14, lalu uji penguasaan pada studi terapan Bab 15 dan Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaca yang hendak menghitung ukuran sampel untuk daya uji 80% diarahkan ke Buku 15 setelah menuntaskan perumusan hipotesis di Buku 14. Latihan: petakan tiga pertanyaan riset Anda sendiri ke nomor buku yang paling sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab orientasi peta seri; tidak membahas rincian teknis tiap buku tetangga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup orientasi Bab 1 dan mencegah tumpang tindih ekspektasi pembaca di seluruh kelompok 04. Uji Hipotesis. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Bab 10 (peta alur uji hipotesis); Montgomery &amp; Runger (2018), Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke buku katalog uji khusus tanpa menguasai penempatan tanda kesetaraan dan aturan wilayah kritis di Buku 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pernyataan hipotesis nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah prinsip penyusunan hipotesis nol ($H_0$) yang sah secara matematis, baik berbentuk sederhana maupun majemuk, serta penempatan tanda kesetaraan.</p>

  <details>
  <summary><h3>A. Prinsip status quo dan tanda kesetaraan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aturan baku bahwa tanda sama dengan ($=$, $\le$, atau $\ge$) selalu melekat pada hipotesis nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan teoretis mengapa titik batas kesetaraan diperlukan guna menghitung sebaran peluang rujukan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Makna 'tidak ada efek', 'tidak ada perubahan', atau 'sesuai spesifikasi'.</li><li>Alasan matematis: sebaran nol tunggal membutuhkan nilai batas $\theta_0$ eksplisit.</li><li>Bentuk tiga variasi sah: $H_0: \theta = \theta_0$, $H_0: \theta \le \theta_0$, dan $H_0: \theta \ge \theta_0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $H_0$ melambangkan <em>null hypothesis</em>; $\theta_0$ adalah nilai numerik tetap acuan (misalnya $\mu_0 = 500$ mL). Titik $\theta = \theta_0$ disebut nilai batas nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: identifikasi angka standar $\theta_0$ $\rightarrow$ pastikan klaim pemeliharaan status quo memuat kemungkinan sama dengan $\rightarrow$ tulis tanda $=$, $\le$, atau $\ge$ sesuai konteks uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: standar kadar air gabah maksimal 14% ditulis $H_0: \mu \le 14$ bila posisi awal menganggap produksi sudah memenuhi syarat. Latihan: revisi pernyataan $H_0: \mu < 14$ agar memuat tanda kesetaraan yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan taraf nyata atau konstruksi wilayah kritis yang diuraikan pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 1 dengan memformalkan sisi pertama pasangan hipotesis sebelum Bab 3. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.1 (definisi ruang parameter nol); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ketaksamaan ketat ($<$ atau $>$) pada $H_0$ sehingga sebaran rujukan pada titik batas menjadi tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>B. Hipotesis nol sederhana versus majemuk</h3></summary>

  <p><strong>Catatan:</strong> Membedakan hipotesis nol yang mengunci satu distribusi penuh dari yang mencakup himpunan parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan pernyataan nol ke dalam kategori sederhana (<em>simple</em>) dan majemuk (<em>composite</em>) berdasarkan jumlah titik parameter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Definisi nol sederhana: satu nilai parameter tunggal yang sepenuhnya menentukan distribusi.</li><li>Definisi nol majemuk: himpunan lebih dari satu nilai parameter (misalnya interval setengah garis).</li><li>Cara menetapkan distribusi terburuk (<em>least favorable</em>) pada batas $\theta_0$ saat menguji nol majemuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\Theta_0 = \{\theta_0\}$ tunggal, $H_0$ disebut <em>sederhana</em>. Jika $|\Theta_0| > 1$ (misalnya $\Theta_0 = (-\infty, \theta_0]$), $H_0$ disebut <em>majemuk</em> (Hogg, McKean & Craig, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji klasifikasi: (1) tuliskan ruang parameter nol $\Theta_0$; (2) hitung apakah $\Theta_0$ hanya memuat satu vektor parameter lengkap; (3) periksa adanya parameter pengganggu seperti $\sigma$ yang tidak diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H_0: \mu = 10$ dengan $\sigma = 2$ diketahui adalah sederhana; $H_0: \mu \le 10$ adalah majemuk. Latihan: klasifikasikan empat pasangan hipotesis dengan variasi status $\sigma$ diketahui dan tak diketahui.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti teoretis Lemma Neyman-Pearson untuk uji optimal sederhana berada di luar cakupan Buku 14 (dibahas lanjut di inferensi matematis).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pemahaman tentang penetapan sebaran rujukan nol di Bab 5. <em>Sumber rujukan:</em> Hogg, McKean &amp; Craig (2019), Seksi 4.5 &amp; 8.1 (hipotesis sederhana vs majemuk); Neyman &amp; Pearson (1933), hlm. 293.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $H_0: \mu = 10$ otomatis sederhana padahal parameter ragam $\sigma^2$ masih belum ditentukan.</p>

  </details>

  <details>
  <summary><h3>C. Merumuskan nol pada parameter tunggal</h3></summary>

  <p><strong>Catatan:</strong> Menulis pernyataan $H_0$ yang presisi untuk parameter rata-rata, proporsi, dan varians satu populasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penggunaan simbol parameter baku dan satuan yang cocok untuk tiga jenis parameter populasi utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Rumusan untuk nilai tengah populasi ($\mu = \mu_0$).</li><li>Rumusan untuk proporsi kejadian biner ($p = p_0$).</li><li>Rumusan untuk keseragaman/ragam populasi ($\sigma^2 = \sigma_0^2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $\mu$ (rata-rata, satuan data asli), $p$ (proporsi, dimensi $0 \le p \le 1$), dan $\sigma^2$ (varians, kuadrat satuan data asli). Nilai acuan diberi indeks bawah $0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan jenis variabel respons (kontinu vs kategorik biner); (2) pilih parameter yang sesuai pertanyaan (lokasi, peluang sukses, atau sebaran); (3) tulis $H_0$ lengkap dengan satuan deskripsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu tunggu layanan bank ditargetkan 8 menit ditulis $H_0: \mu = 8$ menit; proporsi barang cacat target 2% ditulis $H_0: p = 0,02$. Latihan: susun $H_0$ beserta satuannya untuk diameter pipa, tingkat konversi iklan, dan kestabilan suhu oven.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog prosedur hitung uji rata-rata/varians menjadi milik Buku 16 dan uji proporsi milik Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi notasi seragam yang dipakai ulang pada latihan Bab 13 dan studi kasus Bab 15 serta Bab 18. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2 s.d. 9-5 (parameter tunggal); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.2–10.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $p = 2\%$ sebagai $p = 2$ dalam rumus uji alih-alih desimal $0,02$, atau mencampur $\sigma$ dengan $\sigma^2$.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan posisi beban pembuktian</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana konteks risiko menentukan klaim mana yang sebaiknya menempati posisi $H_0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkaji strategi penempatan klaim awal antara produsen, regulator, dan peneliti agar beban pembuktian selaras tujuan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sudut pandang peneliti baru: menempatkan 'tidak ada perbedaan' pada $H_0$.</li><li>Sudut pandang pengawas mutu: menempatkan klaim kepatuhan produsen sebagai $H_0$ yang diuji.</li><li>Hubungan antara kehati-hatian mengubah kebijakan dengan perlindungan $H_0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban pembuktian selalu dipikul oleh $H_1$; keputusan berubah dari status quo hanya terjadi apabila data melampaui batas penolakan $H_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan: (1) tanyakan 'apa akibatnya bila saya salah bertindak?'; (2) identifikasi klaim yang ingin dibuktikan dengan bukti kuat; (3) tempatkan klaim tersebut pada $H_1$ dan lawan logisnya pada $H_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam audit keamanan obat, peneliti menempatkan 'obat tidak efektif' di $H_0$ sehingga obat baru hanya diizinkan bila bukti efektivitas ($H_1$) benar-benar kuat. Latihan: tentukan posisi $H_0$ untuk persetujuan bahan tambahan pangan baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis biaya kerugian moneter akibat salah tolak atau gagal tolak diulas rinci di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan logika hukum Subbab 1B dengan pemilihan arah uji di Bab 10. <em>Sumber rujukan:</em> Neyman &amp; Pearson (1933), hlm. 297 (beban pembuktian status quo); Montgomery &amp; Runger (2018), Seksi 9-1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan klaim yang ingin 'dipromosikan' ke dalam $H_0$ lalu memperlakukan ketiadaan bukti penolakan sebagai pengesahan.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria pernyataan nol yang dapat diuji</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan pernyataan kualitatif yang kabur dari hipotesis nol yang memenuhi syarat operasional dan falsifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan standar kejelasan, ketepatan numerik, dan keterukuran sebelum hipotesis nol dibawa ke tahap pengumpulan data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Syarat keterukuran: parameter terdefinisi pada populasi jelas dan rentang waktu spesifik.</li><li>Syarat falsifiabilitas: ada kemungkinan hasil sampel yang dapat menolak $H_0$.</li><li>Memperbaiki pernyataan kabur menjadi rumusan kuantitatif teruji.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan nol sah memenuhi: $\Theta_0 \subset \Theta$, $\Theta_0 \neq \emptyset$, dan $\Theta_0 \neq \Theta$ (tidak trivial). Klaim tanpa angka pembanding atau definisi populasi bukan hipotesis statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan: (1) dapatkah parameter dihitung bila seluruh populasi tersedia? (2) apakah ada nilai $\theta_0$ eksplisit? (3) apakah data tandingan dapat dirancang?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'kualitas pelayanan rumah sakit sangat baik' tidak dapat diuji; ubah menjadi $H_0: \mu \ge 85$ pada skor kepuasan pasien skala 0–100. Latihan: perbaiki tiga kalimat klaim pemasaran abstrak menjadi $H_0$ terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kuesioner maupun teknik pengukuran psikometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan jaminan mutu sebelum menyandingkan $H_0$ dengan $H_1$ pada Bab 3. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.1 (partisi ruang parameter); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat pernyataan nol yang selalu benar untuk semua data sehingga tidak pernah mungkin ditolak oleh bukti apa pun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pernyataan hipotesis alternatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengatur perumusan hipotesis alternatif ($H_1$ atau $H_a$) sebagai representasi klaim tandingan yang saling asing terhadap hipotesis nol.</p>

  <details>
  <summary><h3>A. Peran hipotesis alternatif sebagai klaim tandingan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fungsi $H_1$ dalam memandu arah deteksi penyimpangan dan menyusun kesimpulan penelitian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa $H_1$ mencerminkan efek, perubahan, atau pelanggaran standar yang hendak dideteksi dari data sampel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hubungan antara pertanyaan penelitian utama dan perumusan $H_1$.</li><li>Penggunaan notasi $H_1$ dan $H_a$ secara konsisten dalam literatur statistika.</li><li>Mengapa kesimpulan praktis sering dinyatakan dalam bentuk 'cukup bukti mendukung $H_1$'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Hipotesis alternatif</em> ($H_1$ atau $H_a$) menyatakan bahwa parameter berada pada ruang komplemen $\Theta_1 \subseteq \Theta \setminus \Theta_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis tujuan pembuktian peneliti dalam satu kalimat aktif; (2) ubah kata kerja perbedaan ('lebih besar', 'kurang dari', 'berbeda') menjadi ketaksamaan ketat; (3) nyatakan dalam simbol parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila peneliti menduga pupuk baru menaikkan hasil panen di atas 5 ton/ha, maka $H_1: \mu > 5$. Latihan: identifikasi klaim penelitian dari dua abstrak jurnal pendidikan singkat dan tulis $H_1$-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan besar efek minimum atau daya statistik di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 untuk melengkapi pasangan hipotesis formal. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.1 (komplemen hipotesis alternatif); Montgomery &amp; Runger (2018), Seksi 9-1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda sama dengan pada $H_1$, padahal $H_1$ dirancang untuk memuat pernyataan perubahan atau ketidaksetaraan.</p>

  </details>

  <details>
  <summary><h3>B. Alternatif sederhana dan alternatif majemuk</h3></summary>

  <p><strong>Catatan:</strong> Membedakan skenario tandingan titik tunggal dari skenario tandingan satu arah atau dua arah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali konsekuensi bentuk $\Theta_1$ terhadap rancangan wilayah kritis pada Bab 6 dan Bab 9.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Alternatif titik ($H_1: \theta = \theta_1$) dalam konteks teori dan perbandingan mesin.</li><li>Alternatif satu arah ($H_1: \theta > \theta_0$ atau $H_1: \theta < \theta_0$).</li><li>Alternatif dua arah ($H_1: \theta \neq \theta_0$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\Theta_1 = \{\theta_1\}$ tunggal, $H_1$ bersifat sederhana. Bentuk $>$, $<$, atau $\neq$ menghasilkan $\Theta_1$ majemuk yang tak berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan cepat: gunakan $\neq$ bila arah perubahan belum diketahui atau kedua arah penting; gunakan $>$ atau $<$ hanya bila teori/regulasi mengkhususkan satu arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ketelitian pengisian bensin memerlukan deteksi kelebihan maupun kekurangan sehingga $H_1: \mu \neq 1,000$ liter. Latihan: klasifikasikan lima rumusan $H_1$ menjadi sederhana, satu arah, atau dua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencarian uji seragam paling kuasa (UMP) untuk alternatif majemuk tidak diuraikan pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan uji satu sisi dan dua sisi pada Bab 9. <em>Sumber rujukan:</em> Hogg, McKean &amp; Craig (2019), Seksi 8.1 (alternatif titik vs arah); Neyman &amp; Pearson (1933), hlm. 297–298.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis alternatif titik sembarang $\mu = 105$ tanpa alasan teoretis padahal maksudnya hanya menguji $\mu > 100$.</p>

  </details>

  <details>
  <summary><h3>C. Syarat saling eksklusif terhadap hipotesis nol</h3></summary>

  <p><strong>Catatan:</strong> Memastikan pasangan $H_0$ dan $H_1$ tidak memiliki irisan parameter sehingga setiap hasil berada di satu posisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan partisi ruang parameter agar tidak ada celah nilai yang hilang atau tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Aturan $\Theta_0 \cap \Theta_1 = \emptyset$ (tidak saling tumpang tindih).</li><li>Aturan kelengkapan $\Theta_0 \cup \Theta_1 = \Theta$ pada pasangan baku uji dua atau satu arah.</li><li>Memperbaiki pasangan cacat yang membiarkan nilai tertentu tak tergolong ke mana pun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan hipotesis standar memartisi ruang parameter $\Theta$: misalnya $H_0: \mu \le \mu_0$ dan $H_1: \mu > \mu_0$ memenuhi $\Theta_0 \cap \Theta_1 = \emptyset$ serta $\Theta_0 \cup \Theta_1 = \mathbb{R}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek pasangan: (1) periksa apakah ada angka yang memenuhi keduanya; (2) periksa apakah ada angka sah yang tidak memenuhi keduanya; (3) pastikan tanda batas berada di $H_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cacat: $H_0: \mu = 50$ dan $H_1: \mu > 50$ meninggalkan daerah $\mu < 50$ tanpa cakupan; revisi menjadi $H_0: \mu \le 50$ lawan $H_1: \mu > 50$ (atau nyatakan eksplisit domain $\mu \ge 50$). Latihan: perbaiki tiga pasangan hipotesis tumpang tindih.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kesetaraan (<em>equivalence testing</em>) dengan interval nol $\theta \in [\theta_L, \theta_U]$ hanya disebut sebagai catatan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan logika sebelum melangkah ke Bab 4 dan Bab 12. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.1 (partisi saling asing); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pasangan $H_0: \mu \ge 20$ dan $H_1: \mu \le 20$ yang membuat titik $\mu = 20$ masuk ke kedua hipotesis sekaligus.</p>

  </details>

  <details>
  <summary><h3>D. Menerjemahkan kalimat masalah ke simbol alternatif</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan frasa bahasa Indonesia sehari-hari dan teknis dengan operator ketaksamaan yang tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kamus terjemahan frase verbal ('setidaknya', 'melampaui', 'berubah', 'tidak sama') ke notasi simbolik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Padanan kata 'melebihi', 'meningkat', 'lebih cepat' untuk arah kanan/kiri sesuai definisi variabel.</li><li>Padanan kata 'kurang dari', 'menurun', 'lebih rendah'.</li><li>Padanan kata 'berbeda', 'menyimpang', 'tidak sesuai target'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah simbol bergantung pada makna skala variabel. Misalnya, 'lebih cepat' dalam waktu tempuh ($t$) berarti waktu lebih kecil ($\mu < \mu_0$), bukan lebih besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) definisikan variabel dan satuannya terlebih dahulu; (2) tandai kata kunci perubahan; (3) cek apakah perubahan itu memperbesar atau memperkecil angka variabel; (4) tulis simbol $H_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim bahwa proses baru mempercepat waktu pengeringan di bawah 45 menit diterjemahkan $H_1: \mu < 45$ menit. Latihan: terjemahkan enam soal cerita dengan skala waktu, biaya, dan skor ke pasangan $H_0$/$H_1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk klaim satu parameter tunggal; tidak mencakup hipotesis interaksi multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung bagi Bab 10 dan Bab 13. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.2 (perumusan soal cerita); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaitkan kata 'lebih baik' secara mekanis dengan tanda '$>$' tanpa memperhatikan apakah nilai rendah justru lebih baik (mis. waktu tunggu atau cacat produk).</p>

  </details>

  <details>
  <summary><h3>E. Keselarasan alternatif dengan tujuan keputusan</h3></summary>

  <p><strong>Catatan:</strong> Menjaga agar rumusan $H_1$ benar-benar menjawab kebutuhan praktis yang melatarbelakangi studi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah menolak $H_0$ demi $H_1$ memberikan informasi yang dapat ditindaklanjuti secara operasional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyambungkan ruang $\Theta_1$ dengan konsekuensi tindakan dunia nyata.</li><li>Membedakan perubahan arah yang bernilai guna dari penyimpangan yang tak relevan.</li><li>Menghindari penulisan $H_1$ yang terlalu sempit atau terlalu luas terhadap tujuan audit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relevansi operasional menuntut bahwa setiap nilai $\theta \in \Theta_1$ sejalan dengan keputusan alternatif $d_1$ yang dipilih bila $H_0$ ditolak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan: (1) bayangkan data menghasilkan penolakan $H_0$; (2) tanyakan keputusan apa yang akan diambil; (3) pastikan keputusan tersebut konsisten dengan seluruh ruang $\Theta_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagian kendali mutu hanya akan mengganti pemasok jika kadar cacat terbukti melebihi 3%, sehingga $H_1: p > 0,03$ lebih selaras daripada $H_1: p \neq 0,03$. Latihan: sesuaikan rumusan $H_1$ untuk dua skenario keputusan rumah sakit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kuantifikasi utilitas finansial maupun uji non-inferioritas klinis rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3 dengan aplikasi dunia nyata di Bab 17 dan Bab 18. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.1 (tujuan keputusan praktis); Wasserstein &amp; Lazar (2016), Prinsip 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji dua arah karena kebiasaan perangkat lunak padahal masalah keputusan praktis bersifat sepihak tegas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Memilih statistik uji</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas prinsip pemilihan statistik uji sebagai fungsi ringkas data yang mampu memisahkan sinyal dari derau acak di bawah $H_0$.</p>

  <details>
  <summary><h3>A. Fungsi pengurang data dari sampel ke satu angka</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana statistik uji memadatkan vektor data berukuran $n$ menjadi satu nilai ukur tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep statistik uji sebagai fungsi terukur dari sampel acak tanpa bergantung pada parameter yang tidak diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Konsep reduksi dimensi dari $(X_1, \dots, X_n)$ menjadi skalar $T$.</li><li>Sifat informasi relevan: statistik yang baik menangkap selisih estimasi terhadap nilai nol relatif terhadap galat baku.</li><li>Pengantar ide statistik cukup (<em>sufficient statistic</em>) secara intuitif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Statistik uji</em> adalah fungsi $T = T(X_1, \dots, X_n)$ yang dapat dihitung sepenuhnya dari data sampel dan konstanta yang ditetapkan di $H_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk umum rasio sinyal-derau: $T = \frac{\text{penduga} - \text{nilai nol}}{\text{galat baku penduga}}$. Hitung pembilang sebagai penyimpangan dan penyebut sebagai ukuran variasi sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\bar{x} = 10,08$, $\mu_0 = 10,00$, dan $SE = 0,04$, rasio sinyal-derau menghasilkan $T = (10,08 - 10,00)/0,04 = 2,00$. Latihan: hitung nilai rasio serupa untuk dua himpunan nilai $\bar{x}$ berbeda dan tafsirkan besarnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan aljabar teorema faktorisasi Neyman-Fisher untuk statistik cukup berada di luar cakupan Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data mentah dengan pemetaan sebaran rujukan pada Bab 5. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 6.2 (statistik cukup) &amp; 8.1; Hogg, McKean &amp; Craig (2019), Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan parameter populasi tak diketahui (seperti $\sigma$ asli) ke dalam rumus akhir yang seharusnya dihitung dari data.</p>

  </details>

  <details>
  <summary><h3>B. Syarat pivot di bawah hipotesis nol</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan alasan statistik uji dirancang agar distribusinya di bawah $H_0$ bebas dari parameter pengganggu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan sifat besaran pivot (<em>pivotal quantity</em>) yang memungkinkan penggunaan tabel distribusi baku universal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Definisi konseptual pivot: sebaran probabilitas yang tetap sama meski skala satuan data berubah.</li><li>Contoh normalisasi $\bar{X}$ menjadi $Z$ atau $t$ sehingga tidak bergantung pada $\mu_0$ maupun $\sigma$.</li><li>Alasan efisiensi tabel dan perbandingan lintas studi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran $Q(\mathbf{X}; \theta_0)$ bersifat pivot di bawah $H_0$ apabila distribusi peluangnya tidak lagi bergantung pada parameter yang tidak diketahui (Casella & Berger, 2002).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek pivot: (1) identifikasi parameter sasaran dan parameter pengganggu; (2) periksa apakah pembagian oleh $\sigma$ atau $s$ menghilangkan ketergantungan skala; (3) pastikan sebaran akhir terdaftar (Normal baku, $t$, atau $\chi^2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih $\bar{X} - \mu_0$ bergantung pada satuan gram atau kilogram, tetapi $(\bar{X} - \mu_0)/(s/\sqrt{n})$ bebas satuan dan mengikuti sebaran $t_{n-1}$. Latihan: ubah satuan dari meter ke sentimeter dan buktikan nilai $T$ tidak berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi pivot asimtotik kompleks seperti uji skor Rao atau uji rasio likelihood umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4A dan mempermudah pembacaan titik kritis di Bab 6. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 9.2 (besaran pivot); Hogg, McKean &amp; Craig (2019), Seksi 4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan selisih mentah $\bar{x} - \mu_0$ tanpa menstandarkannya dengan galat baku sehingga skala variabilitas diabaikan.</p>

  </details>

  <details>
  <summary><h3>C. Pencocokan skala pengukuran dan desain sampel</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kriteria pemilihan statistik uji berdasarkan jenis variabel serta cara pengambilan sampel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan variabel kontinu, biner, dan varians ke keluarga statistik uji yang relevan tanpa mengulang katalog rinci Buku 16–17.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Skala rasio/interval (data numerik kontinu) untuk uji lokasi atau keragaman.</li><li>Skala nominal biner (sukses/gagal) untuk uji proporsi.</li><li>Pengaruh desain satu sampel versus dua sampel (bebas atau berpasangan).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan indikator: rata-rata kontinu ($\mu$) $\rightarrow$ keluarga $Z/t$; proporsi biner ($p$) $\rightarrow$ hampiran $Z$ proporsi atau Binomial eksak; varians ($\sigma^2$) $\rightarrow$ keluarga $\chi^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemetaan: (1) identifikasi tipe variabel respons; (2) tentukan parameter target; (3) cek jumlah kelompok sampel dan sifat ketergantungannya; (4) pilih keluarga statistik uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencatat status 'cacat/tidak cacat' pada 100 bohlam memerlukan statistik uji proporsi, bukan statistik rata-rata kontinu. Latihan: pasangkan empat desain riset ringkas dengan jenis statistik uji yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus lengkap dan varian dua sampel dibahas tuntas pada Buku 16 dan Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan awal yang kelak disintesiskan ulang dalam peta pemilihan uji di Buku 18. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Bab 10 (pemilihan jenis uji); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan statistik uji rata-rata kontinu pada data kategori ordinal tanpa mempertimbangkan asumsi interval.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan konseptual statistik Z, t, dan khi-kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan fungsi dasar tiga keluarga statistik uji paling umum dalam statistika dasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi intuisi geometris dan peran masing-masing dari ketiga statistik tanpa memasukkannya sebagai katalog komputasi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Statistik $Z$: mengukur simpangan rata-rata/proporsi dengan simpangan baku populasi diketahui atau ukuran sampel besar.</li><li>Statistik $t$: menggantikan $\sigma$ dengan $s$ sehingga mengakomodasi ketidakpastian tambahan lewat ekor lebih tebal.</li><li>Statistik $\chi^2$: membandingkan variabilitas sampel terhadap varians target pada domain non-negatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kanonik satu sampel: $Z = \frac{\bar{X}-\mu_0}{\sigma/\sqrt{n}}$, $t = \frac{\bar{X}-\mu_0}{s/\sqrt{n}}$, dan $\chi^2 = \frac{(n-1)S^2}{\sigma_0^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilah: ketahui apakah $\sigma$ diketahui ($Z$ vs $t$) serta apakah parameter yang diuji adalah pusat lokasi ($Z/t$) atau keragaman ($\chi^2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji stabilitas berat isi kemasan (bukan rata-ratanya), besaran yang relevan ialah $(n-1)s^2/\sigma_0^2$ bersebaran $\chi^2$. Latihan: pilih di antara $Z$, $t$, atau $\chi^2$ untuk tiga situasi pengukuran laboratorium.</p>

  <h4>Batas Cakupan</h4>
  <p>Asal-usul penurunan matematis sebaran $Z$, $t$, dan $\chi^2$ menjadi milik Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan contoh terhitung di Bab 8, Bab 14, dan Bab 15. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2, 9-3, &amp; 9-4 (statistik Z, t, khi-kuadrat); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tabel $Z$ untuk sampel kecil ($n = 12$) saat $\sigma$ diganti dengan simpangan baku sampel $s$.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pra-syarat sebelum menghitung uji</h3></summary>

  <p><strong>Catatan:</strong> Mengharuskan validasi kondisi teknis data sebelum memilih dan menghitung nilai statistik uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan protokol singkat memeriksa normalitas, ukuran sampel, dan independensi agar hasil statistik uji sah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pemeriksaan ukuran sampel $n$ dan keberadaan pencilan.</li><li>Pengecekan aturan praktis hampiran normal untuk data biner ($np_0 \ge 10$ dan $n(1-p_0) \ge 10$, atau ambang buku teks standar).</li><li>Kapan harus menunda uji parametrik karena asumsi tidak terpenuhi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pra-syarat dasar: sampel acak sederhana (independen), variabel terdefinisi konsisten, serta syarat bentuk distribusi sesuai statistik yang dipilih (NIST/SEMATECH, Seksi 7.1.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 4 titik: (1) sampling acak? (2) observasi independen? (3) bentuk distribusi/ukuran sampel mencukupi? (4) parameter pengganggu diketahui atau diduga?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n = 20$ dan $p_0 = 0,10$, nilai $np_0 = 2 < 10$ sehingga hampiran Normal bagi statistik $Z$ proporsi tidak layak dipakai. Latihan: evaluasi kelayakan tiga dataset ringkas berdasarkan checklist 4 titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif nonparametrik bila syarat gagal terpenuhi diserahkan pada rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi bekal sebelum mempelajari distribusi statistik uji di Bab 5. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (cek pra-syarat); Montgomery &amp; Runger (2018), Seksi 9-5 (uji proporsi).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menekan tombol hitung pada perangkat lunak tanpa memeriksa apakah syarat ukuran sampel atau normalitas terpenuhi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sebaran statistik uji di bawah hipotesis nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada distribusi probabilitas rujukan yang berlaku bagi statistik uji ketika hipotesis nol diasumsikan benar.</p>

  <details>
  <summary><h3>A. Konstruksi kurva distribusi rujukan nol</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep distribusi statistik uji yang lahir dari simulasi ulang pengambilan sampel saat $H_0$ benar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun intuisi frekuensi jangka panjang: jika $H_0$ benar dan sampel ditarik berulang kali, histogram nilai $T$ membentuk sebaran nol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Makna 'berlaku di bawah $H_0$' sebagai skenario acuan hipotetis.</li><li>Hubungan antara distribusi sampling penduga dan distribusi statistik uji terstandar.</li><li>Visualisasi kepadatan peluang pusat (nilai umum) dan ekor (nilai langka).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Distribusi nol</em> dilambangkan $F_0(t) = P(T \le t \mid H_0)$ dengan fungsi kepekatan peluang $f_0(t)$ untuk kasus kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bayangkan: (1) fiksasi parameter pada $\theta_0$; (2) tarik 10.000 sampel independen ukuran $n$; (3) hitung $T$ untuk tiap sampel; (4) plot sebaran frekuensi hasilnya untuk melihat kurva $f_0(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\mu_0 = 50$ dan $\sigma = 10$ dengan $n = 25$, sebaran nilai $Z$ dari pengulangan tak terhingga akan memusat di 0 dengan simpangan baku 1. Latihan: jelaskan secara verbal bagaimana rupa sebaran $T$ bila sampel ditarik dari populasi dengan $\mu = 56$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema limit pusat secara matematis (milik cabang Probabilitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi statistik uji di Bab 4 dengan penentuan batas wilayah kritis di Bab 6. <em>Sumber rujukan:</em> Hogg, McKean &amp; Craig (2019), Seksi 4.5 (sebaran rujukan nol); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira distribusi nol adalah distribusi data mentah $X_i$ alih-alih distribusi statistik uji $T$ yang diringkas dari sampel.</p>

  </details>

  <details>
  <summary><h3>B. Peran nilai batas parameter dalam memusatkan kurva</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana penetapan nilai $\theta_0$ menggeser pusat kurva distribusi sebelum atau sesudah standardisasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan sifat bahwa hipotesis majemuk dievaluasi pada titik batas $\theta = \theta_0$ yang paling dekat dengan $H_1$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kurva skala asli ($\bar{X}$) berpusat di $\mu_0$ sedangkan kurva baku ($Z, t$) berpusat di 0.</li><li>Prinsip titik batas konservatif (<em>least favorable</em>) untuk $H_0: \mu \le \mu_0$.</li><li>Mengapa menggeser $\mu_0$ mengubah batas tolak asli tanpa mengubah titik kritis baku.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $H_0: \mu \le \mu_0$, probabilitas menolak $H_0$ mencapai maksimum pada titik batas $\mu = \mu_0$ (Walpole et al., 2012, Bab 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan titik batas $\theta_0$ dari pernyataan $H_0$; (2) susun kurva $f_0$ pada titik batas tersebut; (3) perhatikan bahwa nilai di dalam interior $H_0$ menghasilkan ekor penolakan lebih kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $H_0: \mu \le 100$ lawan $H_1: \mu > 100$, kita memusatkan sebaran nol di $\mu_0 = 100$ karena jika $\mu$ sebenarnya 95, peluang munculnya $\bar{x}$ ekstrem kanan jauh lebih kecil. Latihan: sketsa perbandingan posisi dua kurva untuk $\mu_0 = 100$ dan $\mu = 95$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal fungsi kuasa monoton pada keluarga eksponensial menjadi milik Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep batas kritis dalam satuan asli pada Subbab 6E. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Bab 10 (evaluasi titik batas nol); Casella &amp; Berger (2002), Seksi 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira untuk $H_0: \mu \le 100$ nilai rata-rata sampel harus diuji terhadap angka yang lebih kecil dari 100 tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>C. Sebaran eksak versus hampiran sampel besar</h3></summary>

  <p><strong>Catatan:</strong> Membedakan uji yang distribusinya berlaku tepat untuk segala $n$ dari uji yang mengandalkan konvergensi asimtotik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menilai kapan koreksi sampel kecil wajib dipertahankan agar ambang peluang ekor tetap akurat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Distribusi eksak: uji $Z$ ketika populasi Normal dan $\sigma$ diketahui, serta uji $t$ ketika populasi Normal.</li><li>Distribusi hampiran: mengandalkan Teorema Limit Pusat untuk data miring saat $n$ besar.</li><li>Risiko ketidaksesuaian peluang ekor pada sampel kecil tak normal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi eksak memenuhi $P(T \in R \mid \theta_0) = \alpha$ tepat; hampiran asimtotik memenuhi $\lim_{n \to \infty} P(T \in R \mid \theta_0) = \alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: (1) cek apakah distribusi populasi asli Normal; (2) bila tidak, periksa kemiringan dan pencilan; (3) pastikan ukuran sampel cukup memadai bila memakai hampiran Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data waktu tunggu layanan yang sangat miring ke kanan, $n = 8$ tidak cukup untuk hampiran Normal baku; diperlukan sampel lebih besar atau metode lain. Latihan: beri contoh dua fenomena nyata yang tepat memakai sebaran eksak dan dua yang memakai hampiran.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode <em>bootstrap</em> dan uji permutasi modern dibahas pada rumpun 07 dan 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan langsung saat memilih tabel kritis $Z$ atau $t$ pada Bab 14. <em>Sumber rujukan:</em> Hogg, McKean &amp; Craig (2019), Bab 5 (teori sampel besar); Montgomery &amp; Runger (2018), Seksi 9-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip aturan mutlak '$n \ge 30$ selalu normal' tanpa peduli tingkat kemiringan atau adanya pencilan berat pada data.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh derajat bebas terhadap ketebalan ekor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak berkurangnya derajat bebas terhadap sebaran $t$ dan kemiringan sebaran $\chi^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan ketidakpastian estimasi varians sampel dengan melebarnya area ekor pada ukuran sampel kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Arti intuitif derajat bebas ($df = n - 1$) sebagai jumlah informasi independen sisa setelah mengestimasi $\bar{x}$.</li><li>Perbandingan ekor sebaran $t_{5}$, $t_{15}$, $t_{30}$ terhadap Normal baku $Z$.</li><li>Asimetri positif sebaran $\chi^2$ yang perlahan mendekati simetris saat $df$ membesar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran $t_{\nu}$ dengan $\nu = n - 1$, variansinya adalah $\frac{\nu}{\nu - 2}$ untuk $\nu > 2$, sehingga ekor $t$ selalu lebih berat daripada $Z$ yang bervarians 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembacaan: (1) hitung $df$ sesuai rumus statistik uji; (2) perhatikan bahwa makin kecil $df$, makin jauh titik kritis menjauhi pusat nol; (3) verifikasi konvergensi saat $df \to \infty$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\alpha = 0,05$ dua arah, $t_{0,025; 5} = 2,571$, $t_{0,025; 20} = 2,086$, sedangkan $z_{0,025} = 1,960$. Latihan: susun perbandingan nilai kritis satu ekor kanan pada $df = 4, 10, 29, 100$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan fungsi kepekatan peluang Gamma bagi sebaran $t$ dan $\chi^2$ menjadi milik Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan penentuan titik kritis di Subbab 14B dan 14C. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-3 &amp; 9-4 (pengaruh derajat bebas); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar $df = n - 1$ dengan $n$ saat membaca tabel kritis $t$ atau $\chi^2$.</p>

  </details>

  <details>
  <summary><h3>E. Dampak pelanggaran independensi pada sebaran nol</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana korelasi antar-observasi merusak bentuk sebaran nol yang diasumsikan buku teks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara intuitif bahwa sampel berkorelasi positif menghasilkan ukuran sampel efektif yang lebih kecil dari $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Efek varians sejati rata-rata sampel yang membesar bila data saling berkorelasi positif.</li><li>Pengertian sederhana ukuran sampel efektif ($n_{\text{eff}} < n$).</li><li>Konsekuensi salah kaprah ketika kurva nol tampak terlalu sempit dibanding fluktuasi asli.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\text{Cov}(X_i, X_j) > 0$, maka $\text{Var}(\bar{X}) = \frac{\sigma^2}{n} + \frac{2}{n^2}\sum_{i<j}\text{Cov}(X_i, X_j) > \frac{\sigma^2}{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjauan lapangan: (1) periksa struktur waktu atau ruang pengambilan data; (2) waspadai pengamatan berulang pada subjek yang sama; (3) catat potensi autokorelasi sebelum merujuk tabel standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur suhu mesin setiap detik selama 1 menit menghasilkan 60 data berkorelasi tinggi; sebaran nol standar menjadi terlalu sempit sehingga nilai uji membesar semu. Latihan: identifikasikan potensi ketergantungan pada data pengukuran tekanan darah harian satu pasien.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan korelasi deret waktu menjadi milik rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum masuk ke pemotongan wilayah kritis di Bab 6. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 5.2 (kovarians sampel tak bebas); Wasserstein &amp; Lazar (2016), Prinsip 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semakin banyak pencatatan berulang dari sumber yang sama selalu memberi bukti sekuat sampel acak independen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Wilayah kritis dan titik kritis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas geometri partisi ruang sampel menjadi daerah penolakan (wilayah kritis) dan daerah gagal tolak berdasarkan taraf nyata $\alpha$.</p>

  <details>
  <summary><h3>A. Partisi ruang sampel menjadi daerah tolak dan gagal tolak</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan definisi matematis wilayah kritis sebagai himpunan nilai statistik uji yang memicu penolakan $H_0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformalkan pembagian seluruh kemungkinan nilai statistik uji ke dalam dua himpunan saling asing.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang sampel $\mathcal{X}$ dan ruang nilai statistik uji $\mathcal{T}$.</li><li>Wilayah kritis $R$ (daerah penolakan) dan komplemennya $R^c$ (daerah gagal tolak).</li><li>Sifat saling asing: setiap realisasi data jatuh tepat di salah satu wilayah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah kritis $R \subset \mathcal{T}$ memenuhi syarat ukuran uji $P(T \in R \mid \theta = \theta_0) \le \alpha$ (Neyman & Pearson, 1933).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan domain statistik uji (mis. $(-\infty, \infty)$ untuk $Z/t$ atau $[0, \infty)$ untuk $\chi^2$); (2) alokasikan area ekor seluas $\alpha$ di arah $H_1$; (3) nyatakan $R$ sebagai selang atau gabungan selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk uji $Z$ dua arah dengan $\alpha = 0,05$, wilayah kritis ialah $R = \{z : z \le -1,96 \text{ atau } z \ge 1,96\}$, dan daerah gagal tolak $R^c = (-1,96; 1,96)$. Latihan: tuliskan $R$ dan $R^c$ untuk uji satu arah kiri $\alpha = 0,01$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimalisasi bentuk wilayah kritis menggunakan rasio kemungkinan bukan fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani distribusi nol Bab 5 dengan aturan keputusan Bab 7. <em>Sumber rujukan:</em> Neyman &amp; Pearson (1933), hlm. 297 (definisi wilayah kritis); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan wilayah kritis di arah berlawanan dengan ketaksamaan yang tertera pada $H_1$.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan titik kritis berbasis kuantil taraf nyata</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menerjemahkan nilai $\alpha$ menjadi bilangan batas (titik kritis) dari tabel distribusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketepatan notasi kuantil ekor atas versus ekor bawah agar pembaca bebas dari kesalahan baca tabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengertian taraf nyata $\alpha$ sebagai peluang ekor maksimum pada titik batas nol.</li><li>Konvensi notasi $z_{\alpha}$, $t_{\alpha, df}$, dan $\chi^2_{\alpha, df}$ sebagai batas ekor kanan.</li><li>Simetri pada $Z$ dan $t$ versus ketidaksimetrisan pada $\chi^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis $c$ pada uji kanan memenuhi $P(T \ge c \mid H_0) = \alpha$. Untuk tabel kumulatif kiri $F_0(c) = 1 - \alpha$, berlaku $c = F_0^{-1}(1 - \alpha)$ (NIST/SEMATECH, Seksi 7.1.3.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca tabel: (1) pastikan apakah tabel menyajikan luas ekor kiri atau ekor kanan; (2) cocokkan nilai $\alpha$ atau $\alpha/2$; (3) tarik batas $c$ beserta tanda positif/negatif yang tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $Z$ standar, luas ekor kiri 0,95 memberi $z_{0,05} = 1,645$, sedangkan untuk uji dua arah $\alpha = 0,05$ dibutuhkan luas kiri 0,975 yang memberi $z_{0,025} = 1,960$. Latihan: cari nilai kritis $z$ untuk $\alpha = 0,10$ satu arah dan dua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur evaluasi alasan pemilihan nilai $\alpha$ (mis. 0,01 vs 0,05) dibahas lebih dalam di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari tabel ringkas titik kritis Bab 11 dan latihan Bab 14. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (kuantil kritis); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $z_{\alpha}$ untuk uji dua arah tanpa membagi $\alpha$ menjadi dua ekor $\alpha/2$.</p>

  </details>

  <details>
  <summary><h3>C. Geometri wilayah kritis satu ekor dan dua ekor</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan letak serta luas wilayah penolakan pada kurva simetris maupun miring.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperjelas perbedaan topologi wilayah kritis ketika $H_1$ bertanda $>$, $<$, atau $\neq$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ekor kanan tunggal ($T \ge c$) dengan seluruh luas $\alpha$ di ujung kanan.</li><li>Ekor kiri tunggal ($T \le -c$ untuk kurva simetris) dengan seluruh luas $\alpha$ di ujung kiri.</li><li>Dua ekor ($T \le -c$ atau $T \ge c$) yang membagi luas $\alpha$ menjadi dua bagian sama besar $\alpha/2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran $\chi^2$ yang tak simetris, dua batas kritis dua ekor tidak saling berlawanan tanda, yakni $\chi^2_{1-\alpha/2, df}$ di kiri dan $\chi^2_{\alpha/2, df}$ di kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sketsa: (1) gambar bentuk kurva nol; (2) arsir ujung ekor sesuai arah $H_1$; (3) tulis luas arsiran dan koordinat batas di sumbu mendatar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji dua arah $\alpha = 0,05$ dengan $\chi^2_{10}$, luas ekor kiri 0,025 memberi batas $3,247$ dan luas ekor kanan 0,025 memberi batas $20,483$. Latihan: sketsa tiga wilayah kritis berbeda pada sebaran $Z$ untuk $\alpha = 0,05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan alasan pemilihan arah uji berdasarkan pertanyaan disimpan khusus untuk Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan visual langsung untuk Bab 9. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.2.2 (geometri satu/dua ekor); Montgomery &amp; Runger (2018), Seksi 9-1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh tanda negatif pada titik kritis kiri sebaran $\chi^2$ seolah-olah sebaran tersebut simetris di nol.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh perubahan taraf nyata terhadap lebar wilayah kritis</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana memperkecil $\alpha$ mempersempit daerah penolakan dan menuntut bukti lebih ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan timbal balik antara ketatnya ambang penolakan dan besarnya nilai statistik uji yang dibutuhkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Perbandingan batas kritis $\alpha = 0,10$, $\alpha = 0,05$, dan $\alpha = 0,01$.</li><li>Mengapa memperketat $\alpha$ menjauhkan batas kritis dari pusat nol.</li><li>Dampak intuitifnya: lebih sulit menolak $H_0$ ketika $\alpha$ makin kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\alpha_1 < \alpha_2$, maka $R(\alpha_1) \subset R(\alpha_2)$ untuk statistik uji yang sama (himpunan kritis tersarang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur banding: (1) tahan semua parameter desain ($n, \theta_0, \text{arah uji}$); (2) hitung $c$ pada $\alpha_2 = 0,05$ dan $\alpha_1 = 0,01$; (3) bandingkan lebar interval gagal tolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $Z$ dua arah menghasilkan batas $\pm 1,645$ ($\alpha=0,10$), $\pm 1,960$ ($\alpha=0,05$), dan $\pm 2,576$ ($\alpha=0,01$). Jelas daerah gagal tolak melebar seiring mengecilnya $\alpha$. Latihan: bandingkan selang gagal tolak untuk $t_{15}$ pada ketiga $\alpha$ tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek mengecilnya $\alpha$ terhadap kenaikan kesalahan tipe II ($\beta$) dan turunnya daya diulas lengkap di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi kekuatan bukti awal pada Bab 16. <em>Sumber rujukan:</em> Neyman &amp; Pearson (1933), hlm. 297 (hubungan ukuran uji dan wilayah kritis); Casella &amp; Berger (2002), Seksi 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka $\alpha$ yang lebih kecil membuat pengujian 'lebih sensitif' menangkap perbedaan kecil, padahal justru memperketat syarat penolakan.</p>

  </details>

  <details>
  <summary><h3>E. Konversi titik kritis baku ke batas satuan asli data</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan ambang abstrak $z_c$ atau $t_c$ kembali menjadi batas rata-rata sampel $\bar{x}_c$ yang mudah dipahami praktisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempermudah komunikasi hasil uji kepada manajer lapangan yang lebih akrab dengan gram, menit, atau milimeter daripada skor Z.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Transformasi balik linier dari $z_c$ ke $\bar{x}_c = \mu_0 + z_c \cdot SE$.</li><li>Keuntungan menyusun batas toleransi operasional langsung di lini produksi.</li><li>Konsistensi hasil keputusan antara perbandingan $T$ dengan $c$ dan $\bar{x}$ dengan $\bar{x}_c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $Z = (\bar{X} - \mu_0)/(\sigma/\sqrt{n})$, maka batas kritis satuan asli ialah $\bar{x}_c = \mu_0 \pm z_c \frac{\sigma}{\sqrt{n}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) hitung galat baku $SE = \sigma/\sqrt{n}$ atau $s/\sqrt{n}$; (2) kalikan dengan titik kritis bertanda sesuai arah ekor; (3) tambahkan ke nilai nol $\mu_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\mu_0 = 500$ g, $\sigma = 15$ g, $n = 25$, $\alpha = 0,01$ satu ekor kanan, $SE = 3,00$ g dan $\bar{x}_c = 500 + 2,326(3,00) = 506,978$ g. Latihan: hitung batas bawah satuan asli untuk $\mu_0 = 250$ g, $\sigma = 6$ g, $n = 36$, $\alpha = 0,05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Interval batas prediksi atau toleransi proses pengendalian kualitas dibahas di rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 14D dan aplikasi penimbangan BDKT di Bab 15. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2 (konversi ke batas satuan asli); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $\sigma$ dengan $\sqrt{n}$ sehingga titik kritis satuan asli menjadi terlalu lebar dan tidak realistis.</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan wilayah kritis pada sebaran simetris dan miring</h3></summary>

  <p><strong>Catatan:</strong> Menekankan perbedaan konstruksi batas daerah penolakan antara distribusi berbentuk lonceng simetris ($Z, t$) dan distribusi miring kanan ($\chi^2$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian agar sifat pencerminan tanda ($\pm c$) tidak diterapkan sembarangan ke distribusi non-simetris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Simetri pada $Z$ dan $t$: titik kritis kiri adalah negatif dari titik kritis kanan.</li><li>Asimetri pada $\chi^2$: domain $[0, \infty)$ sehingga dua batas harus dibaca terpisah dari tabel.</li><li>Pengaruh kemiringan terhadap rasio jarak batas kiri dan kanan dari pusat distribusi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi simetris memenuhi $F_0^{-1}(\alpha/2) = -F_0^{-1}(1 - \alpha/2)$; distribusi miring $\chi^2_{df}$ tidak memenuhi sifat ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) kenali domain statistik uji; (2) periksa simetri kurva nol terhadap 0; (3) jika tak simetris, baca dua kuantil terpisah ($\alpha/2$ dan $1 - \alpha/2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $t_{10}$ dua arah $\alpha=0,05$, batas adalah $-2,228$ dan $+2,228$ (simetris di nol). Pada $\chi^2_{8}$ dua arah $\alpha=0,05$, batas adalah $2,180$ dan $17,535$ (tidak simetris terhadap $df=8$). Latihan: bandingkan lebar sisi kiri ($8-2,180=5,820$) terhadap sisi kanan ($17,535-8=9,535$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri batas; komputasi statistik uji varians penuh dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 6C dan menyiapkan latihan Bab 14C. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.10 (batas asimetris khi-kuadrat); Montgomery &amp; Runger (2018), Seksi 9-4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung batas kiri $\chi^2$ sebagai $df - (\chi^2_{\alpha/2} - df)$ seolah-olah kurvanya simetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aturan putusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan batas wilayah kritis menjadi aturan keputusan biner yang tegas, konsisten, dan tidak ambigu secara bahasa ilmiah.</p>

  <details>
  <summary><h3>A. Aturan putusan biner berbasis statistik uji</h3></summary>

  <p><strong>Catatan:</strong> Menulis kalimat syarat 'tolak $H_0$ jika...' dengan ketepatan pertidaksamaan terhadap nilai kritis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan aturan keputusan dapat dieksekusi oleh siapa pun tanpa ruang penafsiran ganda setelah data masuk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Format baku aturan penolakan untuk uji kanan ($T \ge c$), kiri ($T \le -c$), dan dua arah ($|T| \ge c$).</li><li>Perlakuan kasus batas tepat ($T = c$) dalam konteks kontinu vs diskret.</li><li>Pemisahan tegas antara langkah statistik dan penarikan kesimpulan verbal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi keputusan $\delta(\mathbf{x}) = 1$ (tolak $H_0$) jika $T(\mathbf{x}) \in R$, dan $\delta(\mathbf{x}) = 0$ (gagal tolak $H_0$) jika $T(\mathbf{x}) \in R^c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumusan aturan: (1) tulis syarat matematis lengkap; (2) cantumkan angka batas kritis yang sudah dihitung; (3) cantumkan tindakan keputusan statistik untuk kedua kemungkinan cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tolak $H_0$ jika $Z_{\text{hitung}} \le -1,645$; jika $Z_{\text{hitung}} > -1,645$, gagal menolak $H_0$.' Latihan: susun aturan putusan eksplisit untuk uji dua arah $t_{24}$ bertaraf $\alpha = 0,05$ ($t_{0,025;24} = 2,064$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup modifikasi aturan keputusan untuk uji sekuensial atau pengujian ganda di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan geometri Bab 6 menuju langkah ke-5 dan ke-6 pada prosedur Bab 8. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (aturan penolakan); Montgomery &amp; Runger (2018), Seksi 9-1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai mutlak $|T|$ pada uji satu arah sehingga penolakan ikut terpicu di arah yang berlawanan dengan $H_1$.</p>

  </details>

  <details>
  <summary><h3>B. Aturan putusan dalam skala asli</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan padanan aturan keputusan berbasis perbandingan $\bar{x}$ terhadap selang penerimaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan logika antara menolak $H_0$ lewat nilai baku dan menolak lewat batas operasional satuan asli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Notasi selang penerimaan $[\bar{x}_{L}, \bar{x}_{U}]$ pada uji dua arah.</li><li>Notasi ambang tunggal pada uji sepihak kiri dan kanan.</li><li>Kemudahan komunikasi dengan tim inspeksi di lantai pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dua arah menolak $H_0$ jika dan hanya jika $\bar{x} \notin (\mu_0 - c\cdot SE,\, \mu_0 + c\cdot SE)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $\bar{x}_L$ dan $\bar{x}_U$; (2) cocokkan nilai $\bar{x}$ sampel langsung ke batas tersebut; (3) verifikasi kesesuaian dengan hasil keputusan skor $Z/t$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kasus baut $\mu_0 = 10,00$ mm, $\sigma = 0,28$ mm, $n = 49$, $\alpha = 0,05$ dua arah, $SE = 0,04$ mm sehingga selang gagal tolak $(9,9216;\, 10,0784)$ mm. Karena $\bar{x} = 10,08$ mm berada di luar selang, $H_0$ ditolak. Latihan: cek ulang dengan skor $Z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada transformasi linier statistik lokasi; tidak selalu sesederhana ini untuk uji varians rasio non-linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 6E ke tabel dokumentasi Bab 11. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2 (selang penerimaan skala asli); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan pembulatan terlalu dini pada $SE$ sehingga sampel dekat batas kritis memberi keputusan berlawanan antara $Z$ dan $\bar{x}$.</p>

  </details>

  <details>
  <summary><h3>C. Makna gagal menolak versus menerima hipotesis nol</h3></summary>

  <p><strong>Catatan:</strong> Membentuk disiplin bahasa ilmiah agar pembaca tidak menafsirkan ketiadaan bukti sebagai pembuktian kebenaran nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan logika antara 'tidak cukup bukti menolak $H_0$' dan 'terbukti $H_0$ benar'.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Alasan statistik: banyak nilai alternatif dekat $\theta_0$ tetap konsisten dengan data yang tidak menolak $H_0$.</li><li>Analogi bebas demi hukum (kurang bukti vs terbukti polos).</li><li>Templat kalimat kesimpulan yang akurat dalam bahasa Indonesia baku.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan $\delta = 0$ tidak berarti $P(H_0 \text{ benar} \mid \mathbf{x})$ besar, melainkan data tidak cukup melampaui ambang $R$ (Wasserstein & Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi bahasa: ganti 'Hipotesis nol diterima/terbukti benar' dengan 'Tidak cukup bukti pada taraf nyata $\alpha$ untuk menolak $H_0$'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji obat dengan sampel kecil ($n=10$), gagal menolak $H_0$ hanya berarti sampel belum cukup kuat mendeteksi manfaat, bukan membuktikan obat tak berguna. Latihan: perbaiki tiga kalimat kesimpulan laporan praktikum yang terlalu tegas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman inferensi terhadap klaim kesetaraan dibahas lanjut pada uji <em>equivalence</em> di literatur terapan dan Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi benteng utama terhadap kesalahan penafsiran pada Bab 12 dan Bab 17. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 2 &amp; 6 (tafsir gagal tolak); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'jadi rata-rata populasi terbukti tepat sama dengan 50' hanya karena hasil uji jatuh di luar daerah penolakan.</p>

  </details>

  <details>
  <summary><h3>D. Menetapkan aturan sebelum melihat data</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan kewajiban menetapkan pasangan hipotesis, arah uji, statistik uji, dan $\alpha$ secara apriori.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya menggeser batas kritis atau memilih arah uji setelah mengintip hasil pengumpulan data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Konsep pra-spesifikasi aturan putusan (<em>a priori rule</em>).</li><li>Mengapa mengintip data (<em>data peeking</em>) merusak taraf nyata nominal $\alpha$.</li><li>Dokumentasi protokol uji sebagai bukti integritas analisis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taraf nyata $P(T \in R \mid H_0) = \alpha$ hanya berlaku apabila himpunan $R$ ditetapkan secara bebas dari realisasi sampel $\mathbf{x}$ (NIST/SEMATECH, Seksi 7.1.3.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur integritas: (1) kunci dokumen protokol ($H_0, H_1, \alpha, R$) sebelum data dikumpulkan; (2) catat tanggal penetapan; (3) jika ada perubahan tak terduga, laporkan sebagai analisis eksploratif terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila peneliti awalnya menetapkan uji dua arah ($|z| \ge 1,96$) namun mendapat $z = 1,75$, mengubah aturan menjadi satu arah kanan ($z \ge 1,645$) demi menolak $H_0$ membuat tingkat kesalahan sejati melampaui 5%. Latihan: jelaskan pelanggaran protokol pada satu skenario evaluasi produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Isu <em>p-hacking</em> dan koreksi pengujian ganda dibahas komprehensif di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 10 dan kode etik pelaporan di Bab 17. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (penetapan apriori); Wasserstein &amp; Lazar (2016), Prinsip 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyesuaikan nilai $\alpha$ dari 0,05 menjadi 0,10 setelah mengetahui nilai uji gagal menembus batas.</p>

  </details>

  <details>
  <summary><h3>E. Menyambungkan keputusan statistik ke kalimat masalah</h3></summary>

  <p><strong>Catatan:</strong> Melatih penerjemahan hasil biner teknis ('tolak $H_0$') ke jawaban langsung atas pertanyaan awal pemangku kepentingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kesimpulan akhir menyertakan konteks subjek, satuan, arah dugaan, serta taraf nyata $\alpha$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Struktur 4 unsur kesimpulan kontekstual: taraf nyata, status bukti, klaim $H_1$, objek & satuan.</li><li>Menghindari jargon mentah dalam ringkasan eksekutif tanpa kehilangan akurasi teknis.</li><li>Pencantuman catatan batas bahwa hasil bersumber dari sampel acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format baku: 'Pada taraf nyata $\alpha$, terdapat [cukup / tidak cukup] bukti statistik untuk menyimpulkan bahwa [isi $H_1$ dalam bahasa masalah lengkap dengan satuan].'</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) baca ulang kalimat pertanyaan awal; (2) pasangkan hasil 'tolak $H_0$' $\leftrightarrow$ 'cukup bukti mendukung $H_1$'; (3) tulis satu kalimat baku yang bisa dimengerti pembaca non-statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pada taraf nyata $\alpha = 0,05$, terdapat cukup bukti statistik untuk menyimpulkan bahwa rata-rata diameter baut produksi menyimpang dari 10,00 mm.' Latihan: susun kalimat kesimpulan kontekstual untuk kasus gagal menolak $H_0$ pada klaim kadar gula minuman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rekomendasi kebijakan finansial penuh yang diuraikan di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tahap ketujuh pada Bab 8 dan penulisan laporan Bab 18. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 3 (komunikasi kesimpulan kontekstual); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakhiri analisis hanya dengan kata 'Tolak $H_0$' tanpa menerangkan maknanya terhadap objek yang diuji.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Langkah pengujian lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkai seluruh unsur Bab 1–7 menjadi satu alur kerja tujuh langkah standar yang dapat dipakai ulang secara konsisten.</p>

  <details>
  <summary><h3>A. Tahap identifikasi parameter dan pasangan hipotesis</h3></summary>

  <p><strong>Catatan:</strong> Mengunci objek pengukuran, satuan, serta perumusan $H_0$ dan $H_1$ pada dua langkah perdana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan definisi variabel populasi dari Bab 1–3 menjadi awal prosedur kerja yang rapi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Langkah 1: nyatakan parameter sasaran ($\theta$), populasi, dan satuan.</li><li>Langkah 2: susun pasangan $H_0$ dan $H_1$ yang saling eksklusif dengan tanda kesetaraan pada $H_0$.</li><li>Pemeriksaan keselarasan terhadap pertanyaan awal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi pembuka memuat: $\theta \in \Theta$, definisi verbal $H_0$, definisi verbal $H_1$, serta pernyataan simbolik keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan: (1) tulis satu kalimat definisi $\theta$; (2) tentukan $\theta_0$; (3) susun $H_0$ dan $H_1$ sebelum melihat ringkasan data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (kasus baut): $\mu$ = rata-rata diameter baut baja (mm); $H_0: \mu = 10,00$ mm, $H_1: \mu \neq 10,00$ mm. Latihan: selesaikan Langkah 1–2 untuk pemeriksaan kadar garam air laut di muara sungai.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menangani pengujian parameter tunggal sebagai standar pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi awal rangkaian prosedural menuju Subbab 8B–8E. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.6 (langkah 1–2 prosedur uji); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke rumus statistik uji tanpa menuliskan definisi simbol parameter terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Tahap penetapan taraf nyata dan asumsi model</h3></summary>

  <p><strong>Catatan:</strong> Mengunci nilai $\alpha$ sekaligus mencatat syarat teknis distribusi yang harus dipenuhi sampel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan konteks ketidakpastian serta kelayakan data terdokumentasi eksplisit pada langkah ketiga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menetapkan $\alpha$ secara apriori (lazimnya 0,05; 0,01; atau 0,10 sesuai konteks risiko).</li><li>Mencatat apakah $\sigma$ diketahui atau diduga dari $s$.</li><li>Mencatat pemeriksaan independensi dan normalitas/ukuran sampel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi tahap 3: pilih $\alpha \in (0, 1)$, verifikasi syarat $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} F(\theta)$ atau syarat hampiran besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist tahap 3: (1) cantumkan $\alpha$ yang dipilih; (2) tuliskan alasan ringkas pilihan asumsi distribusi; (3) tandai bila ada keterbatasan sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (kasus baut): ditetapkan $\alpha = 0,05$, populasi dianggap Normal atau $n=49$ memadai untuk hampiran, simpangan baku mesin historis $\sigma = 0,28$ mm diketahui. Latihan: tuliskan spesifikasi tahap 3 untuk kasus daya tahan kabel listrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi numerik $\alpha$ terhadap $\beta$ dan biaya risiko menjadi milik Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 8A dan memandu pemilihan statistik uji di Subbab 8C. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.6 (langkah 3 penetapan alfa); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan nilai $\alpha$ tersirat tanpa ditulis sehingga aturan penolakan tidak dapat diaudit.</p>

  </details>

  <details>
  <summary><h3>C. Tahap pemilihan dan penulisan rumus statistik uji</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan rumus simbolik statistik uji beserta sebaran nol yang menyertainya sebelum memasukkan angka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan perumusan bentuk aljabar statistik uji dari operasi substitusi numerik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menulis rumus simbolik lengkap ($Z$, $t$, atau $\chi^2$).</li><li>Menyatakan sebaran rujukan di bawah $H_0$ lengkap dengan parameter derajat bebas bila ada.</li><li>Memastikan konsistensi variabel yang disubstitusi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format tahap 4: 'Statistik uji: $T = \dots$, di bawah $H_0$ mengikuti sebaran $\dots$.'</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) salin rumus yang cocok dengan kondisi tahap 3; (2) verifikasi keberadaan $\sigma$ atau $s$; (3) nyatakan distribusi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (kasus baut): $Z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}} \sim N(0, 1)$ di bawah $H_0$. Latihan: tuliskan tahap 4 untuk uji rata-rata sampel kecil $n = 16$ dengan $\sigma$ tak diketahui.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kembali asal rumus dari distribusi penarikan sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan Subbab 8B ke penetapan wilayah kritis di Subbab 8D. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.6 (langkah 4 statistik uji); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis deretan angka tanpa menyertakan rumus simbolik sehingga kesalahan substitusi sulit dilacak.</p>

  </details>

  <details>
  <summary><h3>D. Tahap penetapan wilayah kritis dan aturan putusan</h3></summary>

  <p><strong>Catatan:</strong> Menentukan titik kritis dari tabel distribusi lalu merumuskan syarat penolakan tegas sebelum komputasi sampel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci geometri daerah penolakan dan aturan biner pada langkah kelima agar analisis objektif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung nilai kritis $c$ sesuai $\alpha$, arah uji, dan $df$.</li><li>Menggambarkan atau mendeskripsikan batas wilayah kritis $R$.</li><li>Menulis aturan 'tolak $H_0$ jika...' dengan jelas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua arah $\alpha = 0,05$ dengan sebaran $N(0,1)$: $R = \{z : |z| \ge 1,96\}$; tolak $H_0$ bila $|Z_{\text{hitung}}| \ge 1,96$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cek arah $H_1$ dari tahap 2; (2) baca tabel kuantil untuk $\alpha$ dari tahap 3; (3) tuliskan syarat penolakan matematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (kasus baut): uji dua arah $\alpha = 0,05$ memberi $z_{0,025} = 1,96$; tolak $H_0$ jika $Z_{\text{hitung}} \le -1,96$ atau $Z_{\text{hitung}} \ge 1,96$. Latihan: susun tahap 5 untuk uji kiri $t_{15}$ pada $\alpha = 0,01$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi ke skala asli opsional ditambahkan sebagai informasi pendamping.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6–7 ke eksekusi numerik pada Subbab 8E. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.6 (langkah 5 wilayah kritis); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan titik kritis terlalu kasar (mis. $1,96 \to 2,0$) saat nilai uji berada tepat di dekat ambang.</p>

  </details>

  <details>
  <summary><h3>E. Tahap perhitungan, keputusan, dan kesimpulan kontekstual</h3></summary>

  <p><strong>Catatan:</strong> Menutup rangkaian tujuh langkah dengan substitusi angka, pembandingan terhadap wilayah kritis, dan kesimpulan bahasa masalah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan eksekusi numerik transparan (langkah 6) dan interpretasi kontekstual yang terbebas dari klaim berlebihan (langkah 7).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Langkah 6: substitusi ringkasan sampel, hitung galat baku, hitung nilai $T_{\text{hitung}}$, cocokkan dengan $R$.</li><li>Langkah 7: simpulkan dalam kalimat bahasa Indonesia yang menyebut $\alpha$, objek, dan arah dugaan.</li><li>Verifikasi kewajaran tanda dan orde besaran angka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi akhir: bandingkan $T_{\text{hitung}}$ terhadap $c$ (uji keanggotaan $T_{\text{hitung}} \in R$), lalu tetapkan keputusan biner dan kalimat kesimpulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $SE$ terlebih dahulu; (2) hitung pembilang $\bar{x} - \mu_0$; (3) bagi pembilang dengan $SE$; (4) putuskan dan tulis kesimpulan kontekstual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (kasus baut): $SE = 0,28 / \sqrt{49} = 0,04$ mm; $Z_{\text{hitung}} = (10,08 - 10,00)/0,04 = 2,00$. Karena $2,00 \ge 1,96$, tolak $H_0$. Kesimpulan: pada $\alpha = 0,05$, terdapat cukup bukti rata-rata diameter baut menyimpang dari 10,00 mm. Latihan: ulangi perhitungan bila $\bar{x} = 10,06$ mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan ukuran efek praktis maupun selang kepercayaan pasca-uji (dibahas di Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan puncak sintesis paruh pertama buku sebelum mendalami variasi arah uji di Bab 9–10. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.6 (langkah 6–7 perhitungan &amp; kesimpulan); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif saat menghitung statistik uji satu arah atau menyimpulkan '$H_0$ salah total' tanpa menyebut taraf nyata.</p>

  </details>

  <details>
  <summary><h3>F. Contoh pengerjaan terpadu tujuh langkah uji proporsi singkat</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan satu contoh singkat uji proporsi satu sampel guna menunjukkan fleksibilitas prosedur tujuh langkah di luar parameter rata-rata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa alur tujuh langkah bersifat universal dan berlaku untuk data biner selama syarat hampiran terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: dugaan tingkat cacat kemasan melampaui 5% ($p_0 = 0,05$) dari sampel $n = 400$ unit.</li><li>Verifikasi syarat hampiran: $np_0 = 20 \ge 10$ dan $n(1-p_0) = 380 \ge 10$.</li><li>Substitusi $Z = (\hat{p} - p_0)/\sqrt{p_0(1-p_0)/n}$ dan evaluasi terhadap $z_{0,05}=1,645$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku di bawah $H_0$: $SE_0 = \sqrt{\frac{p_0(1-p_0)}{n}}$ (memakai $p_0$, bukan $\hat{p}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan langkah 1–7 penuh: definisikan $p$ $\rightarrow$ tulis $H_0: p \le 0,05, H_1: p > 0,05$ $\rightarrow$ cek $np_0$ $\rightarrow$ hitung $SE_0$ $\rightarrow$ kunci $z \ge 1,645$ $\rightarrow$ hitung $Z$ $\rightarrow$ simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ditemukan 28 unit cacat dari $n = 400$ ($\hat{p} = 0,07$), maka $SE_0 = \sqrt{0,05 \times 0,95 / 400} = 0,0109$ dan $Z = (0,07 - 0,05)/0,0109 = 1,835 \ge 1,645$ (tolak $H_0$). Latihan: ulangi bila hanya ditemukan 24 unit cacat ($\hat{p} = 0,06$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya ilustrasi penerapan tujuh langkah; uji beda dua proporsi dan variasi lanjut menjadi milik Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh kasus rata-rata Subbab 8E dan menyiapkan latihan proporsi Bab 13B. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-5 (ilustrasi uji proporsi satu sampel); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\hat{p}$ alih-alih $p_0$ dalam menghitung galat baku uji proporsi satu sampel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Uji satu sisi dan dua sisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara komparatif struktur matematis dan geometris uji dua sisi, satu sisi kanan, dan satu sisi kiri.</p>

  <details>
  <summary><h3>A. Struktur uji dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan mekanisme pendeteksian penyimpangan ke arah atas maupun bawah sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pembagian anggaran peluang ekor $\alpha$ secara simetris pada uji berarah $\neq$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bentuk hipotesis: $H_0: \theta = \theta_0$ lawan $H_1: \theta \neq \theta_0$.</li><li>Alokasi luas ekor kiri $\alpha/2$ dan ekor kanan $\alpha/2$.</li><li>Simetri aturan penolakan $|T| \ge c$ pada sebaran $Z$ dan $t$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah kritis uji dua sisi simetris: $R = \{t : t \le -c_{\alpha/2} \text{ atau } t \ge c_{\alpha/2}\}$ dengan $P(T \ge c_{\alpha/2} \mid H_0) = \alpha/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi $\alpha$ dengan 2; (2) cari batas kuantil $c_{\alpha/2}$; (3) ambil nilai mutlak statistik uji $|T_{\text{hitung}}|$ dan bandingkan dengan $c_{\alpha/2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $Z$ pada $\alpha = 0,05$ dua sisi, setiap ekor memuat luas 0,025 dengan titik kritis $-1,96$ dan $+1,96$. Baik $Z = -2,10$ maupun $Z = +2,10$ menolak $H_0$. Latihan: tentukan kedua batas kritis untuk $\alpha = 0,01$ dua sisi pada sebaran $Z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asimetri dua ekor pada sebaran $\chi^2$ disinggung di Bab 6C dan dilatihkan pada Bab 14C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap uji sepihak di Subbab 9B dan 9C. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.2.2 (uji dua sisi); Montgomery &amp; Runger (2018), Seksi 9-1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat nilai statistik uji bertanda positif lalu lupa bahwa uji dua sisi tetap wajib memakai batas $\alpha/2$.</p>

  </details>

  <details>
  <summary><h3>B. Struktur uji satu sisi kanan</h3></summary>

  <p><strong>Catatan:</strong> Memfokuskan seluruh wilayah kritis di ujung kanan distribusi untuk mendeteksi kenaikan parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi uji yang secara khusus sensitif pada penyimpangan positif di atas nilai acuan $\theta_0$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bentuk hipotesis: $H_0: \theta \le \theta_0$ lawan $H_1: \theta > \theta_0$.</li><li>Seluruh luas $\alpha$ diletakkan pada ekor atas ($T \ge c_{\alpha}$).</li><li>Mengapa nilai $T$ negatif sangat besar tetap berada di daerah gagal tolak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah kritis uji kanan: $R = \{t : t \ge c_{\alpha}\}$, memenuhi $P(T \ge c_{\alpha} \mid \theta = \theta_0) = \alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan tanda $>$ pada $H_1$; (2) baca titik kritis positif $c_{\alpha}$ tanpa membagi $\alpha$; (3) tolak $H_0$ hanya jika $T_{\text{hitung}} \ge c_{\alpha}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji apakah waktu proses mesin melampaui batas maksimal 30 menit memakai $H_1: \mu > 30$. Pada $\alpha = 0,05$ uji $Z$, batas kanan ialah $+1,645$. Nilai $Z = -2,40$ gagal menolak $H_0$. Latihan: tentukan keputusan untuk $Z = +1,72$ dan $Z = +1,50$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kenaikan daya uji kanan secara formal (diserahkan ke Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum variasi arah bersama Subbab 9A dan 9C. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.2.2 (uji satu sisi kanan); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak $H_0$ pada uji kanan hanya karena $|Z_{\text{hitung}}|$ besar padahal nilainya negatif.</p>

  </details>

  <details>
  <summary><h3>C. Struktur uji satu sisi kiri</h3></summary>

  <p><strong>Catatan:</strong> Memfokuskan seluruh wilayah kritis di ujung kiri distribusi untuk mendeteksi penurunan parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip simetri dan batas negatif untuk menguji klaim lebih rendah dari standar $\theta_0$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bentuk hipotesis: $H_0: \theta \ge \theta_0$ lawan $H_1: \theta < \theta_0$.</li><li>Seluruh luas $\alpha$ berada di ekor bawah ($T \le -c_{\alpha}$).</li><li>Tanda negatif wajib pada titik kritis distribusi simetris ($Z$ dan $t$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah kritis uji kiri simetris: $R = \{t : t \le -c_{\alpha}\}$, memenuhi $P(T \le -c_{\alpha} \mid \theta = \theta_0) = \alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan tanda $<$ pada $H_1$; (2) cari nilai positif $c_{\alpha}$ dari tabel ekor kanan lalu bubuhkan tanda minus; (3) tolak $H_0$ bila $T_{\text{hitung}} \le -c_{\alpha}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dugaan kekurangan isi kemasan kopi 250 g ($H_1: \mu < 250$) pada $\alpha = 0,05$ uji $Z$ memberi titik kritis $-1,645$. Hasil $Z = -2,50$ berada di kiri $-1,645$ sehingga $H_0$ ditolak. Latihan: cek aturan uji kiri pada $t_{24}$ untuk $\alpha = 0,05$ ($c = -1,711$).</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan khusus: untuk distribusi $\chi^2$, batas kiri tetap positif ($\chi^2_{1-\alpha, df}$), bukan negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi studi BDKT Bab 15 dan klaim iklan Bab 18. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.2.2 (uji satu sisi kiri); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis '$T \le 1,645$' (lupa tanda minus) sehingga hampir seluruh distribusi jatuh ke dalam wilayah penolakan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan ambang kritis pada taraf nyata sama</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif mengapa titik kritis satu sisi lebih dekat ke nol dibanding dua sisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membahas zona abu-abu antara $c_{\alpha}$ dan $c_{\alpha/2}$ tempat hasil satu sisi dan dua sisi bisa berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Selisih jarak kritis $z_{0,05} = 1,645$ versus $z_{0,025} = 1,960$.</li><li>Daerah sensitif: mengapa $Z = 1,80$ menolak $H_0$ pada uji kanan tetapi gagal pada uji dua sisi.</li><li>Konsekuensi etis memilih uji satu sisi demi mempermudah penolakan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk distribusi kontinu simetris unimodal dan $0 < \alpha < 1$, berlaku $0 < c_{\alpha} < c_{\alpha/2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur banding: (1) hitung $c_{\alpha}$ dan $c_{\alpha/2}$ pada $\alpha$ yang sama; (2) tandai selang $(c_{\alpha}, c_{\alpha/2})$; (3) diskusikan bagaimana desain studi mencegah manipulasi di selang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\alpha = 0,05$ dan $Z = 1,80$, uji satu arah kanan menghasilkan penolakan $H_0$, sedangkan uji dua arah gagal menolak $H_0$. Pada $\alpha = 0,01$, zona abu-abunya ialah $(2,326;\, 2,576)$. Latihan: hitung lebar zona abu-abu untuk $t_{19}$ pada $\alpha = 0,05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran formal rasio daya kedua uji menjadi pokok bahasan Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan kehati-hatian pada Subbab 10D mengenai larangan mengubah arah uji. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.3 (perbandingan ambang kritis); Montgomery &amp; Runger (2018), Seksi 9-1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanfaatkan kelonggaran zona abu-abu secara oportunistik setelah melihat arah selisih sampel.</p>

  </details>

  <details>
  <summary><h3>E. Tabel komparatif sifat tiga arah uji</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan sintesis langsung antara bentuk hipotesis, lokasi ekor, nilai kritis, dan aturan penolakan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi pegangan ringkas yang memudahkan pembaca menghindari kekeliruan saat berpindah antarjenis soal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ringkasan bentuk $H_0$ dan $H_1$ untuk tiga tipe arah.</li><li>Alokasi probabilitas ekor dan tanda titik kritis.</li><li>Contoh pasangan nilai kritis $Z$ standar pada $\alpha = 0,05$ dan $0,01$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom perbandingan: Arah Uji | $H_0$ | $H_1$ | Wilayah Kritis $R$ ($Z/t$) | Titik Kritis $Z$ ($\alpha=0,05$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai: identifikasi $H_1$ terlebih dahulu, lalu baca baris sesuai untuk memastikan lokasi ekor dan batas penolakan sebelum mensubstitusi data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris ringkas: Satu sisi kiri | $\theta \ge \theta_0$ | $\theta < \theta_0$ | $T \le -c_{\alpha}$ | $-1,645$. Satu sisi kanan | $\theta \le \theta_0$ | $\theta > \theta_0$ | $T \ge c_{\alpha}$ | $+1,645$. Dua sisi | $\theta = \theta_0$ | $\theta \neq \theta_0$ | $|T| \ge c_{\alpha/2}$ | $\pm 1,960$. Latihan: lengkapi tabel serupa untuk $\alpha = 0,10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemetaan rumus khusus rata-rata dua sampel maupun proporsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar pemilihan arah berbasis konteks di Bab 10. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.2.2 (ringkasan tiga arah uji); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal angka $1,96$ untuk segala macam pengujian tanpa memeriksa arah alternatif pada soal.</p>

  </details>

  <details>
  <summary><h3>F. Menguji konsistensi arah pada literatur ilmiah</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembaca menilai apakah keputusan uji satu sisi atau dua sisi dalam artikel riset benar-benar beralasan secara ilmiah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengembangkan sikap pembacaan kritis terhadap laporan statistik pihak ketiga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pemeriksaan apakah hipotesis searah didukung teori mapan sebelum data dikumpulkan.</li><li>Mewaspadai alasan terselubung menggunakan uji sepihak untuk meloloskan temuan di sekitar $p = 0,04$.</li><li>Membandingkan kesimpulan bila uji yang sama dijalankan dua sisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi cek cepat: pada statistik uji simetris, ambang satu sisi $\alpha$ setara ambang dua sisi $2\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau laporan: (1) cari pernyataan alasan arah uji; (2) periksa apakah efek berlawanan tetap relevan secara praktis; (3) uji apakah kesimpulan berubah saat memakai ambang dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah studi uji suplemen memakai uji kanan $\alpha=0,05$ dan melaporkan $Z=1,70$ 'signifikan'. Bila ditinjau dua sisi karena suplemen berpotensi berdampak negatif, $1,70 < 1,96$ sehingga belum cukup bukti. Latihan: tinjau satu klaim produk yang hanya melaporkan 'signifikan satu arah'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit replikasi penuh skala jurnal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup reflektif Bab 9 yang mengantar ke Bab 10. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 4 (evaluasi pilihan arah uji di literatur); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima label 'signifikan pada uji satu sisi' tanpa memeriksa apakah arah sebaliknya mungkin dan penting secara praktis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih sisi berdasarkan pertanyaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih kepekaan memilih arah uji (satu sisi kiri, satu sisi kanan, atau dua sisi) murni dari rumusan pertanyaan dan tujuan praktis sebelum data dikumpulkan.</p>

  <details>
  <summary><h3>A. Mendeteksi kata kunci arah dalam soal cerita</h3></summary>

  <p><strong>Catatan:</strong> Memetakan ungkapan bahasa Indonesia yang menandakan penyimpangan searah atau dua arah ke simbol $H_1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun ketepatan semantik antara narasi masalah teknis, konsumen, atau sains dengan bentuk ketaksamaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kata kunci dua arah: 'berbeda', 'berubah', 'tidak sesuai', 'menyimpang'.</li><li>Kata kunci satu arah: 'meningkat', 'melampaui', 'turun', 'kurang dari', 'lebih tahan lama'.</li><li>Peran satuan variabel dalam membalik arah simbol (mis. waktu tunggu vs kecepatan).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan dasar: frasa non-spesifik arah $\rightarrow \neq$; frasa pembesaran besaran $\rightarrow >$; frasa pengecilan besaran $\rightarrow <$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) definisikan metrik numerik yang diukur; (2) lingkari kata kerja perubahan; (3) uji apakah perubahan yang dikhawatirkan menaikkan atau menurunkan angka metrik tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'mempercepat durasi proses di bawah 20 menit' memakai metrik durasi sehingga $H_1: \mu < 20$; 'meningkatkan kecepatan produksi di atas 20 unit/menit' memakai metrik laju sehingga $H_1: \mu > 20$. Latihan: analisis empat kalimat berita mutu produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penerjemahan model regresi atau interaksi faktorial.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan teori arah uji Bab 9 menjadi keterampilan membaca soal. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.2 (kata kunci arah hipotesis); Montgomery &amp; Runger (2018), Seksi 9-1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata 'berbeda' dan memaksakan tanda '$>$' hanya karena peneliti secara pribadi berharap terjadi kenaikan.</p>

  </details>

  <details>
  <summary><h3>B. Uji sepihak pada batas spesifikasi minimum dan maksimum</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konteks industri dan regulasi ketika hanya satu arah pelanggaran yang memiliki konsekuensi mutu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip kehati-hatian pada ambang batas keamanan produk, dosis obat, atau isi bersih kemasan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Batas minimum (mis. berat bersih kemasan, kuat tekan beton): fokus deteksi $H_1: \mu < \mu_0$.</li><li>Batas maksimum (mis. kadar logam berat, persentase cacat): fokus deteksi $H_1: \mu > \mu_0$.</li><li>Kesesuaian posisi status quo dengan standar regulasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip batas kepatuhan: letakkan kondisi 'memenuhi syarat' pada $H_0$ dan kondisi 'melanggar batas bahaya' pada $H_1$ bila audit mencari bukti pelanggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) catat batas spesifikasi regulator; (2) kenali apakah pelanggaran terjadi di bawah batas atau di atas batas; (3) kunci $H_1$ pada arah pelanggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baku mutu kadar nitrat air minum maksimal 50 mg/L. Inspektorat mencari bukti pencemaran melebihi baku mutu: $H_0: \mu \le 50$ lawan $H_1: \mu > 50$. Latihan: rumuskan arah uji untuk uji kuat tekan beton minimum 25 MPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail aturan sampling penerimaan Lot AQL/LTPD dibahas pada rumpun 06 (Pengendalian Kualitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual langsung menuju studi BDKT pada Bab 15. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2 (batas spesifikasi sepihak); Kementerian Perdagangan RI (2011), Pasal 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji pelanggaran kadar racun memakai uji dua arah sehingga perhatian dan peluang ekor terbagi ke arah yang aman.</p>

  </details>

  <details>
  <summary><h3>C. Uji dua arah pada pemantauan penyimpangan target</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan pergeseran baik ke atas maupun ke bawah sama-sama merugikan proses.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi situasi kalibrasi alat, dosis farmasi, dan dimensi mekanik presisi yang menuntut uji dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Target nominal ganda: terlalu kecil merugikan konsumen, terlalu besar memboroskan bahan atau merusak komponen.</li><li>Contoh kalibrasi neraca analitik dan presisi poros mesin CNC.</li><li>Keunggulan uji dua arah sebagai pendekatan konservatif saat arah efek belum pasti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk pasangan dua sisi: $H_0: \theta = \theta_0$ lawan $H_1: \theta \neq \theta_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan desain: bila baik $\theta < \theta_0$ maupun $\theta > \theta_0$ memicu tindakan korektif, gunakan uji dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tablet obat mengandung 500 mg zat aktif. Kurang dari 500 mg mengurangi khasiat; lebih dari 500 mg berisiko toksisitas. Oleh karena itu pengujian memakai $H_1: \mu \neq 500$ mg. Latihan: sebutkan dua contoh proses laboratorium yang wajib memakai uji dua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Interval toleransi dua arah bagi tiap unit individual dibahas pada rumpun 06, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 10B agar pembaca menguasai spektrum penuh masalah lapangan. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.2.2 (pemantauan penyimpangan target); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji satu sisi pada kalibrasi alat ukur padahal simpangan negatif dan positif sama-sama menandakan kerusakan.</p>

  </details>

  <details>
  <summary><h3>D. Larangan mengubah arah uji setelah melihat data</h3></summary>

  <p><strong>Catatan:</strong> Membahas risiko bias konfirmasi dan pembengkakan tingkat kesalahan bila arah hipotesis ditentukan pasca-observasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara matematis sederhana mengapa beralih dari uji dua arah ke satu arah setelah melihat tanda $\bar{x}-\mu_0$ menggandakan peluang salah tolak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Penggandaan peluang kesalahan tipe I efektif dari $\alpha$ menjadi mendekati $2\alpha$ bila arah dipilih berdasarkan tanda sampel.</li><li>Studi kasus perubahan mendadak dari $Z_{\text{kritis}}=1,96$ ke $1,645$ saat $Z_{\text{hitung}}=1,78$.</li><li>Beda antara hipotesis terarah ilmiah dengan rasionalisasi sesudah kejadian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pengguna selalu memilih ekor sesuai tanda $\bar{X} - \mu_0$ dengan ambang $c_{\alpha}$, maka $P(\text{tolak } H_0 \mid H_0) = P(|T| \ge c_{\alpha}) = 2\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan disiplin: (1) kunci arah uji pada protokol awal; (2) bila muncul temuan tak terduga di arah berlawanan, catat sebagai hipotesis baru untuk penelitian sampel independen berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang analis menguji $H_1: \mu \neq 100$ pada $\alpha=0,05$, memperoleh $Z=1,78$ (gagal tolak karena $<1,96$), lalu mengubah $H_1$ menjadi $\mu > 100$ agar lolos $1,645$. Secara praktis, prosedur itu memiliki tingkat salah tolak sejati 10%, bukan 5%. Latihan: jelaskan cacat metodologis pada skenario serupa di bidang pendidikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan lanjutan HARKing dan <em>p-hacking</em> merupakan cakupan Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 7D dan daftar kesalahan Bab 12. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 4 (larangan penentuan arah pasca-data); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'pengujian tetap bertaraf 5%' padahal arah hipotesis baru ditentukan sesudah ringkasan sampel dicetak.</p>

  </details>

  <details>
  <summary><h3>E. Mendokumentasikan justifikasi arah uji</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan format catatan singkat yang membuktikan alasan pemilihan satu sisi atau dua sisi bersifat objektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kebiasaan menulis 1–2 kalimat dasar teori atau regulasi untuk setiap pilihan arah hipotesis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Isi justifikasi: sumber klaim, konsekuensi praktis, serta rujukan standar/teori.</li><li>Membedakan alasan yang bertumpu pada desain fisik dari sekadar harapan subjektif.</li><li>Keterlacakan bagi peninjau sejawat atau auditor mutu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen catatan protokol: <code>Arah Uji</code>, <code>Dasar Pemilihan</code> (teori/regulasi/risiko), dan <code>Tanggal Kunci Protokol</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: sebelum menarik sampel, tulis satu kalimat 'Uji satu sisi kiri dipilih karena regulasi hanya membatasi kekurangan isi di bawah kuantitas nominal.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk uji waktu respons server baru, dokumentasi mencatat 'Uji dua sisi dipilih karena perubahan arsitektur dapat mempercepat maupun memperlambat waktu tanggap akibat beban sinkronisasi.' Latihan: tulis justifikasi formal untuk pengujian masa simpan roti kemasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup templat praregistrasi riset klinis internasional seperti CONSORT.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan disiapkan langsung ke kolom dokumentasi Bab 11. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 4 (dokumentasi transparansi protokol); Montgomery &amp; Runger (2018), Seksi 9-1.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Meninggalkan keputusan satu sisi tanpa catatan alasan sehingga peninjau meragukan integritas analisis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel langkah pengujian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun alat bantu kerja terstruktur berupa tabel matriks langkah pengujian, pemetaan parameter, dan daftar periksa keterlacakan.</p>

  <details>
  <summary><h3>A. Format matriks tujuh langkah standar</h3></summary>

  <p><strong>Catatan:</strong> Merancang satu lembar kerja tabel ringkas yang memuat ketujuh tahap pengujian dalam urutan tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menyusun laporan pengujian yang rapi, seragam, dan mudah diperiksa ulang baris demi baris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Struktur kolom: Nomor Langkah | Komponen | Isian Kasus | Status Verifikasi.</li><li>Integrasi seluruh elemen dari Bab 8 ke dalam satu tampilan visual.</li><li>Kemudahan perbandingan antar-studi dalam satu folder audit mutu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh baris baku: (1) Parameter, (2) $H_0$ dan $H_1$, (3) $\alpha$ &amp; Asumsi, (4) Statistik Uji, (5) Wilayah Kritis, (6) Hitung &amp; Putusan, (7) Kesimpulan Kontekstual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai: isi baris 1–5 seluruhnya sebelum membuka berkas data; baru isi baris 6–7 setelah sampel dihitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kasus baut 10 mm (Bab 8), baris 5 mencatat '$|Z| \ge 1,96$' dan baris 6 mencatat '$Z=2,00 \in R \Rightarrow$ Tolak $H_0$'. Latihan: isi matriks tujuh langkah kosong untuk data uji ketebalan kertas karton.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan perangkat lunak otomatis; format tabel dirancang sebagai lembar kerja audit manual maupun digital.</p>

  <h4>Keterkaitan</h4>
  <p>Meringkas seluruh Bab 8 ke format operasional siap pakai pada Bab 15 dan Bab 18. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1.6 (matriks langkah standar); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi baris 6 terlebih dahulu lalu menyesuaikan baris 2 dan 5 agar sesuai dengan hasil hitungan.</p>

  </details>

  <details>
  <summary><h3>B. Tabel pemetaan jenis masalah ke hipotesis dan statistik</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan tabel referensi cepat yang menghubungkan objek ukur, parameter, dan keluarga statistik uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempercepat tahap identifikasi awal pada soal cerita maupun pemeriksaan lapangan tanpa salah memilih keluarga uji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Baris rata-rata satu sampel ($\sigma$ diketahui vs tak diketahui).</li><li>Baris proporsi satu sampel (data biner sukses/gagal).</li><li>Baris varians satu sampel (uji kestabilan/keseragaman proses).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pemetaan: Jenis Data | Parameter Sasaran | Statistik Uji Baku | Sebaran Nol | Syarat Utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencarian: cari tipe variabel di kolom pertama, periksa informasi tambahan ($\sigma$ diketahui/tidak), lalu catat keluarga statistik uji dan syaratnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri: Numerik kontinu, $\sigma$ tak diketahui | $\mu$ | $t = (\bar{X}-\mu_0)/(s/\sqrt{n})$ | $t_{n-1}$ | Sampel acak, mendekati Normal. Latihan: tambahkan dua baris contoh untuk kasus proporsi cacat dan varians mesin bubut.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog penuh dua sampel (uji $t$ Welch, berpasangan, beda proporsi, dan uji $F$) menjadi milik Buku 16–17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan materi Bab 4 dengan latihan perumusan Bab 13. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Bab 10 (pemetaan parameter ke statistik); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus dari tabel pemetaan tanpa memeriksa kolom syarat utama.</p>

  </details>

  <details>
  <summary><h3>C. Tabel ringkas titik kritis baku</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan kumpulan nilai batas kuantil yang paling sering digunakan dalam pengujian pengantar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mengecek kewajaran angka titik kritis dengan cepat pada taraf $\alpha = 0,10$, $0,05$, dan $0,01$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Nilai kritis $Z$ standar untuk satu arah dan dua arah pada tiga taraf nyata lazim.</li><li>Contoh perbandingan singkat $t_{df}$ pada $df = 10, 20, 30, \infty$.</li><li>Pengingat konvensi pembulatan tiga angka desimal untuk kerja manual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai rujukan terverifikasi: $z_{0,05}=1,645$, $z_{0,025}=1,960$, $z_{0,01}=2,326$, $z_{0,005}=2,576$, $z_{0,10}=1,282$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pakai: gunakan tabel ringkas hanya untuk pemeriksaan cepat; untuk derajat bebas spesifik ($df$ bukan kelipatan 10), rujuk tabel lengkap atau fungsi kuantil komputer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemeriksaan: seorang mahasiswa menulis titik kritis uji $Z$ satu ekor kanan $\alpha = 0,01$ sebesar $2,576$. Cek tabel ringkas menunjukkan $2,576$ adalah milik dua ekor, sedangkan nilai tepat satu ekor kanan ialah $2,326$. Latihan: susun baris $t$ untuk $df = 15$ dan $24$ pada $\alpha=0,05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat lampiran tabel distribusi lengkap ratusan baris.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan latihan numerik Bab 14. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (nilai kritis baku); Hogg, McKean &amp; Craig (2019), Lampiran Tabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $Z$ dari tabel ringkas untuk sampel kecil ($n = 9$) ketika $\sigma$ tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi syarat asumsi dan parameter desain</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan blok metadata ringkas guna merekam rincian sampel dan bukti pemeriksaan awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap pengujian dapat direplikasi pihak lain dengan kondisi desain yang sepenuhnya transparan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Identitas populasi sasaran dan kerangka sampling.</li><li>Catatan ukuran sampel ($n$), metode acak, dan penanganan data hilang atau pencilan.</li><li>Alat bantu hitung atau versi perangkat lunak yang dipakai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen metadata: <code>Sumber Data</code>, <code>n</code>, <code>Metode Sampling</code>, <code>Status Pencilan</code>, <code>Status Normalitas</code>, <code>Perangkat Hitung</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: isi metadata bersamaan dengan baris 3 matriks utama; simpan tautan berkas data mentah bila tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sumber: timbangan digital lini A terkalibrasi; $n=36$; sampling sistematis tiap 20 menit; tidak ada data hilang; histogram simetris.' Latihan: rancang blok metadata untuk survei kepuasan penumpang kereta.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pengarsipan data penelitian berskala institusi tidak diuraikan mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang standar pelaporan profesional Bab 17 dan Bab 18. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 4 (pelaporan metadata desain); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai $T_{\text{hitung}}$ tanpa menyertakan ukuran sampel $n$ maupun cara pengambilan datanya.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit keterlacakan langkah</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 11 dengan checklist verifikasi akhir sebelum hasil pengujian dirilis ke pembaca.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi risiko kesalahan hitung, ketidaksinkronan simbol, dan kesimpulan melampaui bukti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cek konsistensi tanda $H_1$ terhadap letak wilayah kritis.</li><li>Cek ulang satuan, pembulatan, serta keakuratan penarikan akar $\sqrt{n}$.</li><li>Cek bahasa kesimpulan agar bebas frasa 'menerima $H_0$ secara mutlak'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar cek 6 butir: (1) Parameter benar? (2) $=$ di $H_0$? (3) $\alpha$ ditetapkan awal? (4) Rumus cocok syarat? (5) Arah ekor cocok $H_1$? (6) Kesimpulan kontekstual akurat?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan peninjauan mandiri dari atas ke bawah setelah seluruh tabel terisi; minta rekan memeriksa ulang butir 2 dan 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh temuan audit: pada laporan praktikum, $H_1: \mu < 100$ namun aturan putusan tertulis 'tolak $H_0$ bila $t \ge 1,753$'. Butir 5 langsung menangkap ketidaksinkronan arah. Latihan: gunakan 6 butir cek untuk menilai satu draf pengujian singkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit statistik lanjutan terkait daya uji dan pengujian berganda menjadi porsi Buku 15 dan 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan evaluatif langsung menuju daftar kesalahan Bab 12. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4 (audit keterlacakan); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan laporan segera setelah kalkulasi selesai tanpa memverifikasi kesesuaian tanda dan satuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum perumusan uji</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji lima kekeliruan struktural paling sering ditemui dalam perumusan dan pelaksanaan awal uji hipotesis beserta prosedur koreksinya.</p>

  <details>
  <summary><h3>A. Menulis statistik sampel di dalam hipotesis</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kebiasaan keliru menaruh $\bar{x}$, $\hat{p}$, atau $s^2$ pada pernyataan $H_0$ dan $H_1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa statistik sampel sudah diketahui nilainya dari pengamatan sehingga tidak masuk akal untuk dihipotesiskan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Contoh kekeliruan: $H_0: \bar{x} = 50$ lawan $H_1: \bar{x} \neq 50$.</li><li>Alasan logis: jika $\bar{x} = 52$, perbandingan langsung sudah selesai tanpa perlu probabilitas.</li><li>Perbaikan ke simbol populasi $\mu, p, \sigma^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hipotesis selalu berupa pernyataan atas parameter tak diketahui $\theta \in \{\mu, p, \sigma^2\}$, bukan statistik sampel $\hat{\theta} \in \{\bar{x}, \hat{p}, s^2\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Deteksi &amp; perbaikan: pindai semua simbol pada baris $H_0$ dan $H_1$; ganti setiap huruf Latin beraksen/sampel dengan simbol Yunani atau parameter populasi sepadannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: '$H_0: \hat{p} = 0,20$'. Benar: '$H_0: p = 0,20$' dengan $p$ adalah proporsi seluruh populasi pelanggan. Latihan: perbaiki empat rumusan hipotesis yang mencampuradukkan $\bar{x}$ dan $\mu$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyoroti kesalahan notasi hipotesis satu parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin notasi dari Subbab 1C dan 2C. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.1 (kesalahan simbol parameter); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis '$H_0: \mu = \bar{x}$' yang menyamakan parameter populasi dengan angka sampel sendiri.</p>

  </details>

  <details>
  <summary><h3>B. Menempatkan tanda kesetaraan pada hipotesis alternatif</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi akibat rusaknya batas distribusi nol bila tanda $=$, $\le$, atau $\ge$ masuk ke $H_1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa pernyataan $H_1$ wajib berupa ketaksamaan ketat ($<$, $>$, atau $\neq$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bentuk keliru: $H_0: \mu < 10$ dan $H_1: \mu \ge 10$.</li><li>Akibat matematis: titik batas $\mu = 10$ jatuh ke $H_1$, meninggalkan ambiguitas pada batas wilayah kritis.</li><li>Cara menukar klaim tanpa mengubah esensi masalah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kerangka klasik Neyman-Pearson, nilai batas $\theta = \theta_0$ wajib termasuk dalam $\Theta_0$ agar supremum peluang salah tolak tercapai di $\theta_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi: pindahkan pernyataan yang mengandung '=' ke baris $H_0$, lalu tuliskan komplemen ketaksamaan ketatnya pada $H_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: '$H_0: \mu > 100$, $H_1: \mu \le 100$'. Benar: '$H_0: \mu \le 100$, $H_1: \mu > 100$'. Latihan: betulkan tiga pasangan hipotesis terbalik tanda batasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model Bayesian yang memberi peluang prior kontinu tanpa mengunci titik batas khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi aturan Bab 2A dan Bab 3C. <em>Sumber rujukan:</em> Casella &amp; Berger (2002), Seksi 8.1 (penempatan tanda kesetaraan); Neyman &amp; Pearson (1933), hlm. 297.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan klaim produsen bertanda '$=$' ke dalam $H_1$ hanya karena itu kalimat pertama pada soal.</p>

  </details>

  <details>
  <summary><h3>C. Membalik arah ketaksamaan setelah mengamati rata-rata sampel</h3></summary>

  <p><strong>Catatan:</strong> Membongkar kesalahan memilih tanda $H_1$ berdasarkan arah penyimpangan $\bar{x}$ dibandingkan $\mu_0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana praktik tersebut membatalkan validitas uji sebelum angka kritis dibaca.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Contoh: karena $\bar{x} = 48 < 50$, mahasiswa otomatis menulis $H_1: \mu < 50$ padahal soal menanyakan 'apakah berubah'.</li><li>Perbedaan mendasar antara arah dugaan riset dan arah fluktuasi kebetulan sampel.</li><li>Cara mencegahnya dengan membaca pertanyaan tanpa melihat angka sampel dulu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penetapan $\Theta_1$ bersifat independen dari data: $\Theta_1$ ditentukan dari pertanyaan awal, bukan dari tanda $\hat{\theta} - \theta_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi: tutup baris angka ringkasan sampel ($\bar{x}, s, n$), baca ulang pertanyaan inti, tulis $H_0$ dan $H_1$, baru buka kembali angka sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal berbunyi 'apakah rata-rata berat berbeda dari 500 g?' lalu memberi $\bar{x} = 508$ g. Hipotesis yang sah ialah $H_1: \mu \neq 500$, bukan $H_1: \mu > 500$. Latihan: koreksi dua kasus serupa dengan sampel di bawah nilai target.</p>

  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan bahasan integritas protokol Subbab 10D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penegas etis sebelum masuk ke latihan Bab 13 dan studi kasus Bab 18. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 4 (bias arah pasca-observasi); Montgomery &amp; Runger (2018), Seksi 9-1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap arah $H_1$ salah jika ternyata tanda statistik uji berlawanan dengan prediksi awal.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan pemeriksaan syarat independensi dan sebaran</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kegagalan uji yang muncul saat rumus parametrik dipaksa bekerja pada data berkorelasi atau sangat miring.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi ilustrasi bagaimana pelanggaran asumsi mendistorsi peluang ekor sebenarnya jauh dari nilai $\alpha$ nominal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengambil sampel dari satu kelompok tunggal lalu menyimpulkannya bagi seluruh populasi.</li><li>Menghiraukan pencilan tunggal ekstrem pada sampel kecil ($n < 15$) saat menghitung $\bar{x}$ dan $s$.</li><li>Menggabungkan data sebelum dan sesudah pada subjek yang sama seolah-olah independen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakvalidan rumus terjadi bila asumsi $X_i \stackrel{\text{i.i.d.}}{\sim} F(\theta_0)$ dilanggar secara berat sehingga $P_{\text{asli}}(T \in R \mid H_0) \neq \alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pencegahan: selalu jalankan inspeksi plot titik/histogram dan audit metode sampling sebelum menghitung nilai $Z$, $t$, atau $\chi^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur kadar kolesterol 12 pasien sebelum dan sesudah diet tetapi melupakan sifat berpasangannya akan merusak estimasi galat baku. Latihan: sebutkan dampak satu pencilan besar terhadap $\bar{x}$, $s$, dan nilai uji $t$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan teknis transformasi data dan uji nonparametrik diserahkan pada rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran dari Bab 1E dan Bab 4E. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1 (dampak pelanggaran asumsi); Hogg, McKean &amp; Craig (2019), Seksi 4.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini komputer yang mengeluarkan nilai uji presisi enam desimal otomatis menjamin validitas statistik.</p>

  </details>

  <details>
  <summary><h3>E. Salah menafsirkan gagal menolak sebagai bukti kebenaran nol</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan klaim berlebih yang menganggap ketiadaan penolakan sama dengan pembuktian status quo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan kerangka evaluasi kritis ketika membaca kesimpulan laporan atau iklan yang berlindung di balik 'tidak signifikan'.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Frasa menyesatkan: 'terbukti tidak ada perbedaan' atau 'obat aman total karena $H_0$ tidak ditolak'.</li><li>Keterbatasan sampel kecil dalam menangkap simpangan nyata yang cukup besar.</li><li>Cara menulis kesimpulan yang jujur terhadap ketidakpastian sampel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logika: $(T \notin R) \not\Rightarrow (H_0 \text{ benar})$; hanya berarti data belum bertentangan secara ekstrem dengan $H_0$ pada taraf $\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji redaksi: periksa apakah kesimpulan memuat kata 'terbukti sama', 'membuktikan tidak ada', atau 'diterima mutlak', lalu perhalus menjadi pernyataan ketidakcukupan bukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim 'uji laboratorium membuktikan minuman tidak mengandung pengawet berbahaya karena gagal menolak $H_0$' harus dikoreksi menjadi 'pada taraf $\alpha$, sampel belum memberi bukti cukup bahwa kadar melampaui ambang batas'. Latihan: evaluasi dua kalimat kesimpulan siaran pers.</p>

  <h4>Batas Cakupan</h4>
  <p>Kuantifikasi peluang gagal menolak saat $H_0$ salah (kesalahan tipe II/$\beta$) menjadi fokus Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 7C dan menyiapkan penalaran kritis Bab 16–17. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 6 (bahaya klaim kebenaran nol); Casella &amp; Berger (2002), Seksi 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah 'menerima $H_0$' sebagai sinonim kepastian ilmiah mutlak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan merumuskan hipotesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi rangkaian latihan terstruktur lintas konteks nyata untuk mempertajam keterampilan menyusun pasangan $H_0$ dan $H_1$ yang bebas cacat.</p>

  <details>
  <summary><h3>A. Latihan klaim rata-rata produksi</h3></summary>

  <p><strong>Catatan:</strong> Melatih perumusan pasangan hipotesis parameter $\mu$ dari berbagai standar manufaktur dan layanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan notasi baku, satuan fisik, dan aturan tanda kesetaraan pada persoalan kuantitatif kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus pengisian kaleng cat nominal 1,0 liter.</li><li>Kasus waktu pengisian daya baterai ponsel maksimum 60 menit.</li><li>Kasus kalibrasi berat tablet farmasi tepat 250 mg.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter sasaran $\mu$ dinyatakan lengkap dengan satuan asli (liter, menit, mg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pengerjaan: (1) tulis definisi verbal $\mu$; (2) tandai batas spesifikasi $\mu_0$; (3) susun $H_0$ dan $H_1$; (4) jelaskan apakah satu sisi atau dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: produsen ingin memastikan rata-rata daya tahan kabel minimal 5.000 tekukan. Pengawas menguji potensi mutu di bawah standar: $H_0: \mu \ge 5.000$ tekukan, $H_1: \mu < 5.000$ tekukan. Latihan: selesaikan 3 kasus kaleng cat, baterai, dan tablet farmasi di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai uji $Z$ atau $t$ pada bab ini (difokuskan ke perumusan).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2, Bab 3, dan Bab 10. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Latihan Seksi 9-2 (klaim rata-rata produksi); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis '$H_0: \mu = 5.000$' untuk pertanyaan kepatuhan sepihak padahal seluruh rentang $\mu \ge 5.000$ memenuhi syarat.</p>

  </details>

  <details>
  <summary><h3>B. Latihan klaim proporsi cacat dan respons</h3></summary>

  <p><strong>Catatan:</strong> Melatih terjemahan masalah persentase atau kejadian biner ke pasangan hipotesis parameter $p$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan konversi persen ke desimal $[0, 1]$ serta kejelasan definisi 'kejadian sukses' yang diukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus klaim tingkat kelulusan kursus daring di atas 80%.</li><li>Kasus ambang produk cacat pengiriman maksimal 2,5%.</li><li>Kasus survei perubahan pangsa pasar dari nilai historis 35%.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter $p \in [0, 1]$ adalah proporsi populasi; konversi persen selalu dibagi 100 (mis. $2,5\% = 0,025$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) definisikan apa yang dihitung sebagai 'sukses' (mis. produk cacat); (2) ubah persentase klaim ke desimal $p_0$; (3) tuliskan pasangan $H_0$ dan $H_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: klaim tingkat cacat tidak lebih dari 2,5% diuji untuk mendeteksi pelanggaran: $H_0: p \le 0,025$ lawan $H_1: p > 0,025$. Latihan: rumuskan hipotesis untuk kasus kelulusan kursus 80% dan pangsa pasar 35%.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji statistik dua proporsi dan proporsi gabung menjadi milik Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi variasi parameter di Subbab 13A. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.8 (klaim proporsi populasi); Montgomery &amp; Runger (2018), Seksi 9-5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan angka persen mentah ($p = 2,5$) alih-alih nilai peluang desimal ($p = 0,025$).</p>

  </details>

  <details>
  <summary><h3>C. Latihan klaim keragaman dan varians</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyusunan hipotesis untuk konsistensi atau kestabilan proses menggunakan $\sigma^2$ atau $\sigma$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan persoalan nilai rata-rata dari persoalan keseragaman dimensi yang diuji lewat varians.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus penguji kestabilan suhu inkubator laboratorium ($\sigma \le 0,5^\circ$C).</li><li>Kasus membandingkan variabilitas mesin pengemas baru terhadap batas lama $\sigma_0^2 = 16\text{ g}^2$.</li><li>Konversi hati-hati antara $\sigma$ dan $\sigma^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika standar dinyatakan dalam simpangan baku $\sigma_0$, maka varians nolnya adalah $\sigma_0^2$ (satuan ikut dikuadratkan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan pertanyaan menyangkut 'sebaran/konsistensi/fluktuasi'; (2) konversi $\sigma_0$ ke $\sigma_0^2$ bila menulis dalam bentuk varians; (3) susun pasangan $H_0$ dan $H_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: inkubator harus stabil dengan simpangan baku tidak melebihi $0,5^\circ$C. Dugaan inkubator kurang stabil ditulis $H_0: \sigma^2 \le 0,25\,(^\circ\text{C})^2$ lawan $H_1: \sigma^2 > 0,25\,(^\circ\text{C})^2$. Latihan: rumuskan hipotesis untuk presisi diameter lensa ($\sigma_0 = 0,02$ mm).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan distribusi $\chi^2$ dan tabel kritisnya diletakkan di Bab 14C dan Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kemampuan perumusan di luar parameter pusat. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-4 (klaim varians &amp; kestabilan); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan nilai $\sigma_0$ ketika menuliskan hipotesis dalam simbol $\sigma^2$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membedakan klaim sepihak kiri dan kanan</h3></summary>

  <p><strong>Catatan:</strong> Mengasah ketajaman memilih arah $<$, $>$, atau $\neq$ pada kasus yang memiliki bingkai sudut pandang berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana satu situasi nyata bisa menghasilkan arah $H_1$ berbeda tergantung siapa pengambil keputusannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sudut pandang produsen ingin membuktikan produk lebih awet ($H_1: \mu > \mu_0$).</li><li>Sudut pandang lembaga konsumen menguji dugaan kekurangan kinerja ($H_1: \mu < \mu_0$).</li><li>Sudut pandang auditor teknis memantau deviasi netral ($H_1: \mu \neq \mu_0$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengaitan eksplisit: <code>Aktor</code> $\rightarrow$ <code>Risiko Utama</code> $\rightarrow$ <code>Arah H_1</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: baca ulang siapa yang melakukan pengujian dan klaim mana yang memerlukan bukti kuat sebelum dipercaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada klaim cat tahan cuaca 5 tahun, produsen baru perlu membuktikan catnya melampaui 5 tahun ($H_1: \mu > 5$), sementara badan pengawas yang menerima keluhan pengelupasan dini menguji $H_1: \mu < 5$. Latihan: susun dua pasangan hipotesis berbeda untuk kasus masa pakai ban kendaraan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kerugian finansial kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2D dan Bab 10 ke analisis kasus nyata Bab 17–18. <em>Sumber rujukan:</em> Neyman &amp; Pearson (1933), hlm. 297 (posisi beban pembuktian aktor); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghasilkan pasangan hipotesis yang menguntungkan klaim pribadi tanpa meletakkan beban pembuktian di $H_1$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit dan koreksi pasangan hipotesis rancu</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan pembaca pada peran pemeriksa mutu yang menemukan serta membetulkan pasangan hipotesis cacat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan seluruh aturan Bab 2, 3, dan 12 melalui soal diagnosis kesalahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Diagnosis pasangan dengan statistik sampel ($\bar{x}$ atau $\hat{p}$).</li><li>Diagnosis pasangan tumpang tindih ($\ge$ dan $\le$).</li><li>Diagnosis pasangan dengan celah nilai kosong atau '=' di $H_1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap koreksi memuat 3 komponen: <code>Jenis Cacat</code>, <code>Alasan Singkat</code>, dan <code>Rumusan Perbaikan</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: periksa (1) simbol parameter, (2) posisi tanda '=', (3) saling asing $\Theta_0 \cap \Theta_1 = \emptyset$, (4) kesesuaian satuan dan arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: '$H_0: \bar{x} < 15$, $H_1: \bar{x} \ge 15$'. Cacat: memakai statistik sampel dan meletakkan '=' di $H_1$. Perbaikan: '$H_0: \mu \ge 15$, $H_1: \mu < 15$'. Latihan: diagnosis dan perbaiki lima pasangan cacat yang memuat kombinasi kesalahan notasi persen, celah nilai, dan tanda.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tahap perumusan hipotesis semata.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan siap beralih ke latihan penentuan wilayah kritis Bab 14. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.1–10.2 (audit rumusan hipotesis); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memperbaiki satu cacat (mis. mengganti $\bar{x}$ menjadi $\mu$) namun membiarkan tanda '=' tertinggal di $H_1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan wilayah kritis</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan perhitungan sistematis untuk menentukan titik kritis, wilayah penolakan, dan konversi ke batas skala asli pada sebaran $Z$, $t$, dan $\chi^2$.</p>

  <details>
  <summary><h3>A. Menentukan titik kritis Z pada berbagai taraf nyata</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketepatan menarik nilai $z_{\alpha}$ dan $z_{\alpha/2}$ untuk variasi taraf nyata dan arah uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan ketelitian tanda positif, negatif, dan simetri ekor pada distribusi Normal baku.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan uji satu ekor kanan ($\alpha = 0,10; 0,05; 0,01$).</li><li>Latihan uji satu ekor kiri dengan pencantuman tanda minus.</li><li>Latihan uji dua ekor dengan pembagian $\alpha/2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku: $z_{0,10}=1,282$, $z_{0,05}=1,645$, $z_{0,025}=1,960$, $z_{0,01}=2,326$, $z_{0,005}=2,576$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan arah uji; (2) bagi $\alpha$ dengan 2 hanya jika dua arah; (3) tentukan tanda batas; (4) tulis himpunan $R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji kiri $\alpha = 0,01$ $\rightarrow$ batas $-z_{0,01} = -2,326$, sehingga $R = \{z : z \le -2,326\}$. Uji dua arah $\alpha = 0,10$ $\rightarrow \pm z_{0,05} = \pm 1,645$. Latihan: lengkapi empat kombinasi $\alpha$ (termasuk $\alpha=0,02$) untuk arah kanan, kiri, dan dua sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai sebaran $N(0,1)$ sebagai latihan titik kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6B dan Bab 11C secara praktis. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (kuantil baku Z); Montgomery &amp; Runger (2018), Seksi 9-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar $z_{0,05}$ ($1,645$) dengan $z_{0,025}$ ($1,960$) pada soal yang sudah tegas menyebutkan uji sepihak.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan titik kritis t dengan derajat bebas</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyesuaian nilai kritis berdasarkan ukuran sampel $n$ melalui derajat bebas $df = n - 1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan pergeseran titik kritis $t$ mendekati $Z$ ketika ukuran sampel bertambah besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung $df = n - 1$ dari ukuran sampel satu kelompok.</li><li>Membaca batas ekor tunggal dan ganda untuk $df$ kecil ($n=6, 10, 16, 25$).</li><li>Membandingkan titik kritis $t$ dengan batas $Z$ padanannya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi: $t_{\alpha, df}$ untuk ekor kanan; $-t_{\alpha, df}$ untuk ekor kiri; $\pm t_{\alpha/2, df}$ untuk dua ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $df = n - 1$; (2) tentukan luas satu ekor ($\alpha$ atau $\alpha/2$); (3) baca perpotongan baris $df$ dan kolom luas ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n = 25$ ($df = 24$), $\alpha = 0,05$ satu arah kiri memberi $-t_{0,05; 24} = -1,711$; dua arah memberi $\pm t_{0,025; 24} = \pm 2,064$. Latihan: bandingkan titik kritis untuk $n=8$, $n=15$, dan $n=61$ pada $\alpha=0,05$ dua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji dua sampel dengan rumus derajat bebas Welch dibahas di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 14A dan dipakai langsung pada studi kasus iklan Bab 18. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-3 (kuantil t dan derajat bebas); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan baris $df = n$ alih-alih $df = n - 1$, atau lupa bahwa sebaran $t$ untuk $n=10$ lebih lebar dari $Z$.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan wilayah kritis pada sebaran khi-kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembacaan dua batas asimetris tak negatif pada distribusi $\chi^2$ untuk pengujian varians.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus kebiasaan keliru memperlakukan $\chi^2$ seperti kurva simetris bernilai negatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Batas atas tunggal $\chi^2_{\alpha, df}$ untuk $H_1: \sigma^2 > \sigma_0^2$.</li><li>Batas bawah tunggal $\chi^2_{1-\alpha, df}$ untuk $H_1: \sigma^2 < \sigma_0^2$.</li><li>Pasangan batas dua ekor $(\chi^2_{1-\alpha/2, df};\, \chi^2_{\alpha/2, df})$ yang selalu positif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain $\chi^2 \ge 0$; konvensi luas kanan: $P(\chi^2_{df} \ge \chi^2_{p, df}) = p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $df = n - 1$; (2) tentukan luas kanan untuk masing-masing batas (kiri maupun kanan); (3) baca kedua batas positif dari tabel $\chi^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $df = 14$ dan $\alpha = 0,05$ dua arah, batas kiri (luas kanan $0,975$) adalah $5,629$ dan batas kanan (luas kanan $0,025$) adalah $26,119$. Jadi $R = \{\chi^2 : \chi^2 \le 5,629 \text{ atau } \chi^2 \ge 26,119\}$. Latihan: tentukan $R$ untuk uji satu arah kiri $df=12, \alpha=0,05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kebaikan suai dan tabel kontingensi $\chi^2$ dibahas pada rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup ragam tiga sebaran inti bersama Subbab 14A dan 14B. <em>Sumber rujukan:</em> Hogg, McKean &amp; Craig (2019), Bab 3 &amp; 8 (batas asimetris khi-kuadrat); Montgomery &amp; Runger (2018), Seksi 9-4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis '$\chi^2 \le -20,483$' untuk batas ekor kiri karena menyamakan sifatnya dengan sebaran $Z$.</p>

  </details>

  <details>
  <summary><h3>D. Mengonversi titik kritis standar ke batas skala asli</h3></summary>

  <p><strong>Catatan:</strong> Melatih penghitungan batas $\bar{x}_c$ langsung dalam satuan fisik soal (gram, detik, mm).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca memeriksa ulang apakah keputusan skor baku selalu konsisten dengan posisi rata-rata sampel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Rumus transformasi balik $\bar{x}_c = \mu_0 + z_c \cdot (\sigma/\sqrt{n})$.</li><li>Penerapan pada uji satu sisi kiri, satu sisi kanan, dan dua sisi.</li><li>Membandingkan $\bar{x}$ secara visual terhadap selang gagal tolak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku $SE = \sigma/\sqrt{n}$ (atau $s/\sqrt{n}$ untuk uji $t$); $\bar{x}_c = \mu_0 + c \cdot SE$ dengan tanda $c$ sesuai ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $SE$; (2) tentukan $c$ bertanda; (3) hitung $\bar{x}_c$; (4) tuliskan aturan penolakan langsung dalam satuan asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume pengisian oli $\mu_0 = 1.000$ mL, $\sigma = 20$ mL, $n = 16$, $\alpha = 0,05$ satu ekor kiri memberi $SE = 20/\sqrt{16} = 5,00$ mL dan $z_{0,05} = -1,645$, sehingga $\bar{x}_c = 1.000 - 1,645(5,00) = 991,775$ mL. Latihan: hitung kedua batas satuan asli untuk kasus dua arah $\alpha = 0,05$ dengan parameter oli yang sama ($z_{0,025} = 1,960$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada transformasi linier statistik rata-rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Subbab 6E ke eksekusi BDKT Bab 15. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2 (konversi titik kritis skala asli); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor pembagi $\sqrt{n}$ pada perhitungan $SE$ sehingga batas $\bar{x}_c$ melenceng jauh.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa keanggotaan nilai uji dalam wilayah kritis</h3></summary>

  <p><strong>Catatan:</strong> Melatih keputusan cepat dan akurat dengan menguji apakah $T_{\text{hitung}}$ masuk ke himpunan $R$ atau $R^c$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan baca pertidaksamaan negatif (mis. $-2,50$ vs $-1,645$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Perbandingan bilangan negatif pada garis bilangan uji kiri.</li><li>Perbandingan nilai mutlak pada uji dua arah.</li><li>Kasus batas persis dan dampak pembulatan desimal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ingat urutan garis bilangan: $-2,50 < -1,645$ (lebih jauh ke kiri, masuk $R$), sedangkan $-1,20 > -1,645$ (lebih dekat nol, masuk $R^c$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) gambar sketsa garis bilangan sederhana; (2) beri titik posisi $c$; (3) tandai letak $T_{\text{hitung}}$; (4) baca langsung apakah berada di dalam arsiran $R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji kiri $R = (-\infty; -1,645]$. Nilai $Z = -2,50$ masuk $R$ (Tolak $H_0$), sedangkan $Z = -1,40$ dan $Z = +2,10$ masuk $R^c$ (Gagal tolak $H_0$). Latihan: tentukan keputusan untuk enam nilai uji campuran pada skenario dua arah dan sepihak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengambilan keputusan bila hanya diberikan nilai-$p$ (cakupan Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan teknis Bab 14 sebelum studi terapan Bab 15. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (verifikasi keanggotaan wilayah kritis); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membaca bahwa $-2,50 > -1,645$ karena hanya membandingkan besarnya angka tanpa memperhatikan tanda minus.</p>

  </details>

  <details>
  <summary><h3>F. Latihan campuran memilih distribusi dan membaca batas kritis</h3></summary>

  <p><strong>Catatan:</strong> Menguji kemampuan pembaca menentukan sendiri apakah soal membutuhkan tabel $Z$, $t$, atau $\chi^2$ sebelum mencari titik kritis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan seluruh keterampilan Bab 14A–14C dalam format soal acak mirip evaluasi nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pemilihan distribusi dari petunjuk parameter ($\mu$ atau $\sigma^2$), status $\sigma$, dan ukuran sampel $n$.</li><li>Penetapan $df$ yang tepat saat diperlukan.</li><li>Penulisan himpunan wilayah kritis $R$ lengkap tanpa salah tanda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kode distribusi inti: $N(0,1)$ untuk $Z$, $t_{n-1}$ untuk $t$, dan $\chi^2_{n-1}$ untuk $\chi^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tandai parameter &amp; status $\sigma$; (2) pilih distribusi; (3) hitung $df$; (4) tentukan arah ekor; (5) tulis $R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Uji apakah varians waktu reaksi melebihi $4\text{ dtk}^2$ dari $n=16$ pengamatan pada $\alpha=0,05$.' Pilihan: $\chi^2_{15}$ satu ekor kanan, batas $\chi^2_{0,05; 15} = 24,996$, $R = \{\chi^2 : \chi^2 \ge 24,996\}$. Latihan: selesaikan empat soal campuran tanpa melihat label tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan uji dua sampel $F$ atau $t$ Welch (milik Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan teknis Bab 14 sebelum studi terapan Bab 15. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Bab 10 (latihan pemilihan distribusi); Montgomery &amp; Runger (2018), Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuka tabel $Z$ karena terbiasa, padahal soal menanyakan varians atau rata-rata sampel kecil tanpa $\sigma$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita dugaan isi kemasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menampilkan satu studi kasus terapan lengkap tentang verifikasi isi bersih Barang Dalam Keadaan Terbungkus (BDKT) berdasarkan regulasi metrologi legal Indonesia.</p>

  <details>
  <summary><h3>A. Konteks kuantitas nominal dan batas kesalahan diizinkan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan latar belakang hukum dan teknis penimbangan kemasan di Indonesia sebagai konteks realistis pengujian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan konsep statistik rata-rata populasi dengan standar kuantitas nominal ($Q_n$) dan pengawasan metrologi legal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengertian $Q_n$ (berat/volume tertera pada label kemasan) dan kuantitas sebenarnya.</li><li>Rujukan regulasi: Permendag No. 31/M-DAG/PER/10/2011 tentang BDKT (Lampiran III Batas Kesalahan yang Diizinkan) serta pengawasannya dalam Permendag No. 30 Tahun 2025.</li><li>Pemisahan uji rata-rata isi bersih lot dengan toleransi unit individual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q_n$ adalah kuantitas nominal terlabel; pengujian rata-rata memverifikasi apakah $\mu \ge Q_n$ atau terjadi kecenderungan kurang isi secara sistematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontekstualisasi: (1) catat nilai $Q_n$ dan satuan; (2) periksa instrumen timbang terkalibrasi; (3) pisahkan persoalan 'rata-rata kurang isi' dari 'cacat satuan di luar batas $T$'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kemasan kopi bubuk berlabel berat bersih $Q_n = 250$ g. Inspektur mengambil 36 bungkus acak dari lini pengemasan untuk mengecek apakah rata-rata isi sebenarnya jatuh di bawah 250 g. Latihan: identifikasi faktor pengukuran (seperti berat tare kemasan) yang wajib dikontrol sebelum menimbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan prosedur audit hukum resmi maupun tabel lengkap BKD Permendag untuk semua rentang berat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan seluruh kerangka Bab 1–14 ke konteks regulasi nyata. <em>Sumber rujukan:</em> Kementerian Perdagangan RI (2011), Pasal 3–6 &amp; Lampiran III BDKT; Kementerian Perdagangan RI (2025), Pasal 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih satu bungkus kecil di bawah 250 g sudah membuktikan seluruh lot gagal tanpa evaluasi sampel.</p>

  </details>

  <details>
  <summary><h3>B. Perumusan hipotesis dugaan kekurangan isi bersih</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pasangan $H_0$ dan $H_1$ sepihak kiri yang melindungi konsumen sekaligus adil bagi produsen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan beban pembuktian diletakkan pada dugaan pelanggaran kurang isi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Status quo kepatuhan: $H_0: \mu \ge 250$ g.</li><li>Dugaan pelanggaran kurang isi: $H_1: \mu < 250$ g.</li><li>Mengapa uji satu sisi kiri lebih tepat dibanding dua sisi untuk tujuan inspeksi kurang isi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan hipotesis BDKT: $H_0: \mu \ge Q_n$ lawan $H_1: \mu < Q_n$, dengan $\mu$ menyatakan rata-rata berat bersih seluruh bungkus pada lot produksi (gram).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) definisikan $\mu$ beserta satuannya; (2) masukkan batas patuh pada $H_0$; (3) nyatakan dugaan kekurangan pada $H_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kopi $Q_n = 250$ g, tulis $H_0: \mu \ge 250$ g dan $H_1: \mu < 250$ g. Latihan: rumuskan pasangan hipotesis serupa untuk produk air minum kemasan berlabel 600 mL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguji kesesuaian klaim maksimum kadar bahan kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 15A ke penetapan statistik uji pada Subbab 15C. <em>Sumber rujukan:</em> Kementerian Perdagangan RI (2011), Pasal 6 (kebenaran kuantitas BDKT); Montgomery &amp; Runger (2018), Seksi 9-1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik posisi sehingga dugaan kurang isi menjadi $H_0$, yang tidak mencerminkan asas pembuktian inspeksi.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan statistik uji dan wilayah kritis batas bawah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan taraf nyata, memeriksa syarat distribusi, serta menghitung batas penolakan baik baku maupun satuan asli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan dua bentuk aturan keputusan yang setara bagi analis statistik dan petugas lini pengemasan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Penetapan $\alpha = 0,05$ secara apriori dengan asumsi pengisian historis $\sigma = 6$ g diketahui dan $n = 36$.</li><li>Titik kritis baku $z_{0,05} = -1,645$.</li><li>Batas satuan asli $\bar{x}_c = 250 - 1,645(6/\sqrt{36}) = 248,355$ g.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Z = \frac{\bar{X} - 250}{6/\sqrt{36}} \sim N(0, 1)$ di bawah $H_0$ pada titik batas $\mu_0 = 250$ g; $R = \{z : z \le -1,645\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) verifikasi independensi sampel acak; (2) hitung $SE = 6/6 = 1,0$ g; (3) tentukan batas baku dan batas gramasi sebelum membuka hasil timbangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan putusan tertulis 'Tolak $H_0$ jika $Z_{\text{hitung}} \le -1,645$ (setara $\bar{x} \le 248,355$ g).' Latihan: hitung batas gramasi baru bila $\alpha$ diperketat menjadi $0,01$ ($z_{0,01} = 2,326$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus $\sigma$ tidak diketahui (uji $t$) diulas pada kajian iklan Bab 18 agar kedua jenis soal terwakili.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan lengkap di Subbab 15D. <em>Sumber rujukan:</em> Kementerian Perdagangan RI (2025), Pasal 10 (pengawasan BDKT); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas dua ekor $\pm 1,96$ padahal inspeksi hanya mencari bukti kekurangan isi.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan sampel dan keputusan statistik</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan substitusi numerik transparan atas simulasi data penimbangan 36 bungkus kopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan keselarasan hasil antara perbandingan nilai $Z$ dan perbandingan rata-rata dalam gram.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Data ringkasan: $n = 36$, $\bar{x} = 247,5$ g, $\sigma = 6$ g.</li><li>Galat baku $SE = 1,000$ g; statistik uji $Z_{\text{hitung}} = (247,5 - 250)/1,000 = -2,500$.</li><li>Keanggotaan: $-2,500 \le -1,645$ (dan $247,5 \le 248,355$), sehingga $H_0$ ditolak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi: $Z_{\text{hitung}} = -2,500 \in R = (-\infty; -1,645] \Rightarrow$ Tolak $H_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan: (1) catat rata-rata sampel; (2) hitung deviasi terhadap nominal ($-2,5$ g); (3) bagi dengan $SE$ ($1,0$ g); (4) cocokkan terhadap titik kritis dan catat keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $Z = -2,500$ jatuh jauh di kiri batas $-1,645$, $H_0$ ditolak pada taraf $\alpha = 0,05$. Latihan: ulangi perhitungan apabila rata-rata penimbangan adalah $\bar{x} = 248,8$ g.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka contoh merupakan ilustrasi pembelajaran statistik, bukan catatan kasus pabrik nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti komputasi bagi perumusan tindak lanjut di Subbab 15E. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-2 (perhitungan uji Z rata-rata); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada $-2,500$ lalu keliru menyimpulkan gagal menolak $H_0$.</p>

  </details>

  <details>
  <summary><h3>E. Kesimpulan kontekstual dan tindak lanjut mutu</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan penolakan $H_0$ menjadi pernyataan formal beserta saran tindakan operasional yang terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan pemisahan antara hasil uji statistik awal dengan investigasi teknis mesin pengemas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kalimat kesimpulan baku pada taraf $\alpha = 0,05$.</li><li>Langkah teknis operasional: penahanan sementara lot, kalibrasi ulang katup pengisi, penimbangan ulang sampel independen.</li><li>Catatan batas: hasil uji rata-rata tidak otomatis menjelaskan penyebab akar atau variasi tiap bungkus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan: 'Pada taraf nyata $\alpha = 0,05$, terdapat cukup bukti statistik bahwa rata-rata berat bersih kopi kemasan kurang dari kuantitas nominal 250 g.'</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelaporan: (1) sampaikan keputusan statistik; (2) sebut selisih aktual $-2,5$ g sebagai konteks besaran; (3) rekomendasikan pemeriksaan teknis tanpa melampaui data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim mutu dapat merekomendasikan penyesuaian setelan pengisi mesin sebesar $+2,5$ g hingga $+3,0$ g disertai pengujian konfirmasi ulang. Latihan: tuliskan paragraf rekomendasi bila hasil uji sebelumnya gagal menolak $H_0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis biaya penarikan produk dan desain peta kendali $\bar{X}-R$ diserahkan pada rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi pijakan diskusi kekuatan bukti di Bab 16. <em>Sumber rujukan:</em> Kementerian Perdagangan RI (2025), Pasal 28 (pelaporan hasil pengawasan); Wasserstein &amp; Lazar (2016), Prinsip 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuduh adanya kesengajaan kecurangan produsen murni dari satu angka statistik $Z = -2,500$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir kekuatan bukti</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun intuisi awal membaca seberapa jauh bukti sampel melampaui batas nol—termasuk pengantar ringan gagasan nilai-$p$—tanpa mengambil alih teori mendalam Buku 15 atau Buku 18.</p>

  <details>
  <summary><h3>A. Jarak relatif statistik uji dari pusat nol</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa nilai $|T|$ yang besar menunjukkan ketidakcocokan lebih ekstrem dibanding nilai di dekat pusat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca melihat uji hipotesis lebih kaya daripada sekadar label biner 'tolak/gagal'.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Skala intuisi jarak dalam satuan galat baku: $|Z| < 1$ umum, $|Z| \approx 2$ mulai janggal, $|Z| \ge 3$ sangat janggal di bawah $H_0$.</li><li>Mengapa selisih 2 g berarti sangat berbeda bila $SE = 0,5$ g versus $SE = 5$ g.</li><li>Visualisasi posisi relatif titik $T$ di sumbu mendatar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besar simpangan terstandar $|T| = \frac{|\hat{\theta} - \theta_0|}{SE}$ mengukur berapa kali galat baku nilai sampel menyimpang dari $\theta_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi cepat: (1) hitung $|T|$; (2) bandingkan letaknya terhadap kurva kepadatan nol; (3) bedakan hasil nyaris batas dengan hasil ekstrem di ujung ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji $Z$ satu ekor kanan $\alpha=0,05$ ($c=1,645$), nilai $Z=1,68$ sama-sama menolak $H_0$ dengan $Z=4,20$, tetapi tingkat kejanggalan datanya di bawah $H_0$ jauh berbeda. Latihan: urutkan empat nilai statistik uji dari bukti terlemah hingga terkuat terhadap $H_0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ukuran efek terstandar (seperti Cohen's $d$) yang menjadi bahasan Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Memperhalus pembacaan aturan biner Bab 7. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (jarak statistik uji dari nol); Casella &amp; Berger (2002), Seksi 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan $Z = 1,95$ dan $Z = 1,97$ seolah-olah dua dunia yang benar-benar bertolak belakang.</p>

  </details>

  <details>
  <summary><h3>B. Bukti dekat batas versus bukti jauh di ekor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kepekaan keputusan di sekitar titik kritis terhadap pembulatan, variasi sampling, atau asumsi minor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kehati-hatian ekstra ketika nilai uji berada tipis di tepi wilayah kritis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengertian zona perbatasan (<em>borderline result</em>) di sekitar titik kritis $c$.</li><li>Mengapa hasil di tepi batas menuntut pemeriksaan ulang asumsi dan replikasi sampel.</li><li>Kestabilan kesimpulan saat titik berada jauh di dalam daerah tolak atau gagal tolak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih tipis $|T - c| \approx 0$ menandakan keputusan peka terhadap sedikit gangguan asumsi distribusi maupun kesalahan pembulatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kehati-hatian: bila hasil berada dalam rentang tipis sekitar $c$, cek ulang data mentah, pencilan, pembulatan $SE$, dan pertimbangkan pengambilan sampel tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $c = 1,960$ dan $Z = 1,962$, pergeseran rata-rata sampel sebesar 0,001 g sudah mampu membalik putusan. Sebaliknya, pada $Z = 4,10$, hasil tetap menolak bahkan jika $\alpha$ diperketat menjadi $0,001$. Latihan: identifikasi skenario mana yang paling rentan terhadap satu pencilan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas formal di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pembahasan keputusan nyata di Bab 17. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 3 (kehati-hatian hasil dekat ambang); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tipis batas sebagai temuan 'sangat kokoh' hanya karena statusnya tertulis Tolak $H_0$.</p>

  </details>

  <details>
  <summary><h3>C. Pengantar konseptual nilai-p sebagai pelengkap titik kritis</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan pengertian dasar nilai-$p$ secara ringkas sebagai probabilitas ekor dari statistik uji yang teramati.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan hubungan setara antara membandingkan $T$ terhadap $c$ dan membandingkan nilai-$p$ terhadap $\alpha$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Definisi kerja: peluang memperoleh statistik uji sama atau lebih ekstrem dari nilai yang teramati bila $H_0$ benar (NIST/SEMATECH, Seksi 7.1.3.1).</li><li>Kesetaraan keputusan: tolak $H_0$ jika $p \le \alpha$.</li><li>Peringatan awal: nilai-$p$ bukan peluang bahwa $H_0$ benar (Wasserstein &amp; Lazar, 2016).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$p = P(T \text{ setidaknya seekstrem } t_{\text{obs}} \mid H_0)$. Untuk uji kanan kontinu, $p = P(T \ge t_{\text{obs}} \mid H_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cek: (1) amati nilai $t_{\text{obs}}$; (2) ukur luas ekor dari $t_{\text{obs}}$ ke arah $H_1$; (3) perhatikan bahwa semakin jauh $t_{\text{obs}}$ di ekor, semakin kecil nilai-$p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kasus baut Bab 8 ($Z = 2,00$ dua sisi), luas ekor di luar $\pm 2,00$ kira-kira $0,0455$. Karena $0,0455 \le 0,05$, putusan menolak $H_0$ sama persis dengan metode titik kritis ($2,00 \ge 1,96$). Latihan: jelaskan secara lisan apa arti nilai-$p = 0,006$ pada studi BDKT Bab 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan filosofis mendalam, salah kaprah luas, signifikansi praktis, serta jebakan pengujian ganda disimpan khusus untuk Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju seluruh kajian interpretasi nilai-$p$ di Buku 18. <em>Sumber rujukan:</em> NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1 (definisi nilai-p); Wasserstein &amp; Lazar (2016), Prinsip 1–2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan nilai-$p = 0,04$ sebagai 'peluang hipotesis nol benar hanya 4%'.</p>

  </details>

  <details>
  <summary><h3>D. Peran ukuran sampel terhadap ketajaman bukti</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara intuitif mengapa sampel lebih besar memperkecil galat baku sehingga memperbesar nilai statistik uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajak pembaca membedakan besarnya selisih aktual dari besarnya nilai uji yang dipompa oleh ukuran sampel $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hubungan $SE = \sigma / \sqrt{n}$: menggandakan $n$ sebanyak 4 kali memangkas $SE$ menjadi separuhnya.</li><li>Selisih kecil yang sama ($\bar{x} - \mu_0$) bisa gagal ditolak pada $n=16$ tetapi ditolak tegas pada $n=400$.</li><li>Kebutuhan selalu menyebutkan selisih aktual bersama nilai uji.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selisih tetap $\Delta = \bar{x} - \mu_0$, berlaku $Z = \frac{\Delta}{\sigma}\sqrt{n}$, sehingga $|Z|$ tumbuh sebanding dengan $\sqrt{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Latihan penalaran: (1) tahan $\Delta$ dan $\sigma$ tetap; (2) hitung $Z$ pada $n_1 = 25$ dan $n_2 = 100$; (3) amati bahwa $|Z|$ menjadi tepat dua kali lipat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih tinggi rata-rata 0,5 cm dengan $\sigma = 10$ cm memberi $Z = 0,25$ pada $n=25$, namun melonjak menjadi $Z = 5,00$ pada $n=10.000$. Latihan: hitung nilai $Z$ untuk $\Delta = 1$ g, $\sigma = 5$ g pada $n = 16, 64, 256$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus formal perhitungan ukuran sampel target daya uji $1 - \beta$ menjadi milik Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan intuisi bukti awal dengan perbedaan signifikansi statistik vs praktis (Buku 18). <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 5 (dampak ukuran sampel); Montgomery &amp; Runger (2018), Seksi 9-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu efek 'sangat besar dan penting' semata karena nilai statistik uji sangat tinggi akibat $n$ ribuan.</p>

  </details>

  <details>
  <summary><h3>E. Kewaspadaan terhadap pembacaan biner kaku</h3></summary>

  <p><strong>Catatan:</strong> Mendorong sikap analitis yang seimbang ketika mengevaluasi bukti statistik di sekitar ambang $\alpha$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadarkan pembaca agar tidak menyamakan ambang konvensional $0,05$ dengan batas alamiah antara benar dan salah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Asal sifat konvensional nilai $\alpha = 0,05$ sebagai pedoman kerja, bukan hukum alam.</li><li>Mengapa dua studi dengan hasil $Z = 1,92$ dan $Z = 2,01$ sebenarnya menyampaikan bukti yang hampir serupa.</li><li>Pentingnya melaporkan nilai statistik uji aktual dan konteks ketidakpastian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pelaporan: selalu tampilkan pasangan $(T_{\text{hitung}},\, c,\, \alpha)$ — serta bila tersedia $p$ dan selang kepercayaan — bukan hanya label 'Signifikan/Tidak'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Praktik baik: hindari kalimat dikotomis mutlak; nyatakan jarak statistik uji terhadap ambang secara transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melaporkan '$Z = 1,94$ (batas kritis $1,96$ pada $\alpha=0,05$, dua sisi)' memberi informasi jauh lebih kaya daripada sekadar menulis 'tidak ada perbedaan'. Latihan: ubah dua kalimat laporan biner kaku menjadi pelaporan transparan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode alternatif seperti faktor Bayes maupun estimasi posterior.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai pengantar matang menuju keputusan dunia nyata di Bab 17. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 3 &amp; 6 (menghindari dikotomi kaku); Casella &amp; Berger (2002), Seksi 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan angka kecil di sekitar ambang $\alpha = 0,05$ membuktikan dua penelitian saling bertentangan total.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Hipotesis dan keputusan nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan luaran uji hipotesis dengan proses pengambilan keputusan di dunia nyata, termasuk konteks risiko, kualitas rancangan, dan etika pelaporan.</p>

  <details>
  <summary><h3>A. Menghubungkan hasil uji ke konsekuensi operasional</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa keputusan praktis menuntut pertimbangan dampak nyata di luar hasil uji statistik tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajak pembaca membedakan langkah statistik ('tolak $H_0$') dari keputusan manajemen ('hentikan lini produksi').</p>

  <h4>Poin bahasan</h4>
  <ul><li>Variasi tingkat kerugian: gagal di uji rasa minuman berbeda jauh dampaknya dibanding gagal di uji kekuatan jembatan.</li><li>Kesesuaian tindakan alternatif dengan sumber daya organisasi.</li><li>Mengapa keputusan bisnis memerlukan informasi biaya perbaikan dan jadwal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan nyata = $f(\text{bukti uji},\, \text{besar selisih},\, \text{risiko operasional},\, \text{bukti eksternal})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat hasil statistik; (2) ukur besarnya penyimpangan praktis dalam satuan asli; (3) nilai risiko kedua jenis kekeliruan secara kualitatif; (4) rumuskan opsi tindakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walau uji statistik menolak $H_0$ pada $\mu_0 = 100$ ms dengan rata-rata waktu muat aplikasi $100,4$ ms, tim rekayasa bisa memutuskan tidak merombak server karena selisih $0,4$ ms tidak terasa pengguna. Latihan: uraikan pertimbangan keputusan untuk perubahan formula kemasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan teori keputusan berbasis matriks kerugian kuantitatif berada di luar cakupan Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaktualisasikan tujuan akhir Bab 3E dan Bab 7E. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 3 (bukti statistik vs keputusan bisnis); Montgomery &amp; Runger (2018), Seksi 9-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan mahal secara otomatis hanya berdasarkan satu sinyal 'tolak $H_0$' tanpa menilai dampak praktisnya.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan bukti statistik awal dan kepastian kebijakan</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa satu hasil uji dari sampel tunggal jarang cukup menjadi dasar kebijakan publik permanen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan pentingnya replikasi independen dan bukti pendukung lintas studi sebelum menetapkan regulasi luas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ketidakpastian sampel tunggal: hasil signifikan bisa saja muncul akibat fluktuasi kebetulan atau bias lokal.</li><li>Nilai studi replikasi dengan populasi dan instrumen independen.</li><li>Peran tinjauan menyeluruh (seperti pedoman ASA 2016) dalam menghindari keputusan terburu-buru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi kebijakan menuntut konsistensi bukti: reproduksi pada sampel independen memperkuat keyakinan melampaui satu uji tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kebijakan: periksa (1) apakah studi telah direplikasi; (2) apakah metode sampling mewakili populasi sasaran; (3) apakah terdapat studi pembanding yang bertentangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu survei lokal di satu kecamatan tidak cukup untuk mengubah kurikulum nasional meskipun menolak $H_0$ pada $\alpha=0,01$. Latihan: identifikasi alasan kehati-hatian terhadap satu uji klinis fase awal berukuran kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik meta-analisis penggabungan banyak studi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif kekuatan bukti Bab 16. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 6 (replikasi dan bukti eksternal); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan satu hasil uji eksploratif sebagai kebenaran mutlak yang tidak boleh diuji ulang.</p>

  </details>

  <details>
  <summary><h3>C. Mempertimbangkan konteks eksternal dan mutu rancangan</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara menilai kekuatan kesimpulan berdasarkan rancangan pengambilan data di belakang angka statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip 'sampah masuk, sampah keluar': uji hipotesis paling rapi pun tak bisa menyelamatkan desain survei cacat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengaruh bias seleksi, tingkat respons rendah, dan kesalahan alat ukur.</li><li>Kesesuaian antara populasi target dengan populasi tempat sampel ditarik.</li><li>Perbedaan antara asosiasi dalam data observasional dan bukti sebab-akibat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validitas inferensi = validitas internal rancangan + validitas eksternal sampling + ketepatan prosedur statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist mutu konteks: (1) bagaimana sampel dipilih? (2) seberapa andal instrumen ukurnya? (3) adakah faktor perancu yang tidak dikontrol?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji klaim waktu tempuh angkutan umum hanya pada jam sepi Minggu pagi menghasilkan kesimpulan yang tidak berlaku bagi hari kerja. Latihan: tinjau satu potensi bias pengukuran dalam uji kepuasan pelanggan daring.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan eksperimen acak penuh dan pemblokiran merupakan bahasan rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali peran asumsi dari Bab 1E dan Bab 5E. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 1 (mutu desain &amp; konteks data); Montgomery &amp; Runger (2018), Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Terlalu terpaku memeriksa angka desimal titik kritis sambil mengabaikan fakta bahwa sampel tidak acak.</p>

  </details>

  <details>
  <summary><h3>D. Merumuskan rekomendasi tindakan yang proporsional</h3></summary>

  <p><strong>Catatan:</strong> Melatih penulisan rekomendasi yang selaras dengan tingkat kekuatan bukti dan batas ketercakupan data.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bahasa rekomendasi untuk bukti lemah (studi lanjut), bukti sedang (koreksi terbatas), dan bukti kuat (tindakan tegas).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Struktur rekomendasi berjenjang sesuai derajat ketidakpastian.</li><li>Menyertakan rencana verifikasi pasca-tindakan (re-testing).</li><li>Menghindari klaim absolut yang tak didukung data.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkatan rekomendasi: <code>Gagal tolak dengan sampel kecil</code> $\rightarrow$ tambah sampel/evaluasi; <code>Tolak tipis batas</code> $\rightarrow$ tinjau ulang/audit; <code>Tolak tegas &amp; selisih besar</code> $\rightarrow$ tindakan korektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) rangkum status uji &amp; besar selisih; (2) cocokkan dengan tingkatan tindakan; (3) cantumkan langkah tindak lanjut dan keterbatasannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji BDKT Bab 15 dengan selisih $-2,5$ g dan $Z=-2,50$, rekomendasi proporsional adalah mengkalibrasi mesin pengisi dan menguji ulang lot berikutnya, bukan langsung menutup pabrik. Latihan: tulis rekomendasi proporsional untuk kasus penolakan tipis $Z = 1,98$ pada $\alpha=0,05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan panduan manajemen risiko korporasi menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model penulisan rekomendasi pada studi kasus akhir Bab 18. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1 (rekomendasi proporsional); Wasserstein &amp; Lazar (2016), Prinsip 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyarankan penutupan proses produksi total hanya karena hasil satu uji berada sedikit di luar batas kritis.</p>

  </details>

  <details>
  <summary><h3>E. Transparansi dan etika pelaporan hasil uji</h3></summary>

  <p><strong>Catatan:</strong> Menanamkan standar kejujuran ilmiah dalam melaporkan semua pengujian yang dijalankan, termasuk yang gagal menolak $H_0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyegarkan kembali prinsip pelaporan utuh tanpa menyembunyikan hasil tidak sesuai harapan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Larangan memilih hanya hasil signifikan untuk dipublikasikan (<em>selective reporting</em>).</li><li>Kewajiban melaporkan jumlah uji yang dilakukan, nilai $\alpha$ awal, dan data yang dibuang beserta alasannya.</li><li>Keterbukaan mengenai batasan metode dan ketidakpastian hasil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar transparansi (Wasserstein &amp; Lazar, 2016): laporkan seluruh hipotesis yang diuji, keputusan pembersihan data, dan alasan pemilihan metode sebelum melihat data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist etika: (1) apakah ada pengujian lain yang disembunyikan? (2) apakah data pencilan yang dihapus dijelaskan kriteria objektifnya? (3) apakah angka aktual ditulis utuh?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika perusahaan menguji 5 varian rasa lalu hanya mengumumkan 1 varian yang kebetulan menolak $H_0$, laporan tersebut menyesatkan pemangku kepentingan. Latihan: periksa satu ringkasan promosi riset dan identifikasi informasi transparan yang hilang.</p>

  <h4>Batas Cakupan</h4>
  <p>Diskusi mendalam pelanggaran riset dan koreksi pengujian ganda dibahas lengkap pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum proyek sintesis komprehensif Bab 18. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 4 (pelaporan transparan utuh); NIST/SEMATECH (2012/ongoing), Seksi 7.1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus satu atau dua data sah dari sampel agar rata-rata sedikit bergeser melewati titik kritis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengujian klaim iklan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh keterampilan Buku 14 melalui satu proyek kajian kasus lengkap dari membedah klaim iklan baterai hingga menyusun laporan formal.</p>

  <details>
  <summary><h3>A. Membedah klaim kuantitatif iklan menjadi pernyataan teruji</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan bahasa pemasaran yang persuasif menjadi klaim parameter populasi yang tegas dan operasional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi ruang lingkup klaim, kondisi penggunaan, serta satuan ukur dari sebuah iklan produk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Contoh iklan: 'Baterai daya tahan hingga/rata-rata minimal 12 jam pemakaian standar.'</li><li>Memisahkan kata pemasaran kabur ('awet', 'hebat') dari besaran terukur ($\mu = $ rata-rata jam nyala).</li><li>Definisi populasi unit produksi dan protokol pengujian seragam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel respons $X$: durasi pemakaian baterai (jam) di bawah beban uji standar hingga daya habis. Parameter sasaran: $\mu$ (rata-rata populasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembedahan: (1) salin kalimat iklan apa adanya; (2) tandai klaim angka dan syarat pemakaian; (3) tulis definisi operasional parameter populasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kalimat 'rata-rata tahan 12 jam pemakaian standar' diterjemahkan menjadi tolok ukur $\mu_0 = 12,0$ jam pada beban uji lampu LED konstan. Latihan: bedah satu klaim iklan penghematan bahan bakar kendaraan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek hukum periklanan atau sanksi perdata secara yuridis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan keterampilan definisi Bab 1C dan Bab 2E ke kasus nyata. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-1 (perumusan klaim operasional); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji klaim 'tahan hingga 12 jam' secara mentah sebagai klaim rata-rata tanpa menjelaskan definisi operasionalnya.</p>

  </details>

  <details>
  <summary><h3>B. Merancang pasangan hipotesis dan arah uji konsumen</h3></summary>

  <p><strong>Catatan:</strong> Menyusun $H_0$ dan $H_1$ yang selaras dengan posisi lembaga penguji independen dalam memeriksa kebenaran iklan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip beban pembuktian untuk memastikan klaim iklan tidak ditolak tanpa bukti statistik memadai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Posisi awal: $H_0: \mu \ge 12,0$ jam (klaim produsen berlaku sampai ada bukti berlawanan).</li><li>Dugaan pelanggaran: $H_1: \mu < 12,0$ jam (baterai lebih boros dari janji iklan).</li><li>Justifikasi tertulis penggunaan uji satu sisi kiri.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan hipotesis: $H_0: \mu \ge 12,0$ jam lawan $H_1: \mu < 12,0$ jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) identifikasi peran penguji (lembaga perlindungan konsumen); (2) nyatakan arah deviasi yang merugikan konsumen; (3) tulis justifikasi arah sebelum menarik sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila lembaga konsumen hanya menindak iklan menyesatkan saat daya tahan nyata lebih pendek dari janji, uji satu sisi kiri tepat digunakan. Latihan: tuliskan pasangan hipotesis alternatif apabila produsen sendiri ingin membuktikan baterai barunya melampaui 12 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan uji proporsi unit rusak di bawah 10 jam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 18A ke penetapan desain uji di Subbab 18C. <em>Sumber rujukan:</em> Neyman &amp; Pearson (1933), hlm. 297 (beban pembuktian konsumen); Casella &amp; Berger (2002), Seksi 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda '$=$' di $H_1$ atau mengubah arah ke dua sisi setelah melihat hasil uji awal.</p>

  </details>

  <details>
  <summary><h3>C. Memilih statistik uji dan menetapkan wilayah kritis pra-pengujian</h3></summary>

  <p><strong>Catatan:</strong> Menentukan penggunaan statistik uji $t$ karena simpangan baku populasi $\sigma$ tidak diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci taraf nyata $\alpha$, derajat bebas, titik kritis, serta aturan keputusan sebelum data sampel diringkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Spesifikasi pra-uji: sampel acak $n = 25$ unit dari ritel berbeda, $\alpha = 0,05$, asumsi sebaran mendekati Normal tanpa pencilan ekstrem.</li><li>Pemilihan statistik uji $t = (\bar{X} - \mu_0) / (s/\sqrt{n})$ dengan $df = 24$.</li><li>Penetapan titik kritis $-t_{0,05; 24} = -1,711$ dan wilayah kritis $R = \{t : t \le -1,711\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran nol: $t \sim t_{24}$ di bawah $H_0$ pada $\mu_0 = 12,0$ jam. Aturan: tolak $H_0$ bila $t_{\text{hitung}} \le -1,711$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) konfirmasi $\sigma$ tak diketahui; (2) hitung $df = 25 - 1 = 24$; (3) cari kuantil kiri $\alpha = 0,05$; (4) kunci aturan putusan dalam matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan mengunci $R = (-\infty; -1,711]$ di awal, setiap pembaca mengetahui batas objektif pengujian sebelum angka $\bar{x}$ dan $s$ tersedia. Latihan: tentukan wilayah kritis baru jika sampel diperkecil menjadi $n = 16$ ($df = 15$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan Bab 15 yang menggunakan $Z$ karena $\sigma$ diketahui, Bab 18 sengaja memakai $t$ untuk melengkapi pengalaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan eksekusi perhitungan di Subbab 18D. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-3 (uji t satu sampel); NIST/SEMATECH (2012/ongoing), Seksi 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai titik kritis $Z$ ($-1,645$) meskipun $\sigma$ digantikan oleh simpangan baku sampel $s$ pada $n=25$.</p>

  </details>

  <details>
  <summary><h3>D. Menjalankan perhitungan atas data uji independen</h3></summary>

  <p><strong>Catatan:</strong> Melakukan eksekusi numerik lengkap langkah demi langkah beserta pengecekan batas satuan asli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan transparansi komputasi serta pembuktian konsistensi kedua cara pembandingan keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hasil ringkasan simulasi $n = 25$: $\bar{x} = 11,4$ jam dan $s = 1,2$ jam.</li><li>Galat baku $SE = 1,2 / \sqrt{25} = 0,240$ jam.</li><li>Statistik uji $t_{\text{hitung}} = (11,4 - 12,0) / 0,240 = -2,500$; batas satuan asli $\bar{x}_c = 12,0 - 1,711(0,240) = 11,589$ jam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi: $t_{\text{hitung}} = -2,500 \le -1,711$ (setara $\bar{x} = 11,4 \le 11,589$ jam) $\Rightarrow$ Tolak $H_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa kewajaran $\bar{x}$ dan $s$; (2) hitung $SE$; (3) hitung $t_{\text{hitung}}$; (4) bandingkan terhadap titik kritis baku dan satuan asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penyimpangan rata-rata $-0,6$ jam setara dengan $-2,500$ kali galat baku di bawah batas klaim 12,0 jam, sehingga jatuh tegas di dalam wilayah kritis. Latihan: hitung ulang keputusan bila hasil uji menghasilkan $\bar{x} = 11,7$ jam dengan $s$ sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi data hanya untuk kepentingan latihan konstruksi blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti bukti kuantitatif untuk laporan akhir di Subbab 18E. <em>Sumber rujukan:</em> Montgomery &amp; Runger (2018), Seksi 9-3 (substitusi dan batas skala asli); Walpole, Myers, Myers &amp; Ye (2012), Seksi 10.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung $\sqrt{25}$ atau menukar posisi $11,4$ dan $12,0$ sehingga memperoleh nilai $+2,500$.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan kesimpulan formal dan catatan batas bukti</h3></summary>

  <p><strong>Catatan:</strong> Mengintegrasikan seluruh proses ke dalam satu laporan ringkas siap baca disertai etika keterbatasan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadi proyek penutup yang menuntut akurasi statistik, kejernihan bahasa Indonesia, dan sikap ilmiah proporsional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ringkasan matriks tujuh langkah hasil uji baterai.</li><li>Kesimpulan kontekstual formal pada taraf nyata $\alpha = 0,05$.</li><li>Catatan batas: kondisi suhu/beban uji laboratorium, cakupan batch ritel, serta rekomendasi verifikasi tambahan sebelum sanksi final.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan: 'Pada taraf nyata $\alpha = 0,05$, terdapat cukup bukti statistik untuk menyimpulkan bahwa rata-rata daya tahan baterai di bawah beban uji standar kurang dari 12,0 jam.'</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur laporan: (1) Identitas &amp; klaim iklan; (2) Tabel ringkas 7 langkah; (3) Kesimpulan bahasa masalah; (4) Keterbatasan sampel &amp; saran tindak lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan menyarankan produsen mengklarifikasi syarat pemakaian atau melakukan pengujian ulang dengan lot terpisah, serta mencatat bahwa nilai rata-rata sampel sebesar 11,4 jam terpaut 0,6 jam dari klaim. Latihan: lakukan pemeriksaan akhir menggunakan daftar periksa 6 butir dari Subbab 11E.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 14 dan menyerahkan pendalaman galat tipe II/daya ke Buku 15, katalog uji rata-rata/varians ke Buku 16, uji proporsi ke Buku 17, serta interpretasi nilai-$p$ ke Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan puncak sintesis seluruh Buku 14 dan batu loncatan langsung ke Buku 15 dalam kelompok 04. Uji Hipotesis. <em>Sumber rujukan:</em> Wasserstein &amp; Lazar (2016), Prinsip 3–4 (pelaporan formal &amp; batas bukti); Montgomery &amp; Runger (2018), Seksi 9-1.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakhiri laporan tanpa mencantumkan keterbatasan kondisi uji laboratorium atau menggunakan klaim mutlak di luar dukungan data.</p>

  </details>

  <details>
  <summary><h3>F. Evaluasi kritis studi kasus dan jembatan ke Buku 15–18</h3></summary>

  <p><strong>Catatan:</strong> Mengajak pembaca merefleksikan aspek apa saja yang belum terjawab oleh prosedur dasar Buku 14 pada kasus baterai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pemetaan terbuka tentang pertanyaan lanjutan yang membutuhkan daya uji, uji khusus, atau interpretasi nilai-$p$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Berapa peluang gagal mendeteksi baterai yang hanya tahan 11,5 jam dengan $n=25$? (menuju Buku 15).</li><li>Bagaimana bila dua merek baterai dibandingkan langsung? (menuju Buku 16).</li><li>Apakah beda 0,6 jam (36 menit) penting secara praktis bagi konsumen? (menuju Buku 18).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Buku 14: menjawab struktur pengujian ($H_0, H_1, T, R$, putusan), belum menghitung $\beta$, daya uji $1-\beta$, maupun analisis multi-uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur refleksi: (1) daftar pertanyaan yang sudah terjawab dari laporan 18E; (2) daftar pertanyaan lanjutan yang membutuhkan alat dari Buku 15–18; (3) susun peta baca berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan 'berapa jumlah minimum baterai yang harus diuji agar beda 0,5 jam terdeteksi 90%?' tidak dijawab dengan rumus Bab 18, melainkan mengantar pembaca ke Buku 15. Latihan: tuliskan satu pertanyaan lanjutan untuk kasus BDKT Bab 15 dan tentukan buku tujuan yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfungsi sebagai penutup seri dan pemetaan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh Buku 14 dengan Buku 15, 16, 17, dan 18 dalam kelompok 04. Uji Hipotesis. <em>Sumber rujukan:</em> Walpole, Myers, Myers &amp; Ye (2012), Bab 10 (jembatan ke inferensi lanjut); Wasserstein &amp; Lazar (2016), Prinsip 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penguasaan Buku 14 sudah cukup untuk menyelesaikan perhitungan daya uji, uji dua sampel, dan pengujian ganda tanpa buku lanjut.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed., Chapter 8: Hypothesis Testing). Duxbury Press.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN 978-0-13-468699-8.</li>
  <li>Kementerian Perdagangan Republik Indonesia. (2011). <em>Peraturan Menteri Perdagangan Nomor 31/M-DAG/PER/10/2011 tentang Barang Dalam Keadaan Terbungkus (BDKT)</em> (Lampiran III: Batas Kesalahan yang Diizinkan). <a href="https://bphn.go.id/data/documents/312011.pdf">bphn.go.id</a>.</li>
  <li>Kementerian Perdagangan Republik Indonesia. (2025). <em>Peraturan Menteri Perdagangan Nomor 30 Tahun 2025 tentang Pengawasan Metrologi Legal</em> (ditetapkan 10 September 2025). <a href="https://peraturan.bpk.go.id/Download/393257/Permendag%20Nomor%2030%20Tahun%202025%20tentang%20Pengawasan%20Metrologi%20Legal.pdf">peraturan.bpk.go.id</a>.</li>
  <li>Montgomery, D. C., &amp; Runger, G. C. (2018). <em>Applied Statistics and Probability for Engineers</em> (7th ed., Chapter 9: Tests of Hypotheses for a Single Sample). Wiley.</li>
  <li>Neyman, J., &amp; Pearson, E. S. (1933). On the problem of the most efficient tests of statistical hypotheses. <em>Philosophical Transactions of the Royal Society of London. Series A</em>, 231(694&ndash;706), 289&ndash;337. DOI: <a href="https://doi.org/10.1098/rsta.1933.0009">10.1098/rsta.1933.0009</a>.</li>
  <li>NIST/SEMATECH. (2012/ongoing). <em>e-Handbook of Statistical Methods</em>, Section 7.1.3.1 (Critical values and p values) &amp; Section 7.2.2 (Are the data consistent with the assumed process mean?). <a href="https://www.itl.nist.gov/div898/handbook/prc/section1/prc131.htm">itl.nist.gov</a>.</li>
  <li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2012). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (9th ed., Chapter 10). Pearson. ISBN 978-0-321-62911-1.</li>
  <li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA&rsquo;s Statement on p-Values: Context, Process, and Purpose. <em>The American Statistician</em>, 70(2), 129&ndash;133. DOI: <a href="https://doi.org/10.1080/00031305.2016.1154108">10.1080/00031305.2016.1154108</a>.</li>
</ul>
