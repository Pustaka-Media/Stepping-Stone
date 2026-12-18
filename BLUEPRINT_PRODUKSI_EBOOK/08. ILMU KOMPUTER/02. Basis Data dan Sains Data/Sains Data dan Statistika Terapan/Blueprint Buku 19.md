<h1>Blueprint Buku 19 — Statistik Inferensial: Uji-t dan ANOVA</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Sains Data dan Statistika Terapan</code> &rsaquo; <code>Blueprint Buku 19.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Statistik inferensial (t-test, ANOVA, chi-square, korelasi Pearson/Spearman; p-value; confidence interval; power analysis); aplikasi (riset, A/B testing). TIDAK membahas regresi (dibahas di Buku 20)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa sains data, analis data, peneliti kuantitatif, dan praktisi produk yang telah menguasai statistik deskriptif (Buku 18) serta dasar probabilitas untuk melakukan pengujian hipotesis, eksperimen A/B, dan analisis varian secara ketat.</p>

<h2>Daftar Bab Buku 19</h2>

<details>
<summary><h2>Bab 1: Dari Deskriptif ke Inferensial — Variabilitas Sampel</h2></summary>

<p><strong>Catatan:</strong> Menjembatani ringkasan sampel (Buku 18) menuju pengambilan kesimpulan populasi dengan memahami distribusi sampling, galat baku, dan Teorema Limit Pusat.</p>

  <details>
  <summary><h3>A. Parameter Populasi vs Statistik Sampel dan Ketidakpastian</h3></summary>

  <p><strong>Brief:</strong> Parameter Populasi vs Statistik Sampel dan Ketidakpastian — Memahami mengapa setiap sampel acak menghasilkan estimasi berbeda dan mengapa statistik inferensial wajib mengukur ketidakpastian tersebut.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Memahami mengapa setiap sampel acak menghasilkan estimasi berbeda dan mengapa statistik inferensial wajib mengukur ketidakpastian tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Inferensi statistik sebagai jembatan sampel ke populasi, bias seleksi vs variasi acak, serta syarat keterwakilan sampel acak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimator titik: x-bar menduga mu, s menduga sigma, p-hat menduga p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung variasi sampel: jika dua tim mengambil masing-masing n=50 pelanggan secara acak, keduanya tidak akan memperoleh rata-rata identik hingga desimal kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei cepat 100 pengguna dari 500.000 pelanggan menunjukkan tingkat puas 74%; inferensi memberi rentang wajar bagi angka populasi sebenarnya. Latihan: bedakan sampling error vs measurement error.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada inferensi parametrik dan non-parametrik klasik; pemodelan regresi dibahas pada Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Kelanjutan langsung dari statistik deskriptif Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai rata-rata dari satu sampel kecil pasti sama persis dengan nilai populasi tanpa melaporkan ketidakpastian.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Standard Error (SE) vs Standard Deviation (SD)</h3></summary>

  <p><strong>Brief:</strong> Standard Error (SE) vs Standard Deviation (SD) — Membedakan ukuran sebaran pengamatan individu (SD) dari ukuran ketelitian estimasi rata-rata sampel (SE).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Membedakan ukuran sebaran pengamatan individu (SD) dari ukuran ketelitian estimasi rata-rata sampel (SE).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus SE = s / sqrt(n), makna penurunan SE saat n meningkat 4x (SE turun 2x), serta kapan laporan wajib memakai SD vs SE.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(x-bar) = s / sqrt(n); SE(p-hat) = sqrt(p-hat * (1 - p-hat) / n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika s = 20 dan n = 100, maka SE = 20 / 10 = 2,0. Untuk memotong SE menjadi 1,0, ukuran sampel harus dinaikkan menjadi n = 400 (empat kali lipat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Banyak grafik makalah memakai error bar SE supaya batang tampak pendek dan meyakinkan padahal pembaca ingin tahu variasi individu (SD). Latihan: hitung SE untuk n = 25, 100, 400.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep galat baku rata-rata dan proporsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penyebut langsung pada statistik uji-t dan lebar interval kepercayaan Bab 2–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan SD dan SE dalam penulisan laporan dengan menulis &#x27;mean ± SE&#x27; seolah menjelaskan sebaran individu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Limit Pusat (Central Limit Theorem / CLT)</h3></summary>

  <p><strong>Brief:</strong> Teorema Limit Pusat (Central Limit Theorem / CLT) — Memahami mengapa distribusi rata-rata sampel mendekati bentuk normal lonceng meskipun populasi asal berpola miring ketika n cukup besar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Memahami mengapa distribusi rata-rata sampel mendekati bentuk normal lonceng meskipun populasi asal berpola miring ketika n cukup besar.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat independensi pengamatan, aturan praktis n &gt;= 30 (lebih besar bila populasi sangat miring), dan implikasinya terhadap uji-t/Z.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n cukup besar: x-bar ~ N(mu, sigma^2 / n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Populasi waktu tunggu sangat miring kanan tetap menghasilkan rata-rata sampel mendekati normal ketika n = 50 hingga n = 100 per pengambilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi Python 1.000 kali pengambilan sampel dari distribusi eksponensial memperlihatkan histogram rata-rata sampel berubah rapi menjadi lonceng. Latihan: identifikasi kasus di mana n=30 belum cukup.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan intuisi operasional CLT tanpa pembuktian fungsi pembangkit momen.</p>

  <h4>Keterkaitan</h4>
  <p>Membenarkan penggunaan interval kepercayaan dan uji rata-rata pada sampel besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CLT menyatakan bahwa data *mentah* individu ikut berubah menjadi distribusi normal saat sampel diperbesar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Distribusi t Student vs Distribusi Normal Baku (Z)</h3></summary>

  <p><strong>Brief:</strong> Distribusi t Student vs Distribusi Normal Baku (Z) — Memilih distribusi referensi yang tepat ketika standar deviasi populasi (sigma) tidak diketahui dan digantikan oleh SD sampel (s).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Memilih distribusi referensi yang tepat ketika standar deviasi populasi (sigma) tidak diketahui dan digantikan oleh SD sampel (s).</p>

  <h4>Poin bahasan</h4>
  <p>Derajat bebas (df = n - 1), ekor lebih tebal pada distribusi t untuk sampel kecil, dan konvergensi menuju kurva Z saat df &gt; 30–100.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik t = (x-bar - mu_0) / (s / sqrt(n)) dengan df = n - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada alpha=0,05 dua sisi, nilai kritis Z = 1,960; pada distribusi t dengan df=5, nilai kritis melebar menjadi 2,571 demi mengakomodasi ketidakpastian `s`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji sampel laboratorium n=8 memakai nilai kritis Z akan meremehkan peluang salah menolak H0. Latihan: bandingkan t kritis untuk df = 5, 15, 30, dan 120.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan distribusi t sebelum digunakan penuh pada Bab 4–6.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi standardisasi Z-score dari Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai angka keramat 1,96 untuk sampel sangat kecil (n &lt; 15) padahal standar deviasi populasi tidak diketahui.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Alur Kerja Baku Uji Inferensial 6 Langkah</h3></summary>

  <p><strong>Brief:</strong> Alur Kerja Baku Uji Inferensial 6 Langkah — Menerapkan prosedur disiplin sebelum menjalankan fungsi statistik di perangkat lunak agar kesimpulan terhindar dari bias.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Menerapkan prosedur disiplin sebelum menjalankan fungsi statistik di perangkat lunak agar kesimpulan terhindar dari bias.</p>

  <h4>Poin bahasan</h4>
  <p>1) Rumuskan H0/H1, 2) Tetapkan alpha dan ukuran efek minimum, 3) Verifikasi asumsi, 4) Hitung statistik uji &amp; p-value, 5) Hitung CI &amp; effect size, 6) Tarik kesimpulan dalam konteks domain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu dokumentasikan alpha (misal 0,05) dan arah uji (satu sisi vs dua sisi) *sebelum* melihat data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengurutan tegas mencegah kebiasaan mengubah uji dua sisi menjadi satu sisi hanya karena p-value awal bernilai 0,06.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peneliti medis mendaftarkan protokol uji (pre-registration) agar langkah 1–3 tidak bergeser saat hasil awal keluar. Latihan: terapkan 6 langkah pada satu skenario perbandingan produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Kerangka kerja konsisten untuk seluruh Bab 2–17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hipotesis (Bab 2), CI (Bab 3), dan power (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memanggil fungsi `scipy.stats` lalu mencari-cari penjelasan hipotesis setelah melihat nilai p &lt; 0,05.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Logika Uji Hipotesis, p-Value, dan Kesalahan Keputusan</h2></summary>

<p><strong>Catatan:</strong> Memahami makna sejati hipotesis nol, nilai p, risiko kesalahan Tipe I/II, serta perbedaan signifikansi statistik dari signifikansi praktis.</p>

  <details>
  <summary><h3>A. Hipotesis Nol (H0) dan Hipotesis Alternatif (H1)</h3></summary>

  <p><strong>Brief:</strong> Hipotesis Nol (H0) dan Hipotesis Alternatif (H1) — Merumuskan pasangan hipotesis yang saling eksklusif, dapat diuji secara matematis, dan berfokus pada parameter populasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Merumuskan pasangan hipotesis yang saling eksklusif, dapat diuji secara matematis, dan berfokus pada parameter populasi.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi H0: mu_1 = mu_2 vs H1: mu_1 != mu_2 (dua sisi) atau &gt; / &lt; (satu sisi), alasan selalu menyebut parameter populasi bukan statistik sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>H0 selalu memuat tanda kesamaan (=, &lt;=, &gt;=) sebagai posisi awal &#x27;tidak ada efek atau perbedaan&#x27;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada eksperimen tombol checkout baru, H0: p_baru = p_lama dan H1: p_baru != p_lama (direkomendasikan dua sisi untuk menangkap efek baik maupun buruk).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji satu sisi yang ceroboh bisa melewatkan penurunan konversi drastis sebesar -20% karena hanya menguji arah kenaikan. Latihan: tulis pasangan H0/H1 untuk 4 kasus riset.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan hipotesis klasik frequentist.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah 1 dari alur baku Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hipotesis menggunakan statistik sampel seperti `x-bar_1 != x-bar_2` alih-alih parameter populasi `mu_1 != mu_2`.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Makna Sebenarnya dan Salah Tafsir p-Value</h3></summary>

  <p><strong>Brief:</strong> Makna Sebenarnya dan Salah Tafsir p-Value — Menafsirkan nilai p secara akurat sebagai probabilitas data (atau lebih ekstrem) jika H0 benar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Menafsirkan nilai p secara akurat sebagai probabilitas data (atau lebih ekstrem) jika H0 benar.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi kondisional P(data ekstrem | H0 benar), mengapa p-value BUKAN P(H0 benar), dan bukan ukuran besar efek.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p = P(T_stat &gt;= t_obs | H0 benar) untuk uji ekor kanan (kali 2 pada uji simetris dua sisi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika p = 0,03, artinya apabila tidak ada perbedaan nyata di populasi, kita hanya akan melihat hasil seekstrem ini dalam 3 dari 100 eksperimen ulang acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pernyataan keliru &#x27;ada peluang 97% obat bekerja&#x27; sering muncul karena membalik probabilitas bersyarat P(D|H0) menjadi P(H0|D). Latihan: koreksi 3 kalimat tafsir p-value yang salah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi frequentist sesuai prinsip ASA.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh pengambilan keputusan uji pada Bab 4–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan p = 0,04 sebagai &#x27;efeknya kuat&#x27; atau p = 0,07 sebagai &#x27;bukti pasti tidak ada efek&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan Tipe I (alpha) dan Tipe II (beta)</h3></summary>

  <p><strong>Brief:</strong> Kesalahan Tipe I (alpha) dan Tipe II (beta) — Menyeimbangkan risiko positif palsu dan negatif palsu sesuai biaya nyata dari masing-masing keputusan salah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Menyeimbangkan risiko positif palsu dan negatif palsu sesuai biaya nyata dari masing-masing keputusan salah.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel kontingensi 2x2 keputusan uji, alpha (false positive, umum 0,05), beta (false negative, umum 0,20), dan statistical power (1 - beta = 0,80).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = P(Tolak H0 | H0 benar); beta = P(Gagal tolak H0 | H1 benar); Power = 1 - beta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem deteksi cacat keselamatan pesawat, biaya beta (gagal menangkap bahaya) jauh lebih besar sehingga toleransi dirancang ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim produk memilih alpha = 0,01 pada perubahan berisiko tinggi agar tidak meluncurkan fitur mahal hanya karena kebetulan statistik. Latihan: identifikasi mana kesalahan Tipe I dan II pada 3 kasus industri.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konsep risiko kesalahan uji tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan utama analisis power dan ukuran sampel pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan alpha menjadi 0,001 tanpa menambah ukuran sampel `n`, sehingga nilai beta melonjak dan uji kehilangan daya deteksi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Signifikansi Statistik vs Signifikansi Praktis</h3></summary>

  <p><strong>Brief:</strong> Signifikansi Statistik vs Signifikansi Praktis — Menilai apakah perbedaan yang memiliki p &lt; 0,05 benar-benar cukup besar dan bernilai untuk ditindaklanjuti secara bisnis atau klinis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Menilai apakah perbedaan yang memiliki p &lt; 0,05 benar-benar cukup besar dan bernilai untuk ditindaklanjuti secara bisnis atau klinis.</p>

  <h4>Poin bahasan</h4>
  <p>Bahaya sampel sangat besar (n = 1.000.000 membuat selisih mikro 0,01% menjadi p &lt; 0,0001), serta penetapan Minimum Detectable Effect (MDE).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu laporkan tiga serangkai: `(p-value, estimasi selisih + 95% CI, effect size)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Eksperimen 2 juta pengunjung menghasilkan kenaikan konversi dari 5,00% menjadi 5,02% (p=0,002); secara bisnis selisih 0,02% tidak sebanding dengan biaya pemeliharaan fitur baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menetapkan ambang praktis minimal +0,5 poin persentase sebelum A/B test melindungi tim dari merilis kompleksitas tanpa dampak finansial nyata. Latihan: nilai 3 hasil uji berdasarkan keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi praktis hasil inferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan rilis pada studi kasus A/B testing Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan nilai p &lt; 0,05 sebagai satu-satunya alasan peluncuran fitur tanpa mengecek besar selisih dan biaya operasionalnya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Masalah Multiple Comparisons dan Koreksi Bonferroni / BH</h3></summary>

  <p><strong>Brief:</strong> Masalah Multiple Comparisons dan Koreksi Bonferroni / BH — Mengendalikan lonjakan alarm palsu ketika melakukan banyak uji hipotesis secara bersamaan pada satu eksperimen atau dataset.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Mengendalikan lonjakan alarm palsu ketika melakukan banyak uji hipotesis secara bersamaan pada satu eksperimen atau dataset.</p>

  <h4>Poin bahasan</h4>
  <p>Inflasi family-wise error rate `1 - (1 - alpha)^m`, koreksi Bonferroni (`alpha / m`), serta kontrol False Discovery Rate Benjamini-Hochberg (FDR).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan alpha = 0,05 dan m = 20 uji independen, peluang minimal 1 hasil positif palsu = 1 - 0,95^20 = 64,2%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada koreksi Bonferroni untuk 10 perbandingan pasangan, gunakan ambang baru alpha_adj = 0,05 / 10 = 0,005 per uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji 15 metrik bisnis sekaligus dalam satu dashboard A/B test hampir pasti memunculkan 1 angka &#x27;hijau palsu&#x27; akibat kebetulan. Latihan: hitung FWER dan ambang Bonferroni untuk m = 5 dan m = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar pengendalian error ganda; uji post-hoc ANOVA khusus dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip penting bagi eksperimen multi-varian dan post-hoc ANOVA.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya 1 uji yang kebetulan memiliki p = 0,04 sambil menyembunyikan 19 uji lain yang gagal signifikan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Estimasi Interval dan Confidence Interval (CI)</h2></summary>

<p><strong>Catatan:</strong> Menyajikan estimasi rentang yang jujur dan informatif untuk rata-rata, selisih dua rata-rata, serta proporsi populasi.</p>

  <details>
  <summary><h3>A. Konstruksi dan Interpretasi Benar Confidence Interval 95%</h3></summary>

  <p><strong>Brief:</strong> Konstruksi dan Interpretasi Benar Confidence Interval 95% — Memahami makna frekuensi jangka panjang CI 95% sebagai prosedur penangkapan parameter, bukan probabilitas tetap setelah satu sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Memahami makna frekuensi jangka panjang CI 95% sebagai prosedur penangkapan parameter, bukan probabilitas tetap setelah satu sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus `estimasi ± nilai_kritis * SE`, margin of error (MOE), dan perbedaan makna sebelum vs sesudah pengambilan sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CI 95% untuk rata-rata: `x-bar ± t_{0,025, df} * (s / sqrt(n))`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika x-bar = 50, s = 12, n = 36 (df=35, t≈2,03), maka SE = 2,0 dan MOE = 4,06 → CI 95% = [45,94; 54,06].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pernyataan tepat: &#x27;Bila prosedur sampling diulang 100 kali, sekitar 95 dari interval yang terbentuk akan memuat rata-rata populasi sebenarnya.&#x27; Latihan: hitung CI 95% dan 99% dari satu sampel.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi interval kepercayaan frequentist.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan wajib p-value dalam setiap laporan hasil uji.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatakan &#x27;ada peluang 95% parameter populasi berada di dalam angka [45,94; 54,06] yang sudah terhitung ini&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Erat Confidence Interval dan Uji Hipotesis Dua Sisi</h3></summary>

  <p><strong>Brief:</strong> Hubungan Erat Confidence Interval dan Uji Hipotesis Dua Sisi — Memakai rentang CI untuk langsung membaca hasil uji dua sisi sekaligus menilai ketepatan (presisi) estimasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Memakai rentang CI untuk langsung membaca hasil uji dua sisi sekaligus menilai ketepatan (presisi) estimasi.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan nol di dalam vs di luar CI 95% untuk selisih dua kelompok, serta keunggulan CI dalam memperlihatkan lebar ketidakpastian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada uji dua sisi alpha=0,05: jika nilai H0 (misal 0) berada di *luar* CI 95%, maka p &lt; 0,05 (tolak H0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih konversi +2,0% dengan CI 95% [-0,3%; +4,3%] tidak signifikan (memuat 0), tetapi memberi tahu bahwa efek sebesar +4,3% masih mungkin terjadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi forest plot menampilkan titik estimasi dan garis CI 95% memudahkan pembaca membandingkan 5 varian sekaligus dalam satu pandangan. Latihan: putuskan tolak/gagal tolak H0 dari 4 contoh CI.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kesesuaian taraf alpha dan tingkat kepercayaan 1-alpha.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 3 ke seluruh bab uji-t (Bab 4–6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap CI yang sangat lebar dan memuat nol sebagai &#x27;bukti bahwa kedua perlakuan setara&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Confidence Interval untuk Proporsi dan Aturan Wilson</h3></summary>

  <p><strong>Brief:</strong> Confidence Interval untuk Proporsi dan Aturan Wilson — Menghitung rentang ketidakpastian persentase seperti tingkat konversi atau tingkat cacat secara akurat terutama saat proporsi kecil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Menghitung rentang ketidakpastian persentase seperti tingkat konversi atau tingkat cacat secara akurat terutama saat proporsi kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Formula Wald klasik (`p-hat ± z*sqrt(p(1-p)/n)`), syarat minimal sukses/gagal &gt;= 10, serta keunggulan interval Wilson pada `n` kecil atau `p` dekat 0/1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MOE Wald = z * sqrt(p-hat * (1 - p-hat) / n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari 200 pengunjung terdapat 40 pembeli (p-hat = 0,20): SE = sqrt(0,2*0,8/200) = 0,0283, sehingga CI 95% ≈ [14,45%; 25,55%].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tingkat klik sangat rendah (0,5%) dengan sampel kecil, rumus Wald bisa menghasilkan batas bawah negatif yang tidak masuk akal; Wilson mencegah hal tersebut. Latihan: hitung CI proporsi untuk 3 survei.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada estimasi proporsi satu sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar estimasi tingkat konversi pada A/B testing Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Wald biasa saat hanya ada 2 kejadian sukses dari 100 percobaan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan Ukuran Sampel Berdasarkan Margin of Error Target</h3></summary>

  <p><strong>Brief:</strong> Menentukan Ukuran Sampel Berdasarkan Margin of Error Target — Menghitung berapa banyak responden yang dibutuhkan sebelum survei dimulai agar lebar CI tidak melampaui batas presisi yang diinginkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Menghitung berapa banyak responden yang dibutuhkan sebelum survei dimulai agar lebar CI tidak melampaui batas presisi yang diinginkan.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus invers MOE untuk proporsi (`p=0,5` sebagai kasus terburuk paling konservatif) dan untuk rata-rata (`n = (z*s/E)^2`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proporsi: `n = ceil((z^2 * p * (1 - p)) / E^2)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencapai margin of error ±3% pada tingkat kepercayaan 95% (z=1,96, p=0,5): n = (1,96^2 * 0,25) / 0,03^2 = 1.067,1 -&gt; 1.068 responden.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memperkecil margin of error dari ±4% ke ±2% membutuhkan ukuran sampel 4x lipat lebih besar sehingga biaya survei juga meningkat. Latihan: hitung n untuk MOE ±5%, ±3%, dan ±1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Perencanaan presisi estimasi sebelum survei; perencanaan daya uji dua kelompok dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat biaya riset sejak tahap perencanaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan jumlah responden survei secara tebakan (misal &#x27;cukup 50 orang&#x27;) tanpa menghitung margin of error yang dihasilkan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Bootstrap Confidence Interval (Pengantar Non-Parametrik)</h3></summary>

  <p><strong>Brief:</strong> Bootstrap Confidence Interval (Pengantar Non-Parametrik) — Memperoleh interval kepercayaan untuk statistik sulit seperti median atau rasio tanpa bergantung pada asumsi normalitas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Memperoleh interval kepercayaan untuk statistik sulit seperti median atau rasio tanpa bergantung pada asumsi normalitas.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep resampling dengan pengembalian (B = 2.000–10.000 kali), pengambilan persentil 2,5% dan 97,5%, dan ketersediaannya di SciPy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bootstrap CI 95% persentil = [P2,5(theta*), P97,5(theta*)] dari B distribusi sampel ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengestimasi CI median lama pengiriman yang sangat miring, lakukan resampling 5.000 kali lalu baca batas bawah dan atas persentilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode bootstrap sangat populer di sains data modern untuk mengestimasi ketidakpastian metrik bisnis kompleks seperti ARPU atau P95. Latihan: jelaskan mengapa resampling harus memakai pengembalian.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; implementasi Python ditunjukkan ringkas di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi alternatif ketika asumsi normalitas uji klasik terlanggar.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan resampling bootstrap pada sampel yang sejak awal sangat kecil (n &lt; 10) atau bias sehingga gagal mewakili populasi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html">SciPy pearsonr Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: One-Sample t-Test dan Uji Proporsi Satu Sampel</h2></summary>

<p><strong>Catatan:</strong> Menguji apakah rata-rata atau proporsi suatu sampel tunggal berbeda secara signifikan dari nilai tolok ukur (benchmark) target.</p>

  <details>
  <summary><h3>A. One-Sample t-Test: Konsep, Rumus, dan Contoh Terhitung</h3></summary>

  <p><strong>Brief:</strong> One-Sample t-Test: Konsep, Rumus, dan Contoh Terhitung — Membandingkan rata-rata sampel terhadap satu nilai target tetap mu_0 ketika standar deviasi populasi tidak diketahui.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Membandingkan rata-rata sampel terhadap satu nilai target tetap mu_0 ketika standar deviasi populasi tidak diketahui.</p>

  <h4>Poin bahasan</h4>
  <p>Hipotesis H0: mu = mu_0, statistik t = (x-bar - mu_0)/(s/sqrt(n)), derajat bebas n-1, dan pembacaan p-value.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (x-bar - mu_0) / (s / sqrt(n)); df = n - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target waktu muat halaman &lt;= 2,0 dtk. Sampel n=25 menghasilkan x-bar=2,28 dtk, s=0,60 dtk -&gt; SE=0,12, t = 0,28/0,12 = 2,33 (df=24, p≈0,028 dua sisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memeriksa apakah berat bersih kemasan kopi benar-benar mencapai label 250 gram dari sampel acak harian. Latihan: hitung statistik t dan putuskan hasil uji untuk 2 skenario benchmark.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji satu sampel untuk data numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi menuju uji dua sampel independen pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua kelompok terpisah menggunakan uji satu sampel dengan menganggap mean kelompok kedua sebagai konstanta pasti.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Asumsi One-Sample t-Test dan Pemeriksaan Kelayakan</h3></summary>

  <p><strong>Brief:</strong> Asumsi One-Sample t-Test dan Pemeriksaan Kelayakan — Memastikan hasil p-value sah dengan memeriksa independensi, normalitas (terutama saat n kecil), dan ketiadaan outlier ekstrem.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Memastikan hasil p-value sah dengan memeriksa independensi, normalitas (terutama saat n kecil), dan ketiadaan outlier ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Independensi observasi acak, grafik Q-Q plot/histogram untuk n &lt; 30, ketahanan t-test terhadap kemiringan ringan pada n &gt;= 30, serta alternatif non-parametrik Wilcoxon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: n &lt; 15 (wajib cukup normal, tanpa outlier); n = 15–30 (waspadai skewness kuat); n &gt; 30 (relatif robust berkat CLT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika n=12 dan satu nilai melonjak 10x lipat, pertimbangkan Wilcoxon signed-rank test sebagai pemeriksaan silang robust.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan Q-Q plot sebelum t-test pada sampel 14 pasien langsung mengungkap ekor kanan ekstrem. Latihan: tentukan apakah asumsi terpenuhi pada 3 deskripsi dataset.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi asumsi praktis sebelum memakai uji t.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat kualitas analisis untuk seluruh keluarga uji parametrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji independensi pada data deret waktu yang saling berautokorelasi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Effect Size Cohen&#x27;s d untuk Satu Sampel</h3></summary>

  <p><strong>Brief:</strong> Effect Size Cohen&#x27;s d untuk Satu Sampel — Mengukur seberapa besar selisih rata-rata sampel dari benchmark dalam satuan standar deviasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Mengukur seberapa besar selisih rata-rata sampel dari benchmark dalam satuan standar deviasi.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus d = (x-bar - mu_0) / s, patokan umum Cohen (0,2 kecil, 0,5 sedang, 0,8 besar) sebagai panduan kasar lintas bidang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cohen&#x27;s d = (x-bar - mu_0) / s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada contoh waktu muat subbab 4A (selisih 0,28 dtk, s=0,60 dtk), diperoleh d = 0,28/0,60 = 0,47 (efek mendekati sedang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua penelitian melaporkan p=0,01 namun satunya punya d=0,12 dan satunya d=0,95; effect size langsung menyingkap mana yang berdampak kuat. Latihan: hitung dan tafsirkan d untuk 3 kasus.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran efek terstandardisasi untuk satu sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan juga saat menjalankan power analysis pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan patokan 0,2/0,5/0,8 sebagai hukum kaku tanpa mempertimbangkan konteks domain penelitian.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Uji Proporsi Satu Sampel (z-Test Proporsi)</h3></summary>

  <p><strong>Brief:</strong> Uji Proporsi Satu Sampel (z-Test Proporsi) — Menguji apakah persentase keberhasilan suatu sampel berbeda dari target historis atau SLA bisnis p_0.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Menguji apakah persentase keberhasilan suatu sampel berbeda dari target historis atau SLA bisnis p_0.</p>

  <h4>Poin bahasan</h4>
  <p>Hipotesis H0: p = p_0, penggunaan p_0 (bukan p-hat) pada standar galat uji, syarat n*p_0 &gt;= 10 dan n*(1-p_0) &gt;= 10, serta alternatif binomial eksak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (p-hat - p_0) / sqrt(p_0 * (1 - p_0) / n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target penyelesaian keluhan hari yang sama adalah 80%. Dari n=200 tiket, 174 selesai tepat waktu (p-hat=0,87). SE_0 = sqrt(0,8*0,2/200)=0,0283, z = 0,07/0,0283 = 2,47 (p≈0,013).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila n*p_0 &lt; 10 (kejadian langka seperti rasio gagal bayar 0,5%), gunakan uji binomial eksak alih-alih aproksimasi normal Z. Latihan: hitung z-stat proporsi untuk 2 contoh SLA.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji proporsi satu kelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi uji perbedaan dua proporsi dan chi-square (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `p-hat` alih-alih `p_0` di penyebut SE saat menghitung statistik uji hipotesis nol.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Alternatif Non-Parametrik: Wilcoxon Signed-Rank Test</h3></summary>

  <p><strong>Brief:</strong> Alternatif Non-Parametrik: Wilcoxon Signed-Rank Test — Menggunakan uji berbasis peringkat bertanda ketika data satu sampel atau berpasangan sangat miring dan berukuran kecil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Menggunakan uji berbasis peringkat bertanda ketika data satu sampel atau berpasangan sangat miring dan berukuran kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip mengurutkan selisih absolut |x_i - m_0|, pemberian tanda positif/negatif, pengujian median/simetri, dan pembandingan dengan t-test.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hipotesis umum: H0 menyatakan distribusi selisih simetris di sekitar m_0 (sering diinterpretasikan pada median bila simetris).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sangat berguna pada sampel n=10..20 ber-outlier ekstrem di mana mean tidak lagi mewakili pusat data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat hasil t-test dan Wilcoxon berlawanan tajam, periksa segera keberadaan outlier yang menarik nilai mean. Latihan: pilih uji terbaik antara t-test dan Wilcoxon untuk 4 skenario.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan praktis alternatif non-parametrik satu sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian uji satu sampel sebelum masuk ke dua sampel independen (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap uji non-parametrik bebas dari seluruh asumsi (tetap mensyaratkan independensi pengamatan).</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Two-Sample Independent t-Test dan Welch&#x27;s t-Test</h2></summary>

<p><strong>Catatan:</strong> Membandingkan rata-rata dari dua kelompok yang tidak saling berkaitan secara tepat dengan mengutamakan varian Welch yang aman terhadap varians tak sama.</p>

  <details>
  <summary><h3>A. Student&#x27;s t-Test (Varians Sama) vs Welch&#x27;s t-Test (Varians Tak Sama)</h3></summary>

  <p><strong>Brief:</strong> Student&#x27;s t-Test (Varians Sama) vs Welch&#x27;s t-Test (Varians Tak Sama) — Memahami mengapa Welch&#x27;s t-test (`equal_var=False`) direkomendasikan sebagai default modern untuk membandingkan dua kelompok independen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Memahami mengapa Welch&#x27;s t-test (`equal_var=False`) direkomendasikan sebagai default modern untuk membandingkan dua kelompok independen.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus pooled variance pada Student&#x27;s t-test, rumus Welch dengan penyesuaian derajat bebas Welch-Satterthwaite, dan bahaya bila n1 != n2 sekaligus varians timpang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Welch t = (x-bar_1 - x-bar_2) / sqrt(s_1^2/n_1 + s_2^2/n_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `scipy.stats.ttest_ind(a, b, equal_var=False)`, SciPy otomatis menghitung derajat bebas Welch-Satterthwaite tanpa memaksa asumsi kesamaan varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam simulasi SciPy ketika varians dan ukuran dua kelompok berbeda, Student&#x27;s t-test menghasilkan p=0,052 sementara Welch menghasilkan p=0,191 (mencegah alarm palsu). Latihan: bandingkan kedua rumus pada 1 contoh numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu langsung pada dokumentasi resmi `scipy.stats.ttest_ind`.</p>

  <h4>Keterkaitan</h4>
  <p>Tulang punggung perbandingan rata-rata A/B testing di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan default `equal_var=True` tanpa memverifikasi kesamaan varians terlebih dahulu.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa Homogenitas Varians dengan Levene&#x27;s Test</h3></summary>

  <p><strong>Brief:</strong> Memeriksa Homogenitas Varians dengan Levene&#x27;s Test — Menguji apakah kedua kelompok memiliki keragaman yang serupa sekaligus memahami batas penggunaannya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Menguji apakah kedua kelompok memiliki keragaman yang serupa sekaligus memahami batas penggunaannya.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip uji Levene (berbasis median lebih robust dari Bartlett), interpretasi p-value Levene, serta alasan tidak bergantung mutlak pada pra-uji dua tahap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p Levene &lt; 0,05, tolak kesamaan varians dan wajib gunakan Welch&#x27;s t-test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Praktik modern: gunakan langsung Welch&#x27;s t-test sejak awal karena performanya hampir setara Student saat varians sama dan jauh lebih aman saat varians berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kelompok waktu tunggu layanan memiliki SD 4 menit dan SD 18 menit; Levene menolak homogenitas (p &lt; 0,001). Latihan: evaluasi kapan penggunaan Welch lebih tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengujian kesamaan varians pendukung dua kelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Juga relevan untuk persiapan asumsi ANOVA di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pra-uji normalitas dan homogenitas secara kaku sebagai satu-satunya saklar pemilihan uji pada sampel besar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Effect Size Cohen&#x27;s d untuk Dua Kelompok Independen</h3></summary>

  <p><strong>Brief:</strong> Effect Size Cohen&#x27;s d untuk Dua Kelompok Independen — Mengukur besar perbedaan rata-rata dua kelompok secara terstandardisasi menggunakan simpangan baku gabungan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Mengukur besar perbedaan rata-rata dua kelompok secara terstandardisasi menggunakan simpangan baku gabungan.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus `s_pooled`, interpretasi Cohen&#x27;s d (serta koreksi bias kecil Hedges&#x27; g untuk n &lt; 20), dan pelaporan bersama CI 95%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d = (x-bar_1 - x-bar_2) / s_pooled; s_pooled = sqrt(((n1-1)*s1^2 + (n2-1)*s2^2) / (n1+n2-2)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika skor belajar metode baru naik +6 poin dengan s_pooled = 10, maka d = 0,60 (efek sedang menuju besar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kursus menunjukkan peningkatan signifikan statistik; perbandingan Cohen&#x27;s d (0,25 vs 0,72) memperjelas kursus mana yang lebih efektif secara nyata. Latihan: hitung Cohen&#x27;s d untuk 2 contoh data.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran efek terstandardisasi dua kelompok independen.</p>

  <h4>Keterkaitan</h4>
  <p>Input penting perencanaan sampel eksperimen di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung d memakai hanya SD kelompok kontrol tanpa menjelaskan pilihan pembagi yang digunakan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Outlier dan Alternatif Mann-Whitney U Test</h3></summary>

  <p><strong>Brief:</strong> Menangani Outlier dan Alternatif Mann-Whitney U Test — Menerapkan uji non-parametrik berbasis peringkat dua kelompok ketika data numerik sangat miring atau berskala ordinal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Menerapkan uji non-parametrik berbasis peringkat dua kelompok ketika data numerik sangat miring atau berskala ordinal.</p>

  <h4>Poin bahasan</h4>
  <p>Cara kerja Mann-Whitney U (menguji pergeseran stokastik P(X &gt; Y)), kasus nilai kembar (ties), serta interpretasi hati-hati apakah benar menguji median.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik U mencerminkan berapa kali pengamatan di grup A mengalahkan pengamatan di grup B dalam urutan peringkat gabungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua kelompok sama-sama miring kanan tajam seperti durasi rawat inap, sajikan Median [IQR] berdampingan dengan hasil uji Mann-Whitney U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu pasien dengan lama rawat 120 hari mengacaukan mean kelompok kontrol; Mann-Whitney U membantu memverifikasi apakah perbedaan tetap konsisten secara peringkat. Latihan: pilih Welch vs Mann-Whitney untuk 4 dataset.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif non-parametrik langsung untuk Bab 5A.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perangkat analisis dua kelompok independen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim Mann-Whitney U selalu menguji perbedaan median murni bahkan ketika bentuk distribusi kedua kelompok sangat berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Lengkap End-to-End Uji Dua Kelompok Independen</h3></summary>

  <p><strong>Brief:</strong> Contoh Lengkap End-to-End Uji Dua Kelompok Independen — Menyusun contoh utuh dari formulasi hipotesis, pengecekan visual, eksekusi Welch t-test, CI, Cohen&#x27;s d, hingga kalimat kesimpulan akhir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Menyusun contoh utuh dari formulasi hipotesis, pengecekan visual, eksekusi Welch t-test, CI, Cohen&#x27;s d, hingga kalimat kesimpulan akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Format pelaporan lengkap seperti jurnal/laporan bisnis, penghindaran jargon berlebihan, dan verifikasi bahwa sampel benar-benar independen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format ringkas APA: `t(df) = X,XX, p = 0,XXX, d = X,XX, 95% CI [LL, UL]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh kalimat laporan: &#x27;Grup B (M=42,5, SD=8,1, n=60) mencatat skor lebih tinggi dibanding Grup A (M=38,2, SD=6,4, n=58), Welch t(110,4)=3,21, p=0,002, d=0,59, 95% CI selisih [1,64; 6,96].&#x27;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model pelaporan ini dapat langsung dipakai sebagai template skripsi, jurnal, atau dokumen hasil eksperimen produk. Latihan: susun satu paragraf pelaporan lengkap dari angka latihan.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis praktis seluruh Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Pembanding langsung bagi data berpasangan pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji independen pada data sebelum-sesudah milik subjek yang sama sehingga membuang kekuatan statistik desain berpasangan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Paired t-Test untuk Data Berpasangan</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan struktur pengukuran berulang pada subjek yang sama untuk meningkatkan daya deteksi uji secara signifikan.</p>

  <details>
  <summary><h3>A. Konsep Desain Berpasangan dan Pengurangan Variasi Antar-Subjek</h3></summary>

  <p><strong>Brief:</strong> Konsep Desain Berpasangan dan Pengurangan Variasi Antar-Subjek — Memahami mengapa menganalisis selisih tiap pasangan (`d_i = x_i - y_i`) menghilangkan variasi alami antar individu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Memahami mengapa menganalisis selisih tiap pasangan (`d_i = x_i - y_i`) menghilangkan variasi alami antar individu.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh sebelum-sesudah (pre-post), studi kembar/matched pairs, desain crossover A-lalu-B vs B-lalu-A, serta keuntungan efisiensi sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan `d_i = x_{sesudah, i} - x_{sebelum, i}`; paired t-test identik dengan one-sample t-test pada `d_i` terhadap `mu_d = 0`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika nilai dasar tiap peserta sangat beragam (40 hingga 95) tetapi semua peserta konsisten naik +4 poin setelah pelatihan, selisih `d_i` memiliki SD sangat kecil sehingga efek mudah terdeteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji kecepatan lari 30 atlet sebelum dan sesudah program latihan menggunakan desain berpasangan jauh lebih tajam dibanding merekrut 60 atlet berbeda. Latihan: bedakan desain independen vs berpasangan pada 6 kasus.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain dua waktu/perlakuan berpasangan; &gt;2 waktu pengukuran dibahas pada pengantar ANOVA berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterkaitan langsung dengan Bab 4A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pasangan dan menjalankan independent t-test sehingga gagal mendeteksi perbaikan yang sebenarnya konsisten.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Rumus, Derajat Bebas, dan Interval Kepercayaan Selisih</h3></summary>

  <p><strong>Brief:</strong> Rumus, Derajat Bebas, dan Interval Kepercayaan Selisih — Menghitung statistik uji t berpasangan dan CI 95% atas rata-rata selisih menggunakan simpangan baku selisih `s_d`.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Menghitung statistik uji t berpasangan dan CI 95% atas rata-rata selisih menggunakan simpangan baku selisih `s_d`.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah: hitung vektor selisih `d_i`, cari mean `d-bar` dan SD `s_d`, lalu `t = d-bar / (s_d / sqrt(n))` dengan `df = n_pasangan - 1`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CI 95% = `d-bar ± t_{0,025, n-1} * (s_d / sqrt(n))`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada n=16 pasien dengan d-bar = -5,2 mmHg dan s_d = 8,0 mmHg: SE_d = 2,0, t = -2,60 (df=15, p≈0,020), CI 95% = [-9,46; -0,94] mmHg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catat bahwa derajat bebas selalu `jumlah pasangan - 1` (15), bukan total baris pengukuran (32 - 2 = 30). Latihan: hitung statistik t dan CI dari 6 pasang angka.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur numerik baku untuk dua pengukuran berpasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap teknis langsung dari subbab 6A.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan `df = 2n - 2` alih-alih `n - 1` saat melapor hasil uji berpasangan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Asumsi Normalitas Selisih dan Risiko Efek Urutan</h3></summary>

  <p><strong>Brief:</strong> Asumsi Normalitas Selisih dan Risiko Efek Urutan — Memeriksa normalitas pada *selisih* `d_i` (bukan data mentah masing-masing kelompok) serta mewaspadai efek belajar/kelelahan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Memeriksa normalitas pada *selisih* `d_i` (bukan data mentah masing-masing kelompok) serta mewaspadai efek belajar/kelelahan.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi Q-Q plot `d_i`, efek carryover dan efek urutan pada eksperimen berulang, serta pentingnya pengacakan urutan (counterbalancing).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi utama: pasangan independen antar-subjek dan distribusi selisih `d_i` mendekati normal (atau n &gt;= 30).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam uji rasa dua minuman, separuh peserta mencicipi A lalu B dan separuh lagi B lalu A agar rasa sisa tidak membiaskan hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang analis sempat panik melihat histogram data mentah bimodal, padahal distribusi *selisih* `d_i` berbentuk lonceng sangat rapi. Latihan: periksa risiko carryover pada 3 desain eksperimen.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas verifikasi asumsi statistik dan desain dasar eksperimen berpasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan metodologis sebelum pengumpulan data.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji normalitas hanya pada kolom sebelum dan sesudah secara terpisah, padahal yang diuji t-test adalah kolom selisihnya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Effect Size Paired Cohen&#x27;s d_z dan Alternatif Wilcoxon</h3></summary>

  <p><strong>Brief:</strong> Effect Size Paired Cohen&#x27;s d_z dan Alternatif Wilcoxon — Mengukur besar efek desain berpasangan secara transparan serta beralih ke Wilcoxon bila distribusi selisih sangat miring.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Mengukur besar efek desain berpasangan secara transparan serta beralih ke Wilcoxon bila distribusi selisih sangat miring.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus `d_z = d-bar / s_d`, peringatan bahwa `d_z` umumnya lebih besar dari d independen sehingga label penamaan wajib jelas, dan uji Wilcoxon signed-rank.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu tulis notasi `d_z` agar pembaca tidak membandingkannya keliru dengan Cohen&#x27;s `d` independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika selisih nilai penghematan energi per rumah memiliki satu outlier panel surya ekstrem, gunakan uji Wilcoxon untuk verifikasi silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan riset transparan mencantumkan baik `d-bar` dalam satuan asli maupun `d_z` terstandardisasi. Latihan: hitung `d_z` dari contoh subbab 6B.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ukuran efek dan alternatif non-parametrik dua pengukuran berpasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian uji dua kelompok Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan angka `d_z` tinggi tanpa menjelaskan bahwa nilainya dihitung dari simpangan baku selisih `s_d`.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pohon Keputusan Pemilihan Uji-t: One-Sample, Welch, atau Paired</h3></summary>

  <p><strong>Brief:</strong> Pohon Keputusan Pemilihan Uji-t: One-Sample, Welch, atau Paired — Memilih jenis uji-t yang tepat secara cepat berdasarkan jumlah kelompok dan struktur hubungan antar pengamatan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Memilih jenis uji-t yang tepat secara cepat berdasarkan jumlah kelompok dan struktur hubungan antar pengamatan.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan 3 pertanyaan kunci: 1) Ada berapa kelompok/pengukuran? 2) Apakah subjek sama/berpasangan? 3) Apakah data numerik layak memakai mean?</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 kelompok vs target -&gt; One-sample t; 2 kelompok bebas -&gt; Welch t; 2 waktu/pasangan sama -&gt; Paired t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terdapat 3 kelompok atau lebih, jangan mengulang uji-t berpasangan berkali-kali — beralihlah ke One-Way ANOVA (Bab 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan pohon keputusan sederhana mencegah kesalahan metodologi paling sering di skripsi dan evaluasi produk. Latihan: petakan 6 kasus riset ke uji yang paling tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh keluarga uji-t sebelum masuk ke ANOVA pada Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke One-Way ANOVA di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan 3 uji-t terpisah untuk membandingkan 3 cabang toko sekaligus sehingga menggembungkan risiko positif palsu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: One-Way ANOVA dan Welch&#x27;s ANOVA</h2></summary>

<p><strong>Catatan:</strong> Membandingkan rata-rata dari tiga kelompok atau lebih dalam satu uji serentak tanpa menggembungkan kesalahan Tipe I.</p>

  <details>
  <summary><h3>A. Mengapa Tidak Memakai Banyak Uji-t? Logika Rasio F</h3></summary>

  <p><strong>Brief:</strong> Mengapa Tidak Memakai Banyak Uji-t? Logika Rasio F — Memahami konsep pemecahan variasi total menjadi variasi antar-kelompok (sinyal) dan variasi dalam-kelompok (derau).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Memahami konsep pemecahan variasi total menjadi variasi antar-kelompok (sinyal) dan variasi dalam-kelompok (derau).</p>

  <h4>Poin bahasan</h4>
  <p>Masalah inflasi alpha saat membandingkan k kelompok (`k*(k-1)/2` pasangan), dekomposisi `SST = SSB + SSW`, dan interpretasi statistik F.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F = MSB / MSW = (SSB / (k - 1)) / (SSW / (N - k)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk k=5 kelompok terdapat 10 uji-t pasangan sehingga peluang minimal 1 salah positif mencapai 40,1%. Satu uji ANOVA mengunci alpha tetap pada 5%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila rata-rata antar kelompok berbeda jauh sementara variasi di dalam tiap kelompok sempit, nilai F akan jauh lebih besar dari 1 (p kecil). Latihan: hitung jumlah pasangan untuk k = 3, 4, 5, 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada prinsip pemecahan nilai NIST Engineering Statistics Handbook.</p>

  <h4>Keterkaitan</h4>
  <p>Kelanjutan langsung dari batasan uji-t pada Bab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira F signifikan (p &lt; 0,05) otomatis berarti *semua* kelompok saling berbeda satu sama lain.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Membaca dan Menyusun Tabel ANOVA Secara Utuh</h3></summary>

  <p><strong>Brief:</strong> Membaca dan Menyusun Tabel ANOVA Secara Utuh — Menghitung dan menafsirkan setiap kolom tabel ANOVA: Source, SS, df, MS, F, dan p-value.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Menghitung dan menafsirkan setiap kolom tabel ANOVA: Source, SS, df, MS, F, dan p-value.</p>

  <h4>Poin bahasan</h4>
  <p>Derajat bebas antara (`k-1`), dalam (`N-k`), total (`N-1`), Mean Square (`SS/df`), serta pemeriksaan penjumlahan SS dan df.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total check: `df_between + df_within = df_total = N - 1`; `SSB + SSW = SST`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh 3 kelompok (n=10 tiap grup, N=30): df_between=2, df_within=27. Jika SSB=180 dan SSW=270, maka MSB=90, MSW=10, F = 90/10 = 9,00 (p &lt; 0,001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membaca tabel ANOVA standar pada keluaran perangkat lunak statistik memungkinkan verifikasi cepat terhadap salah input kategori atau jumlah observasi. Latihan: lengkapi sel kosong pada tabel ANOVA 4 kelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan tabel ANOVA satu arah standar.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi ukuran efek eta-squared (7D) dan uji post-hoc (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi `SSB` dengan `N-k` atau lupa bahwa `df_between = k - 1`.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Asumsi One-Way ANOVA dan Welch&#x27;s ANOVA (`equal_var=False`)</h3></summary>

  <p><strong>Brief:</strong> Asumsi One-Way ANOVA dan Welch&#x27;s ANOVA (`equal_var=False`) — Memverifikasi independensi, normalitas residual, dan homogenitas varians, serta memilih Welch&#x27;s ANOVA saat varians timpang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Memverifikasi independensi, normalitas residual, dan homogenitas varians, serta memilih Welch&#x27;s ANOVA saat varians timpang.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan plot residual vs prediksi, uji Levene, dampak ketidakseimbangan ukuran sampel (`n_i` tak sama), dan fitur `f_oneway(..., equal_var=False)` di SciPy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SciPy v1.18 mendukung `stats.f_oneway(g1, g2, g3, equal_var=False)` untuk Welch&#x27;s ANOVA langsung tanpa mengasumsikan homoskedastisitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu kelompok kecil (n=10) memiliki varians 5x lipat lebih besar dari kelompok lain (n=40), ANOVA klasik dapat sangat menyesatkan; beralihlah ke Welch&#x27;s ANOVA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi residual Q-Q plot dan boxplot berdampingan lebih informatif daripada hanya membaca satu p-value uji asumsi. Latihan: evaluasi 3 profil varians kelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada dokumentasi resmi `scipy.stats.f_oneway`.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan strategi memilih Welch&#x27;s t-test di Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji normalitas hanya pada gabungan seluruh data mentah alih-alih pada residual atau masing-masing kelompok.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Effect Size ANOVA: Eta-Squared (eta^2) dan Omega-Squared</h3></summary>

  <p><strong>Brief:</strong> Effect Size ANOVA: Eta-Squared (eta^2) dan Omega-Squared — Mengukur berapa persen total variasi hasil yang dijelaskan oleh perbedaan keanggotaan kelompok.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Mengukur berapa persen total variasi hasil yang dijelaskan oleh perbedaan keanggotaan kelompok.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus `eta^2 = SSB / SST`, sifat bias positif kecil pada `eta^2`, koreksi tak bias `omega^2`, serta panduan interpretasi praktis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>eta^2 = SSB / SST; omega^2 = (SSB - (k-1)*MSW) / (SST + MSW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada contoh subbab 7B (SSB=180, SSW=270, SST=450, k=3, MSW=10): `eta^2 = 180/450 = 0,40` (40%) dan `omega^2 = (180-20)/460 = 0,348` (34,8%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah eksperimen besar dengan n=10.000 bisa menghasilkan F signifikan (p=0,001) namun `eta^2 = 0,002` (hanya 0,2% variasi terjelaskan). Latihan: hitung eta^2 dan omega^2 dari satu tabel ANOVA.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran efek global untuk ANOVA satu arah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pelaporan tabel ANOVA sebelum masuk ke uji lanjutan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis eta^2 = 0,40 sebagai &#x27;rata-rata naik 40%&#x27;, padahal artinya &#x27;40% variasi total dijelaskan oleh faktor kelompok&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Alternatif Non-Parametrik: Kruskal-Wallis H Test</h3></summary>

  <p><strong>Brief:</strong> Alternatif Non-Parametrik: Kruskal-Wallis H Test — Membandingkan distribusi 3 kelompok independen atau lebih ketika data sangat miring, ordinal, atau sarat outlier ekstrem.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Membandingkan distribusi 3 kelompok independen atau lebih ketika data sangat miring, ordinal, atau sarat outlier ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip pemeringkatan gabungan seluruh observasi, statistik H, syarat ukuran tiap kelompok &gt;= 5, serta tindak lanjut post-hoc Dunn&#x27;s test.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kruskal-Wallis memperluas logika Mann-Whitney U dari 2 kelompok menjadi k &gt;= 3 kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika nilai waktu penyembuhan memiliki skewness ekstrem pada 4 rumah sakit, laporkan Median [IQR] tiap grup dan jalankan Kruskal-Wallis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika hasil ANOVA klasik dan Kruskal-Wallis sepakat, kepercayaan terhadap kesimpulan menjadi jauh lebih kokoh. Latihan: tentukan uji omnibus yang tepat untuk 4 skenario 3-kelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup bab uji omnibus multi-kelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju uji post-hoc Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan Kruskal-Wallis lalu langsung melanjutkan dengan post-hoc Tukey HSD alih-alih uji pasangan berbasis peringkat (Dunn).</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Uji Post-Hoc dan Pengantar Two-Way ANOVA</h2></summary>

<p><strong>Catatan:</strong> Menentukan pasangan kelompok mana saja yang benar-benar berbeda setelah uji omnibus signifikan, serta mengenali konsep interaksi dua faktor.</p>

  <details>
  <summary><h3>A. Tukey&#x27;s HSD (Honestly Significant Difference)</h3></summary>

  <p><strong>Brief:</strong> Tukey&#x27;s HSD (Honestly Significant Difference) — Membandingkan seluruh pasangan rata-rata kelompok sekaligus sembari menjaga tingkat kesalahan keluarga (FWER) tetap &lt;= 5%.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Membandingkan seluruh pasangan rata-rata kelompok sekaligus sembari menjaga tingkat kesalahan keluarga (FWER) tetap &lt;= 5%.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat hanya dijalankan pasca ANOVA signifikan (atau terencana), interval kepercayaan simultan untuk tiap pasangan, dan pembacaan tabel selisih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya klaim pasangan (i, j) berbeda bila p_adj Tukey &lt; 0,05 (atau 0 di luar CI simultan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga metode pengajaran (A, B, C) menghasilkan ANOVA p=0,004. Tukey HSD mengungkap B &gt; A (p=0,003), tetapi B vs C (p=0,42) dan A vs C (p=0,09) tidak berbeda signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menampilkan grafik CI simultan Tukey langsung membantu pemangku kepentingan melihat urutan peringkat perlakuan yang jelas. Latihan: tafsirkan tabel Tukey 3 pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk varians homogen; untuk varians tak sama gunakan Games-Howell (8B).</p>

  <h4>Keterkaitan</h4>
  <p>Tindak lanjut wajib setelah Bab 7B signifikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan &#x27;B lebih baik dari C&#x27; hanya karena rata-rata sampel B lebih besar meskipun p_adj Tukey = 0,42.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Games-Howell dan Perbandingan Terencana (Bonferroni/Holm)</h3></summary>

  <p><strong>Brief:</strong> Games-Howell dan Perbandingan Terencana (Bonferroni/Holm) — Memilih uji lanjutan yang tepat ketika varians antar kelompok tidak sama atau ketika peneliti hanya menguji sebagian kecil pasangan yang dirancang sejak awal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Memilih uji lanjutan yang tepat ketika varians antar kelompok tidak sama atau ketika peneliti hanya menguji sebagian kecil pasangan yang dirancang sejak awal.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan Games-Howell pasca Welch&#x27;s ANOVA, metode Holm-Bonferroni yang lebih bertenaga dari Bonferroni biasa, dan penghematan daya uji melalui hipotesis terencana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan Holm: urutkan m p-value dari terkecil ke terbesar; bandingkan `p_(i)` terhadap `alpha / (m - i + 1)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dari 4 perlakuan Anda hanya perlu membandingkan 3 perlakuan baru terhadap 1 kontrol (Dunnett/Holm), daya deteksi jauh lebih tinggi daripada menguji semua 6 pasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi laboratorium dengan varians heterogen, kombinasi Welch&#x27;s ANOVA + Games-Howell melindungi eksperimen dari false positive. Latihan: terapkan koreksi Holm pada 4 nilai p.</p>

  <h4>Batas Cakupan</h4>
  <p>Pilihan post-hoc modern untuk kondisi non-ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Tukey HSD (8A) dan peringatan Multiple Comparisons (Bab 2E).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai koreksi Bonferroni kaku untuk 15 pasangan sehingga daya deteksi hancur dan melewatkan efek nyata.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Konsep Two-Way ANOVA: Main Effect dan Interaction Effect</h3></summary>

  <p><strong>Brief:</strong> Konsep Two-Way ANOVA: Main Effect dan Interaction Effect — Memahami cara menganalisis dua faktor kategorikal sekaligus serta mengapa efek interaksi harus selalu diperiksa lebih dulu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Memahami cara menganalisis dua faktor kategorikal sekaligus serta mengapa efek interaksi harus selalu diperiksa lebih dulu.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor A, Faktor B, interaksi A x B, plot interaksi (garis sejajar vs berpotongan), dan bahaya menafsirkan main effect mentah saat interaksi kuat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model konseptual: Y = grand_mean + efek_A + efek_B + interaksi_AxB + error.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah aplikasi menemukan tombol hijau unggul pada pengguna desktop tetapi justru kalah pada pengguna ponsel (garis plot interaksi bersilangan jelas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membaca efek utama saja (&#x27;warna hijau rata-rata netral&#x27;) akan menyembunyikan peluang optimasi terpisah per perangkat. Latihan: baca 3 sketsa plot interaksi (sejajar, menyempit, bersilangan).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual ANOVA dua arah sesuai NIST; pemodelan linear umum penuh dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas One-Way ANOVA (Bab 7) ke desain faktorial sederhana.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan rata-rata efek utama tanpa memisahkan efek sederhana (simple effects) ketika interaksi signifikan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Desain Seimbang vs Tak Seimbang pada ANOVA Faktorial</h3></summary>

  <p><strong>Brief:</strong> Desain Seimbang vs Tak Seimbang pada ANOVA Faktorial — Mengenali mengapa jumlah observasi berbeda per sel mengubah perhitungan Sum of Squares (Tipe I, II, III).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Mengenali mengapa jumlah observasi berbeda per sel mengubah perhitungan Sum of Squares (Tipe I, II, III).</p>

  <h4>Poin bahasan</h4>
  <p>Sifat ortogonal pada desain seimbang (semua sel `n` sama), perbedaan praktis SS Type I (sekuensial) vs Type II/III, dan pentingnya mengecek ukuran tiap sel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain tak seimbang, urutan penulisan variabel memengaruhi hasil SS Type I secara signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tampilkan tabel ukuran sel `n` pada setiap kombinasi Faktor A x B sebelum menjalankan ANOVA dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data observasi dunia nyata hampir selalu memiliki ukuran sel timpang sehingga pemilihan SS Type II atau III wajib didokumentasikan jelas. Latihan: cek keseimbangan dari tabel 2x3 contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesadaran praktis bagi pengguna perangkat lunak statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari perbedaan angka tersembunyi antar pustaka R/Python/SPSS.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `anova_lm` default (Type I) pada data tak seimbang tanpa menyadari hasil F bergantung pada urutan kolom rumus.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar Singkat Repeated Measures ANOVA</h3></summary>

  <p><strong>Brief:</strong> Pengantar Singkat Repeated Measures ANOVA — Mengenali kapan pengukuran berulang &gt;= 3 waktu pada subjek yang sama memerlukan model khusus guna memperhitungkan korelasi dalam-subjek.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Mengenali kapan pengukuran berulang &gt;= 3 waktu pada subjek yang sama memerlukan model khusus guna memperhitungkan korelasi dalam-subjek.</p>

  <h4>Poin bahasan</h4>
  <p>Perluasan paired t-test ke &gt;= 3 titik waktu, konsep sphericity (Mauchly), koreksi Greenhouse-Geisser, dan alternatif non-parametrik Friedman test.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh desain: skor kepuasan pelanggan diukur di Bulan 1, Bulan 3, dan Bulan 6 pada kohort pengguna yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mengabaikan ketergantungan antar-waktu dengan menjalankan One-Way ANOVA biasa melanggar asumsi independensi dan membiaskan p-value.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Studi pelatihan mengukur performa di awal, akhir kursus, dan tindak lanjut 3 bulan kemudian. Latihan: pilih uji tepat untuk 3 skenario pengukuran berulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; model mixed-effects lanjutan berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab keluarga ANOVA sebelum beralih ke data kategorikal di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan 3 pengukuran dari satu pasien yang sama sebagai 3 pasien berbeda dalam One-Way ANOVA biasa.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Uji Chi-Square dan Analisis Tabel Kontingensi</h2></summary>

<p><strong>Catatan:</strong> Menguji hubungan maupun kesesuaian distribusi untuk data kategorikal menggunakan uji Chi-Square, Fisher&#x27;s Exact, dan ukuran efek Cramer&#x27;s V.</p>

  <details>
  <summary><h3>A. Chi-Square Goodness-of-Fit Test</h3></summary>

  <p><strong>Brief:</strong> Chi-Square Goodness-of-Fit Test — Menguji apakah frekuensi kategori sampel sesuai dengan proporsi teoretis atau distribusi historis yang diharapkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Menguji apakah frekuensi kategori sampel sesuai dengan proporsi teoretis atau distribusi historis yang diharapkan.</p>

  <h4>Poin bahasan</h4>
  <p>Hipotesis kesesuaian proporsi, perhitungan frekuensi harapan `E_i = n * p_i`, rumus `sum((O_i - E_i)^2 / E_i)`, dan derajat bebas `k - 1`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>chi^2 = sum((O_i - E_i)^2 / E_i); df = k - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengujian keadilan dadu (n=120, E_i=20 tiap sisi) atau verifikasi rasio trafik A/B test benar-benar 50:50 (Sample Ratio Mismatch / SRM!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A/B testing, uji goodness-of-fit menangkap bug routing apabila trafik yang seharusnya 50:50 justru tercatat 52:48 pada 20.000 pengguna. Latihan: hitung chi^2 SRM untuk contoh A/B test.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji kesesuaian satu variabel kategorikal.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci utama pemeriksaan validitas eksperimen pada Bab 15B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka *persentase* langsung ke rumus chi-square alih-alih angka *frekuensi hitung* (count) mentah.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Chi-Square Test of Independence pada Tabel R x C</h3></summary>

  <p><strong>Brief:</strong> Chi-Square Test of Independence pada Tabel R x C — Menguji apakah terdapat asosiasi signifikan antara dua variabel kategorikal dalam tabel kontingensi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Menguji apakah terdapat asosiasi signifikan antara dua variabel kategorikal dalam tabel kontingensi.</p>

  <h4>Poin bahasan</h4>
  <p>Hipotesis independensi, frekuensi harapan `E_{ij} = (total_baris_i * total_kolom_j) / N`, derajat bebas `(R-1)*(C-1)`, dan koreksi kontinuitas Yates untuk 2x2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dof = (R - 1) * (C - 1); di SciPy: `chi2_contingency(observed)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel 2x2 konversi (A vs B x Beli vs Tidak Beli) memiliki df = 1. Bila chi^2 signifikan (p &lt; 0,05), terdapat perbedaan proporsi konversi antar kedua varian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim retensi menguji apakah tingkat churn berbeda signifikan antar 4 jenis paket langganan dalam satu uji terpadu. Latihan: hitung frekuensi harapan satu sel pada tabel 2x3.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu langsung pada dokumentasi `scipy.stats.chi2_contingency`.</p>

  <h4>Keterkaitan</h4>
  <p>Tindak lanjut inferensial dari crosstab deskriptif Buku 18 Bab 11E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan independensi pengamatan (misal satu pengguna dihitung 5 kali pada tabel klik tanpa deduplikasi).</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Syarat Frekuensi Harapan &gt;= 5 dan Fisher&#x27;s Exact Test</h3></summary>

  <p><strong>Brief:</strong> Syarat Frekuensi Harapan &gt;= 5 dan Fisher&#x27;s Exact Test — Menangani tabel berukuran kecil atau kejadian langka di mana aproksimasi distribusi chi-square tidak lagi valid.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Menangani tabel berukuran kecil atau kejadian langka di mana aproksimasi distribusi chi-square tidak lagi valid.</p>

  <h4>Poin bahasan</h4>
  <p>Pedoman seluruh frekuensi harapan `E_{ij} &gt;= 5`, risiko aproksimasi buruk saat sel bernilai 0–3, serta penggunaan Fisher&#x27;s Exact Test (tabel 2x2) atau uji permutasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada sel dengan E_{ij} &lt; 5 pada tabel 2x2, gunakan `scipy.stats.fisher_exact(table)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji efek samping obat langka dengan hanya 1 vs 4 kejadian pada sampel kecil wajib memakai Fisher&#x27;s Exact alih-alih chi-square klasik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggabungan kategori langka yang masuk akal secara domain juga membantu memenuhi syarat pada tabel besar. Latihan: periksa apakah 3 contoh tabel memenuhi syarat chi-square.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan keabsahan uji kategorikal sesuai catatan resmi SciPy.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan metodologis subbab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mempercayai p-value chi-square pada tabel 2x2 dengan sel berisi frekuensi 0 atau 1.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Effect Size Kategorikal: Odds Ratio, Relative Risk, dan Cramer&#x27;s V</h3></summary>

  <p><strong>Brief:</strong> Effect Size Kategorikal: Odds Ratio, Relative Risk, dan Cramer&#x27;s V — Mengukur kekuatan asosiasi secara bermakna agar p-value kecil pada tabel besar tidak disalahartikan sebagai efek kuat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Mengukur kekuatan asosiasi secara bermakna agar p-value kecil pada tabel besar tidak disalahartikan sebagai efek kuat.</p>

  <h4>Poin bahasan</h4>
  <p>Relative Risk (RR), Odds Ratio (OR) pada tabel 2x2, serta Cramer&#x27;s V (`sqrt(chi^2 / (N * min(R-1, C-1)))`) pada tabel R x C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cramer&#x27;s V berkisar [0, 1]; untuk df_min=1: 0,1 kecil, 0,3 sedang, 0,5 besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada N = 50.000 pengguna, uji chi-square sering menghasilkan p &lt; 0,0001 walaupun Cramer&#x27;s V hanya 0,02 (asosiasi nyaris nihil secara praktis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Relative Risk sangat mudah dibaca tim bisnis (&#x27;risiko churn 1,8x lebih tinggi pada pengguna yang tidak menyelesaikan onboarding&#x27;). Latihan: hitung RR dan Cramer&#x27;s V dari tabel 2x2.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran efek tabel kontingensi sebelum masuk ke pemodelan regresi logistik (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Konsisten dengan kewajiban pelaporan effect size Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan Odds Ratio sebesar 2,0 sebagai &#x27;kemungkinan 2 kali lipat&#x27; pada kejadian yang umum (&gt; 10%).</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Residual Terstandardisasi untuk Membaca Sel Penyumbang Utama</h3></summary>

  <p><strong>Brief:</strong> Residual Terstandardisasi untuk Membaca Sel Penyumbang Utama — Menemukan kategori spesifik mana yang paling bertanggung jawab mendorong hasil uji chi-square menjadi signifikan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Menemukan kategori spesifik mana yang paling bertanggung jawab mendorong hasil uji chi-square menjadi signifikan.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus residual Pearson `(O - E) / sqrt(E)`, penafsiran tanda positif/negatif, dan identifikasi nilai `|residual| &gt; 2` (atau ambang konservatif disesuaikan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Residual &gt; +2 berarti observasi jauh lebih sering dari harapan; &lt; -2 berarti jauh lebih jarang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tabel 3x4 jenis keluhan x wilayah, residual +4,1 di sel (Kerusakan Kemasan, Luar Pulau) langsung menunjuk fokus perbaikan operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menganalisis residual menghindarkan tim dari kesimpulan kabur &#x27;ada asosiasi di suatu tempat dalam tabel&#x27;. Latihan: identifikasi sel pendorong utama dari tabel residual contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup analisis tabel kontingensi sebelum masuk ke korelasi (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Setara dengan peran post-hoc setelah uji omnibus ANOVA (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kalimat &#x27;terdapat hubungan signifikan antar variabel&#x27; tanpa menyebutkan kategori mana yang berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Korelasi Pearson dan Spearman secara Inferensial</h2></summary>

<p><strong>Catatan:</strong> Menguji apakah hubungan linear maupun monoton yang tampak pada sampel benar-benar signifikan secara statistik dan bukan kebetulan acak.</p>

  <details>
  <summary><h3>A. Uji Signifikansi Korelasi Pearson (r)</h3></summary>

  <p><strong>Brief:</strong> Uji Signifikansi Korelasi Pearson (r) — Menguji hipotesis nol tidak adanya hubungan linear populasi (H0: rho = 0) beserta interval kepercayaan Fisher.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Menguji hipotesis nol tidak adanya hubungan linear populasi (H0: rho = 0) beserta interval kepercayaan Fisher.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi statistik `t = r * sqrt((n-2)/(1-r^2))`, `df = n - 2`, penggunaan `scipy.stats.pearsonr`, dan interval kepercayaan `res.confidence_interval()`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t = r * sqrt((n - 2) / (1 - r^2)); df = n - 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada n=25 dan r=0,42: df=23, t = 0,42 * sqrt(23 / 0,8236) = 0,42 * 5,284 = 2,22 (p≈0,036 dua sisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan `pearsonr(x, y)`, SciPy sekaligus menghitung p-value eksak berbasis distribusi beta dan CI transformasi Fisher. Latihan: hitung statistik t dan df untuk n=18, r=-0,55.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu langsung pada dokumentasi resmi `scipy.stats.pearsonr`.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ukuran deskriptif korelasi Buku 18 Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap r = 0,12 dengan p = 0,001 pada sampel n=1.000 sebagai &#x27;korelasi kuat&#x27; padahal R^2 hanya 1,4%.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html">SciPy pearsonr Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Asumsi Pearson dan Bahaya Hubungan Non-Linear</h3></summary>

  <p><strong>Brief:</strong> Syarat Asumsi Pearson dan Bahaya Hubungan Non-Linear — Memeriksa kelayakan uji korelasi linear melalui scatter plot, normalitas bivariat, serta ketiadaan outlier ekstrem.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Memeriksa kelayakan uji korelasi linear melalui scatter plot, normalitas bivariat, serta ketiadaan outlier ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan pola lengkung (kuadratik/abs(x)), efek outlier titik pengungkit, dan sifat homoskedastisitas sebaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh SciPy: pada Y = |X| dengan X ~ N(0,1), `pearsonr` bernilai ~0 meski Y sepenuhnya ditentukan oleh X!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tampilkan scatter plot terlebih dahulu sebelum menguji Pearson agar tidak tertipu korelasi nol palsu pada pola lengkung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu titik data yang jauh terpisah di pojok kanan atas dapat membalik tanda korelasi dari negatif menjadi positif signifikan. Latihan: identifikasi 3 kasus di mana Pearson gagal menangkap pola nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi kelayakan inferensi korelasi linear.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan interpretasi sebelum masuk ke Spearman (10C).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya angka r dan p-value korelasi tanpa memvisualisasikan scatter plot.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html">SciPy pearsonr Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Uji Signifikansi Korelasi Peringkat Spearman (rho)</h3></summary>

  <p><strong>Brief:</strong> Uji Signifikansi Korelasi Peringkat Spearman (rho) — Menguji hubungan monoton pada data ordinal, sangat miring, atau memiliki outlier kuat menggunakan `scipy.stats.spearmanr`.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Menguji hubungan monoton pada data ordinal, sangat miring, atau memiliki outlier kuat menggunakan `scipy.stats.spearmanr`.</p>

  <h4>Poin bahasan</h4>
  <p>Uji dua sisi dan satu sisi, aproksimasi distribusi t untuk sampel besar, uji permutasi eksak untuk sampel kecil, dan penanganan nilai kembar (ties).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan `stats.spearmanr(x, y, alternative=&#x27;two-sided&#x27;)` untuk menguji apakah asosiasi monoton berbeda dari nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sampel kecil (n &lt; 15), aktifkan metode permutasi guna memperoleh p-value eksak tanpa bergantung pada aproksimasi asimtotik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hubungan antara peringkat kualitas layanan (1–5) dan skor kepuasan nasabah diuji tepat dengan Spearman alih-alih Pearson. Latihan: pilih Pearson vs Spearman untuk 4 kasus riset.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu langsung pada dokumentasi resmi `scipy.stats.spearmanr`.</p>

  <h4>Keterkaitan</h4>
  <p>Pendamping inferensial dari Buku 18 Bab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Spearman kebal terhadap semua bentuk hubungan non-linear (pola U tetap menghasilkan rho mendekati nol).</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html">SciPy spearmanr Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Interpretasi R^2 (Koefisien Determinasi Sederhana) dan Batas Kausalitas</h3></summary>

  <p><strong>Brief:</strong> Interpretasi R^2 (Koefisien Determinasi Sederhana) dan Batas Kausalitas — Mengubah korelasi `r` menjadi proporsi variasi bersama dan mengingatkan batas klaim sebab-akibat pada data observasional.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Mengubah korelasi `r` menjadi proporsi variasi bersama dan mengingatkan batas klaim sebab-akibat pada data observasional.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus `R^2 = r^2`, perbedaan korelasi vs kausalitas, variabel perancu (confounder), serta korelasi semu (spurious correlation).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika r = 0,50, maka R^2 = 0,25 (hanya 25% variasi dijelaskan bersama; 75% sisanya oleh faktor lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Korelasi tinggi antara penjualan es krim dan kasus tenggelam disebabkan oleh variabel perancu musim panas, bukan sebab-akibat langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengungkapan R^2 membantu mencegah penafsiran berlebihan atas korelasi lemah yang signifikan karena ukuran sampel besar. Latihan: hitung R^2 untuk r = 0,1, 0,3, 0,5, 0,7.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi koefisien determinasi dua variabel; pemodelan garis regresi lengkap dibahas pada Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 19 ke Buku 20 (Regresi Linear).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan korelasi signifikan otomatis membuktikan X menyebabkan Y tanpa desain eksperimen acak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html">SciPy pearsonr Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Koreksi Multiple Testing pada Matriks Korelasi</h3></summary>

  <p><strong>Brief:</strong> Koreksi Multiple Testing pada Matriks Korelasi — Menghindari jebakan positif palsu saat menghitung p-value untuk seluruh pasangan kolom sekaligus dalam satu heatmap.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Menghindari jebakan positif palsu saat menghitung p-value untuk seluruh pasangan kolom sekaligus dalam satu heatmap.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah pasangan unik `m = k*(k-1)/2`, inflasi FWER, dan penerapan koreksi Holm atau Benjamini-Hochberg (FDR).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks 10 variabel terdapat m = 10*9/2 = 45 uji korelasi simultan; peluang &gt;= 1 alarm palsu = 90,1% jika tidak dikoreksi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan FDR Benjamini-Hochberg untuk eksplorasi puluhan variabel secara terukur sebelum menguji ulang kandidat kuat di dataset independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menandai hanya pasangan yang lolos koreksi FDR membersihkan 8 dari 12 bintang &#x27;*&#x27; semu pada tabel korelasi penelitian. Latihan: hitung jumlah pasangan m untuk k = 6 dan k = 15 variabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 2E pada analisis korelasi multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab uji korelasi sebelum masuk ke uji proporsi dan non-parametrik lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari sel paling merah di matriks 20x20 lalu menjadikannya hipotesis utama tanpa koreksi error ganda.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html">SciPy pearsonr Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Uji Perbedaan Dua Proporsi dan Rasio Laju</h2></summary>

<p><strong>Catatan:</strong> Menguji perbedaan persentase konversi, klik, atau keberhasilan antara dua kelompok independen secara tepat.</p>

  <details>
  <summary><h3>A. Two-Proportion z-Test dengan Pooled Proportion</h3></summary>

  <p><strong>Brief:</strong> Two-Proportion z-Test dengan Pooled Proportion — Menghitung statistik z dan p-value untuk menguji H0: p_1 = p_2 pada eksperimen konversi dua kelompok besar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Menghitung statistik z dan p-value untuk menguji H0: p_1 = p_2 pada eksperimen konversi dua kelompok besar.</p>

  <h4>Poin bahasan</h4>
  <p>Proporsi gabungan `p_pool = (x1 + x2)/(n1 + n2)`, SE gabungan di bawah H0, syarat minimal sukses/gagal &gt;= 10 pada kedua grup, dan kesetaraannya dengan chi-square 2x2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (p1 - p2) / sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Grup A: 120/1.000 (12,0%), Grup B: 155/1.000 (15,5%). p_pool=275/2.000=0,1375, SE=0,0154, z = -0,035/0,0154 = -2,27 (p≈0,023 dua sisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa `z^2` pada uji dua proporsi dua sisi persis sama dengan nilai statistik chi-square 2x2 tanpa koreksi Yates. Latihan: hitung z-stat dan p-value untuk satu contoh A/B test.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan dua proporsi independen.</p>

  <h4>Keterkaitan</h4>
  <p>Tulang punggung analitik A/B test konversi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai proporsi terpisah di dalam rumus SE saat menghitung statistik uji (yang seharusnya memakai `p_pool`).</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Confidence Interval untuk Selisih Dua Proporsi (Unpooled SE)</h3></summary>

  <p><strong>Brief:</strong> Confidence Interval untuk Selisih Dua Proporsi (Unpooled SE) — Menghitung rentang ketidakpastian selisih konversi `p1 - p2` secara presisi tanpa memaksakan asumsi p1 = p2.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Menghitung rentang ketidakpastian selisih konversi `p1 - p2` secara presisi tanpa memaksakan asumsi p1 = p2.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus unpooled SE untuk CI: `sqrt(p1(1-p1)/n1 + p2(1-p2)/n2)`, perbandingan lift absolut vs relatif, dan interpretasi bisnis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CI 95% = `(p1 - p2) ± z_{0,025} * sqrt(p1(1-p1)/n1 + p2(1-p2)/n2)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada contoh subbab 11A, selisih B - A = +3,5 poin persen dengan unpooled SE = 0,0154 -&gt; CI 95% = [+0,48%; +6,52%].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyampaikan selisih dalam rentang (+0,5 hingga +6,5 poin persen) membantu tim bisnis memprediksi skenario pendapatan konservatif maupun optimistis. Latihan: hitung CI 95% selisih dua proporsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi interval selisih dua proporsi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji hipotesis subbab 11A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan &#x27;+3,5 poin persen&#x27; dari &#x27;kenaikan relatif +29,2%&#x27; saat melapor ke manajemen.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Relative Lift vs Absolute Difference dan Risiko Rasio</h3></summary>

  <p><strong>Brief:</strong> Relative Lift vs Absolute Difference dan Risiko Rasio — Menghitung peningkatan relatif secara akurat dan mengetahui kapan perbedaan kecil terlihat spektakuler akibat basis rendah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Menghitung peningkatan relatif secara akurat dan mengetahui kapan perbedaan kecil terlihat spektakuler akibat basis rendah.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus `lift_rel = (p_B - p_A) / p_A`, ketidakpastian rasio proporsi, dan contoh perbandingan CTR 0,1% vs 0,2%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Absolute diff = p_B - p_A; Relative lift = (p_B - p_A) / p_A * 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>CTR naik dari 0,1% ke 0,2% tampak &#x27;naik +100%&#x27; secara relatif, padahal hanya menambah 1 klik tambahan dari setiap 1.000 tayangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan eksperimen modern selalu menampilkan kedua angka (absolut dan relatif) beserta total volume transaksi. Latihan: hitung lift absolut dan relatif untuk 3 skenario konversi.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan eksperimen produk digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kewaspadaan base rate pada inferensi proporsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumumkan &#x27;konversi naik dua kali lipat&#x27; tanpa menyebut angka awal (base rate) yang sangat kecil.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Uji McNemar untuk Data Kategorikal Berpasangan</h3></summary>

  <p><strong>Brief:</strong> Uji McNemar untuk Data Kategorikal Berpasangan — Menguji perubahan proporsi biner (Ya/Tidak) pada subjek yang sama sebelum dan sesudah intervensi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Menguji perubahan proporsi biner (Ya/Tidak) pada subjek yang sama sebelum dan sesudah intervensi.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel kontingensi berpasangan 2x2 (fokus pada sel diskordan `b` dan `c`), statistik `chi^2 = (|b-c|-1)^2 / (b+c)`, dan kegunaan saat membandingkan dua model klasifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya pasangan yang berubah (Ya-&gt;Tidak atau Tidak-&gt;Ya) yang memberi informasi perbedaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua model ML dievaluasi pada 1.000 data uji yang sama: Model A benar &amp; B salah (b=45), A salah &amp; B benar (c=22); McNemar menguji apakah 45 vs 22 berbeda signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji McNemar adalah pasangan kategorikal dari paired t-test (Bab 6). Latihan: hitung statistik McNemar untuk tabel 2x2 berpasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji khusus data biner berpasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan memakai uji proporsi independen pada subjek yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan jumlah prediksi benar kedua model ke uji chi-square independen biasa padahal data uji yang dipakai identik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Uji Dua Proporsi untuk Kejadian Sangat Langka (Exact)</h3></summary>

  <p><strong>Brief:</strong> Uji Dua Proporsi untuk Kejadian Sangat Langka (Exact) — Menangani eksperimen tingkat kecacatan atau konversi ekstrem rendah di mana aproksimasi normal Z tidak layak dipakai.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Menangani eksperimen tingkat kecacatan atau konversi ekstrem rendah di mana aproksimasi normal Z tidak layak dipakai.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria gagal syarat normal (`n*p &lt; 10`), penerapan Fisher&#x27;s Exact Test untuk 2x2, dan peringatan dibutuhkannya sampel masif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rasio 0,2% (2 per 1.000), jumlah sampel minimal agar `n*p &gt;= 10` sudah mencapai n = 5.000 per kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `scipy.stats.fisher_exact` ketika satu atau lebih sel tabel 2x2 bernilai &lt; 5 kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji perbedaan tingkat error checkout 0,1% vs 0,05% memerlukan ratusan ribu sesi agar memiliki daya deteksi memadai. Latihan: cek kecukupan syarat normal untuk 3 skenario langka.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelengkap keamanan uji proporsi langka.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9C ke uji konversi produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kalkulator A/B test normal biasa untuk metrik kejadian sangat jarang dengan total hanya belasan konversi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>F. Pengantar Uji Rasio Laju Kejadian (Rate Ratio / Poisson)</h3></summary>

  <p><strong>Brief:</strong> Pengantar Uji Rasio Laju Kejadian (Rate Ratio / Poisson) — Membandingkan frekuensi kejadian per satuan waktu atau paparan (misal error per 1.000 jam atau kecelakaan per 100.000 km).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11F: Membandingkan frekuensi kejadian per satuan waktu atau paparan (misal error per 1.000 jam atau kecelakaan per 100.000 km).</p>

  <h4>Poin bahasan</h4>
  <p>Konsep laju kejadian `lambda = k / T`, perbedaan paparan waktu antar kelompok, serta pengecekan asumsi independensi antar kejadian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rate ratio = (k_1 / T_1) / (k_2 / T_2); log-normal CI hampiran untuk sampel besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Layanan A mencatat 18 gangguan dalam 1.200 jam (15/1.000 jam) dibanding Layanan B dengan 30 gangguan dalam 3.000 jam (10/1.000 jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan jumlah mentah keluhan tanpa membagi lama waktu paparan akan selalu menyudutkan produk yang memiliki basis pengguna lebih besar. Latihan: hitung rate ratio untuk 2 contoh operasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; regresi Poisson lengkap dibahas di buku pemodelan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab proporsi menuju perencanaan Power Analysis pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung jumlah kejadian absolut antara dua sistem dengan durasi pemantauan berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Power Analysis dan Perhitungan Ukuran Sampel</h2></summary>

<p><strong>Catatan:</strong> Merancang eksperimen yang tepat sasaran sebelum data dikumpulkan agar tidak membuang waktu maupun gagal mendeteksi efek yang benar-benar ada.</p>

  <details>
  <summary><h3>A. Empat Parameter Power Analysis yang Saling Terkait</h3></summary>

  <p><strong>Brief:</strong> Empat Parameter Power Analysis yang Saling Terkait — Memahami keseimbangan antara ukuran sampel (n), effect size (d/MDE), alpha, dan power (1 - beta).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Memahami keseimbangan antara ukuran sampel (n), effect size (d/MDE), alpha, dan power (1 - beta).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan &#x27;ketahui 3 untuk menghitung parameter ke-4&#x27;, standar industri (alpha=0,05, power=0,80), dan mengapa power &lt; 0,50 berisiko tinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan MDE setengahnya menuntut ukuran sampel sekitar **4 kali lipat** lebih besar!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `statsmodels.stats.power.TTestIndPower().solve_power(effect_size=0.5, alpha=0.05, power=0.8)` untuk memperoleh `n ≈ 64` per kelompok (total 128).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung sampel di muka menghindari eksperimen sia-sia yang terlalu kecil sehingga berakhir &#x27;tidak meyakinkan&#x27; (underpowered). Latihan: sebutkan dampak menaikkan power dari 80% ke 90% terhadap `n`.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu langsung pada dokumentasi resmi `statsmodels.stats.power.TTestIndPower`.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Tipe I/II (Bab 2C) dengan perencanaan eksperimen nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan eksperimen tanpa menghitung ukuran sampel terlebih dahulu lalu kecewa karena hasil selalu p &gt; 0,05.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Ukuran Sampel untuk Two-Sample t-Test di Python</h3></summary>

  <p><strong>Brief:</strong> Menghitung Ukuran Sampel untuk Two-Sample t-Test di Python — Menggunakan `TTestIndPower` untuk skenario rasio ukuran kelompok seimbang (1:1) maupun tidak seimbang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Menggunakan `TTestIndPower` untuk skenario rasio ukuran kelompok seimbang (1:1) maupun tidak seimbang.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter `effect_size`, `nobs1`, `alpha`, `power`, `ratio`, `alternative`; interpretasi kurva plot power vs n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total sampel = `nobs1 + ratio * nobs1`; pembagian 50:50 (`ratio=1,0`) selalu meminimalkan total sampel yang dibutuhkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendeteksi efek kecil `d = 0,2` (alpha=0,05, power=0,80, dua sisi), dibutuhkan ~394 sampel per kelompok (total 788).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva power visual (`plot_power`) membantu tim pimpinan melihat langsung biaya waktu tambahan jika menargetkan deteksi efek lebih kecil. Latihan: bandingkan n untuk d = 0,2, 0,5, dan 0,8.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi praktis `statsmodels` untuk perencanaan t-test independen.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam desain riset dan eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rasio 90:10 untuk menekan risiko rilis tanpa menyadari bahwa ukuran total sampel harus melonjak jauh lebih besar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Ukuran Sampel untuk Eksperimen Proporsi (A/B Test)</h3></summary>

  <p><strong>Brief:</strong> Menghitung Ukuran Sampel untuk Eksperimen Proporsi (A/B Test) — Menentukan jumlah pengunjung per varian berdasarkan konversi dasar (baseline) dan Minimum Detectable Effect (MDE).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Menentukan jumlah pengunjung per varian berdasarkan konversi dasar (baseline) dan Minimum Detectable Effect (MDE).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus hampiran `n ≈ 16 * p*(1-p) / MDE^2` (untuk alpha=0,05 dua sisi &amp; power=0,80), serta estimasi durasi eksperimen berbasis trafik harian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi hari = `ceil(Total_Sampel / Trafik_Harian_Eligible)` (lalu bulatkan ke kelipatan minggu penuh, minimal 1–2 minggu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan baseline p=0,10 dan MDE absolut 0,02 (naik ke 0,12): n ≈ 16 * 0,10 * 0,90 / 0,02^2 = 3.600 per varian (total 7.200 pengunjung).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika trafik harian adalah 1.000 pengguna, eksperimen butuh minimal 8 hari lalu dijalankan genap 14 hari agar mencakup dua siklus hari kerja dan akhir pekan penuh. Latihan: hitung n dan durasi untuk baseline 5%, MDE 1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Perencanaan praktis ukuran sampel uji konversi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat utama sebelum meluncurkan A/B testing di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan eksperimen setelah 2 hari hanya karena jumlah konversi sudah terlihat &#x27;menjanjikan&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya Observed (Post-Hoc) Power</h3></summary>

  <p><strong>Brief:</strong> Bahaya Observed (Post-Hoc) Power — Memahami mengapa menghitung ulang power memakai nilai efek hasil sampel setelah uji selesai bersifat sirkular dan menyesatkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Memahami mengapa menghitung ulang power memakai nilai efek hasil sampel setelah uji selesai bersifat sirkular dan menyesatkan.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan matematis 1-ke-1 antara observed power dan p-value, alasan p tinggi selalu menghasilkan observed power rendah, dan cara benar menafsirkan uji tak signifikan melalui CI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Observed power hanyalah transformasi ulang dari p-value dan tidak memberi informasi tambahan baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah uji selesai dan gagal menolak H0, laporkan batas atas/bawah CI 95% untuk menunjukkan efek sebesar apa yang sudah dapat dikesampingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Reviewer jurnal modern secara tegas menolak pelaporan post-hoc power sebagai pembelaan atas hasil negatif. Latihan: jelaskan mengapa CI 95% lebih jujur daripada observed power.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan metodologis penting pasca eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan perencanaan prospektif vs evaluasi retrospektif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung &#x27;power setelah data masuk&#x27; lalu mengklaim hasil p = 0,12 membuktikan tidak ada efek.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Meningkatkan Daya Uji Tanpa Memperbesar Sampel</h3></summary>

  <p><strong>Brief:</strong> Strategi Meningkatkan Daya Uji Tanpa Memperbesar Sampel — Mengenali teknik desain yang meningkatkan power statistik ketika ukuran sampel dibatasi oleh biaya atau trafik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Mengenali teknik desain yang meningkatkan power statistik ketika ukuran sampel dibatasi oleh biaya atau trafik.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan desain berpasangan (Bab 6), pengurangan noise pengukuran, penargetan segmen relevan (bukan seluruh trafik), dan pengurangan jumlah varian simultan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Meningkatkan presisi pengukuran (memperkecil SD derau) meningkatkan effect size `d = selisih / SD` dan menurunkan kebutuhan sampel secara kuadratik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Membatasi A/B test fitur checkout hanya pada pengguna yang *sampai di halaman checkout* menghilangkan derau 70% pengunjung yang tidak pernah masuk keranjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu perbaikan filter populasi sasaran dapat memangkas durasi eksperimen dari 6 minggu menjadi 2 minggu tanpa mengorbankan power. Latihan: sebutkan 3 cara menaikkan daya deteksi uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok perencanaan sampel sebelum masuk ke implementasi Python Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan desain eksperimen dan statistika.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengencerkan hasil eksperimen dengan memasukkan seluruh trafik yang tidak mungkin terpengaruh perubahan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Implementasi Lengkap dengan Python (SciPy &amp; statsmodels)</h2></summary>

<p><strong>Catatan:</strong> Menjalankan seluruh rangkaian uji-t, ANOVA, chi-square, korelasi, dan power analysis secara rapi dan terverifikasi di Python.</p>

  <details>
  <summary><h3>A. Uji-t Lengkap dan Pelaporan Otomatis di SciPy</h3></summary>

  <p><strong>Brief:</strong> Uji-t Lengkap dan Pelaporan Otomatis di SciPy — Memanggil `ttest_1samp`, `ttest_ind(..., equal_var=False)`, dan `ttest_rel` sekaligus mengekstrak statistik t, p-value, derajat bebas, dan CI.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Memanggil `ttest_1samp`, `ttest_ind(..., equal_var=False)`, dan `ttest_rel` sekaligus mengekstrak statistik t, p-value, derajat bebas, dan CI.</p>

  <h4>Poin bahasan</h4>
  <p>Atribut objek `TtestResult` (`statistic`, `pvalue`, `df`, `confidence_interval()`), opsi `nan_policy=&#x27;omit&#x27;`, dan parameter `alternative`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: `res = stats.ttest_ind(a, b, equal_var=False, nan_policy=&#x27;omit&#x27;); ci = res.confidence_interval(0.95)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Membungkus fungsi uji dalam satu helper Python memastikan Cohen&#x27;s d, CI, dan `n` tiap kelompok selalu tercetak bersama p-value.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skrip seragam mencegah kesalahan lupa menyetel `equal_var=False` saat tim menganalisis eksperimen harian. Latihan: tulis helper `report_welch(a, b)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada API resmi SciPy v1.18.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi langsung Bab 4–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan nilai `NaN` sehingga fungsi default `nan_policy=&#x27;propagate&#x27;` mengembalikan hasil `nan`.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menjalankan One-Way ANOVA, Welch ANOVA, dan Tukey HSD</h3></summary>

  <p><strong>Brief:</strong> Menjalankan One-Way ANOVA, Welch ANOVA, dan Tukey HSD — Mengotomasi pengujian multi-kelompok mulai dari pemeriksaan varians, uji omnibus `f_oneway`, hingga uji lanjutan post-hoc.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Mengotomasi pengujian multi-kelompok mulai dari pemeriksaan varians, uji omnibus `f_oneway`, hingga uji lanjutan post-hoc.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi `stats.f_oneway(..., equal_var=False)`, `stats.kruskal(...)`, dan `stats.tukey_hsd(...)` di SciPy modern.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: `res = stats.f_oneway(g1, g2, g3, equal_var=False)` diikuti `stats.tukey_hsd(g1, g2, g3)` bila homogen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan keluaran ANOVA klasik dengan visualisasi boxplot berdampingan untuk langsung memeriksa pola outlier dan varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung eta-squared dari `groupby` memudahkan pelaporan langsung dalam notebook analisis. Latihan: jalankan alur lengkap untuk 3 kelompok data contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi langsung Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup otomatisasi perbandingan rata-rata multi-kelompok.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `tukey_hsd` dengan mengasumsikan varians homogen ketika satu kelompok memiliki SD jauh lebih besar.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Uji Chi-Square, Fisher&#x27;s Exact, dan Residual Tabel di Python</h3></summary>

  <p><strong>Brief:</strong> Uji Chi-Square, Fisher&#x27;s Exact, dan Residual Tabel di Python — Memeriksa frekuensi harapan minimal, menghitung statistik chi-square, serta mencetak tabel residual untuk menafsirkan kategori dominan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Memeriksa frekuensi harapan minimal, menghitung statistik chi-square, serta mencetak tabel residual untuk menafsirkan kategori dominan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemakaian `res = stats.chi2_contingency(obs)`, inspeksi `res.expected_freq`, `res.dof`, dan fallback `stats.fisher_exact(obs)` bila 2x2 dengan sel &lt; 5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek cepat otomatis: `if (res.expected_freq &lt; 5).any(): peringatkan atau gunakan Fisher Exact`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung residual Pearson langsung dengan NumPy: `residuals = (obs - res.expected_freq) / np.sqrt(res.expected_freq)`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi pemeriksa otomatis melindungi tim dari melaporkan p-value chi-square yang tidak sah pada segmen kecil. Latihan: tulis skrip verifikasi dan residual untuk tabel 2x3.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi langsung Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Siap dipakai pada pemeriksaan SRM A/B test Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memanggil `res.expected_freq` sebelum mempercayai hasil p-value tabel kontingensi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Uji Korelasi dan Metode Resampling/Permutasi</h3></summary>

  <p><strong>Brief:</strong> Uji Korelasi dan Metode Resampling/Permutasi — Memanfaatkan parameter `method=stats.PermutationMethod()` pada `pearsonr`, `spearmanr`, dan `ttest_ind` untuk sampel kecil atau non-normal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Memanfaatkan parameter `method=stats.PermutationMethod()` pada `pearsonr`, `spearmanr`, dan `ttest_ind` untuk sampel kecil atau non-normal.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan `scipy.stats.pearsonr` dan `spearmanr`, parameter `random_state` agar hasil dapat diulang, dan bootstrap CI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: `rng = np.random.default_rng(42); res = stats.pearsonr(x, y, method=stats.PermutationMethod(n_resamples=9999, random_state=rng))`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kunci seed acak (`default_rng(42)`) agar rekan tim memperoleh angka p-value simulasi yang sama persis saat mengulang notebook.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji permutasi modern menghilangkan banyak kekhawatiran asumsi parametrik klasik pada dataset eksperimen berukuran kecil. Latihan: bandingkan p-value parametrik vs permutasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Memanfaatkan fitur resampling bawaan SciPy modern.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi praktis Bab 3E dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji permutasi atau bootstrap tanpa mengunci seed sehingga angka laporan berubah sedikit setiap kali sel dijalankan ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html">SciPy pearsonr Manual</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html">SciPy spearmanr Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Alat Otomasi Power Analysis dan Visualisasi Kurva Power</h3></summary>

  <p><strong>Brief:</strong> Alat Otomasi Power Analysis dan Visualisasi Kurva Power — Menggunakan `statsmodels` untuk menghitung tabel ukuran sampel bagi berbagai kombinasi efek dan daya deteksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Menggunakan `statsmodels` untuk menghitung tabel ukuran sampel bagi berbagai kombinasi efek dan daya deteksi.</p>

  <h4>Poin bahasan</h4>
  <p>Kelas `TTestIndPower`, metode `.solve_power()` dan `.plot_power()`, serta pembuatan tabel sensitivitas MDE vs durasi eksperimen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu hasilkan tabel 3 skenario (optimistis, realistis, konservatif) agar pemangku kepentingan memahami rentang waktu riset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misal tampilkan berapa sampel yang diperlukan untuk MDE 0,5%, 1,0%, dan 1,5% pada baseline konversi saat ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva power interaktif memudahkan rapat perencanaan kuartalan untuk memilih eksperimen mana yang layak dijalankan dengan trafik yang ada. Latihan: buat skrip Python penghasil tabel 3 skenario.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi praktis Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab Python menuju tata cara verifikasi asumsi menyeluruh (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap `effect_size` pada `TTestIndPower` sama dengan selisih mentah tanpa membaginya dengan standar deviasi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Diagnostik Asumsi dan Validasi Reprodusibilitas</h2></summary>

<p><strong>Catatan:</strong> Memastikan setiap kesimpulan inferensial berdiri di atas pemeriksaan asumsi visual yang masuk akal dan alur analisis yang dapat diulang.</p>

  <details>
  <summary><h3>A. Q-Q Plot dan Uji Normalitas (Shapiro-Wilk) Secara Bijak</h3></summary>

  <p><strong>Brief:</strong> Q-Q Plot dan Uji Normalitas (Shapiro-Wilk) Secara Bijak — Membaca grafik Q-Q plot secara visual dan memahami mengapa uji formal normalitas sering terlalu sensitif pada sampel besar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Membaca grafik Q-Q plot secara visual dan memahami mengapa uji formal normalitas sering terlalu sensitif pada sampel besar.</p>

  <h4>Poin bahasan</h4>
  <p>Cara membaca deviasi ekor pada Q-Q plot, keunggulan inspeksi visual dibanding p-value Shapiro-Wilk, dan batasan Shapiro pada `n &gt; 5.000`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada `n` besar, penyimpangan kecil yang tidak berbahaya tetap membuat Shapiro-Wilk menolak normalitas (p &lt; 0,05).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan selalu Q-Q plot, nilai skewness/kurtosis, dan ukuran `n` sebelum memutuskan beralih ke uji non-parametrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mahasiswa yang hanya berpegang pada `p Shapiro = 0,03` di sampel n=1.500 sering meninggalkan t-test secara tidak perlu. Latihan: nilai normalitas dari 3 pola Q-Q plot.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi asumsi distribusi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari otomatisasi keputusan mekanis yang keliru.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan p-value uji Shapiro-Wilk sebagai satu-satunya hakim untuk menentukan uji parametrik vs non-parametrik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa Independensi dan Deteksi Pseudo-Replication</h3></summary>

  <p><strong>Brief:</strong> Memeriksa Independensi dan Deteksi Pseudo-Replication — Mengidentifikasi kesalahan klasik memperlakukan pengamatan berulang atau berkelompok sebagai titik data yang saling bebas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Mengidentifikasi kesalahan klasik memperlakukan pengamatan berulang atau berkelompok sebagai titik data yang saling bebas.</p>

  <h4>Poin bahasan</h4>
  <p>Unit randomisasi vs unit analisis, contoh beberapa klik dari 1 pengguna, beberapa siswa dalam 1 kelas, dan dampak mengecilnya p-value secara semu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu pengguna menghasilkan 10 baris event, agregasikan ke level pengguna terlebih dahulu (1 baris per unit randomisasi) sebelum menjalankan t-test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menganggap 500 klik dari 20 pengguna sebagai `n=500` menggembungkan jumlah derajat bebas secara palsu dan memicu alarm positif palsu parah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyadari pseudo-replication menyelamatkan banyak eksperimen aplikasi mobile dari kesimpulan rilis fitur yang salah arah. Latihan: temukan potensi pseudo-replication pada 3 desain studi.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi terpenting di seluruh statistika inferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat sahnya Bab 4–11 dan A/B testing Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pelanggaran independensi karena mengira sampel besar (CLT) dapat memperbaikinya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Uji A/A dan Pemeriksaan Kesehatan Instrumentasi</h3></summary>

  <p><strong>Brief:</strong> Uji A/A dan Pemeriksaan Kesehatan Instrumentasi — Menguji sistem eksperimen dengan membandingkan dua varian yang identik guna memastikan tidak ada bias bawaan pada alat pencatatan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Menguji sistem eksperimen dengan membandingkan dua varian yang identik guna memastikan tidak ada bias bawaan pada alat pencatatan.</p>

  <h4>Poin bahasan</h4>
  <p>Tujuan uji A/A (memastikan false positive ~5% dan p-value berdistribusi uniform), deteksi Sample Ratio Mismatch (SRM), dan pengecekan logging event.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika uji A/A menghasilkan perbedaan signifikan berulang kali atau rasio trafik melenceng (SRM p &lt; 0,001), hentikan eksperimen dan perbaiki platform.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan riwayat 10–20 uji A/A berkala untuk membuktikan keandalan platform A/B testing sebelum keputusan bisnis besar bergantung padanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim menemukan bug cache CDN yang terus mengirim pengguna ponsel lambat ke varian B berkat uji A/A awal. Latihan: sebutkan 3 penyebab umum kegagalan uji A/A.</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi infrastruktur eksperimen praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 15 (A/B Testing di Industri).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai hasil A/B test pertama pada platform baru tanpa pernah memvalidasinya dengan uji A/A atau pemeriksaan SRM.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Masalah P-Hacking, HARKing, dan Krisis Replikasi</h3></summary>

  <p><strong>Brief:</strong> Masalah P-Hacking, HARKing, dan Krisis Replikasi — Mengenali praktik analisis buruk yang membuat hasil penelitian tampak meyakinkan namun gagal ketika diulang pada data baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Mengenali praktik analisis buruk yang membuat hasil penelitian tampak meyakinkan namun gagal ketika diulang pada data baru.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi p-hacking (mengutak-atik outlier, metrik, atau berhenti dini demi p &lt; 0,05), HARKing (merumuskan hipotesis setelah melihat hasil), serta pencegahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencegahan utama: 1) Pra-registrasi rencana analisis, 2) Pisahkan eksplorasi dari konfirmasi, 3) Laporkan seluruh uji yang dicoba.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menguji 5 definisi metrik berbeda lalu hanya menerbitkan satu yang menghasilkan p=0,04 adalah bentuk klasik p-hacking.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Budaya transparansi membuat hasil &#x27;belum signifikan&#x27; tetap dihargai sebagai temuan jujur yang menghemat biaya salah rilis. Latihan: identifikasi 3 praktik berisiko p-hacking.</p>

  <h4>Batas Cakupan</h4>
  <p>Integritas metodologi inferensial untuk sains dan industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang kredibilitas kesimpulan riset Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus satu demi satu titik outlier sampai p-value berubah dari 0,06 menjadi 0,049.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Checklist Validasi Sebelum Mengambil Keputusan dari Hasil Uji</h3></summary>

  <p><strong>Brief:</strong> Checklist Validasi Sebelum Mengambil Keputusan dari Hasil Uji — Menerapkan 6 verifikasi wajib sebelum menyampaikan rekomendasi akhir berbasis statistik inferensial.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Menerapkan 6 verifikasi wajib sebelum menyampaikan rekomendasi akhir berbasis statistik inferensial.</p>

  <h4>Poin bahasan</h4>
  <p>1) Cek SRM &amp; independensi, 2) Cek kecukupan sampel &amp; durasi, 3) Cek asumsi visual, 4) Laporkan CI &amp; effect size, 5) Cek multiple testing, 6) Verifikasi dampak bisnis/praktis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu lampirkan tautan skrip reproduksi beserta versi dataset saat menyimpan keputusan eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu halaman checklist mempercepat peer review dan melindungi organisasi dari kesalahan keputusan yang mahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim eksperimen besar mewajibkan tanda centang checklist sebelum fitur baru digulirkan ke 100% pengguna. Latihan: audit 1 hasil eksperimen pendek dengan 6 poin ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok metodologi menuju studi kasus industri dan riset.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan operasional langsung bagi Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu pertanyaan tunggal &#x27;Apakah p &lt; 0,05?&#x27; untuk menyetujui peluncuran besar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus Industri — A/B Testing di Produk Digital</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh rangkaian inferensi secara disiplin pada eksperimen produk digital mulai dari perancangan hingga keputusan rilis.</p>

  <details>
  <summary><h3>A. Merancang Metrik Utama (OEC) dan Guardrail Metrics</h3></summary>

  <p><strong>Brief:</strong> Merancang Metrik Utama (OEC) dan Guardrail Metrics — Memilih tepat satu metrik keputusan utama beserta metrik pengaman agar optimasi jangka pendek tidak merusak kesehatan jangka panjang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Memilih tepat satu metrik keputusan utama beserta metrik pengaman agar optimasi jangka pendek tidak merusak kesehatan jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Overall Evaluation Criterion (OEC), guardrail metrics (latensi, crash rate, churn, pendapatan/pengguna), dan pencegahan Goodhart&#x27;s law.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rilis: OEC meningkat signifikan secara statistik &amp; praktis, sekaligus *tidak ada* guardrail metric yang memburuk secara bermakna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Meningkatkan klik tombol beli dengan menyembunyikan informasi biaya kirim menaikkan konversi sesaat namun memperburuk tingkat pembatalan (guardrail).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembatasan tepat satu metrik utama menghindarkan tim dari jebakan multiple comparisons saat rapat keputusan rilis. Latihan: tetapkan 1 OEC dan 3 guardrail untuk uji desain halaman harga.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis desain eksperimen produk digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari inflasi error Bab 2E pada eksperimen nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 12 metrik sekaligus sebagai &#x27;metrik utama&#x27; lalu memilih salah satu yang kebetulan hijau.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi Sample Ratio Mismatch (SRM) Sebelum Membaca Hasil</h3></summary>

  <p><strong>Brief:</strong> Deteksi Sample Ratio Mismatch (SRM) Sebelum Membaca Hasil — Menjalankan uji chi-square goodness-of-fit pada jumlah pengguna per varian sebagai gerbang validitas mutlak pertama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Menjalankan uji chi-square goodness-of-fit pada jumlah pengguna per varian sebagai gerbang validitas mutlak pertama.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecekan rasio aktual vs target (misal 50:50), ambang peringatan ketat `p &lt; 0,001`, dan akar masalah umum (bot filtering, redirect lambat, bug hashing).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan `chi2_contingency` atau `chisquare([n_A, n_B], f_exp=[N/2, N/2])`; bila p &lt; 0,001, eksperimen **tidak valid** untuk disimpulkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sampel 10.250 vs 9.750 pada split 50:50 menghasilkan chi^2 = 12,5 (p = 0,0004) — menandakan adanya kebocoran trafik yang wajib diinvestigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu langkah pemeriksaan 5 detik ini mampu mencegah keputusan rilis senilai miliaran rupiah akibat bias trafik tersembunyi. Latihan: hitung chi^2 SRM untuk 2 contoh split trafik.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi industri langsung dari Bab 9A.</p>

  <h4>Keterkaitan</h4>
  <p>Gerbang pertama pada checklist Bab 14E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melanjutkan analisis konversi dan merayakan kemenangan ketika jumlah pengguna kedua varian ternyata timpang tidak wajar.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Bahaya Peeking (Optional Stopping) dan Solusi Praktis</h3></summary>

  <p><strong>Brief:</strong> Bahaya Peeking (Optional Stopping) dan Solusi Praktis — Memahami mengapa mengintip dashboard p-value setiap hari dan langsung berhenti saat p &lt; 0,05 menggembungkan false positive jauh di atas 5%.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Memahami mengapa mengintip dashboard p-value setiap hari dan langsung berhenti saat p &lt; 0,05 menggembungkan false positive jauh di atas 5%.</p>

  <h4>Poin bahasan</h4>
  <p>Simulasi lonjakan alpha dari 5% menjadi 25–30% akibat peeking harian, disiplin menunggu horizon waktu tetap (fixed horizon), serta pengantar singkat sequential testing.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip dasar fixed-horizon: tetapkan `n` di awal (Bab 12), pantau SRM dan guardrail untuk keamanan, tetapi ambil keputusan akhir hanya setelah `n` tercapai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika membutuhkan penghentian dini saat eksperimen berjalan, gunakan metode alpha-spending / sequential boundary yang dirancang khusus — bukan p-value biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghapus kebiasaan menghentikan A/B test di hari ketiga meningkatkan rasio keberhasilan nyata fitur setelah rilis ke 100% pengguna. Latihan: jelaskan perbedaan memantau guardrail vs peeking metrik utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan optional stopping pada eksperimen klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan ukuran sampel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat grafik harian dan langsung menghentikan eksperimen tepat pada hari pertama garis p-value menyentuh 0,04.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Novelty Effect dan Siklus Mingguan</h3></summary>

  <p><strong>Brief:</strong> Menangani Novelty Effect dan Siklus Mingguan — Menjalankan eksperimen minimal 1–2 minggu penuh guna meredam bias rasa ingin tahu sesaat dan variasi perilaku hari kerja vs akhir pekan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Menjalankan eksperimen minimal 1–2 minggu penuh guna meredam bias rasa ingin tahu sesaat dan variasi perilaku hari kerja vs akhir pekan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan perilaku pengguna baru vs lama, perbandingan kurva efek Minggu 1 vs Minggu 2, dan pengamatan efek musiman gajian/promo.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi minimum aman: `max(durasi_power_analysis, 14 hari)` untuk produk dengan siklus mingguan jelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika fitur baru melonjak tajam di 3 hari pertama lalu melandai mendekati nol di hari ke-10, besar kemungkinan itu hanyalah novelty effect.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan eksperimen genap dua minggu penuh memberikan estimasi dampak jangka panjang yang jauh lebih dapat diandalkan. Latihan: evaluasi 2 pola tren harian eksperimen.</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangan eksternalitas waktu dalam A/B testing.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan durasi sampel Bab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan fitur tahunan hanya dari data trafik akhir pekan saat promo besar sedang berlangsung.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Menulis Dokumen Keputusan A/B Test (Ship / Iterate / Rollback)</h3></summary>

  <p><strong>Brief:</strong> Menulis Dokumen Keputusan A/B Test (Ship / Iterate / Rollback) — Merangkum hasil eksperimen secara transparan, objektif, dan dapat ditindaklanjuti dalam satu halaman dokumen keputusan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Merangkum hasil eksperimen secara transparan, objektif, dan dapat ditindaklanjuti dalam satu halaman dokumen keputusan.</p>

  <h4>Poin bahasan</h4>
  <p>Header status, verifikasi SRM &amp; power, tabel metrik OEC + CI + lift + p-value, tabel guardrail, risiko, dan keputusan akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kemungkinan keputusan resmi: 1) Ship (rilis penuh), 2) Iterate (perbaiki &amp; uji ulang), 3) Rollback/Discard (batalkan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan secara eksplisit efek estimasi terkonservatif (batas bawah CI 95%) untuk memproyeksikan dampak finansial aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dokumentasi rapi membangun basis pengetahuan organisasi tentang fitur apa yang benar-benar berhasil dan apa yang gagal. Latihan: susun 1 memo keputusan A/B test dari data simulasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup studi kasus industri A/B testing.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis praktis Bab 2, 3, 5, 9, 11, 12, dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan tangkapan layar dashboard p-value tanpa mencatat konteks desain, ukuran sampel, atau hasil guardrail.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Riset Akademik dan Eksperimen Lapangan</h2></summary>

<p><strong>Catatan:</strong> Mempraktikkan pelaporan uji-t, ANOVA, dan chi-square sesuai standar ketat publikasi ilmiah dan penelaahan sejawat.</p>

  <details>
  <summary><h3>A. Membandingkan Tiga Kurikulum Belajar (One-Way ANOVA + Tukey)</h3></summary>

  <p><strong>Brief:</strong> Membandingkan Tiga Kurikulum Belajar (One-Way ANOVA + Tukey) — Menjalankan analisis lengkap perbandingan nilai akhir 3 kelas eksperimen mulai dari pemeriksaan asumsi hingga uji post-hoc.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Menjalankan analisis lengkap perbandingan nilai akhir 3 kelas eksperimen mulai dari pemeriksaan asumsi hingga uji post-hoc.</p>

  <h4>Poin bahasan</h4>
  <p>Penyajian tabel ringkasan (n, Mean, SD tiap kelas), tabel ANOVA lengkap (F, df, p, eta^2), dan tabel perbandingan pasangan Tukey HSD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format laporan: `F(2, 87) = 6,42, p = 0,002, eta^2 = 0,13` diikuti rincian p_adj tiap pasangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan grafik boxplot berdampingan dengan anotasi kelompok huruf homogenitas agar pembaca menangkap hierarki kelas seketika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap ini menunjukkan bagaimana menyandingkan temuan statistik dengan diskusi keterbatasan desain kelas. Latihan: tuliskan bagian &#x27;Hasil&#x27; 1 paragraf dari data ANOVA contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh kasus riset pendidikan deskriptif-inferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7 dan Bab 8 secara utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya `F = 6,42, p &lt; 0,05` tanpa derajat bebas, ukuran efek, maupun hasil perbandingan pasangan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi Intervensi Sebelum-Sesudah (Paired t-Test + CI)</h3></summary>

  <p><strong>Brief:</strong> Evaluasi Intervensi Sebelum-Sesudah (Paired t-Test + CI) — Menganalisis efektivitas program pelatihan keterampilan atau intervensi kesehatan sederhana dengan pengukuran pra-dan-pasca.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Menganalisis efektivitas program pelatihan keterampilan atau intervensi kesehatan sederhana dengan pengukuran pra-dan-pasca.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecekan normalitas selisih `d_i`, pelaporan `M_diff`, `SD_diff`, `95% CI`, `t(df)`, `p`, dan `d_z`, serta peringatan ketiadaan kelompok kontrol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu bahas kemungkinan faktor luar (seperti maturasi alami atau regresi ke rata-rata) bila tidak ada kelompok kontrol pembanding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Desain pre-post tanpa kontrol berguna sebagai studi awal, namun klaim sebab-akibat kuat tetap membutuhkan Randomized Controlled Trial (RCT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peneliti menyertakan grafik garis berpasangan (slope graph) untuk memperlihatkan lintasan perubahan tiap individu peserta. Latihan: interpretasikan satu studi pre-post lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh kasus riset terapan berpasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 dengan kejujuran batas desain.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim intervensi pasti penyebab tunggal perubahan padahal studi tidak memiliki kelompok kontrol pembanding.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Survei Hubungan Demografi dan Preferensi (Chi-Square)</h3></summary>

  <p><strong>Brief:</strong> Analisis Survei Hubungan Demografi dan Preferensi (Chi-Square) — Menguji hubungan antara kelompok usia atau wilayah terhadap pilihan layanan menggunakan tabel kontingensi dan Cramer&#x27;s V.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Menguji hubungan antara kelompok usia atau wilayah terhadap pilihan layanan menggunakan tabel kontingensi dan Cramer&#x27;s V.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi syarat `E_ij &gt;= 5`, perhitungan chi^2, p-value, Cramer&#x27;s V, serta pemeriksaan residual sel dominan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tampilkan baik frekuensi absolut `n` maupun persentase baris `%` di dalam tabel publikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Residual terstandardisasi &gt; +2 memperjelas kelompok usia mana yang jauh lebih menyukai kanal layanan digital dibanding tatap muka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan Cramer&#x27;s V mencegah pembaca melebih-lebihkan asosiasi lemah pada survei nasional berjumlah ribuan responden. Latihan: lengkapi pelaporan dari 1 tabel 3x3.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh kasus riset survei kategorikal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 secara lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan hanya persentase pada tabel kontingensi tanpa mencantumkan total `n` tiap baris.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan Ringkasan Hasil Uji Inferensial yang Bebas Bias Publikasi</h3></summary>

  <p><strong>Brief:</strong> Menyajikan Ringkasan Hasil Uji Inferensial yang Bebas Bias Publikasi — Menulis laporan hasil penelitian secara jujur termasuk saat hipotesis tidak terdukung (hasil null).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Menulis laporan hasil penelitian secara jujur termasuk saat hipotesis tidak terdukung (hasil null).</p>

  <h4>Poin bahasan</h4>
  <p>Cara melaporkan hasil tak signifikan secara informatif (sebutkan CI 95% dan ukuran sampel), menghindari &#x27;trending toward significance&#x27; pada p=0,06.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan bahasa netral: &#x27;tidak ditemukan bukti cukup untuk menolak H0&#x27; alih-alih &#x27;terbukti tidak ada perbedaan&#x27;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menunjukkan interval kepercayaan membantu peneliti berikutnya merencanakan studi replikasi dengan ukuran sampel lebih memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transparansi hasil null mencegah duplikasi eksperimen gagal yang mahal oleh peneliti lain. Latihan: perbaiki 2 kalimat interpretasi hasil p=0,08 yang kurang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Etika komunikasi ilmiah hasil inferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan pencegahan p-hacking Bab 14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut p = 0,07 sebagai &#x27;mendekati signifikan&#x27; atau &#x27;hampir signifikan&#x27; untuk memaksakan narasi positif.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari Inferensi Perbandingan ke Pemodelan Regresi (Buku 20)</h3></summary>

  <p><strong>Brief:</strong> Transisi dari Inferensi Perbandingan ke Pemodelan Regresi (Buku 20) — Mengenali keterbatasan uji-t, ANOVA, dan korelasi tunggal ketika peneliti perlu mengontrol banyak variabel perancu sekaligus.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Mengenali keterbatasan uji-t, ANOVA, dan korelasi tunggal ketika peneliti perlu mengontrol banyak variabel perancu sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan cukup memakai uji-t/ANOVA/chi-square vs kapan beralih ke regresi linear/logistik berganda, serta kesamaan matematis ANOVA sebagai kasus khusus regresi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji-t &amp; ANOVA secara prinsip memodelkan rata-rata Y berdasarkan prediktor kategorikal; regresi memperluasnya ke banyak prediktor kontinu &amp; kategorikal sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ingin menguji efek obat sembari mengontrol usia, jenis kelamin, dan berat badan pasien, beralihlah ke regresi berganda (Buku 20).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta transisi ini membantu pembaca merencanakan langkah belajar berikutnya secara runtut tanpa melompati fondasi. Latihan: klasifikasikan 4 pertanyaan riset ke Buku 19 atau Buku 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan batas cakupan tegas antara Buku 19 dan Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca melanjutkan ke Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa melakukan puluhan stratifikasi terpisah dengan uji-t ketika variabel perancu berjumlah banyak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc23.htm">NIST Engineering Statistics Handbook — ANOVA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Memilih Uji Statistik yang Tepat (Peta Lengkap)</h2></summary>

<p><strong>Catatan:</strong> Menyediakan acuan cepat lintas seluruh metode buku ini agar praktisi tidak pernah salah memilih uji berdasarkan tipe data dan desain studi.</p>

  <details>
  <summary><h3>A. Matriks Pemilihan Uji: 1 Kelompok vs 2 Kelompok vs &gt;= 3 Kelompok</h3></summary>

  <p><strong>Brief:</strong> Matriks Pemilihan Uji: 1 Kelompok vs 2 Kelompok vs &gt;= 3 Kelompok — Merangkum seluruh pilihan parametrik dan non-parametrik ke dalam satu tabel keputusan yang mudah dihafal dan diterapkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Merangkum seluruh pilihan parametrik dan non-parametrik ke dalam satu tabel keputusan yang mudah dihafal dan diterapkan.</p>

  <h4>Poin bahasan</h4>
  <p>Peta berdasarkan tipe variabel hasil (numerik vs kategorikal biner/multi-kategori), jumlah kelompok, dan struktur hubungan (bebas vs berpasangan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Numerik 2 bebas -&gt; Welch t / Mann-Whitney; Numerik &gt;=3 bebas -&gt; Welch ANOVA / Kruskal-Wallis; Kategorikal bebas -&gt; Chi-Square / Fisher Exact.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi cepat 3 langkah: 1) Apa skala variabel Y? 2) Berapa kelompok/variabel X? 3) Apakah pengamatan saling bebas atau berpasangan?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan matriks ini sebagai halaman penanda saat memulai analisis eksperimen atau meninjau naskah rekan kerja. Latihan: pilih uji untuk 8 kombinasi skenario.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan seluruh metode yang dibahas pada Bab 4–11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua bab teknis menjadi satu sistem keputusan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih uji semata karena paling sering didengar (misal selalu memakai Student t-test) tanpa melihat tipe variabel dan desain.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Panduan Keputusan: Parametrik vs Non-Parametrik</h3></summary>

  <p><strong>Brief:</strong> Panduan Keputusan: Parametrik vs Non-Parametrik — Menimbang ukuran sampel, bentuk distribusi, keberadaan outlier, dan tujuan inferensi sebelum memilih jalur parametrik atau berbasis peringkat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Menimbang ukuran sampel, bentuk distribusi, keberadaan outlier, dan tujuan inferensi sebelum memilih jalur parametrik atau berbasis peringkat.</p>

  <h4>Poin bahasan</h4>
  <p>Kelebihan parametrik (power lebih tinggi, CI selisih mean langsung), kapan non-parametrik lebih aman (ordinal, miring kuat pada n kecil, outlier tak teratasi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangan lupa: pada n besar, uji-t Welch cukup tangguh terhadap skewness moderat; untuk data sangat miring dengan outlier bisnis nyata, laporkan keduanya sebagai uji sensitivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila uji parametrik dan non-parametrik memberi kesimpulan searah, keyakinan terhadap temuan meningkat drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pendekatan uji sensitivitas menghindarkan peneliti dari tuduhan &#x27;memilih uji yang paling menguntungkan&#x27;. Latihan: evaluasi 3 skenario perbatasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan uji yang pragmatis dan seimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi diskusi asumsi pada Bab 4B, 5D, 7E, dan 14A.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menghindar dari uji-t hanya karena distribusi sedikit tidak simetris pada sampel n=500.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Panduan Pelaporan Lengkap: Angka Wajib per Jenis Uji</h3></summary>

  <p><strong>Brief:</strong> Panduan Pelaporan Lengkap: Angka Wajib per Jenis Uji — Memastikan setiap tabel dan paragraf hasil uji menyajikan statistik kunci secara konsisten tanpa ada informasi penting yang terlewat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Memastikan setiap tabel dan paragraf hasil uji menyajikan statistik kunci secara konsisten tanpa ada informasi penting yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar field wajib untuk uji-t (`t, df, p, d, CI`), ANOVA (`F, df1, df2, p, eta^2, post-hoc`), Chi-square (`chi^2, df, p, V/OR, residual`), dan Korelasi (`r/rho, n, p, CI`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan presisi desimal: laporkan p-value tepat 3 desimal (misal `p = 0,024`; untuk nilai sangat kecil tulis `p &lt; 0,001`, bukan `p = 0,000`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu ukuran sampel aktual (`n`) dan ukuran deskriptif tiap kelompok (Mean/SD atau Median/IQR) di samping hasil uji inferensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengikuti panduan pelaporan ini langsung meningkatkan kualitas publikasi dan memudahkan pembaca mengecek ulang perhitungan Anda. Latihan: lengkapi 1 laporan singkat yang kurang komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan lintas disiplin ilmu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh contoh Bab 5–11 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan `p = 0,000` (secara matematis p-value tidak pernah tepat nol pada uji kontinu).</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Daftar Periksa Audit Metodologi untuk Reviewer dan Mentor</h3></summary>

  <p><strong>Brief:</strong> Daftar Periksa Audit Metodologi untuk Reviewer dan Mentor — Menyediakan 8 pertanyaan kritis untuk menilai keabsahan laporan statistik inferensial buatan sendiri maupun orang lain.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Menyediakan 8 pertanyaan kritis untuk menilai keabsahan laporan statistik inferensial buatan sendiri maupun orang lain.</p>

  <h4>Poin bahasan</h4>
  <p>Keterwakilan sampel, independensi, SRM, kecukupan power, ketepatan pilihan uji, koreksi uji ganda, CI/effect size, dan kehati-hatian klaim kausalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika salah satu dari 3 pilar utama (independensi, SRM, integritas tanpa p-hacking) gagal, tunda pengambilan keputusan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 8 pertanyaan ini saat melakukan tinjauan rekan sejawat pada pull request notebook atau draf makalah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit singkat 10 menit sering menemukan kesalahan derajat bebas atau salah tafsir CI sebelum naskah dikirim. Latihan: audit 1 studi ringkas contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat evaluasi kualitas inferensi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi checklist eksekusi Bab 14E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai grafik cantik dan p &lt; 0,05 tanpa memeriksa bagaimana data dikumpulkan dan diuji.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Kesalahan Inferensial Paling Mahal di Praktik Nyata</h3></summary>

  <p><strong>Brief:</strong> Ringkasan Kesalahan Inferensial Paling Mahal di Praktik Nyata — Mengulas ulang 5 kesalahan terbesar yang berulang di industri dan akademik agar pembaca tidak terjebak kembali.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Mengulas ulang 5 kesalahan terbesar yang berulang di industri dan akademik agar pembaca tidak terjebak kembali.</p>

  <h4>Poin bahasan</h4>
  <p>1) Salah tafsir p-value, 2) Peeking tanpa batas koreksi, 3) Mengabaikan signifikansi praktis, 4) Mengabaikan pseudo-replication/SRM, 5) Mencampur korelasi dengan kausalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan penutup: statistik inferensial adalah alat pengambil keputusan di tengah ketidakpastian, bukan mesin pencetak kepastian mutlak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan selalu pemahaman domain, desain eksperimen bersih, visualisasi jujur, dan statistik tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghindari lima kesalahan inti ini langsung menempatkan praktisi di atas standar analisis rata-rata industri. Latihan: pilih 1 kesalahan yang paling sering Anda temui dan tulis langkah pencegahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup sebelum proyek akhir terpadu Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh pelajaran Bab 1–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memandang nilai p sebagai satu-satunya tolok ukur kebenaran ilmiah maupun keputusan bisnis.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Akhir Terpadu — Analisis Inferensial End-to-End</h2></summary>

<p><strong>Catatan:</strong> Merangkai seluruh alur mulai dari perencanaan power, pemeriksaan asumsi, eksekusi Python, uji koreksi, hingga penulisan memo keputusan akhir.</p>

  <details>
  <summary><h3>A. Tahap 1: Perumusan Hipotesis dan Perencanaan Ukuran Sampel</h3></summary>

  <p><strong>Brief:</strong> Tahap 1: Perumusan Hipotesis dan Perencanaan Ukuran Sampel — Menetapkan pertanyaan riset, pasangan H0/H1, alpha, MDE bisnis, metrik guardrail, serta menghitung kebutuhan sampel prospektif di `statsmodels`.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Menetapkan pertanyaan riset, pasangan H0/H1, alpha, MDE bisnis, metrik guardrail, serta menghitung kebutuhan sampel prospektif di `statsmodels`.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan uji dari matriks Bab 17A, dokumentasi rencana analisis sebelum melihat data (mini pre-registration), dan perhitungan durasi eksperimen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Tahap 1: dokumen rencana eksperimen 1 halaman berisi H0/H1, OEC, guardrail, MDE, n target, dan kode `solve_power`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan nilai alpha (0,05) dan arah uji (dua sisi) terkunci tertulis sebelum membuka dataset pengujian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perencanaan awal ini mencegah jebakan HARKing dan memastikan proyek siap dipertanggungjawabkan. Latihan: siapkan rencana untuk skenario perbandingan 2–3 varian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap perencanaan proyek akhir Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan Bab 1E, Bab 2, dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke pemanggilan fungsi uji sebelum menuliskan hipotesis dan MDE yang ditargetkan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2: Audit Data, Cek SRM, dan Diagnostik Asumsi</h3></summary>

  <p><strong>Brief:</strong> Tahap 2: Audit Data, Cek SRM, dan Diagnostik Asumsi — Memeriksa kelengkapan data, potensi duplikasi/pseudo-replication, uji SRM (bila eksperimen), serta eksplorasi visual Q-Q plot dan boxplot.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Memeriksa kelengkapan data, potensi duplikasi/pseudo-replication, uji SRM (bila eksperimen), serta eksplorasi visual Q-Q plot dan boxplot.</p>

  <h4>Poin bahasan</h4>
  <p>Agregasi ke level unit analisis independen, perhitungan deskriptif awal (Mean/SD dan Median/IQR), serta pemeriksaan varians antar kelompok.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Tahap 2: laporan pemeriksaan pra-uji berisi hasil SRM, tabel `n` aktual, dan grafik diagnostik visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terdapat outlier ekstrem atau varians timpang, catat keputusan memakai Welch&#x27;s t-test/ANOVA atau alternatif non-parametrik beserta alasannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit awal memastikan seluruh p-value yang akan dihitung pada tahap berikutnya berdiri di atas data yang sah. Latihan: dokumentasikan pemeriksaan asumsi untuk dataset proyek Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap validasi kelayakan proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 14 dan Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan duplikasi entitas dan langsung memproses tabel event mentah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3: Eksekusi Uji Statistik Utama, CI, dan Effect Size</h3></summary>

  <p><strong>Brief:</strong> Tahap 3: Eksekusi Uji Statistik Utama, CI, dan Effect Size — Menjalankan uji utama di SciPy (Welch t, ANOVA+post-hoc, chi-square/Fisher, atau korelasi) lengkap dengan CI 95% dan ukuran efek.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Menjalankan uji utama di SciPy (Welch t, ANOVA+post-hoc, chi-square/Fisher, atau korelasi) lengkap dengan CI 95% dan ukuran efek.</p>

  <h4>Poin bahasan</h4>
  <p>Penerapan koreksi multiple testing bila &gt; 1 perbandingan, pengujian sensitivitas non-parametrik, dan pencatatan kunci seed acak untuk permutasi/bootstrap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Tahap 3: notebook Python bersih yang dapat dijalankan ulang dari awal hingga akhir tanpa error.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan semua output utama dirangkum ke dalam satu tabel terpadu berisi estimasi, CI 95%, statistik uji, df, p-value, dan effect size.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian silang parametrik vs non-parametrik memperkuat keyakinan terhadap hasil proyek. Latihan: jalankan dan verifikasi tabel keluaran uji Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap komputasi inti proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4–11 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencetak p-value mentah ke layar tanpa menyertakan CI 95%, ukuran efek, maupun `n` aktual.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html">SciPy ttest_ind Manual</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html">SciPy f_oneway Manual</a>; <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html">SciPy chi2_contingency Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4: Evaluasi Guardrail dan Penilaian Signifikansi Praktis</h3></summary>

  <p><strong>Brief:</strong> Tahap 4: Evaluasi Guardrail dan Penilaian Signifikansi Praktis — Memeriksa apakah peningkatan pada metrik utama disertai penurunan pada metrik pengaman serta menghitung estimasi dampak nyata.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Memeriksa apakah peningkatan pada metrik utama disertai penurunan pada metrik pengaman serta menghitung estimasi dampak nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Analisis rasio biaya vs manfaat menggunakan estimasi konservatif (batas bawah CI), pengecekan stabilitas antar segmen utama, dan daftar keterbatasan studi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Tahap 4: tabel perbandingan guardrail serta taksiran dampak praktis dalam satuan bisnis/domain (rupiah, jam, atau poin persen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tegas bila ada perbedaan signifikan secara statistik yang ternyata terlalu kecil untuk bernilai secara praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penilaian menyeluruh menghindarkan keputusan sempit yang hanya mengejar satu angka hijau. Latihan: lakukan analisis sensitivitas batas bawah CI untuk proyek Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap pertimbangan keputusan praktis proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan Bab 2D dan Bab 15A.</p>

  <h4>Kesalahan umum</h4>
  <p>Merekomendasikan implementasi mahal semata-mata karena `p = 0,01` tanpa menghitung proyeksi nilai bersihnya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Tahap 5: Penyusunan Memo Keputusan Akhir dan Tinjauan Mutu</h3></summary>

  <p><strong>Brief:</strong> Tahap 5: Penyusunan Memo Keputusan Akhir dan Tinjauan Mutu — Menyusun laporan akhir 1 halaman siap baca dengan struktur answer-first, grafik pendukung, keputusan tegas, serta checklist audit Bab 17D.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Menyusun laporan akhir 1 halaman siap baca dengan struktur answer-first, grafik pendukung, keputusan tegas, serta checklist audit Bab 17D.</p>

  <h4>Poin bahasan</h4>
  <p>Format bisnis (`Ship / Iterate / Rollback`) atau format akademik (`Abstract / Results / Limitations`), verifikasi desimal &amp; ketiadaan `p = 0,000`, serta saran studi lanjut (regresi Buku 20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist kelulusan: 1) Rencana prospektif jelas, 2) SRM &amp; asumsi lulus, 3) CI &amp; effect size lengkap, 4) Guardrail &amp; praktis dinilai, 5) Kode reproduksibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satu paragraf penutup yang mengidentifikasi variabel perancu apa yang layak dimodelkan secara simultan di Buku 20 (Regresi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dokumen akhir ini menjadi portofolio lengkap kemampuan statistik inferensial Anda untuk keperluan karier maupun penelitian. Latihan: finalisasi memo keputusan 1 halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku *Statistik Inferensial: Uji-t dan ANOVA*. Pemodelan regresi dibahas penuh pada Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–17 dan mengantar ke Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan dengan klaim pasti absolut tanpa mengakui batas ketidakpastian interval kepercayaan dan konteks sampel.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html">statsmodels TTestIndPower Manual</a>.</p>

  </details>

</details>
