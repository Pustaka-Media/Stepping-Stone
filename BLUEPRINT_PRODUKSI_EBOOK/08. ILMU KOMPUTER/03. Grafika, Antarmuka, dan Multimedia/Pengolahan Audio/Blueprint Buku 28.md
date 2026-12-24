<h1>Blueprint Buku 28 — Audio Digital: Sampling, Bit Depth, dan Codec</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 08. Ilmu Komputer</li>
<li><strong>Cabang:</strong> 03. Grafika, Antarmuka, dan Multimedia</li>
<li><strong>Rumpun:</strong> Pengolahan Audio</li>
<li><strong>Nomor Buku:</strong> Buku 28</li>
<li><strong>Judul Kerja:</strong> Audio Digital: Sampling, Bit Depth, dan Codec</li>
<li><strong>Subjudul:</strong> Panduan Teknis Representasi Sinyal, Konversi A/D–D/A, Format Lossless/Lossy, Standar Loudness, dan Distribusi Web/Game</li>
<li><strong>Sasaran Pembaca:</strong> Mahasiswa ilmu komputer, teknik informatika, rekayasa audio, pengembang perangkat lunak multimedia, serta praktisi produksi konten digital tingkat dasar hingga menengah.</li>
<li><strong>Cakupan Struktur:</strong> 18 bab, 91 subbab</li>
<li><strong>Status Dokumen:</strong> Cetak biru produksi buku (versi terverifikasi, Bahasa Indonesia baku)</li>
</ul>

<p><strong>Tujuan &amp; Batas Cakupan Buku:</strong> Buku 28 membahas fondasi representasi audio digital mulai dari gelombang suara kontinu, teorema sampling Nyquist-Shannon, kuantisasi, bit depth, dithering, konverter ADC/DAC, format PCM/WAV/AIFF, kompresi lossless FLAC/ALAC (RFC 9639), psikoakustika, transformasi MDCT, codec lossy MP3, AAC, dan Opus (RFC 6716), streaming adaptif HLS/DASH, evaluasi kualitas subjektif-objektif, loudness ITU-R BS.1770-5 dan EBU R128, manajemen arsip batch, hingga penerapannya di web dan game. Topik algoritma filter FIR/IIR, EQ, dan compressor diserahkan ke Buku 29, sedangkan alur produksi musik DAW hingga mastering diserahkan ke Buku 30.</p>

<details open>
<summary><h2>Daftar Bab Buku 28</h2></summary>
<ol>
<li>Bab 1: Fondasi Gelombang Akustik dan Audio Digital (6 subbab)</li>
<li>Bab 2: Teorema Sampling Nyquist-Shannon dan Aliasing (5 subbab)</li>
<li>Bab 3: Kuantisasi, Bit Depth, dan Rentang Dinamis (5 subbab)</li>
<li>Bab 4: Dithering dan Noise Shaping (5 subbab)</li>
<li>Bab 5: Konverter ADC, DAC, dan Sigma-Delta (5 subbab)</li>
<li>Bab 6: Standar Laju Sampling dan Kedalaman Bit Industri (5 subbab)</li>
<li>Bab 7: Format PCM Tanpa Kompresi dan Container WAV/AIFF (5 subbab)</li>
<li>Bab 8: Kompresi Lossless: FLAC dan ALAC (RFC 9639) (5 subbab)</li>
<li>Bab 9: Psikoakustika dan Dasar Kompresi Lossy (5 subbab)</li>
<li>Bab 10: Transformasi Waktu-Frekuensi dan MDCT (5 subbab)</li>
<li>Bab 11: Codec Audio MP3 (MPEG-1/2 Layer III) (5 subbab)</li>
<li>Bab 12: Codec Audio AAC dan Ekstensinya (5 subbab)</li>
<li>Bab 13: Codec Audio Modern Opus (RFC 6716) (5 subbab)</li>
<li>Bab 14: Streaming Audio Adaptif dan Pengiriman Web (5 subbab)</li>
<li>Bab 15: Evaluasi Kualitas Audio: Subjektif dan Objektif (5 subbab)</li>
<li>Bab 16: Loudness ITU-R BS.1770-5, EBU R128, dan True Peak (5 subbab)</li>
<li>Bab 17: Manajemen Arsip Digital, Konversi Batch, dan QC (5 subbab)</li>
<li>Bab 18: Audio Digital pada Aplikasi Web dan Pengembangan Game (5 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Fondasi Gelombang Akustik dan Audio Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan dasar fisika gelombang suara kontinu, skala desibel logaritmik, serta batasan cakupan Buku 28 terhadap Buku 29 (DSP efek) dan Buku 30 (produksi musik).</p>
  <details>
  <summary><h3>A. Sifat Gelombang Suara Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter frekuensi, panjang gelombang, amplitudo, dan fase pada sinyal akustik analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang gelombang serta periode getaran dari frekuensi nada standar.</p>
  <h4>Poin bahasan</h4><p>Gelombang longitudinal tekanan udara; hubungan kecepatan rambat bunyi c sekitar 343 m/s pada suhu 20°C; frekuensi (Hz), periode (T = 1/f), amplitudo, dan fase (radian).</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = c / f; T = 1 / f; y(t) = A * sin(2 * pi * f * t + phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi dasar f (Hz) dan suhu udara untuk nilai c. 2. Hitung periode T = 1 / f. 3. Hitung panjang gelombang lambda = c / f. 4. Evaluasi simpangan sesaat y(t) pada waktu t tertentu (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Nada standar A4 memiliki f = 440 Hz pada c = 343 m/s. Periodenya T = 1 / 440 = 0,00227 s (2,27 ms) dan panjang gelombangnya lambda = 343 / 440 = 0,7795 m (78,0 cm). Latihan: hitung periode dan panjang gelombang untuk nada C4 (261,63 Hz) pada suhu ruangan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akustik ruang 3D kompleks atau propagasi gelombang di media padat.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan fisis bagi proses sampling diskrit di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi nada dua kali lipat sebagai kenaikan amplitudo, padahal frekuensi menentukan tinggi nada (oktaf).</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Pendengaran Manusia dan Frekuensi Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang 20 Hz hingga 20 kHz beserta komponen harmonik yang membentuk timbre instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nada murni sinus dari sinyal kompleks tersusun atas deret harmonik.</p>
  <h4>Poin bahasan</h4><p>Rentang pendengaran normal manusia (20 Hz–20 kHz); fundamental dan harmonik bilangan bulat; pergeseran sensitivitas telinga menurut kurva equal-loudness; dasar pemilihan laju sampling CD 44,1 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>f_k = k * f_0 untuk harmonik ke-k (k = 1, 2, 3, ...).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi frekuensi fundamental f_0 instrumen. 2. Daftarkan harmonik ke-k di dalam pita 20 Hz sampai 20 kHz. 3. Amati harmonik yang melewati 20 kHz karena berpotensi memicu aliasing jika tidak disaring (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Instrumen biola memainkan nada A3 (f_0 = 220 Hz). Harmonik ke-2 adalah 440 Hz, ke-3 adalah 660 Hz, dan harmonik ke-10 adalah 2.200 Hz. Pada sinyal gelombang kotak 1 kHz, harmonik ganjil berlanjut hingga 19 kHz (harmonik ke-19) di batas atas pendengaran manusia. Latihan: sebutkan empat harmonik pertama dari nada 330 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori musik tonal atau penyusunan akor.</p>
  <h4>Keterkaitan</h4><p>Menentukan lebar pita yang harus dilindungi filter anti-aliasing di Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan instrumen berfrekuensi dasar 4 kHz tidak mengandung energi di atas 20 kHz.</p>
  </details>
  <details>
  <summary><h3>C. Skala Desibel (dB), dBFS, dan dBu</h3></summary>
  <p><strong>Catatan:</strong> Menguasai konversi rasio amplitudo dan daya menjadi skala logaritmik baku audio digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung selisih dBFS untuk sinyal tegangan/amplitudo serta mengonversi level puncak ke dB.</p>
  <h4>Poin bahasan</h4><p>Mengapa telinga bersifat logaritmik; perbedaan faktor 20 log10 (amplitudo/tegangan) versus 10 log10 (daya); titik referensi 0 dBFS (digital full scale) sebagai batas clipping mutlak (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>L_dB = 20 * log10(A / A_ref) untuk amplitudo; L_dB_daya = 10 * log10(P / P_ref).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah rasio berupa amplitudo (pakai 20) atau daya (pakai 10). 2. Bagi nilai ukur terhadap nilai referensi maksimum (A_ref = 1,0 pada float digital). 3. Hitung logaritma basis 10 dan kalikan. 4. Pastikan level digital puncak tidak melewati 0 dBFS (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika amplitudo sinyal digital bernilai 0,50 terhadap skala penuh 1,0, levelnya adalah 20 * log10(0,50) = -6,02 dBFS. Jika amplitudo turun lagi menjadi 0,10, levelnya menjadi 20 * log10(0,10) = -20,0 dBFS. Latihan: hitung level dBFS untuk amplitudo 0,25 dan 0,707.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi SPL akustik ruang mixing.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh bab kuantisasi (Bab 3), SNR (Bab 4), dan loudness (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 10 log10 untuk rasio tegangan atau amplitudo sampel PCM sehingga hasil desibel separuh dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Sinyal Analog, Diskrit Waktu, dan Digital</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga tahap transformasi dari tegangan kontinu menjadi deretan kata biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan operasi sampling dan kuantisasi pada sumbu waktu dan amplitudo.</p>
  <h4>Poin bahasan</h4><p>Sinyal analog (kontinu waktu &amp; amplitudo); sinyal diskrit waktu (tersampling, amplitudo masih kontinu); sinyal digital (diskrit waktu &amp; amplitudo); rantai ADC (Analog-to-Digital Converter) dan DAC (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>x[n] = x(n * T_s), dengan T_s = 1 / f_s; setelah kuantisasi diperoleh x_q[n] bernilai diskrit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring sinyal analog dengan filter low-pass anti-aliasing. 2. Lakukan pencuplikan (sampling) tiap T_s detik. 3. Kuantisasi tiap nilai amplitudo kontinu ke tingkat terdekat. 4. Kodekan hasil menjadi deret bit biner PCM (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju sampling f_s = 48.000 Hz, interval antar sampel adalah T_s = 1 / 48.000 = 20,83 mikrodetik. Satu detik suara stereo direpresentasikan oleh 48.000 pasang sampel berurutan yang siap dikuantisasi. Latihan: hitung interval T_s untuk laju 44.100 Hz dan 96.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan papan sirkuit PCB penguat mikrofon analog.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan konversi bagi Bab 2 (sampling) dan Bab 3 (kuantisasi).</p>
  <h4>Kesalahan umum</h4><p>Mengira peningkatan laju sampling juga otomatis meningkatkan resolusi amplitudo (dynamic range).</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Rantai Audio Digital End-to-End</h3></summary>
  <p><strong>Catatan:</strong> Menyusun gambaran menyeluruh perjalanan suara dari mikrofon hingga speaker pendengar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan minimal enam tahap berurutan dari penangkapan akustik hingga rekonstruksi analog.</p>
  <h4>Poin bahasan</h4><p>Mikrofon → Preamp → Filter Anti-Aliasing → ADC → Penyimpanan/Codec → DSP/Mixer → DAC → Filter Rekonstruksi → Amplifier → Speaker; titik potensi degradasi sinyal di setiap tahap (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>SNR sistem dibatasi oleh tahap terburuk dalam rantai sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan gain staging analog optimal sebelum ADC. 2. Rekam pada format tak terkompresi (PCM/WAV) atau lossless (FLAC). 3. Lakukan pemrosesan DSP di domain floating-point 32/64-bit. 4. Lakukan dithering saat turun ke 16-bit dan encoding lossy hanya pada tahap distribusi akhir (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu klip rekaman 24-bit (lantai noise -144 dBFS) direkam melalui preamp murah berlantai noise -88 dBFS, maka SNR efektif berkas tersebut tetap tertahan di sekitar 88 dB meskipun disimpan dalam 24-bit. Latihan: urutkan tahap di mana proses dithering dan encoding Opus harus dijalankan.</p>
  <h4>Batas Cakupan</h4><p>Detail plugin EQ dan kompresor dibahas khusus pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh modul Buku 28 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Melakukan transkode bolak-balik antar-codec lossy (MP3 ke AAC ke MP3) selama proses pengeditan.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 28 terhadap Buku 29 dan 30</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas materi representasi/kompresi audio digital dari pemrosesan efek DSP dan produksi musik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buku yang tepat untuk kebutuhan arsitektur codec, perancangan filter, atau mixing lagu.</p>
  <h4>Poin bahasan</h4><p>Buku 28 berfokus pada sampling, kuantisasi, dithering, WAV/PCM, FLAC, MP3/AAC/Opus, jitter, dan loudness; Buku 29 membahas filter FIR/IIR, EQ, dan kompresor; Buku 30 membahas DAW, rekaman, mixing, dan mastering kreatif (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus kuantitatif; peta cakupan tiga buku pada rumpun Pengolahan Audio.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 28 saat merancang pipeline perekaman, konversi format, streaming, atau validasi standar codec. 2. Lanjut ke Buku 29 untuk implementasi efek DSP matematis. 3. Lanjut ke Buku 30 untuk alur produksi lagu profesional (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi, tim pembuat aplikasi podcast perlu merujuk Buku 28 untuk memilih laju bit Opus 48–64 kbps mono dan standar loudness -16 LUFS, lalu Buku 29 untuk merancang filter high-pass 80 Hz penghilang dengung mikrofon. Latihan: petakan tiga masalah produksi audio ke Buku 28, 29, atau 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman antarmuka audio plugin VST/AU.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan memandu navigasi ke Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari penyetelan loudness mastering tanpa memahami perbedaan sample peak dan true peak digital.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teorema Sampling Nyquist-Shannon dan Aliasing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah landasan matematis pencuplikan sinyal waktu diskrit yang dirumuskan Claude Shannon (1949), fenomena aliasing, dan peran filter anti-aliasing.</p>
  <details>
  <summary><h3>A. Teorema Sampling Nyquist-Shannon (Shannon, 1949)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan syarat minimum laju sampling agar sinyal pita terbatas dapat direkonstruksi sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas Nyquist dan laju sampling minimum untuk sembarang lebar pita frekuensi.</p>
  <h4>Poin bahasan</h4><p>Frekuensi batas pita f_max; syarat f_s lebih dari 2 * f_max; frekuensi Nyquist f_N = f_s / 2; kebenaran bahwa sinyal di bawah Nyquist tidak kehilangan informasi bentuk gelombang di antara sampel (Shannon, 1949; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>f_N = f_s / 2; syarat tanpa aliasing: f_s lebih dari 2 * f_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi maksimum f_max yang ingin ditangkap. 2. Kalikan 2 untuk mendapat batas minimum teoritis. 3. Tambahkan ruang transisi (transition band) untuk filter anti-aliasing analog nyata. 4. Pilih standar baku industri terdekat (44,1 kHz atau 48 kHz) (Shannon, 1949).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk merekam seluruh rentang dengar manusia hingga f_max = 20.000 Hz, syarat minimum Nyquist adalah f_s lebih dari 40.000 Hz. CD audio memakai 44.100 Hz (f_N = 22.050 Hz), memberi ruang transisi sebesar 2.050 Hz di atas 20 kHz bagi filter analog. Latihan: hitung f_N untuk standar telepon 8 kHz dan standar siaran video 48 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian transformasi Fourier kontinu secara penuh.</p>
  <h4>Keterkaitan</h4><p>Mendasari seluruh pilihan sample rate pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira laju 44,1 kHz menghasilkan gelombang kotak-kotak kasar pada 20 kHz, padahal filter rekonstruksi mengembalikan sinus mulus sempurna.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Aliasing dan Frekuensi Lipat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi hantu (alias) yang muncul ketika sinyal melebihi batas Nyquist ikut tersampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi frekuensi alias yang muncul dari masukan melebihi f_s / 2.</p>
  <h4>Poin bahasan</h4><p>Pelipatan spektrum (spectral folding) di sekitar f_N; karakter non-harmonik alias yang sangat mengganggu telinga; mengapa alias tidak dapat dihapus setelah masuk ke file digital (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>f_alias = |f_in - k * f_s| untuk bilangan bulat k yang memetakan hasil ke rentang [0, f_s / 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan f_in dengan f_N = f_s / 2. 2. Jika f_in ≤ f_N, tidak terjadi aliasing. 3. Jika f_in lebih dari f_N, cari kelipatan k * f_s terdekat dan hitung |f_in - k * f_s|. 4. Pastikan filter anti-aliasing menekan energi di atas f_N sebelum ADC (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sinyal sinus 30.000 Hz masuk tanpa filter ke ADC berlaju f_s = 44.100 Hz (f_N = 22.050 Hz). Frekuensi alias yang terekam adalah |30.000 - 44.100| = 14.100 Hz, terdengar jelas sebagai desingan tinggi palsu. Latihan: hitung frekuensi alias bila nada 28.000 Hz disampling pada f_s = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliasing spasial piksel citra (lihat rumpun Pengolahan Citra).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urgensi filter analog dan oversampling di Subbab 2.C–E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan nada alias dengan filter low-pass setelah rekaman selesai, padahal alias sudah terlipat ke dalam pita dengar.</p>
  </details>
  <details>
  <summary><h3>C. Filter Anti-Aliasing Analog dan Ruang Transisi</h3></summary>
  <p><strong>Catatan:</strong> Merancang kebutuhan kemiringan roll-off filter analog sebelum proses ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar atenuasi yang dibutuhkan pada ruang transisi filter anti-aliasing.</p>
  <h4>Poin bahasan</h4><p>Kurva transisi dari passband (20 kHz) ke stopband (f_N); kelemahan filter analog orde tinggi (pergeseran fase dan biaya komponen); solusi industri modern dengan oversampling (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita transisi delta_f = f_N - f_pass.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan f_pass maksimum yang harus tetap rata (misal 20 kHz). 2. Hitung batas f_N = f_s / 2. 3. Hitung delta_f = f_N - f_pass; makin sempit delta_f makin curam orde filter yang dibutuhkan. 4. Gunakan oversampling pada ADC agar filter analog cukup landai (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_s = 44,1 kHz (f_N = 22.050 Hz) dan f_pass = 20.000 Hz, delta_f hanya 2.050 Hz (sekitar 0,14 oktaf). Untuk meredam 90 dB dalam jarak sesempit itu dibutuhkan filter analog sangat curam yang mahal dan rawan distorsi fase. Latihan: hitung delta_f jika f_s dinaikkan ke 96 kHz dengan f_pass tetap 20 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan nilai kapasitor dan induktor rangkaian analog.</p>
  <h4>Keterkaitan</h4><p>Mendorong penerapan oversampling pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa filter anti-aliasing selalu berbentuk analog di depan ADC dan bukan plugin digital setelah ADC.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi Sinyal dan Interpolasi Sinc</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana deretan sampel diskrit kembali menjadi kurva tekanan suara mulus di speaker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi kernel sinc ideal serta penggunaan filter rekonstruksi praktis di DAC.</p>
  <h4>Poin bahasan</h4><p>Teorema rekonstruksi Whittaker-Shannon; fungsi sinc(x) = sin(pi * x) / (pi * x); penghapusan citra spektrum tinggi (imaging) di atas f_N saat konversi DAC (Shannon, 1949; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>x_r(t) = sum_n x[n] * sinc((t - n * T_s) / T_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah deretan angka digital menjadi pulsa tegangan di DAC. 2. Lewatkan melalui filter low-pass rekonstruksi (smoothing filter) untuk menghapus replika frekuensi di atas f_N. 3. Hasil keluaran adalah gelombang kontinu unik yang sesuai sinyal asli pita terbatas (Shannon, 1949).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 48 kHz, sinyal 18 kHz hanya memiliki 48.000 / 18.000 = 2,67 sampel per siklus. Secara visual titik sampel tampak jarang, tetapi interpolasi sinc melalui filter rekonstruksi tetap mengembalikan sinus 18 kHz murni tanpa distorsi sudut tangga. Latihan: hitung jumlah sampel per siklus untuk nada 12 kHz pada laju 48 kHz dan 96 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan konvolusi sinc waktu tak hingga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teorema pencuplikan Subbab 2.A dengan sisi pemutaran (DAC).</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas digital hanya dari gambar sambungan garis lurus antar-titik sampel di editor DAW.</p>
  </details>
  <details>
  <summary><h3>E. Oversampling dan Anti-Imaging pada Konverter Modern</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana laju sampling internal 64x–256x mempermudah desain filter analog di ADC/DAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pelebaran pita transisi ketika oversampling diterapkan sebelum desimasi digital.</p>
  <h4>Poin bahasan</h4><p>Prinsip oversampling (pencuplikan jauh di atas 2*f_max); pemindahan tugas pemfilteran curam ke domain digital linear-phase; penurunan kepadatan noise kuantisasi per Hz (processing gain +3 dB per penggandaan laju) (Pohlmann, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan SNR akibat oversampling rasio OSR: delta_SNR = 10 * log10(OSR) dB ≈ 3,01 * log2(OSR) dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cuplik sinyal analog pada laju OSR * f_s (misal 64 * 48 kHz = 3,072 MHz) dengan filter analog orde rendah yang lembut. 2. Terapkan filter low-pass digital curam di dalam chip ADC. 3. Lakukan desimasi (downsampling) ke laju target 48 kHz (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rasio oversampling OSR = 16 (4 penggandaan laju), peningkatan SNR dari penyebaran noise kuantisasi adalah 10 * log10(16) = 12,04 dB (setara tambahan sekitar 2 bit resolusi efektif!). Latihan: hitung tambahan SNR dalam dB jika OSR = 64.</p>
  <h4>Batas Cakupan</h4><p>Detail modulator sigma-delta tingkat lanjut diuraikan di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar ke kuantisasi amplitudo pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap berkas konsumen 192 kHz otomatis jauh lebih baik daripada 48 kHz hanya karena prinsip oversampling konverter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kuantisasi, Bit Depth, dan Rentang Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan proses pemetaan amplitudo kontinu ke tingkat diskrit biner, kalkulasi error kuantisasi, serta aturan 6,02 dB per bit.</p>
  <details>
  <summary><h3>A. Tingkat Kuantisasi dan Ukuran Langkah (LSB)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah tingkat amplitudo diskrit yang tersedia pada kedalaman bit 8, 16, 24, dan 32 bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah level integer dan resolusi langkah terkecil (Least Significant Bit).</p>
  <h4>Poin bahasan</h4><p>Jumlah level N = 2^B; perbedaan representasi integer bertanda (signed two's complement) dan skala penuh puncak-ke-puncak; perbandingan 16-bit (65.536 level) versus 24-bit (16.777.216 level) (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>N = 2^B; Delta = V_pp / 2^B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan bit depth B. 2. Hitung N = 2^B. 3. Untuk tegangan puncak-ke-puncak V_pp, bagi dengan N untuk memperoleh ukuran langkah Delta (1 LSB). 4. Pastikan nilai ekstrem tidak melewati batas integer (clipping) (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Audio 16-bit memiliki 2^16 = 65.536 level integer (rentang -32.768 hingga +32.767). Audio 24-bit memiliki 2^24 = 16.777.216 level (256 kali lebih halus). Jika V_pp = 2,0 V, ukuran 1 LSB pada 16-bit adalah 2,0 / 65.536 = 30,52 mikrovolt. Latihan: hitung jumlah level dan ukuran 1 LSB untuk 12-bit dengan V_pp = 4,096 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur gerbang logika adder/multiplier biner.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar error kuantisasi pada Subbab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira 24-bit membuat suara dua kali lebih keras dibanding 16-bit, padahal 0 dBFS keduanya tetap sama.</p>
  </details>
  <details>
  <summary><h3>B. Error Kuantisasi dan Model Noise Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan antara nilai sampel kontinu asli dan nilai hasil pembulatan ke grid bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai error kuantisasi maksimum dan daya RMS noise kuantisasi ideal.</p>
  <h4>Poin bahasan</h4><p>Error pembulatan e[n] = x_q[n] - x[n] berada di rentang [-Delta/2, +Delta/2]; sifat distorsi harmonik saat sinyal berlevel rendah tanpa dither; asumsi distribusi seragam untuk sinyal kompleks berlevel memadai (Pohlmann, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>e_max = Delta / 2; e_rms = Delta / sqrt(12).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ukuran langkah kuantisasi Delta. 2. Hitung error maksimum akibat pembulatan terdekat: Delta / 2. 3. Hitung nilai efektif RMS dari distribusi seragam: Delta / sqrt(12). 4. Bandingkan e_rms terhadap level sinyal untuk menentukan kejernihan (Smith, 1999).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 16-bit dengan skala puncak-ke-puncak 2,0 V (Delta = 30,52 mikrovolt), error pembulatan maksimum adalah 15,26 mikrovolt dan noise kuantisasi RMS sebesar 30,52 / sqrt(12) = 8,81 mikrovolt. Latihan: hitung e_rms jika Delta = 0,01 V.</p>
  <h4>Batas Cakupan</h4><p>Model noise seragam gagal pada sinyal sinus murni amplitudo sangat kecil (solusinya dither di Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi penurunan rumus SNR pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap error kuantisasi selalu terdengar seperti desis lembut tanpa dither.</p>
  </details>
  <details>
  <summary><h3>C. Signal-to-Noise Ratio (SNR) dan Aturan 6,02 dB/bit</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas teoretis rentang dinamis maksimum audio PCM linier dari jumlah bit B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SNR ideal untuk sembarang bit depth integer.</p>
  <h4>Poin bahasan</h4><p>Hubungan matematis antara sinyal sinus skala penuh dan noise kuantisasi seragam; batas teoretis 16-bit (~98 dB) dan 24-bit (~146 dB); mengapa mikrofon dan ruangan nyata membatasi rekaman di kisaran 110–125 dB (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>SNR_dB ≈ 6,02 * B + 1,76 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan bit depth B. 2. Kalikan B dengan 6,02 dB. 3. Tambahkan konstanta 1,76 dB untuk sinyal sinus penuh. 4. Bandingkan terhadap lantai noise elektronik preamp nyata (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk audio CD 16-bit: SNR = 6,02 * 16 + 1,76 = 98,08 dB. Untuk audio studio 24-bit: SNR = 6,02 * 24 + 1,76 = 146,24 dB. Penambahan 8 bit memberi tambahan ruang dinamis sekitar 48,16 dB. Latihan: hitung SNR ideal untuk suara 8-bit dan 12-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas noise psikologis atau pembobotan A-weighting.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung saat mengevaluasi headroom di Subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap audio 24-bit dapat merekam 146 dB dinamis murni tanpa noise fisik dari termal resistor.</p>
  </details>
  <details>
  <summary><h3>D. Fixed-Point Integer versus Floating-Point 32-bit</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keamanan headroom dan rentang dinamis antara format perekaman 24-bit integer dengan pemrosesan internal 32-bit float.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pemrosesan DAW modern memakai 32-bit/64-bit float untuk mencegah clipping internal.</p>
  <h4>Poin bahasan</h4><p>Struktur IEEE 754 float 32-bit (1 bit tanda, 8 bit eksponen, 23 bit mantisa implisit 24-bit presisi); rentang dinamis teoritis lebih dari 1.500 dB; kemampuan melewati 0 dBFS di bus internal tanpa distorsi selama diturunkan sebelum output DAC (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi mantisa 32-bit float ≈ 24-bit (SNR lokal ~146 dB), eksponen skala dinamis lebih dari 1.500 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan 24-bit integer untuk perekaman standar lewat ADC. 2. Gunakan 32-bit float untuk seluruh mixing/DSP antar plugin agar lonjakan puncak sementara tidak terpotong. 3. Turunkan level master bus sebelum mengirim ke konverter 24-bit atau mengekspor 16-bit (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua trek 24-bit masing-masing berlevel -2 dBFS dijumlahkan, puncaknya mencapai +4 dBFS. Pada integer 24-bit, sinyal langsung terpotong keras di 0 dBFS. Pada bus 32-bit float, nilai +4 dBFS tersimpan utuh dan dapat diturunkan -5 dB menjadi -1 dBFS tanpa kerusakan sedikit pun. Latihan: jelaskan mengapa file rekaman 32-bit float tetap bisa rusak jika preamp analog mikrofon sudah clipping.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi biner denormal float.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kuantisasi Bab 3 ke alur gain staging Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Mengira ekspor master 32-bit float ke platform streaming akan lolos tanpa clipping bila levelnya +3 dBFS.</p>
  </details>
  <details>
  <summary><h3>E. Headroom, Clipping Digital, dan Gain Staging</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ruang aman di bawah 0 dBFS agar sinyal transient tidak pernah terpotong kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas target rekaman rata-rata (-18 dBFS RMS) dan mendiagnosis distorsi clipping.</p>
  <h4>Poin bahasan</h4><p>Perbedaan soft clipping analog yang hangat versus hard clipping digital tajam penuh harmonik ganjil; pentingnya headroom 6–12 dB saat merekam vokal atau perkusi dinamis; konversi skala kerja analog 0 VU ke -18 dBFS digital (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Headroom = 0 dBFS - Peak_terukur (dBFS).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Atur gain preamp agar rata-rata sinyal berada di sekitar -18 dBFS dan puncak tertinggi di -10 hingga -6 dBFS pada 24-bit. 2. Sisakan headroom aman agar teriakan atau pukulan drum mendadak tidak mencapai 0 dBFS. 3. Cek indikator clip (merah) setelah sesi rekaman (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak suara penyanyi mencapai -7,5 dBFS, headroom yang tersedia adalah 0 - (-7,5) = 7,5 dB. Bila penyanyi berteriak 9 dB lebih keras, puncak akan menabrak +1,5 dBFS dan terpotong rata di 0 dBFS (hard clipping). Latihan: tentukan headroom aman untuk rekaman drum 24-bit jika puncak tertinggi saat cek suara adalah -11 dBFS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain sirkuit limiter analog.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjadi prasyarat teknis untuk dithering Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Merekam sedekat mungkin dengan -0,1 dBFS pada 24-bit karena takut noise lantai, padahal lantai noise 24-bit sangat rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dithering dan Noise Shaping</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan teknik menambahkan noise mikroskopis terhitung untuk mengubah distorsi kuantisasi kasar menjadi desis lembut stabil saat menurunkan kedalaman bit.</p>
  <details>
  <summary><h3>A. Tujuan Dithering dan Linearisasi Kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami paradoks penambahan sedikit noise justru memulihkan detail musik sangat pelan di bawah 1 LSB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa truncating tanpa dither merusak ekor reverb dan nada rendah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan truncation (membuang bit bawah mentah-mentah), rounding biasa, dan dithering; pengubahan error kuantisasi yang berkorelasi dengan sinyal (distorsi) menjadi noise putih acak tidak berkorelasi; mempertahankan detail di bawah -96 dBFS pada 16-bit (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>x_dither = Quantize(x + d), dengan d adalah sinyal noise acak beramplitudo sangat kecil (sekitar 1–2 LSB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan semua pengeditan dan mastering pada 24-bit/32-bit float. 2. Saat merender ke 16-bit integer (CD/arsip), aktifkan dither tepat satu kali di akhir rantai. 3. Jangan pernah melakukan dither ulang pada file yang sudah diturunkan (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sinyal sinus sangat kecil beramplitudo 0,3 LSB akan hilang total (menjadi deretan nol diam) bila langsung dipotong ke 16-bit. Dengan menambahkan dither 1 LSB, sinyal kecil tersebut berhasil memodulasi kerapatan lompatan antara 0 dan 1 LSB sehingga tetap dapat didengar oleh telinga manusia di balik desis halus. Latihan: sebutkan satu kondisi di mana dither TIDAK perlu diaktifkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan statistik fungsi densitas probabilitas penuh.</p>
  <h4>Keterkaitan</h4><p>Mengatasi masalah error kuantisasi berkorelasi dari Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan dither di tengah proses produksi sebelum menaikkan kembali volume master sehingga desis dither ikut terdongkrak.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Dither: RPDF versus TPDF</h3></summary>
  <p><strong>Catatan:</strong> Memilih distribusi probabilitas dither terbaik agar modulasi noise tidak berfluktuasi mengikuti amplitudo sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan RPDF (1 LSB) dan TPDF (2 LSB) beserta alasan TPDF menjadi standar industri.</p>
  <h4>Poin bahasan</h4><p>Rectangular Probability Density Function (RPDF, satu sumber acak 1 LSB) yang masih menyisakan noise floor modulation; Triangular Probability Density Function (TPDF, penjumlahan dua noise independen rentang 2 LSB puncak-ke-puncak) yang menghilangkan baik distorsi maupun modulasi lantai noise (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>TPDF dihasilkan dari d = (r1 + r2) * Delta, dengan r1 dan r2 variabel acak seragam [-0,5; +0,5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk sebagian besar audio digital umum, pilih TPDF dither standar. 2. Gunakan amplitudo total 2 LSB puncak-ke-puncak (dua sumber acak dijumlahkan). 3. Hindari RPDF bila suara memiliki banyak jeda pelan atau ekor piano panjang (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan TPDF menaikkan lantai noise teoretis 16-bit sekitar 4,77 dB (dari -98,08 dB menjadi sekitar -93,3 dB) tetapi menghilangkan seluruh distorsi harmonik halus sehingga terdengar jauh lebih transparan secara psikoakustik. Latihan: hitung level noise lantai kira-kira setelah TPDF 16-bit dan 24-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik dither citra halftone.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.A dan menjadi landasan sebelum noise shaping Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Gaussian dither beramplitudo besar tanpa alasan pada audio standar 16-bit.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Noise Shaping Psikoakustik</h3></summary>
  <p><strong>Catatan:</strong> Menggeser energi desis dither menjauh dari pita paling sensitif telinga (2–5 kHz) menuju pita frekuensi sangat tinggi (15–22 kHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dither datar (flat TPDF) dengan noise-shaped dither (seperti POW-r atau UV22).</p>
  <h4>Poin bahasan</h4><p>Penggunaan filter umpan balik (error feedback) agar noise turun di area vokal/instrumen utama dan menumpuk di dekat Nyquist; peningkatan perceived dynamic range 16-bit hingga setara 19–20 bit di pita pendengaran utama (Katz, 2015; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>H_NTF(z) = 1 - z^-1 untuk noise shaping orde pertama sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan flat TPDF jika berkas 16-bit mungkin masih akan diproses ulang atau diubah laju samplingnya. 2. Gunakan noise shaping moderat hanya pada master akhir distribusi konsumen 44,1/48 kHz. 3. Hindari noise shaping ekstrem pada sinyal ber-sample rate rendah karena suara desis tinggi akan masuk ke area dengar (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada CD 16-bit 44,1 kHz, noise shaping orde tinggi dapat menekan lantai noise di pita kritis 1–4 kHz hingga sekitar -115 dBFS (tambahan kejernihan perseptual ~20 dB) sambil membuang energi desis ke atas 17 kHz di mana sensitivitas telinga merosot. Latihan: jelaskan risiko menerapkan noise shaping agresif pada master 44,1 kHz yang kemudian dikompresi ke MP3 bitrate rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan koefisien filter feedback kompleks.</p>
  <h4>Keterkaitan</h4><p>Diterapkan bersama TPDF (Subbab 4.B) dan terkait dengan modulator sigma-delta di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan noise shaping agresif dua kali pada berkas master yang sama sehingga menumpuk energi ultrasonik dan berisiko memicu clipping DAC.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Tepat Penerapan Dither dalam Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan emas satu kali dither hanya pada tahap kuantisasi turun (down-bit-depth).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit proyek ekspor audio agar bebas dari dither ganda maupun kehilangan dither.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan kapan harus dither: 32f ke 24i (opsional/sangat tipis), 32f/24i ke 16i (wajib), 16i ke 24i (tidak perlu), ekspor langsung ke 32f (tidak perlu), encoding ke MP3/AAC/Opus dari 24i/32f (tidak perlu) (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: dither hanya saat mengurangi jumlah bit integer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan limiter True Peak berada tepat sebelum tahap dither. 2. Jangan pernah mengutak-atik volume fader setelah blok dither. 3. Jika mengekspor sekaligus ke FLAC 16-bit dan MP3, buat MP3 langsung dari master 24-bit/32f tanpa dither terlebih dahulu (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada alur rilis lagu: master 32-bit float di-limiter ke -1,0 dBTP. Cabang A diekspor ke WAV 16-bit dengan TPDF dither untuk CD. Cabang B diekspor langsung dari 32-bit float tanpa dither ke encoder AAC 256 kbps untuk streaming. Latihan: tentukan apakah perlu dither saat mengonversi berkas arsip 16-bit ke 24-bit untuk dicampur dalam proyek baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alur pengiriman DDP pabrik CD.</p>
  <h4>Keterkaitan</h4><p>Menutup risiko kesalahan alur kerja dari Subbab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan dither bawaan DAW pada setiap ekspor stem internal padahal masih akan digabung kembali di proyek mixing.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Visual dan Uji Dengar Hasil Dither</h3></summary>
  <p><strong>Catatan:</strong> Memastikan fungsi dither bekerja benar melalui uji pembesaran gain (null/fade test) dan analisis spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji ekor fade-out -60 dB guna membedakan truncation kasar dari TPDF bersih.</p>
  <h4>Poin bahasan</h4><p>Prosedur uji fade-out sinus 1 kHz dari -60 dBFS ke -120 dBFS lalu dinaikkan +60 dB; mendengarkan perbedaan antara suara berderak pecah (truncation) dan sinus murni di atas desis rata (TPDF) (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; memakai analisis FFT dan rasio dBFS.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat nada uji 1 kHz pada 32-bit float dengan volume turun linear dari -60 dBFS ke -120 dBFS. 2. Ekspor dua versi ke 16-bit: tanpa dither dan dengan TPDF. 3. Impor kembali kedua file dan naikkan gain sebesar +60 dB. 4. Dengarkan dan amati spektrum harmonik palsu pada versi tanpa dither (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada versi tanpa dither, saat sinyal mencapai -96 dBFS ke bawah, nada 1 kHz langsung putus-putus dan memunculkan lonjakan harmonik ganjil tajam di 3 kHz dan 5 kHz. Pada versi TPDF, nada 1 kHz tetap terdengar halus dan konsisten tanpa lonjakan harmonik palsu. Latihan: jelaskan bagaimana melihat tanda noise shaping pada grafik penganalisis spektrum FFT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian psikoakustik buta ABX penuh (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membahas konverter sigma-delta di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengecek kualitas dither pada volume normal speaker laptop di mana lantai -93 dBFS mustahil terdengar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konverter ADC, DAC, dan Sigma-Delta</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja perangkat keras pengubah analog-ke-digital dan digital-ke-analog modern, sumber distorsi clock (jitter), serta arsitektur modulator 1-bit/multi-bit.</p>
  <details>
  <summary><h3>A. Arsitektur Konverter Flash, SAR, dan Sigma-Delta</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga topologi utama konverter sinyal dari sisi kecepatan, resolusi, dan efisiensi audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan hampir seluruh antarmuka audio modern memakai arsitektur Sigma-Delta.</p>
  <h4>Poin bahasan</h4><p>Flash ADC (sangat cepat, resolusi rendah untuk video), SAR ADC (menengah untuk instrumentasi), Sigma-Delta ADC (resolusi tinggi 24-bit murah untuk audio karena mengombinasikan oversampling 64x–256x dan noise shaping) (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju modulator f_mod = OSR * f_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan kriteria audio pita sempit (20 kHz) yang mengutamakan SNR dan linearitas tinggi dibanding latensi sub-mikrodetik. 2. Pilih konverter Sigma-Delta yang memindahkan filter anti-aliasing curam ke ranah digital. 3. Catat latensi grup (group delay) filter desimasi digital pada spesifikasi interface (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk audio f_s = 48 kHz dengan modulator 128x oversampling, modulator berjalan di 128 * 48.000 = 6,144 MHz. Hal ini memungkinkan filter analog luar cukup orde 1 atau 2 yang murah dan akurat fase. Latihan: hitung frekuensi kerja modulator bila f_s = 96 kHz dengan OSR = 64.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan tata letak silikon CMOS.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung prinsip oversampling (Bab 2.E) dan noise shaping (Bab 4.C).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan latensi konverter audio 0 sampel penuh pada ADC Sigma-Delta.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Modulasi Sigma-Delta dan Bitstream 1-Bit</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana satu atau sedikit bit pada kecepatan megahertz mampu mengkodekan sinyal audio 24-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur integrator, komparator, umpan balik DAC 1-bit, dan decimation filter.</p>
  <h4>Poin bahasan</h4><p>Loop modulator sigma-delta (integrator menjumlahkan error, komparator menghasilkan 1/0, umpan balik mengurangi error); prinsip kepadatan pulsa (Pulse Density Modulation / PDM); dasar format DSD pada SACD (2,8224 MHz) (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju DSD64 = 64 * 44.100 Hz = 2.822.400 bit/s per kanal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukan analog dijumlahkan dengan umpan balik negatif DAC 1-bit lalu diintegrasikan. 2. Komparator memutuskan pulsa tinggi atau rendah. 3. Kepadatan pulsa 1 tinggi mencerminkan puncak positif, pulsa merata 50% mencerminkan nol. 4. Filter desimasi mengubah aliran 1-bit berkecepatan tinggi menjadi PCM 24-bit 48 kHz (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Laju bit DSD64 (1-bit, 2,8224 MHz) untuk audio stereo adalah 2 * 2.822.400 = 5.644.800 bit/s (sekitar 5,64 Mbps), hampir tepat 4 kali lipat bitrate CD PCM 16-bit 44,1 kHz (1,4112 Mbps). Latihan: hitung bitrate stereo untuk format DSD128 (128 * 44.100 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengeditan DXD (352,8 kHz) untuk alur kerja SACD.</p>
  <h4>Keterkaitan</h4><p>Menjembatani modulasi 1-bit ke format PCM standar pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengeditan volume atau EQ langsung bisa dilakukan di aliran 1-bit DSD tanpa konversi sementara ke multi-bit.</p>
  </details>
  <details>
  <summary><h3>C. Clock Jitter dan Dampaknya pada SNR</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kesalahan waktu pencuplikan (aperture jitter) yang menimbulkan modulasi fase dan penurunan SNR di frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas SNR maksimum akibat jitter RMS tertentu pada nada berfrekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Definisi jitter (ketidakstabilan periodisitas osilator kristal); perbedaan interface jitter (saat transfer kabel) dan sampling clock jitter (saat ADC/DAC); dampak terbesar terjadi pada frekuensi sinyal tertinggi (20 kHz) (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>SNR_jitter_dB = -20 * log10(2 * pi * f_in * t_j_rms).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi sinyal maksimum f_in (misal 20 kHz). 2. Dapatkan spesifikasi jitter RMS t_j_rms dalam pikodetik atau nanodetik. 3. Hitung SNR_jitter menggunakan rumus logaritmik. 4. Bandingkan apakah batas SNR_jitter lebih rendah daripada SNR target bit depth (misal 115 dB) (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika clock memiliki jitter t_j_rms = 500 ps (5 * 10^-10 s) pada nada f_in = 20.000 Hz: 2 * pi * 20.000 * 5e-10 = 6,283e-5, sehingga SNR_jitter = -20 * log10(6,283e-5) = 84,04 dB (terdegradasi parah di bawah kemampuan 16-bit!). Untuk mencapai lebih dari 120 dB pada 20 kHz dibutuhkan jitter di bawah ~8 ps. Latihan: hitung SNR_jitter jika t_j_rms = 100 ps pada f_in = 10 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sirkuit phase-locked loop (PLL).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kualitas fisik konversi Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Membeli kabel digital USB atau optik super mahal dengan klaim menghilangkan jitter padahal DAC modern melakukan re-clocking asinkron.</p>
  </details>
  <details>
  <summary><h3>D. Inter-Sample Peaks dan True Peak</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa puncak gelombang analog hasil rekonstruksi DAC dapat melampaui sampel digital tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan batas aman -1,0 dBTP (True Peak) menurut ITU-R BS.1770-5.</p>
  <h4>Poin bahasan</h4><p>Sampel diskrit yang keduanya bernilai 0 dBFS dapat mewakili sinus di antara kedua sampel yang mencapai +3,01 dBFS saat direkonstruksi; penyebab clipping tersembunyi pada tahap DAC dan transkode lossy; pengukuran True Peak lewat oversampling minimal 4x (ITU-R BS.1770-5, 2023; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas True Peak umum streaming/broadcast: -1,0 dBTP (atau -2,0 dBTP untuk beberapa layanan radio/codec rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur puncak sinyal memakai True Peak meter ber-oversampling minimal 4x (192 kHz untuk sumber 48 kHz) sesuai Annex 2 ITU-R BS.1770-5. 2. Setel batas output limiter di -1,0 dBTP (bukan sekadar -0,1 dBFS sample peak). 3. Uji kembali setelah encoding lossy AAC/MP3 (ITU-R BS.1770-5, 2023).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gelombang sinus f_s / 4 yang dicuplik pada fase 45° dan 135° menghasilkan sampel bernilai 0,7071 (-3,01 dBFS). Jika dinormalisasi hingga sampel bernilai 1,0 (0 dBFS), puncak gelombang kontinu sejati di antara sampel akan naik ke sqrt(2) = 1,4142 (+3,01 dBTP), langsung memicu distorsi pada DAC lama. Latihan: jelaskan mengapa file ber-sample peak -0,2 dBFS masih dapat clipping saat diubah ke MP3.</p>
  <h4>Batas Cakupan</h4><p>Rincian perhitungan loudness LUFS dibahas khusus pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan praktis bagi seluruh distribusi audio digital Bab 11–16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan meter sample peak bawaan DAW dan mengabaikan peringatan merah True Peak.</p>
  </details>
  <details>
  <summary><h3>E. Latensi Buffer dan Sinkronisasi Clock Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Mengelola ukuran buffer ASIO/CoreAudio dan sinkronisasi word clock saat menghubungkan banyak perangkat digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu latensi satu arah dan pulang-pergi dari ukuran buffer dan laju sampling.</p>
  <h4>Poin bahasan</h4><p>Hubungan ukuran buffer (64, 128, 256, 512 sampel) terhadap latensi dan kestabilan CPU; risiko dropout/pop bila buffer terlalu kecil; pentingnya satu sumber master clock (Word Clock / S/PDIF / AES3) guna mencegah klik desinkronisasi (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi_ms = (buffer_samples / f_s) * 1.000; round-trip ≈ 2 * Latensi_ms + overhead ADC/DAC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat merekam langsung dengan monitoring software, pilih buffer kecil (64–128 sampel). 2. Saat mixing berat banyak plugin, naikkan buffer ke 512–1024 sampel untuk mencegah audio glitch. 3. Saat menghubungkan dua perangkat digital, tetapkan tepat satu sebagai Master Clock dan lainnya Slave (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_s = 48.000 Hz, buffer 128 sampel menghasilkan latensi satu arah (128 / 48.000) * 1.000 = 2,67 ms. Dengan jalur masuk dan keluar ditambah overhead konverter sekitar 1,5 ms, latensi pulang-pergi (round-trip) menjadi sekitar 2 * 2,67 + 1,5 = 6,84 ms (masih terasa responsif bagi pemain gitar/vokal). Latihan: hitung latensi satu arah untuk buffer 512 sampel pada f_s = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol jaringan Dante/AVB penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan parameter praktis bagi standar format Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dua perangkat audio digital sama-sama menjadi internal clock sehingga terdengar bunyi klik tajam berkala akibat selisih frekuensi kristal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Standar Laju Sampling dan Kedalaman Bit Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum alasan historis dan teknis di balik standar 44,1 kHz, 48 kHz, 96 kHz, 16-bit, dan 24-bit, serta kapan resolusi tinggi benar-benar bermanfaat.</p>
  <details>
  <summary><h3>A. 44,1 kHz (CD) versus 48 kHz (Video dan Broadcast)</h3></summary>
  <p><strong>Catatan:</strong> Memahami asal-usul pemilihan dua laju sampling utama serta pencegahan ketidaksinkronan pitch saat menggabungkan video dan audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih laju sampling tepat untuk proyek musik, podcast, film, dan game.</p>
  <h4>Poin bahasan</h4><p>44,1 kHz lahir dari kebutuhan kompatibilitas garis video NTSC/PAL era Sony PCM-1600; 48 kHz menjadi standar ITU/SMPTE video dan siaran televisi modern; masalah drift jika mencampur audio 44,1 dan 48 kHz tanpa resampling (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio laju 48.000 / 44.100 = 160 / 147 ≈ 1,0884 (+8,84%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan 48 kHz sebagai default tunggal untuk proyek video, YouTube, film, podcast video, dan game modern. 2. Gunakan 44,1 kHz hanya bila target eksklusif adalah duplikasi CD Red Book. 3. Hindari mencampur klip beda sample rate tanpa Sample Rate Conversion (SRC) bersih (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika berkas 44,1 kHz berdurasi 60 detik diputar paksa pada jam 48 kHz tanpa konversi, durasinya memendek menjadi 60 * (44.100 / 48.000) = 55,125 detik (lebih cepat 4,875 detik dan naik nada hampir 1,5 semitone!). Latihan: hitung durasi salah jika berkas 48 kHz sepanjang 120 detik diputar pada 44,1 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi tarik-turun film 23,976 fps (pull-down).</p>
  <h4>Keterkaitan</h4><p>Menetapkan standar proyek sebelum menyimpan file PCM di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merekam dialog film pada 44,1 kHz lalu mengimpor langsung ke timeline video 48 kHz tanpa resampling.</p>
  </details>
  <details>
  <summary><h3>B. Audio Resolusi Tinggi: 96 kHz dan 192 kHz</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi secara objektif kapan laju sampling ultra-tinggi memberi manfaat nyata dibandingkan biaya penyimpanan dan CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang trade-off kebutuhan ruang disk, beban DSP, dan keuntungan sound design/pitch-shifting.</p>
  <h4>Poin bahasan</h4><p>Fakta bahwa pendengaran dewasa jarang melampaui 18–20 kHz; keuntungan nyata 96 kHz untuk sound design (memperlambat suara 2x–4x tanpa kehilangan frekuensi tinggi) dan pencegahan aliasing pada plugin distorsi/saturasi nonlinear; risiko distorsi intermodulasi ultrasonik pada tweeter murah (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ukuran file dan beban CPU ≈ f_s_tinggi / f_s_dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk produksi musik/podcast biasa, 48 kHz/24-bit sudah sangat memadai dan hemat sumber daya. 2. Gunakan 96 kHz bila materi akan banyak diperlambat (time-stretch/pitch-shift ekstrem) seperti efek suara film/game. 3. Pastikan monitor tidak memancarkan ultrasonik tak terkendali (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman 1 menit stereo 24-bit pada 48 kHz membutuhkan 48.000 * 3 * 2 * 60 = 17,28 MB. Pada 192 kHz, kebutuhan melonjak 4 kali lipat menjadi 69,12 MB/menit (4,15 GB per jam!). Jika efek suara 96 kHz diperlambat 2 kali, energi ultrasonik 30 kHz turun ke 15 kHz yang masih terdengar jernih. Latihan: hitung ukuran 10 menit stereo 24-bit pada 96 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evaluasi marketing label Hi-Res Audio.</p>
  <h4>Keterkaitan</h4><p>Menggunakan perhitungan bitrate PCM yang diuraikan rinci di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan proyek mixing 80 trek di 192 kHz sehingga CPU kehabisan napas tanpa manfaat terukur bagi pendengar.</p>
  </details>
  <details>
  <summary><h3>C. Sample Rate Conversion (SRC) dan Resampling</h3></summary>
  <p><strong>Catatan:</strong> Melakukan konversi antar laju sampling (misal 48 kHz ke 44,1 kHz atau sebaliknya) tanpa menimbulkan aliasing atau ringing parah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih filter SRC linear-phase vs minimum-phase serta membaca rasio interpolasi-desimasi.</p>
  <h4>Poin bahasan</h4><p>Konsep upsampling, low-pass filtering, dan downsampling dengan faktor rasional L/M; bahaya linear interpolation sederhana yang memicu aliasing; perbandingan kualitas SRC modern (misal libsoxr) berdasarkan kedalaman stopband (Smith, 1999; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio 48 kHz ke 44,1 kHz = L/M = 147 / 160.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan konversi sampel laju hanya satu kali pada tahap ekspor akhir menggunakan algoritma SRC berkualitas tinggi (stopband lebih dari 120 dB). 2. Jaga headroom minimal -1 dBTP karena resampling dapat menaikkan puncak antar sampel. 3. Hindari menurunkan ke 44,1 kHz lalu menaikkan kembali ke 48 kHz (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Konversi 48.000 Hz ke 44.100 Hz memakai rasio faktor 147/160. Jika sinyal memiliki puncak awal -0,1 dBFS, ripple filter SRC dapat mendorong puncak naik ke +0,4 dBFS dan menyebabkan clipping. Oleh karena itu menyisakan batas -1,0 dBTP wajib sebelum SRC. Latihan: tentukan pecahan paling sederhana untuk mengonversi 96 kHz ke 48 kHz dan 44,1 kHz ke 22,05 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan koefisien filter polyphase FIR secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menghindari jebakan kualitas dari Subbab 6.A dan melengkapi proses mastering Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode resampling kualitas rendah di pengatur cepat editor yang meninggalkan distorsi alias terdengar.</p>
  </details>
  <details>
  <summary><h3>D. Bitrate dan Perhitungan Ukuran File Audio</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan penyimpanan serta bandwidth streaming untuk audio tak terkompresi secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bitrate (kbps), ukuran per menit (MB), dan total penyimpanan arsip multi-trek.</p>
  <h4>Poin bahasan</h4><p>Rumus dasar bitrate PCM = sample_rate * bit_depth * channels; konversi bit ke byte (bagi 8) dan decimal MB (10^6) vs binary MiB (2^20); contoh baku CD audio 1.411,2 kbps (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Bitrate (bps) = f_s * B * C; Ukuran (byte) = (Bitrate * t_detik) / 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan sample rate (Hz), bit depth (bit), dan jumlah kanal (1 mono, 2 stereo). 2. Bagi 1.000 untuk kbps atau 1.000.000 untuk Mbps. 3. Kalikan durasi (detik) dan bagi 8 untuk memperoleh byte. 4. Bagi 1.000.000 untuk MB desimal (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>CD stereo (44.100 Hz, 16-bit, 2 kanal): bitrate = 44.100 * 16 * 2 = 1.411.200 bps = 1.411,2 kbps. Satu lagu 4 menit (240 detik) berukuran (1.411.200 * 240) / 8 = 42.336.000 byte (42,34 MB). Latihan: hitung bitrate dan ukuran file 30 menit podcast mono 48 kHz 24-bit.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kompresi lossless dan lossy dibahas pada Bab 8 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai pembanding efisiensi kompresi di Bab 8–13.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara satuan megabit (Mbps) bandwidth jaringan dan megabyte (MB) kapasitas penyimpanan (faktor 8x).</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Profil Standar Berdasarkan Kasus Penggunaan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel referensi cepat pemilihan sample rate dan bit depth sesuai platform produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi f_s, B, dan kanal yang efisien untuk 5 skenario industri nyata.</p>
  <h4>Poin bahasan</h4><p>Standar arsip/master (48 kHz / 24-bit atau 96/24); suara telepon/VoIP (8–16 kHz / 48 kHz internal Opus); musik CD (44,1/16); audio game mobile (44,1/48 kHz lalu dikompresi); podcast mono (48 kHz rekaman → distribusi mono) (Pohlmann, 2011; RFC 6716, 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi biaya = rasio kualitas perseptual terhadap bitrate &amp; memori.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi target distribusi utama (web, bioskop, mobile, arsip). 2. Tetapkan standar tangkapan tertinggi yang masih efisien (umumnya 48 kHz/24-bit). 3. Turunkan format hanya pada tahap rilis akhir. 4. Dokumentasikan spesifikasi teknis proyek sebelum rekaman dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Podcast suara satu pembicara yang direkam stereo 96 kHz/24-bit menghabiskan 34,56 MB/menit (6 kali lebih besar dari mono 48 kHz/16-bit sebesar 5,76 MB/menit) tanpa manfaat tambahan bagi suara bicara tunggal. Latihan: pilih format rekaman dan format distribusi terbaik untuk (a) dialog film dokumenter, (b) efek suara game indie, (c) arsip lagu studio.</p>
  <h4>Batas Cakupan</h4><p>Detail codec distribusi dibahas di Bab 11–13.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Fondasi Audio Digital (Bab 1–6) sebelum masuk ke format file Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merekam semua saluran mikrofon vokal tunggal dalam format stereo dua kanal kembar yang memboroskan separuh kapasitas disk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Format PCM Tanpa Kompresi dan Container WAV/AIFF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur biner berkas audio mentah Pulse-Code Modulation beserta pembungkus (container) standar industri WAV, Broadcast WAV, dan AIFF.</p>
  <details>
  <summary><h3>A. Pengkodean Pulse-Code Modulation (PCM)</h3></summary>
  <p><strong>Catatan:</strong> Memahami tata letak sampel biner murni tanpa kompresi beserta representasi signed integer dan IEEE float.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca susunan sampel interleaved stereo pada urutan waktu diskrit.</p>
  <h4>Poin bahasan</h4><p>Struktur LPCM (Linear PCM) linier tanpa penekanan logaritmik; perbedaan little-endian (WAV/Intel) vs big-endian (AIFF/Motorola); penyusunan interleaved (L0, R0, L1, R1, ...) dibanding planar/non-interleaved (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Offset byte sampel ke-n pada kanal c = n * (C * B/8) + c * (B/8).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan endianness format file (little-endian untuk WAV). 2. Baca bit depth (misal 24-bit = 3 byte per sampel). 3. Lakukan interleaved stride sebesar C * (B/8) untuk melompat ke frame sampel berikutnya. 4. Normalisasi integer ke [-1,0; +1,0] saat masuk ke DSP (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada WAV stereo 24-bit (C=2, B/8=3 byte), satu frame sampel berukuran 6 byte. Sampel kanal kanan (c=1) pada indeks frame n=100 terletak di offset byte 100 * 6 + 1 * 3 = 603 relatif terhadap awal blok data. Latihan: hitung offset byte kanal kiri pada frame ke-50 untuk stereo 16-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas companding mu-law/A-law telepon lama.</p>
  <h4>Keterkaitan</h4><p>Menjadi muatan mentah yang dibungkus container RIFF WAV di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Membaca sampel 16-bit big-endian AIFF sebagai little-endian sehingga suara berubah menjadi white noise memekakkan telinga.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Header RIFF WAVE (44 Byte)</h3></summary>
  <p><strong>Catatan:</strong> Mengurai setiap field biner pada header WAV standar agar mampu memeriksa dan membangun berkas WAV secara programatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan offset 0–43 byte pada header WAV PCM dan menghitung ChunkSize dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Tiga chunk utama: RIFF header (12 byte), fmt chunk (24 byte untuk PCM), dan data chunk header (8 byte); field penting AudioFormat (1 = PCM, 3 = IEEE float), NumChannels, SampleRate, ByteRate, BlockAlign, BitsPerSample (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>ChunkSize = 36 + Subchunk2Size; ByteRate = SampleRate * NumChannels * BitsPerSample / 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi teks ASCII 'RIFF' di byte 0 dan 'WAVE' di byte 8. 2. Baca chunk 'fmt ' untuk mengekstrak jumlah kanal, sample rate, dan bit depth. 3. Cari marker 'data' (jangan berasumsi selalu di byte 36 karena bisa ada chunk metadata). 4. Gunakan Subchunk2Size untuk mengetahui panjang data audio dalam byte (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah berkas WAV mono 48 kHz 16-bit sepanjang 1 detik memiliki Subchunk2Size = 48.000 * 1 * 2 = 96.000 byte. Nilai ByteRate = 96.000, BlockAlign = 2, dan ChunkSize = 36 + 96.000 = 96.036 byte (total ukuran berkas 96.044 byte). Latihan: hitung ByteRate, BlockAlign, dan ukuran berkas total untuk 5 detik stereo 44,1 kHz 16-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup chunk ekstensi WAVE_FORMAT_EXTENSIBLE untuk multi-kanal lebih dari 2 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mendukung pembacaan metadata Broadcast WAV di Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan offset tetap byte 44 saat memotong file WAV eksternal yang mengandung chunk metadata tambahan seperti 'LIST' atau 'JUNK'.</p>
  </details>
  <details>
  <summary><h3>C. Batas Ukuran 4 GB pada WAV Klasik dan Solusi RF64</h3></summary>
  <p><strong>Catatan:</strong> Mengenai keterbatasan field integer 32-bit tak bertanda pada header RIFF dan cara format RF64/W64 mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung durasi maksimum perekaman WAV 32-bit sebelum terpotong korup.</p>
  <h4>Poin bahasan</h4><p>Batas maksimum uint32 = 2^32 - 1 byte (~4,29 GB desimal / 4 GiB); masalah rekaman live berjam-jam multi-kanal yang melampaui 4 GB; standar EBU RF64 (chunk 'ds64' 64-bit) dan Sony Wave64 sebagai pengganti aman (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi maksimum (detik) = 4.294.967.295 / ByteRate.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung estimasi ukuran rekaman sebelum merekam sesi panjang multi-trek. 2. Jika mendekati 3,5 GB, aktifkan opsi RF64/CAF/W64 di perekam atau DAW. 3. Pecah file panjang menjadi beberapa segmen otomatis bila perangkat hanya mendukung WAV klasik. 4. Uji file hasil di pemutar tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rekaman 8 kanal 48 kHz 24-bit, ByteRate = 48.000 * 8 * 3 = 1.152.000 byte/detik. Batas 4 GiB (4.294.967.295 byte) tercapai hanya dalam 4.294.967.295 / 1.152.000 = 3.728 detik (62,1 menit!). Latihan: hitung durasi maksimum WAV klasik untuk rekaman stereo 96 kHz 32-bit float.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur filesystem FAT32.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batasan container Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Merekam konser orkestra 24-trek 96 kHz ke format WAV biasa selama 2 jam hingga file korup di atas batas 4 GB.</p>
  </details>
  <details>
  <summary><h3>D. Broadcast WAV (BWF), AIFF, dan Metadata Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan kode waktu (timecode), judul, dan catatan lokasi langsung di dalam berkas audio profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan BWF pada film/broadcast dan kompatibilitas AIFF pada ekosistem Apple lama.</p>
  <h4>Poin bahasan</h4><p>Chunk 'bext' (Broadcast Extension) dalam BWF menyimpan stempel waktu TimeReference (jumlah sampel sejak tengah malam) untuk sinkronisasi otomatis video; perbedaan AIFF (big-endian) dan AIFC; format Core Audio Format (CAF) Apple 64-bit (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>TimeReference (sampel) = total_detik_sejak_tengah_malam * SampleRate.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk produksi film/TV, wajib ekspor audio produksi sebagai Broadcast WAV (BWF) agar timecode menempel. 2. Simpan informasi proyek/take pada field Description chunk bext. 3. Gunakan CAF atau RF64 jika membutuhkan metadata kaya dan durasi lebih dari 4 GB.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek 48 kHz, klip audio yang mulai direkam tepat pukul 01:00:00 (3.600 detik setelah tengah malam) memiliki nilai TimeReference = 3.600 * 48.000 = 172.800.000 sampel. Editor video dapat menjatuhkan klip langsung ke detik 3.600 tanpa sinkronisasi manual. Latihan: hitung nilai TimeReference untuk pukul 00:15:30 pada laju 48 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguncian SMPTE LTC perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan standar pengiriman file arsip Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi file BWF hasil syuting menggunakan alat konverter musik gratisan yang membuang chunk 'bext'.</p>
  </details>
  <details>
  <summary><h3>E. Multikanal, Channel Mask, dan Interleaving</h3></summary>
  <p><strong>Catatan:</strong> Menangani konfigurasi suara surround 5.1, 7.1, dan penempatan urutan kanal baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan enam kanal baku 5.1 pada file WAV sesuai spesifikasi Microsoft/ITU.</p>
  <h4>Poin bahasan</h4><p>Urutan baku WAV 5.1: FL (Front Left), FR (Front Right), FC (Front Center), LFE (Low Frequency Effects), BL (Back Left), BR (Back Right); perbedaan urutan film/SMPTE dibanding DTS; penggunaan dwChannelMask pada WAVE_FORMAT_EXTENSIBLE (ITU-R BS.1770-5, 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Bitmask 5.1 standar = 0x3F (FL+FR+FC+LFE+BL+BR).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi urutan kanal file sebelum melakukan mixing atau encoding surround. 2. Pastikan kanal LFE hanya memuat frekuensi rendah (di bawah 120 Hz). 3. Uji pemetaan suara dengan berkas uji Channel ID (kiri, kanan, tengah, belakang). 4. Jangan mengandalkan nama file saja tanpa memeriksa header.</p>
  <h4>Contoh &amp; latihan</h4><p>File surround 5.1 (6 kanal) pada 48 kHz 24-bit memiliki ByteRate = 48.000 * 6 * 3 = 864.000 byte/detik (6,912 Mbps). Satu film 2 jam (7.200 detik) berukuran 6,22 GB hanya untuk trek audio PCM 5.1 tanpa kompresi. Latihan: hitung ukuran audio 7.1 (8 kanal) 48 kHz 24-bit berdurasi 90 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas objek audio Dolby Atmos 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi pembanding sebelum kompresi lossless Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan stem surround dengan urutan kiri-tengah-kanan sehingga dialog vokal keluar dari speaker samping kanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kompresi Lossless: FLAC dan ALAC (RFC 9639)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja pengurangan ukuran file audio hingga 40–60% tanpa menghilangkan satu bit pun dari sampel PCM asli menggunakan prediksi linear dan kode entropi.</p>
  <details>
  <summary><h3>A. Mengapa Kompresor Teks (ZIP) Buruk untuk Audio</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kompresor kamus umum dengan algoritma prediksi audio khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan sampel audio yang berkorelasi waktu memerlukan pemodelan prediktif.</p>
  <h4>Poin bahasan</h4><p>Sinyal audio gelombang kontinu memiliki korelasi sangat tinggi antar sampel berdekatan namun jarang memiliki string byte kembar identik; batas rasio ZIP hanya 5–15% dibanding FLAC 40–60%; prinsip dekorrelasi + residual coding (RFC 9639, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>s_residual[n] = s[n] - s_pred[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa perbedaan antar dua sampel audio berurutan jauh lebih kecil nilainya daripada amplitudo absolutnya. 2. Kurangi nilai sampel dengan hasil prediksi masa lalu untuk mendapat residual mendekati nol. 3. Kodekan angka kecil residual menggunakan bit lebih sedikit (RFC 9639, 2024).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua sampel berurutan bernilai 21.400 dan 21.412, menyimpan keduanya langsung membutuhkan 16 + 16 = 32 bit. Menyimpan sampel awal 21.400 ditambah selisih (residual) +12 cukup membutuhkan 16 + 5 = 21 bit (penghematan 34,4% tanpa kehilangan sedikit pun!). Latihan: hitung besar residual bila sinyal bergerak 10.500 → 10.495 → 10.492 memakai prediksi orde 1 sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kompresi LZ77 atau BWT teks.</p>
  <h4>Keterkaitan</h4><p>Memotivasi arsitektur FLAC pada Subbab 8.B–D.</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan proyek WAV ke format RAR/ZIP alih-alih FLAC sehingga kehilangan kemampuan pemutaran langsung dan menghemat terlalu sedikit ruang.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur FLAC: Prediksi dan Coding Residual (RFC 9639)</h3></summary>
  <p><strong>Catatan:</strong> Membedah empat metode pemodelan FLAC dan pengkodean Rice/Golomb berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan empat metode subframe FLAC (Verbatim, Constant, Fixed, LPC) dan syarat kompresi bebas rugi.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan RFC 9639 (2024): Constant (diam digital/DC), Verbatim (tanpa korelasi), Fixed predictor (5 polinomial tetap orde 0–4), Linear Predictive Coding (LPC hingga orde 32); pengkodean residual dengan Rice coding 4-bit/5-bit (RFC 9639, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran blok streamable standar umumnya 1.152 hingga 4.608 sampel per frame.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi PCM menjadi blok tetap (frame). 2. Lakukan dekorrelasi kanal stereo (Mid-Side: M=(L+R)/2, S=L-R). 3. Pilih predictor terbaik yang menghasilkan energi residual terkecil. 4. Kodekan residual dengan kode Rice dan sisipkan metadata CRC frame (RFC 9639, 2024).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lagu pop dengan vokal berada di tengah (L ≈ R), transformasi Mid-Side membuat kanal Side (L-R) memiliki nilai mendekati nol sehingga dapat dikompresi jauh lebih hemat dibanding kanal L dan R terpisah. FLAC mendukung 1–8 kanal, 4–32 bit, dan 1 Hz hingga 1.048.575 Hz. Latihan: sebutkan metode FLAC paling efisien untuk segmen hening digital selama 2 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kalkulasi autokorelasi Levinson-Durbin.</p>
  <h4>Keterkaitan</h4><p>Menguraikan spesifikasi resmi IETF terbaru (RFC 9639).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan FLAC dapat mengompresi white noise acak secara signifikan (white noise tidak berkorelasi sehingga memakai mode Verbatim).</p>
  </details>
  <details>
  <summary><h3>C. Tingkat Kompresi FLAC (0–8) dan Kecepatan Dekode</h3></summary>
  <p><strong>Catatan:</strong> Menimbang beban CPU saat encoding terhadap ukuran file dan kecepatan decoding asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih level kompresi FLAC terbaik untuk arsip, streaming lokal, atau perangkat mobile.</p>
  <h4>Poin bahasan</h4><p>Level kompresi 0 (encoding tercepat, rasio lebih rendah) hingga 8 (encoding paling lambat, rasio maksimal dengan LPC orde tinggi); fakta penting bahwa kecepatan dekode FLAC nyaris sama cepat di semua level kompresi (RFC 9639, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kompresi = Ukuran_FLAC / Ukuran_WAV; Penghematan = (1 - Rasio) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan level 5 (default baku) untuk keseimbangan terbaik waktu dan ukuran. 2. Gunakan level 8 untuk arsip permanen master yang hanya di-encode satu kali. 3. Jangan khawatir terhadap beban dekode di HP pengguna karena dekode tetap sangat ringan (RFC 9639, 2024).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah berkas WAV 16-bit 44,1 kHz berukuran 50,0 MB dikompresi FLAC level 0 menjadi 30,2 MB (hemat 39,6%), level 5 menjadi 27,8 MB (hemat 44,4%), dan level 8 menjadi 27,3 MB (hemat 45,4%). Selisih antara level 5 dan 8 hanya 0,5 MB (1,8%) meski waktu encoding level 8 bisa 3x lebih lama. Latihan: hitung persentase penghematan bila WAV 80 MB menjadi FLAC 44 MB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi perangkat keras FPGA decoder FLAC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.B untuk keputusan alur kerja produksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira FLAC level 8 menurunkan kualitas suara dibanding level 0 (seluruh level 0–8 dijamin 100% bit-identik!).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Integritas Bitstream dengan Checksum MD5</h3></summary>
  <p><strong>Catatan:</strong> Memastikan file arsip lossless benar-benar bit-identik dengan WAV asli dan bebas korupsi bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran tanda tangan MD5 128-bit pada blok STREAMINFO FLAC.</p>
  <h4>Poin bahasan</h4><p>Field MD5 128-bit wajib menyimpan checksum data audio PCM tak terkompresi di blok STREAMINFO (RFC 9639, 2024); CRC-8 pada header frame dan CRC-16 pada akhir frame untuk deteksi error transmisi; perintah pengujian otomatis flac -t (tanpa menulis ulang).</p>
  <h4>Definisi &amp; notasi</h4><p>Checksum cocok = jaminan bit-identik terhadap PCM asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat mengonversi arsip WAV ke FLAC, pastikan encoder menghitung dan menyimpan MD5 PCM. 2. Lakukan audit berkala dengan memverifikasi dekode penuh terhadap hash MD5 tersebut. 3. Segera pulihkan dari salinan cadangan bila satu frame gagal CRC (RFC 9639, 2024).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah bit di tengah berkas WAV rusak di hard disk, pemutar WAV tetap memutarnya sebagai bunyi klik keras tanpa peringatan. Pada FLAC, blok STREAMINFO menyimpan MD5 audio asli sehingga pengujian verifikasi langsung mendeteksi ketidakcocokan bahkan akibat kerusakan satu bit saja. Latihan: sebutkan perbedaan fungsi CRC-16 per frame dengan MD5 global STREAMINFO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencegahan korupsi media penyimpanan RAID.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integritas file ke manajemen arsip Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan hash MD5 bernilai 0 (tidak dihitung) saat menerima kiriman FLAC mentah.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan FLAC, ALAC, dan WavPack</h3></summary>
  <p><strong>Catatan:</strong> Memilih format lossless terbaik sesuai kompatibilitas sistem operasi, hardware, dan dukungan floating-point.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih di antara FLAC, ALAC, dan WavPack berdasarkan ekosistem perangkat dan bit depth.</p>
  <h4>Poin bahasan</h4><p>FLAC (standar terbuka IETF RFC 9639, dukungan lintas platform luas, integer 4–32 bit); ALAC (Apple Lossless, terbuka sejak 2011, native di iOS/macOS/MP4); WavPack (mendukung IEEE 32-bit float yang belum didukung FLAC standar).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; evaluasi matriks kompatibilitas, lisensi, dukungan float, dan rasio kompresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih FLAC sebagai standar terbuka utama untuk distribusi, arsip, dan Android/Windows/Linux. 2. Pilih ALAC hanya jika target eksklusif adalah perangkat lunak Apple lama (iTunes/Logic lawas). 3. Pilih WavPack bila wajib mengarsipkan master 32-bit floating-point secara lossless.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah label rekaman menerima master 32-bit float sebesar 120 MB per lagu. Karena FLAC standar (RFC 9639) berfokus pada integer PCM hingga 32-bit, tim memilih WavPack untuk kompresi lossless float sekitar 72 MB (hemat 40%) dan merilis FLAC 24-bit untuk pembeli konsumen. Latihan: tentukan format lossless terbaik untuk arsip game Unity Android dan arsip master studio 32-bit float.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format APE (Monkey's Audio) yang lambat didekode.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum memasuki psikoakustika dan kompresi lossy Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memaksa mengonversi arsip 32-bit float ke FLAC integer tanpa menurunkan gain dan dithering sehingga puncak di atas 0 dBFS terpotong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Psikoakustika dan Dasar Kompresi Lossy</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa codec seperti MP3, AAC, dan Opus mampu memangkas ukuran file hingga 90% dengan membuang informasi yang tidak disadari telinga manusia.</p>
  <details>
  <summary><h3>A. Ambang Pendengaran Absolut (Threshold in Quiet)</h3></summary>
  <p><strong>Catatan:</strong> Memahami ketidaksensitifan telinga pada frekuensi sangat rendah dan sangat tinggi dibanding pita vokal 2–5 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva ambang dengar absolut dan mengidentifikasi frekuensi yang mudah dibuang encoder.</p>
  <h4>Poin bahasan</h4><p>Telinga paling peka di sekitar 2 kHz hingga 5 kHz (saluran telinga beresonansi); energi sangat kecil di bawah 50 Hz atau di atas 16 kHz tidak terdengar jika berada di bawah kurva ATH; pemangkasan pita tak terdengar oleh model psikoakustik (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Suara hanya terdengar jika level dB SPL melampaui ATH(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi spektrum energi per pita frekuensi kritis (Bark scale). 2. Bandingkan tiap pita terhadap kurva ambang dengar absolut. 3. Alokasikan nol atau sangat sedikit bit pada komponen yang jatuh di bawah ambang dengar (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan suara rendah, nada 30 Hz memerlukan level sekitar +60 dB lebih keras daripada nada 3.000 Hz hanya untuk sekadar mulai terdengar. Encoder lossy memanfaatkan sifat ini dengan memangkas bit di frekuensi ekstrem agar bit berharga dipakai di pita 1–5 kHz. Latihan: jelaskan mengapa peningkatan bass ekstrem pada lagu bisa mengganggu alokasi bit di frekuensi vokal pada codec bitrate rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemeriksaan audiometri klinis medis.</p>
  <h4>Keterkaitan</h4><p>Membuka landasan kompresi lossy untuk Bab 10 sampai 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua frekuensi 20 Hz–20 kHz sama pentingnya bagi persepsi telinga.</p>
  </details>
  <details>
  <summary><h3>B. Simultaneous Frequency Masking dan Pita Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena suara keras yang menyembunyikan suara lebih pelan di frekuensi berdekatan pada waktu yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan kurva masking asimetris dan pengaruhnya terhadap penyembunyian noise kuantisasi.</p>
  <h4>Poin bahasan</h4><p>Masker dan maskee; 24–25 critical bands (skala Bark); sifat asimetris masking di mana frekuensi rendah jauh lebih efektif menutupi frekuensi tinggi di atasnya (upward spread of masking) dibanding sebaliknya (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin masking = Level_Sinyal_Maskee - Ambang_Masking(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan analisis spektrum waktu-frekuensi (FFT) untuk mendeteksi nada keras (masker). 2. Hitung kurva penyembunyian (masking curve) di sekitarnya. 3. Pastikan noise kuantisasi di setiap pita kritis tetap berada di bawah kurva masking sehingga tidak terdengar (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tendangan drum bass keras pada 100 Hz sebesar 85 dB SPL menciptakan kurva masking yang bisa menyembunyikan suara desis kuantisasi lemah di 120–250 Hz sebesar 50 dB SPL. Codec lossy dapat memakai bit depth lebih rendah secara lokal di pita itu tanpa perbedaan yang disadari pendengar. Latihan: sebutkan perbedaan antara upward masking dan downward masking.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan fungsi penyebaran Schroeder.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme inti bagi MP3 (Bab 11) dan AAC (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menghapus suara bass dominan pada tahap pre-processing setelah encoding karena dapat membuka noise kuantisasi tersembunyi.</p>
  </details>
  <details>
  <summary><h3>C. Temporal Masking: Pre-Masking dan Post-Masking</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ketidakmampuan otak membedakan suara sangat lemah sesaat sebelum dan sesudah letupan suara keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan rentang durasi pre-masking (beberapa ms) dan post-masking (hingga 100–200 ms).</p>
  <h4>Poin bahasan</h4><p>Pre-masking (backward masking) singkat sekitar 5–20 ms sebelum hentakan keras; post-masking (forward masking) lebih panjang sekitar 50–200 ms setelah hentakan mereda; risiko artefak pre-echo jika jendela transformasi codec terlalu panjang (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela analisis pendek (2–5 ms) mencegah noise menyebar keluar zona pre-masking.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Deteksi lonjakan transient tajam (misal tepuk tangan atau snare drum). 2. Perpendek ukuran jendela MDCT dari frame panjang (20 ms) ke frame pendek (2–5 ms) saat transient muncul. 3. Kurangi kebocoran noise kuantisasi sebelum hentakan suara (pre-echo) (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suara kastanyet meletup tiba-tiba di dalam jendela frame panjang 25 ms, noise kuantisasi menyebar merata ke seluruh 25 ms termasuk 15 ms hening sebelum kastanyet. Karena pre-masking hanya bertahan ~5 ms, terdengar desisan pendek mendahului pukulan (pre-echo). Latihan: jelaskan mengapa musik perkusi cepat lebih sulit dikompresi oleh MP3 dibanding pad vokal lembut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan saraf korteks auditori biologis.</p>
  <h4>Keterkaitan</h4><p>Memotivasi block switching di MP3/AAC (Bab 11–12) dan frame pendek Opus (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frame tetap panjang untuk mengejar efisiensi kompresi pada musik perkusi cepat.</p>
  </details>
  <details>
  <summary><h3>D. Perceptual Entropy dan Alokasi Bit Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan bit minimum tiap blok audio agar seluruh noise kuantisasi tetap tak terdengar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep Signal-to-Mask Ratio (SMR) sebagai panduan bit reservoir.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara Signal-to-Noise Ratio (SNR) dan Signal-to-Mask Ratio (SMR); pita dengan SMR tertinggi mendapat bit terbanyak; konsep bit reservoir untuk meminjam bit dari bagian hening ke bagian kompleks (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>SMR_i = Energi_Pita_i - Ambang_Masking_i (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur energi dan hitung ambang masking pada tiap pita kritis. 2. Hitung SMR_i untuk menentukan berapa bit minimum yang diperlukan pita ke-i (SMR / 6,02). 3. Ulangi iterasi kuantisasi hingga total bit sesuai anggaran bitrate target (Pohlmann, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu pita memiliki energi 70 dB dan ambang masking 46 dB, maka SMR = 24 dB. Untuk menekan noise kuantisasi di bawah ambang masking cukup dibutuhkan kira-kira 24 / 6,02 ≈ 4 bit per sampel pada pita tersebut alih-alih 16 bit penuh (hemat 75% bit!). Latihan: hitung perkiraan bit minimum untuk pita dengan SMR = 42 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma quantizer inner-outer loop kode C encoder.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur kerja kompresi psikoakustik sebelum membahas MDCT di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh pita frekuensi mendapat jumlah bit sama rata pada setiap milidetik.</p>
  </details>
  <details>
  <summary><h3>E. Artefak Umum Kompresi Lossy</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda suara cacat akibat kekurangan bit agar dapat melakukan QA kualitas audio dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi empat artefak klasik kompresi lossy: pre-echo, metallic ringing/swirling, stereo collapse, dan bandwidth cutoff.</p>
  <h4>Poin bahasan</h4><p>Pre-echo pada perkusi; birdies/swirling akibat pita frekuensi mendadak nyala-mati; penyempitan panggung stereo akibat intensity stereo agresif; pemotongan frekuensi tinggi (low-pass cutoff sekitar 16 kHz pada MP3 128 kbps) (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Cutoff tipikal: MP3 128 kbps (~16 kHz), MP3 320 kbps (~20 kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dengarkan simbal drum dan tepuk tangan untuk memeriksa pre-echo serta swirling metalik. 2. Amati grafik spektrogram untuk melihat apakah ada garis potong tajam di 15–16 kHz. 3. Naikkan bitrate atau ganti ke codec modern (Opus/AAC) jika artefak terdengar jelas (Katz, 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memeriksa file MP3 96 kbps melalui spektrogram, terlihat garis potong datar di 15 kHz dan celah frekuensi kosong di antara nada pelan. Dengan menaikkan ke Opus 96 kbps, spektrum penuh hingga 20 kHz tetap terjaga bersih tanpa swirling. Latihan: sebutkan dua instrumen atau bunyi yang paling baik dipakai sebagai bahan uji artefak lossy.</p>
  <h4>Batas Cakupan</h4><p>Pengujian ABX formal diuraikan khusus pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar ke transformasi frekuensi MDCT di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas file hasil kompresi hanya dari ukuran megabyte tanpa melihat spektrogram atau melakukan uji dengar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transformasi Waktu-Frekuensi dan MDCT</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan jembatan matematis dari sampel domain waktu ke representasi spektral blok tumpang-tindih yang dipakai hampir semua codec audio lossy modern. Fokus berada pada MDCT, fungsi jendela, dan pengendalian artefak blok.</p>
  <details>
  <summary><h3>A. Representasi DFT dan STFT pada Sinyal Audio</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sinyal suara dipecah menjadi bingkai pendek untuk diamati kandungan frekuensinya dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi frekuensi dan resolusi waktu dari ukuran bingkai FFT/STFT pada laju sampling tertentu.</p>
  <h4>Poin bahasan</h4><p>Transformasi Fourier Diskrit (DFT) mengonversi N sampel waktu menjadi N titik spektrum kompleks; Short-Time Fourier Transform (STFT) menerapkan jendela geser; trade-off ketidakpastian waktu-frekuensi (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_f = fs / N (Hz); Delta_t = N / fs (detik); hop size H = N * (1 - overlap).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan laju sampling fs dan panjang blok N. 2. Hitung resolusi frekuensi Delta_f = fs / N. 3. Hitung durasi blok Delta_t = N / fs. 4. Tentukan rasio tumpang-tindih 50% hingga 75% untuk kelancaran transisi antarbingkai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fs = 48.000 Hz dengan N = 1.024 sampel, Delta_f = 46,875 Hz dan Delta_t = 21,3 ms. Jika N dinaikkan ke 4.096, Delta_f menajam menjadi 11,7 Hz tetapi Delta_t melebar ke 85,3 ms sehingga pukulan drum cepat menjadi kabur. Latihan: hitung Delta_f dan Delta_t untuk N = 2.048 pada fs = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kode FFT berbasis SIMD atau implementasi plugin EQ real-time yang menjadi bagian Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi MDCT di Subbab B dan analisis spektrogram pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran jendela sangat besar untuk semua jenis audio tanpa menyadari hilangnya ketajaman transien.</p>
  </details>
  <details>
  <summary><h3>B. Modified Discrete Cosine Transform (MDCT)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa codec modern memilih MDCT dibanding DFT standar untuk kompresi audio lossy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sifat critically sampled dan Time-Domain Aliasing Cancellation (TDAC) pada MDCT.</p>
  <h4>Poin bahasan</h4><p>MDCT memetakan 2N sampel masukan menjadi N koefisien frekuensi riil; pengurangan redudansi 50% tanpa kehilangan rekonstruksi sempurna bila dipasangkan dengan IMDCT dan tumpang-tindih 50% (Pohlmann, 2011; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>X[k] = sum_(n=0)^(2N-1) x[n] * w[n] * cos((pi/N) * (n + 0,5 + N/2) * (k + 0,5)), untuk k = 0 hingga N - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil 2N sampel berurutan yang telah dikalikan jendela w[n]. 2. Hitung N koefisien riil X[k] dengan MDCT. 3. Pada sisi dekoder, jalankan IMDCT untuk memperoleh 2N sampel. 4. Jumlahkan separuh blok lama dan separuh blok baru (overlap-add) agar aliasing domain waktu saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika MP3 atau AAC memakai bingkai 1.024 koefisien, jendela masukan sebenarnya sepanjang 2.048 sampel dengan pergeseran 1.024 sampel. Aliasing pada setengah blok pertama dibatalkan tepat oleh setengah blok berikutnya saat penjumlahan IMDCT (TDAC). Latihan: sebutkan syarat aljabar pada jendela w[n] agar TDAC terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh matriks kosinus ortogonal dan optimasi kupu-kupu FFT cepat diserahkan ke literatur DSP lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori jendela Subbab C dengan arsitektur MP3 (Bab 11) dan AAC (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal bisa direkonstruksi sempurna hanya dari satu blok MDCT tunggal tanpa blok tetangga.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Jendela Sine, KBD, dan Peralihan Blok</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemilihan bentuk jendela analisis-sintesis serta mekanisme peralihan blok panjang ke pendek saat terjadi transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jendela Sine dan Kaiser-Bessel Derived (KBD) beserta peran blok transisi.</p>
  <h4>Poin bahasan</h4><p>Syarat Princen-Bradley w[n]^2 + w[n+N]^2 = 1; jendela Sine cocok untuk musik harmonis umum; jendela KBD dipakai luas di AAC untuk penekanan side-lobe yang lebih kuat; empat tipe blok (long, start, short, stop) mencegah lonjakan energi antarbingkai (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat Princen-Bradley: w[n]^2 + w[n + N]^2 = 1 untuk 0 ≤ n ≤ N - 1; simetri w[n] = w[2N - 1 - n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi transien energi dalam bingkai mendatang. 2. Gunakan blok panjang untuk nada stabil demi efisiensi bit. 3. Saat transien terdeteksi, alihkan ke jendela start, rangkaian blok pendek, lalu jendela stop. 4. Pastikan kedua sisi tumpang-tindih tetap memenuhi syarat kuadrat bernilai satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman kastanyet atau snare drum tajam, jendela panjang 2.048 sampel akan menyebarkan energi derau kuantisasi sebelum pukulan terjadi. Dengan beralih ke delapan blok pendek 256 sampel, derau terbatas hanya sekitar 2,7 ms di sekitar transien (fs = 48 kHz). Latihan: gambarkan urutan tipe blok saat sinyal masuk dari nada organ panjang ke pukulan drum.</p>
  <h4>Batas Cakupan</h4><p>Desain filter bank polifase hibrida khusus MP3 dibahas terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mencegah artefak pre-echo yang diuraikan mendalam pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengubah panjang blok secara mendadak tanpa jendela start dan stop sehingga muncul bunyi klik di batas bingkai.</p>
  </details>
  <details>
  <summary><h3>D. Artefak Pre-Echo dan Pengendalian Transien</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab akustik artefak pre-echo pada kompresi lossy dan strategi teknis untuk meredamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pre-echo pada sampel uji perkusi serta memilih strategi alokasi bit yang tepat.</p>
  <h4>Poin bahasan</h4><p>Penyebaran derau kuantisasi merata sepanjang satu blok MDCT sebelum bunyi keras muncul; kegagalan temporal masking mundur ketika blok lebih panjang dari 5 ms; mitigasi melalui block switching, temporal noise shaping (TNS), dan bit reservoir (Pohlmann, 2011; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi risiko pre-echo kira-kira sebanding dengan Delta_t_blok = N / fs; pada masking mundur praktis, batas aman transien sekitar 2–5 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan sampel audio dengan transien tajam seperti kastanyet atau hi-hat. 2. Kompres dengan laju bit rendah menggunakan blok panjang saja versus block switching aktif. 3. Bandingkan gelombang suara tepat sebelum transien pada kedua hasil. 4. Catat penurunan energi derau sebelum puncak serangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah blok 2.048 sampel pada 44,1 kHz berdurasi 46,4 ms; jika puncak drum jatuh pada sampel ke-1.800, derau kuantisasi muncul lebih dari 40 ms sebelum bunyi drum terdengar. Dengan block switching dan bit reservoir, energi pra-serangan turun di bawah ambang pendengaran. Latihan: hitung batas jumlah sampel maksimum pada 48 kHz agar durasi blok tidak melebihi 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi persepsi formal artefak transien dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi penggunaan TNS di AAC (Bab 12) dan mode hibrida di Opus (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan laju sampling ke 96 kHz otomatis menghilangkan artefak pre-echo tanpa memendekkan jendela analisis.</p>
  </details>
  <details>
  <summary><h3>E. Kuantisasi Koefisien Spektral dan Pengkodean Entropi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana koefisien MDCT yang telah dihitung dikuantisasi menurut ambang masking lalu dikemas secara lossless dengan pengkodean entropi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan alur scale factor band, kuantisasi tak-seragam, dan kode Huffman atau range coding.</p>
  <h4>Poin bahasan</h4><p>Scale factor band yang mengikuti skala Bark/ERB; kuantisasi pangkat (power-law quantizer) agar rasio sinyal-terhadap-derau seragam; loop laju-distorsi (inner dan outer loop); pengkodean Huffman (MP3/AAC) dibandingkan range coding aritmetika (Opus) (IETF RFC 6716, 2012; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>x_q = round((|X| / step)^(3/4)); rekonstruksi mendekati |X_hat| = x_q^(4/3) * step.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan koefisien MDCT ke dalam scale factor band sesuai kurva pendengaran. 2. Terapkan kuantisasi non-linear berdasarkan batas masker dari model psikoakustika. 3. Kompres nilai terkuantisasi dengan Huffman atau range encoder. 4. Bila jumlah bit melampaui anggaran bingkai, naikkan step kuantisasi pada pita yang paling kurang sensitif dan ulangi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bitrate 128 kbps, deretan koefisien berfrekuensi tinggi yang bernilai nol dapat dikodekan sebagai run-length dengan hanya beberapa bit. Penggunaan range coding di Opus mampu menghemat beberapa persen kapasitas dibandingkan Huffman statis karena mengodekan probabilitas pecahan. Latihan: jelaskan mengapa kuantisasi pangkat 3/4 menjaga kualitas nada pelan lebih baik daripada kuantisasi linear.</p>
  <h4>Batas Cakupan</h4><p>Rincian format bitstream tingkat bit setiap codec dijabarkan di Bab 11 hingga Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi transformasi spektral Bab 10 sebelum masuk ke arsitektur MP3 di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran file akhir semata-mata dengan jumlah koefisien nol tanpa memperhitungkan efisiensi tabel entropi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Codec Audio MP3 (MPEG-1/2 Layer III)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur klasik MP3 yang menjadi tonggak distribusi musik digital global. Pembahasan mencakup struktur filter bank hibrida, alokasi bitrate CBR/VBR, bit reservoir, dan metadata ID3 beserta batas teknisnya dibandingkan codec modern.</p>
  <details>
  <summary><h3>A. Arsitektur Filter Bank Hibrida MP3</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana MP3 menggabungkan subband polifase 32-pita dengan MDCT untuk mendapatkan resolusi frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak alur pemrosesan 1.152 sampel per bingkai MPEG-1 Layer III.</p>
  <h4>Poin bahasan</h4><p>Filter bank polifase 32 subband diikuti MDCT 18-titik (long) atau 6-titik (short) menghasilkan 576 garis frekuensi; satu bingkai berisi dua granule masing-masing 576 sampel (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Total sampel per bingkai = 2 granule * 576 = 1.152 sampel; pada fs = 44.100 Hz durasi bingkai = 26,12 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi sinyal waktu ke dalam 32 subband menggunakan filter bank polifase. 2. Terapkan MDCT pada tiap subband untuk memperhalus resolusi menjadi 576 titik spektrum. 3. Jalankan model psikoakustika secara paralel. 4. Kuantisasi koefisien dan susun ke dalam dua granule dengan pengkodean Huffman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju sampling 44.100 Hz, lebar satu subband polifase adalah 689 Hz, lalu MDCT 18-titik memecahnya lagi hingga sekitar 38,3 Hz. Kelemahan klasik MP3 adalah keterbatasan resolusi pada pita di atas 16 kHz karena scale factor band ke-21 tidak memiliki scale factor tersendiri. Latihan: hitung durasi satu bingkai MP3 pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lapisan MPEG Layer I atau Layer II yang jarang dipakai untuk distribusi konsumen.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep MDCT Bab 10 ke implementasi codec historis paling luas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh 576 garis frekuensi MP3 memiliki presisi scale factor yang sama hingga 20 kHz.</p>
  </details>
  <details>
  <summary><h3>B. Mode Bitrate CBR, ABR, dan VBR</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga strategi pengalokasian bit pada encoder MP3 seperti LAME beserta konsekuensi terhadap ukuran berkas dan kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mode bitrate MP3 yang paling sesuai untuk arsip ringan, podcast, atau kompatibilitas perangkat lawas.</p>
  <h4>Poin bahasan</h4><p>Constant Bitrate (CBR) mempertahankan ukuran bingkai tetap; Variable Bitrate (VBR) menyesuaikan bit dengan kompleksitas sinyal (misalnya profil LAME V0 hingga V4); Average Bitrate (ABR) mengejar rata-rata target dengan sedikit fleksibilitas (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran berkas CBR (byte) ≈ (bitrate_kbps * 1.000 / 8) * durasi_detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah target pemutar mendukung seeking VBR dengan header Xing/Info. 2. Untuk distribusi podcast suara manusia, uji CBR mono 64–96 kbps. 3. Untuk musik umum, gunakan VBR kualitas tinggi agar bagian sunyi hemat ruang dan klimaks bebas artefak. 4. Verifikasi bitrate rata-rata dan durasi akhir pada beberapa pemutar.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lagu berdurasi 4 menit (240 detik) pada CBR 320 kbps membutuhkan sekitar 9,6 MB tanpa metadata gambar sampul. Dengan LAME V2 (rata-rata sekitar 190 kbps), ukuran turun ke sekitar 5,7 MB dengan kualitas persepsi mendekati transparan bagi mayoritas pendengar. Latihan: hitung ukuran berkas CBR 128 kbps untuk rekaman ceramah 60 menit.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi detail encoder AAC dan Opus dibahas pada Bab 12 dan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan mekanisme bit reservoir pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih CBR 320 kbps secara otomatis untuk berkas suara monofonik sederhana padahal 64–96 kbps sudah sangat memadai.</p>
  </details>
  <details>
  <summary><h3>C. Bit Reservoir dan Struktur Bingkai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana MP3 meminjam ruang bit kosong antarbingkai untuk menangani bagian audio yang mendadak rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami fungsi main_data_begin dan batas penundaan buffering pada bingkai MP3.</p>
  <h4>Poin bahasan</h4><p>Header bingkai 4 byte dengan sync word; informasi samping (side information); penunjuk main_data_begin hingga 511 byte ke bingkai sebelumnya; stabilisasi kualitas pada transien tanpa mengubah ukuran bingkai CBR (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangkauan maksimum penunjuk main_data_begin = 2^9 - 1 = 511 byte (4.088 bit).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan sisa bit dari bingkai audio yang hening atau harmonis sederhana. 2. Pada bingkai berikutnya yang berisi serangan drum kuat, arahkan main_data_begin mundur untuk membaca ruang cadangan. 3. Pastikan pemutar memiliki buffer cukup sebelum memulai dekode. 4. Perhatikan bahwa pemotongan MP3 kasar tanpa perbaikan pointer dapat merusak suara awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika rekaman solo piano beralih mendadak ke hentakan orkestra, bingkai CBR 128 kbps dapat mengambil pinjaman 400 byte dari beberapa bingkai piano sebelumnya. Akibatnya, distorsi pre-echo dapat ditekan jauh di bawah versi tanpa reservoir. Latihan: sebutkan risiko yang terjadi jika penggabungan dua berkas MP3 dilakukan secara biner tanpa alat khusus.</p>
  <h4>Batas Cakupan</h4><p>Manipulasi bitstream MP3 tingkat lanjut seperti MP3Gain dibahas secara ringkas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman struktur bingkai setelah mode bitrate di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memotong berkas MP3 menggunakan pemotong byte mentah sehingga penunjuk bit reservoir mengarah ke data sampah.</p>
  </details>
  <details>
  <summary><h3>D. Joint Stereo: Mid-Side dan Intensity Stereo</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik pemanfaatan korelasi antarkanal kiri dan kanan untuk menghemat bit tanpa merusak panggung stereo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan Mid-Side (MS) stereo lossless dibandingkan Intensity Stereo yang bersifat lossy.</p>
  <h4>Poin bahasan</h4><p>Perubahan kanal L/R menjadi Mid (L+R)/2 dan Side (L-R)/2; MS stereo sangat efisien saat sumber suara terpusat; Intensity Stereo menggabungkan energi frekuensi tinggi menjadi satu kanal mono plus parameter pan sehingga kehilangan informasi fase (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>M = (L + R) / akar(2); S = (L - R) / akar(2); rekonstruksi L = (M + S) / akar(2), R = (M - S) / akar(2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur korelasi fasa antara kanal kiri dan kanan pada tiap bingkai. 2. Bila korelasi tinggi, aktifkan MS stereo agar kanal Side mendekati nol. 3. Hindari Intensity Stereo pada bitrate menengah-tinggi agar citra stereo simbal dan reverb tidak menyempit. 4. Lakukan uji dengar headphone pada instrumen lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman siniar dua pembicara yang berada di tengah stereo, sinyal Side hampir seluruhnya berisi desis ruang pelan. Mengaktifkan MS stereo membuat hampir seluruh anggaran bit terfokus pada kanal Mid yang memuat vokal utama. Latihan: hitung nilai M dan S jika L = 0,8 dan R = 0,8.</p>
  <h4>Batas Cakupan</h4><p>Pengkodean spasial multikanal 5.1/7.1 atau Dolby Atmos berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan arsitektur stereofonik AAC (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memaksa mode Simple Stereo (tanpa Joint Stereo) pada bitrate rendah 128 kbps sehingga kualitas masing-masing kanal memburuk.</p>
  </details>
  <details>
  <summary><h3>E. Metadata ID3v1, ID3v2, dan Gapless Playback</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penandaan informasi lagu pada berkas MP3 serta penyebab celah hening di awal/akhir lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi metadata ID3v2.3/v2.4 serta mengenali encoder delay dan padding untuk pemutaran tanpa celah.</p>
  <h4>Poin bahasan</h4><p>ID3v1 tetap 128 byte di akhir berkas; ID3v2 berbasis frame fleksibel di awal berkas (mendukung UTF-8 dan gambar sampul); encoder delay dan zero-padding dari filter bank serta tag LAME/Xing (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Encoder delay khas LAME ≈ 576 sampel + filter bank ≈ 528–1.105 sampel (sekitar 12–25 ms pada 44,1 kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan ID3v2.3 untuk kompatibilitas perangkat mobil lawas atau ID3v2.4 untuk dukungan UTF-8 penuh. 2. Simpan informasi jumlah sampel delay dan padding pada header LAME/Xing. 3. Uji album live atau mix kontinu pada pemutar yang membaca tag gapless. 4. Pastikan ukuran gambar sampul tidak membengkakkan ukuran berkas audio pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Album konser live yang dipecah menjadi 12 berkas MP3 tanpa tag gapless akan menghasilkan bunyi terputus sekitar 30 ms di setiap pergantian lagu. Dengan membaca nilai delay dan padding di header LAME, pemutar membuang sampel kosong tersebut sehingga transisi mulus. Latihan: sebutkan perbedaan letak fisik tag ID3v1 dan ID3v2 dalam berkas MP3.</p>
  <h4>Batas Cakupan</h4><p>Standar metadata arsip penyiaran BWF WAV telah diuraikan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan MP3 dan mempersiapkan peralihan ke penerusnya yaitu AAC di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyematkan gambar sampul beresolusi 4.000 x 4.000 piksel (5 MB) ke dalam berkas audio ucapan berukuran 3 MB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Codec Audio AAC dan Ekstensinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Advanced Audio Coding (AAC) sebagai penerus resmi MPEG yang mendominasi streaming modern, ekosistem Apple, YouTube, dan penyiaran digital. Fokus meliputi profil AAC-LC, HE-AAC/SBR, container MP4/M4A, dan TNS.</p>
  <details>
  <summary><h3>A. Evolusi AAC-LC dibanding MP3</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan perbaikan arsitektur inti yang membuat AAC-LC terdengar lebih transparan daripada MP3 pada bitrate yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan fitur filter bank murni MDCT, skala faktor 49 pita, dan rentang sampling pada AAC-LC.</p>
  <h4>Poin bahasan</h4><p>Penghilangan filter bank polifase hibrida diganti MDCT murni 1.024/128 titik; dukungan laju sampling 8 kHz hingga 96 kHz; hingga 48 kanal; scale factor hingga 20 kHz tanpa celah sfb21 (Pohlmann, 2011; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi bingkai AAC-LC = 1.024 / fs detik (21,33 ms pada 48 kHz; 23,22 ms pada 44,1 kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan MDCT 1.024 titik untuk sinyal tunak atau 8 blok 128 titik untuk transien. 2. Terapkan jendela Sine atau KBD sesuai kebutuhan penekanan side-lobe. 3. Kuantisasi 49 scale factor band secara menyeluruh hingga frekuensi atas. 4. Susun dalam bingkai ADTS atau kontainer MP4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bitrate 128 kbps stereo, uji dengar buta umumnya menempatkan AAC-LC jauh lebih dekat ke sinyal asli dibandingkan MP3 CBR 128 kbps karena efisiensi jendela murni dan penanganan pita tinggi yang utuh. Latihan: hitung durasi satu blok pendek AAC-LC (128 sampel) pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan paten dan lisensi komersial spesifik per negara tidak menjadi cakupan buku teknis ini.</p>
  <h4>Keterkaitan</h4><p>Meneruskan prinsip MDCT dari Bab 10 sebagai perbaikan langsung atas MP3 di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap berkas .m4a selalu berisi AAC-LC padahal bisa juga berisi codec lossless ALAC (Bab 8).</p>
  </details>
  <details>
  <summary><h3>B. Temporal Noise Shaping (TNS) dan Prediction</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik pembentukan derau kuantisasi dalam domain waktu melalui prediksi linear pada koefisien frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami peran TNS dalam menjaga kejernihan konsonan vokal dan serangan perkusi di AAC.</p>
  <h4>Poin bahasan</h4><p>TNS menerapkan prediksi linear (LPC) sepanjang sumbu frekuensi MDCT untuk memusatkan derau kuantisasi di bawah selubung waktu sinyal asli; efek ganda terhadap pengendalian pre-echo (Pohlmann, 2011; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Prediksi pada spektrum X[k] = sum_(i=1)^(p) a_i * X[k-i] + e[k]; efeknya membentuk selubung waktu residual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah sinyal dalam bingkai memiliki variasi amplitudo tajam di domain waktu. 2. Hitung koefisien filter prediksi linear berorde rendah pada koefisien MDCT. 3. Kuantisasi sinyal residual yang selubung waktunya lebih rata. 4. Pada dekoder, terapkan filter invers untuk mengembalikan derau tepat di belakang serangan suara.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengodekan suara tepuk tangan atau huruf letup seperti 'p' dan 't' pada 96 kbps, TNS menggeser derau agar menempel pada puncak energi alih-alih menyebar ke ruang hening sebelum suara. Hasilnya terdengar jauh lebih tajam dan kering. Latihan: bedakan peran block switching (Bab 10) dengan TNS.</p>
  <h4>Batas Cakupan</h4><p>Implementasi filter LPC untuk sintesis ucapan tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pre-echo Bab 10 dengan mekanisme khusus codec AAC.</p>
  <h4>Kesalahan umum</h4><p>Mengira TNS hanya berguna untuk file vokal monofonik dan tidak berefek pada musik instrumen perkusif.</p>
  </details>
  <details>
  <summary><h3>C. HE-AAC v1 (SBR) dan HE-AAC v2 (Parametric Stereo)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik ekstensi lebar pita untuk bitrate sangat rendah pada siaran radio digital dan streaming seluler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan titik bitrate ideal kapan HE-AAC lebih unggul daripada AAC-LC.</p>
  <h4>Poin bahasan</h4><p>Spectral Band Replication (SBR) merekonstruksi frekuensi tinggi dari salinan harmonis pita rendah plus metadata selubung energi; Parametric Stereo (PS) menyandikan isyarat stereo (ILD, IC, IPD) di atas satu kanal mono (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran bingkai HE-AAC umumnya 2.048 sampel domain waktu (dua kali panjang bingkai AAC-LC inti).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah anggaran bitrate berada di rentang sangat rendah (24–64 kbps stereo). 2. Gunakan HE-AAC v2 untuk 24–48 kbps stereo dan HE-AAC v1 untuk 48–64 kbps stereo. 3. Beralihlah ke AAC-LC begitu bitrate mencapai ≥ 96–128 kbps agar frekuensi tinggi asli tidak diganti replikasi sintetis. 4. Uji kecocokan dekoder pada klien target.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun radio streaming seluler yang berjalan pada 32 kbps stereo menggunakan HE-AAC v2 tetap mampu menghasilkan bunyi vokal jernih dengan efek stereo terasa, sementara AAC-LC di 32 kbps akan terdengar sangat teredam di atas 6 kHz. Latihan: sebutkan kerugian utama jika HE-AAC tetap dipaksakan pada bitrate 192 kbps.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur alternatif untuk bitrate rendah berbasis SILK/CELT dibahas lengkap pada Bab 13 (Opus).</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung dengan adaptasi laju bit streaming di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih HE-AAC pada bitrate tinggi 160–256 kbps sehingga sinyal frekuensi atas asli justru tergantikan oleh tebakan SBR.</p>
  </details>
  <details>
  <summary><h3>D. Kontainer MP4/M4A, ADTS, dan Latensi</h3></summary>
  <p><strong>Catatan:</strong> Membahas perbedaan pembungkusan bitstream AAC dalam berkas terstruktur MP4/M4A versus aliran mentah ADTS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih format pembungkus yang tepat untuk pengunduhan berkas, siaran langsung, atau streaming HTTP.</p>
  <h4>Poin bahasan</h4><p>ADTS (Audio Data Transport Stream) meletakkan header sinkronisasi di setiap bingkai untuk siaran radio/TS; MP4/M4A (ISO BMFF) menyimpan tabel indeks seek (moov/mdat) dan metadata iTunes/atom; penanganan priming sample (iTunSMPB) (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Priming sample khas encoder AAC-LC berkisar 1.024 hingga 2.112 sampel tergantung implementasi (misalnya Apple AAC atau FDK-AAC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ADTS bila sinyal dikirim sebagai aliran byte berkelanjutan tanpa pencarian posisi acak. 2. Gunakan MP4/M4A untuk penyimpanan berkas lokal dan pemutaran adaptif (fragmented MP4 / fMP4). 3. Cantumkan metadata priming sample agar transisi antarlagu bebas celah. 4. Tempatkan atom moov di awal berkas (faststart) untuk pemutaran web progresif.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengunggah podcast AAC berdurasi satu jam ke situs web, mengaktifkan opsi faststart memindahkan atom moov ke awal berkas sehingga peramban dapat langsung memutar detik pertama tanpa mengunduh seluruh file. Latihan: sebutkan satu kelebihan fMP4 dibandingkan MP4 biasa pada siaran langsung HLS/DASH.</p>
  <h4>Batas Cakupan</h4><p>Protokol pengiriman segmen HLS dan DASH dibahas rinci pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengantar pemahaman kontainer video-audio modern sebelum membahas Opus di Ogg/WebM (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menyebarkan berkas AAC mentah (.aac ADTS) dengan harapan pemutar dapat menampilkan sampul album dan melakukan seek akurat.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Implementasi Encoder AAC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kualitas hasil AAC bisa berbeda drastis tergantung perangkat lunak encoder yang digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pilihan encoder AAC (Apple Core Audio, Fraunhofer FDK-AAC, dan FFmpeg native) secara objektif.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi AAC hanya membakukan dekoder, bukan algoritma psikoakustika encoder; variasi implementasi pada penentuan masking, block switching, dan efisiensi alokasi bit (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Tolok ukur evaluasi praktis: kualitas persepsi per kilobit/detik pada uji dengar buta ABX (Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih encoder dengan model psikoakustika matang sesuai lisensi dan platform operasi (misalnya Core Audio di macOS atau FDK-AAC pada lingkungan yang mendukung). 2. Lakukan uji dengar perbandingan pada bitrate identik (misalnya 96 kbps dan 128 kbps). 3. Hindari pengaturan VBR tak terkalibrasi tanpa pengecekan bitrate aktual. 4. Simpan profil perintah CLI teruji untuk produksi massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bitrate 96 kbps, sinyal biola solo yang dikodekan encoder AAC generasi awal dapat menampilkan artefak swirling halus, sedangkan encoder FDK-AAC atau Apple AAC mutakhir menjaga kehalusan harmonik dengan lebih stabil. Latihan: jelaskan mengapa dua berkas AAC dengan bitrate dan laju sampling sama tetap bisa terdengar berbeda.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji statistik ABX dibahas khusus pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke codec terbuka modern Opus di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh encoder AAC di berbagai perangkat lunak memberikan mutu suara yang identik hanya karena namanya sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Codec Audio Modern Opus (RFC 6716)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas standar terbuka IETF RFC 6716 yaitu Opus yang menggabungkan fleksibilitas suara manusia (SILK) dan musik penuh (CELT). Pembahasan mencakup mode hibrida, latensi ultra-rendah, packet loss concealment, dan implementasi API 1.5.</p>
  <details>
  <summary><h3>A. Arsitektur Hibrida SILK dan CELT</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana Opus memadukan dua mesin pengkodean berbeda untuk unggul pada seluruh rentang konten ucapan hingga musik simfoni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pembagian peran SILK, CELT, dan mode Hibrida berdasarkan laju sampling serta bitrate.</p>
  <h4>Poin bahasan</h4><p>SILK berbasis prediksi linear (LPC) untuk sinyal suara hingga 8 kHz (narrowband/mediumband/wideband); CELT berbasis MDCT berlatensi rendah untuk musik hingga 20 kHz (fullband); mode Hibrida memadukan SILK di bawah 8 kHz dan CELT di atas 8 kHz (IETF RFC 6716, 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang bitrate Opus: 6 kbps hingga 510 kbps; laju sampling internal: 8, 12, 16, 24, atau 48 kHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Analisis isi sinyal masukan dan anggaran bitrate yang tersedia. 2. Pada aplikasi panggilan suara 12–24 kbps, aktifkan optimasi SILK/VOIP. 3. Pada musik streaming 64–160 kbps, gunakan mode AUDIO (CELT penuh atau Hibrida otomatis). 4. Biarkan encoder menyesuaikan lebar pita secara mulus antarbingkai tanpa memutus aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rapat daring yang sesekali memutar video musik dapat memakai Opus mode auto; ketika seseorang berbicara pada 24 kbps, SILK menjaga kejelasan vokal, lalu saat musik masuk, encoder berpindah otomatis ke Hibrida/CELT. Latihan: sebutkan perbedaan prinsip dasar antara SILK (domain waktu/LPC) dan CELT (domain frekuensi/MDCT).</p>
  <h4>Batas Cakupan</h4><p>Detail matematika kode aljabar PVQ (Pyramid Vector Quantization) dipelajari dari teks lengkap RFC 6716.</p>
  <h4>Keterkaitan</h4><p>Melampaui keterbatasan MP3 (Bab 11) dan AAC (Bab 12) dalam satu codec bebas royalti.</p>
  <h4>Kesalahan umum</h4><p>Memaksa mode VOIP pada musik orkestra sehingga kualitas pita atas dan ruang stereo tidak optimal.</p>
  </details>
  <details>
  <summary><h3>B. Latensi Ultra-Rendah dan Ukuran Bingkai</h3></summary>
  <p><strong>Catatan:</strong> Membahas konfigurasi durasi bingkai Opus dari 2,5 ms hingga 60 ms untuk kebutuhan komunikasi real-time dan penyiaran interaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total latensi algoritma Opus dari ukuran bingkai dan look-ahead encoder.</p>
  <h4>Poin bahasan</h4><p>Pilihan durasi bingkai: 2,5; 5; 10; 20; 40; atau 60 ms; total latensi algoritmik bawaan sekitar 26,5 ms pada bingkai 20 ms dan dapat ditekan hingga 5 ms pada mode restricted lowdelay (IETF RFC 6716, 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi algoritmik = durasi_bingkai + look_ahead (sekitar 6,5 ms mode standar; 2,5 ms mode lowdelay).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk komunikasi VoIP interaktif (WebRTC), gunakan bingkai 20 ms sebagai keseimbangan latensi dan efisiensi header jaringan. 2. Untuk pemantauan panggung atau kolaborasi musik jarak jauh, turunkan ke 2,5–5 ms dengan mode lowdelay. 3. Untuk streaming arsip non-interaktif, gunakan 20–60 ms guna menghemat overhead paket.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sesi panggilan suara jarak jauh dengan bingkai 20 ms dan look-ahead 6,5 ms, tambahan tunda codec murni hanya 26,5 ms—jauh lebih responsif dibanding HE-AAC yang sering melampaui 100 ms. Latihan: hitung total overhead paket per detik jika bingkai 2,5 ms dibandingkan bingkai 20 ms pada jaringan RTP.</p>
  <h4>Batas Cakupan</h4><p>Protokol transport WebRTC, ICE, dan jitter buffer jaringan di luar fokus codec audio digital buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung optimasi audio game real-time yang dirinci kembali pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai bingkai 2,5 ms untuk streaming podcast satu arah sehingga sebagian besar bandwidth habis untuk header IP/UDP.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan Paket Hilang (PLC dan FEC)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme bawaan Opus untuk menjaga kelancaran audio ketika paket jaringan terlambat atau hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaktifkan in-band Forward Error Correction (FEC) dan menjelaskan cara kerja Packet Loss Concealment (PLC).</p>
  <h4>Poin bahasan</h4><p>In-band FEC menyisipkan salinan energi rendah bingkai sebelumnya di dalam paket saat ini (LBRR); PLC mengekstrapolasi sinyal ucapan/musik secara halus saat paket hilang tanpa jeda sunyi kasar; DTX menghemat data saat diam (IETF RFC 6716, 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead FEC tipikal berkisar beberapa kilobit per detik saat diaktifkan bersama estimasi packet loss jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau persentase paket hilang pada jalur jaringan secara berkala. 2. Bila packet loss melampaui 1–5%, aktifkan in-band FEC pada encoder dan beri tahu nilai estimasi loss. 3. Pada dekoder, panggil fungsi decode dengan buffer NULL ketika paket hilang agar PLC aktif. 4. Kombinasikan dengan DTX bila ingin memangkas trafik saat hening panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan seluler dengan kehilangan paket acak 10%, aliran Opus yang mengaktifkan FEC dan PLC tetap dapat dipahami jelas tanpa potongan suku kata yang mengganggu dibandingkan codec tanpa pemulihan. Latihan: jelaskan mengapa mengaktifkan FEC meningkatkan latensi satu bingkai pada sisi penerima.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan ulang paket TCP pada streaming HTTP HLS/DASH (Bab 14) berbeda sifat dari RTP UDP.</p>
  <h4>Keterkaitan</h4><p>Berperan penting dalam perancangan layanan komunikasi interaktif dan suara permainan multipemain (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengisi paket hilang dengan sampel bernilai nol (silence) yang justru memicu suara klik keras pada batas bingkai.</p>
  </details>
  <details>
  <summary><h3>D. Pembungkusan Ogg Opus, WebM, dan Pre-Skip</h3></summary>
  <p><strong>Catatan:</strong> Membahas tata letak kontainer standar untuk berkas Opus beserta mekanisme pemotongan sampel tunda encoder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali peran header OpusHead, OpusTags, serta nilai pre-skip pada pemutaran tanpa celah.</p>
  <h4>Poin bahasan</h4><p>Kontainer Ogg (.opus) dan WebM/Matroska (.webm); nilai pre-skip standar 312 sampel pada 48 kHz (6,5 ms); normalisasi gain lewat R128_TRACK_GAIN yang merujuk skala LUFS (IETF RFC 6716, 2012; Opus API 1.5, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi gain header Opus: dB = nilai_Q7_8 / 256; pre-skip standar = 312 sampel pada fs = 48.000 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bungkus aliran Opus dalam kontainer Ogg untuk distribusi berkas audio mandiri atau WebM untuk video web. 2. Pastikan nilai pre-skip ditulis akurat pada header OpusHead. 3. Jika menerapkan normalisasi loudness, isi tag R128_TRACK_GAIN atau output gain header secara tepat. 4. Uji pemutaran mulus pada peramban dan pemutar portabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dengan MP3 yang membutuhkan tag tambahan vendor untuk gapless playback, setiap berkas Ogg Opus wajib mencantumkan field pre-skip pada header utamanya sehingga seluruh pemutar patuh standar otomatis memangkas 6,5 ms tunda awal. Latihan: hitung besar nilai Q7.8 untuk penyesuaian gain sebesar -3,0 dB.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi lengkap kontainer video Matroska/WebM tidak dibahas di luar trek audio.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman normalisasi loudness modern pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan berkas Opus hasil konversi dari sumber 44,1 kHz lalu mengira berkas tersebut tetap memiliki laju sampling internal 44,1 kHz (padahal Opus selalu memakai jam 48 kHz).</p>
  </details>
  <details>
  <summary><h3>E. Inovasi Opus API 1.5 dan Pembelajaran Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pembaruan mutakhir Opus 1.5 yang meningkatkan ketahanan bitrate rendah dan pemulihan paket berbasis jaringan saraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami perbedaan mode DRED, NoLACE, dan peningkatan kualitas bitrate rendah pada libopus 1.5.</p>
  <h4>Poin bahasan</h4><p>Deep Redundancy (DRED) menyediakan redundansi terkompresi untuk kehilangan paket beruntun hingga ratusan milidetik; peningkatan PLC berbasis pembelajaran mesin ringan; dukungan penuh lintas platform (IETF RFC 6716, 2012; Opus API 1.5, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Target utama DRED: melindungi transisi ucapan pada rentang paket hilang panjang (burst loss) dengan ukuran data ekstra kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbarui pustaka libopus ke seri 1.5 bila memerlukan ketahanan jaringan seluler yang ekstrem. 2. Uji perbandingan kualitas ucapan pada simulasi burst loss 3–5 paket berturut-turut dengan dan tanpa DRED. 3. Ukur beban CPU tambahan di perangkat seluler sebelum peluncuran produksi. 4. Pastikan kompatibilitas mundur terhadap dekoder Opus lawas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika seorang pengguna melintasi terowongan dan kehilangan koneksi selama setengah detik, DRED pada Opus 1.5 membantu menyambung suku kata yang hilang dengan artikulasi alami daripada terhenti total. Latihan: jelaskan mengapa ekstensi DRED tetap dapat diabaikan secara aman oleh dekoder Opus versi lama.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur pelatihan jaringan saraf tiruan mendalam untuk codec audio berada di luar cakupan buku fondasi ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan trio codec utama (MP3, AAC, Opus) menuju distribusi streaming adaptif Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan seluruh fitur ekstensi eksperimental pada perangkat tertanam berdaya rendah tanpa melakukan profiling CPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Streaming Audio Adaptif dan Pengiriman Web</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengantarkan berkas audio digital ke ribuan perangkat dengan kecepatan jaringan yang berubah-ubah menggunakan protokol HLS dan MPEG-DASH.</p>
  <details>
  <summary><h3>A. Prinsip Adaptive Bitrate (ABR) Audio</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme perpindahan tingkat bitrate otomatis berdasarkan kondisi bandwidth dan isi buffer pemutar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tangga bitrate (bitrate ladder) audio yang efisien untuk pendengar seluler hingga Wi-Fi.</p>
  <h4>Poin bahasan</h4><p>Segmentasi berkas audio berdurasi pendek (2–10 detik); pemantauan kapasitas jaringan (throughput) dan tingkat penuh buffer; perpindahan mulus antartingkat tanpa memutus pemutaran (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran segmen (KB) ≈ (bitrate_kbps * durasi_segmen_detik) / 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tangga bitrate yang mencakup kondisi hemat data hingga kualitas tinggi (misalnya 48 kbps HE-AAC, 96 kbps AAC-LC, 192 kbps AAC-LC, atau setara Opus). 2. Potong seluruh versi pada batas waktu identik agar perpindahan bebas bunyi klik. 3. Sesuaikan ambang buffer awal agar pemutaran cepat dimulai. 4. Uji transisi naik-turun di simulasi jaringan lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pendengar podcast berjalan dari jaringan Wi-Fi kantor ke sinyal seluler lemah di lift, pemutar ABR beralih mulus dari segmen 128 kbps ke 48 kbps pada akhir detik ke-4 tanpa menghentikan suara narator. Latihan: susun tangga 3 tingkat bitrate Opus untuk layanan buku audio daring.</p>
  <h4>Batas Cakupan</h4><p>Manajemen CDN global dan algoritma TCP congestion control berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan codec AAC (Bab 12) dan Opus (Bab 13) pada skenario distribusi nyata.</p>
  <h4>Kesalahan umum</h4><p>Memotong segmen berbeda durasi pada tiap tingkat bitrate sehingga terjadi lompatan atau pengulangan detik audio saat beralih.</p>
  </details>
  <details>
  <summary><h3>B. Protokol HLS (HTTP Live Streaming)</h3></summary>
  <p><strong>Catatan:</strong> Membahas struktur playlist M3U8, segmen fMP4/TS, dan ketentuan kompatibilitas audio HLS di ekosistem Apple dan peramban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menyusun manifest M3U8 multitingkat sederhana untuk distribusi audio.</p>
  <h4>Poin bahasan</h4><p>Master playlist (.m3u8) dan media playlist; dukungan segmen MPEG-TS klasik serta fragmented MP4 (fMP4); penandaan BANDWIDTH, CODECS, dan EXTINF (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Atribut kunci manifest: #EXT-X-VERSION, #EXT-X-TARGETDURATION, #EXTINF, #EXT-X-STREAM-INF.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi audio sumber ke setiap tingkat bitrate dalam format fMP4 atau TS dengan keselarasan stempel waktu. 2. Buat media playlist terpisah untuk tiap bitrate yang mendaftar seluruh segmen. 3. Buat master playlist yang merujuk seluruh media playlist lengkap dengan string CODECS (misalnya mp4a.40.2 untuk AAC-LC). 4. Uji validasi manifest sebelum publikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layanan musik Apple/iOS, penulisan string CODECS yang akurat seperti mp4a.40.5 untuk HE-AAC memastikan pemutar hanya memilih varian yang didukung perangkat keras sehingga hemat baterai. Latihan: hitung jumlah segmen dalam media playlist untuk rekaman 30 menit dengan panjang segmen 6 detik.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi keamanan DRM FairPlay secara komersial tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan perbandingan langsung terhadap standar terbuka MPEG-DASH (Subbab C).</p>
  <h4>Kesalahan umum</h4><p>Membuat nilai EXT-X-TARGETDURATION lebih kecil daripada durasi segmen terpanjang aktual sehingga manifest ditolak pemutar.</p>
  </details>
  <details>
  <summary><h3>C. Protokol MPEG-DASH dan Segmentasi fMP4</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur file MPD berbasis XML pada MPEG-DASH serta keuntungan berbagi segmen fMP4 dengan HLS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hirarki Period, AdaptationSet, dan Representation dalam file manifest MPD.</p>
  <h4>Poin bahasan</h4><p>Media Presentation Description (MPD); pembagian Period → AdaptationSet (audio) → Representation (bitrate/bahasa); efisiensi Common Media Application Format (CMAF) untuk menghindari duplikasi penyimpanan segmen (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur dasar: Period berisi AdaptationSet (mimeType=audio/mp4) berisi beberapa Representation (bandwidth berbeda).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun satu set segmen fMP4 selaras waktu (misalnya durasi 4 detik). 2. Hasilkan manifest MPD yang merujuk segmen inisialisasi (init.mp4) dan pola penamaan segmen ($Number$). 3. Hasilkan pula playlist M3U8 yang menunjuk ke file fMP4 yang sama (pendekatan CMAF). 4. Uji pemutaran lintas peramban menggunakan Shaka Player atau HLS.js.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menggabungkan segmen fMP4 berstandar CMAF, penyedia layanan siniar hanya perlu menyimpan setengah jumlah ruang penyimpanan di server CDN karena klien Android/Web (DASH) dan iOS (HLS) membaca berkas fisik segmen yang persis sama. Latihan: sebutkan perbedaan utama antara format manifest HLS (teks baris) dan DASH (XML).</p>
  <h4>Batas Cakupan</h4><p>Parameter encoding video H.264/HEVC/AV1 pada AdaptationSet video tidak masuk dalam cakupan buku audio ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pembungkusan fMP4 dari Bab 12 dengan manajemen pengiriman modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan laju sampling berbeda antar Representation (misalnya 44,1 kHz dan 48 kHz) dalam satu AdaptationSet yang memicu artefak reset dekoder.</p>
  </details>
  <details>
  <summary><h3>D. Penyiaran Audio Progresif dan Icecast/Shoutcast</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengiriman radio streaming kontinu berbasis HTTP progresif terhadap streaming tersegmentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan HTTP progresif sederhana (Icecast) lebih praktis daripada HLS/DASH.</p>
  <h4>Poin bahasan</h4><p>Aliran HTTP tanpa batas panjang konten (chunked transfer); metadata inline ICY (StreamTitle); latensi sedang (2–10 detik); keterbatasan dalam perpindahan ABR dinamis (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval metadata ICY khas (icy-metaint): misalnya 16.000 byte audio diikuti blok teks judul lagu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan server streaming seperti Icecast beserta encoder sumber (Liquidsoap/FFmpeg). 2. Atur titik pasang (mount point) terpisah untuk varian bitrate berbeda. 3. Aktifkan pengiriman metadata judul lagu secara berkala. 4. Sediakan pemutar web HTML5 yang menangani pemutusan koneksi sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah radio komunitas lokal dengan ratusan pendengar sering memilih Icecast MP3/Opus 96 kbps karena sederhana dijalankan pada satu server murah tanpa membangun infrastruktur segmentasi HLS/DASH. Latihan: jelaskan mengapa Icecast tidak ideal untuk menyiarkan acara berskala ratusan ribu pendengar secara bersamaan melalui CDN standar.</p>
  <h4>Batas Cakupan</h4><p>Administrasi sistem Linux server penyiaran berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan sebelum pembahasan kualitas layanan dan evaluasi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengirim aliran audio uncompressed WAV melalui HTTP progresif ke pendengar seluler sehingga kuota habis sangat cepat.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Buffer, Pemutaran Tanpa Celah, dan Penghematan Daya</h3></summary>
  <p><strong>Catatan:</strong> Membahas strategi klien dalam menyeimbangkan keandalan pemutaran, latensi mulai, dan konsumsi baterai perangkat portabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan durasi buffer minimum serta dampak pilihan codec pada efisiensi daya dekoder.</p>
  <h4>Poin bahasan</h4><p>Startup delay versus risiko rebuffering; penggunaan dekoder perangkat keras (hardware offload) untuk AAC di ponsel; prefetching segmen berikutnya; kepatuhan loudness konsisten antar iklan dan konten (ITU-R BS.1770-5, 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi buffer aman tipikal untuk audio streaming non-interaktif: 10–30 detik di muka posisi putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang buffer awal kecil (2–4 detik) agar lagu segera berbunyi setelah ditekan. 2. Naikkan buffer sasaran ke 20–30 detik setelah pemutaran berjalan stabil. 3. Aktifkan prefetching untuk trek selanjutnya guna memastikan transisi gapless. 4. Samakan tingkat loudness seluruh aliran agar tidak terjadi lonjakan volume.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pengguna memutar daftar putar musik di perjalanan kereta, prefetching satu segmen awal lagu berikutnya memastikan tidak ada jeda sunyi meski sinyal sempat putus dua detik di pergantian trek. Latihan: jelaskan hubungan antara durasi segmen 2 detik versus 10 detik terhadap latensi awal dan beban permintaan HTTP server.</p>
  <h4>Batas Cakupan</h4><p>Manajemen baterai sistem operasi seluler di tingkat kernel di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke pengukuran mutu persepsi dan evaluasi kompresi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan pembaruan loudness metadata saat menyisipkan iklan audio sehingga volume melonjak drastis mengejutkan pendengar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Evaluasi Kualitas Audio: Subjektif dan Objektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan metodologi ilmiah untuk mengukur kualitas hasil konversi, codec, dan pemrosesan audio digital. Cakupan meliputi uji dengar buta ABX, MUSHRA, metrik SNR/THD+N, dan pembacaan spektrogram diagnostik.</p>
  <details>
  <summary><h3>A. Uji Dengar Buta ABX dan Signifikansi Statistik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan protokol pengujian ganda-buta ABX untuk membuktikan apakah dua berkas audio benar-benar dapat dibedakan oleh telinga manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji ABX minimal 16 percobaan dan menghitung nilai signifikansi binomialnya.</p>
  <h4>Poin bahasan</h4><p>Referensi A (asli), referensi B (terkompresi), dan sampel tak dikenal X; prinsip double-blind guna menghilangkan bias konfirmasi; ambang signifikansi p ≤ 0,05 (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji binomial satu arah pada peluang tebakan p0 = 0,5: P(k ≥ m) = sum_(i=m)^(n) C(n,i) * 0,5^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Samakan loudness antara berkas A dan B hingga selisih di bawah 0,1 dB agar volume tidak menipu persepsi. 2. Gunakan perangkat lunak penguji ABX untuk mengacak identitas X selama minimal 16 percobaan. 3. Lakukan uji tanpa umpan balik hasil sampai seluruh sesi selesai. 4. Hitung jumlah tebakan benar dan nilai p.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 16 percobaan ABX, menebak benar 10 kali hanya menghasilkan p = 0,227 (belum bermakna secara statistik). Dibutuhkan minimal 12 tebakan benar (p = 0,038) atau 13 tebakan benar (p = 0,011) agar perbedaan terbukti secara statistik pada taraf 5%. Latihan: hitung nilai p jika pendengar menebak benar 9 dari 10 percobaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian pendengaran klinis medis atau audiometri.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bukti wajib untuk memverifikasi klaim kualitas format hi-res (Bab 6) dan codec (Bab 11–13).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan perbedaan terdengar jelas hanya dari dua atau tiga kali percobaan tanpa menyamakan level volume terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Metodologi MUSHRA untuk Perbandingan Multi-Codec</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode uji peringkat ganda dengan referensi tersembunyi dan jangkar (anchor) untuk membandingkan banyak codec sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun panel uji MUSHRA berisi referensi, anchor terfilter 3,5 kHz / 7 kHz, dan kandidat codec.</p>
  <h4>Poin bahasan</h4><p>Multiple Stimuli with Hidden Reference and Anchor (skala 0–100: buruk hingga sempurna); keberadaan referensi tersembunyi memvalidasi keandalan pendengar; evaluasi konsistensi antarsubjek (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala penilaian MUSHRA: 0–20 (buruk), 20–40 (kurang), 40–60 (cukup), 60–80 (baik), 80–100 (sangat baik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan satu berkas asli, satu hidden reference, dua anchor (misalnya low-pass 3,5 kHz dan 7 kHz), serta 2–5 kandidat codec. 2. Sajikan semua sampel secara acak dalam satu antarmuka perbandingan cepat. 3. Buang data responden yang gagal memberi skor tinggi pada hidden reference. 4. Hitung rata-rata dan interval kepercayaan 95% tiap codec.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika mengevaluasi Opus 64 kbps, AAC-LC 64 kbps, dan MP3 64 kbps, MUSHRA secara serempak menunjukkan seberapa jauh masing-masing turun dari referensi 100 dibandingkan anchor 7 kHz. Latihan: jelaskan fungsi hidden reference untuk menyaring panelis yang lelah atau kurang teliti.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan standar lengkap ITU-R BS.1534 disajikan ringkas pada tingkat operasional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian pasangan ABX dari Subbab A untuk studi perbandingan skala besar.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan proses penyaringan panelis yang salah menilai hidden reference di bawah 90 poin.</p>
  </details>
  <details>
  <summary><h3>C. Metrik Pengukuran Objektif: SNR, THD+N, dan SINAD</h3></summary>
  <p><strong>Catatan:</strong> Mengulas parameter laboratorium untuk mengukur kinerja elektris dan algoritmik perangkat konversi ADC/DAC serta prosesor audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan SNR, THD, THD+N, dan rentang dinamis dalam spesifikasi teknis perangkat audio.</p>
  <h4>Poin bahasan</h4><p>Signal-to-Noise Ratio (SNR); Total Harmonic Distortion plus Noise (THD+N); SINAD; pengujian standar memakai nada sinus murni 1 kHz pada level -1 dBFS atau -3 dBFS (Pohlmann, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>THD+N (%) = 100 * akar(sum_(h≥2) V_h^2 + V_noise^2) / V_fundamental; THD+N (dB) = 20 * log10(THD+N_rasio).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan generator sinyal uji ke masukan perangkat atau gunakan berkas uji digital sinus 1 kHz. 2. Rekam keluaran dan ukur energi fundamental. 3. Pasang filter notch untuk menyaring fundamental lalu ukur total energi harmonik dan derau sisa. 4. Nyatakan hasil dalam dB atau persentase serta periksa bandwidth pengukuran (misalnya 20 Hz–20 kHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah antarmuka audio yang mencantumkan THD+N sebesar 0,001% setara dengan -100 dB, artinya jumlah seluruh harmonik palsu dan derau dasar berada 100 dB di bawah nada uji utama. Nilai tersebut sudah jauh melampaui batas kepekaan manusia dalam kondisi dengar normal. Latihan: konversi nilai THD+N sebesar -80 dB menjadi persentase.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran impedansi dan respons listrik mikrofon fisik dibahas dalam literatur teknik elektro akustik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung teori kuantisasi dan konverter ADC/DAC di Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka SNR perangkat yang memakai pembobotan A-weighted terhadap perangkat lain yang diukur tanpa pembobotan.</p>
  </details>
  <details>
  <summary><h3>D. Model Persepsi Otomatis: PEAQ dan ViSQOL</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan algoritma objektif berbasis model psikoakustika untuk menilai degradasi codec tanpa harus selalu menghadirkan panel manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami metrik ODG (PEAQ) dan MOS-LQO (ViSQOL) beserta keterbatasannya pada musik modern.</p>
  <h4>Poin bahasan</h4><p>Perceptual Evaluation of Audio Quality (PEAQ, ITU-R BS.1387) menghasilkan Objective Difference Grade (ODG dari 0 hingga -4); Virtual Speech Quality Objective Listener (ViSQOL) menilai kualitas ucapan dan audio umum (skala MOS 1–5) (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala ODG PEAQ: 0 (tidak terasa beda), -1 (terasa tapi tidak mengganggu), -2 (sedikit mengganggu), -3 (mengganggu), -4 (sangat mengganggu).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selaraskan waktu (time-alignment) dan gain antara berkas referensi asli dan berkas hasil uji. 2. Jalankan evaluator PEAQ atau ViSQOL pada pasangan berkas tersebut. 3. Catat skor objektif sebagai penyaring awal ketika menguji ratusan variasi parameter codec. 4. Selalu konfirmasi temuan akhir atau keputusan penting dengan uji dengar manusia.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji ratusan sampel efek jaringan pada Opus, skor ViSQOL dapat membantu mendeteksi otomatis regresi kualitas yang turun dari MOS 4,2 ke 3,1 dalam hitungan menit. Namun, skor PEAQ klasik dapat kurang akurat pada kode berbasis SBR/HE-AAC. Latihan: sebutkan satu alasan mengapa menyelaraskan waktu kedua berkas sangat wajib sebelum menghitung metrik objektif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pelatihan model machine learning penilaian kualitas modern seperti NISQA.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi kualitas regresi dalam pipeline arsip dan konversi batch (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan skor PEAQ tunggal sebagai kebenaran mutlak untuk menyatakan satu codec lebih bagus dari codec lain tanpa verifikasi dengar.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Spektrogram, Waterfall, dan Deteksi Transkode Palsu</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan membaca tampilan visual waktu-frekuensi untuk mengenali kompresi ulang, garis potong frekuensi, dan clipping tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi berkas FLAC palsu hasil konversi ulang dari MP3 melalui inspeksi spektrogram.</p>
  <h4>Poin bahasan</h4><p>Pola garis potong frekuensi mendadak (shelf cut-off) di sekitar 16 kHz (MP3 128 kbps) atau 19–20 kHz (MP3 320 kbps); artefak pre-echo vertikal; lubang energi pada pita atas; analisis puncak energi inter-sample (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Nyquist teoritis: 22.050 Hz pada fs = 44.100 Hz dan 24.000 Hz pada fs = 48.000 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buka berkas FLAC/WAV mencurigakan pada perangkat lunak spektrogram (misalnya Spek atau Audacity). 2. Gunakan skala frekuensi linear dengan jendela besar agar garis potong terlihat tajam. 3. Periksa bagian klimaks lagu yang penuh simbal atau hi-hat. 4. Jika terdapat batas datar kaku tepat di 16 kHz atau 18 kHz di seluruh lagu, curigai berkas tersebut transkode dari lossy.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada berkas musik orkestra berlabel FLAC 16-bit/44,1 kHz, adanya pemotongan mendadak tepat di 16,0 kHz tanpa energi sama sekali hingga 22,05 kHz menunjukkan sumber kemungkinan besar berasal dari MP3 128 kbps. Namun, pengecualian bisa terjadi pada rekaman lama yang memang terfilter di studio. Latihan: sebutkan dua gejala visual lain yang membedakan file asli dari transkode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik forensik keaslian rekaman pidana atau autentikasi suara untuk keperluan pengadilan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori FFT/STFT (Bab 10) dengan inspeksi integritas arsip lossless (Bab 8 dan Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Langsung menuduh sebuah rekaman piano atau podcast lawas sebagai MP3 palsu hanya karena energi alaminya mereda di atas 12 kHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Loudness ITU-R BS.1770-5, EBU R128, dan True Peak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan standar pengukuran keras suara modern berbasis persepsi pendengaran manusia yang menggantikan meter VU/PPM kuno. Materi mencakup filter K-weighting, skala LUFS/LKFS, LRA, true peak dBTP, dan normalisasi platform streaming.</p>
  <details>
  <summary><h3>A. Keterbatasan Peak/RMS dan Filter K-Weighting</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa level puncak digital dan RMS sederhana tidak mencerminkan keras suara yang dirasakan telinga manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan dua tahap filter K-weighting sesuai standar ITU-R BS.1770-5.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas telinga tidak merata (kurva kesetaraan keras suara); tahap 1 filter K-weighting berupa high-shelf +4 dB untuk model akustik kepala; tahap 2 filter high-pass RLB (Revised Low-frequency B-weighting) untuk meredam frekuensi sangat rendah (ITU-R BS.1770-5, 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>z_i = energi kuadrat rata-rata tiap kanal setelah melewati K-weighting; LKFS = -0,691 + 10 * log10(sum_i G_i * z_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan filter tahap 1 (high-shelf) pada setiap kanal audio. 2. Terapkan filter tahap 2 (high-pass) untuk membuang gemuruh sub-sonik. 3. Hitung rata-rata daya kuadrat sinyal terfilter. 4. Bobot tiap kanal sesuai posisi spasial (G = 1,0 untuk L/R/C; G = 1,41 untuk surround).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah trek musik bass berat bisa memiliki level RMS lebih tinggi 3 dB dibanding vokal nyaring, tetapi terdengar lebih pelan oleh pendengar karena energi di bawah 100 Hz kurang sensitif bagi telinga. Filter K-weighting menyamakan pembacaan dengan persepsi aktual. Latihan: sebutkan perbedaan antara satuan LUFS dan LKFS.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis pada sesi mastering komersial dirinci lebih lanjut pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi gating pengukuran loudness terintegrasi pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 0 dBFS peak otomatis sama dengan loudness maksimum yang menyenangkan bagi pendengar.</p>
  </details>
  <details>
  <summary><h3>B. Loudness Momentary, Short-Term, Integrated, dan Gating</h3></summary>
  <p><strong>Catatan:</strong> Membahas tiga jendela waktu pengukuran loudness beserta algoritma gerbang (gating) ganda pada ITU-R BS.1770-5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kegunaan angka M, S, dan I dalam pengendalian kualitas penyiaran serta podcast.</p>
  <h4>Poin bahasan</h4><p>Momentary (M, jendela 400 ms); Short-Term (S, jendela 3 detik); Integrated (I, seluruh durasi program); absolute gate pada -70 LKFS dan relative gate 10 LU di bawah rata-rata awal agar jeda hening tidak merusak skor (ITU-R BS.1770-5, 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang ukur: M = 0,4 detik; S = 3,0 detik; absolute gate = -70 LKFS; relative gate = L_abs - 10 LU.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung loudness dalam blok-blok 400 ms dengan tumpang-tindih 75% (step 100 ms). 2. Buang blok yang berada di bawah -70 LKFS (absolute gate). 3. Hitung rata-rata sementara, lalu buang blok yang lebih pelan dari 10 LU di bawah rata-rata tersebut (relative gate). 4. Hitung nilai akhir Integrated Loudness.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah episode wawancara berdurasi 60 menit memiliki banyak jeda napas dan hening di antara kalimat. Tanpa relative gate -10 LU, skor Integrated akan turun terlalu rendah sehingga saat dinormalisasi volume percakapan menjadi terlalu keras dan berisiko clipping. Latihan: jelaskan kapan produser lebih baik memantau Short-Term dibandingkan Integrated.</p>
  <h4>Batas Cakupan</h4><p>Normalisasi dinamis real-time di pemutar perangkat akhir tidak menjadi bahasan bab pengukuran ini.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk mengatur tag R128_TRACK_GAIN di Opus (Bab 13) dan arsip batch (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengukur loudness lagu hanya dari satu puncak reff 10 detik lalu menganggapnya sebagai nilai Integrated satu lagu penuh.</p>
  </details>
  <details>
  <summary><h3>C. Loudness Range (LRA) dan Dinamika Program</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metrik LRA untuk memotret lebar variasi keras-pelan suatu rekaman dari awal hingga akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan nilai LRA yang khas untuk musik pop terkompresi, siniar, dan musik klasik.</p>
  <h4>Poin bahasan</h4><p>Loudness Range (LRA) diukur dalam satuan LU dari distribusi Short-Term 3 detik; dihitung sebagai selisih persentil ke-95 dikurangi persentil ke-10 setelah gating (ITU-R BS.1770-5, 2023; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>LRA = P95 - P10 (dalam LU) dari himpunan blok Short-Term terfilter.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan seluruh nilai Short-Term loudness sepanjang program. 2. Terapkan absolute gate -70 LUFS dan relative gate -20 LU. 3. Tentukan titik persentil ke-10 dan ke-95. 4. Kurangi P95 dengan P10 untuk mendapatkan LRA.</p>
  <h4>Contoh &amp; latihan</h4><p>Iklan televisi atau pop ultra-kompresi sering memiliki LRA hanya 3–5 LU sehingga hampir tidak memiliki ruang napas dinamis, sementara rekaman simfoni klasik dapat mencapai LRA 15–22 LU. Latihan: jelaskan risiko jika rekaman ber-LRA 20 LU diputar melalui speaker ponsel di lingkungan bising.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan kompresor multiband untuk membentuk LRA berada dalam ranah Buku 29 dan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Melengkapi angka Integrated Loudness dalam evaluasi kesehatan dinamika audio.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semakin kecil nilai LRA berarti kualitas rekaman semakin profesional.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran True Peak (dBTP) dan Oversampling 4x</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fenomena inter-sample peak di antara dua sampel digital diskrit dan cara mendeteksinya sebelum distorsi terjadi saat konversi D/A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sinyal yang dibatasi tepat di 0 dBFS sampel masih bisa melewati 0 dBTP.</p>
  <h4>Poin bahasan</h4><p>Inter-sample peak terjadi ketika rekonstruksi analog gelombang sinus di antara dua sampel berturut-turut melampaui amplitudo keduanya; pengukuran standar ITU-R BS.1770-5 memakai oversampling 4x dengan filter interpolasi FIR polifase (ITU-R BS.1770-5, 2023; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju sampling pengukuran minimal 4 * fs (misalnya 192 kHz untuk sumber 48 kHz); batas aman umum -1,0 dBTP (atau -2,0 dBTP untuk audio sangat keras yang akan dikodekan lossy).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Naikkan laju sampling sinyal uji sebesar 4 kali melalui interpolasi polifase. 2. Cari nilai mutlak sampel tertinggi pada domain oversampled tersebut. 3. Konversi ke satuan dBTP (20 * log10(|p_max|)). 4. Jika melampaui -1,0 dBTP, turunkan gain atau serahkan ke tahap true-peak limiter.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat sampel berturut-turut bernilai +0,99; +0,99; -0,99; -0,99 tampak aman pada peak meter biasa (-0,08 dBFS). Namun, gelombang kontinu hasil rekonstruksi DAC melompat mencapai sekitar +3 dB di antara dua sampel positif tersebut sehingga memicu distorsi analog. Latihan: sebutkan dampak tambahan saat file yang mepet 0 dBTP dikompres ke MP3 atau AAC.</p>
  <h4>Batas Cakupan</h4><p>Desain algoritma look-ahead true-peak limiter dibahas khusus pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori rekonstruksi Shannon (Bab 2) dengan keamanan konversi akhir (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan sample-peak meter biasa yang diset ke 0,0 dBFS untuk distribusi streaming lossy.</p>
  </details>
  <details>
  <summary><h3>E. Standar Target Loudness Penyiaran dan Streaming</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sasaran loudness umum pada industri radio/TV (EBU R128, ATSC A/85) dan platform streaming digital modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih target LUFS dan dBTP yang sesuai untuk podcast, video daring, dan distribusi musik.</p>
  <h4>Poin bahasan</h4><p>EBU R128 (Eropa): -23 LUFS (±0,5 LU) dengan batas puncak -1 dBTP; penyiaran AS/ATSC A/85: -24 LKFS; pedoman umum podcast/streaming stereo: -16 LUFS hingga -14 LUFS dengan batas puncak -1,0 dBTP (ITU-R BS.1770-5, 2023; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Penyesuaian gain linier sederhana: Delta_G = target_LUFS - measured_LUFS (periksa agar new_TP ≤ batas dBTP).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali target resmi platform atau penyiar penerima berkas. 2. Ukur Integrated Loudness dan True Peak berkas master. 3. Hitung selisih penyesuaian gain tanpa mengubah dinamika bila tidak diperlukan. 4. Bila penyesuaian menaikkan True Peak melewati batas aman, gunakan limiter lembut atau sesuaikan target ke bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah podcast stereo terukur pada -21,2 LUFS dengan puncak -5,4 dBTP. Agar mencapai target -16,0 LUFS, naikkan gain sebesar +5,2 dB; puncak baru berada di sekitar -0,2 dBTP sehingga perlu sedikit penahanan -0,8 dB (atau limiter) agar tidak melewati -1,0 dBTP. Latihan: hitung selisih loudness yang diturunkan oleh platform berpatokan -14 LUFS saat menerima lagu -9 LUFS.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan algoritma normalisasi spesifik milik satu platform komersial tertentu dapat berubah sewaktu-waktu.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan referensi saat melakukan pemrosesan massal di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira lagu yang dikirim ke -6 LUFS akan selalu terdengar paling keras di platform streaming (padahal diturunkan otomatis).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Manajemen Arsip Digital, Konversi Batch, dan QC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur kerja praktis untuk mengelola ribuan berkas audio digital secara aman, konsisten, dan tahan lama melalui checksum integritas, skrip konversi otomatis, dan pencatatan metadata.</p>
  <details>
  <summary><h3>A. Strategi Arsip Master dan Prinsip Penyimpanan 3-2-1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemilihan format master jangka panjang dan perlindungan terhadap kerusakan media fisik atau bit rot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema arsip koleksi audio menggunakan prinsip penyimpanan 3-2-1 dan checksum berkas.</p>
  <h4>Poin bahasan</h4><p>Format master PCM WAV/BWF atau FLAC terverifikasi (RFC 9639); tiga salinan data, dua jenis media berbeda, satu salinan di luar lokasi (off-site); pengecekan berkala integritas checksum SHA-256 dan internal MD5 FLAC (IETF RFC 9639, 2024; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip 3-2-1: 3 salinan total, ≥ 2 media penyimpanan terpisah, ≥ 1 lokasi geografis terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan berkas induk selalu dalam format lossless tanpa pernah menimpanya dengan hasil lossy. 2. Buat berkas checksum SHA-256 untuk seluruh folder arsip. 3. Duplikasi arsip ke hard disk eksternal lain dan penyimpanan cloud jarak jauh. 4. Jalankan verifikasi checksum tahunan guna mendeteksi kerusakan diam-diam (bit rot).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah studio rekaman yang menyimpan seluruh proyek dalam FLAC 24-bit/48 kHz dapat memverifikasi ratusan berkas secara instan menggunakan pemeriksaan MD5 internal sebelum menghapus pita kerja sementara. Latihan: sebutkan perbedaan antara menyinkronkan folder ke dua tempat secara langsung versus memiliki cadangan berversi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur fisik server RAID enterprise atau pemulihan perangkat keras rusak.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat kompresi aman FLAC (Bab 8) dan metadata WAV/BWF (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menghapus berkas master WAV/FLAC setelah mengekspor ke MP3 320 kbps demi menghemat ruang hard disk.</p>
  </details>
  <details>
  <summary><h3>B. Alur Konversi Batch dan Pencegahan Transkode Berulang</h3></summary>
  <p><strong>Catatan:</strong> Membahas aturan emas pembuatan berkas turunan serta otomasi konversi lintas format menggunakan perangkat baris perintah seperti FFmpeg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pipeline konversi otomatis dari satu induk lossless ke banyak format distribusi.</p>
  <h4>Poin bahasan</h4><p>Topologi bintang (hub-and-spoke): selalu ambil masukan dari master lossless saat membuat MP3, AAC, atau Opus; hindari rantai konversi lossy→lossy (generation loss); konsistensi penamaan berkas dan pemetaan tag (IETF RFC 6716, 2012; IETF RFC 9639, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola perintah umum FFmpeg: ffmpeg -i induk.flac -c:a libopus -b:a 128k keluaran.opus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan direktori induk (master_lossless) dari direktori keluaran distribusi (dist_web). 2. Tulis skrip batch untuk membaca seluruh berkas induk dan mengubahnya sekaligus ke format target. 3. Aktifkan pemetaan metadata dan pengecekan galat tiap berkas. 4. Jangan pernah mengarahkan keluaran satu codec lossy sebagai masukan codec lossy lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengonversi file WAV menjadi MP3 192 kbps lalu diubah lagi menjadi AAC 128 kbps akan menggabungkan dua lapis artefak kuantisasi dan pemotongan spektrum. Membuat keduanya langsung dari WAV induk menghasilkan suara jauh lebih jernih. Latihan: tulis urutan konversi yang benar bila satu wawancara harus terbit dalam versi arsip, podcast MP3, dan web Opus.</p>
  <h4>Batas Cakupan</h4><p>Otomasi orkestrasi container cloud berskala besar tidak dibahas pada bab fondasi ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan semua parameter codec dari Bab 8, 11, 12, dan 13 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Membuat versi AAC untuk situs web dari berkas MP3 podcast yang sebelumnya sudah dikompres.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Laju Sampling (SRC) Berkualitas Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan dan bagaimana mengubah laju sampling audio (misalnya 48 kHz ke 44,1 kHz atau 96 kHz ke 48 kHz) tanpa menimbulkan aliasing baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih filter SRC fase linear versus fase minimum serta mengidentifikasi risiko clipping pasca-resampling.</p>
  <h4>Poin bahasan</h4><p>Interpolasi dan desimasi polifase (misalnya rasio 147:160 untuk 48 kHz ke 44,1 kHz); penggunaan perpustakaan SRC berkualitas tinggi seperti SoX atau libsamplerate; jaga ruang kepala -1 dBTP agar transien tidak pecah akibat pergeseran fase filter (Smith, 1999; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konversi 48.000 Hz → 44.100 Hz = 160 : 147 (FPB = 300).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan penurunan laju sampling memang diperlukan oleh spesifikasi tujuan. 2. Turunkan sedikit gain atau verifikasi puncak sejati di bawah -1 dBTP sebelum SRC. 3. Gunakan filter berkualitas tinggi dengan redaman stopband ≥ 100 dB. 4. Apabila sekaligus menurunkan bit depth ke 16-bit, terapkan dither sebagai langkah paling akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekaman video konser 24-bit/48 kHz yang hendak dicetak ke CD Audio 16-bit/44,1 kHz harus melalui SRC rasio 147:160 dengan SoX resampler dulu, baru diberi TPDF dither saat dikuantisasi ke 16-bit. Latihan: sebutkan mengapa urutan dither sebelum SRC adalah keliru.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis filter FIR interpolator rasional dirinci khusus pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori aliasing (Bab 2) dan dithering (Bab 4) dalam pekerjaan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan bit depth terlebih dahulu lalu baru melakukan resampling sehingga derau dither ikut terdistorsi.</p>
  </details>
  <details>
  <summary><h3>D. Konsistensi Metadata, Penamaan Berkas, dan Karakter Unicode</h3></summary>
  <p><strong>Catatan:</strong> Membahas tata kelola penamaan berkas lintas sistem operasi serta pemetaan tag standar antarformat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun konvensi penamaan berkas aman UTF-8 dan memverifikasi kompatibilitas tag antara FLAC, MP4, MP3, dan Ogg.</p>
  <h4>Poin bahasan</h4><p>Aturan nama berkas aman lintas OS (hindari karakter terlarang seperti garis miring, titik dua, tanda tanya); standar Vorbis Comment (FLAC/Ogg Opus), ID3v2 (MP3), dan iTunes Atoms (M4A); normalisasi Unicode NFC (IETF RFC 9639, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola nama praktis: YYYY-MM-DD_Seri_NoUrut_JudulRingkas.ext.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan pola nama berkas seragam tanpa spasi ganda atau simbol sistem operasi. 2. Simpan informasi judul, artis, album, tanggal, dan kode ISRC dalam format tag yang sesuai tiap kontainer. 3. Terapkan normalisasi Unicode NFC agar huruf beraksen terbaca konsisten di Windows, macOS, dan Linux. 4. Catat kode loudness standar (ReplayGain atau R128).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengelola 500 rekaman kuliah, memisahkan angka indeks dua atau tiga digit di depan nama berkas (001, 002, dst.) menjaga urutan alfabetis tetap akurat di seluruh pemutar media mobil maupun aplikasi peramban. Latihan: sebutkan tiga perbedaan utama antara sistem tag Vorbis Comment dan ID3v2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen hak cipta atau royalti penerbitan musik komersial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembahasan ID3v2 (Bab 11) dan OpusTags (Bab 13) dengan praktik katalog.</p>
  <h4>Kesalahan umum</h4><p>Memakai nama berkas seperti Final_Revisi2_FixBanget.wav tanpa informasi tanggal atau kode nomor urut.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kontrol Kualitas (QC) Pra-Distribusi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur audit akhir yang menggabungkan pengecekan otomatis dan uji dengar singkat sebelum berkas dirilis ke publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan menjalankan daftar periksa QC teknis sebelum distribusi massal.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan format, laju sampling, bit depth, jumlah kanal, durasi, Integrated Loudness, True Peak, integritas checksum/decode, dan uji dengar awal-tengah-akhir pada dua jenis perangkat (headphone dan speaker kecil) (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang lolos dasar distribusi web: decode 0 galat, True Peak ≤ -1,0 dBTP, selisih loudness ≤ ±0,5 LU dari target.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan pemindai otomatis untuk mencatat format, durasi, loudness, true peak, dan galat dekode. 2. Periksa akurasi metadata serta gambar sampul. 3. Dengarkan minimal 30 detik di awal, transisi tengah, dan penutup berkas untuk mendeteksi klik, dengung, atau saluran terbalik. 4. Catat status lolos dalam log rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menerbitkan seri 20 episode audio pembelajaran, pemindaian otomatis menemukan episode ke-14 tidak sengaja diekspor dalam format mono sebelah kiri (L terisi, R kosong). Perbaikan cepat menyelamatkan reputasi rilis. Latihan: tambahkan dua poin pengecekan khusus bila berkas ditujukan sebagai audio gim.</p>
  <h4>Batas Cakupan</h4><p>Pengujian stabilitas di dalam mesin gim dibahas khusus pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional manajemen berkas sebelum kasus terapan game dan web di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Merilis ratusan berkas audio hasil ekspor batch langsung ke pengguna hanya karena proses encoding selesai tanpa pesan galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Audio Digital pada Aplikasi Web dan Pengembangan Game</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh fondasi audio digital ke dalam sistem interaktif berlatensi rendah: pemilihan format suara SFX vs musik di mesin game, memori dekode, streaming real-time, dan Web Audio API.</p>
  <details>
  <summary><h3>A. Pemilihan Format SFX Pendek versus Musik Latar</h3></summary>
  <p><strong>Catatan:</strong> Membantu pengembang memilih antara PCM terurai, ADPCM, Vorbis, atau Opus berdasarkan frekuensi putar dan panjang suara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan strategi kompresi audio game yang menyeimbangkan penggunaan RAM, ruang disk, dan beban CPU.</p>
  <h4>Poin bahasan</h4><p>SFX pendek berulang (misalnya langkah kaki, letusan) disimpan terkompresi ringan/PCM di RAM atau ADPCM; musik latar panjang dan dialog panjang dialirkan (streamed) dari disk memakai Vorbis atau Opus; pencegahan lonjakan CPU saat puluhan suara berbunyi serempak (Pohlmann, 2011; IETF RFC 6716, 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan RAM PCM 16-bit/48 kHz mono = 96.000 byte/detik (≈ 5,5 MB/menit); stereo ≈ 11 MB/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan seluruh aset audio menjadi SFX sangat pendek, dialog menengah, dan musik panjang. 2. Gunakan decompress-on-load untuk SFX pendek agar latensi pemicu nol dan CPU hemat. 3. Gunakan streaming disk terkompresi (Opus/Vorbis) untuk musik dan dialog. 4. Batasi jumlah suara serempak (voice limiting) sesuai kemampuan perangkat sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah trek musik menu stereo 4 menit (16-bit/48 kHz) memakan sekitar 44 MB RAM bila dimuat utuh sebagai PCM. Dengan mengalirkannya sebagai Opus 96 kbps, kebutuhan ruang berkas turun ke 2,88 MB dan penggunaan RAM buffer hanya beberapa ratus kilobyte. Latihan: hitung penghematan RAM untuk 50 efek suara langkah kaki 0,5 detik yang diubah dari stereo ke mono.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur skrip engine Unity/Unreal dibahas pada buku terpisah cabang Pengembangan Game.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan PCM (Bab 7) dan Opus (Bab 13) pada skenario perangkat interaktif.</p>
  <h4>Kesalahan umum</h4><p>Menyetel semua musik latar berdurasi panjang ke mode decompress-on-load sehingga aplikasi ponsel langsung kehabisan RAM.</p>
  </details>
  <details>
  <summary><h3>B. Looping Audio Mulus dan Pemotongan Titik Nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik pembuatan titik loop tanpa bunyi klik serta jebakan pergeseran sampel akibat kompresi lossy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan titik loop pada zero-crossing dan menghindari celah loop yang merusak atmosfer game.</p>
  <h4>Poin bahasan</h4><p>Zero-crossing matching pada amplitudo dan arah kemiringan gelombang; crossfade loop pada tekstur ambien; risiko encoder padding pada MP3 yang merusak loop mulus dibanding dukungan native PCM/Ogg/Opus (Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kontinuitas loop: x[end] ≈ x[start] dan turunan (x[end] - x[end-1]) ≈ (x[start+1] - x[start]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Potong berkas ambien atau musik latar dengan ujung akhir menyambung ke awal gelombang pada titik zero-crossing. 2. Gunakan crossfade pendek (10–100 ms) untuk suara bertekstur kompleks seperti angin atau ombak. 3. Jika memakai kompresi lossy, hindari MP3 biasa dan gunakan format yang menyimpan informasi loop/pre-skip secara akurat. 4. Uji loop minimal 10 siklus berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Suara mesin mobil atau dengung ruangan stasiun luar angkasa akan terdengar berdetak mengganggu tiap beberapa detik bila diekspor ke MP3 tanpa dukungan gapless loop. Menyimpannya dalam WAV/ADPCM atau Ogg Vorbis/Opus dengan penanda sampel loop menjaga transisi tak terdengar. Latihan: jelaskan mengapa titik amplitude nol saja belum cukup bila kemiringan gelombang berlawanan arah.</p>
  <h4>Batas Cakupan</h4><p>Sintesis suara mesin prosedural berbasis osilator tidak dibahas pada buku format digital ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan isu padding MP3 (Bab 11) dan pre-skip Opus (Bab 13) dengan kebutuhan audio interaktif.</p>
  <h4>Kesalahan umum</h4><p>Memotong titik loop tepat di puncak gelombang atau hanya mengandalkan pemotongan otomatis tanpa mendengar transisinya.</p>
  </details>
  <details>
  <summary><h3>C. Buffer Audio, Underrun (XRun), dan Latensi Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hubungan antara ukuran buffer suara perangkat keras, risiko bunyi patah-patah (glitches), dan waktu tanggap interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung latensi buffer dan menentukan pengaturan optimal untuk aplikasi audio desktop maupun seluler.</p>
  <h4>Poin bahasan</h4><p>Double/ring buffering; audio underrun (XRun) terjadi saat CPU gagal mengisi buffer tepat waktu; trade-off latensi rendah versus stabilitas bebas klik (Pohlmann, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi satu buffer = B / fs (detik); pada antrean 2–3 buffer, total ≈ (k * B) / fs.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ukuran buffer sesuai jenis aplikasi (misalnya 64–256 sampel untuk instrumen virtual atau game ritme; 512–1.024 sampel untuk pemutar media). 2. Hindari alokasi memori dinamis atau pembacaan disk langsung di dalam thread audio real-time. 3. Pantau kejadian underrun saat pengujian beban CPU penuh. 4. Naikkan buffer satu tingkat bila terjadi bunyi kretek.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju sampling 48.000 Hz, ukuran buffer 256 sampel menghasilkan jendela waktu hanya 5,33 ms. Jika satu callback DSP membutuhkan waktu komputasi 6 ms karena beban grafik melonjak, terjadi XRun yang terdengar sebagai bunyi letupan tajam. Latihan: hitung anggaran waktu satu callback untuk buffer 128 sampel pada fs = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Implementasi detail algoritma DSP plugin di dalam thread audio dibahas mendalam di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 18 menuju buku lanjutan DSP Audio (Buku 29).</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemanggilan API jaringan atau pembacaan berkas disk secara sinkron di dalam fungsi callback audio.</p>
  </details>
  <details>
  <summary><h3>D. Dasar Web Audio API dan AudioWorklet</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan arsitektur pemrosesan audio digital di dalam peramban web modern tanpa plugin tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan grafik node sederhana AudioContext serta memahami peran AudioWorklet.</p>
  <h4>Poin bahasan</h4><p>AudioContext, AudioBufferSourceNode, GainNode, dan AudioDestinationNode; laju sampling sistem peramban; pemisahan thread pemrosesan DSP khusus lewat AudioWorklet agar bebas gangguan antarmuka UI (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur grafik dasar: sourceNode → gainNode → destination (semua pemrosesan berjalan pada blok 128 sampel render quantum).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi AudioContext hanya setelah interaksi pertama pengguna (kebijakan autoplay peramban). 2. Muat dan dekode aset audio pendek dengan decodeAudioData menjadi AudioBuffer. 3. Hubungkan node sumber ke node pengatur volume dan tujuan keluaran. 4. Untuk pemrosesan sampel khusus berlatensi rendah, jalankan skrip pada thread AudioWorklet.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah permainan teka-teki berbasis peramban memuat seluruh efek klik tombol sekali melalui fetch + decodeAudioData, sehingga saat pemain menekan tombol, suara terpicu dalam hitungan milidetik tanpa menunggu pengunduhan ulang. Latihan: jelaskan mengapa ScriptProcessorNode lawas digantikan oleh AudioWorklet.</p>
  <h4>Batas Cakupan</h4><p>Desain graf efek kompleks seperti konvolusi reverb atau equalizer parametrik web dikupas pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup integrasi antara standar codec web (Bab 12–14) dengan kemampuan pemutaran native peramban.</p>
  <h4>Kesalahan umum</h4><p>Memanggil audioCtx.start() secara otomatis saat halaman baru dibuka tanpa menunggu klik pengguna sehingga diblokir peramban.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Transisi Menuju Buku 29 dan Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kompetensi audio digital yang telah tuntas dikuasai serta memetakan kelanjutannya ke dua buku berikutnya dalam rumpun Pengolahan Audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ranah kompetensi Buku 28 (representasi/format), Buku 29 (DSP efek), dan Buku 30 (produksi/mixing/mastering).</p>
  <h4>Poin bahasan</h4><p>Tiga pilar rumpun Pengolahan Audio: Buku 28 berfokus pada fisika sinyal, konversi A/D-D/A, format PCM/lossless/lossy, streaming, dan standar loudness; Buku 29 mengolah sinyal secara matematis (filter, EQ, kompresor); Buku 30 merangkai alur kreatif DAW hingga distribusi rekaman (Katz, 2015; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur berkesinambungan: Sinyal Diskrit (Buku 28) → Pemrosesan Sistem/Efek (Buku 29) → Produksi Estetika &amp; Rilis (Buku 30).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan evaluasi diri: pastikan Anda mampu menghitung frekuensi Nyquist, rentang dinamis bit depth, memilih codec tepat, dan mengukur LUFS/dBTP. 2. Gunakan berkas uji dan pemahaman aliasing/dither sebagai modal memasuki teori filter FIR/IIR dan Z-transform di Buku 29. 3. Terapkan prinsip gain staging dan standar distribusi dari buku ini saat mulai meracik musik di Buku 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pengembang aplikasi yang telah menguasai Buku 28 tahu persis mengapa suara game pecah saat melebihi 0 dBTP dan memilih Opus 64 kbps untuk dialog; ketika ingin menambahkan efek gema ruangan atau equalizer dinamis, ia siap melanjutkan ke Buku 29. Latihan: tuliskan satu proyek mini lintas buku yang menggabungkan perekaman (28), penyaringan noise (29), dan perataan loudness akhir (30).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori matematika filter IIR/FIR atau tata letak studio perekaman.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 28 dan mengantar pembaca ke Buku 29 serta Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke pemrograman plugin filter atau mixing rumit tanpa memahami batas aliasing, bit depth, dan true peak.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
<li>Shannon, C. E. (1949). Communication in the Presence of Noise. Proceedings of the IRE, 37(1), 10–21. https://webusers.imj-prg.fr/~antoine.chambert-loir/enseignement/2020-21/shannon/shannon1949.pdf</li>
<li>Pohlmann, K. C. (2011). Principles of Digital Audio, Sixth Edition. McGraw-Hill Education TAB. ISBN 978-0-07-166346-5. https://www.mheducation.com/highered/mhp/product/principles-digital-audio-sixth-edition.html</li>
<li>Zölzer, U. (Ed.). (2011). DAFX: Digital Audio Effects, Second Edition. John Wiley &amp; Sons. ISBN 978-0-470-66599-2. https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/dafx-digital-audio-effects-2nd-edition-p-9780470979679</li>
<li>Smith, S. W. (1999). The Scientist and Engineer's Guide to Digital Signal Processing, Second Edition. California Technical Publishing. ISBN 0-9660176-7-6. https://www.analog.com/en/resources/technical-books/scientist_engineers_guide.html</li>
<li>Katz, B. (2015). Mastering Audio: The Art and the Science, Third Edition. Focal Press. ISBN 978-0-240-81896-2. https://www.halleonard.com/product/141445/mastering-audio-the-art-and-the-science</li>
<li>IETF RFC 6716 (2012). Definition of the Opus Audio Codec. https://datatracker.ietf.org/doc/html/rfc6716 dan Opus API 1.5 https://opus-codec.org/docs/opus_api-1.5/index.html</li>
<li>IETF RFC 9639 (2024). Free Lossless Audio Codec (FLAC). https://www.rfc-editor.org/info/rfc9639/</li>
<li>ITU-R Recommendation BS.1770-5 (2023). Algorithms to measure audio programme loudness and true-peak audio level. https://www.itu.int/rec/R-REC-BS.1770</li>
</ol>
</details>
