<h1>Blueprint Buku 32 — Text-to-Speech: Vocoder dan TTS</h1>

<p><strong>Identitas Buku:</strong> Bidang 08. Ilmu Komputer — Cabang 03. Grafika, Antarmuka, dan Multimedia — Topik Pengolahan Audio — <strong>Text-to-Speech: Vocoder dan TTS</strong> (20 Bab, 101 Subbab).</p>
<p><strong>Batas Cakupan Utama:</strong> Buku ini membahas sistem Text-to-Speech (TTS) ujung-ke-ujung meliputi normalisasi teks dan front-end linguistik, G2P, prosodi dan W3C SSML 1.1, sintesis klasik (forman, konkatenatif, unit selection, HMM), rekonstruksi fase Griffin-Lim, vocoder parametrik WORLD, model akustik neural (Tacotron, Tacotron 2, FastSpeech 2), vocoder neural (WaveNet, WaveGlow, MelGAN, HiFi-GAN), arsitektur satu tahap VITS, model bahasa kodek zero-shot (EnCodec dan VALL-E), evaluasi MOS ITU-T P.800.1 dan metrik objektif, kurasi korpus dan pelatihan, optimasi deployment streaming/edge, serta etika kloning suara. Buku ini TIDAK membahas dasar sampling/kuantisasi/format file audio (Buku 28), DSP filter dan FFT dasar (Buku 29), produksi musik/DAW (Buku 30), pengenalan wicara otomatis/ASR (Buku 31), maupun NLP/NLU/LLM tingkat lanjut (Buku 18-23).</p>

<details open>
<summary><h2>Daftar Bab Buku 32</h2></summary>
<ol>
<li>Bab 1: Peta Sistem Text-to-Speech dan Arsitektur Sintesis Wicara (6 subbab)</li>
<li>Bab 2: Normalisasi Teks dan Front-End Linguistik untuk TTS (5 subbab)</li>
<li>Bab 3: Konversi Grafem-ke-Fonem (G2P) dan Leksikon Pelafalan (5 subbab)</li>
<li>Bab 4: Prosodi, Kontur F0, Durasi, dan Penanda W3C SSML 1.1 (5 subbab)</li>
<li>Bab 5: Sintesis Klasik: Forman, Konkatenatif, Unit Selection, dan HMM (5 subbab)</li>
<li>Bab 6: Rekonstruksi Fase Griffin-Lim dan Spektrogram Mel untuk TTS (5 subbab)</li>
<li>Bab 7: Vocoder Parametrik Real-Time: WORLD, STRAIGHT, dan Source-Filter (5 subbab)</li>
<li>Bab 8: Tacotron: Seq2Seq Berbasis Atensi untuk Sintesis Karakter-ke-Spektrogram (5 subbab)</li>
<li>Bab 9: Tacotron 2: Prediksi Mel-Spektrogram dan Pengondisian WaveNet (5 subbab)</li>
<li>Bab 10: FastSpeech 2: Model Non-Autoregresif dan Adaptor Variansi (5 subbab)</li>
<li>Bab 11: WaveNet: Konvolusi Kausal Terdilatasi untuk Audio Mentah (5 subbab)</li>
<li>Bab 12: Vocoder Berbasis Flow: WaveGlow dan Normalizing Flow Audio (5 subbab)</li>
<li>Bab 13: MelGAN: Generator Konvolusional dan Diskriminator Multiskala (5 subbab)</li>
<li>Bab 14: HiFi-GAN: Multi-Period Discriminator dan Multi-Receptive Field Fusion (5 subbab)</li>
<li>Bab 15: VITS: Sintesis End-to-End dengan CVAE, Flow, dan Pembelajaran Adversarial (5 subbab)</li>
<li>Bab 16: Neural Audio Codec dan Model Bahasa Kodek untuk Zero-Shot TTS (EnCodec &amp; VALL-E) (5 subbab)</li>
<li>Bab 17: Evaluasi Kualitas TTS: MOS ITU-T P.800.1, RTF, dan Metrik Objektif (5 subbab)</li>
<li>Bab 18: Korpus Audio TTS, Pra-pemrosesan, Penyelarasan Paksa, dan Pelatihan Stabil (5 subbab)</li>
<li>Bab 19: Deployment Produksi: Streaming, Kuantisasi, Latensi, dan Optimasi Edge (5 subbab)</li>
<li>Bab 20: Aplikasi Asisten, Aksesibilitas, Dubbing Multibahasa, dan Etika Kloning Suara (5 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Peta Sistem Text-to-Speech dan Arsitektur Sintesis Wicara</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan jalur ujung-ke-ujung dari teks mentah ke gelombang suara pada sistem Text-to-Speech (TTS), membandingkan paradigma klasik, dua tahap neural, ujung-ke-ujung, dan model bahasa kodek, sekaligus menegaskan batas cakupan terhadap Buku 28 sampai Buku 31 serta rumpun Pemrosesan Bahasa Alami.</p>
  <details>
  <summary><h3>A. Evolusi paradigma sintesis wicara dari sistem berbasis aturan ke neural</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri pergeseran empat generasi TTS berdasarkan ketergantungan pada rekayasa fitur linguistik dan kualitas naturalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan arsitektur TTS ke dalam generasi forman/aturan, konkatenatif, parametrik statistik, atau neural modern serta menjelaskan trade-off kontrol dan naturalitasnya (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Tinjauan kronologis mencakup sintesis forman, konkatenasi difon dan unit selection, HMM statistik parametrik, hingga model neural seq2seq dan ujung-ke-ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Text-to-Speech (TTS) adalah sistem konversi teks masukan menjadi gelombang wicara x(t) dengan laju sampel f_s (lazimnya 16.000 Hz, 22.050 Hz, atau 24.000 Hz). Generasi pertama memodelkan traktus vokal secara analitis; generasi kedua merangkai potongan rekaman; generasi ketiga memodelkan parameter akustik secara probabilistik; generasi keempat mempelajari pemetaan teks ke spektrogram atau gelombang langsung dari pasangan data (Taylor, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemetaan umum ditulis sebagai f: T -&gt; F -&gt; x(t) dengan T sebagai urutan karakter atau fonem, F sebagai fitur akustik antara (misalnya spektrogram mel), dan x(t) sebagai sampel audio diskret. Evaluasi perbandingan antar-generasi menggunakan uji dengar MOS 1 sampai 5 sesuai ITU-T P.800.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai perbandingan praktis, Tacotron berbasis Griffin-Lim mencatat MOS 3,82 pada set evaluasi bahasa Inggris AS (Wang dkk., 2017), sedangkan Tacotron 2 dengan vocoder WaveNet mencapai MOS 4,526 dibandingkan rekaman asli 4,582 (Shen dkk., 2018). Latihan: susun tabel perbandingan 4 generasi TTS berdasarkan kebutuhan data jam rekaman, kompleksitas front-end, dan latensi inferensi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memetakan arsitektur konseptual TTS; teori sampling Nyquist, kedalaman bit PCM, dan kompresi file audio diserahkan ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung konseptual bagi Bab 5 (sintesis klasik), Bab 8 sampai Bab 10 (model akustik neural), dan Bab 11 sampai Bab 16 (vocoder dan codec modern).</p>
  <h4>Kesalahan umum</h4><p>Menganggap generasi lama sepenuhnya usang tanpa mencatat bahwa sintesis forman atau HMM ringan masih dipakai pada pembaca layar tertanam berdaya sangat rendah.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi pipeline dua tahap: front-end, model akustik, dan vocoder</h3></summary>
  <p><strong>Catatan:</strong> Membedah tanggung jawab terpisah pada arsitektur TTS dua tahap yang dominan di lingkungan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar diagram aliran data dan menetapkan antarmuka tensor antara front-end linguistik, model akustik, dan vocoder neural (Shen dkk., 2018; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Tiga blok utama meliputi pemrosesan teks (normalisasi, G2P, prosodi), model akustik penghasil spektrogram mel, serta vocoder pembalik spektrogram menjadi gelombang PCM.</p>
  <h4>Definisi &amp; notasi</h4><p>Front-end memetakan string UTF-8 menjadi urutan token fonem p = (p_1, ..., p_L). Model akustik menghasilkan matriks mel-spektrogram M berukuran C x T_f dengan C umumnya 80 kanal mel dan T_f jumlah bingkai waktu. Vocoder mengubah M menjadi vektor gelombang y berukuran T_s = T_f x H, di mana H adalah hop length (misalnya 256 sampel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika laju sampel f_s = 22.050 Hz dan hop length H = 256 sampel, maka satu bingkai mel mewakili durasi delta_t = H / f_s = 256 / 22.050 = 0,01161 detik (sekitar 11,61 ms), atau 86,13 bingkai per detik. Prosedur perancangan: kunci f_s, N_FFT, window length, hop length, f_min, f_max, dan jumlah kanal mel secara identik antara pelatihan model akustik dan vocoder.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ujaran berdurasi 5 detik pada f_s = 22.050 Hz dan H = 256, jumlah bingkai yang dihasilkan sekitar floor(5 x 22.050 / 256) = 430 bingkai; jika C = 80, tensor mel berukuran 80 x 430 = 34.400 nilai floating-point. Latihan: hitung ukuran tensor mel dalam byte pada presisi FP32 dan FP16 untuk audio 12 detik pada f_s = 24.000 Hz dan H = 256.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail transformasi Fourier diskret dan desain filterbank mel dari nol karena telah dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 2 (front-end), Bab 6 (spektrogram mel), serta Bab 8 sampai Bab 14 (implementasi model akustik dan vocoder).</p>
  <h4>Kesalahan umum</h4><p>Melatih vocoder pada parameter mel f_max = 8.000 Hz lalu menggunakannya pada keluaran model akustik dengan f_max = 11.025 Hz, yang langsung merusak warna suara dan menimbulkan artefak desis.</p>
  </details>
  <details>
  <summary><h3>C. Masalah pemetaan satu-ke-banyak (one-to-many) pada sintesis wicara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu kalimat teks dapat diucapkan secara benar dalam banyak variasi akustik yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi sumber variabilitas ucapan untuk satu teks masukan dan menjelaskan dampaknya terhadap fungsi loss MSE atau L1 pada pelatihan TTS (Ren dkk., 2021; Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Variabilitas mencakup durasi fonem, kontur nada F0, energi/kekerasan suara, jeda, aksen, emosi, serta kondisi akustik ruang rekaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan satu-ke-banyak berarti p(y | x) bersifat multimodal untuk satu teks x. Fungsi loss deterministik rata-rata seperti L2 = ||y_hat - y||_2^2 mendorong prediksi menuju rata-rata bersyarat E[y | x], yang pada domain akustik sering terdengar datar, kabur, atau terlalu halus (over-smoothed) (Ren dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meredam ambiguitas, model modern menambahkan variabel kondisional v = (d, p, e) berupa durasi, nada, dan energi pada FastSpeech 2, atau variabel laten z ~ N(mu, sigma^2) pada CVAE VITS sehingga model mempelajari p(y | x, v) atau p(y | x, z) yang lebih tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya kata 'sekarang' dapat diucapkan dengan durasi 0,45 detik (nada netral) maupun 0,78 detik (nada naik bertanya); rata-rata spektral kedua rekaman tidak selalu mewakili ucapan alami. Latihan: rancang tiga strategi kondisioning untuk memisahkan informasi semantik teks dari variasi gaya bicara.</p>
  <h4>Batas Cakupan</h4><p>Analisis emosi psikologis dan pragmatik wacana tingkat tinggi diserahkan ke rumpun Pemrosesan Bahasa Alami dan Psikologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar motivasi bagi Bab 10 (Adaptor Variansi FastSpeech 2), Bab 15 (durasi stokastik VITS), dan Bab 16 (kodek bahasa neural).</p>
  <h4>Kesalahan umum</h4><p>Menambah ukuran jaringan semata tanpa menambahkan informasi variansi atau pelatihan adversarial, padahal akar masalah suara kaku terletak pada sifat multimodal data target.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan arsitektur autoregresif vs non-autoregresif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsekuensi komputasi dan stabilitas penyelarasan antara pembangkitan berurutan dan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kompleksitas waktu inferensi, risiko artefak pengulangan/pelompatan kata, dan kebutuhan alignment eksplisit antara TTS autoregresif dan non-autoregresif (Shen dkk., 2018; Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Pembahasan meliputi ketergantungan kausal antar-bingkai, paparan bias (exposure bias), perhatian monotonik, serta percepatan paralel GPU pada FastSpeech 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Model autoregresif memfaktorisasi distribusi bersama sebagai p(y_1:T | x) = prod_(t=1)^T p(y_t | y_&lt;t, x). Model non-autoregresif membangkitkan seluruh bingkai mel secara paralel setelah durasi fonem ditentukan, tanpa menunggu keluaran bingkai t-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio percepatan inferensi RTF diukur dari waktu komputasi dibagi durasi audio. Pada eksperimen Ren dkk. (2021) di satu GPU V100 dengan vocoder Parallel WaveGAN, Transformer TTS autoregresif mencatat RTF 9,32 x 10^-1, sedangkan FastSpeech 2 mencatat RTF 1,95 x 10^-2 (47,8 kali lebih cepat).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kalimat menghasilkan audio 10 detik, Transformer TTS pada patokan tersebut membutuhkan sekitar 9,32 detik waktu sintesis, sementara FastSpeech 2 hanya sekitar 0,195 detik. Latihan: hitung batas atas RTF agar sistem asisten suara merespons 2 detik audio dalam waktu kurang dari 250 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kernel CUDA tingkat perangkat keras rendah; optimasi inferensi terapan dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dan Bab 9 (Tacotron/Tacotron 2 autoregresif) dengan Bab 10 (FastSpeech 2 non-autoregresif) dan Bab 15 (VITS).</p>
  <h4>Kesalahan umum</h4><p>Memilih arsitektur autoregresif murni untuk produksi pembaca layar real-time berlatensi rendah tanpa mempertimbangkan biaya latensi sekuensial dan risiko kata berulang saat kalimat panjang.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur ujung-ke-ujung (single-stage) dan model bahasa kodek</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tren penggabungan model akustik dan vocoder serta pemanfaatan token audio diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan pipeline dua tahap, model ujung-ke-ujung seperti VITS, dan model bahasa kodek zero-shot seperti VALL-E berdasarkan representasi antara dan kebutuhannya atas data latih (Kim dkk., 2021; Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Perbandingan meliputi penghapusan mismatch mel antara tahap pelatihan dan inferensi, penggunaan VAE + normalizing flow, serta tokenisasi audio melalui EnCodec.</p>
  <h4>Definisi &amp; notasi</h4><p>Model single-stage memetakan urutan teks/fonem langsung ke gelombang x(t) dalam satu grafik diferensiabel. Model bahasa kodek mengubah audio menjadi urutan token diskret c_(t,k) menggunakan Residual Vector Quantization (RVQ), lalu memperlakukan TTS sebagai prediksi token bersyarat (Défossez dkk., 2022; Wang dkk., 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada arsitektur dua tahap, vocoder dilatih pada mel asli M_gt tetapi menerima mel prediksi M_hat saat inferensi; celah distribusi D(M_gt, M_hat) memaksa fine-tuning tambahan. VITS menghilangkan celah itu dengan decoder berbasis HiFi-GAN yang langsung dilatih dari representasi laten z dengan fungsi loss gabungan L_vae = L_recon + L_kl + L_dur + L_adv(G) + L_fm(G) (Kim dkk., 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh EnCodec 24 kHz dengan laju bingkai 75 Hz dan 8 codebook masing-masing 1.024 entri (10 bit per kode), laju bit kompresi adalah 75 x 8 x 10 = 6.000 bps (6 kbps) (Défossez dkk., 2022). Latihan: hitung total token yang harus diprediksi VALL-E untuk membangkitkan 4 detik audio pada 75 Hz dengan 8 level kuantisasi.</p>
  <h4>Batas Cakupan</h4><p>Pelatihan bahasa alami skala besar (LLM) dan pemodelan makna semantik lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan awal menuju Bab 15 (VITS) dan Bab 16 (EnCodec dan VALL-E).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan model kodek diskret dengan vocoder klasik tanpa memperhitungkan bahwa error prediksi token pertama pada tingkat AR akan merambat ke seluruh level residual.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan buku TTS dan keterkaitan dengan Buku 28-31 serta NLP</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pemisahan materi yang tegas agar buku fokus pada rekayasa TTS dan vocoder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah suatu persoalan teknis termasuk dalam domain TTS (Buku 32), ASR (Buku 31), pemrosesan sinyal audio (Buku 28-29), DAW musik (Buku 30), atau NLP (Buku 18-23) (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Pemetaan batas mencakup representasi sinyal digital, DSP filter, sintesis musik, pengenalan wicara otomatis, serta pemahaman bahasa alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain TTS mencakup transformasi teks ternormalisasi/SSML menjadi gelombang suara manusia sintetis beserta vocoder, evaluasi persepsi MOS, dan kendali prosodi. Domain ASR adalah kebalikannya, yakni gelombang suara menjadi teks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji arah pemetaan sebagai aturan keputusan: x(t) -&gt; T adalah ranah Buku 31 (ASR); T -&gt; x(t) adalah ranah Buku 32 (TTS); manipulasi sinyal x(t) -&gt; y(t) tanpa model teks/fonem adalah ranah Buku 28-29; penalaran semantik T -&gt; makna/jawaban adalah ranah NLP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus: sebuah chatbot suara mengalami salah tafsir tanggal pada kalimat 'dua belas Mei'. Bagian pemahaman intent ditangani NLP, konversi '12/05' menjadi teks lisan 'dua belas Mei' ditangani front-end TTS (Bab 2), dan kualitas warna suara ditangani vocoder TTS (Bab 14). Latihan: klasifikasikan 6 masalah sistem voice assistant ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak membahas perancangan algoritma dialog, RAG, NER, atau pelatihan model ASR Whisper.</p>
  <h4>Keterkaitan</h4><p>Mengunci batas cakupan sebelum masuk ke pembahasan teknis Bab 2 sampai Bab 20 dan mencegah tumpang tindih dengan seri buku tetangga.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan modul tanya-jawab LLM atau transkripsi ASR secara panjang lebar ke dalam blueprint TTS sehingga fokus teknis vocoder dan akustik menjadi kabur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Normalisasi Teks dan Front-End Linguistik untuk TTS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan transformasi teks tertulis mentah menjadi bentuk lisan yang siap dibaca (spoken form), mencakup tokenisasi, ekspansi angka, singkatan, tanggal, mata uang, serta penanganan homograf sesuai kaidah front-end TTS.</p>
  <details>
  <summary><h3>A. Arsitektur front-end teks dan perbedaan bentuk tulis vs bentuk lisan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa teks mentah di dunia nyata tidak dapat langsung diumpankan ke model akustik tanpa normalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pipeline front-end yang memisahkan segmentasi kalimat, tokenisasi, klasifikasi semiotic class, dan verbalisasi menjadi teks lisan baku (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Pembahasan meliputi non-standard words (NSW), tanda baca pembentuk jeda, karakter Unicode khusus, simbol matematika, dan pencampuran bahasa (code-switching).</p>
  <h4>Definisi &amp; notasi</h4><p>Non-Standard Words (NSW) adalah token yang pelafalannya tidak dapat diturunkan langsung dari ejaan standar, seperti 'Rp25.000', '2026', 'dr.', 'Jl.', dan 'km/jam'. Verbalisasi mengubah bentuk tulis (written form) menjadi bentuk lisan (spoken form).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pipeline sekuensial: T_raw -&gt; Pembersihan Unicode -&gt; Segmentasi Kalimat -&gt; Tokenisasi -&gt; Klasifikasi Kelas Semiotik (angka, tanggal, waktu, uang, akronim, biasa) -&gt; Verbalisasi -&gt; T_spoken. Setiap tahap wajib menjaga pemetaan offset karakter agar tag SSML tetap sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalimat 'Rapat tgl 12/05/2026 pukul 14.30 WIB di Jl. Merdeka No. 8' dinormalisasi menjadi 'Rapat tanggal dua belas Mei dua ribu dua puluh enam pukul empat belas lewat tiga puluh waktu Indonesia barat di Jalan Merdeka nomor delapan'. Latihan: tulis aturan ekspansi untuk 5 contoh teks nota belanja rupiah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada normalisasi untuk pelafalan TTS; analisis sintaksis formal mendalam dan terjemahan mesin berada di rumpun NLP.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung bagi modul G2P pada Bab 3 dan penandaan prosodi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh tanda baca saat pembersihan teks sehingga model TTS kehilangan sinyal intonasi tanya, jeda koma, dan batas kalimat.</p>
  </details>
  <details>
  <summary><h3>B. Verbalisasi angka, mata uang, satuan ukur, dan format waktu</h3></summary>
  <p><strong>Catatan:</strong> Membahas aturan deterministik berbasis tata bahasa atau WFST untuk melafalkan numerik secara bebas galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun aturan verbalisasi terstruktur untuk bilangan kardinal, ordinal, pecahan, desimal, nomor telepon, mata uang, serta format waktu 24 jam (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Membedakan pelafalan angka kuantitas vs deret digit, penempatan satuan setelah angka, variasi koma desimal Indonesia, serta konversi simbol mata uang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kardinal menyatakan jumlah ('seribu dua ratus'), ordinal menyatakan urutan ('ke-3' menjadi 'ketiga'), sedangkan kode/nomor telepon dibaca digit demi digit ('0812' menjadi 'kosong delapan satu dua' atau 'nol delapan satu dua').</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penentuan tipe angka: deteksi pola regex atau konteks kata sebelumnya ('no.', 'kode', 'telp', 'Rp', '%', 'kg'). Untuk desimal bahasa Indonesia, tanda koma ',' di antara digit dibaca 'koma' (misalnya '3,14' menjadi 'tiga koma satu empat', bukan 'tiga koma empat belas').</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kontras: '2.500 m' dibaca 'dua ribu lima ratus meter', sedangkan '2,500' dalam dokumen berbahasa Inggris berarti 'dua ribu lima ratus'. Jika lokalisasi salah ditetapkan, TTS menghasilkan pelafalan yang keliru seribu kali lipat. Latihan: rancang tabel pengujian 10 kasus batas angka lokal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model bahasa generatif besar untuk normalisasi konteks terbuka; fokus pada keandalan produksi yang dapat diuji.</p>
  <h4>Keterkaitan</h4><p>Menggunakan pemetaan kelas semiotik dari 2.A dan menyediakan teks bersih untuk G2P Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan model neural TTS menebak pelafalan angka mentah '1029384' dari data latih kecil, yang sering berujung pada halusinasi digit atau lompatan suku kata.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan singkatan, akronim, dan inisialisme</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kata yang disingkat untuk diekspansi penuh, akronim yang dilafalkan sebagai kata, dan inisialisme yang dieja per huruf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun klasifikasi tiga jalur untuk singkatan dan menyiapkan kamus pengecualian spesifik domain (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Pola ekspansi penuh ('dkk.', 'yg'), akronim silabis ('BPJS' vs 'LIPI', 'NASA'), dan inisialisme huruf demi huruf ('URL', 'API', 'CPU').</p>
  <h4>Definisi &amp; notasi</h4><p>Akronim adalah singkatan yang diucapkan mengikuti fonotaktik kata (misalnya 'BMKG' umumnya dieja per huruf sebagai inisialisme, sedangkan 'BUMN' lazim dieja per huruf dan 'BULOG' diucapkan sebagai kata 'bu-log').</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur resolusi: (1) cek leksikon domain berprioritas tinggi; (2) cek apakah bentuk cocok dengan kamus singkatan umum; (3) gunakan fitur huruf kapital + rasio vokal-konsonan untuk memprediksi pengejaan huruf versus pelafalan silabis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dokumen kedokteran/teknologi, 'KHz' harus dibaca 'kilohertz', bukan 'ka ha zet'. Untuk 'Dr.' di awal nama orang di Indonesia, aturan kapitalisasi membedakan 'Dr.' (doktor) dari 'dr.' (dokter). Latihan: klasifikasikan 12 singkatan teknis bidang komputer ke tiga jalur pelafalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas disambiguasi entitas bernama (NER) lintas dokumen panjang.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat ke leksikon pengecualian pada Bab 3 dan elemen sub/say-as pada W3C SSML 1.1 di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengubah seluruh teks menjadi huruf kecil sebelum tahap normalisasi sehingga petunjuk visual akronim kapital seperti 'IT' (teknologi informasi) tercampur dengan kata biasa 'it'.</p>
  </details>
  <details>
  <summary><h3>D. Disambiguasi homograf dan ambiguitas konteks lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kata berejaan sama tetapi berbeda pelafalan dan makna berdasarkan kelas kata atau konteks sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kasus homograf kritis (misalnya huruf 'e' pepet vs taling pada bahasa Indonesia atau 'read'/'lead' pada bahasa Inggris) dan merancang modul disambiguasi ringan (Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Cakupan meliputi homograf semantik, variasi vokal e-pepet/e-taling dalam bahasa Indonesia, serta fitur konteks POS tagging sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Homograf adalah pasangan leksem dengan representasi grafem identik tetapi transkripsi fonem berbeda, contohnya 'tahu' (makanan vs mengerti), 'serang' (kota vs tindakan), atau 'mental' (terpantul vs kejiwaan) dalam bahasa Indonesia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan disambiguasi memakai aturan jendela kata n-gram kiri/kanan, tagger kelas kata (Part-of-Speech), atau pengklasifikasi ringan P(fonem | grafem, konteks_(-k..+k)) sebelum mengirim urutan kata ke G2P.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kalimat 'Dia mental dari panggung', kata 'mental' memakai fonem e-pepet /mən.tal/, sedangkan pada 'Kesehatan mental sangat penting', memakai e-taling /mɛn.tal/. Pada bahasa Inggris, 'I read it yesterday' (/rɛd/) berbeda dari 'I will read it' (/riːd/). Latihan: buat 5 pasangan kalimat uji homograf.</p>
  <h4>Batas Cakupan</h4><p>Model pemahaman konteks wacana mendalam di luar jendela lokal diserahkan ke rumpun NLP.</p>
  <h4>Keterkaitan</h4><p>Langsung menentukan akurasi transkripsi fonem pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu entri fonem statis per grafem di leksikon sehingga setiap homograf selalu diucapkan dengan pelafalan paling sering.</p>
  </details>
  <details>
  <summary><h3>E. Segmentasi kalimat, jeda tanda baca, dan teks campuran multibahasa</h3></summary>
  <p><strong>Catatan:</strong> Mengatur pemotongan teks panjang menjadi potongan aman bagi model akustik dan menangani istilah asing sisipan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan strategi chunking berbasis batas klausa/tanda baca dan batas panjang token untuk mencegah degradasi perhatian pada kalimat sangat panjang (Taylor, 2009; Shen dkk., 2018).</p>
  <h4>Poin bahasan</h4><p>Aturan titik singkatan vs akhir kalimat, penyisipan token jeda (pause/sil), batas karakter per inferensi, dan deteksi kode bahasa per token.</p>
  <h4>Definisi &amp; notasi</h4><p>Chunking adalah pemecahan paragraf panjang menjadi unit sintesis 1 hingga 2 kalimat (umumnya 120 sampai 300 karakter) agar durasi audio tetap berada di rentang pelatihan model (biasanya 2 sampai 15 detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemotongan hierarkis: (1) utamakan pemisah titik, tanda tanya, tanda seru; (2) jika masih melebihi batas karakter L_max, pecah pada titik koma atau koma; (3) sisipkan jeda diam terkontrol (misalnya 150-350 ms antar-klausa dan 400-700 ms antar-paragraf) dengan crossfade singkat 10 ms agar tidak timbul bunyi klik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah paragraf 900 karakter diumpankan sekaligus ke Tacotron 2 yang dilatih pada segmen maksimal 12 detik, atensi dapat runtuh pada paruh kedua kalimat. Memecahnya menjadi 4 potongan masing-masing sekitar 225 karakter menjaga stabilitas prosodi. Latihan: rancang fungsi chunking Python yang tidak memotong 'dkk.' atau 'Dr.' sebagai akhir kalimat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengenalan bahasa otomatis skala web; deteksi berfokus pada sisipan kata pendek dalam satu teks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan potongan teks terukur untuk Bab 8 sampai Bab 10 serta manajemen latensi streaming pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memotong teks secara paksa berdasarkan indeks karakter tetap di tengah kata, yang merusak pelafalan dan memutus intonasi kalimat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konversi Grafem-ke-Fonem (G2P) dan Leksikon Pelafalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana kata yang sudah dinormalisasi diubah menjadi rangkaian fonem baku (IPA atau ARPABET) melalui kombinasi leksikon pelafalan dan model G2P berbasis aturan atau neural.</p>
  <details>
  <summary><h3>A. Sistem simbol fonetik: IPA, ARPABET, dan inventaris fonem target</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan representasi fonetik standar untuk melatih model akustik lintas bahasa dan mencegah ambiguitas ejaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih skema notasi fonem (IPA atau ARPABET) sesuai bahasa target dan menghitung ukuran inventaris token yang harus dipelajari encoder TTS (Taylor, 2009; Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Pembahasan meliputi simbol vokal, konsonan, tanda tekanan kata (stress marker), batas suku kata, serta token khusus (spasi, tanda baca, blank).</p>
  <h4>Definisi &amp; notasi</h4><p>International Phonetic Alphabet (IPA) adalah standar transkripsi fonetik universal; ARPABET adalah himpunan kode ASCII untuk bahasa Inggris Amerika (misalnya 'AA1' untuk vokal bertekanan primer). VITS menggunakan urutan fonem IPA yang diselingi token blank mengikuti Glow-TTS (Kim dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total ukuran kosakata encoder V = |P_fonem| + |P_tanda_baca| + |P_spesial|. Token spesial lazimnya mencakup &lt;pad&gt;, &lt;bos&gt;, &lt;eos&gt;, &lt;sp&gt; (spasi antar-kata), dan &lt;unk&gt; atau &lt;blank&gt;.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada teks bahasa Indonesia baku, inventaris IPA inti mencakup sekitar 6 vokal (/a, i, u, e, ə, o/) ditambah diftong (/aɪ̯, aʊ̯, oɪ̯/) dan sekitar 20-23 konsonan dasar serta bunyi serapan (/f, v, z, ʃ, x/). Latihan: transkripsikan 5 kata teknis bahasa Indonesia dan Inggris ke simbol IPA lengkap dengan batas suku kata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fonetik akustik artikulatoris biologis secara mendalam; fokus pada representasi diskret untuk komputasi TTS.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama dari teks normal (Bab 2) ke input embedding encoder pada Bab 8, 9, 10, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan huruf ortografis langsung pada bahasa berejaan tidak teratur seperti bahasa Inggris dengan data latih kecil sehingga model gagal melafalkan kata serapan atau nama diri.</p>
  </details>
  <details>
  <summary><h3>B. Leksikon pelafalan (pronunciation dictionary) dan pencocokan morfologis</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kamus pelafalan sebagai lapisan utama yang deterministik, cepat, dan mudah diaudit tim editorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang struktur kamus pelafalan dengan dukungan varian pelafalan, tekanan kata, dan prioritas override domain (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Cakupan meliputi format CMUdict, struktur PLS (Pronunciation Lexicon Specification), mekanisme fallback berbasis imbuhan, dan versi kamus.</p>
  <h4>Definisi &amp; notasi</h4><p>Leksikon pelafalan adalah tabel pemetaan kata -&gt; transkripsi fonem (contoh pada CMUdict: 'READ' memiliki dua entri 'R IY1 D' dan 'R EH1 D'). Lapisan override pengguna memungkinkan perbaikan nama merek atau istilah medis tanpa melatih ulang model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas resolusi 4 tingkat: (1) tag phoneme eksplisit pada SSML; (2) kamus override domain/pengguna; (3) leksikon bahasa utama; (4) model fallback G2P untuk kata di luar leksikon (Out-of-Vocabulary/OOV).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah platform e-book memakai nama penerbit 'Stepping-Stone', memasukkannya ke kamus override menjamin seluruh bab selalu konsisten. Latihan: susun skema kamus JSON/TSV 10 entri istilah ilmu komputer beserta penanda tekanan kata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan kamus linguistik lapangan melalui perekaman informan.</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan dengan modul fallback G2P (3.C) dan elemen SSML phoneme (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengedit bobot model akustik hanya untuk memperbaiki satu salah lafal nama produk, alih-alih menambahkan entri pada leksikon override.</p>
  </details>
  <details>
  <summary><h3>C. Model G2P neural berbasis sequence-to-sequence dan transformer</h3></summary>
  <p><strong>Catatan:</strong> Menangani kata di luar leksikon (OOV), nama orang, dan kata serapan baru melalui model neural grafem-ke-fonem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan arsitektur G2P seq2seq/Transformer, metrik evaluasi PER dan WER, serta strategi data latih agar tidak overfitting (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Perbandingan G2P berbasis WFST/n-gram versus encoder-decoder neural, penyelarasan grafem-fonem, serta beam search decoding.</p>
  <h4>Definisi &amp; notasi</h4><p>Phoneme Error Rate (PER) mengukur rasio kesalahan tingkat fonem menggunakan jarak edit Levenshtein antara transkripsi prediksi dan referensi. Word Error Rate (WER) G2P menghitung persentase kata yang memiliki setidaknya satu kesalahan fonem.</p>
  <h4>Rumus &amp; prosedur</h4><p>PER = (S + D + I) / N_ref, dengan S substitusi, D delesi, I insersi, dan N_ref total fonem referensi. WER_G2P = (jumlah kata dengan &gt;= 1 salah fonem) / total kata uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya dari 100 kata uji yang terdiri atas 650 fonem, terdapat 12 substitusi, 4 delesi, dan 3 insersi yang tersebar pada 15 kata berbeda. Maka PER = (12 + 4 + 3) / 650 = 19 / 650 = 2,92%, sedangkan WER_G2P = 15 / 100 = 15,0%. Latihan: hitung PER dan WER_G2P untuk 3 kata contoh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan ulang ASR atau decoding WFST pengenal wicara (lihat Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menangani kata OOV yang gagal ditemukan oleh leksikon 3.B dan menyiapkan urutan fonem bersih untuk model akustik.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya PER yang terlihat rendah tanpa melaporkan WER_G2P, padahal satu huruf vokal yang salah dalam satu kata sudah terdengar mengganggu bagi pendengar.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan karakter-langsung vs fonem dan kasus bahasa Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off menggunakan karakter ortografis langsung versus konversi ke fonem terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis kapan input karakter mencukupi dan kapan konversi fonem wajib diterapkan berdasarkan kedalaman ortografi bahasa (Taylor, 2009; Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Membahas ortografi transparan (bahasa Indonesia, Spanyol) dibanding ortografi dalam (bahasa Inggris, Prancis), serta peran blank token pada model VITS.</p>
  <h4>Definisi &amp; notasi</h4><p>Ortografi transparan memiliki korespondensi huruf-ke-bunyi yang hampir satu-ke-satu, meskipun tetap memiliki pengecualian seperti alofon 'e' (/e/ vs /ə/) dan kata serapan Inggris dalam teks bahasa Indonesia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji ablasi: latih dua model TTS identik (satu berbasis karakter, satu berbasis fonem IPA) pada dataset yang sama, lalu uji pada 50 kalimat berisi nama asing, kata majemuk, dan kata berejaan ambigu.</p>
  <h4>Contoh &amp; latihan</h4><p>Model Tacotron awal memprediksi langsung dari karakter bahasa Inggris (Wang dkk., 2017), namun sistem produksi seperti FastSpeech 2 dan VITS lazimnya menggunakan urutan fonem untuk mempercepat konvergensi dan menekan salah lafal pada kata langka (Ren dkk., 2021; Kim dkk., 2021). Latihan: rancang 20 kalimat uji bahasa Indonesia bercampur istilah Inggris untuk membandingkan karakter vs fonem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahasa beraksara logografis secara mendalam (seperti Hanzi/Kanji yang memerlukan romanisasi/pinyin/kana terpisah).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 (normalisasi) dengan keputusan representasi input pada Bab 8 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahasa Indonesia sama sekali tidak membutuhkan G2P sehingga seluruh kata 'teknologi', 'mental', atau 'server' diucapkan kaku sesuai ejaan literal.</p>
  </details>
  <details>
  <summary><h3>E. Validasi kualitas front-end dan integrasi pengujian regresi pelafalan</h3></summary>
  <p><strong>Catatan:</strong> Membangun rangkaian uji otomatis untuk memastikan perubahan aturan G2P tidak merusak pelafalan kata lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun suite pengujian unit dan regresi pelafalan yang mencakup angka, singkatan, homograf, dan kata serapan domain (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Mencakup golden test set, pelacakan regresi PER per kelas kata, audit log OOV dari trafik produksi, dan alur umpan balik editor.</p>
  <h4>Definisi &amp; notasi</h4><p>Golden test set adalah kumpulan pasangan (teks mentah, teks lisan baku, transkripsi fonem acuan) yang diverifikasi ahli bahasa dan dijalankan setiap kali leksikon atau model G2P diperbarui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cakupan uji minimum: hitung tingkat OOV = (jumlah token tak dikenal / total token unik) dan pantau penurunan WER_G2P per rilis. Tolak rilis pembaruan aturan bila regresi terjadi pada lebih dari 0% entri kritis (nama merek/istilah utama).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pembaruan aturan untuk 'km' secara tidak sengaja mengubah singkatan 'KMK' menjadi 'kilometerK', uji regresi langsung mendeteksi kegagalan sebelum audio dikirim ke pengguna. Latihan: rancang 15 baris uji regresi CSV untuk modul front-end TTS berbahasa Indonesia.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup infrastruktur CI/CD umum di luar kebutuhan pengujian front-end TTS.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian front-end Bab 2-3 sebelum beralih ke prosodi dan markup SSML pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan aturan regex perbaikan ad-hoc tanpa menguji dampaknya terhadap kalimat lama yang sudah benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Prosodi, Kontur F0, Durasi, dan Penanda W3C SSML 1.1</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana irama, intonasi, tekanan kata, dan jeda direpresentasikan serta dikendalikan baik di dalam model akustik maupun melalui standar markup W3C SSML 1.1.</p>
  <details>
  <summary><h3>A. Komponen prosodi wicara: F0, durasi, energi, dan struktur jeda</h3></summary>
  <p><strong>Catatan:</strong> Mengurai dimensi akustik utama yang membedakan ucapan robotik dari ucapan alami manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengukur dan menginterpretasikan kontur frekuensi fundamental (F0), durasi segmen, energi RMS, dan jeda (silence) pada sebuah ujaran (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Cakupan meliputi korelasi linguistik prosodi (intonasi kalimat berita vs tanya, fokus kata, frasa prosodik) serta perbedaan nada mutlak vs relatif dalam semitone.</p>
  <h4>Definisi &amp; notasi</h4><p>F0 (frekuensi fundamental) adalah laju getaran pita suara (Hz) yang dipersepsikan sebagai tinggi-rendah nada. Energi mencerminkan intensitas/kekerasan suara. Perubahan nada secara perseptual lebih linear pada skala semitone atau log-F0 dibandingkan Hz linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi perubahan nada dari frekuensi f_1 ke f_2 dalam semitone adalah delta_st = 12 x log_2(f_2 / f_1). Jika f_1 = 150 Hz naik ke f_2 = 189 Hz, maka delta_st = 12 x log_2(189 / 150) = 12 x 0,3334 = 4,00 semitone.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalimat tanya ya/tidak bahasa Indonesia cenderung menunjukkan kenaikan F0 pada suku kata terakhir (+3 sampai +6 semitone), sedangkan kalimat berita berakhir turun. Latihan: hitung perubahan semitone saat nada turun dari 220 Hz menjadi 165 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikolinguistik pemrosesan intonasi di korteks otak.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuantitatif bagi adaptor variansi (pitch, energy, duration) di FastSpeech 2 (Bab 10) dan pengendalian SSML (4.B-4.D).</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata dan loss F0 dalam skala Hz linear secara langsung sehingga selisih 20 Hz pada suara pria (100 ke 120 Hz) diperlakukan sama dengan 20 Hz pada suara wanita (240 ke 260 Hz).</p>
  </details>
  <details>
  <summary><h3>B. Standar W3C SSML 1.1: struktur dokumen, speak, say-as, dan sub</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari elemen dasar Speech Synthesis Markup Language (SSML) versi 1.1 untuk kendali teks dan pelafalan lintas platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis dokumen XML SSML 1.1 yang valid dengan elemen speak, say-as, sub, dan phoneme sesuai spesifikasi resmi W3C (W3C, 2010).</p>
  <h4>Poin bahasan</h4><p>Struktur XML prolog, atribut wajib xml:lang pada elemen speak, substitusi teks alias melalui sub, kontrol interpretasi melalui say-as, dan deklarasi pelafalan eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>W3C SSML 1.1 adalah spesifikasi berbasis XML untuk mengendalikan pelafalan, jeda, volume, nada, dan laju sintesis pada prosesor TTS yang patuh standar (W3C, 2010). Elemen speak adalah akar dokumen dengan atribut wajib xml:lang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemrosesan SSML: parse pohon XML -&gt; validasi skema (core/extended) -&gt; terapkan override phoneme/sub/say-as pada node daun -&gt; kirim anotasi jeda dan prosodi ke perencana akustik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penggunaan: menandai akronim W3C dengan sub alias agar dilafalkan penuh, atau membungkus kode pos '10210' dengan say-as interpret-as='digits' agar dieja 'satu nol dua satu nol'. Latihan: tulis satu dokumen SSML 1.1 lengkap berdurasi ~15 detik untuk pengumuman antrean layanan publik.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan ekstensi vendor proprietary (misalnya tag emosi khusus satu layanan cloud) hanya dicatat sebagai keterbatasan portabilitas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan langsung front-end Bab 2-3 dengan antarmuka kontrol prosodi Bab 4.C-4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan atribut wajib xml:lang pada elemen akar speak atau menyisipkan karakter '&lt;' dan '&amp;' tanpa escaping XML sehingga parser SSML gagal.</p>
  </details>
  <details>
  <summary><h3>C. Kontrol jeda, kecepatan, nada, dan volume melalui break dan prosody</h3></summary>
  <p><strong>Catatan:</strong> Memetakan atribut waktu jeda dan modifikasi parameter akustik dari SSML ke tensor kontrol model TTS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengatur elemen break (strength/time) dan prosody (rate, pitch, volume) serta menerjemahkan pengaturannya menjadi faktor pengali durasi dan pergeseran log-F0 (W3C, 2010; Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Membahas skala strength (x-weak sampai x-strong), jeda milidetik eksplisit, persentase rate, pergeseran pitch relatif/semitone, serta konversi volume dalam dB.</p>
  <h4>Definisi &amp; notasi</h4><p>Atribut rate='120%' mempercepat ucapan 1,2 kali (faktor skala durasi alpha = 1 / 1,2 = 0,833). Pengaturan pitch='+2st' menggeser log-F0 naik sebesar 2 semitone secara aditif pada skala logaritmik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada FastSpeech 2, kontrol kecepatan diterapkan langsung pada output Duration Predictor: d_baru = round(alpha x d_pred), di mana alpha &lt; 1 mempercepat bicara dan alpha &gt; 1 memperlambat bicara. Kontrol volume dalam desibel diterjemahkan menjadi pengali amplitudo g = 10^(dB / 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menaikkan volume sebesar +6 dB pada suatu segmen, pengali amplitudo linear adalah g = 10^(6 / 20) = 1,995 (hampir dua kali amplitudo). Perlu pengecekan clipping agar nilai puncak tetap &lt;= 1,0 (-0,1 dBFS). Latihan: hitung pengali durasi alpha dan amplitudo g untuk rate='85%' dan volume='-3dB'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresi dinamika mastering musik profesional (dibahas di Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menerapkan skala semitone dari 4.A dan terhubung langsung ke kontrol adaptor variansi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pengali rate ekstrem seperti 300% atau 40% secara naif pada model tanpa memverifikasi batas stabilitas vocoder, yang menghasilkan artefak metalik.</p>
  </details>
  <details>
  <summary><h3>D. Model prediksi prosodi statistik dan transfer gaya (style tokens)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani kontrol manual SSML dengan prediksi prosodi otomatis dari teks dan audio referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep reference encoder, Global Style Tokens (GST), dan batas generalisasi saat mentransfer gaya bicara dari pembicara berbeda (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Arsitektur encoder gaya referensi, penyandian prosodi tingkat kalimat vs tingkat fonem, serta perbedaan gaya (style) dari identitas pembicara (timbre).</p>
  <h4>Definisi &amp; notasi</h4><p>Style embedding adalah vektor berdimensi rendah (misalnya 128 atau 256) yang merangkum karakteristik prosodi (intonasi, tempo, ekspresi) di luar teks dan identitas pembicara utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat inferensi bersyarat, model akustik menerima gabungan embedding teks h_t, embedding pembicara e_spk, dan embedding gaya e_style: h_gab = h_t + W_s e_spk + W_g e_style. Bobot perhatian atas basis token gaya memungkinkan pencampuran dua gaya secara terinterpolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah audio referensi berdurasi 3 detik bergaya pembacaan berita dipakai untuk mengekstrak e_style, sistem dapat menyintesis teks baru dengan ritme serupa. Namun bila e_style membawa ciri spektral pembicara lain, dapat terjadi kebocoran identitas (speaker leakage). Latihan: rancang eksperimen ablasi untuk memisahkan leakage timbre dari prosodi.</p>
  <h4>Batas Cakupan</h4><p>Cloning suara zero-shot berbasis kodek audio neural dibahas terpisah secara penuh pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju kontrol variansi FastSpeech 2 (Bab 10), VITS (Bab 15), dan zero-shot prompting (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Melatih style encoder tanpa regulasi bottleneck atau penalti KL sehingga encoder menyalin seluruh konten kata dari audio referensi, bukan hanya prosodinya.</p>
  </details>
  <details>
  <summary><h3>E. Desain markup prosodi untuk audiobook, asisten suara, dan aksesibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pedoman praktis penggunaan SSML dan prosodi sesuai karakteristik kanal aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kebutuhan laju bicara, panjang jeda, dan variasi intonasi antara narasi audiobook, dialog asisten suara, dan pembaca layar aksesibilitas (W3C, 2010; Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Profil prosodi untuk mendengarkan jangka panjang vs respons singkat vs pemindaian cepat pengguna tunanetra.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaca layar (screen reader) memprioritaskan kejelasan artikulasi pada kecepatan tinggi (1,5x sampai 2,5x rate normal) dengan jeda minimal. Audiobook membutuhkan tempo moderat (130-150 kata/menit), variasi F0 ekspresif, dan jeda antar-paragraf 600-1.000 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi durasi audiobook: T_menit = jumlah_kata / WPM. Naskah 90.000 kata pada 140 kata/menit menghasilkan durasi bersih sekitar 642,9 menit (~10 jam 43 menit) sebelum penambahan jeda bab.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan jeda 800 ms pada 1.500 batas paragraf menambah total durasi sebesar 1.500 x 0,8 = 1.200 detik = 20 menit. Latihan: rancang profil JSON prosodi (rate, jeda koma, jeda titik, jeda paragraf) untuk tiga jenis produk suara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar teknis publikasi file EPUB/DAISY di luar parameter audio TTS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori prosodi Bab 4 ke studi kasus aplikasi nyata pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tempo dan intonasi berita yang sama persis untuk pembaca layar dan cerita anak sehingga pengalaman dengar terasa melelahkan atau tidak sesuai konteks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sintesis Klasik: Forman, Konkatenatif, Unit Selection, dan HMM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fondasi historis dan teknis sintesis wicara sebelum era neural penuh agar pembaca memahami asal-usul vocoder, masalah diskontinuitas sambungan, dan kelebihan kejelasan/kecepatan metode klasik.</p>
  <details>
  <summary><h3>A. Sintesis forman berbasis model sumber-filter vokal</h3></summary>
  <p><strong>Catatan:</strong> Membedah pendekatan sintesis analitis yang memodelkan pita suara sebagai sumber eksitasi dan rongga vokal sebagai filter resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan model sumber-filter (source-filter) untuk bunyi bersuara dan tak bersuara serta memetakan frekuensi forman F1-F3 ke kualitas vokal (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Sumber impuls periodik (voiced) vs derau putih (unvoiced), resonator kaskade/paralel formant filter, serta efisiensi komputasi sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model sumber-filter menyatakan spektrum wicara S(z) = E(z) x H(z), dengan E(z) adalah sumber eksitasi glotal dan H(z) adalah fungsi alih traktus vokal yang dicirikan oleh puncak resonansi forman F1, F2, F3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resonator orde-dua digital memiliki kutub kompleks berkonjugasi p = r e^(+-j 2 pi F_k / f_s) dengan radius r = exp(-pi B_k / f_s), di mana F_k adalah frekuensi forman dan B_k adalah lebar pita (bandwidth) dalam Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk vokal /i/ pada f_s = 16.000 Hz, bila F1 = 300 Hz dengan lebar pita B1 = 60 Hz, maka radius kutub r = exp(-pi x 60 / 16.000) = 0,9883 dan sudut kutub theta = 2 pi x 300 / 16.000 = 0,1178 rad. Latihan: hitung r dan theta untuk forman F2 = 2.200 Hz dan B2 = 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika fluida 3D pita suara biologis.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi fisis bagi vocoder parametrik WORLD pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan sintesis forman terdengar alami seperti rekaman manusia, padahal kekuatannya adalah ukuran biner kecil (&lt; 1 MB) dan keterbacaan sangat baik pada kecepatan baca tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Sintesis konkatenatif berbasis difon dan modifikasi PSOLA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyambungan segmen transisi antar-fonem (difon) dan manipulasi nada/durasi memakai PSOLA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan penggunaan difon dibandingkan fonem terisolasi serta cara kerja TD-PSOLA untuk mengubah F0 dan durasi tanpa mengubah formant (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Keunggulan batas stabil di tengah fonem, penandaan epoch glotal (pitch marks), jendela Hanning tumpang-tindih, serta batas rasio modifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Difon adalah segmen audio yang membentang dari titik stabil tengah satu fonem ke titik stabil tengah fonem berikutnya, sehingga mempertahankan transisi koartikulasi antar-bunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada TD-PSOLA, setiap segmen sinyal dipotong dengan jendela simetris berpusat pada pitch mark sepanjang 2 x T0 (dua periode nada). Mengubah jarak peletakan jendela mengubah F0; mengulang atau membuang jendela mengubah durasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jumlah fonem inti suatu bahasa adalah 35, maka jumlah maksimum pasangan difon teoretis adalah 35 x 35 = 1.225 unit (dengan sebagian kombinasi tidak muncul secara fonotaktis). Latihan: hitung faktor perubahan jarak jendela bila F0 harus dinaikkan dari 120 Hz ke 150 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma deteksi pitch mark tingkat rendah secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan terhadap unit selection (5.C) dan keterbatasan manipulasi nada klasik dibanding neural vocoder.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan atau menurunkan F0 menggunakan TD-PSOLA terlalu ekstrem (lebih dari 1,5x) sehingga muncul artefak dengung periodik (buzzy artifact).</p>
  </details>
  <details>
  <summary><h3>C. Unit selection synthesis: biaya target dan biaya sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme pemilihan potongan terbaik dari korpus audio besar melalui pemrograman dinamis Viterbi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan fungsi biaya total pada unit selection TTS (target cost dan concatenation cost) serta mengidentifikasi penyebab lonjakan timbre (Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Struktur korpus puluhan jam, fitur target (fonem, konteks, F0, durasi), biaya sambungan MFCC/spektral/energi, serta pencarian jalur minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Target cost C^t(t_i, u_i) mengukur ketidakcocokan antara spesifikasi target dari teks dan kandidat rekaman u_i. Concatenation cost C^c(u_(i-1), u_i) mengukur diskontinuitas akustik saat dua potongan disambungkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total biaya jalur unit U = (u_1, ..., u_n) adalah C(T, U) = sum_(i=1)^n w^t C^t(t_i, u_i) + sum_(i=2)^n w^c C^c(u_(i-1), u_i). Pencarian jalur minimum U* diselesaikan dengan algoritma Viterbi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila dua kandidat tersedia dengan biaya target masing-masing 0,2 dan 0,5, namun kandidat pertama memiliki biaya sambungan 0,8 dan kandidat kedua 0,1 (bobot w^t = w^c = 1), jalur total terbaik memilih kandidat kedua (0,6 &lt; 1,0). Latihan: selesaikan jalur Viterbi 3 langkah untuk 2 kandidat per langkah.</p>
  <h4>Batas Cakupan</h4><p>Algoritma Viterbi umum telah dikenal di ilmu komputer dan juga dipakai pada ASR klasik di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa sistem konkatenatif berukuran gigabita sulit dikompresi, memotivasi lahirnya HMM-TTS (5.D) dan neural TTS (Bab 8-10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kualitas unit selection selalu tinggi untuk seluruh kalimat; nyatanya kalimat di luar domain korpus langsung menimbulkan patahan intonasi yang tajam.</p>
  </details>
  <details>
  <summary><h3>D. Statistical Parametric Speech Synthesis (SPSS) berbasis HMM</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemodelan distribusi parameter akustik secara kompak menggunakan Hidden Markov Model dan pohon keputusan konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alur pelatihan dan sintesis HMM-TTS serta penyebab suara teredam (muffled/buzzy) akibat perataan variansi dan vocoder parametrik (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Vektor fitur akustik (MCC/LSP, log-F0, aperiodisitas) ditambah delta dan delta-delta, MLPG (Maximum Likelihood Parameter Generation), dan pohon klasterisasi konteks.</p>
  <h4>Definisi &amp; notasi</h4><p>SPSS memodelkan parameter akustik dengan Gaussian atau GMM di setiap state HMM yang diikat oleh pohon keputusan (context-dependent decision trees), lalu membangkitkan lintasan parameter halus memakai algoritma MLPG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Objektif MLPG memaksimalkan P(O | W) dengan O = W c, di mana c adalah vektor parameter statis dan W adalah matriks transformasi fitur dinamis (delta dan delta-delta) sehingga lintasan spektrum tetap mulus melintasi batas state.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu keunggulan historis HMM-TTS adalah ukuran model sangat kecil (sering hanya beberapa megabita dibandingkan korpus unit selection ratusan megabita hingga gigabita) dan kemudahan adaptasi pembicara (MLLR). Latihan: bandingkan jumlah parameter yang harus disimpan pada unit selection vs HMM-TTS.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus kovarians blok penuh MLPG disederhanakan pada tingkat konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendahulu langsung dari neural acoustic model (Bab 8-10) yang menggantikan pohon keputusan HMM dengan jaringan dalam.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan HMM semata untuk suara dengung tanpa memisahkan distorsi yang timbul akibat batasan fase datar pada vocoder parametrik konvensional.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi transisi dari sintesis klasik ke era pembelajaran mendalam</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelemahan struktural sistem klasik yang diselesaikan oleh arsitektur neural seperti WaveNet dan Tacotron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan masalah spesifik tiap paradigma klasik ke solusi neural modern yang menggantikannya (van den Oord dkk., 2016; Wang dkk., 2017).</p>
  <h4>Poin bahasan</h4><p>Perbandingan ukuran artefak, ketergantungan pada rekayasa fitur ahli, kontinuitas sambungan, dan kualitas MOS antar-paradigma.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada evaluasi Tacotron 2 (Shen dkk., 2018), sistem konkatenatif produksi Google mencapai MOS 4,166 +- 0,091, sistem parametrik statistik lebih rendah, sedangkan Tacotron 2 mencapai 4,526 +- 0,066.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks keputusan pemilihan teknologi 4 kriteria: ukuran model (MB), latensi CPU/GPU (RTF), kualitas MOS target, dan ketersediaan data rekaman (jam). Jika ukuran biner wajib &lt; 5 MB di mikrokontroler, sintesis forman/parametrik kecil masih unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus nyata: sebuah alat bantu dengar teks tertanam offline dengan RAM 16 MB tidak dapat memuat model neural besar berbasis GPU, sehingga engine parametrik ringan tetap relevan. Latihan: tentukan arsitektur paling tepat untuk 3 skenario perangkat keras.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat keras mikrokontroler secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup tinjauan klasik dan mengantarkan pembaca ke representasi spektrogram serta vocoder modern pada Bab 6-7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi bahwa model neural terbaik di server GPU selalu optimal untuk semua skenario tanpa mempertimbangkan anggaran memori, daya, dan latensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Rekonstruksi Fase Griffin-Lim dan Spektrogram Mel untuk TTS</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada representasi perantara paling umum pada TTS dua tahap, yakni spektrogram mel logaritmik, serta algoritma klasik Griffin-Lim untuk mengembalikan gelombang suara tanpa jaringan saraf.</p>
  <details>
  <summary><h3>A. Parameter spektrogram mel untuk sintesis: f_s, N_FFT, hop, dan filterbank</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan parameter ekstraksi mel-spektrogram agar dapat dibalik secara akurat oleh vocoder neural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih dan memverifikasi keselarasan parameter STFT dan filterbank mel pada konfigurasi TTS standar (Shen dkk., 2018; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Membahas trade-off resolusi waktu-frekuensi (window length), jumlah kanal mel (80 vs 100 vs 128), kompresi logaritmik, dan batas frekuensi f_min/f_max.</p>
  <h4>Definisi &amp; notasi</h4><p>Mel-spektrogram M = log(max(eps, W_mel |STFT(x)|)) memampatkan sumbu frekuensi linear menjadi sumbu perseptual mel dan sumbu amplitudo menjadi skala logaritmik dinamis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal real dengan N_FFT = 1.024, jumlah bin frekuensi positif adalah N_FFT / 2 + 1 = 513 bin. Matriks filterbank mel W_mel berukuran C x 513 (misalnya 80 x 513) memetakan 513 bin STFT menjadi 80 kanal mel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konfigurasi populer HiFi-GAN (Kong dkk., 2020): f_s = 22.050 Hz, N_FFT = 1.024, window = 1.024 (46,4 ms), hop = 256 (11,6 ms), C = 80, f_min = 0 Hz, f_max = 8.000 Hz. Latihan: hitung resolusi frekuensi delta_f = f_s / N_FFT untuk konfigurasi tersebut (21,53 Hz/bin).</p>
  <h4>Batas Cakupan</h4><p>Teori dasar FFT dan sifat jendela Hann/Hamming tidak diturunkan ulang karena berada di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjadi spesifikasi wajib untuk semua model akustik (Bab 8-10) dan vocoder neural (Bab 11-14).</p>
  <h4>Kesalahan umum</h4><p>Menghitung STFT dengan center=False saat melatih model akustik dan center=True saat melatih vocoder, menyebabkan pergeseran fase/durasi beberapa bingkai.</p>
  </details>
  <details>
  <summary><h3>B. Hilangnya informasi fase dan dampak inversi naif pada TTS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa spektrogram magnitudo saja tidak cukup untuk mengembalikan sinyal waktu secara sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan antara magnitudo |X|, fase sudut arg(X), dan artefak suara logam/bergema saat fase diabaikan atau diacak (Griffin &amp; Lim, 1984).</p>
  <h4>Poin bahasan</h4><p>Pembahasan meliputi spektrogram kompleks, fase acak, konsistensi STFT (STFT consistency), dan sebab vocoder neural diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>STFT menghasilkan bilangan kompleks X(m, k) = |X(m, k)| exp(j phi(m, k)). Mel-spektrogram membuang fase phi(m, k) sekaligus menyatukan beberapa bin frekuensi berdekatan melalui filterbank segitiga sehingga inversi bersifat ill-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi spektral dapat diinversi secara aproksimatif menggunakan pseudoinverse W_mel^+ M_lin, namun nilai fase tetap tidak diketahui. Pengisian fase dengan angka nol atau acak menghasilkan derau kasar dan efek robotik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam perbandingan objektif pada Tacotron 2 (Shen dkk., 2018), penggunaan spektrogram linear dengan Griffin-Lim hanya mencapai MOS 3,944 +- 0,091, jauh di bawah spektrogram mel dengan WaveNet yang mencapai 4,526 +- 0,066. Latihan: jelaskan secara intuitif mengapa kehilangan informasi fase lebih merusak konsonan letup (plosive) dibanding vokal panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi fasa Hilbert atau phase vocoder musik di luar konteks TTS (lihat Buku 29-30).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan langsung pengembangan algoritma iteratif Griffin-Lim (6.C) dan vocoder neural (Bab 11-14).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa mel-spektrogram yang tampak sangat tajam secara visual pasti menghasilkan audio jernih tanpa memerlukan estimasi fase yang baik.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma iteratif Griffin-Lim (GL) dan percepatan Fast Griffin-Lim</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah proyeksi bolak-balik antara domain waktu dan frekuensi untuk mengestimasi fase yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis pseudokode Griffin-Lim standar dan varian momentum Fast Griffin-Lim serta menganalisis kurva konvergensinya (Griffin &amp; Lim, 1984).</p>
  <h4>Poin bahasan</h4><p>Langkah inisialisasi fase, proyeksi magnitudo paksa, iSTFT, STFT ulang, dan pengurangan galat kuadrat terkecil LSEE-MSTFTM.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma Griffin-Lim mencari sinyal waktu x yang STFT-nya paling dekat dalam arti kuadrat terkecil terhadap magnitudo target |Y| (Griffin &amp; Lim, 1984).</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi ke-i: S_i = |Y| exp(j arg(STFT(x_i))); lalu x_(i+1) = iSTFT(S_i). Error konsistensi spektral diukur dengan spectral convergence: SC = || |STFT(x_i)| - |Y| ||_F / || |Y| ||_F.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan N_FFT = 1.024 dan hop = 256 (tumpang tindih 75%), menjalankan 60 iterasi GL memerlukan 60 pasangan STFT/iSTFT. Jika satu iterasi butuh 0,8 ms di CPU untuk audio 5 detik, total waktu rekonstruksi sekitar 48 ms. Latihan: implementasikan skrip evaluasi spectral convergence dari iterasi 1, 10, 30, dan 60.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi fase berbasis difusi atau neural phase estimator secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi baseline cepat untuk debugging model akustik (Bab 8-9) sebelum melatih vocoder neural.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah iterasi GL terlalu kecil (misalnya 3-5 iterasi) untuk menilai kualitas model akustik sehingga kesalahan fase dikira kesalahan model akustik.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi dinamis, log-range clipping, dan skala desibel pada mel</h3></summary>
  <p><strong>Catatan:</strong> Menangani kestabilan numerik saat mengonversi magnitudo STFT ke rentang pelatihan jaringan saraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang transformasi logaritmik/dB dan denormalisasi yang reversibel tanpa clipping berlebih pada sinyal hening maupun keras (Shen dkk., 2018; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Penggunaan log alami ln(clamp(x, min=1e-5)) vs 20 log10, nilai floor (-100 dB atau 1e-5), dan penskalaan simetris [-4, 4] atau [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Floor clipping mencegah nilai log(0) = -inf saat terdapat bingkai hening total. Pada HiFi-GAN, spektrogram mel memakai log alami dengan clamp minimum 1e-5 (Kong dkk., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus standar berbasis desibel: M_dB = 20 x log10(max(eps, M_lin)) - ref_dB. Normalisasi simetris ke [-s, s]: M_norm = clip(2 s (M_dB - min_dB) / (-min_dB) - s, -s, s).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk eps = 1e-5, nilai ln(1e-5) = -11,513, sedangkan 20 log10(1e-5) = -100 dB. Jika model akustik dilatih memakai skala ln namun vocoder mengharapkan skala 20 log10, amplitudo keluaran akan rusak total. Latihan: konversikan vektor uji [0, 0,001, 0,1, 1,0] ke kedua skala dan periksa selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Standar loudness siaran LUFS tidak dibahas mendalam di sini (lihat Buku 30).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan stabilitas pelatihan Tacotron 2 (Bab 9), FastSpeech 2 (Bab 10), dan HiFi-GAN (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melupakan tahap denormalisasi saat menghubungkan keluaran model akustik ke vocoder sehingga sinyal hasil sintesis terdengar berderau putih.</p>
  </details>
  <details>
  <summary><h3>E. Strategi debugging model akustik memakai mel asli (copy-synthesis)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur isolasi galat antara model akustik dan vocoder dengan metode copy-synthesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji copy-synthesis (GT Audio -&gt; Mel -&gt; Vocoder -&gt; Audio) untuk memvalidasi batas atas kualitas vocoder sebelum integrasi TTS penuh (Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Pengukuran celah kualitas antara GT Audio, GT Mel + Vocoder, dan Pred Mel + Vocoder, serta pemeriksaan kebocoran informasi antar-bingkai.</p>
  <h4>Definisi &amp; notasi</h4><p>Copy-synthesis (sering ditulis GT Mel + Vocoder) adalah proses mengekstrak spektrogram mel asli dari rekaman bersih lalu langsung mengembalikannya ke gelombang memakai vocoder tanpa melalui model akustik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis galat dua tahap: Delta_voc = MOS(GT) - MOS(GT Mel + Vocoder) mengukur degradasi murni vocoder; Delta_ac = MOS(GT Mel + Vocoder) - MOS(Pred Mel + Vocoder) mengukur degradasi model akustik dan mismatch mel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika MOS(GT) = 4,60, MOS(GT Mel + Vocoder) = 4,48, dan MOS(Pred Mel + Vocoder) = 3,60, maka masalah utama berada pada model akustik (selisih 0,88), bukan pada vocoder (selisih 0,12). Latihan: buat diagram alir diagnosis 4 langkah ketika audio TTS terdengar pecah atau cadel.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi perseptual formal skala besar sesuai ITU-T P.800 dibahas khusus pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik wajib saat mengembangkan Bab 8 sampai Bab 14 dan pengujian produksi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti arsitektur vocoder ke model lebih besar ketika sebenarnya bug berasal dari misalignment atau prediksi mel kabur pada model akustik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Vocoder Parametrik Real-Time: WORLD, STRAIGHT, dan Source-Filter</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas vocoder berbasis pemrosesan sinyal klasik berkecepatan tinggi, khususnya WORLD, sebagai jembatan menuju vocoder neural dan alat bantu manipulasi nada/durasi.</p>
  <details>
  <summary><h3>A. Arsitektur vocoder WORLD: F0, selubung spektral, dan aperiodisitas</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga aliran parameter akustik independen yang membentuk vocoder WORLD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan peran algoritma DIO/Harvest (F0), CheapTrick (spectral envelope), dan D4C (aperiodicity) dalam analisis-sintesis WORLD (Morise dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Pemisahan komponen periodik (harmonic) dan aperiodik (noise), resolusi bingkai 5 ms, serta kecepatan real-time pada CPU standar.</p>
  <h4>Definisi &amp; notasi</h4><p>WORLD adalah sistem sintesis wicara berbasis vocoder yang dirancang agar kualitas suaranya tinggi sekaligus cukup cepat untuk aplikasi real-time, lebih dari sepuluh kali lebih cepat dari pendahulunya (Morise dkk., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada WORLD, gelombang diwakili tiga matriks parameter per bingkai waktu t: skalar f0(t) (Hz, bernilai 0 pada bingkai unvoiced), selubung spektral SP(t, k), dan pita aperiodisitas AP(t, k) dalam rentang [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan laju sampel 48.000 Hz, N_FFT = 2.048, dan frame period 5 ms (200 bingkai/detik), 1 detik audio direpresentasikan oleh 200 nilai F0 dan dua matriks berukuran 200 x 1.025 (setelah FFT simetris). Latihan: hitung perbandingan rasio kompresi memori jika AP diringkas per pita oktaf.</p>
  <h4>Batas Cakupan</h4><p>Detail pembuktian matematis estimator instantaneous frequency pada STRAIGHT asli tidak diturunkan ulang.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan model sumber-filter dari Bab 5.A dan menjadi pembanding kecepatan CPU terhadap vocoder neural pada Bab 11-14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai F0 = 0 pada konsonan unvoiced sebagai nada sangat rendah saat interpolasi linear, yang merusak kontur nada di sekitar batas huruf bersuara.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi F0 (DIO/Harvest) dan penanganan error octave jump</h3></summary>
  <p><strong>Catatan:</strong> Mengulas metode ekstraksi frekuensi fundamental dan gangguan klasik pelompatan oktaf (octave error).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi dan memperbaiki kesalahan penggandaan atau pembelahan F0 (half/double pitch) sebelum digunakan untuk pelatihan atau manipulasi TTS (Morise dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Prinsip penyaringan band-pass pada DIO, perataan StoneMask, konsistensi kontur voiced/unvoiced, dan filter median untuk menghaluskan outlier.</p>
  <h4>Definisi &amp; notasi</h4><p>Octave jump terjadi ketika estimator F0 mengunci harmonik ke-2 (2 x F0) atau sub-harmonik (0,5 x F0) alih-alih frekuensi dasar sebenarnya, misalnya akibat vokal creaky atau derau latar rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembersihan: (1) batasi rentang pencarian F0 sesuai pembicara (misalnya 70-260 Hz pria, 130-450 Hz wanita); (2) interpolasi log-F0 pada celah unvoiced bila dipakai sebagai fitur neural; (3) simpan masker biner V/UV secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah segmen vokal stabil di 140 Hz tiba-tiba melompat ke 280 Hz selama 10 ms lalu kembali ke 140 Hz, selisih log_2(280/140) = 1,0 oktaf (12 semitone) dalam dua bingkai adalah indikator kuat kesalahan ekstraksi. Latihan: tulis aturan deteksi lonjakan &gt; 6 semitone antar-bingkai bertetangga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimator F0 musik polifonik banyak instrumen (dibahas di Buku 30).</p>
  <h4>Keterkaitan</h4><p>Kualitas F0 yang bersih di sini menentukan akurasi predictor nada pada FastSpeech 2 (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Melatih prediktor nada TTS pada hasil ekstraksi F0 mentah tanpa membersihkan lonjakan oktaf sehingga hasil sintesis terdengar melengking tak wajar.</p>
  </details>
  <details>
  <summary><h3>C. Selubung spektral (CheapTrick) dan analisis aperiodisitas pita (D4C)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan resonansi traktus vokal dari struktur harmonik halus dan derau hembusan napas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan CheapTrick menerapkan penghalusan adaptif-nada dan fungsi aperiodisitas D4C dalam merekonstruksi konsonan desis (Morise dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Konsep pitch-adaptive smoothing, penghilangan riak harmonik pada spektrum, serta rasio energi derau terhadap sinyal periodik per pita frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>CheapTrick mengestimasi selubung spektral SP yang bebas dari efek jarak harmonik pitch (riak F0), sedangkan D4C mengestimasi band-aperiodicity AP yang menunjukkan seberapa banyak komponen acak pada tiap pita frekuensi (misalnya /s/ hampir seluruhnya aperiodik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bunyi berenergi harmonik penuh di frekuensi rendah (&lt; 1.500 Hz), nilai AP mendekati 0 (misalnya 0,01). Untuk konsonan frikatif /s/, /f/, atau desah napas, nilai AP mendekati 1,0 (misalnya 0,95).</p>
  <h4>Contoh &amp; latihan</h4><p>Memodifikasi nilai AP pita tinggi dari 0,95 menjadi 0,05 pada konsonan /s/ akan mengubah suara desis alami menjadi dengung logam. Latihan: buat peta prediksi nilai F0 dan AP kasar untuk urutan fonem /s/ - /a/ - /t/ - /u/.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus jendela pemrosesan D4C secara eksak dapat dirujuk pada makalah asli Morise dkk. (2016).</p>
  <h4>Keterkaitan</h4><p>Memberikan pemahaman fisis mengapa diskriminator multiskala/periode pada HiFi-GAN (Bab 14) krusial bagi bunyi periodik vs aperiodik.</p>
  <h4>Kesalahan umum</h4><p>Mencampur estimasi SP dari satu algoritma vocoder dengan AP dari algoritma lain yang tidak memakai skala energi selaras.</p>
  </details>
  <details>
  <summary><h3>D. Manipulasi nada, timbre (spectral warping), dan durasi dengan WORLD</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keterpisahan parameter WORLD untuk pengubahan karakteristik suara secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan penskalaan F0, frequency warping sumbu spektrum untuk mengubah kesan panjang traktus vokal, dan time-stretching (Morise dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Rumus pengali nada alpha_f0, faktor warp timbre beta, serta interpolasi linear bingkai untuk mengubah kecepatan bicara.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengalikan f0(t) dengan faktor alpha_f0 mengubah tinggi nada tanpa mengubah posisi formant. Menggeser sumbu frekuensi SP(t, k) dengan faktor beta mensimulasikan perubahan ukuran rongga vokal (misalnya efek suara lebih dewasa atau lebih kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus warping sederhana: SP_baru(t, f) = SP(t, f / beta). Jika beta &gt; 1, formant bergeser naik ke frekuensi lebih tinggi; jika beta &lt; 1, formant bergeser turun. Pastikan nilai f / beta yang melebihi Nyquist di-clamp ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan nada sebesar +3 semitone membutuhkan alpha_f0 = 2^(3/12) = 1,189. Jika dilakukan tanpa menggeser formant, pembicara tetap terdengar sama namun bernada lebih tinggi. Latihan: hitung faktor alpha_f0 untuk -4 semitone dan +7 semitone.</p>
  <h4>Batas Cakupan</h4><p>Teknik konversi suara (voice conversion) neural end-to-end tidak dibahas penuh di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kelebihan kontrol parametrik dibandingkan model neural yang lebih buram, sekaligus memotivasi vocoder hibrida neural-DSP.</p>
  <h4>Kesalahan umum</h4><p>Menggeser SP terlalu tinggi (beta &gt; 1,4) tanpa mengompensasi energi pita tinggi, menghasilkan suara sengau atau tipis seperti efek kartun berlebihan.</p>
  </details>
  <details>
  <summary><h3>E. Batas kualitas vocoder parametrik dan alasan beralih ke vocoder neural</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batasan fisis fase minimum dan asumsi stasioner lokal pada vocoder DSP klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis artefak khas vocoder parametrik (buzzy, muffled) dan merumuskan kondisi kapan proyek wajib naik kelas ke WaveGlow, MelGAN, atau HiFi-GAN (Morise dkk., 2016; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan asumsi fase minimum, ketidakmampuan menangkap mikro-dinamika glotal, dan perbandingan skor MOS terhadap neural vocoder.</p>
  <h4>Definisi &amp; notasi</h4><p>Vocoder parametrik merangkai ulang fase menggunakan asumsi fase minimum dan sinyal impuls + derau acak; rincian struktur fase alami suara manusia (misalnya dinamika transien konsonan letup) hilang sebagian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagai patokan evaluasi, jika aplikasi membutuhkan naturalitas mendekati manusia (MOS &gt;= 4,2) atau dubbing komersial, gunakan vocoder neural (HiFi-GAN). Jika aplikasi hanya butuh CPU tunggal sangat hemat daya untuk alat diagnostik atau pra-dengar cepat, WORLD tetap rasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian copy-synthesis dengan WORLD pada rekaman studio 24 kHz biasanya cepat (RTF &lt; 0,05 di 1 inti CPU), namun pendengar terlatih dapat membedakannya dari rekaman asli pada konsonan bersuara penuh. Latihan: susun daftar 4 kriteria keputusan migrasi dari WORLD ke HiFi-GAN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan seluruh keluarga vocoder DSP lama seperti LPC-10 atau CELP.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian fondasi klasik/parametrik (Bab 5-7) dan membuka era arsitektur neural (Bab 8-16).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran WORLD sebagai alat ekstraksi fitur F0 yang cepat untuk pelatihan model neural modern seperti FastSpeech 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Tacotron: Seq2Seq Berbasis Atensi untuk Sintesis Karakter-ke-Spektrogram</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur Tacotron pertama (Wang dkk., 2017) yang menggantikan pipeline berlapis tradisional dengan model seq2seq tunggal berbasis atensi dari karakter ke spektrogram.</p>
  <details>
  <summary><h3>A. Arsitektur encoder CBHG dan ekstraksi fitur karakter</h3></summary>
  <p><strong>Catatan:</strong> Memahami modul CBHG (Convolution Bank + Highway Network + Bidirectional GRU) dalam menangkap konteks ortografis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar aliran tensor modul CBHG pada encoder Tacotron dan menjelaskan fungsi bank konvolusi multiskala (Wang dkk., 2017).</p>
  <h4>Poin bahasan</h4><p>Lapisan pre-net bottleneck, bank filter konvolusi 1D lebar k=1..K, max pooling, highway network, dan Bi-GRU.</p>
  <h4>Definisi &amp; notasi</h4><p>CBHG dirancang untuk mengekstrak representasi lokal (seperti kombinasi huruf/suku kata dari filter 1D lebar 1 sampai 16) sekaligus konteks urutan jangka panjang melalui GRU dua arah (Wang dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur encoder: x_char -&gt; Embedding -&gt; Pre-net (Dense + ReLU + Dropout 0,5) -&gt; Conv1D Bank (K = 16) -&gt; MaxPool -&gt; Proyeksi Conv1D + Residual -&gt; 4 Highway Layers -&gt; Bi-GRU -&gt; h_enc.</p>
  <h4>Contoh &amp; latihan</h4><p>Bank konvolusi dengan lebar k = 1 sampai 16 bertindak seperti detektor n-gram karakter dari unigram hingga segmen 16 karakter sekaligus, memungkinkan model mengenali sufiks dan pola fonetik tanpa kamus G2P. Latihan: hitung jumlah kanal keluaran gabungan bank K = 16 bila tiap cabang menghasilkan 128 kanal (2.048 kanal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail matematis gerbang GRU umum karena diasumsikan telah dipelajari pada dasar deep learning.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan arsitektur sebelum penyederhanaan encoder konvolusional pada Tacotron 2 (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan dropout pada pre-net saat inferensi padahal pada arsitektur Tacotron klasik dropout tetap berperan penting dalam menjaga keragaman fitur decoder.</p>
  </details>
  <details>
  <summary><h3>B. Decoder autoregresif, reduction factor r, dan prediksi multi-bingkai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi memprediksi r bingkai spektrogram sekaligus per langkah decoder untuk mempercepat pelatihan dan menstabilkan atensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah langkah decoder berdasarkan reduction factor r dan menjelaskan pengaruh r terhadap kecepatan inferensi serta kualitas artikulasi (Wang dkk., 2017).</p>
  <h4>Poin bahasan</h4><p>Konsep r = 2 hingga r = 5, reduksi panjang urutan T_f / r, fungsi loss L1/L2, serta mekanisme umpan balik hanya bingkai terakhir dari r bingkai.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduction factor r adalah jumlah bingkai spektrogram non-overlapping yang dihasilkan decoder pada setiap langkah waktu t. Wang dkk. (2017) menunjukkan r memperpendek panjang sekuens perhatian secara drastis dan membantu konvergensi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah kalimat berdurasi 5 detik menghasilkan T_f = 400 bingkai mel, maka dengan r = 5 decoder hanya perlu melakukan 400 / 5 = 80 langkah autoregresif (5 kali lebih sedikit langkah dibandingkan r = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tahap umpan balik langkah berikutnya, decoder hanya menerima bingkai terakhir dari r bingkai yang baru diprediksi (bingkai ke-r) sebagai masukan pre-net. Latihan: hitung pengurangan jumlah langkah attention untuk ujaran 1.000 bingkai pada r = 1, r = 2, dan r = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur stop token canggih karena baru dipopulerkan secara standar pada Tacotron 2 (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep autoregresif Bab 1.D dan mendahului pembahasan arsitektur Tacotron 2 (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan r terlalu besar (misalnya r = 10) untuk kualitas produksi akhir sehingga transisi halus antar-fonem menjadi patah-patah.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme atensi Bahdanau dan syarat keselarasan monotonik</h3></summary>
  <p><strong>Catatan:</strong> Mengurai cara model belajar menyelaraskan urutan karakter yang pendek dengan urutan bingkai audio yang jauh lebih panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung bobot atensi aditif, memvisualisasikan matriks alignment, dan mendiagnosis pola diagonal vs kolaps atensi (Wang dkk., 2017).</p>
  <h4>Poin bahasan</h4><p>Perhitungan energi skor atensi, softmax sepanjang sumbu encoder, vektor konteks, dan gejala alignment rusak (repetisi, lompat, bising).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks atensi A berukuran T_dec x T_enc menampilkan probabilitas karakter encoder mana yang sedang diucapkan pada tiap langkah decoder. Alignment yang sehat membentuk garis diagonal tajam, kontinu, dan monotonik dari pojok kiri atas ke kanan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atensi aditif (Bahdanau): e_(t,i) = v^T tanh(W_s s_(t-1) + W_h h_i); bobot alpha_(t,i) = softmax_i(e_(t,i)); vektor konteks c_t = sum_i alpha_(t,i) h_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kalimat 'selamat pagi' (12 karakter) berdurasi 1,2 detik (100 bingkai mel dengan r=2 -&gt; 50 langkah decoder), garis diagonal sempurna memiliki kemiringan rata-rata sekitar 50 / 12 = 4,17 langkah decoder per karakter. Latihan: identifikasi gejala visual ketika model mengalami pengulangan satu kata atau memotong akhir kalimat.</p>
  <h4>Batas Cakupan</h4><p>Location-sensitive attention sebagai perbaikan dibahas rinci pada Bab 9.B.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti pemahaman mengapa model autoregresif rentan terhadap error alignment dibandingkan durasi eksplisit di FastSpeech 2 (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pelatihan terlalu dini saat matriks atensi masih tampak kabur merata, padahal pada Tacotron diagonal tajam baru muncul setelah puluhan ribu langkah.</p>
  </details>
  <details>
  <summary><h3>D. Post-processing CBHG: dari mel-spektrogram ke spektrogram linear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modul pasca-pemrosesan bidirectional yang melihat seluruh urutan spektrogram untuk memperhalus prediksi dan mengonversinya ke skala linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perbedaan peran decoder (kausal) vs post-net CBHG (non-kausal dua arah) serta alasan Tacotron asli memprediksi spektrogram linear (Wang dkk., 2017).</p>
  <h4>Poin bahasan</h4><p>Refinement error antar-bingkai, fungsi loss ganda L = L_mel + L_linear, dan keterkaitan langsung dengan Griffin-Lim.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-net CBHG menerima seluruh matriks mel-spektrogram keluaran decoder secara utuh, memanfaatkan konteks masa lalu dan masa depan untuk memperbaiki detail harmonik lalu memproyeksikannya ke spektrogram magnitudo linear agar siap dibalik oleh Griffin-Lim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi loss gabungan: L_total = mean(|M_hat - M_gt|) + mean(|S_hat - S_gt|), biasanya dengan bobot prioritas frekuensi rendah pada domain linear (misalnya bobot lebih besar untuk frekuensi &lt; 3.000 Hz tempat vokal dan formant berada).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena Griffin-Lim (Bab 6.C) bekerja pada STFT linear penuh (misalnya 1.025 bin pada N_FFT = 2.048), Tacotron asli membutuhkan cabang linear ini. Latihan: jelaskan mengapa Tacotron 2 dapat menghapus konversi ke linear saat digabungkan dengan WaveNet.</p>
  <h4>Batas Cakupan</h4><p>Rekonstruksi fase iteratif tidak diulang karena telah diuraikan di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 (Griffin-Lim) dengan penyederhanaan post-net residual pada Tacotron 2 (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan keluaran mel decoder langsung ke pseudoinverse Griffin-Lim tanpa post-net sehingga detail harmonik atas terdengar teredam.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi MOS Tacotron dan keterbatasan praktis generasi pertama</h3></summary>
  <p><strong>Catatan:</strong> Menilai pencapaian MOS 3,82 Tacotron (Wang dkk., 2017) serta mengidentifikasi tiga kelemahan utama yang mendorong Tacotron 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum capaian dan keterbatasan Tacotron asli pada aspek kualitas audio, stabilitas kalimat panjang, dan efisiensi latensi.</p>
  <h4>Poin bahasan</h4><p>Kualitas fase Griffin-Lim, ukuran model CBHG kompleks, sensitivitas atensi pada kalimat di luar distribusi, dan ketiadaan stop token adaptif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tacotron berhasil membuktikan bahwa sistem TTS dapat dilatih dari nol (end-to-end dari pasangan teks-audio) dan meraih MOS 3,82 pada bahasa Inggris AS, melampaui baseline parametrik statistik (Wang dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kualitas menunjukkan celah sebesar ~0,70 MOS terhadap kualitas rekaman asli akibat keterbatasan Griffin-Lim dan ketidakstabilan atensi aditif murni pada ujaran panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika diberi kalimat 300 karakter yang jauh melampaui panjang rata-rata dataset pelatihan (~100 karakter), Tacotron rentan mengulang frasa atau menghasilkan dengung panjang. Latihan: petakan masing-masing dari 3 kelemahan Tacotron ke perbaikan konkret di Tacotron 2.</p>
  <h4>Batas Cakupan</h4><p>Detail pengujian statistik MOS formal ITU-T P.800 dibahas khusus pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan langsung mengantarkan perbaikan arsitektural Tacotron 2 pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan pelatihan TTS hanya dari penurunan nilai loss L1 tanpa memantau plot alignment atensi dan mendengarkan sampel audio pada kalimat panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tacotron 2: Prediksi Mel-Spektrogram dan Pengondisian WaveNet</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur klasik berpengaruh Tacotron 2 (Shen dkk., 2018) yang menyederhanakan encoder-decoder, menambahkan location-sensitive attention, stop token, serta mengganti Griffin-Lim dengan WaveNet terkondisi.</p>
  <details>
  <summary><h3>A. Penyederhanaan encoder konvolusional dan pre-net decoder</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan encoder 3-lapis konvolusi + Bi-LSTM Tacotron 2 terhadap CBHG Tacotron pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merinci struktur lapisan encoder Tacotron 2 beserta jumlah filter, ukuran kernel, dan peran Bi-LSTM dalam membangun embedding karakter/fonem (Shen dkk., 2018).</p>
  <h4>Poin bahasan</h4><p>Embedding 512 dimensi, 3 lapis Conv1D (512 filter, kernel 5x1, batch norm, ReLU), 1 lapis Bi-LSTM (512 unit total), dan pre-net decoder 2 lapis (256 unit, dropout 0,5).</p>
  <h4>Definisi &amp; notasi</h4><p>Tacotron 2 memangkas kompleksitas CBHG dan highway network menjadi tumpukan konvolusi 1D seragam diikuti Bi-LSTM, sekaligus menyatukan antarmuka akustik ke 80-kanal mel-spektrogram (Shen dkk., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika input terdiri dari L karakter dengan embedding 512 dimensi, keluaran encoder adalah tensor H berukuran L x 512. Pre-net decoder memproyeksikan mel sebelumnya (80 dimensi) melalui dua lapis fully-connected 256 unit dengan dropout 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Mempertahankan dropout 0,5 pada pre-net saat inferensi bertindak sebagai information bottleneck penting; jika dimatikan, decoder dapat menyalin bingkai mel sebelumnya dan mengabaikan informasi atensi dari teks. Latihan: hitung total parameter untuk lapisan embedding 148 simbol x 512 dimensi (75.776 parameter).</p>
  <h4>Batas Cakupan</h4><p>Penggabungan arsitektur ini dengan vocoder WaveNet dibahas di subbab 9.D dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Merupakan penyempurnaan langsung dari encoder Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mematikan dropout pada pre-net secara global via model.eval() sehingga keluaran inferensi kehilangan variasi dan atensi mudah meleset.</p>
  </details>
  <details>
  <summary><h3>B. Location-Sensitive Attention untuk mencegah pengulangan dan lompatan kata</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara menambahkan riwayat bobot atensi kumulatif ke dalam perhitungan skor perhatian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan location-sensitive attention dan menjelaskan mengapa fitur kumulatif mencegah model kembali membaca kata yang sama (Shen dkk., 2018).</p>
  <h4>Poin bahasan</h4><p>Penggunaan bobot atensi langkah sebelumnya alpha_(t-1) dan jumlah kumulatif sum_(j&lt;t) alpha_j, konvolusi 1D atas fitur lokasi, serta penjaminan progres monotonik.</p>
  <h4>Definisi &amp; notasi</h4><p>Location-sensitive attention memperluas atensi aditif dengan fitur lokasi f_t yang dihitung dengan menerapkan konvolusi 1D pada dua kanal: bobot langkah terakhir dan bobot kumulatif semua langkah terdahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus skor: e_(t,i) = v_a^T tanh(W s_t + V h_i + U f_(t,i) + b), dengan f_t = F * [alpha_(t-1); sum_(j=1)^(t-1) alpha_j].</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila model sudah memberikan bobot kumulatif 1,0 pada karakter ke-1 sampai ke-10, filter lokasi mendorong puncak atensi berikutnya bergeser maju ke karakter ke-11 alih-alih kembali mengulang karakter ke-5. Latihan: gambarkan vektor bobot kumulatif pada langkah ke-10 dari ujaran 20 karakter.</p>
  <h4>Batas Cakupan</h4><p>Varian atensi lain seperti GMM attention atau stepwise monotonic attention hanya disinggung sebagai pengembangan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengatasi langsung masalah stabilitas atensi yang ditemukan pada Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menginisialisasi bias konvolusi lokasi tanpa memperhatikan panjang urutan sehingga model melambat atau terhenti di awal kalimat pendek.</p>
  </details>
  <details>
  <summary><h3>C. Stop token sigmoid, fungsi loss ganda, dan post-net residual</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme penghentian otomatis kalimat dan peningkatan akurasi bingkai mel melalui jaringan residual 5 lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan fungsi loss total Tacotron 2 (MSE mel sebelum &amp; sesudah post-net + BCE stop token) dan memilih ambang penghentian inferensi yang tepat (Shen dkk., 2018).</p>
  <h4>Poin bahasan</h4><p>Prediksi skalar probabilitas berhenti via proyeksi linear + sigmoid, 5 lapis Conv1D residual post-net (512 filter, kernel 5x1, tanh kecuali lapis terakhir), dan bobot loss ketidakseimbangan stop token.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-net residual memprediksi koreksi delta_M yang ditambahkan pada prediksi awal M_pre: M_post = M_pre + PostNet(M_pre). Stop token memprediksi probabilitas p_stop in [0, 1] apakah bingkai saat ini adalah akhir ujaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_total = MSE(M_pre, M_gt) + MSE(M_post, M_gt) + BCE(p_stop, y_stop). Pada data latih, dari 400 bingkai hanya 1 bingkai terakhir bernilai y_stop = 1; maka BCE sering diberi bobot positif (pos_weight) atau target masking agar berhenti tepat waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat inferensi, pembangkitan dihentikan ketika p_stop &gt; 0,5 (atau batas keamanan max_decoder_steps = 1.000 tercapai). Latihan: hitung rasio ketidakseimbangan kelas stop token pada ujaran 6 detik (f_s = 22.050, hop = 256 -&gt; sekitar 516 bingkai, hanya 1 bingkai positif).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode deteksi akhir ujaran (VAD) pada audio masuk (lihat Buku 31).</p>
  <h4>Keterkaitan</h4><p>Memastikan keluaran M_post bersih untuk diumpankan ke WaveNet (Bab 11) atau HiFi-GAN (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghitung MSE pada area padding nol tanpa masker panjang sekuens, yang membuat model terdorong memprediksi nilai nol terlalu cepat dan memotong kalimat.</p>
  </details>
  <details>
  <summary><h3>D. Pengondisian WaveNet pada mel-spektrogram dan perbandingan MOS</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis alasan menggabungkan prediksi mel Tacotron 2 dengan vocoder WaveNet jauh melampaui kualitas Griffin-Lim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan hasil eksperimen MOS Tacotron 2 (Mel+WaveNet vs Linear+WaveNet vs Linear+GL) dan menjelaskan efisiensi ukuran WaveNet yang terkondisi mel (Shen dkk., 2018).</p>
  <h4>Poin bahasan</h4><p>Upsampling mel ke resolusi sampel audio, pemangkasan ukuran model WaveNet dibanding fitur linguistik penuh, serta perbandingan statistik t-distribution CI 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>Shen dkk. (2018) menemukan bahwa mengondisikan WaveNet pada mel-spektrogram yang ringkas memungkinkan penyederhanaan jaringan WaveNet tanpa menurunkan kualitas suara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel hasil resmi Shen dkk. (2018): Ground truth 4,582 +- 0,053; Tacotron 2 (Mel + WaveNet) 4,526 +- 0,066; Tacotron 2 (Linear + WaveNet) 4,510 +- 0,054; Tacotron 2 (Linear + Griffin-Lim) 3,944 +- 0,091.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih MOS antara WaveNet dan Griffin-Lim pada keluaran model akustik identik mencapai +0,582 poin (4,526 - 3,944), membuktikan vocoder neural menjadi faktor penentu utama naturalitas. Latihan: tafsirkan apakah selisih antara Mel + WaveNet (4,526) dan Linear + WaveNet (4,510) signifikan secara statistik mengingat lebar interval kepercayaan +- 0,06.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur internal konvolusi kausal terdilatasi WaveNet dibahas tuntas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur klasik dua tahap yang dibandingkan dengan FastSpeech 2 (Bab 10) dan VITS (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menyalin parameter mel Tacotron 2 ke WaveNet tanpa melakukan fine-tuning vocoder pada prediksi mel (ground-truth aligned / GTA) sehingga kualitas inferensi turun akibat mismatch.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas inferensi, fine-tuning GTA, dan transisi ke model non-autoregresif</h3></summary>
  <p><strong>Catatan:</strong> Membahas praktik pelatihan dua tahap agar suara bebas dari artefak pada ujung kalimat atau kata tidak dikenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep Teacher Forcing vs GTA (Ground-Truth Aligned) fine-tuning serta merancang checklist audit kestabilan Tacotron 2 (Shen dkk., 2018; Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Risiko exposure bias saat teacher forcing dihilangkan, gejala salah baca pada angka/kata panjang, dan keterbatasan kecepatan inferensi autoregresif.</p>
  <h4>Definisi &amp; notasi</h4><p>GTA fine-tuning adalah proses menjalankan model akustik Tacotron 2 dalam mode teacher forcing pada seluruh data latih untuk menghasilkan spektrogram prediksi yang sejajar waktunya dengan audio asli, lalu melatih/menyesuaikan vocoder memakai spektrogram tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pengujian ketahanan, siapkan daftar uji 100 kalimat sulit (kata berulang, singkatan panjang, angka, tanda kutip) dan hitung tingkat kegagalan kalimat (kalimat mengandung kata hilang/berulang / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kalimat uji berisi frasa 'satu satu dua dua tiga', atensi Tacotron 2 kerap terjebak mengulang kata 'dua' tanpa henti hingga menyentuh batas max_decoder_steps. Latihan: usulkan tiga mekanisme fallback produksi untuk mendeteksi dan memutus loop atensi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Optimasi streaming low-latency untuk sistem produksi dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan kuat peralihan industri ke model non-autoregresif FastSpeech 2 (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Tacotron 2 di layanan real-time tanpa mekanisme timeout atau pendeteksi pengulangan sehingga satu kalimat sulit memakan waktu komputasi penuh 20 detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: FastSpeech 2: Model Non-Autoregresif dan Adaptor Variansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas FastSpeech 2 (Ren dkk., 2021) yang menghilangkan distilasi teacher-student FastSpeech 1, memanfaatkan durasi forced alignment langsung, dan mengatasi pemetaan satu-ke-banyak melalui adaptor variansi durasi, nada, dan energi.</p>
  <details>
  <summary><h3>A. Arsitektur Feed-Forward Transformer (FFT) dan penghapusan distilasi guru</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur blok encoder dan decoder paralel pada FastSpeech 2 serta keunggulannya dibanding pelatihan dua langkah FastSpeech 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar blok Feed-Forward Transformer (FFT) dan menjelaskan mengapa penghapusan distilasi guru meningkatkan batas atas kualitas suara sekaligus mempercepat pelatihan 3x (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Self-attention multi-kepala, 1D convolution sebagai pengganti linear feed-forward, residual connection, layer norm, serta penggunaan mel ground-truth langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap blok FFT menggabungkan multi-head self-attention dengan jaringan konvolusi 1D dua lapis (kernel &gt; 1) agar menangkap korelasi lokal antar-bingkai yang saling berdekatan. FastSpeech 2 melatih langsung terhadap mel asli tanpa perantara model guru autoregresif (Ren dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran waktu pelatihan pada server V100 (Ren dkk., 2021): FastSpeech 1 membutuhkan total 53,12 jam (guru + siswa), sedangkan FastSpeech 2 hanya 17,02 jam (pengurangan waktu pelatihan 3,12 kali lipat).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan mel distilasi dari model guru membuat target belajar lebih halus dan kehilangan variasi nada/energi alami rekaman asli; memakai target asli secara langsung mempertahankan kekayaan prosodi. Latihan: hitung penghematan biaya sewa GPU bila tarif server adalah USD 2,50/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dasar matematis scaled dot-product attention karena menjadi prasyarat pembelajaran mesin.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kelemahan latensi autoregresif Tacotron 2 (Bab 9) dan memanfaatkan durasi MFA (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira FastSpeech 2 tidak membutuhkan alat penyelarasan paksa (forced aligner) sama sekali saat pelatihan, padahal durasi fonem ground-truth diekstrak dari MFA.</p>
  </details>
  <details>
  <summary><h3>B. Length Regulator dan kontrol kecepatan bicara deterministik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme ekspansi panjang urutan dari tingkat fonem (L) ke tingkat bingkai mel (T_f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan operasi Length Regulator (LR) secara tepat dan menerapkan faktor pengali kecepatan bicara alpha saat inferensi tanpa melatih ulang model (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Ekspansi vektor tersembunyi fonem sesuai durasi bulat d_i, pemetaan jumlah total bingkai, serta kontrol tempo prosodi.</p>
  <h4>Definisi &amp; notasi</h4><p>Length Regulator menggandakan setiap vektor tersembunyi fonem h_i sebanyak d_i kali sehingga panjang urutan hasil ekspansi tepat sama dengan jumlah bingkai mel T_f = sum_(i=1)^L d_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat inferensi, durasi prediksi dapat dikalikan skalar alpha: d_hat_i = max(0, round(alpha x d_pred_i)). Nilai alpha &lt; 1 mempercepat laju bicara; nilai alpha &gt; 1 memperlambatnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya urutan 4 fonem [p, a, g, i] memiliki prediksi durasi [4, 9, 5, 11] bingkai (total 29 bingkai, ~0,34 detik pada hop 256 / 22.050 Hz). Pada kecepatan lambat alpha = 1,2, durasi menjadi [5, 11, 6, 13] = 35 bingkai. Latihan: hitung durasi total dalam milidetik untuk kedua setelan.</p>
  <h4>Batas Cakupan</h4><p>Duration predictor stokastik berbasis flow dibahas tersendiri pada VITS di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan kontrol atribut rate pada W3C SSML 1.1 di Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pembulatan ke bawah yang menyebabkan durasi beberapa konsonan singkat bernilai 0 bingkai sehingga huruf tersebut hilang saat diucapkan.</p>
  </details>
  <details>
  <summary><h3>C. Variance Adaptor: Duration, Pitch, dan Energy Predictor</h3></summary>
  <p><strong>Catatan:</strong> Membedah arsitektur prediktor identik untuk tiga faktor akustik penentu ekspresi pada FastSpeech 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang Variance Adaptor lengkap (kuantisasi bin log-F0/CWT dan energi L2-norm), memahami alur teacher-forcing ground-truth saat pelatihan, serta prediksi saat inferensi (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Struktur 2 lapis Conv1D + LayerNorm + Dropout + Linear, kuantisasi 256 bin menjadi embedding, dan penambahan langsung ke tensor tersembunyi encoder.</p>
  <h4>Definisi &amp; notasi</h4><p>Variance Adaptor menyuntikkan informasi variansi (durasi, nada/pitch, dan energi) ke representasi fonem untuk mengurangi ambiguitas pemetaan satu-ke-banyak (Ren dkk., 2021). Saat pelatihan digunakan nilai asli yang diekstrak dari rekaman; saat inferensi digunakan nilai hasil prediksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi per bingkai dihitung sebagai norma L2 magnitudo STFT setiap bingkai. Kontur pitch diekstrak (misalnya via WORLD/PyWORLD) lalu dipetakan ke skala kontinu Wavelet (CWT) atau log-F0 terkuantisasi menjadi 256 bin diskret sebelum masuk tabel embedding.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi ablasi Ren dkk. (2021), menghapus komponen energi menyebabkan penurunan kualitas suara -0,040 CMOS pada FastSpeech 2 dan -0,160 CMOS pada FastSpeech 2s. Latihan: rancang skema kuantisasi 256 bin linear untuk rentang energi [0,0, 120,0] dan tentukan lebar tiap bin (0,469).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan transformasi wavelet kontinu (CWT) secara formal berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ekstraksi F0 yang dibahas di Bab 7.B dan menjawab masalah one-to-many dari Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai pitch dan energi asli tanpa normalisasi per pembicara pada dataset multi-speaker sehingga prediktor bingung antara identitas suara dan intonasi kalimat.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi loss multi-tugas dan pengaruh akurasi alignment MFA</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keseimbangan loss rekonstruksi mel dan tiga loss prediktor variansi serta peran Montreal Forced Aligner (MFA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan fungsi loss total FastSpeech 2 (L_mel + L_dur + L_pitch + L_energy) dan menjelaskan dampak kesalahan durasi alignment terhadap kejernihan konsonan (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>MAE/MSE pada mel, MSE pada log-durasi (log(d + 1)), MSE pada pitch/energi, serta mengapa MFA lebih akurat dibanding perhatian model guru.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi fonem bersifat miring ke kanan (banyak fonem singkat, beberapa vokal panjang); karena itu Duration Predictor dilatih memprediksi log(d + 1) menggunakan loss MSE agar kesalahan relatif fonem singkat tetap terhukum kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_total = L_mel(MAE/MSE) + lambda_d MSE(log(d_hat+1), log(d+1)) + lambda_p MSE(p_hat, p) + lambda_e MSE(e_hat, e). Setelah pelatihan, durasi inferensi diperoleh via d_hat = round(exp(pred) - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan prediksi 2 bingkai pada konsonan letup yang aslinya berdurasi 3 bingkai adalah galat besar (67%), sedangkan 2 bingkai pada vokal 20 bingkai hanya 10%. Domain logaritmik menyeimbangkan sensitivitas tersebut. Latihan: hitung selisih MSE log(d+1) untuk pasangan (3, 5) dibanding (20, 22).</p>
  <h4>Batas Cakupan</h4><p>Instalasi dan konfigurasi command-line MFA dibahas ringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 18 (pra-pemrosesan korpus &amp; alignment) dengan pelatihan stabil FastSpeech 2.</p>
  <h4>Kesalahan umum</h4><p>Melatih Duration Predictor pada skala bingkai linear tanpa transformasi logaritmik sehingga durasi konsonan pendek selalu terdistorsi.</p>
  </details>
  <details>
  <summary><h3>E. FastSpeech 2s: sintesis teks-ke-gelombang paralel dan batasannya</h3></summary>
  <p><strong>Catatan:</strong> Mengulas varian ujung-ke-ujung FastSpeech 2s dan trade-off antara penyederhanaan pipeline vs biaya pelatihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan FastSpeech 2 (mel + vocoder) dan FastSpeech 2s (teks ke gelombang langsung) berdasarkan waktu pelatihan, RTF inferensi, dan strategi pemotongan segmen acak (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Penggunaan decoder WaveNet paralel/adversarial pada potongan audio acak, perbandingan waktu latih 17,02 jam vs 92,18 jam, serta RTF 1,95e-2 vs 1,80e-2.</p>
  <h4>Definisi &amp; notasi</h4><p>FastSpeech 2s adalah perluasan paralel penuh yang langsung membangkitkan gelombang suara dari urutan fonem dengan melatih cabang decoder mel (pendukung) dan decoder waveform secara adversarial (Ren dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan resmi Ren dkk. (2021): FastSpeech 2 RTF = 1,95 x 10^-2 (47,8x lebih cepat dari Transformer TTS) dengan latih 17,02 jam; FastSpeech 2s RTF = 1,80 x 10^-2 (51,8x lebih cepat) dengan latih 92,18 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena pelatihan waveform penuh sangat boros VRAM, FastSpeech 2s melatih decoder gelombang menggunakan jendela potongan acak (random segments) dari urutan tersembunyi fonem selama pelatihan. Latihan: evaluasi kapan penghematan RTF sebesar 0,0015 pada FastSpeech 2s sebanding dengan waktu pelatihan 5,4 kali lebih lama.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan model end-to-end berbasis CVAE dan flow (VITS) dibahas mendalam pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan model akustik (Bab 8-10) dan membuka blok vocoder neural (Bab 11-14).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan waktu pelatihan FastSpeech 2s selalu lebih cepat hanya karena inferensinya lebih singkat dan arsitekturnya satu tahap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: WaveNet: Konvolusi Kausal Terdilatasi untuk Audio Mentah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model generatif audio mentah WaveNet (van den Oord dkk., 2016) yang memicu lompatan besar kualitas sintesis suara neural melalui konvolusi kausal terdilatasi, aktivasi bergerbang, dan distribusi kategorikal mu-law.</p>
  <details>
  <summary><h3>A. Faktorisasi autoregresif gelombang mentah dan kuantisasi mu-law</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemodelan distribusi probabilitas sampel audio satu per satu dan alasan penggunaan kuantisasi logaritmik 8-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan faktorisasi probabilitas bersama WaveNet dan menerapkan rumus kompresi-ekspansi mu-law 256 level untuk keluaran softmax (van den Oord dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Perkalian probabilitas bersyarat tiap sampel, kelemahan regresi kontinu awal terhadap suara audio multimodal, serta pemetaan [-1, 1] ke 256 kelas diskret.</p>
  <h4>Definisi &amp; notasi</h4><p>WaveNet memodelkan gelombang x = (x_1, ..., x_T) sebagai produk probabilitas bersyarat p(x) = prod_(t=1)^T p(x_t | x_1, ..., x_(t-1)). Kuantisasi mu-law 8-bit (mu = 255) menyediakan resolusi lebih halus pada amplitudo kecil tempat telinga manusia paling peka (van den Oord dkk., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus mu-law companding untuk x in [-1, 1]: f(x) = sign(x) x ln(1 + mu |x|) / ln(1 + mu), dengan mu = 255. Hasil f(x) dikuantisasi menjadi 256 kelas bulat agar prediksi dapat dilatih memakai cross-entropy softmax.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada amplitudo kecil x = 0,05, nilai |f(0,05)| = ln(1 + 255 x 0,05) / ln(256) = ln(13,75) / 5,545 = 0,473 (memakai hampir separuh rentang kuantisasi untuk sinyal lemah). Latihan: hitung nilai f(x) untuk x = 0,01, x = 0,25, dan x = 0,90.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varian Mixture of Logistics (MoL) 16-bit yang digunakan di versi industri lanjutan secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi vocoder neural sebelum munculnya arsitektur paralel berbasis flow (Bab 12) dan GAN (Bab 13-14).</p>
  <h4>Kesalahan umum</h4><p>Mengira kuantisasi mu-law 8-bit memotong kualitas suara menjadi seperti telepon buruk tanpa menyadari rentang dinamis efektifnya jauh lebih besar pada sinyal wicara pelan.</p>
  </details>
  <details>
  <summary><h3>B. Konvolusi kausal terdilatasi (dilated causal convolution) dan receptive field</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana melompati sampel dengan faktor dilasi eksponensial memperluas medan reseptif hingga ratusan milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ukuran medan reseptif (receptive field) tumpukan konvolusi kausal terdilatasi dan memverifikasi kausalitas agar tidak membocorkan sampel masa depan (van den Oord dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Shift kanan konvolusi 1D untuk kausalitas, jadwal dilasi d = 1, 2, 4, ..., 512 per blok, serta perhitungan cakupan waktu dalam milidetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi kausal menjamin prediksi sampel x_t hanya bergantung pada x_(&lt;=t). Dilasi d menyisipkan d-1 celah antar-bobot filter sehingga medan reseptif tumbuh eksponensial terhadap jumlah lapisan tanpa menambah parameter (van den Oord dkk., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kernel lebar k = 2 dengan N blok masing-masing L lapis (dilasi 1, 2, ..., 2^(L-1)), receptive field adalah RF = 1 + N x (k - 1) x (2^L - 1). Pada k = 2, L = 10 (dilasi maks 512), satu blok memiliki RF = 1 + 1.023 = 1.024 sampel; untuk N = 3 blok, RF = 1 + 3.069 = 3.070 sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_s = 16.000 Hz, RF = 4.800 sampel setara dengan 4.800 / 16.000 = 0,30 detik (300 ms). Pada makalah WaveNet, medan reseptif sekitar 300 ms cukup untuk menangkap 2 sampai 3 fonem bertetangga (van den Oord dkk., 2016). Latihan: hitung RF dalam ms pada f_s = 24.000 Hz untuk 3 blok dengan k = 2, L = 10.</p>
  <h4>Batas Cakupan</h4><p>Penerapan dilated convolution pada sistem pengenalan citra atau ASR Conformer dibahas pada buku masing-masing.</p>
  <h4>Keterkaitan</h4><p>Konsep dilasi ini diadopsi langsung oleh WaveGlow (Bab 12), MelGAN (Bab 13), dan modul MRF HiFi-GAN (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser padding secara asimetris pada konvolusi kausal sehingga jaringan mengintip sampel masa depan x_(t+1) saat pelatihan dan hancur total saat inferensi.</p>
  </details>
  <details>
  <summary><h3>C. Gated activation unit, koneksi residual, dan skip connection</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur blok internal WaveNet yang memungkinkan gradien mengalir stabil melintasi puluhan lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan aktivasi bergerbang tanh-sigmoid dan menjelaskan fungsi pemisahan jalur residual vs skip connection (van den Oord dkk., 2016).</p>
  <h4>Poin bahasan</h4><p>Perkalian elemen-demi-elemen tanh(W_f * x) dan sigmoid(W_g * x), proyeksi 1x1, penjumlahan seluruh skip output sebelum ReLU dan softmax.</p>
  <h4>Definisi &amp; notasi</h4><p>Gated activation unit menggabungkan filter informasi (tanh) dan gerbang kontrol (sigmoid) di tiap lapisan terdilatasi, terinspirasi oleh Gated PixelCNN (van den Oord dkk., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>z = tanh(W_(f,k) * x) (dot) sigmoid(W_(g,k) * x), dengan (dot) menyatakan perkalian elemen-wise. Keluaran z diproyeksikan via konvolusi 1x1 ke jalur residual (x_(k+1) = x_k + res) dan jalur skip yang dijumlahkan dari seluruh lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Koneksi skip memungkinkan informasi dari lapisan awal beresolusi tinggi (detail frekuensi tinggi/desis) langsung mencapai proyeksi akhir bersama informasi jangka panjang dari lapisan berdilasi besar (intonasi dan nada). Latihan: gambarkan blok 1 lapisan WaveNet lengkap dengan jalur conditioning lokal.</p>
  <h4>Batas Cakupan</h4><p>Optimasi pelatihan residual umum seperti ResNet tidak dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok bangunan yang dipakai ulang pada coupling layer WaveGlow (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan koneksi residual pada tumpukan 30 lapisan sehingga pelatihan melambat drastis dan rentan vanishing gradient.</p>
  </details>
  <details>
  <summary><h3>D. Global conditioning (speaker ID) dan local conditioning (mel-spektrogram)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme penyuntikan identitas pembicara maupun fitur waktu seperti mel-spektrogram ke dalam setiap lapisan WaveNet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan global conditioning (vektor konstan sepanjang waktu) dan local conditioning (deret waktu yang di-upsample) beserta rumusnya (van den Oord dkk., 2016; Shen dkk., 2018).</p>
  <h4>Poin bahasan</h4><p>Bias aditif embedding pembicara, upsampling mel via transposed convolution, dan aplikasi multi-speaker corpus VCTK (109 pembicara).</p>
  <h4>Definisi &amp; notasi</h4><p>Global conditioning menambahkan vektor h yang tidak bergantung waktu (misalnya one-hot atau embedding pembicara). Local conditioning menambahkan sinyal waktu y = f(h_t) beresolusi sama dengan sampel audio (misalnya mel-spektrogram ter-upsample).</p>
  <h4>Rumus &amp; prosedur</h4><p>z = tanh(W_(f,k) * x + V_(f,k)^T h) (dot) sigmoid(W_(g,k) * x + V_(g,k)^T h) untuk global conditioning, sedangkan untuk local conditioning perkalian matriks diganti konvolusi 1x1 terhadap deret waktu yang telah di-upsample: V_(f,k) * y.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam eksperimen VCTK (44 jam, 109 pembicara), WaveNet yang dikondisikan one-hot speaker ID mampu menghasilkan suara seluruh pembicara dalam satu jaringan tunggal (van den Oord dkk., 2016). Latihan: jika mel memiliki hop = 256, rancang urutan dua lapis transposed convolution untuk meng-upsample 256 kali lipat (misalnya 16 x 16).</p>
  <h4>Batas Cakupan</h4><p>Teknik zero-shot voice cloning tanpa retraining pembicara baru dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran mel Tacotron 2 (Bab 9) langsung ke masukan local conditioning WaveNet.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan upsampling nearest-neighbor kasar tanpa penyaringan konvolusi sehingga artefak periodik bingkai mel (checkerboard) ikut terdengar di audio keluaran.</p>
  </details>
  <details>
  <summary><h3>E. Bottleneck komputasi inferensi autoregresif dan motivasi model paralel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya waktu pembangkitan sampel satu demi satu pada audio 24 kHz dan alasan munculnya vocoder paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa WaveNet lambat saat inferensi (O(T_s) langkah sekuensial) dan mengapa Parallel WaveNet, WaveGlow, serta GAN diciptakan (van den Oord dkk., 2016; Prenger dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Jumlah langkah berurutan per detik audio, keterbatasan paralelisme GPU pada mode generasi, serta teknik antrean cache (Fast WaveNet).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat pelatihan seluruh sampel x_(1:T) diketahui sehingga semua T konvolusi dapat dieksekusi paralel di GPU. Sebaliknya saat inferensi, sampel x_t baru dapat dihitung setelah x_(t-1) selesai dibangkitkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk audio berdurasi 10 detik pada f_s = 24.000 Hz, inferensi WaveNet autoregresif murni memerlukan T_s = 240.000 langkah pemanggilan sekuensial berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Sekalipun satu langkah inferensi hanya membutuhkan 0,1 ms, total waktu untuk 10 detik audio adalah 240.000 x 0,0001 = 24 detik (RTF = 2,4, jauh lebih lambat dari real-time). Latihan: hitung kecepatan maksimum per sampel (dalam mikrodetik) yang wajib dicapai agar audio 24 kHz berjalan real-time (RTF = 1,0 -&gt; 41,67 mikrodetik/sampel).</p>
  <h4>Batas Cakupan</h4><p>Detail implementasi C++ caching antrean tidak dituliskan secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke vocoder paralel berbasis flow (Bab 12) dan GAN (Bab 13-14).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan latih WaveNet di GPU dengan kecepatan inferensi produksinya sehingga salah mengestimasi kapasitas server.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Vocoder Berbasis Flow: WaveGlow dan Normalizing Flow Audio</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas vocoder paralel WaveGlow (Prenger dkk., 2019) yang menggabungkan gagasan Glow dan WaveNet ke dalam satu jaringan invertible berobjektif tunggal Maximum Likelihood.</p>
  <details>
  <summary><h3>A. Konsep Normalizing Flow dan rumus perubahan variabel</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara memetakan distribusi Gaussian sederhana ke distribusi gelombang suara kompleks secara reversibel penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan rumus change-of-variables log-likelihood untuk fungsi bijektif f dan menjelaskan syarat kemudahan hitung determinan Jacobian (Prenger dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Transformasi bolak-balik z = f(x) dan x = f^(-1)(z), sifat Jacobian segitiga, serta kestabilan pelatihan berbasis satu fungsi biaya log-likelihood.</p>
  <h4>Definisi &amp; notasi</h4><p>WaveGlow adalah jaringan flow-based yang mampu menghasilkan audio berkualitas tinggi secara paralel dari mel-spektrogram memakai satu jaringan dan satu fungsi biaya: memaksimalkan log-likelihood data latih (Prenger dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>log p(x) = log p(z) + log |det(df / dx)|, dengan z ~ N(0, I). Komposisi K transformasi invertible f = f_K o ... o f_1 menjumlahkan seluruh suku log-determinan Jacobian-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>Keunggulan besar pelatihan likelihood murni dibandingkan GAN adalah tidak adanya ketidakseimbangan antara generator dan diskriminator; nilai NLL menurun mulus dan terukur. Latihan: tuliskan log p(z) untuk Gaussian standar berdimensi d (jumlah kuadrat z ditambah konstanta).</p>
  <h4>Batas Cakupan</h4><p>Teori flow kontinu (Neural ODE) di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti hambatan kecepatan autoregresif Bab 11.E dan konsep flow kembali muncul pada VITS (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menyangka lapisan coupling flow boleh tidak invertible; jika suatu lapisan tidak dapat dibalik secara eksak, audio tidak dapat disintesis dari variabel laten z.</p>
  </details>
  <details>
  <summary><h3>B. Operasi squeeze, affine coupling layer, dan invertible 1x1 convolution</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga blok inti yang membentuk satu tahap flow dalam arsitektur WaveGlow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar aliran tensor untuk 1 langkah WaveGlow termasuk pemecahan kanal (split), affine coupling berbasis WaveNet non-kausal, dan konvolusi 1x1 invertible (Prenger dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Pola squeeze menjadi grup 8 sampel, pencampuran kanal melalui matriks bobot W yang diinisialisasi ortonormal, dan transformasi skala-geser s(x_a), t(x_a).</p>
  <h4>Definisi &amp; notasi</h4><p>WaveGlow terlebih dulu mengelompokkan (squeeze) gelombang 1D menjadi vektor 8 dimensi per langkah agar konvolusi 1x1 dapat mencampur informasi antar-kanal sampel secara efisien. Affine coupling menjaga sebagian kanal tetap utuh untuk memprediksi skala dan geser kanal lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan affine coupling: x_a, x_b = split(x); (log s, t) = WN(x_a, mel); x'_b = s (dot) x_b + t; keluaran [x_a, x'_b]. Karena matriks Jacobian berbentuk blok segitiga, log |det J| = sum(log s).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena jaringan WN(x_a, mel) tidak pernah perlu dibalik saat inferensi (hanya dievaluasi maju), WaveGlow memakai WaveNet non-kausal penuh yang melihat konteks masa lalu dan masa depan sekaligus. Latihan: tuliskan rumus kebalikan (inverse) untuk menghitung x_b dari x'_b, s, dan t.</p>
  <h4>Batas Cakupan</h4><p>Implementasi dekomposisi LU cepat pada konvolusi 1x1 tidak diturunkan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali struktur gated dilated convolution dari Bab 11.C dalam bentuk non-kausal.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kontribusi log |det(W)| dari lapisan invertible 1x1 convolution ke dalam fungsi loss total sehingga bobot W runtuh menjadi matriks singular.</p>
  </details>
  <details>
  <summary><h3>C. Skema multi-scale early output dan pengurangan parameter aktif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi mengeluarkan sebagian dimensi z lebih awal agar tidak seluruh kanal harus melewati semua 12 langkah flow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan WaveGlow menggunakan early output (mengeluarkan 2 kanal tiap 4 flow) untuk menekan beban komputasi dan membantu propagasi gradien.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tensor tiap 4 langkah flow, ukuran total model WaveGlow (~87,8 juta parameter), dan pengaruhnya terhadap deployment edge.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah beberapa langkah flow, sebagian kanal dipisahkan langsung menuju distribusi prior Gaussian (early output), sehingga lapisan flow yang lebih dalam bekerja pada dimensi lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada konfigurasi standar WaveGlow (8 kanal hasil squeeze, 12 flow), setiap 4 flow dikeluarkan 2 kanal ke prior Gaussian sehingga lapisan awal tetap fokus pada korelasi lokal berdimensi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Walau sangat paralel di GPU, total parameter WaveGlow standar mencapai sekitar 87,8 juta parameter (~350 MB pada FP32) (Prenger dkk., 2019), jauh lebih besar dibandingkan MelGAN (~4,26 juta) atau HiFi-GAN V1/V2/V3. Latihan: hitung ukuran bobot FP16 untuk 87,8 juta parameter (sekitar 175,6 MB).</p>
  <h4>Batas Cakupan</h4><p>Varian pemampatan seperti WaveFlow hanya disinggung sebagai pembanding literatur.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan kuat industri beralih dari WaveGlow ke vocoder GAN yang jauh lebih ringan pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan dan mendistribusikan WaveGlow standar pada perangkat seluler kelas menengah tanpa mempertimbangkan ukuran biner dan kebutuhan VRAM.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan inferensi GPU dan peran parameter variansi sigma</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis performa &gt;500 kHz WaveGlow pada NVIDIA V100 serta efek pengaturan suhu sampling sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung RTF WaveGlow pada kecepatan 500 kHz dan menjelaskan kompromi antara derau latar vs kejelasan suara saat menyetel sigma (Prenger dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Sampling z ~ N(0, sigma^2 I), nilai default sigma = 0,6 sampai 1,0, efek denoising spektral pasca-sintesis, dan metrik RTF.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada GPU NVIDIA V100, implementasi PyTorch WaveGlow menghasilkan sampel lebih dari 500 kHz (Prenger dkk., 2019), yakni lebih dari 22 kali lebih cepat dari real-time untuk audio 22.050 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>RTF = f_s / kecepatan_sintesis = 22.050 / 500.000 = 0,0441. Mengurangi sigma di bawah 1,0 (misalnya 0,6) menurunkan variansi derau latar pada audio keluaran tetapi jika terlalu kecil suara menjadi agak kaku/teredam.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika audio WaveGlow mengandung desis statis tipis (background hiss), insinyur sering menggabungkan sigma = 0,666 dengan filter pengurang bias spektral ringan sebesar 0,01. Latihan: hitung RTF WaveGlow bila target audio ber-sample rate 44.100 Hz pada throughput 500 kHz.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran latensi lintas merek GPU terbaru di luar acuan V100 tidak diklaim.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kecepatan sebelum dibandingkan dengan MelGAN (2.500 kHz GPU / 50 kHz CPU) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sigma = 0,0 saat inferensi dengan harapan mendapatkan suara paling bersih, padahal variasi stokastik dibutuhkan agar bunyi frikatif /s/ dan /f/ tetap alami.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kualitas WaveGlow dan pergeseran ke vocoder GAN</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas audio, stabilitas pelatihan, dan ukuran model WaveGlow terhadap WaveNet serta vocoder adversarial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih secara tepat antara flow-based vocoder dan GAN-based vocoder sesuai kebutuhan latensi CPU/GPU dan anggaran memori.</p>
  <h4>Poin bahasan</h4><p>Perbandingan skor MOS, biaya pelatihan GPU (berminggu-minggu pada 1 GPU), dan efisiensi inferensi CPU.</p>
  <h4>Definisi &amp; notasi</h4><p>WaveGlow membuktikan kualitas setara WaveNet terbaik dapat dicapai secara paralel tanpa distilasi rumit, namun ukuran model besar dan kecepatan CPU lambat membatasi penggunaannya di luar server GPU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan: WaveGlow cocok bila stabilitas pelatihan maksimum-likelihood murni diprioritaskan dan server memiliki GPU memadai. Untuk inferensi CPU cepat atau edge, GAN (MelGAN/HiFi-GAN) jauh lebih unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya pada satu CPU modern, MelGAN dapat berjalan 25x lebih cepat dibanding alternatif flow tercepat pada zamannya (Kumar dkk., 2019). Latihan: buat matriks perbandingan 4 kolom (WaveNet, WaveGlow, MelGAN, HiFi-GAN) berdasarkan metode pelatihan, paralelisme, ukuran model, dan kecepatan CPU.</p>
  <h4>Batas Cakupan</h4><p>Model vocoder berbasis difusi (DiffWave/WaveGrad) berada di luar fokus utama bab ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan flow vocoder dan membuka dua bab khusus GAN vocoder (Bab 13 MelGAN &amp; Bab 14 HiFi-GAN).</p>
  <h4>Kesalahan umum</h4><p>Memilih WaveGlow murni karena mudah dilatih tanpa memeriksa anggaran memori GPU dan kebutuhan real-time CPU di lingkungan produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: MelGAN: Generator Konvolusional dan Diskriminator Multiskala</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah MelGAN (Kumar dkk., 2019), terobosan vocoder non-autoregresif berbasis GAN yang mampu melampaui real-time bahkan di CPU dengan arsitektur konvolusional ringan.</p>
  <details>
  <summary><h3>A. Arsitektur generator fully convolutional dan rasio upsampling 256x</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara generator MelGAN menaikkan laju waktu dari bingkai mel ke gelombang mentah tanpa membutuhkan vektor derau tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor upsampling bertahap pada 4 lapis transposed convolution MelGAN dan menjelaskan pentingnya kernel = 2 x stride untuk meredam artefak checkerboard (Kumar dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Rasio upsampling [8x, 8x, 2x, 2x] = 256x, residual stack konvolusi terdilatasi, weight normalization, dan ketiadaan noise z tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>MelGAN adalah arsitektur konvolusional feed-forward non-autoregresif yang membalik mel-spektrogram menjadi gelombang mentah dalam satu lintasan maju (Kumar dkk., 2019). Setiap lapis upsampling memakai kernel berukuran 2 kali stride.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total faktor upsampling: 8 x 8 x 2 x 2 = 256 sampel per bingkai mel, tepat cocok dengan hop length H = 256. Di antara tiap lapis upsampling, diletakkan residual stack berisi konvolusi terdilatasi (dilasi 1, 3, 9) untuk menangkap struktur periodik multi-resolusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika masukan berdurasi 1 detik memiliki 86 bingkai mel (f_s = 22.050, H = 256), generator mengubah ukuran dimensi waktu dari 86 -&gt; 688 -&gt; 5.504 -&gt; 11.008 -&gt; 22.016 sampel gelombang. Latihan: rancang kombinasi 4 faktor upsampling untuk hop length H = 300.</p>
  <h4>Batas Cakupan</h4><p>Detail aktivasi LeakyReLU dan padding refleksi umum tidak diulang panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka dasar langsung yang kemudian diperkuat dengan modul MRF oleh HiFi-GAN pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih kernel yang tidak habis dibagi atau bukan kelipatan genap stride pada transposed convolution sehingga menghasilkan artefak periodik tinggi (checkerboard noise).</p>
  </details>
  <details>
  <summary><h3>B. Multi-Scale Discriminator (MSD) untuk menangkap struktur frekuensi beragam</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme tiga diskriminator identik yang menilai gelombang pada resolusi asli, 2x downsampled, dan 4x downsampled.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan diskriminator tunggal gagal menangkap struktur periodik gelombang panjang dan bagaimana MSD mengatasi masalah tersebut (Kumar dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Average pooling kernel 4 stride 2 antar-skala, grouped convolution di dalam tiap diskriminator, dan fokus skala rendah pada kontur amplop vs skala tinggi pada detail halus.</p>
  <h4>Definisi &amp; notasi</h4><p>MSD terdiri atas 3 sub-diskriminator D_1, D_2, D_3 yang memiliki arsitektur identik namun beroperasi pada tiga skala audio berbeda: sinyal mentah, hasil downsampling 2x, dan hasil downsampling 4x (Kumar dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sub-diskriminator D_1 menilai ketajaman transien dan frekuensi tinggi; D_2 dan D_3 melihat rentang waktu lebih panjang pada laju efektif f_s/2 dan f_s/4 sehingga lebih peka terhadap struktur harmonik nada rendah (F0) dan dinamika suku kata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_s = 22.050 Hz, skala D_3 bekerja pada laju efektif 5.512,5 Hz (rentang Nyquist 2.756 Hz), tepat di pita tempat sebagian besar energi formant F1-F2 dan harmonik vokal berada. Latihan: sebutkan jenis artefak suara yang lolos dari D_3 tetapi tertangkap oleh D_1.</p>
  <h4>Batas Cakupan</h4><p>Multi-Period Discriminator (MPD) sebagai pelengkap MSD dibahas pada Bab 14.B.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian tak terpisahkan dari perancangan diskriminator audio pada HiFi-GAN (Bab 14) dan VITS (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Membuang sub-diskriminator resolusi rendah (D_2 dan D_3) demi menghemat waktu latih sehingga suara sintetis kehilangan kekokohan nada dasar dan terdengar kopong.</p>
  </details>
  <details>
  <summary><h3>C. Hinge adversarial loss dan Feature Matching Loss</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi objektif ganda yang menstabilkan pelatihan GAN audio tanpa memerlukan loss STFT rumit pada MelGAN asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan hinge loss untuk diskriminator/generator serta Feature Matching Loss L1 antar-peta fitur menengah diskriminator (Kumar dkk., 2019).</p>
  <h4>Poin bahasan</h4><p>Penggunaan hinge loss, ekstraksi fitur L lapisan dari tiap sub-diskriminator, bobot lambda_FM = 10, serta penghindaran mode collapse.</p>
  <h4>Definisi &amp; notasi</h4><p>Feature Matching Loss meminimalkan jarak L1 antara aktivasi fitur internal diskriminator saat diberi audio asli dan audio hasil sintesis, bertindak sebagai pengarah perseptual yang stabil (Kumar dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_D = E[min(0, 1 - D_k(x)) + min(0, 1 + D_k(G(s)))]; L_G = E[-D_k(G(s))] + lambda_FM x sum_(i=1)^T (1 / N_i) || D_k^((i))(x) - D_k^((i))(G(s)) ||_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada MelGAN, kombinasi hinge loss + feature matching loss (lambda = 10) berhasil membuat generator belajar merekonstruksi struktur wicara koheren jauh lebih stabil dibandingkan loss BCE klasik. Latihan: jelaskan mengapa feature matching tidak membutuhkan ekstraksi fitur dari jaringan pra-latih terpisah seperti VGG.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dengan LSGAN (least-squares GAN) dan mel-spectrogram loss dibahas pada Bab 14.C.</p>
  <h4>Keterkaitan</h4><p>Membentuk paradigma loss pelatihan vocoder GAN modern hingga ke VITS (Bab 15) dan EnCodec (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyetel bobot lambda_FM terlalu besar (misalnya 1000) sehingga generator menghasilkan suara teredam/halus mirip MSE dan mengabaikan sinyal ketajaman dari loss adversarial.</p>
  </details>
  <details>
  <summary><h3>D. Inductive bias weight normalization dan penghilangan artifact</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pilihan rekayasa kunci di MelGAN seperti weight normalization dibanding batch/instance normalization.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa batch norm merusak informasi skala energi amplitudo per bingkai audio dan peran weight normalization dalam menstabilkan konvolusi audio.</p>
  <h4>Poin bahasan</h4><p>Konsistensi fase dan dinamika energi, perbandingan layer/instance/batch/weight norm, serta kepekaan pada data audio hening.</p>
  <h4>Definisi &amp; notasi</h4><p>Weight normalization memisahkan besaran (norma g) dan arah (vektor v) dari bobot filter: w = g x v / ||v||, tanpa mencampur statistik antar-sampel batch yang memiliki variasi kenyaringan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berbeda dengan normalisasi statistik aktivasi (batch/instance norm) yang dapat menghilangkan perbedaan absolut antara segmen hening dan segmen vokal keras, weight norm mempertahankan integritas skala dinamis sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam eksperimen Kumar dkk. (2019), mengganti weight norm dengan batch norm atau instance norm menurunkan kualitas suara secara nyata dan memperkenalkan artefak resonansi. Latihan: jelaskan skenario saat sebuah batch berisi 1 kalimat bisikan dan 1 kalimat teriakan di bawah pengaruh batch normalization.</p>
  <h4>Batas Cakupan</h4><p>Teori umum normalisasi pada CNN citra tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Tetap dipakai sebagai praktik baku pada HiFi-GAN (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan BatchNorm setelah setiap lapisan upsampling vocoder audio secara refleks seperti pada arsitektur klasifikasi gambar.</p>
  </details>
  <details>
  <summary><h3>E. Kinerja kecepatan MelGAN dan keterbatasan pada pemodelan periodik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi throughput 2.500 kHz GPU / 50 kHz CPU MelGAN serta mengidentifikasi celah kualitas yang diisi HiFi-GAN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung RTF MelGAN di GPU dan CPU berdasarkan tolok ukur resmi serta mendiagnosis artefak desis logam yang mendorong lahirnya HiFi-GAN (Kumar dkk., 2019; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Benchmark GTX 1080 Ti (2.500 kHz), CPU (50 kHz), MOS VCTK 3,49 vs asli 4,19 vs GL 1,72, serta kelemahan MSD terhadap pola periodik halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada GPU GTX 1080 Ti, MelGAN berjalan di 2.500 kHz (10x lebih cepat dibanding alternatif tercepat saat itu), dan di CPU mencapai 50 kHz (&gt;25x lebih cepat) (Kumar dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada audio 22.050 Hz, throughput CPU 50 kHz menghasilkan RTF = 22.050 / 50.000 = 0,441 (sekitar 2,27 kali lebih cepat dari real-time pada CPU). Pada VCTK, MelGAN mencapai MOS 3,49 +- 0,09 dibanding Griffin-Lim 1,72 +- 0,07 dan audio asli 4,19 +- 0,08.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesenjangan 0,70 poin MOS antara MelGAN dan audio asli menunjukkan bahwa konvolusi 1D pada MSD masih kesulitan menangkap pola periodik halus yang berulang setiap T0 sampel (misalnya harmonik vokal pria dan wanita yang berbeda). Latihan: hitung RTF GPU MelGAN pada 24.000 Hz untuk throughput 2.500 kHz.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan lanjutan oleh HiFi-GAN diulas penuh pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjembatani langsung transisi arsitektural ke HiFi-GAN pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim MelGAN setara rekaman studio tanpa menguji dengan pembicara tak dikenal (unseen speakers) pada kalimat panjang bernada rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: HiFi-GAN: Multi-Period Discriminator dan Multi-Receptive Field Fusion</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah HiFi-GAN (Kong dkk., 2020), vocoder GAN standar industri yang berhasil mendekati kualitas rekaman asli sekaligus tetap efisien di CPU melalui MPD dan MRF.</p>
  <details>
  <summary><h3>A. Arsitektur generator dan modul Multi-Receptive Field Fusion (MRF)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara generator HiFi-GAN mengamati pola periodik berbagai panjang secara paralel melalui gabungan residual block.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar blok MRF dengan berbagai kernel (k_r) dan jadwal dilasi (D_r) serta menjelaskan konfigurasi V1, V2, dan V3 HiFi-GAN (Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Tiga varian model (V1 kualitas tertinggi, V2 paling ringan, V3 seimbang cepat), penjumlahan output residual block paralel, dan upsampling transposed convolution.</p>
  <h4>Definisi &amp; notasi</h4><p>MRF adalah modul di setelah setiap lapisan transposed convolution yang menjumlahkan keluaran dari beberapa blok residual paralel dengan ukuran kernel dan laju dilasi berbeda untuk menangkap pola periodik wicara yang bervariasi (Kong dkk., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasi utama HiFi-GAN V1: h_u = 512, k_u = [16, 16, 4, 4] (upsample [8, 8, 2, 2] = 256x), k_r = [3, 7, 11], D_r = [[1,3,5], [1,3,5], [1,3,5]]. Pada V2, h_u diperkecil drastis menjadi 128 untuk kecepatan CPU tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Varian kecil HiFi-GAN mampu menghasilkan sampel audio 13,4 kali lebih cepat dari real-time di CPU dengan kualitas sebanding model autoregresif (Kong dkk., 2020). Latihan: bandingkan jumlah saluran per tahap upsampling dari h_u = 512 (V1) menjadi 256 -&gt; 128 -&gt; 64 -&gt; 32 dibandingkan V2 yang dimulai dari 128.</p>
  <h4>Batas Cakupan</h4><p>Penyesuaian khusus untuk laju sampel 48 kHz (misalnya BigVGAN) hanya disinggung sebagai pengembangan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan langsung arsitektur generator MelGAN dari Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan konfigurasi kernel dan stride upsampling tidak cocok dengan hop length mel-spektrogram sehingga durasi gelombang hasil sintesis melenceng.</p>
  </details>
  <details>
  <summary><h3>B. Multi-Period Discriminator (MPD): reshaping 1D ke 2D berbasis periode prima</h3></summary>
  <p><strong>Catatan:</strong> Memahami inovasi terpenting HiFi-GAN dalam menangkap pola periodik tersembunyi melalui lima sub-diskriminator berperiode prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan operasi reshape vektor 1D panjang T menjadi matriks 2D berukuran (T/p) x p dan alasan memilih bilangan prima p = [2, 3, 5, 7, 11] (Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Konvolusi 2D hanya di sepanjang sumbu vertikal (kernel k x 1), penghindaran tumpang-tindih antar-sub-diskriminator berkat bilangan prima, dan komplementaritas terhadap MSD.</p>
  <h4>Definisi &amp; notasi</h4><p>MPD membagi gelombang 1D secara berkala setiap p sampel untuk membentuk matriks 2D setinggi T/p dan selebar p. Konvolusi 2D dengan kernel (k, 1) membandingkan sampel-sampel yang berjarak tepat kelipatan p tanpa mencampur sampel antar-kolom (Kong dkk., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Memilih lima periode prima p in (2, 3, 5, 7, 11) meminimalkan tumpang-tindih antar-sub-diskriminator sehingga setiap cabang menginspeksi pola periodik yang berbeda dan melengkapi pandangan global MSD.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk potongan audio latih T = 8.192 sampel dengan p = 5, padding ditambahkan 3 sampel sehingga panjang menjadi 8.195, lalu di-reshape menjadi matriks 2D berukuran 1.639 x 5. Latihan: hitung dimensi matriks 2D untuk T = 8.192 sampel pada p = 2, p = 3, dan p = 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diskriminator berbasis STFT kompleks (MR-STFTD) yang dipakai pada EnCodec secara mendalam (lihat Bab 16.A).</p>
  <h4>Keterkaitan</h4><p>Menjawab kelemahan periodisitas MSD MelGAN pada Bab 13.B dan menjadi bagian decoder VITS pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan periode genap/komposit seperti [2, 4, 6, 8] sehingga pola sampel yang diperiksa antar-diskriminator saling tumpang tindih dan kurang menyeluruh.</p>
  </details>
  <details>
  <summary><h3>C. Objektif gabungan: LSGAN, Feature Matching, dan Mel-Spectrogram Loss</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kombinasi tiga fungsi loss yang membuat pelatihan HiFi-GAN konvergen cepat sekaligus sangat jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan fungsi loss total Generator (L_Adv + lambda_fm L_FM + lambda_mel L_Mel) beserta nilai bobot standar Kong dkk. (2020).</p>
  <h4>Poin bahasan</h4><p>Penggunaan Least-Squares GAN (LSGAN) menggantikan hinge/BCE, feature matching L1 pada MPD+MSD, serta L1 mel-spectrogram loss berbobot lambda_mel = 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan Mel-Spectrogram Loss memaksa gelombang hasil sintesis G(s) ketika diekstraksi ulang mel-nya phi(G(s)) tetap setia terhadap spektrogram mel masukan s, menjaga kejelasan formant dan artikulasi (Kong dkk., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_G = L_Adv(G; D) + lambda_fm L_FM(G; D) + lambda_mel L_Mel(G), dengan L_Mel = E[||phi(x) - phi(G(s))||_1], lambda_fm = 2, dan lambda_mel = 45. Untuk LSGAN: L_Adv(D; G) = E[(D(x) - 1)^2 + D(G(s))^2].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila bobot lambda_mel = 45 dihapus, pelatihan tetap dapat belajar dari GAN loss namun lebih lambat mencapai keselarasan spektral dan rentan menghasilkan artikulasi yang agak samar. Latihan: jelaskan efek praktis bila lambda_mel dinaikkan ekstrem menjadi 500.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas loss diskriminator fase eksplisit tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi fungsi biaya baku yang diadopsi dalam pelatihan decoder VITS (Bab 15.D).</p>
  <h4>Kesalahan umum</h4><p>Menghitung L_Mel pada generator dan ground-truth memakai dua fungsi transformasi mel dengan f_max atau skala log berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Generalisasi ke pembicara tak dikenal (unseen speakers) dan fine-tuning GTA</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kemampuan HiFi-GAN bekerja sebagai vocoder universal lintas pembicara dan prosedur penyesuaian terhadap keluaran model akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang eksperimen pengujian unseen speakers dan menjelaskan langkah fine-tuning vocoder HiFi-GAN pada spektrogram prediksi (GTA) dari FastSpeech 2 atau Tacotron 2 (Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Pelatihan korpus multi-speaker (misalnya VCTK + LibriTTS), evaluasi jarak spektral pada pembicara baru, dan mitigasi kehalusan berlebih mel prediksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Generalisasi unseen speaker adalah kemampuan vocoder membalik spektrogram mel dari suara yang tidak pernah hadir dalam data latih tanpa kehilangan kejernihan atau menimbulkan warna suara metalik (Kong dkk., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur GTA fine-tuning: (1) mulai dari checkpoint HiFi-GAN pra-latih (misalnya 1 juta langkah pada mel asli); (2) turunkan learning rate (misalnya 2e-4 menjadi 5e-5); (3) lanjutkan pelatihan 50.000-100.000 langkah pada pasangan (mel prediksi model akustik, gelombang asli).</p>
  <h4>Contoh &amp; latihan</h4><p>Kim dkk. (2021) pada eksperimen VITS turut menerapkan fine-tuning HiFi-GAN hingga 100.000 langkah terhadap keluaran model tahap pertama untuk perbandingan yang adil terhadap model dua tahap. Latihan: susun daftar metrik evaluasi untuk membandingkan vocoder sebelum dan sesudah fine-tuning GTA.</p>
  <h4>Batas Cakupan</h4><p>Adaptasi suara satu pembicara baru (few-shot voice cloning) bukan fokus bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke strategi copy-synthesis Bab 6.E dan antarmuka FastSpeech 2 (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Melatih HiFi-GAN dari nol hanya dengan mel prediksi Tacotron 2 sejak langkah 0 sehingga konvergensi sangat lambat dan kualitas audio datar.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kualitas, kompromi V1/V2/V3, dan implementasi Inferensi CPU</h3></summary>
  <p><strong>Catatan:</strong> Menentukan varian HiFi-GAN yang tepat sesuai batas latensi CPU, memori, dan target kualitas MOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan efisiensi parameter, laju real-time CPU, dan skor MOS ketiga varian HiFi-GAN serta menerapkan remove_weight_norm saat ekspor inferensi (Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Fusing weight norm ke bobot konvolusi tunggal sebelum produksi, pemotongan tepi padding, dan benchmark 13,4x real-time pada CPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebelum diekspor ke produksi (ONNX/TorchScript), seluruh lapisan weight normalization pada HiFi-GAN wajib dilebur (remove_weight_norm) sehingga tidak ada perhitungan norma vektor g/||v|| berulang di setiap panggilan inferensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran waktu sintesis: pada skenario CPU ringan, bila RTF = 1 / 13,4 = 0,0746, maka 10 detik audio dapat dibangkitkan dalam sekitar 0,746 detik pada 1 thread CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika layanan asisten suara melayani 100 permintaan bersamaan per detik dengan rata-rata panjang respons 3 detik audio, diperlukan perencanaan kapasitas berbasis RTF terukur di beban produksi nyata. Latihan: hitung estimasi jumlah vCPU minimum jika tiap inti memiliki RTF = 0,10 dan target utilisasi CPU 70%.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kuantisasi INT8 dan TensorRT dibahas lebih lanjut di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup blok vocoder dua tahap (Bab 11-14) dan menjadi komponen decoder langsung pada VITS (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan model PyTorch HiFi-GAN di produksi tanpa melebur weight_norm dan tanpa torch.inference_mode(), yang membuang 20-35% latensi secara percuma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: VITS: Sintesis End-to-End dengan CVAE, Flow, dan Pembelajaran Adversarial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah VITS (Kim dkk., 2021), model single-stage yang menyatukan model akustik dan vocoder berbasis HiFi-GAN melalui Conditional Variational Autoencoder, Normalizing Flow, dan Monotonic Alignment Search.</p>
  <details>
  <summary><h3>A. Arsitektur keseluruhan CVAE VITS: posterior encoder, prior encoder, dan decoder</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran masing-masing blok pada pelatihan dibanding blok yang aktif saat inferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan aliran tensor VITS saat pelatihan (5 modul) dan inferensi (3 modul) beserta representasi laten z (Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Posterior encoder berbasis WaveNet non-kausal (input spektrogram linear), prior encoder Transformer + normalizing flow (input fonem IPA), decoder HiFi-GAN, diskriminator MPD+MSD, dan stochastic duration predictor.</p>
  <h4>Definisi &amp; notasi</h4><p>VITS adalah sistem TTS ujung-ke-ujung satu tahap yang memodelkan p(y | c) memakai Conditional Variational Autoencoder yang diperkuat normalizing flow dan pelatihan adversarial (Kim dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat pelatihan: posterior encoder mengkodekan spektrogram linear menjadi z ~ q_phi(z | x_lin), lalu decoder merekonstruksi potongan gelombang acak y_hat. Saat inferensi: posterior encoder dan diskriminator tidak dipakai; teks dipetakan oleh prior encoder + inverse flow f_theta^(-1) ke z lalu didekode langsung ke gelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>VITS menghilangkan celah distribusi mel dua tahap (mismatch) karena decoder langsung belajar dari ruang laten z yang terdistribusi konsisten dengan prior encoder. Latihan: gambar dua diagram blok terpisah (mode train vs mode eval) dan tandai modul mana yang dibuang saat ekspor produksi.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan varian VITS2 atau multilingual YourTTS hanya disebut sepintas sebagai perluasan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Normalizing Flow (Bab 12), HiFi-GAN (Bab 14), dan input fonem IPA (Bab 3.A).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan bobot posterior encoder dan diskriminator pada kontainer inferensi produksi sehingga ukuran file deployment membengkak tanpa fungsi.</p>
  </details>
  <details>
  <summary><h3>B. Normalizing flow pada ruang laten dan peningkatan ekspresivitas prior</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa distribusi prior Gaussian sederhana tidak cukup untuk memodelkan ucapan manusia yang kaya variasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan transformasi flow volume-preserving pada VITS dan menjelaskan pengaruh faktor suhu noise scale saat inferensi (Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Coupling layer berdeterminan Jacobian = 1, transformasi f_theta(z) ke distribusi prior p_theta(z | c), dan pengondisian global multi-speaker.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalizing flow pada VITS memperkaya prior faktorisasi Gaussian sederhana menjadi distribusi bersyarat yang jauh lebih ekspresif mengikuti aturan perubahan variabel (Kim dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_theta(z | c) = N(f_theta(z); mu_theta(c), sigma_theta(c)) x |det(df_theta / dz)|. Untuk kesederhanaan dan kestabilan, VITS memakai flow volume-preserving (tanpa faktor skala, determinan Jacobian = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat inferensi multi-speaker, embedding pembicara ditambahkan ke blok residual normalizing flow melalui global conditioning. Parameter noise_scale (misalnya 0,667) mengontrol variasi prosodi saat sampling z dari prior. Latihan: jelaskan efek praktis bila noise_scale diturunkan menjadi 0,0 vs dinaikkan menjadi 1,5.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus Jacobian umum telah dibahas pada Bab 12.A.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori flow Bab 12 ke penyatuan model akustik-vocoder di VITS.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan noise_scale pada sampling laten z dengan volume suara (loudness) pada gelombang keluaran.</p>
  </details>
  <details>
  <summary><h3>C. Monotonic Alignment Search (MAS) dan Stochastic Duration Predictor</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara VITS mempelajari keselarasan teks-audio secara internal tanpa bergantung pada forced aligner eksternal seperti MFA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan algoritma pemrograman dinamis MAS untuk menemukan alignment monotonik optimal serta cara kerja Stochastic Duration Predictor berbasis neural spline flow (Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Pemaksimalan ELBO terhadap alignment A*, token blank di antara fonem IPA, serta pembangkitan variasi durasi berbeda dari satu teks yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>MAS mencari keselarasan monotonik dan surjektif A* yang memaksimalkan log-likelihood representasi laten z terhadap prior N(mu_i, sigma_i). Stochastic Duration Predictor adalah model flow yang belajar distribusi durasi fonem secara probabilistik (Kim dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>A* = argmax_A sum_(j=1)^(T_y) log N(f_theta(z_j); mu_(A(j)), sigma_(A(j))). Selama pelatihan, hanya MAS yang dijalankan tanpa gradien untuk mendapatkan target durasi bulat d_i yang kemudian menjadi acuan Stochastic Duration Predictor.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari durasi deterministik FastSpeech 2 yang selalu menghasilkan panjang sama untuk teks identik, Stochastic Duration Predictor VITS dapat menghasilkan beberapa irama pengucapan alami berbeda saat disampel berulang. Parameter noise_scale_w mengatur keragaman durasi tersebut. Latihan: sebutkan dua keuntungan tidak diperlukannya MFA eksternal saat membangun TTS untuk bahasa daerah berdaya sumber rendah.</p>
  <h4>Batas Cakupan</h4><p>Teori lengkap neural spline flows hanya dirujuk pada makalah Kim dkk. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif elegan terhadap alignment MFA yang dibahas pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan penyisipan token blank di antara fonem IPA saat menyiapkan data latih VITS sehingga konvergensi MAS menjadi jauh lebih lambat atau tidak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi loss total VITS dan teknik windowed generator training</h3></summary>
  <p><strong>Catatan:</strong> Mengurai seluruh komponen fungsi objektif VITS serta trik pemotongan jendela acak agar decoder HiFi-GAN muat dalam VRAM GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan kelima suku loss VITS (L_recon, L_kl, L_dur, L_adv, L_fm) dan menjelaskan mekanisme sliced latent segment training (Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>L1 loss pada mel-spektrogram yang direkonstruksi dari gelombang, KL divergence antara posterior dan prior, negative log-likelihood durasi, serta loss adversarial HiFi-GAN.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus objektif total VITS: L_vae = L_recon + L_kl + L_dur + L_adv(G) + L_fm(G) (Kim dkk., 2021). L_recon menggunakan jarak L1 pada mel-spektrogram hasil sintesis dibandingkan mel asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar pelatihan end-to-end tetap hemat memori GPU, decoder hanya memproses potongan segmen acak z_slice berdurasi tetap (misalnya 32 bingkai = 32 x 256 = 8.192 sampel audio ~0,37 detik pada 22.050 Hz), bukan seluruh kalimat penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_s = 22.050 Hz dan hop = 256, jendela 32 bingkai hanya memakan sekitar 1/15 ukuran aktivasi dibandingkan kalimat 5,5 detik penuh, memungkinkan batch size lebih besar pada satu GPU. Latihan: hitung jumlah sampel gelombang untuk segmen 40 bingkai pada hop = 300.</p>
  <h4>Batas Cakupan</h4><p>Detail jadwal learning rate optimizer AdamW standar dibahas secara ringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan loss GAN HiFi-GAN dari Bab 14.C ke dalam kerangka VAE.</p>
  <h4>Kesalahan umum</h4><p>Menghitung loss rekonstruksi langsung memakai MSE/L1 di domain gelombang mentah (raw sample-to-sample) alih-alih domain mel-spektrogram, yang merusak stabilitas pelatihan fase.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi MOS VITS, perbandingan dua tahap, dan kesiapan produksi</h3></summary>
  <p><strong>Catatan:</strong> Menilai bukti pencapaian kualitas MOS VITS pada korpus LJSpeech dan merumuskan panduan kapan memilih VITS vs FastSpeech 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan keunggulan dan keterbatasan VITS (single-stage, tidak perlu MFA, MOS tinggi) terhadap FastSpeech 2 + HiFi-GAN (kontrol pitch/energi manual eksplisit).</p>
  <h4>Poin bahasan</h4><p>MOS sebanding rekaman asli pada LJSpeech, kecepatan inferensi tinggi paralel, serta keterbatasan kontrol eksplisit pitch/energi per kata tanpa modifikasi tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada dataset single-speaker LJSpeech, VITS mengungguli sistem TTS publik terbaik sebelumnya dan mencapai skor MOS yang sebanding dengan rekaman ground truth (Kim dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah pemilihan: pilih VITS untuk naturalitas puncak, kecepatan pelatihan satu tahap, dan kemudahan ekspansi bahasa baru tanpa aligner eksternal. Pilih FastSpeech 2 + HiFi-GAN jika aplikasi menuntut kontrol presisi per-fonem atas kontur F0 dan energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam produk dubbing kreatif yang butuh suntingan manual tinggi-nada per suku kata di antarmuka web, arsitektur dua tahap dengan Variance Adaptor eksplisit tetap lebih mudah dimodifikasi ketimbang ruang laten VITS. Latihan: tentukan pilihan arsitektur terbaik untuk 3 kasus bisnis nyata.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi perseptual formal antar-model diulas lengkap pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup paradigma CVAE end-to-end dan mengantarkan evolusi terbaru menuju model bahasa kodek di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan VITS tanpa melakukan normalisasi teks &amp; transkripsi fonem yang rapi, berharap kemampuan end-to-end otomatis memperbaiki kesalahan singkatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Neural Audio Codec dan Model Bahasa Kodek untuk Zero-Shot TTS (EnCodec &amp; VALL-E)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pergeseran paradigma terbaru yang memperlakukan sintesis wicara sebagai pemodelan bahasa bersyarat di atas token audio diskret hasil kompresi kodek neural.</p>
  <details>
  <summary><h3>A. Arsitektur EnCodec: encoder, RVQ, decoder, dan diskriminator STFT</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara jaringan kompresi audio neural mengubah gelombang kontinu 24 kHz menjadi matriks token diskret ber-laju bit rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alur Encoder -&gt; Residual Vector Quantization (RVQ) -&gt; Decoder pada EnCodec serta menghitung laju bit (bps) dari jumlah codebook dan laju bingkai (Défossez dkk., 2022).</p>
  <h4>Poin bahasan</h4><p>Dukungan audio mono 24 kHz dan stereo 48 kHz, pemodelan real-time, RVQ bertingkat kasar-ke-halus, serta diskriminator multi-scale STFT.</p>
  <h4>Definisi &amp; notasi</h4><p>EnCodec adalah neural audio codec real-time berfidelitas tinggi yang memadatkan audio menjadi urutan kode diskret berjenjang menggunakan Residual Vector Quantization (RVQ) (Défossez dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada RVQ dengan N_q codebook masing-masing berukuran K = 1.024 entri (10 bit per kode) dan laju bingkai f_r (Hz), laju bit adalah R = f_r x N_q x log_2(K) bit per detik. Contoh: f_r = 75 Hz, N_q = 8 -&gt; R = 75 x 8 x 10 = 6.000 bps (6 kbps).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N_q = 2 codebook, EnCodec hanya memakai 1,5 kbps (cukup untuk inteligibilitas dasar wicara), sedangkan N_q = 8 pada 6 kbps menangkap timbre dan akustik ruang jauh lebih utuh. Latihan: hitung laju bit untuk N_q = 4 dan N_q = 16 pada f_r = 75 Hz dengan ukuran codebook 1.024.</p>
  <h4>Batas Cakupan</h4><p>Kompresi audio tradisional seperti MP3/AAC/Opus telah dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi tokenizer audio utama bagi model bahasa kodek zero-shot TTS seperti VALL-E (16.B-16.C).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan token kodek pertama (coarse) dengan token terakhir (fine residual); kesalahan pada level pertama berdampak fatal pada isi kata dan nada, sedangkan level atas hanya menyangkut tekstur halus.</p>
  </details>
  <details>
  <summary><h3>B. VALL-E: memformulasikan zero-shot TTS sebagai conditional language modeling</h3></summary>
  <p><strong>Catatan:</strong> Membedah cara VALL-E menyintesis suara pembicara baru hanya dari cuplikan audio referensi 3 detik tanpa fine-tuning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan struktur dua tahap Autoregressive (AR) untuk kode pertama dan Non-Autoregressive (NAR) untuk kode residual 2 sampai 8 pada VALL-E (Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>In-context learning berbasis prompt akustik 3 detik, pelestarian emosi dan akustik ruangan, serta penggabungan token fonem + token kodek.</p>
  <h4>Definisi &amp; notasi</h4><p>VALL-E adalah model bahasa kodek neural yang dilatih pada 60.000 jam data wicara bahasa Inggris untuk melakukan zero-shot TTS menggunakan prompt akustik singkat (sekitar 3 detik) sebagai konteks (Wang dkk., 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap AR memprediksi token kuantisasi pertama secara berurutan: p(c_(:,1) | x, c_prompt). Tahap NAR kemudian memprediksi level residual j = 2..8 secara paralel untuk seluruh bingkai waktu: p(c_(:,j) | x, c_prompt, c_(:,&lt;j)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan 5 detik audio baru (375 bingkai pada 75 Hz), model AR hanya melakukan 375 langkah berurutan untuk kode level 1, sedangkan 7 level residual sisanya (2.625 token) dibangkitkan secara paralel oleh 7 langkah model NAR. Latihan: bandingkan jumlah langkah sekuensial VALL-E (375) vs WaveNet 24 kHz (120.000) untuk audio 5 detik.</p>
  <h4>Batas Cakupan</h4><p>Pelatihan ulang VALL-E dari nol membutuhkan sumber daya komputasi skala sangat besar yang melampaui cakupan laboratorium kecil.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan konsep kompresi EnCodec (16.A) dengan kemampuan kloning suara yang dulu hanya mungkin via adaptasi pembicara mahal.</p>
  <h4>Kesalahan umum</h4><p>Mengira prompting 3 detik selalu sempurna pada audio referensi bising; VALL-E justru turut meniru kebisingan dan gema lingkungan dari prompt tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Pelestarian emosi, lingkungan akustik, dan in-context prompting</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana panjang, kebersihan, dan kecocokan gaya prompt akustik memengaruhi hasil zero-shot TTS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun pedoman kurasi prompt audio 3-10 detik agar hasil kloning zero-shot bersih dari gema, suara latar, maupun perubahan emosi tak diinginkan (Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Transkrip prompt yang harus selaras persis dengan audio prompt, peran suhu sampling/top-k/repetition penalty, dan pencegahan kebocoran kata prompt.</p>
  <h4>Definisi &amp; notasi</h4><p>In-context learning pada TTS bekerja dengan menyambungkan [fonem prompt + fonem target] di sisi teks dan mengondisikan pembangkitan pada [token audio prompt] di sisi akustik sehingga model melanjutkan suara pembicara secara mulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kurasi prompt berkualitas: (1) pastikan SNR tinggi (&gt; 25 dB) dan bebas musik latar; (2) potong tepat pada batas hening antar-kalimat; (3) pastikan teks transkrip prompt 100% cocok dengan ucapan di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika prompt berisi 3 detik suara di dalam ruangan bergema (reverb tinggi), VALL-E akan meneruskan sifat gema ruangan itu pada seluruh paragraf sintesis berikutnya (Wang dkk., 2023). Latihan: buat checklist verifikasi kualitas 5 poin sebelum menerima rekaman suara sampel dari pengguna.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum dan etika persetujuan pemilik suara dibahas penuh pada Bab 20.D.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan kontrol ekspresi otomatis dibandingkan pendekatan style token manual (Bab 4.D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan teks prompt yang tidak cocok dengan audio prompt 3 detik sehingga model kehilangan keselarasan awal dan melafalkan potongan suku kata asing.</p>
  </details>
  <details>
  <summary><h3>D. Risiko halusinasi, pengulangan, dan kestabilan decoding token diskret</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mode kegagalan khas model bahasa TTS autoregresif dan teknik mitigasi saat inferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis artefak khas model kodek AR (kata terlewat, repetisi, jeda hening panjang tak berujung) serta menerapkan top-p sampling, temperature, dan pengecekan ASR ulang (Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Stochastic sampling vs greedy decoding, masalah salah baca pada angka/kata panjang, dan verifikasi WER otomatis menggunakan ASR (Buku 31).</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari FastSpeech 2 yang memakai Length Regulator deterministik, tahap AR pada model kodek rentan mengalami akumulasi galat sampling yang memicu pengulangan kalimat atau kata hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pipeline kontrol mutu otomatis (reranking): bangkitkan N = 3 kandidat audio per kalimat -&gt; transkripsikan ketiganya dengan ASR ringan (misalnya Whisper dari Buku 31) -&gt; hitung WER terhadap teks asli -&gt; pilih kandidat dengan WER terendah dan durasi paling wajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kandidat ke-1 memiliki WER = 12% akibat satu kata terlewat dan kandidat ke-2 memiliki WER = 0%, seleksi otomatis memangkas risiko cacat produksi secara drastis. Latihan: hitung rasio penambahan biaya komputasi bila reranking dijalankan pada N = 3 kandidat.</p>
  <h4>Batas Cakupan</h4><p>Detail arsitektur ASR Whisper tidak diulang karena dibahas tuntas di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan evaluasi antar-buku (Buku 31 ASR sebagai evaluator objektif Buku 32 TTS).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan greedy decoding (temperature = 0) pada model kodek AR, yang sering menjebak model dalam loop pengulangan token hening atau bunyi sengau.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi: model kodek zero-shot vs pipeline klasik/VITS</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi praktis EnCodec/VALL-E dibandingkan FastSpeech 2 dan VITS dalam skenario produk nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan proyek membutuhkan model bahasa kodek zero-shot dan kapan model kompak seperti FastSpeech 2 atau VITS justru lebih unggul secara biaya, stabilitas, dan latensi (Ren dkk., 2021; Kim dkk., 2021; Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Komparasi kebutuhan data (60.000 jam vs 20 jam), latensi server, determinisme durasi, ukuran model, dan risiko halusinasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model kodek zero-shot unggul mutlak pada fleksibilitas adaptasi suara instan dan ekspresi spontan, tetapi membawa biaya inferensi GPU lebih tinggi dan ketidakpastian halusinasi lebih besar dibanding model non-autoregresif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pemilihan praktis: gunakan FastSpeech 2 / VITS bila layanan memakai 1-10 suara merek tetap, menuntut latensi CPU/edge sangat rendah, dan mewajibkan 0% halusinasi. Gunakan model kodek zero-shot bila produk membutuhkan personalisasi suara instan dari sampel pengguna.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aplikasi pembaca layar aksesibilitas real-time, kecepatan deterministik dan stabilitas 100% tanpa halusinasi lebih utama daripada kemampuan meniru gaya suara aktor film. Latihan: petakan 4 produk nyata ke arsitektur TTS paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi perbandingan kualitas objektif/subjektif dijelaskan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan seluruh keluarga arsitektur TTS (Bab 5-16) dan membuka blok evaluasi &amp; produksi (Bab 17-20).</p>
  <h4>Kesalahan umum</h4><p>Mengikuti tren terbaru dengan memaksakan model zero-shot raksasa untuk tugas pembacaan notifikasi singkat 3 kata yang seharusnya memakai TTS kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Evaluasi Kualitas TTS: MOS ITU-T P.800.1, RTF, dan Metrik Objektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metodologi evaluasi suara sintetis secara sahih, mulai dari protokol uji dengar subjektif standar ITU-T P.800/P.800.1 hingga metrik objektif akustik, inteligibilitas ASR, dan kinerja latensi sistem.</p>
  <details>
  <summary><h3>A. Terminologi MOS ITU-T P.800.1: MOS-LQS vs MOS-LQO dan skala ACR</h3></summary>
  <p><strong>Catatan:</strong> Memahami definisi resmi Mean Opinion Score (MOS) dan perbedaan skor subjektif manusia vs skor prediksi model objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan notasi MOS-LQS dan MOS-LQO beserta akhiran bandwidth (N/W/S/F) sesuai rekomendasi resmi ITU-T P.800.1 serta merancang uji ACR 5 poin (ITU-T, 2016).</p>
  <h4>Poin bahasan</h4><p>Skala Absolute Category Rating 1 (Bad) sampai 5 (Excellent), terminologi bandwidth narrowband/wideband/super-wideband/fullband, dan interval kepercayaan 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>MOS-LQS (Listening Quality Subjective) adalah rata-rata aritmetika penilaian manusia dalam uji laboratorium skala 5-poin ACR. MOS-LQO (Listening Quality Objective) adalah nilai yang diprediksi model objektif tanpa penilai manusia langsung (ITU-T, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasi standar interval kepercayaan 95%: CI_95 = t_(0,975, n-1) x (s / sqrt(n)), dengan s simpangan baku skor dan n jumlah total penilaian. Laporkan selalu MOS +- CI_95 bersama jumlah penilai dan kalimat uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pelaporan yang benar mengikuti standar literatur: 'MOS 4,526 +- 0,066 (CI 95%)' (Shen dkk., 2018). Apabila dua sistem memiliki MOS 4,32 +- 0,10 dan 4,26 +- 0,10, rentang keduanya saling bertumpuk sehingga tidak boleh diklaim berbeda signifikan tanpa uji statistik berpasangan. Latihan: hitung CI 95% kasar untuk n = 100 penilaian dengan s = 0,65 (sekitar +- 0,129).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode uji kualitas interaktif dua arah percakapan telepon penuh (conversational MOS).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan seluruh perbandingan model pada Bab 1, 8, 9, 10, 13, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka MOS dari dua makalah berbeda yang memakai kelompok penilai, bahasa, dan rekaman referensi (anchor) yang berlainan seolah-olah berada pada skala mutlak identik.</p>
  </details>
  <details>
  <summary><h3>B. Uji perbandingan ABX, MUSHRA, dan CMOS untuk perbedaan tipis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan desain uji pendengaran berpasangan ketika dua model TTS sudah sama-sama berkualitas tinggi mendekati rekaman asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara uji ACR/MOS, CMOS (Comparative MOS), atau MUSHRA serta menganalisis skor preferensi penilai manusia.</p>
  <h4>Poin bahasan</h4><p>Skala CMOS (-3 sampai +3), keuntungan evaluasi buta (blind) dan pengacakan urutan sampel, serta penyertaan hidden anchor dan hidden reference.</p>
  <h4>Definisi &amp; notasi</h4><p>CMOS meminta penilai membandingkan langsung dua audio A dan B secara berpasangan dalam skala -3 (A jauh lebih baik) hingga +3 (B jauh lebih baik), sehingga jauh lebih peka menangkap perbedaan tipis dibandingkan skor ACR terpisah (Ren dkk., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pengujian CMOS teracak, tukar posisi A/B secara seimbang 50:50 untuk menghilangkan bias posisi. Jika nilai rata-rata CMOS != 0 dan interval kepercayaannya tidak melewati nol, salah satu sistem unggul signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ablasi energi FastSpeech 2, perbedaan yang terlalu halus untuk ACR tetap terukur jelas sebagai -0,040 CMOS pada FastSpeech 2 dan -0,160 CMOS pada FastSpeech 2s (Ren dkk., 2021). Latihan: rancang protokol uji CMOS 20 kalimat untuk membandingkan HiFi-GAN sebelum dan sesudah fine-tuning GTA.</p>
  <h4>Batas Cakupan</h4><p>Desain kuesioner psikometri umum dibahas di bidang Psikologi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi ACR MOS pada 17.A untuk pengambilan keputusan rilis model.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan nama model pada antarmuka penilai (tidak blind) atau tidak menyertakan audio referensi asli sebagai jangkar kontrol kualitas penilai.</p>
  </details>
  <details>
  <summary><h3>C. Metrik objektif akustik: MCD, F0 RMSE, dan error durasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak kuantitatif otomatis antara audio sintetis dan audio referensi saat iterasi cepat selama pengembangan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan rumus Mel-Cepstral Distortion (MCD) dan F0 RMSE beserta batasan korelasinya dengan persepsi manusia (Taylor, 2009; Jurafsky &amp; Martin, 2025).</p>
  <h4>Poin bahasan</h4><p>Kebutuhan penyelarasan waktu (DTW) sebelum perhitungan bila panjang prediksi berbeda, satuan dB untuk MCD, dan metrik voiced/unvoiced error rate.</p>
  <h4>Definisi &amp; notasi</h4><p>MCD mengukur jarak Euclidean antara vektor Mel-Cepstral Coefficient (MFCC/MCEP) dari audio sintetis dan rekaman asli (biasanya dimensi 1 sampai 13 atau 24 tanpa c_0). Semakin kecil nilai MCD (dB), semakin dekat amplop spektralnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>MCD = (10 / ln 10) x sqrt(2 x sum_(d=1)^D (c_d^(gt) - c_d^(pred))^2). Jika durasi prediksi dan asli berbeda, terapkan Dynamic Time Warping (DTW) terlebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Metrik objektif sangat berguna untuk regresi otomatis setiap malam selama eksperimen hiperparameter, tetapi tidak mampu menggantikan telinga manusia sepenuhnya karena sinyal yang agak tergeser fase dapat tetap terdengar alami meski nilai jarak spektralnya naik. Latihan: jelaskan mengapa dua model dengan MCD sama persis dapat memiliki skor MOS yang berbeda 0,5 poin.</p>
  <h4>Batas Cakupan</h4><p>Detail pemrograman DTW umum mengacu ke pustaka algoritme standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan otomatis dari uji MOS manusia (17.A) untuk melacak progres pelatihan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu model lebih alami hanya karena nilai MCD turun 0,2 dB tanpa pernah mendengarkan audio hasil sintesisnya.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi inteligibilitas melalui WER ASR dan kemiripan pembicara</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan model ASR (Buku 31) dan encoder pembicara untuk mengukur ketepatan kata yang diucapkan serta konsistensi timbre.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun pipeline evaluasi otomatis berbasis WER/CER ASR serta cosine similarity embedding pembicara (speaker similarity) untuk model multi-speaker atau zero-shot (Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Perbedaan WER inteligibilitas vs kesalahan pengenal ASR, normalisasi teks sebelum WER, dan penggunaan cosine similarity vektor x-vector/d-vector.</p>
  <h4>Definisi &amp; notasi</h4><p>WER-TTS mengukur seberapa akurat sistem ASR pra-latih dapat mentranskripsikan kembali audio yang dibangkitkan TTS terhadap teks masukan awal. Speaker similarity mengukur kedekatan kosinus antara vektor identitas audio referensi dan audio sintetis.</p>
  <h4>Rumus &amp; prosedur</h4><p>cos(u, v) = (u . v) / (||u|| x ||v||), berada pada rentang [-1, 1] (nilai mendekati 1 menandakan kemiripan timbre tinggi). Bandingkan selalu WER TTS terhadap WER rekaman asli pada korpus yang sama sebagai baseline galat ASR.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ASR mencatat WER 2,1% pada rekaman manusia asli dan 2,5% pada keluaran TTS, selisih inteligibilitas murninya hanya 0,4%. Namun jika TTS melompati kata, WER langsung melonjak ke &gt;10%. Latihan: buat skrip logika keputusan otomatis untuk menandai kalimat gagal pada batch 500 uji sintesis.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi arsitektur internal model ASR berada pada Buku 31.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan langsung teknologi Buku 31 (ASR Whisper) sebagai penjamin mutu otomatis Buku 32 (TTS).</p>
  <h4>Kesalahan umum</h4><p>Menguji kemiripan pembicara memakai embedding dari model latih yang sama dengan generator TTS, yang rentan menghasilkan skor bias tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Metrik sistem produksi: RTF, Time-to-First-Byte (TTFB), dan throughput</h3></summary>
  <p><strong>Catatan:</strong> Menilai performa komputasi end-to-end agar layanan TTS memenuhi target respons interaktif pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengukur dan melaporkan RTF (Real-Time Factor), TTFB, persentil latensi P95/P99, serta penggunaan memori puncak untuk CPU dan GPU (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Pemisahan waktu front-end, model akustik, vocoder, serta waktu transfer jaringan; pengukuran warmup dan ukuran batch 1 vs batch besar.</p>
  <h4>Definisi &amp; notasi</h4><p>RTF = T_komputasi / T_audio. TTFB (Time-to-First-Byte) adalah selang waktu dari permintaan teks diterima hingga potongan pertama audio siap diputar pengguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar sistem dapat memutar audio tanpa terputus (buffer underrun), syarat wajib streaming adalah RTF &lt; 1,0 (ideal produksi RTF &lt;= 0,25 pada beban P95). Contoh pada V100: FastSpeech 2 mencatat RTF 0,0195 (Ren dkk., 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kalimat sepanjang 6 detik, jika front-end butuh 10 ms, model akustik 25 ms, dan vocoder 85 ms, total waktu komputasi = 120 ms, sehingga RTF = 0,12 / 6 = 0,02. Jika sistem streaming mengirim 1 kalimat pertama berdurasi 1,5 detik lebih dulu, TTFB turun drastis. Latihan: hitung batas atas RTF total untuk target TTFB &lt; 300 ms pada potongan pertama 1,2 detik.</p>
  <h4>Batas Cakupan</h4><p>Monitoring infrastruktur cloud umum seperti Prometheus/Grafana tidak dibahas terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar keputusan optimasi streaming dan kuantisasi pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengukur RTF hanya dengan satu nilai rata-rata tanpa menyertakan latensi P95/P99 sehingga lonjakan antrean pada kalimat panjang tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Korpus Audio TTS, Pra-pemrosesan, Penyelarasan Paksa, dan Pelatihan Stabil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rekayasa data suara berkualitas studio, pembersihan rekaman, penyelarasan fonem dengan Montreal Forced Aligner (MFA), dan disiplin pelatihan model akustik maupun vocoder.</p>
  <details>
  <summary><h3>A. Persyaratan kualitas rekaman korpus TTS dan pemangkasan hening</h3></summary>
  <p><strong>Catatan:</strong> Menentukan spesifikasi akustik studio agar suara sintetis bebas gema, desis latar, dan variasi kenyaringan tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun spesifikasi teknis perekaman korpus TTS (SNR, RT60, format PCM, konsistensi jarak mikrofon) serta menerapkan pemangkasan hening terkontrol di awal/akhir ujaran.</p>
  <h4>Poin bahasan</h4><p>Laju sampel 22.050/24.000/48.000 Hz, 16/24-bit mono PCM WAV, batas gema ruang, normalisasi loudness, dan bahaya pemotongan terlalu rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari korpus ASR yang justru butuh variasi derau latar agar tahan banting (Buku 31), korpus TTS menuntut audio studio bersih (SNR &gt; 35-40 dB, gema minimal) karena model akan meniru seluruh artefak ruangan yang ada di data latih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target durasi per klip idealnya 2 hingga 12 detik dengan jeda hening depan/belakang rapi sekitar 50 hingga 150 ms (jangan 0 ms agar awal konsonan letup tidak terpotong).</p>
  <h4>Contoh &amp; latihan</h4><p>Dataset publik terkenal LJSpeech berisi sekitar 24 jam rekaman suara satu pembicara wanita pada 22.050 Hz, 16-bit PCM mono yang menjadi acuan FastSpeech 2, HiFi-GAN, dan VITS (Ren dkk., 2021; Kong dkk., 2020; Kim dkk., 2021). Latihan: rancang checklist audit otomatis 5 syarat untuk memfilter 10.000 file WAV mentah.</p>
  <h4>Batas Cakupan</h4><p>Akustik arsitektur studio fisik dan teknik pemasangan mikrofon DAW dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas atas kualitas yang dapat dicapai model Bab 8 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data rekaman panggilan telepon atau podcast bergema berat untuk melatih vocoder TTS baru dengan harapan model akan otomatis membersihkan suaranya.</p>
  </details>
  <details>
  <summary><h3>B. Penyelarasan teks-audio dan kurasi transkrip verbatim</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap kata dan bunyi napas atau koreksi ucapan di audio sesuai persis dengan teks transkrip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang prosedur validasi kesesuaian transkrip menggunakan ASR sebagai cross-check otomatis serta menormalisasi tanda baca untuk menjaga konsistensi jeda (Ren dkk., 2021; Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Deteksi klip salah baca, pembuangan jeda hening abnormal &gt; 1 detik di tengah kalimat, serta penyeragaman penulisan angka/singkatan ke bentuk lisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pelatihan TTS, bahkan 1-2% kesalahan transkrip (misalnya kata diucapkan berbeda dari teks) dapat merusak kestabilan atensi Tacotron 2 dan merusak estimasi durasi pada FastSpeech 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit otomatis: jalankan ASR (Buku 31) pada seluruh klip korpus -&gt; hitung CER/WER antara teks asli dan hasil transkripsi -&gt; tinjau manual atau buang klip dengan WER &gt; 10-15% (misalnya akibat batuk, salah baca, atau pemotongan gagal).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk korpus 12.000 klip (~20 jam), apabila 3% klip (360 klip) gagal melewati ambang audit dan dibuang, kualitas konvergensi atensi meningkat nyata meskipun total durasi berkurang ~36 menit. Latihan: susun kebijakan pembersihan untuk klip yang mengandung bunyi napas keras di awal kalimat.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan data transkripsi linguistik lapangan di luar alur rekayasa TTS.</p>
  <h4>Keterkaitan</h4><p>Menjamin input bersih untuk tahap normalisasi (Bab 2), G2P (Bab 3), dan forced alignment (18.C).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan angka mentah seperti '1998' tetap berada di teks latih alih-alih diekspansi menjadi bentuk lisan yang benar-benar diucapkan pembicara.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi durasi fonem memakai Montreal Forced Aligner (MFA)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alur kerja ekstraksi batas waktu setiap fonem dalam format TextGrid sebagai target latih model non-autoregresif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan tahapan pelatihan/penyelarasan model akustik MFA untuk menghasilkan durasi bingkai fonem bulat yang selaras dengan hop length mel-spektrogram (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Format input pasangan WAV + file transkrip + kamus pelafalan, konversi batas waktu detik TextGrid ke indeks bingkai mel bulat, serta penanganan error OOV.</p>
  <h4>Definisi &amp; notasi</h4><p>Forced alignment adalah proses mencocokkan urutan fonem yang sudah diketahui teksnya terhadap gelombang audio untuk memperoleh stempel waktu mulai dan selesai tiap fonem secara eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah fonem berdurasi [t_mulai, t_selesai] detik, jumlah bingkai mel adalah d_i = round(t_selesai x f_s / H) - round(t_mulai x f_s / H). Pastikan jumlah sum(d_i) tepat sama dengan panjang bingkai T_f spektrogram mel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_s = 22.050 Hz dan H = 256, fonem vokal /a/ dari t = 0,200 s hingga 0,350 s memiliki d = round(0,350 x 86,133) - round(0,200 x 86,133) = 30 - 17 = 13 bingkai mel. Latihan: jelaskan cara menangani selisih +-1 bingkai akibat pembulatan pada akhir klip (tambahkan atau kurangi pada token sil terakhir).</p>
  <h4>Batas Cakupan</h4><p>Teori pelatihan HMM-GMM internal Kaldi/MFA dibahas pada konteks ASR di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menyediakan target durasi ground-truth yang dibutuhkan langsung oleh Bab 10.B dan 10.D (FastSpeech 2).</p>
  <h4>Kesalahan umum</h4><p>Menyelaraskan durasi memakai pembagian rata karakter per total durasi audio alih-alih forced aligner, yang langsung menghancurkan akurasi batas fonem.</p>
  </details>
  <details>
  <summary><h3>D. Disiplin pelatihan: split train/val/test, batching berdasar panjang, dan mixed precision</h3></summary>
  <p><strong>Catatan:</strong> Mengatur proses pelatihan model TTS agar efisien memori GPU dan terbebas dari kebocoran data evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan length-bucketed batching, mixed precision FP16/BF16, serta pemisahan train/val/test yang bebas kebocoran teks atau pembicara (sesuai tujuan uji) (Ren dkk., 2021; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Pengurangan padding boros melalui bucket sorting, penyeimbangan VRAM dengan gradient accumulation, dan jadwal peluruhan learning rate (exponential decay).</p>
  <h4>Definisi &amp; notasi</h4><p>Length-bucketed batching mengelompokkan klip berdurasi hampir sama dalam satu batch sehingga porsi padding nol yang harus dihitung oleh model Transformer/LSTM berkurang drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika satu batch acak berisi 1 klip berdurasi 12 detik dan 15 klip berdurasi 3 detik, 15 klip pendek mengalami padding sebesar 75% (total komputasi sia-sia = 15 x 9 / (16 x 12) = 70,3%). Mengelompokkan klip serupa memangkas padding di bawah 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan presisi BF16 bila GPU mendukung karena memiliki rentang eksponen sama dengan FP32 sehingga jauh lebih jarang mengalami overflow loss NaN pada kalkulasi log-mel dan STFT dibandingkan FP16 biasa. Latihan: rancang strategi pemisahan 10.000 klip menjadi train/val/test untuk evaluasi pembicara baru vs kalimat baru.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi pelatihan terdistribusi multi-node skala superkomputer di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Mengamankan keandalan pelatihan bagi arsitektur Bab 9, 10, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batch size acak tanpa pengurutan panjang sehingga 70% waktu komputasi GPU terbuang untuk memproses bingkai padding hening.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan konvergensi, diagnosis loss NaN, dan pemilihan checkpoint</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol pemeriksaan audio berkala agar pelatihan tidak salah berhenti pada checkpoint yang terdengar buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali tanda pelatihan sehat (loss kurva, alignment diagonal, sampel audio berkala) dan memperbaiki kasus ledakan gradien atau mode collapse pada GAN (Kong dkk., 2020; Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Gradient clipping (norm 1,0), pemantauan audio tetap 5 kalimat evaluasi setiap 10.000 langkah, dan penanganan diskriminator GAN yang terlalu dominan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pelatihan vocoder GAN (MelGAN/HiFi-GAN), nilai loss generator yang naik bukan selalu tanda gagal; apabila diskriminator terlalu kuat sehingga loss diskriminator mendekati nol, generator kehilangan sinyal gradien berguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik: selalu simpan dan dengarkan audio dari 5 kalimat validasi tetap setiap N langkah bersama plot spektrogram perbandingan (GT vs Pred). Untuk model akustik autoregresif, pantau ketajaman diagonal matriks atensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pelatihan VITS menunjukkan nilai NaN pada langkah ke-500, penyebab paling umum adalah pembagian dengan simpangan baku sangat kecil pada distribusi Gaussian/flow atau laju belajar awal terlalu tinggi tanpa warmup. Latihan: susun daftar 4 tindakan cepat ketika loss diskriminator HiFi-GAN jatuh konstan di angka 0,00.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hyperparameter tuning otomatis skala besar seperti Optuna.</p>
  <h4>Keterkaitan</h4><p>Menutup rekayasa data &amp; pelatihan sebelum melangkah ke optimasi deployment di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat grafik loss skalar dan memilih checkpoint terakhir semata tanpa pernah melakukan uji dengar sampel audio pada kalimat panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Deployment Produksi: Streaming, Kuantisasi, Latensi, dan Optimasi Edge</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada pemindahan model TTS dari lingkungan eksperimen PyTorch ke sistem produksi berlatensi rendah, baik di server cloud maupun perangkat edge/seluler.</p>
  <details>
  <summary><h3>A. Arsitektur streaming chunked TTS dan pengurangan TTFB</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memulai pemutaran suara sejak kata pertama selesai disintesis tanpa menunggu seluruh paragraf selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pipeline streaming berbasis kalimat/klausa dengan lookahead buffer serta crossfade untuk menghilangkan bunyi klik di sambungan potongan audio (Ren dkk., 2021; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Pemecahan teks ke potongan pertama pendek (frasa awal) dan potongan berikutnya panjang, antrean audio asinkron, serta teknik overlap-add crossfade 10-20 ms.</p>
  <h4>Definisi &amp; notasi</h4><p>Streaming chunked TTS menurunkan Time-to-First-Byte (TTFB) secara drastis dengan memproses dan mengirim potongan audio ke klien segera setelah segmen teks pertama selesai diubah menjadi gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika potongan 1 berdurasi 1,5 detik selesai dalam 120 ms (TTFB = 120 ms), sementara klien memutar audio selama 1,5 detik, server memiliki waktu 1.380 ms untuk menyelesaikan potongan ke-2 dan ke-3 di latar belakang tanpa jeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencegah suara terputus keras atau bunyi klik di batas dua potongan, terapkan jendela crossfade linear atau raised-cosine sepanjang 15 ms (331 sampel pada 22.050 Hz). Latihan: hitung ukuran buffer minimal di klien agar tidak terjadi underrun saat jitter jaringan mencapai 200 ms.</p>
  <h4>Batas Cakupan</h4><p>Protokol transport jaringan real-time seperti WebRTC dibahas pada bidang Jaringan Komputer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metrik TTFB yang diperkenalkan pada Bab 17.E dan chunking kalimat dari Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menyambung langsung potongan gelombang PCM antar-chunk tanpa crossfade maupun pemotongan pada titik zero-crossing sehingga muncul bunyi 'klik' di tiap akhir kalimat.</p>
  </details>
  <details>
  <summary><h3>B. Ekspor ke ONNX Runtime, TorchScript, dan optimasi graf</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan overhead interpreter Python saat inferensi melalui kompilasi graf statis dan peleburan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun langkah ekspor model akustik dan vocoder ke ONNX, menerapkan dynamic axes untuk panjang teks/audio variabel, serta memvalidasi kesetaraan keluaran numerik (Kong dkk., 2020; Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Peleburan weight normalization, pembersihan branch dinamis, dynamic axes batch/seq_len, operator fusion, dan uji selisih maksimum abs error.</p>
  <h4>Definisi &amp; notasi</h4><p>ONNX Runtime menyediakan mesin eksekusi lintas platform (C++, Rust, mobile, browser WASM) yang menggabungkan node konvolusi/aktivasi berdekatan dan memanfaatkan instruksi SIMD CPU (AVX-512/NEON).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ekspor wajib: jalankan 20 input teks acak pada PyTorch dan ONNX Runtime lalu pastikan selisih maksimum |y_pt - y_onnx| &lt; 1e-4 pada keluaran FP32. Periksa juga konsistensi panjang tensor ketika masukan sangat pendek (2 kata) vs panjang (30 kata).</p>
  <h4>Contoh &amp; latihan</h4><p>Model seperti FastSpeech 2 + HiFi-GAN V2 dalam ONNX mampu berjalan mulus di satu proses C++ tanpa ketergantungan Python atau PyTorch, memangkas ukuran image Docker dari beberapa GB menjadi ratusan MB. Latihan: identifikasi lapisan yang sering gagal diekspor ke ONNX pada model autoregresif (loop dinamis) dibandingkan non-autoregresif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis shader GPU WebGPU tingkat rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi langkah remove_weight_norm dari Bab 14.E sebelum diterapkan pada kuantisasi (19.C).</p>
  <h4>Kesalahan umum</h4><p>Mengekspor model TTS memakai ukuran panjang statis tetap sehingga input teks yang berbeda panjang gagal atau terpaksa di-pad hingga panjang maksimum setiap saat.</p>
  </details>
  <details>
  <summary><h3>C. Kuantisasi FP16, INT8 dinamis/statis, dan trade-off kualitas suara</h3></summary>
  <p><strong>Catatan:</strong> Memperkecil ukuran bobot dan mempercepat komputasi dengan menurunkan presisi aritmetika secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan memori dari FP32 ke FP16/INT8 dan merancang strategi kuantisasi selektif agar vocoder tidak menimbulkan derau kuantisasi (Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Kuantisasi bobot-saja vs aktivasi+bobot, sensitivitas lapisan konvolusi akhir vocoder terhadap INT8, dan kalibrasi data representatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantisasi menurunkan representasi angka dari 32-bit float (4 byte) menjadi 16-bit float (2 byte) atau 8-bit integer (1 byte), menghemat lebar pita memori secara proporsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model berparameter 30 juta, ukuran bobot teoritis adalah: FP32 = 120 MB, FP16 = 60 MB, INT8 = 30 MB. Pada praktiknya, lapisan akhir vocoder HiFi-GAN yang langsung memprediksi amplitudo PCM sangat sensitif terhadap pemotongan presisi sehingga sering dipertahankan pada FP16/FP32.</p>
  <h4>Contoh &amp; latihan</h4><p>Strategi kuantisasi campuran (mixed precision): kuantisasi encoder dan self-attention FastSpeech 2 ke INT8 sementara lapisan proyeksi gelombang akhir tetap FP16 menjaga kualitas MOS nyaris tanpa penurunan sekaligus mempercepat inferensi CPU. Latihan: hitung rasio penghematan memori dan periksa risiko clipping saat amplitudo audio mendekati 1,0.</p>
  <h4>Batas Cakupan</h4><p>Detail perangkat keras akselerator NPU khusus tiap vendor ponsel berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kelayakan perangkat edge dan menurunkan biaya GPU server cloud.</p>
  <h4>Kesalahan umum</h4><p>Mengkuantisasi seluruh lapisan vocoder neural ke INT8 tanpa kalibrasi dan tanpa uji dengar ulang sehingga muncul desis statis berat pada segmen hening.</p>
  </details>
  <details>
  <summary><h3>D. Caching frasa berulang, pra-generasi, dan penskalaan beban produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi biaya server cloud dengan menyimpan hasil audio untuk kalimat statis yang sering diminta ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang skema cache berbasis hash dari (teks normal, voice_id, SSML, versi model) dan menghitung penghematan komputasi dari cache hit rate (Ren dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Normalisasi kunci cache sebelum hashing, kebijakan TTL/eviction, pembatas ukuran permintaan teks, dan proteksi antrean.</p>
  <h4>Definisi &amp; notasi</h4><p>TTS Caching menyimpan hasil gelombang (atau file terkompresi Opus/MP3) sehingga permintaan ulang terhadap frasa umum seperti salam, menu IVR, atau instruksi navigasi tidak memerlukan inferensi neural ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci cache deterministik: K = SHA256(teks_normal + '|' + voice_id + '|' + rate + '|' + pitch + '|' + versi_model). Jika cache hit rate = h, beban komputasi GPU efektif turun menjadi (1 - h) kali beban awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem navigasi atau IVR bank dengan cache hit rate 80% untuk frasa rutin, beban GPU turun 5 kali lipat (hanya 20% permintaan yang memicu model TTS) dengan latensi hit &lt; 5 ms. Latihan: hitung penghematan biaya GPU bulanan bila beban 10 juta permintaan/bulan turun dengan hit rate 70%.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan klaster Kubernetes dan orkestrasi CDN umum tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi optimasi di luar modifikasi arsitektur model neural.</p>
  <h4>Kesalahan umum</h4><p>Membuat kunci cache hanya dari teks mentah tanpa memasukkan versi model atau parameter voice_id/SSML sehingga pengguna menerima suara versi lama atau kecepatan yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan on-device (mobile/edge) dan manajemen memori serta daya</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan arsitektur TTS agar berjalan offline di ponsel, pembaca layar, atau perangkat IoT tanpa koneksi internet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun anggaran memori RAM, ukuran unduhan model, dan konsumsi baterai untuk TTS offline serta memilih kombinasi model (FastSpeech 2 / VITS kecil / HiFi-GAN V2) (Kong dkk., 2020; Kim dkk., 2021).</p>
  <h4>Poin bahasan</h4><p>Ukuran unduhan paket suara &lt; 30-50 MB, eksekusi multi-threading terbatas agar antarmuka aplikasi tetap responsif, serta cold-start latency.</p>
  <h4>Definisi &amp; notasi</h4><p>TTS on-device menjamin privasi penuh (teks pengguna tidak pernah dikirim ke server), bekerja tanpa sinyal jaringan, dan menghilangkan biaya API per karakter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggaran khas TTS ponsel kelas menengah: ukuran bobot terkuantisasi &lt;= 35 MB, penggunaan RAM puncak &lt;= 150 MB, RTF &lt;= 0,25 pada 2-4 inti CPU ARM agar tidak menguras baterai atau memanaskan perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan kompresi paket biner dengan model akustik ~15 MB dan vocoder ringan ~8 MB memungkinkan pengguna mengunduh satu bahasa baru hanya dalam beberapa detik lewat jaringan seluler. Latihan: buat perbandingan 3 metrik (privasi, latensi offline, biaya per 1 juta karakter) antara TTS cloud dan TTS on-device.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman antarmuka native Android/iOS secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan arsitektur seluruh buku ke kebutuhan produk nyata pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memuat model vocoder langsung di main UI thread aplikasi seluler sehingga layar membeku setiap kali pengguna menekan tombol baca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Aplikasi Asisten, Aksesibilitas, Dubbing Multibahasa, dan Etika Kloning Suara</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh rekayasa TTS ke kasus penggunaan utama (asisten suara, pembaca layar aksesibilitas, audiobook, dan dubbing multibahasa) serta mengulas mitigasi penyalahgunaan kloning suara.</p>
  <details>
  <summary><h3>A. Integrasi TTS pada asisten suara dan antarmuka percakapan interaktif</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan front-end, streaming chunked, serta penanganan interupsi pengguna (barge-in) dalam layanan asisten suara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang alur interaksi suara penuh (barge-in cancellation, prosodi responsif, pemotongan kalimat awal) untuk asisten suara berlatensi rendah (Ren dkk., 2021; Kong dkk., 2020).</p>
  <h4>Poin bahasan</h4><p>Pemisahan peran NLU/LLM dan modul TTS, pemutusan cepat aliran audio saat pengguna menyela bicara, serta pencampuran nada sapaan yang tidak melelahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Barge-in adalah kemampuan sistem langsung menghentikan pemutaran TTS dan membatalkan sisa sintesis antrean dalam hitungan milidetik begitu VAD (Buku 31) mendeteksi pengguna mulai berbicara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target anggaran latensi end-to-end asisten suara umumnya &lt; 800-1.000 ms (gabungan deteksi akhir bicara pengguna, respons otak dialog, dan TTFB TTS chunk pertama sekitar 100-200 ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika TTFB TTS memakan 600 ms sendiri, anggaran waktu untuk ASR dan LLM menjadi terlalu sempit; penggunaan streaming chunked Bab 19.A langsung memangkas kontribusi TTS. Latihan: gambar diagram urutan waktu (sequence diagram) sejak pengguna selesai berbicara hingga suara asisten terdengar di speaker.</p>
  <h4>Batas Cakupan</h4><p>Perancangan prompt dan logika dialog LLM berada di rumpun Pemrosesan Bahasa Alami (Buku 18-23).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan ASR/VAD (Buku 31), streaming (Bab 19.A), dan profil prosodi (Bab 4.E).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan generasi audio sampai akhir paragraf di latar belakang meski pengguna sudah menyela sehingga sumber daya GPU terbuang sia-sia.</p>
  </details>
  <details>
  <summary><h3>B. TTS untuk aksesibilitas dan pembaca layar (screen reader)</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem suara yang memenuhi kebutuhan khusus pengguna tunanetra dan disleksia pada kecepatan baca tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyesuaikan artikulasi, jeda tanda baca simbol kode/tabel, serta ketahanan kualitas pada kecepatan baca 2x hingga 3x normal untuk perangkat aksesibilitas (W3C, 2010; Taylor, 2009).</p>
  <h4>Poin bahasan</h4><p>Prioritas kejelasan konsonan dibanding keindahan emosional semata, kemampuan pembacaan simbol khusus (tanda kurung, tautan, indeks tabel), dan responsivitas instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengguna pembaca layar mahir kerap mendengarkan informasi pada kecepatan 2,0x hingga 3,0x (300-450 kata/menit). Pada laju tinggi ini, suara TTS neural berat sering melambat atau terasa bergumam bila tidak dioptimalkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan front-end aksesibilitas menyediakan mode tanda baca berlapis (minim, sebagian, penuh) sehingga pemrogram tunanetra dapat mendengar setiap tanda titik koma dan kurung kurawal saat membaca kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Faktor kecepatan alpha = 0,4 (2,5x lebih cepat) pada Duration Predictor dapat memendekkan konsonan menjadi 1 bingkai dan menghilangkannya; wajib diterapkan batas bawah durasi minimum (misalnya &gt;= 2 bingkai untuk konsonan letup penting). Latihan: uji keterbacaan 3 kalimat teknis panjang pada kecepatan normal vs 2x.</p>
  <h4>Batas Cakupan</h4><p>Standar desain visual antarmuka aksesibilitas web (WCAG) dibahas pada bidang Interaksi Manusia-Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas prosodi Bab 4.E dan arsitektur on-device Bab 19.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model TTS bergaya dramatis dengan jeda panjang untuk pembaca layar navigasi cepat sehingga produktivitas pengguna tunanetra menurun.</p>
  </details>
  <details>
  <summary><h3>C. Dubbing otomatis multibahasa dan penyelarasan durasi bibir (isochrony)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan TTS untuk menerjemahkan trek suara video sambil menjaga kecocokan durasi dengan adegan dan pergerakan bibir asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep isochrony dalam dubbing video, memanfaatkan kontrol kecepatan durasi (alpha) agar kalimat terjemahan pas dalam slot waktu asli, serta menjaga konsistensi akustik latar (Ren dkk., 2021; Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Ekstraksi stem vokal terpisah (speech vs musik/efek), pengukuran slot waktu tiap dialog, penyesuaian faktor skala durasi Length Regulator, dan pencocokan loudness.</p>
  <h4>Definisi &amp; notasi</h4><p>Isochrony adalah keselarasan durasi antara ujaran suara asli (misalnya bahasa Inggris 3,2 detik) dan hasil dubbing terjemahan (misalnya bahasa Indonesia yang secara alami lebih panjang 4,0 detik) agar tidak bertabrakan dengan adegan berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor penyesuaian durasi alpha = T_slot / T_alami. Pada contoh di atas, alpha = 3,2 / 4,0 = 0,80 (durasi menjadi 80%, setara laju bicara 1,25 kali lebih cepat). Bila alpha jatuh di luar rentang alami [0,75, 1,25], terjemahan teks harus dipadatkan terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah dialog Inggris 2,0 detik diterjemahkan terlalu panjang menjadi 3,6 detik (alpha = 0,55), memaksakan TTS mempercepat hampir dua kali lipat akan terdengar tak wajar; pemangkasan pilihan kata oleh penerjemah menjadi kunci sebelum sintesis. Latihan: hitung alpha untuk 4 pasangan durasi dialog dan tandai mana yang wajib diedit teksnya.</p>
  <h4>Batas Cakupan</h4><p>Teknik pemisahan sumber musik (source separation) dan sinkronisasi bibir video (lip-sync GAN) berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kontrol Length Regulator Bab 10.B dan zero-shot voice transfer Bab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh musik latar dan efek suara asli saat menempelkan audio dubbing baru sehingga hasil akhir video terdengar sepi dan terputus dari visual.</p>
  </details>
  <details>
  <summary><h3>D. Etika kloning suara, persetujuan eksplisit, watermarking, dan pencegahan deepfake</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kerangka tata kelola keamanan untuk mencegah penyalahgunaan model TTS dan zero-shot voice cloning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang kebijakan keamanan produk TTS meliputi verifikasi persetujuan pemilik suara (voice consent), deteksi audio sintetis, dan penyisipan watermark audio tak terdengar (Wang dkk., 2023).</p>
  <h4>Poin bahasan</h4><p>Risiko penipuan suara (vishing), pencurian identitas biometrik vokal, verifikasi kalimat persetujuan berbatas waktu, dan perlindungan hak cipta pengisi suara.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan kloning suara dari sampel 3 detik (Bab 16) membawa risiko penyalahgunaan serius seperti penipuan impersonasi, sehingga sistem produksi wajib mengikat kloning ke bukti persetujuan (consent) yang terverifikasi dan dapat dicabut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keamanan 4 lapis: (1) wajibkan pembacaan kalimat verifikasi acak saat pendaftaran suara; (2) simpan bukti otorisasi pemilik suara dan batasi cakupan penggunaan; (3) sisipkan audio watermarking tak terdengar (inaudible watermark) yang tahan kompresi; (4) sediakan API pelacakan provenance dan daftar tolak (blocklist) tokoh publik.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggabungan watermark spektral berenergi sangat rendah pada rentang frekuensi tersembunyi memungkinkan alat auditor memverifikasi apakah suatu rekaman merupakan keluaran mesin tanpa mengganggu kualitas MOS bagi pendengar biasa. Latihan: rancang kebijakan persetujuan pengguna 5 poin untuk platform audiobook yang menawarkan fitur suara narator pribadi.</p>
  <h4>Batas Cakupan</h4><p>Analisis pasal hukum pidana lintas negara secara mendalam berada di luar kompetensi teknis buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan batas etis wajib terhadap teknologi kloning suara pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membuka fitur kloning suara bebas tanpa autentikasi pemilik suara atau membiarkan model dipakai menyintesis pernyataan berbahaya atas nama individu nyata.</p>
  </details>
  <details>
  <summary><h3>E. Peta masa depan sintesis wicara dan daftar pustaka utama Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arah riset mutakhir TTS dan mendokumentasikan 16 sumber primer yang menjadi fondasi seluruh bab buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan tren riset masa depan (sintesis multibicara ekspresif real-time, model ucapan-ke-ucapan terpadu, watermarking standar) serta menelusuri setiap klaim buku ke sumber pustaka terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Konvergensi ASR-TTS dalam model audio multimodal tunggal, peningkatan kendali emosi halus, evaluasi otomatis berdaya korelasi tinggi, dan daftar 16 referensi primer lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar Pustaka Utama Buku 32 memuat 16 sumber primer terverifikasi: (1) Taylor, P. (2009) Text-to-Speech Synthesis, Cambridge University Press, ISBN 978-0-521-89927-7, doi.org/10.1017/CBO9780511816338; (2) Jurafsky, D. &amp; Martin, J. H. (2025, edisi ke-3 draf daring) Speech and Language Processing Edisi ke-3 draf daring, web.stanford.edu/~jurafsky/slp3/; (3) Griffin, D. W. &amp; Lim, J. S. (1984) Signal Estimation from Modified Short-Time Fourier Transform, IEEE TASSP 32(2):236-243, doi.org/10.1109/TASSP.1984.1164317; (4) Morise, M., Yokomori, F. &amp; Ozawa, K. (2016) WORLD: A Vocoder-Based High-Quality Speech Synthesis System for Real-Time Applications, IEICE E99.D(7):1877-1884, doi.org/10.1587/transinf.2015EDP7457; (5) van den Oord, A. dkk. (2016) WaveNet, arXiv:1609.03499; (6) Wang, Y. dkk. (2017) Tacotron, arXiv:1703.10135; (7) Shen, J. dkk. (2018) Tacotron 2, ICASSP 2018 / arXiv:1712.05884; (8) Prenger, R., Valle, R. &amp; Catanzaro, B. (2019) WaveGlow, ICASSP 2019 / arXiv:1811.00002; (9) Kumar, K. dkk. (2019) MelGAN, NeurIPS 2019 / arXiv:1910.06711; (10) Kong, J., Kim, J. &amp; Bae, J. (2020) HiFi-GAN, NeurIPS 2020 / arXiv:2010.05646; (11) Ren, Y. dkk. (2021) FastSpeech 2, ICLR 2021 / arXiv:2006.04558; (12) Kim, J., Kong, J. &amp; Son, J. (2021) VITS, ICML 2021 / arXiv:2106.06103; (13) Défossez, A. dkk. (2022) EnCodec, arXiv:2210.13438; (14) Wang, C. dkk. (2023) VALL-E, arXiv:2301.02111; (15) ITU-T (2016) Recommendation P.800.1 Mean opinion score terminology, itu.int/rec/T-REC-P.800.1; (16) W3C (2010) Speech Synthesis Markup Language (SSML) Version 1.1, w3.org/TR/speech-synthesis11/.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemeliharaan blueprint berkelanjutan: lakukan tinjauan tahunan atas metrik RTF/MOS pada perangkat keras baru dan periksa pembaruan standar W3C SSML maupun rekomendasi evaluasi ITU-T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh proyek akhir buku (capstone): bangun pipeline TTS lengkap bahasa Indonesia memakai normalisasi front-end (Bab 2-3), FastSpeech 2 atau VITS (Bab 10/15), vocoder HiFi-GAN (Bab 14), ekspor ONNX streaming (Bab 19), dan laporkan skor WER-TTS, RTF, serta evaluasi CMOS 20 kalimat (Bab 17). Latihan: buat proposal 1 halaman yang memetakan setiap bab ke modul kode proyek akhir tersebut.</p>
  <h4>Batas Cakupan</h4><p>Daftar pustaka terbatas pada karya primer terverifikasi tanpa mencampurkan artikel blog sekunder yang tidak ditelaah sejawat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh 20 bab (101 subbab) Buku 32 sebagai rujukan penutup yang lengkap dan dapat diaudit.</p>
  <h4>Kesalahan umum</h4><p>Menutup naskah teknis TTS tanpa memelihara konsistensi edisi, tahun terbit, DOI, dan tautan arXiv seluruh sumber acuan.</p>
  </details>
</details>
