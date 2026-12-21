<h1>ANOVA Satu Arah: Pengujian dan Tindak Lanjut</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika · Cabang 11. Statistika · Rumpun 06. Perancangan Eksperimen dan Pengendalian Kualitas · Buku 25 (18 bab, 92 subbab).</p>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> ANOVA satu arah beserta asumsinya, ukuran efek (η², ω², Cohen's f), alternatif Welch ANOVA, dan uji tindak lanjut (Tukey HSD, Tukey–Kramer, Bonferroni, Scheffé, Dunnett, Games–Howell). Rancangan percobaan (CRD, RCBD, pengacakan) menjadi milik Buku 24; ANOVA majemuk serta interaksi menjadi milik Buku 26; versi nonparametriknya (Kruskal–Wallis) menjadi milik Buku 30; uji khi-kuadrat untuk tabel menjadi milik Buku 28; uji varians (χ²/F dua varians) menjadi milik Buku 16.</p>

<ol>
  <li>Bab 1: Gagasan ANOVA Satu Arah dan Masalah Perbandingan Banyak Kelompok</li>
  <li>Bab 2: Keragaman Antarkelompok dan Dalam Kelompok</li>
  <li>Bab 3: Menghitung Jumlah Kuadrat (Sum of Squares)</li>
  <li>Bab 4: Derajat Kebebasan (Degrees of Freedom) ANOVA</li>
  <li>Bab 5: Kuadrat Tengah (Mean Squares)</li>
  <li>Bab 6: Statistik Uji F dan Distribusi F</li>
  <li>Bab 7: Tabel ANOVA Lengkap dan Audit Output Perangkat Lunak</li>
  <li>Bab 8: Asumsi ANOVA Satu Arah dan Alternatif Tahan Uji</li>
  <li>Bab 9: Uji Tindak Lanjut (Post-Hoc) dan Kontrol Galat Keluarga</li>
  <li>Bab 10: Membandingkan Pasangan Kelompok secara Sistematis</li>
  <li>Bab 11: Menafsirkan dan Melaporkan Hasil ANOVA</li>
  <li>Bab 12: Kesalahan Umum dan Jebakan ANOVA Satu Arah</li>
  <li>Bab 13: Latihan Terarah Tiga Kelompok</li>
  <li>Bab 14: Latihan Terarah Empat Kelompok</li>
  <li>Bab 15: Soal Cerita: Membandingkan Tiga Metode Pengajaran</li>
  <li>Bab 16: Menaksir Selisih Rata-rata dan Presisi Estimasi</li>
  <li>Bab 17: Membaca Tabel ANOVA Nyata dan Menafsirkan Pola</li>
  <li>Bab 18: Kajian Kasus Menyeluruh: Empat Dosis Pupuk</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan ANOVA Satu Arah dan Masalah Perbandingan Banyak Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan fundamental mengapa membandingkan tiga atau lebih rata-rata populasi membutuhkan satu uji omnibus F (ANOVA) alih-alih rangkaian uji t berpasangan. Dasar teori mengikuti Fisher (1925) dan Montgomery (2012), tanpa mengulang perancangan percobaan acak dari Buku 24.</p>

  <details>
  <summary><h3>A. Mengapa banyak uji t menaikkan galat Tipe I (inflasi FWER)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lonjakan risiko positif palsu ketika peneliti menjalankan semua pasangan uji t sekaligus pada taraf α = 0,05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah pasangan uji m = k(k−1)/2 dan laju galat keluarga (FWER) untuk k kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah pasangan untuk k = 3, 4, 5, 6 kelompok</li>
    <li>Rumus FWER ≈ 1 − (1−α)^m pada asumsi independensi kasar</li>
    <li>Ilustrasi mengapa 6 uji t untuk 4 kelompok merusak kontrol α</li>
    <li>Peran uji omnibus F sebagai penjaga gerbang awal</li>
    <li>Rujukan: Montgomery (2012), Design and Analysis of Experiments, Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k menyatakan banyaknya kelompok perlakuan (k ≥ 3); m = C(k, 2) = k(k−1)/2 banyaknya perbandingan berpasangan; FWER adalah peluang sedikitnya satu galat Tipe I dalam keluarga uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung m = k(k−1)/2. 2) Evaluasi batas ilustratif FWER = 1 − (1−α)^m. 3) Bandingkan dengan α = 0,05 untuk melihat besarnya inflasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada k = 4 kelompok ada m = 6 pasangan uji t (FWER ≈ 0,2649 atau 26,5%); pada k = 5 kelompok ada m = 10 pasangan (FWER ≈ 0,4013 atau 40,1%). Latihan: Hitung jumlah pasangan uji dan taksiran FWER bila seorang peneliti membandingkan k = 6 metode.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada motivasi uji omnibus; koreksi uji ganda spesifik (Bonferroni, Tukey) dibahas lengkap di Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep perbandingan dua rata-rata dari Buku 16 dan membuka jalan menuju hipotesis ANOVA di Subbab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan 6 uji t terpisah lalu mengklaim tingkat kesalahan Tipe I keseluruhan tetap 5%.</p>
  </details>

  <details>
  <summary><h3>B. Merumuskan hipotesis nol dan alternatif omnibus</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hipotesis global kesamaan seluruh rata-rata populasi μ₁ = μ₂ = … = μ_k beserta alternatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pasangan H₀ dan H₁ ANOVA satu arah secara presisi dan menghindari rumusan H₁ yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk H₀: μ₁ = μ₂ = … = μ_k (semua rata-rata populasi sama)</li>
    <li>Bentuk H₁: paling sedikit satu μ_i berbeda dari yang lain</li>
    <li>Perbedaan 'minimal satu berbeda' vs 'semua saling berbeda'</li>
    <li>Formulasi ekuivalen model efek perlakuan: H₀: τ₁ = τ₂ = … = τ_k = 0</li>
    <li>Rujukan: Kutner, Nachtsheim, Neter, & Li (2005), Bab 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>μ_i adalah rata-rata populasi kelompok ke-i; τ_i = μ_i − μ efek perlakuan kelompok ke-i dengan kendala jumlah nol Σ n_i τ_i = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi faktor kualitatif tunggal dengan k taraf. 2) Identifikasi variabel respons kuantitatif Y. 3) Tulis H₀ kesamaan semua μ_i. 4) Tulis H₁ dalam bentuk keberadaan minimal satu ketidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eksperimen 3 metode perakitan (A, B, C) dengan respons waktu menit, H₀: μ_A = μ_B = μ_C dan H₁: minimal satu rata-rata waktu berbeda. Jika ternyata μ_A = μ_C ≠ μ_B, H₀ tetap ditolak. Latihan: Rumuskan H₀ dan H₁ dalam bentuk τ_i untuk 4 dosis pupuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian hipotesis dua faktor atau interaksi antarfaktor berada di cakupan Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil notasi hipotesis dari Buku 14 dan menerapkannya pada model linier satu arah di Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis H₁ sebagai 'μ₁ ≠ μ₂ ≠ μ₃' yang seolah menuntut ketiga rata-rata wajib saling berbeda semuanya.</p>
  </details>

  <details>
  <summary><h3>C. Model statistik efek tetap satu arah (Y_ij = μ + τ_i + ε_ij)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan persamaan model aditif satu arah dan makna setiap komponen parameternya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan setiap pengamatan data Y_ij ke komponen rata-rata umum, efek perlakuan, dan galat acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen μ (rata-rata global), τ_i (efek tetap taraf ke-i), dan ε_ij (galat acak)</li>
    <li>Asumsi distribusi ε_ij ~ iid N(0, σ²)</li>
    <li>Perbedaan model efek tetap (fixed effects) dan efek acak (random effects)</li>
    <li>Syarat rancangan acak lengkap (CRD) dari Buku 24</li>
    <li>Rujukan: Montgomery (2012), Bab 3.1–3.2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Y_ij pengamatan ke-j pada kelompok ke-i (i = 1,…,k; j = 1,…,n_i); N = Σ n_i total pengamatan; ε_ij galat acak independen identik normal bervarians σ².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir rata-rata global μ̂ = Ȳ_··. 2) Taksir efek perlakuan τ̂_i = Ȳ_i· − Ȳ_··. 3) Hitung sisaan (residual) e_ij = Y_ij − Ȳ_i·. 4) Periksa sifat aditif: Y_ij = μ̂ + τ̂_i + e_ij.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (3 metode perakitan, masing-masing n = 5), rata-rata kelompok adalah Ȳ₁ = 14,00, Ȳ₂ = 19,00, Ȳ₃ = 16,00, sehingga rata-rata global Ȳ_·· = 16,33. Maka efek taksiran τ̂₁ = -2,33, τ̂₂ = 2,67, τ̂₃ = -0,33. Latihan: Verifikasi bahwa Σ τ̂_i = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Model efek acak penuh (komponen varians σ_τ²) tidak diuraikan dalam buku pengantar ini dan dirujuk ke Montgomery (2012).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka aljabar bagi dekomposisi keragaman Bab 2 dan pemeriksaan sisaan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa τ_i adalah parameter acak padahal pada studi perbandingan metode tetap, taraf perlakuan sengaja dipilih peneliti.</p>
  </details>

  <details>
  <summary><h3>D. Logika inti analisis varians: membandingkan dua sumber ragam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks nama ANOVA: menguji perbedaan rata-rata melalui rasio antara variabilitas antar-kelompok dan dalam-kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan secara intuitif kapan rasio ragam mengisyaratkan adanya efek perlakuan sejati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ragam dalam kelompok (within) hanya berasal dari variasi acak ε_ij</li>
    <li>Ragam antarkelompok (between) memuat variasi acak ditambah efek perlakuan τ_i</li>
    <li>Kondisi H₀ benar: kedua taksiran varians bernilai sekitar σ² (rasio F ≈ 1)</li>
    <li>Kondisi H₁ benar: ragam antarkelompok membengkak melampaui ragam dalam (F >> 1)</li>
    <li>Rujukan: Fisher (1925); Casella & Berger (2002), Bab 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MSB (kuadrat tengah antarkelompok) dan MSW (kuadrat tengah dalam kelompok); statistik F = MSB / MSW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati apakah jarak antar-rata-rata kelompok jauh lebih lebar dibanding sebaran titik di dalam tiap kelompok. 2) Bandingkan rasio sinyal terhadap derau (MSB / MSW). 3) Nilai F jauh lebih besar dari 1 mendukung penolakan H₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rata-rata tiga kelompok terpisah sejauh 5 menit sementara simpangan baku di dalam tiap kelompok hanya 1,5 menit, sinyal antar-kelompok jauh melampaui derau dalam. Sebaliknya bila simpangan baku internal 8 menit, selisih rata-rata 5 menit mudah tertutup oleh fluktuasi acak. Latihan: Gambarkan dua plot titik (satu F tinggi, satu F rendah) yang punya selisih rata-rata identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat pembuktian teorema Cochran untuk distribusi χ² independen; cukup intuisi harapan kuadrat tengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi pemisahan formal SSB dan SSW di Bab 2–3 serta uji F di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa uji ANOVA menguji kesamaan varians antarkelompok (padahal justru mensyaratkan varians sama untuk menguji rata-rata).</p>
  </details>

  <details>
  <summary><h3>E. Kapan menggunakan ANOVA satu arah vs metode lain</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan peta pemilihan metode agar pembaca tidak memaksakan ANOVA satu arah pada desain yang tidak cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu masalah riset tepat dianalisis dengan ANOVA satu arah atau dialihkan ke buku lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat utama: 1 faktor kategorik independen (k ≥ 3) dan 1 respons kontinu</li>
    <li>Bandingkan dengan uji t dua sampel (k = 2, Buku 16)</li>
    <li>Bandingkan dengan ANOVA dua arah (≥ 2 faktor, Buku 26)</li>
    <li>Bandingkan dengan Kruskal–Wallis (data ordinal/sangat miring, Buku 30)</li>
    <li>Bandingkan dengan uji χ² kontingensi (respons kategorik, Buku 28)</li>
    <li>Rujukan: Montgomery (2012), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ANOVA satu arah juga dikenal sebagai One-Way Analysis of Variance atau F-test untuk rancangan acak lengkap (CRD) (Montgomery, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek jumlah faktor (harus tepat 1). 2) Cek skala respons (interval/rasio kontinu). 3) Cek independensi antar-kelompok. 4) Bila k = 2, gunakan uji t Welch; bila ≥ 2 faktor, alihkan ke Buku 26.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan skor kepadatan beton dari 4 komposisi semen (sampel independen) tepat memakai ANOVA satu arah. Sebaliknya, mengukur tekanan darah pasien yang sama di minggu 0, 4, dan 8 melanggar independensi sehingga membutuhkan ANOVA pengukuran berulang. Latihan: Klasifikasikan 4 skenario riset ke metode yang benar (uji t, ANOVA 1 arah, ANOVA 2 arah, atau χ²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teknis pelaksanaan ANOVA pengukuran berulang maupun regresi logistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang pemilihan metode sebelum masuk ke perhitungan teknis Bab 2–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ANOVA satu arah pada data sebelum–sesudah dari subjek yang sama sehingga mengabaikan korelasi berpasangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Keragaman Antarkelompok dan Dalam Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara geometris dan aljabar bagaimana simpangan total setiap data terhadap rata-rata global terpecah menjadi dua komponen saling bebas: efek antar-kelompok dan sisaan dalam kelompok.</p>

  <details>
  <summary><h3>A. Dekomposisi simpangan total (Y_ij − Ȳ_··)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan identitas aljabar penambahan dan pengurangan rata-rata kelompok Ȳ_i·.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan simpangan satu titik data menjadi jumlah komponen perlakuan dan komponen galat dalam kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas dasar: (Y_ij − Ȳ_··) = (Ȳ_i· − Ȳ_··) + (Y_ij − Ȳ_i·)</li>
    <li>Makna suku pertama: simpangan akibat keanggotaan kelompok (perlakuan)</li>
    <li>Makna suku kedua: simpangan acak titik dari rata-rata kelompoknya sendiri</li>
    <li>Pemeriksaan pada satu titik observasi nyata</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 16.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ȳ_·· rata-rata global seluruh N pengamatan; Ȳ_i· rata-rata kelompok ke-i; (Y_ij − Ȳ_i·) sisaan (residual) e_ij.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Ȳ_·· dan setiap Ȳ_i·. 2) Untuk titik Y_ij, hitung selisih total d_tot = Y_ij − Ȳ_··. 3) Hitung d_antar = Ȳ_i· − Ȳ_·· dan d_dalam = Y_ij − Ȳ_i·. 4) Verifikasi d_tot = d_antar + d_dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (Ȳ_·· = 16,33, Ȳ₁ = 14,00), observasi pertama Y₁₁ = 12 memiliki simpangan total 12 − 16,33 = −4,33 menit. Terpecah menjadi komponen antar-kelompok (14 − 16,33 = −2,33) dan komponen dalam-kelompok (12 − 14 = −2,00), tepat −2,33 + (−2,00) = −4,33. Latihan: Uraikan titik Y₂₃ = 19 pada Dataset A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas dekomposisi untuk satu faktor tetap; dekomposisi interaksi dibahas di Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal pembuktian identitas jumlah kuadrat SST = SSB + SSW di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menukar tanda selisih sehingga jumlah komponen antar dan dalam tidak sama dengan simpangan total.</p>
  </details>

  <details>
  <summary><h3>B. Memahami variasi antar-kelompok (efek perlakuan + derau)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara mendalam mengapa sebaran antar-rata-rata kelompok selalu mengandung unsur derau acak σ² walaupun H₀ benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai ekspektasi kuadrat tengah antar-kelompok E(MSB) pada kondisi H₀ maupun H₁.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata sampel tetap berfluktuasi dengan varians σ²/n</li>
    <li>Rumus harapan: E(MSB) = σ² + [Σ n_i τ_i² / (k − 1)]</li>
    <li>Ketika seluruh τ_i = 0 (H₀ benar), E(MSB) tepat sama dengan σ²</li>
    <li>Ketika ada τ_i ≠ 0 (H₁ benar), E(MSB) > σ² secara sistematis</li>
    <li>Rujukan: Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MSB = SSB / (k−1); Σ n_i τ_i² / (k−1) adalah komponen kuadrat efek perlakuan populasi (non-sentralitas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi apakah rata-rata tiap kelompok menjauhi Ȳ_··. 2) Pahami bahwa kuadrat efek perlakuan dikalikan n_i memperbesar sensitivitas saat sampel besar. 3) Bandingkan struktur E(MSB) terhadap E(MSW).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada k = 3, n = 5, jika σ² = 2,5 dan τ = (−2, 0, +2), maka Σ n_i τ_i² / (k−1) = 5×(4+0+4)/2 = 20, sehingga E(MSB) = 2,5 + 20 = 22,5 — sembilan kali lipat nilai E(MSW) = 2,5. Latihan: Hitung E(MSB) bila ukuran sampel digandakan menjadi n = 10 per kelompok.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti matematis lengkap E(MSB) menggunakan bentuk kuadratik matriks berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan langsung alasan mengapa uji F ANOVA selalu bersifat satu sisi kanan (F > F_kritis) di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa bila H₀ benar, seluruh rata-rata kelompok sampel Ȳ_i· harus bernilai identik sehingga SSB = 0.</p>
  </details>

  <details>
  <summary><h3>C. Memahami variasi dalam kelompok (estimasi murni σ²)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keragaman internal tiap kelompok digabungkan untuk menaksir varians galat populasi σ² tanpa bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menafsirkan varians gabungan dalam kelompok dari varians masing-masing kelompok s_i².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MSW sebagai rata-rata tertimbang varians sampel s_i²</li>
    <li>Rumus pooled variance: MSW = Σ(n_i − 1)s_i² / (N − k)</li>
    <li>Sifat tak bias: E(MSW) = σ² baik saat H₀ benar maupun salah</li>
    <li>Peran MSW sebagai tolok ukur derau acak pada seluruh uji lanjut</li>
    <li>Rujukan: Casella & Berger (2002), Bab 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s_i² = Σ_j(Y_ij − Ȳ_i·)² / (n_i − 1) adalah varians sampel kelompok ke-i; df_dalam = N − k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung varians sampel s_i² di masing-masing kelompok. 2) Kalikan setiap s_i² dengan (n_i − 1). 3) Jumlahkan lalu bagi dengan total derajat bebas dalam kelompok (N − k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (n = 5 per kelompok), ketiga kelompok memiliki s₁² = 2,50; s₂² = 2,50; s₃² = 2,50. Maka MSW = (4×2,5 + 4×2,5 + 4×2,5) / 12 = 2,50. Latihan: Hitung MSW jika ukuran sampel tak seimbang (n₁=4, n₂=6, n₃=5) dengan s_i² yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sah sebagai estimator tunggal σ² hanya apabila asumsi homogenitas varians (homoskedastisitas) terpenuhi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan denominator uji F (Bab 6) dan akar varians gabungan √MSW untuk uji Tukey HSD (Bab 9–10).</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan s_i² secara sederhana tanpa pembobotan (n_i − 1) ketika ukuran sampel antar-kelompok tidak sama.</p>
  </details>

  <details>
  <summary><h3>D. Bukti aljabar hilangnya suku silang pada SST = SSB + SSW</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa penjumlahan kuadrat simpangan tidak menyisakan suku perkalian silang antar-komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merekonstruksi bukti tiga baris identitas partisi jumlah kuadrat ANOVA satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengkuadratan identitas (Y_ij − Ȳ_··) = (Ȳ_i· − Ȳ_··) + (Y_ij − Ȳ_i·)</li>
    <li>Penjumlahan dua indeks Σ_i Σ_j menghasilkan suku silang 2·Σ_i (Ȳ_i·−Ȳ_··)·Σ_j(Y_ij−Ȳ_i·)</li>
    <li>Penggunaan sifat dasar rata-rata: Σ_j (Y_ij − Ȳ_i·) = 0 untuk setiap i</li>
    <li>Kesimpulan partisi ortogonal SST = SSB + SSW</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SST (Sum of Squares Total); SSB (Between/Treatment); SSW (Within/Error).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kuadratkan ruas kanan identitas dekomposisi. 2) Terapkan operator penjumlahan ganda Σ_i Σ_j. 3) Keluarkan faktor konstan (Ȳ_i· − Ȳ_··) dari penjumlahan j. 4) Tunjukkan faktor Σ_j(Y_ij − Ȳ_i·) = 0 sehingga suku silang lenyap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A, kita dapat memverifikasi secara numerik bahwa suku silang pada kelompok 1 adalah 2×(14−16,33)×[(12−14)+(14−14)+(15−14)+(13−14)+(16−14)] = −4,67×0 = 0. Latihan: Buktikan apakah identitas tetap berlaku bila ukuran sampel n_i tidak sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian disajikan dalam notasi sigma aljabar; bukti ruang vektor proyeksi ortogonal dirujuk ke buku model linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan teoretis langsung dari Bab 2 ke rumus hitung Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa suku silang hilang karena asumsi normalitas, padahal identitas ini bersifat aljabar murni untuk data apa pun.</p>
  </details>

  <details>
  <summary><h3>E. Visualisasi sebaran data: boxplot berdampingan & dotplot</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan inspeksi visual awal sebelum menghitung angka ANOVA untuk mendeteksi jarak rata-rata, sebaran, dan pencilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai secara visual indikasi awal efek perlakuan serta potensi pelanggaran asumsi dari grafik kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai posisi median/mean antar-kotak relatif terhadap lebar kotak (IQR)</li>
    <li>Mendeteksi pencilan ekstrem yang dapat menggelembungkan SSW</li>
    <li>Mengecek kesetaraan panjang rentang/kumis antar-kelompok</li>
    <li>Mendeteksi kemencengan kuat yang mengancam normalitas sampel kecil</li>
    <li>Rujukan: Montgomery (2012), Bab 3.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dotplot menampilkan setiap pengamatan individual; boxplot merangkum kuartil Q1, median, Q3, dan rentang nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Plot seluruh kelompok pada satu sumbu skala vertikal yang sama. 2) Bandingkan lokasi pusat antar-kelompok. 3) Periksa apakah lebar sebaran tampak serupa dan bebas pencilan tunggal tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (rentang [12–16], [17–21], [14–18]), ketiga kotak memiliki lebar identik (IQR = 2 menit) tanpa pencilan, sementara posisi pusat kelompok 2 (19) tampak jelas lebih tinggi dari kelompok 1 (14) — menguatkan dugaan F signifikan sebelum hitung tabel. Latihan: Sketsakan pola boxplot yang mengisyaratkan perlunya ANOVA Welch.</p>
  <h4>Batas Cakupan</h4>
  <p>Inspeksi visual melengkapi, bukan menggantikan, uji diagnostik formal di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi visual Bab 1 Subbab D dan menyiapkan diagnostik Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat keputusan menolak atau menerima H₀ semata dari tumpang tindih kotak boxplot tanpa menghitung tabel ANOVA.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menghitung Jumlah Kuadrat (Sum of Squares)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan akurat ketiga jumlah kuadrat (SST, SSB, SSW) baik memakai rumus definisi langsung maupun rumus komputasi cepat dengan faktor koreksi, lengkap dengan pengecekan konsistensi.</p>

  <details>
  <summary><h3>A. Menghitung SST (Jumlah Kuadrat Total)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total keragaman seluruh N observasi terhadap rata-rata global Ȳ_··.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SST secara akurat dengan rumus deviasi maupun rumus faktor koreksi (FK).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus definisi: SST = Σ_i Σ_j (Y_ij − Ȳ_··)²</li>
    <li>Faktor koreksi FK = T² / N dengan T = Σ_i Σ_j Y_ij</li>
    <li>Rumus komputasi: SST = Σ_i Σ_j Y_ij² − FK</li>
    <li>Keunggulan stabilitas numerik rumus deviasi saat angka data sangat besar</li>
    <li>Rujukan: Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T adalah jumlah total seluruh observasi; N jumlah seluruh amatan; FK = T²/N faktor koreksi titik pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung N dan jumlah total T. 2) Hitung FK = T²/N. 3) Jumlahkan kuadrat tiap observasi ΣY_ij². 4) Kurangi dengan FK (atau gunakan selisih langsung Σ(Y_ij − Ȳ_··)²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (N = 15, T = 245, Ȳ_·· = 16,33), ΣY_ij² = 4.095 dan FK = 245²/15 = 4.001,67, sehingga SST = 4.095 − 4.001,67 = 93,33. Verifikasi deviasi: tepat 93,33. Latihan: Hitung SST untuk dua himpunan data kecil yang digeser +1000 satuan dan amati kestabilannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu faktor; pemisahan blok/faktor kedua dibahas di Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan nilai pembilang total yang dipakai untuk mengunci verifikasi SSB + SSW = SST.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalami galat pembulatan berat (catastrophic cancellation) saat memakai rumus ΣY² − T²/N pada data seperti 1001, 1002, 1003.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung SSB (Jumlah Kuadrat Antarkelompok)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur bobot simpangan kuadrat setiap rata-rata kelompok terhadap rata-rata global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SSB untuk ukuran sampel seimbang maupun tak seimbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus definisi: SSB = Σ_i n_i (Ȳ_i· − Ȳ_··)²</li>
    <li>Rumus komputasi: SSB = Σ_i (T_i² / n_i) − FK</li>
    <li>Pentingnya bobot n_i pada tiap suku kelompok</li>
    <li>Kasus khusus seimbang: SSB = n·Σ_i (Ȳ_i· − Ȳ_··)²</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_i = Σ_j Y_ij jumlah total observasi kelompok ke-i; n_i ukuran sampel kelompok ke-i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung total kelompok T_i atau rata-rata Ȳ_i·. 2) Kuadratkan (Ȳ_i· − Ȳ_··) dan kalikan n_i (atau hitung T_i²/n_i). 3) Jumlahkan seluruh k kelompok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (n = 5, Ȳ_·· = 16,33), rata-rata kelompok adalah 14, 19, dan 16. Maka SSB = 5×[(14−16,33)² + (19−16,33)² + (16−16,33)²] = 5×(5,444+7,111+0,111) = 63,33. Cek komputasi: (70²+95²+80²)/5 − 4.001,67 = 4.065,00 − 4.001,67 = 63,33. Latihan: Ulangi jika kelompok 2 hanya memiliki n₂ = 3 dengan total T₂ = 57.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk perhitungan faktor ganda dengan desain tak seimbang (Tipe I/II/III SS), rujuk Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber pembilang SSB bagi MSB dan rasio ukuran efek η² = SSB/SST.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan (Ȳ_i· − Ȳ_··)² dengan ukuran sampel n_i sehingga nilai SSB terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung SSW (Jumlah Kuadrat Dalam Kelompok / Galat)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total keragaman acak sisaan di dalam setiap kelompok perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SSW secara langsung dari sisaan internal dan memverifikasi silang lewat SST − SSB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus definisi: SSW = Σ_i Σ_j (Y_ij − Ȳ_i·)²</li>
    <li>Hubungan dengan varians kelompok: SSW = Σ_i (n_i − 1) s_i²</li>
    <li>Pemeriksaan cepat: SSW = SST − SSB</li>
    <li>Mengapa menghitung SSW langsung berguna untuk mendeteksi salah hitung SST/SSB</li>
    <li>Rujukan: Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SSW (Sum of Squares Within) sering disebut pula SSE (Sum of Squares Error) dalam keluaran perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Σ(Y_ij − Ȳ_i·)² untuk tiap kelompok secara terpisah. 2) Jumlahkan seluruh kelompok untuk memperoleh SSW. 3) Verifikasi bahwa SSB + SSW sama persis dengan SST.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A, simpangan kuadrat tiap kelompok adalah 10, 10, dan 10 (karena setiap kelompok berpola Ȳ_i· ± 0, ±1, ±2 → 0+1+1+4+4 = 10). Maka SSW = 10 + 10 + 10 = 30,00. Verifikasi: SSB + SSW = 63,33 + 30,00 = 93,33 = SST. Latihan: Hitung SSW untuk satu kelompok berisi data [4, 7, 9, 12].</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam buku ini SSW mengasumsikan seluruh galat murni berasal dari variasi acak tanpa pemblokan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan dasar perhitungan MSW = SSW / (N − k) di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai SSW = SST − SSB tanpa mengecek tanda sehingga tidak sadar bila salah hitung membuat SSB > SST.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung SS untuk ukuran sampel tak seimbang (unbalanced)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan hati-hati saat setiap kelompok memiliki n_i yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung SST, SSB, dan SSW secara tepat ketika n₁ ≠ n₂ ≠ … ≠ n_k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rata-rata global Ȳ_·· bukan rata-rata biasa dari Ȳ_i·</li>
    <li>Rumus tepat: Ȳ_·· = Σ(n_i·Ȳ_i·) / N</li>
    <li>Wajib membagi T_i² oleh n_i masing-masing kelompok (bukan n rata-rata)</li>
    <li>Identitas SST = SSB + SSW tetap berlaku tepat pada desain satu arah tak seimbang</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N = n₁ + n₂ + … + n_k; rata-rata global adalah rata-rata tertimbang berdasarkan ukuran kelompok n_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan seluruh n_i untuk N. 2) Hitung Ȳ_·· = (Σ T_i) / N. 3) Gunakan n_i spesifik pada tiap suku SSB = Σ n_i(Ȳ_i· − Ȳ_··)². 4) Cek SSW + SSB = SST.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Kelompok 1 (n=2, Ȳ=10) dan Kelompok 2 (n=8, Ȳ=20), rata-rata global yang benar adalah (20 + 160)/10 = 18 (bukan 15!). SSB = 2×(10−18)² + 8×(20−18)² = 128 + 32 = 160. Latihan: Hitung SSB jika ditambahkan Kelompok 3 dengan n=5 dan Ȳ=15.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada ANOVA dua arah tak seimbang, ortogonalitas SS hilang; lihat Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.A–C agar pembaca siap menghadapi data lapangan tidak lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika polos dari rata-rata kelompok sebagai Ȳ_·· ketika ukuran kelompok berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Sifat invariansi pergeseran dan perubahan skala terhadap SS</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana menambah konstanta atau mengalikan seluruh data memengaruhi jumlah kuadrat namun tidak mengubah F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan trik pergeseran titik asal untuk mempermudah hitungan manual tanpa mengubah hasil uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran asal Y* = Y − c: SST*, SSB*, dan SSW* tidak berubah sama sekali</li>
    <li>Penskalaan Y* = a·Y: ketiga SS dikalikan a²</li>
    <li>Rasio F* = MSB*/MSW* tetap identik karena faktor a² saling meniadakan</li>
    <li>Kapan transformasi satuan (misal gram → kg) aman dilakukan</li>
    <li>Rujukan: Casella & Berger (2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi linier affine Y* = a·Y + b dengan a ≠ 0 dan b konstanta riil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih konstanta c di dekat rata-rata global (misal c = 500) untuk mengecilkan angka. 2) Hitung SST, SSB, SSW dari data tergeser. 3) Kembalikan satuan bila melaporkan MS atau simpangan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika data berat kemasan berada di sekitar 500 g ([498, 500, 502], [501, 503, 505]), kurangi semua data dengan c = 500 menjadi ([-2, 0, 2], [1, 3, 5]). Seluruh nilai SSB, SSW, dan F tetap sama persis, sementara risiko salah ketik menurun drastis. Latihan: Tunjukkan pengaruh mengalikan semua data suhu dalam °C dengan 1,8 lalu menambah 32 (°F) terhadap nilai F.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi transformasi nonlinier seperti log(Y) atau √Y yang memang mengubah bentuk distribusi dan nilai F.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bantu hitung tangan untuk soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa mengubah satuan pengukuran dari sentimeter ke milimeter akan mengubah nilai statistik F dan nilai p.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Derajat Kebebasan (Degrees of Freedom) ANOVA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan makna geometris dan kendala linier di balik partisi derajat kebebasan (N − 1) = (k − 1) + (N − k) pada ANOVA satu arah.</p>

  <details>
  <summary><h3>A. Derajat kebebasan total (df_total = N − 1)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu derajat kebebasan hilang saat rata-rata global Ȳ_·· diestimasi dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan nilai df_total dan menjelaskan makna kendala jumlah simpangan sama dengan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah total observasi N dikurangi 1 kendala linier Σ(Y_ij − Ȳ_··) = 0</li>
    <li>Bila N−1 deviasi sudah diketahui, nilai terakhir terkunci otomatis</li>
    <li>Hubungan langsung dengan penyebut varians sampel S²_total</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>df_total = N − 1 adalah banyaknya dimensi bebas dalam vektor deviasi total (Y_ij − Ȳ_··).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung total pengamatan N = Σ n_i. 2) Kurangi 1 akibat estimasi rata-rata global. 3) Simpan untuk pengecekan akhir tabel ANOVA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (k = 3 kelompok × n = 5 = 15 observasi), df_total = 15 − 1 = 14. Latihan: Hitung df_total bila k = 4 kelompok masing-masing berisi 7, 8, 9, dan 6 observasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada model rata-rata satu arah; model regresi berganda kehilangan p+1 derajat kebebasan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka rangkaian partisi df_total = df_antar + df_dalam pada Subbab 4.B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan df_total = N tanpa mengurangi 1 saat menulis baris Total di tabel ANOVA.</p>
  </details>

  <details>
  <summary><h3>B. Derajat kebebasan antarkelompok (df_antar = k − 1)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa hanya k−1 dari k efek kelompok yang dapat bergerak bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan df_antar dan memaknai hubungannya dengan banyaknya rata-rata kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala tertimbang: Σ n_i (Ȳ_i· − Ȳ_··) = 0</li>
    <li>Kaitan dengan uji t dua sampel (k = 2 → df_antar = 1)</li>
    <li>Mengapa df_antar tidak dipengaruhi oleh besarnya ukuran sampel n</li>
    <li>Rujukan: Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>df_antar = k − 1 adalah derajat kebebasan pembilang (numerator df) pada distribusi F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung banyaknya taraf/kelompok perlakuan k. 2) Kurangi 1 untuk memperoleh df₁ = k − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (k = 3 metode perakitan), df_antar = 3 − 1 = 2. Walaupun tiap metode ditambah sampelnya dari 5 menjadi 500 unit, df_antar tetap 2. Latihan: Tentukan df_antar pada eksperimen membandingkan 6 jenis pakan ternak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derajat kebebasan interaksi df_AB = (a−1)(b−1) yang merupakan materi Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembagi SSB untuk menghitung MSB di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung df_antar = k atau mengira menambah sampel n memperbesar df_antar.</p>
  </details>

  <details>
  <summary><h3>C. Derajat kebebasan dalam kelompok (df_dalam = N − k)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa masing-masing dari k kelompok menyumbang (n_i − 1) derajat kebebasan ke galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung df_dalam baik dengan penjumlahan Σ(n_i − 1) maupun pengurangan N − k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di tiap kelompok ke-i terdapat satu kendala Σ_j(Y_ij − Ȳ_i·) = 0</li>
    <li>Total df_dalam = Σ_{i=1}^k (n_i − 1) = N − k</li>
    <li>Pengaruh penambahan n terhadap ketepatan estimasi MSW</li>
    <li>Kaitan dengan uji t dua sampel independen (k = 2 → n₁+n₂−2)</li>
    <li>Rujukan: Casella & Berger (2002), Bab 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>df_dalam = N − k adalah derajat kebebasan penyebut (denominator df) pada distribusi F dan uji Tukey.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangi jumlah total pengamatan N dengan jumlah kelompok k. 2) Verifikasi dengan menjumlahkan (n_i − 1) tiap kelompok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (N = 15, k = 3), df_dalam = 15 − 3 = 12. Verifikasi per kelompok: 4 + 4 + 4 = 12. Latihan: Hitung df_dalam jika ada 4 kelompok berisi 5, 6, 4, dan 5 data.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus varians tak sama (Welch) memiliki df_dalam efektif pecahan yang berbeda (Bab 8 Subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembagi SSW untuk menghitung MSW di Bab 5 dan parameter df kedua tabel F di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan df_dalam = N − 1 atau N − k − 1 akibat salah mencampur dengan rumus regresi linier.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi aditivitas derajat kebebasan pada tabel ANOVA</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan kesamaan df_total = df_antar + df_dalam sebagai alat audit cepat setiap kali membaca atau menyusun tabel ANOVA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mendeteksi kesalahan input data atau salah jenis analisis dari inkonsistensi derajat kebebasan publikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas wajib: (k − 1) + (N − k) = N − 1</li>
    <li>Audit balik artikel ilmiah: memulihkan k dan N dari F(df₁, df₂)</li>
    <li>Contoh penemuan salah lapor N di artikel riset</li>
    <li>Rujukan: Wasserstein & Lazar (2016), transparansi pelaporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi standar pelaporan APA/ilmiah: F(df₁, df₂) = nilai F, p = nilai p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca df₁ dan df₂ dari laporan F(df₁, df₂). 2) Pulihkan k = df₁ + 1. 3) Pulihkan N = df₁ + df₂ + 1. 4) Cocokkan dengan jumlah kelompok dan sampel yang diklaim di bagian metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah laporan menulis 'perbandingan 4 kelompok pada total 40 responden menghasilkan F(3, 38) = 4,12'. Audit cepat: df₁ + df₂ + 1 = 3 + 38 + 1 = 42 ≠ 40 — ada kekeliruan pelaporan (seharusnya F(3, 36))! Latihan: Pulihkan k dan N dari F(4, 45) = 3,20.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode koreksi Greenhouse–Geisser atau Welch menghasilkan df pecahan sehingga pemeriksaan bilangan bulat harus disesuaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan derajat kebebasan dan menyiapkan penyusunan tabel ANOVA Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan penjumlahan df saat membaca keluaran perangkat lunak sehingga salah memetakan variabel faktor sebagai numerik.</p>
  </details>

  <details>
  <summary><h3>E. Dampak k dan n terhadap ketelitian estimasi varians galat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara praktis mengapa df_dalam yang terlalu kecil membuat nilai kritis F sangat besar dan daya uji lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kecukupan df_dalam minimal pada perancangan perbandingan banyak kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada df_dalam < 10, nilai kritis F melonjak tajam</li>
    <li>Bandingkan F_kritis(2, 6) = 5,14 vs F_kritis(2, 30) = 3,32</li>
    <li>Keseimbangan antara menambah jumlah perlakuan k vs menambah replikasi n</li>
    <li>Rujukan: Montgomery (2012), Bab 3.7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>df₂ = N − k; semakin besar df₂, semakin tajam kurva sebaran F dan semakin stabil taksiran MSW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan F_kritis(k−1, df₂) untuk beberapa pilihan replikasi n. 2) Pastikan setiap kelompok minimal memiliki replikasi memadai agar df₂ ≥ 12–20 bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 3 (df₁ = 2, α = 0,05), bila hanya n = 3/kelompok (df₂ = 6), F_kritis = 5,143; saat n = 5 (df₂ = 12), F_kritis turun ke 3,885; saat n = 15 (df₂ = 42), F_kritis turun ke 3,220. Latihan: Cari F_kritis untuk k = 4, n = 5 (df₁ = 3, df₂ = 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis daya ANOVA penuh berbasis sebaran F non-sentral berada di ranah perencanaan Buku 15 dan 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan derajat kebebasan dengan ketajaman uji F di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang 6 perlakuan berbeda dengan hanya 2 ulangan per perlakuan (df₂ = 6) sehingga uji nyaris mustahil menolak H₀.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kuadrat Tengah (Mean Squares)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menormalkan jumlah kuadrat oleh derajat kebebasannya untuk memperoleh MSB dan MSW yang sebanding skalanya dan dapat langsung dirasiokan.</p>

  <details>
  <summary><h3>A. Mengapa SS tidak bisa dibandingkan langsung tanpa dibagi df</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ilusi besaran mentah SS ketika df_dalam jauh lebih besar dari df_antar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa SSW sering jauh lebih besar daripada SSB bahkan ketika F sangat signifikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SS bersifat kumulatif dan tumbuh seiring bertambahnya observasi</li>
    <li>Kuadrat tengah (MS) mengubah total energi keragaman menjadi varians rata-rata per derajat bebas</li>
    <li>Contoh numerik: SSB = 63,33 vs SSW = 30,00 vs kasus N besar</li>
    <li>Rujukan: Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MS = SS / df; satuan MS selalu kuadrat dari satuan data asli (misal menit² atau kg²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan pernah membandingkan angka SSB dan SSW mentah. 2) Bagi SSB dengan (k−1) dan SSW dengan (N−k). 3) Baru bandingkan MSB terhadap MSW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel besar (k = 3, N = 300), bisa saja diperoleh SSB = 100 dan SSW = 1.200 (12 kali lebih besar!). Namun karena MSB = 100/2 = 50 dan MSW = 1.200/297 = 4,04, rasio F = 12,38 sangat signifikan (p < 0,0001). Latihan: Jelaskan mengapa membagi oleh df menyetarakan kedua sumber ragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio MSB/MSW hanya sah sebagai uji F apabila kedua kuadrat tengah menggunakan satuan respons yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung dari Bab 3 (SS) dan Bab 4 (df).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan efek perlakuan lemah hanya karena angka SSW tampak jauh lebih besar dari SSB.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung dan menafsirkan MSB</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kuadrat tengah antarkelompok dan membedahnya sebagai estimasi gabungan ragam acak plus efek perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MSB dari SSB dan df_antar serta menafsirkan maknanya secara substantif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus MSB = SSB / (k − 1)</li>
    <li>Interpretasi E(MSB) = σ² + Efek Perlakuan</li>
    <li>Posisi MSB pada baris 'Antarkelompok / Perlakuan' tabel ANOVA</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MSB (Mean Square Between) atau MSTr (Mean Square Treatment).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai SSB dan df_antar = k − 1. 2) Hitung MSB = SSB / (k − 1). 3) Catat satuan kuadratnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (SSB = 63,33, df₁ = 2), maka MSB = 63,33 / 2 = 31,67 menit². Nilai ini memuat taksiran ragam acak sekaligus sinyal perbedaan waktu antar-metode. Latihan: Hitung MSB bila k = 4 dan SSB = 180.</p>
  <h4>Batas Cakupan</h4>
  <p>MSB sendiri tidak memberi kesimpulan signifikansi sebelum dibandingkan terhadap MSW.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembilang utama statistik F di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi SSB dengan k alih-alih k − 1 sehingga nilai MSB terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung dan menafsirkan MSW</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kuadrat tengah dalam kelompok sebagai estimasi tak bias terbaik bagi varians galat populasi σ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MSW serta menarik simpangan baku galat √MSW (RMSE) dalam satuan asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus MSW = SSW / (N − k)</li>
    <li>Sifat MSW = varians gabungan tertimbang (pooled variance)</li>
    <li>Akar kuadrat galat s_p = √MSW dalam satuan asli respons</li>
    <li>Pemanfaatan √MSW dalam uji lanjut dan selang kepercayaan</li>
    <li>Rujukan: Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MSW (Mean Square Within) atau MSE (Mean Square Error); s_p = √MSW simpangan baku galat gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil SSW dan df_dalam = N − k. 2) Hitung MSW = SSW / (N − k). 3) Ambil akar kuadratnya untuk memperoleh simpangan baku acak dalam satuan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (SSW = 30,00, df₂ = 12), maka MSW = 30 / 12 = 2,50 menit² dan simpangan baku galat gabungan s_p = √2,50 = 1,581 menit. Latihan: Hitung s_p jika SSW = 144 dan df₂ = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghitungan MSW hanya akurat sebagai estimasi varians tunggal bila seluruh kelompok homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai penyebut F (Bab 6) dan komponen SE pada uji Tukey HSD (Bab 9–10).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menarik akar kuadrat saat menafsirkan MSW dalam satuan asli data.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan MSB, MSW, dan MST (kuadrat tengah total)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa MST = SST/(N−1) bukan penjumlahan MSB + MSW melainkan rata-rata tertimbangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan perbedaan sifat aditif SS dengan sifat non-aditif MS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SST = SSB + SSW tetapi MST ≠ MSB + MSW</li>
    <li>Identitas tertimbang: MST = [(k−1)·MSB + (N−k)·MSW] / (N−1)</li>
    <li>Mengapa perangkat lunak sering mengosongkan sel MS pada baris Total</li>
    <li>Rujukan: Casella & Berger (2002), Bab 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MST = SST / (N − 1) merupakan varians sampel gabungan seluruh N data tanpa melihat pemisahan kelompok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi SST = SSB + SSW terlebih dahulu. 2) Jika menghitung MST, gunakan SST/(N−1), bukan MSB + MSW. 3) Gunakan nilai MST untuk menaksir simpangan baku total seluruh populasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A, MSB = 31,67 dan MSW = 2,50 (jumlahnya 34,17), tetapi MST = SST/df_total = 93,33/14 = 6,667. Cek rata-rata tertimbang: (2×31,67 + 12×2,50)/14 = (63,33+30,00)/14 = 93,33/14 = 6,667. Latihan: Hitung MST untuk k=4, N=20, MSB=40, MSW=5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfungsi sebagai konfirmasi aljabar dan pembacaan output perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menghindari kesalahan umum saat melengkapi baris Total tabel ANOVA Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan MSB + MSW dan menuliskannya di baris Total tabel ANOVA.</p>
  </details>

  <details>
  <summary><h3>E. Skenario batas: MSW = 0 dan efek lantai/langit-langit</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kasus ekstrem ketika seluruh data dalam tiap kelompok identik (SSW = 0) sehingga rasio F tak terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali penyebab MSW = 0 (pembulatan kasar, data konstan) dan cara menanganinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian nol MSB/0 saat seluruh data dalam kelompok bernilai persis sama</li>
    <li>Penyebab umum: skala ukur terlalu kasar atau duplikasi entri data</li>
    <li>Peringatan pada data eksperimen sintetis vs data lapangan nyata</li>
    <li>Langkah pengecekan kualitas data sebelum menjalankan ANOVA</li>
    <li>Rujukan: Montgomery (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MSW = 0 berarti s_i² = 0 untuk semua i = 1,…,k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa kembali data mentah jika perangkat lunak menampilkan F = ∞ atau galat pembagian nol. 2) Verifikasi apakah ada salah salin atau pembulatan terlalu agresif. 3) Bila memang nol akibat instrumen kasar, pertimbangkan metode deskriptif atau alat ukur lebih presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ketiga kelompok tercatat [5, 5, 5], [7, 7, 7], dan [9, 9, 9], maka SSW = 0 dan F tidak terhitung secara numerik. Dalam praktik nyata, periksa apakah pengukuran sebenarnya hanya dibulatkan ke bilangan bulat terdekat. Latihan: Jelaskan mengapa efek langit-langit (semua siswa mendapat nilai 100) dapat membuat MSW mendekati nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan bagian dari asumsi normalitas teoritis, melainkan diagnostik kualitas data.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi catatan kehati-hatian sebelum menghitung rasio F di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap F = tak hingga otomatis merupakan temuan ilmiah sempurna tanpa mengaudit kemungkinan galat pencatatan data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Statistik Uji F dan Distribusi F</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan pembentukan rasio F = MSB/MSW, sifat distribusi F(df₁, df₂) yang miring ke kanan, aturan penolakan satu ekor kanan, serta hubungan eratnya dengan uji t ketika k = 2.</p>

  <details>
  <summary><h3>A. Menghitung statistik uji F dan membaca derajat bebasnya</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan MSB dan MSW menjadi rasio F tunggal beserta pasangan parameter (df₁, df₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung F dan menyebutkan tepat urutan kedua derajat bebas pembilang–penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus rasio F = MSB / MSW</li>
    <li>Urutan wajib F(df_antar, df_dalam) tidak boleh tertukar</li>
    <li>Mengapa nilai F selalu ≥ 0</li>
    <li>Korelasi antara F besar dengan bukti kuat melawan H₀</li>
    <li>Rujukan: Fisher (1925); Montgomery (2012), Bab 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_{df₁, df₂} adalah sebaran rasio dua peubah acak χ² independen yang masing-masing dibagi derajat bebasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan MSB dan MSW sudah dihitung dengan benar. 2) Bagi MSB oleh MSW. 3) Catat df₁ = k − 1 (pembilang) dan df₂ = N − k (penyebut).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (MSB = 31,67, MSW = 2,50), maka F = 31,67 / 2,50 = 12,67 dengan df = (2, 12). Latihan: Hitung F dan tulis notasi derajat bebasnya bila SSB = 90, SSW = 120, k = 4, N = 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada distribusi F sentral (di bawah H₀); distribusi F non-sentral dirujuk untuk analisis daya.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menggunakan nilai MSB/MSW dari Bab 5 dan menjadi input penentuan nilai p di Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi MSB dan MSW atau membalik urutan derajat bebas menjadi F(12, 2) alih-alih F(2, 12).</p>
  </details>

  <details>
  <summary><h3>B. Ciri distribusi F dan mengapa uji ANOVA selalu satu sisi kanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk miring kanan sebaran F dan alasan statistik mengapa penolakan H₀ hanya berada di ekor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan mengapa nilai F yang sangat kecil (mendekati 0) justru tidak menolak H₀ dalam ANOVA satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain F ≥ 0 dengan kemencengan positif yang mengecil saat df₂ besar</li>
    <li>Nilai rata-rata sebaran F adalah df₂/(df₂−2) untuk df₂ > 2</li>
    <li>Karena efek perlakuan selalu menambah komponen positif Σ n_i τ_i² ≥ 0, F hanya terdorong ke kanan</li>
    <li>Apa arti kecurigaan bila F << 1 (misal F = 0,05): cek kemungkinan pelanggaran independensi/pemblokan</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F ~ F(df₁, df₂); nilai kritis F_α(df₁, df₂) memenuhi P(F ≥ F_α | H₀) = α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan taraf nyata α (misal 0,05). 2) Cari F_kritis satu ekor kanan penuh (bukan α/2). 3) Tolak H₀ hanya bila F_hitung ≥ F_kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F(2, 12) pada α = 0,05, F_kritis = 3,885. Karena pada Dataset A F_hitung = 12,67 > 3,885, maka H₀ ditolak. Latihan: Cari arti praktis bila pada suatu eksperimen acak diperoleh F = 0,04 dengan p = 0,96.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji F dua varians (Buku 16) bersifat dua sisi, berbeda dari uji F omnibus ANOVA yang selalu satu sisi kanan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alasan E(MSB) dari Bab 2 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi α menjadi α/2 saat mencari F_kritis tabel untuk uji omnibus ANOVA.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan nilai p pada distribusi F</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio F_hitung dengan nilai p = P(F(df₁, df₂) ≥ F_hitung | H₀) sebagai bukti ketidakcocokan data terhadap H₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai p terhadap α dan menghindari salah tafsir probabilistik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi p = 1 − F_CDF(F_hitung; df₁, df₂)</li>
    <li>Hubungan monoton: semakin besar F, semakin kecil p</li>
    <li>Contoh pelaporan baku: F(2, 12) = 12,67, p = 0,0011</li>
    <li>Kehati-hatian ASA: p kecil tidak otomatis berarti efek besar</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai p adalah peluang memperoleh statistik F sebesar F_hitung atau lebih ekstrem bila seluruh rata-rata populasi sebenarnya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi ekor kanan sebaran F(df₁, df₂) dari F_hitung hingga tak hingga. 2) Bandingkan p terhadap α yang ditetapkan pra-data. 3) Laporkan nilai p eksak bersama ukuran efek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A, F(2, 12) = 12,67 menghasilkan nilai p = 0,0011 (jauh di bawah α = 0,05). Kita menolak H₀ dan menyimpulkan sedikitnya satu metode perakitan berbeda rata-rata waktunya. Latihan: Tentukan keputusan bila F(3, 16) = 3,10 dibandingkan dengan F_kritis = 3,239.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan filosofis lengkap salah tafsir nilai p merupakan cakupan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan interpretasi tabel ANOVA lengkap Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'p = 0,000' akibat pemotongan tiga desimal; tulis sebagai 'p < 0,001'.</p>
  </details>

  <details>
  <summary><h3>D. Kesepadanan matematis F = t² pada kasus khusus k = 2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ANOVA satu arah dengan dua kelompok identik persis dengan uji t dua sampel independen (varians sama).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi nilai t dan F pada k = 2 serta memverifikasi kesamaan nilai p dua sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada k = 2, df_antar = 1 dan df_dalam = n₁ + n₂ − 2</li>
    <li>Identitas distribusi: jika T ~ t(df), maka T² ~ F(1, df)</li>
    <li>Bukti F_hitung = t_hitung² dan p_F = p_{t, dua sisi}</li>
    <li>Keterbatasan: ANOVA tidak memperlihatkan tanda arah (+/−) sebelum melihat rata-rata</li>
    <li>Rujukan: Casella & Berger (2002), Bab 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t = (Ȳ₁ − Ȳ₂) / (s_p·√(1/n₁ + 1/n₂)); F = t² dengan (df₁, df₂) = (1, n₁+n₂−2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung statistik t dua sampel independen (varians sama). 2) Kuadratkan nilai t tersebut. 3) Bandingkan dengan keluaran F dari ANOVA satu arah pada data yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila perbandingan dua kelompok (n₁ = n₂ = 10, df = 18) menghasilkan t = −2,15 (dua sisi p = 0,0454), maka ANOVA satu arah pada data yang sama pasti menghasilkan F(1, 18) = (−2,15)² = 4,6225 dengan p = 0,0454. Latihan: Verifikasi nilai kritis F_{0,05}(1, 12) terhadap kuadrat dari t_{0,025}(12).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku tepat untuk uji t varians sama (Student); untuk varians tak sama berlaku kesepadanan dengan ANOVA Welch.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 16 (uji t) dengan Buku 25 (ANOVA).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ANOVA dua kelompok lebih kuat daripada uji t dua sisi padahal keduanya menghasilkan nilai p yang identik.</p>
  </details>

  <details>
  <summary><h3>E. Ukuran efek omnibus: η² (eta-kuadrat) dan ω² (omega-kuadrat)</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi statistik F dengan ukuran proporsi varians respons yang dijelaskan oleh faktor perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung η² dan ω² dari tabel ANOVA serta memahami mengapa ω² tidak mudah bias ke atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus η² = SSB / SST (analog R² pada regresi)</li>
    <li>Bias positif η² pada sampel kecil</li>
    <li>Rumus koreksi ω² = (SSB − df_antar·MSW) / (SST + MSW)</li>
    <li>Patokan kasar Cohen: kecil ≈ 0,01; sedang ≈ 0,06; besar ≈ 0,14</li>
    <li>Rujukan: Kutner dkk. (2005); Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η² proporsi varians sampel yang dijelaskan faktor; ω² estimasi tak bias proporsi varians populasi yang dijelaskan faktor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung η² = SSB/SST. 2) Hitung pembilang terkoreksi SSB − (k−1)·MSW; jika negatif tetapkan ω² = 0. 3) Bagi dengan SST + MSW untuk memperoleh ω².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (SSB = 63,33, SST = 93,33, df₁ = 2, MSW = 2,50): η² = 63,33/93,33 = 0,679 (67,9%), sedangkan ω² = (63,33 − 2×2,50)/(93,33 + 2,50) = 58,33/95,83 = 0,609 (60,9%) — keduanya menunjukkan efek sangat besar. Latihan: Hitung η² dan ω² pada data dengan F = 0,80 (SSB < df₁·MSW).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk ANOVA multi-faktor gunakan partial η² / generalized η² yang dibahas di Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Memenuhi rekomendasi pelaporan ukuran efek mendampingi nilai p di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai F = 12,67 dan p = 0,001 tanpa menyertakan seberapa besar proporsi keragaman yang dijelaskan perlakuan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Tabel ANOVA Lengkap dan Audit Output Perangkat Lunak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh komponen Bab 3–6 ke dalam satu tabel ANOVA baku, mengajarkan cara merekonstruksi tabel dari potongan informasi, serta memetakan perbedaan istilah antar-perangkat lunak.</p>

  <details>
  <summary><h3>A. Anatomi lima kolom baku tabel ANOVA satu arah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel baku: Sumber Keragaman, SS, df, MS, F, dan Nilai p beserta aturan penulisan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel ANOVA satu arah lengkap tanpa salah tempat baris maupun kolom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris: Antarkelompok (Between/Treatment), Dalam Kelompok (Within/Error), Total</li>
    <li>Kolom: SS, df, MS, F, nilai p</li>
    <li>Sel kosong logis pada baris Dalam Kelompok dan Total untuk kolom F/p</li>
    <li>Konsistensi jumlah angka desimal</li>
    <li>Rujukan: Montgomery (2012), Tabel 3.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ANOVA merangkum dekomposisi varians beserta hasil uji omnibus dalam satu tampilan terstruktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis tiga baris sumber ragam. 2) Isi SS dan df lalu verifikasi penjumlahannya ke baris Total. 3) Hitung MS = SS/df untuk baris 1 dan 2. 4) Hitung F = MSB/MSW dan nilai p pada baris 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel ANOVA Dataset A: Antarkelompok (SS = 63,33; df = 2; MS = 31,67; F = 12,67; p = 0,0011), Dalam Kelompok (SS = 30,00; df = 12; MS = 2,50), Total (SS = 93,33; df = 14). Latihan: Susun tabel rapi untuk Dataset B dari data mentah.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keluaran satu arah klasik; tabel ANOVA Welch hanya menampilkan F, df₁, df₂ pecahan, dan nilai p.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format standar keluaran seluruh latihan Bab 13–15 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi angka rata-rata atau rasio F pada baris Total.</p>
  </details>

  <details>
  <summary><h3>B. Merekonstruksi tabel ANOVA dari sel yang hilang</h3></summary>
  <p><strong>Catatan:</strong> Melatih penguasaan hubungan antar-kolom dengan memecahkan teka-teki tabel ANOVA yang sebagian angkanya kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi kembali setiap sel kosong tabel ANOVA menggunakan hubungan aljabar SS, df, MS, dan F.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan SST = SSB + SSW dan df_tot = df₁ + df₂</li>
    <li>Gunakan SS = MS × df untuk memulihkan jumlah kuadrat</li>
    <li>Gunakan MSB = F × MSW untuk memulihkan kuadrat tengah pembilang</li>
    <li>Verifikasi akhir konsistensi seluruh sel</li>
    <li>Rujukan: Montgomery (2012), soal Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima persamaan pengunci: SSB+SSW=SST; df₁+df₂=df_t; MSB=SSB/df₁; MSW=SSW/df₂; F=MSB/MSW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi baris atau kolom yang memiliki dua angka diketahui. 2) Hitung angka ketiga menggunakan identitas terkait. 3) Lanjutkan berantai hingga seluruh 8 sel numerik terisi. 4) Periksa silang F = MSB/MSW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui df₁ = 3, df_tot = 23, SSW = 100, dan F = 6,00. Maka df₂ = 23 − 3 = 20; MSW = 100/20 = 5,00; MSB = 6×5 = 30,00; SSB = 30×3 = 90,00; SST = 90 + 100 = 190,00. Latihan: Rekonstruksi tabel bila diketahui k = 5, N = 35, SST = 280, dan F = 4,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat memecahkan tabel bila kurang dari empat informasi independen diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan terpadu Bab 3–6 sebelum masuk ke uji diagnostik Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak MSW = MST ketika baris Dalam Kelompok kosong.</p>
  </details>

  <details>
  <summary><h3>C. Membaca variasi istilah output (R, Python, SPSS, Excel)</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan kamus istilah antar-perangkat lunak populer agar pembaca tidak bingung saat memindahkan analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan label keluaran ANOVA dari R, Python scipy/statsmodels, SPSS, dan Excel ke tabel baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Istilah 'Between Groups' (SPSS/Excel) = 'Factor/Treatment' (R/Montgomery)</li>
    <li>Istilah 'Within Groups' = 'Residuals' (R) = 'Error' (Minitab)</li>
    <li>Perbedaan kolom 'F crit' (Excel) vs 'Sig.' (SPSS) vs 'Pr(>F)' (R)</li>
    <li>Peringatan: SPSS menampilkan p=.000 untuk p<0,0005</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residuals/Error/Within Groups semuanya merujuk SSW dan MSW yang sama persis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari baris faktor perlakuan dan baris sisaan/error. 2) Pastikan kolom F dihitung dari rasio MS baris pertama terhadap baris kedua. 3) Salin nilai p eksak, atau tulis p < 0,001 bila terpotong 0,000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Excel Data Analysis, baris 'Between Groups' memuat SS = 63,33, df = 2, MS = 31,67, F = 12,67, P-value = 0,0011, F crit = 3,885; pada R `aov()`, baris yang sama berlabel nama variabel faktor dan baris kedua berlabel 'Residuals'. Latihan: Padankan satu screenshot output SPSS ke format pelaporan APA.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan keluaran standar, bukan tutorial pemrograman baris per baris.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah pembaca memvalidasi hitungan manual Bab 13–14 terhadap software.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap baris 'Corrected Total' di SPSS berbeda dengan 'Total' di Excel padahal keduanya merujuk SST = Σ(Y−Ȳ_··)².</p>
  </details>

  <details>
  <summary><h3>D. Menghitung selisih rata-rata dan SK tiap kelompok di samping tabel</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan tabel statistik deskriptif per kelompok (n_i, Ȳ_i·, s_i, SK 95%) agar tabel ANOVA punya makna praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel pendamping deskriptif dan menghitung selang kepercayaan rata-rata kelompok menggunakan MSW.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang kepercayaan rata-rata kelompok i memakai s_p = √MSW dan df₂ = N − k</li>
    <li>Rumus SK 95%: Ȳ_i· ± t_{df₂; 0,975}·√(MSW/n_i)</li>
    <li>Alasan memakai MSW lebih presisi daripada s_i lokal bila homoskedastis</li>
    <li>Manfaat menampilkan n_i, mean, SD, dan SK 95% secara paralel</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 16.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_{df₂; 0,975} kuantil t dua sisi dengan derajat bebas df₂ = N − k; SE_i = √(MSW / n_i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n_i, Ȳ_i·, dan s_i masing-masing kelompok. 2) Hitung SE_i = √(MSW/n_i). 3) Kalikan dengan t_{df₂; 0,975} untuk memperoleh batas bawah–atas tiap rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (MSW = 2,50, df₂ = 12, n = 5, t_{12; 0,975} = 2,179), setengah lebar SK 95% adalah 1,541 menit. Maka SK 95% untuk Metode 2 (Ȳ = 19) adalah [17,46; 20,54] menit. Latihan: Hitung SK 95% untuk Metode 1 dan Metode 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang ini berlaku untuk satu rata-rata individual, belum disesuaikan untuk perbandingan simultan antar-pasangan (lihat Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan pelaporan praktis Bab 11 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan sedikit tumpang tindih antara SK 95% dua kelompok sebagai bukti pasti keduanya tidak berbeda signifikan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi cepat sebelum lanjut ke uji tindak lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan gerbang: periksa asumsi dan pastikan hasil omnibus F signifikan sebelum menjalankan uji Tukey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan protokol verifikasi tiga langkah sebelum membaca perbandingan berpasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: Aditivitas tabel (SSB+SSW=SST, df₁+df₂=df_t)</li>
    <li>Cek 2: Kepatuhan asumsi diagnostik sisaan (Bab 8)</li>
    <li>Cek 3: Keputusan omnibus F(df₁, df₂) pada taraf α</li>
    <li>Kapan uji kontras terencana tetap boleh jalan meski omnibus F belum signifikan</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji gerbang omnibus mensyaratkan penolakan H₀ global sebelum melakukan eksplorasi seluruh pasangan post-hoc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Validasi angka tabel ANOVA. 2) Periksa plot sisaan serta homogenitas varians. 3) Bila F tidak signifikan, hentikan eksplorasi pasangan post-hoc (kecuali ada kontras terencana a priori).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila tabel ANOVA memberikan F(3, 20) = 1,42 (p = 0,266), langsung menjalankan 6 uji Tukey untuk 'mencari pasangan yang kebetulan signifikan' melanggar prosedur standar dan memicu risiko positif palsu. Latihan: Jelaskan pengecualian untuk satu kontras a priori spesifik yang ditulis di protokol.</p>
  <h4>Batas Cakupan</h4>
  <p>Perdebatan khusus mengenai perlu-tidaknya uji gerbang sebelum Tukey dirujuk ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung menuju Bab 8 (Asumsi) dan Bab 9 (Uji Tindak Lanjut).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan uji post-hoc LSD/Tukey pada hasil ANOVA yang tidak signifikan (p > 0,05).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Asumsi ANOVA Satu Arah dan Alternatif Tahan Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah ketiga asumsi klasik (independensi, normalitas sisaan, homogenitas varians), cara mendiagnosis pelanggarannya secara grafis maupun uji formal, serta langkah alternatif Welch ANOVA ketika varians tidak sama.</p>

  <details>
  <summary><h3>A. Asumsi independensi pengamatan dan dampak pelanggarannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa independensi adalah asumsi terpenting karena pelanggarannya paling parah merusak taraf nyata α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ancaman ketidakbebasan data (pengukuran berulang, klaster, urutan waktu) dan melihatnya di plot sisaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber ketidakbebasan: subjek sama diukur ulang, siswa dalam kelas yang sama, urutan waktu mesin</li>
    <li>Dampak autokorelasi positif terhadap pembengkakan galat Tipe I</li>
    <li>Pemeriksaan grafis: plot sisaan terhadap urutan waktu pengambilan data</li>
    <li>Peran randomisasi dari Buku 24 dalam menjaga independensi</li>
    <li>Rujukan: Montgomery (2012), Bab 3.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>e_ij = Y_ij − Ȳ_i· adalah sisaan pengamatan; plot run-order memeriksa pola korelasi berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tinjau rancangan pengumpulan data (bukan hanya angka). 2) Buat plot sisaan e_ij pada sumbu tegak vs urutan waktu pada sumbu datar. 3) Bila tampak tren atau gelombang panjang, curigai korelasi berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran kualitas cat dilakukan berurutan pada pagi, siang, dan sore tanpa pengacakan sehingga sisaan pagi selalu negatif dan sore selalu positif akibat perubahan kelembapan ruang. Pelanggaran ini membuat MSW terlalu kecil semu dan α membengkak. Latihan: Jelaskan mengapa menggandakan jumlah foto dari 5 tanaman yang sama tidak setara 10 sampel bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan deret waktu dan model campuran bertingkat berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil syarat rancangan acak dari Buku 24 sebagai prasyarat mutlak ANOVA satu arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa ukuran sampel besar (n > 30) menyembuhkan pelanggaran independensi.</p>
  </details>

  <details>
  <summary><h3>B. Asumsi normalitas sisaan (bukan data mentah gabungan)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah populer: yang diuji normalitasnya adalah sisaan e_ij di dalam kelompok, bukan gabungan seluruh Y_ij.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai normalitas sisaan melalui plot Q–Q dan uji Shapiro–Wilk serta mengetahui batas ketahanan (robustness) ANOVA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa gabungan data Y_ij bisa tampak bimodal padahal tiap kelompok normal</li>
    <li>Inspeksi plot normal Q–Q pada sisaan terstandar</li>
    <li>Uji formal Shapiro–Wilk (1965) dengan kehati-hatian pada n besar</li>
    <li>Ketahanan uji F terhadap penyimpangan normalitas ringan bila n seimbang dan ≥ 15–20/kelompok</li>
    <li>Rujukan: Shapiro & Wilk (1965); Montgomery (2012), Bab 3.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W adalah statistik uji Shapiro–Wilk; e_ij = Y_ij − Ȳ_i· adalah sisaan yang diperiksa normalitasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung sisaan e_ij = Y_ij − Ȳ_i· untuk seluruh N observasi. 2) Buat plot normal Q–Q dan periksa penyimpangan di ekor. 3) Lengkapi dengan uji Shapiro–Wilk pada n kecil/sedang. 4) Jika sangat miring/berekor berat, pertimbangkan transformasi atau Kruskal–Wallis (Buku 30).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A dengan perbedaan rata-rata besar antar-metode (14, 19, 16), histogram gabungan bisa tampak berpunuk dua. Namun pemeriksaan sisaan e_ij ([−2, −1, 0, +1, +2] di tiap kelompok) menunjukkan sebaran simetris sempurna! Latihan: Mengapa Shapiro–Wilk bisa memberi p = 0,01 pada n = 500 padahal plot Q–Q hampir lurus sempurna?</p>
  <h4>Batas Cakupan</h4>
  <p>Uji nonparametrik pengganti (Kruskal–Wallis) diuraikan tuntas pada Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemeriksaan diagnostik sebelum melangkah ke uji homogenitas varians di Subbab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji normalitas pada kolom Y mentah tanpa memisahkan kelompok perlakuan sehingga salah menyimpulkan data tidak normal.</p>
  </details>

  <details>
  <summary><h3>C. Asumsi homogenitas varians: uji Levene dan Brown–Forsythe</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan uji ketahanan varians berbasis deviasi terhadap median (Brown–Forsythe, 1974) sebagai alternatif lebih aman dari Bartlett.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan dan membaca uji Levene/Brown–Forsythe serta plot sisaan vs nilai prediksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot Residuals vs Fitted: mendeteksi pola corong (heteroskedastisitas)</li>
    <li>Keterbatasan uji Bartlett yang sangat peka terhadap non-normalitas</li>
    <li>Uji Brown–Forsythe (1974): ANOVA satu arah pada |Y_ij − median_i|</li>
    <li>Aturan praktis kasar: rasio s_maks/s_min ≤ 2 saat desain seimbang</li>
    <li>Rujukan: Brown & Forsythe (1974), JASA 69(346):364–367</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>z_ij = |Y_ij − M_i| adalah simpangan mutlak terhadap median kelompok ke-i; uji Brown–Forsythe menguji kesamaan rata-rata z_ij antar-kelompok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat plot e_ij vs Ȳ_i· untuk mengecek lebar pita vertikal. 2) Hitung z_ij = |Y_ij − median_i|. 3) Jalankan uji F satu arah pada z_ij. 4) Bila p < 0,05 atau rasio s_maks/s_min jauh > 2 pada desain tak seimbang, beralih ke Welch ANOVA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila tiga kelompok punya varians [1, 16, 4] dengan n = 5/kelompok, rasio simpangan baku s_maks/s_min = 4/1 = 4,0 (jauh di atas 2!). Hal ini memicu bendera merah heteroskedastisitas sehingga ANOVA klasik tidak aman. Latihan: Mengapa uji varians formal pada sampel besar bisa menolak H₀ hanya karena perbedaan varians yang secara praktis tidak berbahaya?</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi penuh uji Bartlett dan uji varians dua sampel berada di cakupan Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pemicu langsung penggunaan transformasi (Subbab 8.D) atau Welch ANOVA (Subbab 8.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ANOVA klasik selalu aman ketika varians berbeda asal ukuran sampel besar — padahal pada n_i tak seimbang α bisa melonjak drastis.</p>
  </details>

  <details>
  <summary><h3>D. Transformasi penstabil varians (log, akar kuadrat)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan transformasi matematis seperti log(Y) atau √Y dapat memulihkan homogenitas varians dan normalitas sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih transformasi yang tepat sesuai pola hubungan antara simpangan baku s_i dan rata-rata Ȳ_i·.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola s_i ∝ Ȳ_i· (data konsentrasi/pendapatan) → gunakan log(Y)</li>
    <li>Pola s_i ∝ √Ȳ_i· (data cacah Poisson) → gunakan √Y atau √(Y+0,5)</li>
    <li>Pola proporsi [0, 1] → gunakan arcsin(√p)</li>
    <li>Wajib menafsirkan ulang hasil transformasi log sebagai rasio/persen perubahan</li>
    <li>Rujukan: Montgomery (2012), Bab 3.4.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Box–Cox umum: Y^(λ) = (Y^λ − 1)/λ untuk λ ≠ 0 dan ln(Y) untuk λ = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Plot log(s_i) terhadap log(Ȳ_i·) untuk menaksir kemiringan b. 2) Pilih transformasi dengan eksponen λ ≈ 1 − b (b=1 → log; b=0,5 → akar). 3) Ulangi ANOVA dan periksa ulang plot sisaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran kadar bakteri pada 3 media menunjukkan rata-rata [10, 100, 1000] dengan simpangan baku [2, 20, 200] (rasio konstan s/Ȳ = 0,20). Transformasi ln(Y) langsung menyamakan simpangan baku ketiga kelompok di sekitar 0,20. Latihan: Transformasi mana yang cocok jika data berupa jumlah cacat per meter kain?</p>
  <h4>Batas Cakupan</h4>
  <p>Bila tujuan utamanya perbandingan rata-rata skala asli tanpa transformasi, utamakan Welch ANOVA (Subbab 8.E).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi penanganan pelanggaran asumsi selain uji nonparametrik Buku 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan selisih rata-rata pada skala ln(Y) sebagai selisih satuan asli alih-alih rasio geometris.</p>
  </details>

  <details>
  <summary><h3>E. ANOVA Welch (1951) ketika asumsi varians sama dilanggar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alternatif parametrik modern yang tidak mensyaratkan homogenitas varians antar-kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mekanisme pembobotan w_i = n_i/s_i² pada ANOVA Welch dan kapan memakainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot kelompok w_i = n_i / s_i² memberi pengaruh lebih besar pada kelompok presisi tinggi</li>
    <li>Rata-rata tertimbang Ȳ_w = Σ w_i Ȳ_i / Σ w_i</li>
    <li>Derajat bebas penyebut efektif df₂ pecahan (aproksimasi Welch–Satterthwaite)</li>
    <li>Pasangan uji tindak lanjut yang sesuai: Games–Howell (1976)</li>
    <li>Rujukan: Welch (1951), Biometrika 38(3/4):330–336</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>w_i = n_i/s_i²; W = Σ w_i; Λ = Σ (1 − w_i/W)² / (n_i − 1); df₂ = (k² − 1) / (3Λ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung w_i = n_i/s_i² dan W = Σ w_i. 2) Hitung rata-rata tertimbang Ȳ_w. 3) Hitung pembilang Q = Σ w_i(Ȳ_i − Ȳ_w)²/(k−1) dan faktor koreksi penyebut. 4) Evaluasi F_Welch terhadap sebaran F(k−1, df₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tiga kelompok tak homogen (n = 5 semua; Ȳ = [10, 13, 16]; s = [1, 4, 2]), diperoleh w = [5; 0,3125; 1,25], W = 6,5625, Ȳ_w = 11,29, sehingga F_Welch = 16,78 dengan df = (2; 6,59) dan p = 0,0026 (sangat signifikan!). Latihan: Jelaskan mengapa kelompok 1 dengan s = 1 memperoleh bobot 16 kali lipat dari kelompok 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk analisis tindak lanjut setelah Welch ANOVA wajib gunakan Games–Howell, bukan Tukey HSD klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji t Welch (Buku 16) untuk kasus k ≥ 3 kelompok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan hasil Welch ANOVA yang lolos karena heteroskedastisitas dengan uji lanjutan Tukey HSD yang mengasumsikan varians sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Uji Tindak Lanjut (Post-Hoc) dan Kontrol Galat Keluarga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur resmi untuk mengetahui pasangan kelompok mana saja yang berbeda setelah uji omnibus F menolak H₀, termasuk Tukey HSD, Tukey–Kramer, Bonferroni, Scheffé, Dunnett, dan Games–Howell.</p>

  <details>
  <summary><h3>A. Mengapa diperlukan uji lanjutan khusus pasca-ANOVA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan kesimpulan omnibus F yang belum menunjuk pasangan kelompok tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan antara pertanyaan perbandingan terencana (a priori) dan perbandingan eksploratori seluruh pasangan (post-hoc).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penolakan H₀ hanya menyatakan minimal ada satu perbedaan</li>
    <li>Konsep laju galat per perbandingan (PCER) vs per keluarga (FWER)</li>
    <li>Perbedaan kontras terencana sebelum data vs uji post-hoc pasca-F</li>
    <li>Kritik terhadap Fisher LSD tanpa proteksi saat k ≥ 4</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5; Tukey (1949)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FWER = P(sedikitnya satu positif palsu di seluruh m perbandingan keluarga uji).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan F omnibus signifikan pada α = 0,05. 2) Identifikasi apakah ingin menguji semua pasangan, hanya vs kontrol, atau kontras umum. 3) Pilih prosedur pengendali FWER yang paling berdaya untuk kebutuhan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (F = 12,67, p = 0,0011), kita tahu tidak semua metode sama, tetapi apakah (1 vs 2), (1 vs 3), dan (2 vs 3) semuanya berbeda? Di sinilah uji tindak lanjut diperlukan untuk menjawab secara terkendali. Latihan: Tentukan prosedur paling hemat daya jika peneliti hanya ingin membandingkan 3 obat baru terhadap 1 plasebo.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kendali FDR (Benjamini–Hochberg) untuk ratusan perbandingan berada di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melangkah tepat setelah gerbang validasi Bab 7 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih uji yang sangat konservatif seperti Scheffé ketika tujuannya hanya membandingkan pasangan sederhana sehingga perbedaan nyata gagal terdeteksi.</p>
  </details>

  <details>
  <summary><h3>B. Uji Tukey HSD (1949) untuk ukuran sampel seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ambang beda jujur signifikan (HSD) berbasis distribusi rentang terstudentisasi q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai HSD dan menentukan pasangan mana saja yang berbeda signifikan dengan FWER ≤ α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan distribusi studentized range q_α(k, df₂)</li>
    <li>Rumus ambang: HSD = q_α(k, df₂) · √(MSW / n)</li>
    <li>Aturan keputusan: tolak H₀: μ_i = μ_j bila |Ȳ_i − Ȳ_j| ≥ HSD</li>
    <li>Keunggulan daya dibanding Bonferroni untuk seluruh pasangan</li>
    <li>Rujukan: Tukey (1949), Biometrics 5(2):99–114</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>q_α(k, df₂) adalah kuantil atas distribusi rentang terstudentisasi untuk k kelompok dan df₂ = N − k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari nilai q_{0,05}(k, df₂) dari tabel atau scipy. 2) Hitung SE_HSD = √(MSW/n) (perhatikan: bukan √(2·MSW/n)!). 3) Kalikan q × SE_HSD. 4) Bandingkan semua |Ȳ_i − Ȳ_j| dengan HSD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (k = 3, n = 5, df₂ = 12, MSW = 2,50), q_{0,05}(3, 12) = 3,773, sehingga HSD = 3,773×√(2,50/5) = 2,668 menit. Selisih rata-rata: |19−14| = 5,00 (signifikan!), |19−16| = 3,00 (signifikan!), |16−14| = 2,00 (tidak signifikan). Latihan: Hitung HSD untuk k = 4, n = 5, df₂ = 16, MSW = 2,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus dasar mensyaratkan n₁ = n₂ = … = n_k dan homogenitas varians; untuk n tak sama gunakan Tukey–Kramer (Subbab 9.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur andalan pada soal cerita Bab 15 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 2 di dalam akar √(2·MSW/n) saat menghitung Tukey HSD sehingga ambang terlalu besar √2 kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Penyesuaian Tukey–Kramer untuk ukuran sampel tak seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghitung ambang beda signifikan khusus bagi tiap pasangan (i, j) ketika n_i ≠ n_j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung HSD_{ij} yang spesifik untuk pasangan berlainan ukuran sampel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan dibanding Tukey klasik: setiap pasangan punya ambang sendiri</li>
    <li>Rumus tepat Tukey–Kramer: HSD_{ij} = q_α(k, df₂) · √[(MSW/2)·(1/n_i + 1/n_j)]</li>
    <li>Bukti reduksi ke Tukey klasik saat n_i = n_j = n</li>
    <li>Bukti empiris bahwa Tukey–Kramer bersifat sedikit konservatif namun menjaga FWER ≤ α</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>1/2·(1/n_i + 1/n_j) adalah kebalikan dari rata-rata harmonik pasangan ukuran sampel (n_i, n_j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil q_α(k, df₂). 2) Untuk setiap pasangan (i, j), hitung SE_{ij} = √[(MSW/2)·(1/n_i + 1/n_j)]. 3) Bandingkan |Ȳ_i − Ȳ_j| terhadap q_α × SE_{ij}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila k = 3, df₂ = 12, MSW = 2,50, q = 3,773, untuk pasangan dengan n₁ = 4 dan n₂ = 8: HSD₁₂ = 3,773×√[1,25×(1/4+1/8)] = 3,773×0,6847 = 2,583. Pasangan yang berukuran lebih besar akan punya ambang lebih sempit. Latihan: Verifikasi bahwa saat n₁ = n₂ = 5, rumus tepat tereduksi menjadi 2,668.</p>
  <h4>Batas Cakupan</h4>
  <p>Tetap mensyaratkan homogenitas varians antar-kelompok.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.B untuk data lapangan dengan sebagian observasi hilang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti n dengan rata-rata aritmetika (n_i+n_j)/2 alih-alih memakai bentuk harmonik (1/n_i + 1/n_j)/2.</p>
  </details>

  <details>
  <summary><h3>D. Koreksi Bonferroni untuk perbandingan terfokus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan penyesuaian α* = α/m yang sederhana, fleksibel, dan berlaku tanpa harus memakai tabel q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih kritis Bonferroni dan membandingkan ketajamannya terhadap Tukey HSD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian taraf nyata α* = α / m (m = banyaknya perbandingan yang diinginkan)</li>
    <li>Rumus batas: B = t_{df₂; 1−α/(2m)} · √(MSW·(1/n_i + 1/n_j))</li>
    <li>Keunggulan Bonferroni saat jumlah perbandingan m jauh lebih kecil dari C(k,2)</li>
    <li>Sifat terlalu konservatif saat seluruh pasangan pada k besar diuji</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_{df₂; 1−α/(2m)} kuantil t dua sisi dengan taraf nyata per uji yang telah dibagi m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan banyaknya perbandingan terencana m. 2) Cari kuantil t pada ekor α/(2m) dan df₂. 3) Kalikan dengan √(MSW·(1/n_i + 1/n_j)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (k = 3, m = 3 pasangan, n = 5, df₂ = 12, MSW = 2,50), t_{12; 1−0,05/6} = 2,779, sehingga batas Bonferroni B = 2,779×√(2,50×0,4) = 2,779 — sedikit lebih lebar (kurang tajam) dibanding Tukey HSD (2,668). Latihan: Bandingkan batas Bonferroni vs Tukey untuk m = 6 pasangan pada k = 4, n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dibahas varian bertahap Holm–Bonferroni secara mendalam di luar catatan umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap Tukey HSD (Subbab 9.B) dan Scheffé (Subbab 9.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai t_{df₂; 1−α/m} satu ekor saat seharusnya uji perbandingan dua arah memakai α/(2m).</p>
  </details>

  <details>
  <summary><h3>E. Metode Scheffé untuk kontras linier umum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan prosedur paling fleksibel yang melindungi FWER untuk semua kombinasi linier rata-rata (kontras) tak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kritis Scheffé untuk kontras sederhana maupun majemuk (misal rata-rata dua metode vs kontrol).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kontras linier L = Σ c_i μ_i dengan syarat Σ c_i = 0</li>
    <li>Batas kritis Scheffé: S = √[(k−1)·F_α(k−1, df₂) · MSW · Σ(c_i²/n_i)]</li>
    <li>Fleksibilitas mutlak: aman dipakai bahkan untuk kontras yang muncul setelah melihat data</li>
    <li>Biaya konservatisme tinggi bila dipakai hanya untuk pasangan sederhana</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c_i adalah koefisien kontras (Σ c_i = 0); estimasi L̂ = Σ c_i Ȳ_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan koefisien kontras c_i dan pastikan Σ c_i = 0. 2) Hitung L̂ = Σ c_i Ȳ_i. 3) Hitung ambang S = √[(k−1)·F_α·MSW·Σ(c_i²/n_i)]. 4) Tolak H₀: L = 0 bila |L̂| ≥ S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (k = 3, df₂ = 12, F_kritis = 3,885, MSW = 2,50), untuk pasangan sederhana (c = [−1, 1, 0]), batas Scheffé adalah S = √(2×3,885×2,50×0,4) = 2,788 — lebih lebar daripada Tukey (2,668). Namun untuk kontras gabungan 'Metode 2 vs rata-rata (1 & 3)' (c = [−0,5; 1; −0,5]), L̂ = 19 − 15 = 4,00 dan S = √(2×3,885×2,50×0,3) = 2,414 (signifikan!). Latihan: Evaluasi kontras (1 & 2) vs 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dianjurkan untuk perbandingan berpasangan murni ketika Tukey HSD sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi portofolio uji lanjut untuk hipotesis majemuk.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien (k−1) di depan F_kritis sehingga batas Scheffé terlalu sempit.</p>
  </details>

  <details>
  <summary><h3>F. Dunnett (kontrol) dan Games–Howell (varians tak sama)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum dua pilihan spesialis yang paling sering dibutuhkan di laboratorium dan riset lapangan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih uji Dunnett saat membandingkan perlakuan terhadap kontrol, atau Games–Howell saat varians tidak homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Dunnett: membandingkan k−1 perlakuan hanya melawan 1 kelompok kontrol (m = k−1)</li>
    <li>Keunggulan daya Dunnett karena tidak membuang anggaran α pada pasangan antar-perlakuan</li>
    <li>Uji Games–Howell (1976): tidak menuntut varians sama maupun n sama</li>
    <li>Menggunakan SE lokal √(s_i²/n_i + s_j²/n_j) dan derajat bebas Welch–Satterthwaite per pasangan</li>
    <li>Rujukan: Games & Howell (1976); Montgomery (2012), Bab 3.5.7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Games–Howell memakai kuantil q_α(k, df_{ij}) pada SE pasangan lokal tanpa memakai MSW gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika seluruh pertanyaan riset berpusat pada 'dibanding kontrol', pilih Dunnett. 2) Jika uji Brown–Forsythe menolak homogenitas varians (dan memakai Welch ANOVA), pilih Games–Howell. 3) Selain kedua kasus itu, utamakan Tukey HSD / Tukey–Kramer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eksperimen 4 dosis obat baru melawan 1 plasebo (k = 5), Tukey mengendalikan 10 pasangan, sedangkan Dunnett cukup mengendalikan 4 pasangan melawan plasebo sehingga daya deteksinya lebih tinggi. Bila simpangan baku antar-dosis sangat timpang (s = 1 sampai s = 5), Games–Howell menjadi pilihan paling aman. Latihan: Tentukan pasangan metode omnibus + post-hoc terbaik untuk 3 kasus lapangan berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel konstanta kritis Dunnett khusus dan derivasi penuh df_{ij} Games–Howell dihitung memakai perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan peta lengkap pemilihan uji tindak lanjut sebelum mempraktikkannya di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan Games–Howell padahal varians homogen dan sampel sangat kecil (n < 6), atau menjalankan Tukey HSD saat varians sangat berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan Pasangan Kelompok secara Sistematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah hasil uji Tukey HSD menjadi pelaporan yang mudah dibaca: selang kepercayaan simultan, tabel matriks selisih, serta notasi huruf kompak (compact letter display).</p>

  <details>
  <summary><h3>A. Menyusun daftar seluruh m = k(k−1)/2 pasangan</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi semua kombinasi pasangan unik agar tidak ada yang terlewat maupun terhitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar seluruh pasangan perbandingan secara terurut dari selisih terbesar ke terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus cacah pasangan unik C(k, 2) = k(k−1)/2</li>
    <li>Pengurutan rata-rata kelompok Ȳ_(1) ≥ Ȳ_(2) ≥ … ≥ Ȳ_(k)</li>
    <li>Menghitung selisih mutlak |Ȳ_i − Ȳ_j| untuk setiap pasangan</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih rata-rata berpasangan D_{ij} = Ȳ_i − Ȳ_j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan rata-rata kelompok dari tertinggi ke terendah. 2) Susun pasangan (i, j) dengan i < j. 3) Hitung D_{ij} = Ȳ_i − Ȳ_j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A terurut: Metode 2 (19,0), Metode 3 (16,0), Metode 1 (14,0). Ada tepat 3 pasangan: (2 vs 1) = +5,0; (2 vs 3) = +3,0; (3 vs 1) = +2,0. Latihan: Susun seluruh 6 pasangan terurut untuk 4 rata-rata kelompok [20, 27, 32, 29].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pasangan sederhana dua kelompok; kontras lebih dari dua kelompok ada di Bab 9 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil ambang HSD dari Bab 9 Subbab B untuk langsung diterapkan pada tiap pasangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan pasangan (1 vs 2) dan (2 vs 1) sebagai dua uji berbeda sehingga menggelembungkan jumlah perbandingan.</p>
  </details>

  <details>
  <summary><h3>B. Membangun selang kepercayaan simultan Tukey HSD</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi nilai kritis HSD menjadi batas bawah dan batas atas untuk setiap selisih rata-rata (μ_i − μ_j).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SK simultan 95% bagi tiap pasangan dan menentukan signifikansinya dari posisi angka nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus SK simultan: (Ȳ_i − Ȳ_j) ± HSD</li>
    <li>Kaidah keputusan: pasangan berbeda signifikan bila 0 tidak berada di dalam SK</li>
    <li>Menilai besaran praktis dari batas bawah dan batas atas SK</li>
    <li>Perbedaan makna SK simultan (95% keluarga) vs SK individual (t biasa)</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SK_simultan(μ_i − μ_j) = [(Ȳ_i − Ȳ_j) − HSD; (Ȳ_i − Ȳ_j) + HSD].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung selisih D_{ij} = Ȳ_i − Ȳ_j. 2) Kurangi dan tambahkan HSD = q·√(MSW/n). 3) Cek apakah kedua ujung bertanda sama (tidak melintasi 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (HSD = 2,668 menit): Metode 2−1 = 5,00 ± 2,67 = [2,33; 7,67] (signifikan); Metode 2−3 = 3,00 ± 2,67 = [0,33; 5,67] (signifikan); Metode 3−1 = 2,00 ± 2,67 = [−0,67; 4,67] (tidak signifikan). Latihan: Susun SK simultan 95% untuk ketiga pasangan Dataset D (Bab 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Bila ukuran sampel tak seimbang, ganti HSD tunggal dengan HSD_{ij} Tukey–Kramer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pelaporan paling informatif di Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan 'μ₃ = μ₁ terbukti persis sama' hanya karena SK [−0,67; 4,67] memuat angka 0.</p>
  </details>

  <details>
  <summary><h3>C. Membuat notasi huruf kompak (compact letter display)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan konvensi huruf (a, b, c) yang lazim dipakai jurnal pertanian, teknik, dan pangan untuk menandai kelompok yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan kode huruf kelompok yang benar sehingga dua kelompok berbagi huruf yang sama berarti tidak berbeda signifikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan baku: rata-rata yang berbagi huruf yang sama tidak berbeda nyata pada α</li>
    <li>Penggunaan huruf gabungan (ab) untuk kelompok perantara yang tidak berbeda dari keduanya</li>
    <li>Mengapa contoh Dataset A menghasilkan: Metode 2 (a), Metode 3 (b), Metode 1 (b)</li>
    <li>Menghindari salah baca huruf akibat salah urut rata-rata</li>
    <li>Rujukan: Montgomery (2012), metode garis bawah/huruf Tukey</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CLD (Compact Letter Display) memetakan hasil uji pasangan majemuk ke label huruf pada tabel rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan rata-rata dari tertinggi ke terendah. 2) Beri huruf 'a' pada kelompok tertinggi dan semua kelompok yang selisihnya < HSD dengannya. 3) Mulai huruf 'b' pada kelompok tertinggi berikutnya yang belum terhubungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (HSD = 2,668): Metode 2 (19,0) berbeda dari 3 (16,0) dan 1 (14,0), sedangkan 3 dan 1 tidak berbeda (selisih 2,00 < 2,668). Jadi notasi hurufnya: Metode 2 = 'a'; Metode 3 = 'b'; Metode 1 = 'b'. Latihan: Tentukan notasi huruf untuk tiga rata-rata [20, 18, 16] bila HSD = 2,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi huruf mudah disalahpahami pembaca awam; selalu sertakan catatan kaki penjelas dan nilai p/SK.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan komunikasi antara tabel hitungan Tukey dan laporan naskah Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kelompok 'a' dan 'ab' berbeda signifikan padahal keduanya berbagi huruf 'a'.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung ukuran efek berpasangan (Cohen's d dengan s_p)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar jarak antar-pasangan dalam satuan simpangan baku galat gabungan s_p = √MSW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung Cohen's d antar-pasangan menggunakan pembagi √MSW agar konsisten dengan model ANOVA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus d_{ij} = (Ȳ_i − Ȳ_j) / √MSW</li>
    <li>Keunggulan memakai √MSW ketimbang simpangan baku pasangan lokal saja</li>
    <li>Patokan interpretasi Cohen: 0,2 (kecil), 0,5 (sedang), 0,8 (besar)</li>
    <li>Menyandingkan d_{ij} dengan SK simultan Tukey</li>
    <li>Rujukan: Kutner dkk. (2005); Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d_{ij} = (Ȳ_i − Ȳ_j) / √MSW; s_p = √MSW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil selisih rata-rata D_{ij}. 2) Bagi dengan simpangan baku gabungan s_p = √MSW. 3) Interpretasikan dalam konteks domain nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (s_p = 1,581 menit), pasangan 2 vs 1 memiliki d = 5,00/1,581 = 3,16 (efek sangat besar), sementara 2 vs 3 memiliki d = 1,90 dan 3 vs 1 memiliki d = 1,26. Latihan: Hitung d untuk seluruh pasangan Dataset E (Bab 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan d_{ij} berbasis MSW hanya sah bila varians kelompok relatif homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran efek omnibus (η², ω²) dari Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung d menggunakan simpangan baku total seluruh data alih-alih simpangan baku dalam kelompok √MSW.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan grafik interval Tukey vs grafik rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca plot interval selisih rata-rata yang disediakan perangkat lunak modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung menentukan pasangan signifikan dan arah keunggulannya dari grafik interval Tukey.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis referensi vertikal putus-putus pada x = 0</li>
    <li>Batang interval yang tidak menyentuh garis 0 = signifikan</li>
    <li>Membaca lebar seragam seluruh batang pada desain seimbang</li>
    <li>Mengenali ketidaksimetrian lebar batang pada Tukey–Kramer (n tak sama)</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik Tukey memplot estimasi titik D_{ij} beserta rentang SK simultan pada sumbu horizontal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Temukan garis vertikal nol. 2) Identifikasi seluruh interval yang sepenuhnya di kanan nol atau sepenuhnya di kiri nol. 3) Periksa jarak ujung interval terdekat ke nol sebagai ukuran ketegasan efek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada grafik Tukey Dataset A, batang (2−1) berada di [2,33; 7,67] dan batang (2−3) di [0,33; 5,67] — keduanya sepenuhnya di kanan garis 0. Batang (3−1) melintasi 0 di [−0,67; 4,67]. Latihan: Jelaskan pasangan mana yang punya margin signifikansi paling tipis dari ketiga batang tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik tidak menunjukkan apakah asumsi homogenitas varians terpenuhi; selalu cek Bab 8 terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan perbandingan berpasangan sebelum masuk ke pelaporan ilmiah Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dua interval batang yang panjangnya berbeda pasti menandakan kesalahan rumus pada Tukey–Kramer.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Menafsirkan dan Melaporkan Hasil ANOVA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan narasi hasil statistik yang jernih, lengkap, sesuai konvensi ilmiah, dan membedakan signifikansi statistik dari kepentingan praktis di lapangan.</p>

  <details>
  <summary><h3>A. Templat kalimat pelaporan ANOVA satu arah berstandar APA</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur kalimat baku yang memuat statistik F, df₁, df₂, nilai p, ukuran efek, dan hasil uji lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis satu paragraf hasil ANOVA satu arah yang lengkap dan dapat diaudit pembaca lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib: desain, deskriptif (M, SD), F(df₁, df₂), p, η²/ω², uji post-hoc</li>
    <li>Aturan pembulatan desimal konsisten</li>
    <li>Contoh kalimat untuk hasil signifikan dan hasil tidak signifikan</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format standar: F(df₁, df₂) = X,XX, p = 0,XXX, η² = 0,XX (atau ω² = 0,XX).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebutkan uji dan variabel. 2) Laporkan hasil omnibus F lengkap dengan df dan ukuran efek. 3) Jika signifikan, laporkan hasil Tukey HSD beserta SK 95% dan arah selisih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Analisis varians satu arah menunjukkan perbedaan waktu perakitan yang signifikan antar-tiga metode, F(2, 12) = 12,67, p = 0,0011, η² = 0,679 (ω² = 0,609). Uji lanjut Tukey HSD mengonfirmasi Metode 2 (M = 19,0; SD = 1,58) membutuhkan waktu lebih lama dibanding Metode 1 (M = 14,0; selisih +5,00 menit, SK 95% [2,33; 7,67]) dan Metode 3 (M = 16,0; selisih +3,00 menit, SK 95% [0,33; 5,67]).' Latihan: Tulis paragraf serupa untuk hasil tidak signifikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian gaya kutipan spesifik jurnal (IEEE, Nature, APA ed. 7) dapat berbeda tipis pada tanda baca.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keluaran Bab 7 (tabel ANOVA) dan Bab 10 (SK Tukey) menjadi narasi siap terbit.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis 'ANOVA signifikan (p < 0,05)' tanpa menyebutkan nilai F, derajat bebas, arah efek, maupun hasil uji lanjut.</p>
  </details>

  <details>
  <summary><h3>B. Signifikansi statistik vs kepentingan praktis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan situasi ketika p < 0,05 dihasilkan oleh sampel raksasa tetapi selisih antar-kelompok terlampau kecil untuk berguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nilai p kecil akibat n besar dari manfaat nyata dalam satuan operasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh N sangat besar terhadap kenaikan F walau efek mentah tetap</li>
    <li>Evaluasi batas manfaat praktis (misal minimal hemat 2 menit atau 2 kg/petak)</li>
    <li>Penggunaan SK simultan untuk memeriksa apakah efek melampaui ambang praktis</li>
    <li>Rujukan: Wasserstein & Lazar (2016), Prinsip 5 ASA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Signifikansi praktis ditentukan oleh posisi batas selang selisih terhadap ambang manfaat minimal Δ_min.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan Δ_min dalam satuan ukur asli. 2) Bandingkan estimasi selisih dan SK 95% terhadap Δ_min. 3) Bila F signifikan tetapi seluruh SK berada di bawah Δ_min, laporkan sebagai efek kecil tak berarti praktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Survei kepuasan 10.000 pelanggan pada 4 cabang menghasilkan F(3, 9996) = 8,50 (p < 0,0001), tetapi rata-rata keempat cabang berturut-turut hanya 4,11; 4,14; 4,15; dan 4,16 pada skala 1–5 (η² = 0,0025). Secara bisnis, perbedaan 0,05 poin ini tak layak mendasari perubahan prosedur besar. Latihan: Tentukan nilai praktis dari Dataset A jika penghematan minimal yang dihargai pabrik adalah 4 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan lebih luas mengenai kesalahpahaman nilai p tersedia pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran efek η² dan ω² dari Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung merekomendasikan penggantian mesin mahal semata karena ANOVA menghasilkan p < 0,001.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan pola ketika omnibus F signifikan tetapi Tukey nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi paradoks langka di mana F menolak H₀ tetapi tak satu pun pasangan sederhana lolos uji Tukey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan dua penyebab utama paradoks tersebut dan bagaimana menyelidikinya secara jujur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab 1: perbedaan berada pada kontras majemuk (misal rata-rata 1&2 vs 3&4), bukan pasangan tunggal</li>
    <li>Penyebab 2: batas tepi konservatisme uji Tukey dibanding uji F</li>
    <li>Peran memeriksa uji Scheffé atau kontras terencana</li>
    <li>Menghindari memaksa mengganti ke uji longgar (LSD) hanya demi mencari bintang signifikan</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji F menguji himpunan semua kontras linier; Tukey hanya membatasi keluarga perbandingan berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa sebaran rata-rata kelompok untuk melihat adanya pola pengelompokan (misal dua tinggi vs dua rendah). 2) Periksa nilai p Tukey terkecil yang mendekati 0,05. 3) Laporkan secara jujur bahwa F omnibus signifikan namun pasangan individual belum terpisah tegas pada Tukey.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat kelompok dengan rata-rata [10, 10, 13, 13] dapat menghasilkan F omnibus p = 0,042, sedangkan tiap pasangan tunggal (13−10 = 3) sedikit di bawah HSD = 3,15 (p_Tukey = 0,065). Kontras gabungan (3&4 vs 1&2) justru sangat signifikan! Latihan: Rumuskan penjelasan objektif bila kejadian ini muncul di laporan riset.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya terjadi pada kasus batas tipis di sekitar α = 0,05.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali keunggulan kontras umum Scheffé pada Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pasti ada kesalahan perangkat lunak ketika omnibus F signifikan namun semua nilai p Tukey > 0,05.</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan hasil tidak signifikan (F gagal menolak H₀)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menulis kesimpulan hati-hati agar tidak mengklaim seluruh kelompok 'terbukti sama persis'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membingkai hasil ANOVA yang tak signifikan sebagai ketiadaan bukti kuat disertai evaluasi daya/SK.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda antara 'gagal menolak H₀' dan 'menerima H₀ benar'</li>
    <li>Memeriksa apakah lebar SK terlalu besar akibat n kecil atau σ tinggi</li>
    <li>Mencatat apakah nilai F < 1 sebagai indikasi variasi acak lebih besar dari efek</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan gagal menolak H₀ berarti data konsisten dengan kesamaan rata-rata pada taraf α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Laporkan F, df, p, dan ukuran efek η²/ω². 2) Tulis bahwa belum ditemukan bukti memadai adanya perbedaan rata-rata. 3) Evaluasi kecukupan ukuran sampel dan lebar SK sebelum menyimpulkan efek tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 3 formula bahan baku pada n = 3/kelompok menghasilkan F(2, 6) = 1,80, p = 0,244, η² = 0,375. Meskipun p > 0,05, ukuran efek sampel cukup besar dan sampel sangat kecil — kesimpulan yang tepat adalah studi belum berdaya cukup, bukan 'ketiga formula identik'. Latihan: Perbaiki kalimat 'karena p = 0,24, terbukti ketiga metode sama bagusnya'.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis daya post-hoc berbasis data sendiri tetap dilarang (rujuk Buku 15 Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan pesan inti Buku 15 ke dalam pelaporan ANOVA.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji lanjut Tukey setelah memperoleh p = 0,244 untuk tetap melaporkan 'tren perbedaan'.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa kualitas sebelum mempublikasikan tabel ANOVA</h3></summary>
  <p><strong>Catatan:</strong> Merangkum enam butir pemeriksaan cepat atas konsistensi angka, asumsi, dan kesimpulan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu laporan ANOVA buatan sendiri atau pihak ketiga sebelum diterbitkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: k, n_i, dan N selaras dengan df₁ dan df₂</li>
    <li>Cek 2: SSB + SSW = SST terverifikasi</li>
    <li>Cek 3: Pemeriksaan normalitas sisaan dan Brown–Forsythe dicantumkan</li>
    <li>Cek 4: Pemilihan uji alternatif (Welch / Games–Howell) bila varians tak sama</li>
    <li>Cek 5: Ukuran efek η²/ω² mendampingi F dan p</li>
    <li>Cek 6: Bahasa kesimpulan membedakan signifikansi statistik vs praktis</li>
    <li>Rujukan: Montgomery (2012), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa enam butir ini berlaku sebagai standar audit mandiri pra-publikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Telusuri tiap butir dari atas ke bawah. 2) Tandai setiap elemen yang belum dilaporkan. 3) Lengkapi sebelum laporan final dikirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan menyatakan '3 merek cat dibandingkan (n=10/merek), F(2, 27) = 5,10, p = 0,013, ω² = 0,21; Levene p = 0,42; Tukey HSD menunjukkan Merek A > Merek C (+4,2 jam, SK 95% [0,9; 7,5]).' Keenam butir terpenuhi rapi! Latihan: Nilai satu paragraf hasil ANOVA dari jurnal Anda menggunakan 6 butir tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kualitas pelaporan ANOVA satu arah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori Bab 1–11 sebelum memasuki katalog kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pelaporan uji asumsi karena menganggap F otomatis selalu berlaku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dan Jebakan ANOVA Satu Arah</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima jebakan konseptual dan teknis yang paling sering merusak analisis ANOVA satu arah, mulai dari pseudo-replikasi hingga memperlakukan faktor numerik berjarak sebagai kategori tanpa alasan.</p>

  <details>
  <summary><h3>A. Pseudo-replikasi: menganggap pengukuran berulang sebagai sampel bebas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesalahan fatal ketika banyak pengukuran diambil dari unit eksperimen yang sama tetapi dianalisis seolah amatan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali pseudo-replikasi pada skenario lapangan dan menghitung ulang N serta df yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: 3 kelas diberi 3 metode, lalu 30 siswa per kelas dianggap n = 30 independen padahal unit perlakuannya adalah kelas</li>
    <li>Contoh lab: 2 cawan petri diukur 5 kali tiap cawan bukan n = 10</li>
    <li>Dampak: df_dalam menggelembung semu dan positif palsu melonjak</li>
    <li>Solusi: rata-ratakan per unit eksperimen atau gunakan model bertingkat</li>
    <li>Rujukan: Montgomery (2012), Bab 1–3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unit eksperimen adalah entitas terkecil yang menerima penugasan perlakuan secara acak independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tanyakan: 'Apa unit terkecil yang benar-benar diacak ke perlakuan?' 2) Bila ada sub-sampel di dalam unit tersebut, ringkas dulu ke satu rata-rata per unit. 3) Jalankan ANOVA pada tingkat unit eksperimen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah studi membandingkan 3 pupuk pada 3 petak lahan (1 petak per pupuk), lalu mengambil 10 sampel tanah per petak dan memasukkannya sebagai N = 30 (df₂ = 27). Ini pseudo-replikasi total karena variasi antar-petak tercampur penuh dengan efek pupuk! Latihan: Identifikasi unit eksperimen pada uji pakan di 6 kandang berisi 5 ayam per kandang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan linier campuran (mixed-effects models) tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat peringatan independensi Bab 8 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semakin banyak pengukuran ulang dari alat yang sama pada sampel sama otomatis menaikkan daya uji.</p>
  </details>

  <details>
  <summary><h3>B. Menjalankan ANOVA klasik saat varians sangat timpang & n tak sama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa aturan umum 'ANOVA tahan uji' runtuh total ketika varians tidak homogen dan ukuran kelompok tidak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi arah bias α aktual berdasarkan apakah kelompok kecil memiliki varians besar atau kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok kecil + varians besar → α aktual membengkak jauh di atas 0,05 (liberal)</li>
    <li>Kelompok besar + varians besar → α aktual menyusut di bawah 0,05 (konservatif, daya turun)</li>
    <li>Solusi mutlak: gunakan Welch ANOVA + Games–Howell</li>
    <li>Rujukan: Brown & Forsythe (1974); Welch (1951)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksesuaian heteroskedastisitas terjadi ketika s_maks/s_min >> 2 disertai rasio n_maks/n_min > 1,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa pasangan (n_i, s_i) setiap kelompok. 2) Kenali pola: jika n terkecil dipasangkan dengan s terbesar, waspadai lonjakan positif palsu. 3) Alihkan analisis ke Welch ANOVA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga kelompok memiliki (n₁=5, s₁=10), (n₂=20, s₂=2), (n₃=20, s₃=2). MSW didominasi oleh kelompok besar bervarians kecil (s≈2), padahal kelompok 1 punya varians 25 kali lipat! α nominal 0,05 dapat melonjak di atas 0,25. Latihan: Tentukan arah bias α jika kelompok kecil justru memiliki varians paling kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian rumus Welch telah dibahas pada Bab 8 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang peringatan Bab 8 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengabaikan uji Brown–Forsythe hanya karena ukuran total sampel N > 50.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan Fisher LSD tanpa koreksi pada k ≥ 4 kelompok</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan mengapa uji t berpasangan berlabel LSD tidak lagi melindungi FWER begitu kelompok mencapai 4 atau lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan metodologis beralih dari LSD ke Tukey HSD pada k ≥ 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada k = 3, uji gerbang omnibus F + LSD cukup melindungi FWER secara longgar</li>
    <li>Pada k ≥ 4, jika hanya satu kelompok yang berbeda, tiga kelompok sisanya tetap bebas melanggar α</li>
    <li>Mengapa Tukey HSD atau Holm–Bonferroni jauh lebih aman</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LSD (Least Significant Difference) = t_{df₂; 1−α/2} · √(MSW·(1/n_i + 1/n_j)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ambang LSD dan bandingkan dengan Tukey HSD. 2) Amati betapa jauh lebih sempitnya LSD pada k = 4–6. 3) Gunakan Tukey HSD kecuali hanya ada k = 3 dan syarat sangat ketat dipenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada k = 5 dan df₂ = 20, t_{20; 0,975} = 2,086 (setara pengali 2,95 terhadap √(MSW/n)), sementara pengali Tukey q_{0,05}(5, 20) = 4,232. Penggunaan LSD memberikan ambang 30% lebih sempit sehingga rawan memunculkan pasangan signifikan palsu. Latihan: Bandingkan pengali LSD vs Tukey untuk k = 4, df₂ = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji t berpasangan terencana tanpa koreksi tetap hanya berlaku untuk 1–2 kontras ortogonal pra-data.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9 Subbab A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih opsi 'LSD' di perangkat lunak semata karena menghasilkan paling banyak tanda bintang (*) signifikan.</p>
  </details>

  <details>
  <summary><h3>D. Menghapus pencilan secara selektif agar F menjadi signifikan</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahaya manipulasi data (p-hacking) saat menghapus observasi hanya karena menurunkan F hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kebijakan penanganan pencilan yang objektif dan transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak satu pencilan ekstrem terhadap pembengkakan SSW dan jatuhnya F</li>
    <li>Beda antara galat pencatatan nyata vs variasi biologis/alami sejati</li>
    <li>Prosedur benar: laporkan analisis dengan dan tanpa pencilan (analisis sensitivitas)</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas pencilan membandingkan kesimpulan F, η², dan Tukey pada dataset utuh vs dataset tanpa pencilan terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Investigasi asal-usul pencilan di catatan laboratorium/lapangan. 2) Hapus hanya bila terbukti kesalahan input/alat rusak. 3) Jika bukan galat teknis, laporkan kedua hasil secara berdampingan atau gunakan Kruskal–Wallis (Buku 30).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam uji ketahanan baut, satu spesimen patah dini karena kesalahan penjepit mesin uji (tercatat di log). Penghapusan spesimen itu sah dengan catatan transparan. Sebaliknya, menghapus data tanaman panen rendah tanpa alasan teknis merusak objektivitas ilmiah. Latihan: Tulis aturan penanganan pencilan singkat untuk protokol eksperimen Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode regresi robust M-estimator berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi inspeksi boxplot Bab 2 Subbab E dan etika pelaporan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus titik data dengan sisaan terbesar semata-mata agar nilai p turun dari 0,06 menjadi 0,03.</p>
  </details>

  <details>
  <summary><h3>E. Membuang informasi urutan pada faktor dosis kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kelemahan ANOVA satu arah bila taraf faktor berupa angka terurut (misal dosis 0, 10, 20, 30 mg) tetapi dianalisis tanpa melihat tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kapan analisis tren linier/regresi lebih tepat dibanding sekadar membandingkan kategori terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ANOVA satu arah tidak mempedulikan urutan taraf (mengacak label tidak mengubah F)</li>
    <li>Kehilangan daya saat sebenarnya terdapat hubungan dosis–respons monoton</li>
    <li>Opsi pelengkap: kontras polinomial ortogonal atau regresi (Buku 19–21)</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 16–17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kuantitatif memiliki jarak numerik bermakna antar-taraf (misal suhu 100°C, 120°C, 140°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Plot rata-rata Ȳ_i· terhadap nilai numerik taraf faktor. 2) Bila tampak pola linier/kuadratik jelas, tambahkan uji tren atau arahkan ke regresi (Buku 19–21). 3) Tetap pakai ANOVA bila ingin menguji ketidaklinieran (lack of fit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset E (4 dosis pupuk terurut), ANOVA menguji apakah keempat dosis sama, tetapi tidak memberi tahu berapa kg kenaikan panen per 10 kg tambahan pupuk. Menambahkan kontras tren linier atau kurva dosis–respons memperkaya wawasan agronomis. Latihan: Jelaskan perbedaan kesimpulan dari ANOVA vs regresi linier pada data dosis obat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kurva regresi dan uji lack of fit berada di cakupan rumpun 05 (Buku 19–23).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan reflektif menuju kajian kasus 4 dosis pupuk di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ANOVA satu arah sebagai alat prediksi nilai respons pada dosis yang belum diuji (interpolasi).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terarah Tiga Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan lengkap ANOVA satu arah dari data mentah berukuran kecil (k = 3 kelompok, Dataset B: daya tahan 3 jenis baterai) sehingga seluruh langkah SS, df, MS, F, dan Tukey dapat dikuasai tanpa bergantung penuh pada komputer.</p>

  <details>
  <summary><h3>A. Menghitung statistik deskriptif dan rata-rata global Dataset B</h3></summary>
  <p><strong>Catatan:</strong> Memulai latihan tiga kelompok dengan menghitung n_i, T_i, Ȳ_i·, s_i², dan Ȳ_·· secara teliti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan deskriptif awal untuk 3 jenis baterai sebagai dasar seluruh perhitungan berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data Dataset B (jam): Tipe 1 [10, 11, 9, 10]; Tipe 2 [14, 13, 15, 14]; Tipe 3 [12, 11, 13, 12]</li>
    <li>Menghitung total dan rata-rata per tipe</li>
    <li>Verifikasi rata-rata global Ȳ_·· = ΣT_i / N</li>
    <li>Rujukan: Montgomery (2012), latihan Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N = 12; k = 3; n = 4 per kelompok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan data tiap kelompok untuk T_i. 2) Bagi dengan n_i = 4 untuk Ȳ_i·. 3) Hitung jumlah kuadrat simpangan internal tiap kelompok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: T₁ = 40 (Ȳ₁ = 10,0), T₂ = 56 (Ȳ₂ = 14,0), T₃ = 48 (Ȳ₃ = 12,0). Total T = 144, sehingga Ȳ_·· = 144/12 = 12,00 jam. Latihan mandiri: Hitung simpangan baku sampel s_i untuk masing-masing tipe baterai.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan memakai angka bulat sederhana agar fokus pada alur logika rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data kerja tunggal untuk seluruh Subbab 13.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah jumlah T₁ + T₂ + T₃ cocok dengan T keseluruhan.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung SST, SSB, dan SSW Dataset B</h3></summary>
  <p><strong>Catatan:</strong> Melakukan dekomposisi jumlah kuadrat penuh dan menguji identitas SST = SSB + SSW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga jumlah kuadrat secara manual dan memverifikasi tidak ada selisih pembulatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan SSB dari jarak Ȳ_i· ke Ȳ_·· = 12</li>
    <li>Perhitungan SSW dari deviasi tiap data ke Ȳ_i·</li>
    <li>Perhitungan SST langsung dan cek SSB + SSW = SST</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SST = SSB + SSW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SSB = 4·[(10−12)² + (14−12)² + (12−12)²]. 2) Hitung SSW sebagai jumlah tiga Σ(Y−Ȳ_i)². 3) Hitung SST dan pastikan cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: SSB = 4×(4+4+0) = 32,00. Tiap kelompok berpola [−1, 0, +1, 0] sehingga SS internal masing-masing = 2, maka SSW = 2 + 2 + 2 = 6,00. Verifikasi: SST = 38,00 = 32 + 6 = 38. Latihan mandiri: Hitung ulang SST menggunakan rumus faktor koreksi T²/N.</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai desain seimbang n = 4 per kelompok.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Subbab 13.A dan mengisi kolom SS tabel di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor n = 4 pada rumus SSB sehingga salah mendapat SSB = 8.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun tabel ANOVA dan mengambil keputusan uji F</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi df, MS, F, nilai kritis, serta keputusan penolakan H₀ pada α = 0,05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel ANOVA utuh untuk Dataset B dan menghitung η² serta ω².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>df₁ = 2, df₂ = 9, df_tot = 11</li>
    <li>MSB = 32/2 = 16,00; MSW = 6/9 = 0,6667</li>
    <li>Rasio F = 24,00 dibandingkan F_{0,05}(2, 9) = 4,256</li>
    <li>Ukuran efek η² dan ω²</li>
    <li>Rujukan: Hogg dkk. (2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F = MSB / MSW; η² = SSB / SST; ω² = (SSB − df₁·MSW)/(SST + MSW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi kolom df dan MS. 2) Bagi MSB oleh MSW untuk F. 3) Bandingkan terhadap F_{0,05}(2, 9) = 4,256. 4) Hitung η² dan ω².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: F(2, 9) = 24,00, p = 0,0002 (< 0,001; tolak H₀). Ukuran efek: η² = 32/38 = 0,842 dan ω² = (32 − 1,333)/(38 + 0,667) = 0,793. Latihan mandiri: Tulis kesimpulan satu kalimat dalam format APA lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pemeriksaan formal Shapiro–Wilk karena n = 4 per kelompok terlalu kecil untuk uji formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 4–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan MSW = 0,6667 terlalu kasar menjadi 0,7 sehingga F turun dari 24,00 ke 22,86.</p>
  </details>

  <details>
  <summary><h3>D. Menjalankan uji lanjut Tukey HSD untuk Dataset B</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pasangan tipe baterai mana saja yang berbeda nyata menggunakan ambang HSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung HSD, menguji ketiga pasangan, dan memberi notasi huruf kompak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai q_{0,05}(3, 9) = 3,948</li>
    <li>SE_HSD = √(MSW / 4) = √(0,6667 / 4) = 0,4082</li>
    <li>Batas HSD dan klasifikasi tiga pasangan</li>
    <li>Pemberian notasi huruf a, b, c</li>
    <li>Rujukan: Tukey (1949)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HSD = q_{0,05}(3, 9) · √(MSW / 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil q_{0,05}(3, 9). 2) Hitung HSD = q·√(MSW/n). 3) Bandingkan selisih (2−1)=4, (2−3)=2, dan (3−1)=2 terhadap HSD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: HSD = 3,948×0,408 = 1,612 jam. Ketiga selisih (4,00; 2,00; 2,00) seluruhnya melampaui 1,612 sehingga ketiga tipe baterai saling berbeda signifikan: Tipe 2 (a), Tipe 3 (b), Tipe 1 (c). Latihan mandiri: Hitung SK simultan 95% untuk ketiga pasangan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada asumsi homogenitas varians dan desain seimbang.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 Subbab B dan Bab 10 Subbab B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai q untuk k = 2 atau df = 12 alih-alih k = 3 dan df = 9.</p>
  </details>

  <details>
  <summary><h3>E. Latihan variasi: ubah satu kelompok sehingga n tak seimbang</h3></summary>
  <p><strong>Catatan:</strong> Melatih adaptasi saat satu pengamatan Tipe 3 hilang akibat baterai rusak saat pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ulang rata-rata global, SSB, dan ambang Tukey–Kramer saat n = (4, 4, 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data Tipe 3 menjadi [12, 11, 13] (n₃ = 3, T₃ = 36)</li>
    <li>Total baru N = 11 dan T = 132 (Ȳ_·· = 12,0)</li>
    <li>Perubahan df₂ dari 9 ke 8</li>
    <li>Perbedaan HSD₁₂ vs HSD₁₃ pada Tukey–Kramer</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HSD_{ij} = q_α(3, 8)·√[(MSW/2)·(1/n_i + 1/n_j)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ulang df₂ = 11 − 3 = 8 dan SSW baru. 2) Ambil q_{0,05}(3, 8) = 4,041. 3) Hitung HSD khusus pasangan (1,2) dan pasangan (1,3)/(2,3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Karena observasi yang hilang tepat bernilai 12 (= rata-rata Tipe 3), maka SSB tetap 32,00, SSW tetap 6,00, namun MSW naik menjadi 6/8 = 0,750 dan F turun sedikit menjadi 16/0,75 = 21,33 (df = 2, 8). Untuk pasangan (1,2) HSD = 4,041×√(0,375×0,5) = 1,750; untuk (1,3) HSD = 4,041×√(0,375×0,5833) = 1,890. Latihan mandiri: Mengapa ambang pasangan yang melibatkan Tipe 3 menjadi lebih lebar?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu data hilang acak (MCAR); imputasi data hilang di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum meningkat ke k = 4 kelompok di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai satu angka HSD lama padahal satu kelompok telah kehilangan sampel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terarah Empat Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas keterampilan hitungan ke k = 4 kelompok (Dataset C: skor ketahanan 4 jenis pelapis logam) agar pembaca terbiasa mengelola 6 perbandingan berpasangan dan lonjakan risiko FWER.</p>

  <details>
  <summary><h3>A. Menyusun ringkasan data dan memeriksa sebaran Dataset C</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan parameter deskriptif empat jenis pelapis sebelum dekomposisi varians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung T_i, Ȳ_i·, s_i², dan Ȳ_·· untuk 4 kelompok seimbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data Dataset C: P1 [70, 72, 68, 70]; P2 [75, 77, 73, 75]; P3 [82, 84, 80, 82]; P4 [74, 76, 72, 74]</li>
    <li>Menghitung rata-rata global Ȳ_··</li>
    <li>Inspeksi cepat varians internal tiap pelapis</li>
    <li>Rujukan: Montgomery (2012), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k = 4; n = 4 per kelompok; N = 16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rata-rata masing-masing pelapis. 2) Hitung Ȳ_·· = (ΣȲ_i)/4. 3) Verifikasi pola simpangan internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Ȳ₁ = 70,0; Ȳ₂ = 75,0; Ȳ₃ = 82,0; Ȳ₄ = 74,0. Rata-rata global Ȳ_·· = 75,25 (semua kelompok memiliki pola deviasi [−2, 0, +2, 0] → SS_i = 8). Latihan mandiri: Hitung simpangan baku sampel s_i untuk masing-masing pelapis.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan angka teratur untuk memudahkan verifikasi manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar hitungan Subbab 14.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan rata-rata global saat ada 4 kelompok (membagi 3 alih-alih 4).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung tabel ANOVA lengkap Dataset C</h3></summary>
  <p><strong>Catatan:</strong> Menyusun SSB, SSW, SST, df, MS, F, dan ukuran efek untuk k = 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan seluruh tabel ANOVA 4 kelompok dan menarik kesimpulan uji F.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>df₁ = 3, df₂ = 12, df_tot = 15</li>
    <li>SSB = 4·[(70−75,25)² + (75−75,25)² + (82−75,25)² + (74−75,25)²]</li>
    <li>SSW = 4 × 8 = 32,00</li>
    <li>Evaluasi F terhadap F_{0,05}(3, 12) = 3,490</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F(df₁, df₂) = MSB / MSW; df₁ = 3; df₂ = 12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SSB dan SSW. 2) Pastikan SSB + SSW = SST. 3) Hitung MSB, MSW, dan F. 4) Bandingkan dengan F kritis tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: SSB = 299,00, SSW = 32,00, SST = 331,00. MSB = 99,67, MSW = 2,67, sehingga F(3, 12) = 37,38, p < 0,0001 (tolak H₀). Ukuran efek η² = 0,903. Latihan mandiri: Hitung ω² untuk Dataset C.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi homogenitas terpenuhi penuh karena keempat s_i identik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali prosedur Bab 3–7 pada jumlah kelompok lebih besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis df₁ = 2 (terbawa kebiasaan k = 3) pada eksperimen 4 kelompok.</p>
  </details>

  <details>
  <summary><h3>C. Mengelola 6 pasangan Tukey HSD Dataset C</h3></summary>
  <p><strong>Catatan:</strong> Menghitung HSD untuk k = 4, df₂ = 12, dan mengecek keenam pasangan secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi 6 selisih pasangan dan mengelompokkan keempat pelapis ke dalam notasi huruf.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai q_{0,05}(4, 12) = 4,199</li>
    <li>HSD = q · √(MSW / 4)</li>
    <li>Urutan rata-rata: P3 (82) > P2 (75) > P4 (74) > P1 (70)</li>
    <li>Klasifikasi seluruh 6 pasangan (P3−P1, P3−P4, P3−P2, P2−P1, P4−P1, P2−P4)</li>
    <li>Rujukan: Tukey (1949)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m = 4×3/2 = 6 perbandingan berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung HSD = 4,199×√(2,6667/4). 2) Bandingkan keenam selisih mutlak dengan HSD. 3) Tetapkan huruf kompak (a, b, c).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: HSD = 4,199×0,816 = 3,428. Hasil: P3−P1 (12), P3−P4 (8), P3−P2 (7), P2−P1 (5), dan P4−P1 (4) seluruhnya signifikan (> 3,428), sedangkan P2−P4 (1) tidak signifikan. Notasi huruf: P3 (a), P2 (b), P4 (b), P1 (c). Latihan mandiri: Gambar garis pengelompokan untuk keempat pelapis.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pasangan sederhana berdesain seimbang.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 10 Subbab A–C pada k = 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan salah satu dari 6 pasangan atau salah menyimpulkan P2 dan P4 berbeda karena selisihnya 1,0.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan Tukey HSD vs Bonferroni (m = 6) Dataset C</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara langsung keuntungan efisiensi Tukey HSD dibanding Bonferroni saat seluruh 6 pasangan diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung batas Bonferroni untuk m = 6 dan mengukur selisih lebarnya terhadap Tukey HSD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taraf nyata per uji Bonferroni: α* = 0,05/6 = 0,00833</li>
    <li>Kuantil t_{12; 1−0,00417} = 3,153</li>
    <li>Batas Bonferroni B = 3,153×√(2,6667×0,5)</li>
    <li>Perbandingan langsung terhadap HSD = 3,428</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B = t_{df₂; 1−α/(2m)} · √(MSW·(2/n)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung taraf uji per pasangan α/(2m). 2) Cari kuantil t pada df₂ = 12. 3) Kalikan √(2·MSW/n). 4) Bandingkan dengan HSD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Kuantil t_{12; 0,99583} = 3,153, sehingga batas Bonferroni B = 3,640 — lebih lebar daripada HSD (3,428). Pada pasangan batas tipis seperti P4−P1 = 4,00, keduanya tetap menolak H₀, namun untuk selisih 3,50 Tukey unggul. Latihan mandiri: Hitung pada k berapa selisih keunggulan Tukey makin lebar.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila hanya 2 perbandingan yang direncanakan sejak awal, Bonferroni akan berbalik lebih tajam dari Tukey.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkonkretkan perbandingan teoretis Bab 9 Subbab B dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Bonferroni selalu memberikan selang yang lebih sempit daripada Tukey pada semua jumlah perbandingan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan kontras terencana: Pelapis baru (P2, P3, P4) vs standar (P1)</h3></summary>
  <p><strong>Catatan:</strong> Melatih perumusan dan pengujian satu kontras majemuk yang menjawab pertanyaan bisnis langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SS kontras dan statistik F_kontras satu derajat bebas untuk membandingkan rata-rata gabungan terhadap kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien kontras c = [−3, +1, +1, +1] (cek Σ c_i = 0)</li>
    <li>Estimasi L̂ = Σ c_i Ȳ_i</li>
    <li>Rumus SS_L = n·L̂² / Σ c_i² dengan df = 1</li>
    <li>Uji F_L = SS_L / MSW terhadap F_{0,05}(1, 12)</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SS_L = n·(Σ c_i Ȳ_i)² / (Σ c_i²); F_L = SS_L / MSW ~ F(1, df₂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan Σ c_i = 0. 2) Hitung L̂ = Σ c_i Ȳ_i. 3) Hitung SS_L = n·L̂²/Σc_i². 4) Bagi oleh MSW untuk F_L dan uji pada df = (1, 12).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: L̂ = −3(70) + 75 + 82 + 74 = 21 (rata-rata pelapis baru 77 vs standar 70 → selisih 7 poin). SS_L = 4×21² / (9+1+1+1) = 1764/12 = 147,00. Maka F_L(1, 12) = 147/2,6667 = 55,13 (p < 0,0001). Latihan mandiri: Hitung kontras ortogonal P3 vs rata-rata (P2 & P4) dengan c = [0, −1, 2, −1].</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi bahwa koefisien terpakai memenuhi Σ c_i = 0 sebelum menghitung SS_L.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan lanjutan menuju penerapan kasus pendidikan (Bab 15) dan pertanian (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koefisien yang tidak berjumlah nol seperti [−1, 1, 1, 1] sehingga bukan merupakan kontras yang sah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita: Membandingkan Tiga Metode Pengajaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh alur ANOVA satu arah—mulai perumusan hipotesis, tabel F, ukuran efek, uji Tukey HSD, hingga rekomendasi pedagogis—pada kasus nyata perbandingan skor ujian tiga metode pengajaran (Dataset D).</p>

  <details>
  <summary><h3>A. Merumuskan masalah pendidikan dan memeriksa desain</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan narasi sekolah menjadi rancangan eksperimen CRD satu faktor dengan pengacakan siswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi faktor, taraf, variabel respons, unit eksperimen, serta potensi perancu dalam kasus pendidikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor: Metode Pengajaran (M1 Ceramah, M2 Diskusi Aktif, M3 Campuran)</li>
    <li>Respons: Skor ujian akhir matematika (skala 0–100), n = 6 siswa per metode</li>
    <li>Unit eksperimen: siswa individual yang diacak (hindari pseudo-replikasi kelas)</li>
    <li>Data Dataset D: M1 [68,72,70,74,66,70]; M2 [78,82,80,84,76,80]; M3 [74,76,72,78,70,74]</li>
    <li>Rujukan: Montgomery (2012), prinsip pengacakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H₀: μ₁ = μ₂ = μ₃; H₁: minimal satu metode memiliki rata-rata skor berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi variabel bebas dan terikat. 2) Pastikan tiap siswa ditempatkan acak ke salah satu dari 3 metode. 3) Tulis pasangan hipotesis omnibus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Rata-rata skor ketiga metode adalah M1 = 70,00, M2 = 80,00, M3 = 74,00, dengan rata-rata global 74,67. Latihan: Sebutkan dua variabel perancu (misal skor kemampuan awal) yang harus diseimbangkan lewat pengacakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan studi kuasi-eksperimen kelas utuh yang memerlukan model klaster/ANCOVA.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan gerbang desain Bab 1 Subbab E dan Bab 12 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan 1 kelas terbaik di M2 lalu menyimpulkan metode M2 unggul tanpa pengacakan.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan tabel ANOVA tiga metode pengajaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lengkap SSB, SSW, SST, df, MS, F, p, serta η² dan ω² untuk Dataset D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan tabel ANOVA lengkap Dataset D dan memverifikasi keakuratannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>df₁ = 2, df₂ = 15, df_tot = 17</li>
    <li>SSB = 304,00; SSW = 120,00; SST = 424,00</li>
    <li>MSB = 152,00; MSW = 8,00</li>
    <li>Rasio F(2, 15) = 19,00 dan nilai p</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s_p = √MSW = √8,00 = 2,828 poin skor ujian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SSB dan SSW. 2) Bagi dengan df₁ = 2 dan df₂ = 15. 3) Hitung F = MSB/MSW dan nilai p. 4) Evaluasi η² = SSB/SST dan ω².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Tabel ANOVA Dataset D memberi F(2, 15) = 19,00, p = 0,0001 (< 0,001; tolak H₀). Proporsi keragaman nilai yang dijelaskan oleh metode pengajaran adalah η² = 0,717 (71,7%) dan ω² = 0,667 (66,7%). Latihan: Verifikasi penjumlahan SST = 304 + 120 = 424.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan memakai asumsi skor ujian bersifat skala interval.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan alur Bab 3–7 ke konteks pendidikan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan η² = 0,717 sebagai '71,7% siswa lulus berkat metode M2' padahal artinya 71,7% keragaman skor dijelaskan faktor metode.</p>
  </details>

  <details>
  <summary><h3>C. Uji diagnostik sisaan dan homogenitas pada Dataset D</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi apakah asumsi normalitas sisaan dan kesamaan varians mendukung keabsahan nilai F = 19,00.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung sisaan dan simpangan baku tiap metode untuk mengaudit kelayakan ANOVA klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola sisaan tiap kelompok: M1 [−2,+2,0,+4,−4,0]; M2 [−2,+2,0,+4,−4,0]; M3 [0,+2,−2,+4,−4,0]</li>
    <li>Simpangan baku identik: s₁ = s₂ = s₃ = 2,828</li>
    <li>Rasio s_maks/s_min = 1,00 (sangat homogen)</li>
    <li>Pemeriksaan simetri distribusi sisaan</li>
    <li>Rujukan: Brown & Forsythe (1974); Shapiro & Wilk (1965)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>e_ij = Y_ij − Ȳ_i·; rasio homogenitas s_maks / s_min.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung simpangan baku masing-masing kelompok. 2) Periksa rasio s_maks/s_min ≤ 2. 3) Verifikasi tidak ada pencilan ekstrem pada sebaran sisaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Ketiga metode menunjukkan simpangan baku identik (s = 2,828) dan sisaan simetris di rentang [−4, +4] tanpa pencilan. Dengan demikian asumsi homoskedastisitas dan simetri terpenuhi baik sehingga uji lanjut Tukey HSD sah dipakai. Latihan: Apa langkah selanjutnya jika M2 ternyata memiliki s₂ = 8,50?</p>
  <h4>Batas Cakupan</h4>
  <p>Pada n = 6/kelompok, uji Shapiro–Wilk hanya berfungsi sebagai deteksi pelanggaran ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan protokol pemeriksaan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai F = 19,00 tanpa mengecek penyebaran skor di masing-masing kelompok.</p>
  </details>

  <details>
  <summary><h3>D. Uji lanjut Tukey HSD dan pengelompokan metode</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara pasti pasangan metode mana yang berbeda signifikan menggunakan ambang HSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung HSD, SK simultan 95%, dan kode huruf bagi ketiga metode pengajaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai q_{0,05}(3, 15) = 3,673</li>
    <li>SE_HSD = √(8,00 / 6) = 1,1547</li>
    <li>Ambang HSD = 4,242 poin</li>
    <li>Evaluasi tiga selisih: M2−M1 (10), M2−M3 (6), M3−M1 (4)</li>
    <li>Rujukan: Tukey (1949)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HSD = q_{0,05}(3, 15)·√(MSW / 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung HSD = 3,673×1,1547. 2) Bandingkan semua selisih berpasangan. 3) Bentuk SK simultan 95% dan kode huruf kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Dengan HSD = 4,242 poin: M2−M1 = +10,00 (SK [5,76; 14,24], signifikan!), M2−M3 = +6,00 (SK [1,76; 10,24], signifikan!), sedangkan M3−M1 = +4,00 (SK [−0,24; 8,24], nyaris namun TIDAK signifikan pada α = 0,05!). Notasi huruf: M2 (a), M3 (b), M1 (b). Latihan: Hitung selisih nilai p bila M3−M1 diuji memakai uji t tanpa koreksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan koreksi tambahan untuk ukuran kelas karena unit analisis sudah siswa individual.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 Subbab B dan Bab 10 Subbab B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut M3 terbukti lebih unggul dari M1 hanya karena selisihnya 4,00 'hampir menyentuh' ambang 4,24.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun rekomendasi pedagogis berimbang untuk sekolah</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan bukti statistik (M2 unggul 6–10 poin) dengan biaya pelatihan guru dan waktu persiapan kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis rekomendasi keputusan pendidikan yang berbasis bukti statistik dan kelayakan operasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Signifikansi praktis: selisih +6 hingga +10 poin melampaui ambang batas KKM</li>
    <li>Evaluasi biaya implementasi M2 (modul diskusi, rasio guru–siswa)</li>
    <li>Rekomendasi replikasi pada semester berikutnya dengan n lebih besar</li>
    <li>Keterbatasan generalisasi satu sekolah</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan kebijakan memadukan estimasi efek (SK 95%) dengan biaya sumber daya dan konteks lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ringkas hasil utama M2 > M1 dan M2 > M3 dalam bahasa non-teknis. 2) Bandingkan manfaat peningkatan skor terhadap biaya operasional. 3) Usulkan uji coba terbatas sebelum adopsi penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Metode diskusi aktif (M2) memberi kenaikan signifikan rata-rata +10 poin dibanding ceramah (M1) dan +6 poin dibanding campuran (M3). Jika biaya pelatihan guru moderat, M2 layak diprioritaskan; namun klaim tentang keunggulan M3 atas M1 belum cukup bukti sehingga tidak disarankan dipilih sebagai alternatif utama. Latihan: Tulis memo rekomendasi 3 kalimat kepada kepala sekolah.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi biaya pendidikan formal bukan bagian dari statistika inferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kasus pendidikan dan menyiapkan pembaca untuk Bab 16 (menaksir selisih rata-rata).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasikan hasil satu kelas kecil (N = 18) ke seluruh kurikulum nasional tanpa kehati-hatian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Selisih Rata-rata dan Presisi Estimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada ketepatan estimasi selisih antar-kelompok (μ_i − μ_j), bagaimana menghitung galat baku pasangan, faktor pengurang lebar selang kepercayaan, serta perencanaan replikasi.</p>

  <details>
  <summary><h3>A. Galat baku selisih dua rata-rata menggunakan MSW</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus SE(Ȳ_i − Ȳ_j) dari varians gabungan MSW pada desain seimbang maupun tak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SE perbedaan dua rata-rata beserta derajat bebasnya secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum: SE = √[MSW·(1/n_i + 1/n_j)]</li>
    <li>Kasus seimbang: SE = √(2·MSW / n)</li>
    <li>Mengapa varians dijumlahkan (bukan dikurangi) saat mengambil selisih X − Y</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Var(Ȳ_i − Ȳ_j) = σ²/n_i + σ²/n_j ditaksir dengan MSW·(1/n_i + 1/n_j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai MSW dari tabel ANOVA. 2) Evaluasi (1/n_i + 1/n_j). 3) Kalikan keduanya lalu tarik akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (MSW = 2,50, n₁ = n₂ = 5), SE = √(2,50×0,4) = 1,000 menit. Pada pasangan tak seimbang n₁ = 4 dan n₂ = 10, SE = √(2,50×0,35) = 0,935 menit. Latihan: Hitung SE untuk pasangan Dataset E (MSW = 2,50, n = 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sah hanya di bawah asumsi homogenitas varians dan independensi antar-kelompok.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen dasar seluruh selang kepercayaan selisih (Bonferroni, Tukey, Dunnett).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan varians kelompok (σ²/n₁ − σ²/n₂) alih-alih menjumlahkannya ketika mencari SE selisih.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan lebar selang kepercayaan: tanpa koreksi vs Bonferroni vs Tukey</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan perbandingan langsung harga statistik yang dibayar demi melindungi laju galat keluarga FWER.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurutkan ketiga metode dari selang tersempit ke terlebar untuk k = 3 dan k = 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SK t individual (tanpa koreksi FWER) selalu paling sempit namun rawan positif palsu</li>
    <li>SK Tukey HSD mengendalikan FWER seluruh pasangan dengan lebar optimal</li>
    <li>SK Bonferroni melebar cepat ketika jumlah perbandingan m bertambah</li>
    <li>SK Scheffé paling lebar karena melindungi semua kontras linier</li>
    <li>Rujukan: Montgomery (2012), Bab 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setengah lebar (margin of error) ME = pengali kritis × SE(Ȳ_i − Ȳ_j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE pasangan tunggal. 2) Kalikan dengan t_α/2 (tanpa koreksi), q/√2 (Tukey), t_{α/(2m)} (Bonferroni), dan √((k−1)F_α) (Scheffé). 3) Bandingkan lebar keempatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (k = 3, df₂ = 12, SE = 1,000): t tanpa koreksi = 2,179 (ME = 2,18); Tukey q/√2 = 2,668 (ME = 2,67); Bonferroni m=3 = 2,779 (ME = 2,78); Scheffé = 2,788 (ME = 2,79). Latihan: Buat urutan serupa untuk Dataset C (k = 4, df₂ = 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh m = C(k,2) pasangan sama-sama ingin dilaporkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan kembali Bab 9 Subbab B, D, E ke dalam perbandingan presisi visual.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih SK tanpa koreksi untuk laporan akhir karena 'tampak paling presisi' padahal mengorbankan kontrol FWER.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir ukuran sampel n untuk presisi selisih Tukey</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menentukan ukuran sampel bila tujuan utamanya membatasi lebar SK selisih rata-rata di bawah w_target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah replikasi n per kelompok menggunakan iterasi sederhana rumus Tukey.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat setengah lebar: q_α(k, df₂)·√(MSW/n) ≤ w_target</li>
    <li>Metode iteratif dua langkah (mulai dari z/√2 atau tebakan awal n)</li>
    <li>Pengaruh kenaikan σ terhadap lonjakan kuadratik n</li>
    <li>Rujukan: Kutner dkk. (2005); Montgomery (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>w_target adalah setengah lebar maksimum SK simultan yang diinginkan dalam satuan respons asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan taksiran awal σ, k, α, dan w_target. 2) Gunakan pendekatan awal n₀ = (q_{k,∞}·σ / w_target)². 3) Perbarui df₂ = k(n₀−1) dan nilai q, lalu hitung ulang n₁ hingga stabil. 4) Bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 3, σ = 2,0, α = 0,05, diinginkan margin Tukey ≤ 1,5 satuan. Aproksimasi awal q_{3,∞} = 3,314 memberi n₀ = (3,314×2/1,5)² = 19,5 → 20/kelompok (df₂ = 57). Cek ulang dengan q_{3,57} ≈ 3,404: n₁ = (3,404×2/1,5)² = 20,6 → 21/kelompok. Latihan: Taksir n jika σ naik menjadi 3,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tujuan presisi estimasi; perencanaan berbasis daya uji F dibahas pada Buku 15 & 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tujuan presisi (AIPE Buku 15 Bab 17) ke konteks ANOVA satu arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kuantil z = 1,96 untuk menghitung n Tukey sehingga SK akhir melampaui target w_target.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung ukuran efek Cohen's f dari tabel ANOVA</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi nilai η² yang telah didapat menjadi Cohen's f untuk memudahkan perencanaan replikasi ANOVA di perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Cohen's f dari η² maupun langsung dari rata-rata kelompok dan σ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus konversi: f = √(η² / (1 − η²))</li>
    <li>Patokan klasik Cohen: f = 0,10 (kecil), 0,25 (sedang), 0,40 (besar)</li>
    <li>Hubungan dengan Cohen's d saat k = 2: f = d / 2</li>
    <li>Pemanfaatan f sebagai input langsung G*Power 3</li>
    <li>Rujukan: Cohen (1988), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f = σ_m / σ adalah simpangan baku antar-rata-rata populasi dibagi simpangan baku galat dalam kelompok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung η² = SSB/SST (atau gunakan ω² agar lebih konservatif!). 2) Hitung f = √(η² / (1 − η²)). 3) Masukkan f ke modul F-test ANOVA perangkat lunak perencanaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A (η² = 0,679), maka f = √(0,679/0,321) = 1,45 (efek sangat besar). Pada studi lapangan lebih realistis dengan η² = 0,06, diperoleh f = √(0,06/0,94) = 0,253 (efek sedang). Latihan: Hitung Cohen's f untuk Dataset E.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengonversi η² sampel kecil mentah cenderung menghasilkan f terlalu optimistis; utamakan ω² untuk perencanaan replikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 25 kembali ke perangkat lunak daya Buku 15 (Faul dkk., 2007).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai η² langsung ke kolom 'Effect size f' pada kalkulator daya sehingga ukuran sampel salah besar.</p>
  </details>

  <details>
  <summary><h3>E. Merangkum pelaporan selisih dengan matriks atas–bawah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel matriks k×k kompak berisi estimasi selisih rata-rata di segitiga atas dan nilai p Tukey di segitiga bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang dan membaca matriks perbandingan ganda yang hemat ruang untuk k ≥ 4 kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagonal utama berisi nama dan rata-rata Ȳ_i· masing-masing kelompok</li>
    <li>Segitiga atas berisi selisih D_{ij} = Ȳ_i − Ȳ_j</li>
    <li>Segitiga bawah berisi nilai p teradjusted Tukey (p_adj)</li>
    <li>Manfaat keterbacaan pada publikasi ilmiah</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan ganda berukuran k×k merangkum k(k−1)/2 pasangan dalam satu tabel ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis kelompok pada baris dan kolom. 2) Isi diagonal dengan rata-rata kelompok. 3) Isi sel (i,j) atas dengan D_{ij} dan sel (j,i) bawah dengan p_adj.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dataset A, baris Metode 2 vs kolom Metode 1 menampilkan selisih +5,00 di segitiga atas, sementara cerminnya di segitiga bawah menampilkan p_adj = 0,0008. Pembaca dapat langsung memverifikasi besaran maupun signifikansi sekaligus. Latihan: Susun matriks 4×4 serupa untuk Dataset C.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk k > 7, tabel matriks terlalu lebar sehingga lebih baik disajikan sebagai daftar pasangan signifikan saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum masuk ke latihan membaca tabel ANOVA nyata di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan tanda bintang tanpa menjelaskan apakah nilai p di segitiga bawah sudah terkoreksi Tukey atau belum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Membaca Tabel ANOVA Nyata dan Menafsirkan Pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan diagnostik pembaca untuk membedah tabel ANOVA keluaran publikasi maupun perangkat lunak dalam beragam skenario (efek besar, efek kecil pada N raksasa, tabel rusak, dan kasus Welch).</p>

  <details>
  <summary><h3>A. Mendiagnosis tabel ANOVA dengan F besar dan n kecil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah F tinggi di sampel sangat kecil merupakan efek besar sejati atau gejala pencilan/MSW terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi kewajaran nilai F dan η² tinggi sebelum menerima kesimpulan spektakuler.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai ukuran efek η² dan ω² pada n = 3–5 per kelompok</li>
    <li>Memeriksa apakah MSW terlalu kecil secara tidak wajar</li>
    <li>Kewajiban meninjau ulang plot data mentah dan SK lebar</li>
    <li>Rujukan: Montgomery (2012), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai F tinggi dengan df₂ < 10 selalu memiliki interval kepercayaan η² yang sangat lebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca df₂ dan MSW. 2) Hitung simpangan baku s_p = √MSW dan bandingkan dengan variasi domain normal. 3) Cari potensi pencilan atau efek pemblokan tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah laporan mencatat perbandingan 3 jenis katalis (n = 3/kelompok) menghasilkan F(2, 6) = 38,0, p = 0,0004, η² = 0,927. Nilai s_p terhitung sangat kecil; pembaca kritis wajib memeriksa apakah ketiga ulangan benar-benar dibuat independen atau hanya tiga kali titrasi dari satu larutan (pseudo-replikasi). Latihan: Sebutkan dua pertanyaan audit pertama saat melihat η² > 0,90 di studi lapangan sosial.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi kewajaran hasil, bukan tuduhan terhadap data.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6 Subbab E dan Bab 12 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai setiap hasil p < 0,001 tanpa memeriksa apakah df₂ mencukupi.</p>
  </details>

  <details>
  <summary><h3>B. Mendiagnosis tabel ANOVA dengan N raksasa dan efek mikro</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengenali 'signifikansi artifisial' ketika df₂ mencapai ribuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung menghitung η² dari tabel F dan df publikasi untuk menguji signifikansi praktis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pulih cepat dari laporan: η² = (F·df₁) / (F·df₁ + df₂)</li>
    <li>Ilustrasi: F(3, 4000) = 4,50 signifikan (p = 0,004) tetapi η² hanya 0,0034!</li>
    <li>Membingkai ulang temuan sebagai efek sangat kecil dalam kesimpulan</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η² = (F·df₁) / (F·df₁ + df₂) berlaku tepat untuk ANOVA satu arah klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil angka F, df₁, dan df₂ dari teks laporan. 2) Substitusi ke rumus η². 3) Jika η² < 0,01 meski p < 0,05, catat bahwa dampak praktisnya sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Artikel survei melaporkan F(3, 4000) = 4,50, p = 0,0037. Dengan rumus pulih cepat: η² = (4,50×3)/(13,50 + 4000) = 0,00336 (hanya 0,34% keragaman dijelaskan faktor!). Latihan: Hitung η² untuk laporan F(2, 1500) = 6,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini tidak berlaku untuk uji Welch karena df₂ efektifnya bukan berasal dari SS klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan kritik Bab 11 Subbab B hanya dari tiga angka laporan publikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan perbedaan signifikan pada N = 5.000 sebagai 'bukti kuat bahwa faktor tersebut sangat menentukan hasil'.</p>
  </details>

  <details>
  <summary><h3>C. Mendeteksi salah lapor dan inkonsistensi pada tabel jurnal</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menemukan tiga jenis kekeliruan tipografis/analisis yang paling sering muncul di tabel ANOVA publikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengaudit tabel ANOVA publikasi untuk mendeteksi F ≠ MSB/MSW, salah jumlah df, atau nilai p mustahil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek rasio F terhadap MSB/MSW (toleransi pembulatan ±0,02)</li>
    <li>Cek keselarasan df₁ + df₂ dengan total N−1 yang disebut di metode</li>
    <li>Cek kewajaran p terhadap F kritis (misal F = 0,50 tak mungkin punya p = 0,02)</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_hitung = MSB / MSW; nilai p harus konsisten dengan sebaran F(df₁, df₂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ulang MSB = SSB/df₁ dan MSW = SSW/df₂. 2) Hitung ulang F = MSB/MSW. 3) Cek apakah arah F sesuai klaim p (F < 1 hampir selalu p > 0,30).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu tabel jurnal menulis SSB = 40, df₁ = 2, MS = 20; SSW = 180, df₂ = 18, MS = 10; tetapi kolom F tertulis 4,00 (p = 0,036). Audit cepat menunjukkan 20/10 = 2,00 (bukan 4,00!), dan F(2, 18) = 2,00 sebenarnya punya p = 0,164 — kesimpulan paper berbalik total! Latihan: Audit satu baris tabel ANOVA yang memiliki F = 0,85 dan klaim p = 0,04.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit konsistensi aritmetika internal tabel, bukan keabsahan pengumpulan data.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi latihan rekonstruksi Bab 7 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip angka F dan p dari publikasi sekunder tanpa pernah memeriksa konsistensi dasarnya.</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan perbandingan tabel ANOVA klasik vs Welch ANOVA</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan perbedaan keputusan yang terjadi saat kedua versi dijalankan pada data heteroskedastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa Welch ANOVA lebih dipercaya ketika keluaran klasik dan Welch bertentangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: keduanya sepakat signifikan (keputusan kokoh)</li>
    <li>Skenario 2: klasik signifikan tapi Welch tidak (waspadai positif palsu akibat n kecil + varians besar)</li>
    <li>Skenario 3: Welch signifikan tapi klasik tidak (Welch lebih tajam pada kelompok bervarians kecil)</li>
    <li>Rujukan: Welch (1951); Brown & Forsythe (1974)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel Welch tidak menampilkan SSB, SSW, maupun MSW gabungan; hanya F_Welch, df₁, df₂_efektif, dan p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan uji Brown–Forsythe terlebih dahulu. 2) Bila p < 0,05, utamakan baris Welch ANOVA dan Games–Howell. 3) Bila keduanya sepakat, sebutkan ketahanan kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eksperimen dengan (n₁=5, s₁=10), (n₂=20, s₂=2), (n₃=20, s₃=2), ANOVA klasik bisa menghasilkan F signifikan semu (p = 0,02) sedangkan Welch ANOVA memberi p = 0,18 karena memberi bobot lebih kecil pada kelompok bising. Laporan ilmiah yang jujur wajib mengikuti hasil Welch. Latihan: Mengapa df₂ pada Welch ANOVA sering berupa bilangan desimal seperti 11,42?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji permutasi bootstrap sebagai alternatif keempat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 Subbab E dan Bab 12 Subbab B dalam pembacaan tabel nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih antara tabel klasik dan Welch berdasarkan mana yang menghasilkan nilai p lebih kecil.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pohon keputusan cepat dari data mentah ke kesimpulan</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis seluruh langkah diagnostik ANOVA satu arah menjadi satu alur keputusan berurutan 6 langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan alur lengkap dari inspeksi visual hingga pelaporan akhir tanpa melewatkan satu pun gerbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Cek independensi & desain CRD (hindari pseudo-replikasi)</li>
    <li>Langkah 2: Inspeksi boxplot, sisaan Q–Q, dan uji Brown–Forsythe</li>
    <li>Langkah 3: Pilih jalur (ANOVA klasik vs Welch vs Kruskal–Wallis Buku 30)</li>
    <li>Langkah 4: Evaluasi F omnibus & ukuran efek (η², ω²)</li>
    <li>Langkah 5: Jika signifikan, pilih uji lanjut (Tukey/Tukey–Kramer/Games–Howell/Dunnett)</li>
    <li>Langkah 6: Laporkan narasi lengkap + SK 95% + makna praktis</li>
    <li>Rujukan: Montgomery (2012), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan menjamin konsistensi antara prasyarat asumsi, uji omnibus, dan uji lanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan keenam langkah secara berurutan. 2) Dokumentasikan alasan di tiap percabangan (misal mengapa memilih Games–Howell). 3) Pastikan tabel, grafik, dan narasi saling cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membandingkan 4 merek aki (n = 8/merek, data normal, Brown–Forsythe p = 0,61), alur membawa ke ANOVA klasik → F(3, 28) signifikan → Tukey HSD → matriks SK 95% dan kode huruf. Latihan: Telusuri jalur pohon keputusan bila data sangat miring dengan pencilan berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus bagi satu faktor independen; multi-faktor mengacu ke Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi kajian kasus komprehensif terakhir di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati langkah 1–2 langsung ke langkah 4 hanya karena perangkat lunak mudah dijalankan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Menyeluruh: Empat Dosis Pupuk</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menjalankan seluruh alur ANOVA satu arah ujung-ke-ujung pada eksperimen agronomi 4 dosis pupuk (Dataset E, n = 5 petak per dosis) mulai rancangan acak, tabel ANOVA, verifikasi asumsi, Tukey HSD, tren dosis, hingga rekomendasi agronomis.</p>

  <details>
  <summary><h3>A. Konteks eksperimen, randomisasi, dan data Dataset E</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tujuan agronomi, penugasan acak petak lahan, dan menampilkan seluruh data mentah panen (kg/petak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi struktur lengkap percobaan 4 dosis pupuk beserta ukuran deskriptif awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taraf faktor: D0 (0 kg/ha kontrol), D1 (50 kg/ha), D2 (100 kg/ha), D3 (150 kg/ha)</li>
    <li>Total N = 20 petak seragam diacak penuh (CRD, Buku 24)</li>
    <li>Data Dataset E (kg): D0 [20,22,19,21,23]; D1 [26,28,25,27,29]; D2 [31,33,30,32,34]; D3 [29,27,30,28,31]</li>
    <li>Rata-rata: D0=21,0; D1=27,0; D2=32,0; D3=29,0 (global 27,25)</li>
    <li>Rujukan: Montgomery (2012), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H₀: μ₀ = μ₁ = μ₂ = μ₃; H₁: minimal satu dosis menghasilkan rata-rata panen berbeda (α = 0,05).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan pengacakan petak dilakukan agar kesuburan tanah tidak mengacaukan dosis. 2) Catat T_i, Ȳ_i·, dan s_i untuk keempat dosis. 3) Verifikasi tidak ada pseudo-replikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Rata-rata hasil panen meningkat tajam dari kontrol D0 (21,00 kg) ke D1 (27,00 kg) dan memuncak di D2 (32,00 kg), lalu sedikit menurun di D3 (29,00 kg) — indikasi awal dosis berlebih. Latihan: Mengapa kita tidak boleh langsung menyatakan D2 terbaik dari angka rata-rata saja?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dilakukan sebagai CRD murni tanpa pemblokan baris lahan (jika ada pemblokan, masuk Buku 24/26).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan prinsip perancangan Buku 24 dengan kerangka analisis Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan petak D0 di sisi utara dan D3 di sisi selatan dekat irigasi sehingga efek pupuk tercampur efek air.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel ANOVA dan ukuran efek Dataset E</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lengkap SSB, SSW, SST, df, MS, F, nilai p, η², dan ω² untuk eksperimen pupuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan seluruh angka tabel ANOVA Dataset E dan menafsirkannya secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>df₁ = 3, df₂ = 16, df_tot = 19</li>
    <li>SSB = 323,75; SSW = 40,00; SST = 363,75</li>
    <li>MSB = 107,917; MSW = 2,500</li>
    <li>Rasio F(3, 16) = 43,17 dibandingkan F_{0,05}(3, 16) = 3,239</li>
    <li>Rujukan: Kutner dkk. (2005)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s_p = √MSW = √2,500 = 1,581 kg/petak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SSB = 5·Σ(Ȳ_i − 27,25)² dan SSW = 4 × 10 = 40,00. 2) Bagi dengan df₁ = 3 dan df₂ = 16. 3) Evaluasi F = MSB/MSW serta η² dan ω².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Tabel ANOVA memberi F(3, 16) = 43,17, p < 0,0001 (tolak H₀). Ukuran efek sangat besar: η² = 323,75/363,75 = 0,890 (89,0%) dan ω² = 0,863 (86,3%). Latihan: Hitung ulang SST memakai rumus faktor koreksi FK = T²/20.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada skala panen kontinu (kg/petak).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3–7 secara utuh pada data kajian kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis p = 0,0000 akibat pemotongan desimal; laporkan p < 0,001.</p>
  </details>

  <details>
  <summary><h3>C. Pemeriksaan asumsi diagnostik sisaan Dataset E</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi independensi, normalitas sisaan, dan homogenitas varians sebelum lanjut ke Tukey HSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kepatuhan ketiga asumsi klasik pada Dataset E.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh keempat kelompok memiliki pola simpangan internal identik [−2, −1, 0, +1, +2]</li>
    <li>Simpangan baku s₀ = s₁ = s₂ = s₃ = 1,581 kg (rasio = 1,00)</li>
    <li>Sisaan simetris tanpa pencilan tajam</li>
    <li>Uji Brown–Forsythe pasti menghasilkan p = 1,000 (varians sempurna sama)</li>
    <li>Rujukan: Brown & Forsythe (1974); Shapiro & Wilk (1965)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>e_ij = Y_ij − Ȳ_i·; cek rentang sebaran tiap dosis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa urutan pengambilan panen terhadap sisaan. 2) Periksa plot normal Q–Q sisaan. 3) Verifikasi kesamaan s_i antar-dosis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Keempat dosis menunjukkan keragaman internal yang sepenuhnya seragam (SS_i = 10, s_i = 1,581 kg) tanpa pencilan. Dengan demikian syarat homoskedastisitas dan simetri sisaan terpenuhi baik untuk menjalankan uji Tukey HSD. Latihan: Gambarkan pola plot Residuals vs Fitted jika dosis tinggi justru membuat hasil panen makin tak menentu.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan: pada data lapangan nyata kesamaan persis s_i seperti contoh pengajaran ini jarang terjadi; cukup rasio s_maks/s_min ≤ 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 secara menyeluruh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji normalitas hanya dari gabungan 20 nilai panen mentah tanpa memisahkan efek dosis.</p>
  </details>

  <details>
  <summary><h3>D. Uji lanjut Tukey HSD dan notasi huruf Dataset E</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi seluruh 6 perbandingan pasangan dosis pupuk beserta SK simultan 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung HSD, menentukan keempat kelompok huruf kompak, dan mengidentifikasi dosis puncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai q_{0,05}(4, 16) = 4,046</li>
    <li>SE_HSD = √(2,50 / 5) = 0,7071</li>
    <li>Ambang HSD = 2,861 kg/petak</li>
    <li>Seluruh 6 pasangan: D2−D0 (11), D3−D0 (8), D1−D0 (6), D2−D1 (5), D2−D3 (3), D3−D1 (2)</li>
    <li>Rujukan: Tukey (1949)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HSD = q_{0,05}(4, 16) · √(MSW / 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung HSD = 4,046×0,7071. 2) Bandingkan keenam selisih rata-rata terhadap HSD. 3) Susun SK simultan 95% dan kode huruf kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Dengan HSD = 2,861 kg/petak: D2−D0 (+11,0), D3−D0 (+8,0), D1−D0 (+6,0), D2−D1 (+5,0), dan D2−D3 (+3,0; SK [0,14; 5,86]) semuanya signifikan! Hanya D3−D1 (+2,0; SK [−0,86; 4,86]) yang tidak signifikan. Notasi huruf: D2 (a), D3 (b), D1 (b), D0 (c). Latihan: Hitung Cohen's d antara dosis puncak D2 dan kontrol D0 (hasil: 6,96).</p>
  <h4>Batas Cakupan</h4>
  <p>Bila petani hanya ingin membandingkan D1, D2, D3 terhadap kontrol D0, uji Dunnett dapat menjadi alternatif lebih tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 Subbab B dan Bab 10 Subbab B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan D3 lebih rendah dari D2 secara tidak signifikan hanya karena jaraknya 3,00 tipis di atas HSD = 2,861.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi pola kurva dosis–respons (linier & kuadratik)</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi uji kategori ANOVA dengan analisis tren kuantitatif untuk menjelaskan mengapa panen turun di D3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji komponen kontras linier dan kuadratik pada dosis berjarak sama (0, 50, 100, 150 kg/ha).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien polinomial ortogonal k = 4 berjarak sama: Linier [−3, −1, +1, +3]; Kuadratik [+1, −1, −1, +1]</li>
    <li>Menguji kecenderungan naik lalu melengkung turun (titik jenuh)</li>
    <li>Menjelaskan bukti penurunan efisiensi biologis di atas 100 kg/ha</li>
    <li>Jembatan ke regresi polinomial Buku 19–21</li>
    <li>Rujukan: Kutner dkk. (2005), Bab 17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SS_lin = n·L̂_lin² / 20; SS_kuad = n·L̂_kuad² / 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung L̂_lin = −3(21)−1(27)+1(32)+3(29) = 29 dan SS_lin = 5×29²/20. 2) Hitung L̂_kuad = 21−27−32+29 = −9 dan SS_kuad = 5×(−9)²/4. 3) Bagi masing-masing oleh MSW = 2,50 dan uji F(1, 16).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Diperoleh SS_lin = 210,25 (F = 84,10, p < 0,0001) dan SS_kuad = 101,25 (F = 40,50, p < 0,0001) — keduanya sangat signifikan! Komponen kuadratik negatif tegas membuktikan kurva hasil panen mencapai puncak lalu melandai turun pada dosis tinggi D3. Latihan: Hitung komponen sisaan kubik SS_kub = SSB − SS_lin − SS_kuad (hasil: 12,25).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan regresi kuadratik penuh untuk menaksir dosis optimum kontinu (misal 112 kg/ha) dibahas di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kelemahan Bab 12 Subbab E dengan melengkapi ANOVA lewat analisis tren.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap D2 = 100 kg/ha pasti merupakan titik puncak matematis mutlak di seluruh rentang 0–150 kg/ha.</p>
  </details>

  <details>
  <summary><h3>F. Rekomendasi agronomis, analisis ekonomi, dan daftar audit akhir</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 25 dengan keputusan dosis paling menguntungkan serta audit enam butir kualitas pelaporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memadukan hasil statistik (D2 unggul signifikan) dengan harga pupuk untuk merumuskan rekomendasi lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan nilai tambah panen D2−D1 (+5 kg/petak) dan D1−D0 (+6 kg/petak) terhadap harga pupuk</li>
    <li>Bahaya pemborosan dan pencemaran akibat dosis berlebih D3 (150 kg/ha)</li>
    <li>Audit lengkap enam butir (Bab 11 Subbab E)</li>
    <li>Rujukan: Montgomery (2012); Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keuntungan bersih marginal ΔLaba = ΔPanen × Harga_jual − ΔPupuk × Harga_pupuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ringkas hasil F(3, 16) = 43,17, p < 0,001, η² = 0,890, serta D2 = 'a'. 2) Cek nilai ekonomi tambahan 50 kg/ha pupuk dari D1 ke D2. 3) Rekomendasikan D2 (100 kg/ha) dan larang D3 (lebih mahal sekaligus hasil turun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Dosis D2 (100 kg/ha) menghasilkan panen tertinggi (32,0 kg/petak, berbeda nyata dari seluruh dosis lain termasuk D3). Menambah dosis ke 150 kg/ha justru membuang biaya pupuk sekaligus memangkas panen rata-rata −3,0 kg/petak (SK 95% [−5,86; −0,14]). Rekomendasi akhir: terapkan dosis 100 kg/ha dan lanjutkan pengujian lokal skala lebih luas (dengan pemblokan lahan di Buku 24/26). Latihan: Verifikasi keenam butir daftar audit pada laporan kasus Dataset E ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis agronomi ekonomi bersifat ilustratif; rekomendasi pemupukan riil wajib menyesuaikan uji tanah lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional seluruh 18 bab Blueprint Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyerahkan tabel angka F = 43,17 tanpa menerjemahkan larangan agronomis pemakaian dosis berlebih D3.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Brown, M. B., &amp; Forsythe, A. B. (1974). Robust tests for the equality of variances. <em>Journal of the American Statistical Association</em>, 69(346), 364–367.</li>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (ed. ke-2). Duxbury Press.</li>
  <li>Cohen, J. (1988). <em>Statistical Power Analysis for the Behavioral Sciences</em> (ed. ke-2). Lawrence Erlbaum Associates.</li>
  <li>Faul, F., Erdfelder, E., Lang, A.-G., &amp; Buchner, A. (2007). G*Power 3: A flexible statistical power analysis program for the social, behavioral, and biomedical sciences. <em>Behavior Research Methods</em>, 39(2), 175–191.</li>
  <li>Fisher, R. A. (1925). <em>Statistical Methods for Research Workers</em>. Oliver and Boyd.</li>
  <li>Games, P. A., &amp; Howell, J. F. (1976). Pairwise multiple comparison procedures with unequal N's and/or variances: A Monte Carlo study. <em>Journal of Educational Statistics</em>, 1(2), 113–125.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (ed. ke-8). Pearson.</li>
  <li>Kutner, M. H., Nachtsheim, C. J., Neter, J., &amp; Li, W. (2005). <em>Applied Linear Statistical Models</em> (ed. ke-5). McGraw-Hill.</li>
  <li>Montgomery, D. C. (2012). <em>Design and Analysis of Experiments</em> (ed. ke-8). Wiley.</li>
  <li>Shapiro, S. S., &amp; Wilk, M. B. (1965). An analysis of variance test for normality (complete samples). <em>Biometrika</em>, 52(3/4), 591–611.</li>
  <li>Tukey, J. W. (1949). Comparing individual means in the analysis of variance. <em>Biometrics</em>, 5(2), 99–114.</li>
  <li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. <em>The American Statistician</em>, 70(2), 129–133. DOI: 10.1080/00031305.2016.1154108.</li>
  <li>Welch, B. L. (1951). On the comparison of several mean values: An alternative approach. <em>Biometrika</em>, 38(3/4), 330–336.</li>
</ul>
