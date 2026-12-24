<h1>Blueprint Buku 31 — Speech Recognition: Whisper dan ASR</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 08. Ilmu Komputer</li>
<li><strong>Cabang:</strong> 03. Grafika, Antarmuka, dan Multimedia</li>
<li><strong>Rumpun:</strong> Pengolahan Audio</li>
<li><strong>Nomor Buku:</strong> Buku 31</li>
<li><strong>Judul Kerja:</strong> Speech Recognition: Whisper dan ASR</li>
<li><strong>Subjudul:</strong> Panduan Lengkap Pengenalan Wicara Otomatis dari Akustik, GMM-HMM, Kaldi, CTC, Conformer, wav2vec 2.0, hingga OpenAI Whisper dan Produksi Skala Nyata</li>
<li><strong>Sasaran Pembaca:</strong> Insinyur kecerdasan buatan dan pembelajaran mesin, pengembang aplikasi suara, peneliti audio dan linguistik komputasional, mahasiswa ilmu komputer, serta praktisi rekayasa sistem transkripsi.</li>
<li><strong>Cakupan Struktur:</strong> 21 bab, 106 subbab</li>
<li><strong>Status Dokumen:</strong> Cetak biru produksi buku (versi terverifikasi, Bahasa Indonesia baku)</li>
</ul>

<p><strong>Tujuan &amp; Batas Cakupan Buku:</strong> Buku 31 memandu pembaca memahami, membangun, mengevaluasi, dan mengoperasikan sistem pengenalan wicara otomatis (ASR) dari fondasi sinyal hingga model fondasi modern: akuisisi dan pra-pemrosesan wicara, ekstraksi fitur STFT/log-Mel/MFCC, fonem dan tokenisasi sub-kata, GMM-HMM dan forced alignment, graf WFST dan arsitektur Kaldi, model bahasa n-gram dan KenLM, CTC, Sequence-to-Sequence Attention, Conformer, swa-supervisi wav2vec 2.0 dan fine-tuning bahasa sumber daya rendah, arsitektur dan decoding OpenAI Whisper, mitigasi halusinasi dengan VAD dan chunking, metrik evaluasi WER/CER/RTF, augmentasi dan adaptasi LoRA, streaming dan kuantisasi, aplikasi rapat/subtitel/aksesibilitas/call center/asisten AI, hingga privasi suara dan audit bias aksen. Dasar sampling/codec dibahas di Buku 28, algoritma DSP filter di Buku 29, produksi musik DAW di Buku 30, dan pemahaman bahasa alami (NLP) lanjutan dibahas di rumpun Pemrosesan Bahasa Alami.</p>

<details open>
<summary><h2>Daftar Bab Buku 31</h2></summary>
<ol>
<li>Bab 1: Peta Ekosistem Pengenalan Wicara Otomatis (ASR) dan Batas Cakupan (6 subbab)</li>
<li>Bab 2: Akuisisi Sinyal Wicara, Akustik Fonetik, dan Pra-Pemrosesan (5 subbab)</li>
<li>Bab 3: Ekstraksi Fitur Akustik: Spectrogram, Log-Mel, dan MFCC (5 subbab)</li>
<li>Bab 4: Fonem, Alofon, Kamus Pelafalan, dan Satuan Sub-Kata (5 subbab)</li>
<li>Bab 5: Fondasi ASR Klasik: GMM-HMM dan Alignment Paksa (5 subbab)</li>
<li>Bab 6: Weighted Finite-State Transducer (WFST) dan Arsitektur Kaldi (5 subbab)</li>
<li>Bab 7: Pemodelan Bahasa N-Gram dan Rescoring Transkripsi (5 subbab)</li>
<li>Bab 8: Connectionist Temporal Classification (CTC) (5 subbab)</li>
<li>Bab 9: Sequence-to-Sequence Attention dan Encoder-Decoder ASR (5 subbab)</li>
<li>Bab 10: Arsitektur Conformer dan Pemodelan Konteks Lokal-Global (5 subbab)</li>
<li>Bab 11: Self-Supervised Learning pada Audio: wav2vec 2.0 (5 subbab)</li>
<li>Bab 12: Fine-Tuning wav2vec 2.0 untuk Bahasa Sumber Daya Rendah (5 subbab)</li>
<li>Bab 13: Arsitektur OpenAI Whisper dan Supervisi Lemah Skala Besar (5 subbab)</li>
<li>Bab 14: Decoding Whisper: Beam Search, Temperature Fallback, dan Timestamp (5 subbab)</li>
<li>Bab 15: Mitigasi Halusinasi, Deteksi Aktivitas Suara (VAD), dan Chunking (5 subbab)</li>
<li>Bab 16: Metrik Evaluasi ASR: WER, CER, RTF, dan Normalisasi Teks (5 subbab)</li>
<li>Bab 17: Augmentasi Data, Ketahanan Bising, dan Adaptasi Domain (5 subbab)</li>
<li>Bab 18: ASR Real-Time, Streaming, Kuantisasi, dan Optimasi Inferensi (5 subbab)</li>
<li>Bab 19: Aplikasi Transkripsi Rapat, Subtitel, dan Aksesibilitas (5 subbab)</li>
<li>Bab 20: Aplikasi Perintah Suara, Call Center, dan Asisten AI (5 subbab)</li>
<li>Bab 21: Privasi Data Suara, Etika Bias Aksen, dan Studi Kasus End-to-End (5 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Peta Ekosistem Pengenalan Wicara Otomatis (ASR) dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan lanskap teknologi pengenalan wicara otomatis (ASR) dari pendekatan statistik klasik hingga model fondasi modern, sekaligus menetapkan batas cakupan terhadap Buku 28–30 serta rumpun Pemrosesan Bahasa Alami.</p>
<details>
<summary><h3>A. Taksonomi Tugas ASR: Transkripsi, Perintah Suara, dan Terjemahan Wicara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan ragam tugas pengenalan wicara berdasarkan keluaran, latensi, dan kosakata target.</p>
<h4>Poin bahasan</h4><p>Continuous speech recognition (LVCSR) untuk transkripsi bebas; isolated word/command recognition untuk kosakata sempit; speech-to-text translation (ST) lintas bahasa; speaker-attributed ASR yang mengaitkan identitas pembicara; serta perbedaan antara offline batch dan streaming waktu nyata.</p>
<h4>Definisi &amp; notasi</h4><p>ASR = pemetaan gelombang suara X ke deret token teks Y = argmax P(Y|X). LVCSR = Large Vocabulary Continuous Speech Recognition. ST = penerjemahan langsung dari sinyal wicara bahasa sumber ke teks bahasa target.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah kebutuhan sistem berupa transkrip penuh atau deteksi perintah terbatas. 2. Tetapkan batas latensi (kurang dari 300 ms untuk interaktif; menit untuk batch). 3. Pilih model satu bahasa, multibahasa, atau ST sesuai target distribusi (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: asisten suara dapur memantau 20 frasa perintah dengan latensi 180 ms, sedangkan arsip kuliah 90 menit diproses batch pada 0,15x durasi asli. Latihan: klasifikasikan 5 aplikasi nyata (subtitel live, IVR bank, notulen rapat, dikte medis, terjemahan podcast) ke kategori LVCSR, perintah suara, atau ST.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan pemahaman makna tingkat lanjut (NLU), analisis sentimen, atau ringkasan abstraktif teks hasil ASR (dirujuk ke rumpun Pemrosesan Bahasa Alami / Buku 18–23).</p>
<h4>Keterkaitan</h4><p>Menjadi landasan pemilihan arsitektur pada Bab 6 (Kaldi), Bab 11 (wav2vec 2.0), Bab 13 (Whisper), dan studi kasus Bab 19–20.</p>
<h4>Kesalahan umum</h4><p>Menyamakan akurasi transkripsi batch dengan kesiapan sistem perintah suara waktu nyata tanpa menguji batas latensi dan kosakata.</p>
</details>
<details>
<summary><h3>B. Evolusi Historis Generasi Sistem Pengenalan Wicara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pergeseran paradigma dari pencocokan templat hingga supervisi lemah skala besar.</p>
<h4>Poin bahasan</h4><p>Generasi 1: pencocokan templat berbasis Dynamic Time Warping (DTW); Generasi 2: model generatif GMM-HMM; Generasi 3: sistem hibrida DNN-HMM; Generasi 4: arsitektur ujung-ke-ujung (CTC, Attention, RNN-T, Conformer); Generasi 5: pra-pelatihan swa-supervisi (wav2vec 2.0) dan supervisi lemah 680.000 jam (Whisper).</p>
<h4>Definisi &amp; notasi</h4><p>DTW = algoritma penyelarasan nonlinear dua deret waktu. GMM-HMM = Gaussian Mixture Model dan Hidden Markov Model. E2E ASR = pemetaan langsung fitur akustik ke token teks tanpa kamus fonem terpisah (Yu &amp; Deng, 2015).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Petakan kebutuhan data berlabel tiap generasi. 2. Bandingkan pemisahan modul (akustik, leksikon, bahasa) versus jaringan tunggal E2E. 3. Hitung penurunan WER historis dari tolok ukur klasik hingga model Transformer modern.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada LibriSpeech test-clean, wav2vec 2.0 LARGE mencapai WER 1,8% setelah fine-tuning (Baevski dkk., 2020), sedangkan Conformer dengan LM eksternal mencapai 1,9% (Gulati dkk., 2020). Latihan: buat garis waktu 5 generasi beserta satu kelebihan dan satu keterbatasan komputasi tiap era.</p>
<h4>Batas Cakupan</h4><p>Tidak merinci sejarah perangkat keras mikrofon atau format penyimpanan PCM yang telah diuraikan di Buku 28.</p>
<h4>Keterkaitan</h4><p>Mempersiapkan konteks transisi dari GMM-HMM (Bab 5) menuju WFST Kaldi (Bab 6), CTC (Bab 8), dan Whisper (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Menganggap model lama seperti HMM-WFST sepenuhnya usang padahal masih unggul pada sistem tertanam berdaya rendah dengan tata bahasa kaku.</p>
</details>
<details>
<summary><h3>C. Anatomi Pipeline ASR: Dari Gelombang Udara hingga Teks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan tahapan ujung-ke-ujung pemrosesan sinyal suara menjadi transkripsi terbaca.</p>
<h4>Poin bahasan</h4><p>Akuisisi dan resampling (16 kHz mono); pra-pemrosesan dan VAD; ekstraksi fitur log-Mel atau representasi gelombang mentah; encoder akustik; decoder dan pemodelan bahasa; pascapemrosesan berupa kapitalisasi, tanda baca, serta inverse text normalization (ITN).</p>
<h4>Definisi &amp; notasi</h4><p>SR = laju sampling (Hz). Frame = jendela sinyal 20–25 ms. Stride/hop = pergeseran jendela 10 ms. ITN = konversi teks lisan ('lima puluh ribu') ke format tertulis ('50.000').</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan input berada pada 16.000 Hz, 16-bit PCM mono. 2. Potong segmen hening dengan VAD. 3. Ekstrak fitur berdimensi T × F. 4. Jalankan inferensi model akustik dan decoder. 5. Terapkan ITN dan pembersihan teks (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: audio 10 detik pada 16 kHz menghasilkan 160.000 sampel; dengan stride 10 ms (160 sampel), diperoleh 1.000 bingkai fitur. Latihan: hitung jumlah sampel dan jumlah bingkai fitur untuk rekaman wawancara berdurasi 45 detik dengan hop 10 ms.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori Nyquist, kuantisasi bit depth, maupun codec lossy Opus/FLAC yang menjadi materi Buku 28.</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 2 (akuisisi), Bab 3 (fitur Mel), Bab 15 (VAD), dan Bab 16 (normalisasi evaluasi).</p>
<h4>Kesalahan umum</h4><p>Melewatkan langkah resampling ke 16 kHz sehingga model Whisper atau wav2vec 2.0 menerima sinyal pada skala frekuensi yang keliru.</p>
</details>
<details>
<summary><h3>D. Hubungan ASR dengan Rumpun Pengolahan Audio (Buku 28, 29, 30)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan peran Buku 31 secara tegas di dalam rangkaian buku Pengolahan Audio.</p>
<h4>Poin bahasan</h4><p>Buku 28 menyediakan dasar sampling, bit depth, dan format berkas; Buku 29 menyediakan DSP filter, EQ, dan reduksi derau dasar; Buku 30 membahas alur studio musik; Buku 31 memfokuskan kecerdasan mesin untuk mengubah sinyal wicara menjadi teks; sementara Buku 32 melengkapi aspek sintesis/lanjutan audio.</p>
<h4>Definisi &amp; notasi</h4><p>Front-end DSP = pra-pemrosesan sinyal sebelum model saraf. Downstream NLP = pengolahan teks sesudah transkrip terbentuk.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan berkas WAV/FLAC lossless dari standar Buku 28. 2. Terapkan filter high-pass 80 Hz dari prinsip Buku 29 bila ada hum. 3. Hindari kompresi artistik berat ala Buku 30 sebelum inferensi ASR (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: audio rapat yang tersimpan dalam Opus 32 kbps mono dapat didekode ke PCM 16 kHz sebelum masuk ke Whisper, namun hindari menambahkan reverb ruang. Latihan: susun daftar periksa 4 item untuk memisahkan tugas pra-pemrosesan audio dari tugas pemodelan ASR.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang penurunan rumus filter biquad IIR, FIR, maupun pengaturan DAW mastering musik.</p>
<h4>Keterkaitan</h4><p>Menjadi rujukan pembatas cakupan di seluruh bab Buku 31 agar tidak tumpang tindih dengan buku lain dalam satu rumpun.</p>
<h4>Kesalahan umum</h4><p>Menerapkan rantai mastering musik keras (-8 LUFS) pada rekaman percakapan dengan harapan meningkatkan akurasi ASR.</p>
</details>
<details>
<summary><h3>E. Kriteria Pemilihan Stack: Kaldi, wav2vec 2.0, atau Whisper</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan kerangka keputusan teknis dalam memilih toolkit ASR sesuai kendala proyek.</p>
<h4>Poin bahasan</h4><p>Kaldi unggul untuk kontrol penuh atas leksikon, tata bahasa FST, dan integrasi korpus tertutup; wav2vec 2.0 unggul saat data berlabel sedikit dan butuh adaptasi bahasa daerah; Whisper unggul pada ketahanan zero-shot multibahasa tanpa fine-tuning (Radford dkk., 2023; Povey dkk., 2011).</p>
<h4>Definisi &amp; notasi</h4><p>Zero-shot = evaluasi tanpa pelatihan ulang pada dataset target. Fine-tuning = penyesuaian bobot model pra-latih dengan data berlabel domain khusus. RTF = Real-Time Factor.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Audit ketersediaan data berlabel (kurang dari 1 jam, 10–100 jam, atau lebih dari 1.000 jam). 2. Cek apakah bahasa target didukung Whisper. 3. Tentukan target perangkat (GPU server, CPU, atau ponsel). 4. Pilih kandidat utama dan siapkan baseline pembanding.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: transkripsi rapat bahasa Indonesia-Inggris campur (code-switching) tanpa dataset latih cocok dimulai dari Whisper medium/large-v3, sedangkan pengenalan nomor rekening 10 digit pada server CPU murah efisien memakai Kaldi/CTC ringan. Latihan: bandingkan 3 skenario industri menggunakan matriks keputusan 4 baris.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyedia SaaS komersial tertutup secara promosi maupun perbandingan tarif berlangganan bulanan.</p>
<h4>Keterkaitan</h4><p>Memandu pembaca menavigasi Bab 6 (Kaldi), Bab 11–12 (wav2vec 2.0), dan Bab 13–15 (Whisper).</p>
<h4>Kesalahan umum</h4><p>Langsung memilih Whisper large untuk aplikasi edge RAM 1 GB padahal model lebih kecil atau CTC terkuantisasi lebih realistis.</p>
</details>
<details>
<summary><h3>F. Batas Cakupan Terhadap NLP dan Pengukuran Keberhasilan Awal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan batas antara pengenalan akustik-ke-teks dan pemahaman bahasa alami lanjutan.</p>
<h4>Poin bahasan</h4><p>ASR berhenti pada keluaran teks yang akurat, ber-timestamp, dan terformat rapi. Tugas klasifikasi intent, ekstraksi entitas bernama (NER), tanya jawab, dan peringkasan berada di rumpun NLP. Namun, kesalahan transkripsi berdampak langsung (error propagation) pada komponen NLP hilir.</p>
<h4>Definisi &amp; notasi</h4><p>WER = Word Error Rate. CER = Character Error Rate. Error propagation = penurunan metrik sistem hilir akibat galat kata dari tahap ASR.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan batas kontrak API antara modul ASR dan modul NLP. 2. Sertakan skor keyakinan (confidence) dan timestamp tiap kata. 3. Ukur WER awal pada 50–100 ucapan uji representatif sebelum optimasi (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika modul ASR menulis 'transfer lima juta' menjadi 'transfer lima buta', modul NLU gagal mengekstrak jumlah uang meski akurasi NLP sendiri 99%. Latihan: tulis skema JSON keluaran minimal modul ASR (text, start_ms, end_ms, avg_logprob).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pelatihan LLM, embedding semantik, maupun prompt engineering untuk peringkasan transkrip.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke evaluasi metrik pada Bab 16 dan integrasi sistem asisten AI pada Bab 20.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi kinerja ASR hanya dari rasa subjektif beberapa klip bersih tanpa menghitung WER pada sampel bising nyata.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Akuisisi Sinyal Wicara, Akustik Fonetik, dan Pra-Pemrosesan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakteristik fisik suara manusia, pemilihan laju sampling untuk ASR, deteksi gangguan saluran, serta tahap pra-pemrosesan sinyal sebelum ekstraksi fitur akustik.</p>
<details>
<summary><h3>A. Produksi Suara Manusia: Sumber-Filter dan Forman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami model sumber-filter vokal untuk membaca informasi pembeda fonem.</p>
<h4>Poin bahasan</h4><p>Pita suara menghasilkan gelombang dasar periodik (voiced) atau aliran udara turbulen (unvoiced); saluran vokal (faring, rongga mulut, rongga hidung) bertindak sebagai filter resonansi yang membentuk puncak energi bernama forman (F1, F2, F3).</p>
<h4>Definisi &amp; notasi</h4><p>F0 = frekuensi fundamental suara (sekitar 85–155 Hz pria dewasa, 165–255 Hz wanita dewasa). F1, F2, F3 = frekuensi resonansi utama saluran vokal (Hz). Voice/unvoiced = pembeda bunyi bergetar dan tak bergetar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pita frekuensi utama vokal (300–3.400 Hz untuk inteligibilitas dasar, hingga 8.000 Hz untuk konsonan desis). 2. Petakan vowel space memakai pasangan F1 dan F2. 3. Pisahkan karakteristik F0 pembicara dari bentuk selubung spektrum fonem (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: vokal /i/ memiliki F1 rendah (~270 Hz) dan F2 tinggi (~2.290 Hz), sedangkan vokal /u/ memiliki F1 rendah (~300 Hz) dan F2 rendah (~870 Hz). Latihan: bandingkan kisaran F1–F2 tiga vokal bahasa Indonesia (/a/, /i/, /u/) dari rekaman suara sendiri.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas anatomi medis patologi pita suara atau terapi wicara klinis.</p>
<h4>Keterkaitan</h4><p>Menjelaskan alasan fitur log-Mel dan MFCC pada Bab 3 memisahkan selubung spektrum dari harmoni F0.</p>
<h4>Kesalahan umum</h4><p>Menganggap tinggi nada (pitch/F0) sama dengan identitas fonem sehingga melupakan bahwa pembicara berbeda mengucapkan fonem sama di F0 berbeda.</p>
</details>
<details>
<summary><h3>B. Laju Sampling 8 kHz vs 16 kHz dan Dampak Bandwidth</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kebutuhan laju sampling untuk ASR telepon pita sempit versus pita lebar.</p>
<h4>Poin bahasan</h4><p>Rekaman telepon klasik memakai 8 kHz (batas Nyquist 4 kHz), memotong energi konsonan frikatif /s/, /f/, /sh/ di atas 4 kHz. Model modern seperti Whisper dan wav2vec 2.0 dilatih pada 16 kHz (batas Nyquist 8 kHz) untuk menangkap informasi konsonan penting secara utuh.</p>
<h4>Definisi &amp; notasi</h4><p>f_N = f_s / 2 (frekuensi Nyquist). Narrowband = 8 kHz (0–4 kHz). Wideband = 16 kHz (0–8 kHz).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek laju sampling asli rekaman dengan alat pembaca header. 2. Bila 44,1 kHz atau 48 kHz, lakukan downsampling dengan filter anti-aliasing ke 16 kHz. 3. Bila 8 kHz, upsampling ke 16 kHz tidak mengembalikan frekuensi di atas 4 kHz (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 1 menit audio 16 kHz 16-bit mono berukuran 16.000 × 2 × 60 = 1.920.000 byte (sekitar 1,83 MiB), setengah dari ukuran audio 32 kHz. Latihan: hitung ukuran berkas PCM mentah untuk dataset 100 jam audio 16 kHz 16-bit mono.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuktian matematis teorema sampling Shannon-Nyquist maupun desain filter polifase Buku 28–29.</p>
<h4>Keterkaitan</h4><p>Mendasari penyiapan dataset pra-latih pada Bab 12 dan arsitektur input Whisper Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mencampur rekaman 8 kHz dan 16 kHz dalam satu batch tanpa mencatat mismatch pita frekuensi sehingga model kesulitan mengenali konsonan frikatif.</p>
</details>
<details>
<summary><h3>C. Normalisasi Amplitudo, DC Offset, dan Pencegahan Clipping</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membersihkan anomali amplitudo rekaman agar rentang dinamis masukan model konsisten.</p>
<h4>Poin bahasan</h4><p>DC offset menggeser garis nol gelombang sehingga membuang headroom; clipping keras memotong puncak sinyal dan memunculkan harmonik palsu; normalisasi RMS atau puncak menjaga keseragaman level antar pembicara tanpa memperkuat derau diam secara berlebihan.</p>
<h4>Definisi &amp; notasi</h4><p>x_dc = x[n] - mean(x). x_norm = x / max(|x|) untuk normalisasi puncak, atau x_hat = (x - mu) / sigma untuk zero-mean unit-variance (wav2vec 2.0).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rata-rata sampel untuk menghapus DC offset. 2. Deteksi persentase sampel yang menyentuh batas ±1,0 (clipping). 3. Terapkan normalisasi zero-mean unit-variance pada input wav2vec 2.0 atau penskalaan [-1, 1] pada Whisper (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: segmen suara dengan mean +0,02 dan simpangan baku 0,10 dinormalisasi menjadi sinyal ber-mean 0 dan simpangan baku 1; sampel +0,22 menjadi (+0,22 - 0,02) / 0,10 = +2,0. Latihan: normalisasi array [0,2; 0,4; 0,6; 0,8] secara zero-mean unit-variance.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik mastering limiter true-peak untuk distribusi musik komersial (lihat Buku 30 Bab 17).</p>
<h4>Keterkaitan</h4><p>Mendukung kestabilan input model saraf wav2vec 2.0 (Bab 11) dan ekstraksi log-Mel (Bab 3).</p>
<h4>Kesalahan umum</h4><p>Menerapkan normalisasi agresif pada klip yang seluruhnya berisi keheningan sehingga derau termal mikrofon terdorong hingga skala penuh.</p>
</details>
<details>
<summary><h3>D. Pre-Emphasis dan Pembingkaian (Framing &amp; Windowing)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan penguatan frekuensi tinggi serta pemotongan sinyal menjadi bingkai kuasi-stasioner.</p>
<h4>Poin bahasan</h4><p>Sinyal wicara memiliki kemiringan spektrum menurun sekitar -6 dB/oktaf akibat bentuk pulsa glotal; filter pre-emphasis menyeimbangkan energi tinggi. Pembingkaian 25 ms dengan hop 10 ms dan jendela Hamming/Hann menekan kebocoran spektrum (spectral leakage) di tepi bingkai.</p>
<h4>Definisi &amp; notasi</h4><p>y[n] = x[n] - alpha × x[n-1], dengan alpha lazim 0,95–0,97. Panjang bingkai N = round(0,025 × f_s). Hop H = round(0,010 × f_s).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan pre-emphasis alpha = 0,97 (opsional pada log-Mel modern, standar pada MFCC). 2. Potong menjadi bingkai 400 sampel (25 ms pada 16 kHz) dengan pergeseran 160 sampel (10 ms). 3. Kalikan tiap bingkai dengan fungsi jendela Hann atau Hamming (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada 16 kHz, bingkai 25 ms = 400 sampel dan hop 10 ms = 160 sampel (tumpang tindih 60%). Kalimat 3 detik menghasilkan sekitar (48.000 - 400) / 160 + 1 = 298 bingkai. Latihan: hitung jumlah bingkai untuk klip 5 detik bila memakai hop 20 ms.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis deret Fourier diskrit dan sifat sidelobe fungsi jendela dari Buku 29.</p>
<h4>Keterkaitan</h4><p>Langkah langsung sebelum transformasi STFT dan bank filter Mel di Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan jendela persegi panjang (tanpa Hamming/Hann) sehingga muncul artefak frekuensi tinggi palsu pada setiap bingkai spektrum.</p>
</details>
<details>
<summary><h3>E. Multichannel, Diarisasi Awal, dan Pemisahan Kanal Telepon</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola rekaman stereo atau larik mikrofon agar sinyal wicara sasaran bersih sebelum transkripsi.</p>
<h4>Poin bahasan</h4><p>Konversi stereo ke mono dengan rata-rata dapat memicu pembatalan fase jika satu kanal tertunda; pada panggilan telepon stereo dua arah, tiap kanal (kiri=agen, kanan=pelanggan) lebih baik ditranskripsikan terpisah lalu digabung berdasarkan timestamp.</p>
<h4>Definisi &amp; notasi</h4><p>Mono naive = (L + R) / 2. SNR = 10 × log10(P_sinyal / P_derau) dalam dB.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah kanal kiri dan kanan merekam pembicara berbeda. 2. Bila berbeda (stereo split), jalankan ASR per kanal untuk menghindari tumpang tindih suara. 3. Bila dari satu ruangan stereo, cek korelasi fase sebelum penjumlahan (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rekaman call center 2 kanal menghasilkan 0% kebingungan pembicara (diarization error) jika kanal agen dan pelanggan diproses terpisah. Latihan: tentukan strategi konversi kanal untuk 3 skenario (podcast 2 mikrofon split, rapat Zoom 1 kanal mono, rekaman HP stereo).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma beamformer larik mikrofon multi-elemen tingkat perangkat keras secara mendalam.</p>
<h4>Keterkaitan</h4><p>Mempermudah integrasi aplikasi call center dan rapat di Bab 19–20.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan rekaman stereo agen-pelanggan menjadi satu kanal mono sebelum transkripsi sehingga membuang informasi identitas pembicara gratis.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Ekstraksi Fitur Akustik: Spectrogram, Log-Mel, dan MFCC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan representasi frekuensi-waktu yang dipakai ASR modern, mulai dari STFT, skala persepsi Mel, log-Mel filterbank untuk Whisper, hingga MFCC untuk Kaldi dan GMM-HMM.</p>
<details>
<summary><h3>A. Short-Time Fourier Transform (STFT) dan Spectrogram Daya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah bingkai waktu menjadi representasi spektrum magnitudo dan daya.</p>
<h4>Poin bahasan</h4><p>Setiap bingkai 25 ms (400 sampel) diberi zero-padding ke ukuran FFT daya dua (misalnya 512 sampel) agar komputasi FFT cepat; hasil bilangan kompleks diubah menjadi spektrum magnitudo atau daya kuadrat yang disusun sepanjang waktu membentuk spectrogram.</p>
<h4>Definisi &amp; notasi</h4><p>X[k, t] = FFT(w[n] × x[n + tH]). Jumlah bin unik = N_fft / 2 + 1 (untuk N_fft=512, ada 257 bin dari 0 hingga 8.000 Hz).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih N_fft = 512 (atau 400 untuk Whisper STFT dengan hop 160). 2. Hitung magnitudo |X[k,t]| dan daya |X[k,t]|^2. 3. Ambil logaritma untuk kompresi rentang dinamis persepsi manusia (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dengan f_s = 16.000 Hz dan N_fft = 512, jarak antar bin frekuensi adalah 16.000 / 512 = 31,25 Hz. Bin ke-32 merepresentasikan frekuensi 32 × 31,25 = 1.000 Hz. Latihan: hitung resolusi frekuensi untuk N_fft = 1024 pada 16 kHz.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuktian algoritma Cooley-Tukey radix-2 FFT maupun optimasi SIMD tingkat rendah.</p>
<h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk proyeksi bank filter Mel pada subbab 3.B.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa informasi fase dibuang pada spectrogram daya klasik dan dapat menurunkan akurasi pada kasus pemisahan suara berat.</p>
</details>
<details>
<summary><h3>B. Skala Persepsi Mel dan Filterbank Segitiga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan resolusi frekuensi fitur ASR dengan kepekaan telinga manusia.</p>
<h4>Poin bahasan</h4><p>Pendengaran manusia lebih peka membedakan perbedaan nada di frekuensi rendah (misal 200 vs 300 Hz) dibanding frekuensi tinggi (misal 5.200 vs 5.300 Hz). Skala Mel melengkungkan sumbu frekuensi dan memakai 40–128 filter segitiga yang saling tumpang tindih.</p>
<h4>Definisi &amp; notasi</h4><p>m(f) = 2595 × log10(1 + f / 700). Kebalikannya: f(m) = 700 × (10^(m/2595) - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan f_min (0–20 Hz) dan f_max (8.000 Hz untuk 16 kHz). 2. Ubah keduanya ke skala Mel. 3. Bagi rentang Mel menjadi M+2 titik berjarak sama. 4. Konversi kembali ke Hz dan petakan ke bin FFT untuk membentuk bobot segitiga (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f = 1.000 Hz setara m = 2595 × log10(1 + 1000/700) ≈ 1.000 Mel; sedangkan f = 4.000 Hz setara ≈ 2.146 Mel (bukan 4.000 Mel). Latihan: hitung nilai Mel untuk 500 Hz, 2.000 Hz, dan 8.000 Hz.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kurva psikoakustik masking MPEG/Opus yang menjadi topik kompresi codec Buku 28.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung oleh input log-Mel Whisper pada Bab 13 (80 bin untuk v1/v2, 128 bin untuk v3).</p>
<h4>Kesalahan umum</h4><p>Menggunakan filterbank linear tanpa skala Mel sehingga sebagian besar dimensi fitur habis pada frekuensi tinggi yang kurang pembeda vokal.</p>
</details>
<details>
<summary><h3>C. Log-Mel Filterbank untuk Model Saraf Modern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun fitur log-Mel 80 dan 128 kanal beserta penskalaan standar Whisper.</p>
<h4>Poin bahasan</h4><p>Model Transformer dan Conformer tidak memerlukan DCT karena lapisan self-attention dan konvolusi dapat memanfaatkan korelasi antar pita Mel secara langsung. Whisper menghitung log10 terklip pada rentang 8 dB-equivalent dari nilai maksimum lalu menskalakannya ke rentang sekitar [-1, 1].</p>
<h4>Definisi &amp; notasi</h4><p>S_logmel = log10(max(S_mel, 1e-10)). Clipping = max(S_logmel, max(S_logmel) - 8,0). Normalisasi Whisper = (S_clipped + 4,0) / 4,0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung STFT N_fft=400, hop=160 pada audio 30 detik (480.000 sampel → 3.000 bingkai). 2. Kalikan matriks filterbank Mel (80×201 atau 128×201). 3. Terapkan log10, pemangkasan rentang dinamis, dan normalisasi akhir (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk 30 detik audio pada Whisper v2, tensor masukan berukuran (80, 3000) bernilai float32, memakan 80 × 3000 × 4 = 960.000 byte (sekitar 937,5 KiB). Latihan: hitung ukuran memori tensor fitur untuk Whisper large-v3 (128 bin Mel) dalam float16.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas ekstraksi embedding pembicara (x-vector/ECAPA-TDNN) untuk verifikasi biometrik suara.</p>
<h4>Keterkaitan</h4><p>Merupakan antarmuka data utama untuk arsitektur Conformer (Bab 10) dan Whisper (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Memasukkan jumlah bin Mel 80 ke bobot Whisper large-v3 yang mewajibkan 128 bin sehingga inferensi gagal atau rusak.</p>
</details>
<details>
<summary><h3>D. Mel-Frequency Cepstral Coefficients (MFCC) dan Delta</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan ekstraksi koefisien cepstral yang didekorelasi untuk sistem GMM-HMM.</p>
<h4>Poin bahasan</h4><p>Pada GMM dengan kovarians diagonal, fitur yang saling berkorelasi antar pita Mel merusak akurasi estimasi probabilitas. Discrete Cosine Transform (DCT) mendekorelasi log-Mel menjadi 13 koefisien statis; turunan pertama (delta) dan kedua (delta-delta) menambah informasi dinamika menjadi 39 dimensi.</p>
<h4>Definisi &amp; notasi</h4><p>c[n] = sum_m(log(E_m) × cos(pi × n × (m - 0,5) / M)). Fitur lengkap = [c_0..c_12, delta_0..delta_12, delta2_0..delta2_12] = 39 dimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil 26–40 kanal energi log-Mel. 2. Terapkan DCT dan simpan koefisien rendah 0–12. 3. Hitung regresi lokal delta pada jendela t±2 bingkai. 4. Hitung delta-delta dari deret delta (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: klip 2 detik dengan hop 10 ms menghasilkan sekitar 200 bingkai; matriks MFCC 39 dimensi memiliki 200 × 39 = 7.800 nilai float. Latihan: jelaskan mengapa koefisien MFCC ke-0 kadang diganti log-energi total bingkai.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar eigenvektor PCA/LDA untuk reduksi dimensi di Kaldi (disinggung ringkas di Bab 6).</p>
<h4>Keterkaitan</h4><p>Digunakan oleh model akustik GMM-HMM klasik (Bab 5) dan resep dasar Kaldi (Bab 6).</p>
<h4>Kesalahan umum</h4><p>Memakai MFCC 13 dimensi tanpa delta/delta-delta pada GMM-HMM sehingga model kehilangan informasi kecepatan perubahan antar fonem.</p>
</details>
<details>
<summary><h3>E. Cepstral Mean and Variance Normalization (CMVN) dan Fitur Mentah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan normalisasi saluran statistik dengan pendekatan encoder gelombang mentah.</p>
<h4>Poin bahasan</h4><p>Saluran mikrofon atau telepon meninggalkan bias aditif tetap pada domain log-spektrum; CMVN mengurangi rata-rata (mean) dan membagi dengan simpangan baku (variance) per pembicara atau ujaran untuk meniadakan efek saluran. Sebaliknya, wav2vec 2.0 melewati fitur rekayasa tangan dan belajar langsung dari gelombang 1D melalui CNN.</p>
<h4>Definisi &amp; notasi</h4><p>f_norm[t, d] = (f[t, d] - mu_d) / sigma_d. CNN 1D front-end wav2vec 2.0 memiliki stride total 320 sampel (20 ms pada 16 kHz).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk batch offline, hitung mu dan sigma per pembicara. 2. Untuk streaming, gunakan rata-rata bergerak kausal (sliding window CMVN). 3. Bandingkan ketahanan terhadap perubahan mikrofon dengan fitur mentah wav2vec 2.0 (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran gain mikrofon +6 dB menambahkan konstanta tetap pada seluruh bingkai log-Mel; setelah pengurangan mean per ujaran, efek +6 dB terhapus seluruhnya. Latihan: diskusikan mengapa CMVN per ujaran berisiko tidak stabil pada klip sangat pendek (kurang dari 0,5 detik).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemisahan gaung adaptif (WPE/dereverberation) tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pengolahan fitur tradisional dengan encoder konvolusi wav2vec 2.0 (Bab 11).</p>
<h4>Kesalahan umum</h4><p>Menghitung statistik CMVN memakai data masa depan saat merancang pipeline streaming waktu nyata sehingga terjadi kebocoran kausalitas.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Fonem, Alofon, Kamus Pelafalan, dan Satuan Sub-Kata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani sinyal suara dengan satuan linguistik tertulis, mulai dari fonem dan simbol IPA hingga algoritma sub-kata BPE/WordPiece yang menggantikan leksikon manual pada ASR ujung-ke-ujung.</p>
<details>
<summary><h3>A. Fonem, Alofon, dan Notasi International Phonetic Alphabet (IPA)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi satuan bunyi pembeda makna beserta variasi pengucapannya.</p>
<h4>Poin bahasan</h4><p>Fonem adalah satuan bunyi terkecil yang membedakan arti kata (misal /p/ dan /b/ pada 'paku' dan 'baku'); alofon adalah variasi realisasi fisik fonem sesuai konteks. Notasi IPA memberikan lambang baku lintas bahasa, sementara Arpabet lazim pada korpus Inggris AS.</p>
<h4>Definisi &amp; notasi</h4><p>Pasangan minimal = dua kata yang berbeda tepat satu fonem dan berbeda makna. Transkripsi fonemik memakai /.../ sedangkan fonetik memakai [...].</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inventarisasi jumlah fonem bahasa target (bahasa Indonesia baku ~26–32 fonem tergantung analisis diftong; Inggris AS ~39–44 fonem). 2. Petakan simbol IPA ke himpunan ASCII agar aman pada skrip pelatihan. 3. Tandai kasus homofon untuk model bahasa (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dalam bahasa Indonesia, kata 'kalah' (/k a l a h/) dan 'palah' membentuk pasangan minimal konsonan awal; dalam bahasa Inggris, kata 'write' dan 'right' memiliki pelafalan identik /R AY T/. Latihan: tuliskan representasi fonem untuk 5 kata serapan teknis yang sering muncul di podcast Indonesia.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas linguistik historis atau tata bunyi dialektologi komparatif.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemetaan state HMM (Bab 5) dan kamus L.fst pada WFST Kaldi (Bab 6).</p>
<h4>Kesalahan umum</h4><p>Menganggap satu huruf tertulis selalu berkorespondensi 1-ke-1 dengan satu fonem, terutama pada bahasa Inggris atau kata serapan.</p>
</details>
<details>
<summary><h3>B. Kamus Pelafalan (Lexicon) dan Grapheme-to-Phoneme (G2P)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun pemetaan kata ke urutan fonem serta menangani kata baru (OOV).</p>
<h4>Poin bahasan</h4><p>Kamus pelafalan (seperti CMUdict untuk bahasa Inggris) memasangkan kata dengan satu atau lebih variasi pengucapan. Untuk kata di luar kosakata (Out-of-Vocabulary/OOV), model G2P berbasis aturan atau neural (seq2seq/Transformer) memprediksi deret fonemnya.</p>
<h4>Definisi &amp; notasi</h4><p>OOV = kata uji yang tidak tercatat dalam kamus L. G2P = fungsi pemetaan deret huruf (grafem) ke deret fonem.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dari kamus dasar terverifikasi. 2. Tambahkan entri khusus domain (nama obat, nama daerah, akronim). 3. Latih atau jalankan model G2P untuk mengisi pelafalan kata baru. 4. Validasi probabilitas variasi pelafalan pada data audio nyata (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: akronim 'SQL' sering diucapkan sebagai /ɛs kjuː ɛl/ maupun /siːkwəl/, sehingga kamus yang baik memuat keduanya. Latihan: rancang 6 entri leksikon domain teknologi dengan variasi pelafalan Indonesia-Inggris.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perancangan kamus morfologi penuh untuk modul TTS (Text-to-Speech).</p>
<h4>Keterkaitan</h4><p>Berinteraksi langsung dengan komposisi transducer L.fst di Bab 6.</p>
<h4>Kesalahan umum</h4><p>Membiarkan nama produk atau akronim domain absen dari kamus sehingga decoder memaksakan kata lain yang berbunyi mirip (halusinasi kata OOV).</p>
</details>
<details>
<summary><h3>C. Pemodelan Konteks Akustik: Monophone vs Triphone</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pengaruh koartikulasi bunyi tetangga pada realisasi akustik fonem.</p>
<h4>Poin bahasan</h4><p>Pengucapan fonem berubah akibat posisi lidah sebelum dan sesudah bunyi tersebut (koartikulasi). Model monophone memperlakukan fonem secara terisolasi, sedangkan triphone memodelkan fonem pusat beserta tetangga kiri dan kanannya (a-b+c).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah triphone teoretis untuk P fonem adalah P^3; untuk P=40 terdapat 64.000 kemungkinan triphone sehingga perlu pengikatan state (senone/decision-tree tying).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Latih model awal monophone untuk alignment kasar. 2. Ekspansi ke triphone berdasarkan konteks kiri-kanan. 3. Gunakan pohon keputusan fonetik untuk menggabungkan konteks langka menjadi beberapa ribu senone (Povey dkk., 2011).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari 64.000 kombinasi triphone teoretis, pengikatan pohon keputusan biasanya memadatkannya menjadi 2.000–6.000 senone yang terlatih baik. Latihan: hitung rasio pemadatan jika 40 fonem membentuk triphone dan diikat menjadi 4.000 senone.</p>
<h4>Batas Cakupan</h4><p>Tidak merinci formulasi pemisahan simpul entropy/likelihood pada pohon keputusan C++ Kaldi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan hierarki pelatihan bertahap di Bab 5 (GMM-HMM) dan C.fst di Bab 6.</p>
<h4>Kesalahan umum</h4><p>Melatih triphone penuh tanpa pengikatan state sehingga ribuan kombinasi konteks langka mengalami overfitting parah.</p>
</details>
<details>
<summary><h3>D. Tokenisasi Sub-Kata: Karakter, BPE, dan SentencePiece</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggantikan kamus fonem manual dengan satuan sub-kata fleksibel pada ASR E2E.</p>
<h4>Poin bahasan</h4><p>ASR berbasis karakter bebas dari masalah OOV namun menghasilkan deret token panjang dan sulit menangkap ejaan tidak teratur. Byte-Pair Encoding (BPE) dan SentencePiece menggabungkan pasangan karakter tersering menjadi sub-kata seimbang (misal 500–51.865 token).</p>
<h4>Definisi &amp; notasi</h4><p>BPE ukuran kosakata V = karakter dasar + jumlah operasi penggabungan (merge). Whisper memakai kosakata byte-level BPE berukuran 50.257 (Inggris) atau 51.865 (multibahasa v3).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis model (CTC lebih sering memakai karakter/BPE kecil 100–1.000 token; Attention/Whisper memakai BPE besar). 2. Latih tokenizer pada korpus teks bersih. 3. Pastikan simbol kosong/blank dan token kontrol tidak bertabrakan dengan teks (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kata 'pengenalan' dapat dipecah menjadi sub-kata ['peng', 'enal', 'an'] (3 token), mengurangi panjang deret dari 10 karakter menjadi 3 langkah decoder. Latihan: bandingkan jumlah token dan kecepatan dekode antara kosakata 30 karakter dan 2.000 BPE pada satu kalimat panjang.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori kompresi teks lossless atau tokenisasi khusus untuk LLM generatif umum.</p>
<h4>Keterkaitan</h4><p>Menjadi unit target keluaran pada CTC (Bab 8), Attention (Bab 9), wav2vec 2.0 (Bab 12), dan Whisper (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Memakai kosakata BPE terlalu besar (misal 50.000 token) pada dataset fine-tuning CTC kecil (10 jam) sehingga sebagian besar token jarang muncul.</p>
</details>
<details>
<summary><h3>E. Penanganan Angka, Tanda Baca, dan Code-Switching</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola variasi ortografi lisan-tertulis serta campuran bahasa dalam satu kalimat.</p>
<h4>Poin bahasan</h4><p>Model ASR harus konsisten memetakan kata bilangan, satuan, mata uang, serta dua bahasa dalam satu ujaran (code-switching). Kesalahan konsistensi ortografi antara data latih dan data uji sering memicu kenaikan semu WER.</p>
<h4>Definisi &amp; notasi</h4><p>TN = Text Normalization (tulisan ke lisan saat pelatihan). ITN = Inverse Text Normalization (lisan ke tulisan saat inferensi).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan pedoman penulisan angka (selalu huruf saat evaluasi WER murni, lalu ITN di tampilan akhir). 2. Gunakan token kosakata multibahasa bersama untuk kasus code-switching. 3. Uji konsistensi penulisan singkatan dan tanda hubung (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: transkrip 'rp 50.000' dan 'lima puluh ribu rupiah' akan dinilai sebagai galat 100% jika dibandingkan langsung tanpa normalisasi. Latihan: susun 5 aturan normalisasi teks khusus untuk evaluasi transkripsi percakapan bisnis Indonesia.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma rule-based grammar FST berskala penuh untuk semua bahasa dunia.</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan metrik normalisasi teks evaluasi di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi output Whisper bertanda baca dan huruf kapital langsung terhadap ground truth huruf kecil tanpa tanda baca sehingga WER melonjak palsu.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Fondasi ASR Klasik: GMM-HMM dan Alignment Paksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur generatif klasik GMM-HMM, algoritma pelatihan Baum-Welch/Viterbi, serta nilai praktis forced alignment untuk pelabelan waktu presisi tinggi.</p>
<details>
<summary><h3>A. Formulasi Bayesian Noisy Channel pada ASR</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan tujuan dasar pengenalan wicara memakai teorema Bayes.</p>
<h4>Poin bahasan</h4><p>ASR klasik mencari urutan kata W* yang memaksimalkan P(W|O) dengan memisahkannya menjadi Model Akustik P(O|W) dan Model Bahasa P(W). Penyebut P(O) konstan terhadap kandidat W sehingga diabaikan saat pencarian maksimum.</p>
<h4>Definisi &amp; notasi</h4><p>W* = argmax_W [P(O|W) × P(W)] = argmax_W [log P(O|W) + alpha × log P(W) + beta × |W|], dengan alpha bobot LM dan beta bonus panjang kata.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung skor akustik log-likelihood dari fitur tiap bingkai. 2. Hitung skor probabilitas urutan kata dari model bahasa. 3. Gabungkan dalam domain logaritma untuk mencegah underflow numerik (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika log P(O|W1) = -120 dan log P(W1) = -10 (alpha=1, beta=0), skor total = -130; kandidat W2 dengan (-122, -4) memperoleh skor -126 sehingga menang. Latihan: hitung ulang pemenang jika bobot bahasa alpha dinaikkan menjadi 2,0.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas inferensi variasional Bayesian penuh untuk estimasi posterior parameter.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan matematis pemisahan AM/LM di Kaldi (Bab 6) dan shallow fusion pada E2E (Bab 7).</p>
<h4>Kesalahan umum</h4><p>Mengalikan ratusan probabilitas bingkai dalam skala linear (bukan logaritma) sehingga nilai langsung membulat menjadi nol (floating-point underflow).</p>
</details>
<details>
<summary><h3>B. Hidden Markov Model (HMM) untuk Topologi Fonem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan durasi waktu dan transisi antar bagian bunyi fonem.</p>
<h4>Poin bahasan</h4><p>Setiap fonem lazim dimodelkan sebagai HMM left-to-right 3 state (awal, tengah, akhir) untuk menangkap sifat akustik pembukaan, stabil, dan penutupan bunyi. Setiap state memancarkan vektor fitur akustik sesuai distribusi emisi.</p>
<h4>Definisi &amp; notasi</h4><p>Lambda = (A, B, pi). A = matriks probabilitas transisi a_ij; B = distribusi emisi b_j(o_t); pi = distribusi awal. Topologi Bakis melarang lompatan mundur.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan 3 state pengemisi per fonem ditambah state non-emisi masuk/keluar. 2. Batasi transisi hanya self-loop (i→i) dan maju (i→i+1). 3. Kalibrasi probabilitas transisi terhadap rata-rata durasi fonem (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: fonem dengan self-loop a_ii = 0,8 memiliki ekspektasi durasi 1 / (1 - 0,8) = 5 bingkai (50 ms pada hop 10 ms) di state tersebut. Latihan: hitung ekspektasi durasi 3 state identik jika tiap state memiliki a_ii = 0,75.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas model semi-Markov eksplisit berdurasi non-geometris secara rinci.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke komponen probabilitas emisi GMM (5.C) dan transisi graf H.fst (Bab 6).</p>
<h4>Kesalahan umum</h4><p>Mengizinkan transisi mundur bebas pada HMM fonem sehingga urutan bunyi awal-tengah-akhir kehilangan struktur temporal wicara.</p>
</details>
<details>
<summary><h3>C. Gaussian Mixture Model (GMM) sebagai Model Emisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan kepadatan probabilitas vektor fitur MFCC dalam setiap state HMM.</p>
<h4>Poin bahasan</h4><p>Satu distribusi Gaussian tidak cukup memodelkan ragam aksen dan gender. GMM menggabungkan K komponen Gaussian berbobot dengan kovarians diagonal agar estimasi parameter efisien dan cepat dihitung pada puluhan ribu state.</p>
<h4>Definisi &amp; notasi</h4><p>b_j(o) = sum_k=1^K c_jk × N(o; mu_jk, Sigma_jk), dengan sum c_jk = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi satu Gaussian per state. 2. Lakukan pemecahan komponen (splitting) bertahap (misal 1 → 2 → 4 → 8 → 16 campuran). 3. Perbarui bobot, rata-rata, dan variansi memakai algoritma Expectation-Maximization (EM).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4.000 senone × 16 Gaussian × 39 dimensi diagonal memerlukan 4.000 × 16 × (2×39 + 1) = 5.056.000 parameter float (~19,3 MiB). Latihan: hitung selisih jumlah parameter jika kovarians diagonal diganti kovarians penuh 39×39.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas estimasi Subspace GMM (SGMM) lanjutan yang ada di riset Kaldi awal.</p>
<h4>Keterkaitan</h4><p>Menjelaskan keterbatasan representasi generatif yang kemudian digantikan oleh DNN-HMM (Yu &amp; Deng, 2015).</p>
<h4>Kesalahan umum</h4><p>Menggunakan matriks kovarians penuh tanpa regularisasi lantai variansi (variance floor) sehingga matriks menjadi singular pada state berdata sedikit.</p>
</details>
<details>
<summary><h3>D. Algoritma Viterbi, Forward-Backward, dan Baum-Welch</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pencarian jalur terbaik, perhitungan total likelihood, dan pelatihan EM.</p>
<h4>Poin bahasan</h4><p>Forward-Backward menghitung probabilitas total semua jalur dan statistik posterior okupansi state; Baum-Welch memakai statistik tersebut untuk memperbarui parameter HMM-GMM; Viterbi menemukan satu jalur state paling mungkin saat dekode maupun alignment.</p>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu Viterbi dan Forward-Backward = O(N^2 × T), di mana N jumlah state dan T jumlah bingkai. Dengan beam pruning, ruang pencarian dipangkas drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi parameter seragam (flat start). 2. Hitung variabel alpha/beta atau jalur Viterbi di domain log. 3. Akumulasi statistik cukup (sufficient statistics). 4. Ulangi iterasi EM hingga kenaikan log-likelihood mendatar (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada kalimat 300 bingkai dengan 100 state aktif tanpa pruning, Viterbi mengevaluasi hingga 100 × 100 × 300 = 3.000.000 transisi (turun di bawah 100.000 pada topologi left-to-right + beam). Latihan: telusuri jalur Viterbi sederhana pada 2 state dan 3 bingkai pengamatan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas turunan pembuktian konvergensi global teorema EM secara kalkulus murni.</p>
<h4>Keterkaitan</h4><p>Prinsip dynamic programming yang juga mendasari CTC Forward-Backward pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan tujuan Baum-Welch (jumlah semua jalur) dengan Viterbi (hanya satu jalur maksimum) saat menghitung likelihood evaluasi.</p>
</details>
<details>
<summary><h3>E. Forced Alignment dan Penggunaan Praktis Timestamp Fonem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan transkrip yang sudah diketahui ke rekaman suara untuk memperoleh stempel waktu presisi.</p>
<h4>Poin bahasan</h4><p>Forced alignment membatasi graf pencarian HMM hanya pada satu urutan kata yang sudah diketahui sehingga Viterbi mengembalikan waktu mulai dan selesai tiap fonem/kata dengan ketelitian puluhan milidetik. Teknik ini vital untuk subtitel presisi, dataset TTS, dan studi fonetik.</p>
<h4>Definisi &amp; notasi</h4><p>Alignment = pasangan (unit, t_mulai, t_selesai) hasil argmax jalur Viterbi terkendala transkrip W.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan audio bersih 16 kHz dan transkrip kata terverifikasi. 2. Konversi transkrip menjadi urutan fonem lewat kamus. 3. Jalankan Viterbi terkendala graf. 4. Ekspor hasil ke format TextGrid atau JSON timestamp (Rabiner &amp; Juang, 1993).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: forced alignment pada kata 'saya' berdurasi 420 ms memetakan /s/ (0–110 ms), /a/ (110–230 ms), /j/ (230–310 ms), /a/ (310–420 ms). Latihan: sebutkan 2 penyebab utama forced alignment gagal pada audio kuliah (misal kata transkrip terlewat atau musik latar keras).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyelarasan otomatis tingkat buku audio penuh multi-jam memakai pencocokan potongan CTC.</p>
<h4>Keterkaitan</h4><p>Dapat dibandingkan langsung dengan estimasi cross-attention timestamp pada Whisper di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menjalankan forced alignment memakai transkrip yang salah ketik atau tidak memuat jeda tawa/batuk sehingga batas waktu bergeser massal.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Weighted Finite-State Transducer (WFST) dan Arsitektur Kaldi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas kerangka dekode klasik berkinerja tinggi berbasis graf HCLG di Kaldi, termasuk komposisi, determinisasi, minimisasi, dan arsitektur DNN-HMM hibrida.</p>
<details>
<summary><h3>A. Konsep Graf WFST dan Semiring Log/Tropical</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami cara kerja transducer berbobot sebagai penyatu semua komponen ASR.</p>
<h4>Poin bahasan</h4><p>WFST memetakan pita simbol masukan ke pita simbol keluaran sambil mengakumulasi bobot sepanjang jalur. Semiring tropical (min-plus) dipakai untuk pencarian jalur terbaik Viterbi, sedangkan semiring log dipakai untuk penjumlahan probabilitas.</p>
<h4>Definisi &amp; notasi</h4><p>Transducer T = (Sigma, Delta, Q, I, F, E, lambda, rho). Tropical semiring: a (+) b = min(a, b), a (x) b = a + b, dengan bobot berupa negatif log-probabilitas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Representasikan tiap pengetahuan ASR sebagai WFST terpisah. 2. Gunakan bobot -log P agar probabilitas tinggi bernilai kecil (biaya rendah). 3. Cari jalur biaya minimum dari state awal ke state akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika dua jalur memiliki probabilitas 0,6 (-log=0,51) dan 0,2 (-log=1,61), operator tropical min memilih jalur biaya 0,51. Latihan: hitung biaya total jalur 3 busur dengan probabilitas 0,8, 0,5, dan 0,9 di domain -ln.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuktian aljabar teori otomata formal dan generalisasi semiring k-shortest-path.</p>
<h4>Keterkaitan</h4><p>Fondasi matematis resep penyusunan graf HCLG pada subbab 6.B (Povey dkk., 2011).</p>
<h4>Kesalahan umum</h4><p>Menukar tanda bobot positif dan negatif sehingga decoder justru memilih transkrip berprobabilitas paling kecil.</p>
</details>
<details>
<summary><h3>B. Komposisi Graf HCLG: H, C, L, dan G</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun empat transducer utama menjadi satu graf pencarian terpadu.</p>
<h4>Poin bahasan</h4><p>H.fst memetakan senone HMM ke triphone konteks; C.fst memetakan triphone ke monophone; L.fst memetakan fonem ke kata (leksikon); G.fst menyimpan probabilitas model bahasa n-gram. Keempatnya dikomposisi dan dioptimalkan menjadi HCLG.fst.</p>
<h4>Definisi &amp; notasi</h4><p>HCLG = min(det(H o det(C o det(L o G)))). Simbol disambiguasi (#0, #1, ...) menjaga sifat determinisasi pada homofon.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun G.fst dari ARPA LM. 2. Komposisi L dan G lalu determinisasi. 3. Komposisi dengan C (konteks triphone). 4. Komposisi dengan H (topologi HMM). 5. Minimisasi dan sisipkan bobot akhir (Povey dkk., 2011).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ketika suatu kata memiliki dua variasi pelafalan dalam L.fst, simbol #1 dan #2 mencegah tabrakan determinisasi saat menggabungkan ke L o G. Latihan: gambarkan alur masukan-keluaran keempat graf dari senone ID di kiri hingga kata teks di kanan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas skrip bash internal OpenFst tingkat sumber C++.</p>
<h4>Keterkaitan</h4><p>Menjadi mekanisme inti dekode Kaldi dan juga relevan untuk CTC-WFST rescoring (Bab 7–8).</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan simbol disambiguasi pada kamus dengan homofon sehingga proses determinisasi membeku atau meledak secara memori.</p>
</details>
<details>
<summary><h3>C. Arsitektur Hibrida DNN-HMM / TDNN di Kaldi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengganti estimasi probabilitas GMM dengan jaringan saraf dalam (DNN/TDNN).</p>
<h4>Poin bahasan</h4><p>Dalam sistem hibrida, HMM dan WFST tetap mengatur struktur waktu dan bahasa, sementara DNN/TDNN (Time-Delay Neural Network) memprediksi probabilitas posterior senone P(s|o_t). Sebelum masuk ke dekode, posterior dibagi prior state P(s) untuk menghasilkan pseudo-likelihood.</p>
<h4>Definisi &amp; notasi</h4><p>p(o_t | s) sebanding dengan P(s | o_t) / P(s), sehingga dalam log domain skor = log P(s | o_t) - acoustic_prior_scale × log P(s).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Dapatkan label alignment senone per bingkai dari GMM-HMM. 2. Latih TDNN/chain model dengan fungsi loss cross-entropy atau LF-MMI. 3. Kalibrasi faktor prior saat inferensi pada decoder HCLG (Povey dkk., 2011).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika posterior senone diam P(sil|o)=0,4 dan prior sil=0,2, rasio likelihood = 2,0; tanpa pembagian prior, senone dominan diam mendominasi prediksi. Latihan: hitung rasio likelihood dua senone dengan posterior sama (0,3) tetapi prior 0,1 dan 0,5.</p>
<h4>Batas Cakupan</h4><p>Tidak merinci penurunan gradien LF-MMI (Lattice-Free Maximum Mutual Information) di tingkat kode CUDA.</p>
<h4>Keterkaitan</h4><p>Menjembatani era GMM-HMM (Bab 5) menuju arsitektur saraf penuh (Bab 8–10).</p>
<h4>Kesalahan umum</h4><p>Memasukkan log-posterior langsung ke decoder WFST tanpa mengurangi log-prior state sehingga sistem terlalu sering memprediksi keheningan.</p>
</details>
<details>
<summary><h3>D. Beam Search, Lattice Generation, dan Acoustic Scale</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengontrol kompromi antara kecepatan dekode, memori, dan akurasi pencarian.</p>
<h4>Poin bahasan</h4><p>Decoder mempertahankan sekumpulan token hipotesis aktif yang biayanya berada dalam rentang 'beam' dari hipotesis terbaik saat ini. Keluaran tidak hanya 1-best, melainkan graf lattice ringkas berisi alternatif kalimat berprobabilitas tinggi untuk rescoring.</p>
<h4>Definisi &amp; notasi</h4><p>Batas aktif = best_cost + beam. Skala akustik (acwt) lazim bernilai 0,083–0,1 untuk menyetarakan rentang dinamis skor akustik dengan skor LM (Povey dkk., 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan beam utama (misal 13–16) dan lattice_beam (6–8). 2. Jalankan token passing Bingkai demi bingkai. 3. Pangkas hipotesis di luar max_active token (misal 7.000). 4. Hasilkan lattice untuk rescoring LM lebih besar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan beam dari 16 ke 10 dapat mempercepat dekode 2× lipat, namun berisiko memangkas jalur benar pada bagian audio bising. Latihan: jelaskan efek menaikkan acoustic weight (acwt) dari 0,08 ke 0,25 terhadap keseimbangan AM vs LM.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas optimasi dekode paralel multi-thread pada server GPU.</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan teknik rescoring N-gram/neural di Bab 7 dan beam search Whisper di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menetapkan max_active terlalu rendah pada percakapan cepat sehingga hipotesis benar terpotong sebelum mencapai akhir kalimat.</p>
</details>
<details>
<summary><h3>E. Adaptasi Pembicara (i-vector, fMLLR) dan Kegunaan Kaldi Hari Ini</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran fitur identitas saluran serta posisi strategis Kaldi di era model fondasi.</p>
<h4>Poin bahasan</h4><p>Kaldi mendukung vektor pembicara ringkas (i-vector 100 dimensi) yang digabung dengan fitur MFCC 40 dimensi agar TDNN mengenali variasi aksen dan saluran. Hingga kini Kaldi/k2/Sherpa-ONNX tetap populer untuk aplikasi tertanam CPU offline, tata bahasa ketat, dan perangkat IoT.</p>
<h4>Definisi &amp; notasi</h4><p>Input TDNN-i-vector = [MFCC (40 dim), i-vector (100 dim)] = 140 dimensi per bingkai.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekstrak i-vector secara online atau per pembicara. 2. Gunakan resep standar Kaldi atau runtime ringan Sherpa-ONNX untuk produksi. 3. Evaluasi penggunaan RAM dan RTF pada target perangkat keras (Povey dkk., 2011).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada Raspberry Pi tanpa GPU, model Zipformer/TDNN berbasis k2/Sherpa-ONNX dapat berjalan 0,1× RTF dengan RAM di bawah 200 MB. Latihan: sebutkan 2 alasan industri masih memilih Kaldi/WFST dibanding Whisper untuk sistem perintah mesin pabrik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi build Docker atau kompilasi CMake Kaldi di sistem operasi tertentu.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan paradigma hibrida sebelum memasuki model E2E di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mencampur extractor i-vector yang dilatih di domain telepon 8 kHz pada model akustik wideband 16 kHz.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pemodelan Bahasa N-Gram dan Rescoring Transkripsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja model bahasa n-gram dalam memisahkan kalimat wajar dari kalimat janggal pada hipotesis ASR serta integrasinya lewat shallow fusion dan lattice rescoring.</p>
<details>
<summary><h3>A. Probabilitas Urutan Kata dan Asumsi Markov Orde-(n-1)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peluang kemunculan kata berdasarkan n-1 kata sebelumnya.</p>
<h4>Poin bahasan</h4><p>Model bahasa (LM) memperkirakan kewajaran deret kata P(w_1,...,w_m). Karena menghitung sejarah penuh tidak mungkin secara statistik, asumsi Markov membatasi konteks hanya pada n-1 kata terakhir (bigram n=2, trigram n=3, 4-gram n=4).</p>
<h4>Definisi &amp; notasi</h4><p>P(w_i | w_1..w_i-1) ≈ P(w_i | w_i-n+1..w_i-1). Perplexity PPL = P(w_1..w_N)^(-1/N).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung frekuensi n-gram dan (n-1)-gram dari korpus teks bersih. 2. Gunakan estimasi MLE sebagai baseline. 3. Evaluasi kualitas LM dengan metrik perplexity (semakin rendah semakin baik) pada data validasi (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kalimat uji sepanjang 10 kata dengan total log2 P = -40 memiliki perplexity 2^(-(-40)/10) = 2^4 = 16. Latihan: hitung perplexity jika total log2 P membaik menjadi -30 untuk kalimat 10 kata yang sama.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pelatihan arsitektur LLM kausal miliaran parameter.</p>
<h4>Keterkaitan</h4><p>Mendukung konstruksi G.fst pada Bab 6 dan rescoring hipotesis CTC pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memakai perplexity LM sebagai satu-satunya indikator tanpa memverifikasi penurunan WER aktual pada data uji audio.</p>
</details>
<details>
<summary><h3>B. Smoothing Kneser-Ney dan Backoff</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah probabilitas nol pada kombinasi kata yang belum pernah muncul saat pelatihan.</p>
<h4>Poin bahasan</h4><p>Estimasi frekuensi mentah memberi peluang nol pada frasa baru. Modified Kneser-Ney smoothing mengurangi sedikit massa probabilitas dari n-gram terlihat (discounting) dan mendistribusikannya ke konteks lebih pendek berdasarkan keragaman konteks kata.</p>
<h4>Definisi &amp; notasi</h4><p>Format ARPA menyimpan log10 probabilitas dan log10 bobot backoff untuk tiap entri n-gram. P_KN(w_i | w_i-1) menggabungkan diskon d dengan bobot continuation count.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun n-gram order 3 atau 4 menggunakan KenLM. 2. Terapkan Modified Kneser-Ney smoothing. 3. Simpan dalam format ARPA lalu pangkas (prune) n-gram berfrekuensi sangat rendah agar ukuran berkas ringkas (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kata 'Francisco' sering muncul di belakang 'San', tetapi jarang berdiri sendiri; Kneser-Ney menurunkan probabilitas unigram continuation-nya sehingga tidak sembarangan menebak 'Francisco' pada kata lain. Latihan: jelaskan perbedaan antara absolute discounting sederhana dan continuation probability.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis algoritma estimasi parameter diskon D1, D2, D3+.</p>
<h4>Keterkaitan</h4><p>Prasyarat teknis penggunaan KenLM untuk pyctcdecode pada Bab 8 dan 12.</p>
<h4>Kesalahan umum</h4><p>Memakai LM tanpa smoothing sehingga satu kata atau bigram asing membuat seluruh probabilitas kalimat langsung menjadi nol.</p>
</details>
<details>
<summary><h3>C. First-Pass Decoding vs Second-Pass Rescoring</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan pencarian cepat awal dengan penyempurnaan urutan kata berbobot besar.</p>
<h4>Poin bahasan</h4><p>Memuat LM 5-gram atau neural besar langsung di dalam graf dekode pertama membuat memori membengkak. Strategi two-pass memakai LM kecil (3-gram terpangkas) saat first-pass untuk menghasilkan N-best list atau lattice, lalu menilai ulang dengan LM besar di tahap kedua.</p>
<h4>Definisi &amp; notasi</h4><p>Skor rescore = score_AM + alpha_2 × log P_LM_besar(W) + beta × |W|. Jumlah N-best lazim 10–100 kandidat.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hasilkan N-best list atau lattice memakai graf/model cepat. 2. Hitung ulang skor bahasa tiap kandidat menggunakan LM 4/5-gram atau Transformer LM. 3. Pilih kandidat dengan skor gabungan terbaik (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lattice dari 3-gram berisi 20 kandidat; rescoring dengan 5-gram menambahkan hanya 5–15 ms per kalimat namun dapat menurunkan WER relatif 5–12%. Latihan: buat diagram alur two-pass antara akustik Conformer, 3-gram, dan rescorer neural.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas speculative decoding untuk LLM teks generatif.</p>
<h4>Keterkaitan</h4><p>Berlaku pada Kaldi (Bab 6), CTC beam search (Bab 8), maupun pasca-koreksi ASR (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Menetapkan N=1 saat first-pass lalu berharap rescoring dapat memperbaiki kesalahan — padahal hanya 1 kandidat yang tersedia.</p>
</details>
<details>
<summary><h3>D. Shallow Fusion dan Contextual Biasing Kata Khusus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan model bahasa eksternal dan daftar istilah domain pada saat inferensi.</p>
<h4>Poin bahasan</h4><p>Shallow fusion menambahkan bobot skor LM eksternal ke log-probabilitas decoder di setiap langkah token. Contextual biasing memberi bonus tambahan pada kata khusus (nama kontak, nama obat, merek) agar ASR lebih peka terhadap istilah langka pengguna.</p>
<h4>Definisi &amp; notasi</h4><p>Score_t = log P_ASR(y_t | y_kurang t, X) + lambda_LM × log P_LM(y_t | y_kurang t) + b_hotword.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan daftar hotword domain (biasanya puluhan hingga ratusan istilah). 2. Beri bobot bonus kecil (+1 hingga +3 dalam skala log) saat prefiks cocok. 3. Uji pada rekaman yang tidak mengandung hotword untuk memantau false positive (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada asisten rumah sakit, pemberian bonus hotword +1,5 untuk 'amoksisilin' mengubah salah tebak 'amo si silin' menjadi benar tanpa merusak kalimat biasa. Latihan: rancang eksperimen grid search sederhana untuk parameter lambda_LM (0,1; 0,3; 0,5; 0,7) dan bonus hotword.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal prompt decoder Whisper (diulas khusus di Bab 14).</p>
<h4>Keterkaitan</h4><p>Diaplikasikan langsung pada skenario call center dan nama produk di Bab 20.</p>
<h4>Kesalahan umum</h4><p>Memberi bobot hotword terlalu besar (+10) sehingga setiap bunyi mirip langsung dipaksa menjadi nama merek tertentu.</p>
</details>
<details>
<summary><h3>E. Kompresi Model Bahasa dengan KenLM Trie dan Quantization</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkecil jejak memori model bahasa agar layak dijalankan pada server ringan atau perangkat tepi.</p>
<h4>Poin bahasan</h4><p>Berkas ARPA teks berukuran ratusan megabyte hingga gigabyte. KenLM mengubahnya menjadi format biner terkompresi (trie dengan kuantisasi bobot 8-bit) sehingga pembacaan acak jauh lebih cepat dan penggunaan RAM turun drastis.</p>
<h4>Definisi &amp; notasi</h4><p>Format biner KenLM: probing (tercepat, RAM lebih besar) vs trie (lebih hemat RAM hingga 50–70% dengan sedikit tambahan waktu lookup).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi berkas .arpa ke .binary memakai build_binary. 2. Gunakan flag trie dengan kuantisasi -q 8 -b 8 bila RAM terbatas. 3. Ukur penurunan RAM dan dampak perubahan WER (biasanya kurang dari 0,1%) (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: model 4-gram teks 1,2 GB dapat dipadatkan menjadi berkas biner trie terkuantisasi sekitar 220 MB dan dimuat dalam waktu kurang dari 1 detik. Latihan: bandingkan trade-off antara probing dan trie untuk server cloud ber-RAM 64 GB vs ponsel RAM 4 GB.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma Huffman atau arithmetic coding generik di luar KenLM.</p>
<h4>Keterkaitan</h4><p>Menyiapkan LM ringkas untuk inferensi CTC wav2vec 2.0 di Bab 12 dan optimasi Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memuat berkas ARPA teks mentah berukuran gigabyte di produksi sehingga startup layanan membutuhkan waktu puluhan detik.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Connectionist Temporal Classification (CTC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme CTC yang memungkinkan jaringan saraf menyelaraskan deret bingkai suara panjang dengan deret huruf pendek secara otomatis tanpa label alignment per bingkai.</p>
<details>
<summary><h3>A. Masalah Penyelarasan Urutan dan Peran Token Blank</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana CTC menyamakan panjang masukan T dan target U tanpa segmentasi manual.</p>
<h4>Poin bahasan</h4><p>Input audio memiliki ratusan bingkai (T), sementara teks hanya puluhan karakter (U), dengan T jauh lebih besar dari U. CTC menambahkan satu simbol khusus blank (epsilon) dan mendefinisikan fungsi pemetaan collapse B(pi) yang menghapus duplikat berurutan lalu menghapus semua simbol blank (Graves dkk., 2006).</p>
<h4>Definisi &amp; notasi</h4><p>B('h-h-ee--l-ll-o') = 'hello'. Blank memisahkan dua huruf kembar berurutan ('l-l' → 'll', sedangkan 'll' → 'l').</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tambahkan tepat 1 indeks token blank ke kosakata target (ukuran output = V + 1). 2. Periksa bahwa setiap target memenuhi T ≥ U + jumlah pasangan huruf kembar. 3. Latih encoder memprediksi distribusi softmax di tiap bingkai t.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk target 'apa', jalur 'a-p-a', 'aa-pp-a', dan '-a--p-a-' semuanya terpetakan ke 'apa'; namun 'a-ll-o' menghasilkan 'alo', sedangkan 'a-l-l-o' menghasilkan 'allo'. Latihan: tulis 4 jalur CTC berbeda panjang 6 yang menghasilkan kata 'baca'.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas ekstensi CTC multi-label atau graf segmentasi berbasis RNN-Transducer penuh.</p>
<h4>Keterkaitan</h4><p>Fondasi fungsi loss fine-tuning wav2vec 2.0 pada Bab 11–12.</p>
<h4>Kesalahan umum</h4><p>Menyamakan token blank CTC dengan spasi antar kata (' ') — keduanya merupakan simbol berbeda yang wajib dipisahkan.</p>
</details>
<details>
<summary><h3>B. Fungsi Loss CTC dan Algoritma Forward-Backward</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan tujuan pelatihan CTC dengan menjumlahkan probabilitas seluruh jalur penyelarasan sah.</p>
<h4>Poin bahasan</h4><p>CTC memaksimalkan log-probabilitas total P(l|x) = sum_pi in B^-1(l) P(pi|x) dengan asumsi independensi bersyarat antar bingkai. Karena jumlah jalur bertumbuh eksponensial, algoritma Forward-Backward pada urutan l' (target yang disisipi blank di awal, akhir, dan antar karakter) menghitungnya dalam O(T × |l'|).</p>
<h4>Definisi &amp; notasi</h4><p>P(pi|x) = prod_t=1^T y_pi_t^t. Panjang urutan ber-blank |l'| = 2U + 1. Loss CTC = -ln P(l|x).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bentuk urutan l' berpanjang 2U+1 dengan blank di indeks genap. 2. Inisialisasi alpha pada t=1 untuk dua indeks pertama. 3. Hitung rekursi forward dalam domain log-sum-exp agar stabil. 4. Hitung gradien terhadap logits menggunakan variabel alpha dan beta (Graves dkk., 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk kata 4 huruf 'buku' (U=4), urutan l' memiliki 2(4)+1 = 9 posisi: [-, b, -, u, -, k, -, u, -]. Untuk klip T=100 bingkai, perhitungan Forward hanya memerlukan sekitar 900 langkah. Latihan: tuliskan urutan l' untuk kata 'makan' dan hitung ukuran tabel DP bila T=80.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas implementasi kernel CUDA warp-level pada warpctc/PyTorch CTCLoss.</p>
<h4>Keterkaitan</h4><p>Mewarisi teknik dynamic programming Forward-Backward dari Bab 5 (HMM).</p>
<h4>Kesalahan umum</h4><p>Menggunakan rata-rata linear alih-alih log-sum-exp sehingga nilai loss berubah menjadi NaN atau inf pada kalimat panjang.</p>
</details>
<details>
<summary><h3>C. Greedy Decoding vs Prefix Beam Search dengan LM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kecepatan argmax per bingkai dengan pencarian prefiks berbobot model bahasa.</p>
<h4>Poin bahasan</h4><p>Greedy decoding mengambil token argmax di tiap bingkai lalu menjalankan fungsi B(pi). Meski sangat cepat, greedy mengabaikan penggabungan probabilitas beberapa jalur menuju teks yang sama dan tidak memakai LM. Prefix beam search menjumlahkan jalur berprefiks sama dan menyisipkan skor KenLM.</p>
<h4>Definisi &amp; notasi</h4><p>Skor prefiks total = P_blank(p) + P_nonblank(p) dikombinasikan dengan P_LM(p)^alpha × |p|^beta.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan greedy decoding sebagai baseline tercepat. 2. Aktifkan prefix beam search (misal beam_width = 50–100) dengan KenLM (pyctcdecode) untuk memperbaiki ejaan dan homofon. 3. Ukur kenaikan waktu inferensi vs penurunan WER (Graves dkk., 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dua jalur 'k-a-t-a' (0,28) dan 'k-a-t-t'→'kat' (0,25) dan 'ka-t-a' (0,22); greedy hanya melihat satu jalur puncak tunggal (misal 0,28), sedangkan prefix beam menjumlahkan 'k-a-t-a' + 'ka-t-a' = 0,50 sehingga memilih 'kata'. Latihan: jelaskan kapan greedy sudah cukup dibanding prefix beam search.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi server REST API untuk pyctcdecode.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke kompresi KenLM Bab 7 dan evaluasi wav2vec 2.0 Bab 12.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa jalur 'a-' dan 'a' berujung pada prefiks sama saat memperluas beam search sehingga probabilitasnya tidak dijumlahkan.</p>
</details>
<details>
<summary><h3>D. Asumsi Independensi Bersyarat dan Keterbatasan CTC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis kelemahan struktural CTC dalam menangkap ketergantungan antar kata.</p>
<h4>Poin bahasan</h4><p>CTC memprediksi probabilitas token y_t hanya berdasarkan representasi encoder X, tanpa mengkondisikannya pada token teks yang telah dihasilkan sebelumnya. Akibatnya, kemampuan bahasa implisit CTC lebih lemah daripada model attention/decoder autoregresif sehingga sering memerlukan LM eksternal.</p>
<h4>Definisi &amp; notasi</h4><p>P_CTC(pi|X) = prod_t P(pi_t | X), berbeda dengan model autoregresif P(y_i | y_kurang i, X).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Amati pola galat ejaan fonetik namun salah makna (misal 'selamat pagi' menjadi 'slamat pgi'). 2. Atasi dengan shallow fusion LM eksternal atau pelatihan gabungan hibrida CTC/Attention. 3. Pertimbangkan RNN-T atau Whisper jika konteks kalimat panjang dominan (Graves dkk., 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tanpa LM, model CTC sering menuliskan kata majemuk atau serapan secara fonetik ('eksposur' menjadi 'ekspuser'). Menambahkan 4-gram KenLM umumnya menurunkan WER 15–35% relatif pada korpus percakapan. Latihan: sebutkan 2 ciri khas kesalahan ejaan CTC dibandingkan halusinasi model Attention.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bukti teoretis kapasitas ekspresif lapisan Transformer terdalam.</p>
<h4>Keterkaitan</h4><p>Menjelaskan motivasi lahirnya arsitektur Sequence-to-Sequence Attention pada Bab 9 dan hybrid CTC/Attention.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan seluruh tanda spasi dari kosakata CTC sehingga keluaran menyatu menjadi satu untaian huruf panjang tak terbaca.</p>
</details>
<details>
<summary><h3>E. Sifat Puncak (Peaky Behavior) dan Ekstraksi Timestamp CTC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan probabilitas tajam CTC untuk estimasi stempel waktu kata ringan.</p>
<h4>Poin bahasan</h4><p>Model CTC yang telah konvergen cenderung memancarkan probabilitas mendekati 1,0 untuk token blank di hampir semua bingkai dan memunculkan lonjakan tajam 1–2 bingkai tepat pada tengah tiap karakter. Sifat ini sangat efisien untuk penyelarasan cepat, tetapi durasi batas akhir huruf bisa tampak lebih pendek dari durasi akustik asli.</p>
<h4>Definisi &amp; notasi</h4><p>Timestamp token ≈ indeks bingkai puncak t_peak × stride (misal 20 ms pada wav2vec 2.0).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil deret argmax dan indeks waktu tiap transisi token non-blank. 2. Kelompokkan karakter di antara token spasi menjadi objek kata. 3. Tambahkan margin toleransi kecil (±40–80 ms) jika dipakai untuk pemotongan audio atau subtitel (Graves dkk., 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada model wav2vec 2.0 ber-stride 20 ms, lonjakan karakter 'a' di bingkai 50 menunjukkan posisi sekitar 50 × 20 ms = 1.000 ms. Latihan: bandingkan keunggulan timestamp CTC (cepat, monontonik) terhadap cross-attention Whisper (Bab 14).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma Viterbi segmentasi fonetik tingkat milidetik di luar lonjakan CTC.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan timestamp pada Bab 5.E dan Bab 14.D.</p>
<h4>Kesalahan umum</h4><p>Menganggap rentang bingkai non-blank CTC persis sama dengan durasi fisik awal-hingga-akhir suatu fonem tanpa memperhitungkan perilaku spiky.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Sequence-to-Sequence Attention dan Encoder-Decoder ASR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur Listen-Attend-Spell (LAS) dan Transformer Encoder-Decoder yang mengaitkan suara dan teks secara autoregresif tanpa asumsi independensi bersyarat CTC.</p>
<details>
<summary><h3>A. Mekanisme Encoder-Decoder Autoregresif (LAS &amp; Transformer)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami arsitektur dua blok yang memetakan sinyal audio ke kalimat secara berurutan.</p>
<h4>Poin bahasan</h4><p>Encoder memadatkan urutan fitur akustik panjang (misal 1.500 bingkai) melalui lapisan konvolusi subsampling menjadi representasi laten lebih pendek (misal 375–750 langkah). Decoder autoregresif menghasilkan satu token teks tiap langkah dengan membaca token sebelumnya dan konteks encoder.</p>
<h4>Definisi &amp; notasi</h4><p>P(Y|X) = prod_i=1^U P(y_i | y_1..y_i-1, H), dengan H = Encoder(X). Token khusus: SOS (mulai) dan EOS (berhenti).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Subsampling temporal 2×–4× agar panjang urutan encoder efisien. 2. Bangun blok self-attention dan feed-forward pada encoder. 3. Latih decoder menggunakan teacher forcing dan fungsi loss cross-entropy (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: klip 10 detik (1.000 bingkai log-Mel 10 ms) setelah subsampling 4× menghasilkan 250 vektor laten encoder; biaya kuadratik attention turun 16× dibanding tanpa subsampling (1.000^2 vs 250^2). Latihan: hitung rasio penghematan memori matriks attention jika faktor subsampling dinaikkan dari 2× ke 4×.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas arsitektur decoder kausal murni untuk LLM teks non-audio.</p>
<h4>Keterkaitan</h4><p>Menjadi pola dasar arsitektur Conformer (Bab 10) dan Whisper (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Melupakan subsampling pada encoder sehingga urutan audio 30 detik (3.000 bingkai) menghasilkan matriks self-attention 3.000×3.000 yang boros VRAM.</p>
</details>
<details>
<summary><h3>B. Scaled Dot-Product Attention dan Cross-Attention</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan cara decoder memilih bagian audio yang relevan saat memprediksi setiap token.</p>
<h4>Poin bahasan</h4><p>Self-attention di encoder menghubungkan konteks akustik antar bingkai; cross-attention di decoder memakai vektor Query (Q) dari status decoder saat ini untuk mencocokkan Key (K) dan mengambil Value (V) dari keluaran encoder. Pembagian akar d_k menjaga stabilitas gradien softmax.</p>
<h4>Definisi &amp; notasi</h4><p>Attention(Q, K, V) = softmax((Q × K^T) / sqrt(d_k)) × V. Multi-head membagi dimensi d_model ke h kepala paralel dengan d_k = d_model / h.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proyeksikan input decoder ke Q dan keluaran encoder ke K, V. 2. Hitung skor kesamaan dan bagi dengan sqrt(d_k). 3. Terapkan mask kausal pada self-attention decoder agar tidak mengintip token masa depan. 4. Hitung jumlah berbobot V (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk Whisper small (d_model=768, h=12), setiap kepala attention memiliki dimensi d_k = 768 / 12 = 64, sehingga faktor skala sqrt(d_k) = 8,0. Latihan: hitung d_k dan faktor skala untuk model dengan d_model=1.280 dan h=20 kepala (Whisper large).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian FlashAttention atau PagedAttention di tingkat manajemen memori GPU SRAM.</p>
<h4>Keterkaitan</h4><p>Mekanisme inti penyelarasan di Whisper (Bab 13) dan ekstraksi timestamp di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Tidak memasang causal mask pada self-attention decoder sehingga saat pelatihan model hanya menyalin token target masa depan tanpa belajar memprediksi.</p>
</details>
<details>
<summary><h3>C. Teacher Forcing, Label Smoothing, dan Exposure Bias</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola perbedaan kondisi antara pelatihan (input target benar) dan inferensi (input prediksi sendiri).</p>
<h4>Poin bahasan</h4><p>Teacher forcing mempercepat pelatihan dengan selalu memberi token ground truth sebelumnya ke decoder; namun saat inferensi model harus memakai prediksinya sendiri sehingga satu salah langkah bisa merembet (exposure bias). Label smoothing mencegah keyakinan berlebih pada satu kelas.</p>
<h4>Definisi &amp; notasi</h4><p>Loss cross-entropy dengan label smoothing epsilon: target benar bernilai 1 - epsilon, kelas lain berbagi epsilon / (V - 1). Nilai lazim epsilon = 0,1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan teacher forcing saat pelatihan paralel. 2. Terapkan label smoothing 0,1 untuk memperbaiki kalibrasi softmax. 3. Mitigasi exposure bias memakai beam search atau scheduled sampling (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dengan V=1.000 token dan epsilon=0,1, probabilitas target ideal kelas benar adalah 0,90 dan 999 kelas lainnya masing-masing 0,0001. Latihan: jelaskan mengapa keyakinan terlalu tajam (tanpa smoothing) dapat memperburuk hasil beam search.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik reinforcement learning sequence-level seperti minimum Bayes risk (MBR) training.</p>
<h4>Keterkaitan</h4><p>Menjelaskan perilaku halusinasi berulang saat exposure bias terjadi di Whisper (Bab 15).</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai epsilon terlalu besar (misal 0,5) sehingga prediksi token menjadi kabur dan WER memburuk.</p>
</details>
<details>
<summary><h3>D. Hybrid CTC/Attention untuk Stabilitas Penyelarasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan sifat monotonik CTC dengan akurasi bahasa decoder attention.</p>
<h4>Poin bahasan</h4><p>Attention murni tidak memiliki batasan monotonik sehingga terkadang melompat maju/mundur atau mengulang suku kata pada audio panjang. Pelatihan multi-task memakai encoder bersama dengan kepala CTC dan kepala Attention menstabilkan konvergensi secara drastis.</p>
<h4>Definisi &amp; notasi</h4><p>L_total = lambda × L_CTC + (1 - lambda) × L_Attention, dengan bobot lazim lambda = 0,3 saat pelatihan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang lapisan proyeksi linear CTC di atas keluaran encoder. 2. Hitung gabungan loss selama pelatihan. 3. Saat inferensi, lakukan joint decoding atau gunakan CTC sebagai filter arah monotonik (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada korpus bicara spontan, sistem hibrida CTC/Attention (lambda=0,3) mencapai konvergensi 2× lebih cepat dan jauh lebih jarang memotong akhir kalimat dibanding attention murni. Latihan: tuliskan rumus skor gabungan jika bobot CTC saat pelatihan diubah menjadi 0,2.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detil modul library ESPnet baris per baris.</p>
<h4>Keterkaitan</h4><p>Menjembatani Bab 8 (CTC) dan arsitektur Conformer pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menempatkan cabang CTC pada lapisan awal encoder yang terlalu rendah sebelum informasi konteks kalimat terbentuk.</p>
</details>
<details>
<summary><h3>E. RNN-Transducer (RNN-T) untuk ASR Streaming</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenal arsitektur ujung-ke-ujung favorit untuk dikte ponsel waktu nyata.</p>
<h4>Poin bahasan</h4><p>Berbeda dari encoder-decoder attention yang menunggu seluruh segmen audio selesai, RNN-T (dan Conformer-T) terdiri atas Encoder akustik, Prediction Network (pengganti LM ringan), dan Joint Network yang memproses bingkai secara kausal dan memancarkan token atau blank begitu yakin.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga komponen: f_t = Encoder(x_≤t), g_u = Predictor(y_≤u), z_t,u = Joint(f_t, g_u).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rancang encoder kausal (chunked attention/convolution). 2. Jaga Prediction Network kecil (1–2 lapis LSTM/stateless). 3. Batasi jumlah token per bingkai (max_symbols_per_step) agar inferensi streaming tidak tersangkut (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada keyboard ponsel offline, model stateless-transducer berukuran 60 MB mampu memancarkan kata dengan latensi kurang dari 150 ms setelah suku kata diucapkan. Latihan: bandingkan keunggulan utama RNN-T terhadap Whisper untuk aplikasi dikte suara langsung.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis rekursi forward-backward 2D kisi RNN-T secara menyeluruh.</p>
<h4>Keterkaitan</h4><p>Menjadi pilihan utama pada strategi streaming waktu nyata di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai encoder non-kausal (melihat masa depan penuh) pada klaim sistem streaming sehingga latensi nyata melonjak menjadi beberapa detik.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Arsitektur Conformer dan Pemodelan Konteks Lokal-Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas arsitektur Conformer yang memadukan kelebihan CNN (fitur lokal) dan Transformer (ketergantungan global) sehingga menjadi tulang punggung banyak sistem ASR terbaik.</p>
<details>
<summary><h3>A. Mengapa Menggabungkan Konvolusi dan Self-Attention?</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kekuatan komplementer antara pola lokal dan konteks kalimat penuh.</p>
<h4>Poin bahasan</h4><p>Transformer unggul menangkap ketergantungan jarak jauh antar kata, namun kurang efisien pada korelasi lokal halus seperti transisi konsonan-vokal dalam 50 ms. Sebaliknya, CNN unggul mengekstrak pola lokal namun punya medan reseptif terbatas. Conformer menggabungkan keduanya secara efisien (Gulati dkk., 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Conformer block: 1/2 FFN → Multi-Head Self-Attention → Convolution Module → 1/2 FFN → LayerNorm.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Petakan kebutuhan fitur akustik lokal (forman, ledakan konsonan) vs global (tema kalimat, tata bahasa). 2. Susun blok berpola Macaron (dua FFN setengah langkah). 3. Tambahkan koneksi residual di setiap sub-modul.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada LibriSpeech, model Conformer-M (30,7M parameter) mampu melampaui Transformer Transducer berukuran 139M parameter (Gulati dkk., 2020). Latihan: sebutkan satu contoh fenomena wicara lokal dan satu fenomena global yang sama-sama memengaruhi ejaan transkrip.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian riset terbaru di luar struktur baku Conformer 2020 seperti Zipformer secara detail implementasi.</p>
<h4>Keterkaitan</h4><p>Pengembangan langsung dari encoder Transformer pada Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menempatkan aktivasi tanpa koneksi residual sehingga pelatihan blok Conformer dalam (16+ lapis) mengalami gradien hilang.</p>
</details>
<details>
<summary><h3>B. Struktur Macaron Feed-Forward dan Aktivasi Swish</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan peran pasangan modul FFN setengah langkah dalam blok Conformer.</p>
<h4>Poin bahasan</h4><p>Terinspirasi dari Macaron-Net, Conformer membelah satu lapisan FFN besar menjadi dua modul FFN yang mengapit modul attention dan konvolusi, masing-masing diskalakan faktor 0,5 pada koneksi residual. Aktivasi Swish (SiLU) memberikan konvergensi lebih halus dibanding ReLU.</p>
<h4>Definisi &amp; notasi</h4><p>Swish(x) = x × sigmoid(x). Update Macaron: y = x + 0,5 × FFN(x). Rasio ekspansi FFN lazim = 4× d_model.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan pre-norm LayerNorm sebelum lapisan linear pertama. 2. Gunakan aktivasi Swish dan dropout (0,1). 3. Kembalikan ke dimensi d_model lalu tambahkan dengan faktor 0,5 ke jalur residual (Gulati dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada d_model=256, dimensi tersembunyi FFN adalah 1.024. Menggunakan dua modul FFN dengan faktor 0,5 menjaga kestabilan skala sinyal pada kedalaman 16–18 blok. Latihan: hitung nilai Swish(0), Swish(2), dan Swish(-2) secara hampiran.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perbandingan mendalam antara SwiGLU, GeGLU, dan Mish pada arsitektur LLM.</p>
<h4>Keterkaitan</h4><p>Berpasangan dengan sub-modul konvolusi pada 10.C.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan keluaran tiap FFN dengan 0,5 sehingga magnitudo aktivasi bertumbuh terlalu cepat di blok-blok akhir.</p>
</details>
<details>
<summary><h3>C. Modul Konvolusi Depthwise Separable dengan Gated Linear Unit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedah arsitektur konvolusi hemat parameter yang digunakan di dalam Conformer.</p>
<h4>Poin bahasan</h4><p>Modul konvolusi dimulai dengan pointwise convolution yang menggandakan kanal untuk Gated Linear Unit (GLU), diikuti 1D depthwise convolution berukuran kernel besar (misal k=31), BatchNorm, aktivasi Swish, pointwise convolution akhir, dan dropout.</p>
<h4>Definisi &amp; notasi</h4><p>GLU(a, b) = a * sigmoid(b). Parameter depthwise conv = k × d_model (jauh lebih hemat dari conv standar k × d_model^2).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan LayerNorm. 2. Jalankan pointwise conv d→2d lalu GLU kembali ke d. 3. Jalankan 1D depthwise conv (kernel 15–32) untuk menangkap konteks lokal ~150–320 ms. 4. Akhiri dengan BatchNorm, Swish, dan pointwise conv (Gulati dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dengan d_model=512 dan kernel k=31, konvolusi standar membutuhkan 31 × 512 × 512 = 8.126.464 parameter, sedangkan depthwise conv hanya 31 × 512 = 15.872 parameter (hemat lebih dari 500×). Latihan: hitung penghematan parameter untuk d_model=256 dan kernel k=15.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi kernel Triton atau cuDNN depthwise 1D.</p>
<h4>Keterkaitan</h4><p>Menjelaskan efisiensi ukuran Conformer-S (10,3M parameter) pada 10.E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan BatchNorm pada inferensi streaming batch=1 tanpa memanggil mode eval() sehingga statistik rata-rata dan variansi rusak.</p>
</details>
<details>
<summary><h3>D. Relative Positional Encoding dalam Multi-Head Self-Attention</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga konsistensi pengenalan pola akustik pada panjang kalimat yang beragam.</p>
<h4>Poin bahasan</h4><p>Encoding posisi sinusoidal absolut kurang fleksibel ketika model dilatih pada kalimat 5–10 detik namun diuji pada kalimat 25 detik. Conformer memakai relative positional encoding (gaya Transformer-XL) yang mengukur jarak relatif antar dua bingkai (i - j).</p>
<h4>Definisi &amp; notasi</h4><p>Skor perhatian memperhitungkan vektor jarak relatif R_i-j sehingga dua kata berjarak 5 bingkai memiliki bias perhatian sama di awal maupun akhir kalimat.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung matriks posisi relatif untuk rentang -(L-1) hingga +(L-1). 2. Tambahkan suku bias posisi ke perkalian QK^T sebelum softmax. 3. Gunakan dropout pada bobot attention (0,1) (Gulati dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pengucapan suku kata 'ba-pak' yang terjadi pada detik ke-1 atau detik ke-12 tetap memiliki jarak relatif sama (misal 8 bingkai) sehingga representasi relatif tetap konsisten. Latihan: sebutkan mengapa posisi absolut berisiko gagal saat menguji kalimat 2× lebih panjang dari data latih.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas RoPE (Rotary Position Embedding) atau ALiBi secara mendalam.</p>
<h4>Keterkaitan</h4><p>Bandingkan dengan positional embedding absolut terpelajari berbatas 30 detik pada Whisper (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Mencampur padding kanan tak bermasker dalam perhitungan jarak relatif sehingga perhatian membias ke area hening.</p>
</details>
<details>
<summary><h3>E. Skala Model Conformer (S, M, L) dan Efisiensi Parameter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan ukuran arsitektur Conformer dengan kapasitas komputasi dan dataset.</p>
<h4>Poin bahasan</h4><p>Paper Conformer mendefinisikan tiga skala standar: Small (~10,3M parameter, 16 lapis, d=144), Medium (~30,7M, 16 lapis, d=256), dan Large (~118,8M, 17 lapis, d=512). Pemilihan skala harus seimbang dengan jumlah jam data berlabel.</p>
<h4>Definisi &amp; notasi</h4><p>LibriSpeech test/test-other WER (dengan LM): Conformer-S 2,4%/5,6%, Conformer-M 2,0%/4,3%, Conformer-L 1,9%/3,9% (Gulati dkk., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan Conformer-S untuk perangkat tepi atau data kecil (kurang dari 100 jam). 2. Pilih Conformer-M untuk keseimbangan server produksi. 3. Pilih Conformer-L hanya bila tersedia ratusan hingga ribuan jam data dan GPU memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada RAM terbatas edge, Conformer-S (10,3M) dalam presisi FP32 hanya memakan sekitar 41 MB bobot (sekitar 11 MB pada INT8). Latihan: estimasi ukuran bobot FP16 dan INT8 untuk Conformer-L (118,8M parameter).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas resep hyper-parameter learning rate schedule Noam untuk ribuan GPU TPU.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemilihan arsitektur streaming modern pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memilih Conformer-L pada dataset domain 20 jam tanpa regularisasi atau pra-pelatihan sehingga model menghafal data latih.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Self-Supervised Learning pada Audio: wav2vec 2.0</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas paradigma belajar representasi wicara langsung dari audio mentah tanpa transkrip menggunakan wav2vec 2.0, termasuk masking laten, kuantisasi diskrit, dan contrastive loss.</p>
<details>
<summary><h3>A. Motivasi Self-Supervised Learning (SSL) pada Audio Tak Berlabel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa SSL membuka akses ASR untuk ribuan bahasa minim data.</p>
<h4>Poin bahasan</h4><p>Membuat transkripsi manual 1.000 jam wicara sangat mahal dan lambat, sedangkan rekaman audio mentah (radio, podcast, buku audio) tersedia dalam jumlah ratusan ribu jam. SSL memanfaatkan audio tak berlabel untuk mempelajari struktur fonetik dan konteks sebelum fine-tuning singkat (Baevski dkk., 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Pre-training = belajar dari audio mentah tanpa teks (LibriVox 60.000 jam). Fine-tuning = adaptasi dengan teks terbatas (10 menit, 1 jam, 10 jam).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan audio mentah domain target (16 kHz mono). 2. Lakukan pre-training SSL atau gunakan bobot publik seperti XLS-R multibahasa. 3. Fine-tune pada data berlabel kecil dengan CTC loss.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dengan pra-pelatihan 53.000 jam tak berlabel, wav2vec 2.0 LARGE yang di-fine-tune hanya memakai 10 menit data berlabel (48 rekaman) masih mencapai WER 4,8%/8,2% di LibriSpeech (Baevski dkk., 2020). Latihan: hitung rasio efisiensi data antara 10 menit vs 960 jam berlabel.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perbandingan mendalam terhadap HuBERT atau WavLM di luar konsep umum SSL.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi praktik fine-tuning bahasa sumber daya rendah di Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mengira model wav2vec 2.0 pra-latih murni (base/large tanpa fine-tuning) sudah bisa langsung menghasilkan transkrip teks.</p>
</details>
<details>
<summary><h3>B. Encoder Fitur Konvolusi 1D dan Masking Ruang Laten</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengolahan gelombang mentah dan penyembunyian rentang waktu laten.</p>
<h4>Poin bahasan</h4><p>Multi-layer CNN 1D mengonversi gelombang mentah 16 kHz menjadi urutan vektor laten z_1..z_T dengan stride total 320 sampel (20 ms per vektor, bidang reseptif 25 ms). Sejumlah rentang berturutan (misal 10 langkah = 200 ms) ditutup dengan vektor mask terpelajari sebelum masuk ke Transformer.</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi bingkai laten = 16.000 / 320 = 50 Hz (50 vektor per detik). Proporsi masking lazim sekitar 49% dari seluruh langkah waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Normalisasi gelombang masukan menjadi zero-mean unit-variance. 2. Lewatkan melalui 7 blok CNN 1D (stride 5,2,2,2,2,2,2 → hasil kali 320). 3. Pilih indeks mulai mask secara acak dan ganti M=10 langkah berturut-turut dengan token mask (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kalimat berdurasi 4 detik (64.000 sampel) menghasilkan 64.000 / 320 = 200 vektor laten. Mask sepanjang 10 langkah menyembunyikan 200 ms suara (kurang lebih satu suku kata). Latihan: verifikasi perkalian stride (5×2×2×2×2×2×2) dan hitung jumlah vektor untuk klip 15 detik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kode ekstraksi konvolusi PyTorch low-level.</p>
<h4>Keterkaitan</h4><p>Membedakan input mentah wav2vec 2.0 dengan input log-Mel Whisper di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Memasukkan audio 44,1 kHz langsung ke CNN wav2vec 2.0 sehingga laju bingkai berubah menjadi 137,8 Hz dan representasi fonem hancur.</p>
</details>
<details>
<summary><h3>C. Kuantisasi Vektor (Product Quantization) dan Gumbel-Softmax</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah representasi kontinu menjadi kamus satuan bunyi diskrit secara diferensiabel.</p>
<h4>Poin bahasan</h4><p>Target prediksi pada wav2vec 2.0 bukan vektor kontinu mentah, melainkan unit diskrit q_t yang dipelajari lewat Product Quantization (misal G=2 codebook × V=320 entri). Agar pemilihan argmax dapat dilatih dengan backpropagation, digunakan Gumbel-Softmax (straight-through estimator).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah kombinasi kode diskrit = V^G = 320^2 = 102.400 unit potensial. Forward memakai argmax; backward memakai gradien kontinu Gumbel-Softmax.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proyeksikan vektor laten tak bermasker z_t ke G grup × V logit. 2. Sampel derau Gumbel dan hitung probabilitas lunak bertemperatur tau. 3. Pilih kode argmax dari tiap codebook dan gabungkan (concatenate) menjadi q_t (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika G=2 codebook masing-masing berdimensi 128 dan V=320 entri, satu vektor terkuantisasi q_t memiliki dimensi 256 namun dapat mewakili 102.400 pola bunyi unik. Latihan: hitung jumlah kombinasi jika G=4 dan V=128.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian RVQ (Residual Vector Quantization) untuk codec neural audio.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke fungsi tujuan Contrastive dan Diversity Loss pada subbab 11.D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan temperatur Gumbel-Softmax tetap terlalu rendah sejak awal sehingga banyak entri codebook mati dan tak pernah dipilih.</p>
</details>
<details>
<summary><h3>D. Contrastive Loss dan Diversity Loss</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan fungsi biaya pra-pelatihan untuk mempelajari konteks suara sekaligus mencegah kolaps codebook.</p>
<h4>Poin bahasan</h4><p>Contrastive loss (InfoNCE) memaksa keluaran Transformer c_t pada posisi bermasker memiliki kemiripan kosinus tinggi dengan target diskrit benar q_t dibanding K=100 distraktor negatif dari kalimat yang sama. Diversity loss memaksimalkan entropi penggunaan codebook agar semua entri terpakai merata.</p>
<h4>Definisi &amp; notasi</h4><p>L = L_m + alpha × L_d, dengan alpha = 0,1. L_m = -log [exp(sim(c_t, q_t)/k) / sum exp(sim(c_t, q_tilde)/k)].</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil K=100 sampel negatif secara seragam dari posisi bermasker lain pada ucapan sama. 2. Hitung cosine similarity dengan temperatur k=0,1. 3. Tambahkan penalti entropi L_d agar pemakaian seluruh kode V seragam (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bila codebook hanya memakai 10 dari 320 entri (kolaps), entropi rendah dan diversity loss meningkat tajam sehingga mendorong gradien mengaktifkan 310 entri lainnya. Latihan: jelaskan mengapa distraktor diambil dari ucapan sama alih-alih pembicara berbeda (mencegah model hanya belajar identitas gender/saluran).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas formulasi matematis bound mutual information InfoNCE.</p>
<h4>Keterkaitan</h4><p>Landasan pelatihan pra-latih model lintas bahasa XLS-R pada 11.E.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan suku Diversity Loss saat melatih SSL dari nol sehingga model mengambil jalan pintas menggunakan hanya beberapa kode konstan.</p>
</details>
<details>
<summary><h3>E. wav2vec 2.0 BASE/LARGE dan Model Lintas Bahasa XLS-R</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih checkpoint pra-latih terbaik sesuai ukuran memori dan keragaman bahasa.</p>
<h4>Poin bahasan</h4><p>Tersedia ukuran BASE (95M parameter, 12 lapis Transformer, d=768) dan LARGE (317M parameter, 24 lapis Transformer, d=1024). Keluarga lintas bahasa XLSR-53 dan XLS-R (300M, 1B, 2B parameter) dilatih pada 128 bahasa termasuk Indonesia sehingga cocok sebagai titik awal adaptasi bahasa daerah.</p>
<h4>Definisi &amp; notasi</h4><p>XLS-R = Cross-lingual Speech Representation learning; dilatih pada ~436.000 jam audio publik dari 128 bahasa.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih wav2vec2-base untuk prototipe cepat atau GPU kecil (VRAM kurang dari 8 GB). 2. Pilih wav2vec2-xls-r-300m untuk fine-tuning bahasa Indonesia atau bahasa daerah. 3. Evaluasi ukuran memori dan kecepatan inferensi setelah ekspor (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bobot wav2vec2-xls-r-300m dalam FP32 memakan sekitar 1,2 GB VRAM, sedangkan dalam FP16 hanya sekitar 600 MB. Latihan: cocokkan 3 kasus (eksperimen mahasiswa VRAM 6 GB, transkripsi bahasa Jawa/Sunda, server produksi 16 GB) dengan checkpoint tepat.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas tata cara unggah bobot ke registri repositori model eksternal.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung dalam panduan langkah demi langkah fine-tuning pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Melakukan fine-tuning bahasa Indonesia memakai checkpoint wav2vec2-base-960h yang hanya pernah melihat bahasa Inggris.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Fine-Tuning wav2vec 2.0 untuk Bahasa Sumber Daya Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu alur praktis adaptasi model wav2vec 2.0 / XLS-R memakai CTC head untuk bahasa Indonesia, bahasa daerah, dan istilah domain khusus dengan data berlabel terbatas.</p>
<details>
<summary><h3>A. Kurasi Dataset, Pembersihan Transkrip, dan Pembagian Split</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan pasangan audio-teks bersih bebas kebocoran pembicara antar split.</p>
<h4>Poin bahasan</h4><p>Kualitas transkrip lebih menentukan dibanding volume mentah. Klip harus 16 kHz mono, berdurasi 1–20 detik, serta dipisahkan berdasarkan pembicara (speaker-disjoint) antara train, validation, dan test agar metrik WER jujur.</p>
<h4>Definisi &amp; notasi</h4><p>Speaker-disjoint split = tidak ada pembicara yang muncul sekaligus di data latih dan data uji. Rasio umum 80/10/10 atau 90/5/5.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Saring karakter khusus yang tidak diucapkan. 2. Konversi angka menjadi kata ejaan sesuai aturan bahasa target. 3. Buang klip berdurasi kurang dari 0,5 detik atau lebih dari 30 detik untuk mencegah OOM VRAM (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari 12 jam rekaman berita daerah, setelah membuang musik pembuka dan segmen tumpang tindih tersisa 9,5 jam bersih (~3.800 klip rata-rata 9 detik). Latihan: rancang pemisahan 20 pembicara ke train/dev/test tanpa kebocoran.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas mekanisme hukum izin perekaman publik (dibahas di Bab 21.A).</p>
<h4>Keterkaitan</h4><p>Memakai aturan ortografi dan normalisasi yang dirumuskan di Bab 4.E.</p>
<h4>Kesalahan umum</h4><p>Membagi dataset secara acak per kalimat sehingga pembicara sama muncul di train dan test, membuat WER tampak sangat bagus padahal tidak general.</p>
</details>
<details>
<summary><h3>B. Pembangunan Kosakata Karakter dan Kepala Linear CTC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambahkan lapisan klasifikasi di atas keluaran Transformer XLS-R untuk pelatihan CTC.</p>
<h4>Poin bahasan</h4><p>Semua huruf unik dari transkrip latih dikumpulkan menjadi vocab.json; spasi diganti simbol pemisah kata '|' agar jelas di log; lalu ditambahkan token unk dan pad (yang bertindak sebagai blank CTC di PyTorch/HuggingFace).</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran lapisan linear akhir = d_model × |V| (misal 1.024 × 30 = 30.720 parameter untuk XLS-R-300M dengan 30 karakter).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekstrak seluruh karakter unik dari split train saja. 2. Ganti karakter ' ' dengan '|'. 3. Tambahkan token pad (blank) dan unk. 4. Pasang dropout dan proyeksi linear di atas encoder (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: alfabet bahasa Indonesia huruf kecil (26 huruf) + '|' + unk + pad = 29 token. Untuk kata 'selamat pagi', target token menjadi ['s','e','l','a','m','a','t','|','p','a','g','i']. Latihan: periksa apakah tanda petik tunggal perlu dipertahankan untuk bahasa daerah tertentu.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembangunan kosakata BPE multibahasa 50.000 token.</p>
<h4>Keterkaitan</h4><p>Menerapkan mekanisme CTC loss yang dibahas di Bab 8.A–B.</p>
<h4>Kesalahan umum</h4><p>Memasukkan huruf kapital dan huruf kecil sebagai token berbeda pada dataset 5 jam sehingga kapasitas model terbagi dua tanpa manfaat.</p>
</details>
<details>
<summary><h3>C. Strategi Pembekuan Encoder, LayerNorm, dan SpecAugment</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga kestabilan bobot pra-latih saat fine-tuning pada dataset kecil.</p>
<h4>Poin bahasan</h4><p>Bagian feature extractor (7 lapis CNN 1D) biasanya dibekukan sepenuhnya (freeze) karena sudah mempelajari filter akustik universal. SpecAugment laten diterapkan dengan menutup sebagian rentang waktu dan kanal fitur agar model tidak menghafal sampel latih.</p>
<h4>Definisi &amp; notasi</h4><p>Laju belajar (learning rate) lazim 1e-4 hingga 3e-4 dengan warmup 10% langkah pertama; mask_time_prob = 0,05–0,075.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bekukan parameter CNN feature_extractor. 2. Aktifkan gradient checkpointing untuk menghemat VRAM hingga 40–60%. 3. Gunakan batch efektif 32 melalui gradient accumulation. 4. Pantau loss validasi setiap beberapa ratus langkah (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika GPU hanya muat batch_size=4, gunakan gradient_accumulation_steps=8 sehingga batch efektif = 4 × 8 = 32. Latihan: bandingkan dampak learning rate 3e-3 (terlalu besar) vs 3e-4 pada kestabilan CTC loss.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik LoRA/adapter secara mendalam untuk model multi-miliar parameter.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan arsitektur masking laten wav2vec 2.0 dari Bab 11.B.</p>
<h4>Kesalahan umum</h4><p>Tidak membekukan lapisan CNN awal pada dataset kurang dari 2 jam sehingga bobot pra-latih akustik rusak oleh gradien awal yang bising.</p>
</details>
<details>
<summary><h3>D. Integrasi Decoder KenLM Saat Evaluasi wav2vec 2.0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan galat ejaan keluaran CTC memakai model bahasa n-gram eksternal.</p>
<h4>Poin bahasan</h4><p>Fine-tuning pada dataset 5–20 jam jarang cukup untuk mempelajari semua kosakata bahasa. Menggabungkan logit wav2vec 2.0 dengan 4-gram KenLM melalui prefix beam search memperbaiki ejaan nama tempat, imbuhan, dan homofon secara signifikan.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter penyetelan: alpha (bobot LM, lazim 0,4–0,8) dan beta (bonus panjang kata, lazim 1,0–2,0).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekspor logit keluaran model pada data validasi (dev). 2. Lakukan pencarian grid pasangan (alpha, beta) pada dev. 3. Uji kombinasi terbaik sekali saja pada split test yang terpisah (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: model wav2vec 2.0 hasil 10 jam fine-tuning bahasa Indonesia turun dari WER greedy 18,4% menjadi 12,9% setelah ditambah 4-gram KenLM (penurunan relatif 29,9%). Latihan: hitung penurunan WER relatif jika WER turun dari 15,0% ke 12,0%.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fine-tuning neural LM Transformer terpisah untuk rescoring.</p>
<h4>Keterkaitan</h4><p>Menerapkan KenLM trie dari Bab 7.E dan prefix beam search dari Bab 8.C.</p>
<h4>Kesalahan umum</h4><p>Menyetel parameter alpha dan beta langsung pada data test sehingga hasil evaluasi menjadi terlalu optimistis.</p>
</details>
<details>
<summary><h3>E. Diagnostic Error Analysis pada Model Fine-Tuning</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan pola kesalahan transkripsi untuk merencanakan perbaikan data selanjutnya.</p>
<h4>Poin bahasan</h4><p>Analisis galat memisahkan kesalahan menjadi: salah eja fonetik (butuh LM/data lebih), salah potong kata majemuk, kata OOV domain, dan halusinasi pada bising latar. Pengelompokan ini mengarahkan penambahan data secara tepat sasaran.</p>
<h4>Definisi &amp; notasi</h4><p>Rincian WER = (Substitusi + Delesi + Insersi) / N_referensi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil 50 ucapan uji dengan WER tertinggi. 2. Labeli penyebab dominan tiap ucapan (bising, aksen, istilah baru, salah transkrip referensi). 3. Prioritaskan perbaikan pada kategori penyumbang galat terbesar (Baevski dkk., 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika 35% kesalahan berasal dari angka yang ditulis digit di referensi namun huruf di prediksi, perbaikan normalisasi langsung memangkas WER tanpa melatih ulang model. Latihan: kategorikan 4 contoh kesalahan transkripsi hipotetis ke S, D, atau I.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas alat pelabelan crowdsourcing berbasis web tertentu.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan praktis ke evaluasi formal pada Bab 16 dan adaptasi domain Bab 17.</p>
<h4>Kesalahan umum</h4><p>Langsung melatih ulang model 3× lebih lama tanpa memeriksa apakah transkrip ground truth memiliki banyak salah ketik.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Arsitektur OpenAI Whisper dan Supervisi Lemah Skala Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas desain arsitektur Transformer Encoder-Decoder Whisper, skala data supervisi lemah 680.000 jam, format token multitugas, serta perbandingan keluarga model tiny hingga large-v3-turbo.</p>
<details>
<summary><h3>A. Paradigma Supervisi Lemah 680.000 Jam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa Whisper mampu melakukan zero-shot transfer lintas domain dan bahasa.</p>
<h4>Poin bahasan</h4><p>Berbeda dari wav2vec 2.0 yang pra-latih tanpa teks lalu wajib fine-tuning, Whisper dilatih langsung memprediksi transkrip internet dalam jumlah sangat besar: 680.000 jam (sekitar 438.000 jam bahasa Inggris, 117.000 jam 96 bahasa lain, dan 125.000 jam pasangan terjemahan X→Inggris) pada v1/v2 (Radford dkk., 2023).</p>
<h4>Definisi &amp; notasi</h4><p>Supervisi lemah = pasangan audio-teks dari web yang disaring otomatis (buang transkrip hasil mesin/ASR lama, deteksi keselarasan bahasa).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa skala dan keragaman distribusi latih menggantikan kebutuhan fine-tuning untuk banyak kasus umum. 2. Waspadai bahasa sumber daya sangat rendah yang porsi jam latihnya kecil. 3. Periksa kualitas bahasa target pada tolok ukur sebelum produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada pengujian zero-shot lintas 14 dataset Inggris, Whisper melampaui model supervised terlatih khusus di satu dataset pada ketahanan distribusi luar (out-of-distribution robustness) (Radford dkk., 2023). Latihan: bandingkan trade-off pelatihan swa-supervisi (wav2vec 2.0) vs supervisi lemah (Whisper).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi korpus internal tertutup yang tidak dirilis ke publik.</p>
<h4>Keterkaitan</h4><p>Menjelaskan keunggulan zero-shot yang diulas pada perbandingan stack Bab 1.E.</p>
<h4>Kesalahan umum</h4><p>Menyangka semua 99 bahasa di Whisper memiliki akurasi setara bahasa Inggris tanpa mengecek porsi data latih bahasa tersebut.</p>
</details>
<details>
<summary><h3>B. Spesifikasi Encoder-Decoder dan Jendela Tetap 30 Detik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan dimensi input log-Mel, konvolusi subsampling, dan blok Transformer Whisper.</p>
<h4>Poin bahasan</h4><p>Semua input audio Whisper dipotong atau diisi keheningan (padding) menjadi jendela tepat 30 detik (3.000 bingkai log-Mel pada hop 10 ms). Dua lapisan Conv1D (kedua dengan stride 2) menurunkan resolusi waktu menjadi 1.500 posisi (20 ms per token encoder), lalu diproses oleh blok Transformer standar dengan positional embedding terpelajari.</p>
<h4>Definisi &amp; notasi</h4><p>Jendela input: 30 s × 16.000 Hz = 480.000 sampel → 3.000 bingkai Mel (80 bin v1/v2; 128 bin v3) → 1.500 vektor encoder (1 langkah = 20 ms).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Potong atau pad audio menjadi 30 detik. 2. Hitung log-Mel (80 atau 128 kanal). 3. Jalankan 2 lapis Conv1D (GELU) dan Transformer encoder. 4. Jalankan decoder autoregresif dengan cross-attention ke 1.500 vektor encoder (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: klip berdurasi hanya 4 detik tetap dipad menjadi 30 detik saat masuk ke encoder Whisper sehingga memakan FLOPs encoder sama dengan klip 30 detik penuh. Latihan: jelaskan mengapa batching beberapa klip atau VAD chunking sangat memengaruhi throughput Whisper.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas arsitektur alternatif encoder di luar spesifikasi resmi Whisper.</p>
<h4>Keterkaitan</h4><p>Melanjutkan ekstraksi log-Mel Bab 3.C dan mekanisme cross-attention Bab 9.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap audio 2 detik di Whisper memakan komputasi encoder 15× lebih kecil dari audio 30 detik — padahal keduanya tetap diproses sebagai 3.000 bingkai.</p>
</details>
<details>
<summary><h3>C. Format Token Multitugas dalam Satu Decoder</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana Whisper menyatukan deteksi bahasa, transkripsi, terjemahan, dan timestamp dalam satu urutan token.</p>
<h4>Poin bahasan</h4><p>Alih-alih menggunakan kepala klasifikasi terpisah, Whisper mengatur perilaku decoder melalui deret token kontrol khusus di awal konteks: startoftranscript, token bahasa (misal id atau en), token tugas (transcribe atau translate), serta token notimestamps atau penanda waktu terkuantisasi 0,02 detik.</p>
<h4>Definisi &amp; notasi</h4><p>Token timestamp: 0,00 s hingga 30,00 s dikuantisasi per 0,02 detik (20 ms), menghasilkan 1.501 token waktu khusus.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai decoder dengan SOT. 2. Prediksi atau paksa token bahasa sumber. 3. Tentukan tugas transcribe atau translate (ke bahasa Inggris). 4. Aktifkan atau matikan token timestamp. 5. Teruskan generasi teks hingga EOT (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: urutan prefiks transkripsi bahasa Indonesia bertimestamp adalah: [SOT, id, transcribe, 0.00, 'Selamat', 'pagi', 1.24, EOT]. Latihan: tuliskan perbedaan urutan token prefiks untuk tugas terjemahan wicara bahasa Jepang ke teks bahasa Inggris tanpa timestamp.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas modifikasi token khusus untuk tugas non-ASR seperti klasifikasi emosi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan fleksibilitas kontrol prompt dan timestamp pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Membiarkan Whisper menebak bahasa secara otomatis pada klip pendek kurang dari 2 detik sehingga kode bahasa salah terdeteksi (misal Indonesia terbaca Melayu atau Inggris).</p>
</details>
<details>
<summary><h3>D. Keluarga Model Whisper: Tiny, Base, Small, Medium, Large-v3, dan Turbo</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih ukuran model Whisper berdasarkan kompromi akurasi, VRAM, dan kecepatan.</p>
<h4>Poin bahasan</h4><p>Whisper hadir dalam berbagai kapasitas mulai dari tiny (39M parameter, 4 lapis) hingga large (1.550M parameter, 32 lapis). Varian large-v3 memakai 128 bin Mel dan dilatih lebih dari 5 juta jam data berlabel/pseudo-label; varian large-v3-turbo memangkas lapisan decoder dari 32 menjadi 4 agar jauh lebih cepat dengan akurasi hampir setara.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah parameter: tiny 39M, base 74M, small 244M, medium 769M, large-v3 1.550M, large-v3-turbo ~809M (32 encoder, 4 decoder).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai pengujian baseline dengan small atau large-v3-turbo. 2. Gunakan tiny/base hanya untuk perangkat sangat terbatas atau bahasa Inggris bersih. 3. Periksa VRAM yang tersedia (sekitar 1 GB untuk tiny/base hingga 4–10 GB untuk large tergantung kuantisasi) (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada GPU modern dengan FP16, large-v3-turbo menghasilkan kecepatan inferensi beberapa kali lipat lebih tinggi dibanding large-v3 karena bottleneck generasi autoregresif decoder menyusut dari 32 lapis menjadi 4 lapis. Latihan: pilih varian Whisper paling tepat untuk 3 skenario (laptop CPU tanpa GPU, server GPU 8 GB, batch arsip GPU 24 GB).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas model pihak ketiga di luar keluarga inti Whisper seperti Canary atau Parakeet secara mendalam.</p>
<h4>Keterkaitan</h4><p>Dasar pemilihan ukuran model pada strategi optimasi dan kuantisasi Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menggunakan varian khusus bahasa Inggris (.en) untuk rekaman bahasa Indonesia sehingga keluaran dipaksa diterjemahkan menjadi teks Inggris acak.</p>
</details>
<details>
<summary><h3>E. Perbedaan Transkripsi vs Terjemahan Langsung pada Whisper</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan menggunakan mode translate internal versus ASR diikuti penerjemah teks terpisah.</p>
<h4>Poin bahasan</h4><p>Mode translate pada Whisper hanya menerjemahkan dari bahasa sumber mana pun ke bahasa Inggris (X→en), bukan sebaliknya (en→id). Untuk terjemahan ke bahasa selain Inggris, transkripsikan dahulu dalam bahasa asli lalu terjemahkan teksnya memakai modul MT/LLM terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Tugas translate Whisper: hanya mendukung target bahasa Inggris (en).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika target adalah teks Inggris dari audio non-Inggris, bandingkan Whisper translate vs ASR+MT. 2. Jika target adalah teks Indonesia dari audio Inggris, wajib pakai transcribe lalu teruskan ke sistem penerjemahan eksternal (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada rekaman seminar berbahasa Jepang untuk pembaca Indonesia, jalankan mode transcribe (ja) → terjemahkan teks Jepang ke Indonesia di tahap pasca-ASR agar akurasi nama teknis lebih terjaga. Latihan: tentukan alur terbaik untuk pasangan bahasa (id→en, en→id, id→id).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas evaluasi kualitas penerjemahan mesin BLEU/COMET secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menjaga kejelasan batas antara ASR dan modul NLP hilir (Bab 1.F).</p>
<h4>Kesalahan umum</h4><p>Meminta Whisper task=translate dengan language=id sambil berharap audio bahasa Inggris berubah menjadi teks bahasa Indonesia.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Decoding Whisper: Beam Search, Temperature Fallback, dan Timestamp</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik kontrol inferensi Whisper agar hasil transkripsi akurat, tidak terjebak perulangan, konsisten pada istilah khusus, serta menghasilkan stempel waktu tingkat segmen maupun kata.</p>
<details>
<summary><h3>A. Greedy Decoding vs Beam Search dan Length Penalty</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengendalikan keseimbangan kualitas pemilihan token dan kecepatan dekode autoregresif.</p>
<h4>Poin bahasan</h4><p>Greedy decoding (beam_size=1) memilih satu token paling mungkin di tiap langkah. Beam search (lazim beam_size=5) memelihara 5 hipotesis kandidat teratas secara paralel sehingga lebih tahan kesalahan lokal, meskipun meningkatkan latensi dan penggunaan VRAM decoder.</p>
<h4>Definisi &amp; notasi</h4><p>Skor hipotesis ter-normalisasi = sum log P(y_t) / ((5 + |Y|)/6)^alpha atau panjang linear dengan patience factor.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan beam_size=5 pada pemrosesan batch offline untuk akurasi optimal. 2. Turunkan ke beam_size=1 saat membutuhkan latensi minimum di perangkat CPU. 3. Sesuaikan patience jika kalimat panjang sering terpotong dini (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan beam_size dari 1 ke 5 meningkatkan waktu inferensi decoder sekitar 2–4× tetapi sering menurunkan WER pada ucapan aksen berat atau bising latar. Latihan: jelaskan mengapa beam search terlalu besar (misal beam_size=20) tidak selalu memperbaiki WER pada model seq2seq.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas optimasi kernel KV-cache multi-head secara tingkat rendah.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep pencarian beam dari Bab 6.D dan 8.C ke decoder Transformer.</p>
<h4>Kesalahan umum</h4><p>Menerapkan beam_size tinggi tanpa mengecek temperature fallback sehingga waktu proses melonjak 10× pada klip sulit.</p>
</details>
<details>
<summary><h3>B. Temperature Fallback, Compression Ratio, dan Logprob Threshold</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kegagalan dekode dan perulangan tak berujung secara otomatis.</p>
<h4>Poin bahasan</h4><p>Whisper menggunakan jadwal temperature fallback (misal 0,0 → 0,2 → 0,4 → 0,6 → 0,8 → 1,0). Bila hasil pada suhu 0,0 gagal lolos ambang compression_ratio_threshold (terindikasi repetisi) atau logprob_threshold (keyakinan rata-rata terlalu rendah), decoder mengulang inferensi dengan suhu lebih tinggi untuk keluar dari jebakan lokal.</p>
<h4>Definisi &amp; notasi</h4><p>compression_ratio = len(raw_utf8) / len(zlib.compress(raw_utf8)). Ambang baku Whisper: compression_ratio_threshold = 2,4; logprob_threshold = -1,0; no_speech_threshold = 0,6.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Biarkan temperature fallback aktif pada audio lapangan bising. 2. Periksa kalimat berulang: teks repetitif mudah terkompresi sehingga rasio melewati 2,4. 3. Turunkan logprob_threshold hanya jika segmen sangat pelan keliru dianggap gagal (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kalimat normal 'Rapat dimulai pukul sembilan pagi ini.' memiliki compression ratio sekitar 1,0–1,3; sementara halusinasi 'terima kasih terima kasih terima kasih...' sebanyak 20× mudah melewati rasio 4,0 sehingga langsung memicu fallback. Latihan: hitung perkiraan rasio kompresi kualitatif untuk kalimat normal vs frasa berulang 15 kali.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma DEFLATE/zlib.</p>
<h4>Keterkaitan</h4><p>Mekanisme pertahanan utama terhadap halusinasi repetitif yang diulas lebih lanjut di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menetapkan temperature=0 tunggal tanpa daftar fallback sehingga satu segmen bising dapat menghasilkan pengulangan satu kata hingga batas 224 token.</p>
</details>
<details>
<summary><h3>C. Initial Prompt dan Condition on Previous Text</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan ejaan istilah teknis, tanda baca, dan gaya transkripsi melalui konteks prefiks.</p>
<h4>Poin bahasan</h4><p>Parameter initial_prompt menyuntikkan hingga 224 token teks panduan ke konteks decoder pada jendela pertama untuk membiasakan ejaan merek, nama orang, atau gaya tanda baca. Sementara condition_on_previous_text=True menyalin teks jendela sebelumnya ke jendela berikutnya agar konsisten, namun berisiko menularkan halusinasi berantai.</p>
<h4>Definisi &amp; notasi</h4><p>Batas panjang prompt decoder Whisper ≈ 224 token (setengah dari max_target_positions=448).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis initial_prompt berupa kalimat alami atau daftar istilah domain yang relevan (bukan instruksi imperatif ala chatbot). 2. Uji condition_on_previous_text=False bila audio berisi banyak jeda hening atau musik latar agar halusinasi tidak menular (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: menyertakan initial_prompt 'Topik rapat: Kubernetes, PostgreSQL, dan API Gateway PT Nusantara.' meningkatkan akurasi ejaan ketiga istilah teknis tanpa memicu salah tafsir. Latihan: susun initial_prompt efektif kurang dari 40 kata untuk rekaman kuliah biologi sel.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik prompt engineering LLM untuk instruksi penalaran kompleks.</p>
<h4>Keterkaitan</h4><p>Setara fungsional dengan contextual biasing/hotword pada Bab 7.D.</p>
<h4>Kesalahan umum</h4><p>Menulis prompt seperti 'Tolong transkripsikan dengan rapi tanpa kesalahan!' — Whisper memperlakukannya sebagai teks lisan sebelumnya, bukan perintah.</p>
</details>
<details>
<summary><h3>D. Timestamp Tingkat Segmen vs Tingkat Kata (Word-Level DTW)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan stempel waktu presisi per kata menggunakan bobot cross-attention Whisper.</p>
<h4>Poin bahasan</h4><p>Token waktu bawaan Whisper bekerja pada tingkat segmen kalimat (resolusi 20 ms). Untuk mendapatkan timestamp per kata (misal efek karaoke atau pemotongan presisi), bobot cross-attention kepala alignment disaring dengan filter median lalu disejajarkan memakai Dynamic Time Warping (DTW).</p>
<h4>Definisi &amp; notasi</h4><p>Resolusi bingkai cross-attention = 20 ms per langkah encoder; filter median lebar lazim 7 bingkai (140 ms).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Aktifkan word_timestamps=True saat membuat subtitel kata-per-kata. 2. Gunakan alignment DTW pada kepala cross-attention terpilih. 3. Periksa batas kata awal/akhir terutama setelah jeda hening panjang (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: satu segmen 3,20 detik dapat dipecah menjadi objek kata dengan selang seperti ('Selamat', 0,00, 0,48), ('pagi', 0,50, 0,88), ('semuanya', 0,92, 1,56). Latihan: bandingkan keunggulan word timestamp Whisper (konteks penuh) dengan forced alignment HMM (Bab 5.E).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas struktur berkas animasi ASS/karaoke kompleks secara menyeluruh.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pembuatan subtitel SRT/VTT pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan token timestamp segmen untuk memotong klip pendek 0,5 detik karena batas awal segmen Whisper sering menyertakan hening di depannya.</p>
</details>
<details>
<summary><h3>E. Penyetelan Ambang Deteksi Keheningan (no_speech_prob)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi jendela 30 detik yang hanya berisi hening, musik, atau derau latar.</p>
<h4>Poin bahasan</h4><p>Whisper mengeluarkan probabilitas token no_speech pada awal jendela. Bila no_speech_prob lebih tinggi dari ambang (baku 0,6) DAN rata-rata logprob teks juga rendah (di bawah -1,0), segmen tersebut dianggap bukan wicara dan dilewati.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat lewati bawaan: (no_speech_prob lebih dari 0,6) DAN (avg_logprob kurang dari -1,0).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pantau nilai no_speech_prob pada segmen musik intro/outro. 2. Kombinasikan dengan VAD eksternal (Bab 15) agar lebih andal dibanding no_speech_prob tunggal. 3. Jangan membuang segmen hanya berdasarkan no_speech_prob tinggi jika avg_logprob sangat baik (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: segmen musik instrumental sering menghasilkan teks halusinasi 'Terima kasih telah menonton' dengan no_speech_prob=0,78 dan avg_logprob=-1,35; kondisi gabungan berhasil menyaringnya. Latihan: evaluasi kasus tepi pembicara berbisik dengan no_speech_prob=0,65 dan avg_logprob=-0,45.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi jenis suara non-wicara seperti deteksi sirene atau tangisan.</p>
<h4>Keterkaitan</h4><p>Diperkuat oleh filter Silero VAD pada Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Menurunkan ambang no_speech_threshold menjadi 0,2 tanpa memedulikan avg_logprob sehingga kalimat pembicara bervolume pelan ikut terhapus.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Mitigasi Halusinasi, Deteksi Aktivitas Suara (VAD), dan Chunking</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sumber terjadinya halusinasi pada ASR berbasis Transformer serta strategi arsitektural untuk mencegahnya pada rekaman panjang multi-jam.</p>
<details>
<summary><h3>A. Anatomi dan Penyebab Halusinasi pada ASR Autoregresif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pola umum teks karangan fiktif yang tidak pernah diucapkan dalam audio.</p>
<h4>Poin bahasan</h4><p>Halusinasi muncul ketika decoder memproduksi teks berdasarkan bias data latih internet saat input akustik lemah, hening, atau hanya berisi musik latar — contoh paling umum berupa kredit penutup video ('Terima kasih telah menonton', 'Subscribe') atau pengulangan satu kalimat tanpa henti.</p>
<h4>Definisi &amp; notasi</h4><p>Dua tipe utama: (1) insertion hallucination pada bagian hening/musik, (2) repetition loop pada segmen bising atau transisi antar jendela.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi lokasi munculnya halusinasi (biasanya pada hening di atas 3 detik, musik intro, atau derau angin). 2. Periksa log avg_logprob dan compression_ratio tiap segmen. 3. Terapkan VAD sebelum inferensi untuk menghilangkan input kosong (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada rekaman podcast dengan intro musik 25 detik, Whisper tanpa VAD sering memproduksi kredit penutup palsu berbahasa Inggris meski podcast berbahasa Indonesia. Latihan: buat daftar 3 aturan heuristik pascapemrosesan untuk menandai segmen mencurigakan untuk ditinjau editor.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas halusinasi faktual pada LLM tanya jawab teks.</p>
<h4>Keterkaitan</h4><p>Berakar dari fenomena exposure bias di Bab 9.C dan diproteksi oleh fallback Bab 14.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap semakin besar ukuran model (misal large-v3) pasti bebas halusinasi — faktanya pada keheningan panjang semua varian Whisper tetap berisiko berhalusinasi.</p>
</details>
<details>
<summary><h3>B. Deteksi Aktivitas Suara (VAD): Energi vs Model Saraf (Silero VAD)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan segmen wicara dari keheningan dan derau latar sebelum transkripsi.</p>
<h4>Poin bahasan</h4><p>VAD berbasis ambang energi dBFS gagal pada ruangan ramai atau dengung AC konstan. VAD saraf ringan seperti Silero VAD (ukuran sekitar 1–2 MB, latensi kurang dari 1 ms per chunk 30 ms) mengklasifikasikan probabilitas keberadaan suara manusia secara akurat dan cepat di CPU.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter utama VAD: threshold (baku 0,5), min_speech_duration_ms (250 ms), min_silence_duration_ms (300–500 ms), speech_pad_ms (100–250 ms).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan VAD pada sinyal 16 kHz mono sebelum Whisper. 2. Gabungkan segmen berdekatan yang terpisah jeda singkat di bawah min_silence_duration_ms. 3. Tambahkan speech_pad_ms di awal dan akhir agar konsonan awal/akhir tidak terpotong (Silero Team, 2021; Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rekaman rapat 60 menit yang berisi 22 menit keheningan/jeda mengetik dapat dipangkas menjadi 38 menit wicara aktif, menghemat komputasi GPU sekitar 37% sekaligus menekan halusinasi. Latihan: hitung penghematan waktu proses jika 1 jam audio berdurasi aktif 42 menit diproses pada RTF 0,1.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal RNN/LSTM pelatihan Silero VAD dari nol.</p>
<h4>Keterkaitan</h4><p>Meningkatkan ketepatan seleksi segmen bersama no_speech_prob di Bab 14.E.</p>
<h4>Kesalahan umum</h4><p>Menetapkan speech_pad_ms = 0 ms sehingga bunyi konsonan awal (/p/, /t/, /k/) dan akhir kalimat kerap terpotong sebelum masuk ke ASR.</p>
</details>
<details>
<summary><h3>C. Strategi Chunking Audio Panjang: Sliding Window vs Timestamp-Guided</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memproses rekaman kuliah, sidang, atau wawancara berdurasi berjam-jam secara stabil.</p>
<h4>Poin bahasan</h4><p>Dua strategi utama membagi audio lebih dari 30 detik: (1) chunking berbasis jendela geser tumpang tindih (misal chunk 30 detik dengan stride 25 detik dan overlap 5 detik), atau (2) chunking berbasis VAD yang memotong tepat di jeda napas alami agar tidak membelah kata di tengah.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah jendela overlap = ceil((D - O) / (L - O)), dengan D durasi total, L panjang jendela (30 s), O tumpang tindih (5 s).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk audio dinamis banyak jeda, prioritaskan pemotongan berbasis VAD dengan batas maksimum 25–28 detik. 2. Untuk audio bicara rapat tanpa henti, gunakan sliding window 30 detik dengan overlap 3–5 detik. 3. Gunakan penggabungan teks (Longest Common Subsequence/midpoint split) pada area tumpang tindih (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: audio 10 menit (600 detik) dengan L=30 detik dan overlap O=5 detik menghasilkan ceil((600 - 5) / 25) = 24 jendela pemrosesan. Latihan: hitung jumlah jendela untuk audio 45 menit (2.700 detik) dengan overlap 4 detik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas distributed queue worker (Celery/Kafka) untuk pemrosesan massal multi-server.</p>
<h4>Keterkaitan</h4><p>Memungkinkan pembuatan transkripsi rapat panjang di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Memotong audio secara paksa tepat setiap 30,00 detik tanpa VAD dan tanpa overlap sehingga kata di batas potongan selalu rusak atau hilang.</p>
</details>
<details>
<summary><h3>D. Menangani Transkrip Berulang dan Filter Pascapemrosesan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi serta membersihkan artefak pengulangan n-gram sebelum diserahkan ke pengguna.</p>
<h4>Poin bahasan</h4><p>Meskipun VAD dan fallback aktif, segmen bising ekstrem kadang tetap menghasilkan repetisi frasa pendek. Pemeriksa pascapemrosesan dapat menghitung rasio pengulangan n-gram, durasi wajar kata per detik (CPS/WPM), dan mencocokkan daftar blacklist frase penutup fiktif saat durasi audio rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Laju bicara wajar = sekitar 100–180 kata per menit (1,7–3,0 kata/detik) atau 10–20 karakter per detik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa bila suatu segmen melaporkan lebih dari 30 karakter/detik atau kurang dari 1 karakter/detik (indikasi error timestamp). 2. Cek perulangan n-gram berurutan (≥3 kali berturut-turut). 3. Tandai segmen anomali untuk inferensi ulang memakai suhu lebih tinggi atau tanpa previous_text (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: segmen berdurasi 2,0 detik yang tiba-tiba memuat 28 kata (14 kata/detik) jelas tidak mungkin diucapkan manusia dan dapat otomatis dikirim ulang ke antrean fallback. Latihan: tulis pseudocode singkat untuk mendeteksi pengulangan trigram ≥3 kali berturut-turut.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyuntingan gaya bahasa memakai LLM generatif.</p>
<h4>Keterkaitan</h4><p>Terhubung ke metrik kualitas subtitel (CPS) di Bab 19.B.</p>
<h4>Kesalahan umum</h4><p>Menghapus kata berulang asli yang memang diucapkan pembicara (misal 'ya ya ya baik') hanya karena aturan filter terlalu agresif.</p>
</details>
<details>
<summary><h3>E. Pipeline Produksi Tangguh Multi-Tahap Anti-Halusinasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan VAD, segmentasi, Whisper, dan validasi menjadi satu alur operasional andal.</p>
<h4>Poin bahasan</h4><p>Rangkaian pertahanan berlapis (defense in depth) memadukan normalisasi suara → Silero VAD → pemotongan di bawah 28 detik → inferensi Whisper (condition_on_previous_text=False pada audio sangat terputus) → temperature fallback → filter anomali laju bicara dan kompresi.</p>
<h4>Definisi &amp; notasi</h4><p>Pola defense in depth: 3 lapis pencegahan pra-inferensi, 2 lapis saat inferensi, 2 lapis pasca-inferensi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan pemrosesan pra-inferensi seragam. 2. Simpan metadata kepercayaan (avg_logprob, no_speech_prob, compression_ratio) bersama teks. 3. Tandai segmen skor rendah bagi peninjau manusia (human-in-the-loop) (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi Silero VAD + condition_on_previous_text=False pada arsip telepon bising lazim menurunkan tingkat halusinasi parah dari 8% segmen menjadi di bawah 0,5%. Latihan: rancang alur penanganan fallback otomatis ketika satu chunk tetap gagal melewati compression_ratio_threshold.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain antarmuka web editor human-in-the-loop.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh teknik keandalan sebelum evaluasi formal pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Hanya menyalakan satu lapisan perlindungan lalu membuang metadata logprob sehingga sulit mendiagnosis regresi akurasi di produksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Metrik Evaluasi ASR: WER, CER, RTF, dan Normalisasi Teks</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan cara mengukur kinerja sistem ASR secara adil, objektif, dan dapat dibandingkan lintas model maupun bahasa.</p>
<details>
<summary><h3>A. Word Error Rate (WER) dan Jarak Edit Levenshtein</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persentase kesalahan kata menggunakan pemrograman dinamis.</p>
<h4>Poin bahasan</h4><p>WER membandingkan transkrip hipotesis (H) terhadap referensi manusia (R) dengan mencari jumlah operasi edit minimum: Substitusi (S), Delesi (D), dan Insersi (I), lalu membaginya dengan jumlah kata referensi (N). Nilai WER dapat melebihi 100% bila jumlah insersi sangat banyak.</p>
<h4>Definisi &amp; notasi</h4><p>WER = (S + D + I) / N × 100%, dengan N = jumlah kata referensi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tokenisasi R dan H menjadi daftar kata setelah normalisasi. 2. Hitung matriks jarak Levenshtein tingkat kata. 3. Lacak balik (backtrace) jumlah S, D, I. 4. Hitung WER makro (jumlah S+D+I dibagi jumlah N seluruh dataset, bukan rata-rata per kalimat) (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: R = 'saya pergi ke pasar pagi' (N=5), H = 'saya pergi pasar pagi hari' → 1 delesi ('ke') + 1 insersi ('hari') + 0 substitusi → WER = (0+1+1)/5 = 40%. Latihan: hitung S, D, I, dan WER untuk R='rapat bulanan dimulai jam sembilan' dan H='rapat bulanan mulai jam 9'.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas metrik semantik berbasis embedding seperti BERTScore secara mendalam.</p>
<h4>Keterkaitan</h4><p>Metrik utama yang dipakai untuk membandingkan semua model dari Bab 1 hingga Bab 21.</p>
<h4>Kesalahan umum</h4><p>Menghitung rata-rata WER tiap kalimat (unweighted mean) sehingga kalimat 1 kata bernilai bobot sama dengan kalimat 50 kata.</p>
</details>
<details>
<summary><h3>B. Character Error Rate (CER) dan Kapan Memilihnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur ketelitian tingkat karakter untuk bahasa aglutinatif, tanpa spasi, atau salah eja halus.</p>
<h4>Poin bahasan</h4><p>WER memberi penalti 100% untuk satu kesalahan huruf (misal 'mengimplementasikan' vs 'mengimplementasi'). CER mengukur jarak edit di tingkat karakter sehingga adil untuk bahasa berimbuhan kaya (seperti Indonesia), bahasa tanpa spasi (Mandarin/Jepang), serta evaluasi awal model CTC.</p>
<h4>Definisi &amp; notasi</h4><p>CER = (S_char + D_char + I_char) / N_char × 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hapus atau seragamkan spasi berlebih sesuai pedoman tolok ukur. 2. Hitung jarak Levenshtein per karakter. 3. Laporkan pasangan WER dan CER berdampingan agar mudah mendiagnosis apakah galat berupa salah eja kecil atau salah kata penuh (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan tunggal pada kata panjang 13 huruf 'administratif' → 'administrasi' menghasilkan WER kata = 100% (1/1) tetapi CER ≈ 15,4% (2/13). Latihan: hitung WER dan CER antara 'pembelajaran' dan 'pembalajaran'.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas metrik MER (Match Error Rate) atau WIL secara rinci.</p>
<h4>Keterkaitan</h4><p>Sangat relevan untuk evaluasi fine-tuning karakter wav2vec 2.0 di Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memakai WER mentah pada transkripsi Mandarin atau Jepang yang tidak dipisahkan spasi sehingga WER menjadi tidak bermakna.</p>
</details>
<details>
<summary><h3>C. Normalisasi Teks Evaluasi agar Pengukuran Adil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan bias penilaian palsu akibat perbedaan tanda baca, kapitalisasi, dan format angka.</p>
<h4>Poin bahasan</h4><p>Model modern seperti Whisper mengeluarkan tanda baca dan format angka terstruktur ('2026', 'Rp50.000'), sedangkan referensi akademik sering berupa huruf kecil murni ('dua ribu dua puluh enam'). Tanpa normalisasi simetris pada R dan H, WER akan membengkak semu.</p>
<h4>Definisi &amp; notasi</h4><p>Langkah normalisasi standar: huruf kecil → hapus tanda baca → konversi angka/singkatan baku → rapikan spasi ganda.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan dua laporan: raw WER (format tampilan pengguna) dan normalized WER (akurasi akustik murni). 2. Gunakan skrip normalisasi yang identik untuk R dan H (seperti BasicTextNormalizer atau aturan khusus bahasa Indonesia). 3. Dokumentasikan aturan normalisasi dalam laporan evaluasi (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: R='harga buku rp 50.000.' vs H='Harga buku Rp50.000' tampak memiliki WER 60% tanpa normalisasi, tetapi turun menjadi 0% setelah normalisasi ejaan dan spasi. Latihan: rancang 4 aturan normalisasi khusus singkatan bahasa Indonesia ('yg', 'dgn', 'dll', 'karena/karna').</p>
<h4>Batas Cakupan</h4><p>Tidak membahas aturan normalisasi khusus untuk puluhan aksara non-Latin.</p>
<h4>Keterkaitan</h4><p>Berpasangan erat dengan konsep TN/ITN pada Bab 4.E.</p>
<h4>Kesalahan umum</h4><p>Hanya menormalisasi teks hipotesis H tanpa menormalisasi referensi R sehingga perbandingan menjadi curang.</p>
</details>
<details>
<summary><h3>D. Real-Time Factor (RTF), RTFx, dan Latensi End-to-End</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur kinerja kecepatan dan kelayakan komputasi produksi sebuah sistem ASR.</p>
<h4>Poin bahasan</h4><p>RTF membandingkan waktu pemrosesan mesin terhadap durasi audio asli; nilai di bawah 1,0 berarti lebih cepat dari waktu nyata. Sebaliknya, RTFx adalah kebalikannya (durasi audio dibagi waktu proses, makin besar makin cepat). Untuk streaming, metrik kunci adalah latency first-token dan endpointing delay.</p>
<h4>Definisi &amp; notasi</h4><p>RTF = T_proses / T_audio. RTFx = T_audio / T_proses = 1 / RTF.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan pemanasan (warmup) 1–2 inferensi sebelum pencatatan waktu. 2. Ukur pada batch representatif (minimal 10 menit audio total). 3. Pisahkan waktu pemuatan model dari waktu inferensi murni (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika GPU memproses audio berdurasi 600 detik dalam 15 detik, maka RTF = 15 / 600 = 0,025 (RTFx = 40× lebih cepat dari waktu nyata). Latihan: hitung RTF dan estimasi waktu proses 100 jam arsip jika sistem bekerja pada RTFx = 25×.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrofilan penggunaan energi GPU per kilowatt-jam.</p>
<h4>Keterkaitan</h4><p>Menjadi metrik tolok ukur utama saat melakukan kuantisasi dan optimasi pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memasukkan waktu unduh bobot model pertama kali ke dalam perhitungan RTF inferensi.</p>
</details>
<details>
<summary><h3>E. Evaluasi Berkelompok (Slice-Based Evaluation) dan Keyword WER</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan kelemahan tersembunyi pada kelompok pembicara atau istilah kritis bisnis.</p>
<h4>Poin bahasan</h4><p>WER rata-rata rendah bisa menyembunyikan performa buruk pada pembicara beraksen daerah, lingkungan sangat bising, atau nama produk perusahaan. Evaluasi berkelompok (slice-based) memecah WER berdasarkan kondisi akustik, gender, aksen, serta menghitung recall kata kunci penting.</p>
<h4>Definisi &amp; notasi</h4><p>K-WER / Entity Recall = persentase entitas kritis (nama obat, nominal, kode produk) yang tertangkap tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tandai metadata pada dataset uji (bersih/bising, indoor/outdoor, pembicara pria/wanita, istilah khusus). 2. Hitung WER per kelompok secara terpisah. 3. Pastikan tidak ada kelompok dengan WER ekstrem sebelum rilis (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sistem call center punya WER global 9%, namun saat diiris ditemukan WER 6% untuk audio bersih dan 21% untuk audio bising jalan raya — mengindikasikan kebutuhan augmentasi bising. Latihan: tentukan 4 irisan metadata wajib untuk menguji ASR layanan publik di Indonesia.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengujian statistik signifikansi bootstrap p-value secara matematis.</p>
<h4>Keterkaitan</h4><p>Mendukung audit bias aksen dan etika pada Bab 21.B.</p>
<h4>Kesalahan umum</h4><p>Merilis model ke produksi hanya berdasarkan WER rata-rata dataset bersih tanpa mengukur akurasi istilah kritis bisnis.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Augmentasi Data, Ketahanan Bising, dan Adaptasi Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara meningkatkan ketangguhan model ASR terhadap variasi kecepatan, gema ruangan, bising latar, serta perubahan domain kosakata.</p>
<details>
<summary><h3>A. SpecAugment: Time Warping, Frequency Masking, dan Time Masking</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih ketahanan model langsung pada domain spectrogram tanpa mengubah file audio asli.</p>
<h4>Poin bahasan</h4><p>SpecAugment menerapkan tiga distorsi ringan saat pelatihan: melengkungkan sumbu waktu (time warping), menutup blok pita frekuensi horizontal (frequency masking), dan menutup blok rentang waktu vertikal (time masking). Teknik ini sangat murah secara komputasi dan mencegah overfitting.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter umum (LD/LibriSpeech): 2 masker frekuensi lebar F=27 bin dan 2 masker waktu lebar T=100 bingkai (dibatasi rasio maks 5–10% panjang kalimat).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan masking hanya pada tahap training (matikan pada validasi dan inferensi). 2. Isi area yang ditutup dengan nilai rata-rata spectrogram atau nol. 3. Sesuaikan lebar masker waktu agar tidak menutup seluruh kata pendek (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada spectrogram 80 bin Mel, 2 masker frekuensi lebar 12 bin menutup maksimal 30% pita frekuensi sehingga model dipaksa mengenali konsonan dan vokal dari konteks pita lainnya. Latihan: hitung proporsi maksimum waktu tertutup jika klip 200 bingkai diberi 2 masker waktu masing-masing 15 bingkai.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detail optimasi implementasi warping polinomial GPU.</p>
<h4>Keterkaitan</h4><p>Pelengkap masking ruang laten wav2vec 2.0 pada Bab 11.B.</p>
<h4>Kesalahan umum</h4><p>Membiarkan parameter time masking terlalu besar pada dataset kata perintah pendek (1 detik) sehingga seluruh ucapan tertutup masker.</p>
</details>
<details>
<summary><h3>B. Pencampuran Bising Latar dan Simulasi RIR (Room Impulse Response)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mensimulasikan kondisi akustik lapangan nyata dari rekaman studio bersih.</p>
<h4>Poin bahasan</h4><p>Sinyal bersih dapat dicampur dengan rekaman bising dunia nyata (seperti korpus MUSAN/DEMAND: lalu lintas, kafe, musik, dengung kantor) pada rentang SNR bervariasi (misal 0–20 dB). Konvolusi dengan Room Impulse Response (RIR) meniru gema ruangan besar atau jarak mikrofon jauh.</p>
<h4>Definisi &amp; notasi</h4><p>x_noisy = x_clean + alpha × n, di mana alpha dihitung dari target SNR_dB = 10 × log10(P_clean / P_noisy_component).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan variasi bising non-wicara bebas lisensi. 2. Pilih SNR acak antara 5 dB hingga 20 dB tiap sampel latih (hindari selalu 0 dB). 3. Lakukan konvolusi RIR secara probabilistik (misal 30% sampel) lalu normalisasi ulang amplitudo (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada SNR 10 dB, daya sinyal wicara 10× lebih besar dari daya bising (rasio amplitudo RMS ≈ 3,16×). Latihan: tentukan rentang SNR ideal untuk melatih ASR interior kabin mobil dibanding ruang rapat kantor.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain simulasi akustik ray-tracing ruangan 3D.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan prinsip konvolusi dan skala dB dari Buku 28–29.</p>
<h4>Kesalahan umum</h4><p>Menambahkan musik atau bising percakapan latar (babble noise) bervolume sama keras dengan pembicara utama (SNR negatif) terlalu sering sehingga model bingung siapa target.</p>
</details>
<details>
<summary><h3>C. Speed Perturbation dan Pitch Shifting Ringan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkaya keragaman tempo bicara dan ukuran saluran vokal secara murah.</p>
<h4>Poin bahasan</h4><p>Speed perturbation mengubah kecepatan putar audio menjadi 0,9×, 1,0×, dan 1,1× — secara otomatis melipatgandakan dataset latih menjadi 3× lipat sekaligus menggeser sedikit nada dan durasi fonem. Teknik ini menjadi resep baku pada pelatihan Kaldi dan Conformer.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio tempo standar: 0,9 (lebih lambat 10%), 1,0 (asli), 1,1 (lebih cepat 10%).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan resampling atau sox tempo pada audio mentah sebelum ekstraksi fitur. 2. Pastikan transkrip tetap identik (urutan kata tidak berubah). 3. Hindari faktor ekstrem seperti 0,5× atau 2,0× yang merusak kealamian vokal (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rekaman 50 jam yang diperkaya speed perturbation (0,9×, 1,0×, 1,1×) menghasilkan variasi efektif 150 jam untuk melatih generalisasi durasi fonem. Latihan: jelaskan efek speed perturbation 1,1× pada frekuensi fundamental F0 pembicara ber-F0 100 Hz.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas alat manipulasi pitch kreatif studio musik (lihat Buku 30 Bab 6.E).</p>
<h4>Keterkaitan</h4><p>Diaplikasikan secara luas saat data berlabel minim (Bab 12).</p>
<h4>Kesalahan umum</h4><p>Menerapkan speed perturbation ke data uji/validasi sehingga hasil evaluasi tidak mencerminkan laju bicara nyata.</p>
</details>
<details>
<summary><h3>D. Adaptasi Domain dengan Pseudo-Labeling dan LoRA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan model fondasi Whisper ke jargon domain baru tanpa melatih ulang seluruh parameter.</p>
<h4>Poin bahasan</h4><p>Untuk domain spesifik (medis, hukum, teknis lokal), fine-tuning penuh Whisper large membutuhkan VRAM besar dan berisiko catastrophic forgetting. Adaptor LoRA (Low-Rank Adaptation) membekukan bobot asli dan hanya melatih matriks berperingkat rendah (kurang dari 2–5% total parameter).</p>
<h4>Definisi &amp; notasi</h4><p>W' = W + B × A, di mana W berukuran d×d, A berukuran r×d, dan B berukuran d×r (lazim r=8–32).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bekukan bobot dasar Whisper. 2. Pasang modul LoRA pada proyeksi q_proj dan v_proj di lapisan attention. 3. Latih pada 5–50 jam pasangan audio-teks domain dengan laju belajar 1e-4 hingga 1e-3. 4. Evaluasi baik pada domain baru maupun domain umum (pantau forgetting) (Hu dkk., 2021).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk matriks proyeksi 1.280×1.280 (1.638.400 parameter), LoRA dengan rank r=16 hanya menambahkan (1.280×16) + (16×1.280) = 40.960 parameter (2,5%). Latihan: hitung penghematan jumlah parameter latih untuk rank r=8 pada dimensi 1.024×1.024.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rincian penurunan matematis dekomposisi matriks singular SVD.</p>
<h4>Keterkaitan</h4><p>Melengkapi pilihan adaptasi CTC penuh pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Melakukan fine-tuning penuh pada dataset domain 1 jam dengan learning rate tinggi sehingga kemampuan multibahasa Whisper langsung hancur.</p>
</details>
<details>
<summary><h3>E. Validasi Ketahanan pada Domain Luar (Out-of-Domain)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan peningkatan akurasi domain target tidak merusak kinerja umum model.</p>
<h4>Poin bahasan</h4><p>Setiap kali melakukan augmentasi agresif atau adaptasi domain, wajib menguji dua set evaluasi: in-domain (target spesifik) dan out-of-domain (percakapan umum bersih). Keseimbangan kedua angka ini mencegah regresi diam-diam saat trafik pengguna beragam.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio regresi maksimum yang lazim ditoleransi: kenaikan WER out-of-domain ≤ 10% relatif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan set validasi umum yang tak pernah disentuh saat adaptasi. 2. Bandingkan WER baseline vs kandidat pada kedua set. 3. Gunakan interpolasi bobot (model soup/merging) bila terjadi degradasi umum (Yu &amp; Deng, 2015).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: model hasil fine-tuning medis memangkas WER istilah dokter dari 24% ke 11%, namun menaikkan WER percakapan umum dari 8% ke 15%; mencampur 30% data umum dalam batch adaptasi mengembalikan WER umum ke 8,4%. Latihan: rancang matriks tabel uji 2×2 (in-domain/out-of-domain vs baseline/LoRA).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemantauan drift trafik berbasis dashboard MLOps.</p>
<h4>Keterkaitan</h4><p>Menggunakan metode evaluasi slice-based dari Bab 16.E.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek set validasi dari distribusi rekaman yang sama persis dengan pelatihan lalu terkejut saat performa lapangan jatuh.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: ASR Real-Time, Streaming, Kuantisasi, dan Optimasi Inferensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik rekayasa untuk menurunkan latensi, mempercepat throughput, dan menekan biaya GPU/CPU agar sistem ASR layak beroperasi pada skala produksi.</p>
<details>
<summary><h3>A. Arsitektur Streaming: Chunked Attention, Local Agreement, dan Endpointing</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah sinyal mikrofon terus-menerus menjadi teks parsial real-time dengan jeda minimum.</p>
<h4>Poin bahasan</h4><p>Sistem streaming memproses potongan audio pendek (misal setiap 0,5–1,0 detik). Karena Whisper dirancang non-kausal, strategi seperti Local Agreement menstabilkan teks hanya jika dua inferensi berurutan menyepakati prefiks kata yang sama. Endpointing mendeteksi akhir giliran bicara untuk mengunci kalimat.</p>
<h4>Definisi &amp; notasi</h4><p>Latensi total = ukuran chunk + waktu inferensi + penundaan endpointing. Target interaktif suara lazim ≤ 300–600 ms.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan model kausal (RNN-T/Zipformer) untuk latensi terendah, atau buffered streaming Whisper untuk kemudahan bahasa. 2. Bedakan keluaran partial (abu-abu, dapat berubah) dan final (terkunci). 3. Kalibrasi durasi diam endpointing (misal 600–800 ms) (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika asisten suara memotong endpointing hanya pada 200 ms diam, jeda napas pembicara dianggap akhir kalimat; jika 2.000 ms, respon terasa lambat. Latihan: uraikan perbedaan pengalaman pengguna antara partial text berkedip vs local agreement.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas protokol transportasi WebRTC atau WebSocket tingkat jaringan.</p>
<h4>Keterkaitan</h4><p>Menerapkan model RNN-T dari Bab 9.E dan VAD dari Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap inferensi chunk 300 ms terpisah tanpa konteks riwayat cukup akurat — padahal kata yang terbelah di batas 300 ms akan rusak.</p>
</details>
<details>
<summary><h3>B. Kuantisasi Bobot: FP32, FP16, INT8, dan INT4</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memangkas ukuran memori model dan mempercepat komputasi matriks dengan dampak WER minimal.</p>
<h4>Poin bahasan</h4><p>Kuantisasi mengonversi bobot floating-point 32-bit menjadi presisi lebih rendah (FP16, INT8, atau INT4). Pada runtime seperti CTranslate2 (faster-whisper) dan whisper.cpp, kuantisasi INT8 memangkas kebutuhan VRAM/RAM hingga ~4× lipat dengan kenaikan WER biasanya sangat kecil (kurang dari 0,3%).</p>
<h4>Definisi &amp; notasi</h4><p>Estimasi memori bobot: FP32 = 4 byte/param, FP16 = 2 byte/param, INT8 = 1 byte/param, INT4 = 0,5 byte/param.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pada GPU dengan Tensor Core, uji FP16 atau INT8_FLOAT16 terlebih dahulu. 2. Pada CPU, gunakan INT8 (CTranslate2 atau Q5_0/Q8_0 di whisper.cpp). 3. Selalu bandingkan WER pada set uji setelah kuantisasi (SYSTRAN, 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Whisper large-v3 (1,55 miliar parameter) memerlukan ~6,2 GB dalam FP32, ~3,1 GB dalam FP16, dan hanya ~1,55 GB dalam INT8 (belum termasuk KV-cache dan aktivasi). Latihan: hitung perkiraan ukuran bobot FP16 dan INT8 untuk Whisper medium (769M parameter).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori kalibrasi quantization-aware training (QAT) secara matematis.</p>
<h4>Keterkaitan</h4><p>Menggunakan metrik RTF dari Bab 16.D untuk memvalidasi keuntungan nyata.</p>
<h4>Kesalahan umum</h4><p>Memilih kuantisasi ekstrem INT4 pada model kecil (tiny/base) tanpa menguji WER sehingga akurasi jatuh tajam.</p>
</details>
<details>
<summary><h3>C. Runtime Inferensi Cepat: CTranslate2 (faster-whisper), ONNX, dan whisper.cpp</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih mesin eksekusi produksi sesuai platform server GPU, CPU, maupun perangkat edge.</p>
<h4>Poin bahasan</h4><p>Implementasi referensi PyTorch asli dirancang untuk kejelasan riset, bukan kecepatan produksi. Faster-whisper (berbasis CTranslate2 C++) menawarkan kecepatan 2–4× lebih tinggi dengan memori lebih hemat; ONNX Runtime / Sherpa-ONNX ideal untuk model CTC/Conformer; whisper.cpp sangat portabel di CPU Apple Silicon, Linux, dan ponsel.</p>
<h4>Definisi &amp; notasi</h4><p>Optimasi utama: operator fusion, KV-cache terkelola, eksekusi C++/CUDA terkompilasi tanpa overhead Python GIL.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan faster-whisper (batching atau compute_type=float16/int8) untuk layanan batch server GPU. 2. Gunakan whisper.cpp dengan akselerasi Metal/AVX2 untuk aplikasi desktop lokal. 3. Hindari menjalankan inferensi PyTorch eager mode mentah untuk trafik tinggi (SYSTRAN, 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: migrasi transkripsi 1 jam audio dari PyTorch Whisper standar ke faster-whisper FP16 pada GPU kelas menengah dapat memangkas waktu dari beberapa menit menjadi puluhan detik sekaligus mengurangi separuh VRAM. Latihan: pilih runtime optimal untuk aplikasi catatan rapat offline Windows/macOS tanpa internet.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas skrip instalasi driver CUDA atau kompilasi silang Android NDK.</p>
<h4>Keterkaitan</h4><p>Menyiapkan efisiensi infrastruktur untuk aplikasi skala besar Bab 19–20.</p>
<h4>Kesalahan umum</h4><p>Menjalankan banyak permintaan konkuren pada satu worker Python PyTorch sehingga terjadi antrean GIL dan lonjakan latensi.</p>
</details>
<details>
<summary><h3>D. Batching, Dynamic Length Bucketing, dan Distilled Whisper</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memaksimalkan utilisasi GPU dan memangkas kedalaman decoder pada trafik batch besar.</p>
<h4>Poin bahasan</h4><p>GPU mencapai efisiensi puncak saat memproses banyak segmen secara paralel (batched inference). Untuk model seperti Distil-Whisper atau large-v3-turbo, jumlah lapisan decoder dipangkas drastis (misal dari 32 menjadi 2–4 lapis) dengan pengetahuan disuling dari model besar (teacher-student distillation).</p>
<h4>Definisi &amp; notasi</h4><p>Kecepatan decoder sebanding terbalik dengan jumlah lapis decoder yang dievaluasi berulang per token.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan segmen audio hasil VAD berdasarkan panjang serupa (bucketing) sebelum membentuk batch. 2. Hindari mencampur klip 2 detik dengan klip 29 detik dalam satu batch (memboroskan padding). 3. Uji Distil-Whisper atau large-v3-turbo untuk menggandakan throughput (Gandhi dkk., 2023; Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pemangkasan decoder dari 32 lapis ke 4 lapis pada large-v3-turbo mengurangi komputasi langkah per token secara drastis sambil mempertahankan encoder 32 lapis yang kuat terhadap bising. Latihan: jelaskan mengapa encoder Whisper hanya dijalankan 1× per jendela 30 detik sedangkan decoder dijalankan hingga puluhan/ratusan kali.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas resep loss KL-divergence penuh untuk melatih distilasi dari nol.</p>
<h4>Keterkaitan</h4><p>Berkaitan dengan desain varian turbo pada Bab 13.D.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan batch 16 klip yang terdiri dari 15 klip 3 detik dan 1 klip 29 detik sehingga 85% komputasi terbuang untuk memproses keheningan.</p>
</details>
<details>
<summary><h3>E. Arsitektur Fallback dan Pengukuran Bottleneck Sistem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola beban puncak dan memastikan layanan ASR tidak macet di produksi.</p>
<h4>Poin bahasan</h4><p>Profil sistem sering menemukan bahwa bottleneck tidak selalu di GPU — pengkodean ulang FFmpeg, pemuatan model ulang per permintaan (cold start), atau penulisan berkas disk dapat memakan waktu lebih besar dari inferensi. Model wajib tetap hangat di memori (warm pool).</p>
<h4>Definisi &amp; notasi</h4><p>Komposisi latensi: T_total = T_decode_audio + T_VAD + T_inference + T_postprocess + T_network.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Muat bobot model tepat satu kali saat startup layanan. 2. Gunakan antrean terpisah untuk tugas cepat (kurang dari 1 menit) dan tugas panjang (jam). 3. Ukur waktu tiap tahap (decode, VAD, model) sebelum meng-upgrade GPU (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: mengonversi audio MP3 2 jam memakai FFmpeg single-thread kadang memakan 12 detik, lebih lama dari inferensi VAD (3 detik). Latihan: sebutkan 3 metrik pemantauan utama layanan ASR produksi (RTF p95, VRAM peak, persentase segmen fallback).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi Kubernetes autoscaling GPU secara rinci.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan teknis inti sebelum masuk ke aplikasi industri di Bab 19–20.</p>
<h4>Kesalahan umum</h4><p>Memuat ulang bobot Whisper large ke VRAM pada setiap permintaan HTTP masuk sehingga latensi melonjak lebih dari 10 detik per panggilan.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Aplikasi Transkripsi Rapat, Subtitel, dan Aksesibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh pipeline ASR untuk menghasilkan notulen rapat multi-pembicara, berkas subtitel video sesuai standar penyiaran, serta fitur aksesibilitas bagi penyandang tuli.</p>
<details>
<summary><h3>A. Pipeline Transkripsi Rapat dan Integrasi Speaker Diarization</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan keluaran teks ber-timestamp dengan label identitas pembicara ('Siapa berbicara kapan').</p>
<h4>Poin bahasan</h4><p>Transkrip rapat tanpa label pembicara sulit ditindaklanjuti. Pipeline modern menjalankan ASR (Whisper/Conformer) dan diarization (seperti segmentasi pembicara + embedding ECAPA-TDNN/clustering) secara paralel, lalu menyelaraskan setiap kata berdasarkan irisan waktu terbesar.</p>
<h4>Definisi &amp; notasi</h4><p>DER = Diarization Error Rate = (Missed + False Alarm + Speaker Confusion) / Total Speech Time.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan diarization untuk memperoleh segmen (t_start, t_end, speaker_id). 2. Jalankan ASR dengan word_timestamps=True. 3. Tetapkan tiap kata ke speaker yang memiliki tumpang tindih waktu terbesar. 4. Gabungkan kata berurutan dari pembicara sama menjadi paragraf (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bila kata 'setuju' (12,10–12,48 s) beririsan 0,32 s dengan Speaker_A dan 0,06 s dengan Speaker_B, kata tersebut ditugaskan ke Speaker_A. Latihan: sebutkan 2 penyebab DER memburuk pada rapat meja bundar dengan satu mikrofon laptop.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis clustering spektral pembicara.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan pemisahan kanal stereo Bab 2.E dan word timestamps Bab 14.D.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan teks per segmen kalimat penuh tanpa word timestamps sehingga kalimat dua orang yang saling menyela tertumpuk ke satu nama pembicara.</p>
</details>
<details>
<summary><h3>B. Standar Pembuatan Subtitel: SRT, VTT, Panjang Baris, dan CPS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun teks subtitel nyaman dibaca manusia tanpa melebihi kecepatan baca mata.</p>
<h4>Poin bahasan</h4><p>Subtitel video memiliki aturan keterbacaan ketat: maksimal 2 baris per layar, sekitar 32–42 karakter per baris (CPL), durasi tampil 1,0–7,0 detik, serta kecepatan baca lazim 15–20 karakter per detik (CPS). Format umum meliputi SRT (SubRip) dan WebVTT (pemutar web).</p>
<h4>Definisi &amp; notasi</h4><p>CPS = jumlah_karakter / durasi_detik. Format timestamp SRT: HH:MM:SS,mmm (memakai koma); WebVTT: HH:MM:SS.mmm (memakai titik).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pecah segmen panjang berdasarkan batas frasa alami (koma, konjungsi, jeda), bukan sembarangan di tengah frasa. 2. Pastikan jumlah karakter ≤ 42 per baris dan CPS ≤ 20. 3. Ekspor dengan encoding UTF-8 tanpa BOM (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kalimat 64 karakter yang ditampilkan selama 2,0 detik menghasilkan CPS = 64 / 2,0 = 32 (terlalu cepat dibaca); bila dibagi atau diperpanjang menjadi 3,6 detik, CPS turun ke 17,8 (nyaman). Latihan: hitung durasi tampil minimum untuk subtitel 54 karakter agar CPS ≤ 18.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas gaya animasi subtitle broadcast DVB/CEA-608 tingkat televisi.</p>
<h4>Keterkaitan</h4><p>Memakai hasil pembersihan artefak laju bicara di Bab 15.D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan titik untuk milidetik di dalam berkas .srt (sehingga ditolak sebagian pemutar media) atau membiarkan satu blok subtitel memuat 5 baris teks.</p>
</details>
<details>
<summary><h3>C. Aksesibilitas (Closed Captions) bagi Penyandang Tuli dan HOH</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan keluaran ASR untuk kebutuhan aksesibilitas penuh, bukan sekadar teks lisan.</p>
<h4>Poin bahasan</h4><p>Closed captions (CC) untuk pembaca tuli dan hard-of-hearing (HOH) berbeda dari subtitel biasa karena perlu menandai identitas pembicara saat berganti, bunyi lingkungan relevan ([tawa], [tepuk tangan], [musik pelan]), serta konsistensi istilah agar tidak kehilangan konteks emosi.</p>
<h4>Definisi &amp; notasi</h4><p>CC = transkrip lisan + penanda pembicara + deskripsi suara non-wicara relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pertahankan kelengkapan makna (jangan meringkas berlebihan tanpa izin standar). 2. Tambahkan tag bunyi non-wicara dari detektor peristiwa audio bila tersedia. 3. Uji keterbacaan pada layar kecil (ponsel) dengan kontras latar memadai (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dalam tayangan berita, saat narasumber berganti di luar layar, label '[Moderator]' atau '>>' membantu pembaca langsung mengikuti perpindahan pembicara. Latihan: identifikasi 3 informasi audio non-teks penting yang hilang jika memakai ASR murni tanpa tag CC.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi detektor suara lingkungan (AudioSet) dari nol.</p>
<h4>Keterkaitan</h4><p>Mendorong penerapan etika aksesibilitas yang dibahas di Bab 21.B.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan label pembicara dan memotong jeda makna penting sehingga pembaca HOH tidak tahu siapa yang menyela.</p>
</details>
<details>
<summary><h3>D. Indeks Pencarian Arsip Audio dan Podcast</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah ratusan jam rekaman audio menjadi basis pengetahuan yang dapat dicari per detik.</p>
<h4>Poin bahasan</h4><p>Dengan menyimpan segmen transkrip beserta timestamp mulai/selesai di mesin pencari teks penuh, pengguna dapat melompat langsung ke detik tepat saat sebuah kata kunci dibicarakan dalam rekaman podcast, kuliah, atau webinar berjam-jam.</p>
<h4>Definisi &amp; notasi</h4><p>Struktur indeks minimal: (document_id, segment_id, start_ms, end_ms, speaker, normalized_text, raw_text).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proses arsip secara batch memakai VAD + faster-whisper. 2. Indeks teks yang dinormalisasi untuk pencarian toleran ejaan (fuzzy). 3. Tampilkan cuplikan konteks 1 kalimat sebelum/sesudah dan tautan lompat timestamp (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: arsip 200 episode podcast × 45 menit (150 jam total) yang diproses pada RTFx 30× selesai diindeks dalam waktu sekitar 5 jam GPU tunggal. Latihan: hitung kebutuhan penyimpanan teks terindeks bila 1 jam transkrip menghasilkan sekitar 60 KB teks JSON.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas arsitektur pencarian vektor semantik RAG (ranah rumpun NLP/LLM).</p>
<h4>Keterkaitan</h4><p>Menjaga batas tegas antara ASR (Bab 1.F) dan sistem pencarian lanjutan.</p>
<h4>Kesalahan umum</h4><p>Hanya menyimpan teks paragraf panjang tanpa timestamp segmen sehingga pengguna tidak dapat memutar ulang bukti suara asli.</p>
</details>
<details>
<summary><h3>E. Alur Kerja Human-in-the-Loop dan Koreksi Transkrip</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang loop umpan balik agar editor manusia dapat memperbaiki hasil ASR dengan cepat.</p>
<h4>Poin bahasan</h4><p>Untuk dokumen resmi (notulen hukum, kuliah akademik, rilis publik), koreksi manusia tetap diperlukan. Menampilkan warna penanda pada kata berkeyakinan rendah (logprob rendah) mengarahkan mata editor hanya ke bagian berisiko sehingga waktu penyuntingan turun drastis.</p>
<h4>Definisi &amp; notasi</h4><p>Confidence cue: sorot token dengan probabilitas kurang dari ambang (misal 0,65) atau segmen rasio kompresi mendekati batas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan probabilitas per kata dan timestamp audio. 2. Sinkronkan pemutar audio dengan teks yang diklik. 3. Kumpulkan koreksi final editor sebagai pasangan data latih berharga untuk adaptasi domain (Bab 17.D) (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dalam transkrip 1 jam berisi 8.000 kata, hanya ~400 kata (5%) berkeyakinan rendah yang disorot; editor dapat menghemat hingga 60% waktu peninjauan tanpa mengorbankan mutu akhir. Latihan: susun 3 aturan pengumpulan pasangan audio-koreksi agar aman dari kesalahan edit pengguna.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen alur kerja SaaS editorial eksternal.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kualitas evaluasi Bab 16.E ke perbaikan iteratif Bab 12/17.</p>
<h4>Kesalahan umum</h4><p>Membuang pasangan teks sebelum dan sesudah revisi manusia sehingga organisasi kehilangan sumber data domain emas.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Aplikasi Perintah Suara, Call Center, dan Asisten AI</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas implementasi ASR untuk interaksi manusia-mesin cepat seperti perintah suara tertanam, layanan pelanggan telepon (IVR/call center), dan antarmuka suara asisten AI.</p>
<details>
<summary><h3>A. Wake Word Detection dan Perintah Suara Kosakata Terbatas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan deteksi kata pemicu hemat daya dari pengenalan kalimat penuh.</p>
<h4>Poin bahasan</h4><p>Sistem asisten tidak mengirim audio ruangan terus-menerus ke server. Modul wake word mungil (Keyword Spotting/KWS, berukuran kurang dari 1 MB) berjalan 24/7 di chip/CPU lokal; hanya setelah kata pemicu terdeteksi, audio dikirim ke modul perintah suara atau ASR penuh.</p>
<h4>Definisi &amp; notasi</h4><p>Metrik KWS: False Acceptance Rate (FAR, salah aktif per jam) dan False Rejection Rate (FRR, gagal merespons).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan model KWS lokal ringan sebagai gerbang privasi dan daya. 2. Setelah aktif, tangkap jendela 3–5 detik perintah. 3. Evaluasi kurva ROC (FAR vs FRR) pada ruangan bising TV atau obrolan latar (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: target umum perangkat rumah tangga adalah FAR kurang dari 1 salah aktif per 24 jam dengan FRR di bawah 5% pada jarak 3 meter. Latihan: jelaskan mengapa KWS selalu dipisahkan dari model ASR besar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain perangkat keras DSP mikrofon far-field MEMS.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan arsitektur ringan CPU pada Bab 6.E dan Bab 18.A.</p>
<h4>Kesalahan umum</h4><p>Menjalankan Whisper terus-menerus untuk mendengarkan kata pemicu di ponsel sehingga baterai habis cepat dan privasi ruangan terganggu.</p>
</details>
<details>
<summary><h3>B. ASR untuk Call Center dan Telepon Pita Sempit (8 kHz)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani tantangan akustik telepon, kodek terkompresi, dan tumpang tindih pembicara.</p>
<h4>Poin bahasan</h4><p>Audio telepon mengalami pemotongan frekuensi di atas 4 kHz (8 kHz sampling), distorsi kodek seluler (AMR/G.711), serta derau jaringan. Selain itu, penggunaan rekaman dual-channel (agen dan pelanggan terpisah) adalah keunggulan operasional terbesar dibanding pemrosesan mono.</p>
<h4>Definisi &amp; notasi</h4><p>Bandwidth telepon PSTN: sekitar 300–3.400 Hz. Format kodek umum: G.711 u-law/A-law (64 kbps) dan AMR-NB (4,75–12,2 kbps).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan dekode G.711/AMR bersih tanpa klip tambahan. 2. Proses kanal agen dan pelanggan terpisah bila tersedia. 3. Tambahkan adaptasi istilah bisnis (nama produk, paket, cabang) via initial_prompt atau hotword (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: memisahkan 2 kanal stereo pada rekaman keluhan pelanggan memangkas salah identifikasi pembicara menjadi nol dan memudahkan evaluasi kepatuhan skrip agen. Latihan: sebutkan 3 bunyi konsonan yang paling mudah tertukar pada saluran telepon 8 kHz (misal /s/ vs /f/, /p/ vs /t/).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas integrasi protokol telephony SIP/RTP di tingkat infrastruktur telekomunikasi.</p>
<h4>Keterkaitan</h4><p>Berakar dari analisis laju sampling Bab 2.B dan pemisahan kanal Bab 2.E.</p>
<h4>Kesalahan umum</h4><p>Melakukan upsampling 8 kHz ke 16 kHz lalu mengira kualitas pengenalan konsonan desis otomatis setara rekaman studio 16 kHz.</p>
</details>
<details>
<summary><h3>C. Ekstraksi Entitas Kritis: Angka, Tanggal, Email, dan Nomor ID</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Meningkatkan keandalan penangkapan data terstruktur pada interaksi transaksi suara.</p>
<h4>Poin bahasan</h4><p>Pada layanan perbankan atau pemesanan, satu salah tangkap digit atau huruf ejaan email menggagalkan seluruh transaksi. Strategi operasional menggabungkan panduan kontekstual (prompt/biasing), normalisasi format (ITN), serta konfirmasi ulang dua arah kepada pengguna.</p>
<h4>Definisi &amp; notasi</h4><p>Error rate digit = persentase urutan nomor (telepon/rekening/OTP) yang seluruh digitnya 100% tepat (exact match).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan grammar ketat (FST) untuk field terbatas seperti digit 0–9 bila memungkinkan. 2. Terapkan konfirmasi ulang otomatis ('Nomor pesanan Anda 4-8-2-9, benar?'). 3. Catat tingkat exact-match, bukan sekadar WER rata-rata (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada nomor rekening 10 digit, bahkan WER per digit hanya 2% menghasilkan peluang kesalahan penuh 1 - (0,98)^10 ≈ 18,3% transaksi gagal tanpa konfirmasi ulang! Latihan: hitung peluang tepat penuh urutan 6 digit OTP bila akurasi per digit 95%.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas keamanan autentikasi biometrik suara anti-spoofing.</p>
<h4>Keterkaitan</h4><p>Melengkapi evaluasi metrik entitas kritis pada Bab 16.E.</p>
<h4>Kesalahan umum</h4><p>Mempercayai transkrip alamat email atau nominal transfer langsung ke basis data tanpa validasi format dan konfirmasi pengguna.</p>
</details>
<details>
<summary><h3>D. Antarmuka Suara Asisten AI: Turn-Taking dan Barge-In</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan ASR streaming dengan LLM dan TTS secara alami tanpa saling memotong.</p>
<h4>Poin bahasan</h4><p>Pada percakapan suara dua arah (ASR → LLM → TTS), sistem perlu mengelola turn-taking (kapan pengguna selesai bicara) dan barge-in (kemampuan pengguna menyela saat asisten masih berbicara). Penghapusan gema akustik (AEC) wajib mencegah asisten mendengarkan suaranya sendiri.</p>
<h4>Definisi &amp; notasi</h4><p>Anggaran latensi percakapan alami: VAD end-of-turn + ASR final + LLM first-token + TTS first-audio ≈ 500–1.200 ms.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan AEC perangkat atau browser agar keluaran TTS tidak kembali ke mikrofon. 2. Deteksi barge-in memakai VAD cepat untuk langsung menghentikan audio TTS. 3. Pilih endpointing adaptif (lebih lama jika kalimat berakhir dengan kata sambung seperti 'dan', 'tapi') (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika TTS menghabiskan 400 ms dan LLM 350 ms, anggaran waktu tersisa untuk VAD+ASR kurang dari 450 ms agar respon terasa alami di bawah 1,2 detik. Latihan: gambarkan alur kejadian saat pengguna menyela asisten tepat di detik ke-3 jawaban.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sintesis suara TTS maupun arsitektur model LLM end-to-end.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan streaming latency Bab 18.A dan VAD Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Menonaktifkan AEC pada mode speakerphone sehingga suara asisten masuk kembali ke ASR dan memicu percakapan berulang dengan dirinya sendiri.</p>
</details>
<details>
<summary><h3>E. Redaksi Data Pribadi (PII) pada Log Transkrip</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melindungi informasi sensitif pelanggan yang tertangkap secara tidak sengaja dalam rekaman suara.</p>
<h4>Poin bahasan</h4><p>Rekaman layanan pelanggan sering mengandung nomor kartu kredit, NIK, tanggal lahir, atau alamat rumah. Sebelum log transkrip disimpan jangka panjang atau dipakai sebagai data latih, jalankan penyaringan PII otomatis pada teks maupun pemotongan/penyamaran (muting) pada potongan audio terkait.</p>
<h4>Definisi &amp; notasi</h4><p>PII = Personally Identifiable Information (data pengenal pribadi).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan pencocokan pola (regex) dan penanda entitas untuk mendeteksi digit sensitif di transkrip. 2. Petakan posisi timestamp kata sensitif untuk membisukan rentang audio terkait di arsip. 3. Batasi masa retensi rekaman mentah sesuai kebijakan privasi (Jurafsky &amp; Martin, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: transkrip 'nomor kartu saya 4111 2222 3333 4444' diubah menjadi 'nomor kartu saya [REDACTED_CARD]' dan rentang audio 4,2–8,1 detik diganti nada diam. Latihan: daftarkan 4 jenis PII yang paling rawan muncul pada rekaman call center perbankan dan layanan kesehatan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penasihatan hukum kepatuhan regulasi internasional secara spesifik.</p>
<h4>Keterkaitan</h4><p>Berlanjut langsung ke pembahasan privasi dan etika data di Bab 21.A.</p>
<h4>Kesalahan umum</h4><p>Menyimpan seluruh rekaman suara dan teks mentah berisi data pribadi selamanya tanpa kontrol akses maupun enkripsi.</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Privasi Data Suara, Etika Bias Aksen, dan Studi Kasus End-to-End</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas tanggung jawab etis dan privasi dalam pengolahan suara manusia, audit bias aksen serta gender, sekaligus merangkum seluruh konsep Buku 31 melalui studi kasus end-to-end terpadu.</p>
<details>
<summary><h3>A. Privasi Suara, Pemrosesan On-Device, dan Izin Perekaman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan prinsip tata kelola aman atas sinyal biometrik suara pengguna.</p>
<h4>Poin bahasan</h4><p>Suara manusia mengandung identitas biometrik, kondisi emosi, dan informasi lokasi sekitar. Pemrosesan on-device (misal whisper.cpp atau Sherpa-ONNX lokal) mengurangi risiko kebocoran data karena audio tidak pernah meninggalkan perangkat pengguna. Jika memakai cloud, wajib menerapkan persetujuan eksplisit, enkripsi transit, dan kebijakan retensi jelas.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip minimisasi data = hanya merekam, mengirim, dan menyimpan audio yang benar-benar diperlukan untuk fungsi layanan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Minta izin perekaman yang jelas dan terlihat (indikator mikrofon aktif). 2. Utamakan inferensi lokal jika perangkat keras memadai dan domain sensitif (rekam medis, rapat rahasia). 3. Hapus berkas sementara segera sesudah transkripsi tuntas (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: aplikasi catatan dokter offline memakai model terkuantisasi INT8 di laptop klinik sehingga rekaman konsultasi pasien tidak pernah diunggah ke server pihak ketiga. Latihan: bandingkan risiko privasi antara pemrosesan cloud API, server self-hosted lokal, dan on-device.</p>
<h4>Batas Cakupan</h4><p>Tidak memberikan nasihat hukum tertulis pengganti konsultan kepatuhan regulasi daerah.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik redaksi PII pada Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rekaman pengguna produksi untuk melatih ulang model publik tanpa anonimisasi dan tanpa persetujuan eksplisit.</p>
</details>
<details>
<summary><h3>B. Bias Aksen, Gender, Usia, dan Kesenjangan Bahasa Daerah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaudit dan menekan ketimpangan akurasi ASR pada kelompok penutur yang beragam.</p>
<h4>Poin bahasan</h4><p>Dataset publik global sering didominasi pembicara pria dewasa beraksen standar dari negara tertentu. Akibatnya, ASR kerap menghasilkan WER lebih tinggi pada penutur wanita, lansia, anak-anak, penyandang disabilitas wicara, serta aksen daerah. Audit bias berbasis irisan (slice-based) membantu mendeteksi dan memperbaiki ketimpangan ini.</p>
<h4>Definisi &amp; notasi</h4><p>Gap akurasi = selisih WER antara kelompok terbaik dan kelompok terburuk (misal WER pria standar 6% vs aksen daerah 14% → selisih 8 poin persentase).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan data uji mencakup ragam gender, usia, dan aksen daerah target. 2. Ukur dan laporkan gap akurasi secara transparan. 3. Perbanyak data latih dari kelompok yang tertinggal atau gunakan bobot sampling seimbang (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada pengujian internal bahasa Indonesia, model zero-shot dapat menunjukkan WER lebih rendah pada pembaca berita Jakarta dibanding percakapan spontan beraksen lokal; fine-tuning terarah dengan 5 jam audio beraksen lokal memangkas gap tersebut secara nyata. Latihan: susun daftar 4 kelompok penutur yang wajib diwakili pada audit bias aplikasi pendidikan nasional.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sosiolinguistik politik bahasa secara luas.</p>
<h4>Keterkaitan</h4><p>Menggunakan metode evaluasi slice-based yang dirancang pada Bab 16.E.</p>
<h4>Kesalahan umum</h4><p>Merayakan rata-rata WER rendah padahal sistem hampir tidak dapat digunakan oleh pengguna beraksen daerah atau suara anak-anak.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 1: Pipeline Arsip Podcast Indonesia ke Subtitel SRT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang dan memverifikasi alur batch lengkap dari berkas audio mentah hingga berkas subtitel siap tayang.</p>
<h4>Poin bahasan</h4><p>Studi kasus end-to-end: input 50 episode podcast Indonesia (MP3 44,1 kHz stereo, rata-rata 40 menit). Tahapan: konversi FFmpeg ke WAV 16 kHz mono → Silero VAD → pemotongan jendela maksimal 28 detik → faster-whisper large-v3-turbo (FP16, beam_size=5, language='id', word_timestamps=True) → filter anomali laju bicara → pemecahan baris ≤42 CPL &amp; ≤20 CPS → ekspor SRT dan JSON indeks.</p>
<h4>Definisi &amp; notasi</h4><p>Perhitungan kapasitas: 50 × 40 menit = 2.000 menit (33,3 jam). Pada RTFx 35×, waktu komputasi GPU ≈ 33,3 / 35 ≈ 0,95 jam (~57 menit).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan sampel emas 15 menit (3 episode berbeda) untuk evaluasi normalized WER dan CER. 2. Bandingkan initial_prompt berisi nama pembawa acara dan istilah topik vs tanpa prompt. 3. Audit manual 5 menit awal/tengah/akhir hasil SRT pada video (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dengan VAD memangkas rata-rata 18% keheningan/musik, durasi efektif yang dikirim ke Whisper turun dari 33,3 jam menjadi ~27,3 jam sehingga total waktu proses GPU selesai dalam waktu sekitar 47 menit. Latihan: sesuaikan parameter jika podcast memiliki 2 mikrofon terpisah kiri-kanan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas integrasi CMS situs web atau monetisasi podcast.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, 13, 14, 15, 16, 18, dan 19.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan terjemahan otomatis atau membiarkan deteksi bahasa otomatis pada episode yang punya kutipan intro berbahasa Inggris.</p>
</details>
<details>
<summary><h3>D. Studi Kasus 2: Adaptasi ASR Domain Teknis Sumber Daya Rendah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun eksperimen terukur antara wav2vec 2.0 XLS-R + KenLM dan Whisper + LoRA.</p>
<h4>Poin bahasan</h4><p>Skenario: organisasi memiliki 15 jam rekaman lapangan bahasa daerah/domain teknis bertingkat bising sedang dan GPU 16 GB. Dua kandidat diuji secara adil: (A) wav2vec2-xls-r-300m di-fine-tune dengan CTC + 4-gram KenLM; (B) Whisper medium/large-v3-turbo diadaptasi memakai LoRA r=16. Kedua model diukur WER, CER, RTF, dan ketahanan out-of-domain.</p>
<h4>Definisi &amp; notasi</h4><p>Pembagian data: 12 jam train (speaker-disjoint), 1,5 jam dev, 1,5 jam test. Normalisasi evaluasi simetris.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur baseline zero-shot Whisper sebelum adaptasi. 2. Latih kandidat A (XLS-R + KenLM) dan kandidat B (Whisper LoRA). 3. Bandingkan skor normalized WER, Entity Recall istilah kritis, dan RTF CPU/GPU. 4. Pilih model terbaik sesuai target perangkat keras (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bila target deployment adalah laptop CPU tanpa GPU dan kosa kata sangat tertutup, kandidat A (XLS-R/CTC terkuantisasi + KenLM) sering lebih cepat; bila target adalah server GPU dengan transkrip bertanda baca penuh dan code-switching, kandidat B (Whisper LoRA) umumnya unggul. Latihan: tulis tabel perbandingan 4 metrik untuk menentukan keputusan akhir proyek.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas biaya sewa cloud per vendor secara spesifik.</p>
<h4>Keterkaitan</h4><p>Menggabungkan keahlian Bab 7, 11, 12, 13, 16, dan 17.</p>
<h4>Kesalahan umum</h4><p>Memilih pemenang eksperimen hanya dari loss pelatihan terendah tanpa mengukur Entity Recall dan kinerja out-of-domain.</p>
</details>
<details>
<summary><h3>E. Sintesis Akhir Buku 31 dan Transisi ke Buku Berikutnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum prinsip keputusan rekayasa ASR serta memetakan jembatan menuju topik audio lanjutan.</p>
<h4>Poin bahasan</h4><p>Tidak ada satu arsitektur ASR terbaik untuk semua masalah: pilih Kaldi/WFST untuk kontrol tata bahasa ketat dan edge ringan; wav2vec 2.0/XLS-R untuk adaptasi data berlabel minim pada bahasa baru; Conformer/RNN-T untuk streaming latensi sangat rendah; dan Whisper untuk keandalan zero-shot multibahasa serta tanda baca kaya.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip inti produksi ASR: data bersih + pra-pemrosesan tepat + VAD/anti-halusinasi + evaluasi adil (WER/CER/RTF/slice) + optimasi runtime.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan peta keputusan 5 tahap setiap memulai proyek ASR baru. 2. Selalu dokumentasikan versi model, normalizer, dan baseline evaluasi. 3. Pastikan standar privasi dan audit bias selesai sebelum rilis pengguna (Radford dkk., 2023).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu tim produk, kombinasi whisper.cpp lokal untuk notulen offline dan Sherpa-ONNX streaming untuk perintah suara cepat memberikan keseimbangan privasi, akurasi, dan baterai terbaik. Latihan: susun checklist kesiapan produksi ASR 8 butir untuk proyek Anda sendiri.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang dasar sampling/codec (Buku 28), DSP filter (Buku 29), maupun produksi musik DAW (Buku 30).</p>
<h4>Keterkaitan</h4><p>Menutup Buku 31 pada rumpun Pengolahan Audio dan membuka jembatan menuju Buku 32.</p>
<h4>Kesalahan umum</h4><p>Menganggap proyek ASR selesai begitu demo 10 detik berhasil tanpa membangun evaluasi berkelompok, mitigasi halusinasi, dan pemantauan regresi.</p>
</details>
</details>

<details open>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
<li>Jurafsky, D., &amp; Martin, J. H. (2026). Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition with Language Models, 3rd Edition draft (naskah daring). Stanford University. https://web.stanford.edu/~jurafsky/slp3/</li>
<li>Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., &amp; Sutskever, I. (2023). Robust Speech Recognition via Large-Scale Weak Supervision. Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202. https://arxiv.org/abs/2212.04356</li>
<li>Baevski, A., Zhou, H., Mohamed, A., &amp; Auli, M. (2020). wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations. Advances in Neural Information Processing Systems (NeurIPS 2020). https://arxiv.org/abs/2006.11477</li>
<li>Graves, A., Fernández, S., Gomez, F., &amp; Schmidhuber, J. (2006). Connectionist Temporal Classification: Labelling Unsegmented Sequence Data with Recurrent Neural Networks. Proceedings of the 23rd International Conference on Machine Learning (ICML 2006). https://www.cs.toronto.edu/~graves/icml_2006.pdf</li>
<li>Gulati, A., Qin, J., Chiu, C.-C., Parmar, N., Zhang, Y., Yu, J., Han, W., Wang, S., Zhang, Z., Wu, Y., &amp; Pang, R. (2020). Conformer: Convolution-augmented Transformer for Speech Recognition. Interspeech 2020. https://arxiv.org/abs/2005.08100</li>
<li>Povey, D., Ghoshal, A., Boulianne, G., Burget, L., Glembek, O., Goel, N., Hannemann, M., Motlicek, P., Qian, Y., Schwarz, P., Silovsky, J., Stemmer, G., &amp; Vesely, K. (2011). The Kaldi Speech Recognition Toolkit. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2011). https://www.danielpovey.com/files/2011_asru_kaldi.pdf</li>
<li>Yu, D., &amp; Deng, L. (2015). Automatic Speech Recognition: A Deep Learning Approach. Springer-Verlag London. ISBN 978-1-4471-5778-6. https://doi.org/10.1007/978-1-4471-5779-3</li>
<li>Rabiner, L., &amp; Juang, B.-H. (1993). Fundamentals of Speech Recognition. Prentice Hall.</li>
<li>Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., &amp; Chen, W. (2021). LoRA: Low-Rank Adaptation of Large Language Models. arXiv:2106.09685. https://arxiv.org/abs/2106.09685</li>
<li>Gandhi, S., von Platen, P., &amp; Rush, A. M. (2023). Distil-Whisper: Robust Knowledge Distillation via Large-Scale Pseudo Labelling. arXiv:2311.00430. https://arxiv.org/abs/2311.00430</li>
<li>Silero Team. (2021). Silero VAD: Pre-trained Enterprise-Grade Voice Activity Detector. GitHub. https://github.com/snakers4/silero-vad</li>
<li>SYSTRAN. (2023). faster-whisper: Faster Whisper Transcription with CTranslate2. GitHub. https://github.com/SYSTRAN/faster-whisper</li>
</ol>
</details>
