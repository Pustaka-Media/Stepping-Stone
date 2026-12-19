<h1>A/B Testing: Desain dan Interpretasi</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Sains Data dan Statistika Terapan</code> &rsaquo; <code>Blueprint Buku 21.md</code>.</p>
<p><strong>Batas Cakupan:</strong> A/B testing (sample size, randomization, significance, peeking problem, multiple testing, guardrail metrics); aplikasi (product, marketing, startup); aplikasi di Indonesia (e-commerce, fintech). TIDAK membahas statistik dasar (dibahas di Buku 18)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Analis data, product manager, data scientist, dan praktisi growth yang telah memahami statistik deskriptif serta dasar pemrograman Python.</p>

<h2>Daftar Bab Buku 21</h2>

<details>
<summary><h2>Bab 1: Fondasi Eksperimen Terkontrol Daring</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan mengapa A/B testing menjadi standar kausalitas produk digital, membedakan observasi vs eksperimen, dan menempatkan eksperimen dalam konteks bisnis Indonesia.</p>

  <details>
  <summary><h3>A. Korelasi observasional vs kausalitas eksperimen</h3></summary>

  <p><strong>Brief:</strong> Korelasi observasional vs kausalitas eksperimen — Menjelaskan mengapa perbandingan historis tidak cukup untuk membuktikan dampak perubahan fitur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Menjelaskan mengapa perbandingan historis tidak cukup untuk membuktikan dampak perubahan fitur.</p>

  <h4>Poin bahasan</h4>
  <p>Perancu (confounding), bias seleksi, randomisasi sebagai pemutus korelasi palsu, dan definisi potensi hasil (potential outcomes).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Treatment effect individu tau_i = Y_i(1) - Y_i(0); Average Treatment Effect (ATE) = E[Y(1) - Y(0)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan pengacakan sempurna, E[Y|T=1] - E[Y|T=0] = ATE karena kelompok kontrol dan perlakuan seimbang pada faktor teramati maupun tak teramati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah meluncurkan tombol checkout biru saat Harbolnas 12.12, konversi naik dari 2,0% ke 3,4%. Tanpa kontrol simultan, kenaikan itu tercampur efek promo musiman. Latihan: Sebutkan 2 faktor perancu pada kasus lonjakan transaksi e-commerce saat akhir pekan gajian dan jelaskan bagaimana eksperimen serentak mengatasinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kerangka statistik inferensial dasar (dibahas di Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan logika seluruh Bab 2–18 dalam desain eksperimen produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbandingan before-after sebagai bukti kausal perubahan fitur.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Anatomi eksperimen A/B: unit, varian, dan paparan</h3></summary>

  <p><strong>Brief:</strong> Anatomi eksperimen A/B: unit, varian, dan paparan — Mengidentifikasi unit pengacakan, unit analisis, kelompok kontrol (A), dan perlakuan (B).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Mengidentifikasi unit pengacakan, unit analisis, kelompok kontrol (A), dan perlakuan (B).</p>

  <h4>Poin bahasan</h4>
  <p>Control vs treatment, split lalu lintas (50/50 atau 90/10), trigger logging (hanya pengguna yang benar-benar terpapar perubahan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unit pengacakan u (mis. user_id, device_id, session_id); varian T in {0, 1}; indikator paparan E_i in {0, 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi lalu lintas: P(T_i = 1) = w, P(T_i = 0) = 1 - w dengan hash deterministik H(user_id || salt) mod 100 &lt; 100w.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aplikasi fintech dengan 100.000 pengguna harian, hanya 20.000 yang membuka halaman pinjaman. Analisis hanya pada 20.000 pengguna terpapar mencegah pengenceran efek dari 80.000 yang tidak melihat halaman. Latihan: Jika efek asli pada pengguna terpapar adalah +1,0 poin persentase dan hanya 25% lalu lintas yang terpapar, hitung efek rata-rata yang terencer jika seluruh lalu lintas dianalisis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur event streaming Kafka untuk logging (Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 4 (randomisasi) dan Bab 8 (SRM).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis seluruh pengunjung situs padahal perubahan hanya muncul di langkah pembayaran akhir.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Siklus hidup eksperimen dari ide hingga keputusan</h3></summary>

  <p><strong>Brief:</strong> Siklus hidup eksperimen dari ide hingga keputusan — Menyusun tahapan operasional eksperimen yang disiplin dan terdokumentasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Menyusun tahapan operasional eksperimen yang disiplin dan terdokumentasi.</p>

  <h4>Poin bahasan</h4>
  <p>Perumusan hipotesis, desain &amp; power analysis, preregistrasi metrik, QA &amp; ramp-up, analisis hasil, dan keputusan ship/iterate/rollback.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen spesifikasi eksperimen (Experiment Spec) berisi OEC, guardrail, MDE, alpha, power, dan durasi tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur baku: Hipotesis -&gt; Hitung n &amp; durasi -&gt; QA/A/A check -&gt; Ramp 1%-&gt;10%-&gt;50% -&gt; Tunggu durasi penuh -&gt; Audit SRM &amp; Guardrail -&gt; Keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim produk merilis uji tata letak beranda dengan durasi tetap 14 hari pada 40.000 pengguna/hari setelah QA memastikan latensi tidak naik melebihi 20 ms. Latihan: Susun urutan 4 langkah wajib sebelum menaikkan alokasi varian B dari 5% ke 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada proses tim produk/data, bukan manajemen proyek perangkat lunak umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh daftar periksa reproduksibilitas di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah definisi metrik sukses setelah melihat angka varian B unggul di hari ke-3.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>D. Kapan A/B testing tepat dan kapan tidak tepat</h3></summary>

  <p><strong>Brief:</strong> Kapan A/B testing tepat dan kapan tidak tepat — Menilai kelayakan eksperimen terkontrol berdasarkan trafik, risiko, dan etika.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Menilai kelayakan eksperimen terkontrol berdasarkan trafik, risiko, dan etika.</p>

  <h4>Poin bahasan</h4>
  <p>Kendala trafik rendah pada startup tahap awal, keputusan sekali seumur hidup (rebranding), risiko keamanan/regulasi, serta alternatif kualitatif/quasi-eksperimen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelayakan kuantitatif tercapai bila durasi yang dibutuhkan D = n_total / trafik_harian berada dalam batas bisnis wajar (mis. 7–28 hari).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika n_total = 200.000 dan trafik halaman hanya 500 pengguna/hari, maka D = 400 hari sehingga A/B testing tidak praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah startup B2B dengan 120 klien aktif tidak dapat mendeteksi selisih konversi +2% secara statistik dalam 1 bulan. Latihan: Hitung durasi eksperimen jika n_total = 30.000 dan trafik harian yang relevan adalah 1.500 pengguna, lalu putuskan kelayakannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode causal inference observasional lanjutan (DiD, IV, RDD).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penentuan ukuran sampel realistis pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan A/B testing pada perubahan regulasi wajib atau produk dengan trafik sangat kecil.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Konteks eksperimen di ekosistem digital Indonesia</h3></summary>

  <p><strong>Brief:</strong> Konteks eksperimen di ekosistem digital Indonesia — Menyesuaikan desain eksperimen dengan pola pengguna e-commerce dan fintech di Indonesia.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Menyesuaikan desain eksperimen dengan pola pengguna e-commerce dan fintech di Indonesia.</p>

  <h4>Poin bahasan</h4>
  <p>Efek tanggal gajian (25–31), lonjakan Ramadan/Lebaran, promo tanggal kembar (11.11, 12.12), variasi perangkat Android kelas bawah, serta kualitas jaringan seluler.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur musiman mingguan dan bulanan menyebabkan varians metrik dan elastisitas promo berubah drastis antar-minggu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain praktis: jalankan eksperimen minimal 1 siklus mingguan penuh (7 atau 14 hari) dan hindari memulai/mengakhiri hanya di hari puncak promo tanpa stratifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji diskon gratis ongkir di e-commerce yang berjalan Jumat–Minggu menunjukkan konversi naik +18%, padahal rata-rata 14 hari penuh hanya +4%. Latihan: Sebutkan 2 risiko validitas eksternal jika hasil eksperimen minggu Ramadan langsung dijadikan acuan sepanjang tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus fokus pada e-commerce dan fintech Indonesia tanpa membahas regulasi hukum perdata terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan contoh terapan pada Bab 16 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan perilaku transaksi pengguna desktop kota besar ke seluruh segmen pengguna mobile.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Hipotesis, Metrik Utama (OEC), dan Guardrail</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perumusan hipotesis yang dapat diuji, penyusunan Overall Evaluation Criterion (OEC), serta penetapan metrik penjaga untuk mencegah optimasi sempit.</p>

  <details>
  <summary><h3>A. Merumuskan hipotesis produk yang terukur dan falsifiable</h3></summary>

  <p><strong>Brief:</strong> Merumuskan hipotesis produk yang terukur dan falsifiable — Mengubah ide fitur menjadi hipotesis statistik yang jelas arah dan ukurannya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Mengubah ide fitur menjadi hipotesis statistik yang jelas arah dan ukurannya.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen hipotesis: perubahan (intervensi), segmen pengguna, metrik target, arah/besaran efek (MDE), dan mekanisme alasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>H0: mu_B - mu_A = 0 (tidak ada perbedaan); H1: mu_B - mu_A != 0 (uji dua arah sebagai default industri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format pernyataan: &#x27;Mengubah X menjadi Y bagi segmen Z akan meningkatkan OEC sebesar minimal MDE tanpa melanggar guardrail G.&#x27;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: &#x27;Menyederhanakan formulir OTP fintech dari 4 langkah ke 2 langkah akan menaikkan tingkat penyelesaian registrasi dari 60% ke minimal 63% (MDE = +3 poin persentase).&#x27; Latihan: Ubah ide &#x27;halaman pencarian baru lebih bagus&#x27; menjadi 1 hipotesis terukur dengan H0, H1, dan MDE.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian hipotesis dasar satu sampel (Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi kalkulasi ukuran sampel di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji satu arah (one-tailed) hanya untuk mempermudah tercapainya p &lt; 0,05.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Menetapkan Overall Evaluation Criterion (OEC)</h3></summary>

  <p><strong>Brief:</strong> Menetapkan Overall Evaluation Criterion (OEC) — Memilih satu metrik evaluasi tunggal yang selaras dengan nilai bisnis jangka panjang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Memilih satu metrik evaluasi tunggal yang selaras dengan nilai bisnis jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat OEC yang baik: sensitif, selaras dengan tujuan jangka panjang, sulit dimanipulasi (non-gameable), dan terhitung cepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OEC dapat berupa metrik tunggal (mis. GMV per pengguna) atau indeks berbobot OEC = sum(w_k * M_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip keselarasan: perubahan jangka pendek yang menaikkan klik namun menurunkan retensi 30 hari harus tercermin dalam penalti OEC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Platform berita mengutamakan &#x27;waktu baca bermutu per sesi&#x27; dibanding sekadar &#x27;klik judul&#x27; untuk menekan clickbait. Latihan: Usulkan 1 OEC yang baik dan 1 metrik yang mudah dimanipulasi (vanity metric) untuk aplikasi belanja daring.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangunan dashboard BI Visualisasi (Buku 24).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metrik keputusan primer yang dijaga oleh guardrail pada Subbab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 10 metrik setara sebagai OEC sehingga memicu konflik interpretasi dan multiple testing.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Guardrail metrics: proteksi bisnis dan integritas sistem</h3></summary>

  <p><strong>Brief:</strong> Guardrail metrics: proteksi bisnis dan integritas sistem — Memisahkan guardrail bisnis dari guardrail teknis/integritas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Memisahkan guardrail bisnis dari guardrail teknis/integritas.</p>

  <h4>Poin bahasan</h4>
  <p>Guardrail bisnis (margin, refund, tingkat komplain, uninstall) dan guardrail teknis (latensi P95, crash rate, error API 5xx, SRM).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan veto: meskipun OEC naik signifikan, varian B dibatalkan (rollback) bila guardrail kritis memburuk melewati ambang batas toleransi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji non-inferioritas untuk guardrail: batas atas CI 95% kenaikan error_rate &lt; delta_toleransi (mis. +0,1 poin persentase).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Checkout satu klik menaikkan konversi +2,5%, tetapi tingkat pengajuan refund melonjak dari 1,2% ke 2,4%. Guardrail memicu peninjauan ulang sebelum rilis penuh. Latihan: Sebutkan 2 guardrail bisnis dan 2 guardrail teknis untuk uji algoritma rekomendasi produk di marketplace.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas observability infrastruktur cloud secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 8 (SRM) dan Bab 15 (kerangka keputusan).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan latensi 300 ms hanya karena metrik klik tampak meningkat.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>D. Metrik proporsi vs metrik rata-rata dan metrik rasio</h3></summary>

  <p><strong>Brief:</strong> Metrik proporsi vs metrik rata-rata dan metrik rasio — Memilih formulasi statistik yang tepat sesuai jenis metrik produk.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Memilih formulasi statistik yang tepat sesuai jenis metrik produk.</p>

  <h4>Poin bahasan</h4>
  <p>Proporsi Bernoulli (conversion rate), rata-rata kontinu (ARPU, AOV), dan metrik rasio (revenue per session saat unit randomisasi adalah user).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada metrik rasio R = sum(N_i) / sum(D_i) dengan unit acak i, pembilang dan penyebut berkorelasi sehingga varians tidak boleh dihitung dengan rumus naif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Metode delta untuk varians rasio: Var(R_bar) ≈ (1 / (n * mu_D^2)) * (sigma_N^2 - 2*R*Cov(N,D) + R^2*sigma_D^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ARPU (pendapatan per pengguna teracak), penyebut adalah jumlah pengguna (tetap per user). Untuk CTR (klik per impresi saat acak di user), wajib memakai metode delta. Latihan: Klasifikasikan (a) konversi per pengguna, (b) nilai transaksi per pesanan (acak per user), dan (c) pendapatan per pengguna ke dalam proporsi, rasio, atau rata-rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan formal teorema metode delta lanjutan berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan rumus standard error yang dipakai di Bab 7 (uji signifikansi).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji proporsi biasa pada CTR tingkat halaman ketika unit pengacakan adalah user_id.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Leading indicator, lagging indicator, dan metrik proxy</h3></summary>

  <p><strong>Brief:</strong> Leading indicator, lagging indicator, dan metrik proxy — Mengatasi keterlambatan observasi metrik jangka panjang seperti retensi 90 hari.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Mengatasi keterlambatan observasi metrik jangka panjang seperti retensi 90 hari.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan metrik cepat (aktivasi hari-1) vs lambat (LTV 6 bulan), korelasi historis vs validitas kausal proxy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik proxy P yang valid tidak hanya berkorelasi tinggi dengan target L, tetapi perubahan eksperimen pada P harus selaras memprediksi perubahan pada L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sensitivitas jangka pendek: lakukan holdout jangka panjang 5% untuk memvalidasi bahwa proxy benar-benar memprediksi LTV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fintech menggunakan &#x27;transaksi pertama dalam 7 hari&#x27; sebagai indikator awal untuk &#x27;pengguna aktif bulan ke-3&#x27;. Latihan: Jelaskan 1 risiko jika sebuah startup mengoptimalkan &#x27;jumlah klik banner&#x27; sebagai proxy tanpa memvalidasi dampaknya terhadap pembelian aktual.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan CLV/LTV probabilistik BG/NBD.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung dengan pembahasan efek kebaruan dan holdout di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap metrik jangka pendek yang berkorelasi historis otomatis menjadi proxy kausal yang aman.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Minimum Detectable Effect (MDE), Power, dan Ukuran Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan matematika praktis di balik penentuan ukuran sampel, trade-off antara kesalahan Tipe I dan II, serta perhitungan durasi eksperimen yang realistis.</p>

  <details>
  <summary><h3>A. Kesalahan Tipe I (alpha), Tipe II (beta), dan statistical power</h3></summary>

  <p><strong>Brief:</strong> Kesalahan Tipe I (alpha), Tipe II (beta), dan statistical power — Mengkuantifikasi risiko false positive dan false negative dalam keputusan produk.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Mengkuantifikasi risiko false positive dan false negative dalam keputusan produk.</p>

  <h4>Poin bahasan</h4>
  <p>Tingkat signifikansi alpha (umumnya 0,05), beta (umumnya 0,20), power = 1 - beta (0,80), dan hubungan biaya bisnis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = P(tolak H0 | H0 benar); beta = P(gagal tolak H0 | H1 benar); power = 1 - beta = P(tolak H0 | H1 benar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan n tetap, memperketat alpha dari 0,05 ke 0,01 menurunkan risiko false positive namun otomatis menurunkan power (menaikkan beta).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 100 eksperimen yang sebenarnya tidak berdampak dijalankan pada alpha = 0,05, diperkirakan sekitar 5 di antaranya tampak signifikan secara kebetulan. Latihan: Jika suatu tim menurunkan alpha ke 0,01 namun ingin menjaga power tetap 0,80, apakah ukuran sampel n harus dinaikkan atau diturunkan? Jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penurunan distribusi normal baku dasar (Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rumus ukuran sampel di Subbab 3C dan multiple testing di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan power 80% sebagai peluang 80% bahwa fitur pasti berhasil.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Menentukan MDE absolut vs relatif secara bisnis</h3></summary>

  <p><strong>Brief:</strong> Menentukan MDE absolut vs relatif secara bisnis — Memilih ukuran efek terkecil yang bernilai ekonomis untuk dideteksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Memilih ukuran efek terkecil yang bernilai ekonomis untuk dideteksi.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan MDE absolut (poin persentase) dan relatif (persentase kenaikan), analisis biaya rekayasa vs dampak pendapatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika baseline p0 = 5,0% dan MDE relatif = 10%, maka MDE absolut delta = 0,05 * 0,10 = 0,005 (0,5 poin persentase, target p1 = 5,5%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai bisnis tahunan minimal = trafik_taharian * 365 * delta * margin_per_konversi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada konversi p0 = 4,0% dan MDE relatif 5%, delta absolutnya hanya 0,2 poin persentase (4,0% ke 4,2%). Latihan: Hitung delta absolut dan p1 jika baseline konversi p0 = 12,0% dan tim menargetkan MDE relatif 15%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ROI finansial portofolio lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter utama pada rumus ukuran sampel Subbab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan MDE terlalu besar (mis. +50%) hanya agar sampel terlihat kecil dan uji cepat selesai.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Rumus ukuran sampel untuk metrik proporsi (konversi)</h3></summary>

  <p><strong>Brief:</strong> Rumus ukuran sampel untuk metrik proporsi (konversi) — Menghitung jumlah sampel per varian untuk uji dua proporsi independen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Menghitung jumlah sampel per varian untuk uji dua proporsi independen.</p>

  <h4>Poin bahasan</h4>
  <p>Pendekatan normal baku untuk dua proporsi (uji dua arah), varian tidak sama, serta sensitivitas ukuran sampel terhadap delta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_per_varian ≈ [ (z_{1-alpha/2} * sqrt(2*p_bar*(1-p_bar)) + z_{1-beta} * sqrt(p0*(1-p0) + p1*(1-p1)))^2 ] / (p1 - p0)^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi cepat pada alpha = 0,05 (z=1,96) dan power = 0,80 (z=0,84): n_per_varian ≈ 16 * p0*(1 - p0) / delta^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p0 = 0,10 dan delta = 0,01 (naik ke 0,11), rumus cepat memberi n ≈ 16 * 0,09 / 0,0001 = 14.400 pengguna per varian (total 28.800). Latihan: Gunakan rumus cepat n ≈ 16 * p0*(1 - p0) / delta^2 untuk menghitung n per varian jika p0 = 0,20 dan delta = 0,02.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk desain alokasi 50/50; penyesuaian rasio tak seimbang dijelaskan di Subbab 3E.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan dengan Python pada Bab 16 (statsmodels TTestIndPower).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan n per varian dengan 2 saat menghitung total lalu lintas yang dibutuhkan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels.stats.power.TTestIndPower</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Rumus ukuran sampel untuk metrik kontinu (ARPU/pendapatan)</h3></summary>

  <p><strong>Brief:</strong> Rumus ukuran sampel untuk metrik kontinu (ARPU/pendapatan) — Menghitung n per varian untuk variabel kontinu dengan varians tinggi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Menghitung n per varian untuk variabel kontinu dengan varians tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Peran simpangan baku sigma (biasanya sangat besar pada data pendapatan miring kanan), rasio signal-to-noise (delta / sigma).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_per_varian ≈ 2 * (z_{1-alpha/2} + z_{1-beta})^2 * sigma^2 / delta^2 (untuk alpha=0,05, power=0,80: 2*(2,80)^2 ≈ 15,68 ≈ 16).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena delta muncul sebagai kuadrat di penyebut, memperkecil MDE separuh (0,5x) membutuhkan ukuran sampel 4 kali lipat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ARPU punya simpangan baku sigma = Rp120.000 dan ingin mendeteksi kenaikan delta = Rp10.000, maka n ≈ 16 * (120.000/10.000)^2 = 16 * 144 = 2.304 per varian. Latihan: Jika simpangan baku sigma = Rp50.000 dan delta diturunkan dari Rp5.000 ke Rp2.500, hitung berapa kali lipat ukuran sampel yang dibutuhkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode bootstrap ukuran sampel non-parametrik lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan teknik pengurangan varians CUPED di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus proporsi untuk metrik kontinu seperti nilai keranjang belanja (AOV).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels.stats.power.TTestIndPower</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Alokasi tak seimbang dan kalkulasi durasi eksperimen</h3></summary>

  <p><strong>Brief:</strong> Alokasi tak seimbang dan kalkulasi durasi eksperimen — Menghitung penalti power saat split tidak 50/50 dan mengonversi n ke hari kerja.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Menghitung penalti power saat split tidak 50/50 dan mengonversi n ke hari kerja.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio alokasi k = n_B / n_A (mis. 90/10 untuk mitigasi risiko), faktor pembengkakan ukuran sampel, dan pembulatan ke kelipatan 7 hari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rasio r (mis. 0,1 di perlakuan dan 0,9 di kontrol), ukuran sampel total efektif membutuhkan faktor 1 / (4 * r * (1 - r)) dibanding 50/50.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Durasi = ceil(n_total / trafik_harian_terpapar), kemudian dibulatkan ke kelipatan 7 hari (minimal 7 atau 14 hari).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Split 90/10 (r=0,1) memiliki faktor 1/(4*0,1*0,9) = 2,78x lebih banyak total trafik daripada split 50/50 untuk power yang sama. Latihan: Hitung faktor pembengkakan total sampel untuk split 80/20 (r = 0,2) dibanding split 50/50.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas optimasi bandit multi-lengan (MAB).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan kapasitas eksperimen di Bab 1 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan eksperimen hanya 3 hari karena sampel sudah tercapai pada akhir pekan puncak.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels.stats.power.TTestIndPower</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Randomisasi, Unit Eksperimen, dan Validitas Desain</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik pengacakan deterministik, pemilihan unit yang tepat untuk mencegah kebocoran antar-pengguna (interference), dan pengacakan berstrata.</p>

  <details>
  <summary><h3>A. Pemilihan unit pengacakan: user, cookie, session, atau klaster</h3></summary>

  <p><strong>Brief:</strong> Pemilihan unit pengacakan: user, cookie, session, atau klaster — Memilih unit acak yang menjaga konsistensi pengalaman pengguna dan independensi statistik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Memilih unit acak yang menjaga konsistensi pengalaman pengguna dan independensi statistik.</p>

  <h4>Poin bahasan</h4>
  <p>Trade-off konsistensi pengalaman (user_id) vs ukuran sampel besar (session_id), risiko SUTVA pada efek jaringan (marketplace/sosial).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi SUTVA (Stable Unit Treatment Value Assumption): hasil unit i tidak dipengaruhi oleh perlakuan yang diterima unit j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: gunakan user_id untuk fitur pengalaman pengguna; gunakan cluster randomization (mis. per kota/toko) jika pengguna saling berinteraksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji algoritma pencocokan kurir di aplikasi pesan-antar tidak boleh mengacak per pesanan karena kurir yang sama melayani kedua varian; harus diacak per zona/kota atau blok waktu. Latihan: Tentukan unit pengacakan paling tepat untuk (a) warna tombol checkout di e-commerce, dan (b) tarif promo komisi penjual di marketplace.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik graph clustering tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan kebutuhan koreksi varians klaster di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacak per sesi untuk perubahan harga sehingga pengguna melihat harga berbeda saat login ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Hashing deterministik dan salt untuk alokasi konsisten</h3></summary>

  <p><strong>Brief:</strong> Hashing deterministik dan salt untuk alokasi konsisten — Memahami cara platform eksperimen menetapkan varian tanpa menyimpan status tiap pengguna di basis data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Memahami cara platform eksperimen menetapkan varian tanpa menyimpan status tiap pengguna di basis data.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi hash kriptografis/cepat (MD5/SHA-256/MurmurHash3), penggabungan user_id dengan experiment_salt, dan independensi antar-eksperimen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bucket(u, s) = int(hash(f&#x27;{u}:{s}&#x27;)) mod 10000; varian B bila bucket &lt; 10000 * w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penggunaan salt berbeda per eksperimen memastikan korelasi alokasi antar-eksperimen independen mendekati nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika eksperimen E1 dan E2 memakai salt berbeda, sekitar 25% pengguna berada di (B1, B2) pada masing-masing split 50/50. Latihan: Jika E1 dan E2 secara keliru memakai salt yang sama dengan split 50/50, berapa persen pengguna yang berada di kombinasi (A1, B2)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi microservices feature-flag di produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur eksperimen paralel di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rand() acak tanpa seed/hash sehingga pengguna berpindah varian saat menyegarkan halaman.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Stratified randomization dan blocking pra-eksperimen</h3></summary>

  <p><strong>Brief:</strong> Stratified randomization dan blocking pra-eksperimen — Mengurangi ketidakseimbangan kebetulan pada kovariat penting di sampel kecil-menengah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Mengurangi ketidakseimbangan kebetulan pada kovariat penting di sampel kecil-menengah.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan strata (platform Android/iOS, kota Tier 1/2/3, pelanggan baru vs lama), pengacakan di dalam setiap strata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Varians estimator berstrata Var_strat &lt;= Var_simple apabila rata-rata outcome berbeda nyata antar-strata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi proporsional: di setiap strata s, fraksi w dialokasikan ke varian B dan (1 - w) ke varian A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada uji fitur investasi dengan n = 1.000 pengguna, stratifikasi berdasarkan tingkat saldo mencegah seluruh pengguna bernilai tinggi kebetulan berkumpul di varian B. Latihan: Sebutkan 2 variabel stratifikasi yang paling relevan untuk A/B testing aplikasi dompet digital di Indonesia.</p>

  <h4>Batas Cakupan</h4>
  <p>Stratifikasi terlalu banyak (&gt; 4 dimensi) menciptakan sel kosong pada trafik kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan dasar sebelum audit SRM (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menstratifikasi berdasarkan variabel pasca-perlakuan (mis. jumlah pembelian selama eksperimen berlangsung).</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Efek limpahan (spillover), kanibalisasi, dan efek jaringan</h3></summary>

  <p><strong>Brief:</strong> Efek limpahan (spillover), kanibalisasi, dan efek jaringan — Mendeteksi situasi ketika varian B mencuri permintaan atau sumber daya dari varian A.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Mendeteksi situasi ketika varian B mencuri permintaan atau sumber daya dari varian A.</p>

  <h4>Poin bahasan</h4>
  <p>Spillover di marketplace (stok barang terbatas), efek jaringan sosial, switchback experiment berbasis slot waktu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias spillover terjadi ketika Y_i(T_i=0) ikut berubah akibat alokasi T_j=1 pada pengguna lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mitigasi utama: geo-experiment (cluster per wilayah) atau switchback (berganti kontrol/perlakuan per blok 2–4 jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kupon diskon 50% di varian B membuat pengguna B memborong flash sale stok terbatas, sehingga konversi pengguna A turun semu. Latihan: Jelaskan mengapa efek kanibalisasi stok membuat hasil uji kupon tampak lebih bagus daripada dampak bisnis sebenarnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan spasial penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan validitas keputusan rilis di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan persaingan stok bersama dalam uji harga atau promosi e-commerce.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Cross-device identity dan risiko kontaminasi varian</h3></summary>

  <p><strong>Brief:</strong> Cross-device identity dan risiko kontaminasi varian — Menangani pengguna yang membuka produk dari lebih dari satu perangkat (mobile + web).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Menangani pengguna yang membuka produk dari lebih dari satu perangkat (mobile + web).</p>

  <h4>Poin bahasan</h4>
  <p>Cookie churn, pengguna belum login (anonymous_id vs user_id), kebocoran paparan silang antar-perangkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kontaminasi c = proporsi pengguna yang terpapar lebih dari satu varian selama eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontaminasi cenderung mengencerkan (melemahkan) efek teramati mendekati (1 - 2c) * ATE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengguna melihat halaman tanpa banner di laptop (kontrol) lalu membuka aplikasi Android (perlakuan). Jika c = 10%, efek teramati melemah sekitar 20%. Latihan: Jika efek asli +5,0 poin persentase dan tingkat kontaminasi silang c = 0,15, hitung perkiraan efek yang teramati.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknologi graph identity pihak ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu penyebab utama kegagalan audit kualitas data di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur anonymous cookie saat login tanpa aturan deduplikasi yang konsisten.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Masalah Mengintip Data (Peeking Problem) dan Pengujian Sekuensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas mengapa memantau p-value setiap hari dan berhenti saat p &lt; 0,05 menggelembungkan false positive secara drastis, serta memperkenalkan solusi sekuensial yang sah.</p>

  <details>
  <summary><h3>A. Mekanisme peeking problem dan inflasi false positive</h3></summary>

  <p><strong>Brief:</strong> Mekanisme peeking problem dan inflasi false positive — Memahami mengapa penghentian dini berbasis p-value merusak jaminan alpha = 0,05.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Memahami mengapa penghentian dini berbasis p-value merusak jaminan alpha = 0,05.</p>

  <h4>Poin bahasan</h4>
  <p>Random walk p-value di bawah H0, perbedaan pengujian sekali di akhir vs berulang setiap hari, bukti simulasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika eksperimen dilihat K kali dengan penghentian opsional segera saat p &lt; 0,05, maka alpha_efektif &gt;&gt; 0,05.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada uji harian selama 30 kali pemeriksaan tanpa koreksi, tingkat false positive dapat melampaui 25%–30% meskipun H0 benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Manajer produk memantau dashboard tiap pagi; pada hari ke-4 p = 0,03 sehingga eksperimen langsung dihentikan, padahal di hari ke-14 p sebenarnya kembali ke 0,42. Latihan: Jelaskan dengan kalimat singkat mengapa &#x27;berhenti lebih cepat karena sudah signifikan di hari ke-3&#x27; menaikkan risiko merilis fitur yang sebenarnya tidak berdampak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori martingales stokastik tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari kebutuhan alpha spending pada Subbab 5B dan always-valid p-values pada Subbab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap data harian yang sudah mencapai &#x27;95% significance&#x27; otomatis aman untuk dihentikan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Group sequential testing dan fungsi alpha spending</h3></summary>

  <p><strong>Brief:</strong> Group sequential testing dan fungsi alpha spending — Menjadwalkan beberapa titik tinjau resmi (interim analysis) dengan ambang yang ketat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Menjadwalkan beberapa titik tinjau resmi (interim analysis) dengan ambang yang ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Batas O&#x27;Brien-Fleming (sangat ketat di awal, longgar di akhir) vs Pocock (ambang konstan), alokasi anggaran alpha.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total peluang false positive kumulatif dijaga tetap &lt;= alpha (0,05) di seluruh K titik tinjau.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada K = 2 tinjau dengan batas O&#x27;Brien-Fleming (alpha = 0,05): batas z titik pertama sekitar 2,797 (alpha_1 ≈ 0,0052) dan titik akhir 1,977 (p ≈ 0,048).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hasil hari ke-7 (50% sampel) mencapai z = 3,1 (&gt; 2,797), eksperimen sah dihentikan dini untuk efisiensi. Jika z = 2,1, wajib dilanjutkan hingga hari ke-14. Latihan: Pada batas O&#x27;Brien-Fleming K = 2 (z_1 = 2,797, z_2 = 1,977), putuskan tindakan pada titik ke-1 jika diperoleh z = 2,35.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral batas grup sekuensial secara numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif disiplin terhadap peeking tak terkendali di Subbab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ambang p &lt; 0,05 pada setiap titik tinjau interim tanpa menyesuaikan nilai kritis z.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Always-valid p-values dan Sequential Probability Ratio Test (SPRT)</h3></summary>

  <p><strong>Brief:</strong> Always-valid p-values dan Sequential Probability Ratio Test (SPRT) — Mengenal kerangka pemantauan kontinu yang aman kapan pun eksperimen dilihat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Mengenal kerangka pemantauan kontinu yang aman kapan pun eksperimen dilihat.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep mixture SPRT (mSPRT), confidence sequence yang selalu valid di setiap t, kompromi lebar interval.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Confidence sequence CS_t memenuhi P(exists t &gt;= 1 : theta not in CS_t) &lt;= alpha.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Harga yang dibayar atas fleksibilitas pemantauan kontinu adalah batas penolakan awal lebih ketat sehingga durasi rata-rata sedikit lebih panjang untuk efek kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Platform eksperimen modern menampilkan &#x27;always-valid CI&#x27; yang tetap menjaga alpha &lt;= 5% meski tim membuka dashboard 50 kali sehari. Latihan: Sebutkan 1 keunggulan utama dan 1 kompromi confidence sequence dibanding uji t tetap di akhir durasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan formula integral Gaussian mixture mSPRT.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk deteksi dini kerusakan (harm) pada guardrail teknis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur pembacaan p-value klasik dan always-valid p-value di grafik yang sama tanpa label.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Sample-size peeking vs futility stopping</h3></summary>

  <p><strong>Brief:</strong> Sample-size peeking vs futility stopping — Membedakan penghentian dini karena unggul vs berhenti karena mustahil menang (futility).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Membedakan penghentian dini karena unggul vs berhenti karena mustahil menang (futility).</p>

  <h4>Poin bahasan</h4>
  <p>Futility rule saat efek jauh di bawah MDE, conditional power, penghematan biaya eksperimen bertrafik besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Conditional power adalah peluang menolak H0 di akhir eksperimen berdasarkan tren data sejauh ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghentian karena futility menurunkan power sedikit namun menyelamatkan waktu tim dari fitur yang jelas tidak menjanjikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 60% sampel terkumpul, varian B justru -2,0% dengan conditional power &lt; 5%; menghentikan eksperimen lebih awal menghindari kerugian transaksi lebih lanjut. Latihan: Jelaskan mengapa menghentikan uji akibat futility memiliki risiko bisnis berbeda dibanding menghentikan uji karena varian B tampak unggul di awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain adaptif klinis multi-tahap penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kebijakan rollback darurat guardrail pada Bab 2 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah ukuran sampel di tengah jalan (&#x27;memperpanjang sampai p &lt; 0,05&#x27;) tanpa aturan koreksi.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Bias pemenang (Winner&#x27;s Curse) saat berhenti terlalu cepat</h3></summary>

  <p><strong>Brief:</strong> Bias pemenang (Winner&#x27;s Curse) saat berhenti terlalu cepat — Menjelaskan mengapa estimasi kenaikan dari eksperimen yang berhenti dini selalu terlalu optimistis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Menjelaskan mengapa estimasi kenaikan dari eksperimen yang berhenti dini selalu terlalu optimistis.</p>

  <h4>Poin bahasan</h4>
  <p>Seleksi bersyarat pada signifikansi, regresi menuju rata-rata saat diluncurkan penuh, kalibrasi ekspektasi ROI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Delta_hat | signifikan dini] &gt; Delta_sejati ketika power rendah atau ketika berhenti pada puncak random walk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dampak nyata pasca-rilis biasanya perlu didiskon (shrinkage) terutama jika eksperimen dihentikan di minggu pertama dengan MDE besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Varian B tampak menaikkan GMV +12% saat dihentikan dini di hari ke-4; setelah rilis 100%, kenaikan stabil ternyata hanya +3,5%. Latihan: Jika suatu eksperimen berdaya (power) 40% melaporkan kenaikan +8%, jelaskan mengapa tim keuangan tidak boleh langsung mengalikan +8% ke proyeksi pendapatan tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi Bayesian penuh untuk Winner&#x27;s Curse secara analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan evaluasi eksperimen ulang dan holdout (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka puncak saat berhenti dini sebagai &#x27;dampak terjamin&#x27; kepada eksekutif.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Validitas Eksperimen dan Uji A/A</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara memvalidasi platform eksperimen menggunakan uji A/A, mendeteksi kebocoran data, serta memastikan distribusi p-value di bawah H0 bersifat seragam.</p>

  <details>
  <summary><h3>A. Tujuan dan pelaksanaan uji A/A</h3></summary>

  <p><strong>Brief:</strong> Tujuan dan pelaksanaan uji A/A — Menguji kesehatan infrastruktur pengacakan dan logging dengan dua varian identik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Menguji kesehatan infrastruktur pengacakan dan logging dengan dua varian identik.</p>

  <h4>Poin bahasan</h4>
  <p>Menjalankan A vs A selama 1–2 minggu penuh, memeriksa tingkat false positive, SRM, dan keseimbangan kovariat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah H0 sejati (A1 == A2), p-value dari banyak uji A/A harus mengikuti distribusi Uniform(0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proporsi p &lt; 0,05 yang diharapkan pada uji A/A sehat adalah tepat 5% (mis. ~5 dari 100 metrik atau uji).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim data menjalankan uji A/A pada 200 metrik; jika 35 metrik (17,5%) menunjukkan p &lt; 0,05, berarti estimasi varians terlalu sempit atau terjadi bias logging. Latihan: Jika 100 uji A/A independen menghasilkan 18 hasil p &lt; 0,05, apakah platform sudah siap dipakai untuk eksperimen nyata? Jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian unit kode backend feature flag.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat mutu wajib sebelum menjalankan uji A/B produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji A/A saat baru bermigrasi ke alat eksperimen pihak ketiga.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>B. Memeriksa keseragaman distribusi p-value dengan uji KS</h3></summary>

  <p><strong>Brief:</strong> Memeriksa keseragaman distribusi p-value dengan uji KS — Menguji secara formal apakah kumpulan p-value uji A/A menyimpang dari Uniform(0, 1).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Menguji secara formal apakah kumpulan p-value uji A/A menyimpang dari Uniform(0, 1).</p>

  <h4>Poin bahasan</h4>
  <p>Histogram p-value, plot Q-Q terhadap garis diagonal, uji Kolmogorov-Smirnov (KS).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik KS D = max_x |F_emp(x) - x|; bila p-value uji KS kecil (&lt; 0,01), distribusi p-value tidak seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola p-value menumpuk di dekat 0 menandakan korelasi antar-unit yang tidak diperhitungkan (underestimated SE) atau bug assignment.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai KS D = 0,22 pada 50 uji A/A menghasilkan p &lt; 0,02, mengungkap kesalahan penggunaan uji proporsi untuk data rasio per sesi. Latihan: Jelaskan arti pola histogram p-value uji A/A yang justru menumpuk di dekat angka 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan tabel kritis distribusi KS berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan diagnosis varians di Bab 7 dan audit SRM di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu uji A/A tunggal dan menganggapnya gagal hanya karena 1 metrik kebetulan p = 0,03.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. Validasi estimasi varians untuk unit tidak independen</h3></summary>

  <p><strong>Brief:</strong> Validasi estimasi varians untuk unit tidak independen — Memeriksa apakah varians teoretis cocok dengan varians empiris antar-replikasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Memeriksa apakah varians teoretis cocok dengan varians empiris antar-replikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Unit randomisasi vs unit observasi, efek overdispersion, perbandingan SE rumus vs SE bootstrap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio inflasi varians VIF_cluster = Var_bootstrap / Var_naive.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika VIF_cluster = 2,25, maka standard error sebenarnya 1,5 kali lebih besar dari output rumus independen naif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klik iklan dicatat per impresi (20 impresi/user) namun diacak per user. SE bootstrap ternyata 1,8x lebih lebar dari SE naif. Latihan: Jika SE naif adalah 0,004 dan rasio inflasi varians terukur 4,0, hitung SE sebenarnya yang harus dipakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus asymptotic cluster-robust sandwich estimator.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan metode delta (Subbab 2D) dan bootstrap (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tiap baris log klik bersifat independen padahal satu user dapat memicu puluhan klik.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Mendeteksi bias pra-eksperimen dan carryover effect</h3></summary>

  <p><strong>Brief:</strong> Mendeteksi bias pra-eksperimen dan carryover effect — Memastikan tidak ada sisa efek eksperimen sebelumnya pada pengguna yang sama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Memastikan tidak ada sisa efek eksperimen sebelumnya pada pengguna yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Uji keseimbangan kovariat pra-eksperimen (pre-period A/A), masa pendinginan (cooldown period), re-randomization.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Carryover effect terjadi bila varian eksperimen sebelumnya masih memengaruhi perilaku awal pengguna di eksperimen baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek pra-eksperimen: jalankan uji t pada metrik 7 hari sebelum eksperimen dimulai; perbedaan signifikan menunjukkan bias alokasi atau sisa carryover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengguna yang sebelumnya mendapat diskon besar di varian B terlihat lebih jarang membeli di minggu pertama eksperimen baru. Latihan: Berapa lama jeda cooldown yang disarankan sebelum memasukkan pengguna dari eksperimen harga ke eksperimen harga baru, dan mengapa?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain crossover klinis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar periksa pra-rilis di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kembali ID eksperimen lama tanpa mengganti salt hash.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Pendeteksian bot, anomali lalu lintas, dan outlier ekstrem</h3></summary>

  <p><strong>Brief:</strong> Pendeteksian bot, anomali lalu lintas, dan outlier ekstrem — Membersihkan gangguan data otomatis yang dapat membalikkan kesimpulan eksperimen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Membersihkan gangguan data otomatis yang dapat membalikkan kesimpulan eksperimen.</p>

  <h4>Poin bahasan</h4>
  <p>Filter bot dan crawler, akun penguji internal (QA), pembelian B2B/reseller raksasa (whale orders), teknik winsorization.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Winsorization membatasi nilai di atas persentil ke-99 atau ke-99,9 (mis. cap nilai transaksi pada P99) agar satu transaksi raksasa tidak mendominasi mean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman: definisikan ambang batas outlier/capping berdasarkan data historis pra-eksperimen secara seragam pada A dan B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu akun reseller membeli Rp450 juta di varian B sehingga ARPU B melompat +35% padahal median tidak berubah. Latihan: Bandingkan dampak menghapus transaksi Rp450 juta vs melakukan winsorization di P99 terhadap bias dan varians ARPU.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model deteksi fraud machine learning.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan teknik reduksi varians di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus outlier hanya dari varian kontrol atau hanya setelah melihat p-value tidak sesuai harapan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Signifikansi, Interval Kepercayaan, dan Bootstrap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pelaksanaan uji statistik yang tepat untuk data eksperimen (Welch t-test, z-test proporsi, metode delta, dan bootstrap), beserta pembacaan interval kepercayaan yang akurat.</p>

  <details>
  <summary><h3>A. Uji z dua proporsi dan interval kepercayaan selisih konversi</h3></summary>

  <p><strong>Brief:</strong> Uji z dua proporsi dan interval kepercayaan selisih konversi — Menghitung statistik uji dan rentang estimasi untuk metrik biner seperti CTR dan conversion rate.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Menghitung statistik uji dan rentang estimasi untuk metrik biner seperti CTR dan conversion rate.</p>

  <h4>Poin bahasan</h4>
  <p>Selisih absolut d = p_B - p_A, standard error pooled (untuk uji hipotesis) vs unpooled (untuk interval kepercayaan), batas CI 95%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_pool = (x_A + x_B) / (n_A + n_B); z = (p_B - p_A) / sqrt(p_pool*(1-p_pool)*(1/n_A + 1/n_B)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interval kepercayaan 95% (unpooled): d ± 1,96 * sqrt(p_A*(1-p_A)/n_A + p_B*(1-p_B)/n_B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Varian A = 500/10.000 (5,0%), Varian B = 560/10.000 (5,6%). Selisih d = +0,006, SE_pool ≈ 0,00317, z ≈ 1,89 (p ≈ 0,058, belum signifikan di alpha=5%). Latihan: Hitung selisih d dan SE_pool jika Varian A = 400/8.000 (5,0%) dan Varian B = 480/8.000 (6,0%), lalu tentukan nilai z.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sampel sangat kecil (x &lt; 10), gunakan uji eksak Fisher daripada pendekatan normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi implementasi Python di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih yang &#x27;hampir signifikan&#x27; (p = 0,058) sebagai bukti kemenangan pasti.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Welch&#x27;s t-test untuk metrik kontinu (varians tak sama)</h3></summary>

  <p><strong>Brief:</strong> Welch&#x27;s t-test untuk metrik kontinu (varians tak sama) — Menguji perbedaan rata-rata metrik kontinu seperti ARPU dan waktu sesi tanpa asumsi varians sama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Menguji perbedaan rata-rata metrik kontinu seperti ARPU dan waktu sesi tanpa asumsi varians sama.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan Welch dibanding Student&#x27;s t-test klasik, derajat bebas Welch-Satterthwaite, ketahanan pada ukuran sampel besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (xbar_B - xbar_A) / sqrt(s_A^2/n_A + s_B^2/n_B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada industri digital, perlakuan sering mengubah varians selain rata-rata; oleh karena itu Welch&#x27;s t-test selalu menjadi default yang lebih aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: xbar_A = Rp80.000 (s_A = Rp50.000, n_A = 1.000), xbar_B = Rp86.000 (s_B = Rp60.000, n_B = 1.000). SE = sqrt(2500+3600)/sqrt(1000) ≈ Rp2.470; t ≈ 2,43 (p ≈ 0,015). Latihan: Hitung nilai SE dan statistik t Welch jika xbar_A = 100, s_A = 20, xbar_B = 106, s_B = 30 dengan n_A = n_B = 200.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji non-parametrik Mann-Whitney secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan metrik pendapatan setelah outlier di-winsorize.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai asumsi varians gabungan (equal_var=True) ketika perilaku pengguna B jauh lebih menyebar.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Uji metrik rasio menggunakan metode delta</h3></summary>

  <p><strong>Brief:</strong> Uji metrik rasio menggunakan metode delta — Menghitung varians yang valid ketika pembilang dan penyebut berkorelasi pada level pengguna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Menghitung varians yang valid ketika pembilang dan penyebut berkorelasi pada level pengguna.</p>

  <h4>Poin bahasan</h4>
  <p>Pendekatan linearisasi rasio R_bar = sum(N_i) / sum(D_i), komponen kovarians Cov(N, D), perbandingan terhadap SE naif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Linearisasi per unit: Z_i = N_i - R_bar * D_i; Var(R_bar) ≈ Var(Z) / (n * mu_D^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan A dan B, hitung SE_A dan SE_B menggunakan metode delta lalu masukkan ke rumus z/Welch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rata-rata transaksi per user D_bar = 2,0, dan Var(N - R*D) = 16 pada n = 400, maka Var(R_bar) = 16 / (400 * 4) = 0,01 sehingga SE = 0,10. Latihan: Hitung SE metode delta jika Var(Z) = 25, n = 100, dan rata-rata penyebut mu_D = 2,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi Taylor orde kedua untuk sampel sangat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi praktis dari definisi metrik rasio pada Subbab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kovarians antara jumlah klik dan jumlah tampilan halaman per pengguna.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Bootstrap non-parametrik untuk metrik kompleks (persentil/median)</h3></summary>

  <p><strong>Brief:</strong> Bootstrap non-parametrik untuk metrik kompleks (persentil/median) — Mengestimasi interval kepercayaan metrik non-linear seperti median waktu muat atau P95 latensi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Mengestimasi interval kepercayaan metrik non-linear seperti median waktu muat atau P95 latensi.</p>

  <h4>Poin bahasan</h4>
  <p>Resampling dengan pengembalian (B = 2.000–10.000), cluster bootstrap per user_id, interpretasi interval persentil bootstrap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari B sampel ulang, hitung selisih d*_1, ..., d*_B; CI 95% diambil dari persentil ke-2,5 dan ke-97,5 distribusi d*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan resampling selalu dilakukan pada unit pengacakan (mis. user_id), bukan pada baris event mentah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B = 2.000 replikasi selisih median latensi, nilai ke-50 adalah -45 ms dan nilai ke-1.950 adalah -12 ms sehingga CI 95% = [-45 ms, -12 ms]. Latihan: Pada B = 1.000 replikasi bootstrap yang sudah diurutkan dari terkecil ke terbesar, indeks urutan ke berapa yang digunakan sebagai batas bawah dan atas CI 95%?</p>

  <h4>Batas Cakupan</h4>
  <p>Bootstrap tidak cocok bila ukuran sampel sangat kecil (n &lt; 30) atau data berat di ekor ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi uji analitik dari Subbab 7A–7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan bootstrap pada tingkat baris transaksi ketika pengacakan berada di tingkat user_id.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Membaca p-value dan interval kepercayaan tanpa salah tafsir</h3></summary>

  <p><strong>Brief:</strong> Membaca p-value dan interval kepercayaan tanpa salah tafsir — Mengomunikasikan ketidakpastian statistik secara jernih kepada tim bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Mengomunikasikan ketidakpastian statistik secara jernih kepada tim bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi tepat p-value, signifikansi statistik vs signifikansi praktis, interpretasi batas bawah dan atas CI 95%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p-value = P(melihat statistik seekstrem atau lebih ekstrem dari data | H0 benar); bukan peluang H0 benar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Signifikansi praktis terjadi ketika batas bawah CI 95% &gt;= ambang kelayakan bisnis (MDE).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Eksperimen raksasa (n = 2 juta) menghasilkan kenaikan konversi +0,02% dengan p = 0,001 dan CI [+0,008%, +0,032%]; signifikan secara statistik namun tidak bernilai bisnis. Latihan: Jelaskan arti praktis dari hasil CI 95% selisih konversi [-0,1%, +1,8%] jika MDE bisnis adalah +1,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi posterior Bayesian (diulas di Buku 23).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penyusunan laporan keputusan eksekutif di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan &#x27;tidak ada perbedaan sama sekali&#x27; hanya karena p = 0,25 dengan interval kepercayaan sangat lebar.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Sample Ratio Mismatch (SRM) dan Diagnostik Kualitas Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas audit nomor satu dalam industri eksperimen: Sample Ratio Mismatch (SRM), cara mendeteksinya dengan uji chi-kuadrat, serta penelusuran akar masalah teknis.</p>

  <details>
  <summary><h3>A. Pengertian dan bahaya fatal Sample Ratio Mismatch (SRM)</h3></summary>

  <p><strong>Brief:</strong> Pengertian dan bahaya fatal Sample Ratio Mismatch (SRM) — Memahami mengapa selisih kecil rasio jumlah sampel dapat membatalkan seluruh hasil eksperimen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Memahami mengapa selisih kecil rasio jumlah sampel dapat membatalkan seluruh hasil eksperimen.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio alokasi desain vs rasio teramati, mengapa selisih 50,2% vs 49,8% pada 1 juta sampel sangat mencurigakan, aturan stop-ship.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SRM terjadi ketika proporsi observasi aktual antar-varian menyimpang signifikan secara statistik dari proporsi desain yang diharapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Meskipun selisih tampak kecil (mis. 0,4%), pada sampel besar probabilitas terjadinya secara kebetulan bisa &lt; 10^-6 sehingga menandakan bug sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada alokasi 50/50, varian A tercatat 502.500 pengguna dan varian B 497.500 pengguna (selisih 5.000). Data ini tidak boleh dipakai untuk mengambil keputusan fitur. Latihan: Pada eksperimen 50/50 dengan total 10.000 pengguna, selisih 50 pengguna (5.050 vs 4.950) menghasilkan chi^2 = 1,0. Apakah itu SRM? Bandingkan dengan total 1.000.000 pengguna (505.000 vs 495.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debugging kode jaringan server backend secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang audit wajib sebelum membaca OEC pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap melaporkan kenaikan konversi varian B sebesar +3% padahal uji SRM gagal dengan p = 10^-10.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Menghitung uji chi-kuadrat goodness-of-fit untuk SRM</h3></summary>

  <p><strong>Brief:</strong> Menghitung uji chi-kuadrat goodness-of-fit untuk SRM — Melaksanakan uji SRM otomatis dengan ambang p-value ketat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Melaksanakan uji SRM otomatis dengan ambang p-value ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan frekuensi harapan E_k = N * w_k, statistik chi-kuadrat, penggunaan ambang p &lt; 0,001 (atau 0,01) sebagai alarm SRM.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>chi^2 = sum( (O_k - E_k)^2 / E_k ) dengan derajat bebas df = jumlah_varian - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 2 varian (df = 1): nilai kritis chi^2 pada p = 0,001 adalah 10,83; pada p = 0,01 adalah 6,63.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alokasi 50/50 pada N = 100.000 menghasilkan O_A = 50.600, O_B = 49.400 (E = 50.000). chi^2 = (600^2 + 600^2) / 50.000 = 14,4 (&gt; 10,83, p &lt; 0,0002 -&gt; SRM!). Latihan: Hitung statistik chi^2 untuk alokasi 50/50 dengan O_A = 20.200 dan O_B = 19.800, lalu putuskan apakah terjadi SRM pada ambang p = 0,001 (chi^2 &gt; 10,83).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk frekuensi sangat kecil (&lt; 5 per sel), gunakan uji binomial eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Diotomatisasi pada kode validasi Python Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ambang longgar p &lt; 0,05 saja sehingga mengabaikan SRM moderat yang berbahaya.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. Taksonomi akar penyebab SRM: redirect, bot, crash, dan logging</h3></summary>

  <p><strong>Brief:</strong> Taksonomi akar penyebab SRM: redirect, bot, crash, dan logging — Menelusuri penyebab paling umum ketidakseimbangan sampel di aplikasi web dan mobile.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Menelusuri penyebab paling umum ketidakseimbangan sampel di aplikasi web dan mobile.</p>

  <h4>Poin bahasan</h4>
  <p>Redirect halaman yang menghilangkan parameter UTM/event, crash di perangkat Android lama pada varian B, perbedaan penyaringan bot, keterlambatan sinkronisasi log.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi penyebab: (1) penugasan varian (bucketing), (2) eksekusi fitur/crash, (3) pengiriman telemetri/logging, (4) pemfilteran pasca-eksekusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika varian B memicu crash pada 1% perangkat saat memuat halaman, pengguna tersebut hilang dari log B sehingga memunculkan SRM dan bias survivor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji halaman checkout baru di mobile menyebabkan crash pada OS versi lama sehingga varian B kehilangan 1,4% sesi dan tampak unggul semu. Latihan: Sebutkan 2 penyebab SRM yang berasal dari sisi telemetri/logging (bukan dari kode fitur).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profiling memori aplikasi native Android/iOS.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan guardrail crash rate dan latensi di Subbab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan SRM &#x27;hanya kebetulan acak&#x27; tanpa memeriksa log error atau segmen browser.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Segmentasi SRM berdasarkan dimensi waktu, perangkat, dan OS</h3></summary>

  <p><strong>Brief:</strong> Segmentasi SRM berdasarkan dimensi waktu, perangkat, dan OS — Mengisolasi lokasi tepat munculnya kebocoran data menggunakan tabel irisan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Mengisolasi lokasi tepat munculnya kebocoran data menggunakan tabel irisan.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecekan rasio per hari (apakah muncul mendadak setelah rilis bug), per platform (web/Android/iOS), per versi aplikasi, dan per kanal akuisisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika SRM hanya muncul di satu segmen (mis. browser Safari atau OS Android 10), sumber bug dapat dilokalisasi ke segmen tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan uji chi-kuadrat terpisah per dimensi segmen utama dengan koreksi Bonferroni ringan untuk menghindari false alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keseluruhan SRM p = 0,0001; setelah dipecah per OS, iOS = 50,0%/50,0% (sehat) sedangkan Android = 52,1%/47,9% (bug pada SDK Android). Latihan: Jika SRM hanya muncul mulai hari ke-5 hingga hari ke-14 sementara hari ke-1 hingga ke-4 tepat 50/50, apa dugaan awal penyebabnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Pemecahan segmen dipakai untuk diagnosis bug, bukan untuk cherry-picking segmen pemenang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pemantauan harian pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan semua versi aplikasi sehingga bug fatal di versi terbaru tersamar.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Protokol tindak lanjut ketika SRM terdeteksi</h3></summary>

  <p><strong>Brief:</strong> Protokol tindak lanjut ketika SRM terdeteksi — Menetapkan langkah baku mulai dari pembekuan keputusan hingga perbaikan dan rerun.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Menetapkan langkah baku mulai dari pembekuan keputusan hingga perbaikan dan rerun.</p>

  <h4>Poin bahasan</h4>
  <p>Tandai eksperimen invalid, bekukan rilis, arsipkan temuan di log eksperimen, perbaiki bug di staging, jalankan A/A singkat, lalu mulai eksperimen baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tegas: hasil metrik OEC dari eksperimen ber-SRM tidak boleh dirujuk sebagai bukti pendukung rilis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan mencoba &#x27;menyeimbangkan paksa&#x27; dengan membuang sebagian sampel dari varian yang lebih besar karena tidak menghapus bias seleksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim menolak permintaan memangkas 1.200 baris acak dari varian A dan memilih memperbaiki bug redirect sebelum menjalankan ulang 14 hari. Latihan: Jelaskan mengapa membuang 500 pengguna secara acak dari varian A (50.500 vs 50.000) tidak menyelesaikan bias akibat crash di varian B.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen insiden SRE.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas arsip eksperimen perusahaan di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa melanjutkan keputusan peluncuran menggunakan data SRM dengan alasan tenggat kuartal.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Eksperimen Multi-Varian (A/B/n) dan Desain Faktorial</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengujian lebih dari dua varian sekaligus secara paralel serta desain faktorial untuk mengukur interaksi antara dua perubahan produk.</p>

  <details>
  <summary><h3>A. Desain A/B/n vs menjalankan beberapa eksperimen berurutan</h3></summary>

  <p><strong>Brief:</strong> Desain A/B/n vs menjalankan beberapa eksperimen berurutan — Membandingkan efisiensi trafik dan risiko waktu antara A/B/n dan uji sekuensial.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Membandingkan efisiensi trafik dan risiko waktu antara A/B/n dan uji sekuensial.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan trafik 1/3–1/3–1/3, perbandingan terhadap satu kontrol bersama, keuntungan konsistensi periode musiman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain A/B/n dengan k perlakuan terhadap 1 kontrol, terdapat k perbandingan utama yang dilakukan sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika total sampel tetap N untuk 3 varian (1 kontrol + 2 perlakuan), ukuran sampel per varian turun menjadi N/3 sehingga power menurun dibanding 50/50.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim menguji 2 salinan teks tombol (B1, B2) terhadap kontrol (A) secara serentak pada split 33/33/33 selama 14 hari agar efek akhir pekan identik bagi ketiganya. Latihan: Jika satu eksperimen 50/50 butuh 20.000 pengguna (10.000 per varian), berapa total pengguna minimum yang dibutuhkan agar desain A/B/C/D (4 varian sama rata) mempertahankan 10.000 pengguna per varian?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi multiple testing untuk k perbandingan dibahas lengkap pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar desain faktorial pada Subbab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi trafik ke 8 varian sekaligus pada halaman bertrafik rendah sehingga tidak ada satu pun yang cukup berdaya.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>B. Desain faktorial 2x2 dan pengukuran efek utama vs interaksi</h3></summary>

  <p><strong>Brief:</strong> Desain faktorial 2x2 dan pengukuran efek utama vs interaksi — Menguji dua faktor produk sekaligus (Faktor A dan Faktor B) serta mendeteksi sinergi atau bentrokan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Menguji dua faktor produk sekaligus (Faktor A dan Faktor B) serta mendeteksi sinergi atau bentrokan.</p>

  <h4>Poin bahasan</h4>
  <p>Empat sel eksperimen: (0,0), (1,0), (0,1), (1,1); definisi main effect dan interaction effect.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek utama Faktor A = rata-rata pengaruh A pada kedua level B; Interaksi A*B = [mu(1,1) - mu(1,0)] - [mu(0,1) - mu(0,0)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila efek interaksi = 0 (aditif), desain faktorial menghemat trafik hingga 50% dibanding dua eksperimen terpisah berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konversi sel (0,0)=10%, (1,0)=12%, (0,1)=11%, (1,1)=15%. Efek interaksi = (15-12) - (11-10) = +2 poin persentase (sinergi positif). Latihan: Diberikan konversi (0,0)=8%, (1,0)=11%, (0,1)=10%, dan (1,1)=11%; hitung besar efek interaksi dan jelaskan artinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain fractional factorial tingkat tinggi berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan konsep interaksi pada regresi (Buku 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi dua faktor terpisah tanpa memeriksa kemungkinan interaksi saling meniadakan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Daya statistik untuk mendeteksi efek interaksi</h3></summary>

  <p><strong>Brief:</strong> Daya statistik untuk mendeteksi efek interaksi — Memahami mengapa deteksi efek interaksi membutuhkan sampel jauh lebih besar daripada efek utama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Memahami mengapa deteksi efek interaksi membutuhkan sampel jauh lebih besar daripada efek utama.</p>

  <h4>Poin bahasan</h4>
  <p>Varians selisih ganda (4 sel), aturan praktis faktor 4x hingga 16x ukuran sampel untuk interaksi sebesar setengah efek utama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(interaksi) = sqrt(Var(0,0) + Var(1,0) + Var(0,1) + Var(1,1)) = 2 * SE(efek utama) pada n sel sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendeteksi efek interaksi berukuran sama dengan efek utama, dibutuhkan 4x total ukuran sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika efek utama terdeteksi dengan n = 10.000 total, mendeteksi interaksi dengan ukuran sama membutuhkan sekitar n = 40.000 total. Latihan: Jika SE tiap sel konversi dalam desain 2x2 sama rata adalah 0,005, hitung standard error untuk estimasi efek interaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis daya faktorial multi-level penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan ukuran sampel dari Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada interaksi hanya karena uji interaksi tidak signifikan pada sampel yang didesain untuk efek utama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Alokasi kontrol bersama (shared control) pada banyak perlakuan</h3></summary>

  <p><strong>Brief:</strong> Alokasi kontrol bersama (shared control) pada banyak perlakuan — Menghitung alokasi optimal sqrt(k) : 1 pada pengujian k varian terhadap 1 kontrol.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Menghitung alokasi optimal sqrt(k) : 1 pada pengujian k varian terhadap 1 kontrol.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan Dunnett/square-root allocation: bila ada k = 4 perlakuan, memberi kontrol porsi lebih besar memaksimalkan efisiensi perbandingan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ukuran sampel optimal untuk meminimalkan varians perbandingan B_j - A adalah n_kontrol / n_perlakuan = sqrt(k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada k = 4 perlakuan (sqrt(4) = 2), alokasi proporsional optimal adalah 2 bagian untuk Kontrol dan masing-masing 1 bagian untuk B1–B4 (kontrol 33,3%, tiap perlakuan 16,7%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dibanding alokasi rata 20% masing-masing, rasio 33,3% / 16,7% menurunkan standard error setiap perbandingan terhadap kontrol. Latihan: Hitung porsi persentase optimal untuk kontrol dan tiap perlakuan pada eksperimen dengan k = 9 varian perlakuan (sqrt(9) = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya optimal untuk tujuan perbandingan tiap perlakuan terhadap kontrol, bukan antar-perlakuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 (alokasi tak seimbang) dengan Bab 10 (koreksi k perbandingan).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi trafik terlalu kecil pada kontrol sehingga seluruh perbandingan memiliki standard error lebar.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Kapan memilih multivariate testing vs eksperimen independen berlapis</h3></summary>

  <p><strong>Brief:</strong> Kapan memilih multivariate testing vs eksperimen independen berlapis — Memutuskan apakah tim perlu menguji kombinasi eksplisit atau mengisolasi perubahan via layer ortogonal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Memutuskan apakah tim perlu menguji kombinasi eksplisit atau mengisolasi perubahan via layer ortogonal.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan layer ortogonal (orthogonal layers) untuk eksperimen berkecepatan tinggi di perusahaan besar, batas kapan interaksi wajib diuji faktorial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada platform berlapis, eksperimen di layer berbeda memakai hash salt terpisah sehingga rata-rata pengguna terdistribusi independen antar-layer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan desain faktorial eksplisit hanya saat dua perubahan menyentuh elemen visual/alur yang sama (mis. warna tombol + teks tombol checkout).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan algoritma rekomendasi (layer backend) dan warna ikon keranjang (layer UI) dapat berjalan paralel secara independen dengan salt berbeda. Latihan: Tentukan apakah (a) diskon ongkir + diskon produk di halaman keranjang, dan (b) tata letak profil + kecepatan kompresi gambar, lebih tepat diuji faktorial 2x2 atau layer paralel.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur platform multi-layer dibahas lebih jauh di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani desain multi-varian menuju skala eksperimen perusahaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan dua perubahan tombol checkout yang saling menimpa ke dua layer independen.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Masalah Multiple Testing dan Kontrol False Discovery</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas ledakan false positive saat menguji banyak metrik, banyak segmen, atau banyak varian sekaligus, serta solusi Bonferroni, Holm, dan Benjamini-Hochberg (FDR).</p>

  <details>
  <summary><h3>A. Inflasi Family-Wise Error Rate (FWER) pada banyak uji</h3></summary>

  <p><strong>Brief:</strong> Inflasi Family-Wise Error Rate (FWER) pada banyak uji — Menghitung peluang munculnya minimal satu false positive saat menjalankan m uji independen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Menghitung peluang munculnya minimal satu false positive saat menjalankan m uji independen.</p>

  <h4>Poin bahasan</h4>
  <p>FWER = 1 - (1 - alpha)^m, efek fishing expedition di dashboard metrik, bahaya p-hacking pasca-eksperimen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh m hipotesis null benar dan uji saling independen, peluang melihat setidaknya satu p &lt; alpha adalah 1 - (1 - alpha)^m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada alpha = 0,05 dan m = 20 metrik, FWER = 1 - 0,95^20 ≈ 0,642 (64,2% peluang false alarm!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analis memeriksa 15 segmen kota setelah uji utama gagal; dengan m = 15, peluang menemukan 1 kota &#x27;menang&#x27; secara kebetulan mencapai 53,7%. Latihan: Hitung FWER pada alpha = 0,05 jika tim memeriksa m = 10 metrik independen sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi kompleks antar-uji secara analitik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi koreksi Bonferroni, Holm, dan BH pada Subbab 10B–10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil satu metrik sekunder yang kebetulan p = 0,03 dari 25 metrik tanpa menyebut 24 metrik lainnya.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Koreksi Bonferroni dan prosedur step-down Holm</h3></summary>

  <p><strong>Brief:</strong> Koreksi Bonferroni dan prosedur step-down Holm — Mengendalikan FWER secara ketat untuk perbandingan varian atau metrik primer yang sedikit.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Mengendalikan FWER secara ketat untuk perbandingan varian atau metrik primer yang sedikit.</p>

  <h4>Poin bahasan</h4>
  <p>Ambang Bonferroni alpha_adj = alpha / m, prosedur berurutan Holm-Bonferroni yang lebih berdaya namun tetap mengontrol FWER.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bonferroni menolak H0_i bila p_i &lt;= alpha / m. Holm mengurutkan p_(1) &lt;= ... &lt;= p_(m) dan membandingkan p_(k) terhadap alpha / (m - k + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Holm selalu minimal sama kuat atau lebih kuat daripada Bonferroni tanpa tambahan asumsi independensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 4 varian pada alpha = 0,05, Bonferroni menuntut p &lt;= 0,0125. Jika p terurut [0,008; 0,015; 0,040; 0,200], Holm menguji 0,008&lt;=0,0125 (tolak), 0,015&lt;=0,0167 (tolak), 0,040&lt;=0,025 (berhenti). Latihan: Tentukan ambang p-value pertama dan kedua menurut prosedur Holm untuk m = 5 uji pada alpha = 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Terlalu konservatif bila m sangat besar (mis. m &gt; 50 metrik diagnostik).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada eksperimen A/B/n di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Bonferroni hanya pada metrik yang tidak disukai dan melewatkannya pada metrik utama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. False Discovery Rate (FDR) dengan Benjamini-Hochberg</h3></summary>

  <p><strong>Brief:</strong> False Discovery Rate (FDR) dengan Benjamini-Hochberg — Mengontrol proporsi temuan palsu di antara semua temuan yang dinyatakan signifikan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Mengontrol proporsi temuan palsu di antara semua temuan yang dinyatakan signifikan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan FWER vs FDR, urutan p-value BH: p_(k) &lt;= (k/m) * q, penggunaan pada eksplorasi banyak metrik/segmen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FDR = E[V / max(R, 1)] dengan V = jumlah false positive dan R = total hipotesis yang ditolak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari indeks terbesar k sehingga p_(k) &lt;= (k/m) * q; tolak seluruh H0_(1) sampai H0_(k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan m = 5 dan q = 0,10, p terurut [0,01; 0,03; 0,05; 0,20; 0,40] dibandingkan terhadap [0,02; 0,04; 0,06; 0,08; 0,10]. Karena 0,05 &lt;= 0,06, tiga hipotesis pertama ditolak. Latihan: Untuk m = 4 dan q = 0,05, tuliskan keempat nilai ambang (k/m)*q prosedur Benjamini-Hochberg.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi independensi atau PRDS (Positive Regression Dependency on a Subset).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin eksplorasi segmen pada Subbab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan q = 0,05 sebagai peluang setiap temuan tunggal salah, padahal itu rata-rata proporsi di antara temuan yang ditolak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Hierarki metrik: OEC primer vs metrik sekunder diagnostik</h3></summary>

  <p><strong>Brief:</strong> Hierarki metrik: OEC primer vs metrik sekunder diagnostik — Menghindari koreksi berlebihan pada OEC utama melalui pembagian peran metrik sebelum uji dimulai.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Menghindari koreksi berlebihan pada OEC utama melalui pembagian peran metrik sebelum uji dimulai.</p>

  <h4>Poin bahasan</h4>
  <p>Hanya 1 OEC primer yang menentukan keputusan rilis pada alpha = 0,05, metrik sekunder dipakai untuk menjelaskan mekanisme (dengan koreksi/FDR).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Preregistrasi menetapkan secara kaku daftar OEC primer (m_primer = 1) vs guardrail vs metrik diagnostik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan satu OEC primer, daya statistik uji keputusan utama tidak tergerus oleh puluhan metrik tambahan di dashboard.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Eksperimen checkout menetapkan &#x27;tingkat penyelesaian pesanan&#x27; sebagai 1 OEC primer, sedangkan 12 metrik klik per tombol diperlakukan sebagai diagnostik dengan kontrol FDR. Latihan: Susun pengelompokan 1 metrik primer, 2 guardrail, dan 3 metrik diagnostik untuk eksperimen halaman hasil pencarian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan koreksi jika perusahaan memang mewajibkan 2 atau lebih metrik primer simultan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan penyusunan Experiment Spec di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah metrik diagnostik yang kebetulan hijau menjadi metrik utama di akhir presentasi.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Segmentasi pasca-eksperimen dan bahaya efek heterogen palsu</h3></summary>

  <p><strong>Brief:</strong> Segmentasi pasca-eksperimen dan bahaya efek heterogen palsu — Membedakan hipotesis segmen yang direncanakan di awal dari pemilahan segmen reaktif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Membedakan hipotesis segmen yang direncanakan di awal dari pemilahan segmen reaktif.</p>

  <h4>Poin bahasan</h4>
  <p>Simpson&#x27;s Paradox, efek heterogen sejati (HTE) vs kebisingan sampel kecil per segmen, aturan replikasi segmen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menyatakan efek berbeda antar-segmen (mis. Android vs iOS), wajib menguji interaksi formal (treatment * segment), bukan membandingkan &#x27;satu signifikan, satu tidak&#x27;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Apabila satu segmen terlihat menang tajam pasca-eksperimen, jadwalkan eksperimen konfirmasi khusus pada segmen tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Varian B tampak unggul +4% di Surabaya (n = 800) dan netral di kota lain; setelah diuji interaksi, p = 0,28 (tidak ada bukti heterogenitas sejati). Latihan: Jelaskan mengapa kalimat &#x27;signifikan di iOS (p = 0,04) tetapi tidak di Android (p = 0,08)&#x27; belum cukup untuk membuktikan fitur lebih baik di iOS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas causal forests atau meta-learners uplift (di luar lingkup buku).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penulisan laporan yang jujur di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Merilis fitur hanya ke satu segmen kecil yang kebetulan tampak positif tanpa uji ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Reduksi Varians dan Peningkatan Sensitivitas (CUPED)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara mendeteksi efek kecil lebih cepat atau dengan lebih sedikit trafik menggunakan kovariat pra-eksperimen (CUPED), stratifikasi pasca-eksperimen, dan pemangkasan outlier.</p>

  <details>
  <summary><h3>A. Intuisi reduksi varians dalam eksperimen daring</h3></summary>

  <p><strong>Brief:</strong> Intuisi reduksi varians dalam eksperimen daring — Memahami mengapa pengurangan varians setara dengan menambah ukuran sampel secara gratis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Memahami mengapa pengurangan varians setara dengan menambah ukuran sampel secara gratis.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio signal-to-noise (delta / sigma), ekuivalensi pemangkasan varians 50% dengan menggandakan trafik 2x lipat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel berbanding lurus dengan varians: n_baru / n_lama = Var_baru / Var_lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat teknik praktis: (1) trigger logging ketat, (2) capping/winsorization metrik berekor berat, (3) stratifikasi, dan (4) CUPED.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu teknik berhasil menurunkan varians ARPU sebesar 36%, tim mendapatkan sensitivitas yang sama dengan 36% lebih sedikit pengguna. Latihan: Jika suatu metode reduksi varians menurunkan simpangan baku sigma dari Rp100.000 menjadi Rp70.000, hitung berapa persen penghematan ukuran sampel yang dicapai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode machine learning kompleks untuk variate kontrol (CUPAC).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari perhitungan n di Bab 3 menuju optimasi kecepatan eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap reduksi varians dapat menggantikan perbaikan desain eksperimen yang bias atau SRM.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>B. Formulasi matematis CUPED (Controlled-experiment Using Pre-Experiment Data)</h3></summary>

  <p><strong>Brief:</strong> Formulasi matematis CUPED (Controlled-experiment Using Pre-Experiment Data) — Menurunkan dan menghitung metrik penyesuaian CUPED menggunakan data periode pra-eksperimen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Menurunkan dan menghitung metrik penyesuaian CUPED menggunakan data periode pra-eksperimen.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan kovariat X pra-eksperimen, koefisien theta optimal, bukti bahwa E[Y_cv] tetap tidak bias karena X independen terhadap T.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y_cv = Y - theta * (X - E[X]), dengan theta = Cov(Y, X) / Var(X) (dihitung dari data gabungan A dan B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi varians teoretis tepat sebesar rho^2, yakni kuadrat korelasi Pearson antara Y dan X: Var(Y_cv) = Var(Y) * (1 - rho^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika korelasi belanja 14 hari sebelum eksperimen (X) dengan belanja saat eksperimen (Y) adalah rho = 0,70, maka varians turun sebesar rho^2 = 0,49 (49%!). Latihan: Hitung persentase reduksi varians CUPED dan faktor penghematan sampel jika korelasi rho = 0,60.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah jika X benar-benar diukur sebelum alokasi perlakuan dimulai.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung dalam kode Python pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai metrik selama eksperimen (pasca-perlakuan) sebagai kovariat X sehingga menyerap efek perlakuan itu sendiri.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>C. Menangani pengguna baru yang belum memiliki data pra-eksperimen</h3></summary>

  <p><strong>Brief:</strong> Menangani pengguna baru yang belum memiliki data pra-eksperimen — Mengatasi nilai X yang kosong pada pengguna akuisisi baru tanpa merusak ketidakbiasan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Mengatasi nilai X yang kosong pada pengguna akuisisi baru tanpa merusak ketidakbiasan.</p>

  <h4>Poin bahasan</h4>
  <p>Imputasi nilai X = rata-rata global E[X] sehingga koreksi (X - E[X]) = 0 bagi pengguna baru, atau penggunaan kovariat lain yang tersedia.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi pengguna tanpa riwayat X, penyesuaian CUPED otomatis menjadi nol (Y_cv = Y) tanpa membuang observasi mereka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi total menjadi rata-rata tertimbang: rho_lama^2 * p_lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 60% pengguna adalah pengguna lama (rho = 0,80) dan 40% pengguna baru (rho = 0), reduksi varians efektif masih sekitar 0,60 * 0,64 = 38,4%. Latihan: Hitung perkiraan reduksi varians efektif jika 50% trafik adalah pengguna lama dengan rho = 0,70 dan 50% pengguna baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas imputasi berbasis model prediktif multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan bagi startup dan kampanye akuisisi dengan porsi pengguna baru tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang pengguna baru dari analisis hanya agar kolom X tidak bernilai NaN.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Memilih kovariat X dan risiko multivariat (regresi linear)</h3></summary>

  <p><strong>Brief:</strong> Memilih kovariat X dan risiko multivariat (regresi linear) — Menggunakan lebih dari satu kovariat pra-eksperimen sekaligus melalui pendekatan regresi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Menggunakan lebih dari satu kovariat pra-eksperimen sekaligus melalui pendekatan regresi.</p>

  <h4>Poin bahasan</h4>
  <p>Kovariat historis 7 vs 14 vs 28 hari, interaksi ringan dengan indikator perlakuan (Lin&#x27;s estimator), kehati-hatian terhadap overfitting.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model penyesuaian: Y_cv = Y - sum(theta_j * (X_j - X_j_bar)) pada gabungan sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: 1–3 kovariat pra-eksperimen terkuat biasanya sudah menangkap sebagian besar korelasi tanpa menambah varians estimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan belanja 28 hari sebelumnya dan jumlah sesi 14 hari sebelumnya menaikkan R^2 dari 0,40 menjadi 0,48 dibanding memakai satu kovariat saja. Latihan: Mengapa menambahkan 100 kovariat pra-eksperimen yang tidak relevan pada n = 1.000 justru dapat merusak stabilitas estimasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regularisasi Ridge/Lasso pada regresi kovariat (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 20 (Regresi Linear) dengan desain eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kovariat yang dipengaruhi oleh peluncuran fitur baru.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Winsorization dan transformasi metrik berekor berat</h3></summary>

  <p><strong>Brief:</strong> Winsorization dan transformasi metrik berekor berat — Menekan dampak transaksi ekstrem (whale orders) pada varians pendapatan e-commerce.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Menekan dampak transaksi ekstrem (whale orders) pada varians pendapatan e-commerce.</p>

  <h4>Poin bahasan</h4>
  <p>Capping pada persentil P99 atau P99,5 berbasis data historis, perbandingan rata-rata mentah vs capped vs log(1+Y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Capping: Y_cap = min(Y, c), di mana ambang c ditetapkan sebelum eksperimen dari distribusi pra-eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati dengan log(1+Y): memudahkan uji statistik namun menafsirkan kenaikan dalam &#x27;rata-rata log&#x27; sering membingungkan tim bisnis dibanding rupiah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada transaksi marketplace, 0,1% pembeli korporat memiliki nilai &gt; Rp50 juta dan menyumbang 40% total varians ARPU. Capping pada P99,5 menurunkan varians drastis. Latihan: Sebutkan 1 kelebihan dan 1 kekurangan melakukan winsorization pada P99 untuk metrik GMV per pengguna.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk metrik yang memang sengaja menyasar transaksi besar (B2B), laporkan juga total GMV tanpa capping.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi protokol anomali pada Subbab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih batas capping berbeda antara varian kontrol dan perlakuan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>F. Post-stratification sebagai pengurang varians alternatif</h3></summary>

  <p><strong>Brief:</strong> Post-stratification sebagai pengurang varians alternatif — Memperbaiki presisi estimasi menggunakan strata populasi yang sudah diketahui bobotnya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11F: Memperbaiki presisi estimasi menggunakan strata populasi yang sudah diketahui bobotnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pembobotan rata-rata per strata menggunakan bobot gabungan w_s = n_s / N, perbedaan terhadap stratifikasi pra-eksperimen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>mu_hat_ps = sum(w_s * xbar_s) dengan Var(mu_hat_ps) = sum(w_s^2 * s_s^2 / n_s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bermanfaat terutama ketika variasi antar-strata (mis. web vs Android vs iOS) sangat besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rata-rata konversi iOS = 8% dan Android = 3%; post-stratification menghilangkan varians acak akibat sedikit fluktuasi komposisi platform antar-varian. Latihan: Hitung rata-rata tertimbang post-stratification jika proporsi platform A (w=0,4) punya konversi 10% dan platform B (w=0,6) punya konversi 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit SRM apabila proporsi platform menyimpang signifikan secara sistematis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik stratifikasi acak pada Subbab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan post-stratification pada variabel yang berubah akibat perlakuan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Efek Kebaruan, Efek Pembelajaran, dan Validitas Jangka Panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas mengapa efek minggu pertama sering berbeda dari efek stabil jangka panjang (novelty dan primacy effect), serta cara mengukurnya dengan holdout.</p>

  <details>
  <summary><h3>A. Novelty effect (efek kebaruan) pada fitur antarmuka</h3></summary>

  <p><strong>Brief:</strong> Novelty effect (efek kebaruan) pada fitur antarmuka — Mendeteksi lonjakan sementara akibat rasa penasaran pengguna terhadap tampilan baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Mendeteksi lonjakan sementara akibat rasa penasaran pengguna terhadap tampilan baru.</p>

  <h4>Poin bahasan</h4>
  <p>Pola efek menurun dari hari ke-1 hingga hari ke-14, perbandingan kohort pengguna baru vs pengguna lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Novelty effect terjadi saat pengguna lama merespons tinggi karena perubahan tampak baru, bukan karena nilai intrinsiknya lebih baik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diagnostik utama: bandingkan selisih (B - A) pada pengguna baru (belum pernah melihat A) vs pengguna lama selama 14–28 hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ikon menu baru melonjakkan CTR +15% di hari ke-1 hingga ke-3, namun pada hari ke-10 sampai ke-14 selisihnya turun menjadi +1%. Latihan: Jika efek varian B pada pengguna lama adalah +10% di minggu ke-1 lalu +2% di minggu ke-3, sedangkan pengguna baru stabil di +2%, fenomena apa yang terjadi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model kurva peluruhan eksponensial perilaku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan durasi minimum pada Subbab 3E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan rilis permanen hanya dari data 48 jam pertama.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Primacy effect (efek kebiasaan lama) dan kurva pembelajaran</h3></summary>

  <p><strong>Brief:</strong> Primacy effect (efek kebiasaan lama) dan kurva pembelajaran — Memahami penurunan performa sementara akibat perubahan alur yang mengganggu memori otot pengguna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Memahami penurunan performa sementara akibat perubahan alur yang mengganggu memori otot pengguna.</p>

  <h4>Poin bahasan</h4>
  <p>Pola efek awalnya negatif lalu membaik mendekati nol atau positif seiring waktu, relevansi pada redesain navigasi besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Primacy effect membuat varian B tampak lebih buruk di awal karena pengguna terbiasa dengan posisi tombol atau alur di varian A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mitigasi: perpanjang eksperimen minimal 3–4 minggu dan pantau tren harian khusus pengguna lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Redesain halaman utama aplikasi fintech menurunkan jumlah klik menu investasi -6% di minggu pertama, lalu berbalik +4% di minggu ke-4. Latihan: Jelaskan perbedaan arah tren grafik efek harian antara novelty effect dan primacy effect.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik UX usability testing kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan penting untuk analisis kohort pada Subbab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mematikan fitur redesain produktif di hari ke-2 karena sedikit penurunan pada pengguna lama.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Analisis berbasis kohort waktu dan pengguna baru vs lama</h3></summary>

  <p><strong>Brief:</strong> Analisis berbasis kohort waktu dan pengguna baru vs lama — Memisahkan efek stabil dari dinamika waktu menggunakan grafik efek kumulatif dan per kohort.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Memisahkan efek stabil dari dinamika waktu menggunakan grafik efek kumulatif dan per kohort.</p>

  <h4>Poin bahasan</h4>
  <p>Grafik treatment effect by day (bukan hanya kumulatif), filter hari pertama paparan, pemisahan new vs returning users.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek harian Delta_t = mu_{B,t} - mu_{A,t} dihitung terpisah per hari paparan sejak pengguna pertama kali masuk eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kurva Delta_t pada pengguna lama melandai sejajar dengan pengguna baru, efek diperkirakan telah mencapai steady state.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memisahkan kohort pengguna yang baru mendaftar selama eksperimen menunjukkan kenaikan retensi hari-7 sebesar +2,5% yang stabil. Latihan: Mengapa grafik efek harian (Delta_t per hari) lebih mudah mendeteksi novelty effect dibanding grafik efek kumulatif?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cohort retention heatmap BI lengkap (Buku 24).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan dalam pemeriksaan tren di laporan keputusan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur pengguna hari ke-14 dengan pengguna yang baru terpapar hari ke-1 di dalam satu rata-rata tanpa pengecekan tren.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Long-term holdout untuk memvalidasi dampak jangka panjang</h3></summary>

  <p><strong>Brief:</strong> Long-term holdout untuk memvalidasi dampak jangka panjang — Mengukur akumulasi dampak seluruh perubahan produk selama satu kuartal atau semester.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Mengukur akumulasi dampak seluruh perubahan produk selama satu kuartal atau semester.</p>

  <h4>Poin bahasan</h4>
  <p>Desain holdout 5%–10% kontrol tetap, mengukur kesenjangan antara jumlah kenaikan eksperimen pendek vs kenaikan nyata holdout.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan validasi = Total_lift_estimasi_lokal - Lift_aktual_holdout.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Holdout kuartalan melindungi organisasi dari optimasi jangka pendek yang saling kanibalistik atau tidak bertahan lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima fitur yang masing-masing mengklaim +2% konversi (jumlah naif +10%) ternyata hanya menghasilkan +3,8% di grup holdout kuartalan. Latihan: Jika 4 eksperimen terpisah masing-masing melaporkan kenaikan +3%, mengapa holdout 90 hari biasanya lebih rendah dari +12%?</p>

  <h4>Batas Cakupan</h4>
  <p>Pertahankan ukuran holdout tetap kecil (mis. 5%) agar tidak menahan fitur bagus dari mayoritas pengguna terlalu lama.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi keakuratan metrik proxy dari Subbab 2E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh estimasi lift dari eksperimen pendek dapat dijumlahkan secara linear.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>E. Efek musiman dan kalender pada eksperimen berdurasi panjang</h3></summary>

  <p><strong>Brief:</strong> Efek musiman dan kalender pada eksperimen berdurasi panjang — Menjaga konsistensi interpretasi saat eksperimen melintasi hari libur nasional atau kampanye besar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Menjaga konsistensi interpretasi saat eksperimen melintasi hari libur nasional atau kampanye besar.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan perilaku hari kerja vs akhir pekan, pengaruh tanggal gajian dan Ramadan di Indonesia, perbandingan relatif vs absolut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih absolut (p_B - p_A) dapat melonjak saat trafik puncak promo meskipun rasio relatif (p_B / p_A - 1) tetap stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan efek relatif maupun absolut dan tandai hari puncak promo pada grafik tren harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat promo 11.11, baseline konversi naik dari 4% ke 12%. Efek +0,4 poin persentase di hari biasa tampak menjadi +1,2 poin persentase di hari 11.11 meski lift relatif sama-sama +10%. Latihan: Jika konversi hari biasa 5% -&gt; 5,5% dan hari gajian 10% -&gt; 11%, hitung lift absolut dan relatif di kedua periode.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan deret waktu ARIMA musiman.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian validitas eksternal sebelum masuk ke alternatif Bayesian dan platform.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kenaikan trafik di akhir pekan promo murni disebabkan oleh varian B.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pengantar A/B Testing Bayesian dan Multi-Armed Bandit</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan alternatif inferensi modern terhadap kerangka frequentist: pendekatan Bayesian berbasis Beta-Binomial dan alokasi adaptif Multi-Armed Bandit (MAB).</p>

  <details>
  <summary><h3>A. Model Beta-Binomial untuk eksperimen konversi Bayesian</h3></summary>

  <p><strong>Brief:</strong> Model Beta-Binomial untuk eksperimen konversi Bayesian — Menghitung distribusi posterior tingkat konversi tanpa bergantung pada asumsi normal besar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Menghitung distribusi posterior tingkat konversi tanpa bergantung pada asumsi normal besar.</p>

  <h4>Poin bahasan</h4>
  <p>Prior Beta(alpha_0, beta_0), pembaruan konjugat posterior Beta(alpha_0 + x, beta_0 + n - x), makna intuitif alpha dan beta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika prior p ~ Beta(a, b) dan teramati x konversi dari n percobaan, maka posterior p | data ~ Beta(a + x, b + n - x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rata-rata posterior E[p|data] = (a + x) / (a + b + n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan prior lemah Beta(1, 1) dan data varian B = 49 konversi dari 998 pengguna, posterior adalah Beta(50, 950) dengan rata-rata 50/1000 = 5,0%. Latihan: Tentukan parameter posterior Beta dan rata-rata posterior jika prior adalah Beta(2, 18) lalu teramati 18 konversi dari 80 pengguna.</p>

  <h4>Batas Cakupan</h4>
  <p>Landasan teori teorema Bayes penuh dibahas terpisah di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif praktis untuk uji proporsi pada Subbab 7A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai prior terlalu kuat (mis. Beta(500, 9500)) sehingga data eksperimen baru nyaris tidak mengubah keputusan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>B. Menghitung P(B &gt; A) dan Expected Loss dengan simulasi Monte Carlo</h3></summary>

  <p><strong>Brief:</strong> Menghitung P(B &gt; A) dan Expected Loss dengan simulasi Monte Carlo — Mengganti p-value dengan metrik keputusan intuitif bagi pemangku kepentingan bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Mengganti p-value dengan metrik keputusan intuitif bagi pemangku kepentingan bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Sampling S = 100.000 nilai dari posterior A dan B, estimasi peluang menang P(p_B &gt; p_A), dan kerugian harapan jika salah pilih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Expected Loss memilih B = E[max(p_A - p_B, 0)]; hentikan dan pilih B jika Expected Loss &lt; ambang toleransi epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P(B &gt; A) saja belum memperhitungkan besarnya kerugian jika B ternyata kalah; kombinasikan selalu dengan Expected Loss.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 10.000 simulasi, p_B &gt; p_A terjadi 9.400 kali (94%), dengan Expected Loss memilih B hanya 0,0004 (0,04 poin persentase). Latihan: Jika P(B &gt; A) = 90% dan ambang toleransi risiko bisnis epsilon = 0,001, mengapa kita tetap perlu memeriksa nilai Expected Loss sebelum merilis B?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas MCMC (Stan/PyMC) untuk metrik kontinu kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan komunikasi dengan eksekutif non-teknis di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan P(B &gt; A) = 95% secara keliru dengan p-value = 0,05.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. Trade-off frequentist vs Bayesian dalam keputusan produk</h3></summary>

  <p><strong>Brief:</strong> Trade-off frequentist vs Bayesian dalam keputusan produk — Memilih kerangka inferensi yang paling sesuai dengan budaya risiko dan regulasi organisasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Memilih kerangka inferensi yang paling sesuai dengan budaya risiko dan regulasi organisasi.</p>

  <h4>Poin bahasan</h4>
  <p>Kelebihan frequentist (kontrol false positive objektif jangka panjang), kelebihan Bayesian (interpretasi langsung &amp; Expected Loss), kesamaan hasil pada sampel besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n sangat besar dengan prior lemah, estimasi titik dan lebar interval kedua pendekatan hampir identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah berpindah dari frequentist ke Bayesian di tengah eksperimen hanya untuk mencari angka yang tampak lebih meyakinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perusahaan fintech teregulasi ketat memakai frequentist dengan preregistrasi alpha = 0,05, sedangkan tim growth marketing memakai Bayesian Expected Loss untuk kampanye berbiaya kecil. Latihan: Sebutkan 1 keunggulan utama pendekatan frequentist dan 1 keunggulan utama pendekatan Bayesian dalam pelaporan manajemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak terlibat dalam perdebatan filsafat statistik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola keputusan eksperimen pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kedua pendekatan secara selektif (cherry-picking) lalu hanya melaporkan yang memenangkan varian B.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Multi-Armed Bandit (MAB): eksplorasi vs eksploitasi</h3></summary>

  <p><strong>Brief:</strong> Multi-Armed Bandit (MAB): eksplorasi vs eksploitasi — Mengenal alokasi lalu lintas adaptif untuk menekan opportunity cost selama pengujian berlangsung.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Mengenal alokasi lalu lintas adaptif untuk menekan opportunity cost selama pengujian berlangsung.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep regret, algoritma Thompson Sampling dan Epsilon-Greedy, perbedaan tujuan MAB (optimasi) vs A/B test (pembelajaran kausal).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Thompson Sampling mengambil satu sampel acak dari posterior tiap varian dan mengarahkan pengguna berikutnya ke varian dengan nilai sampel tertinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MAB sangat baik untuk konten berumur pendek (headline promo flash sale 24 jam) namun sulit dipakai untuk inferensi metrik jangka panjang dan guardrail.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada promo flash sale 1 hari dengan 3 banner, Thompson Sampling memindahkan 80% trafik ke banner pemenang dalam beberapa jam sehingga konversi total naik. Latihan: Pilih antara A/B testing klasik atau Multi-Armed Bandit untuk (a) menguji desain tombol promo 6 jam, dan (b) menguji perubahan besar skema bunga pinjaman fintech.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contextual bandits berbasis fitur pengguna.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif taktis saat kerugian lalu lintas sementara terlalu mahal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung p-value standar A/B testing dari data yang dikumpulkan oleh algoritma Bandit.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Contextual bandits dan personalisasi singkat</h3></summary>

  <p><strong>Brief:</strong> Contextual bandits dan personalisasi singkat — Memahami batas antara eksperimen seragam dan sistem personalisasi otomatis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Memahami batas antara eksperimen seragam dan sistem personalisasi otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Penyesuaian varian berdasarkan konteks (perangkat, kota, jam), risiko bias umpan balik, kebutuhan metrik pengawas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alih-alih memilih satu pemenang untuk seluruh populasi, contextual bandit memetakan konteks x -&gt; probabilitas pemilihan varian a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem personalisasi tetap wajib dievaluasi berkala menggunakan A/B testing atau holdout terhadap kebijakan dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banner promo di jam makan siang berbeda dengan jam malam berdasarkan riwayat respons pengguna per konteks waktu. Latihan: Jelaskan mengapa tim tetap membutuhkan kelompok kontrol holdout statis (mis. 5%) ketika menjalankan sistem personalisasi otomatis.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi algoritma RL/bandit penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 21 menuju seri Pembelajaran Mesin di Buku 06–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan potensi penurunan performa jangka panjang akibat algoritma hanya mengejar klik sesaat.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Skala Eksperimen dan Arsitektur Platform</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana tim data dan rekayasa meningkatkan kapasitas dari 1 eksperimen per bulan menjadi ratusan eksperimen paralel yang aman.</p>

  <details>
  <summary><h3>A. Feature flags dan pemisahan rilis kode dari peluncuran fitur</h3></summary>

  <p><strong>Brief:</strong> Feature flags dan pemisahan rilis kode dari peluncuran fitur — Mengelola aktivasi fitur secara dinamis tanpa melakukan deployment ulang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Mengelola aktivasi fitur secara dinamis tanpa melakukan deployment ulang.</p>

  <h4>Poin bahasan</h4>
  <p>Konfigurasi remote flag, kill switch darurat, progressive rollout (1% -&gt; 5% -&gt; 25% -&gt; 50% -&gt; 100%).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Feature flag bertindak sebagai gerbang logika runtime yang dikendalikan oleh konfigurasi server eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan deploy (rekayasa) dan release (produk) memangkas waktu rollback bug kritis dari jam menjadi detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika varian B memicu lonjakan error pembayaran 500 dari 0,1% ke 2,5%, tombol kill switch mengembalikan 100% trafik ke kontrol A dalam 30 detik. Latihan: Urutkan 4 tahap ramp-up lalu lintas yang aman beserta 1 metrik yang wajib dipantau di setiap tahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail implementasi SDK bahasa pemrograman tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaksanaan QA dan ramp-up pada Subbab 1C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kode eksperimen lama yang sudah menang menumpuk sebagai technical debt bertahun-tahun.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>B. Layer ortogonal dan eksperimen paralel tanpa saling mengganggu</h3></summary>

  <p><strong>Brief:</strong> Layer ortogonal dan eksperimen paralel tanpa saling mengganggu — Menjalankan banyak eksperimen sekaligus pada basis pengguna yang sama secara aman.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Menjalankan banyak eksperimen sekaligus pada basis pengguna yang sama secara aman.</p>

  <h4>Poin bahasan</h4>
  <p>Domain eksklusif (mutual exclusion) vs layer independen (orthogonal layers), mekanisme hash salt per layer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen dalam satu domain eksklusif membagi 100% pengguna tanpa tumpang tindih; eksperimen di layer berbeda mengacak ulang seluruh populasi secara independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: pisahkan fitur ke layer berbeda jika keduanya tidak menyentuh komponen antarmuka atau logika bisnis yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Platform e-commerce menjalankan 12 eksperimen bersamaan (pencarian, checkout, notifikasi, rekomendasi) tanpa saling memengaruhi distribusi rata-rata pengguna. Latihan: Jika ada 2 eksperimen di dalam 1 domain eksklusif dengan masing-masing 50% trafik, berapa persen pengguna yang terpapar keduanya sekaligus?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain distributed config service.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan konsep alokasi hash dari Subbab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan dua perubahan warna dan tata letak tombol yang sama ke dua layer independen.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Pipeline pencatatan eksposur dan kualitas telemetri</h3></summary>

  <p><strong>Brief:</strong> Pipeline pencatatan eksposur dan kualitas telemetri — Membangun fondasi data log yang bebas duplikasi dan keterlambatan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Membangun fondasi data log yang bebas duplikasi dan keterlambatan.</p>

  <h4>Poin bahasan</h4>
  <p>Skema minimal tabel eksposur (user_id, exp_id, variant, timestamp, platform), deduplikasi assignment pertama (sticky first exposure).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Assignment log hanya dicatat saat pengguna benar-benar memenuhi kriteria pemicu (trigger) agar tidak mengencerkan hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ID pengguna dan zona waktu seragam (UTC/WIB) antara tabel eksposur dan tabel transaksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kesalahan join antara log eksposur (WIB) dan transaksi (UTC) menyebabkan transaksi 7 jam pertama tampak terjadi &#x27;sebelum&#x27; eksposur. Latihan: Sebutkan 4 kolom wajib pada tabel eksposur eksperimen agar analisis SRM dan kohort harian dapat dilakukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi teknis Kafka/Flink/Airflow (Buku 14–16).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah akar penyebab SRM telemetri di Subbab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat eksposur di awal pembukaan aplikasi padahal fitur yang diubah berada di halaman pengaturan dalam.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Tingkat kedewasaan budaya eksperimen dalam organisasi</h3></summary>

  <p><strong>Brief:</strong> Tingkat kedewasaan budaya eksperimen dalam organisasi — Mengukur kesiapan tim melalui kerangka crawl-walk-run-fly.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Mengukur kesiapan tim melalui kerangka crawl-walk-run-fly.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik kesehatan platform: jumlah eksperimen/kuartal, tingkat SRM, proporsi fitur dirilis lewat uji terkontrol, dan keterbukaan terhadap hasil negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kematangan eksperimen tidak hanya diukur dari jumlah uji, tetapi dari disiplin preregistrasi, kepercayaan terhadap hasil, dan pembelajaran dari hipotesis yang gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Benchmark industri: mayoritas hipotesis produk (sering kali 60%–80%) menghasilkan hasil netral atau negatif—itu bukti eksperimen berfungsi menyaring ide.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim yang baru merilis 5 dari 20 eksperimen sebagai pemenang tidak gagal; mereka berhasil mencegah 15 perubahan yang tidak bermanfaat masuk ke produksi. Latihan: Mengapa tingkat keberhasilan eksperimen 95% dalam suatu perusahaan justru patut dicurigai sebagai tanda bias peeking atau MDE lemah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori manajemen perubahan korporat umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi arsip pengetahuan di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan &#x27;jumlah fitur yang menang&#x27; sebagai KPI bonus individu sehingga memicu p-hacking.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>E. Alat eksperimen internal (build) vs pihak ketiga (buy)</h3></summary>

  <p><strong>Brief:</strong> Alat eksperimen internal (build) vs pihak ketiga (buy) — Menilai kompromi biaya, fleksibilitas, dan integrasi data saat memilih platform eksperimen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Menilai kompromi biaya, fleksibilitas, dan integrasi data saat memilih platform eksperimen.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan solusi open-source/SaaS vs bangun internal, kebutuhan integrasi gudang data (BigQuery/Snowflake), penguncian vendor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan build vs buy mempertimbangkan volume trafik bulanan, ketersediaan tim rekayasa platform, dan kepatuhan privasi data (PDP).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Startup tahap awal biasanya lebih hemat memakai alat ringan atau SQL/Python terkelola dibanding membangun platform skala penuh sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim beranggotakan 3 data analyst memakai feature-flag ringan plus analisis Python terstandar hingga mencapai &gt; 10 eksperimen/bulan. Latihan: Sebutkan 2 kriteria teknis utama saat mengevaluasi apakah perusahaan perlu bermigrasi dari analisis manual ke platform eksperimen otomatis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempromosikan vendor perangkat lunak komersial tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi praktis bagi startup Indonesia.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun platform eksperimen canggih selama 6 bulan sebelum budaya pengujian hipotesis sendiri terbentuk.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Kerangka Keputusan, Pelaporan, dan Etika Eksperimen</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aturan keputusan ship/iterate/rollback berdasarkan OEC dan guardrail, penyusunan laporan ringkas eksekutif, serta tanggung jawab etis pengujian pengguna.</p>

  <details>
  <summary><h3>A. Matriks keputusan: ship, iterate, atau rollback</h3></summary>

  <p><strong>Brief:</strong> Matriks keputusan: ship, iterate, atau rollback — Menetapkan aturan objektif untuk menerjemahkan hasil statistik ke tindakan bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Menetapkan aturan objektif untuk menerjemahkan hasil statistik ke tindakan bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Empat skenario hasil: (1) OEC naik signifikan &amp; guardrail aman -&gt; Ship, (2) Guardrail melanggar -&gt; Rollback, (3) Netral -&gt; Jangan ship kecuali lebih sederhana/murah, (4) Inconclusive (CI lebar) -&gt; Iterate/re-design.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum mengambil keputusan apa pun, gerbang pertama yang wajib lulus adalah audit SRM dan kualitas data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika varian B lebih sederhana secara pemeliharaan kode dan OEC netral dengan CI sempit, peluncuran dapat dipertimbangkan untuk mengurangi utang teknis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: OEC naik +1,8% (p = 0,004, CI [+0,6%, +3,0%]), SRM p = 0,72, semua guardrail hijau -&gt; keputusan Ship 100%. Latihan: Tentukan keputusan (Ship, Rollback, atau Iterate) bila SRM p = 0,60, OEC naik +2,5% (p = 0,01), namun guardrail crash rate naik dari 0,2% ke 1,1% (ambang batas toleransi 0,3%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persetujuan komite eksekutif di luar aspek data.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh hasil Bab 2, 7, 8, dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Merilis fitur yang hasilnya &#x27;netral tetapi tim sudah capek mengerjakannya&#x27; tanpa alasan pengurangan utang teknis.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>B. Menyusun laporan eksperimen satu halaman yang dapat diaudit</h3></summary>

  <p><strong>Brief:</strong> Menyusun laporan eksperimen satu halaman yang dapat diaudit — Mengomunikasikan hasil secara transparan, padat, dan bebas jargon berlebihan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Mengomunikasikan hasil secara transparan, padat, dan bebas jargon berlebihan.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur laporan: ringkasan keputusan, hipotesis &amp; desain, status SRM/kualitas data, tabel OEC &amp; guardrail (lift, CI 95%, p-value), analisis tren harian, dan rekomendasi lanjut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap laporan harus menyertakan tautan query/notebook dan versi dataset agar dapat direproduksi oleh rekan sejawat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan baik estimasi absolut maupun relatif agar pembaca tidak salah memahami skala dampak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daripada menulis &#x27;varian B sangat bagus dan signifikan&#x27;, tulis &#x27;konversi naik +0,6 poin persentase (+12% relatif; CI 95% [+0,2%, +1,0%], p = 0,003), guardrail stabil&#x27;. Latihan: Tulis ulang klaim kabur &#x27;fitur berhasil menaikkan transaksi secara signifikan!&#x27; menjadi 1 kalimat laporan berbasis angka yang lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estetika slide presentasi (lihat panduan desain terpisah).</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan dengan daftar periksa akhir pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan grafik tren harian yang menunjukkan efek mulai pudar di minggu kedua.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Membangun perpustakaan pengetahuan eksperimen (experiment archive)</h3></summary>

  <p><strong>Brief:</strong> Membangun perpustakaan pengetahuan eksperimen (experiment archive) — Mencegah tim mengulang eksperimen gagal yang sama di tahun berikutnya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Mencegah tim mengulang eksperimen gagal yang sama di tahun berikutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pencatatan hasil positif, netral, dan negatif dalam satu repositori terpusat yang mudah dicari berdasarkan fitur/segmen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metadata wajib arsip: ID eksperimen, tanggal, hipotesis, tangkapan layar varian, MDE, hasil akhir, alasan keputusan, dan pembelajaran kunci.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembelajaran dari eksperimen negatif sering menghemat biaya pengembangan lebih besar daripada eksperimen pemenang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum merancang ulang formulir pendaftaran baru, analis mencari arsip dan menemukan 2 uji serupa 8 bulan lalu yang gagal karena menambah waktu isi formulir. Latihan: Sebutkan 3 manfaat bisnis jangka panjang mendokumentasikan eksperimen yang berakhir netral atau gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat manajemen pengetahuan tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kematangan organisasi pada Subbab 14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan eksperimen yang gagal dan hanya memajang cerita sukses.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Etika pengujian daring, privasi data, dan dark patterns</h3></summary>

  <p><strong>Brief:</strong> Etika pengujian daring, privasi data, dan dark patterns — Menetapkan batas moral dan kepatuhan privasi dalam eksperimen produk digital.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Menetapkan batas moral dan kepatuhan privasi dalam eksperimen produk digital.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip minimalisasi data (selaras UU PDP), penghindaran manipulasi psikologis (dark patterns), transparansi risiko pada fitur kesehatan/keuangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen etis tidak boleh dengan sengaja menimbulkan kerugian finansial atau keamanan yang tidak wajar kepada kelompok perlakuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji potensi ketimpangan dampak (fairness) pada segmen sensitif saat menguji perubahan harga atau akses kredit fintech.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah biaya admin tersembunyi yang menaikkan klik konfirmasi secara menipu mungkin lolos A/B test jangka pendek namun melanggar etika dan merusak kepercayaan merek. Latihan: Sebutkan 1 contoh perubahan UI yang dapat menaikkan metrik jangka pendek namun tergolong dark pattern yang tidak layak dirilis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan opini hukum formal (selalu konsultasikan tim legal perusahaan).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konteks regulasi fintech Indonesia pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap segala sesuatu yang lolos signifikansi statistik otomatis etis untuk diluncurkan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>E. Bias publikasi internal dan menjaga objektivitas analis</h3></summary>

  <p><strong>Brief:</strong> Bias publikasi internal dan menjaga objektivitas analis — Membangun mekanisme peer review eksperimen untuk mencegah tekanan konfirmasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Membangun mekanisme peer review eksperimen untuk mencegah tekanan konfirmasi.</p>

  <h4>Poin bahasan</h4>
  <p>Tinjauan sejawat pra-rilis (pre-launch review) dan pasca-analisis, pemisahan pengusul fitur dari evaluator metrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peer review memastikan hipotesis, SRM, guardrail, dan koreksi multiple testing dijalankan konsisten tanpa pandang bulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hasil ambigu, izinkan analis menyampaikan &#x27;bukti belum cukup&#x27; daripada dipaksa memilih pemenang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sesi mingguan review eksperimen 30 menit menangkap kesalahan penghitungan unit session vs user sebelum hasil dipresentasikan ke direksi. Latihan: Sebutkan 2 pertanyaan kritis yang wajib diajukan seorang reviewer saat meninjau hasil eksperimen yang tampak &#x27;terlalu bagus untuk menjadi kenyataan&#x27;.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi HR.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kualitas keputusan lintas tim produk dan data.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui laporan hanya karena fitur diusulkan oleh pimpinan senior.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Implementasi Eksperimen End-to-End di Python</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penulisan kode Python bersih dan dapat direproduksi untuk menghitung ukuran sampel, memeriksa SRM, menjalankan uji statistik, dan menerapkan CUPED.</p>

  <details>
  <summary><h3>A. Menghitung ukuran sampel dan kurva power dengan statsmodels</h3></summary>

  <p><strong>Brief:</strong> Menghitung ukuran sampel dan kurva power dengan statsmodels — Mengotomatisasi perencanaan kapasitas eksperimen sebelum pengujian dijalankan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Mengotomatisasi perencanaan kapasitas eksperimen sebelum pengujian dijalankan.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan TTestIndPower dan NormalIndPower, memplot kurva power terhadap n dan MDE, fungsi bantu konversi ke hari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas statsmodels.stats.power.TTestIndPower.solve_power(effect_size, alpha=0.05, power=0.8, ratio=1.0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk proporsi, gunakan effect size Cohen&#x27;s h = 2 * (arcsin(sqrt(p1)) - arcsin(sqrt(p0))) dengan NormalIndPower.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Cohen&#x27;s d = 0,10, alpha = 0,05, power = 0,80, ratio = 1,0, solve_power mengembalikan sekitar 1.571 sampel per varian. Latihan: Tuliskan 2 baris kode Python menggunakan TTestIndPower untuk menghitung ukuran sampel per varian bila effect_size = 0,20, alpha = 0,05, dan power = 0,80.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan parameter alternative=&#x27;two-sided&#x27; sebagai default analisis industri.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi langsung dari teori Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan selisih mentah (mis. 0,01) langsung ke parameter effect_size tanpa dibagi simpangan baku atau diubah ke Cohen&#x27;s h.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels.stats.power.TTestIndPower</a></p>
  </details>

  <details>
  <summary><h3>B. Menulis fungsi audit SRM otomatis dengan scipy.stats</h3></summary>

  <p><strong>Brief:</strong> Menulis fungsi audit SRM otomatis dengan scipy.stats — Membuat pemeriksa gerbang mutu data yang dijalankan otomatis sebelum uji OEC.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Membuat pemeriksa gerbang mutu data yang dijalankan otomatis sebelum uji OEC.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan scipy.stats.chisquare(f_obs, f_exp), penanganan rasio tak seimbang (mis. 90/10), ambang p &lt; 0,001.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>def check_srm(obs_a, obs_b, ratio_b=0.5, alpha=0.001): menghitung E_b = total * ratio_b, E_a = total - E_b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi wajib mengembalikan statistik chi2, p_value, dan boolean flag is_srm = (p_value &lt; alpha).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: check_srm(50600, 49400, 0.5) menghasilkan chi2 = 14,4 dan p = 0,000148 sehingga is_srm = True. Latihan: Tuliskan keluaran harapan (f_exp) untuk total N = 50.000 jika rasio desain adalah 80% kontrol dan 20% perlakuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika lebih dari 2 varian, kirimkan seluruh daftar f_obs dan f_exp ke fungsi chisquare.</p>

  <h4>Keterkaitan</h4>
  <p>Otomatisasi dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan parameter f_exp sehingga scipy otomatis mengasumsikan pembagian rata 50/50 padahal eksperimen memakai split 80/20.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. Fungsi uji z proporsi, Welch t-test, dan CI 95%</h3></summary>

  <p><strong>Brief:</strong> Fungsi uji z proporsi, Welch t-test, dan CI 95% — Membungkus pengujian dua arah beserta estimasi selisih dan interval kepercayaan dalam fungsi modular.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Membungkus pengujian dua arah beserta estimasi selisih dan interval kepercayaan dalam fungsi modular.</p>

  <h4>Poin bahasan</h4>
  <p>Welch&#x27;s t-test via scipy.stats.ttest_ind(a, b, equal_var=False), perhitungan manual SE pooled dan unpooled untuk proporsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu kembalikan dictionary terstruktur: {&#x27;diff&#x27;: d, &#x27;rel_lift&#x27;: d/mean_a, &#x27;ci_low&#x27;: lo, &#x27;ci_high&#x27;: hi, &#x27;p_value&#x27;: p}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan validasi tidak ada nilai NaN dan panjang array &gt; 1 sebelum menghitung statistik uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ttest_ind(b, a, equal_var=False) dengan mean_a=100, mean_b=106, std_a=20, std_b=30, n=200 mengembalikan t ≈ 2,35 dan p ≈ 0,019. Latihan: Mengapa argumen equal_var=False wajib dicantumkan saat memanggil scipy.stats.ttest_ind untuk data pendapatan pengguna?</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk metrik rasio (klik/impresi acak per user), gunakan implementasi metode delta atau bootstrap.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi kode dari Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai default equal_var=True pada scipy.stats.ttest_ind tanpa memeriksa perbedaan varians.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

  <details>
  <summary><h3>D. Implementasi CUPED dan bootstrap dalam Python</h3></summary>

  <p><strong>Brief:</strong> Implementasi CUPED dan bootstrap dalam Python — Menerapkan reduksi varians kovariat pra-eksperimen dan resampling CI persentil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Menerapkan reduksi varians kovariat pra-eksperimen dan resampling CI persentil.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan theta = np.cov(y, x)[0,1] / np.var(x, ddof=1), penyesuaian y_cv, serta loop bootstrap vektorisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>y_cv = y - theta * (x - np.mean(x)); pastikan np.var(y_cv) &lt; np.var(y) sebagai verifikasi sanity check.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rng = np.random.default_rng(42) agar hasil bootstrap selalu deterministik dan dapat direproduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada simulasi dengan korelasi rho = 0,70, rasio Var(y_cv) / Var(y) tercatat 0,51 (turun 49%), selaras dengan rumus teoretis 1 - rho^2. Latihan: Tuliskan 2 baris kode NumPy untuk menghitung koefisien theta CUPED dan vektor y_cv dari array y dan x.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk dataset jutaan baris, gunakan chunking atau estimasi bootstrap paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi kode dari Bab 11 dan Subbab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung np.mean(x) secara terpisah di dalam kelompok A dan B, bukan dari gabungan A+B.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a>; <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Pengujian unit dan skrip koreksi multiple testing otomatis</h3></summary>

  <p><strong>Brief:</strong> Pengujian unit dan skrip koreksi multiple testing otomatis — Memastikan fungsi statistik bebas bug menggunakan dataset sintetis dan menerapkan koreksi Holm/BH.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Memastikan fungsi statistik bebas bug menggunakan dataset sintetis dan menerapkan koreksi Holm/BH.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan scipy.stats.false_discovery_control(pvals, method=&#x27;bh&#x27;), tes invariansi (A vs A), dan validasi tipe data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tes sintetis wajib: (1) saat A==B identik, p_value == 1,0 dan diff == 0,0; (2) saat data tergeser +delta, diff == +delta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan seluruh p-value sekunder ke satu list sebelum memanggil koreksi BH agar indeks pengurutan akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: false_discovery_control([0.01, 0.03, 0.05, 0.20, 0.40], method=&#x27;bh&#x27;) mengembalikan q-values [0.05, 0.075, 0.083, 0.25, 0.40]. Latihan: Tuliskan 2 asersi pengujian unit (assert) untuk memverifikasi fungsi check_srm pada kondisi tepat seimbang dan kondisi SRM ekstrem.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan versi SciPy terkini yang mendukung false_discovery_control (tersedia sejak seri 1.11+).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kendali mutu kode dengan Bab 10 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan koreksi BH hanya pada p-value yang sudah disaring di bawah 0,05.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terapan: E-Commerce, Fintech, dan Startup Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan seluruh prinsip A/B testing pada tiga skenario industri nyata di Indonesia.</p>

  <details>
  <summary><h3>A. E-commerce: optimasi halaman checkout dan promo gratis ongkir</h3></summary>

  <p><strong>Brief:</strong> E-commerce: optimasi halaman checkout dan promo gratis ongkir — Merancang eksperimen konversi transaksi bernilai tinggi dengan guardrail margin.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Merancang eksperimen konversi transaksi bernilai tinggi dengan guardrail margin.</p>

  <h4>Poin bahasan</h4>
  <p>OEC = net GMV per pengguna terpapar (bukan hanya konversi), guardrail = rasio subsidi ongkir terhadap GMV dan refund rate.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek bersih = kenaikan GMV - tambahan biaya subsidi promo - kenaikan biaya retur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Stratifikasi berdasarkan kota (Jawa vs luar Jawa) dan nilai keranjang untuk mencegah bias biaya kirim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Promo gratis ongkir tanpa syarat menaikkan konversi +8% tetapi margin kontribusi bersih justru turun -Rp4.200 per pesanan karena subsidi di luar Jawa membengkak. Latihan: Sebutkan 1 OEC dan 2 guardrail bisnis utama untuk menguji perubahan syarat minimum gratis ongkir dari Rp50.000 menjadi Rp75.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi desain dan metrik, bukan strategi harga kompetitor tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep OEC (Bab 2), winsorization (Bab 11), dan musiman (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji promo subsidi hanya memakai metrik jumlah pesanan tanpa memasukkan biaya subsidi ke evaluasi.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>B. Fintech: penyederhanaan onboarding KYC dan verifikasi OTP</h3></summary>

  <p><strong>Brief:</strong> Fintech: penyederhanaan onboarding KYC dan verifikasi OTP — Mengoptimalkan konversi registrasi tanpa melonggarkan risiko penipuan atau gagal bayar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Mengoptimalkan konversi registrasi tanpa melonggarkan risiko penipuan atau gagal bayar.</p>

  <h4>Poin bahasan</h4>
  <p>Unit randomisasi user_id/device_id, OEC = aktivasi akun terverifikasi, guardrail = tingkat penolakan KYC manual, fraud flag, dan latensi SMS OTP.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada industri keuangan, perubahan alur pendaftaran harus memantau metrik risiko tertunda (lagging) 30–60 hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan ramp-up konservatif (1% -&gt; 5% -&gt; 20% -&gt; 50%) dan libatkan tim risiko/kepatuhan sebelum peluncuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan unggah foto KTP ke langkah akhir menaikkan penyelesaian form +12%, namun tingkat foto buram naik +7% sehingga beban review manual melonjak. Latihan: Hitung estimasi kenaikan bersih akun valid jika penyelesaian naik dari 50% ke 60% tetapi proporsi lolos verifikasi manual turun dari 90% ke 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknis OCR/liveness detection.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan guardrail risiko dengan etika eksperimen (Subbab 15D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup eksperimen fintech hanya dari metrik kecepatan isi form tanpa mengecek tingkat persetujuan akhir.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Marketing growth: optimasi push notification dan email re-engagement</h3></summary>

  <p><strong>Brief:</strong> Marketing growth: optimasi push notification dan email re-engagement — Mengukur dampak kampanye pesan terhadap retensi tanpa memicu lonjakan unsubscribe.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Mengukur dampak kampanye pesan terhadap retensi tanpa memicu lonjakan unsubscribe.</p>

  <h4>Poin bahasan</h4>
  <p>Uji copywriting/jadwal kirim dengan kelompok kontrol tanpa pesan (holdout), OEC = transaksi 7 hari pasca-kirim, guardrail = unsubscribe rate &amp; uninstall rate.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Memakai kelompok kontrol (no-send holdout) memisahkan dampak murni kampanye dari transaksi organik yang tetap terjadi tanpa pesan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan koreksi multiple testing bila menguji banyak variasi waktu kirim (pagi, siang, malam) sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kampanye notifikasi harian meningkatkan buka aplikasi +6%, namun dalam 14 hari uninstall rate naik dari 0,8% ke 1,9%. Latihan: Jelaskan mengapa membandingkan &#x27;klik pesan A vs klik pesan B&#x27; saja belum cukup tanpa menyertakan kelompok kontrol yang tidak dikirimi pesan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas infrastruktur pengiriman FCM/APNs.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan konsep spillover dan multiple testing (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur open rate notifikasi dan mengabaikan tingkat opt-out pengguna.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>D. Startup tahap awal: berinovasi saat trafik terbatas</h3></summary>

  <p><strong>Brief:</strong> Startup tahap awal: berinovasi saat trafik terbatas — Menyesuaikan strategi eksperimen ketika sampel tidak mencukupi untuk MDE kecil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Menyesuaikan strategi eksperimen ketika sampel tidak mencukupi untuk MDE kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Meningkatkan MDE yang diuji (perubahan besar/bold bets), memperpanjang durasi 3–4 minggu, menggunakan CUPED, dan memadukan riset kualitatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila n maksimum per bulan adalah 2.000 pengguna, fokuslah hanya pada pengujian perubahan struktural besar (MDE &gt;= 10% relatif), bukan warna tombol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan metrik leading (mis. penyelesaian onboarding) dengan wawancara 10–15 pengguna untuk melengkapi sinyal kuantitatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Startup SaaS dengan 800 pendaftar/bulan menguji ulang seluruh halaman harga (MDE +15%) selama 4 minggu alih-alih menguji teks tombol kecil. Latihan: Jika trafik pendaftar baru hanya 1.000/bulan (p0 = 10%) dan waktu maksimum 1 bulan, gunakan rumus cepat n ≈ 16*p0*(1-p0)/delta^2 (n=500/varian) untuk menghitung MDE absolut minimum yang bisa dideteksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode validasi MVP pra-produk seperti wawancara problem discovery.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani keterbatasan trafik pada Subbab 1D dan reduksi varians Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan A/B test perubahan mikro (mis. ganti font) pada startup bertrafik 300 user/bulan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Pemasaran performa dan geo-experiment untuk kanal luring-daring</h3></summary>

  <p><strong>Brief:</strong> Pemasaran performa dan geo-experiment untuk kanal luring-daring — Mengukur dampak kampanye ketika pengacakan per pengguna tidak memungkinkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Mengukur dampak kampanye ketika pengacakan per pengguna tidak memungkinkan.</p>

  <h4>Poin bahasan</h4>
  <p>Pengacakan berbasis wilayah (kota/provinsi), pencocokan pra-periode (matched markets), pengawasan spillover antar-kota.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada iklan media sosial atau promo baliho kota, unit pengacakan berpindah dari user_id menjadi klaster geografis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji keseimbangan tren pra-kampanye minimal 4–8 minggu sebelum kampanye dimulai untuk memastikan kelompok kota sebanding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kampanye promo brand di 3 kota Tier-2 dibandingkan terhadap 3 kota Tier-2 pembanding dengan histori pertumbuhan transaksi setara. Latihan: Sebutkan 1 tantangan utama validitas desain ketika hanya tersedia 4 kota (2 perlakuan vs 2 kontrol) dalam geo-experiment.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan synthetic control/GeoLift penuh berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman unit klaster dari Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 1 juta tayangan iklan di satu kota perlakuan sama dengan 1 juta pengamatan independen.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Capstone, Daftar Periksa Audit, dan Penutup</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh tahapan desain, pelaksanaan, audit mutu, dan pelaporan dalam satu daftar periksa operasional siap pakai.</p>

  <details>
  <summary><h3>A. Merancang paket Experiment Spec lengkap dari nol</h3></summary>

  <p><strong>Brief:</strong> Merancang paket Experiment Spec lengkap dari nol — Menyusun dokumen preregistrasi siap tinjau sebelum menulis satu baris kode eksperimen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Menyusun dokumen preregistrasi siap tinjau sebelum menulis satu baris kode eksperimen.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen wajib: latar belakang &amp; hipotesis, OEC + guardrail, MDE &amp; power calculation, unit randomisasi &amp; trigger, durasi tetap, dan aturan keputusan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Experiment Spec yang lengkap mengunci seluruh pilihan analitik sebelum data pertama dikumpulkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Preregistrasi mengurangi risiko HARKing (Hypothesizing After the Results are Known) secara sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dokumen spec 1 halaman untuk uji redesign checkout mencantumkan n = 40.000/varian, durasi 14 hari, alpha = 0,05, CUPED 14 hari pra-eksperimen, dan batas SRM p &lt; 0,001. Latihan: Susun kerangka Experiment Spec 5 poin ringkas untuk menguji fitur &#x27;urutkan berdasarkan ulasan tertinggi&#x27; di aplikasi belanja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dokumentasi rekayasa backend API.</p>

  <h4>Keterkaitan</h4>
  <p>Rangkuman praktis dari Bab 1–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis dokumen eksperimen baru setelah eksperimen selesai untuk keperluan pelaporan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>B. Menjalankan simulasi dan audit hasil akhir eksperimen</h3></summary>

  <p><strong>Brief:</strong> Menjalankan simulasi dan audit hasil akhir eksperimen — Melakukan verifikasi menyeluruh mulai dari cek SRM, kalkulasi OEC/CUPED, hingga koreksi multiple testing.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Melakukan verifikasi menyeluruh mulai dari cek SRM, kalkulasi OEC/CUPED, hingga koreksi multiple testing.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan analisis: (1) validasi log &amp; SRM, (2) guardrail teknis/bisnis, (3) OEC primer dengan CI 95%, (4) tren harian &amp; novelty, (5) metrik sekunder dengan FDR.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil tidak boleh melompati langkah (1) menuju (3) apabila kualitas data gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan snapshot tabel analisis dan seed acak agar setiap angka di laporan dapat diaudit ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Notebook capstone memproses 50.000 baris log sintetis, mendeteksi tidak ada SRM (p = 0,48), lalu menerapkan CUPED sehingga lebar CI menyempit 30%. Latihan: Urutkan 4 pemeriksaan berikut sesuai prioritas audit: (a) tren harian novelty, (b) uji SRM, (c) koreksi BH metrik sekunder, (d) OEC primer.</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset capstone menggunakan simulasi sintetis reproducible di Python.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kode praktis dari Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa segmen kota pemenang terlebih dahulu sebelum memeriksa apakah keseluruhan eksperimen lolos SRM.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy scipy.stats Documentation</a>; <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa audit mutu 12 poin sebelum rilis penuh</h3></summary>

  <p><strong>Brief:</strong> Daftar periksa audit mutu 12 poin sebelum rilis penuh — Mencegah kesalahan fatal klasik melalui daftar verifikasi biner (Lulus/Gagal).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Mencegah kesalahan fatal klasik melalui daftar verifikasi biner (Lulus/Gagal).</p>

  <h4>Poin bahasan</h4>
  <p>SRM lolos, durasi minimal 1 siklus mingguan penuh, tidak ada peeking tak terkoreksi, unit randomisasi konsisten, outlier diperlakukan seragam, guardrail aman, dan efek stabil di hari akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kegagalan pada butir kritis (SRM, peeking fatal, guardrail melanggar) otomatis menahan keputusan Ship.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa bersama antara data analyst dan product manager dalam tinjauan rilis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 12 poin cek, 11 poin berstatus Lulus namun poin &#x27;tidak ada kontaminasi cross-device&#x27; menunjukkan kebocoran 12% sehingga estimasi efek dicatat konservatif. Latihan: Sebutkan 3 butir paling kritis pada daftar periksa yang kegagalannya langsung membatalkan keputusan rilis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan keamanan sistem siber.</p>

  <h4>Keterkaitan</h4>
  <p>Standar akhir yang selaras dengan tata kelola Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap daftar periksa sebagai formalitas centang cepat tanpa memeriksa data mentah.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

  <details>
  <summary><h3>D. Menyajikan ringkasan eksekutif yang jujur dan actionable</h3></summary>

  <p><strong>Brief:</strong> Menyajikan ringkasan eksekutif yang jujur dan actionable — Menutup kesenjangan komunikasi antara analisis statistik dan keputusan bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Menutup kesenjangan komunikasi antara analisis statistik dan keputusan bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan dampak dalam satuan bisnis (rupiah/pesanan), menunjukkan rentang ketidakpastian CI 95%, menyebut keterbatasan secara transparan, dan mengusulkan langkah konkret.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan eksekutif ideal berpanjang maksimal 1 paragraf + 1 tabel perbandingan metrik utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari jargon statistik berlebihan (mis. heteroskedastisitas) tanpa terjemahan dampak praktisnya bagi pengguna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: &#x27;Fitur checkout ringkas meningkatkan transaksi selesai +1,4% (sekitar +Rp180 juta/bulan; rentang keyakinan 95%: +Rp70 juta hingga +Rp290 juta) tanpa menambah komplain atau latensi. Rekomendasi: rilis 100%.&#x27; Latihan: Terjemahkan hasil &#x27;delta ARPU = +Rp4.500, CI 95% [+Rp1.200, +Rp7.800], p = 0,008, trafik = 100.000 user/bulan&#x27; menjadi 2 kalimat rekomendasi bisnis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain visual grafik dashboard (Buku 24).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan format laporan dari Subbab 15B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan hanya angka titik estimasi (point estimate) tanpa rentang interval kepercayaan.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a></p>
  </details>

  <details>
  <summary><h3>E. Jembatan ke eksplorasi data, probabilitas, dan inferensi lanjutan</h3></summary>

  <p><strong>Brief:</strong> Jembatan ke eksplorasi data, probabilitas, dan inferensi lanjutan — Memetakan langkah belajar pembaca setelah menguasai fondasi A/B testing.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Memetakan langkah belajar pembaca setelah menguasai fondasi A/B testing.</p>

  <h4>Poin bahasan</h4>
  <p>Penguatan keterampilan manipulasi data Python (Buku 22), pendalaman teori Bayes dan distribusi (Buku 23), serta visualisasi analitik (Buku 24–26).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen terkontrol berdiri di atas fondasi kualitas data, eksplorasi yang tajam, dan penalaran probabilistik yang disiplin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah lanjutan praktis: bangun portofolio simulasi A/B testing Python dengan data sintetis berpola musiman dan CUPED.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang ingin menghitung posterior distribusi kompleks atau membangun visualisasi interaktif melanjutkan ke Buku 22 (Pandas &amp; NumPy) dan Buku 23 (Probabilitas). Latihan: Identifikasi 1 topik dari Buku 21 yang paling ingin Anda perdalam menggunakan Python pada proyek data Anda sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian topik Pandas/NumPy dan teori probabilitas lanjutan dibahas di buku masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 21 secara mulus menuju Buku 22 dan 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap A/B testing terlepas dari praktik eksplorasi data dan pembersihan log yang disiplin.</p>

  <p><strong>Sumber:</strong> <a href="https://experimentguide.com/">Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)</a>; <a href="https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/C9D51C4DEB6DF5785DF74F3D76CE8173">Cambridge University Press — Trustworthy Online Controlled Experiments</a></p>
  </details>

</details>
