<h1>Kesalahan Tipe I, Kesalahan Tipe II, dan Daya Uji</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika · Cabang 11. Statistika · Rumpun 04. Uji Hipotesis · Buku 15 (18 bab, 92 subbab).</p>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> kesalahan tipe I (α), taraf nyata, kesalahan tipe II (β), daya uji (1−β), kurva daya dan kurva karakteristik operasi (OC), ukuran efek, penentuan ukuran sampel <em>a priori</em>, analisis sensitivitas/MDE, serta kajian kasus pengendalian mutu dan perencanaan uji klinis. Perumusan hipotesis nol/alternatif dan statistik uji dasar menjadi milik Buku 14; pelaksanaan uji Z, t, dan χ² untuk rata-rata dan varians menjadi milik Buku 16; uji proporsi serta beda dua proporsi menjadi milik Buku 17; interpretasi mendalam nilai p, signifikansi statistis versus praktis, dan peta pemilihan uji menjadi milik Buku 18.</p>

<ol>
  <li>Bab 1: Kerangka Keputusan Pengujian Hipotesis dan Dua Jenis Galat</li>
  <li>Bab 2: Kesalahan Tipe I (α) dan Pengendalian Positif Palsu</li>
  <li>Bab 3: Taraf Nyata (Significance Level) dan Penetapan Ambang Kritis</li>
  <li>Bab 4: Kesalahan Tipe II (β) dan Risiko Gagal Mendeteksi Efek</li>
  <li>Bab 5: Daya Uji Statistik (1 − β) dan Perumusannya</li>
  <li>Bab 6: Hubungan Timbal Balik α, β, dan Optimasi Wilayah Kritis</li>
  <li>Bab 7: Pengaruh Ukuran Sampel terhadap Daya Uji</li>
  <li>Bab 8: Daya Uji dan Ukuran Efek (Effect Size)</li>
  <li>Bab 9: Menentukan Ukuran Sampel untuk Daya Tertentu</li>
  <li>Bab 10: Kurva Daya Uji dan Kurva Karakteristik Operasi (OC)</li>
  <li>Bab 11: Tabel Keputusan, Ringkasan Galat, dan Komunikasi Risiko</li>
  <li>Bab 12: Kesalahan Umum dan Jebakan Daya Uji</li>
  <li>Bab 13: Latihan Terarah Kesalahan Tipe I dan Taraf Nyata</li>
  <li>Bab 14: Latihan Terarah Daya Uji dan Ukuran Sampel</li>
  <li>Bab 15: Soal Cerita Pengendalian Mutu dengan Daya Rendah</li>
  <li>Bab 16: Menaksir Daya Uji dan Analisis Sensitivitas</li>
  <li>Bab 17: Daya Uji dalam Perancangan Penelitian</li>
  <li>Bab 18: Kajian Kasus Menyeluruh: Rencana Uji Obat Konfirmatori</li>
</ol>

<details>
<summary><h2>Bab 1: Kerangka Keputusan Pengujian Hipotesis dan Dua Jenis Galat</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan peta keputusan biner antara status populasi yang tak teramati dan tindakan statistik pada sampel. Fokusnya adalah taksonomi empat luaran pengujian beserta konteks sejarah kerangka Neyman–Pearson (1933), tanpa mengulang perumusan H₀ dan H₁ dari Buku 14.</p>

  <details>
  <summary><h3>A. Matriks keputusan 2×2: empat kemungkinan hasil uji</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan antara kebenaran parameter θ di populasi dan keputusan menolak atau gagal menolak H₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan 2×2 untuk kasus pengujian konkret dan menamai keempat selnya menggunakan simbol probabilitas baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status populasi sejati: H₀ benar berhadapan dengan H₁ benar</li>
    <li>Keputusan sampel: tolak H₀ versus gagal menolak H₀</li>
    <li>Identifikasi empat probabilitas bersyarat: 1−α, α, β, dan 1−β</li>
    <li>Mengapa kolom H₀ benar dan kolom H₁ benar tidak saling dijumlahkan ke 1</li>
    <li>Rujukan asal kerangka perilaku induktif: Neyman & Pearson (1933), Philos. Trans. R. Soc. Lond. A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H₀ menyatakan hipotesis nol; H₁ hipotesis alternatif; α = P(Tolak H₀ | H₀ benar) peluang galat Tipe I; β = P(Gagal tolak H₀ | H₁ benar) peluang galat Tipe II; 1−α tingkat kepercayaan keputusan benar negatif; 1−β daya uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan dua ruang parameter saling lepas Θ₀ dan Θ₁. 2) Tetapkan aturan tolak R pada ruang sampel. 3) Hitung P(X∈R | θ∈Θ₀) untuk galat Tipe I dan P(X∉R | θ∈Θ₁) untuk galat Tipe II. 4) Pastikan jumlah baris bersyarat bernilai tepat 1 untuk θ tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inspeksi kabel serat optik menguji H₀: redaman μ ≤ 0,30 dB/km (lolos) lawan H₁: μ > 0,30 dB/km (cacat). Jika aturan tolak menghasilkan α = 0,04 dan β = 0,18 pada μ = 0,34 dB/km, maka benar negatif = 0,96 dan benar positif = 0,82. Latihan: Susun tabel 2×2 untuk uji alarm kebakaran gedung dan identifikasi mana yang α serta mana yang β.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan struktur logis empat luaran dan probabilitas bersyaratnya; perhitungan statistik uji Z, t, atau nilai kritis spesifik berada di Buku 16–17.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perumusan H₀, H₁, dan daerah kritis dari Buku 14, lalu menjadi kerangka baca bagi Bab 2 (galat Tipe I) dan Bab 4 (galat Tipe II).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan P(H₀ benar | Tolak H₀) sebagai α padahal α dikondisikan pada H₀ benar, bukan pada keputusan tolak.</p>
  </details>

  <details>
  <summary><h3>B. Menimbang konsekuensi asimetris: alarm palsu vs deteksi terlewat</h3></summary>
  <p><strong>Catatan:</strong> Membahas bobot kerugian praktis akibat menolak H₀ yang benar dibanding gagal menolak H₁ yang benar di lintas disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan kerugian galat Tipe I dan Tipe II pada skenario dunia nyata untuk menentukan batas α dan β yang proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alarm palsu (false positive) pada uji mutu, keamanan siber, dan skrining klinis</li>
    <li>Deteksi terlewat (false negative) pada evaluasi obat penyelamat nyawa dan uji struktural</li>
    <li>Fungsi kerugian linier ilustratif (pengantar keputusan, bukan rumus eksplisit ICH E9): L(α,β) = c₁·π₀·α + c₂·π₁·β</li>
    <li>Peran etika dan standar profesi dalam memilih batas galat (ICH E9, 1998)</li>
    <li>Perbedaan beban pembuktian antara uji konfirmatori dan uji eksploratori</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c₁ menyatakan biaya satu kejadian galat Tipe I; c₂ biaya satu kejadian galat Tipe II; π₀ = P(H₀ benar) dan π₁ = 1−π₀ peluang awal kondisi populasi dalam analisis risiko keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar dampak finansial, klinis, atau keselamatan masing-masing galat. 2) Tetapkan rasio c₂/c₁ berdasarkan toleransi risiko domain. 3) Pilih batas α lebih ketat saat c₁ jauh melampaui c₂, atau kendalikan β lebih rendah saat c₂ dominan. 4) Dokumentasikan alasan penetapan sebelum pengumpulan data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skrining awal anemia di puskesmas, melewatkan pasien berat (β) lebih mahal daripada pemeriksaan ulang konfirmasi (α), sehingga rasio c₂/c₁ misalnya 4:1 mendorong daya tinggi 0,90–0,95 dengan α = 0,10. Latihan: Tentukan apakah α atau β yang lebih kritis pada sistem deteksi retak sayap pesawat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori keputusan Bayesian penuh maupun estimasi posterior biaya; analisis berfokus pada pemilihan α dan β dalam kerangka frequentist.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan tabel 2×2 dari Subbab 1.A dan memandu pemilihan taraf nyata di Bab 3 serta target daya di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pasangan baku α = 0,05 dan β = 0,20 secara otomatis tanpa mempertimbangkan asimetri biaya galat nyata.</p>
  </details>

  <details>
  <summary><h3>C. Uji binomial diskrit sebagai model intuitif dua galat</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan α dan β secara eksak menggunakan percobaan lemparan koin atau unit cacat tanpa aproksimasi normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat Tipe I dan Tipe II eksak dari sebaran binomial B(n, p) menggunakan fungsi distribusi kumulatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model uji proporsi H₀: p = 0,50 lawan H₁: p = 0,70 dengan n = 20</li>
    <li>Penentuan titik kritis diskrit k untuk wilayah tolak K ≥ k</li>
    <li>Perhitungan α eksak = P(K ≥ k | p = 0,50)</li>
    <li>Perhitungan β eksak = P(K < k | p = 0,70)</li>
    <li>Keterbatasan lompatan diskrit probabilitas (referensi Casella & Berger, 2002, Bab 8)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K ~ Binomial(n, p) adalah cacah keberhasilan dalam n percobaan Bernoulli independen identik; k adalah ambang kritis bilangan bulat sehingga wilayah tolak R = {K ≥ k}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan n = 20, p₀ = 0,50, p₁ = 0,70. 2) Pilih ambang kritis k = 15. 3) Hitung α = 1 − Σ P(K=j | p₀) untuk j=0..14. 4) Hitung β = Σ P(K=j | p₁) untuk j=0..14 dan daya = 1−β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan n = 20 dan k = 15, P(K ≥ 15 | p = 0,50) = 0,0207 (galat Tipe I eksak) dan P(K ≤ 14 | p = 0,70) = 0,5836 sehingga daya = 0,4164. Latihan: Hitung ulang α dan β bila ambang kritis digeser ke k = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian proporsi skala besar dengan aproksimasi normal atau uji beda dua proporsi dibahas khusus di Buku 17, bukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi fondasi diskrit sebelum memasuki galat pada peubah acak kontinu di Bab 2 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap β = 1 − α atau mengabaikan fakta bahwa pada peubah diskrit α eksak jarang tepat sama dengan 0,05.</p>
  </details>

  <details>
  <summary><h3>D. Dualisme Fisher dan Neyman–Pearson dalam sejarah inferensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan filosofis antara uji signifikansi Fisher dan pengujian hipotesis Neyman–Pearson yang melahirkan konsep galat Tipe II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan logika nilai p Fisherian dengan kontrol jangka panjang α dan β dalam kerangka Neyman–Pearson.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji signifikansi Fisher (1925): hanya H₀ dan satu nilai p kontinu</li>
    <li>Kerangka Neyman–Pearson (1933): memerlukan H₁ eksplisit untuk mendefinisikan β</li>
    <li>Mengapa konsep daya uji tidak ada tanpa hipotesis alternatif tertentu</li>
    <li>Sintesis praktik modern dan kritik pencampuran mekanis (Wasserstein & Lazar, 2016)</li>
    <li>Konsekuensi pelaporan di jurnal ilmiah bereputasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai p Fisher mengukur ketidakcocokan data terhadap H₀ tanpa menetapkan H₁; taraf nyata α Neyman–Pearson adalah batas atas tingkat penolakan keliru jangka panjang yang ditetapkan sebelum uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan laporan ukuran efek dan ketidakpastian dari aturan keputusan biner. 2) Saat memakai kerangka Neyman–Pearson, wajib nyatakan α, β, dan efek sasaran Δ sebelum sampling. 3) Hindari memperlakukan nilai p tunggal sebagai estimasi α ataupun peluang H₀ benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Survei kepuasan pelanggan tanpa batas Δ dan n terencana hanya layak memakai interpretasi ketidakpastian deskriptif ala estimasi, bukan klaim 'gagal menolak H₀ dengan daya memadai'. Latihan: Bandingkan dua kutipan artikel riset dan klasifikasikan apakah memakai kerangka Fisher atau Neyman–Pearson.</p>
  <h4>Batas Cakupan</h4>
  <p>Perdebatan mendalam tentang salah tafsir nilai p, p-hacking, dan penggantian ambang 0,05 dibahas tuntas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dasar filosofis Buku 14 dengan aturan keputusan optimal pada Lemma Neyman–Pearson (Bab 6 Subbab C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai p hasil sampel sama dengan taraf nyata α yang telah ditetapkan di awal rancangan studi.</p>
  </details>

  <details>
  <summary><h3>E. Terminologi frekuensi jangka panjang vs probabilitas tunggal</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan makna probabilistik dari α, β, dan 1−β pada pengulangan eksperimen hipotetis independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pernyataan α = 0,05 dan daya = 0,80 dalam bahasa frekuensi jangka panjang tanpa jatuh ke kekeliruan transposisi bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi frequentist: perilaku prosedur uji jika diulang M kali menuju tak hingga</li>
    <li>Pebedaan P(A | B) dan P(B | A) dengan ilustrasi pohon peluang</li>
    <li>Mengapa status benar/salah suatu H₀ spesifik bersifat tetap (deterministik), bukan acak</li>
    <li>Dampak laju dasar (base rate) terhadap nilai prediksi positif (PPV) uji</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Introduction to Mathematical Statistics</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PPV = (π₁·(1−β)) / (π₁·(1−β) + π₀·α) menyatakan proporsi temuan 'signifikan' yang benar-benar berasal dari H₁ sejati; FDR = 1 − PPV menyatakan laju penemuan palsu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan prevalensi efek sejati π₁ = P(H₁ benar). 2) Kalikan π₁ dengan daya (1−β) untuk memperoleh proporsi temuan benar. 3) Kalikan (1−π₁) dengan α untuk memperoleh temuan palsu. 4) Bagi temuan benar dengan total penolakan H₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya 10% hipotesis yang diuji benar-benar memiliki efek (π₁ = 0,10), dengan α = 0,05 dan daya 1−β = 0,80, maka PPV = (0,10×0,80)/(0,10×0,80 + 0,90×0,05) = 0,08/0,125 = 0,64; artinya 36% hasil signifikan justru positif palsu. Latihan: Hitung PPV bila daya turun menjadi 0,20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan PPV di sini terbatas sebagai konsekuensi langsung α dan β; metode kendali FDR Benjamini–Hochberg pada uji ganda tidak diuraikan penuh di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi risiko positif palsu untuk pembahasan studi berdaya rendah (Bab 12 & 15) serta pengujian ganda (Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa dengan α = 0,05 maka hanya 5% dari seluruh temuan yang dipublikasikan merupakan positif palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kesalahan Tipe I (α) dan Pengendalian Positif Palsu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara mendalam kesalahan Tipe I (menolak H₀ yang benar), perhitungannya pada sebaran kontinu dan diskrit, serta lonjakan peluang positif palsu saat pengujian dilakukan berulang kali atau terpengaruh data.</p>

  <details>
  <summary><h3>A. Menghitung galat Tipe I pada wilayah kritis kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan nilai α langsung dari integral kepadatan peluang statistik uji di bawah asumsi H₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang galat Tipe I secara analitis dari batas kritis variabel baku Z maupun skala asli rata-rata sampel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas kritis satu sisi kanan, satu sisi kiri, dan dua sisi</li>
    <li>Hubungan luas ekor f(t | θ₀) dengan peluang α</li>
    <li>Transformasi titik kritis dari skala asli X̄ ke statistik Z</li>
    <li>Pembuktian α tepat untuk hipotesis nol sederhana θ = θ₀</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f₀(x) adalah fungsi kepadatan peluang statistik uji di bawah H₀; R adalah daerah kritis; α = ∫_R f₀(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rumuskan H₀: μ = μ₀ dengan simpangan baku σ diketahui dan ukuran sampel n. 2) Hitung galat baku SE = σ/√n. 3) Untuk uji satu sisi kanan dengan batas kritis c, hitung α = 1 − Φ((c − μ₀)/SE). 4) Untuk uji dua sisi simetris |X̄ − μ₀| ≥ d, hitung α = 2·(1 − Φ(d/SE)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 25, σ = 15 (SE = 3), dan H₀: μ = 100, jika manajer menetapkan batas tolak X̄ ≥ 105, maka α = 1 − Φ((105−100)/3) = 1 − Φ(1,6667) = 0,0478. Latihan: Tentukan batas tolak c agar α tepat 0,025 pada sisi kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan statistik uji normal untuk membedah konsep α; kasus σ tak diketahui dengan sebaran t dibahas penuh di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil struktur wilayah kritis dari Buku 14 dan langsung dipakai untuk menurunkan taraf nyata di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi simpangan baku σ dengan √n ketika mengonversi batas kritis dari skala rata-rata sampel ke skor Z.</p>
  </details>

  <details>
  <summary><h3>B. Inflasi kesalahan Tipe I pada pengujian ganda (FWER)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menjalankan banyak uji independen pada α per uji meningkatkan peluang minimal satu positif palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju galat keluarga (FWER) dan menerapkan koreksi Bonferroni serta Šidák sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang minimal satu galat Tipe I pada m uji independen</li>
    <li>Koreksi Bonferroni α* = α_FWER / m yang konservatif</li>
    <li>Koreksi Šidák α* = 1 − (1 − α_FWER)^(1/m)</li>
    <li>Kapan koreksi diperlukan: titik akhir primer ganda (ICH E9, 1998)</li>
    <li>Trade-off drastis: memperketat α* memperbesar β secara otomatis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FWER = P(sedikitnya satu H₀ benar ditolak) = 1 − (1 − α)^m untuk m uji independen dengan semua H₀ benar; α* adalah taraf nyata terpakai per uji individual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi jumlah perbandingan simultan m. 2) Hitung inflasi tanpa koreksi FWER = 1 − (1 − α)^m. 3) Terapkan Bonferroni α* = α_target / m. 4) Bandingkan dengan Šidák α* = 1 − (1 − α_target)^(1/m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjalankan m = 5 uji independen pada α = 0,05 menghasilkan FWER = 0,2262 (22,6%); dengan m = 10, FWER melonjak ke 0,4013 (40,1%). Untuk menjaga FWER ≤ 0,05 pada m = 5, Bonferroni menuntut α* = 0,0100 dan Šidák menuntut α* = 0,0102. Latihan: Hitung FWER dan koreksi Bonferroni untuk m = 8 uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur bertahap Holm, Hochberg, serta peta lengkap pengendalian FDR untuk ratusan uji berada di cakupan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung mengapa perencanaan daya uji ganda di Bab 18 membutuhkan alokasi α yang lebih ketat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa koreksi Bonferroni tidak berdampak pada daya uji padahal memperkecil α* langsung menaikkan β.</p>
  </details>

  <details>
  <summary><h3>C. Mengintip data (optional stopping) dan lonjakan α riil</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana menghentikan pengambilan sampel lebih awal setelah melihat hasil signifikan merusak kendali α nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mekanisme inflasi galat Tipe I akibat pengintipan data berulang dan membedakannya dari uji sekuensial terencana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi pengintipan data: menguji ulang setiap tambahan batch sampel</li>
    <li>Mengapa peluang penolakan keliru naik melewati 0,05 tanpa batas koreksi</li>
    <li>Perbedaan optional stopping ad-hoc vs desain sekuensial grup terencana</li>
    <li>Prinsip preregistrasi ukuran sampel sebelum pengumpulan data</li>
    <li>Rujukan: Lakens (2022), Collabra: Psychology</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α_nom adalah taraf nyata nominal per analisis; α_eff adalah laju galat Tipe I efektif kumulatif di sepanjang K titik pengintipan data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan aturan penghentian secara eksplisit sebelum sampling dimulai. 2) Jika tidak memakai koreksi sekuensial, tahan seluruh uji hingga n penuh tercapai. 3) Untuk studi yang memang membutuhkan analisis interim, gunakan alokasi batas α (alpha spending) atau batas Pocock/O'Brien–Fleming.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peneliti mengumpulkan 20 data, menguji pada α = 0,05; bila belum signifikan ia menambah 20 data lagi lalu menguji ulang (total 2 kali lihat). Tanpa penyesuaian, peluang minimal satu positif palsu naik di atas 0,05 (sekitar 0,08–0,09 bergantung korelasi antar-tampilan). Latihan: Rancang kebijakan penghentian data untuk eksperimen A/B laman pendaftaran agar α kumulatif tetap ≤ 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi batas O'Brien–Fleming dan fungsi alpha-spending Lan–DeMets penuh dibahas dalam literatur uji klinis lanjut, bukan diturunkan lengkap di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2 Subbab B dan menyiapkan disiplin perencanaan n tetap sebelum masuk ke Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menambah sampel 'hanya sedikit lagi' ketika p = 0,06 menjaga α = 0,05 tetap berlaku sah.</p>
  </details>

  <details>
  <summary><h3>D. Galat Tipe I pada hipotesis nol komposit (H₀: θ ≤ θ₀)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ukuran uji (size) sebagai nilai supremum peluang penolakan di seluruh wilayah parameter nol θ ∈ Θ₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan antara ukuran uji (size) supremum dan tingkat signifikansi (level) pada hipotesis nol satu sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ukuran uji α* = sup_{θ∈Θ₀} P_θ(Tolak H₀)</li>
    <li>Mengapa titik batas θ = θ₀ umumnya memaksimalkan galat Tipe I</li>
    <li>Sifat monoton fungsi kuasa pada keluarga distribusi normal</li>
    <li>Perbedaan uji 'size α' tepat vs uji 'level α' (≤ α)</li>
    <li>Rujukan: Casella & Berger (2002), Statistical Inference, Definisi 8.3.5–8.3.6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Θ₀ adalah himpunan parameter hipotesis nol; β(θ) = P_θ(X∈R) fungsi penolakan; size = sup_{θ∈Θ₀} β(θ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan fungsi penolakan P_θ(X∈R) sebagai fungsi θ. 2) Periksa kemonotonan fungsi terhadap θ di dalam Θ₀. 3) Evaluasi batas atas supremum (biasanya pada titik perbatasan θ₀). 4) Pastikan sup ≤ α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk H₀: μ ≤ 100 dengan aturan tolak X̄ ≥ 104,935 (n=25, σ=15), saat μ = 100 peluang tolak adalah 0,050; saat μ = 97 peluang tolak turun menjadi 1 − Φ((104,935−97)/3) = 0,0041. Supremum tetap 0,050 di batas μ = 100. Latihan: Buktikan apakah aturan tolak dua sisi juga memiliki supremum tunggal pada θ = θ₀.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal kemonotonan rasio kemungkinan umum (MLR) berada di luar buku pengantar ini dan dirujuk ke Casella & Berger (2002).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas kritis satu titik (Bab 2 Subbab A) dengan kurva daya menyeluruh di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa seluruh nilai μ di dalam H₀: μ ≤ 100 memiliki peluang galat Tipe I tepat sebesar 0,05.</p>
  </details>

  <details>
  <summary><h3>E. Dampak pelanggaran asumsi normalitas & independensi terhadap α</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bagaimana autokorelasi atau kemencengan ekstrem dapat membuat α aktual melenceng jauh dari α nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprediksi arah distorsi α ketika asumsi independensi atau homogenitas varians dilanggar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Autokorelasi positif menyusutkan galat baku semu sehingga α aktual membengkak</li>
    <li>Ukuran sampel kecil pada distribusi miring berat mengganggu uji dua sisi</li>
    <li>Uji varians sama pada sampel tak seimbang (n₁≠n₂) merusak ketahanan α</li>
    <li>Pentingnya diagnostik prasyarat sebelum membaca ambang penolakan</li>
    <li>Rujukan: Montgomery (2020), Introduction to Statistical Quality Control</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ρ₁ menyatakan autokorelasi lag-1 antar-observasi; n_eff ≈ n·(1−ρ₁)/(1+ρ₁) perkiraan ukuran sampel efektif deret AR(1) sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa independensi observasi melalui plot urutan waktu atau konteks rancangan. 2) Bila ρ₁ > 0, taksir ukuran sampel efektif n_eff. 3) Evaluasi apakah α aktual masih terkendali di dekat α nominal. 4) Pertimbangkan metode pengelompokan (cluster) atau uji nonparametrik bila asumsi rusak parah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran suhu reaktor tiap detik sebanyak n = 100 dengan korelasi berurutan ρ₁ = 0,60 hanya setara informasi efektif n_eff ≈ 100×(0,40/1,60) = 25 amatan bebas; memakai SE dari n = 100 menggandakan z hitung sehingga α nominal 0,05 membengkak tajam menjadi di atas 0,30. Latihan: Taksir n_eff untuk n = 60 dan ρ₁ = 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan deret waktu penuh dan model campuran (mixed models) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan peringatan ketahanan asumsi sebelum menghitung ukuran sampel ideal di Bab 9 dan studi mutu Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa memiliki banyak titik data yang berkorelasi otomatis menjamin α aktual sesuai angka tabel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Taraf Nyata (Significance Level) dan Penetapan Ambang Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada pemilihan taraf nyata α sebelum pengumpulan data, perbedaan α nominal versus α eksak pada data diskrit, serta konsekuensi salah pilih α satu sisi terhadap dua sisi.</p>

  <details>
  <summary><h3>A. Taraf nyata nominal vs aktual pada uji diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa aturan α ≤ 0,05 pada sebaran diskrit menghasilkan α aktual yang lebih konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai kritis bilangan bulat terbesar atau terkecil yang memenuhi batas taraf nyata nominal α ≤ α_target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian taraf nyata nominal sebagai batas atas (≤)</li>
    <li>Konsekuensi sifat lompatan CDF binomial/Poisson</li>
    <li>Aturan konservatif: pilih k dengan P(X≥k|H₀) ≤ α_target dan P(X≥k−1|H₀) > α_target</li>
    <li>Efek konservatisme α aktual terhadap penurunan daya uji</li>
    <li>Rujukan: Casella & Berger (2002), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α_nom adalah batas target yang ditetapkan analis; α_akt = P(X∈R | θ₀) adalah probabilitas tepat yang benar-benar terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan α_nom = 0,05. 2) Susun tabel peluang ekor P(K ≥ k | p₀). 3) Pilih k terkecil yang ekornya ≤ α_nom. 4) Laporkan α_akt bersama α_nom secara transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 20, p₀ = 0,50, P(K ≥ 14) = 0,0577 (> 0,05) sedangkan P(K ≥ 15) = 0,0207 (≤ 0,05). Jadi titik kritis konservatif adalah k = 15 dengan α_akt = 0,0207. Latihan: Cari titik kritis k untuk α_nom = 0,01 pada sebaran yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji acak (randomized test) berbasis peubah bantu seragam kecuali sebagai catatan teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti contoh binomial Bab 1 Subbab C dan memengaruhi posisi kurva daya diskrit di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'α = 0,05' untuk uji binomial n=20 tanpa menyebutkan bahwa tingkat galat aktualnya hanya 0,0207.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi α = 0,05, 0,01, dan 0,10 lintas disiplin</h3></summary>
  <p><strong>Catatan:</strong> Meninjau alasan historis pemilihan ambang 0,05 dan membandingkannya dengan kebutuhan ketelitian riset modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih taraf nyata yang sesuai konteks bidang studi disertai justifikasi eksplisit alih-alih sekadar tradisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul konvensi 0,05 pada tabel pertanian Fisher (1925)</li>
    <li>Standar ketat 0,01 atau 5σ di fisika partikel untuk klaim penemuan</li>
    <li>Standar longgar 0,10 pada studi percontohan (pilot) dan skrining awal</li>
    <li>Usulan pembenaran taraf nyata (justify your alpha) dalam literatur modern</li>
    <li>Rujukan: Wasserstein & Lazar (2016), Am. Stat. 70(2):129–133</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α = 0,05 berarti batas galat Tipe I 5%; 5σ pada sebaran normal satu sisi setara α ≈ 2,87×10⁻⁷.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi risiko positif palsu serta biaya sampel domain. 2) Bandingkan konsekuensi memilih α = 0,01, 0,05, atau 0,10 terhadap n yang dibutuhkan. 3) Tetapkan α di protokol sebelum melihat data. 4) Tulis justifikasi tertulis satu paragraf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam uji keamanan rem kendaraan baru, standar 0,01 mungkin dipilih untuk mencegah klaim 'aman palsu'; sementara dalam skrining bahan baku eksperimental tahap awal, α = 0,10 dipakai agar tidak melewatkan kandidat potensial (daya lebih tinggi). Latihan: Bandingkan n yang diperlukan untuk efek d = 0,5 dan daya 0,80 saat α diturunkan dari 0,05 ke 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat rekomendasi wajib satu angka baku; setiap disiplin menentukan standar tata kelola sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pertimbangan asimetri biaya di Bab 1 Subbab B dan dipakai dalam perhitungan n di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih α = 0,01 semata-mata agar tampak 'lebih ilmiah' tanpa menyadari bahwa n yang dibutuhkan melonjak hampir 50%.</p>
  </details>

  <details>
  <summary><h3>C. Uji satu sisi vs dua sisi: alokasi daerah kritis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara membagi anggaran taraf nyata α pada satu ekor versus dua ekor terhadap kepekaan deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan nilai kritis Z dan daya uji antara alokasi satu sisi dan dua sisi pada taraf nyata sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian α penuh di satu ekor vs α/2 di setiap ekor</li>
    <li>Nilai kritis baku normal: 1,6449 (satu sisi) vs 1,9600 (dua sisi)</li>
    <li>Keuntungan daya uji satu sisi jika arah efek benar-benar pasti</li>
    <li>Bahaya kebutaan total terhadap efek nyata yang berlawanan arah</li>
    <li>Rujukan: ICH E9 (1998) preferensi uji dua sisi pada uji klinis konfirmatori</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>z_{1−α} adalah kuantil normal baku untuk uji satu sisi; z_{1−α/2} kuantil normal baku untuk uji dua sisi simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan apakah arah berlawanan secara ilmiah mustahil atau memang tidak relevan bagi keputusan. 2) Jika tidak pasti, wajib gunakan uji dua sisi α/2 per ekor. 3) Hanya gunakan satu sisi bila didasari teori kuat dan ditetapkan sebelum data terkumpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada α = 0,05, titik kritis turun dari z = 1,9600 (dua sisi) menjadi z = 1,6449 (satu sisi). Pergeseran 0,3151 satuan standar tersebut memangkas jumlah sampel sekitar 21% untuk daya 0,80, tetapi uji satu sisi kanan tidak akan pernah menolak H₀ betapa pun besarnya penurunan rata-rata. Latihan: Tentukan rasio n satu sisi terhadap dua sisi untuk α = 0,01 dan daya 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaksanaan uji t atau Z satu/dua sisi pada dataset riil merupakan fokus Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menentukan konstanta z_{1−α} atau z_{1−α/2} pada seluruh rumus daya di Bab 5–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah uji dua sisi menjadi satu sisi setelah melihat arah hasil sampel hanya agar p yang semula 0,08 tampak menjadi 0,04.</p>
  </details>

  <details>
  <summary><h3>D. Keterkaitan ambang taraf nyata dengan selang kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesepadanan matematis antara selang kepercayaan (1−α) dua sisi dan wilayah penerimaan uji taraf nyata α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keputusan penolakan H₀ langsung dari selang kepercayaan serta membaca presisi estimasi di samping α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dualitas inversi: θ₀ ∉ SK(1−α) ekuivalen dengan tolak H₀ pada α</li>
    <li>Pengaruh lebar selang kepercayaan terhadap daya deteksi</li>
    <li>Mengapa SK yang sangat lebar mengindikasikan daya uji rendah</li>
    <li>Pemanfaatan selang kepercayaan untuk membedakan efek nihil vs tak pasti</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SK(1−α) = [X̄ − z_{1−α/2}·SE, X̄ + z_{1−α/2}·SE] adalah selang kepercayaan dua sisi pada tingkat kepercayaan 1−α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bangun SK(1−α) bagi parameter sasaran. 2) Periksa apakah nilai nol θ₀ berada di dalam atau di luar selang. 3) Periksa juga apakah batas efek bermakna Δ berada di luar selang untuk menilai ketegasan bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Estimasi selisih penurunan tekanan darah adalah 2,0 mmHg dengan SK 95% [−1,5; 5,5] mmHg. Nilai 0 berada di dalam selang (gagal tolak H₀ pada α=0,05), tetapi efek penting secara klinis Δ = 4,0 mmHg juga masih di dalam selang—tandanya studi belum berdaya cukup. Latihan: Interpretasikan SK 95% [0,1; 0,4] mmHg jika Δ minimal klinis = 3,0 mmHg.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembentukan selang kepercayaan bagi berbagai parameter dibahas terpisah dalam rumpun estimasi (Buku 10–13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju bahasan pembedaan ketiadaan bukti vs bukti ketiadaan di Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa dua selang kepercayaan 95% yang sedikit tumpang tindih pasti gagal berbeda pada uji dua sisi α = 0,05.</p>
  </details>

  <details>
  <summary><h3>E. Preregistrasi dan dokumentasi spesifikasi α di protokol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan elemen wajib spesifikasi taraf nyata pada protokol riset agar keputusan pengujian dapat diaudit pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun blok spesifikasi taraf nyata yang lengkap, jelas, dan tahan terhadap kecenderungan penyesuaian pasca-data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima butir spesifikasi: H₀/H₁, arah uji, nilai α, metode koreksi ganda, aturan henti</li>
    <li>Bahaya derajat kebebasan peneliti (researcher degrees of freedom)</li>
    <li>Pemisahan jelas antara analisis primer konfirmatori dan eksploratori</li>
    <li>Rujukan regulasi: Statistical Analysis Plan (SAP) dalam ICH E9 (1998)</li>
    <li>Peran dokumentasi dalam menjaga kredibilitas studi ulangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SAP (Statistical Analysis Plan) adalah dokumen teknis yang mengunci metode uji, batas α, definisi titik akhir, dan aturan ukuran sampel sebelum pembukaan data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis hipotesis primer secara presisi. 2) Kunci α dan sifat satu/dua sisi. 3) Tetapkan strategi alokasi α bila terdapat lebih dari satu titik akhir. 4) Simpan stempel waktu sebelum pengambilan sampel dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok SAP singkat untuk uji lampu LED: 'Titik akhir primer: umur pakai rata-rata (jam). H₀: μ ≤ 10.000 jam vs H₁: μ > 10.000 jam (α = 0,025 satu sisi). Pengujian dilakukan sekali setelah n = 40 unit selesai diuji penuh tanpa analisis interim.' Latihan: Lengkapi blok SAP serupa untuk uji perbandingan dua kemasan tahan lembap.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum dan pengajuan regulasi dokumen uji klinis berada di luar ruang lingkup buku matematika statistika ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2 Subbab C dan digunakan langsung pada kajian kasus rencana uji obat di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pilihan uji satu/dua sisi dan batas α tidak tertulis hingga tahap pengolahan data selesai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kesalahan Tipe II (β) dan Risiko Gagal Mendeteksi Efek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan secara kuantitatif mengapa kesalahan Tipe II bukan satu angka tunggal melainkan fungsi dari nilai parameter sejati di bawah H₁, serta faktor-faktor yang memperbesar risiko melewatkan efek nyata.</p>

  <details>
  <summary><h3>A. Menghitung β sebagai fungsi nilai alternatif spesifik θ₁</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghitung peluang gagal menolak H₀ ketika parameter populasi sejati berada pada suatu nilai alternatif θ₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung β(μ₁) untuk uji normal satu sisi dan memahami ketergantungan β pada jarak |μ₁ − μ₀|.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa H₁ komposit tidak memiliki satu nilai β tunggal</li>
    <li>Langkah menggeser distribusi sampel dari pusat μ₀ ke pusat μ₁</li>
    <li>Luas daerah penerimaan H₀ di bawah kurva alternatif</li>
    <li>Pengaruh tanda arah alternatif terhadap nilai β</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>β(θ₁) = P(X ∉ R | θ = θ₁) menyatakan peluang menerima/gagal menolak H₀ ketika nilai parameter sebenarnya adalah θ₁ ∈ Θ₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas kritis x_c dari H₀ dan α. 2) Ganti pusat sebaran sampel menjadi μ₁. 3) Untuk uji sisi kanan (tolak bila X̄ ≥ x_c), hitung β(μ₁) = Φ((x_c − μ₁)/(σ/√n)). 4) Periksa kewajaran: semakin jauh μ₁ ke kanan, semakin kecil β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan Bab 2 (μ₀ = 100, σ = 15, n = 25, SE = 3, α = 0,05 satu sisi kanan), batas kritis x_c = 100 + 1,6449×3 = 104,93. Jika ternyata μ₁ = 106, maka β(106) = Φ((104,93 − 106)/3) = Φ(-0,3551) = 0,3612 (daya = 0,6388). Latihan: Hitung β ketika μ₁ = 109 dan μ₁ = 103.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan terfokus pada β satu sisi normal dengan σ diketahui; kasus dua sisi ada di Subbab 4.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebalikan langsung dari fungsi daya 1−β(θ) yang dianalisis penuh pada Bab 5 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari nilai β langsung dari tabel distribusi H₀ tanpa menggeser pusat rata-rata ke μ₁.</p>
  </details>

  <details>
  <summary><h3>B. Efek simpangan baku σ terhadap pembengkakan β</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana derau pengukuran dan keragaman biologis/proses yang tinggi menyamarkan sinyal perbedaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengkuantifikasi peningkatan β akibat naiknya simpangan baku σ ketika n, α, dan Δ tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio sinyal terhadap derau (Δ / SE)</li>
    <li>Mengapa variasi populasi besar memperlebar sebaran X̄</li>
    <li>Peran pengurangan galat pengukuran (kalibrasi alat, desain berpasangan)</li>
    <li>Hubungan kuadratik: menggandakan σ butuh 4 kali n agar β tetap</li>
    <li>Rujukan: Montgomery (2020), pengendalian variasi proses</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>σ simpangan baku populasi; SE = σ/√n galat baku rata-rata sampel; δ = Δ/σ jarak terstandar dalam satuan simpangan baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE untuk σ awal dan σ baru. 2) Evaluasi batas kritis x_c pada masing-masing σ. 3) Hitung kembali β(μ₁) = Φ((x_c − μ₁)/SE). 4) Identifikasi opsi penurunan σ lewat desain eksperimen sebelum menambah n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 25, α = 0,05 satu sisi kanan, dan selisih μ₁ − μ₀ = 6, saat σ = 15 (SE = 3) diperoleh β = 0,3612. Bila derau alat naik membuat σ = 20 (SE = 4), maka x_c = 106,58 dan β(106) melonjak ke Φ(0,145) = 0,5576 — lebih dari separuh peluang efek terlewat. Latihan: Tentukan berapa n baru agar β kembali ke 0,3612 pada σ = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi reduksi varians lewat pemblokan (blocking) atau kovariat ANCOVA dibahas ringkas sebagai opsi desain di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman sensitivitas daya terhadap asumsi σ pada perencanaan ukuran sampel Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai taksiran σ dari satu sampel kecil tanpa memperhitungkan ketidakpastiannya sehingga meremehkan β sebenarnya.</p>
  </details>

  <details>
  <summary><h3>C. β yang tak terhindarkan saat θ₁ mendekati θ₀</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara geometris bahwa di sekitar batas H₀, nilai β selalu mendekati 1−α berapa pun besar sampelnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas fundamental mengapa perbedaan yang terlalu kecil mustahil terdeteksi tanpa ukuran sampel raksasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit β(θ₁) saat θ₁ → θ₀ sama dengan 1 − α</li>
    <li>Bentuk kontinu fungsi penolakan pada parameter dekat nol</li>
    <li>Pentingnya menetapkan selisih minimum bermakna (SESOI / Δ_min)</li>
    <li>Mengapa kita tidak merancang uji untuk efek 'mendekati nol'</li>
    <li>Rujukan: Lakens (2022), penetapan efek terkecil yang relevan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ_min (SESOI) adalah smallest effect size of interest, yaitu perbedaan terkecil yang secara ilmiah atau praktis layak dideteksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan Δ_min berdasarkan manfaat klinis, ekonomi, atau rekayasa. 2) Evaluasi β khusus pada θ₁ = θ₀ + Δ_min. 3) Tolak permintaan merancang β rendah untuk Δ yang tidak relevan praktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada α = 0,05 satu sisi, bila efek sejati hanya μ₁ − μ₀ = 0,01 dengan σ = 15 dan n = 25, maka β(100,01) = Φ(1,6449 − 0,0033) = 0,950 — hampir sama dengan 1 − α = 0,95. Bahkan dengan n = 10.000, β masih 0,943. Latihan: Hitung β untuk μ₁ − μ₀ = 0,05 pada n = 1.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ekuivalensi (TOST) untuk membuktikan efek berada di bawah ±Δ_min berada di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan ekspektasi sebelum membahas penentuan ukuran sampel (Bab 9) dan kesalahan tafsir gagal tolak H₀ (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang studi dengan Δ = 0,01 hanya demi membuktikan 'semua perbedaan sekecil apa pun' sehingga biaya sampel tidak masuk akal.</p>
  </details>

  <details>
  <summary><h3>D. Galat Tipe II pada uji dua sisi: suku ekor berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan rumus eksak β pada uji dua sisi sebagai selisih dua nilai CDF normal dan kapan suku ekor jauh dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung β eksak untuk uji dua sisi menggunakan batas atas dan batas bawah penerimaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah penerimaan [x_lo, x_hi] simetris di sekitar μ₀</li>
    <li>Rumus eksak β(μ₁) = Φ((x_hi−μ₁)/SE) − Φ((x_lo−μ₁)/SE)</li>
    <li>Kapan suku kedua Φ((x_lo−μ₁)/SE) sangat kecil (< 10⁻⁴)</li>
    <li>Dampak sampel sangat kecil ketika ekor berlawanan masih menyumbang peluang tolak</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x_hi = μ₀ + z_{1−α/2}·SE dan x_lo = μ₀ − z_{1−α/2}·SE adalah batas atas dan bawah wilayah gagal menolak H₀.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung batas x_lo dan x_hi. 2) Evaluasi z_hi = (x_hi − μ₁)/SE dan z_lo = (x_lo − μ₁)/SE. 3) Hitung β eksak = Φ(z_hi) − Φ(z_lo). 4) Bandingkan dengan aproksimasi satu ekor Φ(z_hi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada μ₀ = 100, σ = 15, n = 25 (SE = 3), α = 0,05 dua sisi, x_lo = 94,12 dan x_hi = 105,88. Untuk μ₁ = 106, z_hi = −0,04 dan z_lo = −3,96, sehingga β eksak = Φ(−0,04) − Φ(−3,96) = 0,4840 (suku ekor kiri hanya 0,00004). Latihan: Hitung β eksak jika μ₁ = 101 dengan SE = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada distribusi normal simetris; distribusi miring seperti χ² dan F mempunyai ekor tak simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.A dan mendasari rumus penentuan n dua sisi pada Bab 9 Subbab A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus suku ekor kiri secara gegabah pada n sangat kecil sehingga taksiran β meleset beberapa digit.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa 'gagal menolak H₀' bukan bukti H₀ benar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara logis mengapa hasil tidak signifikan pada β tinggi hanya menandakan ketiadaan bukti kuat, bukan bukti ketiadaan efek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kesimpulan yang sah dari hasil gagal menolak H₀ berdasarkan besarnya β dan lebar selang kepercayaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Absensi bukti vs bukti absensi</li>
    <li>Contoh studi dengan β = 0,60: efek besar pun lebih sering lolos tanpa terdeteksi</li>
    <li>Peran melaporkan interval kepercayaan bersama hasil tak signifikan</li>
    <li>Kritik ASA terhadap pernyataan 'tidak ada efek' dari p > 0,05 (Wasserstein & Lazar, 2016)</li>
    <li>Syarat rancangan agar hasil nol tetap informatif (Lakens, 2022)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H₀ tak ditolak berarti data konsisten dengan H₀ pada taraf α; hal ini tidak memberi nilai P(H₀ benar | data).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa lebar SK 95% parameter. 2) Periksa nilai β untuk Δ bermakna yang mungkin terlewat. 3) Gunakan rumusan 'data belum memberikan bukti memadai untuk menolak H₀ pada α = 0,05' alih-alih 'terbukti sama'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah uji obat berdaya rendah (β = 0,65 untuk Δ = 10 mmHg) memperoleh penurunan rata-rata 6 mmHg dengan p = 0,18 dan SK 95% [−2,8; 14,8]. Menyimpulkan obat tidak bekerja jelas keliru karena penurunan besar 14 mmHg pun masih berada dalam SK. Latihan: Tulis ulang kalimat kesimpulan ilmiah yang akurat untuk data tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur formal uji ekuivalensi (TOST) dan Bayes Factor nol diuraikan sebagai bahan bacaan lanjutan, bukan inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan galat Tipe II dengan penekanan kehati-hatian sebelum melangkah ke Daya Uji di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'tidak ada perbedaan signifikan sehingga kedua metode terbukti sama' tanpa memeriksa nilai β atau lebar selang kepercayaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Daya Uji Statistik (1 − β) dan Perumusannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan daya uji sebagai komplemen langsung dari galat Tipe II, membangun rumus analitis daya uji untuk Z dan pengantar t non-sentral, serta mengidentifikasi seluruh parameter penggeraknya.</p>

  <details>
  <summary><h3>A. Definisi formal daya uji dan lima faktor penentunya</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan daya uji 1−β secara matematis dan merangkum peta interaksi kelima faktor yang mengendalikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan rumus konseptual daya uji dan memprediksi arah perubahan daya saat salah satu faktor diubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya uji π(θ) = P(Tolak H₀ | θ ∈ Θ₁) = 1 − β(θ)</li>
    <li>Lima penggerak utama: n, α, ukuran efek (Δ/σ), arah uji, dan efisiensi desain/uji</li>
    <li>Pemisahan daya sebagai besaran perancangan pra-data (ICH E9, 1998)</li>
    <li>Perbedaan daya uji statistik dengan kekuatan praktis atau signifikansi klinis</li>
    <li>Rujukan: Cohen (1988), Statistical Power Analysis for the Behavioral Sciences</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>π(θ) adalah fungsi daya (power function); β(θ) = 1 − π(θ); Δ = |θ₁ − θ₀| besaran efek absolut; δ = Δ/σ efek terstandar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan rancangan uji (satu/dua sisi, independen/berpasangan). 2) Identifikasi α, n, σ, dan Δ sasaran. 3) Evaluasi π(θ₁) pada distribusi alternatif. 4) Uji sensitivitas bila salah satu input berubah ±20%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika studi pembanding dua pupuk menargetkan selisih hasil 0,5 ton/ha (σ = 1,0 ton/ha), dengan α = 0,05 dua sisi dan n = 64 per kelompok, daya uji ≈ 0,80. Jika varians taksiran meleset naik menjadi σ = 1,25, daya anjlok drastis ke 0,61. Latihan: Urutkan lima faktor tersebut berdasarkan seberapa mudah dikendalikan peneliti.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian bentuk grafik seluruh fungsi π(θ) ditunda ke Bab 10; di sini fokusnya adalah evaluasi pada titik θ₁ tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis langsung dari Bab 2 (α) dan Bab 4 (β) serta peta jalan menuju Bab 6–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa daya uji merupakan sifat tetap dari suatu obat/perlakuan alih-alih sifat dari rancangan pengujian.</p>
  </details>

  <details>
  <summary><h3>B. Menurunkan rumus daya uji Z satu sampel</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan derivasi aljabar daya uji pada distribusi normal baku secara runtut mulai dari batas kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai rumus tertutup daya uji Z untuk satu sisi maupun dua sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah eliminasi batas kritis x_c antara persamaan H₀ dan H₁</li>
    <li>Rumus satu sisi: 1−β = Φ(−z_{1−α} + |μ₁−μ₀|·√n / σ)</li>
    <li>Rumus dua sisi: 1−β = 1 − Φ(z_{1−α/2} − δ√n) + Φ(−z_{1−α/2} − δ√n)</li>
    <li>Identifikasi parameter non-sentralitas λ = δ√n</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λ = (μ₁ − μ₀)/(σ/√n) = δ√n adalah pergeseran pusat distribusi alternatif dalam satuan galat baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung parameter pergeseran λ = (μ₁−μ₀)√n / σ. 2) Untuk uji satu sisi kanan, hitung 1−β = Φ(λ − z_{1−α}). 3) Untuk uji dua sisi, evaluasi 1 − [Φ(z_{1−α/2} − λ) − Φ(−z_{1−α/2} − λ)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan μ₀ = 50, μ₁ = 54, σ = 10, n = 16, maka λ = 4×4/10 = 1,60. Pada α = 0,05 satu sisi kanan, daya = Φ(1,60 − 1,6449) = Φ(−0,0449) = 0,4821. Jika n naik ke 36, λ = 2,40 dan daya melompat ke Φ(0,7551) = 0,7749. Latihan: Hitung daya pada n = 49 untuk kasus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat hanya bila σ diketahui dan populasi normal (atau n cukup besar menurut Teorema Limit Pusat).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan rumus ukuran sampel n di Bab 9 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai z_{1−α} dan λ alih-alih mengurangkannya (λ − z_{1−α}) sehingga daya tampak melampaui 0,95 padahal efek kecil.</p>
  </details>

  <details>
  <summary><h3>C. Pengantar daya uji t non-sentral saat σ tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alasan mengapa uji t membutuhkan distribusi t non-sentral sehingga daya uji sedikit lebih rendah dari Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan perhitungan daya t eksak menggunakan sebaran t non-sentral dari aproksimasi normal Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat σ diganti s sampel, statistik uji di bawah H₁ mengikuti t_{df}(ncp)</li>
    <li>Parameter non-sentralitas ncp = δ√n dengan df = n − 1 (satu sampel)</li>
    <li>Dampak ekor lebih tebal sebaran t pada sampel kecil (n < 20)</li>
    <li>Selisih daya uji t vs Z menyempit cepat saat df ≥ 30</li>
    <li>Rujukan: Faul dkk. (2007), Behavior Research Methods 39(2):175–191</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_{df}(ncp) adalah distribusi t non-sentral berderajat bebas df dan parameter non-sentralitas ncp = ((μ₁−μ₀)/σ)·√n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan df = n − 1 dan nilai kritis t_c = t_{df; 1−α/2}. 2) Hitung ncp = δ·√n. 3) Evaluasi daya = 1 − [F_{t,df,ncp}(t_c) − F_{t,df,ncp}(−t_c)] memakai perangkat lunak (R, Python scipy, atau G*Power).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uji t satu sampel dua sisi n = 25 (df = 24), δ = 0,5, α = 0,05: t_c = 2,0639, ncp = 2,50, daya eksak t non-sentral = 0,6697 (dibanding aproksimasi Z sebesar 0,7054; selisih ≈ 0,036 akibat ketidakpastian s). Latihan: Bandingkan daya t vs Z saat n = 10 dan δ = 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaksanaan inferensi uji t pada sampel data dan perbandingan dua varians adalah materi utama Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus Z Subbab 5.B dan digunakan pada kalibrasi ukuran sampel perangkat lunak di Bab 9 & 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tabel t sentral dengan menggeser mean alih-alih distribusi t non-sentral, menghasilkan taksiran daya yang bias pada sampel kecil.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi target daya 0,80 dan 0,90 dalam praktik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi alasan standar 1−β = 0,80 (rasio β:α = 4:1) dan situasi yang menuntut daya lebih tinggi 0,90–0,95.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan mempertahankan target daya yang proporsional dengan tingkat risiko studi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul rasio 4:1 Cohen (1988, 1992): α = 0,05 dan β = 0,20</li>
    <li>Kapan daya 0,80 tidak memadai: uji klinis Fase III dan uji non-inferioritas (ICH E9)</li>
    <li>Lonjakan ukuran sampel saat daya naik dari 0,80 ke 0,90 lalu 0,95</li>
    <li>Pertimbangan daya pada studi replikasi agar hasil informatif (Lakens, 2022)</li>
    <li>Keseimbangan etis antara ukuran sampel berlebih vs terlalu kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio galat k = β/α menunjukkan seberapa besar peneliti mentoleransi deteksi terlewat dibanding alarm palsu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio biaya c₁:c₂ dari konteks masalah. 2) Evaluasi kurva penambahan sampel n saat target daya dinaikkan 0,80 → 0,85 → 0,90 → 0,95. 3) Pilih titik target dan catat alasan metodologisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk efek d = 0,5 (uji Z satu sampel dua sisi, α = 0,05), daya 0,80 butuh n = 32; daya 0,90 butuh n = 43 (+34%); daya 0,95 butuh n = 52 (+63%). Latihan: Jelaskan mengapa pada studi replikasi teori penting, peneliti sering menuntut daya ≥ 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan aturan baku hukum; pengecualian berdasar keterbatasan sumber daya dibahas tersendiri di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan angka target (1−β) untuk seluruh soal penentuan ukuran sampel pada Bab 9 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daya 0,80 adalah batas 'lulus mutlak' sementara daya 0,78 dianggap otomatis gagal tanpa menimbang biaya atau konteks.</p>
  </details>

  <details>
  <summary><h3>E. Efisiensi relatif asimtotik (ARE) antar-prosedur uji</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa banyak ukuran sampel yang dibutuhkan dua uji berbeda untuk mencapai daya yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rasio ukuran sampel untuk menilai daya relatif uji parametrik terhadap alternatif nonparametrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep efisiensi Pitman ARE(Uji A, Uji B) = n_B / n_A</li>
    <li>Contoh klasik: uji Mann–Whitney vs uji t pada populasi normal (ARE ≈ 0,955)</li>
    <li>Keunggulan uji nonparametrik saat populasi berekor berat (ARE > 1)</li>
    <li>Konsekuensi kehilangan daya bila data kontinu diubah jadi biner (dikotomisasi)</li>
    <li>Rujukan: Cohen (1988); Casella & Berger (2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ARE(T₁, T₂) = lim n₂/n₁ menyatakan rasio ukuran sampel yang dibutuhkan uji T₂ terhadap T₁ untuk mencapai α dan daya yang sama pada alternatif dekat nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi distribusi data yang paling masuk akal. 2) Periksa nilai ARE kedua uji pada skenario normal dan berekor berat. 3) Sesuaikan n dengan membagi n_parametrik oleh nilai ARE (bila memakai uji alternatif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika data benar-benar normal dan uji t butuh n = 50 per kelompok untuk daya 0,80, uji Mann–Whitney membutuhkan sekitar 50/0,955 ≈ 53 per kelompok (tambahan tipis). Sebaliknya, mendikotomisasi skor kontinu pada median membuang informasi setara kehilangan ~36% ukuran sampel (ARE ≈ 2/π ≈ 0,637), sehingga butuh ~79 per kelompok. Latihan: Hitung kerugian n jika skor IQ dibagi menjadi 'tinggi/rendah' saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian algoritma uji nonparametrik (Mann–Whitney, Wilcoxon, Kruskal–Wallis) dibahas pada rumpun 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah sudut pandang metode uji sebagai salah satu dari lima penggerak daya di Subbab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap uji nonparametrik 'selalu lemah' padahal pada distribusi sangat miring atau banyak pencilan dayanya justru mengungguli uji t.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Hubungan Timbal Balik α, β, dan Optimasi Wilayah Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tarik-ulur fundamental antara galat Tipe I dan Tipe II ketika ukuran sampel tetap, memperkenalkan Lemma Neyman–Pearson untuk mengoptimalkan daya uji pada α tertentu, serta memetakan analogi kurva ROC.</p>

  <details>
  <summary><h3>A. Tarik-ulur α dan β pada ukuran sampel n tetap</h3></summary>
  <p><strong>Catatan:</strong> Mengukur langsung berapa besar daya uji yang dikorbankan saat taraf nyata diperketat tanpa menambah responden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat tabel sensitivitas α terhadap β pada n tetap dan memahami mengapa kedua galat tidak bisa diperkecil bersamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme geometris: menggeser batas kritis ke kanan menurunkan α sekaligus menaikkan β</li>
    <li>Kurva trade-off (α, β) pada n, σ, dan Δ tetap</li>
    <li>Ilustrasi titik ekstrem: α → 0 mendorong β → 1</li>
    <li>Satu-satunya cara menurunkan α dan β sekaligus: tambah n atau kurangi σ</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n, σ, dan Δ tetap, hubungan α dan β satu sisi normal diberikan oleh z_{1−α} + z_{1−β} = Δ√n / σ = konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung konstanta sinyal λ = Δ√n / σ. 2) Untuk berbagai nilai α, hitung z_{1−β} = λ − z_{1−α}. 3) Evaluasi β = Φ(−z_{1−β}) dan daya = 1−β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada μ₀ = 100, μ₁ = 106, σ = 15, n = 25 (λ = 2,00): saat α = 0,05 (z = 1,6449), β = 0,3612 dan daya = 0,6388. Jika α diperketat ke 0,01 (z = 2,3263), maka β melonjak menjadi 0,6279 dan daya merosot ke 0,3721. Latihan: Hitung α yang dibutuhkan agar β = 0,20 pada λ = 2,00 tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pergerakan dua galat untuk satu statistik uji tetap; metode pengubahan desain untuk membesarkan λ dibahas di Bab 7 dan 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teoretis bagi tabel analisis daya kompromi (Faul dkk., 2007) di Subbab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa memperketat α dari 0,05 ke 0,01 secara otomatis membuat hasil penelitian 'lebih kuat' padahal justru meningkatkan risiko positif negatif palsu (β).</p>
  </details>

  <details>
  <summary><h3>B. Menafsirkan grafik dua kurva tumpang tindih (H₀ dan H₁)</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pembaca membaca secara visual letak daerah α, β, 1−α, dan 1−β pada sepasang kurva kepadatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melabeli keempat wilayah probabilitas dan batas kritis pada diagram dua sebaran sampel normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi puncak kurva kiri (μ₀) dan kurva kanan (μ₁)</li>
    <li>Jarak antar-puncak sama dengan δ√n dalam satuan z</li>
    <li>Perpotongan garis vertikal kritis x_c membagi kedua kurva</li>
    <li>Visualisasi efek pelebaran varians SE = σ/√n saat n menyusut</li>
    <li>Perbandingan visual uji satu sisi dan dua sisi (Hogg, McKean, & Craig, 2019, Bab 8)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f₀(x̄) kepadatan rata-rata sampel di bawah H₀; f₁(x̄) di bawah H₁; garis vertikal x = x_c menyatakan ambang keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar dua lonceng normal dengan simpangan baku SE sama di pusat μ₀ dan μ₁. 2) Tarik garis x_c = μ₀ + z_{1−α}·SE. 3) Arsir ekor kanan f₀ dari x_c (α), ekor kiri f₁ hingga x_c (β), dan ekor kanan f₁ dari x_c (1−β).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada μ₀ = 100, μ₁ = 106, dan SE = 3, x_c = 104,93. Area f₀ di kanan 104,93 tepat 0,05; area f₁ di kiri 104,93 tepat 0,3612; area f₁ di kanan 104,93 tepat 0,6388. Latihan: Sketsakan pergeseran keempat area bila μ₁ digeser ke 109 sementara x_c tidak berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram kurva di sini memakai varians sama (homoskedastik); kasus varians berbeda antara H₀ dan H₁ dibahas pada buku lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi mental untuk membaca kurva daya menyeluruh di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan garis x_c di tengah-tengah antara μ₀ dan μ₁ tanpa memperhatikan syarat taraf nyata α.</p>
  </details>

  <details>
  <summary><h3>C. Lemma Neyman–Pearson: memilih wilayah kritis paling berdaya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan teorema fundamental pemilihan daerah kritis yang memaksimalkan daya uji untuk hipotesis sederhana lawan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria rasio kemungkinan untuk menentukan bentuk daerah kritis optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumusan formal Lemma Neyman–Pearson (1933) untuk H₀: θ = θ₀ vs H₁: θ = θ₁</li>
    <li>Kriteria rasio kemungkinan L(θ₁; x) / L(θ₀; x) ≥ k</li>
    <li>Bukti intuitif mengapa uji ini meminimalkan β di antara semua uji berukuran α</li>
    <li>Contoh derivasi pada sampel normal dengan varians diketahui</li>
    <li>Rujukan: Neyman & Pearson (1933), Philos. Trans. R. Soc. Lond. A 231:289–337</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L(θ; x) = ∏ f(x_i | θ) adalah fungsi kemungkinan (likelihood) gabungan sampel x = (x₁,…,x_n); k > 0 konstanta ambang kritis yang dipilih sehingga P_{θ₀}(rasio ≥ k) = α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis rasio L(θ₁; x)/L(θ₀; x). 2) Ambil logaritma alami untuk menyederhanakan bentuk menjadi fungsi statistik cukup (misal Σx_i atau X̄). 3) Tentukan titik kritis c berdasarkan syarat ukuran uji α di bawah H₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X_i ~ N(μ, 15²) dengan n = 25, menguji H₀: μ = 100 vs H₁: μ = 106 menghasilkan rasio kemungkinan log yang monoton naik terhadap X̄. Maka daerah kritis paling berdaya (UMP) pada α = 0,05 adalah X̄ ≥ 104,93 — tepat membuktikan keunggulan uji satu sisi kanan. Latihan: Tunjukkan bentuk daerah kritis optimal jika H₁: μ = 94.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema integral Lebesgue tidak dimuat; pembahasan dibatasi pada kasus keluarga eksponensial satu parameter.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat dasar filosofis Bab 1 Subbab D dan menjelaskan mengapa uji Z satu sisi tidak bisa dikalahkan uji lain pada masalah normal ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa uji paling berdaya untuk dua titik sederhana otomatis tetap paling berdaya pada semua uji dua sisi.</p>
  </details>

  <details>
  <summary><h3>D. Analogi kurva daya dengan kurva ROC (Receiver Operating Characteristic)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pasangan (α, 1−β) di statistika pengujian dengan sumbu FPR dan TPR pada evaluasi klasifikasi diagnostik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan setiap pilihan taraf nyata α pada grafik (α, 1−β) dan membandingkan kualitas dua uji lewat luas di bawah kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi α ↔ FPR (1−spesifisitas) dan 1−β ↔ TPR (sensitivitas)</li>
    <li>Garis diagonal acak (1−β = α) sebagai batas bawah uji tanpa informasi</li>
    <li>Meningkatkan n menggeser seluruh kurva ROC menjauh ke sudut kiri atas (0, 1)</li>
    <li>Indeks d' deteksi sinyal identik dengan λ = (μ₁−μ₀)/SE</li>
    <li>Penerapan lintas bidang: diagnostik medis, radar, pengendalian mutu (Casella & Berger, 2002, Bab 8)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FPR = α (false positive rate); TPR = 1 − β (true positive rate); AUC adalah luas area di bawah kurva (α, 1−β) pada interval [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung pasangan (α, 1−β(α)) pada daftar α = {0,01; 0,05; 0,10; 0,20; 0,50}. 2) Plot α pada sumbu datar dan 1−β pada sumbu tegak. 3) Bandingkan ketinggian kurva untuk dua ukuran sampel berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada λ = 2,00 (uji satu sisi normal), titik (α, daya) adalah (0,01; 0,372), (0,05; 0,639), dan (0,10; 0,764). Bila n digandakan sehingga λ = 2,83, titik melonjak ke (0,01; 0,692), (0,05; 0,882), dan (0,10; 0,939). Latihan: Hitung pasangan titik untuk λ = 1,00 dan gambar garis perbandingannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi kurva ROC empiris berbasis data pasien/klasifikasi machine learning.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif representasi visual terhadap kurva daya terhadap θ di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kurva ROC (sumbu α) dengan kurva daya uji (sumbu θ atau ukuran efek δ).</p>
  </details>

  <details>
  <summary><h3>E. Analisis daya kompromi (compromise power analysis)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kerangka menyeimbangkan rasio q = β/α saat ukuran sampel n sudah terkunci oleh batas populasi atau anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi (α, β) seimbang menggunakan rasio bobot kerugian q = β/α pada n tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Situasi n mutlak tak dapat ditambah (populasi langka, data arsip selesai)</li>
    <li>Definisi rasio galat q = β/α (Faul dkk., 2007)</li>
    <li>Mengapa tetap mengunci α = 0,05 pada n sangat kecil bisa menyebabkan β = 0,70</li>
    <li>Menghitung pasangan kompromi α dan β yang sama-sama wajar</li>
    <li>Rujukan: Faul, Erdfelder, Lang, & Buchner (2007), BRM 39(2):175–191</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>q = β/α adalah rasio error yang ditentukan peneliti sesuai bobot kerugian relatif galat Tipe II terhadap Tipe I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci nilai n dan ukuran efek sasaran δ. 2) Tetapkan rasio kerugian q = β/α (misalnya q = 1 bila kedua galat sama mahalnya). 3) Cari titik α sedemikian rupa sehingga Φ(z_{1−α} − λ) / α = q secara numerik atau iteratif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 25, σ = 15, Δ = 6 (λ = 2,00, satu sisi) dengan bobot sama q = 1 (α = β), syarat terpenuhi tepat di z_{1−α} = λ/2 = 1,00, sehingga α = β = 1 − Φ(1,00) = 0,1587 (daya = 0,8413). Bandingkan dengan α = 0,05 yang memberi β = 0,3612 (rasio timpang 7,2:1). Latihan: Cari titik kompromi q = 1 untuk λ = 3,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini tidak boleh digunakan untuk melegalkan pengujian ulang yang longgar pasca-analisis tanpa justifikasi protokol pra-data.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi perancangan selain analisis a priori (Bab 9) dan sensitivitas (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah α menjadi 0,16 setelah data gagal mencapai α = 0,05 — analisis kompromi hanya sah jika dirancang sebelum data diamati.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengaruh Ukuran Sampel terhadap Daya Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara mekanis dan kuantitatif bagaimana penambahan ukuran sampel n mempersempit sebaran sampel, meningkatkan ketajaman deteksi efek, sekaligus memperlihatkan fenomena hasil yang kian melandai (diminishing returns).</p>

  <details>
  <summary><h3>A. Hukum akar kuadrat (√n) dan kenaikan daya uji</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menyusutkan galat baku sebesar setengahnya menuntut empat kali lipat jumlah sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek pelipatan ukuran sampel terhadap galat baku SE dan lonjakan daya uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan SE = σ/√n menyebabkan efisiensi per tambahan unit menurun</li>
    <li>Tabel perubahan daya pada n = 16, 36, 64, dan 100 untuk efek tetap</li>
    <li>Dampak penambahan n terhadap sinyal λ = δ√n</li>
    <li>Kapan penambahan n mulai tidak ekonomis (daya > 0,95)</li>
    <li>Rujukan: Cohen (1988), Bab 1–2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SE(n) = σ/√n; rasio peningkatan sinyal saat n₁ naik ke n₂ adalah √(n₂/n₁).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan σ, Δ, dan α tetap. 2) Evaluasi SE dan daya pada barisan n = {16, 36, 64, 100}. 3) Hitung kenaikan daya per tambahan 10 responden (Δdaya / Δn).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uji Z satu sampel dua sisi (μ₀ = 100, μ₁ = 105, σ = 15, α = 0,05): pada n = 16 daya = 0,2659; n = 36 daya = 0,5160; n = 64 daya = 0,7601; n = 100 daya = 0,9152. Tambahan 20 amatan awal (16→36) mendongkrak daya sebesar +0,2501, sedangkan tambahan 36 amatan akhir (64→100) hanya menambah +0,1551. Latihan: Prediksi daya pada n = 144.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sampel acak sederhana independen; kasus sampel bergantung atau klaster memiliki faktor inflasi varians terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi kuantitatif utama sebelum menelaah kurva daya terhadap n di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menggandakan ukuran sampel otomatis menggandakan daya uji dari 0,40 ke 0,80.</p>
  </details>

  <details>
  <summary><h3>B. Asimtot daya uji menuju 1 saat n → ∞</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap alternatif tetap θ₁ ≠ θ₀, daya uji konsisten selalu mendekati 1 jika sampel diperbesar tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan sifat konsistensi uji (daya → 1) dari relevansi praktis efek yang sangat kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konsistensi uji: lim_{n→∞} π_n(θ₁) = 1 untuk θ₁ ∈ Θ₁</li>
    <li>Mengapa efek sepele (misal 0,01 poin) pun pasti signifikan pada n raksasa</li>
    <li>Bahaya 'oversampling' pada big data: p < 0,0001 untuk efek tak berguna</li>
    <li>Pentingnya melaporkan ukuran efek dan SK mendampingi p</li>
    <li>Rujukan: Wasserstein & Lazar (2016), Prinsip 5 ASA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dikatakan konsisten (consistent) terhadap alternatif θ₁ apabila P_{θ₁}(Tolak H₀) → 1 ketika n → ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi sinyal λ = |θ₁−θ₀|·√n / σ. 2) Amati bahwa untuk θ₁ ≠ θ₀, λ → +∞ seiring n → ∞. 3) Karena z_{1−α} tetap, Φ(λ − z_{1−α}) → 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih waktu muat aplikasi hanya 0,5 milidetik (σ = 100 ms, δ = 0,005) secara praktis tidak terasa pengguna. Namun dengan n = 4.000.000 sesi, λ = 0,005×2000 = 10 sehingga daya ≈ 1,00 dan uji nyaris pasti menghasilkan p < 0,001. Latihan: Tentukan n yang dibutuhkan agar efek remeh δ = 0,01 mencapai daya 0,80 pada α = 0,05 dua sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemaparan perbedaan lengkap signifikansi statistik vs praktis serta cara pelaporannya berada di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penyeimbang kritis terhadap narasi 'sampel semakin besar selalu semakin baik' di Bab 7 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan p-value sangat kecil akibat n jutaan dengan besarnya manfaat atau kekuatan efek nyata.</p>
  </details>

  <details>
  <summary><h3>C. Daya rendah pada sampel kecil dan risiko ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konsekuensi studi berdaya rendah: efek besar pun terlewat, estimasi tidak stabil, dan inflasi efek signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa rentan studi kecil terhadap kesalahan Tipe II serta bias magnitudo (winner's curse).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Studi n kecil hampir selalu underpowered untuk efek sedang maupun kecil</li>
    <li>Efek signifikan dari studi kecil cenderung melebih-lebihkan efek sejati</li>
    <li>Masalah etis riset manusia/hewan berdaya rendah (Button dkk., 2013)</li>
    <li>Risiko membuang waktu dan anggaran karena hasil nol tak informatif</li>
    <li>Rujukan: Button dkk. (2013), Nature Reviews Neuroscience 14(5):365–376</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Winner's curse adalah bias seleksi yang terjadi ketika hanya hasil yang melampaui ambang kritis |X̄ − μ₀| ≥ c yang dilaporkan sehingga rata-rata efek teramati melampaui efek sejati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi daya uji n kecil terhadap efek realistis δ. 2) Hitung nilai harapan bersyarat E[d_teramati | signifikan] secara ilustratif. 3) Tunda studi konfirmatori bila n yang tersedia menghasilkan daya < 0,50.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 16, σ = 15, α = 0,05 dua sisi (SE = 3,75), batas kritis adalah |X̄ − 100| ≥ 7,35. Jika efek sejati hanya Δ = 3 (daya sangat rendah ≈ 0,126), setiap kali studi kebetulan signifikan maka efek teramatinya pasti ≥ 7,35 — minimal 2,45 kali lebih besar dari kenyataan. Latihan: Tentukan batas kritis minimal pada n = 100 (SE = 1,5) dan bandingkan potensi inflasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis statistik lanjut mengenai koreksi bias publikasi (meta-analisis trim-and-fill) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teoretis bagi Bab 12 (kesalahan umum) dan Bab 15 (soal cerita uji mutu berdaya rendah).</p>
  <h4>Kesalahan umum</h4>
  <p>Membanggakan hasil signifikan yang didapat dari sampel sangat kecil sebagai bukti bahwa 'efeknya pasti sangat besar'.</p>
  </details>

  <details>
  <summary><h3>D. Efek biaya dan kendala anggaran terhadap batas n optimal</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan fungsi biaya tetap dan biaya per unit sampel ke dalam keputusan pemilihan ukuran sampel realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan alternatif pasangan (n, daya) ketika anggaran penelitian dibatasi plafon biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model biaya linear C(n) = C₀ + c_unit·n</li>
    <li>Analisis nilai marginal: biaya tambahan per +0,05 kenaikan daya</li>
    <li>Kapan biaya menaikkan daya dari 0,85 ke 0,95 tak sepadan</li>
    <li>Opsi alternatif saat anggaran tak cukup: perbaiki instrumen atau ubah rancangan (berpasangan)</li>
    <li>Rujukan: Lakens (2022), justifikasi berbasis sumber daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C₀ biaya tetap persiapan; c_unit biaya pengamatan satu unit sampel; B plafon anggaran total sehingga n_maks = ⌊(B − C₀)/c_unit⌋.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n_maks dari anggaran B. 2) Hitung daya uji yang tercapai pada n_maks untuk efek sasaran Δ. 3) Bila daya < target, evaluasi opsi menurunkan σ atau memperbesar efisiensi desain alih-alih melanjutkan studi buta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika anggaran B = Rp50.000.000, C₀ = Rp10.000.000, dan c_unit = Rp500.000 per responden, maka n_maks = 80 (40 per kelompok). Jika efek sasaran d = 0,5, daya dua sisi hanya ≈ 0,60; biaya naikkan daya ke 0,80 butuh 128 responden (Rp74.000.000). Peneliti perlu mencari tambahan dana atau beralih ke desain berpasangan. Latihan: Hitung n_maks bila biaya tetap ditekan ke Rp5.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimalisasi biaya Bayes (Expected Value of Sample Information) berada di ranah teori keputusan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani rumus ideal Bab 9 dengan keterbatasan dunia nyata pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung n minimal secara mekanis tanpa mengecek kelayakan anggaran, durasi perekrutan, atau kapasitas laboratorium.</p>
  </details>

  <details>
  <summary><h3>E. Efek desain (DEFF) pada sampling berkelompok (klaster)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sampel acak klaster memiliki ukuran sampel efektif yang lebih kecil dibanding sampel acak sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan kebutuhan ukuran sampel menggunakan faktor inflasi varians berbasis korelasi intrakelas (ICC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep individu dalam satu kelas/puskesmas saling mirip</li>
    <li>Rumus design effect: DEFF = 1 + (m − 1)·ICC</li>
    <li>Dampak langsung terhadap n_klaster = n_SRS × DEFF</li>
    <li>Penurunan daya drastis bila korelasi dalam kelompok diabaikan</li>
    <li>Rujukan: Chow, Shao, Wang, & Lokhnygina (2018), penyesuaian klaster & ICC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ICC (ρ) adalah korelasi intrakelas antara dua pengamatan dalam klaster yang sama; m rata-rata ukuran klaster; DEFF rasio varians estimator klaster terhadap acak sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ukuran sampel acak sederhana n_SRS. 2) Taksir ukuran klaster m dan nilai ICC dari studi terdahulu. 3) Hitung DEFF = 1 + (m − 1)·ICC. 4) Kalikan n_SRS dengan DEFF lalu bulatkan ke kelipatan klaster penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Studi edukasi dengan n_SRS = 128 siswa (64 per lengan) dirancang mengambil sampel per kelas berisi m = 25 siswa dengan ICC = 0,05. Maka DEFF = 1 + (24×0,05) = 2,20. Ukuran sampel sejati yang dibutuhkan adalah 128 × 2,20 ≈ 282 siswa (~12 kelas, 6 kelas per lengan). Latihan: Hitung DEFF jika m = 15 dan ICC = 0,08.</p>
  <h4>Batas Cakupan</h4>
  <p>Model hierarki bertingkat penuh (multilevel modeling) tidak diuraikan dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2 Subbab E tentang dampak pelanggaran independensi dan dipakai pada Bab 9 & 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis data 200 siswa dari 8 kelas seolah-olah 200 amatan bebas sehingga melebih-lebihkan daya uji dan membengkakkan α.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Daya Uji dan Ukuran Efek (Effect Size)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengukur besarnya perbedaan yang ingin dideteksi bebas satuan maupun bersatuan asli, tolok ukur klasik Cohen, dan bahaya mengandalkan taksiran efek studi kecil secara mentah.</p>

  <details>
  <summary><h3>A. Ukuran efek baku Cohen's d dan hubungannya dengan daya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ukuran efek perbedaan rata-rata terstandar dan menunjukkan pengaruh nonliniernya terhadap daya uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Cohen's d dari mean serta simpangan baku dan menaksir perubahan daya antara efek kecil, sedang, dan besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Cohen's d untuk satu sampel (d = (μ₁−μ₀)/σ) dan dua sampel independen</li>
    <li>Patokan klasik Cohen (1988, 1992): kecil = 0,2; sedang = 0,5; besar = 0,8</li>
    <li>Mengapa patokan Cohen bersifat konvensi umum, bukan standar baku semua bidang</li>
    <li>Lonjakan daya curam saat d bergerak dari 0,2 ke 0,5 ke 0,8</li>
    <li>Rujukan: Cohen (1988), Statistical Power Analysis for the Behavioral Sciences (ed. ke-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d = (μ₁ − μ₂)/σ_gab adalah ukuran efek dua kelompok; d_z = μ_selisih/σ_selisih untuk desain berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan selisih rata-rata relevan Δ = μ₁ − μ₂. 2) Bagi dengan simpangan baku populasi gabungan σ_gab. 3) Gunakan d untuk menghitung ncp = d·√(n/2) (dua sampel seimbang) lalu evaluasi daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 30 per kelompok (α = 0,05 dua sisi, aproksimasi Z): untuk d = 0,2 daya = 0,1211; untuk d = 0,5 daya = 0,4907; untuk d = 0,8 daya = 0,8725. Jelas efek kecil butuh sampel jauh lebih besar. Latihan: Hitung Cohen's d jika dua mesin memiliki rata-rata berat kemasan 500 g dan 506 g dengan σ = 12 g.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada efek sebagai parameter perencanaan daya; rumus koreksi bias sampel kecil (Hedges' g) hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi variabel input kunci bagi seluruh rumus ukuran sampel di Bab 9 dan kurva daya terhadap d di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan d = 0,5 secara membabi buta tanpa memeriksa apakah efek 0,5 simpangan baku masuk akal atau realistis di bidang kajian.</p>
  </details>

  <details>
  <summary><h3>B. Efek mentah bersatuan asli vs efek terstandar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapan sebaiknya memakai selisih bersatuan asli (mmHg, mg, jam) dan kapan memakai efek terstandar tanpa satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih representasi efek yang paling mudah dikomunikasikan kepada pemangku kepentingan teknis atau klinis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan efek mentah Δ saat satuan punya makna langsung (misal penurunan 5 mmHg)</li>
    <li>Kapan efek terstandar d lebih tepat (skala kuesioner baru, meta-analisis lintas instrumen)</li>
    <li>Sensitivitas d terhadap perubahan σ meskipun Δ tidak berubah</li>
    <li>Contoh ilusi: mempersempit populasi (restriksi rentang) memperbesar d secara semu</li>
    <li>Rujukan: Lakens (2022); ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ = μ₁ − μ₀ adalah ukuran efek mentah (raw effect size); d = Δ/σ adalah ukuran efek terstandar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika tersedia ambang manfaat nyata dalam satuan ukur asli, utamakan Δ beserta σ terpisah. 2) Jika membandingkan hasil dari instrumen berskala berbeda, konversikan Δ/σ menjadi d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Program pengurangan kolesterol menurunkan LDL rata-rata Δ = 15 mg/dL. Pada kelompok pasien seragam (σ = 20), d = 0,75; pada populasi umum beragam (σ = 35), d turun menjadi 0,43 padahal manfaat klinis per pasien tetap sama persis 15 mg/dL. Latihan: Beri contoh kapan penggunaan efek mentah lebih jelas dibanding Cohen's d di teknik mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran efek asosiasi rasio (odds ratio, risk ratio, hazard ratio) dibahas terpisah sesuai kebutuhan uji khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembedaan ukuran efek untuk soal cerita pengendalian mutu (Bab 15) dan rencana uji obat (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai Cohen's d antara dua studi dengan tingkat homogenitas sampel sangat berbeda tanpa memeriksa nilai σ.</p>
  </details>

  <details>
  <summary><h3>C. Ukuran efek untuk proporsi (Cohen's h) dan korelasi (r)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan transformasi arcsin untuk proporsi dan parameter korelasi r agar perencanaan daya peubah non-rerata tetap stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran efek proporsi h menggunakan transformasi penstabil varians serta menafsirkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah varians proporsi bergantung pada p: p(1−p)</li>
    <li>Transformasi arcsin φ = 2·arcsin(√p) menstabilkan varians</li>
    <li>Cohen's h = |φ₁ − φ₂| dengan patokan 0,2 (kecil), 0,5 (sedang), 0,8 (besar)</li>
    <li>Perbedaan selisih proporsi mutlak Δp = 0,10 di tengah (0,45→0,55) vs di tepi (0,02→0,12)</li>
    <li>Rujukan: Cohen (1988), Bab 6 & Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>φ(p) = 2·arcsin(√p) dalam radian; h = |φ(p₁) − φ(p₂)| adalah ukuran efek terstandar antara dua proporsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah p₀ dan p₁ menjadi φ₀ dan φ₁ menggunakan arcsin(√p) dalam radian. 2) Hitung selisih h = |φ₁ − φ₀|. 3) Gunakan h atau rumus varians langsung untuk menentukan ukuran sampel proporsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan proporsi dari p₀ = 0,45 ke p₁ = 0,55 (Δp = 0,10) menghasilkan h = |1,6710 − 1,4706| = 0,2004 (kecil). Namun kenaikan Δp = 0,10 yang sama dari p₀ = 0,02 ke p₁ = 0,12 menghasilkan h = |0,7075 − 0,2838| = 0,4237 (lebih dari dua kali lipat!) karena varians di dekat nol jauh lebih kecil. Latihan: Hitung Cohen's h untuk p₀ = 0,80 dan p₁ = 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian hipotesis beda dua proporsi secara terperinci (uji Z gabung, Fisher exact) menjadi milik Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan ukuran efek menuju rumus penentuan n proporsi di Bab 9 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan derajat alih-alih radian saat menghitung 2·arcsin(√p) sehingga menghasilkan angka ukuran efek yang keliru besar.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan efek terkecil bermakna (SESOI) vs efek yang diharapkan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua landasan berbeda dalam memilih input efek untuk analisis daya a priori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membenarkan pilihan angka efek di analisis daya dengan salah satu dari dua prinsip: relevansi praktis atau proyeksi empiris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep Smallest Effect Size of Interest (SESOI): batas bawah nilai manfaat nyata</li>
    <li>Keterbatasan mengambil efek dari satu studi percontohan (pilot) kecil</li>
    <li>Metode safeguard power: memakai batas bawah SK 60%–80% efek literatur agar konservatif</li>
    <li>Pengaruh bias publikasi yang membesarkan estimasi efek rata-rata literatur</li>
    <li>Rujukan: Lakens (2022), Collabra: Psychology 8(1):33267</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SESOI (Δ_min) adalah besaran efek minimum yang bila benar ada dianggap cukup penting untuk mengubah praktik, kebijakan, atau teori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan tujuan utama: apakah menguji keberadaan efek apa pun yang layak, atau menguji efek spesifik literatur? 2) Untuk uji konfirmatori, utamakan SESOI. 3) Bila mengandalkan studi terdahulu, periksa risiko bias publikasi dan pangkas estimasi secara konservatif (safeguard).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah studi pilot kecil melaporkan d = 0,90 dengan SK 95% [0,15; 1,65]. Merancang studi utama memakai d = 0,90 sangat berisiko menghasilkan daya kurang bila efek asli ternyata hanya d = 0,45. Memakai prinsip safeguard (misal d = 0,45) jauh lebih aman dari galat Tipe II. Latihan: Jelaskan cara menentukan SESOI untuk efisiensi bahan bakar mobil listrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik meta-analisis koreksi bias publikasi tingkat lanjut berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4 Subbab C dan langsung diterapkan sebelum memasukkan efek ke rumus n pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil estimasi titik tunggal dari studi kecil terdahulu sebagai input pasti untuk analisis daya studi utama.</p>
  </details>

  <details>
  <summary><h3>E. Efek ketidakpastian taksiran σ dan d terhadap daya aktual</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana daya uji yang sesungguhnya berubah menjadi peubah acak ketika parameter masukan hanya berasal dari taksiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjalankan analisis sensitivitas rentang (skenario optimis, dasar, pesimis) pada perencanaan daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 'daya 0,80' berdasarkan σ taksiran sesungguhnya berupa taksiran titik</li>
    <li>Bahaya ketidaksimetrian: jika σ sebenarnya +20%, daya jatuh lebih dalam daripada kenaikan saat σ −20%</li>
    <li>Konsep jaminan daya (assurance) secara ringkas</li>
    <li>Penyusunan tabel sensitivitas 3×3 kombinasi σ dan Δ</li>
    <li>Rujukan: ICH E9 (1998); Lakens (2022)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas menyajikan matriks π(Δ, σ) pada variasi terukur di sekitar asumsi utama (Δ₀, σ₀).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan skenario dasar (Δ₀, σ₀) dan hitung n untuk daya target 0,80. 2) Evaluasi daya dengan n tetap tersebut pada Δ ∈ {0,8Δ₀; Δ₀; 1,2Δ₀} dan σ ∈ {0,8σ₀; σ₀; 1,2σ₀}. 3) Pastikan skenario terburuk masuk akal tidak terjatuh ke daya terlalu rendah (< 0,50).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 32 (uji Z satu sampel dua sisi, target daya 0,80 untuk Δ₀ = 5, σ₀ = 10): jika σ meleset naik ke 12 (+20%), daya anjlok ke 0,654; jika σ meleset turun ke 8 (−20%), daya naik ke 0,942 (asimetris). Latihan: Buat matriks 2×2 untuk Δ = {4, 5} dan σ = {10, 12} pada n = 40.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan assurance penuh berbasis sebaran prior Bayesian berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kebiasaan kehati-hatian sebelum pembaca menerapkan rumus ukuran sampel di Bab 9 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil kalkulator ukuran sampel sebagai angka pasti tanpa pernah menguji dampak melesetnya asumsi simpangan baku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Menentukan Ukuran Sampel untuk Daya Tertentu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun rumus analitis dan prosedur langkah demi langkah penentuan ukuran sampel a priori untuk uji satu sampel, dua sampel, proporsi, alokasi tidak seimbang, serta penyesuaian tingkat putus uji (dropout).</p>

  <details>
  <summary><h3>A. Ukuran sampel uji Z satu sampel (satu & dua sisi)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup n untuk mendeteksi selisih rata-rata terhadap nilai acuan μ₀ pada taraf α dan daya 1−β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel minimum dan menerapkan aturan pembulatan ke atas yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi aljabar dari kesamaan batas kritis H₀ dan H₁</li>
    <li>Rumus dua sisi: n = ((z_{1−α/2} + z_{1−β})·σ / Δ)²</li>
    <li>Rumus satu sisi: n = ((z_{1−α} + z_{1−β})·σ / Δ)²</li>
    <li>Wajib pembulatan ke atas (ceiling) untuk menjamin daya ≥ target</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019); Cohen (1988)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>z_{1−α/2} kuantil ekor kanan α/2; z_{1−β} kuantil ekor kanan β (misal 0,8416 untuk daya 0,80 dan 1,2816 untuk daya 0,90); ⌈x⌉ pembulatan ke atas bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan α, daya 1−β, σ, dan Δ = |μ₁−μ₀|. 2) Ambil nilai z_{1−α/2} (dua sisi) atau z_{1−α} (satu sisi) serta z_{1−β}. 3) Substitusi ke n = ((z_α + z_β)·σ/Δ)². 4) Bulatkan hasil ke atas: n_akhir = ⌈n⌉.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji Z satu sampel dua sisi dengan α = 0,05 (z = 1,9600), daya = 0,80 (z = 0,8416), dan Cohen's d = Δ/σ = 0,50: n = ((1,9600 + 0,8416) / 0,50)² = 31,40 → dibulatkan ke atas menjadi 32. Latihan: Hitung n untuk d = 0,40 dan daya = 0,90 (dua sisi α = 0,05).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat untuk σ diketahui; untuk uji t satu sampel tambahkan koreksi kira-kira +2 hingga +3 observasi pada α = 0,05 atau gunakan kalkulator non-sentral.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan langsung dari rumus daya Bab 5 Subbab B dan dipakai pada perbandingan dua kelompok di Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan hasil pecahan seperti 31,36 ke bawah menjadi 31 sehingga daya aktual turun tipis di bawah target 0,80.</p>
  </details>

  <details>
  <summary><h3>B. Ukuran sampel uji dua sampel independen seimbang</h3></summary>
  <p><strong>Catatan:</strong> Mengembangkan rumus ukuran sampel per kelompok dengan memperhitungkan faktor varians gabungan 2σ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel per lengan maupun total sampel pada uji perbandingan dua kelompok bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor pengali 2 karena SE_beda = σ·√(1/n₁ + 1/n₂) = σ·√(2/n)</li>
    <li>Rumus per kelompok: n_per = 2·((z_{1−α/2} + z_{1−β}) / d)²</li>
    <li>Total subjek N = 2·n_per</li>
    <li>Perbandingan cepat: dua sampel butuh 4× total sampel dibanding satu sampel untuk d sama</li>
    <li>Rujukan: Chow, Shao, Wang, & Lokhnygina (2018), Sample Size Calculations in Clinical Research</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_per adalah ukuran sampel untuk masing-masing kelompok (n₁ = n₂ = n_per); N = 2·n_per total keseluruhan peserta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan α, daya 1−β, dan d = Δ/σ_gab. 2) Hitung n_per = 2·((z_α + z_β)/d)². 3) Bulatkan n_per ke atas sebelum mengalikan 2 untuk memperoleh total N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk α = 0,05 dua sisi dan d = 0,50: pada daya 0,80, n_per = 2×((1,9600+0,8416)/0,50)² = 62,79 → 63 per kelompok (total N = 126; aturan praktis Cohen ≈ 64 untuk uji t). Pada daya 0,90, n_per = 84,06 → 85 per kelompok (total N = 170). Latihan: Hitung total N untuk d = 0,80 dan daya 0,80 (α = 0,05 dua sisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan varians tak sama (Welch) atau kovariat ANCOVA tidak dirinci pada rumus tertutup ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke alokasi tidak seimbang (Subbab 9.D) dan kajian kasus uji obat (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor 2 atau salah membaca n_per sebagai total seluruh subjek N.</p>
  </details>

  <details>
  <summary><h3>C. Ukuran sampel uji proporsi satu sampel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus ukuran sampel untuk pengujian proporsi terhadap tolok ukur p₀ dengan memperhitungkan perbedaan varians di bawah H₀ dan H₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel uji proporsi satu sampel baik dengan varians H₀/H₁ terpisah maupun varian aproksimasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan varians p₀(1−p₀) di bawah H₀ dan p₁(1−p₁) di bawah H₁</li>
    <li>Rumus tepat aproksimasi normal: n = [z_{1−α/2}√(p₀q₀) + z_{1−β}√(p₁q₁)]² / (p₁−p₀)²</li>
    <li>Mengapa memakai q = 1−p dan kapan aproksimasi normal cukup valid (np₀ ≥ 10 dan nq₀ ≥ 10)</li>
    <li>Perbandingan dengan pendekatan efek Cohen's h di Bab 8 Subbab C</li>
    <li>Rujukan: Chow dkk. (2018), Bab 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p₀ proporsi hipotesis nol, q₀ = 1−p₀; p₁ proporsi alternatif sasaran, q₁ = 1−p₁; Δp = |p₁ − p₀|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan p₀, p₁, α, dan daya 1−β. 2) Hitung pembilang A = z_α·√(p₀q₀) + z_β·√(p₁q₁). 3) Hitung n = ⌈(A / (p₁−p₀))²⌉. 4) Cek validitas syarat np₀ ≥ 10 dan nq₀ ≥ 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji tingkat keberhasilan produksi H₀: p₀ = 0,40 terhadap H₁: p₁ = 0,55 (α = 0,05 dua sisi, daya = 0,80): n = [1,9600√(0,24) + 0,8416√(0,2475)]² / (0,15)² = 84,50 → 85 unit. Latihan: Hitung ulang n jika p₀ = 0,80 dan p₁ = 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji hipotesis proporsi dan uji beda dua proporsi dengan koreksi kontinuitas Yates menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan ukuran efek proporsi dari Bab 8 Subbab C dan dipakai pada soal cerita mutu Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu nilai varians p₀(1−p₀) saja tanpa memisahkan √(p₁q₁) pada suku β ketika p₀ jauh dari p₁.</p>
  </details>

  <details>
  <summary><h3>D. Alokasi kelompok tidak seimbang (rasio r = n₂/n₁)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus ukuran sampel ketika satu lengan eksperimen lebih mahal, berisiko, atau langka dibanding lengan kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ukuran sampel (n₁, n₂) pada rasio alokasi tak seimbang dan mengukur penalti efisiensi total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio r = n₂ / n₁</li>
    <li>Rumus umum n₁ = (1 + 1/r)·((z_α + z_β)/d)² dan n₂ = r·n₁</li>
    <li>Mengapa rasio 1:1 meminimalkan total ukuran sampel N</li>
    <li>Penalti total sampel: r = 2 (+12,5%), r = 3 (+33,3%), r = 4 (+56,3%)</li>
    <li>Rujukan: Chow dkk. (2018); ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r = n₂/n₁ rasio jumlah subjek kelompok 2 terhadap kelompok 1; faktor efisiensi relatif terhadap seimbang adalah (1 + r)² / (4r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan rasio alokasi r yang dibutuhkan secara etis/operasional. 2) Hitung n₁ menggunakan (1 + 1/r)·((z_α + z_β)/d)² dan bulatkan ke atas. 3) Hitung n₂ = ⌈r·n₁⌉. 4) Bandingkan total N terhadap alokasi seimbang 1:1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada α = 0,05 dua sisi, daya = 0,80, dan d = 0,50, rasio 2:1 (r = 2, kelompok perlakuan dua kali lebih banyak dari plasebo) menghasilkan n₁ = 47,09 → 48 dan n₂ = 96 (total N = 144, naik +14% dibanding 126 pada alokasi 1:1). Latihan: Hitung n₁, n₂, dan persentase kenaikan total N untuk rasio 3:1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dengan varians berbeda antar-kelompok, alokasi optimal Neyman mengikuti rasio σ₂/σ₁ alih-alih 1:1.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alokasi seimbang Subbab 9.B untuk aplikasi uji klinis yang etis di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi total N dari alokasi 1:1 secara sembarang ke rasio 2:1 tanpa memperbesar total sampel sehingga daya anjlok.</p>
  </details>

  <details>
  <summary><h3>E. Penyesuaian tingkat putus uji (dropout) dan ketidakpatuhan</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi ukuran sampel rekrutmen agar jumlah subjek yang menyelesaikan studi tetap memenuhi target daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor inflasi 1/(1−d_drop) untuk menghitung target rekrutmen awal yang aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda antara n analisis final (n_eval) dan n rekrutmen awal (n_rec)</li>
    <li>Rumus inflasi: n_rec = ⌈n_eval / (1 − d_drop)⌉</li>
    <li>Mengapa menambah persentase langsung n×(1 + d_drop) sedikit kurang tepat</li>
    <li>Penyesuaian tambahan akibat pengenceran efek (treatment dilution) saat ketidakpatuhan tinggi</li>
    <li>Rujukan: Chow dkk. (2018), Bab 14; ICH E9(R1) (2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d_drop adalah proporsi subjek yang diperkirakan hilang saat tindak lanjut (0 < d_drop < 1); n_eval ukuran sampel bersih yang dianalisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ukuran sampel analisis bersih n_eval dari Subbab 9.A–D. 2) Taksir tingkat dropout realistis d_drop dari data historis. 3) Bagi n_eval dengan (1 − d_drop) dan bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika studi memerlukan n_eval = 63 per kelompok untuk daya 0,80 dan diperkirakan 15% responden berhenti (d_drop = 0,15), maka target rekrutmen awal adalah ⌈63 / (1 − 0,15)⌉ = ⌈74,12⌉ = 75 per kelompok (total 150). Latihan: Hitung kesalahan kurang sampel jika seseorang memakai 63 × 1,15 = 73 pada tingkat dropout 30%.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi imputasi data hilang dan estimand kejadian interkuren ICH E9(R1) tidak dirinci sebagai metode analisis di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian penentuan ukuran sampel Bab 9 dan langsung diterapkan pada kajian kasus uji obat Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan n_eval × (1 + d_drop) alih-alih membagi dengan (1 − d_drop); untuk dropout 30%, selisihnya membuat sampel kurang 12%.</p>
  </details>

  <details>
  <summary><h3>F. Ukuran sampel uji beda dua proporsi independen</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi rangkaian perencanaan ukuran sampel dengan rumus perbandingan dua proporsi berbasis varians gabungan di bawah H₀ dan varians terpisah di bawah H₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel per kelompok untuk mendeteksi perbedaan dua proporsi p₁ dan p₂ pada taraf α dan daya 1−β.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians gabungan di bawah H₀: 2·p̄(1−p̄) dengan p̄ = (p₁+p₂)/2</li>
    <li>Varians terpisah di bawah H₁: p₁(1−p₁) + p₂(1−p₂)</li>
    <li>Rumus Fleiss/aproksimasi normal tanpa koreksi kontinuitas</li>
    <li>Pengecekan syarat np ≥ 10 pada kedua lengan</li>
    <li>Rujukan: Chow dkk. (2018), Bab 4; Cohen (1988), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p₁ dan p₂ adalah proporsi sasaran pada kelompok 1 dan 2; p̄ = (p₁+p₂)/2 rata-rata proporsi gabungan; Δp = |p₂ − p₁|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung p̄ = (p₁+p₂)/2. 2) Evaluasi A = z_{1−α/2}·√(2p̄(1−p̄)) + z_{1−β}·√(p₁(1−p₁)+p₂(1−p₂)). 3) Hitung n_per = ⌈(A / (p₂−p₁))²⌉. 4) Kalikan 2 untuk total N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan tingkat keberhasilan terapi standar p₁ = 0,40 terhadap terapi baru p₂ = 0,55 (α = 0,05 dua sisi, daya = 0,80): p̄ = 0,475, maka n_per = (1,9600√(0,49875) + 0,8416√(0,4875))² / 0,15² = 172,80 → 173 subjek per lengan (total N = 346). Latihan: Hitung n_per jika selisih diperkecil menjadi p₁ = 0,40 dan p₂ = 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaksanaan uji Z gabung beda dua proporsi, koreksi Yates, serta uji eksak Fisher menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 9 Subbab C (satu proporsi) dan langsung berguna bagi studi klinis maupun eksperimen A/B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan varians dua proporsi dengan dua rerata σ² yang konstan sehingga melewatkan lonjakan varians di dekat p = 0,50.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kurva Daya Uji dan Kurva Karakteristik Operasi (OC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memvisualisasikan performa uji di seluruh ruang parameter θ melalui kurva daya π(θ) dan komplemennya, kurva karakteristik operasi (OC) β(θ), beserta cara membaca titik perpotongan dan kemiringannya.</p>

  <details>
  <summary><h3>A. Membangun kurva daya π(μ) pada uji satu sisi normal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel koordinat (μ, π(μ)) dan menafsirkan sifat monoton naik kurva daya uji satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung minimal lima titik koordinat dan memetakan kurva daya π(μ) dari batas H₀ hingga wilayah efek besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi nilai π(μ) untuk μ < μ₀, μ = μ₀, dan μ > μ₀</li>
    <li>Tinggi kurva tepat di μ = μ₀ selalu sama dengan α</li>
    <li>Bentuk sigmoid mulus mendekati 0 di kiri dan 1 di kanan</li>
    <li>Kemiringan kurva ditentukan oleh ukuran sampel n dan simpangan baku σ</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>π(μ) = P_μ(X̄ ≥ x_c) = 1 − Φ((x_c − μ)/SE) adalah fungsi daya kontinu terhadap nilai rata-rata populasi μ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan x_c dari μ₀, SE, dan α. 2) Pilih kisi nilai μ di sekitar μ₀ (kelipatan 1×SE). 3) Hitung π(μ) pada setiap titik kisi. 4) Plot μ pada sumbu horizontal dan π(μ) pada sumbu vertikal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk μ₀ = 100, σ = 15, n = 25 (SE = 3), α = 0,05 satu sisi kanan (x_c = 104,93): titik (μ, π(μ)) adalah (97; 0,0041), (100; 0,0500), (103; 0,2595), (106; 0,6388), (109; 0,9123), dan (112; 0,9907). Latihan: Tambahkan titik μ = 104,93 dan jelaskan mengapa π = 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi kurva daya untuk uji varians χ² atau F secara grafis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas satu titik daya di Bab 5 menjadi kurva utuh dan berpasangan dengan kurva OC di Subbab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tinggi kurva daya di titik μ = μ₀ adalah 0, padahal tepat sama dengan taraf nyata α.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan kecuraman kurva daya antar-ukuran sampel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana menaikkan n mempertajam bahu kurva daya mendekati fungsi tangga ideal di sekitar μ₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih ukuran sampel dari keluarga kurva daya tumpang tindih untuk target efek dan daya tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluarga kurva π(μ; n) untuk n = 16, 36, 64, 100</li>
    <li>Titik potong semua kurva selalu bertemu di (μ₀, α)</li>
    <li>Kurva ideal berbentuk langkah: 0 di μ ≤ μ₀ dan 1 di μ > μ₀</li>
    <li>Membaca n minimal secara grafis dari perpotongan garis mendatar 0,80</li>
    <li>Rujukan: Montgomery (2020), analisis kurva efisiensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis daya target adalah garis horizontal π = 1−β₀; titik potong dengan kurva memberikan efek terkecil yang terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar beberapa kurva π(μ; n) pada satu bidang koordinat. 2) Tarik garis horizontal pada π = 0,80. 3) Baca nilai μ perpotongan masing-masing kurva; pilih n paling hemat yang memotong di kiri atau tepat pada μ₁ sasaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada α = 0,05 satu sisi kanan, σ = 15, untuk μ₀ = 100, garis daya 0,80 memotong kurva n = 16 di μ = 109,32; n = 36 di μ = 106,22; dan n = 100 di μ = 103,73. Bila Δ sasaran = 5 (μ₁ = 105), hanya kurva n = 100 yang berada di atas 0,80. Latihan: Cari posisi potong kurva n = 64 pada garis daya 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik dibuat untuk varians tetap; bila σ ikut berubah, gunakan sumbu horizontal terstandar δ = (μ−μ₀)/σ.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan kembali fenomena akar kuadrat √n dari Bab 7 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca nilai n dari perpotongan sumbu horizontal alih-alih mengikuti kurva hingga berpotongan dengan garis sasaran Δ.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Karakteristik Operasi (OC) β(θ) pada pengendalian mutu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kurva OC = 1 − π(θ) yang lazim dipakai insinyur industri untuk mengevaluasi risiko konsumen dan produsen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan membaca risiko produsen (α) serta risiko konsumen (β) langsung dari kurva OC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kurva OC: L(θ) = P_θ(Terima H₀) = β(θ)</li>
    <li>Istilah baku industri: AQL (tingkat mutu dapat diterima) dan RQL/LTPD (tingkat mutu ditolak)</li>
    <li>Hubungan risiko produsen α = 1 − OC(AQL) dan risiko konsumen β = OC(RQL)</li>
    <li>Penerapan rencana pengambilan sampel penerimaan binomial (n, c)</li>
    <li>Rujukan: Montgomery (2020), Introduction to Statistical Quality Control</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>AQL adalah proporsi cacat maksimal yang masih dianggap baik (p₀); RQL/LTPD proporsi cacat buruk yang wajib ditolak (p₁); L(p) peluang lot diterima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan rencana sampling (n, c) — terima lot bila cacat K ≤ c. 2) Hitung L(p) = Σ_{k=0}^{c} C(n,k)p^k(1−p)^{n−k}. 3) Plot p vs L(p) dan baca 1−L(AQL) = α serta L(RQL) = β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 20 dengan batas tolak K ≥ 15 (terima bila K ≤ 14), nilai kurva OC L(p) adalah: p = 0,40 → 0,9984; p = 0,50 → 0,9793; p = 0,60 → 0,8744; p = 0,70 → 0,5836; p = 0,80 → 0,1958; p = 0,90 → 0,0113. Latihan: Tentukan nilai β apabila RQL ditetapkan pada p₁ = 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema sampling ganda atau sekuensial industri (MIL-STD-105E / ANSI/ASQ Z1.4) tidak dibahas detail di luar contoh dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi penyelesaian soal cerita pengendalian mutu di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik pembacaan sumbu sehingga mengira nilai OC tinggi pada RQL adalah hal baik, padahal OC tinggi di RQL berarti lot buruk lolos.</p>
  </details>

  <details>
  <summary><h3>D. Kurva daya terhadap ukuran efek (d) dan terhadap n</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua format plot perencanaan yang paling sering dikeluarkan perangkat lunak statistik modern (G*Power/R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih sumbu horizontal yang tepat—ukuran efek atau ukuran sampel—sesuai pertanyaan perencanaan riset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva daya vs δ (n tetap): menjawab 'efek sebesar apa yang realistis terdeteksi?'</li>
    <li>Kurva daya vs n (δ tetap): menjawab 'berapa banyak sampel yang diperlukan?'</li>
    <li>Cara membaca titik siku (elbow) kurva daya vs n untuk efisiensi biaya</li>
    <li>Pemanfaatan fitur X–Y plot pada G*Power 3 (Faul dkk., 2007)</li>
    <li>Rujukan: Faul, Erdfelder, Lang, & Buchner (2007), BRM 39(2):175–191</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva daya-vs-n adalah π(n | δ₀, α); kurva daya-vs-efek adalah π(δ | n₀, α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika anggaran/n masih fleksibel, gunakan plot π(n | δ₀) untuk menemukan n minimum di atas 0,80. 2) Jika n sudah dikunci oleh kuota, gunakan plot π(δ | n₀) untuk mengevaluasi MDE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 50 per kelompok (dua sisi α = 0,05), plot π(δ) memperlihatkan daya 0,17 (d=0,20), 0,70 (d=0,50), dan 0,98 (d=0,80). Dari plot ini peneliti langsung melihat bahwa sampel tersebut kuat untuk efek besar tetapi rawan gagal pada efek sedang. Latihan: Tentukan jenis kurva mana yang paling relevan saat menyusun proposal hibah berbatas dana.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pembacaan grafik umum tanpa tutorial klik-per-klik antarmuka versi perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran efek Bab 8 dengan analisis sensitivitas MDE pada Bab 16 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencantumkan satu angka daya dalam laporan tanpa memperlihatkan bagaimana daya runtuh saat asumsi d sedikit meleset.</p>
  </details>

  <details>
  <summary><h3>E. Simetri kurva daya uji dua sisi berbentuk huruf U</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk kurva daya uji dua sisi yang turun ke titik minimum α di μ = μ₀ lalu naik simetris di kedua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menginterpretasikan simetri kurva daya dua sisi serta membandingkannya dengan kurva satu sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik minimum kurva tepat pada (μ₀, α) dengan turunan nol π'(μ₀) = 0</li>
    <li>Sifat simetri π(μ₀ − Δ) = π(μ₀ + Δ) pada distribusi simetris</li>
    <li>Mengapa kurva dua sisi sedikit lebih rendah di kanan dibanding satu sisi (biaya alokasi α/2)</li>
    <li>Keunggulan perlindungan deteksi pada arah tak terduga (μ < μ₀)</li>
    <li>Rujukan: Casella & Berger (2002), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>π_dua(μ) = 1 − Φ(z_{1−α/2} − (μ−μ₀)/SE) + Φ(−z_{1−α/2} − (μ−μ₀)/SE).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung batas bawah dan atas simetris sekitar μ₀. 2) Evaluasi π_dua(μ) untuk pasangan jarak simetris ±3, ±6, ±9. 3) Verifikasi π_dua(μ₀) = α dan periksa nilai simetris di kiri serta kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada μ₀ = 100, σ = 15, n = 25 (SE = 3), α = 0,05 dua sisi: (91; 0,8508), (94; 0,5160), (97; 0,1701), (100; 0,0500), (103; 0,1701), (106; 0,5160), (109; 0,8508). Di μ = 106, daya dua sisi (0,5160) sedikit lebih rendah dibanding satu sisi (0,6388), tetapi di μ = 94 daya tetap 0,5160 alih-alih hampir 0. Latihan: Buktikan secara aljabar bahwa π_dua(μ₀ − Δ) = π_dua(μ₀ + Δ).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk distribusi tak simetris seperti χ² varians dua sisi, kurva daya tidak lagi simetris tepat di sekitar σ₀².</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3 Subbab C (uji satu vs dua sisi) dalam format visual.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva daya dua sisi dengan asumsi daya di sisi kiri μ₀ sama dengan 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel Keputusan, Ringkasan Galat, dan Komunikasi Risiko</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh struktur probabilitas dan konsekuensi galat ke dalam tabel kerja siap pakai agar analis dapat menyajikan risiko keputusan statistik secara jernih kepada pembaca non-statistik.</p>

  <details>
  <summary><h3>A. Menyusun tabel keputusan kontekstual per studi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tabel abstrak H₀/H₁ menjadi tabel operasional berisi bahasa keputusan nyata dan dampak bisnis/klinis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan keempat sel matriks keputusan ke dalam kalimat domain spesifik lengkap dengan estimasi dampak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian label simbolik dengan keputusan nyata (misal 'Rilis batch' vs 'Tahan batch')</li>
    <li>Pencantuman biaya kesalahan di dalam sel α dan β</li>
    <li>Kolom verifikasi kesesuaian asumsi distribusi</li>
    <li>Contoh tabel untuk bidang kesehatan, manufaktur, dan pendidikan</li>
    <li>Rujukan: ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel keputusan kontekstual memadukan baris tindakan manajerial, kolom keadaan populasi sejati, simbol peluang (α, β, 1−α, 1−β), serta nilai dampak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis dua tindakan operasional yang saling eksklusif. 2) Tulis dua keadaan nyata populasi. 3) Isi tiap sel dengan jenis hasil dan estimasi biaya atau konsekuensi riil. 4) Cantumkan peluang terhitung untuk α dan β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada evaluasi bahan isolasi pipa uap: sel α = 'Menolak bahan memenuhi standar karena uji acak → rugi biaya pengadaan ulang Rp80 juta'; sel β = 'Meloloskan bahan bocor panas → rugi energi & risiko keselamatan Rp600 juta'. Penjabaran ini memperjelas alasan daya harus ≥ 0,90. Latihan: Buat tabel keputusan kontekstual untuk uji sistem deteksi penipuan transaksi kartu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat metode pemodelan risiko finansial tingkat lanjut seperti Value at Risk (VaR).</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan kerangka Bab 1 Subbab A–B untuk kebutuhan pelaporan tim lintas fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tabel generik 'Menolak H₀ yang benar' ke laporan eksekutif tanpa menjelaskan apa arti kesalahan itu bagi keputusan proyek.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung tabel referensi cepat α, β, dan daya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan penyusunan tabel matriks angka (α × d → n) yang memudahkan pengecekan cepat saat rapat perencanaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun dan membaca tabel pencarian cepat ukuran sampel untuk kombinasi α, daya, dan ukuran efek standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur baris (d = 0,2; 0,3; 0,5; 0,8) dan kolom (daya 0,80 vs 0,90)</li>
    <li>Perbedaan tabel uji satu sampel vs dua sampel</li>
    <li>Aturan interpolasi kasar antar-baris tabel saat d berada di tengah</li>
    <li>Pengecekan ulang wajib dengan perangkat lunak sebelum eksekusi final</li>
    <li>Rujukan: Cohen (1992), Psychological Bulletin 112(1):155–159</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel referensi daya memetakan kombinasi (α, 1−β, d) ke bilangan bulat n_per minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan jenis uji dan arah (satu/dua sisi). 2) Pilih baris ukuran efek d terdekat ke bawah (agar konservatif). 3) Baca nilai n pada kolom daya target. 4) Verifikasi ulang angka akhir memakai scipy atau G*Power.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uji Z dua sampel independen dua sisi α = 0,05: pada daya 0,80 → d=0,2 butuh 393/lengan, d=0,5 butuh 63/lengan, d=0,8 butuh 25/lengan. Pada daya 0,90 → d=0,2 butuh 526/lengan, d=0,5 butuh 85/lengan, d=0,8 butuh 33/lengan. Latihan: Lengkapi nilai baris d = 0,40 pada tabel tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel dihitung dengan aproksimasi Z; untuk n < 30 per lengan gunakan t non-sentral agar tidak kurang 1–2 subjek.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan perhitungan Bab 9 ke format rujukan cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan interpolasi linier antar d = 0,2 dan d = 0,5 tanpa menyadari bahwa n berbanding terbalik dengan kuadrat d (1/d²).</p>
  </details>

  <details>
  <summary><h3>C. Mengomunikasikan β dan PPV dengan frekuensi alami</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan penyajian frekuensi alami (misal 'dari 1.000 studi') untuk mengurangi salah tafsir probabilitas bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi kombinasi π₁, α, dan β menjadi bagan frekuensi bulat yang mudah dipahami khalayak umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa frekuensi alami ('80 dari 100') lebih mudah dicerna daripada persentase bersyarat</li>
    <li>Konstruksi pohon 1.000 hipotesis hipotetis dari prevalensi π₁</li>
    <li>Visualisasi jumlah positif benar, positif palsu, negatif benar, negatif palsu</li>
    <li>Menjelaskan dampak daya rendah terhadap kredibilitas jurnal ilmiah</li>
    <li>Rujukan: Button dkk. (2013)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi alami adalah angka cacah kejadian bulat dari populasi rujukan tetap (misal N = 1.000 hipotesis diuji).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari N = 1.000 hipotesis. 2) Pecah menjadi N₁ = N·π₁ efek nyata dan N₀ = N·(1−π₁) efek nol. 3) Dari N₁, hitung N₁·(1−β) benar positif dan N₁·β negatif palsu. 4) Dari N₀, hitung N₀·α positif palsu dan N₀·(1−α) benar negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000 hipotesis dengan prevalensi efek nyata 20% (200 benar, 800 nol), bila α = 0,05 dan daya = 0,30: hanya 60 positif benar yang tertangkap (140 efek nyata terlewat!), sementara dari 800 nol muncul 40 positif palsu. Maka dari 100 temuan 'signifikan', 40 di antaranya palsu (FDR = 40%). Latihan: Ulangi pohon 1.000 hipotesis tersebut bila daya dinaikkan ke 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini mengasumsikan semua hipotesis memiliki ukuran efek yang sama dan tanpa bias publikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep PPV dari Bab 1 Subbab E sebagai alat komunikasi risiko kepada non-spesialis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan persentase 5% dan 80% bersebelahan tanpa basis penyebut sehingga pembaca keliru mengira 95% temuan signifikan pasti benar.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa audit tabel galat pada laporan riset</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kriteria pemeriksaan cepat untuk memvalidasi kelengkapan angka α, β, n, dan ukuran efek pada sebuah publikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai transparansi dan kelengkapan pelaporan pengendalian galat pada artikel ilmiah atau laporan teknis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam item wajib: H₀/H₁, arah uji, α, target daya/β, dasar efek Δ/d, dan n final</li>
    <li>Indikator bendera merah: tidak ada alasan ukuran sampel</li>
    <li>Pemeriksaan konsistensi antara n terencana vs n dianalisis (dropout)</li>
    <li>Memeriksa apakah pengujian ganda telah disesuaikan</li>
    <li>Rujukan: Lakens (2022); ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit pelaporan memeriksa kecocokan antara parameter perancangan (pra-data) dan pelaporan hasil (pasca-data).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan n di metode dengan derajat bebas uji di tabel hasil. 2) Periksa apakah justifikasi ukuran efek disebut. 3) Cek keberadaan aturan koreksi ganda bila terdapat >1 hasil primer. 4) Catat kekosongan informasi sebagai keterbatasan bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah laporan menyatakan 'uji t menunjukkan p = 0,04 dengan n = 18 per kelompok' tanpa menyebut ukuran efek sasaran, arah uji, maupun apakah ada 5 variabel lain yang ikut diuji. Secara audit, pengendalian α dan daya studi ini tidak dapat diverifikasi. Latihan: Periksa satu abstrak artikel jurnal pilihan Anda menggunakan enam item wajib tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit pelaporan statistik daya & galat, bukan telaah metodologi klinis lengkap (seperti CONSORT).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kemampuan kritis sebelum memasuki daftar jebakan daya uji di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat nilai p < 0,05 di bagian hasil tanpa memeriksa apakah ukuran sampel dan kontrol α dirancang sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas tanggung jawab antara tabel galat dan keputusan nyata</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa statistik mengkuantifikasi risiko galat, tetapi keputusan akhir tetap memerlukan pertimbangan substansi domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan kalkulasi peluang galat dari pertimbangan etika, kelayakan teknis, dan kebijakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa α dan β tidak menggantikan penilaian ahli bidang</li>
    <li>Peran analisis sensitivitas ketika data lapangan tidak sempurna</li>
    <li>Kewajiban menjelaskan ketidakpastian tersisa pada pembuat kebijakan</li>
    <li>Prinsip ASA: keputusan tidak boleh mekanis dari satu angka ambang</li>
    <li>Rujukan: Wasserstein & Lazar (2016), Prinsip 3 ASA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan substantif menggabungkan bukti statistik (estimasi, SK, α, β) dengan konteks biaya, keamanan, dan alternatif tindakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Laporkan ukuran efek beserta SK 95% dan kontrol α/β. 2) Bandingkan dampak praktis hasil terhadap ambang manfaat. 3) Nyatakan faktor kontekstual yang tidak tertangkap oleh model uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu intervensi gizi berdaya 0,90 menghasilkan p = 0,02 tetapi kenaikan tinggi badan rata-rata hanya 0,1 cm (jauh di bawah target praktis 2 cm). Meskipun keputusan statistik menolak H₀, keputusan kebijakan wajar menolak adopsi program karena biayanya tak sepadan. Latihan: Beri satu contoh situasi ketika p = 0,08 justru tetap layak dilanjutkan ke uji skala lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kebijakan publik maupun analisis biaya-manfaat ekonomi penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teoritis Bab 1–11 sebelum masuk ke kritik kesalahan umum (Bab 12) dan latihan terapan (Bab 13–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat keputusan kebijakan otomatis 'ya/tidak' semata berdasarkan p < 0,05 atau daya ≥ 0,80.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dan Jebakan Daya Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara tegas lima kekeliruan paling sering terjadi dalam literatur terkait daya uji, termasuk kesia-siaan daya post-hoc (observed power), bias publikasi efek besar, dan salah tafsir hasil nol.</p>

  <details>
  <summary><h3>A. Fallacy daya post-hoc (observed power) sebagai bukti nol</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa menghitung daya ulang menggunakan efek teramati pasca-data tidak menambah informasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan 1:1 antara nilai p dan observed power serta menolak permintaan auditor untuk menghitungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi observed power: memasukkan Δ_sampel dan s_sampel kembali ke rumus daya</li>
    <li>Bukti aljabar Hoenig & Heisey (2001): observed power ditentukan penuh oleh nilai p</li>
    <li>Mengapa saat p = 0,05 (uji Z dua sisi), observed power selalu ≈ 0,50</li>
    <li>Mengapa p lebih besar selalu menghasilkan observed power lebih rendah (paradoks)</li>
    <li>Rujukan: Hoenig & Heisey (2001), The American Statistician 55(1):19–24</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Observed power (daya retrospektif) adalah nilai 1−β yang dihitung pasca-eksperimen dengan mengganti parameter populasi sejati oleh estimasi sampel yang baru saja diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan bahwa z_obs = Δ_sampel / SE terkait langsung dengan nilai p. 2) Substitusi λ = z_obs ke rumus daya dua sisi: daya_obs = 1 − Φ(z_{1−α/2} − z_obs) + Φ(−z_{1−α/2} − z_obs). 3) Amati bahwa bila p = 0,05 (z_obs = 1,9600), maka daya_obs = 0,5000 — tepat 50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua studi uji obat memperoleh p = 0,06 (daya teramati ≈ 0,47) dan p = 0,40 (daya teramati ≈ 0,13). Memakai daya teramati untuk menyimpulkan studi kedua 'kurang kuat menjelaskan hasil nol' secara logis berputar-putar karena angka 0,47 dan 0,13 hanya salinan ulang dari p = 0,06 dan 0,40. Cara benar pasca-data adalah melaporkan selang kepercayaan 95%. Latihan: Hitung observed power pada uji satu sisi ketika tepat p = α = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Kritik ini ditujukan khusus pada observed power berbasis efek teramati; analisis daya sensitivitas memakai efek hipotetis (SESOI) tetap sah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4 Subbab E dan langsung dipakai untuk memperbaiki kebiasaan salah di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai d hasil sampel sendiri ke G*Power pasca-uji lalu melaporkannya sebagai 'validasi bahwa studi ini berdaya cukup'.</p>
  </details>

  <details>
  <summary><h3>B. Menafsirkan hasil tak signifikan berdaya tinggi secara berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi klaim bahwa 'gagal menolak H₀ pada studi berdaya 0,90 membuktikan θ = θ₀ tepat'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan antara tidak adanya efek sebesar Δ sasaran versus kesamaan mutlak θ = θ₀.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya 0,90 hanya dirancang terhadap Δ_min tertentu, bukan semua Δ > 0</li>
    <li>Batas atas efek yang masih masuk akal tetap ditentukan oleh SK 95%</li>
    <li>Konsep paradoks daya: dua studi berdaya sama tetapi satu punya p lebih kecil</li>
    <li>Mengapa membuktikan kesetaraan butuh uji ekuivalensi (TOST)</li>
    <li>Rujukan: Hoenig & Heisey (2001); Lakens (2022)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan praktis berarti parameter sejati berada di dalam rentang [−Δ_eq, +Δ_eq], bukan tepat sama dengan nol matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi batas bawah dan atas selang kepercayaan 95% hasil akhir. 2) Bandingkan batas SK tersebut dengan −Δ_eq dan +Δ_eq. 3) Hanya bila seluruh SK terletak di dalam batas ekuivalensi barulah klaim kesetaraan praktis dapat dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji klinis berdaya 0,90 untuk Δ = 5 mmHg memperoleh estimasi selisih 1,8 mmHg dengan p = 0,14 dan SK 95% [−0,6; 4,2] mmHg. Meskipun berdaya tinggi terhadap 5 mmHg, efek sedang sebesar 3–4 mmHg masih sepenuhnya konsisten dengan data. Latihan: Tentukan nilai p dan batas SK mana yang menyingkirkan efek Δ = 5 mmHg.</p>
  <h4>Batas Cakupan</h4>
  <p>Penguraian lengkap prosedur uji ekuivalensi (TOST) dan non-inferioritas dibahas di literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4 Subbab E dan Bab 3 Subbab D (dualitas selang kepercayaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena daya 0,90 dan p = 0,20, terbukti kedua metode 100% identik tanpa selisih apa pun'.</p>
  </details>

  <details>
  <summary><h3>C. Mengira efek signifikan berdaya rendah adalah efek super-besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bias inflasi magnitudo (Type M error) dan galat tanda (Type S error) pada studi berdaya sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala inflasi ukuran efek ketika sebuah sampel kecil secara mengejutkan mencapai p < 0,05.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep Type M error (rasio eksagerasi magnitudo) dan Type S error (peluang salah arah tanda)</li>
    <li>Mengapa daya 0,10–0,20 membuat setiap hasil signifikan melebih-lebihkan kenyataan 2×–5×</li>
    <li>Keterkaitan langsung dengan krisis replikasi lintas disiplin (Button dkk., 2013)</li>
    <li>Solusi praktis: replikasi independen bersampel lebih besar & estimasi terkoreksi</li>
    <li>Rujukan: Button dkk. (2013), Nat. Rev. Neurosci. 14(5):365–376</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Type M error = E[|d_teramati| / |d_sejati| | signifikan]; Type S error = P(tanda efek teramati ≠ tanda sejati | signifikan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa seberapa kecil nilai n dibanding kebutuhan daya 0,80 untuk efek wajar. 2) Bandingkan efek teramati dengan ambang kritis minimal |d_kritis| = z_{1−α/2}·√(2/n). 3) Jika |d_kritis| jauh melampaui efek masuk akal bidang, anggap estimasi teramati terinflasi berat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada studi dua kelompok n = 10 per lengan (α = 0,05 dua sisi), ambang kritis kira-kira d_kritis = 1,96×√(2/10) = 0,88. Bila efek nyata sebenarnya hanya d = 0,25, studi hanya dapat signifikan jika kebetulan menghasilkan efek minimal 0,88 — lebih dari 3,5 kali kenyataan! Latihan: Hitung ambang d_kritis pada n = 15 per lengan dan bandingkan dengan efek wajar d = 0,30.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi numerik penuh distribusi bersyarat Type M/S tidak diturunkan secara analitis di buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7 Subbab C dan Bab 15 (dampak daya rendah di lantai produksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu temuan signifikan dari studi kecil (n=10) sebagai ukuran efek pasti untuk merancang studi berikutnya.</p>
  </details>

  <details>
  <summary><h3>D. Mengabaikan koreksi pengujian ganda saat menghitung daya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana merancang sampel memakai α = 0,05 padahal analisis akhir memakai Bonferroni α* = 0,01 melumpuhkan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan nilai α yang dipakai dalam perhitungan n dengan aturan koreksi ganda di protokol analisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaksesuaian klasik: perencanaan memakai α = 0,05, analisis memakai α = 0,05/m</li>
    <li>Penurunan daya drastis saat m meningkat tanpa penyesuaian n</li>
    <li>Prosedur benar: masukkan α* terkoreksi langsung ke rumus ukuran sampel Bab 9</li>
    <li>Strategi pengujian hierarkis (fixed-sequence) untuk menghemat n (ICH E9)</li>
    <li>Rujukan: ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α* adalah taraf nyata per hipotesis setelah koreksi pengujian ganda (misal α/m untuk Bonferroni).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi jumlah perbandingan primer m dan prosedur koreksinya. 2) Hitung α* terkoreksi (misal m = 4 → α* = 0,0125). 3) Masukkan z_{1−α*/2} ke rumus n Bab 9. 4) Bandingkan lonjakan n terhadap rencana tanpa koreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uji dua kelompok d = 0,50 daya 0,80 dua sisi: tanpa koreksi (α = 0,05) butuh 63/lengan. Jika ada m = 5 titik akhir primer dengan koreksi Bonferroni (α* = 0,01), z_{1−0,005} = 2,5758 sehingga n melonjak ke 2×((2,5758+0,8416)/0,5)² ≈ 94/lengan (+49%). Latihan: Hitung tambahan n per lengan bila m = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur grafis alokasi α lanjutan (Bretz dkk.) berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2 Subbab B (FWER) dengan rumus penentuan sampel Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung daya untuk 5 hipotesis sekaligus seolah masing-masing tetap berhak memakai α = 0,05 penuh.</p>
  </details>

  <details>
  <summary><h3>E. Menggunakan ukuran sampel terlalu kecil akibat salah hitung satu/dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan jebakan paling teknis: mencampur rumus satu sisi saat merancang sampel namun menganalisis dua sisi di akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi konsistensi arah uji antara kalkulasi daya awal dan eksekusi uji hipotesis akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian z_{1−α} = 1,6449 ketika protokol menuntut z_{1−α/2} = 1,9600</li>
    <li>Kekurangan sampel sekitar 21% pada daya 0,80 akibat salah satu/dua sisi</li>
    <li>Kesalahan menulis α = 0,05 sebagai z_0,95 alih-alih z_0,975 di kalkulator</li>
    <li>Daftar verifikasi silang sebelum mengunci angka n akhir</li>
    <li>Rujukan: Faul dkk. (2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>z_{1−α/2} = 1,9600 (dua sisi, α = 0,05); z_{1−α} = 1,6449 (satu sisi, α = 0,05).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan bunyi hipotesis alternatif: '≠' berarti dua sisi (α/2), sedangkan '>' atau '<' berarti satu sisi (α). 2) Pastikan opsi 'Tail(s)' pada perangkat lunak selaras dengan hipotesis. 3) Verifikasi ulang z_α yang dimasukkan ke rumus manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang peneliti memakai z = 1,6449 (satu sisi) untuk menghitung n = 50 per kelompok pada d = 0,50 daya 0,80, lalu di akhir melaporkan uji t dua sisi (α = 0,05). Daya aktual studinya sesungguhnya turun ke 0,70 (bukan 0,80). Latihan: Hitung selisih daya yang hilang akibat kesalahan serupa pada α = 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keselarasan desain; perdebatan filosofis satu vs dua sisi telah dibahas di Bab 3 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi daftar pengaman terakhir sebelum memasuki latihan hitungan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih satu sisi dan dua sisi hanya berpengaruh kecil terhadap ukuran sampel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terarah Kesalahan Tipe I dan Taraf Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini memuat serangkaian latihan perhitungan bertingkat khusus mengenai galat Tipe I, batas kritis, koreksi uji ganda, dan uji diskrit agar pembaca mahir secara numerik sebelum mengombinasikannya dengan daya uji.</p>

  <details>
  <summary><h3>A. Latihan menghitung α dari batas kritis yang diberikan</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketepatan membaca peluang ekor normal dan mengubah batas kritis skala asli menjadi skor Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang α eksak dari berbagai aturan tolak skala asli maupun baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal satu sisi kanan dan satu sisi kiri dengan σ diketahui</li>
    <li>Soal dua sisi simetris dengan rentang penerimaan [x_lo, x_hi]</li>
    <li>Pengecekan kewajaran: batas lebih jauh dari μ₀ pasti memberi α lebih kecil</li>
    <li>Kunci jawaban terhitung langkah demi langkah</li>
    <li>Rujukan: Hogg, McKean, & Craig (2019), soal Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α = P(X̄ ∈ R | μ = μ₀); transformasi z_c = (x_c − μ₀)/(σ/√n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE = σ/√n. 2) Ubah setiap batas kritis ke skor Z. 3) Gunakan tabel atau fungsi CDF normal standar Φ(z) untuk menentukan luas ekor penolakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Jika μ₀ = 200, σ = 20, n = 16 (SE = 5), dan aturan tolak satu sisi kanan adalah X̄ ≥ 209, maka z_c = 9/5 = 1,80 sehingga α = 1 − Φ(1,80) = 0,0359. Latihan mandiri: (1) Hitung α bila aturan tolak dua sisi |X̄ − 200| ≥ 10; (2) Cari batas x_c sisi kiri agar α = 0,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh latihan pada bab ini menggunakan asumsi varians populasi diketahui atau binomial eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan dasar dari Bab 2 Subbab A sebagai fondasi latihan gabungan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil Φ(1,80) = 0,9641 sebagai α tanpa mengurangkannya dari 1.</p>
  </details>

  <details>
  <summary><h3>B. Latihan mencari batas kritis dari target α tertentu</h3></summary>
  <p><strong>Catatan:</strong> Melatih inversi kuantil z_{1−α} ke satuan ukur asli sesuai arah pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan target taraf nyata α ke aturan keputusan operasional dalam satuan asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan ambang tolak atas (kanan), bawah (kiri), dan dua batas (dua sisi)</li>
    <li>Penggunaan kuantil baku α = 0,10; 0,05; 0,025; 0,01; 0,005</li>
    <li>Pembulatan batas kritis ke arah konservatif bila diperlukan</li>
    <li>Verifikasi balik dengan memasukkan x_c kembali ke rumus α</li>
    <li>Rujukan: Casella & Berger (2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x_c = μ₀ + z_{1−α}·SE (kanan); x_c = μ₀ − z_{1−α}·SE (kiri); μ₀ ± z_{1−α/2}·SE (dua sisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi arah uji dan bagi α jika dua sisi. 2) Ambil kuantil z dari tabel normal terbalik. 3) Hitung x_c = μ₀ ± z·SE. 4) Uji balik probabilitas ekornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Kontrol kadar gula tablet μ₀ = 500 mg, σ = 8 mg, n = 64 (SE = 1 mg), α = 0,01 dua sisi. Maka z_{0,995} = 2,5758 dan wilayah tolak adalah X̄ ≤ 497,42 mg atau X̄ ≥ 502,58 mg. Latihan mandiri: Ulangi untuk uji satu sisi kanan α = 0,05 pada n = 36.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan kuantil sebaran t atau χ² yang merupakan fokus Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 3 Subbab C dan langsung dibutuhkan pada konstruksi batas uji di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan z_{0,95} = 1,6449 untuk uji dua sisi α = 0,05 akibat lupa membagi α dengan 2.</p>
  </details>

  <details>
  <summary><h3>C. Latihan perhitungan FWER dan koreksi Bonferroni/Šidák</h3></summary>
  <p><strong>Catatan:</strong> Memberikan latihan komparatif menghitung lonjakan positif palsu pada berbagai jumlah pengujian m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FWER tanpa koreksi dan menentukan taraf nyata terpakai α* agar FWER terkendali ≤ 0,05.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan FWER untuk m = 2, 4, 10, 20 uji independen</li>
    <li>Bandingkan nilai α* Bonferroni vs Šidák pada m besar</li>
    <li>Mengukur ketepatan aproksimasi Bonferroni terhadap Šidák</li>
    <li>Refleksi dampak m terhadap naiknya kebutuhan sampel</li>
    <li>Rujukan: ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FWER = 1 − (1−α)^m; Bonferroni α* = α_T/m; Šidák α* = 1 − (1−α_T)^{1/m}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung FWER = 1 − (1−α)^m. 2) Hitung α*_Bonf = α_T/m. 3) Hitung α*_Sidak = 1 − (1−α_T)^{1/m}. 4) Bandingkan selisih persen antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Pada m = 4 dan α_T = 0,05, FWER tanpa koreksi = 1 − 0,95⁴ = 0,1855. Koreksi Bonferroni memberi α* = 0,01250; koreksi Šidák memberi α* = 0,01274 (selisih sangat tipis hanya 0,00024). Latihan mandiri: Hitung FWER dan kedua koreksi untuk m = 15 uji independen.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independensi antar-uji wajib disebut; bila uji berkorelasi positif, FWER aktual lebih rendah dari rumus di atas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep Bab 2 Subbab B dalam bentuk hitungan mandiri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira FWER = m × α (misal 25 × 0,05 = 1,25 > 1) karena salah memakai penjumlahan alih-alih komplemen pangkat.</p>
  </details>

  <details>
  <summary><h3>D. Latihan uji diskrit binomial dan α konservatif</h3></summary>
  <p><strong>Catatan:</strong> Mengasah penentuan wilayah tolak bilangan bulat untuk sebaran binomial agar α_akt ≤ α_nom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik kritis k yang sah dari sebaran binomial dan melaporkan selisih konservatismenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel peluang ekor kanan P(K ≥ k | n, p₀)</li>
    <li>Memilih k terkecil yang memenuhi P(K ≥ k) ≤ α_nom</li>
    <li>Menghitung selisih konservatisme α_nom − α_akt</li>
    <li>Kasus dua sisi binomial simetris (p₀ = 0,50)</li>
    <li>Rujukan: Casella & Berger (2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P(K ≥ k | n, p₀) = Σ_{j=k}^{n} C(n,j)·p₀^j·(1−p₀)^{n−j}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung peluang titik mulai dari ekor ekstrem k = n turun ke bawah. 2) Akumulasikan hingga melewati α_nom. 3) Ambil k terakhir sebelum jumlah melewati α_nom sebagai batas kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Pada n = 10, p₀ = 0,50, α_nom = 0,05 satu sisi kanan: P(K=10) = 0,0010; P(K≥9) = 0,0107; P(K≥8) = 0,0547 (> 0,05). Jadi titik kritis sah adalah k = 9 dengan α_akt = 0,0107 (selisih konservatif 0,0393). Latihan mandiri: Tentukan batas kritis k untuk n = 12, p₀ = 0,50, α_nom = 0,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji acak eksak ataupun koreksi kontinuitas aproksimasi normal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 3 Subbab A dan menjadi persiapan langsung soal inspeksi lot di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih k = 8 pada contoh di atas karena 0,0547 'dianggap dekat dengan 0,05' meski melanggar batas α ≤ 0,05.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mendiagnosis kesalahan konsep α pada kutipan studi</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan mengidentifikasi salah tafsir α, nilai p, dan pengintipan data dalam narasi riset tiruan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengoreksi kalimat kesimpulan yang keliru secara konseptual dan menulis ulang versi akuratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Studi kasus klaim 'α = 0,05 berarti 95% peluang H₀ salah'</li>
    <li>Studi kasus klaim pengintipan data 'stop saat p < 0,05'</li>
    <li>Studi kasus penggantian arah uji pasca-hasil</li>
    <li>Rubrik koreksi satu kalimat yang tepat</li>
    <li>Rujukan: Wasserstein & Lazar (2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P(H₀ benar | tolak) ≠ α; α adalah laju penolakan jangka panjang saat H₀ benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Garis bawahi frasa probabilistik yang salah. 2) Jelaskan arah kondisional yang terbalik atau aturan protokol yang dilanggar. 3) Tulis satu kalimat koreksi baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Kutipan salah: 'Karena hasil uji menolak H₀ pada α = 0,05, peluang kesimpulan kami salah adalah 5%.' Koreksi: 'Jika H₀ sebenarnya benar dan studi ini diulang terus-menerus, prosedur kami akan menolak H₀ secara keliru pada sekitar 5% pengulangan.' Latihan mandiri: Koreksi kutipan 'Kami tambah 10 responden lagi sampai p turun dari 0,06 ke 0,04.'</p>
  <h4>Batas Cakupan</h4>
  <p>Diskusi mendalam jebakan interpretasi nilai p lain disimpan untuk Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok latihan α Bab 13 sebelum berpindah ke latihan daya uji Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki kutipan salah dengan mengganti kata '5%' menjadi '4%' tanpa membetulkan arah probabilitas bersyaratnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terarah Daya Uji dan Ukuran Sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan komputasi penuh mulai dari menghitung β dan daya pada n tetap, menentukan n minimum untuk target daya tertentu, hingga melakukan evaluasi sensitivitas asumsi.</p>

  <details>
  <summary><h3>A. Latihan penentuan n uji satu sampel dengan variasi α dan daya</h3></summary>
  <p><strong>Catatan:</strong> Memberikan latihan berhitung n untuk kombinasi ketat (α = 0,01, daya = 0,90) dan membandingkannya dengan kombinasi standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel uji Z satu sampel secara cepat dan akurat beserta pembulatan ke atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan pasangan kuantil z_{0,995} = 2,5758 dan z_{0,90} = 1,2816</li>
    <li>Perbandingan faktor (z_α + z_β)² antar-skenario</li>
    <li>Penanganan efek bersatuan asli Δ dan σ</li>
    <li>Verifikasi ulang bahwa ⌈n⌉ memang menghasilkan daya ≥ target</li>
    <li>Rujukan: Cohen (1988); Hogg dkk. (2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n = ⌈((z_{1−α/2} + z_{1−β})·σ / Δ)²⌉ untuk dua sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih kuantil sesuai α dan daya. 2) Jumlahkan kedua kuantil dan kalikan σ/Δ. 3) Kuadratkan hasilnya. 4) Bulatkan ke atas ke bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Menguji ketebalan pelat baja Δ = 4 μm, σ = 12 μm (d = 0,3333), α = 0,01 dua sisi, daya = 0,90: n = ((2,5758 + 1,2816)×12/4)² = 133,91 → 134 unit. Latihan mandiri: Hitung n jika target daya diturunkan menjadi 0,80 dan α dilonggarkan ke 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai aproksimasi normal Z; pada α = 0,01 dan n kecil gunakan t non-sentral bila perlu ketelitian maksimum.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rumus Bab 9 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kuantil z_{0,99} = 2,3263 (satu sisi) ketika soal meminta uji dua sisi α = 0,01.</p>
  </details>

  <details>
  <summary><h3>B. Latihan penentuan n uji dua sampel independen</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan ukuran sampel per lengan serta total sampel untuk perbandingan dua perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung n_per dan N total dengan benar pada uji satu sisi maupun dua sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan d dari (μ₁−μ₂)/σ_gab</li>
    <li>Penggunaan faktor pengali 2 pada rumus n_per</li>
    <li>Membedakan aturan pembulatan n_per lalu kali 2</li>
    <li>Menambahkan margin dropout 10%–20% bila diminta soal</li>
    <li>Rujukan: Chow dkk. (2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_per = ⌈2·((z_α + z_β)/d)²⌉; N = 2·n_per.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = |μ₁−μ₂|/σ_gab. 2) Evaluasi nilai kuantil z_α + z_β. 3) Kuadratkan (z_α + z_β)/d lalu kalikan 2. 4) Bulatkan ke atas untuk n_per, lalu kalikan 2 untuk total N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Uji satu sisi α = 0,05 (z = 1,6449), daya = 0,80 (z = 0,8416), d = 0,60: n_per = 2×((1,6449+0,8416)/0,60)² = 34,35 → 35 per kelompok (total N = 70). Latihan mandiri: Hitung ulang untuk uji dua sisi α = 0,05 dan tambahkan penyesuaian dropout 15%.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedua kelompok memiliki simpangan baku sama σ_gab dan alokasi 1:1.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 9 Subbab B dan E dalam latihan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan N = 2×n_per dengan angka pecahan sebelum pembulatan sehingga total bisa kurang 1 peserta.</p>
  </details>

  <details>
  <summary><h3>C. Latihan menghitung daya tercapai bila n dibatasi kuota</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis arah balik: dari n yang tersedia, berapa daya sebenarnya yang dimiliki studi?</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya uji tercapai (1−β) dan menilai apakah studi layak dijalankan dengan kuota tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi sinyal λ = d·√(n_per/2) untuk dua sampel</li>
    <li>Evaluasi z_β = λ − z_{1−α/2} (dua sisi)</li>
    <li>Tambahkan suku ekor jauh bila λ sangat kecil</li>
    <li>Interpretasi kelayakan studi (cukup ≥0,80; marginal 0,60–0,79; rendah <0,60)</li>
    <li>Rujukan: Faul dkk. (2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya = 1 − [Φ(z_{1−α/2} − λ) − Φ(−z_{1−α/2} − λ)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung λ dari d dan n_per yang tersedia. 2) Hitung batas atas z_hi = z_{1−α/2} − λ dan batas bawah z_lo = −z_{1−α/2} − λ. 3) Hitung β = Φ(z_hi) − Φ(z_lo) lalu daya = 1 − β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Kuota laboratorium hanya n_per = 40 per kelompok (dua sisi α = 0,05, d = 0,50). Maka λ = 0,50×√20 = 2,2361, dan daya tercapai adalah 0,6088 (~61%) — tergolong marginal. Latihan mandiri: Tentukan berapa n_per minimal tambahan agar daya naik dari 61% ke 80%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sebagai evaluasi pra-pengumpulan data (a priori), bukan daya post-hoc berbasis hasil akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju analisis sensitivitas MDE di Bab 16 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa kuota 40 per kelompok sudah 'cukup besar menurut aturan umum n > 30' tanpa menghitung daya aktualnya.</p>
  </details>

  <details>
  <summary><h3>D. Latihan sensitivitas terhadap asumsi simpangan baku σ</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca melihat kerapuhan angka daya bila simpangan baku lapangan lebih besar daripada taksiran awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel perubahan daya saat σ menyimpang ±25% dari nilai dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan nilai n dari σ awal</li>
    <li>Menahan n tetap sambil memvariasikan σ sebesar 0,75σ₀ dan 1,25σ₀</li>
    <li>Menghitung persen penurunan daya pada skenario varians membengkak</li>
    <li>Merancang rekomendasi cadangan sampel</li>
    <li>Rujukan: Lakens (2022)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λ(σ) = Δ·√n / σ; semakin besar σ aktual, semakin kecil λ dan daya uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci n dari skenario dasar. 2) Evaluasi ulang λ pada σ = 0,75σ₀, σ₀, dan 1,25σ₀. 3) Bandingkan daya ketiga skenario dalam satu tabel ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Uji satu sampel dua sisi n = 32, α = 0,05, Δ = 5, σ₀ = 10 memberi daya 0,807. Jika σ aktual = 7,5, daya melonjak ke 0,965; tetapi jika σ aktual = 12,5, daya jatuh ke 0,614. Penurunan −0,193 jauh lebih tajam daripada kenaikan +0,158. Latihan mandiri: Hitung ulang tabel sensitivitas jika n dinaikkan menjadi 45.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan asumsi Δ tetap untuk mengisolasi dampak perubahan σ.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 Subbab E dalam bentuk latihan hitungan langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan analisis sensitivitas ke arah optimis (σ lebih kecil) sehingga gagal bersiap menghadapi derau lapangan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan soal gabungan alokasi tak seimbang dan dropout</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh penyesuaian operasional (alokasi r:1 dan attrition) ke dalam satu masalah terapan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merampungkan perhitungan target rekrutmen akhir untuk desain penelitian kompleks dengan beberapa kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung n₁ dan n₂ untuk rasio 2:1</li>
    <li>Menerapkan faktor inflasi dropout 1/(1−d_drop)</li>
    <li>Menghitung total biaya proyek dari n_rec total</li>
    <li>Membandingkan efisiensi terhadap desain seimbang 1:1</li>
    <li>Rujukan: Chow dkk. (2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n₁ = ⌈(1 + 1/r)·((z_α + z_β)/d)²⌉; n₂ = ⌈r·n₁⌉; n_rec,i = ⌈n_i / (1 − d_drop)⌉.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n₁ bersih dan bulatkan ke atas. 2) Hitung n₂ bersih = r·n₁. 3) Inflasi masing-masing lengan dengan 1/(1−d_drop) lalu bulatkan ke atas. 4) Jumlahkan total rekrutmen N_rec.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Rasio 2:1, d = 0,50, α = 0,05 dua sisi, daya = 0,80 memberi n₁ = 48 dan n₂ = 96. Bila dropout diperkirakan 20% pada kedua lengan, target rekrutmen menjadi n₁_rec = ⌈48/0,80⌉ = 60 dan n₂_rec = ⌈96/0,80⌉ = 120 (total 180 subjek). Latihan mandiri: Hitung total rekrutmen jika dropout di lengan perlakuan 25% sementara lengan kontrol hanya 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan tingkat dropout berbeda per lengan wajib dihitung terpisah agar masing-masing tetap seimbang secara analisis akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pamungkas sebelum masuk ke dua kajian kasus besar di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan n total terlebih dahulu lalu mengalikan dropout tanpa membulatkan per lengan sehingga salah satu lengan kekurangan subjek.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Pengendalian Mutu dengan Daya Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa pembaca ke kasus nyata inspeksi lot manufaktur di mana sampel terlalu kecil memicu risiko konsumen tinggi (β besar), lalu merancang perbaikan ukuran sampel berbasis kurva OC.</p>

  <details>
  <summary><h3>A. Menganalisis rencana inspeksi lot lama yang berdaya rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi rencana sampling tradisional (n = 15, tolak jika cacat ≥ 3) untuk mendeteksi lot bermutu buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung risiko produsen (α) dan risiko konsumen (β) eksak dari rencana inspeksi binomial eksisting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konteks kasus: lot komponen elektronik dengan AQL p₀ = 0,05 dan RQL p₁ = 0,20</li>
    <li>Aturan inspeksi lama: periksa n = 15 unit, terima lot bila cacat ≤ 2</li>
    <li>Menghitung α = P(K ≥ 3 | p = 0,05) dan β = P(K ≤ 2 | p = 0,20)</li>
    <li>Menjelaskan mengapa daya deteksi 1−β yang hanya ~60% merugikan pembeli</li>
    <li>Rujukan: Montgomery (2020), pengendalian mutu penerimaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α = P(tolak lot baik | p = AQL); β = P(terima lot buruk | p = RQL); daya deteksi lot buruk = 1 − β.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan parameter p₀ = 0,05 dan p₁ = 0,20. 2) Hitung P(K ≤ 2 | 15; 0,05) untuk memperoleh α = 1 − P(K ≤ 2). 3) Hitung P(K ≤ 2 | 15; 0,20) = β. 4) Evaluasi daya = 1 − β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Pada n = 15, c = 2: α (risiko produsen) = 0,0362 (terkendali sangat baik di bawah 4%), tetapi β (risiko konsumen) = 0,3980 — artinya nyaris 40% lot rusak (20% cacat!) masih lolos masuk jalur perakitan. Daya deteksi hanya 0,6020. Latihan: Hitung β bila batas penerimaan diperketat menjadi c = 1 tanpa mengubah n = 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan ukuran lot N jauh lebih besar dari n (≥ 10n) sehingga distribusi binomial tepat dipakai alih-alih hipergeometrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep kurva OC dari Bab 10 Subbab C ke masalah industri nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek bahwa risiko produsen α < 0,05 dan melupakan bahwa hampir separuh lot cacat lolos akibat β = 0,40.</p>
  </details>

  <details>
  <summary><h3>B. Merancang ulang rencana sampling agar α ≤ 0,05 dan β ≤ 0,10</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ukuran sampel n dan menyesuaikan ambang c sehingga kedua risiko α dan β turun secara simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kandidat pasangan (n, c) baru hingga memenuhi target risiko produsen dan konsumen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian terstruktur pasangan (n, c) dengan n = 30, 45, 60</li>
    <li>Memverifikasi syarat ganda: α ≤ 0,05 dan β ≤ 0,10 (daya ≥ 0,90)</li>
    <li>Perbandingan lonjakan biaya inspeksi terhadap penghematan klaim garansi</li>
    <li>Analisis titik temu dua kurva OC (lama vs baru)</li>
    <li>Rujukan: Montgomery (2020)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana sampling (n, c) memenuhi kriteria bila 1 − F_Bin(c; n, AQL) ≤ α_target dan F_Bin(c; n, RQL) ≤ β_target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari n kandidat. 2) Cari c terkecil yang menjaga α ≤ 0,05. 3) Cek nilai β pada c tersebut; jika β > 0,10, naikkan n dan ulangi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Menaikkan sampel dari n = 15 ke n = 45 dengan batas terima c = 5 (tolak jika cacat ≥ 6) menghasilkan α = 0,0239 (≤ 0,05) dan β = 0,0902 (≤ 0,10) — daya deteksi lot buruk melonjak dari 0,6020 menjadi 0,9098 (> 90%) sekaligus memenuhi kedua target risiko produsen dan konsumen secara simultan. Latihan: Bandingkan risiko α dan β bila n tetap 45 tetapi batas terima diturunkan ke c = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rencana sampling tunggal (single sampling); sampling ganda atau sekuensial tidak dihitung di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan satu-satunya jalan menurunkan α dan β bersamaan dari Bab 6 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperketat batas c = 0 pada n = 15 untuk menekan β tanpa sadar bahwa α (lot baik tertolak) ikut meledak di atas 50%.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung dampak finansial tahunan dari daya deteksi rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah angka probabilitas β menjadi proyeksi kerugian tahunan untuk membenarkan investasi penambahan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan total biaya inspeksi versus biaya lolosnya lot cacat (failure cost).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya uji merusak per unit c_uji dan biaya kerugian satu lot cacat lolos C_lolos</li>
    <li>Total risiko ekspektasi per lot: c_uji·n + π_buruk·β·C_lolos + (1−π_buruk)·α·C_tolak</li>
    <li>Perhitungan titik impas biaya ketika upgrading dari n = 15 ke n = 45</li>
    <li>Penyusunan argumen kuantitatif untuk manajemen pabrik</li>
    <li>Rujukan: Montgomery (2020)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya ekspektasi total per lot E[TC] = biaya inspeksi + ekspektasi kerugian α + ekspektasi kerugian β.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan prevalensi lot buruk π_buruk historis. 2) Hitung E[TC] untuk rencana lama (n = 15) dan rencana baru (n = 45). 3) Bandingkan penghematan bersih per 100 lot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila π_buruk = 0,10, C_lolos = Rp50.000.000, C_tolak = Rp10.000.000, dan c_uji = Rp50.000/unit: rencana lama (n=15, c=2; α=0,0362, β=0,3980) punya E[TC] = Rp750.000 + 0,10×0,3980×Rp50.000.000 + 0,90×0,0362×Rp10.000.000 = Rp3.065.800/lot. Rencana baru (n=45, c=5; α=0,0239, β=0,0902) punya E[TC] = Rp2.250.000 + 0,10×0,0902×Rp50.000.000 + 0,90×0,0239×Rp10.000.000 = Rp2.916.100/lot — langsung menghemat Rp149.700/lot sekaligus menekan risiko lot cacat lolos secara drastis! Latihan: Hitung E[TC] kedua rencana bila C_lolos = Rp100.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menyederhanakan biaya kerusakan reputasi jangka panjang menjadi satu angka dolar/rupiah tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis asimetri biaya Bab 1 Subbab B langsung ke konteks industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan tagihan laboratorium (Rp750 ribu vs Rp2,25 juta) tanpa memasukkan risiko klaim garansi akibat β.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir batas ukuran lot cacat tersembunyi (Lot Tolerance)</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa parah cacat yang masih mungkin lolos dengan peluang 50% pada rencana sampling lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mencari titik p_0,50 (titik indiferen) pada kurva OC untuk menjelaskan kelemahan sampel kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik kualitas indiferen (IQL): L(p_IQL) = 0,50</li>
    <li>Mengapa sampel kecil memindahkan p_IQL jauh ke kanan</li>
    <li>Interpretasi praktis bagi tim jaminan mutu</li>
    <li>Penggunaan grafik OC untuk membandingkan ketajaman dua rencana</li>
    <li>Rujukan: Montgomery (2020)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p_IQL adalah proporsi cacat lot sehingga peluang lot diterima sama tepat dengan 0,50 (setara lempar koin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi L(p) untuk rentang p dari 0,05 hingga 0,30. 2) Cari nilai p tempat kurva OC memotong garis horizontal 0,50. 3) Laporkan p_IQL sebagai ukuran ketajaman inspeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 15, c = 2, p_IQL ≈ 0,175 (lot dengan cacat 17,5% masih punya peluang 50:50 lolos tanpa terdeteksi!). Pada n = 45, c = 5, titik p_IQL bergeser turun ke sekitar 0,125 (dan pada n = 15, c = 2 tepatnya 0,174) — kurva jauh lebih tajam memisahkan lot baik dan buruk. Latihan: Taksir p_IQL jika inspeksi hanya memakai n = 10, c = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk lot berukuran sangat kecil (N < 100), gunakan distribusi hipergeometrik exact alih-alih binomial.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembacaan kurva OC Bab 10 Subbab C dengan indikator tunggal yang mudah diceritakan.</p>
  <h4>Kesalahan umum</h4>
  <p>Meyakini bahwa karena sampel acak '0 cacat dari 5 unit' maka lot pasti 100% sempurna.</p>
  </details>

  <details>
  <summary><h3>E. Rekomendasi operasional perbaikan inspeksi berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah temuan daya rendah menjadi paket tindakan: sampling bertahap, pengendalian proses SPC, dan peninjauan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan rekomendasi sistemik selain sekadar memperbesar n inspeksi akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurangi σ dan tingkat cacat di hulu agar ketergantungan pada inspeksi akhir menurun</li>
    <li>Dokumentasi jelas AQL, RQL, α, dan β dalam kontrak pemasok</li>
    <li>Jadwal evaluasi ulang berkala ketika histori mutu pemasok membaik</li>
    <li>Rujukan: Montgomery (2020), pengendalian mutu statistik terpadu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi penerimaan hanya menyaring cacat yang sudah terjadi, sedangkan pengendalian proses statistik (SPC) mencegah cacat diproduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan rencana sampling baru berdaya ≥ 0,90 untuk pemasok berisiko tinggi. 2) Pasang pemantauan proses di sumber untuk menekan p mendekati AQL. 3) Evaluasi ulang n setelah 10 lot berturut-turut stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih selamanya menguji 45 unit secara merusak setiap pengiriman, perusahaan mewajibkan pemasok memantau diagram kendali proporsi cacat p dan menurunkan tingkat cacat menjadi 1%. Setelah stabil, inspeksi penerimaan dapat diringankan secara terkendali. Latihan: Susun tiga langkah tindakan pasca-audit untuk lini pengemasan botol berdaya deteksi rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi diagram kendali p/c/X̄-R secara rinci dibahas pada rumpun 06 (Pengendalian Kualitas).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus industri sebelum membahas teknik menaksir daya pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan penambahan ukuran sampel inspeksi sebagai satu-satunya solusi tanpa memperbaiki stabilitas proses produksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Daya Uji dan Analisis Sensitivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan cara menaksir daya yang sah (pra-data berbasis simulasi, MDE/sensitivitas, dan data pilot berbatas ketidakpastian) dari praktik keliru observed power pasca-data.</p>

  <details>
  <summary><h3>A. Empat jenis analisis daya menurut taksonomi Faul dkk. (2007)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima mode analisis daya modern (a priori, sensitivitas, kompromi, kriteria, dan post-hoc) beserta kapan masing-masing sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih mode analisis daya yang tepat sesuai fase penelitian dan informasi apa yang diketahui vs dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A priori: hitung n dari (α, 1−β, d)</li>
    <li>Sensitivitas: hitung efek minimal terdeteksi (MDE) dari (α, 1−β, n)</li>
    <li>Kompromi: hitung (α, β) dari (n, d, q=β/α)</li>
    <li>Kriteria: hitung α dari (n, d, 1−β) untuk tata letak tetap</li>
    <li>Posisi kritis terhadap post-hoc berbasis data sendiri (Hoenig & Heisey, 2001)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat parameter (α, β, n, d) terhubung satu persamaan; mengunci tiga menentukan nilai keempat secara unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi fase studi (sebelum vs sesudah pengumpulan data). 2) Tentukan tiga parameter yang sudah terkunci dan satu yang dicari. 3) Pilih jenis analisis yang sesuai dan catat dalam protokol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peneliti menganalisis arsip nasional dengan n tetap 200 responden/kelompok; karena n tak bisa diubah, ia menjalankan analisis sensitivitas (bukan a priori!) untuk mengetahui efek minimum yang dapat ia deteksi pada α = 0,05 dan daya 0,80. Latihan: Tentukan jenis analisis daya yang tepat untuk pengajuan proposal hibah baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian algoritma optimasi numerik internal perangkat lunak tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengorganisasi kembali seluruh teknik Bab 6, 9, dan 12 dalam satu peta keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan analisis post-hoc sebagai pembenaran ukuran sampel ketika sebenarnya n ditentukan secara asal.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Efek Minimum Terdeteksi (MDE / Sensitivity Analysis)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menghitung efek terkecil yang masih dapat terdeteksi secara andal (daya ≥ 0,80) pada kuota n tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MDE untuk uji satu maupun dua sampel dan menilai apakah MDE tersebut realistis bagi bidang kajian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan rumus ukuran sampel Bab 9 untuk memecahkan d_min</li>
    <li>Rumus dua sampel seimbang: MDE = (z_{1−α/2} + z_{1−β})·√(2/n_per)</li>
    <li>Membandingkan MDE terhadap SESOI dan estimasi literatur</li>
    <li>Keputusan 'stop/lanjut': bila MDE terlalu besar, studi tak mampu menjawab hipotesis</li>
    <li>Rujukan: Lakens (2022); Faul dkk. (2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MDE adalah ukuran efek terkecil yang dapat dideteksi pada taraf nyata α dan daya sasaran 1−β dengan ukuran sampel n tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan n_per yang tersedia, α, dan daya target 0,80. 2) Hitung faktor z_sum = z_α + z_β. 3) Kalikan dengan √(2/n_per) untuk memperoleh MDE dalam satuan d. 4) Kalikan d dengan σ untuk kembali ke satuan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan n_per = 50 per kelompok (dua sisi α = 0,05, daya = 0,80), MDE = (1,9600+0,8416)×√(2/50) = 0,5603 (efek sedang-besar). Jika literatur bidang tersebut lazimnya hanya menghasilkan d = 0,25–0,30, maka kuota 50/lengan jelas tidak peka. Latihan: Hitung MDE untuk n_per = 100 dan n_per = 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan aproksimasi normal Z; pada n_per < 20 gunakan fungsi t non-sentral agar nilai MDE akurat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif sah pengganti observed power yang ditolak pada Bab 12 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa MDE adalah 'batas efek nyata yang mungkin ada di alam', padahal MDE hanya batas kepekaan instrumen uji.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir daya menggunakan simulasi Monte Carlo sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan prinsip simulasi pengulangan sampel untuk menaksir daya pada rancangan uji yang tidak memiliki rumus tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pseudocode simulasi Monte Carlo (M = 10.000 ulangan) guna menghitung daya empiris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan simulasi dibutuhkan: data sangat miring, pencilan, varians tak sama, atau model regresi</li>
    <li>Lima langkah simulasi: tetapkan model H₁ → bangkitkan data → jalankan uji → catat tolak H₀ → hitung proporsi</li>
    <li>Galat baku taksiran daya simulasi: SE_sim = √(π̂(1−π̂)/M)</li>
    <li>Pentingnya menentukan seed acak agar hasil dapat direproduksi</li>
    <li>Rujukan: Faul, Erdfelder, Lang, & Buchner (2007); Lakens (2022) tentang evaluasi daya numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>π̂_MC = (jumlah simulasi yang menolak H₀) / M; pada M = 10.000 dan π ≈ 0,80, galat baku simulasi hanya 0,004 (rentang ±0,008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Spesifikasikan distribusi populasi di bawah H₁ lengkap dengan parameter efek dan varians. 2) Ulangi M = 10.000 kali pengambilan sampel ukuran n dan jalankan uji sasaran pada taraf α. 3) Hitung proporsi p < α. 4) Uji juga pada skenario H₀ untuk memverifikasi α aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengevaluasi daya uji Mann–Whitney pada distribusi eksponensial miring dengan n = 30 per kelompok, tidak tersedia rumus normal sederhana. Dengan M = 10.000 simulasi, misal 7.420 kali diperoleh p < 0,05, maka taksiran daya adalah 0,742 ± 0,009 (SK 95%). Latihan: Tentukan jumlah simulasi M minimal agar SE_sim ≤ 0,002 pada daya sekitar 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan penulisan skrip Python/R penuh; fokusnya pada logika metodologis dan pengendalian galat Monte Carlo.</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi keterbatasan rumus analitis Z/t non-sentral pada Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya M = 100 simulasi sehingga taksiran daya bergoyang sebesar ±0,08 karena derau acak.</p>
  </details>

  <details>
  <summary><h3>D. Menggunakan data pilot untuk input daya secara hati-hati</h3></summary>
  <p><strong>Catatan:</strong> Mengulas manfaat dan risiko pemakaian studi percontohan kecil (pilot) untuk menaksir σ dan menentukan sampel studi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memanfaatkan varians studi pilot dengan faktor kehati-hatian (batas atas SK) tanpa bergantung buta pada titik efeknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilot lebih berguna untuk menaksir kelayakan logistik & rentang σ daripada menaksir d</li>
    <li>Ketidakpastian besar varians sampel kecil (χ² dengan df rendah)</li>
    <li>Prosedur batas atas selang kepercayaan 80% untuk σ pilot (safeguard)</li>
    <li>Mengapa menaksir efek d langsung dari pilot n = 10–15 sangat menyesatkan</li>
    <li>Rujukan: Lakens (2022); ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s_pilot simpangan baku dari studi percontohan; UCL_80(σ) batas atas selang kepercayaan 80% bagi σ populasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s_pilot beserta derajat bebas df. 2) Hitung batas atas konservatif untuk σ menggunakan sebaran χ² (UCL = s·√(df / χ²_{df; 0,20})). 3) Pakai UCL tersebut bersama SESOI (bukan d_pilot) di rumus ukuran sampel studi utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Studi pilot kecil (n = 12, df = 11) menghasilkan s = 10. Karena χ²_{11; 0,20} = 6,99, batas atas konservatif σ adalah 10×√(11/6,99) = 12,55. Merancang studi utama dengan σ = 12,55 alih-alih 10 melindungi studi dari risiko kehabisan daya. Latihan: Mengapa studi pilot tidak disarankan dipakai untuk menentukan apakah hipotesis 'menjanjikan' berdasarkan nilai p?</p>
  <h4>Batas Cakupan</h4>
  <p>Desain adaptif internal pilot dengan re-estimasi ukuran sampel terbutakan dibahas sebagai topik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8 Subbab D (safeguard power) dan mendahului kajian uji obat Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai p dan d mentah dari pilot kecil sebagai bukti bahwa studi besar pasti akan berhasil.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan keluaran rumus manual terhadap perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur verifikasi silang antara perhitungan analitis Z/t non-sentral dengan perangkat lunak standar (G*Power/R/Python).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penyebab perbedaan tipis (1–3 subjek) antara hasil hitungan manual dan keluaran perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan Z manual vs t non-sentral di G*Power pada n kecil</li>
    <li>Perbedaan opsi 'Matched pairs', 'Independent groups', dan 'One sample'</li>
    <li>Pengecekan unit input: apakah program meminta σ, σ², d, atau f?</li>
    <li>Kewajiban mencatat nama, versi, dan seluruh parameter perangkat lunak</li>
    <li>Rujukan: Faul dkk. (2007), G*Power 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Effect size f untuk ANOVA berhubungan dengan Cohen's d dua kelompok lewat f = d / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung estimasi awal memakai rumus manual Z. 2) Masukkan parameter yang persis sama (arah uji, α, daya, efek) ke perangkat lunak. 3) Periksa apakah selisih berada dalam rentang wajar (misal +1 hingga +3 unit akibat t non-sentral). 4) Bila berbeda jauh, audit ulang definisi efek dan jumlah sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dua kelompok independen d = 0,50, α = 0,05 dua sisi, daya = 0,80: rumus manual Z menghasilkan n_per = 63; G*Power (uji t non-sentral) menghasilkan n_per = 64 (selisih +1 subjek per lengan akibat ketidakpastian σ). Jika G*Power menampilkan 34, artinya pengguna salah memilih uji satu sampel! Latihan: Sebutkan parameter mana yang paling mungkin salah bila kalkulator mengeluarkan n_per = 251 untuk kasus di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi parameter input, bukan panduan instalasi aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok metode komputasi sebelum melangkah ke integrasi rancangan penelitian di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin keluaran perangkat lunak secara mentah ke proposal tanpa pernah melakukan pemeriksaan kewajaran manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Daya Uji dalam Perancangan Penelitian</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bahwa menambah ukuran sampel bukan satu-satunya jalan menaikkan daya uji; efisiensi rancangan—seperti desain berpasangan, pemblokan, pengendalian mutu alat, dan justifikasi sumber daya—sering jauh lebih efektif.</p>

  <details>
  <summary><h3>A. Menaikkan daya melalui desain berpasangan (within-subject)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara aljabar mengapa korelasi positif antar-pengukuran subjek yang sama memangkas varians selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan ukuran sampel desain berpasangan dibanding dua kelompok bebas berdasarkan korelasi ρ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians selisih: Var(X−Y) = σ² + σ² − 2ρσ² = 2σ²(1−ρ)</li>
    <li>Konversi ukuran efek: d_z = d / √(2(1−ρ))</li>
    <li>Penghematan dramatis bila ρ = 0,70–0,85 (n menyusut 70%–85%)</li>
    <li>Risiko efek bawaan (carryover) dan kelelahan bila pengukuran diulang</li>
    <li>Rujukan: Cohen (1988); Faul dkk. (2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ρ adalah korelasi Pearson antara pengukuran kondisi 1 dan kondisi 2 pada individu yang sama; d_z ukuran efek pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan σ dan korelasi ρ yang diharapkan antar-pengukuran berpasangan. 2) Hitung d_z = Δ / (σ·√(2(1−ρ))). 3) Substitusi d_z ke rumus ukuran sampel satu sampel Bab 9 Subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Δ = 5, σ = 10 (d = 0,50), dua kelompok bebas butuh total N = 126 (63+63) untuk daya 0,80 dua sisi α = 0,05. Jika memakai desain berpasangan dengan korelasi ρ = 0,75, maka σ_selisih = 10×√(0,50) = 7,07 sehingga d_z = 0,707 dan hanya butuh n = 16 pasangan (16 orang!). Latihan: Hitung jumlah pasangan jika korelasi turun menjadi ρ = 0,30.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis desain silang (crossover) lengkap dengan uji periode dan efek bawaan berada di luar buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif efisiensi utama saat kendala anggaran di Bab 7 Subbab D menghadang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan korelasi ρ = 0,80 secara optimistis tanpa bukti historis sehingga meremehkan jumlah pasangan yang dibutuhkan.</p>
  </details>

  <details>
  <summary><h3>B. Peran reliabilitas instrumen ukur dalam menjaga daya uji</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana kesalahan pengukuran acak (reliabilitas rendah) mengencerkan ukuran efek sejati (atenuasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besarnya penyusutan ukuran efek teramati akibat reliabilitas instrumen ukur di bawah 1,0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan klasik atenuasi: d_teramati = d_sejati · √r_xx</li>
    <li>Mengapa menaikkan reliabilitas dari 0,50 ke 0,90 hampir menggandakan daya</li>
    <li>Sumber galat ukur: alat tak terkalibrasi, kuesioner ambigu, penilai tak terlatih</li>
    <li>Membandingkan biaya kalibrasi instrumen vs biaya merekrut puluhan responden tambahan</li>
    <li>Rujukan: Cohen (1988), Bab 1 dan Bab 12 tentang efek galat pengukuran terhadap daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r_xx ∈ [0, 1] adalah koefisien reliabilitas instrumen ukur (rasio varians skor sejati terhadap varians skor teramati).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir reliabilitas instrumen r_xx. 2) Hitung ukuran efek efektif d_eff = d_sejati·√r_xx. 3) Masukkan d_eff ke rumus n dan bandingkan biaya perbaikan instrumen terhadap biaya tambahan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika efek sejati d = 0,50 diukur memakai kuesioner bereliabilitas rendah r_xx = 0,49, maka efek teramati menyusut menjadi d_eff = 0,50×0,70 = 0,35. Kebutuhan sampel melonjak dari 63/lengan menjadi 129/lengan (+105%!) hanya akibat kebisingan instrumen. Latihan: Hitung lonjakan n jika reliabilitas diperbaiki dari 0,49 menjadi 0,81.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori respons butir (IRT) dan analisis faktor konfirmatori penuh berada di domain Psikometri (Bidang 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas data pengukuran dengan pengaruh σ pada Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan studi bersampel besar dengan alat ukur yang bising tanpa mengecek reliabilitas terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Reduksi varians residual dengan pemblokan dan kovariat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bagaimana mengelompokkan unit serupa atau mengontrol skor awal (baseline) menaikkan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan manfaat penambahan satu variabel kovariat awal (korelasi R) terhadap pengurangan n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep pemblokan (blocking) berdasarkan faktor perancu utama (usia, lokasi, shift mesin)</li>
    <li>Prinsip ANCOVA: mengontrol skor praperlakuan memotong varians sisa menjadi σ²(1−R²)</li>
    <li>Faktor reduksi ukuran sampel kira-kira (1 − R²)</li>
    <li>Peringatan biaya derajat bebas bila menambahkan terlalu banyak kovariat tak relevan</li>
    <li>Rujukan: ICH E9 (1998), penyesuaian kovariat praperlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R² proporsi varians titik akhir yang dijelaskan oleh kovariat baseline praperlakuan; n_ancova ≈ n_tanpa × (1 − R²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi variabel baseline yang diprediksi berkorelasi kuat dengan hasil akhir (|r| ≥ 0,50). 2) Taksir R² = r². 3) Kalikan kebutuhan n tanpa kovariat dengan (1 − R²) untuk estimasi awal penghematan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tekanan darah awal berkorelasi r = 0,60 dengan tekanan darah akhir (R² = 0,36), maka penyesuaian ANCOVA mengurangi ukuran sampel kira-kira 36% (dari 100/lengan menjadi ~64/lengan) sambil menjaga daya uji tetap 0,80. Latihan: Hitung penghematan sampel bila korelasi kovariat hanya r = 0,20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemaparan teknis model linear dan ANOVA/ANCOVA berada di luar cakupan inti buku ini (dirujuk ke rumpun 05 dan 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menambah strategi efisiensi perancangan di samping desain berpasangan (Subbab 17.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kovariat setelah melihat data atau memasukkan variabel yang justru dipengaruhi oleh perlakuan (post-treatment bias).</p>
  </details>

  <details>
  <summary><h3>D. Justifikasi ukuran sampel alternatif (Lakens, 2022)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum enam jalur resmi membenarkan ukuran sampel dalam riset modern di luar sekadar daya uji 0,80.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih strategi justifikasi n yang paling jujur dan sesuai situasi penelitian nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur hampir seluruh populasi (sensus)</li>
    <li>Justifikasi berbasis batasan sumber daya yang transparan</li>
    <li>Justifikasi berbasis daya uji a priori (fokus utama buku ini)</li>
    <li>Justifikasi berbasis presisi/lebar selang kepercayaan (AIPE)</li>
    <li>Justifikasi berbasis heuristik atau ketiadaan justifikasi yang jujur pada eksploratori</li>
    <li>Rujukan: Lakens (2022), Collabra: Psychology 8(1):33267</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>AIPE (Accuracy in Parameter Estimation) menetapkan n sedemikian sehingga setengah lebar selang kepercayaan w = z_{1−α/2}·SE ≤ w_target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan apakah tujuan utama menguji hipotesis atau menaksir parameter seakurat mungkin. 2) Bila memilih AIPE, hitung n = ⌈(z_{1−α/2}·σ / w_target)²⌉. 3) Bila dibatasi sumber daya, hitung MDE yang tercapai pada n maksimal tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menaksir rata-rata kadar vitamin (σ = 10 unit) dengan margin galat SK 95% maksimal ±2 unit (AIPE), dibutuhkan n = (1,96×10/2)² = 96,04 → 97 subjek. Ini fokus pada ketepatan estimasi, bukan menguji beda terhadap nol. Latihan: Bandingkan n untuk tujuan presisi ±2 unit vs daya 0,80 mendeteksi Δ = 5 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat analisis nilai informasi Bayes penuh (Value of Information).</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan analisis daya buku ini dalam peta metodologi penelitian modern secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarang-ngarang nilai efek d yang besar secara tidak realistis hanya demi membuat analisis daya 'cocok' dengan anggaran yang kecil.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pertimbangan etis ukuran sampel pada riset manusia/hewan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip bahwa baik ukuran sampel terlalu kecil maupun terlalu besar keduanya memiliki masalah etis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasionalitas etis jumlah subjek sebelum pengajuan ke komite etik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Subjek terbuang bila studi terlalu kecil (daya rendah gagal memberi kesimpulan berguna)</li>
    <li>Paparan risiko berlebihan bila studi terlalu besar melampaui kebutuhan</li>
    <li>Kewajiban kajian pustaka menyeluruh sebelum menentukan n</li>
    <li>Peran pemantauan keamanan data (DSMB) pada uji berisiko tinggi</li>
    <li>Rujukan: Button dkk. (2013); ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan etis menuntut n cukup besar agar peluang menjawab pertanyaan ilmiah bermakna tinggi, namun tidak lebih besar dari yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi dasar perhitungan n dalam dokumen protokol. 2) Tunjukkan bahwa daya ≥ 0,80–0,90 untuk efek penting secara klinis. 3) Tetapkan mekanisme penghentian awal terencana bila efek sangat jelas atau bahaya muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melibatkan 30 pasien dalam uji terapi berisiko ketika daya deteksinya hanya 25% menempatkan peserta pada bahaya tanpa peluang nyata memajukan ilmu. Sebaliknya, merekrut 5.000 pasien untuk efek yang sudah sangat jelas terbukti pada 400 pasien menunda akses pengobatan yang lebih baik bagi pasien kontrol. Latihan: Tulis satu paragraf argumen etis mengapa analisis daya wajib ada di proposal etik.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek regulasi hukum komite etik dan standar GCP penuh bukan cakupan buku statistika ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks etis bagi kajian kasus besar rencana uji obat di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan analisis daya hanya sebagai formalitas administratif demi meloloskan proposal hibah atau etik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Menyeluruh: Rencana Uji Obat Konfirmatori</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh konsep Buku 15 ke dalam satu kajian kasus ujung-ke-ujung perencanaan uji klinis Fase III obat penurun tekanan darah berdasarkan prinsip pedoman internasional ICH E9 (1998) dan adendum estimand ICH E9(R1) (2019).</p>

  <details>
  <summary><h3>A. Merumuskan tujuan, titik akhir primer, dan batas α–β</h3></summary>
  <p><strong>Catatan:</strong> Mengunci desain protokol konfirmatori: hipotesis dua sisi, efek relevan klinis (Δ), dan taraf α–β sesuai regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan sasaran klinis obat menjadi spesifikasi statistik lengkap beserta alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik akhir primer tunggal: perubahan tekanan darah sistolik (mmHg) pada minggu ke-12</li>
    <li>H₀: μ_obat − μ_plasebo = 0 lawan H₁: μ_obat − μ_plasebo ≠ 0 (dua sisi)</li>
    <li>Penetapan efek relevan klinis minimal Δ = 5 mmHg dan taksiran σ = 12 mmHg (d = 0,4167)</li>
    <li>Pilihan α = 0,05 dua sisi dan target daya tinggi 1−β = 0,90 (β = 0,10)</li>
    <li>Rujukan: ICH E9 (1998), bagian 2.2.2 & 3.5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ = 5 mmHg (selisih penurunan bermakna klinis); σ = 12 mmHg (simpangan baku gabungan); d = Δ/σ = 5/12 = 0,4167.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci satu titik akhir primer untuk mencegah inflasi FWER. 2) Tetapkan Δ berbasis bukti manfaat kardiovaskular. 3) Tetapkan α = 0,05 dua sisi dan daya konfirmatori 0,90. 4) Dokumentasikan di SAP sebelum randomisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Obat antihipertensi baru diuji melawan plasebo. Dengan d = 5/12 ≈ 0,4167, α = 0,05 dua sisi (z = 1,9600), dan daya 0,90 (z = 1,2816), jumlah subjek bersih yang dibutuhkan adalah n_eval = 2×((1,9600+1,2816)/(5/12))² = 121,05 → 122 pasien per lengan (total 244 pasien bersih). Latihan: Hitung pengurangan n_eval jika regulator mengizinkan daya 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh bersifat edukatif matematis dan bukan nasihat medis, resep klinis, ataupun pengganti konsultasi biostatistikawan resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh langkah Bab 1–9 ke dalam satu proyek konfirmatori nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan lima titik akhir primer sekaligus tanpa penyesuaian alokasi α sehingga FWER membengkak jauh di atas 0,05.</p>
  </details>

  <details>
  <summary><h3>B. Penyesuaian dropout, alokasi, dan rencana rekrutmen akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi n analisis bersih menjadi target rekrutmen lapangan yang memperhitungkan kehilangan tindak lanjut dan batas waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung target pasien yang harus disaring serta direkrut secara realistis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat dropout historis uji 12 minggu sebesar d_drop = 15%</li>
    <li>Perhitungan target randomisasi awal per lengan</li>
    <li>Bandingkan alokasi seimbang 1:1 vs alokasi 2:1 bila pertimbangan etis plasebo muncul</li>
    <li>Konversi jumlah pasien direkrut ke perkiraan jumlah rumah sakit peserta</li>
    <li>Rujukan: Chow dkk. (2018); ICH E9(R1) (2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_rec = ⌈n_eval / (1 − d_drop)⌉; rasio skrining s adalah persentase calon peserta yang memenuhi kriteria inklusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inflasi n_eval = 122 dengan 1/(1−0,15). 2) Bulatkan ke atas per lengan. 3) Tambahkan cadangan skrining awal bila 30% calon pasien gugur saat seleksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Dengan dropout 15%, setiap lengan membutuhkan n_rec = ⌈122 / 0,85⌉ = 144 pasien (total randomisasi 288 pasien). Bila hanya 70% pendaftar lolos skrining, maka sekitar ⌈288/0,70⌉ = 412 pasien harus disaring awal. Pada 10 klinik dengan rata-rata 4 pasien/bulan, perekrutan memakan waktu ~11 bulan. Latihan: Hitung ulang n_rec total bila digunakan alokasi 2:1 (obat:plasebo) dan dropout 15%.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi penanganan kejadian interkuren (misal pasien memakai obat penyelamat) merujuk kerangka estimand ICH E9(R1), bukan dihitung penuh di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 Subbab D–E secara terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan target randomisasi tepat 244 pasien tanpa memperhitungkan dropout sehingga uji berakhir dengan daya nyata di bawah 0,85.</p>
  </details>

  <details>
  <summary><h3>C. Analisis sensitivitas asumsi σ dan strategi kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel skenario terburuk jika varians tekanan darah populasi ternyata lebih tinggi dari 12 mmHg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan dampak penyimpangan σ (10, 12, 14, 15 mmHg) terhadap daya aktual dan merencanakan mitigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi daya pada n_eval = 122 tetap ketika σ berubah</li>
    <li>Batas aman minimum daya agar uji tidak gugur</li>
    <li>Opsi penyesuaian kovariat baseline (ANCOVA) untuk menyerap varians</li>
    <li>Pemantauan blinded sample size review di tengah jalan (tanpa membocorkan efek)</li>
    <li>Rujukan: ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks sensitivitas menguji π(Δ, σ | n_eval = 122) terhadap skenario dasar dan skenario pesimis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan n_eval = 122 tetap. 2) Hitung ulang daya untuk σ ∈ {10, 12, 14, 15} mmHg pada Δ = 5 mmHg. 3) Identifikasi ambang σ tempat daya turun di bawah 0,80.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Pada n_eval = 122/lengan, Δ = 5 mmHg, α = 0,05 dua sisi: saat σ = 10 daya = 0,973; saat σ = 12 daya = 0,902; saat σ = 14 daya = 0,795; saat σ = 15 daya = 0,736. Jadi meskipun varians naik +17% (ke 14 mmHg), daya masih mendekati 80%. Latihan: Tentukan nilai σ maksimal yang masih menjaga daya ≥ 0,75.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji adaptif unblinded penuh berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kebiasaan analisis sensitivitas Bab 8 Subbab E dan Bab 14 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyerahkan satu angka daya 0,90 tanpa menyajikan rentang ketidakpastian bila asumsi σ meleset.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun rencana pengendalian pengujian ganda titik akhir sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembengkakan positif palsu (FWER) ketika uji juga melaporkan dua titik akhir sekunder penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan strategi pengujian hierarkis (fixed-sequence) agar tidak mengorbankan daya titik akhir primer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa koreksi Bonferroni pada primer+sekunder menyia-nyiakan daya</li>
    <li>Strategi fixed-sequence gatekeeping: uji primer pada α = 0,05 penuh, baru lanjut bila signifikan</li>
    <li>Urutan prioritas: (1) Sistolik → (2) Diastolik → (3) Persentase kontrol target</li>
    <li>Konsekuensi daya sekunder bila titik akhir pertama gagal</li>
    <li>Rujukan: ICH E9 (1998)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fixed-sequence testing menguji H₁, H₂, ..., H_m berurutan pada taraf α penuh dan berhenti segera pada penolakan pertama yang gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan hipotesis berdasarkan kepentingan klinis sebelum data dibuka. 2) Uji H₁ (primer) pada α = 0,05. 3) Jika H₁ ditolak, teruskan α = 0,05 penuh ke H₂; jika tidak ditolak, hentikan klaim konfirmatori seluruh hipotesis di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Titik akhir primer (sistolik) tetap memakai α = 0,05 penuh sehingga n_eval tetap 122/lengan (tidak membengkak +40% seperti Bonferroni!). Jika sistolik signifikan (p = 0,012), barulah tekanan darah diastolik diuji konfirmatori pada α = 0,05. Latihan: Jelaskan apa status hasil diastolik bila sistolik menghasilkan p = 0,08 namun diastolik p = 0,004.</p>
  <h4>Batas Cakupan</h4>
  <p>Alokasi α grafis bercabang atau pengujian ko-primer ganda berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2 Subbab B dan Bab 12 Subbab D secara praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengujian hierarkis membolehkan klaim konfirmatori pada titik akhir sekunder walaupun titik akhir primer gagal.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi akhir hasil uji: membaca daya, SK, dan tindak lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis cara menafsirkan skenario hasil akhir (signifikan tapi kecil, tak signifikan tapi SK lebar, atau tepat sasaran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis paragraf kesimpulan ilmiah dan rekomendasi regulasi yang bebas dari kesalahan observed power.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: Δ_obs = 5,5 mmHg (SK 95% [2,5; 8,5], p < 0,001) — bukti kuat dan bermakna</li>
    <li>Skenario 2: Δ_obs = 1,2 mmHg (SK 95% [−1,8; 4,2], p = 0,43) — menyingkirkan efek ≥ 5 mmHg</li>
    <li>Skenario 3: Δ_obs = 3,5 mmHg (SK 95% [−0,1; 7,1], p = 0,056) — belum pasti, perlu kehati-hatian</li>
    <li>Mengapa ketiga skenario dibaca lewat SK 95% dan bukan daya post-hoc</li>
    <li>Rujukan: Wasserstein & Lazar (2016); Hoenig & Heisey (2001)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpretasi pasca-data mengutamakan estimasi titik, batas SK 95%, serta posisi kedua batas terhadap nilai 0 dan Δ_min = 5 mmHg.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Laporkan selisih estimasi dan SK 95%. 2) Evaluasi apakah 0 berada di luar SK (signifikansi statistik). 3) Evaluasi posisi Δ_min = 5 mmHg terhadap SK (relevansi klinis). 4) Rumuskan rekomendasi lanjut tanpa menghitung observed power.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Pada Skenario 2 (SK 95% [−1,8; 4,2] mmHg), batas atas 4,2 berada di bawah target klinis Δ_min = 5 mmHg — artinya meski gagal menolak H₀, uji berhasil menyingkirkan manfaat sebesar 5 mmHg atau lebih secara tegas! Ini jauh lebih informatif daripada menghitung daya post-hoc. Latihan: Tulis simpulan objektif dua kalimat untuk Skenario 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan batas penutup Buku 15; pendalaman filosofi nilai p dan pelaporan lengkap ada di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan seluruh alur berpikir dari Bab 1 hingga Bab 17 sebagai jembatan menuju Buku 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan p = 0,056 pada Skenario 3 untuk langsung menyebut 'obat gagal total tanpa efek' tanpa memeriksa bahwa manfaat 7,1 mmHg masih masuk SK.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan audit protokol daya pra-pengumpulan data</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar periksa akhir untuk memverifikasi seluruh komponen teknis protokol uji obat sebelum randomisasi dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengaudit kelengkapan satu dokumen perencanaan daya dan menyetujui kesiapan protokol konfirmatori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian hipotesis primer, arah uji, dan batas α–β</li>
    <li>Verifikasi jejak perhitungan n_eval, rasio alokasi, dan dropout</li>
    <li>Keberadaan analisis sensitivitas σ dan strategi titik akhir sekunder</li>
    <li>Pencatatan versi perangkat lunak, seed simulasi (jika ada), dan tanggal stempel SAP</li>
    <li>Rujukan: ICH E9 (1998) & ICH E9(R1) (2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kesiapan pra-data memastikan seluruh parameter uji terkunci secara tertulis dan dapat direproduksi pihak independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan kembali angka n_eval dan n_rec memakai perangkat lunak independen (R/Python/G*Power). 2) Pastikan tidak ada ambiguitas definisi titik akhir primer atau aturan henti. 3) Simpan dokumen SAP bertanda tangan sebelum data pertama masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: Pada uji antihipertensi Bab 18, daftar audit memastikan lima butir terisi lengkap: (1) satu titik akhir primer sistolik mmHg, (2) α = 0,05 dua sisi dan daya 0,90 untuk Δ = 5 mmHg (σ = 12 mmHg), (3) n_eval = 122/lengan dan n_rec = 144/lengan (dropout 15%), (4) matriks sensitivitas σ = 10–15 mmHg, serta (5) fixed-sequence gatekeeping untuk diastolik. Latihan: Gunakan lima butir ini untuk mengaudit satu protokol riset bidang Anda sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa ini bersifat teknis statistik dan tidak menggantikan verifikasi etik, farmakovigilans, maupun hukum regulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional seluruh 18 bab Blueprint Buku 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah asumsi efek atau target daya di tengah jalan setelah hasil awal tidak menggembirakan tanpa prosedur adaptif terbutakan resmi.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Button, K. S., Ioannidis, J. P. A., Mokrysz, C., Nosek, B. A., Flint, J., Robinson, E. S. J., &amp; Munafò, M. R. (2013). Power failure: Why small sample size undermines the reliability of neuroscience. <em>Nature Reviews Neuroscience</em>, 14(5), 365–376. DOI: 10.1038/nrn3475.</li>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (ed. ke-2). Duxbury Press.</li>
  <li>Chow, S.-C., Shao, J., Wang, H., &amp; Lokhnygina, Y. (2018). <em>Sample Size Calculations in Clinical Research</em> (ed. ke-3). Chapman &amp; Hall/CRC.</li>
  <li>Cohen, J. (1988). <em>Statistical Power Analysis for the Behavioral Sciences</em> (ed. ke-2). Lawrence Erlbaum Associates.</li>
  <li>Cohen, J. (1992). A power primer. <em>Psychological Bulletin</em>, 112(1), 155–159.</li>
  <li>Faul, F., Erdfelder, E., Lang, A.-G., &amp; Buchner, A. (2007). G*Power 3: A flexible statistical power analysis program for the social, behavioral, and biomedical sciences. <em>Behavior Research Methods</em>, 39(2), 175–191. DOI: 10.3758/BF03193146.</li>
  <li>Hoenig, J. M., &amp; Heisey, D. M. (2001). The abuse of power: The pervasive fallacy of power calculations for data analysis. <em>The American Statistician</em>, 55(1), 19–24. DOI: 10.1198/000313001300339897.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (ed. ke-8). Pearson.</li>
  <li>ICH Harmonised Tripartite Guideline (1998; dimuat ulang Lewis, 1999). <em>Statistical Principles for Clinical Trials (ICH E9)</em>. <em>Statistics in Medicine</em>, 18, 1905–1942.</li>
  <li>ICH (2019). <em>Addendum on Estimands and Sensitivity Analysis in Clinical Trials to the Guideline on Statistical Principles for Clinical Trials (ICH E9(R1))</em>. International Council for Harmonisation.</li>
  <li>Lakens, D. (2022). Sample size justification. <em>Collabra: Psychology</em>, 8(1), 33267. DOI: 10.1525/collabra.33267.</li>
  <li>Montgomery, D. C. (2020). <em>Introduction to Statistical Quality Control</em> (ed. ke-8). Wiley.</li>
  <li>Neyman, J., &amp; Pearson, E. S. (1933). On the problem of the most efficient tests of statistical hypotheses. <em>Philosophical Transactions of the Royal Society of London. Series A</em>, 231, 289–337.</li>
  <li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. <em>The American Statistician</em>, 70(2), 129–133. DOI: 10.1080/00031305.2016.1154108.</li>
</ul>
