<h1>Blueprint Buku 29 — DSP Audio: Filter, EQ, dan Compressor</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 08. Ilmu Komputer</li>
<li><strong>Cabang:</strong> 03. Grafika, Antarmuka, dan Multimedia</li>
<li><strong>Rumpun:</strong> Pengolahan Audio</li>
<li><strong>Nomor Buku:</strong> Buku 29</li>
<li><strong>Judul Kerja:</strong> DSP Audio: Filter, EQ, dan Compressor</li>
<li><strong>Subjudul:</strong> Panduan Algoritma Pemrosesan Sinyal Digital Audio dari Konvolusi dan Biquad hingga Dinamika, Reverb, Saturasi, FFT, dan Optimasi Real-Time</li>
<li><strong>Sasaran Pembaca:</strong> Mahasiswa ilmu komputer, teknik elektro, rekayasa audio, pengembang plugin VST/AU/AAX dan engine suara game, serta praktisi mixing teknis tingkat menengah.</li>
<li><strong>Cakupan Struktur:</strong> 19 bab, 96 subbab</li>
<li><strong>Status Dokumen:</strong> Cetak biru produksi buku (versi terverifikasi, Bahasa Indonesia baku)</li>
</ul>

<p><strong>Tujuan &amp; Batas Cakupan Buku:</strong> Buku 29 membahas teori dan implementasi algoritma DSP audio secara sistematis mulai dari sistem LTI, konvolusi, Transformasi Z, fase dan group delay, perancangan filter FIR dan IIR biquad, EQ parametrik/shelving/grafik/dinamis, filter khusus notch/comb/de-rumble/LMS, crossover audio, deteksi amplop dan balistik, kompresor, multiband/gate/expander/de-esser, brickwall true-peak limiter, efek modulasi waktu, reverb algoritmik/konvolusi, saturasi/wave-shaping anti-aliasing, FFT/STFT/phase vocoder, optimasi real-time SIMD/denormal, hingga verifikasi unit dan uji persepsi. Representasi sinyal dasar, codec, dan loudness telah dibahas pada Buku 28, sedangkan alur produksi musik kreatif di dalam DAW hingga mastering akhir diserahkan ke Buku 30.</p>

<details open>
<summary><h2>Daftar Bab Buku 29</h2></summary>
<ol>
<li>Bab 1: Fondasi Sistem LTI dan Sinyal Diskrit Audio (6 subbab)</li>
<li>Bab 2: Konvolusi Diskrit dan Korelasi Sinyal (5 subbab)</li>
<li>Bab 3: Transformasi Z, Kutub, Nol, dan Fungsi Alih (5 subbab)</li>
<li>Bab 4: Fase, Group Delay, dan Respons Transien (5 subbab)</li>
<li>Bab 5: Perancangan Filter FIR (Finite Impulse Response) (5 subbab)</li>
<li>Bab 6: Perancangan Filter IIR dan Biquad Audio (5 subbab)</li>
<li>Bab 7: Desain Equalizer: Parametrik, Shelving, dan Grafik (5 subbab)</li>
<li>Bab 8: Filter Khusus: Notch, Comb, dan Filter Pembersih Derau (5 subbab)</li>
<li>Bab 9: Crossover Audio: Pembagian Pita Frekuensi (5 subbab)</li>
<li>Bab 10: Deteksi Amplop dan Dasar Dinamika Audio (5 subbab)</li>
<li>Bab 11: Arsitektur Kompresor Dinamika dan Kurva Transfer (5 subbab)</li>
<li>Bab 12: Multiband Compressor, Gate, dan Expander (5 subbab)</li>
<li>Bab 13: Brickwall Limiter, Look-Ahead, dan True Peak (5 subbab)</li>
<li>Bab 14: Efek Berbasis Waktu: Delay, Chorus, Flanger, dan Phaser (5 subbab)</li>
<li>Bab 15: Reverb Algoritmik dan Reverb Konvolusi (5 subbab)</li>
<li>Bab 16: Saturasi, Distorsi Harmonik, dan Wave-Shaping (5 subbab)</li>
<li>Bab 17: Pemrosesan Domain Frekuensi: FFT, STFT, dan Phase Vocoder (5 subbab)</li>
<li>Bab 18: Optimasi Real-Time, Arsitektur Thread, dan SIMD (5 subbab)</li>
<li>Bab 19: Pengujian, Verifikasi, dan Transisi ke Buku 30 (5 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Fondasi Sistem LTI dan Sinyal Diskrit Audio</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pijakan matematika pemrosesan sinyal digital (DSP) untuk audio: sinyal waktu-diskrit, sifat linearitas dan invariansi waktu, respons impuls, serta batas cakupan terhadap Buku 28 dan Buku 30.</p>
  <details>
  <summary><h3>A. Sinyal Diskrit, Indeks Sampel, dan Domain Waktu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan notasi barisan sampel x[n] sebagai input dasar seluruh prosesor efek audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sinyal kontinu, barisan sampel diskrit, serta mengonversi waktu detik ke indeks sampel.</p>
  <h4>Poin bahasan</h4><p>Notasi x[n] dan laju sampling fs; pemetaan t = n / fs; sinyal dasar impuls satuan delta[n] dan undak satuan u[n] (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>x[n] = x_a(n * T_s), dengan T_s = 1 / fs; delta[n] = 1 saat n = 0 dan 0 selain itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan laju sampling fs (Hz). 2. Ubah durasi waktu t (detik) menjadi indeks n = round(t * fs). 3. Nyatakan sinyal uji dasar sebagai larik angka floating-point. 4. Verifikasi rentang amplitudo normalisasi [-1,0; +1,0].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fs = 48.000 Hz, waktu t = 0,025 detik (25 ms) tepat berada pada indeks sampel n = 1.200. Impuls satuan panjang 8 sampel berupa [1, 0, 0, 0, 0, 0, 0, 0]. Latihan: hitung indeks sampel untuk t = 15 ms pada fs = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Teorema sampling dan kuantisasi ADC/DAC tidak diulang mendalam karena telah dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh persamaan beda dan blok filter dari Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan indeks sampel n pada berkas 44,1 kHz dengan durasi waktu yang sama pada berkas 48 kHz.</p>
  </details>
  <details>
  <summary><h3>B. Linearitas dan Invariansi Waktu (LTI)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua syarat utama agar suatu prosesor audio dapat dianalisis sepenuhnya dengan respons impuls dan fungsi alih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji secara aljabar apakah suatu efek audio termasuk sistem LTI atau non-linear.</p>
  <h4>Poin bahasan</h4><p>Sifat homogenitas dan aditivitas (linearitas); sifat invariansi waktu (time-invariance); contoh sistem LTI (filter, EQ statis, delay tetap) versus non-LTI (kompresor, saturasi, pitch shifter) (Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Linear: T(a*x1[n] + b*x2[n]) = a*T(x1[n]) + b*T(x2[n]); Invarian waktu: jika y[n] = T(x[n]) maka y[n-k] = T(x[n-k]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan dua sinyal uji x1 dan x2 terpisah, lalu jumlahkan keluarannya. 2. Bandingkan dengan keluaran dari masukan x1 + x2. 3. Uji pergeseran waktu input sejauh k sampel. 4. Klasifikasikan efek sebagai LTI atau non-LTI.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi y[n] = 0,5 * x[n] + 0,5 * x[n-1] memenuhi kedua sifat sehingga tergolong LTI. Sebaliknya, soft clipper y[n] = tanh(x[n]) melanggar linearitas karena tanh(2x) tidak sama dengan 2*tanh(x). Latihan: uji apakah y[n] = x[n] * sin(2*pi*f*n) (tremolo) bersifat invarian waktu.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika non-linear dibahas khusus pada Bab 10 hingga Bab 14 dan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menentukan kapan analisis respons frekuensi Bode dan konvolusi boleh diterapkan langsung.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan teori respons impuls linier tunggal untuk memodelkan kompresor atau distorsi gitar tanpa menyadari sifat non-linearnya.</p>
  </details>
  <details>
  <summary><h3>C. Kausalitas dan Stabilitas BIBO</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan persyaratan fisik agar algoritma DSP dapat berjalan secara real-time tanpa meluap (overflow/NaN).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah sebuah sistem audio bersifat kausal dan stabil Bounded-Input Bounded-Output (BIBO).</p>
  <h4>Poin bahasan</h4><p>Kausalitas: y[n] hanya bergantung pada masukan saat ini dan masa lalu; stabilitas BIBO: masukan terbatas selalu menghasilkan keluaran terbatas; syarat jumlah mutlak impuls tak hingga berhingga (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kausal: h[n] = 0 untuk n kurang dari 0; syarat stabil BIBO: sum_(n=-inf)^(inf) |h[n]| kurang dari tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa persamaan beda sistem untuk memastikan tidak ada akses sampel masa depan x[n+k]. 2. Untuk sistem dengan umpan balik, evaluasi apakah respons impuls meluruh ke nol. 3. Hitung jumlah mutlak |h[n]|. 4. Pastikan koefisien tidak memicu ledakan eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter y[n] = x[n] + 0,8 * y[n-1] memiliki h[n] = 0,8^n untuk n ≥ 0. Jumlah mutlaknya 1 / (1 - 0,8) = 5, sehingga kausal dan stabil. Jika koefisien diubah menjadi 1,05, keluaran meledak tanpa batas. Latihan: tentukan kestabilan y[n] = x[n] + 1,0 * y[n-1].</p>
  <h4>Batas Cakupan</h4><p>Sistem non-kausal untuk pemrosesan luring (offline zero-phase) dibahas terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Mendasari syarat letak kutub (pole) di dalam lingkaran satuan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien umpan balik 1,0000 pada filter IIR tanpa menyadari sedikit pembulatan floating-point dapat memicu osilasi tak terhingga.</p>
  </details>
  <details>
  <summary><h3>D. Respons Impuls dan Pemodelan Kotak Hitam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menangkap karakter penuh suatu sistem LTI melalui satu deretan angka respons impuls h[n].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur dan menafsirkan respons impuls filter maupun ruang akustik.</p>
  <h4>Poin bahasan</h4><p>Impuls satuan delta[n] sebagai masukan uji; respons impuls berhingga (FIR) versus tak berhingga (IIR); energi dan panjang ekor h[n] (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>h[n] = T(delta[n]); keluaran sembarang sistem LTI ditentukan penuh oleh h[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan sistem LTI dalam keadaan memori nol (zero initial state). 2. Masukkan impuls satuan [1, 0, 0, ...]. 3. Rekam barisan keluaran h[n] hingga amplitudonya meluruh di bawah ambang derau (misalnya -90 dB). 4. Simpan sebagai larik koefisien atau file WAV.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter rata-rata bergerak 4-titik menghasilkan h[n] = [0,25; 0,25; 0,25; 0,25] lalu nol seterusnya (FIR). Filter satu kutub y[n] = 0,5*x[n] + 0,5*y[n-1] menghasilkan h[n] = [0,5; 0,25; 0,125; 0,0625; ...] yang terus meluruh (IIR). Latihan: hitung nilai h[4] untuk y[n] = 0,2*x[n] + 0,8*y[n-1].</p>
  <h4>Batas Cakupan</h4><p>Pengukuran respons impuls ruangan akustik menggunakan sine sweep dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan inti operasi konvolusi di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menguji respons impuls sistem non-linear menggunakan klik tunggal dengan harapan mendapat hasil identik pada volume berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Presisi Aritmetika: Floating-Point versus Fixed-Point</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan representasi angka IEEE 754 float32/float64 terhadap Q-format integer dalam eksekusi DSP audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih presisi internal filter agar bebas noise pembulatan dan denormal slowdown.</p>
  <h4>Poin bahasan</h4><p>Format IEEE 754 32-bit float (mantissa 24-bit) dan 64-bit double (mantissa 53-bit); format fixed-point Q1.15/Q1.31 untuk DSP tertanam; masalah angka denormal (subnormal) pada CPU x86 (Pohlmann, 2011; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi presisi float32 ≈ 2^-23 ≈ 1,19 * 10^-7; double ≈ 2^-52 ≈ 2,22 * 10^-16.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan float32 untuk buffer audio antar-plugin standar. 2. Gunakan double (float64) untuk akumulator internal filter IIR biquad frekuensi rendah (misalnya high-pass 20 Hz di fs = 96 kHz). 3. Aktifkan flag Flush-To-Zero (FTZ) atau tambahkan DC offset kecil anti-denormal. 4. Uji kebisingan dasar pada hening panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter biquad high-pass 25 Hz pada fs = 96.000 Hz memiliki kutub sangat dekat dengan z = 1. Dalam float32, galat pembulatan koefisien dapat menggeser frekuensi potong atau memicu osilasi frekuensi rendah, sedangkan float64 menjaga presisi sempurna. Latihan: sebutkan dampak performa jika CPU menghadapi aliran angka denormal saat ekor reverb meluruh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman bahasa rakitan khusus prosesor DSP tertentu.</p>
  <h4>Keterkaitan</h4><p>Penting untuk keandalan implementasi filter Bab 6 dan optimasi real-time Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan float32 untuk menghitung selisih koefisien biquad yang sangat berdekatan lalu heran ketika filter menjadi tak stabil.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 29 terhadap Buku 28 dan Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi strategis Buku 29 di tengah rumpun Pengolahan Audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami prasyarat sinyal digital dari Buku 28 dan batasan produksi kreatif yang diserahkan ke Buku 30.</p>
  <h4>Poin bahasan</h4><p>Buku 28 mencakup sampling, bit depth, codec, dan loudness; Buku 29 mengupas algoritma DSP (filter, EQ, dinamika, reverb, saturasi, FFT, real-time); Buku 30 merangkai DAW, perekaman, mixing, dan mastering (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai kompetensi: Representasi Sinyal (28) → Pemrosesan Algoritmik DSP (29) → Produksi Musik &amp; Rilis (30).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan pembaca memahami Nyquist, dBFS, dan konversi sampel dari Buku 28. 2. Pelajari persamaan beda, desain filter, dan kendali dinamika di Buku 29. 3. Terapkan pemahaman teknis tersebut saat mengoperasikan plugin EQ dan kompresor di Buku 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika insinyur audio memutar knob Q pada EQ parametrik di DAW (Buku 30), Buku 29 menjelaskan persis bagaimana koefisien biquad a1, a2, b0, b1, b2 berubah dan menggeser kutub-nol pada bidang-Z. Latihan: tuliskan satu pertanyaan teknis DSP yang bukan merupakan tugas Buku 28 maupun Buku 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan teorema Nyquist-Shannon maupun tata cara penempatan mikrofon vokal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke operasi konvolusi di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba langsung merancang plugin audio C++ tanpa memahami perbedaan dasar sistem LTI versus non-linear.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konvolusi Diskrit dan Korelasi Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan operasi paling mendasar dalam DSP linear: konvolusi domain waktu, sifat komutatif/asosiatif, konvolusi terpartisi untuk audio panjang, dan korelasi silang untuk penyelarasan fase.</p>
  <details>
  <summary><h3>A. Operasi Konvolusi Linear Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghitung keluaran filter FIR atau reverb melalui penjumlahan berboboti sampel masa lalu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara manual hasil konvolusi dua barisan pendek x[n] dan h[n].</p>
  <h4>Poin bahasan</h4><p>Definisi konvolusi linear; panjang sinyal keluaran L_y = L_x + L_h - 1; interpretasi flip-and-shift versus penjumlahan respons impuls berskala (Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>y[n] = (x * h)[n] = sum_(k=-inf)^(inf) x[k] * h[n - k] = sum_(k=0)^(M-1) h[k] * x[n - k].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil barisan masukan x[n] panjang L_x dan respons impuls h[n] panjang L_h. 2. Hitung panjang total keluaran L_x + L_h - 1. 3. Untuk setiap indeks keluaran n, kalikan tiap koefisien h[k] dengan x[n-k] yang valid lalu jumlahkan. 4. Verifikasi jumlah energi dengan sifat konservasi penjumlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika x = [1, 2, 1] dan h = [0,5; 0,5], maka y[0] = 0,5; y[1] = 1,5; y[2] = 1,5; y[3] = 0,5. Panjang keluaran adalah 3 + 2 - 1 = 4 sampel. Latihan: hitung konvolusi x = [2, 0, -1] dengan h = [1, 1, 1].</p>
  <h4>Batas Cakupan</h4><p>Konvolusi cepat berbasis FFT untuk respons impuls panjang dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mendasari cara kerja semua filter FIR di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memotong panjang keluaran konvolusi tepat di L_x sehingga ekor gema sepanjang L_h - 1 hilang terpotong.</p>
  </details>
  <details>
  <summary><h3>B. Sifat Komutatif, Asosiatif, dan Distributif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sifat aljabar konvolusi yang memungkinkan penggabungan filter seri maupun paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan dua filter LTI berurutan menjadi satu filter ekuivalen tunggal.</p>
  <h4>Poin bahasan</h4><p>Komutatif: x * h = h * x; Asosiatif (seri): (x * h1) * h2 = x * (h1 * h2); Distributif (paralel): x * (h1 + h2) = x * h1 + x * h2 (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaskade seri: h_total = h1 * h2; kombinasi paralel: h_total = h1 + h2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi blok filter yang tersusun seri dalam rantai audio. 2. Konvolusikan kedua respons impuls menjadi satu h_total tunggal untuk menghemat operasi bila diinginkan. 3. Untuk jalur dry/wet paralel, jumlahkan impuls langsung k*delta[n] dengan impuls efek h_wet[n]. 4. Perhatikan bahwa sifat ini batal jika ada efek non-linear di antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Meletakkan EQ sebelum atau sesudah filter low-pass linier menghasilkan suara yang identik secara matematis karena sifat komutatif. Namun, meletakkan EQ sebelum distorsi gitar terdengar sangat berbeda dengan EQ sesudah distorsi karena sifat non-linear. Latihan: buktikan mengapa kombinasi dry/wet 50% adalah contoh sifat distributif.</p>
  <h4>Batas Cakupan</h4><p>Kombinasi efek non-linear seperti kompresor multiband dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penggabungan biquad cascade pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan filter dan saturasi sambil menganggap hasilnya akan selalu sama.</p>
  </details>
  <details>
  <summary><h3>C. Konvolusi Sirkular dan Zero-Padding</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konvolusi linear biasa dengan konvolusi sirkular yang terjadi secara alami di domain FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah artefak wrap-around (time aliasing) dengan zero-padding yang tepat.</p>
  <h4>Poin bahasan</h4><p>Konvolusi sirkular N-titik melilitkan ekor sinyal kembali ke awal blok; syarat bebas wrap-around N ≥ L_x + L_h - 1 (Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang minimum FFT untuk konvolusi linear sempurna: N_min = L_x + L_h - 1 (dibulatkan ke pangkat dua terdekat untuk radix-2 FFT).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan panjang blok input L_x dan panjang impuls L_h. 2. Hitung N ≥ L_x + L_h - 1. 3. Tambahkan nol (zero-pad) di akhir kedua barisan hingga panjang N. 4. Hitung FFT, kalikan titik demi titik, lalu IFFT untuk memperoleh hasil konvolusi linear persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengonvolusi blok 512 sampel dengan filter FIR 257-tap, panjang minimum adalah 512 + 257 - 1 = 768 sampel. Dengan zero-padding ke N = 1.024, hasil IFFT bebas pelilitan waktu. Latihan: hitung N pangkat dua minimum untuk L_x = 1.024 dan L_h = 1.025.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan blok overlap-add dan overlap-save real-time dibahas di Subbab D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konvolusi domain waktu dengan teorema perkalian FFT (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung FFT 1.024 titik dua sinyal 1.024 sampel tanpa zero-padding sehingga ekor gema menimpa awal lagu.</p>
  </details>
  <details>
  <summary><h3>D. Overlap-Add dan Overlap-Save untuk Aliran Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memproses audio tak berujung menggunakan konvolusi blok berbasis FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur buffer Overlap-Add untuk menerapkan respons impuls ruangan panjang secara efisien.</p>
  <h4>Poin bahasan</h4><p>Pemecahan input menjadi segmen berukuran B; metode Overlap-Add (menjumlahkan ekor sepanjang M-1) versus Overlap-Save (membuang M-1 sampel yang terkontaminasi) (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan panjang impuls M dan ukuran blok input B, ukuran FFT adalah N = B + M - 1 (biasanya dibulatkan ke pangkat dua).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi aliran masukan kontinu menjadi blok-blok tak tumpang-tindih ukuran B. 2. Zero-pad blok menjadi N dan hitung konvolusi FFT dengan filter h[n]. 3. Tambahkan M-1 sampel ekor blok sebelumnya ke M-1 sampel awal blok sekarang. 4. Kirim B sampel bersih ke keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah reverb ruangan berdurasi 1 detik (48.000 sampel) akan memakan miliaran perkalian per detik bila dihitung langsung. Dengan Overlap-Add/partitioned convolution, beban CPU turun lebih dari 95% sehingga berjalan ringan pada laptop biasa. Latihan: jelaskan perbedaan jumlah buffer kerja antara Overlap-Add dan Overlap-Save.</p>
  <h4>Batas Cakupan</h4><p>Implementasi partitioned convolution latensi nol dibahas singkat di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan strategi pemrosesan blok pada Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyimpan M-1 sampel ekor dari blok sebelumnya sehingga muncul bunyi klik berulang setiap batas blok.</p>
  </details>
  <details>
  <summary><h3>E. Korelasi Silang dan Penyelarasan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan operasi mirip konvolusi (tanpa pembalikan waktu) untuk mengukur pergeseran tunda dan kesamaan fase antar dua mikrofon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keterlambatan sampel (delay) antara dua sinyal rekaman menggunakan korelasi silang.</p>
  <h4>Poin bahasan</h4><p>Auto-correlation (mencari periodisitas/pitch) dan cross-correlation (mencari time lag antar dua saluran); normalisasi koefisien korelasi dalam rentang [-1, +1] (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>r_xy[l] = sum_(n) x[n] * y[n + l]; lag optimal l_max = argmax_l |r_xy[l]|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil dua trek rekaman dari sumber sama (misalnya mikrofon atas dan bawah snare drum atau dua mikrofon ruangan). 2. Hitung fungsi korelasi silang pada rentang lag relevan (±10 ms). 3. Cari indeks lag l yang memaksimalkan nilai mutlak korelasi. 4. Geser salah satu trek sejauh l sampel (dan cek polaritas jika nilai puncak negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak antarmikrofon 1,7 meter di udara (343 m/s), suara sampai terlambat sekitar 5 ms (240 sampel pada 48 kHz). Puncak korelasi silang muncul tepat pada lag l = 240, sehingga penyelarasan meniadakan comb filtering. Latihan: hitung besar nilai korelasi ternormalisasi jika kedua sinyal identik tetapi salah satunya dibalik polaritas (dikali -1).</p>
  <h4>Batas Cakupan</h4><p>Deteksi pitch musik berbasis algoritma YIN/McLeod di luar fokus utama bab sistem LTI.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar ke analisis fungsi alih bidang-Z di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencari puncak korelasi silang positif saja tanpa mengecek kemungkinan nilai puncak negatif akibat polaritas kabel terbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Transformasi Z, Kutub, Nol, dan Fungsi Alih</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa analisis filter dari persamaan beda domain waktu ke peta bidang kompleks Z sehingga kestabilan, resonansi, dan respons frekuensi dapat diprediksi secara visual dan aljabar.</p>
  <details>
  <summary><h3>A. Definisi Transformasi Z dan Penundaan Satu Sampel</h3></summary>
  <p><strong>Catatan:</strong> Mengubah operasi tunda waktu x[n-1] menjadi perkalian aljabar sederhana z^-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi alih H(z) dari persamaan beda filter audio sederhana.</p>
  <h4>Poin bahasan</h4><p>Transformasi Z dua sisi dan satu sisi; sifat pergeseran waktu x[n-k] ↔ z^-k * X(z); lingkaran satuan |z| = 1 sebagai lokasi evaluasi respons frekuensi (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>H(z) = Y(z) / X(z) = (sum_(k=0)^(M) b_k * z^-k) / (1 + sum_(k=1)^(N) a_k * z^-k).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah tiap suku x[n-k] menjadi z^-k * X(z) dan y[n-k] menjadi z^-k * Y(z). 2. Faktorkan X(z) di sisi kanan dan Y(z) di sisi kiri. 3. Bagi Y(z) dengan X(z) untuk memperoleh fungsi rasional H(z). 4. Identifikasi koefisien pembilang (b_k) dan penyebut (a_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk filter satu kutub y[n] = b0 * x[n] - a1 * y[n-1], diperoleh H(z) = b0 / (1 + a1 * z^-1). Jika a1 = -0,8 dan b0 = 0,2, maka DC gain saat z = 1 adalah 0,2 / (1 - 0,8) = 1,0 (0 dB). Latihan: tuliskan fungsi alih H(z) untuk filter y[n] = 0,5*x[n] + 0,5*x[n-1].</p>
  <h4>Batas Cakupan</h4><p>Penurunan invers transformasi Z dengan integrasi kontur kompleks tidak dibahas di buku praktis ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa simbolik baku untuk filter FIR (Bab 5) dan IIR biquad (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan tanda positif/negatif koefisien umpan balik a_k antara konvensi buku teks dan pustaka kode audio.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Geometris Pole (Kutub) dan Zero (Nol)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana posisi titik akar pembilang dan penyebut di bidang-Z membentuk karakter bunyi filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kurva respons frekuensi dari diagram pole-zero tanpa harus menghitung FFT penuh.</p>
  <h4>Poin bahasan</h4><p>Zero (akar pembilang) menarik respons frekuensi turun hingga nol (takik/notch) saat berada di lingkaran satuan; Pole (akar penyebut) mendorong respons frekuensi naik (puncak resonansi) saat mendekati lingkaran satuan (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>|H(e^(j*omega))| = G * (jarak ke semua zero) / (jarak ke semua pole), dievaluasi di sepanjang lingkaran satuan omega = 0 hingga pi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari akar pembilang (zero) dan akar penyebut (pole) dari H(z). 2. Plot keduanya pada bidang kompleks dengan lingkaran satuan |z| = 1. 3. Telusuri sudut omega dari 0 (DC) hingga pi (Nyquist). 4. Amati penurunan dekat zero dan lonjakan resonansi dekat pole.</p>
  <h4>Contoh &amp; latihan</h4><p>Meletakkan pasangan pole konjugasi kompleks pada sudut 45 derajat (fs/8) dengan jari-jari r = 0,95 menciptakan puncak resonansi tajam di 6 kHz pada fs = 48 kHz. Sementara menempatkan zero di z = -1 mematikan total energi tepat di frekuensi Nyquist (24 kHz). Latihan: perkirakan efek menempatkan zero tepat di z = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis analog domain-S secara mendalam di luar pemetaan bilinear (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa EQ parametrik dan filter resonan memiliki bunyi khas masing-masing.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan jari-jari pole ke r = 0,9999 aman di semua kondisi tanpa memperhitungkan lonjakan gain ekstrem yang memicu clipping.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Kestabilan Pole dan Lingkaran Satuan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori kestabilan BIBO Bab 1 dengan aturan lokasi geometris kutub di dalam bidang-Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi stabilitas filter IIR orde dua hanya dari letak kutub dan segitiga kestabilan koefisien.</p>
  <h4>Poin bahasan</h4><p>Sistem kausal stabil jika dan hanya jika seluruh pole berada ketat di dalam lingkaran satuan (|p_i| kurang dari 1); segitiga kestabilan untuk biquad (a2 kurang dari 1, a1 + a2 lebih dari -1, a2 - a1 lebih dari -1) (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat biquad normalisasi (a0 = 1): |a2| kurang dari 1; 1 + a1 + a2 lebih dari 0; 1 - a1 + a2 lebih dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Normalisasi seluruh koefisien penyebut dengan a0 sehingga a0 = 1. 2. Periksa ketiga pertidaksamaan segitiga kestabilan. 3. Apabila satu saja dilanggar, filter tidak stabil dan akan menghasilkan keluaran meledak. 4. Hitung |p_i| bila diperlukan untuk memantau margin keamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah filter biquad dengan a1 = -1,5 dan a2 = 0,7 memiliki |a2| = 0,7 kurang dari 1; 1 - 1,5 + 0,7 = 0,2 lebih dari 0; dan 1 + 1,5 + 0,7 = 3,2 lebih dari 0, sehingga dipastikan stabil. Latihan: periksa apakah a1 = -1,8 dan a2 = 0,95 stabil.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan siklus batas (limit cycle) aritmetika fixed-point dibahas singkat pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi checklist wajib sebelum mengaktifkan perubahan koefisien filter otomatis (modulasi).</p>
  <h4>Kesalahan umum</h4><p>Mengubah frekuensi atau Q filter biquad secara cepat menggunakan interpolasi parameter a1 dan a2 tanpa menguji ulang kestabilannya.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Respons Frekuensi, Magnitudo, dan Fase</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menurunkan kurva magnitudo dB dan pergeseran fase derajat langsung dari H(z).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respons magnitudo filter pada titik frekuensi tertentu (DC, tengah, Nyquist).</p>
  <h4>Poin bahasan</h4><p>Substitusi z = e^(j*omega) dengan omega = 2*pi*f / fs; magnitudo dalam dB = 20*log10(|H|); fase arg(H) dalam radian atau derajat (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>omega = 2 * pi * f / fs; H(omega) = H(z) pada z = cos(omega) + j * sin(omega).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih titik frekuensi uji f (misalnya 0, 100, 1.000, dan fs/2 Hz). 2. Ubah ke sudut digital omega (radian/sampel). 3. Substitusikan z = e^(j*omega) ke pembilang dan penyebut H(z). 4. Hitung rasio magnitudo (ubah ke dB) dan selisih sudut fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada filter satu zero y[n] = 0,5*x[n] + 0,5*x[n-1], pada DC (omega = 0) nilai H = 1,0 (0 dB), sedangkan pada Nyquist (omega = pi) nilai H = 0 (-tak hingga dB). Pada fs/4 (omega = pi/2), |H| = 0,707 (-3,01 dB) dengan fase -45 derajat. Latihan: hitung |H| dalam dB pada omega = pi/2 untuk y[n] = 0,5*x[n] - 0,5*x[n-1].</p>
  <h4>Batas Cakupan</h4><p>Pengukuran respons frekuensi praktis menggunakan sapuan sinus dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi Z dengan grafik EQ yang biasa dilihat pengguna DAW (Buku 30).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi frekuensi Hertz dengan laju sampling fs sehingga sumbu sudut digital tidak akurat.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Blok Realisasi: Direct Form I, Direct Form II, dan TDF-II</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan topologi struktur pemrograman filter digital dalam hal penggunaan memori dan perilaku kuantisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih Transposed Direct Form II (TDF-II) untuk menghindari luapan internal saat modulasi filter.</p>
  <h4>Poin bahasan</h4><p>Direct Form I (DF-I) memakai dua jalur tunda terpisah; Direct Form II (DF-II) membagi memori tunda namun rentan lonjakan internal; Transposed Direct Form II (TDF-II) lebih tahan terhadap perubahan koefisien real-time (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan TDF-II: y[n] = b0*x[n] + s1[n-1]; s1[n] = b1*x[n] - a1*y[n] + s2[n-1]; s2[n] = b2*x[n] - a2*y[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan dua variabel status state s1 dan s2 per kanal untuk satu biquad. 2. Pada tiap sampel masuk x[n], hitung y[n] lebih dulu. 3. Perbarui s1 dan s2 menggunakan keluaran y[n] terbaru. 4. Pada filter orde tinggi, pecah menjadi kaskade biquad seri (Second-Order Sections / SOS) bukan satu polinomial besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menyapu frekuensi filter low-pass resonan pada synthesizer atau otomatisasi EQ, DF-II biasa sering memicu bunyi klik atau ledakan amplitudo sementara di titik transisi. TDF-II meredam gangguan transisi jauh lebih baik dengan hanya dua slot memori. Latihan: tuliskan jumlah variabel tunda yang dibutuhkan DF-I dibandingkan TDF-II untuk filter orde 2.</p>
  <h4>Batas Cakupan</h4><p>Optimasi struktur state-variable filter (SVF) khusus synth dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mendasari implementasi kode filter di Bab 6 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengimplementasikan filter orde 10 dalam satu persamaan beda tunggal yang sangat peka terhadap galat pembulatan polinomial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fase, Group Delay, dan Respons Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aspek waktu dalam pemrosesan frekuensi: mengapa dua filter dengan grafik magnitudo EQ identik dapat terdengar berbeda karena pergeseran fase, phase delay, dan group delay.</p>
  <details>
  <summary><h3>A. Phase Delay versus Group Delay</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pergeseran waktu satu gelombang sinus tunggal dari pergeseran waktu amplop gelombang kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung group delay dari turunan fase terhadap frekuensi.</p>
  <h4>Poin bahasan</h4><p>Phase delay tau_p = -phi(omega)/omega; Group delay tau_g = -d(phi)/d(omega); satuan sampel atau milidetik (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>tau_g(omega) = -d(arg(H(e^(j*omega)))) / d(omega) sampel; dibagi fs untuk satuan detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kurva fase terurai (unwrapped phase) filter agar tidak melompat di ±180 derajat. 2. Ambil turunan numerik selisih fase terhadap perubahan sudut omega. 3. Kalikan negatif untuk mendapatkan group delay dalam sampel. 4. Plot terhadap sumbu frekuensi logaritmik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada filter linear-phase FIR sepanjang M sampel (simetris), seluruh frekuensi tertunda sama besar tepat (M - 1) / 2 sampel sehingga bentuk gelombang transien tidak berubah. Pada filter minimum-phase tajam di 60 Hz, group delay dapat melonjak belasan milidetik. Latihan: hitung delay konstan dalam milidetik untuk FIR simetris 257-tap pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Batas persepsi telinga terhadap distorsi fase ruangan dibahas dalam psikoakustika (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan EQ fase linear versus fase minimum pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kurva fase yang masih terpotong (wrapped) antara -180 dan +180 derajat sehingga mengira ada lonjakan fisik tak wajar.</p>
  </details>
  <details>
  <summary><h3>B. Filter Minimum-Phase dan Kausalitas Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat filter yang menaruh seluruh zero di dalam lingkaran satuan untuk menghasilkan latensi sekecil mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami alasan filter minimum-phase menjadi pilihan baku untuk EQ live dan mixing transien.</p>
  <h4>Poin bahasan</h4><p>Minimum-phase: seluruh pole dan zero berada di dalam atau pada lingkaran satuan; respons energi terpusat di awal impuls; tidak ada pre-ringing (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat minimum-phase: |p_i| kurang dari 1 dan |z_j| ≤ 1 untuk semua pole dan zero.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan desain filter analog standar (Butterworth, Chebyshev, RBJ biquad) untuk memperoleh sifat minimum-phase alami. 2. Uji respons terhadap impuls tunggal untuk memastikan energi puncak terkumpul di sampel awal. 3. Gunakan jenis ini bila latensi rendah atau ketajaman pukulan drum menjadi prioritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika memotong frekuensi sub-bass 40 Hz pada kick drum saat pertunjukan langsung, filter minimum-phase hanya menambah sedikit delay tanpa memunculkan getaran awal sebelum pukulan drum terdengar. Latihan: sebutkan kerugian utama filter minimum-phase bila dipakai untuk membagi pita crossover ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan filter minimum-phase dari respons impuls umum via cepstrum di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap filter linear-phase di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua filter digital modern wajib bersifat linear-phase agar terdengar alami.</p>
  </details>
  <details>
  <summary><h3>C. Filter Linear-Phase dan Fenomena Pre-Ringing</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana simetri respons impuls menghasilkan fase linear murni beserta efek samping dering pra-serangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang untung-rugi pre-ringing saat menggunakan EQ linear-phase pada frekuensi rendah.</p>
  <h4>Poin bahasan</h4><p>Linear-phase FIR memiliki koefisien simetris h[n] = h[M-1-n]; latensi konstan (M-1)/2; konsekuensi energi terpantul simetris sebelum dan sesudah puncak impuls (pre-ringing) (Smith, 1999; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi algoritma linear-phase = (M - 1) / (2 * fs) detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang filter FIR simetris bila membutuhkan keselarasan fase absolut (misalnya mastering atau penjumlahan paralel dua pita identik). 2. Periksa panjang filter M; semakin rendah frekuensi potong dan semakin curam lereng, semakin panjang M yang dibutuhkan. 3. Dengarkan saksama transien drum dengan dan tanpa linear-phase untuk memeriksa pre-ringing.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah potongan curam high-pass 48 dB/oktaf pada 40 Hz dengan mode linear-phase membutuhkan ribuan tap sehingga memunculkan gema halus pra-serangan (pre-ringing) sepanjang puluhan milidetik sebelum hentakan kick drum. Latihan: jelaskan kapan linear-phase justru sangat membantu (misalnya pemrosesan paralel atau Mid-Side EQ).</p>
  <h4>Batas Cakupan</h4><p>Pengolahan linear-phase di perangkat live yang menuntut latensi di bawah 5 ms dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan dalam pembandingan EQ mastering pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter linear-phase berlereng sangat curam di 30 Hz pada setiap trek drum sehingga pukulan terdengar lembek dan terlambat.</p>
  </details>
  <details>
  <summary><h3>D. Filter All-Pass dan Pergeseran Fase Tanpa Perubahan Magnitudo</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan filter unik yang meloloskan semua frekuensi pada amplitudo 1,0 tetapi memutar fasenya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang blok filter all-pass orde satu/dua untuk phaser, koreksi fase, dan struktur reverb.</p>
  <h4>Poin bahasan</h4><p>Fungsi alih all-pass menempatkan pole dan zero saling berkebalikan jarak terhadap lingkaran satuan (r dan 1/r); |H(omega)| = 1 untuk seluruh frekuensi (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>All-pass orde 1: H(z) = (a + z^-1) / (1 + a * z^-1), dengan |a| kurang dari 1; nilai a = (tan(pi*fc/fs) - 1) / (tan(pi*fc/fs) + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi pusat fc tempat fase tepat bergeser -90 derajat (orde 1) atau -180 derajat (orde 2). 2. Hitung koefisien a dengan rumus tangent. 3. Untuk efek phaser, modulasi fc secara lambat dengan LFO lalu campurkan keluaran all-pass dengan sinyal asli (dry) guna membentuk takik bergerak. 4. Untuk reverb, rangkai all-pass seri untuk meningkatkan kerapatan gema.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan satu sinyal kering dengan sinyal yang telah melewati 4 tahap filter all-pass menciptakan dua takik pembatalan fase (notch) dalam spektrum yang menyapu naik-turun menghasilkan bunyi klasik pedal phaser gitar. Latihan: hitung nilai koefisien |H| dari H(z) = (0,5 + z^-1) / (1 + 0,5*z^-1) pada DC (z = 1) dan Nyquist (z = -1).</p>
  <h4>Batas Cakupan</h4><p>Topologi phaser analog opto-elektronik tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok pembangun inti pada reverb Schroeder (Bab 15) dan efek modulasi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengira filter all-pass sendirian dapat terdengar mengubah EQ tanpa dijumlahkan dengan jalur sinyal asli atau dipakai dalam jaringan tunda.</p>
  </details>
  <details>
  <summary><h3>E. Pembatalan Fase dan Comb Filtering</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akibat akustik dan digital saat sinyal yang sama dijumlahkan bersama salinannya yang tertunda beberapa milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi puncak dan lembah (takik) pertama pada efek comb filtering.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan y[n] = x[n] + x[n-D] menghasilkan deretan takik periodik di sepanjang spektrum; jarak antar takik Δf = 1 / T_delay (Hz) (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi lembah (pembatalan) pertama: f_notch1 = 1 / (2 * T_delay); jarak antartakik = 1 / T_delay.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur perbedaan tunda T_delay (detik) antara sinyal langsung dan pantulan/salinan. 2. Hitung posisi takik pertama pada f_notch1 = 1 / (2 * T_delay). 3. Periksa kelipatan ganjilnya (3*f1, 5*f1, dst.). 4. Atasi dengan penyelarasan waktu atau kurangi level salinan pantulan minimal 10 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah salinan audio yang tertunda 1 ms (48 sampel pada 48 kHz) menciptakan takik pembatalan pertama tepat di 500 Hz, kemudian 1.500 Hz, 2.500 Hz, dan seterusnya, menghasilkan suara sengau seperti berbicara di dalam pipa logam. Latihan: hitung posisi dua lembah pertama bila keterlambatan salinan sebesar 2,5 ms.</p>
  <h4>Batas Cakupan</h4><p>Penghindaran comb filtering akibat pantulan akustik studio dibahas secara praktis di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Mendasari efek flanger dan delay feedback pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua plugin paralel yang salah satunya memiliki latensi buffer tidak terkompensasi (tanpa ADC/PDC) sehingga memicu comb filtering.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perancangan Filter FIR (Finite Impulse Response)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik merancang filter tanpa umpan balik yang selalu stabil dan dapat dibuat berfase linear sempurna melalui metode jendela dan Parks-McClellan.</p>
  <details>
  <summary><h3>A. Filter Sinc Ideal dan Pemotongan Jendela</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah respons frekuensi persegi ideal menjadi koefisien filter FIR berhingga di domain waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung impuls sinc terpotong dan menjelaskan timbulnya riak Gibbs.</p>
  <h4>Poin bahasan</h4><p>Respons impuls low-pass ideal berupa fungsi sinc sin(2*pi*fc*n/fs)/(pi*n); pemotongan mendadak (rectangular window) memicu riak passband dan kebocoran stopband (fenomena Gibbs) (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>h_ideal[n] = 2 * (fc/fs) * sinc(2 * (fc/fs) * (n - M/2)), dengan M genap dan titik pusat simetris n = M/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi potong ternormalisasi f_n = fc / fs (rentang 0 hingga 0,5). 2. Pilih panjang filter ganjil N = M + 1. 3. Hitung nilai sinc simetris terhadap pusat M/2. 4. Kalikan dengan fungsi jendela halus dan normalisasikan agar jumlah seluruh koefisien sama dengan 1,0 pada DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk low-pass pada fc = 4.000 Hz dan fs = 48.000 Hz (f_n = 1/12), nilai tepat di titik pusat h[M/2] = 2 * (1/12) = 0,1667. Tanpa jendela halus, redaman stopband maksimal hanya sekitar -21 dB akibat riak Gibbs. Latihan: jelaskan mengapa filter ideal tak berhingga tidak dapat dihitung secara real-time.</p>
  <h4>Batas Cakupan</h4><p>Transformasi high-pass dan band-pass diuraikan pada Subbab C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori jendela yang juga dipakai pada analisis spektrum STFT (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi jumlah koefisien FIR sehingga gain sinyal DC bergeser beberapa desibel.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Fungsi Jendela: Hann, Hamming, dan Blackman</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio lebar transisi versus kekuatan redaman stopband antar fungsi jendela populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis jendela yang tepat sesuai target redaman stopband (44 dB hingga 74 dB).</p>
  <h4>Poin bahasan</h4><p>Jendela Hann (side-lobe -44 dB); Hamming (-53 dB); Blackman (-74 dB); trade-off semakin dalam redaman semakin lebar pita transisi filter (Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan estimasi panjang tap: N ≈ 4 / Delta_f_norm (Hamming/Hann) atau N ≈ 5,5 / Delta_f_norm (Blackman), dengan Delta_f_norm = lebar_transisi / fs.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kebutuhan redaman stopband aplikasi (misalnya 70 dB untuk anti-aliasing audio). 2. Pilih jendela yang mampu mencapai redaman tersebut (Blackman atau Kaiser). 3. Hitung estimasi jumlah tap N dari lebar pita transisi. 4. Terapkan jendela pada koefisien sinc ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memisahkan sinyal pada pita transisi 1.000 Hz di fs = 48.000 Hz (Delta_f_norm = 0,0208) dengan jendela Blackman (-74 dB), estimasi panjang filter adalah N ≈ 5,5 / 0,0208 ≈ 265 tap. Latihan: hitung estimasi jumlah tap bila memakai jendela Hamming untuk pita transisi 500 Hz pada fs = 48 kHz.</p>
  <h4>Batas Cakupan</h4><p>Jendela Kaiser-Bessel dengan parameter beta fleksibel dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4><p>Mendasari perancangan filter resampling SRC di Buku 28 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai jendela persegi panjang (tanpa taper) pada filter anti-aliasing lalu heran ketika aliasing hanya teredam 21 dB.</p>
  </details>
  <details>
  <summary><h3>C. Inversi Spektral untuk High-Pass, Band-Pass, dan Band-Stop</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membentuk tipe filter lain secara instan dari prototipe low-pass FIR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik koefisien low-pass menjadi high-pass dan menggabungkan pita untuk band-pass/notch.</p>
  <h4>Poin bahasan</h4><p>Inversi spektral: balik tanda semua koefisien lalu tambahkan 1 pada titik tengah; penjumlahan low-pass dan high-pass menghasilkan band-stop (Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>h_HP[n] = -h_LP[n] untuk semua n, lalu h_HP[M/2] = 1 - h_LP[M/2] (khusus panjang tap ganjil / orde genap).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang prototipe low-pass h_LP sepanjang ganjil dengan jumlah koefisien bernilai 1,0. 2. Balik tanda seluruh koefisien menjadi negatif. 3. Tambahkan 1,0 tepat pada elemen pusat M/2 untuk memperoleh high-pass. 4. Untuk band-pass, balik spektrum band-stop yang dibentuk dari penjumlahan low-pass + high-pass.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah prototipe low-pass 3-tap adalah [0,25; 0,5; 0,25], inversi spektralnya menghasilkan high-pass [-0,25; 0,5; -0,25]. Jumlah koefisiennya tepat nol (DC = 0) dan pada Nyquist (-1)^n nilainya tepat 1,0 (0 dB). Latihan: uji hasil high-pass dari low-pass [0,2; 0,6; 0,2].</p>
  <h4>Batas Cakupan</h4><p>Catatan khusus: inversi spektral hanya berlaku akurat pada filter FIR berpanjang ganjil (Tipe I).</p>
  <h4>Keterkaitan</h4><p>Melengkapi varian filter FIR setelah prototipe low-pass Subbab A–B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba melakukan inversi spektral pada filter berpanjang genap yang tidak memiliki indeks titik tengah tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Jendela Kaiser dan Metode Equiripple Parks-McClellan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode perancangan FIR optimal yang meminimalkan jumlah tap untuk spesifikasi riak tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan metode Parks-McClellan (Remez) lebih efisien dibandingkan metode jendela standar.</p>
  <h4>Poin bahasan</h4><p>Jendela Kaiser mengatur keseimbangan lebar transisi dan redaman melalui parameter beta; algoritma Parks-McClellan meratakan galat di passband dan stopband (equiripple) sehingga membutuhkan tap 20–30% lebih sedikit (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Kaiser empiris untuk atenuasi A (dB): beta = 0,1102*(A - 8,7) bila A lebih dari 50 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan batas riak passband, atenuasi stopband, serta frekuensi tepi pita secara eksplisit. 2. Untuk jendela Kaiser, hitung beta dan orde M dari rumus empiris. 3. Untuk equiripple, gunakan rutin desain standar (misalnya remez/firpm) untuk mencari koefisien optimal. 4. Selalu periksa plot respons frekuensi akhir di dekat tepi pita.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperoleh redaman stopband 90 dB dengan pita transisi 1.500 Hz pada fs = 48 kHz, filter Kaiser membutuhkan beta ≈ 8,96, sedangkan Parks-McClellan mampu memenuhi target serupa dengan jumlah tap lebih hemat sehingga CPU lebih ringan. Latihan: hitung parameter beta Kaiser untuk target redaman stopband 80 dB.</p>
  <h4>Batas Cakupan</h4><p>Penurunan detail algoritma pertukaran Remez berada di luar ruang lingkup operasional buku.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam filter SRC berkualitas tinggi dan pemisahan pita crossover linear-phase (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memasang jumlah tap Parks-McClellan terlalu kecil untuk pita transisi super sempit sehingga muncul lonjakan liar di pita transisi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Biaya Komputasi dan Perbandingan FIR vs IIR</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pedoman praktis kapan seorang insinyur audio harus memilih FIR daripada IIR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah perkalian-penjumlahan per detik (MACs) filter FIR pada frekuensi audio.</p>
  <h4>Poin bahasan</h4><p>Biaya FIR langsung sebanding dengan jumlah tap N (O(N) per sampel); keunggulan stabilitas mutlak dan linear-phase; kelemahan pada pemotongan frekuensi bass tajam yang membutuhkan ribuan tap (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban MAC/detik = N * fs * jumlah_kanal (implementasi domain waktu langsung).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah tap N yang diperlukan untuk memenuhi spesifikasi lereng dan frekuensi potong. 2. Kalikan N dengan laju sampling dan jumlah kanal untuk estimasi MAC/detik. 3. Jika N melampaui 64–128 tap dan linear-phase tidak wajib, pertimbangkan beralih ke IIR biquad. 4. Jika linear-phase wajib untuk filter panjang, gunakan konvolusi FFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah filter FIR 512-tap stereo pada 48 kHz memakan 49.152.000 operasi MAC/detik per instance plugin. Sebaliknya, filter IIR biquad orde 2 yang setara hanya membutuhkan 5 perkalian per sampel (480.000 MAC/detik)—seratus kali lebih ringan! Latihan: hitung beban MAC/detik untuk FIR mono 256-tap pada fs = 96.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Optimasi instruksi vektor SIMD AVX/NEON dibahas khusus pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantar langsung ke dunia filter IIR Biquad pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter FIR langsung domain waktu 4.096-tap untuk memotong frekuensi 40 Hz secara real-time di dalam loop sampel per sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perancangan Filter IIR dan Biquad Audio</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tulang punggung prosesor EQ dan filter audio real-time: transformasi bilinear, family filter analog Butterworth/Chebyshev/Elliptic, rumus RBJ Audio EQ Cookbook, dan State-Variable Filter.</p>
  <details>
  <summary><h3>A. Transformasi Bilinear dan Frequency Warping</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memetakan desain filter analog domain-S klasik ke filter digital domain-Z tanpa aliasing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menerapkan kompensasi pre-warping pada frekuensi potong filter digital.</p>
  <h4>Poin bahasan</h4><p>Pemetaan s = 2*fs * (1 - z^-1)/(1 + z^-1); memampatkan sumbu frekuensi tak terhingga analog ke rentang [0, Nyquist]; fenomena frequency warping mendekati Nyquist (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>omega_prewarp = 2 * fs * tan(pi * fc / fs).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih frekuensi potong digital target fc (Hz). 2. Lakukan pre-warping ke frekuensi analog pra-kompensasi omega_a menggunakan fungsi tangen. 3. Substitusikan variabel s ke fungsi alih analog. 4. Sederhanakan persamaan aljabar menjadi rasio polinomial z^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fs = 48.000 Hz dan fc = 12.000 Hz (fs/4), tanpa pre-warping letak frekuensi -3 dB akan meleset turun karena kompresi tangen. Dengan pre-warping, nilai fc tepat terkunci di 12.000 Hz walau bentuk lereng dekat Nyquist sedikit menyempit (cramping). Latihan: sebutkan mengapa teknik oversampling 2x meredam efek cramping EQ di sekitar 15–20 kHz.</p>
  <h4>Batas Cakupan</h4><p>Teknik filter matched-Z dan koreksi cramping khusus dibahas pada literatur DSP EQ lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mendasari seluruh rumus koefisien RBJ biquad pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai persamaan s→z sederhana tanpa pre-warping untuk EQ nada tinggi 10–16 kHz sehingga titik kerja bergeser jauh.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Klasik: Butterworth, Chebyshev, dan Elliptic</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bentuk kurva passband, ketajaman lereng transisi, dan respons fase ketiga keluarga filter klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih keluarga filter analog-digital terbaik untuk keperluan audio versus anti-aliasing.</p>
  <h4>Poin bahasan</h4><p>Butterworth (maximally flat di passband, lereng -6*N dB/oktaf); Chebyshev Tipe I (lebih tajam tetapi beriak di passband); Elliptic/Cauer (paling tajam dengan riak di passband dan stopband) (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Lereng asimtotik filter orde N = 6 * N dB/oktaf (atau 20 * N dB/dekade).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Butterworth bila mengutamakan kerataan amplitudo dan perilaku transien halus (misalnya crossover audio dan high-pass mixing). 2. Gunakan Chebyshev atau Elliptic bila memerlukan pemotongan ekstrem dengan orde rendah (misalnya filter anti-aliasing internal). 3. Pecah filter orde tinggi (N ≥ 4) menjadi rangkaian biquad orde 2 seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter high-pass Butterworth orde 4 (24 dB/oktaf) dibangun dari dua biquad seri dengan nilai faktor Q berbeda yaitu Q1 = 0,5412 dan Q2 = 1,3065—bukan dua biquad Q = 0,7071 seri! Latihan: hitung total lereng redaman untuk filter Butterworth orde 3.</p>
  <h4>Batas Cakupan</h4><p>Filter Bessel untuk keteraturan group delay dibahas sebagai catatan pembanding pada literatur referensi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung desain biquad pada Subbab C dan crossover Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk dua filter Butterworth 12 dB/oktaf identik (Q = 0,7071) sambil mengira hasilnya tetap merupakan Butterworth 24 dB/oktaf (-3 dB di fc, padahal menjadi -6 dB yaitu Linkwitz-Riley).</p>
  </details>
  <details>
  <summary><h3>C. Filter Biquad dan Rumus Koefisien RBJ</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan implementasi universal filter orde dua (Low-Pass, High-Pass, Band-Pass, Notch) berbasis Audio EQ Cookbook.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lima koefisien biquad ter-normalisasi dari parameter fc, Q, dan dBgain.</p>
  <h4>Poin bahasan</h4><p>Variabel bantu omega0 = 2*pi*fc/fs, cos_w0, sin_w0, dan alpha = sin_w0 / (2*Q); pembagian semua koefisien dengan a0 (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Low-pass RBJ: b0 = (1-cos_w0)/2, b1 = 1-cos_w0, b2 = b0, a0 = 1+alpha, a1 = -2*cos_w0, a2 = 1-alpha.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung sudut digital omega0 dari fc dan fs. 2. Hitung alpha dari nilai Q. 3. Evaluasi koefisien b0, b1, b2, a0, a1, a2 sesuai tipe filter. 4. Bagi keenam angka dengan a0 sebelum dimasukkan ke loop pemrosesan sampel TDF-II.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Low-Pass di fc = 1.000 Hz, fs = 48.000 Hz, dan Q = 0,7071: omega0 = 0,1309 rad, sin_w0 = 0,1305, cos_w0 = 0,9914, alpha = 0,0923. Setelah dibagi a0 = 1,0923, diperoleh filter stabil berlereng -12 dB/oktaf. Latihan: sebutkan nilai koefisien b1 untuk filter High-Pass RBJ dibandingkan Low-Pass.</p>
  <h4>Batas Cakupan</h4><p>Koefisien EQ Peaking dan Shelving dibahas lebih khusus di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok kerja utama seluruh equalizer dan crossover IIR pada Bab 7 hingga Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi koefisien b dan a dengan a0 sehingga penguatan filter meleset drastis.</p>
  </details>
  <details>
  <summary><h3>D. State-Variable Filter (SVF) untuk Modulasi Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif topologi filter yang menghasilkan keluaran low-pass, band-pass, dan high-pass secara bersamaan serta sangat tahan modulasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan zero-delay feedback (ZDF) / Topology-Preserving Transform (TPT) SVF pada synthesizer.</p>
  <h4>Poin bahasan</h4><p>Kontrol ortogonal antara frekuensi potong (g = tan(pi*fc/fs)) dan resonansi (k = 1/Q); keluaran simultan LP, BP, dan HP; stabilitas unggul saat frekuensi disapu dengan LFO/envelope (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada TPT SVF: g = tan(pi * fc / fs), k = 1 / Q, a1 = 1 / (1 + g*(g + k)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan dua variabel integrator ic1eq dan ic2eq. 2. Perbarui nilai g dan k setiap kali parameter berubah. 3. Hitung v3, v1 (band-pass), dan v2 (low-pass) memakai rumus TPT bebas delay umpan balik. 4. Ambil keluaran HP sebagai x - k*v1 - v2.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain synthesizer memutar knob cutoff dari 100 Hz ke 10 kHz secara cepat dengan resonansi tinggi, biquad TDF-II kadang berderak akibat ketidakcocokan transisi status, sedangkan TPT SVF meluncur sangat mulus tanpa meledak. Latihan: sebutkan mengapa kontrol frekuensi dan Q pada SVF lebih alami untuk modulasi audio dibanding biquad biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan integrasi non-linear saturasi di dalam loop ladder Moog 4-kutub.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan topologi filter real-time setelah TDF-II (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Euler SVF klasik tanpa koreksi TPT pada frekuensi tinggi dekat Nyquist sehingga filter berosilasi liar.</p>
  </details>
  <details>
  <summary><h3>E. Filter Ladder, One-Pole, dan DC Blocker</h3></summary>
  <p><strong>Catatan:</strong> Membahas filter orde satu sederhana yang paling sering dipakai untuk pembersihan DC offset dan penghalusan parameter knob.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan DC blocker dan parameter smoothing filter orde satu dalam beberapa baris kode.</p>
  <h4>Poin bahasan</h4><p>DC blocker: y[n] = x[n] - x[n-1] + R * y[n-1] (R ≈ 0,995 pada 48 kHz); filter one-pole smoothing untuk mencegah zipper noise saat menggeser gain atau pan (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik -3 dB DC blocker ≈ (1 - R) * fs / (2 * pi); dengan R = 0,995 di 48 kHz, fc ≈ 38 Hz (atau R = 0,997 → 23 Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan DC blocker pada keluaran prosesor distorsi asimetris untuk membuang pergeseran arus searah. 2. Untuk menghindari zipper noise saat slider volume berubah, lewati nilai target volume melalui filter one-pole sebelum mengalikan sampel audio. 3. Pilih konstanta waktu smoothing sekitar 5–20 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman atau efek saturasi asimetris, sinyal dapat menggeser titik nol sebesar +0,05 sehingga memotong ruang kepala headroom. Pemasangan DC blocker R = 0,997 pada 48 kHz meniadakan pergeseran 0 Hz sambil menjaga energi bass 40 Hz tetap utuh. Latihan: hitung frekuensi potong R = 0,998 pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan penghilangan hum 50/60 Hz menggunakan notch tajam dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian teori filter IIR dasar sebelum aplikasi Equalizer di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang R = 1,0000 pada DC blocker sehingga akumulator tidak pernah meluruh dan menyimpan offset selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Desain Equalizer: Parametrik, Shelving, dan Grafik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori filter biquad dan FIR menjadi alat pembentuk warna suara profesional yang dipakai setiap hari di studio audio.</p>
  <details>
  <summary><h3>A. EQ Parametrik (Bell/Peaking) dan Faktor Q</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hubungan antara penguatan dB, frekuensi pusat, lebar pita dalam oktaf, dan faktor Q pada filter peaking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi lebar pita oktaf (BW) menjadi nilai Q dan menghitung koefisien peaking biquad.</p>
  <h4>Poin bahasan</h4><p>Peaking EQ memakai faktor A = 10^(dBgain/40); perbedaan constant-Q (lebar pita tetap) versus proportional-Q (Q menyempit saat gain naik, khas konsol analog) (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Q ≈ akar(2^BW) / (2^BW - 1); contoh BW = 1 oktaf → Q ≈ 1,414; BW = 1/3 oktaf → Q ≈ 4,318.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi pusat fc, gain (dB), dan lebar pita BW (oktaf). 2. Konversi BW menjadi Q bila perangkat lunak meminta Q. 3. Hitung A = 10^(dBgain/40) untuk rumus RBJ peaking EQ. 4. Pada pemotongan resonansi ganggu, pakai Q sempit (4–10); pada penguatan musikal luas, pakai Q lebar (0,5–1,5).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meredam dengung kotak di 320 Hz sebesar -4 dB selebar 1/2 oktaf, gunakan Q ≈ 2,87. Sebaliknya, mengangkat kejernihan udara vokal di 10 kHz sebesar +2 dB sebaiknya memakai lebar 2 oktaf (Q ≈ 0,67) agar terdengar lembut. Latihan: hitung nilai Q untuk lebar pita 2/3 oktaf.</p>
  <h4>Batas Cakupan</h4><p>Strategi estetika EQ untuk tiap instrumen musik dibahas lebih lengkap di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus biquad Bab 6 langsung ke struktur prosesor EQ parametrik.</p>
  <h4>Kesalahan umum</h4><p>Memakai Q = 10 untuk mengangkat frekuensi +8 dB pada vokal sehingga suara terdengar seperti bunyi peluit resonan tajam.</p>
  </details>
  <details>
  <summary><h3>B. Filter Low-Shelf dan High-Shelf</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perancangan filter penyesuaian nada rendah dan nada tinggi secara landai seperti kontrol bass/treble.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kemiringan slope (S) versus Q pada filter shelving RBJ dan mengatur titik transisinya.</p>
  <h4>Poin bahasan</h4><p>Low-shelf mengubah seluruh energi di bawah frekuensi transisi; high-shelf mengubah energi di atas frekuensi transisi; titik frekuensi fc berada tepat pada separuh perubahan gain dB (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor A = 10^(dBgain/40); alpha shelving = (sin_w0/2) * akar((A + 1/A)*(1/S - 1) + 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis shelf (low atau high), frekuensi sudut fc, dBgain, dan slope S (nilai S = 1 menghasilkan lereng curam terhalus tanpa overshoot). 2. Hitung variabel A dan alpha. 3. Evaluasi koefisien biquad shelving dan normalisasi dengan a0. 4. Uji kurva respons agar tidak terjadi cekungan tak diinginkan tepat di dekat fc.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengangkat high-shelf +2,5 dB pada 8 kHz dengan S = 1 memberikan kilau udara lembut hingga 20 kHz dengan nilai +1,25 dB tepat di titik 8 kHz. Bila S diperbesar melebihi 1, akan muncul sedikit cekungan tepat di bawah 8 kHz mirip karakter EQ tabung klasik. Latihan: sebutkan perbedaan antara low-shelf -6 dB pada 100 Hz dibandingkan high-pass 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Desain tilt EQ satu-knob merupakan kombinasi low-shelf dan high-shelf berlawanan tanda.</p>
  <h4>Keterkaitan</h4><p>Menjadi elemen penyusun EQ master dan kontrol nada konsumen.</p>
  <h4>Kesalahan umum</h4><p>Memasang high-shelf +6 dB pada 12 kHz tanpa memperhatikan kenaikan true peak di atas batas 0 dBTP.</p>
  </details>
  <details>
  <summary><h3>C. EQ Grafik (Graphic EQ) dan Interaksi Antar-Band</h3></summary>
  <p><strong>Catatan:</strong> Membahas arsitektur EQ 10-band oktaf dan 31-band 1/3-oktaf serta masalah penjumlahan riak antar-pita bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan susunan seri (cascade) versus paralel pada implementasi graphic EQ.</p>
  <h4>Poin bahasan</h4><p>Frekuensi pusat standar ISO 1/3-oktaf (20 Hz hingga 20 kHz); interaksi fasa dan riak (ripple) saat dua pita berdekatan dinaikkan bersama dalam susunan seri; koreksi bobot Q proporsional (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi pusat ISO 1/3-oktaf = 2^(1/3) ≈ 1,2599.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai Q sekitar 4,318 untuk pita 1/3-oktaf (atau 1,414 untuk 1 oktaf). 2. Bandingkan hasil grafik ketika dua pita bersebelahan dinaikkan +6 dB sekaligus; dalam susunan seri kedua kurva saling menjumlah menjadi lebih dari +6 dB. 3. Sesuaikan lebar pita Q atau gunakan algoritma de-cramping/least-squares fitting bila menginginkan respons mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem tata suara panggung, menaikkan slider 1 kHz dan 1,25 kHz sama-sama +6 dB pada graphic EQ seri murah bisa menghasilkan puncak +9 dB di antara keduanya akibat tumpang-tindih pita. Latihan: hitung tiga frekuensi pusat berurutan di atas 1.000 Hz pada sistem 1/3-oktaf.</p>
  <h4>Batas Cakupan</h4><p>Penerapan kalibrasi ruang akustik PA dibahas pada literatur sound engineering panggung.</p>
  <h4>Keterkaitan</h4><p>Meneruskan teori filter paralel dan seri dari Bab 2 ke perangkat EQ praktis.</p>
  <h4>Kesalahan umum</h4><p>Menarik seluruh slider graphic EQ naik membentuk huruf U ekstrem alih-alih memotong frekuensi tengah yang terlalu dominan.</p>
  </details>
  <details>
  <summary><h3>D. EQ Dinamis (Dynamic EQ)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan filter EQ parametrik dengan detektor level kompresor agar penguatan atau pemotongan hanya aktif saat frekuensi melampaui ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur deteksi sidechain band-pass untuk mengendalikan frekuensi resonan secara adaptif.</p>
  <h4>Poin bahasan</h4><p>Detektor amplop RMS/peak yang membaca pita sempit target; perubahan parameter dBgain secara dinamis tiap blok/sampel; lebih transparan daripada EQ statis pada vokal atau gitar akustik (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain dinamis (dB) = fungsi_kompresor(level_pita_fc - threshold, ratio).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan pita frekuensi bermasalah (misalnya resonansi 350 Hz atau desis sibilance 6 kHz). 2. Salin sinyal ke jalur detektor sidechain yang difilter band-pass tepat pada frekuensi tersebut. 3. Hitung pengurangan gain berdasarkan ambang, rasio, attack, dan release. 4. Perbarui koefisien filter peaking utama secara halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman vokal pop, huruf 's' tajam di 6,5 kHz hanya muncul sesekali. EQ statis -5 dB di 6,5 kHz akan membuat seluruh vokal terdengar redup, sedangkan Dynamic EQ hanya memotong -5 dB tepat saat bunyi 's' melampaui ambang -18 dBFS. Latihan: bedakan cara kerja Dynamic EQ satu pita dibandingkan multiband compressor (Bab 12).</p>
  <h4>Batas Cakupan</h4><p>Algoritma detektor amplop attack/release dijabarkan penuh pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bab filter statis (Bab 6–7) menuju dunia prosesor dinamika (Bab 10–12).</p>
  <h4>Kesalahan umum</h4><p>Mengatur attack terlalu lambat pada dynamic EQ de-esser sehingga konsonan 's' tajam tetap lolos di awal suku kata.</p>
  </details>
  <details>
  <summary><h3>E. EQ Linear-Phase versus Minimum-Phase dalam Praktik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kembali teori fase Bab 4 untuk pengambilan keputusan desain EQ pada mixing dan mastering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan mode EQ yang optimal untuk empat skenario audio berbeda.</p>
  <h4>Poin bahasan</h4><p>Minimum-phase: nol latensi tambahan, bebas pre-ringing, sangat responsif untuk drum dan mixing; Linear-phase: menjaga fase antarkanal paralel dan Mid-Side tetap selaras, namun menambah latensi dan risiko pre-ringing bass (Katz, 2015; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: gunakan minimum-phase sebagai default; beralih ke linear-phase hanya bila pergeseran fase terbukti merusak penjumlahan paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah trek yang di-EQ akan dicampur paralel dengan salinan keringnya (misalnya parallel drum bus atau MS mastering). 2. Jika tidak, gunakan minimum-phase. 3. Jika iya dan terjadi pembatalan fase saat pemotongan tajam, uji linear-phase. 4. Dengarkan khusus bagian bass dan transien snare sebelum memutuskan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melakukan pemotongan EQ Mid-Side pada trek stereo berenergi penuh di 250 Hz, mode minimum-phase kadang menggeser keseimbangan fase antara sinyal Mid dan Side sehingga citra stereo berubah tipis. Mode linear-phase menjaga batas panggung stereo tetap kokoh. Latihan: sebutkan satu kerugian teknis besar jika seluruh kanal proyek DAW diisi plugin EQ linear-phase.</p>
  <h4>Batas Cakupan</h4><p>Otomasi kompensasi latensi plugin (PDC) di dalam DAW diuraikan pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke filter pembersih derau dan notch di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode linear-phase untuk semua trek secara membabi buta sehingga latensi pemantauan rekaman melompat ratusan milidetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Filter Khusus: Notch, Comb, dan Filter Pembersih Derau</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas filter berfokus khusus untuk membuang dengung listrik, nada umpan balik mikrofon, serta pengurangan derau spektral dasar.</p>
  <details>
  <summary><h3>A. Notch Filter dan Pengurangan Hum 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter tolak-pita sangat sempit untuk menghapus dengung jala-jala listrik beserta harmoniknya tanpa merusak warna audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun rangkaian filter notch kaskade pada 50 Hz, 100 Hz, dan 150 Hz (standar PLN Indonesia).</p>
  <h4>Poin bahasan</h4><p>Notch filter meletakkan pasangan zero tepat di lingkaran satuan pada frekuensi fc dan pole di dekatnya (jari-jari r mendekati 1); lebar takik diatur oleh Q (Zölzer, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>H(z) = (1 - 2*cos(omega0)*z^-1 + z^-2) / (1 - 2*r*cos(omega0)*z^-1 + r^2*z^-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Analisis spektrum sinyal derau untuk memastikan frekuensi fundamental hum (50 Hz di Indonesia, 60 Hz di Amerika) dan harmoniknya (100, 150, 200 Hz). 2. Pasang notch filter ber-Q tinggi (15–30) tepat di masing-masing puncak harmonik. 3. Pastikan tidak menumpuk terlalu banyak notch di atas 400 Hz agar suara manusia tidak terasa kosong. 4. Uji hasil dibandingkan rekaman asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekaman wawancara yang terkontaminasi hum transformator 50 Hz dan harmonik 100/150 Hz dapat dibersihkan drastis menggunakan tiga notch ber-Q = 25. Energi gitar bass di 60–90 Hz tetap terjaga utuh karena pita potong sangat sempit. Latihan: hitung frekuensi sudut omega0 untuk notch 50 Hz pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan grounding loop fisik saat perekaman merupakan ranah perangkat keras studio (Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung analisis letak zero lingkaran satuan dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan high-pass 200 Hz untuk membuang hum 50 Hz sehingga membuat suara pembicara kehilangan seluruh kehangatan alaminya.</p>
  </details>
  <details>
  <summary><h3>B. Filter Comb Feedforward dan Feedback</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis struktur filter tunda sederhana yang menghasilkan puncak dan lembah resonan periodik di seluruh spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan respons comb filter feedforward (FIR) dari feedback (IIR).</p>
  <h4>Poin bahasan</h4><p>Feedforward comb: y[n] = x[n] + g * x[n-D] (menghasilkan takik tajam); Feedback comb: y[n] = x[n] + g * y[n-D] (menghasilkan puncak resonansi harmonis dengan syarat |g| kurang dari 1) (Zölzer, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak frekuensi puncak/lembah = fs / D (Hz); untuk feedback comb, waktu meluruh -60 dB (RT60) ≈ -3 * (D/fs) / log10(|g|).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih panjang tunda D dalam sampel sesuai jarak frekuensi resonansi yang diinginkan. 2. Gunakan feedforward untuk efek flanger atau notch harmonik. 3. Gunakan feedback dengan |g| kurang dari 1 untuk mensintesis resonansi dawai (Karplus-Strong) atau jaringan reverb Schroeder. 4. Pastikan g tidak mendekati atau melampaui 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fs = 48.000 Hz dengan delay D = 480 sampel (10 ms) dan g = 0,7 pada feedback comb, muncul deretan puncak resonan setiap 100 Hz (100, 200, 300, ...) yang meluruh sekitar 0,19 detik hingga -60 dB. Latihan: hitung nilai RT60 bila g dinaikkan menjadi 0,9 pada D = 480 sampel.</p>
  <h4>Batas Cakupan</h4><p>Integrasi parallel comb filters ke dalam struktur reverb dibahas lengkap pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memperluas pemahaman pembatalan fase (Bab 4) menjadi elemen sintesis efek kreatif.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan umpan balik feedback comb g = 1,02 sehingga keluaran berosilasi keras melebihi 0 dBFS dalam sekejap.</p>
  </details>
  <details>
  <summary><h3>C. Filter De-Rumble, Sub-Sonic, dan Koreksi DC</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah standar pembersihan frekuensi sangat rendah yang memakan headroom dan mengganggu detektor kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih titik potong high-pass yang bersih tanpa menipiskan suara fundamental instrumen.</p>
  <h4>Poin bahasan</h4><p>Energi sub-sonik (di bawah 20–30 Hz) dari getaran lantai, AC, dan letupan mikrofon plosif; penurunan headroom digital dan efek pemompaan tak diinginkan pada kompresor bus (Katz, 2015; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Target batas aman sub-sonic umum: high-pass 20–30 Hz (12–24 dB/oktaf) untuk bus master, 60–100 Hz untuk vokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa spektrum sub-30 Hz pada penganalisis FFT. 2. Pasang high-pass filter 20–30 Hz untuk membersihkan gemuruh non-musikal di seluruh proyek. 3. Sesuaikan titik potong naik (misalnya 80 Hz) untuk sumber vokal atau gitar ritme yang tidak punya informasi bass penting. 4. Perhatikan agar true peak tidak malah melonjak akibat pergeseran fase filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman podcast outdoor, embusan angin berenergi besar di 15 Hz membuat jarum peak meter menyentuh -1 dBFS padahal suara pembicara hanya -12 dBFS. Pemasangan high-pass 80 Hz mengembalikan 10 dB headroom seketika. Latihan: sebutkan dampak energi sub-sonik terhadap kerja kompresor di belakangnya.</p>
  <h4>Batas Cakupan</h4><p>Penanganan bunyi angin ekstrem berbasis machine learning di luar fokus bab filter klasik.</p>
  <h4>Keterkaitan</h4><p>Bekerja berdampingan dengan DC blocker (Bab 6) sebagai tahap higienisasi sinyal sebelum dinamika (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memasang high-pass 48 dB/oktaf tepat di 80 Hz pada trek kick drum sehingga fondasi sub-bass 50 Hz lenyap.</p>
  </details>
  <details>
  <summary><h3>D. Pengurangan Derau Spektral (Spectral Subtraction)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode berbasis STFT untuk mengurangi desis latar tunak (hiss, kipas komputer, AC) berdasarkan profil noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur estimasi profil noise, pengurangan magnitudo, dan pencegahan artefak musical noise.</p>
  <h4>Poin bahasan</h4><p>STFT jendela tumpang-tindih; pengambilan profil noise dari bagian sunyi; pengurangan besaran spektrum dengan faktor over-subtraction dan spectral floor; risiko musical noise (artefak bunyi gelembung air) (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>|Y[k]| = max(|X[k]| - alpha * |N[k]|, beta * |X[k]|); fase tetap memakai arg(X[k]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil potongan 0,5–2 detik rekaman yang hanya berisi derau latar untuk menghitung spektrum rata-rata |N[k]|. 2. Hitung STFT seluruh sinyal. 3. Kurangi tiap bin frekuensi dengan alpha*|N[k]| namun jangan sampai turun di bawah lantai spectral floor beta*|X[k]| (misalnya 0,05–0,1). 4. Kembalikan ke domain waktu dengan ISTFT dan overlap-add.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menurunkan desis kipas AC sebesar 18 dB sekaligus dengan alpha terlalu tinggi dan tanpa spectral floor, muncul bunyi gemericik logam (musical noise) di sela kata. Membatasi reduksi maksimal 6–9 dB dan memakai spectral floor menjaga hasil tetap alami. Latihan: mengapa dua langkah reduksi ringan (-6 dB + -6 dB) sering terdengar lebih bersih daripada satu langkah -12 dB?</p>
  <h4>Batas Cakupan</h4><p>Metode denoising berbasis jaringan saraf tiruan modern tidak dibahas dalam bab DSP klasik ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan transformasi STFT (Bab 17) dengan aplikasi perbaikan kualitas audio nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sampel napas atau dengung pintu di bagian profil noise sehingga filter salah ikut membuang suara pembicara.</p>
  </details>
  <details>
  <summary><h3>E. Filter Adaptif LMS untuk Pembatalan Gema (Echo Cancellation)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan konsep filter FIR adaptif yang memperbarui koefisiennya sendiri tiap sampel guna menghapus kebocoran gema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan pembaruan bobot algoritma Least Mean Squares (LMS).</p>
  <h4>Poin bahasan</h4><p>Filter adaptif dua masukan (sinyal referensi dan sinyal error mikrofon); algoritma LMS meminimalkan galat kuadrat rata-rata; peran parameter ukuran langkah mu (step size) terhadap kecepatan konvergensi dan kestabilan (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>e[n] = d[n] - y[n]; w[n+1] = w[n] + mu * e[n] * x[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan sinyal referensi jauh x[n] (misalnya suara speaker lawan bicara) dan sinyal mikrofon lokal d[n]. 2. Hitung perkiraan gema y[n] menggunakan filter FIR adaptif w[n]. 3. Hitung sisa error bersih e[n] = d[n] - y[n]. 4. Perbarui bobot w[n] searah gradien error dengan langkah kecil mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konferensi video tanpa headphone, suara lawan bicara dari speaker masuk kembali ke mikrofon. Filter adaptif LMS (atau Normalized LMS) mempelajari jalur pantul ruangan dalam hitungan detik sehingga lawan bicara tidak lagi mendengar gemanya sendiri. Latihan: jelaskan apa yang terjadi jika nilai step size mu dipilih terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Implementasi detektor double-talk pada sistem VoIP produksi dibahas di dokumentasi WebRTC.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian bab filter linier/adaptif sebelum beralih ke crossover di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan koefisien LMS tetap belajar secara agresif saat pengguna lokal dan lawan bicara sama-sama berbicara keras (double-talk).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Crossover Audio: Pembagian Pita Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara memecah sinyal spektrum penuh menjadi pita bass, mid, dan treble agar dapat diproses terpisah (multiband compressor) atau dikirim ke pengemudi speaker (woofer/tweeter).</p>
  <details>
  <summary><h3>A. Filter Crossover Butterworth vs Linkwitz-Riley</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku penjumlahan daya dan magnitudo dua jalur crossover pada titik frekuensi silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa Linkwitz-Riley 24 dB/oktaf (LR4) menjadi standar utama sistem tata suara dan multiband.</p>
  <h4>Poin bahasan</h4><p>Crossover Butterworth orde 1/3 memberikan penjumlahan daya konstan (+3 dB di titik silang bila in-phase); Linkwitz-Riley orde 2/4 (dua Butterworth seri) menghasilkan -6 dB di fc sehingga penjumlahannya tepat rata 0 dB (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>LR4 = dua filter Butterworth orde 2 (Q = 0,7071) dirangkai seri; pada fc masing-masing bernilai -6,02 dB (amplitudo 0,5), penjumlahan = 0,5 + 0,5 = 1,0 (0 dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi silang fc (misalnya 2.000 Hz untuk 2-way atau 250 Hz dan 3.000 Hz untuk 3-way). 2. Pasang rangkaian LP dan HP Linkwitz-Riley orde 4. 3. Jumlahkan kedua keluaran tanpa efek tambahan dan pastikan kurva total benar-benar rata di 0 dB. 4. Periksa polaritas pada LR2 (orde 2 perlu membalik polaritas salah satu jalur).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem crossover speaker dua arah di 2 kHz, penggunaan LR2 tanpa membalik polaritas tweeter menimbulkan lembah pembatalan total (-tak hingga dB) tepat di 2 kHz karena beda fase 180 derajat. Pada LR4, beda fase 360 derajat sehingga kedua pengemudi saling memperkuat secara rata. Latihan: sebutkan beda fase antara jalur LP dan HP pada LR4 di frekuensi silang.</p>
  <h4>Batas Cakupan</h4><p>Optimasi keselarasan fisik jarak tweeter dan woofer pada kotak speaker berada di ranah akustik transduser.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan biquad seri (Bab 6) menjadi pembagi pita terapan.</p>
  <h4>Kesalahan umum</h4><p>Memakai dua filter high-pass dan low-pass acak berlereng berbeda dengan mengira penjumlahannya akan kembali rata.</p>
  </details>
  <details>
  <summary><h3>B. Crossover 3-Band dan Kompensasi All-Pass</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masalah tersembunyi ketika satu pita pada crossover 3-band tidak ikut melewati pergeseran fase pemisah pita kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan filter all-pass penyama fase pada pita rendah saat membangun crossover 3-way IIR.</p>
  <h4>Poin bahasan</h4><p>Pada topologi 3-way (f1 rendah, f2 tinggi), sinyal pita Low harus melewati filter all-pass berfrekuensi pusat f2 agar fasenya tetap sejajar dengan pita Mid dan High yang telah melewati persimpangan f2 (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>All-pass kompensasi f2 dibuat dari penjumlahan cabang LP(f2) + HP(f2) dari tipe LR yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan sinyal pada f1 menjadi Low dan Mid+High. 2. Pisahkan Mid+High pada f2 menjadi Mid dan High. 3. Kirim sinyal Low melewati satu blok all-pass yang memiliki respons fase identik dengan persimpangan f2. 4. Jumlahkan Low_compensated + Mid + High dan verifikasi respons magnitudo tetap datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa kompensasi all-pass f2 pada crossover LR4 3-band (200 Hz dan 2.500 Hz), saat ketiga pita dijumlahkan kembali muncul riak gelombang beberapa desibel di sekitar 200 Hz hingga 500 Hz. Menambahkan satu blok all-pass menghilangkan riak tersebut sepenuhnya. Latihan: jelaskan mengapa masalah ini tidak muncul jika pemisahan memakai filter linear-phase FIR.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan crossover lebih dari 4 pita dalam plugin mastering mengikuti logika kompensasi yang sama.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi wajib untuk multiband compressor di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjumlahkan jalur Low dari pemisahan pertama dengan Mid dan High dari pemisahan kedua tanpa kompensasi fase.</p>
  </details>
  <details>
  <summary><h3>C. Crossover Linear-Phase Berbasis Pengurangan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan trik elegan menciptakan crossover linear-phase sempurna hanya dengan menghitung satu filter low-pass.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan jalur high-pass linear-phase secara gratis melalui pengurangan sinyal asli yang ditunda.</p>
  <h4>Poin bahasan</h4><p>H_HP(z) = z^-D - H_LP(z), dengan D = (M - 1) / 2 adalah latensi filter FIR simetris; menjamin penjumlahan H_LP + H_HP tepat sama dengan z^-D tanpa riak sama sekali (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>y_LP = konvolusi(x, h_LP); y_HP = x[n - D] - y_LP[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang satu filter FIR linear-phase low-pass berpanjang ganjil M. 2. Hitung tunda tepat D = (M - 1) / 2 sampel. 3. Tunda sinyal masukan asli sejauh D sampel. 4. Kurangkan hasil low-pass dari sinyal tertunda tersebut untuk memperoleh jalur high-pass komplemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Keuntungan besar teknik ini adalah pemrosesan CPU terpotong separuh untuk tiap pita serta jaminan matematis bahwa saat kedua jalur dijumlahkan kembali tanpa pemrosesan dinamika, sinyal keluar persis bit-identik dengan masukan tertunda. Latihan: hitung nilai tunda D untuk filter FIR 513-tap.</p>
  <h4>Batas Cakupan</h4><p>Risiko pre-ringing linear-phase pada frekuensi rendah tetap berlaku seperti dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan sifat inversi spektral Bab 5 dengan kebutuhan crossover transparan.</p>
  <h4>Kesalahan umum</h4><p>Lupa menunda sinyal masukan asli sejauh D sampel sebelum melakukan pengurangan sehingga menghasilkan comb filtering parah.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Rekonstruksi Sempurna dan Uji Null</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur standar insinyur DSP untuk membuktikan suatu jaringan crossover tidak merusak sinyal asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan null test antara keluaran gabungan crossover terhadap sinyal masukan asli.</p>
  <h4>Poin bahasan</h4><p>Null test: balik polaritas keluaran gabungan dan jumlahkan dengan sinyal masukan terkompensasi latensi; residu di bawah -90 dB (linear-phase) membuktikan rekonstruksi akurat (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Residu(n) = (y_Low[n] + y_Mid[n] + y_High[n]) - x[n - D].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kirim sinyal white noise dan sapuan sinus ke jaringan crossover dalam kondisi bypass dinamika. 2. Jumlahkan seluruh pita keluaran. 3. Bandingkan kurva magnitudo gabungan (syarat datar ±0,05 dB) dan lakukan null test bila memakai mode linear-phase. 4. Catat posisi dan besar riak bila ada kesalahan koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kesalahan satu baris pada nilai Q crossover LR2 langsung terlihat sebagai lubang -15 dB saat kurva gabungan diukur menggunakan white noise dan penganalisis spektrum. Latihan: mengapa null test dengan sinyal asli tidak langsung nol mutlak pada crossover LR4 minimum-phase meski respons magnitudonya datar?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengukuran respons ruangan speaker fisik dibahas di luar buku DSP ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kualitas wajib sebelum masuk ke perancangan prosesor dinamika di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menguji crossover hanya memakai lagu musik biasa tanpa melakukan uji white noise atau sapuan sinus terukur.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari Pengolahan Frekuensi ke Dinamika</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh arsitektur pemrosesan spektral LTI (Bab 1–9) dan memperkenalkan perbedaan mendasar pemrosesan non-linear (Bab 10–16).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pergeseran dari filter statis menuju sistem pengendali gain otomatis.</p>
  <h4>Poin bahasan</h4><p>Prosesor LTI (filter, EQ, crossover) mengubah amplitudo/fase berdasarkan frekuensi tanpa bergantung volume masukan; prosesor dinamika (kompresor, limiter, gate) mengubah gain berdasarkan amplop amplitudo masukan dari waktu ke waktu (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Model sistem dinamika umum: y[n] = g[n] * x[n], di mana gain g[n] merupakan fungsi non-linear dari amplop masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh pemahaman respons frekuensi, stabilitas pole-zero, fase, dan crossover telah dikuasai. 2. Persiapkan diri memasuki sistem non-linear berbasis deteksi level (dBFS) dan konstanta waktu attack/release. 3. Pahami munculnya harmonik baru akibat perubahan gain cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah filter high-pass 80 Hz akan selalu memotong energi 40 Hz sama besar baik pada bisikan -40 dBFS maupun teriakan -2 dBFS. Sebaliknya, kompresor membiarkan bisikan utuh dan hanya menekan teriakan di atas ambang. Latihan: sebutkan satu alasan mengapa prosesor dinamika selalu memicu generasi harmonik baru jika waktu release diatur terlalu singkat.</p>
  <h4>Batas Cakupan</h4><p>Prinsip estetika penggunaan kompresor saat mixing dibahas pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama Buku 29 dan membuka bab dinamika audio di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva transfer kompresor dapat dimodelkan memakai fungsi alih H(z) tunggal seperti filter linear.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Deteksi Amplop dan Dasar Dinamika Audio</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jantung seluruh prosesor dinamika (kompresor, limiter, gate, expander): konversi domain linear ke dB, detektor peak vs RMS, serta konstanta waktu balistik attack dan release.</p>
  <details>
  <summary><h3>A. Konversi Skala Linear ke Logaritmik (dBFS) yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah amplitudo sampel linear menjadi desibel untuk evaluasi ambang (threshold) dan kurva transfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari galat log10(0) = -tak hingga dalam perhitungan dB real-time.</p>
  <h4>Poin bahasan</h4><p>Rumus 20*log10(|x|) untuk amplitudo; batas lantai derau kecil epsilon (misalnya 1e-12 setara -240 dB atau 1e-6 setara -120 dB) mencegah nilai NaN/-inf (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>L_dB = 20 * log10(max(|x|, epsilon)); konversi balik linear g = 10^(G_dB / 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai mutlak sampel masukan |x[n]|. 2. Batasi minimumnya terhadap konstanta epsilon (misalnya 1e-6). 3. Hitung 20 * log10 untuk mendapatkan level dBFS. 4. Hitung pengurangan gain di domain dB lalu ubah kembali ke skala pengali linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika rekaman berada dalam kondisi hening mutlak x[n] = 0, memanggil log10(0) menghasilkan -inf yang dapat menyebar ke seluruh filter pemulus amplop dan membekukan suara. Memasang max(|x|, 1e-6) menjaga nilai aman di -120 dBFS. Latihan: hitung nilai dBFS untuk sampel linear sebesar 0,25 dan 0,5.</p>
  <h4>Batas Cakupan</h4><p>Skala pembobotan persepsi loudness K-weighting ITU-R BS.1770-5 dibahas di Buku 28 dan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pertama setiap algoritma kompresor pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus kompresor tanpa pengaman epsilon sehingga plugin langsung mati bersuara NaN saat menerima sinyal hening.</p>
  </details>
  <details>
  <summary><h3>B. Detektor Amplop Peak versus RMS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode pengukuran energi sinyal masukan untuk mengendalikan kerja kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan kompresor sebaiknya memakai deteksi peak, RMS, atau hibrida.</p>
  <h4>Poin bahasan</h4><p>Detektor peak mengikuti lonjakan transien sesaat (cepat, cocok untuk limiter/drum control); detektor RMS mengukur rata-rata daya kuadrat dalam jendela waktu (halus, mirip persepsi loudness telinga, cocok untuk vokal/mastering) (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>RMS rekursif one-pole: ms[n] = alpha * ms[n-1] + (1 - alpha) * x[n]^2; RMS[n] = akar(ms[n]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk limiter pelindung puncak, gunakan nilai mutlak |x[n]| langsung. 2. Untuk kompresor vokal atau bus musik yang halus, kuadratkan sampel x[n]^2 lalu lewatkan filter one-pole sebelum diambil akarnya. 3. Sesuaikan ukuran jendela RMS (misalnya 10–100 ms). 4. Uji bagaimana kedua mode merespons tepukan tangan tajam versus nada sinus panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah nada sinus beramplitudo puncak 1,0 (0 dBFS) memiliki nilai RMS 0,707 (-3,01 dBFS). Pada ketukan snare tajam berdurasi singkat, detektor peak langsung melonjak ke 0 dBFS sementara detektor RMS 50 ms mungkin hanya membaca -12 dBFS. Latihan: sebutkan mengapa kompresor RMS cenderung lebih membiarkan serangan awal drum tetap hidup.</p>
  <h4>Batas Cakupan</h4><p>Detektor true-peak oversampled 4x dibahas khusus pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menentukan karakter respons awal semua prosesor di Bab 11 hingga Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan detektor RMS jendela lambat pada brickwall limiter sehingga puncak transien lolos menembus 0 dBFS.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Waktu Balistik: Attack dan Release</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan rumus koefisien peluruhan eksponensial untuk mengatur kecepatan reaksi naik dan turun pengurangan gain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien filter one-pole attack dan release dari parameter milidetik.</p>
  <h4>Poin bahasan</h4><p>Definisi konstanta waktu RC: waktu mencapai 63,2% (1 - 1/e) atau 10%→90% (konstanta 2,2); nilai koefisien terpisah untuk kondisi naik (attack) dan turun (release) (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha = exp(-1 / (tau_detik * fs)), dengan tau biasanya didefinisikan sebagai tau_ms / 1.000.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah waktu attack dan release dari milidetik ke detik. 2. Hitung alpha_att dan alpha_rel menggunakan fungsi eksponensial negatif. 3. Pada setiap sampel, jika level masuk melebihi status sebelumnya gunakan alpha_att; jika lebih kecil gunakan alpha_rel. 4. Perhatikan perbedaan perhitungan di domain linear versus domain dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fs = 48.000 Hz, waktu attack 10 ms (0,01 s) menghasilkan alpha_att = exp(-1 / 480) ≈ 0,99792. Waktu release 100 ms (0,1 s) menghasilkan alpha_rel = exp(-1 / 4.800) ≈ 0,99979. Latihan: hitung alpha untuk release 200 ms pada fs = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Desain program-dependent release (dual stage) diulas lebih jauh pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh kompresor, limiter, gate, dan expander (Bab 11–13).</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien attack terlalu tinggi mendekati nol akibat salah mengira angka milidetik sebagai detik.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Branching vs Decoupled Peak Detector</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua struktur penempatan pemulus waktu (gain computer sebelum vs sesudah smoothing) dalam kode DSP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan arsitektur decoupled smoothed peak detector (Giannoulis dkk.) untuk menghindari artefak.</p>
  <h4>Poin bahasan</h4><p>Penempatan pengurangan gain di domain logaritmik (gain computer) diikuti pemulusan bercabang (attack/release) menghasilkan peluruhan eksponensial dB yang lebih konsisten musikal dibandingkan smoothing di domain linear (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>y_rel[n] = max(x_target[n], alpha_rel * y_rel[n-1] + (1-alpha_rel)*x_target[n]); smoothing terpadu: y[n] = alpha_att * y[n-1] + (1-alpha_att) * y_rel[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi level sinyal detektor menjadi dB. 2. Lewatkan ke kurva transfer statis (threshold, ratio, knee) untuk menghitung target pengurangan gain (GR dalam dB). 3. Haluskan angka GR tersebut dengan detektor decoupled attack dan release. 4. Ubah GR kembali ke pengali linear untuk dikalikan ke sinyal audio.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan smoothing di domain dB membuat waktu pemulihan kompresor terasa seragam secara pendengaran baik saat meredam -3 dB maupun -15 dB. Sebaliknya, smoothing mentah di domain tegangan linear terasa lambat di bagian awal lalu tiba-tiba lepas di akhir. Latihan: sebutkan perbedaan sifat feed-forward dan feed-back pada lokasi pengambilan sinyal detektor.</p>
  <h4>Batas Cakupan</h4><p>Model sirkuit analog opto-elektronik (LA-2A) yang bergantung riwayat cahaya tidak diulas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola arsitektur acuan untuk kode kompresor di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung target gain mentah tanpa smoothing sehingga terjadi bunyi kretek/distorsi intermodulasi pada setiap puncak gelombang.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Gain Modulation dan Riak Amplop</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa waktu attack/release ultra-cepat dapat mengubah bentuk siklus gelombang frekuensi rendah dan menimbulkan distorsi harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas waktu release minimum agar sinyal bass 50 Hz tidak mengalami distorsi berat.</p>
  <h4>Poin bahasan</h4><p>Modulasi gain yang mengikuti setengah siklus gelombang bass mengubah bentuk sinus menjadi terpotong; timbul harmonik ganjil (terutama ke-3) yang terdengar serak; solusi berupa hold time atau memperlambat release (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Periode satu siklus T = 1 / f; misalnya pada 50 Hz, T = 20 ms (setengah siklus 10 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali frekuensi terendah dominan pada sinyal input. 2. Pastikan waktu release lebih panjang dari beberapa periode gelombang bass jika tidak menginginkan efek saturasi. 3. Uji pada gelombang sinus uji 60 Hz sambil memantau harmonik di penganalisis spektrum. 4. Gunakan mode auto-release atau high-pass pada sidechain bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang kompresor rasio 10:1 dengan attack 0,1 ms dan release 5 ms pada trek gitar bass akan membuat gain bergerak naik-turun di setiap puncak dan lembah gelombang 50 Hz, memicu distorsi kasar. Menaikkan release ke 80 ms langsung membersihkan nada bass. Latihan: hitung panjang periode satu siklus nada bass rendah E1 (41,2 Hz).</p>
  <h4>Batas Cakupan</h4><p>Saturasi harmonik yang memang disengaja dibahas sebagai topik kreatif pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar ke arsitektur lengkap Kompresor dan Limiter di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu release tercepat 1 ms selalu memberikan kontrol dinamika paling transparan untuk semua instrumen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Arsitektur Kompresor Dinamika dan Kurva Transfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah keseluruhan blok kompresor: threshold, ratio, soft/hard knee, make-up gain, linked stereo, dan sidechain filtering.</p>
  <details>
  <summary><h3>A. Kurva Transfer Statis: Threshold, Ratio, dan Hard Knee</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan persamaan pemetaan level masukan ke level keluaran di atas ambang kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar pengurangan gain (GR) untuk sembarang input, threshold, dan rasio.</p>
  <h4>Poin bahasan</h4><p>Threshold T (dBFS); rasio R:1 (misalnya 4:1 berarti tiap kenaikan 4 dB input di atas T hanya menghasilkan 1 dB kenaikan output); hard knee memiliki sudut patah tegas di titik T (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x_dB lebih dari T: y_dB = T + (x_dB - T) / R; GR = y_dB - x_dB = (x_dB - T) * (1/R - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan threshold T (misalnya -18 dBFS) dan rasio R (misalnya 4:1). 2. Evaluasi level sinyal masuk x_dB. 3. Jika x_dB ≤ T, GR = 0 dB. 4. Jika x_dB lebih dari T, hitung y_dB dan nilai negatif GR = y_dB - x_dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Input -10 dBFS masuk ke kompresor dengan T = -18 dBFS dan R = 4:1. Kelebihan di atas ambang adalah 8 dB; dibagi 4 menjadi 2 dB. Maka keluaran menjadi -18 + 2 = -16 dBFS, sehingga GR = -6 dB. Latihan: hitung output dBFS dan GR bila input -6 dBFS, T = -12 dBFS, dan R = 3:1.</p>
  <h4>Batas Cakupan</h4><p>Karakter kompresor opto/VCA/FET analog klasik dibahas dari sisi konsep perilaku saja.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil detektor amplop Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio 4:1 berarti volume seluruh lagu otomatis dibagi empat.</p>
  </details>
  <details>
  <summary><h3>B. Soft Knee dan Transisi Kurva Halus</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan interpolasi polinomial kuadratik di sekitar threshold agar kompresi masuk secara bertahap dan lebih transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan persamaan soft knee selebar W desibel.</p>
  <h4>Poin bahasan</h4><p>Lebar knee W (dB), biasanya 3–12 dB; kurva kuadratik menjembatani daerah rasio 1:1 menuju R:1 tepat antara T - W/2 dan T + W/2 (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rentang |x_dB - T| ≤ W/2: y_dB = x_dB + (1/R - 1) * (x_dB - T + W/2)^2 / (2 * W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan lebar knee W dalam dB (misalnya 6 dB). 2. Jika x_dB kurang dari T - W/2, output = input. 3. Jika x_dB berada di zona transisi, gunakan rumus kuadratik halus. 4. Jika x_dB lebih dari T + W/2, gunakan rumus hard knee penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = -18 dBFS, R = 4:1, dan W = 6 dB, kompresi mulai aktif lembut di -21 dBFS dan mencapai rasio 4:1 penuh di -15 dBFS. Tepat di -18 dBFS, pengurangan gain sudah sekitar -1,125 dB sehingga terasa lebih luwes pada vokal balada. Latihan: hitung posisi batas bawah dan atas zona transisi jika T = -20 dBFS dan W = 8 dB.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi persepsi estetis hard vs soft knee pada genre musik tertentu dibahas pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi gain computer dari Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memasang soft knee sangat lebar pada brickwall limiter sehingga puncak ekstrem sempat lewat di atas batas aman.</p>
  </details>
  <details>
  <summary><h3>C. Make-Up Gain dan Perbandingan Loudness Adil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengompensasi penurunan level akibat kompresi tanpa tertipu bias suara lebih keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kompensasi make-up gain manual atau otomatis dan melakukan uji A/B yang objektif.</p>
  <h4>Poin bahasan</h4><p>Make-up gain mengembalikan energi rata-rata sinyal setelah puncak ditekan; risiko bias persepsi manusia (suara lebih keras selalu terdengar lebih bagus); perbandingan A/B level-matched (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi awal auto make-up: G_auto ≈ -0,5 * (T * (1 - 1/R)) atau disetel berdasarkan selisih Integrated Loudness.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat level puncak dan RMS/LUFS sebelum kompresi. 2. Aktifkan kompresor dan amati rata-rata jarum GR (misalnya -4 dB). 3. Tambahkan make-up gain sekitar +3 hingga +4 dB agar kekerasan rata-rata sejajar dengan versi bypass. 4. Lakukan uji A/B untuk menilai apakah dinamika dan warna suara benar-benar membaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengompres vokal dengan rata-rata GR -5 dB, memberi make-up +10 dB membuat suara terasa jauh lebih hidup padahal sebenarnya hanya lebih keras 5 dB dan berpotensi merusak balans mixing. Latihan: jelaskan mengapa banyak insinyur mastering mematikan tombol auto make-up bawaan plugin.</p>
  <h4>Batas Cakupan</h4><p>Normalisasi akhir distribusi mengikuti ITU-R BS.1770-5 di Bab 13 dan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung pengukuran loudness objektif terhadap kendali dinamika.</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas kompresor tanpa menyamakan loudness sebelum dan sesudah pemrosesan.</p>
  </details>
  <details>
  <summary><h3>D. Stereo Linking dan Pencegahan Pergeseran Citra</h3></summary>
  <p><strong>Catatan:</strong> Membahas mengapa kedua kanal kiri dan kanan harus berbagi satu detektor gain pada pemrosesan stereo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan metode linking max(L, R), rata-rata (L+R)/2, dan unlinked dual-mono.</p>
  <h4>Poin bahasan</h4><p>Stereo link menghitung satu nilai GR bersama dari detektor gabungan agar panggung stereo tidak miring (image shifting) saat salah satu sisi memukul keras (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode maksimum: det = max(|L|, |R|); mode rata-rata: det = 0,5 * (|L| + |R|); mode RMS gabungan: akar(0,5*(L^2 + R^2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk bus stereo atau mastering, aktifkan stereo link 100% agar pukulan tom di sisi kiri tidak ikut menarik suara gitar kanan atau menggeser vokal tengah. 2. Gunakan mode max bila perlindungan puncak ketat diperlukan. 3. Gunakan dual-mono (unlinked) hanya bila kedua kanal berisi dua instrumen berbeda yang berdiri sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lagu stereo, ketika simbal crash keras muncul di sisi kanan tanpa stereo link, kanal kanan langsung ditekan -6 dB sedangkan kanal kiri tetap 0 dB sehingga seluruh posisi vokal seolah bergeser ke kiri sesaat. Latihan: jelaskan kapan linking parsial 50–70% kadang dipakai pada bus mastering.</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan dinamika terpisah kanal Mid dan Side diulas sebagai variasi lanjutan pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat stereo imaging pada semua prosesor dinamika stereo.</p>
  <h4>Kesalahan umum</h4><p>Memproses bus drum stereo dalam mode dua kompresor mono terpisah sehingga pusat kick dan snare goyah.</p>
  </details>
  <details>
  <summary><h3>E. Sidechain Eksternal dan Internal High-Pass Filter</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemisahan jalur audio yang diproses dari jalur sinyal pemicu detektor kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sidechain internal high-pass untuk mencegah pumping bass serta ducking eksternal.</p>
  <h4>Poin bahasan</h4><p>Internal sidechain HPF (biasanya 60–150 Hz) mencegah energi kick/bass memicu kompresi berlebihan pada vokal/gitar; eksternal sidechain (key input) memakai instrumen lain sebagai pemicu ducking (Katz, 2015; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur sinyal: detektor = H_HPF(sinyal_key); sinyal_out = gain(detektor) * sinyal_utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk bus musik agar tetap bernapas saat kick drum memukul, aktifkan sidechain HPF di 90–120 Hz. 2. Untuk efek ducking podcast (musik latar mereda saat narator berbicara), arahkan trek vokal sebagai input key kompresor pada trek musik. 3. Sesuaikan release agar musik kembali naik mulus di sela kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah trek musik latar siniar berada di -16 LUFS dan dipasangi kompresor yang dipicu trek suara host (key input). Tiap kali host berbicara, musik otomatis turun -8 dB dalam 15 ms lalu kembali perlahan dalam 400 ms saat jeda kalimat. Latihan: jelaskan perbedaan prinsip kerja Dynamic EQ (Bab 7) dan sidechain ducking broadband.</p>
  <h4>Batas Cakupan</h4><p>Penerapan artistik efek pumping EDM dibahas dalam Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi de-esser berbasis sidechain band-pass dan prosesor multiband (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa memantau jalur key/sidechain sehingga mengira sinyal audio utama yang difilter high-pass.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Multiband Compressor, Gate, dan Expander</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pemrosesan dinamika ke arah rentang pita terpisah (multiband) dan pemrosesan bagian sinyal pelan (expander/noise gate).</p>
  <details>
  <summary><h3>A. Arsitektur Multiband Compressor</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan jaringan crossover Bab 9 dengan kompresor independen Bab 11 pada tiap pita frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun diagram blok multiband compressor 3-band beserta alasan memilihnya dibanding kompresor broadband.</p>
  <h4>Poin bahasan</h4><p>Pemisahan pita (misalnya Low, Mid, High) dengan crossover Linkwitz-Riley atau linear-phase; parameter T, R, attack, release, dan make-up terpisah tiap pita; mencegah satu instrumen bass memompa pita vokal/simbal (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>y_total[n] = g_Low[n]*x_Low[n] + g_Mid[n]*x_Mid[n] + g_High[n]*x_High[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi sinyal memakai crossover 3-band atau 4-band terverifikasi datar (Bab 9). 2. Pasang detektor dan gain computer independen pada tiap pita. 3. Sesuaikan waktu attack/release sesuai karakter frekuensi (lebih lambat di bass, lebih cepat di treble). 4. Jumlahkan seluruh pita kembali dan lakukan uji keseimbangan tonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sebuah trek gitar bass mendengung sesekali di sekitar 100 Hz, kompresor broadband akan ikut menekan kilau simbal dan vokal secara keseluruhan. Multiband compressor hanya menekan pita 20–180 Hz sebesar -3 dB tanpa menyentuh pita vokal. Latihan: sebutkan dua risiko teknis jika memakai terlalu banyak pita crossover IIR berdekatan.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan multiband sebagai penyelamat campuran yang bermasalah berat diuraikan dalam Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 9 (crossover) dan Bab 11 (kompresor).</p>
  <h4>Kesalahan umum</h4><p>Memasang kompresi berat dengan nilai GR berbeda jauh di tiap pita sehingga keseimbangan tonal musik menjadi tidak alami.</p>
  </details>
  <details>
  <summary><h3>B. De-Esser Berbasis Split-Band vs Broadband</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perancangan prosesor penekan sibilance konsonan 's', 'sh', dan 't' pada rentang 4–10 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara de-esser broadband yang halus dan split-band yang terfokus.</p>
  <h4>Poin bahasan</h4><p>Detektor sidechain band-pass di frekuensi sibilance (biasanya 5–8 kHz); mode split-band hanya menurunkan volume pita atas sementara pita vokal dasar tetap utuh; mode broadband menurunkan seluruh level vokal sesaat (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Detektor: BPF(x) pada fc = 5–8 kHz; split-band menurunkan hanya keluaran HPF/BPF di atas fc.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dengarkan vokal pada mode 'sidechain listen' untuk menemukan pusat desis tajam. 2. Gunakan attack sangat cepat (0,5–2 ms) agar awal huruf 's' langsung tertangkap. 3. Atur threshold hingga hanya bunyi desis yang memicu GR sekitar -3 hingga -6 dB. 4. Bandingkan kejernihan vokal agar tidak terdengar cadel (lisping).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman vokal pop yang terlalu terang, huruf 's' di 6,8 kHz menusuk telinga lewat headphone. Split-band de-esser memangkas energi di atas 4,5 kHz tepat saat sibilance muncul sehingga kehangatan vokal bawah 300 Hz–3 kHz sama sekali tidak terganggu. Latihan: jelaskan gejala pendengaran jika threshold de-esser dipasang terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan antara Dynamic EQ (Bab 7) dan De-Esser split-band terletak pada bentuk filter potongannya.</p>
  <h4>Keterkaitan</h4><p>Merupakan kasus khusus terpopuler dari Bab 11.E dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Memasang rasio dan kedalaman de-esser berlebihan sehingga suara pembicara terdengar seolah memiliki gangguan pelafalan.</p>
  </details>
  <details>
  <summary><h3>C. Noise Gate: Threshold, Hysteresis, Hold, dan Range</h3></summary>
  <p><strong>Catatan:</strong> Membahas prosesor otomatis yang membungkam atau mengecilkan derau latar saat sumber utama sedang diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur parameter hysteresis dan hold time untuk mencegah efek chatter (buka-tutup cepat).</p>
  <h4>Poin bahasan</h4><p>Dual-threshold hysteresis (ambang buka T_open lebih tinggi dari ambang tutup T_close); hold time menahan gerbang tetap terbuka minimal sekian ms; range/floor membatasi kedalaman pemotongan (misalnya -12 dB alih-alih -tak hingga dB) (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat hysteresis: T_open = T_close + H (biasanya selisih H = 3–6 dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur level derau latar (misalnya -48 dBFS) dan level suara minimum pembicara (-30 dBFS). 2. Tetapkan T_open di sekitar -36 dBFS dan T_close di -42 dBFS. 3. Tambahkan attack super cepat (1 ms), hold 100–200 ms, dan release 200–400 ms. 4. Batasi range -12 hingga -18 dB agar keheningan antar kalimat tidak terdengar seperti putus total.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman drum akustik, mikrofon tom menangkap bunyi bocoran simbal. Noise gate dengan hysteresis 4 dB dan hold 150 ms membuka penuh saat tom dipukul lalu menutup mulus tanpa gemeretak di ekor suara. Latihan: jelaskan mengapa satu ambang tunggal tanpa hysteresis memicu chatter ketika sinyal bergetar tepat di sekitar threshold.</p>
  <h4>Batas Cakupan</h4><p>Proses penghapusan noise di dalam kata yang sedang berbunyi tetap memerlukan spectral subtraction (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kelompok prosesor dinamika di bawah ambang (downward expander).</p>
  <h4>Kesalahan umum</h4><p>Memotong ujung suku kata pelan pembicara akibat threshold terlalu tinggi dan hold time terlalu singkat.</p>
  </details>
  <details>
  <summary><h3>D. Downward Expander untuk Pengurangan Derau Halus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan versi lembut dari noise gate yang menurunkan gain secara proporsional di bawah threshold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kurva transfer expander dengan rasio 1:2 atau 1:3.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan gate yang berasio ekstrem (≥ 10:1), expander memakai rasio lembut (1:1,5 hingga 1:3) agar penurunan derau latar berlangsung bertahap tanpa tepi tajam (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x_dB kurang dari T: y_dB = T + (x_dB - T) * R_exp, dengan R_exp lebih dari 1 (misalnya 2,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang tepat di atas puncak noise floor ruangan. 2. Pilih rasio ekspansi lembut (misalnya 2:1). 3. Atur attack cepat dan release sedang (150–300 ms). 4. Dengarkan transisi napas dan akhir kalimat apakah terdengar jauh lebih alami daripada gate keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat desis ruangan berada di -50 dBFS dan threshold expander dipasang di -40 dBFS dengan rasio 2:1, sinyal desis ditekan turun menjadi -60 dBFS (turun 10 dB) sambil menjaga suara pelan -38 dBFS tetap utuh. Latihan: hitung output dBFS bila input -45 dBFS, T = -35 dBFS, dan rasio expander 2:1.</p>
  <h4>Batas Cakupan</h4><p>Upward compression untuk mengangkat bagian pelan tanpa menyentuh puncak merupakan kebalikan kurva ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan gerbang keras vs ekspansi halus dalam keluarga prosesor dinamika.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan expander rasio terlalu tinggi (1:10) pada vokal halus sehingga terdengar memotong akhir konsonan.</p>
  </details>
  <details>
  <summary><h3>E. Transient Shaper Berbasis Dual Envelope</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alat pengubah pukulan serangan (attack) dan ekor (sustain) tanpa bergantung pada nilai threshold dBFS absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang detektor amplop cepat dikurangi lambat untuk mengisolasi bagian transien.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara amplop cepat (misalnya 2 ms) dan amplop lambat (misalnya 40 ms) bernilai positif tepat saat serangan drum muncul, sehingga independen dari kekerasan track (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_env[n] = env_fast_dB[n] - env_slow_dB[n]; penguatan attack proporsional terhadap max(0, Delta_env).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat dua detektor amplop paralel: satu cepat dan satu lambat. 2. Hitung selisih dB antara keduanya. 3. Ketika selisih positif besar, aplikasikan penguatan/pelemahan knob Attack. 4. Ketika selisih negatif (ekor suara meluruh), aplikasikan knob Sustain.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rekaman snare yang dipukul lembut dan keras tetap mendapat tambahan hentakan +4 dB secara konsisten oleh transient shaper karena alat ini hanya membaca kemiringan selisih cepat-lambat, bukan level mutlak dBFS. Latihan: jelaskan mengapa transient shaper bisa menaikkan true peak jauh melampaui ekspektasi.</p>
  <h4>Batas Cakupan</h4><p>Kombinasi kreatif transient shaper pada drum room dibahas dalam Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke pelindung puncak ekstrem: Limiter di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan boost attack besar tanpa memasang peak limiter di belakangnya sehingga memicu digital clipping.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Brickwall Limiter, Look-Ahead, dan True Peak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lapisan perlindungan paling akhir dalam rantai DSP audio: cara memastikan sinyal tidak pernah melampaui ceiling digital maupun inter-sample peak analog.</p>
  <details>
  <summary><h3>A. Kompresor Rasio Tak Hingga versus Brickwall Limiter</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kompresor rasio tinggi dari limiter digital yang menjamin nol sampel melewati ceiling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar pengurangan gain pada ceiling -1,0 dBTP untuk mencegah clipping.</p>
  <h4>Poin bahasan</h4><p>Rasio ekstrem ≥ 10:1 hingga tak hingga (∞:1); batas keras keluaran (ceiling); waktu attack mendekati nol milidetik (Katz, 2015; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ∞:1: jika x_dB lebih dari ceiling C, maka y_dB = C dan GR = C - x_dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan nilai ceiling aman (misalnya -1,0 dBFS atau -1,0 dBTP). 2. Gunakan rasio ∞:1. 3. Agar puncak pertama berdurasi 1 sampel tidak lolos sebelum gain turun, gabungkan dengan mekanisme look-ahead (Subbab B). 4. Verifikasi sampel keluaran tidak ada yang melampaui C.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sebuah sinyal meledak ke +3,5 dBFS pada limiter ber-ceiling -1,0 dBFS, GR sesaat otomatis sebesar -4,5 dB agar keluaran terkunci tepat di -1,0 dBFS. Latihan: hitung GR jika masukan memuncak di +1,2 dBFS dengan ceiling -1,5 dBFS.</p>
  <h4>Batas Cakupan</h4><p>Estetika kompetisi kekerasan suara (loudness war) dibahas pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak evolusi logika kompresor Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompresor biasa dengan attack 1 ms dan rasio 20:1 mampu menghentikan transien cepat dari clipping digital.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Look-Ahead Buffer dan Penundaan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana limiter 'melihat masa depan' beberapa milidetik agar pengurangan gain selesai tepat sebelum puncak tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang buffer tunda jalur audio yang sinkron dengan jalur detektor look-ahead.</p>
  <h4>Poin bahasan</h4><p>Jalur audio ditunda D sampel (umumnya 1–5 ms); jalur detektor membaca sinyal langsung (sebelum tunda); memungkinkan attack halus tanpa memotong gelombang secara mendadak atau membiarkan puncak lolos (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu look-ahead L = D / fs detik; contoh D = 96 sampel pada 48 kHz = 2,0 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan sampel masukan ke dalam ring buffer panjang D sampel. 2. Hitung gain reduksi dari sampel terbaru x[n] dan haluskan sepanjang waktu attack ≤ L. 3. Kalikan gain tersebut dengan sampel tertunda x[n - D]. 4. Laporkan nilai latensi D kepada sistem host (PDC) agar trek tetap selaras.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa look-ahead, limiter harus memotong sampel puncak seketika yang menghasilkan suara klik berdistorsi tajam. Dengan look-ahead 2 ms, gain sudah mulai turun halus sejak 2 ms sebelum puncak tiba sehingga transien terdengar jauh lebih mulus. Latihan: hitung jumlah sampel buffer look-ahead untuk durasi 5 ms pada fs = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan PDC untuk sesi multi-plugin dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen wajib hampir seluruh mastering limiter profesional.</p>
  <h4>Kesalahan umum</h4><p>Lupa melaporkan latensi D look-ahead ke DAW sehingga trek yang memakai limiter menjadi sedikit terlambat dibandingkan trek lain.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi True Peak Oversampled 4x pada Limiter</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan teori ITU-R BS.1770-5 dari Buku 28 langsung ke dalam jalur deteksi brickwall limiter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa oversampling 4x di dalam limiter mencegah distorsi pada DAC dan codec lossy.</p>
  <h4>Poin bahasan</h4><p>Filter interpolasi polifase 4x di sisi detektor membaca puncak di antara dua sampel asli (inter-sample peak); menurunkan gain otomatis bila gelombang rekonstruksi melampaui ceiling dBTP (ITU-R BS.1770-5, 2023; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas standar true peak distribusi streaming: -1,0 dBTP (atau -2,0 dBTP untuk audio berdinamika padat yang akan dikonversi ke MP3/AAC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan oversampling 4x hanya pada jalur detektor (atau seluruh jalur proses jika CPU memadai). 2. Cari nilai maksimum mutlak dari 4 sampel interpolasi. 3. Terapkan GR jika melebihi ceiling dBTP. 4. Verifikasi akhir keluaran menggunakan meter ITU-R BS.1770-5.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal pop yang tampak aman di -0,1 dBFS pada peak meter klasik dapat melampaui +1,8 dBTP saat diubah ke AAC 128 kbps sehingga terdengar pecah di ponsel. Dengan true-peak limiter disetel ke -1,0 dBTP, puncak interpolasi terkunci aman. Latihan: sebutkan mengapa oversampling jalur detektor lebih hemat CPU dibandingkan oversampling seluruh jalur audio + downsampling.</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter polyphase interpolator telah diuraikan fondasinya pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjembatani standar pengukuran Buku 28 ke implementasi DSP Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan ceiling tepat di 0,0 dBFS tanpa mode true peak untuk materi distribusi streaming modern.</p>
  </details>
  <details>
  <summary><h3>D. Dual-Stage dan Auto-Release Limiter</h3></summary>
  <p><strong>Catatan:</strong> Membahas teknik adaptif agar limiter mampu menekan lonjakan singkat tanpa menyebabkan pumping pada bagian musik yang padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami kerja dua pemulus release paralel (cepat untuk puncak pendek, lambat untuk kepadatan berkelanjutan).</p>
  <h4>Poin bahasan</h4><p>Kombinasi stage cepat (misalnya 20 ms) untuk menjaga kekerasan tetap stabil pasca pukulan drum dan stage lambat (misalnya 300 ms) saat seluruh band memuncak terus-menerus guna mencegah distorsi modulasi (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu release efektif = pembobotan antara stage cepat dan lambat sesuai riwayat kepadatan energi (crest factor).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur rasio puncak terhadap RMS sesaat (crest factor). 2. Saat sinyal memiliki transien tajam jarang (crest factor tinggi), prioritaskan release cepat. 3. Saat sinyal padat terus-menerus (crest factor rendah), tahan dengan release lebih lambat. 4. Uji hasil pada musik akustik dinamis maupun musik elektronik padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada reff lagu rock, kick drum memicu limiter cepat sementara gitar terdistorsi menahan energi tinggi. Auto-release mencegah volume gitar terseret naik-turun tiap kali kick memukul. Latihan: jelaskan efek buruk jika release limiter diatur terlalu pendek (di bawah 10 ms) pada musik bass berat.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan karakteristik limiter khusus mastering album dibahas dalam Buku 30.</p>
  <h4>Keterkaitan</h4><p>Meneruskan prinsip distorsi gain modulation Bab 10.E ke skala limiter.</p>
  <h4>Kesalahan umum</h4><p>Mendorong input limiter terus menerus melebihi -8 dB GR demi mengejar loudness angka semata hingga seluruh transien rata dan melelahkan.</p>
  </details>
  <details>
  <summary><h3>E. Soft Clipping versus Brickwall Limiting</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemotongan puncak halus tanpa perubahan gain berkelanjutan terhadap limiting berbasis amplop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi soft clipper sebelum limiter untuk mendapatkan loudness lebih bersih pada drum.</p>
  <h4>Poin bahasan</h4><p>Soft clipper memotong ujung puncak secara statis memakai kurva fungsi tanh/polinomial (menghasilkan sedikit harmonik pada puncak sesaat tanpa efek pumping amplop); limiter menjaga seluruh amplop di bawah ceiling tanpa distorsi harmonik berarti pada nada panjang (Katz, 2015; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh kurva clipper kubik halus: y = x - (x^3)/3 untuk |x| ≤ 1; dikunci di ±2/3 untuk |x| lebih dari 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah puncak yang mengganggu adalah transien sangat pendek (snare/kick) yang tidak memengaruhi nada panjang. 2. Pangkas 1–2 dB puncak teratas dengan soft clipper agar kerja limiter menjadi lebih ringan. 3. Gunakan brickwall true-peak limiter di tahap paling akhir untuk mengunci ceiling -1,0 dBTP. 4. Lakukan uji A/B pada level volume sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat snare drum menyembul +5 dB di atas elemen lain hanya selama 3 ms, memangkas 2 dB dengan soft clipper lalu sisanya 3 dB oleh limiter sering terdengar lebih tegas dan bertenaga dibanding memaksa limiter tunggal bekerja 5 dB penuh. Latihan: sebutkan kerugian jika soft clipper dipakai berlebihan pada trek piano klasik.</p>
  <h4>Batas Cakupan</h4><p>Detail matematis gelombang wave-shaping dan anti-aliasing dibahas mendalam pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika Bab 13 dengan saturasi non-linear Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan soft clipper setelah true-peak limiter sehingga nilai dBTP kembali tidak terkendali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Efek Berbasis Waktu: Delay, Chorus, Flanger, dan Phaser</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penggunaan garis tunda fraksional dan osilator frekuensi rendah (LFO) untuk membangun efek ruang, ketebalan, dan gerak modulasi klasik.</p>
  <details>
  <summary><h3>A. Delay Line, Circular Buffer, dan Delay Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur memori efisien untuk menyimpan audio masa lalu tanpa menggeser seluruh isi larik setiap sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan ring buffer dengan indeks tulis/baca modulo dan umpan balik terfilter.</p>
  <h4>Poin bahasan</h4><p>Circular/ring buffer panjang N; indeks baca r = (w - D) mod N; umpan balik g kurang dari 1; tambahan filter low-pass di dalam loop feedback menciptakan bunyi tape/analog delay yang meredup hangat (Zölzer, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>y[n] = x[n] + g * H_LP(buffer[r]); buffer[w] = x[n] + g * y_fb[n].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Alokasikan buffer sepanjang laju sampling dikali waktu delay maksimum. 2. Tulis sampel baru di indeks w lalu maju modulo ukuran buffer. 3. Baca sampel tertunda D posisi di belakang w. 4. Tambahkan filter low-pass ringan (misalnya 3–5 kHz) di jalur umpan balik agar pantulan makin gelap seperti gema alam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fs = 48.000 Hz, gema slapback 125 ms membutuhkan D = 6.000 sampel. Dengan umpan balik g = 0,5, pantulan kedua turun -6 dB, ketiga -12 dB, dan keempat -18 dB. Latihan: hitung besar memori RAM (float32, 4 byte) yang dibutuhkan delay stereo maksimum 2 detik pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Integrasi tempo BPM DAW ke waktu delay dibahas praktis di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Meneruskan prinsip filter comb Bab 8 ke efek musikal terprogram.</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan memori buffer baru di dalam fungsi callback audio setiap kali pengguna memutar knob waktu delay.</p>
  </details>
  <details>
  <summary><h3>B. Delay Fraksional dan Interpolasi Linear/Kubik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara membaca posisi buffer di antara dua sampel bilangan bulat agar perubahan waktu delay terdengar mulus tanpa klik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan interpolasi linear dan memahami keunggulan interpolasi Lagrange kubik atau all-pass.</p>
  <h4>Poin bahasan</h4><p>Posisi baca real D_f = integer + pecahan frac; interpolasi linear y = (1-frac)*buf[i] + frac*buf[i+1] (mudah namun sedikit meredam treble); interpolasi kubik/Hermite menjaga kecerahan frekuensi tinggi (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linear: y = s0 + frac * (s1 - s0), dengan frac = D_f - floor(D_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung waktu tunda aktual dalam sampel berupa bilangan desimal floating-point. 2. Pisahkan bagian bulat i dan bagian pecahan frac (0 ≤ frac kurang dari 1). 3. Ambil dua sampel tetangga (linear) atau empat sampel tetangga (kubik). 4. Pastikan indeks selalu di-wrap modulo ukuran buffer.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat knob waktu delay atau LFO chorus bergerak mengubah D dari 480,2 menjadi 480,7 sampel, tanpa interpolasi posisi baca melompat kasar dan menimbulkan bunyi berderak. Interpolasi menghasilkan perubahan pitch Doppler yang halus seperti pita kaset. Latihan: hitung hasil interpolasi linear bila s0 = 0,2, s1 = 0,8, dan frac = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh resampling terhadap aliasing dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak bagi efek modulasi chorus dan flanger di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan nilai LFO ke bilangan bulat (round/floor) saat memodulasi delay pendek 5 ms sehingga muncul artefak zipper noise.</p>
  </details>
  <details>
  <summary><h3>C. Efek Flanger dan Chorus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kedua efek modulasi delay dari rentang waktu tunda, kedalaman LFO, dan penggunaan umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang parameter LFO dan rentang delay yang tepat untuk menciptakan efek chorus maupun flanger.</p>
  <h4>Poin bahasan</h4><p>Flanger: tunda sangat pendek (0,5–5 ms) dengan feedback sering tinggi menghasilkan penyapuan comb filter seperti suara jet; Chorus: tunda sedang (15–35 ms) tanpa atau sedikit feedback meniru beberapa pemain serempak dengan sedikit detune pitch (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>D[n] = D_base + depth * sin(2 * pi * f_LFO * n / fs).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih laju LFO lambat (0,1–1 Hz untuk flanger; 0,5–2,5 Hz untuk chorus). 2. Tetapkan delay dasar dan kedalaman ayunan modulasi. 3. Pastikan jumlah D_base + depth selalu positif dan tidak melebihi batas buffer. 4. Campurkan sinyal basah dan kering (biasanya 50/50 untuk efek penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gitar akustik mono yang diberi efek chorus stereo (L dan R memakai LFO berlawanan fase 90 atau 180 derajat) pada delay 20 ms ± 3 ms langsung terasa lebar seperti dimainkan dua gitaris sekaligus. Latihan: jelaskan mengapa perbedaan fase LFO antara L dan R dapat merusak kompatibilitas mono pada efek flanger.</p>
  <h4>Batas Cakupan</h4><p>Teknik doubling manual dan koreksi stereo mixing diuraikan pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menerapkan delay fraksional Subbab B dan teori comb filter Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengatur nilai delay negatif ketika depth lebih besar dari delay dasar sehingga memicu pembacaan memori di luar batas buffer.</p>
  </details>
  <details>
  <summary><h3>D. Phaser Multi-Tahap Berbasis All-Pass</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana rangkaian seri filter all-pass orde satu/dua membentuk takik spektral non-harmonis yang menyapu lembut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan suara phaser (sedikit takik terukur) dengan flanger (deretan takik harmonis tak terhingga).</p>
  <h4>Poin bahasan</h4><p>Jumlah tahap genap N (4, 6, 8, atau 12 stage all-pass) menghasilkan N/2 takik pembatalan saat dijumlahkan dengan sinyal dry; umpan balik opsional menajamkan puncak di antara takik (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N tahap all-pass identik dengan fase terputar phi(f), pembatalan maksimum terjadi saat N * phi(f) = (2k + 1) * pi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun kaskade 4–8 blok filter all-pass orde satu. 2. Modulasi frekuensi pusat tiap blok menggunakan satu LFO eksponensial (logaritmik) agar sapuan terasa rata bagi telinga. 3. Tambahkan jalur feedback kecil (0,3–0,7) bila menginginkan resonansi tajam. 4. Campurkan sinyal hasil kaskade dengan masukan asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Phaser 4-stage klasik menciptakan tepat dua takik bergerak yang berbunyi hangat pada piano elektrik (Rhodes), tidak setajam bunyi jet flanger karena jumlah takiknya berhingga dan tidak berjarak linear. Latihan: sebutkan berapa jumlah takik pembatalan pada phaser 8-stage saat dijumlahkan dengan sinyal kering.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan persamaan matematis all-pass orde 1 sudah dijelaskan pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi trio modulasi klasik bersama flanger dan chorus.</p>
  <h4>Kesalahan umum</h4><p>Memakai modulasi linear pada frekuensi Hz alih-alih logaritmik/oktaf sehingga phaser terdengar lebih lama nongkrong di area treble.</p>
  </details>
  <details>
  <summary><h3>E. Efek Tremolo, Auto-Pan, dan Ring Modulation</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga efek modulasi amplitudo dasar berdasarkan frekuensi osilator modulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan persepsi dari tremolo (sub-audio) menuju ring modulation (audio-rate).</p>
  <h4>Poin bahasan</h4><p>Tremolo memodulasi amplitudo dengan LFO lambat (1–15 Hz); Auto-Pan memodulasi gain L dan R berlawanan fase; Ring Modulation mengalikan sinyal dengan osilator frekuensi audio (20–5.000 Hz) menghasilkan pita samping jumlah dan selisih (f_c ± f_m) (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Tremolo: y = x * (1 - d/2 + (d/2)*sin(w_m*t)); Ring Mod: y = x * sin(w_m*t).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk tremolo klasik, pastikan pengali selalu bernilai positif (rentang 0 hingga 1). 2. Untuk auto-pan stereo berdaya konstan, pakai fungsi kosinus/sinus atau pan law -3 dB. 3. Untuk ring modulation sintetis/metalik, kalikan bipolar (-1 hingga +1) agar frekuensi pembawa asli menghilang menyisakan sideband f1+f2 dan |f1-f2|.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika nada gitar 440 Hz dikalikan gelombang sinus 100 Hz pada ring modulator, keluaran kehilangan nada 440 Hz dan hanya berisi dua nada baru yaitu 340 Hz dan 540 Hz—menciptakan bunyi lonceng disonan metalik. Latihan: hitung dua frekuensi keluaran bila nada 500 Hz dimodulasi cincin dengan 200 Hz.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan kreatif sideband pada sintesis modular FM berada di luar ruang lingkup DSP efek audio umum.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum beralih ke algoritma gema ruangan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah tremolo (modulasi amplitudo) dengan vibrato (modulasi frekuensi/pitch).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Reverb Algoritmik dan Reverb Konvolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dua pendekatan utama untuk mensimulasikan ruang akustik di dalam domain digital: jaringan tunda algoritmik (Schroeder/FDN) dan konvolusi respons impuls nyata.</p>
  <details>
  <summary><h3>A. Anatomi Akustik Gema Ruangan dan RT60</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga komponen temporal ruang pantul: suara langsung, pantulan awal (early reflections), dan ekor difus (late reverb).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan parameter pre-delay, RT60, damping, dan kerapatan pantulan.</p>
  <h4>Poin bahasan</h4><p>Pre-delay menunda pantulan pertama guna menjaga kejelasan vokal; early reflections memberi informasi ukuran dan jarak ruangan; RT60 adalah waktu meluruhnya energi sebesar 60 dB (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus RT60 Sabine untuk gambaran akustik: RT60 ≈ 0,161 * V / A (V volume m^3, A serapan total m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan karakter ruangan target (kamar kecil 0,4 s, aula konser 2,0 s, katedral 4,0+ s). 2. Atur pre-delay (10–40 ms) agar suara utama tidak tenggelam. 3. Tambahkan peredaman frekuensi tinggi (damping) karena udara dan dinding menyerap treble lebih cepat dari bass.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman vokal di studio kering, menambahkan pre-delay 25 ms dan reverb plate RT60 = 1,6 detik memberikan kesan luas mewah sambil tetap membuat setiap huruf konsonan pembicara terdengar tepat di depan pendengar. Latihan: sebutkan mengapa pre-delay nol milidetik kadang membuat vokal terdengar mundur jauh ke belakang.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan bahan akustik fisik studio dibahas dalam Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi spesifikasi target bagi kedua arsitektur reverb di Subbab B hingga D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai RT60 terlalu panjang tanpa pemotongan frekuensi rendah sehingga seluruh adonan musik menjadi keruh.</p>
  </details>
  <details>
  <summary><h3>B. Reverb Klasik Schroeder (Comb dan All-Pass)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari arsitektur reverb digital legendaris tahun 1962 yang menyusun parallel comb filters diikuti serial all-pass filters.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih panjang tunda saling prima (coprime) untuk menghindari bunyi resonansi logam (metallic ringing).</p>
  <h4>Poin bahasan</h4><p>Empat atau lebih feedback comb filters paralel menciptakan kepadatan ekor gema; dua atau lebih all-pass seri menghaluskan kerapatan pantulan (diffusion) tanpa mengubah warna rata-rata (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain tiap comb untuk RT60 seragam: g_i = 10^(-3 * D_i / (fs * RT60)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih panjang tunda D_i yang saling relatif prima (tidak memiliki pembagi persekutuan besar) dalam rentang sekitar 29–45 ms. 2. Hitung gain g_i tiap comb berdasarkan target RT60 yang sama. 3. Jumlahkan keluaran seluruh comb lalu lewatkan ke 2–4 tahap all-pass berpanjang pendek (1–5 ms). 4. Uji dengan tepukan tangan untuk memeriksa apakah masih ada bunyi logam berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika keempat comb filter memakai panjang tunda kelipatan rapi (misalnya 1.000, 1.500, 2.000, 2.500 sampel), resonansinya saling menumpuk dan berbunyi seperti kaleng logam. Memilih angka prima seperti 1.433, 1.559, 1.723, dan 1.879 menghasilkan ekor jauh lebih lembut. Latihan: hitung nilai g untuk comb sepanjang D = 1.440 sampel pada 48 kHz bila target RT60 = 2,0 detik.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan FDN yang jauh lebih mulus dijelaskan di Subbab C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan comb filter Bab 8 dan all-pass Bab 4 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memberi nilai gain umpan balik g yang sama persis ke semua comb meski panjang tundanya berbeda sehingga frekuensi rendah/tinggi meluruh tak merata.</p>
  </details>
  <details>
  <summary><h3>C. Feedback Delay Network (FDN) Modern</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan arsitektur reverb algoritmik mutakhir yang menghubungkan banyak jalur tunda lewat matriks pencampur ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran matriks Hadamard/Householder dalam menghasilkan ekor reverb alami berkerapatan tinggi.</p>
  <h4>Poin bahasan</h4><p>N buah jalur tunda (biasanya 8 atau 16) yang saling terhubung melalui matriks ortogonal/unitary A (memastikan energi tetap lestari sebelum dikalikan peluruhan g); filter damping di dalam tiap jalur tunda (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks Householder N x N: A = I - (2/N) * u * u^T; seluruh nilai eigennya memiliki magnitudo 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun 8 baris delay saling prima yang tersebar dari sekitar 20 ms hingga 70 ms. 2. Setelah membaca tiap buffer, kalikan vektor keluaran dengan matriks pencampur Hadamard atau Householder (sangat cepat tanpa perkalian penuh). 3. Terapkan koefisien atenuasi dan filter low-pass damping tiap baris. 4. Masukkan kembali ke buffer masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>FDN 8-kanal mampu meningkatkan kerapatan pantulan secara eksponensial dibandingkan Schroeder klasik karena setiap gema menyebar ke 7 jalur tunda lain pada setiap putaran, sehingga bebas warna logam bahkan pada RT60 5 detik. Latihan: mengapa sifat ortogonal matriks sangat penting bagi kestabilan FDN?</p>
  <h4>Batas Cakupan</h4><p>Teknik modulasi kecil (pitch drift) di dalam loop delay FDN dibahas di literatur lanjutan Dattorro.</p>
  <h4>Keterkaitan</h4><p>Menggantikan struktur sederhana Schroeder untuk reverb kualitas studio.</p>
  <h4>Kesalahan umum</h4><p>Memakai matriks pencampur sembarang yang nilai eigennya lebih dari 1 sehingga gema terus membesar hingga clipping.</p>
  </details>
  <details>
  <summary><h3>D. Reverb Konvolusi dan Pengukuran Sine Sweep</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menangkap akustik gedung konser atau kamar nyata menjadi file WAV respons impuls (IR) lalu menerapkannya melalui FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan alur perekaman Exponential Sine Sweep (ESS) dan dekonvolusi invers.</p>
  <h4>Poin bahasan</h4><p>Keunggulan ESS dibandingkan balon meletus/klik: memisahkan harmonik distorsi speaker dari respons linier ruangan dan menghasilkan SNR jauh lebih tinggi; penerapan real-time memakai partitioned convolution (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>IR = IFFT(FFT(rekaman_sweep) * FFT(invers_filter_sweep)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Putar sapuan sinus eksponensial 20 Hz–20 kHz berdurasi 5–15 detik melalui speaker di ruang sasaran. 2. Rekam respons ruang menggunakan mikrofon datar berjarak sesuai kebutuhan. 3. Konvolusikan rekaman dengan filter invers ESS untuk mendapatkan IR bersih. 4. Potong bagian hening awal dan simpan sebagai file WAV 24-bit/48 kHz untuk dimuat plugin convolution reverb.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam ruang kelas berisik sedang, letupan balon sering memiliki SNR rendah di frekuensi bass. Sapuan ESS 10 detik mengumpulkan energi berlimpah di seluruh pita sehingga menghasilkan IR jernih bebas derau latar. Latihan: sebutkan satu keunggulan utama reverb algoritmik dibandingkan reverb konvolusi dalam hal fleksibilitas kreatif.</p>
  <h4>Batas Cakupan</h4><p>Optimasi buffer partitioned convolution merujuk langsung pada konsep Overlap-Add Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori konvolusi cepat FFT (Bab 2 &amp; Bab 17) dengan perangkat studio.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengubah panjang RT60 ekstrem pada file IR konvolusi statis sambil berharap kualitas ruang tetap sealami FDN.</p>
  </details>
  <details>
  <summary><h3>E. Filter Damping, Ducking, dan Kebersihan Stereo Reverb</h3></summary>
  <p><strong>Catatan:</strong> Membahas sentuhan rekayasa akhir di dalam mesin reverb agar ruang terdengar megah tanpa membuat campuran menjadi kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan HPF/LPF di jalur wet dan sidechain ducking ringan pada keluaran reverb.</p>
  <h4>Poin bahasan</h4><p>Pemotongan low-cut (150–300 Hz) dan high-cut (6–10 kHz) pada jalur wet (aturan klasik Abbey Road reverb trick); ducking singkat menekan ekor reverb saat vokal sedang menyanyi lalu membukanya saat jeda (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur rantai efek: Input → HPF/LPF → Mesin Reverb → Stereo Width/Ducking → Dry/Wet Mix.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang filter high-pass 200 Hz dan low-pass 8 kHz di jalur efek reverb agar bass tetap rapat dan sibilance vokal tidak ikut mendesis di ekor gema. 2. Untuk vokal pop modern, letakkan kompresor ducking tipis (-2 hingga -4 dB) yang dipicu sinyal vokal kering. 3. Cek kompatibilitas mono keluaran reverb.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan membuang frekuensi di bawah 250 Hz pada jalur reverb vokal, nada dasar instrumen bass dan kick drum tetap jernih tanpa tertutup gumpalan dengung rendah dari aula gema. Latihan: jelaskan efek visual dan musikal yang terjadi jika jalur wet reverb dicampur 100% di dalam insert trek tanpa mengatur knob dry/wet.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan bus send/return DAW dibahas lengkap pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup bab efek ruang sebelum masuk ke distorsi dan saturasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan efek reverb besar di posisi paling depan sebelum kompresor berat sehingga lantai noise ekor gema terangkat kencang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Saturasi, Distorsi Harmonik, dan Wave-Shaping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas efek non-linear yang sengaja menambahkan harmonik baru untuk memberi kehangatan analog, kepadatan, atau karakter garang—serta kewajiban anti-aliasing lewat oversampling.</p>
  <details>
  <summary><h3>A. Fungsi Transfer Wave-Shaper dan Harmonik Ganjil vs Genap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana bentuk simetri kurva non-linear menentukan komposisi harmonik baru yang lahir dari gelombang sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kurva simetris (harmonik ganjil) dan asimetris (harmonik genap + DC offset).</p>
  <h4>Poin bahasan</h4><p>Kurva ganjil/simetris seperti tanh(x) atau x^3 hanya menghasilkan harmonik ganjil (f3, f5, f7); kurva tidak simetris seperti x^2 atau bias DC memicu harmonik genap (f2, f4) yang terdengar hangat menyerupai tabung vakum (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Soft clip simetris umum: y[n] = tanh(drive * x[n]) / tanh(drive).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan karakter harmonik yang diinginkan (hangat genap versus padat ganjil). 2. Terapkan fungsi non-linear pada sampel masukan yang telah dikalikan penguat drive. 3. Jika memakai kurva asimetris, selalu ikuti dengan DC blocker (Bab 6). 4. Uji dengan nada sinus 1 kHz sambil mengamati puncak harmonik di FFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nada 440 Hz, pemrosesan dengan tanh(2*x) memunculkan harmonik ke-3 di 1.320 Hz dan ke-5 di 2.200 Hz. Jika diberi sedikit DC bias +0,2 sebelum tanh lalu dibersihkan DC blocker sesudahnya, harmonik ke-2 di 880 Hz (satu oktaf di atas) ikut muncul terasa manis. Latihan: sebutkan mengapa hard clipping digital terdengar sangat kasar dibandingkan soft clipping tanh.</p>
  <h4>Batas Cakupan</h4><p>Emulasi komponen sirkuit SPICE atau wave digital filters (WDF) dibahas pada literatur spesialis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan soft clipping pada Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemasangan DC blocker pasca gelombang asimetris sehingga membuang ruang kepala output.</p>
  </details>
  <details>
  <summary><h3>B. Aliasing pada Pemrosesan Non-Linear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa distorsi digital menciptakan harmonik liar melampaui batas Nyquist yang memantul balik menjadi bunyi metalik sumbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung letak frekuensi pantulan aliasing akibat harmonik tinggi dari saturasi.</p>
  <h4>Poin bahasan</h4><p>Sinyal non-linear ber-bandwidth tak hingga; harmonik di atas fs/2 melipat balik secara inharmonis (bukan kelipatan bulat nada dasar) sehingga terdengar kasar dan kotor seperti efek digital murah (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus pantulan aliasing: f_alias = |f_harmonik - k * fs| hingga berada di dalam [0, fs/2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan nada uji sinus tinggi (misalnya 6 kHz) pada fs = 48.000 Hz ke prosesor distorsi tanpa oversampling. 2. Harmonik ke-5 (30 kHz) melewati Nyquist (24 kHz) dan memantul kembali tepat di 18 kHz. 3. Harmonik ke-7 (42 kHz) memantul ke 6 kHz (bukan nada harmonis). 4. Atasi dengan teknik oversampling (Subbab C).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memproses akord gitar listrik penuh distorsi di 44,1 kHz tanpa oversampling, ratusan harmonik tinggi yang melipat balik menciptakan desis logam tak enak di area 2–10 kHz. Latihan: hitung posisi pantulan aliasing harmonik ke-3 dari nada 9.000 Hz pada fs = 48.000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Teorema dasar Nyquist telah dijelaskan di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis utama mengapa plugin saturasi profesional selalu dilengkapi opsi 2x/4x/8x oversampling.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua distorsi digital secara bawaan selalu berbunyi lebih buruk dari analog tanpa mengetahui peran aliasing.</p>
  </details>
  <details>
  <summary><h3>C. Oversampling (2x/4x/8x) untuk Anti-Aliasing</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah menaikkan laju sampling internal sementara sebelum proses non-linear lalu menurunkannya kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang rantai upsampling → wave-shaper → low-pass anti-aliasing → downsampling.</p>
  <h4>Poin bahasan</h4><p>Menambah laju sampling menaikkan batas Nyquist internal (misalnya 4x di 48 kHz = 192 kHz dengan Nyquist 96 kHz) sehingga harmonik tinggi punya ruang aman sebelum difilter keluar oleh anti-aliasing filter sebelum kembali ke 48 kHz (Zölzer, 2011; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur kerja: x[n] → zero-stuffing 4x → filter LP → wave-shaper → filter LP anti-aliasing → desimasi tiap 4 sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan faktor oversampling (2x untuk saturasi lembut, 4x–8x untuk overdrive berat/fuzz). 2. Upsample sinyal menggunakan filter interpolasi berkualitas tinggi. 3. Jalankan fungsi saturasi non-linear pada laju tinggi tersebut. 4. Filter seluruh energi di atas 20–22 kHz dengan curam lalu buang sampel ekstra (decimate).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan oversampling 4x pada 48 kHz, harmonik ke-5 dari nada 6 kHz (30 kHz) tetap berada jauh di bawah batas Nyquist internal (96 kHz) lalu disapu bersih oleh filter downsampling sebelum sempat melipat balik. Latihan: sebutkan dampak utama jika beban oversampling 16x diaktifkan pada puluhan plugin di dalam satu sesi DAW.</p>
  <h4>Batas Cakupan</h4><p>Implementasi polifase hemat CPU untuk interpolasi 4x diulas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengamankan seluruh teknik saturasi dan soft clipping dari artefak aliasing.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan zero-stuffing dan desimasi langsung tanpa memasang filter low-pass di antaranya.</p>
  </details>
  <details>
  <summary><h3>D. Bitcrushing dan Downsampling Lo-Fi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas efek kreatif yang justru sengaja mengeksploitasi pengurangan bit depth dan sample-and-hold aliasing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis algoritma bitcrusher dan decimator sederhana untuk desain suara kreatif.</p>
  <h4>Poin bahasan</h4><p>Bitcrusher menurunkan resolusi amplitudo ke N level kuantisasi (menimbulkan derau kuantisasi keras); downsampler menahan sampel yang sama selama M siklus (sample-and-hold) menciptakan tekstur aliasing retro permainan 8-bit (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantisasi seragam N-bit: steps = 2^(B - 1); y[n] = round(x[n] * steps) / steps.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk efek penurunan bit depth, kalikan sampel dengan 2^(B-1), bulatkan ke integer terdekat, lalu bagi kembali. 2. Untuk efek sample-rate reduction, perbarui nilai keluaran hanya setiap K sampel. 3. Campurkan dengan sinyal kering bila ingin tekstur renyah halus tanpa merusak kejernihan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi rekaman drum akustik menjadi 6-bit (64 tingkat amplitudo) dan menahan sampel setiap 4 langkah (fs efektif 12 kHz) langsung mengubah suasana menjadi ketukan sampler hip-hop awal 1990-an. Latihan: hitung jumlah tingkat amplitudo diskrit yang tersisa pada audio 4-bit.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan dithering presisi pada Buku 28, bitcrushing sengaja menghindari dither agar artefak kuantisasi terasa tajam.</p>
  <h4>Keterkaitan</h4><p>Menutup sisi kreatif non-linear sebelum masuk ke domain frekuensi FFT/STFT di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa sinyal pelan di bawah satu langkah kuantisasi bitcrusher akan terpotong total menjadi hening atau terdistorsi berat.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Gain dan Pencegahan Clutter Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjaga level tetap seimbang serta memadukan saturasi secara proporsional dalam rantai pemrosesan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kenaikan RMS/LUFS akibat penambahan harmonik dan menyeimbangkan drive versus output.</p>
  <h4>Poin bahasan</h4><p>Menambah harmonik menaikkan kepadatan energi dan loudness terasa walau puncak tetap terkunci; teknik auto-gain kompensasi; penempatan saturasi paralel untuk mempertahankan transien asli (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai paralel umum: y[n] = (1 - mix)*x[n] + mix*saturate(x[n]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setel gain keluaran turun sebanding kenaikan drive agar evaluasi telinga tetap jujur. 2. Jika menginginkan suara penuh tetapi pukulan awal tetap segar, gunakan campuran dry/wet 20–40%. 3. Hindari menumpuk saturasi berat di setiap kanal karena akumulasi harmonik tinggi dapat membuat campuran cepat melelahkan telinga.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bus vokal yang terdengar tipis di speaker ponsel dapat diangkat kehadirannya hanya dengan 15% saturasi harmonik lembut sehingga telinga tetap mengenali vokal dari harmonik kedua dan ketiganya meski speaker ponsel tidak kuat memproduksi nada dasar rendah. Latihan: mengapa penambahan harmonik pada frekuensi bass dapat membuat bass lebih mudah terdengar di speaker kecil?</p>
  <h4>Batas Cakupan</h4><p>Tata letak kreatif saturasi pita dan tabung dalam mixing dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar ke analisis/sintesis domain frekuensi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk tiga plugin saturasi seri tanpa memeriksa lonjakan kebisingan latar (noise floor) dan true peak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemrosesan Domain Frekuensi: FFT, STFT, dan Phase Vocoder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa teknik DSP ke domain spektral penuh menggunakan transformasi cepat FFT/STFT untuk membangun EQ spektral, konvolusi cepat, serta pergeseran waktu dan nada (time-stretch/pitch-shift).</p>
  <details>
  <summary><h3>A. Algoritma Fast Fourier Transform (FFT) Radix-2</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan lompatan efisiensi komputasi dari DFT O(N^2) menjadi FFT O(N log2 N) yang memungkinkan analisis spektral real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan jumlah operasi perkalian kompleks antara DFT langsung dan FFT.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi divide-and-conquer Cooley-Tukey pada ukuran blok pangkat dua (N = 2^k); pengenalan struktur kupu-kupu (butterfly) dan bit-reversal indexing (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penghematan perkiraan ≈ N / log2(N); untuk N = 1.024, DFT butuh ~1.048.576 operasi sedangkan FFT butuh ~10.240 operasi (sekitar 100x lebih cepat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih panjang blok N berupa pangkat dua (256, 512, 1.024, 2.048, atau 4.096). 2. Kalikan blok input dengan fungsi jendela (Hann/Blackman) guna mengurangi spectral leakage. 3. Jalankan pustaka FFT teruji (seperti FFTW atau Accelerate). 4. Hitung magnitudo = akar(re^2 + im^2) dan fase = atan2(im, re).</p>
  <h4>Contoh &amp; latihan</h4><p>Penganalisis spektrum real-time padaplugin DAW umumnya memakai N = 2.048 atau 4.096 pada 48 kHz untuk menampilkan kurva frekuensi akurat hingga di bawah 100 Hz tanpa membebani CPU lebih dari 1%. Latihan: hitung rasio perbandingan operasi N / log2(N) untuk N = 4.096.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan MDCT dalam kompresi audio telah dibahas khusus pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama bagi STFT (Subbab B) dan konvolusi cepat (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengambil FFT langsung dari potongan audio persegi tanpa jendela sehingga muncul pita kebocoran spektral (leakage) lebar di sekitar nada.</p>
  </details>
  <details>
  <summary><h3>B. Analisis-Sintesis STFT dan Syarat COLA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat penggabungan kembali bingkai jendela tumpang-tindih agar rekonstruksi sinyal kembali utuh sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat Constant Overlap-Add (COLA) pada jendela Hann dengan overlap 50% dan 75%.</p>
  <h4>Poin bahasan</h4><p>Constant Overlap-Add (COLA): jumlah nilai jendela yang saling bertumpuk di setiap indeks sampel harus bernilai konstan 1,0; jendela Hann memenuhi COLA sempurna pada overlap 50% (hop = N/2) dan 75% (hop = N/4) (Smith, 1999; Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat COLA: sum_(m) w[n - m*H] = C (konstan) untuk seluruh sampel n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan panjang blok N dan jarak lompat hop size H (biasanya N/4 untuk modifikasi spektral berat). 2. Jendela input dengan w[n], hitung FFT, lakukan pemrosesan spektral. 3. Kembalikan ke domain waktu lewat IFFT (dan jendela sintesis jika dimodifikasi). 4. Jumlahkan pada buffer keluaran dengan normalisasi konstanta COLA.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat membuat prosesor noise reduction atau phase vocoder dengan jendela Hann, menurunkan hop size dari N/2 ke N/4 (overlap 75%) memang menggandakan beban CPU tetapi sangat meredam artefak modulasi amplitudo antarbingkai. Latihan: jelaskan mengapa modifikasi spektral drastis tanpa overlap tinggi menimbulkan efek getar berdenyut.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan STFT terhadap MDCT (TDAC) sudah diuraikan pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi arsitektur kerja Phase Vocoder di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi fase bin FFT lalu memakai hop size 0% overlap sehingga batas tiap bingkai berbunyi klik keras.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Phase Vocoder untuk Time-Stretching</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik mengubah durasi audio tanpa mengubah tinggi nada dengan menjaga kesinambungan fase antarbingkai STFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan analisis hop size H_a dan sintesis hop size H_s dalam pemanjangan/pemendekan waktu.</p>
  <h4>Poin bahasan</h4><p>Jika waktu dipanjangkan 2x (H_s = 2 * H_a), selisih fase antarbingkai diukur (delta_phi), dikoreksi terhadap frekuensi bin pusat, lalu diakumulasi ulang pada posisi baru agar tidak terjadi pembatalan fase (phasiness) (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio peregangan waktu R = H_s / H_a; frekuensi sesaat omega_inst = omega_k + principal_arg(phi[t] - phi[t-1] - omega_k*H_a) / H_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Analisis bingkai berturut-turut dengan hop H_a dan simpan nilai magnitudo serta fase tiap bin. 2. Hitung frekuensi sesaat sebenarnya tiap bin dari selisih fase terbungkus (-pi, +pi). 3. Kalikan frekuensi sesaat dengan hop sintesis H_s untuk memperbarui akumulator fase sintesis. 4. Lakukan IFFT dan overlap-add pada jarak H_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperlambat rekaman wawancara sebesar 20% memakai phase vocoder memungkinkan pendengar menyimak penjelasan cepat dengan suara pembicara tetap terdengar normal tanpa turun menjadi suara berat. Latihan: sebutkan mengapa teknik ini kurang cocok dipakai pada ketukan drum tajam tanpa fitur deteksi transien.</p>
  <h4>Batas Cakupan</h4><p>Deteksi transien otomatis dan phase-locking identitas diuraikan pada literatur lanjut audio stretching.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan pergeseran nada (pitch shifting) di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan panjang hop saja tanpa memperbarui fase sehingga seluruh suara terdengar berlubang dan bergema logam (phasiness).</p>
  </details>
  <details>
  <summary><h3>D. Pitch Shifting: Resampling versus Phase Vocoder</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode perubahan tinggi nada dan dampaknya terhadap formant suara manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan time-stretching dengan resampling untuk menaikkan nada tanpa mempercepat durasi.</p>
  <h4>Poin bahasan</h4><p>Resampling langsung mengubah nada sekaligus durasi (seperti mempercepat kaset); menggabungkan time-stretch faktor R lalu resampling faktor 1/R mengubah nada tanpa mengubah panjang lagu; preservasi formant menjaga karakter vokal agar tidak berbunyi chipmunk (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor perubahan pitch dalam semitone S: r_pitch = 2^(S / 12); contoh naik 1 oktaf (12 semitone) → r_pitch = 2,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio nada r_pitch = 2^(S / 12). 2. Lakukan time-stretching dengan rasio R = r_pitch (mengubah durasi tanpa mengubah nada). 3. Lakukan resampling kembali sebesar 1/r_pitch untuk mengembalikan durasi awal sekaligus menggeser nada. 4. Pada vokal, terapkan pelestarian selubung spektral (formant envelope) bila pergeseran lebih dari 2–3 semitone.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menaikkan rekaman vokal sebesar +7 semitone (satu kuint sempurna), rasio r_pitch = 2^(7/12) ≈ 1,4983. Jika memakai phase vocoder dengan formant preservation, karakter timbre penyanyi tetap dikenali meski nadanya jauh lebih tinggi. Latihan: hitung nilai rasio frekuensi bila suatu instrumen diturunkan sebesar -5 semitone.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan pitch correction real-time seperti PSOLA pada vokal dibahas secara terapan di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemrosesan Domain Frekuensi STFT.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nada vokal +12 semitone tanpa formant preservation lalu heran mengapa suara terdengar seperti tupai kartun.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Spektrogram Logaritmik dan Korelasi Fase</h3></summary>
  <p><strong>Catatan:</strong> Membahas bagaimana penganalisis spektrum profesional memetakan bin FFT linear ke skala oktaf logaritmik telinga manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan perataan (smoothing) fraksional oktaf dan visualisasi stereo correlation meter.</p>
  <h4>Poin bahasan</h4><p>Jarak bin FFT bersifat linear (46 Hz konstan di fs 48 kHz, N = 1.024) sehingga resolusi bass sangat jarang dan treble sangat padat; pemetaan tampilan logaritmik + smoothing 1/6 atau 1/3 oktaf agar nyaman dibaca (Smith, 1999; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks korelasi stereo sesaat: r = sum(L*R) / akar(sum(L^2) * sum(R^2)), rentang [-1, +1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung spektrum FFT dengan jendela Blackman/Hann. 2. Gunakan N lebih besar (4.096) atau teknik Constant-Q / dual-FFT bila butuh ketajaman visual di area 20–200 Hz. 3. Terapkan perataan temporal (ballistic decay seperti -12 dB/detik) agar grafik tidak berkedip liar. 4. Tampilkan korelasi fase L/R berdampingan untuk memantau kesehatan mono.</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik FFT yang menampilkan angka mentah tanpa smoothing melompat-lompat cepat dan tidak terbaca. Menambahkan peluruhan lembut 15 dB/detik dan tilt kemiringan alami +3 atau +4,5 dB/oktaf membuat musik seimbang tampak hampir mendatar di layar. Latihan: jelaskan arti pembacaan correlation meter ketika jarum stabil di sekitar -0,8.</p>
  <h4>Batas Cakupan</h4><p>Deteksi transkode kompresi lossy lewat spektrogram sudah dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian algoritma DSP inti sebelum membahas implementasi real-time di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira lonjakan tinggi di grafik FFT tanpa tilt slope otomatis berarti musik kelebihan bass.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Optimasi Real-Time, Arsitektur Thread, dan SIMD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan rekayasa perangkat lunak audio berlatensi rendah: keselamatan thread audio real-time, bebas lock/alokasi, vektorisasi SIMD, dan profiling CPU.</p>
  <details>
  <summary><h3>A. Aturan Emas Callback Audio Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan larangan keras di dalam fungsi pemrosesan sampel real-time agar tidak terjadi audio dropout (XRun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit fungsi processBlock() dari alokasi memori, mutex lock, dan I/O disk.</p>
  <h4>Poin bahasan</h4><p>Callback berjalan pada thread berprioritas tinggi dengan tenggat waktu kaku (deadline = B / fs); larangan malloc/new/delete, mutex locking, system call I/O disk/jaringan, dan logging console di dalam callback (Zölzer, 2011; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran waktu callback = B / fs detik; misalnya B = 128 sampel pada fs = 48 kHz → hanya 2,67 ms!</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Alokasikan seluruh buffer kerja dan memori delay saat inisialisasi (prepareToPlay), bukan saat playback. 2. Pisahkan thread GUI dari thread audio memakai struktur lock-free FIFO atau atomic pointer. 3. Hapus seluruh pernyataan print/log di dalam loop sampel. 4. Uji beban CPU di bawah simulasi ukuran buffer terkecil (64 atau 128 sampel).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu panggilan mutex lock singkat di thread GUI yang kebetulan memblokir thread audio selama 3 ms langsung menyebabkan bunyi kretek keras (XRun) pada ukuran buffer 128 sampel. Menggunakan variabel std::atomic untuk parameter slider menjaga jalannya audio selalu mulus. Latihan: hitung anggaran waktu satu callback untuk B = 64 sampel pada fs = 44.100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur antarmuka grafis plugin (OpenGL/Canvas) berada di luar fokus DSP.</p>
  <h4>Keterkaitan</h4><p>Menguatkan fondasi buffer audio yang diperkenalkan di Buku 28 Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembacaan berkas IR WAV langsung dari hard disk di tengah callback pemrosesan reverb.</p>
  </details>
  <details>
  <summary><h3>B. Lock-Free Ring Buffer dan Parameter Smoothing</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara mengirim perintah kontrol parameter dari antarmuka pengguna ke mesin DSP secara aman tanpa mutex.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang SPSC lock-free ring buffer serta ramp linear/eksponensial untuk menghindari zipper noise.</p>
  <h4>Poin bahasan</h4><p>Single-Producer Single-Consumer (SPSC) queue untuk pesan MIDI/preset; std::atomic untuk nilai skalar; linear/one-pole ramp selama 5–20 ms setiap kali nilai gain atau cutoff berubah (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Linear ramp per sampel: step = (target - current) / N_smooth; current += step.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan parameter target dalam variabel atomik yang ditulis oleh thread UI. 2. Pada awal callback blok audio, baca nilai target sekali. 3. Interpolasikan nilai saat ini menuju target secara bertahap per sampel (bukan lompatan tangga). 4. Jangan biarkan lompatan gain lebih dari 0,1 dB dalam satu langkah sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengguna menggeser knob volume dari 0,0 ke 1,0 secara cepat tanpa smoothing, lonjakan seketika di batas blok 256 sampel terdengar sebagai bunyi retakan tiap 5 ms (zipper noise). Dengan smoothing 10 ms, perubahannya sangat lembut tanpa klik. Latihan: sebutkan mengapa satu variabel atomic float cukup untuk knob volume tetapi tidak cukup untuk mengirim larik koefisien filter IR baru.</p>
  <h4>Batas Cakupan</h4><p>Detail memori urutan release/acquire C++11 dibahas di dokumentasi sistem perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas filter Bab 6 dengan kenyamanan interaksi nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai variabel biasa non-atomic untuk bertukar data antara thread UI dan thread audio pada CPU multi-inti.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Angka Denormal (Subnormal) pada CPU</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena tersembunyi ketika ekor reverb atau filter IIR meluruh mendekati nol lalu melambatkan CPU hingga 10 kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan flag hardware FTZ/DAZ atau injeksi derau ultra-kecil untuk membunuh angka denormal.</p>
  <h4>Poin bahasan</h4><p>Angka IEEE 754 floating-point sangat kecil (kurang dari 1,17 * 10^-38) ditangani CPU lewat microcode lambat; paling sering muncul pada feedback delay, reverb, dan filter IIR saat audio hening (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang batas denormal float32 ≈ 1,175 * 10^-38 (sekitar -758 dBFS).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan mode Flush-To-Zero (FTZ) dan Denormals-Are-Zero (DAZ) pada register MXCSR/FPCR di awal thread audio (ScopedNoDenormals). 2. Sebagai lapisan tambahan portabel, tambahkan sinyal anti-denormal konstan sangat kecil (misalnya 1e-25) atau potong ke nol bila |state| kurang dari 1e-20. 3. Uji pemakaian CPU setelah lagu berhenti diputar 10 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak pengembang plugin heran ketika CPU justru melonjak dari 5% ke 45% tepat setelah tombol Stop ditekan di DAW! Itu gejala klasik ribuan nilai state reverb yang jatuh ke rentang denormal. Mengaktifkan FTZ/DAZ langsung menurunkannya kembali ke 1%. Latihan: jelaskan mengapa angka 1e-25 (-500 dBFS) sepenuhnya tak terdengar oleh telinga manusia.</p>
  <h4>Batas Cakupan</h4><p>Perilaku denormal berbeda antara arsitektur prosesor x86 dan ARM modern.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan peringatan presisi floating-point dari Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap masalah CPU diam-diam hanya terjadi saat sinyal input sangat keras.</p>
  </details>
  <details>
  <summary><h3>D. Vektorisasi SIMD (SSE/AVX/NEON) untuk Loop Audio</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemrosesan beberapa sampel atau beberapa kanal sekaligus dalam satu instruksi CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep Structure-of-Arrays (SoA) dan penyelarasan memori 16/32 byte untuk mempercepat FIR dan gain.</p>
  <h4>Poin bahasan</h4><p>Single Instruction Multiple Data (SIMD): satu instruksi memproses 4 angka float32 (SSE/NEON) atau 8 angka float32 (AVX) serempak; paling efektif untuk konvolusi FIR, pengalian gain, pencampuran bus, dan filter paralel (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan teoritis puncak: hingga 4x (SSE/NEON) atau 8x (AVX) dibandingkan kode skalar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun data audio dalam tata letak berdampingan (contiguous planar arrays, bukan interleaved bila memproses per kanal). 2. Hindari percabangan if/else di dalam loop terdalam. 3. Manfaatkan compiler auto-vectorization (-O3) atau pustaka DSP teroptimasi (misalnya Accelerate/IPP/SIMDe) sebelum menulis intrinsik manual. 4. Pastikan sisa blok tak habis dibagi 4/8 ditangani loop penutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah filter FIR 128-tap yang semula berjalan skalar dapat dipercepat hampir 4 hingga 6 kali lipat hanya dengan menyusun ulang koefisien dan mengaktifkan AVX, membebaskan kapasitas CPU untuk ratusan plugin lain. Latihan: sebutkan mengapa loop filter IIR rekursif (y[n] bergantung y[n-1]) lebih sulit divektorisasi dibanding FIR.</p>
  <h4>Batas Cakupan</h4><p>Penulisan kode intrinsik assembly x86/ARM spesifik platform di luar fokus konseptual buku.</p>
  <h4>Keterkaitan</h4><p>Menurunkan biaya komputasi filter panjang dari Bab 5 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoptimasi kode dengan SIMD rumit sebelum mengukur bottleneck sesungguhnya memakai profiler.</p>
  </details>
  <details>
  <summary><h3>E. Profiling Beban CPU, Jitter Waktu, dan Uji Stres</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metodologi pengukuran kinerja DSP yang terukur berbasis waktu terburuk (worst-case), bukan sekadar rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantau distribusi waktu eksekusi callback dan menemukan lonjakan sesaat (spikes).</p>
  <h4>Poin bahasan</h4><p>Rata-rata CPU 20% tetap bisa menyebabkan audio glitch jika ada satu spike melampaui 100% anggaran waktu blok; pengukuran persentil ke-99 dan maksimum waktu eksekusi callback (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemakaian blok: load = t_eksekusi_callback / (B / fs); wajib aman di bawah 0,7–0,8 pada worst-case.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur durasi awal dan akhir prosesBlock menggunakan jam monotonik presisi tinggi (jangan memakai clock berat tiap sampel). 2. Catat nilai rata-rata, persentil ke-99, dan puncak maksimum. 3. Uji stres dengan memutar proyek padat sambil menggerakkan seluruh knob UI dan mengganti preset. 4. Periksa suhu/thermal throttling pada perangkat laptop dan ponsel.</p>
  <h4>Contoh &amp; latihan</h4><p>Plugin yang tampak ringan di komputer meja dengan rata-rata CPU 12% bisa memicu dropout berulang setiap menit saat dijalankan di laptop jika sesekali terjadi spike 3,2 ms pada buffer 128 sampel (batas 2,67 ms). Latihan: mengapa persentil ke-99 lebih penting daripada rata-rata dalam rekayasa audio real-time?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi tingkat kernel sistem operasi (ASIO/CoreAudio/JACK/AAudio).</p>
  <h4>Keterkaitan</h4><p>Menutup aspek teknik perangkat lunak real-time menuju pengujian akhir di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menguji plugin hanya saat sedang memutar satu trek musik tunggal tanpa memicu otomatisasi parameter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengujian, Verifikasi, dan Transisi ke Buku 30</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan protokol validasi matematis dan pendengaran untuk seluruh algoritma DSP yang telah dirancang, sekaligus menjadi jembatan langsung menuju produksi musik praktis di Buku 30.</p>
  <details>
  <summary><h3>A. Pengujian Unit Algoritma DSP Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Merancang suite uji otomatis untuk memastikan perubahan kode filter atau kompresor tidak memicu regresi, NaN, atau lonjakan amplitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis daftar uji unit wajib bagi setiap blok prosesor audio.</p>
  <h4>Poin bahasan</h4><p>Pengujian impuls satuan, sinus uji 1 kHz, sapuan frekuensi, derau putih, input hening nol penuh, nilai ekstrem ±100, serta pemeriksaan bebas NaN/Inf dan kestabilan jangka panjang (Zölzer, 2011; Smith, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lolos dasar: 0 sampel NaN/Inf, galat respons magnitudo ≤ ±0,1 dB dari kurva analitis, DC residual ≤ -90 dBFS pada hening.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan fixture pengujian dengan laju sampling beragam (44,1; 48; 96 kHz) dan ukuran blok tak lazim (1, 37, 128, 1.024 sampel). 2. Pastikan algoritma tidak berubah hasil ketika ukuran blok dipotong berbeda (block-size invariance). 3. Periksa batas parameter minimum dan maksimum tiap knob. 4. Jalankan otomatis pada setiap pembaruan kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian dengan ukuran blok ganjil 37 sampel sering langsung mengungkap bug indeks offset yang tersembunyi ketika pengujian hanya memakai blok 512 atau 1.024 sampel. Latihan: sebutkan satu uji wajib khusus untuk memverifikasi keamanan fungsi logaritma di dalam kompresor.</p>
  <h4>Batas Cakupan</h4><p>Penyiapan CI/CD perangkat lunak umum berada di luar cakupan buku audio ini.</p>
  <h4>Keterkaitan</h4><p>Menyusun jaminan mutu bagi seluruh bab DSP dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan pengujian telinga manual dengan satu lagu musik tanpa pernah menguji ukuran blok ekstrem atau sinyal hening.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Respons Frekuensi dan Fase dengan Plugin Analyser</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memverifikasi kurva EQ dan filter aktual melalui metode sapuan impuls/white noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva magnitudo dan fase untuk memastikan tidak terjadi frequency cramping atau riak tak terduga.</p>
  <h4>Poin bahasan</h4><p>Injeksi impuls satuan atau sapuan sinus ke sistem; plot Bode magnitudo (dB) dan fase (derajat); verifikasi titik -3 dB pada filter HP/LP serta nilai gain puncak peaking EQ (Zölzer, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih kurva uji terhadap model analitis: toleransi umum ≤ ±0,1 dB pada rentang 20 Hz–18 kHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kirim impuls satuan tunggal pada kondisi dry/wet 100% dan parameter aktif. 2. Hitung FFT resolusi tinggi dari respons keluaran. 3. Bandingkan kurva magnitudo dan fase hasil ukur terhadap kurva teori transformasi Z. 4. Ukur pula pada fs = 44,1 kHz dan 96 kHz untuk memastikan scaling koefisien bebas bug.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji peaking EQ +6 dB pada 12 kHz di 44,1 kHz, plot Bode memperlihatkan pita sebelah kanan sedikit terjepit (warped) akibat transformasi bilinear. Verifikasi grafis membuktikan apakah perilaku tersebut sesuai desain atau terdapat salah ketik rumus alpha. Latihan: sebutkan alasan mengapa metode impuls tidak boleh dipakai untuk mengukur kurva respons EQ dinamis.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran non-linear berbasis Hammerstein/harmonic distortion dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi praktis atas materi Bab 3, 6, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Mengukur respons plugin saturasi memakai impuls tunggal dan menganggap hasilnya mewakili suara asli saat diberi sinyal musik.</p>
  </details>
  <details>
  <summary><h3>C. Uji Distorsi Harmonik (THD) dan Deteksi Aliasing Visual</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan generator nada sinus murni dan penganalisis spektrum untuk menguji kebersihan kompresor, limiter, dan saturator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan garis harmonik sah dari garis aliasing pantulan pada layar spektrogram.</p>
  <h4>Poin bahasan</h4><p>Injeksi sinus murni (misalnya 1 kHz dan 5 kHz pada -1 dBFS); harmonik sah selalu berada pada kelipatan bilangan bulat (2f, 3f, 4f); garis di antara kelipatan bulat menandakan aliasing atau intermodulasi (Katz, 2015; Pohlmann, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas pantulan aliasing yang dapat diterima pada plugin mastering bersih: umumnya di bawah -90 hingga -100 dBFS.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Matikan seluruh dither atau noise generator internal sementara agar lantai spektrum bersih. 2. Masukkan nada sinus 5 kHz dan amati apakah muncul puncak tambahan di 10 kHz, 15 kHz (sah) atau di tempat lain seperti 13 kHz dan 18 kHz (aliasing). 3. Ulangi dengan mengaktifkan oversampling 4x dan catat penurunan garis palsu tersebut. 4. Lakukan uji sapuan nada lambat untuk melihat garis pantulan yang bergerak mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layar spektrogram plugin distorsi tanpa oversampling, ketika nada uji naik dari 5 kHz ke 15 kHz, terlihat garis harmonik ke-3 memantul turun dari batas 24 kHz ke bawah menyilang nada utama. Setelah oversampling 4x dinyalakan, garis silang palsu tersebut lenyap bersih. Latihan: jelaskan bagaimana uji dua nada (IMD test, misalnya 60 Hz + 7 kHz) mengungkap kelemahan modulasi gain kompresor.</p>
  <h4>Batas Cakupan</h4><p>Standar laboratorium metrologi kelistrikan THD+N telah diperkenalkan di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi secara visual kualitas oversampling Bab 16 dan kebersihan limiter Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menguji plugin saturasi hanya dengan nada 100 Hz lalu menyimpulkan plugin tersebut sepenuhnya bebas aliasing.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Persepsi dan Komparasi Level-Matched</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa setiap angka DSP pada akhirnya wajib lolos penilaian telinga manusia secara adil tanpa bias loudness.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji dengar A/B level-matched untuk membandingkan dua rancangan filter atau kompresor.</p>
  <h4>Poin bahasan</h4><p>Penyelarasan loudness ≤ 0,1 dB menggunakan ITU-R BS.1770-5 atau pink noise RMS; uji dengar pada dua referensi (headphone netral dan speaker monitor) agar keputusan desain bebas bias (Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur ABX dari Buku 28 tetap relevan ketika mengevaluasi apakah dua mode filter (misalnya minimum-phase vs linear-phase) benar-benar berbeda terdengar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor sampel perbandingan versi A dan B dari materi musik yang bervariasi (vokal, drum, orkestra). 2. Samakan loudness keduanya hingga selisih ≤ 0,1 LU. 3. Lakukan perpindahan instan tanpa jeda volume saat mendengarkan. 4. Catat perbedaan spesifik pada ketajaman transien, kedalaman bass, dan kelelahan dengar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua algoritma kompresor yang bersaing sering dinilai 'B jauh lebih bertenaga' hanya karena B lebih keras 1,2 dB. Setelah volume disejajarkan secara tepat, pendengar justru memilih algoritma A karena menjaga serangan drum lebih segar. Latihan: tuliskan tiga jenis materi musik uji paling ideal untuk mengevaluasi kualitas EQ dan limiter.</p>
  <h4>Batas Cakupan</h4><p>Pengujian ABX statistik penuh telah diuraikan pada Buku 28 Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang akhir penyatuan teori objektif DSP dan pengalaman dengar nyata.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan desain DSP final hanya berdasarkan tampilan grafik yang indah tanpa pernah mendengarkannya pada musik nyata.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Menuju Buku 30: Produksi Musik DAW hingga Mastering</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tuntas seluruh keahlian DSP audio Buku 29 dan mengantar pembaca ke penerapan produksi musik menyeluruh di Buku 30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan bagaimana setiap algoritma DSP di Buku 29 menjadi alat kreatif utama di dalam sesi DAW Buku 30.</p>
  <h4>Poin bahasan</h4><p>Pemetaan langsung: Biquad/EQ (Bab 6–7) → pembersihan tonal mixing; Kompresor/Multiband/De-Esser (Bab 10–12) → kontrol dinamika vokal &amp; drum; Limiter/True Peak (Bab 13) → tahap akhir mastering; Reverb/Delay (Bab 14–15) → penciptaan ruang tiga dimensi; Saturasi (Bab 16) → warna analog (Zölzer, 2011; Katz, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan rumpun: Fondasi Format (Buku 28) → Mesin DSP Efek (Buku 29) → Seni &amp; Alur Kerja Produksi (Buku 30).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan pembaca memahami prinsip kerja, batasan, dan efek samping seluruh prosesor audio utama (EQ, kompresor, limiter, reverb, saturasi). 2. Bawa pemahaman ini ke Buku 30 agar setiap putaran knob di dalam DAW dilandasi alasan teknis yang jernih, bukan sekadar meniru preset. 3. Gunakan kebiasaan pengujian level-matched dan true-peak sebagai standar kerja harian studio.</p>
  <h4>Contoh &amp; latihan</h4><p>Insinyur audio yang memahami Buku 29 tidak bingung memilih antara EQ minimum-phase vs linear-phase saat mixing paralel, tahu persis mengapa release cepat merusak bass 50 Hz, dan otomatis menyetel ceiling true-peak -1,0 dBTP di sesi mastering Buku 30. Latihan: susun satu rantai mastering konseptual 4 tahap beserta alasan DSP di balik urutan tiap bloknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang alur perekaman mikrofon, penyusunan MIDI, atau manajemen proyek DAW yang menjadi topik inti Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 19 bab Buku 29 dan membuka jalan ke Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemahaman matematika DSP membuat seseorang tidak lagi membutuhkan kepekaan artistik dan penataan aransemen di Buku 30.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
<li>Zölzer, U. (Ed.). (2011). DAFX: Digital Audio Effects, Second Edition. John Wiley &amp; Sons. ISBN 978-0-470-66599-2. https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/dafx-digital-audio-effects-2nd-edition-p-9780470979679</li>
<li>Smith, S. W. (1999). The Scientist and Engineer's Guide to Digital Signal Processing, Second Edition. California Technical Publishing. ISBN 0-9660176-7-6. https://www.analog.com/en/resources/technical-books/scientist_engineers_guide.html</li>
<li>Pohlmann, K. C. (2011). Principles of Digital Audio, Sixth Edition. McGraw-Hill Education TAB. ISBN 978-0-07-166346-5. https://www.mheducation.com/highered/mhp/product/principles-digital-audio-sixth-edition.html</li>
<li>Katz, B. (2015). Mastering Audio: The Art and the Science, Third Edition. Focal Press. ISBN 978-0-240-81896-2. https://www.halleonard.com/product/141445/mastering-audio-the-art-and-the-science</li>
<li>ITU-R Recommendation BS.1770-5 (2023). Algorithms to measure audio programme loudness and true-peak audio level. https://www.itu.int/rec/R-REC-BS.1770</li>
<li>Shannon, C. E. (1949). Communication in the Presence of Noise. Proceedings of the IRE, 37(1), 10–21. https://webusers.imj-prg.fr/~antoine.chambert-loir/enseignement/2020-21/shannon/shannon1949.pdf</li>
</ol>
</details>
