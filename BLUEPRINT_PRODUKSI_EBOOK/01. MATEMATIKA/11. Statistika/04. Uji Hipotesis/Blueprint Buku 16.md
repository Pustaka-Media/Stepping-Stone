<h1>Uji Hipotesis untuk Rata-rata dan Varians</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> uji Z, t Student (satu sampel, dua sampel pooled, Welch-Satterthwaite, dan berpasangan), khi-kuadrat varians satu sampel, serta uji F dan Brown-Forsythe untuk perbandingan dua varians — mencakup uji satu sisi dan dua sisi, nilai-p eksak, selang kepercayaan, ukuran efek terstandardisasi, diagnostik asumsi, dan kajian kasus terverifikasi. Konsep umum uji hipotesis menjadi milik Buku 14, kesalahan Tipe I/II serta daya uji menjadi milik Buku 15, asal sebaran sampling menjadi milik Buku 09, uji proporsi menjadi milik Buku 17, dan perbandingan tiga kelompok atau lebih (ANOVA) berada pada rumpun perancangan eksperimen.</p>

<details>
<summary><h2>Bab 1: Gagasan Uji Rata-rata dan Varians</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini meletakkan fondasi konseptual pengujian parameter lokasi (μ) dan dispersi (σ²) dari data sampel. Pembahasan menghubungkan galat baku, hipotesis nol versus alternatif, serta peran asumsi distribusi sebelum masuk ke statistik uji spesifik.</p>

  <details>
  <summary><h3>A. Merumuskan klaim rata-rata dan varians sebagai hipotesis parametrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan klaim rata-rata dan varians sebagai hipotesis parametrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pertanyaan riset atau klaim spesifikasi teknis mengenai rerata μ maupun varians σ² menjadi pasangan hipotesis H₀ dan H₁ satu sisi atau dua sisi yang tepat secara logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan klaim kesetaraan (H₀: μ = μ₀ atau σ² = σ₀²) dan klaim ketidaksamaan atau arah</li>
    <li>Penentuan arah uji dua sisi (μ ≠ μ₀), sisi kiri (μ &lt; μ₀), dan sisi kanan (μ &gt; μ₀) sebelum melihat data</li>
    <li>Peran parameter gangguan (nuisance parameter) seperti σ saat menguji μ</li>
    <li>Pencatatan klaim operasional lengkap dengan satuan ukur fisik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ menyatakan rerata populasi, μ₀ nilai acuan hipotesis nol, σ² varians populasi, σ₀² varians acuan. H₀ adalah pernyataan status quo yang memuat tanda sama dengan (=, ≤, atau ≥); H₁ adalah komplemen yang dicari bukti dukungannya. Notasi dua sisi ditulis H₁: μ ≠ μ₀, sedangkan satu sisi ditulis H₁: μ &lt; μ₀ atau H₁: μ &gt; μ₀ (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kuantitas ukur utama beserta satuannya (mis. mL, jam, mm). 2. Tetapkan apakah yang diuji adalah pusat sebaran (μ) atau keragaman (σ²). 3. Rumuskan H₁ sesuai pertanyaan sebelum pengamatan data agar tidak bias pasca-data. 4. Tulis H₀ sebagai pasangan komplemen yang mencakup nilai batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim pabrik bahwa diameter poros memiliki rerata 25,00 mm ditulis H₀: μ = 25,00 mm vs H₁: μ ≠ 25,00 mm jika deviasi ke dua arah merugikan. Latihan: rumuskan H₀ dan H₁ bagi klaim bahwa simpangan baku kadar zat aktif obat tidak melebihi 0,5 mg/tablet.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup penerjemahan klaim parametrik untuk μ dan σ²; teori umum uji hipotesis, logika nilai-p umum, dan falsifikasi menjadi cakupan Buku 14, sedangkan proporsi p menjadi cakupan Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pasangan hipotesis yang dipakai di Bab 2 sampai Bab 8. Berangkat dari kerangka umum H₀/H₁ pada Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan uji satu sisi setelah melihat bahwa x̄ &lt; μ₀ pada sampel, sehingga menggandakan peluang kesalahan tipe I efektif dari α menjadi 2α.</p>

  </details>

  <details>
  <summary><h3>B. Menakar jarak antara statistik sampel dan nilai acuan melalui galat baku</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menakar jarak antara statistik sampel dan nilai acuan melalui galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selisih mentah (x̄ − μ₀) tidak cukup untuk menolak H₀ tanpa pembakuan terhadap galat baku (SE) yang memperhitungkan σ atau s dan ukuran sampel n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi selisih teramati terhadap fluktuasi acak sampel</li>
    <li>Pengaruh ukuran sampel n terhadap penyusutan SE sebesar faktor 1/√n</li>
    <li>Perbedaan simpangan baku populasi (σ), simpangan baku sampel (s), dan galat baku rerata (SE)</li>
    <li>Intuisi rasio sinyal terhadap derau (signal-to-noise ratio) pada statistik uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x̄ = (1/n)∑xᵢ adalah rerata sampel; σ_x̄ = σ/√n adalah galat baku teoritis bila σ diketahui; SE(x̄) = s/√n adalah galat baku terduga bila σ tak diketahui. Statistik uji baku memiliki bentuk umum (penduga − nilai acuan) / galat baku — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih sinyal Δ = x̄ − μ₀. 2. Hitung derau sampel σ/√n atau s/√n. 3. Bentuk rasio T = Δ/SE. 4. Bandingkan besaran |T| terhadap distribusi acuan di bawah H₀ untuk menilai kejarangan nilai tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua lini pengisian sama-sama menghasilkan x̄ = 498,2 mL terhadap μ₀ = 500 mL (selisih −1,8 mL). Jika σ = 4 mL dan n = 4, maka SE = 2,0 mL sehingga Z = −0,90; tetapi jika n = 36, SE = 0,667 mL sehingga Z = −2,70. Latihan: hitung n minimum agar selisih 1,0 mL dengan σ = 4 mL menghasilkan Z = −2,50.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas rasio sinyal-derau untuk parameter rerata saja; pembuktian Teorema Limit Pusat dan asal distribusi sampling dibahas tuntas di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju uji Z (Bab 2) dan uji t (Bab 3). Mengandaikan pembaca telah memahami simpangan baku sampel dari statistika deskriptif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan simpangan baku sampel s dengan galat baku s/√n, terutama saat menginterpretasikan grafik batang kesalahan atau klaim presisi.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali peran sebaran acuan Normal, t Student, khi-kuadrat, dan F</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali peran sebaran acuan Normal, t Student, khi-kuadrat, dan F.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan setiap jenis uji rerata atau varians ke keluarga sebaran acuan yang tepat beserta jumlah derajat kebebasan ν yang menyertainya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta empat sebaran klasik: N(0,1), t_ν, χ²_ν, dan F_{ν₁,ν₂}</li>
    <li>Kapan ekor lebih tebal pada t_ν dibutuhkan dibandingkan N(0,1) (Student, 1908)</li>
    <li>Sifat ketidaksimetrisan distribusi χ²_ν dan F_{ν₁,ν₂} yang terbatas pada domain non-negatif</li>
    <li>Konvergensi t_ν → N(0,1) ketika ν membesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z ~ N(0,1) simetris berpusat di 0; t_ν ~ Student-t dengan derajat kebebasan ν = n−1 (satu sampel) memiliki varians ν/(ν−2) untuk ν &gt; 2; χ²_ν = ∑Zᵢ² memiliki E = ν dan Var = 2ν; F_{ν₁,ν₂} = (χ²_{ν₁}/ν₁)/(χ²_{ν₂}/ν₂) bernilai ≥ 0 — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan parameter target (μ, μ₁−μ₂, σ², atau σ₁²/σ₂²). 2. Periksa apakah σ diketahui atau diduga oleh s. 3. Hitung derajat kebebasan yang sesuai. 4. Tetapkan sebaran acuan dan daerah kritis dua sisi atau satu sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5 (ν = 4), nilai kritis dua sisi α = 0,05 untuk t₄ adalah ±2,776, jauh lebih lebar daripada ±1,960 milik N(0,1). Pada n = 100 (ν = 99), nilai kritis t₉₉ turun ke ±1,984. Latihan: sebutkan sebaran acuan dan derajat kebebasan untuk menguji rasio dua varians dari n₁ = 9 dan n₂ = 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi kepekatan probabilitas (PDF) masing-masing distribusi; derivasi analitik tersebut menjadi wewenang Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung sebagai tabel navigasi awal sebelum memasuki Bab 2 hingga Bab 8 serta diringkas ulang dalam matriks keputusan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kritis simetris ±z_{α/2} untuk uji varians χ² atau F yang sebenarnya tidak simetris dan selalu positif.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan nilai-p dan selang kepercayaan secara berdampingan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan nilai-p dan selang kepercayaan secara berdampingan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melaporkan keputusan uji hipotesis bersama nilai-p eksak dan selang kepercayaan (1−α), sesuai prinsip pernyataan ASA 2016 agar tidak terjebak dikotomi signifikan/tidak signifikan semata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam prinsip ASA terkait nilai-p sebagai ukuran ketidakcocokan data terhadap model H₀ (Wasserstein &amp; Lazar, 2016)</li>
    <li>Kesetaraan matematis (dualitas) antara uji dua sisi taraf α dan selang kepercayaan (1−α)</li>
    <li>Bahaya memperlakukan p &lt; 0,05 sebagai bukti mutlak kebenaran H₁</li>
    <li>Pelaporan ukuran efek praktis di samping signifikansi statistik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p = P(T lebih ekstrem dari t_hitung | H₀ dan asumsi model benar). Selang kepercayaan (1−α) memuat semua nilai parameter μ₀ yang gagal ditolak pada uji dua sisi taraf α — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung statistik uji dan nilai-p eksak (hindari menulis sekadar p &lt; 0,05). 2. Hitung selang kepercayaan (1−α) untuk parameter target. 3. Evaluasi lebar selang dan apakah batas praktis penting tercakup di dalamnya. 4. Nyatakan simpulan kontekstual dengan menyebut asumsi utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah uji penurunan kadar kolesterol memberi rerata turun 1,2 mg/dL, 95% CI [0,3; 2,1] mg/dL, p = 0,009. Secara statistik bermakna, tetapi secara klinis 1,2 mg/dL terlalu kecil untuk bermakna praktis. Latihan: jelaskan arti kalimat 'gagal menolak H₀ pada α = 0,05 dengan p = 0,08'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang definisi kesalahan Tipe I, Tipe II, dan daya uji secara mendalam karena telah dikupas khusus di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pelaporan hasil di seluruh bab uji (Bab 2–8) serta kajian kasus (Bab 15 dan Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan nilai-p = 0,03 sebagai 'peluang H₀ benar sebesar 3%' atau menyatakan 'H₀ terbukti benar' ketika p &gt; 0,05.</p>

  </details>

  <details>
  <summary><h3>E. Merencanakan pemeriksaan asumsi independensi dan normalitas awal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah merencanakan pemeriksaan asumsi independensi dan normalitas awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol diagnostik awal untuk mengecek independensi observasi, pencilan ekstrem, dan normalitas data sebelum menjalankan uji parametrik rerata atau varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa asumsi independensi lebih fatal bila dilanggar dibandingkan normalitas</li>
    <li>Pemeriksaan visual melalui plot Q-Q normal, histogram, dan diagram kotak (boxplot)</li>
    <li>Uji formal normalitas Shapiro-Wilk untuk sampel kecil hingga sedang (Shapiro &amp; Wilk, 1965)</li>
    <li>Dampak sampel besar versus ekor tebal terhadap ketegaran uji rerata dan kerapuhan uji varians (Box, 1953)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik Shapiro-Wilk: W = (∑ aᵢ x_{(i)})² / ∑(xᵢ − x̄)², di mana x_{(i)} adalah statistik urutan ke-i dan aᵢ konstanta terboboti dari vektor nilai harapan serta matriks kovarians statistik urutan normal standar — rujukan utama: (Shapiro &amp; Wilk, 1965).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau desain pengumpulan data untuk memastikan pengamatan saling bebas (bukan deret waktu berautokorelasi atau pasangan). 2. Gambar plot Q-Q normal dan boxplot guna mendeteksi kemencengan dan pencilan. 3. Jalankan uji Shapiro-Wilk bila perlu, sembari menimbang ukuran sampel. 4. Tentukan apakah uji parametrik layak atau perlu transformasi/alternatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu respons server (n = 18) memiliki tiga nilai ekstrem di ekor kanan dan nilai Shapiro-Wilk W = 0,84 (p = 0,006). Pemeriksaan log menemukan lonjakan latensi akibat pencadangan otomatis. Latihan: identifikasi tiga sumber pelanggaran independensi dalam survei kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji nonparametrik peringkat (Wilcoxon/Mann-Whitney) secara rinci; uji nonparametrik ditempatkan pada rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan diagnostik untuk Bab 5 (kesamaan varians) dan Bab 7–8 (kerentanan uji varians terhadap non-normalitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan uji Shapiro-Wilk sebagai satu-satunya sakelar otomatis tanpa melihat ukuran sampel atau bentuk plot Q-Q.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun daftar periksa spesifikasi desain sebelum analisis data</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun daftar periksa spesifikasi desain sebelum analisis data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun lembar pra-rencana pengujian parametrik yang menetapkan unit analisis, jumlah kelompok, status pengetahuan σ, arah uji, dan ambang α.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi unit observasi independen versus pengukuran berulang</li>
    <li>Klasifikasi desain satu sampel, dua sampel bebas, dan dua sampel berpasangan</li>
    <li>Pemilihan ambang α kontekstual berdasarkan konsekuensi praktis keputusan</li>
    <li>Pencatatan kriteria penanganan pencilan dan data hilang sebelum pengujian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci desain: tipe rancangan ∈ {1-sampel, 2-bebas, berpasangan}; status varians σ ∈ {diketahui, tak diketahui tetapi setara, tak diketahui dan tidak setara}; arah H₁ ∈ {≠, &lt;, &gt;}; taraf nyata α — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang unit analisis terkecil. 2. Hitung ukuran sampel aktual (dan jumlah data hilang). 3. Catat apakah dua kelompok berbagi subjek atau berpasangan alami. 4. Tetapkan statistik uji rencana utama (mis. Welch t alih-alih Student t untuk dua kelompok bebas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim mutu membandingkan daya tahan baterai dari dua pemasok (masing-masing 20 sel diambil terpisah). Rancangannya adalah dua sampel bebas, σ tak diketahui, uji dua sisi pada α = 0,05. Latihan: tentukan desain bila 20 sel yang sama diuji sebelum dan sesudah penyimpanan panas 30 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan ukuran sampel dari daya uji 1−β secara matematis; bahasan daya uji dimiliki Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kerangka konseptual Bab 1 dan mengantarkan pembaca langsung ke uji Z satu sampel pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih uji dua sampel bebas untuk data berpasangan, atau membuang nilai ekstrem tanpa dasar ilmiah yang terdokumentasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Uji Z Satu Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pengujian rerata satu populasi ketika simpangan baku populasi σ diketahui atau dapat diasumsikan akurat dari standar proses jangka panjang. Fokus meliputi perumusan statistik Z, daerah kritis, nilai-p, selang kepercayaan, serta keterbatasan penerapan praktisnya.</p>

  <details>
  <summary><h3>A. Syarat berlakunya uji Z dan situasi realistis diketahuinya σ</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah syarat berlakunya uji Z dan situasi realistis diketahuinya σ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan situasi rekayasa atau pengukuran laboratorium di mana σ benar-benar diketahui dari standar kalibrasi dibandingkan situasi riset biasa di mana σ wajib diduga oleh s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi dasar: sampel acak sederhana, independensi, normalitas atau n ≥ 30 melalui Teorema Limit Pusat</li>
    <li>Contoh kasus realistis: instrumen terkalibrasi, standar produksi panjang, dan pengujian historis stabil</li>
    <li>Konsekuensi mengganti σ dengan s ketika n kecil (menggeser sebaran dari Z ke t)</li>
    <li>Pemeriksaan bentuk distribusi populasi untuk menghindari kegagalan hampiran normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X₁, …, Xₙ i.i.d. dengan E(Xᵢ) = μ dan Var(Xᵢ) = σ² (diketahui). Untuk Xᵢ ~ N(μ, σ²), Z = (x̄ − μ₀)/(σ/√n) mengikuti N(0,1) secara eksak bagi semua n ≥ 1 — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa sumber angka σ (manual alat, spesifikasi kontrol panjang, atau bukan dari sampel yang sama). 2. Periksa normalitas populasi bila n &lt; 30. 3. Pastikan tidak ada autokorelasi urutan pengambilan sampel. 4. Bila σ berasal dari sampel ini sendiri, alihkan ke uji t (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Timbangan analitik laboratorium telah dikalibrasi dengan simpangan baku pengulangan σ = 0,002 g dari ribuan pengukuran blok standar. Latihan: nilai apakah uji Z sah dipakai untuk sampel 12 siswa yang hanya melaporkan simpangan baku kelas itu sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Limit Pusat maupun mekanisme konstruksi tabel normal baku; keduanya terdapat pada Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Berdiri di atas fondasi hipotesis Bab 1 dan menjadi kontras langsung terhadap uji t satu sampel di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji Z semata karena n = 30 tanpa memeriksa kemencengan ekstrem atau ketergantungan antar-data.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi statistik uji Z dan penentuan daerah kritis baku</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konstruksi statistik uji Z dan penentuan daerah kritis baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai z_hitung dari data ringkas maupun mentah serta menetapkan batas penolakan z_kritis untuk uji satu sisi dan dua sisi pada taraf nyata α tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pembakuan z_hitung = (x̄ − μ₀)/(σ/√n)</li>
    <li>Nilai kritis baku populer untuk α = 0,10; 0,05; dan 0,01 (satu sisi vs dua sisi)</li>
    <li>Interpretasi geometris daerah tolak pada kurva lonceng normal standar</li>
    <li>Pengambilan keputusan menggunakan pendekatan nilai kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dua sisi: tolak H₀ bila |z_hitung| ≥ z_{α/2} (mis. 1,960 pada α = 0,05). Uji sisi kanan: tolak bila z_hitung ≥ z_α (1,645 pada α = 0,05). Uji sisi kiri: tolak bila z_hitung ≤ −z_α (−1,645 pada α = 0,05) — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat μ₀, σ, n, dan x̄ dengan ketelitian minimal tiga desimal. 2. Hitung SE = σ/√n. 3. Hitung z_hitung = (x̄ − μ₀)/SE. 4. Tentukan z_kritis sesuai arah H₁ dan α. 5. Bandingkan z_hitung terhadap daerah tolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengisian botol memiliki σ = 4 mL dan target μ₀ = 500 mL. Dari n = 36 botol diperoleh x̄ = 498,2 mL. Maka SE = 4/√36 = 0,6667 mL dan z_hitung = (498,2 − 500)/0,6667 = −2,70. Karena |−2,70| ≥ 1,960, H₀ ditolak pada α = 0,05. Latihan: tentukan keputusan bila x̄ = 499,1 mL.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengujian satu rerata tunggal dengan σ diketahui; beda dua rerata dan proporsi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai konsep galat baku dari Subbab 1.B; angka contoh ini juga dihitung ulang nilai-p dan selang kepercayaannya di Subbab 2.C–2.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai z_kritis = 1,645 untuk uji dua sisi pada α = 0,05 atau membalik tanda z_kritis pada uji sisi kiri.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan nilai-p eksak untuk uji Z satu sisi dan dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perhitungan nilai-p eksak untuk uji Z satu sisi dan dua sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menginterpretasikan nilai-p dari fungsi distribusi kumulatif normal standar Φ(z) baik secara manual dengan tabel maupun perangkat lunak statistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Φ(z) = P(Z ≤ z) dan sifat simetri Φ(−z) = 1 − Φ(z)</li>
    <li>Formula nilai-p sisi kiri, sisi kanan, dan dua sisi</li>
    <li>Perbandingan keuntungan nilai-p eksak dibanding pendekatan biner daerah kritis</li>
    <li>Interpretasi nilai-p pada batas dekat taraf α</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi kiri (H₁: μ &lt; μ₀): p = Φ(z_hitung). Sisi kanan (H₁: μ &gt; μ₀): p = 1 − Φ(z_hitung). Dua sisi (H₁: μ ≠ μ₀): p = 2·[1 − Φ(|z_hitung|)] — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan nilai z_hitung. 2. Cari luas ekor di luar z_hitung menggunakan Φ(z). 3. Kalikan dua bila uji bersifat dua sisi. 4. Bandingkan nilai-p dengan α dan laporkan angka eksaknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan kasus mesin pengisian botol (z_hitung = −2,70): nilai-p sisi kiri = Φ(−2,70) = 0,00347; nilai-p dua sisi = 2 × 0,00347 = 0,00693. Karena 0,00693 &lt; 0,05, data tidak cocok dengan klaim μ = 500 mL. Latihan: hitung nilai-p dua sisi bila z_hitung = +1,45.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk distribusi normal standar; nilai-p distribusi t, χ², dan F dibahas pada Bab 3, 7, dan 8.</p>

  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan prinsip pelaporan nilai-p ASA 2016 dari Subbab 1.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan luas satu ekor dengan 2 pada uji dua sisi, sehingga nilai-p dilaporkan separuh dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>D. Selang kepercayaan Z (1−α) dan batas keputusan praktis</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepercayaan Z (1−α) dan batas keputusan praktis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun selang kepercayaan dua sisi dan batas kepercayaan satu sisi untuk μ serta membuktikan kesetaraannya dengan keputusan uji Z dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur selang x̄ ± z_{α/2}·(σ/√n)</li>
    <li>Dualitas antara penolakan H₀: μ = μ₀ dan ketidaktercakupan μ₀ dalam selang</li>
    <li>Lebar margin kesalahan (E) dan pengaruh ukuran sampel n</li>
    <li>Penilaian apakah penyimpangan signifikan juga berarti secara operasional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan (1−α) dua sisi: [x̄ − z_{α/2}·(σ/√n), x̄ + z_{α/2}·(σ/√n)]. Margin galat E = z_{α/2}·(σ/√n) — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil nilai z_{α/2} yang sesuai (1,960 untuk 95%). 2. Kalikan z_{α/2} dengan SE = σ/√n untuk memperoleh E. 3. Bentuk batas bawah x̄ − E dan batas atas x̄ + E. 4. Cek apakah μ₀ terletak di dalam atau di luar selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk botol n = 36, x̄ = 498,2 mL, σ = 4 mL, diperoleh E = 1,96 × 0,6667 = 1,307 mL. Selang kepercayaan 95% adalah [496,89; 499,51] mL. Karena 500 mL berada di luar selang, H₀ ditolak. Latihan: tentukan batas atas 95% satu sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi selang prediksi untuk satu botol baru (prediction interval) tidak termasuk di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji hipotesis Subbab 2.B–2.C dan menjadi templat pelaporan untuk Bab 16 (menaksir selisih rata-rata).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan selang 95% [496,89; 499,51] mL sebagai '95% botol di pabrik memiliki volume antara 496,89 dan 499,51 mL'.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi sensitivitas asumsi dan batas penerapan uji Z</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah evaluasi sensitivitas asumsi dan batas penerapan uji Z.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa dampak salah menganggap σ diketahui, keberadaan pencilan, dan ukuran sampel kecil terhadap laju kesalahan tipe I uji Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan laju penolakan palsu bila memakai Z padahal memakai s pada n = 5–20</li>
    <li>Kerentanan rerata x̄ terhadap satu pencilan ekstrem</li>
    <li>Pemeriksaan grafik nilai observasi berurutan (run chart) untuk kestabilan proses</li>
    <li>Kriteria beralih ke uji t satu sampel atau metode tahan pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio varians sampling S²/σ² berdistribusi χ²_{n−1}/(n−1); pada n kecil, fluktuasi S membuat distribusi (x̄ − μ)/(S/√n) lebih berekor tebal daripada N(0,1) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang asal angka σ: historis independen atau dihitung dari sampel kini. 2. Periksa plot titik (dotplot) dan run chart terhadap pergeseran proses atau pencilan. 3. Jika σ diragukan keakuratannya, jalankan uji t sebagai pembanding. 4. Laporkan keterbatasan asumsi secara jujur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila pada n = 8 peneliti memakai batas kritis Z (±1,960) padahal s yang digunakan, nilai kritis t₇ yang benar adalah ±2,365; peluang kesalahan tipe I aktual membengkak dari 5% menjadi sekitar 9,1%. Latihan: jelaskan kapan uji Z tetap aman dipakai pada data agak miring.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis deret waktu ARIMA maupun peta kendali mutu SPC secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 2 dan alasan logis mengapa Bab 3 memperkenalkan distribusi t Student.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memaksakan uji Z pada sampel kecil hanya karena buku teks pengantar pernah menyebut aturan n ≥ 30 tanpa memahami kondisi asalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Uji t Satu Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kasus paling umum dalam praktik riset: menguji rerata satu populasi ketika simpangan baku populasi σ tidak diketahui sehingga harus diduga oleh s sampel (Student, 1908). Pembahasan mencakup mekanisme derajat kebebasan, nilai-p, selang kepercayaan, ukuran efek Cohen's d, dan diagnostik normalitas.</p>

  <details>
  <summary><h3>A. Motivasi historis distribusi t Student ketika σ tidak diketahui</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah motivasi historis distribusi t Student ketika σ tidak diketahui.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa substitusi σ oleh s mengubah distribusi statistik uji dari N(0,1) menjadi distribusi t Student dengan derajat kebebasan ν = n − 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontribusi William Sealy Gosset ('Student', 1908) pada pengendalian mutu bahan baku skala kecil</li>
    <li>Mengapa rasio T memiliki ekor lebih tebal dibanding Z</li>
    <li>Konsep derajat kebebasan ν = n − 1 akibat pemakaian x̄ dalam menghitung s</li>
    <li>Perbandingan visual bentuk kurva t₃, t₁₀, dan N(0,1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T = (x̄ − μ₀) / (s / √n) ~ t_{n−1} bila Xᵢ ~ N(μ₀, σ²) saling bebas (Student, 1908). Varians t_ν adalah ν/(ν−2) untuk ν &gt; 2, selalu lebih besar dari 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan σ populasi tidak tersedia dari sumber eksternal yang stabil. 2. Hitung rerata sampel x̄ dan simpangan baku sampel s dengan pembagi (n−1). 3. Tetapkan ν = n − 1. 4. Pilih kurva t_ν alih-alih N(0,1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel n = 10 baterai (ν = 9), nilai kritis dua sisi α = 0,05 naik dari 1,960 (Z) menjadi 2,262 (t₉) untuk mengompensasi ketidakpastian pendugaan σ oleh s. Latihan: berapa pembagi yang benar saat menghitung s² agar menjadi penduga tak bias dari σ²?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi gamma dan integral padat peluang t_ν secara kalkulus penuh; penurunan analitik ada di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Berangkat langsung dari keterbatasan uji Z di Bab 2 dan mempersiapkan ekstensi dua sampel di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung simpangan baku sampel menggunakan pembagi n (versi populasi) alih-alih n − 1 pada sampel kecil.</p>

  </details>

  <details>
  <summary><h3>B. Langkah perhitungan t hitung, nilai-p, dan daerah kritis</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah langkah perhitungan t hitung, nilai-p, dan daerah kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi uji t satu sampel secara lengkap dari data mentah maupun statistik ringkas, termasuk menentukan nilai kritis dan nilai-p satu/dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi t_hitung = (x̄ − μ₀)/(s/√n)</li>
    <li>Penentuan nilai kritis t_{α/2, ν} atau t_{α, ν}</li>
    <li>Pembacaan interval atau nilai-p eksak dari distribusi t</li>
    <li>Penulisan simpulan lengkap dengan notasi standar t(ν) = ..., p = ...</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik uji: t = (x̄ − μ₀) / (s/√n). Daerah tolak dua sisi: |t| ≥ t_{α/2, n−1}. Nilai-p dua sisi: p = 2·P(T_{n−1} ≥ |t_hitung|) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung x̄, s, dan SE = s/√n. 2. Hitung t_hitung = (x̄ − μ₀)/SE. 3. Tetapkan ν = n − 1. 4. Bandingkan |t_hitung| dengan t_kritis atau hitung nilai-p eksak. 5. Tulis simpulan kontekstual dengan satuan fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya tahan baterai litium diklaim μ₀ = 12,0 jam. Dari n = 16 baterai diperoleh x̄ = 11,45 jam dan s = 1,08 jam. Maka SE = 1,08/4 = 0,27 jam, t_hitung = (11,45 − 12,0)/0,27 = −2,037 dengan ν = 15. Nilai t kritis dua sisi α = 0,05 adalah ±2,131; nilai-p dua sisi = 0,0597 (gagal tolak H₀). Namun untuk klaim satu sisi H₁: μ &lt; 12,0, nilai-p = 0,0298 (tolak H₀). Latihan: uji bila s = 0,90 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya bagi sampel tunggal independen; data berpasangan dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti komputasi satu sampel yang dipakai kembali pada latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah uji dari dua sisi ke satu sisi setelah melihat p dua sisi = 0,0597 agar tampak signifikan pada α = 0,05.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi selang kepercayaan t dan interpretasi ukuran efek Cohen's d</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konstruksi selang kepercayaan t dan interpretasi ukuran efek Cohen's d.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang kepercayaan (1−α) bagi μ menggunakan nilai kritis t serta melengkapi uji dengan ukuran efek terstandardisasi Cohen's d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formula selang kepercayaan x̄ ± t_{α/2, n−1}·(s/√n)</li>
    <li>Kesesuaian batas selang dengan hasil uji t dua sisi</li>
    <li>Definisi Cohen's d satu sampel sebagai jarak rerata terhadap μ₀ dalam satuan simpangan baku</li>
    <li>Mengapa ukuran efek melengkapi nilai-p pada sampel sangat besar atau sangat kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI_{1−α}: x̄ ± t_{α/2, n−1}·(s/√n). Ukuran efek satu sampel: d = (x̄ − μ₀)/s — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil t_{α/2, n−1} sesuai α. 2. Hitung margin kesalahan E = t_{α/2, n−1}·SE. 3. Bentuk selang [x̄ − E, x̄ + E]. 4. Hitung d = (x̄ − μ₀)/s dan tafsirkan besarnya dalam konteks bidang aplikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus baterai (n = 16, x̄ = 11,45, s = 1,08, t_{0,025;15} = 2,131), E = 2,131 × 0,27 = 0,575 jam sehingga 95% CI = [10,87; 12,03] jam — memuat 12,0 jam sehingga konsisten dengan gagal tolak H₀ dua sisi. Nilai Cohen's d = (11,45 − 12,0)/1,08 = −0,51 (penurunan sekitar setengah simpangan baku). Latihan: hitung 99% CI untuk data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Interval koreksi bias Hedges untuk dua sampel tidak dibahas di sini; ditempatkan pada Bab 4 dan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.B dan menyiapkan pola laporan terpadu pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kritis 1,960 (Z) saat membangun selang kepercayaan t untuk sampel kecil n &lt; 30.</p>

  </details>

  <details>
  <summary><h3>D. Diagnostik normalitas, pencilan, dan ketegaran uji t satu sampel</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah diagnostik normalitas, pencilan, dan ketegaran uji t satu sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah data memenuhi asumsi normalitas secukupnya bagi uji t satu sampel dan membedakan penyimpangan ringan dari pelanggaran berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketegaran uji t terhadap kemencengan ringan saat n sedang hingga besar</li>
    <li>Pengaruh pencilan tunggal yang sekaligus menggeser x̄ dan membengkakkan s</li>
    <li>Penggunaan plot Q-Q normal dan uji Shapiro-Wilk secara terpadu (Shapiro &amp; Wilk, 1965)</li>
    <li>Dampak kemencengan kuat pada uji t satu sisi dibandingkan dua sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemencengan sampel g₁ dan kurtosis berlebih g₂ menjadi indikator pelengkap bersama statistik W Shapiro-Wilk dan plot Q-Q — rujukan utama: (Shapiro &amp; Wilk, 1965).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat plot Q-Q normal dan boxplot untuk mendeteksi ekor panjang atau pencilan. 2. Lakukan uji Shapiro-Wilk sebagai alat bantu skrining. 3. Evaluasi pengaruh pencilan dengan analisis sensitivitas (dengan vs tanpa titik ekstrem). 4. Catat implikasi bagi keabsahan nilai-p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data waktu layanan loket (n = 14) dengan satu nilai ekstrem 45 menit (mayoritas 5–9 menit), s melonjak drastis sehingga |t| mengecil dan menyamarkan perbedaan nyata. Latihan: jelaskan mengapa uji t satu sisi lebih peka terhadap kemencengan data dibandingkan dua sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji peringkat bertanda Wilcoxon sebagai pengganti nonparametrik tidak diulas mendalam di sini (cakupan Rumpun 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan protokol diagnostik Subbab 1.E dengan penerapan konkret pada uji t satu sampel.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang data ekstrem secara diam-diam tanpa melapor atau tanpa memeriksa apakah nilai tersebut memang bagian sah dari populasi.</p>

  </details>

  <details>
  <summary><h3>E. Studi perbandingan keputusan uji t versus uji Z pada sampel kecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah studi perbandingan keputusan uji t versus uji Z pada sampel kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara numerik hasil uji t dan uji Z pada himpunan data yang sama guna membuktikan perbedaan lebar selang dan keputusan pada n kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi mental perubahan t_{0,025, ν} terhadap z_{0,025} untuk ν = 3, 5, 10, 30, 100</li>
    <li>Selisih lebar selang kepercayaan persentase antara t dan Z</li>
    <li>Kasus perbatasan di mana Z menolak H₀ tetapi t gagal menolak H₀</li>
    <li>Kriteria pelaporan jujur saat bukti berada di zona perbatasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lebar selang = t_{α/2, n−1} / z_{α/2}. Pada n = 5 (ν = 4), rasio = 2,776/1,960 = 1,42 (selang t 42% lebih lebar dari Z) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai x̄, s, dan n identik. 2. Hitung batas tolak dan selang kepercayaan dengan Z maupun t. 3. Ukur selisih nilai-p dan identifikasi potensi keputusan berbeda. 4. Jelaskan mengapa hanya hasil uji t yang sah ketika σ tidak diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus baterai (Subbab 3.B) memiliki t = −2,037 (ν = 15). Bila keliru diuji dengan Z, |−2,037| &gt; 1,960 (p = 0,0416 → tolak H₀!). Padahal uji t yang tepat memberi p = 0,0597 (&gt; 0,05 → gagal tolak H₀). Latihan: hitung rasio lebar selang 95% pada n = 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas analisis perbandingan daya uji kurva OC karena materi itu merupakan bagian Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan satu sampel sebelum melangkah ke perbandingan dua populasi independen di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan Z dan t selalu sepele untuk semua n ≥ 15 tanpa memeriksa kasus batas di dekat α = 0,05.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Uji t Dua Sampel Bebas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perbandingan rerata dua populasi saling bebas (μ₁ − μ₂) baik dengan asumsi kesamaan varians (Student pooled t) maupun tanpa asumsi kesamaan varians (Welch-Satterthwaite t). Rekomendasi modern untuk menjadikan Welch sebagai standar bawaan diuraikan berbasis literatur (Welch, 1947; Satterthwaite, 1946; Delacre et al., 2017).</p>

  <details>
  <summary><h3>A. Desain dua sampel independen dan perumusan hipotesis selisih μ₁ − μ₂</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah desain dua sampel independen dan perumusan hipotesis selisih μ₁ − μ₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bahwa dua kelompok pengamatan benar-benar saling bebas serta merumuskan hipotesis H₀: μ₁ − μ₂ = Δ₀ (biasanya Δ₀ = 0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri desain antar-subjek (independent groups) dan pengacakan alokasi perlakuan</li>
    <li>Perumusan hipotesis selisih nol (Δ₀ = 0) dan selisih non-nol (Δ₀ ≠ 0)</li>
    <li>Mengapa ketidakbebasan antar-kelompok merusak galat baku selisih</li>
    <li>Pemisahan jelas antara desain bebas dan desain berpasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X₁ᵢ ~ N(μ₁, σ₁²), X₂ⱼ ~ N(μ₂, σ₂²) independen antar maupun dalam kelompok. Hipotesis umum: H₀: μ₁ − μ₂ = Δ₀ melawan H₁: μ₁ − μ₂ ≠ Δ₀ (atau &lt;, &gt;) — rujukan utama: (Welch, 1947).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi bahwa tidak ada unit observasi yang muncul di kedua kelompok atau saling dipasangkan. 2. Catat n₁, x̄₁, s₁ dan n₂, x̄₂, s₂ secara konsisten. 3. Tetapkan urutan pengurangan (kelompok 1 − kelompok 2) sejak awal. 4. Tetapkan Δ₀ sebelum pengolahan data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Eksperimen membandingkan hasil reaksi katalis X (n₁ = 12 batch acak) dan katalis Y (n₂ = 15 batch terpisah) memiliki H₀: μ_X − μ_Y = 0 vs H₁: μ_X − μ_Y ≠ 0. Latihan: sebutkan mengapa membandingkan nilai ujian pretest dan posttest kelas yang sama tidak boleh memakai desain ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Beda dua proporsi p₁ − p₂ berada di Buku 17; desain tiga kelompok atau lebih (ANOVA) di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan fondasi uji t satu sampel dari Bab 3 dan menjadi dasar bagi kajian asumsi varians Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan pengurangan (μ₂ − μ₁) di tengah perhitungan sehingga tanda statistik t tidak konsisten dengan hipotesis satu sisi.</p>

  </details>

  <details>
  <summary><h3>B. Uji t gabungan (pooled) ketika varians populasi diasumsikan sama</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji t gabungan (pooled) ketika varians populasi diasumsikan sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung varians gabungan s_p², statistik uji t gabungan, derajat kebebasan ν = n₁ + n₂ − 2, serta menjelaskan syarat ketatnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot proporsional derajat kebebasan pada varians gabungan s_p²</li>
    <li>Asumsi homoskedastisitas σ₁² = σ₂² = σ²</li>
    <li>Dampak ukuran sampel tak seimbang (n₁ ≠ n₂) saat σ₁² ≠ σ₂²</li>
    <li>Sifat varians gabungan yang selalu terletak di antara s₁² dan s₂²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_p² = [(n₁−1)s₁² + (n₂−1)s₂²] / (n₁ + n₂ − 2); t_pool = [(x̄₁ − x̄₂) − Δ₀] / [s_p √(1/n₁ + 1/n₂)]; ν = n₁ + n₂ − 2 — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan asumsi σ₁² = σ₂² masuk akal secara substantif. 2. Hitung s_p² sebagai rata-rata tertimbang s₁² dan s₂². 3. Hitung galat baku s_p√(1/n₁ + 1/n₂). 4. Hitung t_pool dan bandingkan terhadap distribusi t_{n₁+n₂−2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katalis X (n₁ = 12, x̄₁ = 84,6, s₁ = 3,2) dan Y (n₂ = 15, x̄₂ = 81,4, s₂ = 5,8): s_p² = (11×10,24 + 14×33,64)/25 = 23,344; s_p = 4,832; t_pool = (84,6 − 81,4)/(4,832×√(1/12+1/15)) = 1,710, ν = 25, p = 0,0996. Latihan: periksa apakah s_p² berada lebih dekat ke s₂² karena n₂ &gt; n₁.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak dibenarkan sebagai pilihan otomatis ketika σ₁² dan σ₂² berbeda nyata, terutama bila ukuran sampel timpang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap uji Welch-Satterthwaite pada Subbab 4.C dan diperdebatkan lebih jauh di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika biasa (s₁² + s₂²)/2 sebagai s_p² ketika n₁ ≠ n₂.</p>

  </details>

  <details>
  <summary><h3>C. Uji t Welch dengan hampiran derajat kebebasan Satterthwaite</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji t Welch dengan hampiran derajat kebebasan Satterthwaite.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung statistik uji t Welch dan derajat kebebasan efektif ν_W ketika σ₁² ≠ σ₂², serta memahami alasan statistik mengapa Welch direkomendasikan sebagai bawaan (Welch, 1947; Delacre et al., 2017).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah Behrens-Fisher pada perbandingan dua rerata dengan varians tak sama</li>
    <li>Rumus statistik t Welch tanpa penggabungan varians</li>
    <li>Hampiran derajat kebebasan efektif Satterthwaite (Satterthwaite, 1946; Welch, 1947)</li>
    <li>Keunggulan kontrol laju kesalahan tipe I Welch tanpa mengorbankan daya uji (Delacre et al., 2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_W = √(s₁²/n₁ + s₂²/n₂); t_W = [(x̄₁ − x̄₂) − Δ₀] / SE_W; ν_W = (s₁²/n₁ + s₂²/n₂)² / [(s₁²/n₁)²/(n₁−1) + (s₂²/n₂)²/(n₂−1)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung komponen varians rerata v₁ = s₁²/n₁ dan v₂ = s₂²/n₂. 2. Hitung SE_W = √(v₁ + v₂) dan t_W. 3. Hitung ν_W dengan rumus Welch-Satterthwaite (umumnya tidak bulat; pembulatan konservatif ke bawah bila memakai tabel). 4. Hitung nilai-p eksak dari distribusi t_{ν_W}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data katalis (n₁ = 12, s₁ = 3,2; n₂ = 15, s₂ = 5,8): v₁ = 0,8533; v₂ = 2,2427; SE_W = 1,7595; t_W = 3,2 / 1,7595 = 1,819; ν_W = (3,096)² / (0,7282/11 + 5,0296/14) = 22,53; p_dua_sisi = 0,0823. Latihan: bandingkan mengapa ν_W = 22,53 lebih kecil daripada ν_pool = 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode permutasi atau bootstrap untuk distribusi sangat miring (di luar fokus parametrik buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode utama yang dipakai pada perbandingan dua mesin (Bab 15) dan dua metode pengajaran (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan ν_W ke atas secara sembarangan atau memakai ν = n₁ + n₂ − 2 untuk statistik t Welch.</p>

  </details>

  <details>
  <summary><h3>D. Selang kepercayaan selisih dua rerata μ₁ − μ₂</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepercayaan selisih dua rerata μ₁ − μ₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang kepercayaan (1−α) bagi selisih dua rerata baik versi pooled maupun Welch serta menilai makna praktis batas atas dan batas bawah selang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi CI (x̄₁ − x̄₂) ± t_{α/2, ν}·SE</li>
    <li>Interpretasi bila angka 0 tercakup atau tidak tercakup dalam selang</li>
    <li>Lebar selang sebagai cerminan presisi pendugaan selisih</li>
    <li>Pelaporan angka selisih mentah bersama satuan asli</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI_{1−α}(Welch) = (x̄₁ − x̄₂) ± t_{α/2, ν_W}·√(s₁²/n₁ + s₂²/n₂) — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih SE dan ν sesuai uji (Welch direkomendasikan). 2. Cari t_{α/2, ν}. 3. Hitung batas bawah dan atas selang. 4. Evaluasi apakah selisih terkecil yang masuk akal secara praktis cukup penting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus katalis dengan Welch (x̄₁ − x̄₂ = 3,2, SE_W = 1,760, ν_W = 22,53, t_{0,025;22,53} ≈ 2,071), 95% CI = [−0,44; 6,84]. Karena 0 tercakup, selisih tidak signifikan pada α = 0,05, tetapi potensi peningkatan hingga 6,84% masih patut diselidiki dengan sampel lebih besar. Latihan: hitung 95% CI versi pooled dan bandingkan lebarnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci penaksiran selisih beserta analisis ukuran sampel lanjutan diulas pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep dualitas selang kepercayaan satu sampel (Subbab 3.C) ke dua populasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan 'kedua kelompok identik' semata karena selang kepercayaan 95% masih memuat angka 0.</p>

  </details>

  <details>
  <summary><h3>E. Ukuran efek Cohen's d, koreksi Hedges' g, dan Glass's Δ</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah ukuran efek Cohen's d, koreksi Hedges' g, dan Glass's Δ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pembaku simpangan baku yang sesuai untuk ukuran efek dua sampel bebas serta mengoreksi bias sampel kecil menggunakan Hedges' g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Cohen's d menggunakan s_p</li>
    <li>Koreksi bias sampel kecil Hedges' g (faktor J)</li>
    <li>Kapan Glass's Δ (simpangan baku kelompok kontrol) lebih tepat</li>
    <li>Kaitan ukuran efek dengan relevansi substantif eksperimen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d = (x̄₁ − x̄₂)/s_p; faktor koreksi bias Hedges J ≈ 1 − 3/[4(n₁+n₂−2) − 1], sehingga g = J·d; Glass's Δ = (x̄₁ − x̄₂)/s_kontrol — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah kedua varians cukup seimbang atau ada kelompok kontrol baku. 2. Hitung d, g, atau Δ sesuai kebutuhan. 3. Laporkan nilai ukuran efek bersama selang kepercayaan selisih mentah. 4. Hindari pemakaian label 'kecil/sedang/besar' secara kaku tanpa konteks bidang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data katalis (x̄₁ − x̄₂ = 3,2, s_p = 4,832, ν = 25), d = 0,662; J = 1 − 3/99 = 0,970; Hedges' g = 0,642. Karena s₂ = 5,8 hampir dua kali s₁ = 3,2, Glass's Δ dengan kontrol Y memberi 3,2/5,8 = 0,552. Latihan: hitung Hedges' g bila n₁ = n₂ = 8 dan d = 0,80.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran efek nonparametrik (Cliff's delta) maupun meta-analisis multikajian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pelaporan statistik t pada Subbab 4.B–4.D dan digunakan lagi pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus Cohen's d dua sampel bebas dengan versi berpasangan tanpa menyebut penyebut yang dipakai.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan asumsi dan dampak ketidakseimbangan ukuran sampel</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan asumsi dan dampak ketidakseimbangan ukuran sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kombinasi bahaya ukuran sampel timpang dan varians tak sama pada uji t Student versus kestabilan uji Welch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah bias kesalahan tipe I: sampel kecil dengan varians besar (liberal) vs sampel kecil dengan varians kecil (konservatif)</li>
    <li>Pemeriksaan normalitas terpisah pada masing-masing kelompok</li>
    <li>Deteksi pencilan per kelompok yang menggelembungkan sᵢ</li>
    <li>Alasan menghindari prosedur dua tahap uji F lalu uji t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika n₁ &lt; n₂ dan σ₁² &gt; σ₂², maka t_pool mengabaikan besarnya σ₁² karena bobot s_p² didominasi n₂, sehingga laju kesalahan tipe I aktual jauh melampaui α — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa rasio n_maks/n_min dan s_maks/s_min pada kedua kelompok. 2. Gambar boxplot dan plot Q-Q untuk tiap kelompok secara terpisah. 3. Bila tampak ketidakseimbangan varians atau ukuran sampel, gunakan Welch t langsung. 4. Laporkan diagnostik normalitas per kelompok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila n₁ = 10 (s₁ = 6) dan n₂ = 40 (s₂ = 2), s_p² tertekan ke dekat 4 sehingga menolak H₀ terlalu sering (laju tipe I bisa melampaui 15% pada α = 0,05). Uji Welch menjaga laju tipe I tetap dekat 5%. Latihan: jelaskan apa yang terjadi bila justru n₁ = 40 (s₁ = 6) dan n₂ = 10 (s₂ = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap kelemahan prauji kesamaan varians disajikan khusus pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi transisi langsung ke Bab 5 yang mengupas asumsi kesamaan varians dan uji Levene/Brown-Forsythe.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek normalitas pada data gabungan kedua kelompok sekaligus alih-alih masing-masing kelompok atau residu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Asumsi Kesamaan Varians dan Uji Diagnostik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara kritis asumsi homoskedastisitas (σ₁² = σ₂²) dalam perbandingan dua rerata. Materi mencakup uji diagnostik Levene dan Brown-Forsythe yang lebih tahan non-normalitas (Brown &amp; Forsythe, 1974), kerentanan uji Bartlett/F terhadap non-normalitas (Box, 1953), serta alasan menghindari prosedur prauji otomatis.</p>

  <details>
  <summary><h3>A. Arti homoskedastisitas dan konsekuensi pelanggarannya pada uji t</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah arti homoskedastisitas dan konsekuensi pelanggarannya pada uji t.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konsep kesamaan varians dua populasi dan memetakan dampaknya terhadap validitas nilai-p serta daya uji Student t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi formal homoskedastisitas σ₁² = σ₂² vs heteroskedastisitas σ₁² ≠ σ₂²</li>
    <li>Sebab alami munculnya varians berbeda dalam eksperimen (perlakuan baru menambah keragaman)</li>
    <li>Rasio simpangan baku (SDR = s_maks/s_min) sebagai ukuran praktis ketimpangan varians</li>
    <li>Perbedaan sensitivitas saat n₁ = n₂ vs n₁ ≠ n₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SDR = s_maks / s_min. Pada uji t Student, kondisi ideal menuntut σ₁²/σ₂² = 1; pada SDR ≥ 1,5 dengan n tak seimbang, tingkat α aktual uji Student mulai menyimpang nyata (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio varians s₁²/s₂² dan SDR. 2. Bandingkan ukuran sampel n₁ dan n₂ secara visual melalui boxplot berdampingan. 3. Identifikasi apakah perlakuan secara fisis mungkin mengubah keragaman data. 4. Tentukan implikasi terhadap pemilihan Student vs Welch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Eksperimen obat nyeri menunjukkan kelompok plasebo memiliki s₁ = 2,1 skor sedangkan kelompok dosis tinggi s₂ = 4,6 skor (SDR = 2,19). Perlakuan tidak hanya menggeser rerata tetapi juga meningkatkan variasi respons individu. Latihan: hitung SDR bila varians kelompok A = 16 dan B = 36.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model regresi heteroskedastik atau koreksi White/Huber karena buku ini berfokus pada perbandingan rerata dan varians.</p>

  <h4>Keterkaitan</h4>
  <p>Menjabarkan lebih dalam asumsi yang diperkenalkan singkat pada Subbab 4.B dan 4.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap homoskedastisitas otomatis terpenuhi hanya karena kedua kelompok diambil dari populasi target yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Uji Levene berbasis rerata dan uji Brown-Forsythe berbasis median</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji Levene berbasis rerata dan uji Brown-Forsythe berbasis median.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan dan menghitung transformasi penyimpangan mutlak untuk uji Levene klasik dan varian Brown-Forsythe yang lebih tahan terhadap kemencengan data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi Z_{ij} = |Y_{ij} − Ȳᵢ| pada uji Levene (1960)</li>
    <li>Transformasi Z_{ij} = |Y_{ij} − Medᵢ| pada uji Brown-Forsythe (1974)</li>
    <li>Mengapa memakai median menekan laju penolakan palsu pada data miring</li>
    <li>Pelaksanaan uji t/F pada variabel transformasi Z_{ij}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k = 2 kelompok: Z_{ij} = |Y_{ij} − cᵢ| dengan cᵢ = Ȳᵢ (Levene) atau cᵢ = median(Yᵢ) (Brown-Forsythe, 1974). Statistik uji membandingkan rerata Z₁ dan Z₂ menggunakan uji F atau t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung median masing-masing kelompok (Brown-Forsythe disarankan). 2. Bentuk nilai deviasi mutlak z_{ij} = |y_{ij} − Medᵢ|. 3. Lakukan uji t dua sampel bebas (atau F satu arah) pada nilai z_{ij}. 4. Nilai apakah bukti menolak H₀: σ₁² = σ₂².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelompok A = [10, 11, 11, 12, 12] (Med = 11) memberi z_A = [1, 0, 0, 1, 1] (rerata 0,60). Kelompok B = [8, 10, 11, 14, 19] (Med = 11) memberi z_B = [3, 1, 0, 3, 8] (rerata 3,00). Perbedaan deviasi mutlak tampak jelas tanpa harus peka terhadap ekor kanan. Latihan: hitung deviasi mutlak z_A dan z_B bila memakai rerata (Levene).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke perbandingan varians multivariat Box's M atau uji Fligner-Killeen berbasis peringkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alternatif diagnostik yang kokoh sebelum membandingkannya dengan uji F klasik pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji Levene berbasis rerata pada data sangat menceng sehingga menolak kesamaan varians secara keliru.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa uji F dan Bartlett sangat rapuh terhadap non-normalitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengapa uji F dan Bartlett sangat rapuh terhadap non-normalitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan temuan klasik Box (1953) bahwa uji varians klasik seperti F dan Bartlett kehilangan validitas laju tipe I secara drastis saat data berdistribusi ekor tebal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung kurtosis populasi κ dengan varians sampel s²</li>
    <li>Kutip temuan Box (1953): uji varians lebih sensitif terhadap kurtosis dibanding uji rerata</li>
    <li>Mengapa 'menguji normalitas tidak selalu menyelamatkan uji F'</li>
    <li>Situasi terbatas di mana uji F dua varians tetap berguna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel besar dari distribusi dengan kurtosis lebih γ₂ = μ₄/σ⁴ − 3, varians asimtotik S² mengandung faktor (2 + γ₂)/n, bukan sekadar 2/n — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kurtosis sampel dan plot Q-Q sebelum menafsirkan uji F atau Bartlett. 2. Bila distribusi memiliki ekor tebal (γ₂ &gt; 0), abaikan uji F klasik dan rujuk Brown-Forsythe. 3. Jika hanya perlu menguji beda rerata, langsung pakai Welch t tanpa uji F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Box (1953) menunjukkan bahwa pada distribusi sedikit berekor tebal, uji varians klasik yang dirancang pada α = 0,05 dapat menghasilkan laju kesalahan tipe I sebenarnya sebesar 15% hingga lebih dari 30%. Latihan: jelaskan mengapa kurtosis negatif (ekor tipis) justru membuat uji F terlalu konservatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap distribusi asimtotik statistik Bartlett untuk k &gt; 2 tidak dicakup; fokus utama adalah k = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan kritis yang mengikat Bab 7 (χ² satu varians) dan Bab 8 (F dua varians).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan frasa lama 'uji varians lebih kebal jika n &gt; 30' padahal ukuran sampel besar tidak menghilangkan bias kurtosis pada uji F.</p>

  </details>

  <details>
  <summary><h3>D. Kelemahan prosedur dua tahap (prauji varians lalu pilih t)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kelemahan prosedur dua tahap (prauji varians lalu pilih t).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan alasan statistik mengapa strategi 'uji Levene dulu, jika p &gt; 0,05 pakai Student t, jika p ≤ 0,05 pakai Welch t' justru merusak kontrol kesalahan tipe I secara keseluruhan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah daya uji rendah pada Levene untuk sampel kecil hingga sedang (Delacre et al., 2017)</li>
    <li>Distoris laju α gabungan dalam prosedur bersyarat dua tahap</li>
    <li>Rekomendasi praktis menggunakan uji Welch sebagai bawaan</li>
    <li>Pengecualian ketika penelitian memang bertujuan ilmiah menguji varians itu sendiri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(tolak H₀_var | SDR = 1,5) rendah pada n = 20–40, prosedur dua tahap tetap meloloskan Student t pada banyak kasus heteroskedastik sehingga α akhir melebihi nominal — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan pertanyaan riset utama: menguji rerata atau menguji varians. 2. Jika hanya menguji rerata dua kelompok bebas, tetapkan Welch t sejak pra-rencana. 3. Laporkan Brown-Forsythe/Levene hanya sebagai informasi deskriptif struktur data, bukan gerbang keputusan otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Delacre et al. (2017) menunjukkan bahwa untuk mendeteksi SDR = 1,5 dengan daya uji 80% memakai uji Levene diperlukan sekitar 120 subjek. Pada sampel lazim n = 20–30, kegagalan menolak Levene tidak membuktikan kesamaan varians. Latihan: rangkum dua alasan mengapa Welch aman dipakai bahkan saat σ₁² = σ₂².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas adaptasi permutasi atau uji robust Yuen/trimmed mean.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan argumen pemilihan Welch pada Subbab 4.C dan menyiapkan peta keputusan di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap p &gt; 0,05 pada uji Levene sebagai 'bukti kuat bahwa kedua varians populasi sama persis'.</p>

  </details>

  <details>
  <summary><h3>E. Membaca plot sebaran dan rasio varians dalam pelaporan diagnostik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca plot sebaran dan rasio varians dalam pelaporan diagnostik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan diagram kotak berdampingan, plot sebar (stripchart), dan rasio s_maks/s_min secara kualitatif dan kuantitatif guna mendukung keputusan analisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca rentang antarkuartil (IQR), whisker, dan pencilan lintas kelompok</li>
    <li>Kapan variasi kelompok dipengaruhi efek lantai/langit (floor/ceiling effect)</li>
    <li>Transformasi stabilisasi varians sederhana (mis. log untuk data rasio positif)</li>
    <li>Penulisan catatan diagnostik varians yang ringkas dan transparan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variansi skala log kira-kira konstan bila simpangan baku asli sebanding dengan rerata (koefisien variasi CV = s/x̄ konstan) — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar stripchart dengan titik data asli berdampingan per kelompok. 2. Tandai median dan IQR tiap kelompok. 3. Bandingkan apakah kelompok ber-rerata lebih besar juga ber-sebaran lebih lebar. 4. Catat keputusan analisis (Welch langsung atau transformasi skala).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu reaksi dalam milidetik memiliki rerata 250 ms (s = 30 ms) pada kelompok kontrol dan 400 ms (s = 48 ms) pada kelompok kelelahan. CV keduanya sama (0,12), menandakan skala logaritma mungkin menstabilkan varians. Latihan: hitung CV dua kelompok dan jelaskan artinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan transformasi Box-Cox parameter penuh di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan perbedaan krusial menuju uji sampel berpasangan di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan diagram batang dengan galat standar (bar chart + SE) yang menyembunyikan distribusi asli dan pencilan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Uji t Sampel Berpasangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan analisis pada perbedaan rerata dari dua pengukuran yang berpasangan alami (sebelum-sesudah, pasangan kembar, atau dua instrumen pada spesimen yang sama). Teknik reduksi satu sampel pada selisih dᵢ = xᵢ − yᵢ, dampak korelasi pasangan ρ, dan jebakan salah pakai uji bebas dibahas secara lengkap.</p>

  <details>
  <summary><h3>A. Identifikasi struktur pasangan alami dan korelasi antar-pengamatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah identifikasi struktur pasangan alami dan korelasi antar-pengamatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali rancangan pengukuran berulang dua titik dan pasangan blok acak serta menjelaskan mengapa reduksi selisih dᵢ mempertahankan independensi antar-pasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe pasangan: sebelum-sesudah, pengukuran ganda dua alat pada objek sama, pasangan cocok (matched pairs)</li>
    <li>Sifat independen antar-pasangan (dᵢ ⊥ dⱼ) walaupun xᵢ dan yᵢ berkorelasi</li>
    <li>Pengurangan varians galat akibat korelasi positif ρ &gt; 0</li>
    <li>Kapan pasangan justru dapat merugikan derajat kebebasan jika ρ ≤ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan (Xᵢ, Yᵢ) dengan Dᵢ = Xᵢ − Yᵢ: Var(Dᵢ) = σ_X² + σ_Y² − 2ρ·σ_X·σ_Y. Bila ρ &gt; 0, Var(Dᵢ) lebih kecil daripada σ_X² + σ_Y² — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan setiap baris data benar-benar merujuk pada objek atau pasangan yang sama. 2. Bentuk kolom selisih dᵢ = xᵢ − yᵢ dengan urutan tanda konsisten. 3. Pastikan dᵢ antar-subjek saling bebas. 4. Cek korelasi r_{XY} untuk memahami manfaat desain berpasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran tekanan darah sistolik pada 10 pasien yang sama sebelum dan sesudah terapi bersifat berpasangan karena keragaman dasar antar-pasien (141–160 mmHg) saling meniadakan saat dikurangkan. Latihan: beri contoh dua pengukuran berbeda di bidang teknik sipil yang membentuk sampel berpasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran berulang lebih dari dua waktu (repeated-measures ANOVA) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke struktur uji t satu sampel (Bab 3) melalui variabel selisih dᵢ.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji t dua sampel bebas pada data sebelum-sesudah sehingga mengabaikan korelasi dan menyia-nyiakan daya uji.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi statistik uji t berpasangan dan langkah komputasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konstruksi statistik uji t berpasangan dan langkah komputasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rerata selisih d̄, simpangan baku selisih s_d, statistik t_hitung, derajat kebebasan ν = n − 1, dan nilai-p eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi menjadi masalah uji t satu sampel atas Dᵢ dengan H₀: μ_d = Δ₀</li>
    <li>Rumus d̄, s_d, dan SE_d = s_d/√n</li>
    <li>Derajat kebebasan ν = n − 1 (jumlah pasangan dikurangi 1, bukan 2n − 2)</li>
    <li>Contoh numerik terhitung dari data mentah pasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (d̄ − Δ₀) / (s_d / √n) ~ t_{n−1}, dengan d̄ = (1/n)∑dᵢ dan s_d = √[∑(dᵢ − d̄)²/(n − 1)] — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dᵢ = sebelumᵢ − sesudahᵢ untuk setiap i = 1, …, n. 2. Hitung d̄ dan s_d. 3. Hitung SE_d = s_d/√n dan t_hitung = (d̄ − Δ₀)/SE_d. 4. Bandingkan dengan distribusi t_{n−1} untuk nilai kritis dan nilai-p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tekanan darah sistolik 10 pasien: sebelum [148, 152, 141, 160, 145, 155, 149, 158, 143, 151], sesudah [140, 145, 138, 150, 141, 148, 144, 149, 140, 143]. Selisih d = [8, 7, 3, 10, 4, 7, 5, 9, 3, 8] memberi d̄ = 6,40 mmHg, s_d = 2,503 mmHg, SE_d = 0,792 mmHg, t = 8,085 (ν = 9), p = 2,03 × 10⁻⁵ (H₀ ditolak kuat). Latihan: hitung ulang bila Δ₀ = 5 mmHg.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila data memiliki pasangan tak lengkap (missing pair), bahasan imputasi data hilang berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan contoh terhitung penuh yang akan dibandingkan dengan kekeliruan salah pakai uji bebas pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan derajat kebebasan ν = 2n − 2 atau membagi s_d dengan √(2n) untuk uji berpasangan.</p>

  </details>

  <details>
  <summary><h3>C. Selang kepercayaan selisih berpasangan dan ukuran efek Cohen's d_z</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepercayaan selisih berpasangan dan ukuran efek Cohen's d_z.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang kepercayaan (1−α) untuk μ_d serta membedakan ukuran efek standar selisih Cohen's d_z dari versi rata-rata pooled d_{av}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus CI berpasangan d̄ ± t_{α/2, n−1}·(s_d/√n)</li>
    <li>Definisi d_z = d̄/s_d untuk menghitung daya uji desain berpasangan</li>
    <li>Perbedaan interpretasi d_z versus d_{av} = d̄ / √((s_X²+s_Y²)/2)</li>
    <li>Mengapa korelasi pasangan tinggi dapat membuat d_z tampak jauh lebih besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI_{1−α}: d̄ ± t_{α/2, n−1}·(s_d/√n). Ukuran efek terstandar selisih: d_z = d̄/s_d — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung t_{α/2, n−1} dan kalikan dengan SE_d. 2. Susun batas selang [d̄ − E, d̄ + E]. 3. Hitung d_z = d̄/s_d dan laporkan pula s_X, s_Y, dan r_{XY} agar pembaca dapat membandingkan dengan studi independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus tekanan darah (n = 10, d̄ = 6,40, s_d = 2,503, t_{0,025;9} = 2,262), E = 2,262 × 0,792 = 1,791 sehingga 95% CI = [4,61; 8,19] mmHg. Nilai d_z = 6,40/2,503 = 2,56. Latihan: tafsirkan apakah penurunan 4,61 mmHg (batas bawah selang) sudah bermakna secara klinis.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan koreksi bias meta-analisis untuk desain berpasangan tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 6.B dengan format pelaporan lengkap selang dan ukuran efek.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan secara langsung angka Cohen's d_z dari studi berpasangan dengan Cohen's d dari studi antar-subjek tanpa penyesuaian korelasi.</p>

  </details>

  <details>
  <summary><h3>D. Diagnostik normalitas pada selisih dᵢ, bukan pada X dan Y mentah</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah diagnostik normalitas pada selisih dᵢ, bukan pada X dan Y mentah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan asumsi normalitas secara tepat pada vektor selisih dᵢ = xᵢ − yᵢ alih-alih pada skor awal atau skor akhir secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa uji t berpasangan hanya menuntut Dᵢ mendekati normal</li>
    <li>Kasus di mana X dan Y masing-masing miring atau bimodal tetapi Dᵢ tetap normal simetris</li>
    <li>Deteksi pencilan selisih dᵢ melalui plot Q-Q dan boxplot selisih</li>
    <li>Pemeriksaan efek urutan/kelelahan (carryover effect) dalam rancangan sebelum-sesudah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model mengasumsikan Dᵢ = Xᵢ − Yᵢ ~ N(μ_d, σ_d²); normalitas marginal Xᵢ maupun Yᵢ bukan syarat mutlak — rujukan utama: (Shapiro &amp; Wilk, 1965).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Abaikan pemeriksaan normalitas terpisah atas X dan Y sebagai syarat keputusan utama. 2. Gambar plot Q-Q dan boxplot langsung atas himpunan selisih dᵢ. 3. Periksa apakah selisih ekstrem berasal dari kesalahan input atau efek pengacau waktu. 4. Catat potensi efek urutan bila tidak ada kelompok kontrol paralel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinggi badan 12 pasang ayah-anak memiliki distribusi agak datar jika digabung, namun selisih dᵢ = tinggi_anak − tinggi_ayah sering mendekati lonceng normal. Latihan: sebutkan mengapa efek latihan (practice effect) dapat mengacaukan uji sebelum-sesudah tanpa kelompok kontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif nonparametrik uji peringkat bertanda Wilcoxon diulas di Rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi protokol diagnostik Bab 1 dan Bab 3 pada konteks data berpasangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak memakai uji t berpasangan hanya karena skor sebelum X miring, padahal distribusi selisih dᵢ sangat simetris.</p>

  </details>

  <details>
  <summary><h3>E. Efisiensi relatif desain berpasangan versus desain dua sampel bebas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah efisiensi relatif desain berpasangan versus desain dua sampel bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara kuantitatif keuntungan atau kerugian presisi memakai uji berpasangan dibandingkan dua sampel bebas berdasarkan nilai korelasi r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio varians galat baku antara desain berpasangan dan bebas</li>
    <li>Syarat ρ positif agar pengurangan n pasangan dari 2n−2 menjadi n−1 tetap menguntungkan</li>
    <li>Bahaya kehilangan derajat kebebasan saat ρ ≈ 0 pada n sangat kecil</li>
    <li>Perancangan studi persilangan (crossover) sebagai mitigasi varians antar-subjek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika σ_X = σ_Y = σ, rasio SE_paired² / SE_indep² = (1 − ρ). Jadi korelasi r = 0,80 memangkas varians galat uji menjadi seperlima (reduksi 80%) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung korelasi Pearson r antara X dan Y pada data pilot. 2. Estimasikan penghematan varians (1 − r). 3. Bandingkan penghematan tersebut dengan penalti hilangnya setengah derajat kebebasan pada n kecil. 4. Dokumentasikan alasan pilihan rancangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus tekanan darah 10 pasien (Subbab 6.B), bila diuji keliru sebagai dua sampel bebas maka keragaman antar-pasien masuk ke dalam galat sehingga SE membengkak dan nilai t turun tajam dari 8,085. Latihan: hitung rasio efisiensi bila r = 0,60 dan σ_X = σ_Y.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ukuran sampel multivariat atau daya uji non-sentral secara rinci (cakupan Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian uji rerata (Bab 1–6) dan membuka jalan menuju uji parameter varians pada Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasangkan dua subjek secara acak tanpa dasar variabel pengganggu yang berkorelasi sehingga kehilangan derajat kebebasan tanpa manfaat presisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Khi-Kuadrat Varians Satu Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pengujian varians σ² (atau simpangan baku σ) satu populasi terhadap target σ₀² menggunakan distribusi khi-kuadrat χ²_{n−1}. Dibahas pula ketaksimetrisan daerah kritis, selang kepercayaan varians, dan kerapuhannya bila asumsi normalitas dilanggar (Box, 1953).</p>

  <details>
  <summary><h3>A. Konsep pengujian konsistensi proses dan hipotesis σ² versus σ₀²</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konsep pengujian konsistensi proses dan hipotesis σ² versus σ₀².</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kebutuhan pengendalian mutu, toleransi manufaktur, atau kestabilan alat ukur menjadi pasangan hipotesis satu atau dua sisi mengenai varians σ² dan simpangan baku σ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kestabilan keragaman sering sama pentingnya dengan ketepatan rerata</li>
    <li>Kesetaraan antara hipotesis H₀: σ = σ₀ dan H₀: σ² = σ₀² untuk σ, σ₀ &gt; 0</li>
    <li>Kapan memakai uji sisi kanan (H₁: σ² &gt; σ₀² untuk mendeteksi degradasi presisi)</li>
    <li>Kapan memakai uji sisi kiri (H₁: σ² &lt; σ₀² untuk membuktikan peningkatan konsistensi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H₀: σ² = σ₀² (atau ≤, ≥) melawan H₁: σ² ≠ σ₀² (atau &gt;, &lt;). Karena σ &gt; 0, pengkuadratan bersifat monoton naik sehingga ekuivalen dengan pengujian simpangan baku — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah masalah menyangkut penyebaran (presisi) alih-alih posisi pusat (akurasi). 2. Konversi spesifikasi simpangan baku target σ₀ ke varians target σ₀² dengan satuan kuadrat. 3. Pilih arah H₁ sesuai tujuan teknis sebelum melihat sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik bantalan peluru menargetkan simpangan baku diameter ≤ 0,50 mm, sehingga σ₀² = 0,25 mm². Untuk menguji apakah proses mulai tidak stabil, ditulis H₀: σ² ≤ 0,25 vs H₁: σ² &gt; 0,25. Latihan: rumuskan hipotesis untuk membuktikan metode pengemasan baru lebih seragam daripada simpangan baku lama 2,0 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji khi-kuadrat kecocokan sebaran (goodness-of-fit) maupun uji kebebasan tabel kontingensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji rerata satu sampel (Bab 2–3) dan menjadi dasar sebelum perbandingan dua varians (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan nilai σ₀ saat memasukkan ke rumus statistik uji sehingga mencampur satuan mm dengan mm².</p>

  </details>

  <details>
  <summary><h3>B. Statistik uji χ² = (n−1)s²/σ₀² dan sifat ketaksimetrisan distribusi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah statistik uji χ² = (n−1)s²/σ₀² dan sifat ketaksimetrisan distribusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung statistik uji khi-kuadrat satu sampel dan menentukan dua nilai kritis berbeda χ²_{1−α/2, ν} dan χ²_{α/2, ν} pada uji dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi χ²_hitung = (n−1)s²/σ₀² dan syarat eksak normalitas populasi</li>
    <li>Domain non-negatif [0, ∞) dan kemencengan kanan distribusi χ²_ν</li>
    <li>Mengapa batas kritis kiri dan kanan tidak simetris terhadap ν</li>
    <li>Contoh perhitungan uji satu sisi kanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ² = (n − 1)S² / σ₀² ~ χ²_{n−1} bila X₁, …, Xₙ i.i.d. N(μ, σ₀²). Uji dua sisi menolak H₀ bila χ² ≤ χ²_{1−α/2, n−1} atau χ² ≥ χ²_{α/2, n−1} — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung varians sampel s² (pembagi n−1). 2. Substitusi ke χ² = (n−1)s²/σ₀². 3. Tetapkan ν = n − 1. 4. Ambil nilai kritis dari tabel χ² dengan memperhatikan arah ekor (kiri memakai 1−α, kanan memakai α).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 20 baut (ν = 19) dengan target σ₀² = 0,25 mm² diperoleh s² = 0,38 mm². Maka χ² = 19 × 0,38 / 0,25 = 28,88. Nilai kritis kanan α = 0,05 adalah 30,144, sedangkan nilai-p sisi kanan = 0,0679 (gagal tolak H₀ pada α = 0,05). Latihan: tentukan keputusan bila n = 25 dan s² tetap 0,38 mm².</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan sifat bahwa (n−1)S²/σ² berdistribusi χ²_{n−1} melalui teorema Cochran dikupas di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh numerik inti yang dilanjutkan ke perhitungan selang kepercayaan varians pada Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari nilai kritis kiri untuk α = 0,05 dua sisi dengan tanda minus (−χ²_{0,025}) padahal distribusi χ² tidak pernah negatif.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung nilai-p uji varians satu sisi dan dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung nilai-p uji varians satu sisi dan dua sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai-p eksak untuk uji khi-kuadrat satu sisi maupun menafsirkan konvensi dua ekor sama besar (equal-tailed) pada uji dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan konvensi nilai-p dua sisi: 2·min(P_kiri, P_kanan) pada distribusi tak simetris</li>
    <li>Membaca luas ekor kiri F_{χ²}(χ²) dan ekor kanan 1 − F_{χ²}(χ²)</li>
    <li>Mengapa nilai-p eksak dua sisi tidak dapat dihitung hanya dari jarak ke nilai harapan ν</li>
    <li>Pelaporan transparan metode ekor yang dipakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi kanan: p = 1 − F_{χ²_ν}(χ²). Sisi kiri: p = F_{χ²_ν}(χ²). Dua sisi (equal-tailed): p = 2·min{F_{χ²_ν}(χ²), 1 − F_{χ²_ν}(χ²)} — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kedua luas ekor: p_kiri = P(χ²_ν ≤ χ²_hitung) dan p_kanan = P(χ²_ν ≥ χ²_hitung). 2. Untuk uji satu sisi, pilih ekor sesuai H₁. 3. Untuk dua sisi, gandakan ekor yang lebih kecil (dibatasi maksimum 1,0). 4. Laporkan χ²(ν), nilai-p, dan metode ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan kasus n = 20, ν = 19, χ² = 28,88: p_kanan = 0,0679 dan p_kiri = 0,9321. Nilai-p dua sisi equal-tailed adalah 2 × 0,0679 = 0,1358. Latihan: bila χ²_hitung = 8,20 pada ν = 19, tentukan ekor mana yang dipakai untuk uji dua sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi nilai-p tak bias (likelihood-ratio optimal) untuk uji dua sisi varians berada di luar cakupan buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti prinsip transparansi pelaporan nilai-p dari Subbab 1.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi nilai-p sisi kanan dari 1 dengan asumsi simetri seperti pada kurva normal baku.</p>

  </details>

  <details>
  <summary><h3>D. Selang kepercayaan untuk varians σ² dan simpangan baku σ</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepercayaan untuk varians σ² dan simpangan baku σ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik pertidaksamaan khi-kuadrat untuk menyusun selang kepercayaan (1−α) bagi σ² dan menarik akar kuadrat untuk memperoleh selang bagi σ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan posisi χ²_{α/2} (penyebut batas bawah) dan χ²_{1−α/2} (penyebut batas atas)</li>
    <li>Mengapa titik tengah selang kepercayaan varians bukan s²</li>
    <li>Konversi langsung selang varians ke selang simpangan baku dengan akar kuadrat</li>
    <li>Dualitas dengan uji dua sisi pada taraf α</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI_{1−α}(σ²) = [ (n−1)s² / χ²_{α/2, n−1} , (n−1)s² / χ²_{1−α/2, n−1} ]. CI_{1−α}(σ) adalah akar kuadrat kedua batas tersebut — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dua kuantil kritis: χ²_bawah = χ²_{1−α/2, n−1} dan χ²_atas = χ²_{α/2, n−1}. 2. Bagi (n−1)s² oleh χ²_atas untuk batas bawah dan oleh χ²_bawah untuk batas atas. 3. Tarik akar kuadrat bila diperlukan satuan asli σ. 4. Cek apakah σ₀² terletak di dalam selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 20 (ν = 19), s² = 0,38 mm², kuantil 95% adalah χ²_{0,975;19} = 8,907 dan χ²_{0,025;19} = 32,852. Diperoleh 95% CI(σ²) = [19×0,38/32,852; 19×0,38/8,907] = [0,220; 0,811] mm², atau 95% CI(σ) = [0,469; 0,900] mm. Target 0,25 mm² masih tercakup. Latihan: hitung 90% CI(σ²) untuk data ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Selang prediksi toleransi statistik (tolerance intervals) berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas dualitas selang kepercayaan dari Bab 2–3 ke parameter dispersi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar penyebut sehingga batas bawah menjadi lebih besar daripada batas atas atau memakai bentuk simetris s² ± galat.</p>

  </details>

  <details>
  <summary><h3>E. Kerentanan kritis uji χ² terhadap non-normalitas dan alternatifnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kerentanan kritis uji χ² terhadap non-normalitas dan alternatifnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis ketidakvalidan uji χ² satu varians pada populasi berekor tebal atau miring dan merekomendasikan alternatif resampling bila normalitas gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa asumsi normalitas jauh lebih ketat bagi χ² varians dibanding uji t rerata (Box, 1953)</li>
    <li>Dampak kurtosis berlebih terhadap melebarnya varians sebenarnya dari S²</li>
    <li>Pemeriksaan wajib plot Q-Q dan kurtosis sebelum menerbitkan kesimpulan χ²</li>
    <li>Alternatif praktis saat normalitas gagal (selang bootstrap BCa atau uji tanda variabilitas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio laju galat tipe I membesar ketika kurtosis lebih γ₂ &gt; 0 karena distribusi sejati (n−1)S²/σ² memiliki varians asimtotik 2ν(1 + γ₂/2), bukan 2ν — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu jalankan plot Q-Q normal dan periksa pencilan sebelum uji χ². 2. Hitung kurtosis berlebih g₂ sebagai sinyal peringatan dini. 3. Bila data jelas non-normal (mis. waktu tunggu eksponensial atau ekor berat), jangan percaya nilai-p χ². 4. Laporkan selang kepercayaan berbasis bootstrap sebagai pendamping atau pengganti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika distribusi populasi sebenarnya memiliki ekor tebal seperti t₄ (bukan normal), uji χ² pada α = 0,05 dapat menolak H₀ benar hingga lebih dari 25% waktu meskipun n = 100. Latihan: jelaskan mengapa ukuran sampel besar tidak memperbaiki kerapuhan uji χ² terhadap kurtosis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus iteratif bootstrap BCa secara kode penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan temuan Box (1953) pada Subbab 5.C langsung ke uji satu varians.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sampel besar n ≥ 30 membuat uji varians khi-kuadrat otomatis kebal terhadap kemencengan dan pencilan.</p>

  </details>

  <details>
  <summary><h3>F. Aplikasi kendali toleransi dimensi pada rekayasa dan laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah aplikasi kendali toleransi dimensi pada rekayasa dan laboratorium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun studi mini uji konsistensi varians dari pengukuran instrumen nyata beserta interpretasi teknis bagi tindakan perbaikan proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan batas toleransi spesifikasi (±T) dengan target simpangan baku σ₀</li>
    <li>Memisahkan variasi akibat operator/alat (gauge R&amp;R) dari variasi proses</li>
    <li>Rekomendasi tindak lanjut teknis bila H₀ ditolak ke kanan</li>
    <li>Penulisan ringkasan eksekutif pengendalian keragaman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proses 6-sigma sederhana di dalam rentang spesifikasi ±T, target kasar σ₀ ≈ T/3 (Cp ≈ 1) sehingga varians target σ₀² ≈ (T/3)² — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil minimal 15–30 spesimen acak saat proses berada dalam kendali stabil. 2. Hitung x̄, s², dan periksa normalitas dengan Q-Q plot. 3. Lakukan uji χ² sisi kanan terhadap σ₀². 4. Terjemahkan hasil ke keputusan pemeliharaan atau kalibrasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Toleransi diameter piston adalah ±0,06 mm sehingga target mutu 3-sigma menuntut σ₀ = 0,02 mm (σ₀² = 0,0004 mm²). Uji 25 spesimen dengan s = 0,024 mm menghasilkan χ² = 24 × 0,000576 / 0,0004 = 34,56. Latihan: bandingkan dengan χ²_{0,05;24} = 36,415 dan susun rekomendasi bagi teknisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan indeks kapabilitas Cp/Cpk lengkap dibahas dalam buku pengendalian kualitas (Rumpun 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks teknis bagi perbandingan dua mesin pada Bab 15 dan keputusan teknik Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan data produksi terurut dari satu jam sibuk sebagai sampel acak penuh tanpa memastikan cakupan variasi shift.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Uji F untuk Rasio Dua Varians</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pengujian klasik perbandingan varians dua populasi normal independen menggunakan rasio F = s₁²/s₂². Fokus mencakup penggunaan derajat kebebasan pembilang dan penyebut, penentuan daerah kritis dua sisi, selang kepercayaan rasio σ₁²/σ₂², serta batas penerapannya dibanding uji Brown-Forsythe.</p>

  <details>
  <summary><h3>A. Merumuskan hipotesis rasio varians σ₁²/σ₂² dan statistik uji F</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan hipotesis rasio varians σ₁²/σ₂² dan statistik uji F.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hipotesis perbandingan dua varians dalam bentuk rasio σ₁²/σ₂² = 1 serta menghitung statistik F beserta pasangan derajat kebebasan (ν₁, ν₂).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio parameter θ = σ₁²/σ₂² dan ekuivalensinya dengan selisih nol dalam skala log</li>
    <li>Urutan penentuan pembilang dan penyebut agar sesuai arah uji satu sisi atau praktis</li>
    <li>Hubungan F = (s₁²/σ₁²)/(s₂²/σ₂²) dengan rasio dua variabel khi-kuadrat</li>
    <li>Sifat resiprokal kuantil F_{1−α}(ν₁, ν₂) = 1 / F_α(ν₂, ν₁)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F = s₁² / s₂² ~ F_{n₁−1, n₂−1} di bawah H₀: σ₁² = σ₂² untuk dua sampel independen normal. Sifat resiprokal: F_{1−α/2; ν₁, ν₂} = 1 / F_{α/2; ν₂, ν₁} — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan kelompok 1 sebagai pembilang dan kelompok 2 sebagai penyebut (sering kali varians terbesar ditaruh di pembilang untuk uji dua sisi manual). 2. Hitung F = s₁²/s₂². 3. Catat ν₁ = n₁ − 1 dan ν₂ = n₂ − 1 sesuai urutan pembilang-penyebut. 4. Tentukan nilai kritis dengan tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan Mesin B (n₂ = 15, s₂² = 33,64) terhadap Mesin A (n₁ = 12, s₁² = 10,24): dengan menempatkan varians terbesar di pembilang diperoleh F = 33,64/10,24 = 3,285 pada (ν₁ = 14, ν₂ = 11). Nilai kritis kanan α/2 = 0,025 adalah F_{0,025;14,11} = 3,359. Latihan: hitung rasio terbalik s_A²/s_B² dan cek sifat resiprokalnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan PDF distribusi F tidak dibahas di sini (cakupan Buku 09). Uji F pada tabel ANOVA lebih dari dua kelompok berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan kajian varians satu sampel (Bab 7) dan menyambung dengan kritik ketegaran Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar derajat kebebasan pembilang dan penyebut (ν₁, ν₂) saat membaca tabel F atau menghitung nilai-p.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan daerah kritis dan nilai-p dua sisi maupun satu sisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan daerah kritis dan nilai-p dua sisi maupun satu sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai-p eksak untuk uji F satu sisi dan dua sisi secara teliti tanpa terbalik urutan derajat kebebasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji satu sisi kanan H₁: σ₁² &gt; σ₂² menolak bila F ≥ F_{α; ν₁, ν₂}</li>
    <li>Uji satu sisi kiri H₁: σ₁² &lt; σ₂² menolak bila F ≤ 1 / F_{α; ν₂, ν₁}</li>
    <li>Prosedur dua sisi equal-tailed p = 2·min(P_kiri, P_kanan)</li>
    <li>Evaluasi contoh batas di dekat taraf α = 0,05</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H₁: σ₁² ≠ σ₂², tolak H₀ bila F ≥ F_{α/2; ν₁, ν₂} atau F ≤ F_{1−α/2; ν₁, ν₂} — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung statistik F_hitung dan kedua ekor F_{ν₁, ν₂}. 2. Untuk satu sisi, cocokkan ekor dengan arah H₁. 3. Untuk dua sisi, kalikan ekor terkecil dengan 2 (dibatasi 1,0). 4. Laporkan F(ν₁, ν₂) = ..., p = ... secara eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Mesin B vs A (F = 3,285; ν₁ = 14, ν₂ = 11), p_kanan = 0,02704 sehingga p_dua_sisi = 2 × 0,02704 = 0,0541. Pada α = 0,05, H₀ gagal ditolak secara tipis meski rasio varians tampak lebih dari tiga kali lipat. Latihan: hitung keputusan bila diuji satu sisi dengan H₁: σ_B² &gt; σ_A².</p>

  <h4>Batas Cakupan</h4>
  <p>Uji rasio varians sampel berpasangan (Morgan-Pitman) bukan bagian dari subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan perbandingan numerik langsung terhadap hasil uji Welch Bab 4 yang menggunakan data serupa.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kuantil α (bukan α/2) ketika menaruh varians terbesar di pembilang pada uji dua sisi.</p>

  </details>

  <details>
  <summary><h3>C. Selang kepercayaan untuk rasio varians σ₁²/σ₂² dan rasio σ₁/σ₂</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepercayaan untuk rasio varians σ₁²/σ₂² dan rasio σ₁/σ₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang kepercayaan (1−α) bagi rasio dua varians dan rasio dua simpangan baku serta menilai apakah angka 1 tercakup di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi ringkas pembalikan pertidaksamaan (s₁²/s₂²)/(σ₁²/σ₂²) ~ F_{ν₁, ν₂}</li>
    <li>Batas bawah memakai F_{α/2; ν₁, ν₂} dan batas atas memakai F_{α/2; ν₂, ν₁}</li>
    <li>Akar kuadrat batas untuk memperoleh selang rasio simpangan baku σ₁/σ₂</li>
    <li>Interpretasi praktis bila selang sangat lebar pada n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI_{1−α}(σ₁²/σ₂²) = [ (s₁²/s₂²) / F_{α/2; ν₁, ν₂} , (s₁²/s₂²) · F_{α/2; ν₂, ν₁} ] — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio titik r = s₁²/s₂². 2. Ambil F_atas = F_{α/2; ν₁, ν₂} dan F_balik = F_{α/2; ν₂, ν₁}. 3. Hitung batas bawah r / F_atas dan batas atas r · F_balik. 4. Cek apakah angka 1 berada di dalam selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Mesin B (n = 15, s² = 33,64) vs A (n = 12, s² = 10,24): r = 3,285, F_{0,025;14,11} = 3,359, F_{0,025;11,14} = 3,139. Maka 95% CI(σ_B²/σ_A²) = [0,978; 10,31] — sangat lebar karena n kecil dan masih memuat 1. Latihan: tarik akar kuadrat untuk memperoleh 95% CI(σ_B/σ_A).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi selang rasio varians berbasis bootstrap atau Fieller.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dualitas uji dua sisi dan selang kepercayaan pada rasio dispersi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan F_{α/2; ν₁, ν₂} yang sama untuk pengali batas atas maupun pembagi batas bawah (mengabaikan pertukaran ν₁ dan ν₂).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan uji F klasik versus Brown-Forsythe pada data nyata</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbandingan uji F klasik versus Brown-Forsythe pada data nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kestabilan uji F dan Brown-Forsythe ketika data berdistribusi normal versus ketika data memiliki kemencengan atau pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan statistik dasar: rasio kuadrat deviasi (F) vs selisih rerata deviasi mutlak terhadap median (Brown-Forsythe)</li>
    <li>Skenario di mana uji F memberi positif palsu akibat satu pencilan ekstrem</li>
    <li>Panduan praktis memilih uji berdasarkan pemeriksaan plot Q-Q</li>
    <li>Keuntungan melaporkan rasio simpangan baku deskriptif berdampingan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data normal murni, uji F sedikit lebih berdaya daripada Brown-Forsythe. Pada distribusi menceng atau ekor tebal, Brown-Forsythe menjaga α aktual dekat nilai nominal (Brown &amp; Forsythe, 1974).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa normalitas masing-masing kelompok via plot Q-Q. 2. Bila keduanya sangat normal tanpa pencilan, uji F dapat dipertimbangkan. 3. Bila terdapat indikasi ekor tebal atau kemencengan, utamakan Brown-Forsythe. 4. Bandingkan keputusan keduanya sebagai uji sensitivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu observasi rusak pada kelompok A yang nilainya melompat 4 simpangan baku dapat melipatgandakan s_A² sehingga uji F langsung menolak H₀: σ₁² = σ₂², sedangkan Brown-Forsythe berbasis median jauh lebih stabil. Latihan: susun satu tabel perbandingan 3 baris (F, Levene, Brown-Forsythe) berdasar ketahanan non-normalitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kesamaan varians multivariat atau lebih dari dua kelompok secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pembahasan Bab 5 (Brown-Forsythe) dan Subbab 8.A–8.C (uji F).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak saran mengganti uji F dengan Brown-Forsythe padahal plot Q-Q menunjukkan ekor panjang nyata.</p>

  </details>

  <details>
  <summary><h3>E. Kapan perbandingan dua varians tidak boleh dijadikan gerbang uji t</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapan perbandingan dua varians tidak boleh dijadikan gerbang uji t.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menegakkan pemisahan tegas antara tujuan ilmiah membandingkan keragaman dan prauji mekanis sebelum memilih uji t dua sampel bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa tujuan riset varians membutuhkan desain ukuran sampel besar tersendiri</li>
    <li>Pengingat bahwa pada n = 15 rasio varians 3,29 saja masih bisa memberi p &gt; 0,05</li>
    <li>Ringkasan aturan operasional Delacre et al. (2017) untuk perbandingan rerata</li>
    <li>Penerapan dalam kendali kualitas dua mesin atau dua laboratorium uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan [0,978; 10,31] pada Subbab 8.C membuktikan betapa rendahnya presisi uji F pada n = 12 dan n = 15; kegagalan menolak H₀ tidak berarti σ₁² = σ₂² — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan apakah perbedaan varians memang pertanyaan penelitian utama. 2. Jika bukan (hanya ingin menguji μ₁ − μ₂), lompati uji F dan jalankan Welch t langsung. 3. Jika memang pertanyaan utama, rencanakan n jauh lebih besar atau laporkan lebar selang rasio varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua laboratorium penguji kadar air sama-sama akurat pada rerata, tetapi laboratorium 2 memiliki varians tiga kali lebih besar. Jika hanya menggunakan n = 12 dan 15, uji F bisa gagal mendeteksi masalah presisi tersebut. Latihan: jelaskan mengapa selang [0,978; 10,31] mengindikasikan kebutuhan data tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis ukuran sampel eksak berbasis rasio varians F berada pada domain Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian konstruksi teori uji parametrik (Bab 1–8) dan menyiapkan pohon keputusan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil F tidak signifikan (p = 0,054) sebagai pembenaran tunggal untuk memakai Student t pooled.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Strategi Memilih Uji yang Tepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh uji pada Bab 2 hingga Bab 8 ke dalam satu alur keputusan logis berbasis struktur desain, parameter target, ketersediaan σ, dan kondisi asumsi data. Pembaca dilatih mengenali sinyal kunci soal maupun data lapangan tanpa menghafal rumus secara terpisah.</p>

  <details>
  <summary><h3>A. Pohon keputusan berdasarkan jumlah sampel dan ketergantungan unit</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pohon keputusan berdasarkan jumlah sampel dan ketergantungan unit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara cepat cabang satu sampel, dua sampel bebas, dan dua sampel berpasangan melalui struktur pengumpulan data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan gerbang 1: apakah target parameter adalah lokasi (μ) atau dispersi (σ²)?</li>
    <li>Pertanyaan gerbang 2: satu kelompok atau dua kelompok?</li>
    <li>Pertanyaan gerbang 3: apakah setiap pengamatan di kelompok 1 memiliki pasangan unik di kelompok 2?</li>
    <li>Identifikasi jebakan desain berpasangan terselubung (mis. dua pengukuran pada spesimen sama)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur indeks: 1-sampel {xᵢ}; 2-bebas {x₁ᵢ} dan {x₂ⱼ} dengan i, j tidak berkorespondensi; 2-berpasangan {(xᵢ, yᵢ)} terindeks bersama oleh i = 1, …, n — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan parameter target (μ atau σ²). 2. Gambar skema pasangan data. 3. Jika satu subjek diukur dua kali atau objek kembar, arahkan ke jalur berpasangan. 4. Jika berbeda subjek/batch tanpa kaitan, arahkan ke jalur bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran waktu tempuh lari 100 m oleh 20 atlet dengan sepatu lama dan sepatu baru termasuk berpasangan, sedangkan perbandingan 20 atlet pria dan 20 atlet wanita termasuk dua sampel bebas. Latihan: klasifikasikan kasus uji kadar timbal di hulu dan hilir 15 sungai pada musim yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rancangan klaster bertingkat (multilevel) atau desain ≥ 3 kelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesiskan klasifikasi desain Bab 1, Bab 4, dan Bab 6 ke dalam peta alur terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kelompok pasti bebas hanya karena datanya disimpan dalam dua kolom berbeda pada lembar sebar.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan uji berdasarkan pengetahuan σ dan kondisi varians</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan uji berdasarkan pengetahuan σ dan kondisi varians.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara presisi antara uji Z, Student t satu sampel, Welch t, pooled t, χ², F, dan Brown-Forsythe sesuai kondisi parameter gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria ketat memakai uji Z satu sampel (hanya bila σ benar-benar diketahui)</li>
    <li>Mengapa Welch t menjadi pilihan bawaan untuk dua sampel bebas</li>
    <li>Pilihan χ² satu sampel (dengan syarat normalitas) untuk satu varians</li>
    <li>Pilihan Brown-Forsythe versus F untuk perbandingan dua varians</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta: (μ, 1-sampel, σ diketahui) → Z; (μ, 1-sampel, σ tak diketahui) → t; (μ, berpasangan) → t berpasangan; (μ, 2-bebas) → Welch t; (σ², 1-sampel) → χ²; (σ², 2-bebas) → Brown-Forsythe / F — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan asal angka σ (standar eksternal vs dihitung dari sampel kini). 2. Untuk 2-bebas rerata, pilih Welch t kecuali ada alasan kuat homoskedastisitas teoretis. 3. Untuk varians, periksa plot Q-Q sebelum memilih χ² atau F. 4. Catat justifikasi pemilihan secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus uji klaim rata-rata daya tahan lampu (σ = 50 jam dari standar pabrik, n = 40) memakai uji Z; kasus uji klaim rata-rata dari 18 sampel dengan s = 48 jam memakai uji t. Latihan: pilih uji untuk membandingkan konsistensi suhu dua inkubator yang datanya menceng ke kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian proporsi satu atau dua sampel dialihkan sepenuhnya ke Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan operasional bagi Bab 11 (Tabel Peta Uji) dan Bab 13–14 (Latihan Campuran).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih uji t pooled karena 'ingin nilai derajat kebebasan lebih besar' tanpa memvalidasi kesamaan varians.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali kata kunci redaksional soal dan terjemahan ke model formal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali kata kunci redaksional soal dan terjemahan ke model formal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstraksi informasi tersembunyi dari narasi masalah dunia nyata menjadi parameter, arah uji, dan asumsi yang siap dihitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan frasa 'berbeda' (≠), 'meningkat/melebihi' (&gt;), dan 'menurun/kurang dari' (&lt;)</li>
    <li>Menangkap makna kata 'konsisten', 'seragam', 'stabil', 'ragam' sebagai sinyal uji varians</li>
    <li>Membedakan 'sebelum-sesudah', 'masing-masing diuji dua kali', 'kembar' sebagai sinyal berpasangan</li>
    <li>Mewaspadai angka pengalih yang tidak dibutuhkan dalam rumus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kamus cepat: 'rata-rata/rerata' → μ; 'varians/keragaman/simpangan baku' → σ²/σ; 'lebih presisi' → σ₁² &lt; σ₂²; 'minimal/paling tidak' → batas nol ≤ atau ≥ — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Garis bawahi besaran yang ditanyakan dan satuannya. 2. Identifikasi kata penunjuk arah uji. 3. Tentukan apakah kata kunci mengarah ke pusat (μ) atau sebaran (σ²). 4. Tulis daftar diketahui sebelum membuka rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat 'Apakah metode baru mengurangi variasi waktu perakitan dibanding metode lama?' merujuk pada uji varians dua sampel satu sisi kiri (H₁: σ_baru² &lt; σ_lama²), bukan uji rerata. Latihan: terjemahkan kalimat 'apakah ada perubahan kadar gula setelah diet 4 minggu?' ke desain dan H₀/H₁.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada soal parametrik rerata dan varians; narasi pengujian hipotesis proporsi dan khi-kuadrat kategori tidak masuk.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca mengatasi hambatan terjemahan soal cerita menuju Bab 15 dan Bab 18 (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai uji rerata setiap kali membaca soal perbandingan dua kelompok padahal kata kuncinya 'lebih konsisten'.</p>

  </details>

  <details>
  <summary><h3>D. Menilai kesesuaian asumsi sebelum mengeksekusi pilihan uji</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai kesesuaian asumsi sebelum mengeksekusi pilihan uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit singkat 4 poin (independensi, skala ukur, normalitas/pencilan, kesamaan varians) sebelum mengesahkan pilihan statistik uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala data minimum interval/rasio untuk parameter μ dan σ²</li>
    <li>Dampak data ordinal (skala Likert tunggal) terhadap makna rerata</li>
    <li>Penanganan cepat saat terdeteksi pelanggaran berat normalitas pada sampel kecil</li>
    <li>Dokumentasi keterbatasan bila uji parametrik tetap dijalankan sebagai hampiran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang asumsi: (1) skala interval/rasio; (2) pengamatan/pasangan independen; (3) bentuk distribusi/residu wajar; (4) tidak ada kesalahan pencatatan pencilan — rujukan utama: (Shapiro &amp; Wilk, 1965).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek skala pengukuran variabel utama. 2. Cek independensi unit sampel. 3. Periksa grafik distribusi awal (boxplot dan Q-Q). 4. Jika asumsi berat gagal, alihkan ke transformasi atau metode nonparametrik/bootstrap di luar modul ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skor kepuasan 1–5 yang sangat menumpuk di angka 5 pada n = 12 tidak cocok untuk uji χ² varians. Sebaliknya, kadar hemoglobin (g/dL) pada 30 pasien terpisah cocok diuji dengan Welch t. Latihan: sebutkan mengapa data lama hidup pasien yang tersensor kanan tidak boleh langsung dimasukkan ke uji t.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail uji nonparametrik peringkat (Wilcoxon, Mann-Whitney, Kruskal-Wallis) berada di Rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar kendali mutu asumsi sepanjang Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan uji parametrik terhadap kode kategori (mis. 1 = merah, 2 = biru, 3 = hijau) karena terlihat seperti angka.</p>

  </details>

  <details>
  <summary><h3>E. Latihan diagnostik pemilihan uji dari delapan skenario lintas disiplin</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan diagnostik pemilihan uji dari delapan skenario lintas disiplin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji yang tepat, menuliskan pasangan H₀/H₁, derajat kebebasan, serta asumsi utama untuk berbagai skenario nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario manufaktur, farmasi, pendidikan, komputer, lingkungan, dan psikologi</li>
    <li>Latihan membedakan uji rerata vs varians dalam konteks aplikasi serupa</li>
    <li>Koreksi mandiri kesalahan umum pemilihan uji</li>
    <li>Alasan singkat mengapa pilihan alternatif ditolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format jawaban baku per skenario: [Desain] | [Parameter] | [Uji] | [H₀ vs H₁] | [ν] | [Asumsi kritis] — rujukan utama: (Shapiro &amp; Wilk, 1965).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca tiap skenario tanpa melihat rumus. 2. Lengkapi keenam kotak format jawaban baku. 3. Bandingkan alasan mengapa alternatif lain tidak tepat. 4. Simpan sebagai portofolio latihan mandiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario contoh: 'Waktu muat halaman situs diuji sebelum dan sesudah kompresi gambar pada 25 halaman sama.' Jawaban: [2-berpasangan] | [μ_d] | [t berpasangan] | [H₀: μ_d ≤ 0 vs H₁: μ_d &gt; 0] | [ν = 24] | [selisih normal, antar-halaman bebas]. Latihan: kerjakan serupa untuk uji kestabilan dua timbangan laboratorium.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kunci jawaban panjang penuh (latihan perhitungan numerik ditempatkan di Bab 13 dan Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengarahkan pembaca pada efisiensi hitungan manual di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyebut 'uji t' tanpa merinci satu sampel, dua sampel bebas Welch/pooled, atau berpasangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teknik Perhitungan Ringkas dan Verifikasi Manual</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan ketangkasan menghitung statistik uji Z, t, χ², dan F secara rapi, meminimalkan galat pembulatan antara, serta melakukan pemeriksaan kewajaran (sanity check) hasil keluaran perangkat lunak statistik.</p>

  <details>
  <summary><h3>A. Pengorganisasian tabel hitung antara untuk data mentah dan ringkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengorganisasian tabel hitung antara untuk data mentah dan ringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar kerja terstruktur yang memisahkan input mentah, jumlah kuadrat deviasi, galat baku, dan statistik akhir sehingga mudah diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manfaat memakai rumus terpusat ∑(xᵢ − x̄)² untuk stabilitas numerik</li>
    <li>Pengurangan bias pembatalan angka besar (catastrophic cancellation) pada rumus pintas ∑xᵢ² − (∑xᵢ)²/n</li>
    <li>Pencatatan presisi penuh selama tahap antara</li>
    <li>Template lima baris untuk mendokumentasikan setiap uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S² = [∑(xᵢ − x̄)²] / (n − 1). Bila xᵢ bernilai besar seperti 100001, 100002, 100003, menggeser asal yᵢ = xᵢ − 100000 menjaga ketelitian angka penting — penekanan stabilitas hitung numerik; pelaporan hasil akhir mengikuti (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis data terurut atau berkolom beserta indeks i. 2. Geser konstanta bila angka awal sangat besar. 3. Hitung x̄ dan deviasi (xᵢ − x̄), cek bahwa jumlah deviasi = 0. 4. Kuadratkan deviasi dan jumlahkan untuk mendapat s².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data [10001, 10002, 10003] memiliki y = [1, 2, 3], ȳ = 2, ∑(yᵢ − ȳ)² = 2, sehingga s² = 1,0 tanpa risiko kehilangan digit di kalkulator biasa. Latihan: hitung s² bagi [500,4; 500,6; 500,8; 500,2] memakai teknik pergeseran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi algoritma Welford satu-lintasan dalam bahasa pemrograman C/Python.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca mengerjakan soal hitungan tangan di Bab 13–15 secara akurat.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan x̄ atau s² menjadi 1–2 digit di langkah awal lalu mengkuadratkannya sehingga galat akhir melenceng jauh.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir orde besaran galat baku dan statistik uji tanpa kalkulator</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menaksir orde besaran galat baku dan statistik uji tanpa kalkulator.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan aproksimasi mental cepat untuk memeriksa apakah hasil hitung kalkulator atau perangkat lunak masuk akal secara orde besaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan cepat rentang (range rule): s ≈ rentang / 4 untuk sampel sedang normal</li>
    <li>Pembagian cepat dengan √n melalui kuadrat terdekat</li>
    <li>Menilai kewajaran |t| terhadap selisih relatif (x̄ − μ₀)/s</li>
    <li>Deteksi cepat salah ketik koma desimal atau lupa akar kuadrat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran kasar: s ≈ (x_maks − x_min)/4 (untuk n ≈ 15–50 normal); SE ≈ s/√n; t ≈ (x̄ − μ₀)/SE — rujukan kontekstual pelaporan kewajaran angka: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir s dari seperempat rentang data. 2. Bagi s dengan √n yang dibulatkan terdekat. 3. Bagi selisih rerata dengan SE taksiran. 4. Bila hasil software berbeda lebih dari faktor 2–3, curigai salah input atau salah uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 16 baterai berkisar 9,5–13,8 jam (rentang 4,3). Taksiran s ≈ 4,3/4 = 1,08 jam; √16 = 4; SE ≈ 0,27; selisih −0,55 jam memberi t ≈ −2,0. Cocok sempurna dengan hasil eksak −2,037 (Subbab 3.B). Latihan: taksir SE dan t cepat untuk n = 25, rentang = 20, x̄ − μ₀ = 2,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai sebagai pemeriksa kewajaran, tidak pernah menggantikan perhitungan eksak untuk laporan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan sebagai jaring pengaman bagi latihan perhitungan Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima langsung angka t = −25,4 dari salah ketik satuan (meter vs sentimeter) tanpa mengecek kewajaran.</p>

  </details>

  <details>
  <summary><h3>C. Membaca tabel kritis Z, t, χ², dan F dengan interpolasi aman</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca tabel kritis Z, t, χ², dan F dengan interpolasi aman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak nilai kritis saat derajat kebebasan tidak tercetak persis di tabel dengan memilih arah konservatif yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan konservatif tabel t: pilih derajat kebebasan lebih kecil yang tercetak (membulatkan ke bawah)</li>
    <li>Aturan konservatif tabel χ² dan F untuk batas atas maupun bawah</li>
    <li>Interpolasi linier sederhana pada ν besar sebagai hampiran</li>
    <li>Kapan wajib beralih ke fungsi kuantil perangkat lunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena t_{α/2, ν} menurun monoton terhadap ν, untuk ν = 22,53 antara ν = 22 (2,074) dan ν = 23 (2,069), pembulatan ke bawah ke ν = 22 memberi batas aman — rujukan utama: (Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan dua nilai ν terdekat di tabel. 2. Untuk batas tolak luar (t, χ² atas, F atas), pilih baris yang memberi nilai kritis sedikit lebih besar agar tidak meningkatkan α. 3. Catat apakah pembulatan atau interpolasi dilakukan. 4. Verifikasi dengan fungsi digital bila tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus Welch ν_W = 22,53 (Subbab 4.C), nilai eksak t_{0,025;22,53} = 2,071; pembulatan ke bawah ke ν = 22 memberi 2,074 (perbedaan hanya 0,003). Latihan: cari nilai aman tabel untuk ν_W = 15,27.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan pustaka perangkat lunak tingkat lanjut tidak dirinci baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang langkah penentuan daerah kritis pada Bab 3, 4, 7, dan 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan interpolasi linier tanpa memperhatikan bahwa nilai kritis t berubah sangat melengkung pada ν kecil (1–10).</p>

  </details>

  <details>
  <summary><h3>D. Aturan pembulatan akhir dan pelaporan angka bermakna</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan pembulatan akhir dan pelaporan angka bermakna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konvensi pembulatan statistik yang konsisten pada x̄, s, statistik uji, nilai-p, dan selang kepercayaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rerata dan selang kepercayaan umumnya 1–2 desimal lebih rinci daripada data asli</li>
    <li>Statistik Z, t, χ², F lazim dilaporkan 2–3 angka desimal</li>
    <li>Nilai-p dilaporkan 3–4 desimal, dan untuk p &lt; 0,0001 ditulis &lt; 0,001 atau notasi ilmiah (hindari menulis p = 0,000)</li>
    <li>Konsistensi pemisah desimal koma pada naskah Bahasa Indonesia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak pernah menulis p = 0 atau p = 0,0000 karena distribusi kontinu menghasilkan P(T = ∞) = 0; tulis p &lt; 0,001 — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan presisi penuh di memori hitung hingga tahap terakhir. 2. Bulatkan statistik uji ke 2–3 desimal. 3. Bulatkan nilai-p ke 3–4 desimal atau '&lt; 0,001'. 4. Cantumkan satuan fisik pada x̄, s, dan selang kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil p = 2,0347 × 10⁻⁵ (Subbab 6.B) dilaporkan sebagai p &lt; 0,001 (atau 2,03 × 10⁻⁵ untuk presisi ilmiah), bukan p = 0,000. Latihan: rapikan format laporan 't=5.9006703, p=0.00000307, CI=[4.6933, 9.7066]' sesuai standar Bahasa Indonesia.</p>

  <h4>Batas Cakupan</h4>
  <p>Format sitasi editorial penuh seperti APA edisi 7 hanya diambil bagian statistik angkanya.</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan standar gaya pelaporan untuk kajian kasus Bab 15 dan Bab 18 (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan 8 angka di belakang koma pada data yang alat ukurnya hanya akurat sampai 1 desimal.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa ulang keluaran perangkat lunak statistik melalui uji silang</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa ulang keluaran perangkat lunak statistik melalui uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah perangkat lunak statistik menjalankan uji yang benar (Welch vs Student, dua sisi vs satu sisi, urutan pengurangan kelompok).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek derajat kebebasan di output (bilangan pecahan menandakan Welch t)</li>
    <li>Mengecek tanda selisih rerata terhadap urutan kategori alfabetis otomatis</li>
    <li>Memastikan fungsi tidak mencampur opsi paired=True/False atau var.equal=True/False</li>
    <li>Mencocokkan ulang SE dan CI secara manual dari angka ringkas output</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada output perangkat lunak: jika tertulis df = 22,53 maka uji Welch aktif; jika df = 25 (untuk n₁=12, n₂=15) maka uji Student pooled aktif — rujukan utama: (Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa label nama uji dan opsi varians di header output. 2. Cek nilai df untuk membedakan Welch, pooled, atau berpasangan. 3. Hitung ulang t = selisih/SE dari output untuk memastikan tanda benar. 4. Cek apakah p yang tercetak dua sisi atau satu sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R, `t.test(x, y)` secara bawaan menjalankan Welch (`var.equal=FALSE`), sedangkan di beberapa perangkat lunak lama bawaannya adalah Student pooled. Memeriksa df langsung menghindari salah tafsir. Latihan: hitung balik selisih/SE bila output menampilkan diff = −1,94 dan SE = 0,276.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan seluruh menu perangkat lunak komersial seperti SPSS/SAS/Minitab secara tangkapan layar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani perhitungan manual ke penggunaan perangkat lunak di dunia kerja (Bab 17–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai-p pertama yang muncul di layar tanpa memeriksa apakah perangkat lunak mengurutkan nama kelompok secara alfabetis terbalik.</p>

  </details>

  <details>
  <summary><h3>F. Membangun lembar verifikasi audit hitung lima langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun lembar verifikasi audit hitung lima langkah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai daftar periksa ringkas lima langkah untuk memastikan bebas salah hitung sebelum menyerahkan hasil uji ke laporan resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Cek unit dan jumlah sampel n₁, n₂</li>
    <li>Langkah 2: Cek arah H₁ dan tanda selisih</li>
    <li>Langkah 3: Cek jenis SE dan derajat kebebasan ν</li>
    <li>Langkah 4: Cek konsistensi uji vs selang kepercayaan</li>
    <li>Langkah 5: Cek kewajaran satuan dan batas asumsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi logis wajib: H₀ ditolak dua sisi pada α ⇔ nilai hipotesis nol ∉ CI_{1−α} dua sisi — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi n dan missing values. 2. Cek tanda statistik terhadap x̄₁ − x̄₂. 3. Verifikasi ν sesuai jenis uji. 4. Cek apakah nilai nol berada di luar CI saat p &lt; α. 5. Tandatangani catatan audit hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila laporan menulis p = 0,02 (dua sisi α = 0,05) namun 95% CI = [−0,5; 4,1] masih memuat 0, pasti terdapat kesalahan di salah satu angka (mis. CI memakai t satu sisi atau rumus salah). Latihan: periksa sebuah laporan uji fiktif yang tidak konsisten antara t dan nilai-p.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan diringkas dalam matriks Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keluaran sudah pasti benar karena tidak ada pesan galat (error) di layar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Matriks Peta Uji Rata-rata dan Varians</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tabel referensi cepat terstruktur yang merangkum seluruh uji parametrik Buku 16 — parameter, rumus statistik, derajat kebebasan, asumsi kritis, selang kepercayaan, serta ukuran efek — sehingga dapat dipakai langsung sebagai pegangan meja kerja.</p>

  <details>
  <summary><h3>A. Matriks spesifikasi keadaan desain dan parameter target</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah matriks spesifikasi keadaan desain dan parameter target.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan mengisi kolom kondisi desain (jumlah kelompok, hubungan unit, parameter, status σ) secara sistematis tanpa ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksonomi enam baris utama matriks uji (Z, t-1, Welch, Pooled, Paired, χ², F)</li>
    <li>Pemetaan parameter populasi (μ, μ₁−μ₂, μ_d, σ², σ₁²/σ₂²)</li>
    <li>Penandaan kondisi wajib versus kondisi opsional tiap baris</li>
    <li>Pemberian kode warna/simbol kesiapan asumsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom inti matriks: [Kode Uji] | [Desain] | [Parameter] | [Statistik Uji] | [Sebaran &amp; ν] | [Asumsi Utama] — rujukan utama: (Welch, 1947; Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan baris matriks yang sesuai parameter target. 2. Verifikasi setiap prasyarat pada kolom desain sebelum melanjutkan ke kolom kanan. 3. Catat bila terdapat kondisi batas yang mengalihkan baris (mis. σ tak diketahui).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris U3 (Uji t Welch): Desain = 2 bebas | Parameter = μ₁ − μ₂ | Statistik = (x̄₁−x̄₂)/√(s₁²/n₁+s₂²/n₂) | ν = Welch-Satterthwaite | Asumsi = independen, normal per kelompok atau n cukup. Latihan: lengkapi baris matriks untuk uji t satu sampel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan baris uji proporsi (Buku 17) maupun uji nonparametrik (Rumpun 07) agar matriks tetap fokus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan isi Bab 2–9 ke dalam satu referensi terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom asumsi dari tabel ringkas sehingga pembaca memakai rumus di luar domain berlakunya.</p>

  </details>

  <details>
  <summary><h3>B. Matriks pasangan rumus statistik, derajat kebebasan, dan sebaran</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah matriks pasangan rumus statistik, derajat kebebasan, dan sebaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan secara presisi tiap rumus statistik uji dengan sebaran acuan dan derajat kebebasan yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi pembilang, penyebut, dan distribusi acuan di tiap uji</li>
    <li>Ringkasan perbandingan ν_pooled = n₁+n₂−2 vs ν_Welch vs ν_paired = n−1</li>
    <li>Pencatatan rentang domain statistik uji (ℝ untuk Z/t, [0,∞) untuk χ²/F)</li>
    <li>Peringatan cepat mengenai rumus salah kaprah yang sering tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan ν: Z (∞); t 1-sampel (n−1); t berpasangan (n−1); t pooled (n₁+n₂−2); t Welch (min(n₁−1,n₂−1) ≤ ν_W ≤ n₁+n₂−2); χ² (n−1); F (n₁−1, n₂−1) — rujukan utama: (Satterthwaite, 1946; Welch, 1947).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan setiap statistik uji di matriks disertai rumus ν eksplisit. 2. Gunakan batas rentang ν_W sebagai pemeriksa cepat saat menghitung Welch. 3. Cek kesesuaian domain statistik terhadap daerah kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n₁ = 12 dan n₂ = 15, batas yang mungkin untuk ν_W selalu berada di antara min(11,14) = 11 dan 11+14 = 25. Hasil terhitung ν_W = 22,53 lolos pemeriksaan batas ini. Latihan: tentukan rentang batas ν_W bila n₁ = 8 dan n₂ = 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat formula uji multivariat Hotelling T².</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat cek cepat bagi latihan Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ν_W bisa melampaui n₁ + n₂ − 2 atau lebih kecil dari min(n₁−1, n₂−1).</p>

  </details>

  <details>
  <summary><h3>C. Matriks selang kepercayaan dan ukuran efek yang bersesuaian</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah matriks selang kepercayaan dan ukuran efek yang bersesuaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan setiap uji hipotesis dengan rumus selang kepercayaan (1−α) dan ukuran efek praktis yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan CI untuk Z, t-1, Welch, berpasangan, χ², dan F</li>
    <li>Pasangan ukuran efek: Cohen's d (1-sampel), Hedges' g (2-bebas), d_z (berpasangan), rasio σ₁/σ₂ (varians)</li>
    <li>Aturan konsistensi penyebut ukuran efek</li>
    <li>Mengapa uji varians melaporkan rasio simpangan baku selain nilai-p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua sampel bebas, laporkan selisih mentah (x̄₁ − x̄₂), 95% CI, dan Hedges' g; untuk varians, laporkan rasio s₁/s₂ dan 95% CI(σ₁²/σ₂²) — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil baris uji yang telah dipilih di Subbab 11.A. 2. Pasangkan langsung dengan kolom CI dan ukuran efek di sebelahnya. 3. Pastikan satuan asli tercantum pada CI, sementara ukuran efek terstandar bersifat bebas satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi pengajaran Bab 18, keluaran dipasangkan rapi: t Welch, 95% CI selisih skor ujian (poin), dan Cohen's d / Hedges' g (bebas satuan). Latihan: lengkapi kolom CI dan ukuran efek untuk uji t berpasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi ukuran efek ke odds ratio atau korelasi titik-biserial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip pelaporan ASA (Subbab 1.D) ke format meja kerja siap pakai.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur ukuran efek d dari satu penelitian dengan skala skor berbeda tanpa menjelaskan apakah pembakunya s_p atau s_d.</p>

  </details>

  <details>
  <summary><h3>D. Contoh pengisian penuh matriks pada tiga kasus berbeda</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah contoh pengisian penuh matriks pada tiga kasus berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendemonstrasikan pengisian matriks lengkap dari hulu ke hilir untuk tiga kasus: satu sampel t, dua sampel Welch, dan satu sampel χ².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian kolom input, keputusan uji, nilai-p, CI, ukuran efek, dan catatan asumsi</li>
    <li>Format catatan pemeriksaan visual normalitas</li>
    <li>Penentuan simpulan operasional singkat dalam satu kalimat</li>
    <li>Pengecekan kesesuaian antar-kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi wajib: tanda selisih pada x̄ − μ₀ = tanda t_hitung = arah efek pada d — rujukan utama: (Student, 1908; Welch, 1947).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil satu kasus nyata dari Bab 3, Bab 4, dan Bab 7. 2. Isi seluruh kolom matriks dari kiri ke kanan. 3. Periksa silang tanda, nilai-p, dan cakupan CI. 4. Tulis kalimat simpulan akhir yang langsung menjawab pertanyaan bisnis/riset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris lengkap Tegangan Kawat Baja: [t-1] | [n=10, x̄=412,5 MPa, s=6,8 MPa, μ₀=410,0 MPa] | [t(9)=1,163] | [p=0,275 dua sisi] | [95% CI: 407,6–417,4 MPa] | [d=0,37] | [Gagal tolak H₀ dua sisi]. Latihan: isi baris serupa untuk kasus Katalis X vs Y.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya tiga contoh pengisian; dua puluh kasus latihan lanjutan ada di Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan aplikasi nyata matriks Subbab 11.A–11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi kolom simpulan dengan kalimat kabur seperti 'signifikan' tanpa menyebut arah selisih dan besarnya parameter.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa keterbatasan matriks dan rujukan lintas buku</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa keterbatasan matriks dan rujukan lintas buku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui kapan suatu kasus berada di luar cakupan matriks Buku 16 dan mengarahkannya ke buku lain yang tepat dalam seri Statistika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah: data ordinal/kategorik/proporsi → Buku 17 atau Rumpun 07</li>
    <li>Batas atas: ≥ 3 kelompok (ANOVA) → Rumpun 06</li>
    <li>Batas teori: penurunan distribusi sampling → Buku 09</li>
    <li>Batas perencanaan: daya uji &amp; ukuran sampel → Buku 15</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pengalihan: bila jumlah kelompok k ≥ 3, jangan melakukan banyak uji t berpasangan tanpa koreksi karena inflasi kesalahan tipe I 1 − (1 − α)^m — rujukan utama: (Box, 1953; Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan masalah dengan batas cakupan Buku 16. 2. Bila jumlah kelompok k ≥ 3 atau parameter berupa proporsi/korelasi, tandai rujukan keluar. 3. Jelaskan mengapa memaksakan matriks ini akan merusak validitas kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membandingkan 4 metode pengajaran (k = 4), menjalankan 6 uji t Welch sekaligus tanpa koreksi memperbesar peluang sedikitnya satu positif palsu hingga 1 − 0,95⁶ = 26,5%. Gunakan ANOVA/Tukey (Rumpun 06). Latihan: hitung inflasi α untuk k = 5 kelompok (10 pasangan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rumus koreksi Bonferroni/Holm secara mendalam karena bukan inti buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antar-buku dalam kelompok 04. Uji Hipotesis dan seluruh cabang Statistika.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong 4 kelompok menjadi beberapa pasangan uji t terpisah tanpa menyadari lonjakan laju kesalahan tipe I keluarga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dan Jebakan dalam Uji Rata-rata dan Varians</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima jebakan paling sering ditemui dalam laporan ilmiah, tugas mahasiswa, dan keputusan teknik — mulai dari salah pakai Z pada sampel kecil, mengabaikan pasangan data, salah derajat kebebasan, hingga salah tafsir nilai-p — beserta cara perbaikannya.</p>

  <details>
  <summary><h3>A. Memakai uji Z saat σ tak diketahui dan ukuran sampel kecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah memakai uji Z saat σ tak diketahui dan ukuran sampel kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi penggunaan keliru batas kritis ±1,96 ketika σ sebenarnya dihitung dari sampel kecil n &lt; 30 dan menghitung besarnya inflasi kesalahan tipe I.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa penggantian σ oleh s melebarkan ekor distribusi statistik uji</li>
    <li>Perbandingan nilai α aktual versus nominal α = 0,05 pada n = 5, 10, 15, 20</li>
    <li>Jebakan hafalan 'pakai Z bila n ≥ 30' pada data miring</li>
    <li>Perbaikan langsung dengan mengganti distribusi acuan ke t_{n−1}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Z kritis (±1,960) dipakai pada statistik T ~ t_{n−1}, peluang tolak palsu aktual adalah 2·P(T_{n−1} ≥ 1,960): pada n = 5 sebesar 12,1%; pada n = 10 sebesar 8,2%; pada n = 15 sebesar 7,0% — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa asal angka simpangan baku dalam laporan. 2. Bila berasal dari sampel kini, ganti segera 1,960 dengan t_{0,025; n−1}. 3. Hitung ulang nilai-p dan selang kepercayaan. 4. Cek apakah keputusan tolak/gagal tolak berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus baterai n = 16 (Subbab 3.E), salah pakai Z memberi p = 0,0416 (signifikan palsu) padahal uji t yang tepat memberi p = 0,0597. Latihan: periksa apakah keputusan berubah pada n = 8, x̄ = 10, s = 2, μ₀ = 8,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas analisis perbandingan ke selang kepercayaan proporsi Wald.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingat kembali pembuktian Bab 2 dan Bab 3 melalui lensa audit kesalahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mempertahankan keputusan signifikan berbasis Z setelah mengetahui bahwa σ berasal dari sampel.</p>

  </details>

  <details>
  <summary><h3>B. Mengabaikan sifat berpasangan atau memaksakan pasangan palsu</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengabaikan sifat berpasangan atau memaksakan pasangan palsu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan akibat numerik menjalankan uji t dua sampel bebas pada data sebelum-sesudah yang berkorelasi kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya daya uji akibat varians antar-subjek tidak tereliminasi</li>
    <li>Ilustrasi perbedaan nilai SE dan t pada data tekanan darah Subbab 6.B</li>
    <li>Kasus kebalikan: memaksakan uji berpasangan pada dua sampel bebas dengan mengurutkan nilai</li>
    <li>Cara mengenali kesalahan pasangan pada berkas spreadsheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dua sampel independen palsu dari data sebelum-sesudah dengan korelasi r = 0,85, varians galat membengkak hingga kira-kira 1/(1−0,85) = 6,7 kali lipat — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek ID subjek di kedua kelompok. 2. Bila ID sama, ubah segera ke uji t berpasangan atas dᵢ. 3. Sebaliknya, bila ID berbeda dan tidak ada relasi, jangan mengurutkan baris lalu mengurangkan. 4. Bandingkan hasil sebelum dan sesudah perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data tekanan darah (Subbab 6.B), bila diuji keliru sebagai dua sampel bebas (x̄₁ = 150,2, s₁ = 6,27; x̄₂ = 143,8, s₂ = 4,16), diperoleh SE_W = 2,38 dan t = 2,69 (ν_W = 15,64; p = 0,016) dibandingkan uji berpasangan yang tepat t = 8,085 (p &lt; 0,001). Daya uji runtuh drastis. Latihan: jelaskan bahaya mengurutkan dua kolom bebas dari kecil ke besar lalu memakai paired t.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas model campuran linier (linear mixed models) untuk data berpasangan tidak lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kembali data Bab 6 sebagai studi audit kesalahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan dua uji t bebas dan memilih yang berpasangan hanya karena nilai-p lebih kecil (tanpa memeriksa desain).</p>

  </details>

  <details>
  <summary><h3>C. Salah menghitung derajat kebebasan pada pooled, Welch, χ², dan F</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah salah menghitung derajat kebebasan pada pooled, Welch, χ², dan F.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan dan mengoreksi empat kekeliruan derajat kebebasan tersering pada statistik parametrik rerata dan varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan ν = n alih-alih n − 1 pada t satu sampel dan χ²</li>
    <li>Menggunakan ν = 2n − 2 alih-alih n − 1 pada t berpasangan</li>
    <li>Menggunakan ν = n₁ + n₂ − 2 alih-alih ν_W pada uji Welch</li>
    <li>Menukar ν₁ dan ν₂ pada tabel F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek cepat: setiap kali satu rerata sampel x̄ diduga dari data untuk menghitung s², satu derajat kebebasan hilang — rujukan utama: (Satterthwaite, 1946; Welch, 1947).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah observasi independen awal. 2. Kurangi jumlah rerata sampel yang diduga. 3. Untuk Welch, jalankan formula Satterthwaite eksplisit. 4. Untuk F, tulis ν₁ di sisi pembilang dan ν₂ di sisi penyebut sebelum membuka tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan mahasiswa menuliskan 'uji t berpasangan pada 15 pasien menghasilkan t(28) = 2,10, p = 0,045'. Nilai yang benar seharusnya ν = 14, dengan nilai kritis t_{0,025;14} = 2,145 → gagal menolak H₀! Latihan: koreksi penulisan 'F(10, 14)' bila s₁² berasal dari n₁ = 15 dan s₂² dari n₂ = 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derajat kebebasan koreksi Greenhouse-Geisser untuk ANOVA.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan ν dari Bab 11 dengan diagnosis kesalahan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus penulisan derajat kebebasan dari laporan sehingga pembaca tidak dapat memverifikasi nilai-p.</p>

  </details>

  <details>
  <summary><h3>D. Kekeliruan arah sisi uji dan interpretasi nilai-p</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kekeliruan arah sisi uji dan interpretasi nilai-p.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pelanggaran p-hacking berupa peralihan uji dua sisi ke satu sisi pasca-data serta mengoreksi salah tafsir makna nilai-p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pra-penentuan arah uji (preregistration mindset)</li>
    <li>Kekeliruan 'nilai-p = probabilitas H₀ benar' (Wasserstein &amp; Lazar, 2016)</li>
    <li>Kekeliruan 'p = 0,07 membuktikan tidak ada perbedaan'</li>
    <li>Kekeliruan membandingkan dua kelompok dengan mengecek tumpang tindih CI terpisah saja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(data ekstrem | H₀ benar) ≠ P(H₀ benar | data). Di samping itu, dua CI 95% terpisah masih dapat sedikit tumpang tindih meski uji dua sampel menolak H₀ pada α = 0,05 — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit apakah arah uji sudah dinyatakan sebelum melihat rata-rata sampel. 2. Ganti kalimat salah tafsir nilai-p dengan formulasi ketidakcocokan data terhadap H₀. 3. Jangan pernah menggunakan tumpang tindih dua selang 95% individu sebagai pengganti uji beda dua rerata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelompok 1 memiliki 95% CI [10, 14] dan kelompok 2 memiliki 95% CI [13, 17]. Keduanya tumpang tindih di [13, 14], namun selisih 15 − 12 = 3 tetap bisa menghasilkan p &lt; 0,05 pada uji dua sampel karena SE_diff = √(SE₁²+SE₂²) &lt; SE₁ + SE₂. Latihan: tulis ulang kalimat keliru 'karena p = 0,12 maka obat terbukti sama efektif'.</p>

  <h4>Batas Cakupan</h4>
  <p>Isu krisis replikasi dan bias publikasi luas berada di luar fokus teknis buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip ASA 2016 dari Subbab 1.D untuk mengaudit laporan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah H₁ dari dua sisi ke satu sisi semata-mata agar p turun dari 0,08 menjadi 0,04.</p>

  </details>

  <details>
  <summary><h3>E. Protokol koreksi terstruktur dan dokumentasi revisi hasil uji</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah protokol koreksi terstruktur dan dokumentasi revisi hasil uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan audit revisi transparan bila ditemukan kesalahan spesifikasi uji pada laporan atau draf penelitian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format catatan koreksi: temuan awal → penyebab statistik → prosedur koreksi → dampak pada keputusan</li>
    <li>Pentingnya menjaga integritas pelaporan tanpa menyembunyikan hasil pra-koreksi</li>
    <li>Prioritas perbaikan: struktur desain → jenis uji → ν → nilai-p → CI → kesimpulan</li>
    <li>Contoh perbaikan satu paragraf laporan uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala dampak koreksi: perubahan kecil nilai-p tanpa membalik arah (rendah); perubahan keputusan di sekitar α (sedang); perubahan desain berpasangan/bebas atau parameter μ/σ² (kritis) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kesalahan paling mendasar terlebih dahulu (desain dan parameter). 2. Hitung ulang statistik, ν, nilai-p, dan CI secara berurutan. 3. Perbarui interpretasi praktis dan batasan. 4. Simpan riwayat perubahan agar dapat direproduksi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit draf: 'Uji Z pada 12 sampel menghasilkan p = 0,042 sehingga menolak target.' Koreksi: ganti ke uji t(11), diperoleh nilai-p = 0,068 sehingga bukti belum cukup kuat untuk menolak target pada α = 0,05; laporkan 95% CI dan rekomendasi penambahan sampel. Latihan: susun catatan koreksi untuk kasus salah derajat kebebasan Subbab 12.C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur retraksi jurnal atau kebijakan etika penerbit.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian konsep, pemilihan, dan audit kesalahan (Bab 1–12) sebelum masuk ke latihan intensif dan studi kasus Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambal angka nilai-p saja tanpa menghitung ulang selang kepercayaan dan kesimpulan kontekstualnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terpadu Uji Satu Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan bertahap untuk uji Z, uji t satu sampel, dan uji χ² satu varians. Pembaca mengerjakan soal dari identifikasi hipotesis, verifikasi asumsi, komputasi angka, penyusunan selang kepercayaan, hingga interpretasi praktis.</p>

  <details>
  <summary><h3>A. Paket soal uji Z satu sampel berbasis standar industri</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket soal uji Z satu sampel berbasis standar industri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal uji Z satu sampel untuk kasus manufaktur dan laboratorium ketika σ historis benar-benar diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan uji dua sisi untuk deviasi target berat/volume</li>
    <li>Latihan uji satu sisi kanan untuk waktu proses melebihi standar</li>
    <li>Latihan uji satu sisi kiri untuk kekuatan tarik minimum</li>
    <li>Integrasi perhitungan nilai-p dan selang kepercayaan Z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik: z = (x̄ − μ₀)/(σ/√n); CI: x̄ ± z_{α/2}·(σ/√n) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi klaim bahwa σ diketahui dari arsip independen. 2. Tuliskan H₀ dan H₁ beserta satuannya. 3. Hitung z_hitung, nilai-p eksak, dan CI. 4. Rumuskan keputusan operasional satu kalimat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: berat bersih kemasan teh memiliki σ = 2,5 g dari kalibrasi lama dan target μ₀ = 250 g. Sampel acak n = 50 memberi x̄ = 249,2 g. Diperoleh z = −0,8/(2,5/√50) = −2,263, nilai-p dua sisi = 0,0236, 95% CI [248,51; 249,89] g. Latihan: uji ulang bila target minimal satu sisi H₁: μ &lt; 250 pada α = 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan soal proporsi satu sampel (wilayah Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2 dalam bentuk latihan kontekstual terstruktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji Z satu sisi kiri dengan batas kritis positif +1,645.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal uji t satu sampel dari data mentah dan ringkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket soal uji t satu sampel dari data mentah dan ringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi uji t satu sampel lengkap dari daftar angka mentah (termasuk menghitung x̄ dan s) maupun dari statistik ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal data mentah n = 8–12 untuk melatih ketelitian hitung s dan ν = n−1</li>
    <li>Soal data ringkas disertai penilaian ukuran efek Cohen's d</li>
    <li>Soal perbatasan nilai-p antara 0,04 dan 0,07</li>
    <li>Interpretasi praktis terhadap ambang spesifikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (x̄ − μ₀)/(s/√n), ν = n − 1, Cohen's d = (x̄ − μ₀)/s — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung x̄ dan s dengan pembagi n−1 dari data mentah. 2. Rumuskan H₀ dan H₁. 3. Hitung t, ν, nilai-p, dan 95% CI. 4. Hitung Cohen's d dan bandingkan arti statistik dengan arti praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: delapan sampel kekuatan tekan beton (MPa) = [31,2; 29,8; 30,5; 32,0; 29,4; 30,1; 31,5; 29,9] diuji terhadap standar μ₀ = 30,0 MPa. Didapat x̄ = 30,55, s = 0,921, t(7) = 1,689, p_dua_sisi = 0,135 (gagal tolak H₀). Latihan: hitung 95% CI dan jelaskan apakah standar 30 MPa dapat dinyatakan terlampaui.</p>

  <h4>Batas Cakupan</h4>
  <p>Data sampel berpasangan disimpan khusus pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3 beserta protokol pembulatan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah kuadrat deviasi dengan n = 8 alih-alih n − 1 = 7 saat menghitung simpangan baku sampel.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal uji χ² varians satu sampel dan batas toleransi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket soal uji χ² varians satu sampel dan batas toleransi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kestabilan keragaman satu populasi terhadap target σ₀² sekaligus membangun selang kepercayaan varians dan simpangan baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi batas simpangan baku spesifikasi σ₀ menjadi σ₀²</li>
    <li>Uji sisi kanan deteksi peningkatan variasi</li>
    <li>Uji sisi kiri pembuktian pengurangan variasi oleh alat baru</li>
    <li>Konstruksi selang kepercayaan σ² dan σ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ² = (n−1)s²/σ₀², ν = n − 1; CI(σ²) = [(n−1)s²/χ²_{α/2}, (n−1)s²/χ²_{1−α/2}] — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan asumsi normalitas masuk akal melalui narasi/plot data. 2. Kuadratkan σ₀ dan s dengan satuan konsisten. 3. Hitung χ² dan dua kuantil kritis bila dua sisi. 4. Tarik akar kuadrat batas CI jika diminta satuan asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: variasi kadar kelembapan kopi sangrai tidak boleh melebihi σ₀ = 0,40% (σ₀² = 0,16). Sampel n = 15 menghasilkan s = 0,52% (s² = 0,2704). χ² = 14 × 0,2704 / 0,16 = 23,66; pada α = 0,05 sisi kanan χ² kritis = 23,685 (p = 0,0503, tepat di perbatasan!). Latihan: susun 95% CI untuk σ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat uji F dua varians (dibahas pada Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan teknis Bab 7 dan sensitivitas keputusan di dekat α.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai s = 0,52 dan σ₀ = 0,40 tanpa mengkuadratkannya ke dalam rumus χ².</p>

  </details>

  <details>
  <summary><h3>D. Soal campuran satu sampel tanpa petunjuk nama uji</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah soal campuran satu sampel tanpa petunjuk nama uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sendiri di antara uji Z, t satu sampel, dan χ² pada kumpulan soal acak tanpa label metode di judul soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi parameter target dari konteks masalah (lokasi vs dispersi)</li>
    <li>Deteksi apakah σ diketahui eksternal atau diduga dari sampel</li>
    <li>Pengecekan data pengecoh yang tidak relevan dengan statistik uji</li>
    <li>Penulisan alasan pemilihan uji dalam satu kalimat tegas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan cepat: target μ + σ diketahui → Z; target μ + σ tak diketahui → t; target σ²/σ → χ² — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tutup catatan rumus dan baca soal satu kali penuh. 2. Lingkari parameter target dan sumber simpangan baku. 3. Pilih uji yang sah. 4. Kerjakan lengkap hingga interpretasi kontekstual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: 'Sebuah sensor suhu memiliki riwayat simpangan baku error nol 0,15°C dari uji pabrikan 5 tahun. Pengukuran 25 titik kalibrasi baru memberi rata-rata galat +0,07°C. Adakah bias sistematis?' Jawaban: uji Z satu sampel (σ diketahui), z = 0,07/(0,15/5) = 2,333, p = 0,0196. Latihan: bedakan jika soal menyebut 'simpangan baku dari 25 titik tersebut adalah 0,15°C'.</p>

  <h4>Batas Cakupan</h4>
  <p>Soal dua sampel bebas maupun berpasangan dipisahkan ke Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keluwesan pohon keputusan Bab 9 untuk kasus satu populasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata 'dari sampel tersebut' sehingga keliru menjalankan uji Z.</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan langkah-demi-langkah dan rubrik koreksi mandiri</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembahasan langkah-demi-langkah dan rubrik koreksi mandiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas pengerjaannya sendiri melalui rubrik enam komponen (hipotesis, asumsi, rumus, hitung, CI/efek, simpulan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci pembagian skor per langkah untuk melatih kebiasaan pelaporan lengkap</li>
    <li>Identifikasi langkah paling sering kehilangan poin (lupa satuan, salah ν, lupa asumsi)</li>
    <li>Perbandingan antara jawaban singkat biner vs jawaban profesional lengkap</li>
    <li>Daftar perbaikan prioritas saat skor belum tuntas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rubrik 100 poin: H₀/H₁ (15) + asumsi/desain (15) + rumus &amp; ν (15) + akurasi hitung (20) + nilai-p &amp; CI/efek (20) + simpulan kontekstual (15) — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai pekerjaan Subbab 13.A–13.D memakai enam kriteria rubrik. 2. Tandai kehilangan poin akibat salah asumsi atau salah tanda. 3. Ulangi soal yang skornya di bawah 80 tanpa melihat kunci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal berat teh (13.A), jawaban 'z = −2,26, tolak H₀' hanya meraih 50/100 karena tidak menyebut arah uji, nilai-p, selang kepercayaan, satuan gram, dan makna praktis defisit 0,8 g. Latihan: perbaiki jawaban tersebut agar memenuhi seluruh komponen rubrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyediakan bank soal otomatis daring; rubrik ditujukan untuk belajar mandiri dan penugasan kelas.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan audit lima langkah dari Subbab 10.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek kecocokan angka akhir tanpa memeriksa kebenaran perumusan H₀/H₁ dan asumsi.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi asumsi dan penulisan catatan keterbatasan pada soal satu sampel</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi asumsi dan penulisan catatan keterbatasan pada soal satu sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan satu paragraf keterbatasan statistik yang jujur ketika informasi distribusi asli atau ukuran sampel pada soal masih terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kalimat catatan asumsi untuk uji Z, t, dan χ²</li>
    <li>Menandai ketergantungan hasil χ² pada normalitas ketat</li>
    <li>Menyatakan ketidakpastian bila tidak tersedia plot Q-Q data mentah</li>
    <li>Rekomendasi data tambahan untuk validasi lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan minimum wajib: (a) metode pengambilan sampel acak diasumsikan; (b) normalitas data/sebaran diperiksa atau diasumsikan; (c) ukuran efek dibandingkan terhadap toleransi praktis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau apakah soal hanya menyediakan statistik ringkas tanpa plot. 2. Catat asumsi apa yang tidak dapat diverifikasi langsung dari ringkasan. 3. Terangkan arah potensi bias bila asumsi tersebut gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal kadar kelembapan kopi n = 15 (13.C), catatan wajib berbunyi: 'Uji χ² sangat peka terhadap non-normalitas (Box, 1953); karena hanya tersedia s dan bukan data mentah, keputusan p = 0,0503 harus dikonfirmasi ulang dengan plot Q-Q dan sampel tambahan.' Latihan: tulis catatan serupa untuk soal beton n = 8 (13.B).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengganti perhitungan parametrik dengan uji nonparametrik di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin kendali mutu ilmiah dari Bab 1 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap data mentah yang tidak diberikan dalam soal berarti asumsi normalitas pasti terpenuhi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Uji Dua Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan latihan pada perbandingan dua populasi: uji t Welch, uji t pooled (bila dijustifikasi), uji t berpasangan, serta uji F dan Brown-Forsythe untuk dua varians. Tujuannya mengasah akurasi pemisahan desain bebas versus berpasangan serta kejelian menafsirkan selang kepercayaan selisih.</p>

  <details>
  <summary><h3>A. Paket soal dua sampel bebas dengan penekanan uji t Welch</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket soal dua sampel bebas dengan penekanan uji t Welch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan soal perbandingan dua rerata independen memakai rumus Welch-Satterthwaite secara akurat dari data ringkas maupun mentah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan dengan n₁ ≠ n₂ dan varians berbeda jauh</li>
    <li>Perhitungan derajat kebebasan pecahan ν_W dan pembulatan tabel konservatif</li>
    <li>Perhitungan selang kepercayaan 95% dan Hedges' g</li>
    <li>Perbandingan singkat hasil Welch dengan pooled sebagai refleksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_W = (x̄₁ − x̄₂)/√(s₁²/n₁ + s₂²/n₂); ν_W = (v₁+v₂)² / [v₁²/(n₁−1) + v₂²/(n₂−1)] dengan vᵢ = sᵢ²/nᵢ — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan dua kelompok independen. 2. Hitung v₁, v₂, SE_W, dan t_W. 3. Hitung ν_W dan cek batas min(n₁−1,n₂−1) ≤ ν_W ≤ n₁+n₂−2. 4. Hitung 95% CI, Hedges' g, dan simpulan kontekstual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: waktu pengeringan cat A (n₁ = 10, x̄₁ = 42,5 menit, s₁ = 2,4) vs cat B (n₂ = 18, x̄₂ = 39,8 menit, s₂ = 5,1). v₁ = 0,576, v₂ = 1,445, SE_W = 1,422, t_W = 1,899, ν_W = 25,58, p_dua_sisi = 0,069. Latihan: hitung ulang memakai Student pooled dan amati bagaimana α aktual bisa terdistorsi karena n lebih kecil justru memiliki s lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perbandingan proporsi dua sampel (Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan metode inti Bab 4 dan rekomendasi Delacre et al. (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan v₁ dan v₂ pada penyebut rumus Welch-Satterthwaite.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal uji t berpasangan dengan variasi rancangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket soal uji t berpasangan dengan variasi rancangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghitung soal berpasangan baik bertipe sebelum-sesudah, dua instrumen pada objek sama, maupun pasangan cocok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rancangan sebelum-sesudah intervensi kesehatan atau pelatihan</li>
    <li>Rancangan dua metode ukur kimia pada sampel tanah yang sama</li>
    <li>Pengujian terhadap hipotesis selisih non-nol (Δ₀ &gt; 0)</li>
    <li>Pelaporan d̄, s_d, ν = n−1, 95% CI, dan Cohen's d_z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (d̄ − Δ₀)/(s_d/√n) ~ t_{n−1} — rujukan utama: (Student, 1908).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi struktur pasangan satu-satu. 2. Bentuk kolom selisih dᵢ konsisten. 3. Hitung d̄, s_d, t, p, dan CI. 4. Evaluasi efek urutan atau pencampuran bila relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: dua sensor pH (A dan B) diuji pada 9 larutan yang sama. Selisih d = A − B memberi d̄ = 0,08 pH, s_d = 0,06 pH. Uji H₀: μ_d = 0 menghasilkan t(8) = 0,08/(0,06/3) = 4,00, p = 0,00395, 95% CI [0,034; 0,126] pH. Latihan: uji klaim produsen bahwa beda keduanya kurang dari Δ₀ = 0,15 pH.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji McNemar untuk data biner berpasangan (Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 6 termasuk pengenalan Δ₀ ≠ 0.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji dua sampel bebas terhadap dua sensor yang membaca 9 larutan identik.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal uji dua varians (F dan rasio simpangan baku)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket soal uji dua varians (F dan rasio simpangan baku).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal perbandingan varians dua proses independen lengkap dengan uji F, nilai-p, selang rasio σ₁²/σ₂², dan catatan sensitivitas kurtosis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dua sisi apakah dua mesin memiliki keragaman sama</li>
    <li>Uji satu sisi apakah metode baru memperkecil variasi</li>
    <li>Penyusunan selang kepercayaan rasio σ₁²/σ₂² dengan pertukaran ν₁ dan ν₂</li>
    <li>Pemeriksaan kewajaran normalitas sebelum menyimpulkan uji F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F = s₁²/s₂²; CI(σ₁²/σ₂²) = [(s₁²/s₂²)/F_{α/2; ν₁, ν₂}, (s₁²/s₂²)·F_{α/2; ν₂, ν₁}].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan pembilang dan penyebut dengan jelas. 2. Hitung F beserta pasangan (ν₁, ν₂). 3. Cari nilai-p dan CI rasio. 4. Cantumkan peringatan ketergantungan pada normalitas (Box, 1953) serta rujukan Brown-Forsythe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: presisi pengisian kapsul Mesin Lama (n = 16, s² = 9,0 mg²) vs Mesin Baru (n = 16, s² = 4,2 mg²). F = 9,0/4,2 = 2,143 (ν₁ = 15, ν₂ = 15), p_sisi_kanan = 0,076. Bukti belum cukup kuat pada α = 0,05 untuk mengklaim mesin baru lebih seragam. Latihan: hitung 95% CI rasio σ_lama/σ_baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kesamaan varians Bartlett untuk k ≥ 3 kelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kompetensi Bab 8 beserta kesadaran kritis Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis F_kritis satu sisi padahal soal meminta 'berbeda keragaman' (dua sisi).</p>

  </details>

  <details>
  <summary><h3>D. Soal campuran dua sampel untuk menguji ketepatan klasifikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah soal campuran dua sampel untuk menguji ketepatan klasifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah soal acak tanpa label ke jalur Welch t, berpasangan, atau perbandingan varians berdasarkan struktur desain dan tujuan riset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan membedakan narasi uji rerata vs uji konsistensi pada objek sama</li>
    <li>Pengecekan data pengecoh berupa ukuran sampel besar namun berpasangan</li>
    <li>Justifikasi singkat penolakan dua jalur alternatif</li>
    <li>Pelaporan angka lengkap tanpa celah ambiguitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga jalur dua sampel: (bebas, μ₁−μ₂) → Welch t; (berpasangan, μ_d) → t berpasangan; (bebas, σ₁²/σ₂²) → Brown-Forsythe / F — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi hubungan antar-pengamatan kedua kolom. 2. Identifikasi parameter target (selisih rerata atau rasio varians). 3. Pilih uji yang sah. 4. Tuntaskan seluruh langkah hitung dan interpretasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: 'Lima belas sukarelawan masing-masing memakai keyboard ergonomis dan standar selama seminggu secara acak bersilang; diukur kecepatan ketik.' Jawaban: desain berpasangan (t berpasangan, ν = 14). Latihan: klasifikasikan kasus 'dua pabrik baterai dibandingkan konsistensi voltasenya'.</p>

  <h4>Batas Cakupan</h4>
  <p>Soal dengan tiga kelompok atau lebih dialihkan ke ANOVA (Rumpun 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 4–8 dan Bab 9 ke dalam latihan terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertipu oleh narasi 'pengacakan urutan' sehingga mengira desain persilangan sebagai dua sampel bebas.</p>

  </details>

  <details>
  <summary><h3>E. Audit asumsi silang dan perbandingan sensitivitas antar-pilihan uji</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit asumsi silang dan perbandingan sensitivitas antar-pilihan uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji sensitivitas sederhana dengan membandingkan hasil dua metode (mis. Welch vs pooled, dengan vs tanpa pencilan) untuk menilai kekokohan kesimpulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kesimpulan kokoh bila Welch dan pooled sama-sama searah</li>
    <li>Tindakan bila satu pencilan membalikkan keputusan uji F atau t</li>
    <li>Format pelaporan tabel sensitivitas ringkas dua baris</li>
    <li>Kejujuran memaparkan ketidakpastian hasil yang sensitif terhadap asumsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan disebut stabil secara praktis bila perbedaan nilai-p dan selang kepercayaan antar-uji wajar tidak mengubah keputusan utama maupun arah efek — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan metode utama (mis. Welch t). 2. Jalankan uji pembanding sensitivitas (dengan/tanpa pencilan atau pooled). 3. Bandingkan selisih, CI, dan p. 4. Bila bertolak belakang, laporkan keduanya dan utamakan metode yang asumsinya paling terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus cat A vs B (14.A), bila uji Welch memberi p = 0,069 sedangkan pooled memberi p = 0,136 karena n lebih kecil justru memiliki varians lebih kecil, peneliti menjelaskan perbedaan bobot s_p² dan berpegang pada Welch. Latihan: susun tabel sensitivitas dua baris untuk kasus tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sensitivitas Bayesian faktor prior.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kebiasaan analitis matang untuk studi kasus Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih metode pembanding secara oportunistik hanya karena menghasilkan nilai-p terkecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus — Perbandingan Dua Mesin Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu satu studi kasus teknik manufaktur utuh dari data mentah waktu siklus dua mesin (Mesin A dan Mesin B), mulai dari eksplorasi awal, pemilihan uji, perhitungan terverifikasi, evaluasi kesamaan varians, hingga rekomendasi keputusan operasional lantai pabrik.</p>

  <details>
  <summary><h3>A. Membaca data mentah waktu siklus dan eksplorasi deskriptif awal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca data mentah waktu siklus dan eksplorasi deskriptif awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meringkas dua himpunan data mentah waktu siklus (detik) ke statistik deskriptif utama, boxplot, dan identifikasi awal perbedaan pusat maupun sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data mentah Mesin A (n=12) dan Mesin B (n=12) waktu siklus pengepresan (detik)</li>
    <li>Perhitungan x̄, s, median, IQR, minimum, dan maksimum tiap mesin</li>
    <li>Deteksi awal perbedaan dispersi (s_B lebih dari dua kali s_A)</li>
    <li>Catatan pengumpulan sampel acak lintas shift untuk menghindari bias</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin A (detik): [42,1; 41,8; 43,0; 42,4; 41,9; 42,6; 42,2; 41,7; 42,5; 42,3; 42,0; 42,7]. Mesin B (detik): [44,2; 43,1; 45,6; 43,8; 44,9; 42,9; 45,1; 44,0; 43,5; 45,3; 44,4; 43,7] — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan kedua sampel untuk memeriksa anomali input. 2. Hitung rerata dan simpangan baku masing-masing. 3. Hitung rasio SDR = s_B/s_A. 4. Buat ringkasan visual perbandingan lokasi dan lebar sebaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil deskriptif terverifikasi: Mesin A x̄ = 42,27 detik (s = 0,392); Mesin B x̄ = 44,21 detik (s = 0,871). SDR = 0,871/0,392 = 2,22 — Mesin B jelas tampak lebih lambat sekaligus lebih bervariasi. Latihan: hitung median dan IQR kedua mesin.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau variabel waktu siklus tunggal; analisis cacat produk proporsi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap awal diagnostik Bab 1 dan Bab 5 pada data teknik nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan uji t di perangkat lunak tanpa terlebih dahulu mencetak statistik deskriptif dan melihat SDR = 2,22.</p>

  </details>

  <details>
  <summary><h3>B. Memilih strategi uji ganda: rerata (Welch) dan keragaman</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih strategi uji ganda: rerata (Welch) dan keragaman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan dua pertanyaan bisnis terpisah — kecepatan (rerata μ) dan kestabilan (varians σ²) — serta memilih uji yang tepat untuk masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: apakah rerata waktu siklus Mesin A berbeda dari Mesin B?</li>
    <li>Pertanyaan 2: apakah konsistensi waktu siklus Mesin A lebih baik daripada Mesin B?</li>
    <li>Alasan memilih Welch t untuk pertanyaan 1 tanpa prauji F</li>
    <li>Alasan memeriksa normalitas sebelum uji F/Brown-Forsythe untuk pertanyaan 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H₀₁: μ_A − μ_B = 0 vs H₁₁: μ_A − μ_B ≠ 0 (Welch t, α = 0,05). H₀₂: σ_A² = σ_B² vs H₁₂: σ_A² ≠ σ_B² (F / Brown-Forsythe, α = 0,05) — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan 12 siklus Mesin A dan 12 siklus Mesin B adalah unit independen. 2. Tetapkan Welch t sebagai uji rerata. 3. Lakukan pemeriksaan plot Q-Q kedua mesin untuk uji varians. 4. Tetapkan urutan pelaporan agar kedua aspek mutu terbaca utuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena tujuan manajer mencakup kecepatan sekaligus kestabilan jadwal lini, analisis tidak cukup hanya menguji μ. Kedua parameter diuji sesuai fungsinya. Latihan: jelaskan mengapa kedua uji tidak boleh dicampur menjadi satu angka kesimpulan tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke koreksi perbandingan ganda formal untuk desain multi-mesin k ≥ 3.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan pohon keputusan Bab 9 pada masalah industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji t pooled pada data dengan SDR = 2,22 sehingga melanggar asumsi homoskedastisitas.</p>

  </details>

  <details>
  <summary><h3>C. Eksekusi perhitungan terverifikasi Welch t dan perbandingan varians</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah eksekusi perhitungan terverifikasi Welch t dan perbandingan varians.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara persis selisih rerata, SE_W, t_W, ν_W, nilai-p, selang kepercayaan 95%, serta rasio varians kedua mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan komponen v_A = s_A²/12 dan v_B = s_B²/12</li>
    <li>Perhitungan t_W dan derajat kebebasan pecahan ν_W</li>
    <li>Pembacaan nilai-p dan selang kepercayaan selisih μ_A − μ_B</li>
    <li>Perhitungan rasio varians F = s_B²/s_A² sebagai informasi konsistensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_A = 0,3916²/12 = 0,01278; v_B = 0,8712²/12 = 0,06325; SE_W = √(0,07603) = 0,2757 detik; t_W = (42,267 − 44,208)/0,2757 = −7,042; ν_W = 15,27 — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung v_A dan v_B hingga 5 desimal. 2. Hitung SE_W dan t_W. 3. Hitung ν_W = (v_A+v_B)² / [v_A²/11 + v_B²/11]. 4. Cari nilai-p dan 95% CI. 5. Hitung F = s_B²/s_A² dengan (ν₁=11, ν₂=11).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: t_W(15,27) = −7,042, p = 3,61 × 10⁻⁶ (&lt; 0,001). Selisih rerata μ_A − μ_B = −1,942 detik dengan 95% CI [−2,528; −1,355] detik. Rasio varians F(11, 11) = 0,8712²/0,3916² = 4,95 (p_dua_sisi = 0,013). Mesin A jauh lebih cepat sekaligus lebih konsisten. Latihan: hitung penghematan waktu per 10.000 unit produksi dari batas bawah 1,355 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya perawatan mesin atau konsumsi energi (dibahas singkat pada Subbab 15.D).</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan contoh komputasi ujung-ke-ujung yang memanfaatkan seluruh aturan Bab 4, 8, dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan v_A dan v_B ke dua desimal (0,01 dan 0,06) sehingga ν_W meleset jauh dari 15,27.</p>

  </details>

  <details>
  <summary><h3>D. Menarik simpulan teknis dan menerjemahkannya ke kapasitas lini</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menarik simpulan teknis dan menerjemahkannya ke kapasitas lini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan angka −1,94 detik dan rasio varians 4,95 menjadi dampak kapasitas produksi per shift serta rekomendasi perbaikan Mesin B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi selisih waktu siklus menjadi jumlah unit per shift 8 jam</li>
    <li>Arti operasional varians lebih besar (penumpukan antrean WIP)</li>
    <li>Pengambilan keputusan: kalibrasi/overhaul Mesin B atau pengalihan beban kerja</li>
    <li>Penulisan risiko ketidakpastian sampel kecil n = 12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada shift 8 jam (28.800 detik), Mesin A memproduksi ≈ 28.800/42,27 ≈ 681 unit, sedangkan Mesin B ≈ 28.800/44,21 ≈ 651 unit (selisih ≈ 30 unit/shift) — rujukan utama: (Welch, 1947; Satterthwaite, 1946).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi selisih titik dan kedua ujung CI ke output per shift. 2. Hubungkan rasio varians dengan risiko keterlambatan siklus ekstrem. 3. Usulkan tindakan teknis spesifik (pemeriksaan aktuator/hidrolik Mesin B). 4. Tetapkan jadwal sampling verifikasi pasca-perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 95% CI selisih [−2,53; −1,36] detik, keunggulan Mesin A bernilai antara 21 hingga 39 unit tambahan per shift. Rekomendasi: lakukan inspeksi mekanik pada Mesin B karena ketidakstabilannya (varians hampir 5 kali lipat) lebih mengkhawatirkan untuk penjadwalan. Latihan: hitung selisih output dalam satu bulan (22 hari kerja, 2 shift).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kelayakan finansial ROI penggantian mesin bukan cakupan statistika inferensial buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai tambah nyata statistika dalam keputusan teknik (jembatan ke Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan laporan di kalimat 'tolak H₀ karena p &lt; 0,001' tanpa menghitung dampaknya pada kapasitas lini pabrik.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun lembar ringkasan teknis satu halaman yang siap diaudit</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun lembar ringkasan teknis satu halaman yang siap diaudit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengemas temuan studi kasus perbandingan dua mesin ke dalam format laporan satu halaman yang transparan, dapat direproduksi, dan ramah pembaca non-statistika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 4 bagian: Konteks &amp; Data, Metode &amp; Asumsi, Hasil Utama (CI &amp; p), Rekomendasi Operasional</li>
    <li>Penyajian tabel ringkas deskriptif + inferensial berdampingan</li>
    <li>Pencatatan asumsi independensi dan keterbatasan n = 12</li>
    <li>Penulisan rekomendasi yang dapat segera ditindaklanjuti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ringkas wajib memuat: n, x̄, s, selisih rerata, 95% CI, t(ν), nilai-p, rasio varians F(ν₁,ν₂), dan keputusan praktis — rujukan utama: (Brown &amp; Forsythe, 1974).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun satu kalimat pembuka yang langsung menjawab pertanyaan manajer. 2. Letakkan tabel angka inti beserta satuannya. 3. Cantumkan bukti cek asumsi singkat. 4. Tutup dengan langkah tindak lanjut terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat pembuka teladan: 'Mesin A beroperasi rata-rata 1,94 detik lebih cepat per siklus (95% CI: 1,36–2,53 detik; p &lt; 0,001) dengan keragaman waktu hampir lima kali lebih kecil daripada Mesin B (p = 0,013).' Latihan: sunting kalimat ini agar siap dibaca operator lantai produksi tanpa istilah statistik rumit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain visual dasbor BI atau kode otomasi laporan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus teknik Bab 15 dan menjadi pola dasar bagi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membanjiri manajer dengan tabel langkah hitung antara sambil menyembunyikan selisih waktu dan rekomendasi utama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Selisih Rata-rata dan Presisi Interval</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggeser fokus dari sekadar pengujian biner (tolak/gagal tolak H₀) menuju penaksiran interval selisih rata-rata (μ₁ − μ₂ atau μ_d) beserta perencanaan presisi. Pembaca dilatih menilai signifikansi praktis, kesetaraan praktis (equivalence margin), dan sensitivitas lebar selang terhadap ukuran sampel.</p>

  <details>
  <summary><h3>A. Membandingkan pengujian hipotesis nol dengan penaksiran selisih</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan pengujian hipotesis nol dengan penaksiran selisih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan melaporkan estimasi titik dan selang kepercayaan selisih rerata dibanding semata melaporkan apakah p &lt; 0,05.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan dikotomi p &lt; 0,05 saat sampel sangat besar atau sangat kecil</li>
    <li>Empat kemungkinan posisi selang kepercayaan relatif terhadap 0 dan batas praktis δ</li>
    <li>Konsep selisih terkecil yang bermakna praktis (MCID / margin teknis)</li>
    <li>Konsistensi interpretasi ilmiah (Wasserstein &amp; Lazar, 2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika selang 95% sepenuhnya berada di dalam [−δ, +δ] di mana δ batas praktis terkecil, perbedaan dapat dianggap tidak berarti secara praktis meski p &lt; 0,05 — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan margin selisih praktis δ sebelum menganalisis data. 2. Hitung selang kepercayaan 95% untuk selisih rerata. 3. Plot selang terhadap angka 0 dan garis ±δ. 4. Rumuskan kesimpulan dalam empat kategori: bermakna praktis, mungkin bermakna, tak bermakna praktis, atau belum konklusif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguji obat penurun tekanan darah menetapkan δ = 5 mmHg sebagai batas klinis minimal. Jika n = 5.000 menghasilkan selisih 1,1 mmHg dengan 95% CI [0,7; 1,5] mmHg (p &lt; 0,001), hasilnya signifikan secara statistik tetapi tidak bermakna secara klinis. Latihan: tafsirkan selang [2,0; 8,0] mmHg terhadap batas δ = 5 mmHg.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji ekuivalensi formal TOST (two one-sided tests) hanya diperkenalkan sebagai konsep margin praktis, bukan diulas algoritmanya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas dualitas selang kepercayaan dari Bab 2–4 menuju pengambilan keputusan matang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kata 'signifikan secara statistik' dengan 'besar dan penting secara praktis'.</p>

  </details>

  <details>
  <summary><h3>B. Menilai kewajaran lebar selang kepercayaan dan margin galat E</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai kewajaran lebar selang kepercayaan dan margin galat E.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan mengkritisi margin galat E = t_{α/2, ν}·SE pada berbagai ukuran sampel dan tingkat kepercayaan 90%, 95%, serta 99%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan proporsional lebar selang dengan 1/√n (empat kali sampel → setengah lebar)</li>
    <li>Perdagangan presisi vs keyakinan (selang 99% lebih lebar dari 95%)</li>
    <li>Kapan selang yang sangat lebar menunjukkan bukti tidak informatif</li>
    <li>Perbandingan lebar selang pooled vs Welch pada varians tak sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar selang = 2E = 2·t_{α/2, ν}·SE. Untuk memangkas lebar selang menjadi separuhnya (dengan σ tetap), ukuran sampel harus ditingkatkan sekitar 4 kali lipat — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio margin galat E terhadap margin praktis δ. 2. Bila E &gt; δ, tandai studi masih kurang presisi untuk keputusan tegas. 3. Hitung ulang lebar pada tingkat 90% dan 99% untuk melihat sensitivitas keyakinan. 4. Gunakan hasil untuk merekomendasikan ukuran sampel studi lanjutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus katalis X vs Y (Subbab 4.D), 95% CI [−0,44; 6,84] memiliki lebar 7,28% (E = 3,64%). Jika pabrik hanya membutuhkan kepastian ±1,8%, ukuran sampel perlu ditingkatkan sekitar 4 kali lipat (≈ 48–60 batch per katalis). Latihan: hitung perkiraan pengurangan E bila n masing-masing dinaikkan 9 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan daya uji lengkap 1−β terhadap hipotesis alternatif spesifik berada pada domain Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran sampel dan SE (Bab 1) ke perencanaan presisi studi lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan ukuran sampel dari 20 ke 40 akan memotong margin galat tepat setengahnya (padahal hanya 1/√2 ≈ 0,71×).</p>

  </details>

  <details>
  <summary><h3>C. Selang kepercayaan satu sisi (batas bawah atau batas atas selisih)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepercayaan satu sisi (batas bawah atau batas atas selisih).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menafsirkan batas kepercayaan satu sisi (lower/upper confidence bound) untuk klaim jaminan minimum keunggulan atau batas maksimum kerugian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan t_{α, ν} (bukan t_{α/2, ν}) pada batas kepercayaan satu sisi</li>
    <li>Kaitan erat dengan uji hipotesis satu sisi pada taraf α</li>
    <li>Aplikasi jaminan peningkatan minimum dalam kontrak vendor</li>
    <li>Pencegahan salah pakai batas satu sisi pasca-data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah (1−α): L = (x̄₁ − x̄₂) − t_{α, ν}·SE, menyatakan keyakinan (1−α) bahwa μ₁ − μ₂ ≥ L. Batas atas: U = (x̄₁ − x̄₂) + t_{α, ν}·SE — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan klaim satu arah ditetapkan sebelum melihat data. 2. Gunakan kuantil satu ekor t_{α, ν}. 3. Hitung batas tunggal L atau U (sisi lainnya −∞ atau +∞). 4. Nyatakan secara jelas bahwa ini adalah batas satu sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Mesin A vs B (Subbab 15.C), selisih B − A = +1,942 detik, SE_W = 0,2757, ν_W = 15,27, t_{0,05;15,27} ≈ 1,751. Batas bawah 95% satu sisi = 1,942 − 1,751×0,2757 = 1,459 detik; dapat dijamin pada tingkat 95% bahwa Mesin A minimal 1,46 detik lebih cepat. Latihan: hitung batas atas 95% satu sisi bagi selisih tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi selang simultan Tukey atau Bonferroni untuk banyak pasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi selang dua sisi Bab 4 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar kuantil dua sisi t_{0,025} saat sebenarnya diminta batas satu sisi 95%.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir rasio atau selisih relatif (persentase perubahan) secara hati-hati</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menaksir rasio atau selisih relatif (persentase perubahan) secara hati-hati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan selisih absolut (μ₁ − μ₂) dengan rasio relatif (μ₁/μ₂ − 1) serta memitigasi risiko ketidakakuratan saat penyebut dekat nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan persentase perubahan lebih komunikatif bagi pengambil keputusan</li>
    <li>Cara menaksir rasio lewat transformasi logaritma alami ln(X) (selisih log → rasio geometrik)</li>
    <li>Risiko membagi langsung batas CI dengan x̄_kontrol yang memiliki ketidakpastian</li>
    <li>Kewajiban tetap melaporkan angka absolut beserta satuannya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y = ln(X), maka 95% CI untuk selisih rerata log [L, U] dapat dieksponensialkan menjadi 95% CI rasio rerata geometrik [e^L, e^U] — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih absolut beserta CI dan satuan aslinya terlebih dahulu. 2. Bila data positif dan berskala rasio, pertimbangkan transformasi log untuk CI rasio. 3. Hindari menyatakan 'naik 200%' tanpa menyebut angka dasar (mis. dari 1 ke 3). 4. Laporkan kedua ukuran berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji waktu respons server (positif, miring kanan), selisih rerata log sebesar −0,223 (95% CI [−0,31; −0,14]) dieksponensialkan menjadi rasio geometrik 0,80 (95% CI [0,73; 0,87]) — penurunan waktu respons sekitar 13%–27%. Latihan: konversi selisih log +0,182 ke persentase rasio geometrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Fieller eksak untuk selang kepercayaan rasio dua rerata normal di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi transformasi stabilisasi varians dari Subbab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi ujung-ujung CI selisih absolut dengan x̄₂ seolah-olah x̄₂ adalah konstanta tanpa galat sampling.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi perbandingan beberapa selang kepercayaan selisih</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah visualisasi perbandingan beberapa selang kepercayaan selisih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang bagan hutan sederhana (forest-style interval plot) untuk membandingkan selisih antar-skenario atau antar-subkelompok secara jernih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen wajib plot: garis vertikal nol, garis batas praktis ±δ, titik estimasi, dan batang CI 95%</li>
    <li>Penggunaan skala sumbu yang seragam agar lebar CI dapat dibandingkan langsung</li>
    <li>Pengurutan baris berdasarkan besarnya efek atau kronologi pengujian</li>
    <li>Penulisan keterangan jumlah sampel n per baris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangan menggunakan grafik batang (bar chart) dari nol untuk menampilkan selisih; tampilkan titik estimasi beserta rentang batas bawah hingga batas atas — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan tabel berisi label, n, estimasi selisih, L, dan U. 2. Gambar garis acuan vertikal pada x = 0 dan garis putus-putus pada ±δ. 3. Gambar titik dan batang CI mendatar untuk tiap baris. 4. Tambahkan anotasi satuan pada sumbu mendatar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga lini pabrik diuji untuk selisih Mesin A − B: Lini 1: −1,94 [−2,53; −1,36]; Lini 2: −0,80 [−1,90; 0,30]; Lini 3: −2,10 [−2,70; −1,50]. Dalam satu pandangan mata terlihat Lini 1 dan Lini 3 konsisten lebih cepat, sementara Lini 2 masih ambigu. Latihan: sketsakan tata letak bagan interval tersebut beserta garis δ = −1,0 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Meta-analisis berbobot inverse-variance tidak dibahas (cakupan statistik lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat presentasi visual efektif bagi laporan Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu mendatar tanpa menandai posisi angka 0 sehingga mengaburkan apakah selang menyentuh garis nol.</p>

  </details>

  <details>
  <summary><h3>F. Audit kelayakan asumsi sebelum menerbitkan selang kepercayaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit kelayakan asumsi sebelum menerbitkan selang kepercayaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tingkat cakupan aktual selang kepercayaan (95%) tidak meleset akibat normalitas berat, ketidakbebasan, atau kesalahan pilihan distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsekuensi cakupan aktual turun di bawah 95% saat memakai Z pada n kecil</li>
    <li>Dampak korelasi pengamatan berulang yang membuat selang terlalu sempit (overconfident)</li>
    <li>Dampak pencilan yang sekaligus menggeser pusat dan melebarkan CI</li>
    <li>Penulisan catatan keandalan interval di bawah grafik atau tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nominal 95% CI hanya terjamin mendekati cakupan 95% jangka panjang bila data independen, model distribusi sesuai, dan tidak ada bias seleksi sampel — rujukan utama: (Welch, 1947).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek ulang penggunaan distribusi t (bukan Z) bila σ diduga. 2. Verifikasi independensi unit data (atau pakai CI berpasangan bila berkorelasi). 3. Periksa pencilan via boxplot. 4. Cantumkan catatan cakupan dan keterbatasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika selang 95% dibangun memakai 1,960 (Z) pada n = 6, tingkat cakupan sebenarnya hanyalah sekitar 89,2%, bukan 95% (karena t_{0,025;5} = 2,571). Latihan: hitung rasio pengurangan lebar yang keliru bila memakai 1,960 alih-alih 2,571.</p>

  <h4>Batas Cakupan</h4>
  <p>Selang kepercayaan bootstrap persentil tidak diuraikan algoritmanya di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menjembatani aplikasi keputusan teknik pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempromosikan 'keyakinan 95%' pada data hasil sampel kenyamanan (convenience sample) yang tidak acak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Uji Rata-rata dan Varians dalam Keputusan Teknik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan statistik uji rerata dan varians ke keputusan teknik nyata — penerimaan lot bahan baku, verifikasi kinerja sensor, perbandingan protokol pendinginan, serta manajemen risiko keputusan di bawah ketidakpastian.</p>

  <details>
  <summary><h3>A. Penerimaan lot material dan pemisahan uji pusat versus dispersi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penerimaan lot material dan pemisahan uji pusat versus dispersi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji t satu sampel dan uji χ² satu varians bersama-sama untuk memeriksa apakah suatu lot material memenuhi spesifikasi teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rerata tepat sasaran tidak cukup bila varians terlalu lebar (banyak komponen cacat)</li>
    <li>Keterkaitan antara batas spesifikasi [LSL, USL], μ, dan σ</li>
    <li>Urutan inspeksi sampel acak dalam batch penerimaan</li>
    <li>Keputusan teknis: terima, uji ulang dengan sampel lebih besar, atau tolak/sortir 100%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk spesifikasi dua sisi [LSL, USL] dengan target normal, proporsi di luar batas bergantung pada jarak (USL−μ)/σ dan (μ−LSL)/σ — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik sampel acak representatif dari beberapa posisi lot. 2. Periksa normalitas dengan plot Q-Q dan cek pencilan. 3. Uji rerata terhadap target (uji t) dan varians terhadap σ₀² (uji χ²). 4. Tetapkan keputusan berdasarkan kedua uji dan risiko kegagalan produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lot kabel listrik memiliki spesifikasi hambatan 10,0 ± 0,6 Ω (target σ₀ ≤ 0,20 Ω). Uji 20 potongan memberi x̄ = 10,04 Ω (t(19) = 0,89, p = 0,38 — lolos pusat), tetapi s = 0,28 Ω (χ²(19) = 37,24, p = 0,007 — gagal keragaman!). Lot tidak boleh diterima tanpa sortir/investigasi. Latihan: jelaskan mengapa hanya menguji rerata akan meloloskan lot bermasalah ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan rencana sampling penerimaan ANSI/ASQ Z1.4 tidak dicakup secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3 dan Bab 7 ke dalam keputusan kendali mutu nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima pengiriman komponen hanya karena rerata sampel berada dekat nilai tengah spesifikasi tanpa memeriksa simpangan bakunya.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi bias dan presisi sensor melalui rancangan berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi bias dan presisi sensor melalui rancangan berpasangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah sensor baru memiliki bias sistematis terhadap alat ukur standar emas memakai uji t berpasangan serta menilai presisi selisihnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan bias (μ_d ≠ 0) dan ketidakpresisian acak (s_d besar)</li>
    <li>Pengujian dua alat ukur pada berbagai titik rentang ukur (bukan satu nilai tunggal)</li>
    <li>Penyusunan batas toleransi selisih Δ₀ yang dapat diterima</li>
    <li>Rekomendasi kalibrasi offset bila ditemukan bias konstan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dᵢ = pembacaan_baruᵢ − pembacaan_referensiᵢ. Bias konstan diuji via H₀: μ_d = 0 (t berpasangan); kestabilan selisih dinilai dari s_d dan batas CI — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur n spesimen beragam memakai kedua alat secara acak/berpasangan. 2. Hitung selisih dᵢ dan gambar plot selisih terhadap rerata (konsep Bland-Altman sederhana). 3. Jalankan uji t berpasangan bila bias tampak seragam sepanjang rentang. 4. Hitung 95% CI bias untuk menentukan perlu tidaknya koreksi offset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor suhu baru dibanding termometer rujukan pada 12 titik suhu menghasilkan d̄ = +0,35°C, s_d = 0,12°C, t(11) = 10,1, p &lt; 0,001, 95% CI [+0,27; +0,43]°C. Bias kecil tetapi sangat konsisten; kalibrasi offset −0,35°C menyelesaikan masalah. Latihan: jelaskan apa yang terjadi bila selisih membesar hanya pada suhu tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan penuh batas kesesuaian Bland-Altman dan regresi Deming tidak masuk cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kekuatan rancangan berpasangan Bab 6 dalam metrologi teknik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji sensor baru pada 12 sampel berbeda dari yang diukur alat rujukan sehingga varians antar-spesimen menenggelamkan bias sensor.</p>

  </details>

  <details>
  <summary><h3>C. Menilai trade-off risiko kesalahan tipe I vs tipe II pada keputusan teknik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai trade-off risiko kesalahan tipe I vs tipe II pada keputusan teknik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang biaya kesalahan menolak batch baik (risiko produsen α) dibandingkan biaya meloloskan batch buruk (risiko konsumen β) secara kontekstual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan taraf nyata α yang berbeda untuk keselamatan kritis vs optimasi minor</li>
    <li>Peran lebar selang kepercayaan saat gagal menolak H₀ pada sampel kecil</li>
    <li>Hubungan langsung ketidakpastian teknis dengan penyesuaian rencana pengujian</li>
    <li>Komunikasi risiko ketidakpastian kepada insinyur penanggung jawab</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada komponen keselamatan kritis, kegagalan meloloskan cacat (β) jauh lebih mahal daripada pengujian ulang; pilih desain pengujian dengan n cukup atau ambang toleransi konservatif — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan konsekuensi kegagalan tipe I (penolakan palsu) dan tipe II (lolos palsu). 2. Evaluasi apakah p &gt; 0,05 disebabkan bukti konsisten atau sampel terlalu kecil (CI lebar). 3. Bila CI masih memuat nilai berbahaya, tahan keputusan dan tambah sampel. 4. Dokumentasikan alasan pilihan α.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kekuatan baut jembatan pada n = 5 memberi 95% CI [380; 460] MPa dengan syarat minimum 400 MPa. Meskipun x̄ = 420 MPa dan gagal menolak H₀: μ ≤ 400, batas bawah 380 MPa masih berbahaya; diperlukan sampel tambahan. Latihan: bandingkan konsekuensi memilih α = 0,01 vs α = 0,10 untuk uji kelelahan komponen pesawat.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan formal kurva karakteristik operasi (OC curve) dan β eksak dimiliki oleh Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kesadaran kesalahan tipe I/II (Buku 15) dengan keputusan rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan α = 0,05 secara otomatis di semua proyek teknik tanpa mempertimbangkan biaya kegagalan keselamatan.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun catatan verifikasi eksperimen rekayasa yang tahan audit</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun catatan verifikasi eksperimen rekayasa yang tahan audit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dokumentasi standar pengujian rekayasa yang memuat spesifikasi alat, kondisi lingkungan, data mentah, hasil uji, dan tanda tangan keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen ketertelusuran (traceability): ID alat, tanggal kalibrasi, operator, kondisi suhu</li>
    <li>Kejelasan pemisahan hasil terhitung dan keputusan teknis</li>
    <li>Pencatatan data yang dibuang karena kegagalan fisik pengujian (bukan nilai jelek)</li>
    <li>Struktur penyimpanan untuk audit mutu ISO/laboratorium</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap angka uji yang dilaporkan wajib merujuk kembali ke himpunan data mentah bertanggal dan prosedur uji bernomor versi — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat identitas alat ukur dan kondisi lingkungan saat pengujian. 2. Lampirkan ringkasan statistik, plot asumsi, dan keluaran uji. 3. Tuliskan justifikasi tertulis bila ada spesimen rusak yang dikecualikan. 4. Sahkan keputusan teknis sesuai batas toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Spesimen beton nomor 4 pecah tidak simetris akibat misalignment alat uji tekan (didokumentasikan foto); eksklusi tersebut sah secara teknis dan dicatat eksplisit, disertai analisis sensitivitas bersama vs tanpa spesimen 4. Latihan: identifikasi informasi minimum wajib di header laporan uji laboratorium.</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan akreditasi laboratorium ISO/IEC 17025 lengkap tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas disiplin audit Subbab 10.F ke ranah dokumentasi teknik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik data yang tidak sesuai ekspektasi tanpa bukti kegagalan fisik atau tanpa mencatatnya di laporan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa integritas asumsi untuk keputusan lapangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa integritas asumsi untuk keputusan lapangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pemeriksaan cepat empat titik (independensi waktu, perubahan shift, drift alat, pencilan fisik) sebelum mengesahkan keputusan teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi drift termal atau keausan pahat melalui grafik berurutan waktu</li>
    <li>Pemeriksaan efek pencampuran dua shift atau dua pemasok bahan baku</li>
    <li>Tindakan mitigasi bila data ternyata tidak homogen secara waktu</li>
    <li>Ringkasan tanda bahaya sebelum keputusan akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan produksi berurutan waktu yang mengalami tren monoton melanggar asumsi i.i.d. yang mendasari uji t, χ², maupun F — rujukan utama: (Box, 1953).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot data berdasarkan urutan waktu pengambilan. 2. Cari tren naik/turun atau lompatan tiba-tiba. 3. Pisahkan analisis bila ditemukan dua rezim berbeda (mis. sebelum dan sesudah ganti mata potong). 4. Baru jalankan uji parametrik pada segmen yang stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diameter poros perlahan membesar dari pagi ke sore akibat pemuaian termal mesin, simpangan baku gabungan s akan membengkak dan distribusi menjadi tidak normal; solusi tekniknya adalah mengendalikan suhu terlebih dahulu. Latihan: jelaskan bahaya membandingkan dua mesin jika Mesin A diuji pagi dan Mesin B diuji saat suhu ruangan puncak.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta kendali statistik (X̄-R, EWMA, CUSUM) berada pada cakupan pengendalian kualitas Rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju studi kasus kedua di bidang pendidikan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data dari dua kondisi operasi berbeda menjadi satu sampel acak seolah-olah berasal dari populasi tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus — Perbandingan Dua Metode Pengajaran</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan satu kajian kasus lengkap bidang pendidikan yang membandingkan skor ujian dua kelas paralel (Metode A kontekstual vs Metode B ceramah). Seluruh langkah — membaca data, verifikasi asumsi, uji t Welch, ukuran efek, selang kepercayaan, penulisan laporan transparan, dan refleksi batas inferensi — dijalankan secara tuntas.</p>

  <details>
  <summary><h3>A. Membaca data skor ujian dua kelas dan pemeriksaan konteks desain</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca data skor ujian dua kelas dan pemeriksaan konteks desain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konteks rancangan eksperimen pendidikan, meringkas statistik deskriptif dua kelas, serta menilai potensi variabel perancu sebelum menguji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data skor ujian Metode A (n=15) dan Metode B (n=15)</li>
    <li>Perhitungan rerata, simpangan baku, median, IQR, dan visualisasi distribusi awal</li>
    <li>Evaluasi apakah alokasi siswa acak atau kuasi-eksperimen (kelas utuh)</li>
    <li>Identifikasi perancu potensial: kemampuan awal, guru, jam belajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode A: [78, 82, 75, 88, 80, 79, 85, 81, 77, 84, 83, 76, 86, 80, 82]. Metode B: [72, 75, 70, 79, 74, 71, 77, 73, 69, 76, 78, 72, 75, 74, 73] — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ringkasan deskriptif kedua kelompok secara terpisah. 2. Bandingkan skor maksimum, minimum, dan lebar sebaran (SDR). 3. Periksa kemungkinan efek langit/lantai (banyak nilai 100 atau 0). 4. Catat keterbatasan rancangan jika tidak ada pengacakan tingkat siswa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil deskriptif terverifikasi: Metode A x̄ = 81,07 (s = 3,75); Metode B x̄ = 73,87 (s = 2,88). SDR = 3,75/2,88 = 1,30. Tidak tampak pencilan ekstrem maupun efek langit/lantai. Latihan: sebutkan dua alasan mengapa perbedaan kemampuan awal antar-kelas dapat membiaskan kesimpulan jika pretest tidak tersedia.</p>

  <h4>Batas Cakupan</h4>
  <p>Model kovarians (ANCOVA) untuk mengontrol skor pretest berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan alur eksplorasi serupa Bab 15 namun dengan konteks ilmu sosial/pendidikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hubungan sebab-akibat murni dari dua kelas utuh tanpa mencatat adanya potensi perbedaan awal antar-kelas.</p>

  </details>

  <details>
  <summary><h3>B. Menjalankan uji t Welch, selang kepercayaan, dan ukuran efek</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjalankan uji t Welch, selang kepercayaan, dan ukuran efek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara lengkap statistik t Welch, derajat kebebasan Satterthwaite, nilai-p eksak, 95% CI selisih skor, dan Cohen's d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan H₀: μ_A − μ_B = 0 vs H₁: μ_A − μ_B ≠ 0 (dua sisi, α = 0,05)</li>
    <li>Perhitungan v_A, v_B, SE_W, t_W, dan ν_W</li>
    <li>Evaluasi nilai-p eksak dan 95% CI selisih skor ujian</li>
    <li>Perhitungan Cohen's d (dan Hedges' g koreksi sampel kecil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_A = 3,7506²/15 = 0,9378; v_B = 2,8752²/15 = 0,5511; SE_W = √1,4889 = 1,2202; t_W = (81,067 − 73,867)/1,2202 = 5,901; ν_W = 26,23 — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Laksanakan uji t Welch (tanpa prauji Levene). 2. Hitung ν_W dan nilai-p dua sisi. 3. Bangun 95% CI bagi μ_A − μ_B. 4. Hitung Cohen's d = (x̄_A − x̄_B)/s_p dan Hedges' g = J·d. 5. Periksa apakah hasil stabil terhadap uji Student pooled sebagai sensitivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: t_W(26,23) = 5,901, p = 3,07 × 10⁻⁶ (&lt; 0,001). Selisih rerata = +7,20 poin dengan 95% CI [+4,69; +9,71] poin (menggunakan t_{0,025;26,23} ≈ 2,055). Dengan s_p = 3,342, diperoleh Cohen's d = 2,15 (dan Hedges' g ≈ 2,10). Latihan: hitung ulang menggunakan pembulatan konservatif ν = 26 dan periksa selisih batas CI.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke ukuran efek nonparametrik atau model hierarkis siswa-dalam-kelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan prosedur Bab 4, 10, 11, dan 16 dalam satu perhitungan utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'p = 0,000' atau melupakan satuan 'poin ujian' saat melaporkan selang kepercayaan selisih.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan makna edukatif dan batas generalisasi hasil</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan makna edukatif dan batas generalisasi hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan antara signifikansi statistik besar (p &lt; 0,001) dan klaim generalisasi yang sahih sesuai keterbatasan sampel 30 siswa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti praktis kenaikan 4,7–9,7 poin pada skala kelulusan 0–100</li>
    <li>Pemeriksaan konsistensi kesimpulan pada konteks sekolah/materi lain</li>
    <li>Pengakuan bahwa efek d = 2,15 sangat besar dalam riset pendidikan — perlu dicurigai adanya faktor lain (novelty effect atau perbedaan pengajar)</li>
    <li>Rekomendasi replikasi dengan pengacakan dan pretest</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek sebesar 7,20 poin (hampir satu kategori nilai huruf) sangat bermakna secara praktis apabila bebas bias perancu — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terjemahkan kedua ujung CI ke dalam konteks kurikulum (mis. pergeseran ambang nilai B− ke B+). 2. Uji kewajaran besarnya efek Cohen's d terhadap literatur pendidikan. 3. Daftarkan minimal tiga ancaman validitas internal/eksternal. 4. Rumuskan langkah replikasi yang lebih kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun 95% CI [+4,69; +9,71] poin sangat kuat secara statistik, ukuran efek d = 2,15 jarang muncul dari perubahan metode belajar saja di ruang kelas nyata. Pengajar wajib mengecek apakah Metode A juga mendapat jam latihan lebih banyak atau soal yang lebih sesuai. Latihan: susun satu paragraf refleksi kritis atas keterbatasan generalisasi hasil ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan meta-analisis efek pendidikan antar-sekolah.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sikap kehati-hatian ASA 2016 (Subbab 1.D) secara konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung merekomendasikan penerapan kebijakan seluruh provinsi dari satu percobaan kelas kecil n = 30.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan penelitian ringkas sesuai kaidah pelaporan ilmiah</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun laporan penelitian ringkas sesuai kaidah pelaporan ilmiah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis paragraf hasil dan tabel ringkas bergaya ilmiah Bahasa Indonesia yang memuat statistik deskriptif, diagnostik, uji utama, CI, ukuran efek, dan keterbatasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format kalimat baku: 'Peserta pada Metode A (M = 81,07; SD = 3,75) ...' </li>
    <li>Pencantuman t(df), nilai-p eksak, 95% CI, dan ukuran efek dalam satu alur padat</li>
    <li>Penempatan rincian asumsi dan normalitas dalam kalimat terpisah yang ringkas</li>
    <li>Kejelasan pemisahan bagian Hasil (deskriptif-inferensial) dan Diskusi (interpretasi-keterbatasan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh notasi baku: t(26,23) = 5,90; p &lt; 0,001; selisih rerata = 7,20 poin; 95% CI [4,69; 9,71]; d = 2,15; g = 2,10 — rujukan utama: (Delacre et al., 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan deskripsi sampel dan diagnostik singkat. 2. Laporkan hasil uji utama dengan notasi baku. 3. Sajikan tabel perbandingan berdampingan untuk kedua metode. 4. Tutup dengan simpulan proporsional dan batasan desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paragraf teladan: 'Hasil uji t Welch menunjukkan rerata skor ujian Metode A (M = 81,07; SD = 3,75; n = 15) lebih tinggi dibandingkan Metode B (M = 73,87; SD = 2,88; n = 15), t(26,23) = 5,90, p &lt; 0,001, selisih 7,20 poin (95% CI [4,69; 9,71]; Hedges' g = 2,10). Namun, karena alokasi tidak diacak per individu, hasil perlu direplikasi dengan kontrol kemampuan awal.' Latihan: sesuaikan paragraf ini untuk versi ringkas presentasi rapat sekolah.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan format bibliografi penuh APA edisi 7 tidak dibahas di luar penulisan angka statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penguasaan pelaporan yang dimulai dari Bab 1 dan diperhalus di Bab 10 (Delacre et al., 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin keluaran mentah perangkat lunak yang penuh istilah Inggris tanpa merangkumnya ke Bahasa Indonesia baku.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi penutup buku dan transisi ke perbandingan proporsi (Buku 17)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah evaluasi penutup buku dan transisi ke perbandingan proporsi (Buku 17).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penguasaan seluruh 18 bab Buku 16 serta mengenali batas tepat kapan permasalahan harus diteruskan ke Buku 17 (uji proporsi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar cek kompetensi inti Buku 16: Z, t-1, Welch/pooled, berpasangan, χ², F/Brown-Forsythe</li>
    <li>Latihan singkat membedakan data kuantitatif (rerata/varians) vs data biner (proporsi kelulusan)</li>
    <li>Contoh transisi pada kasus Bab 18: menguji persentase siswa yang lulus (skor ≥ 75)</li>
    <li>Peta jalan menuju buku lanjutan di kelompok 04. Uji Hipotesis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel skor kontinu (0–100) dianalisis dengan uji rerata/varians (Buku 16); variabel biner lulus/tidak lulus (skor ≥ 75) dianalisis dengan uji beda dua proporsi (Buku 17) — rujukan utama: (Wasserstein &amp; Lazar, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang rubrik kompetensi Bab 1–18 dan tandai bab yang masih perlu latihan ulang. 2. Identifikasi pada kasus Metode A vs B pertanyaan mana yang berupa rerata (7,20 poin) dan mana yang berupa proporsi kelulusan (15/15 = 100% vs 6/15 = 40%). 3. Alihkan pertanyaan proporsi tersebut ke Buku 17.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 18, pertanyaan 'apakah selisih rerata skor melebihi 0?' selesai di Buku 16 (t_W = 5,90, p &lt; 0,001). Pertanyaan lanjutan 'apakah persentase ketuntasan (skor ≥ 75) berbeda?' merupakan materi Buku 17 (uji beda dua proporsi / uji eksak Fisher). Latihan: sebutkan 2 pertanyaan riset di bidang Anda yang masing-masing milik Buku 16 dan Buku 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memulai rumus maupun komputasi uji proporsi Z di sini agar batas dengan Buku 17 tetap bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan struktur Buku 16 dan menyambungkan estafet belajar ke Buku 17 dan kelompok 04. Uji Hipotesis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah skor kontinu menjadi biner lulus/tidak lulus tanpa alasan kuat (dikotomisasi menghilangkan informasi statistik) atau sebaliknya memakai uji t untuk data murni ya/tidak.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Box, G. E. P. (1953). Non-Normality and Tests on Variances. <em>Biometrika</em>, 40(3–4), 318–335. https://doi.org/10.1093/biomet/40.3-4.318</li>
  <li>Brown, M. B., &amp; Forsythe, A. B. (1974). Robust Tests for the Equality of Variances. <em>Journal of the American Statistical Association</em>, 69(346), 364–367. https://doi.org/10.1080/01621459.1974.10482955</li>
  <li>Delacre, M., Lakens, D., &amp; Leys, C. (2017). Why Psychologists Should by Default Use Welch's t-test Instead of Student's t-test. <em>International Review of Social Psychology</em>, 30(1), 92–101. https://doi.org/10.31219/osf.io/sbp6k</li>
  <li>Satterthwaite, F. E. (1946). An Approximate Distribution of Estimates of Variance Components. <em>Biometrics Bulletin</em>, 2(6), 110–114. https://doi.org/10.2307/3002019</li>
  <li>Shapiro, S. S., &amp; Wilk, M. B. (1965). An Analysis of Variance Test for Normality (Complete Samples). <em>Biometrika</em>, 52(3–4), 591–611. https://doi.org/10.1093/biomet/52.3-4.591</li>
  <li>Student. (1908). The Probable Error of a Mean. <em>Biometrika</em>, 6(1), 1–25. https://doi.org/10.1093/biomet/6.1.1</li>
  <li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. <em>The American Statistician</em>, 70(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108</li>
  <li>Welch, B. L. (1947). The Generalization of 'Student's' Problem When Several Different Population Variances Are Involved. <em>Biometrika</em>, 34(1–2), 28–35. https://doi.org/10.1093/biomet/34.1-2.28</li>
</ul>
</details>
