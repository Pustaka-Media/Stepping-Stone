<h1>Getaran Acak dan Nonlinier: PSD, RMS, Beating, dan Respon Nonlinier</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Sinyal deterministik versus acak; kepadatan spektral daya (PSD), nilai RMS, dan kurtosis; spektrum pita lebar dan pita sempit; respon sistem satu derajat kebebasan terhadap eksitasi acak tingkat pengantar (persamaan Miles); fenomena beating dan superposisi harmonik; pegas nonlinier (hardening dan softening) dan jump resonance secara kualitatif; harmonisa listrik dan mekanis. TIDAK membahas teori probabilitas penuh (milik cabang Probabilitas di Bidang 01. MATEMATIKA), pengujian random vibration produk lengkap dan identifikasi sistem nonlinier tingkat lanjut (belum dialokasikan, kandidat buku baru).</p>

<details>
<summary><h2>Bab 1: Sinyal Deterministik versus Sinyal Acak pada Rekaman Getaran Mesin</h2></summary>

<p><strong>Catatan:</strong> Membedakan komponen getaran yang dapat diprediksi secara analitik (deterministik) dari getaran fluktuatif tak terduga (acak) agar pengguna tidak salah memilih alat analisis spektrum.</p>

  <details>
  <summary><h3>A. Ciri Sinyal Deterministik Periodik dan Kuasi-Periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali sinyal getaran yang nilainya di masa depan dapat diprediksi persis dari fungsi waktu sinusoid atau jumlahan harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal periodik memenuhi x(t + T) = x(t).</li>
    <li>Contoh mesin: ketidakseimbangan poros 1× RPM dan frekuensi gigi (GMF).</li>
    <li>Kuasi-periodik: campuran beberapa sinusoid berasio irasional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x(t) sinyal waktu; T periode dasar (s); f = 1/T frekuensi (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>x(t) = Σ A_k sin(2π f_k t + φ_k).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros 1.500 RPM menghasilkan gelombang sinus bersih f = 25 Hz (T = 0,040 s) yang bentuknya berulang identik setiap putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam rekaman lapangan nyata, sinyal deterministik hampir selalu bercampur derau acak.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pemisahan puncak diskrit vs lantai derau di Bab 5.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 1.2, hal. 1-6.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Sinyal Acak dan Karakteristik Stasionernya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sinyal yang hanya dapat dideskripsikan secara statistik (rata-rata, varians, PSD) bukan dengan satu persamaan waktu pasti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh mesin: turbulensi aliran fluida, kavitasi pompa, derau jalan raya.</li>
    <li>Stasioner lemah: rata-rata μ dan autokorelasi R(τ) tidak berubah terhadap waktu.</li>
    <li>Ergodik: statistik satu rekaman panjang mewakili seluruh ansambel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ = E[x(t)] rata-rata; σ² = E[(x - μ)²] varians; R_xx(τ) fungsi autokorelasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk sinyal getaran tanpa bias DC (μ = 0): x_rms² = σ² = E[x²].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekaman getaran pipa akibat aliran turbulen tunak selama 60 detik menunjukkan nilai RMS konsisten di tiap blok 10 detik (cirinya stasioner). Latihan: jika μ = 0 dan x_rms = 3,5 mm/s, tentukan varians σ² (kunci: 12,25 mm²/s²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada fase start-up, pengereman, atau kejut tunggal (non-stasioner).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat penggunaan PSD pada Bab 2.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.2.</p>

  </details>

  <details>
  <summary><h3>C. Uji Visual Cepat Domain Waktu: Periodik vs Acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan karakter rekaman waktu getaran sinusoidal bersih, acak Gaussian, dan impak berulang dengan inspeksi sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinus bersih: selubung datar, puncak sama tinggi berulang.</li>
    <li>Acak Gaussian: simpangan naik-turun tak beraturan seperti garis acak rapat.</li>
    <li>Impak berulang: lonjakan tajam sesekali di atas lantai sinyal kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Crest factor CF = x_peak / x_rms (sinus murni 1,414; acak Gaussian tipikal ~3–4; impak &gt; 5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung CF sebagai saringan awal bentuk sinyal sebelum membuka spektrum.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekaman getaran memiliki x_rms = 2,0 mm/s dan x_peak = 2,83 mm/s memberi CF = 1,415 (sinus murni), sedangkan CF = 6,5 langsung menandakan dominasi lonjakan impak.</p>

  <h4>Batas Cakupan</h4>
  <p>Inspeksi visual perlu dikonfirmasi dengan spektrum FFT atau PSD.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan indikator kurtosis pada Bab 4.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.3.</p>

  </details>

  <details>
  <summary><h3>D. Campuran Sinyal Deterministik + Acak pada Mesin Nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa hampir seluruh data industri adalah superposisi sinyal periodik poros dan energi acak lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen periodik tampak sebagai garis tajam pada FFT.</li>
    <li>Komponen acak tampak sebagai lantai lebar datar atau bukit lebar.</li>
    <li>Sifat linearitas memungkinkan penjumlahan daya: RMS_tot² = RMS_det² + RMS_acak².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x(t) = x_d(t) + x_r(t) dengan korelasi silang nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>RMS_total = √(RMS_det² + RMS_acak²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal poros 1× = 3,0 mm/s RMS dan turbulensi acak = 4,0 mm/s RMS, totalnya adalah √(9 + 16) = 5,00 mm/s RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan yang tidak akurat terjadi jika resolusi FFT terlalu kasar (Bab 23).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesalahan pembacaan puncak acak di Bab 12.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 1.2.</p>

  </details>

  <details>
  <summary><h3>E. Alat Analisis yang Tepat: Spektrum Amplitudo vs PSD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih representasi frekuensi yang tidak bergantung resolusi Δf untuk sinyal deterministik maupun acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal deterministik: gunakan Spektrum Amplitudo (mm/s RMS atau g).</li>
    <li>Sinyal acak: wajib gunakan Power Spectral Density (g²/Hz atau (mm/s)²/Hz).</li>
    <li>Pada PSD, tinggi spektrum acak tetap stabil walaupun jumlah garis N_lines diubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G_xx(f) kepadatan spektral daya satu sisi (one-sided PSD).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sinyal periodik tidak berubah tingginya pada spektrum amplitudo saat Δf berubah; sinyal acak tidak berubah tingginya pada PSD.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat Δf dipersempit dari 2 Hz ke 0,5 Hz, puncak acak pada spektrum amplitudo turun √4 = 2× lipat, namun tinggi PSD-nya (g²/Hz) tetap persis sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan mencampur satuan g dan g²/Hz merusak perbandingan lintas laporan.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke definisi matematis PSD pada Bab 2.</p>
  <p><strong>Sumber:</strong> Newland, D. E. (1993), An Introduction to Random Vibrations (Ed. 3), Bab 5.</p>

  </details>

  <details>
  <summary><h3>F. Batas Cakupan Terhadap Teori Probabilitas Penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas buku ini yang hanya memakai statistik deskriptif praktis untuk analisis getaran acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep ruang probabilitas aksiomatik dan teorema limit pusat dibahas di cabang Probabilitas (Bidang 01. MATEMATIKA).</li>
    <li>Buku ini berfokus pada estimasi PSD, RMS, kurtosis, dan respons mekanik.</li>
    <li>Cukup untuk pekerjaan pengujian dan evaluasi lapangan dasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik praktis: μ, σ, RMS, CF, dan kurtosis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan rumus energi dan momen statistik standar tanpa pembuktian teori ukur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Insinyur getaran cukup mengetahui bahwa sinyal Gaussian memiliki peluang ~0,27% berada di luar ±3σ tanpa menurunkan integral fungsi error dari nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan header buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca yang membutuhkan teori probabilitas formal ke Bidang 01.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.1-14.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kepadatan Spektral Daya (PSD) dan Arti Luasan di Bawah Kurvanya</h2></summary>

<p><strong>Catatan:</strong> Power Spectral Density (PSD) adalah bahasa standar getaran acak karena menyamakan kepadatan energi per Hertz sehingga bebas dari pengaturan resolusi alat ukur.</p>

  <details>
  <summary><h3>A. Definisi Fisik dan Satuan PSD Satu Sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan PSD sebagai rata-rata kuadrat sinyal dibagi lebar pita resolusi frekuensi (mean square per Hz).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PSD percepatan bersatuan g²/Hz atau (m/s²)²/Hz.</li>
    <li>PSD kecepatan bersatuan (mm/s)²/Hz.</li>
    <li>One-sided PSD G_xx(f) mencakup frekuensi positif 0 ≤ f &lt; ∞.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G_xx(f) = lim_{Δf→0} E[x²(f, Δf)] / Δf.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Estimasi diskrit: G_xx(f_k) = A_rms²(f_k) / Δf_eff (dengan Δf_eff lebar pita ekuivalen jendela).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika getaran acak dalam pita 1 Hz memiliki nilai 0,20 g RMS, maka densitas spektral dayanya adalah 0,20² / 1 = 0,040 g²/Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu cantumkan apakah PSD menggunakan format satu sisi (G_xx, umum di teknik) atau dua sisi (S_xx).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan luasan RMS pada Bab 3 dan latihan Bab 15.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 5.2, hal. 117-125.</p>

  </details>

  <details>
  <summary><h3>B. Arti Fisik Luas Area di Bawah Kurva PSD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa integral luas daerah kurva PSD dari f₁ ke f₂ sama tepat dengan kuadrat nilai RMS pada pita tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas kurva total ∫₀^∞ G_xx(f) df = σ² = RMS².</li>
    <li>Akar kuadrat dari luas total menghasilkan nilai overall RMS.</li>
    <li>Luas segmen pita tertentu menunjukkan kontribusi energi pita tersebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Area_12 = ∫_{f₁}^{f₂} G_xx(f) df (g²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>x_rms(f₁..f₂) = √[∫_{f₁}^{f₂} G_xx(f) df].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>PSD datar 0,05 g²/Hz dari 20 Hz hingga 220 Hz (lebar 200 Hz) memiliki luas 0,05 × 200 = 10,0 g², sehingga overall RMS = √10 = 3,16 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada plot log-log, mata mudah tertipu; hitung luas dalam skala linier atau memakai rumus lereng logaritmik!</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada latihan segi empat Bab 15.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.5.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Plot PSD Umumnya Berskala Log-Log</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan skala logaritmik pada kedua sumbu agar puncak energi rendah dan tinggi terbaca dalam satu grafik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang amplitudo PSD industri sering membentang 4 sampai 6 dekade (10⁻⁶ hingga 10⁰ g²/Hz).</li>
    <li>Garis lurus miring pada log-log menyatakan hukum pangkat f^m (dalam dB/oktaf).</li>
    <li>Hati-hati menghitung luas secara visual pada kertas log-log.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slope (dB/oktaf) = 10 log₁₀(G₂ / G₁) / log₂(f₂ / f₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kenaikan +3 dB/oktaf berarti PSD berlipat 2× tiap frekuensi naik 2× (kemiringan +1 pada log-log).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari f₁ = 10 Hz (0,01 g²/Hz) ke f₂ = 20 Hz (0,02 g²/Hz), kemiringannya adalah +10 log₁₀(2) = +3,01 dB/oktaf.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus integrasi luas untuk lereng dB/oktaf berbeda dari rumus segitiga biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi cara membaca profil uji random vibration Bab 18.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan PSD dengan Fungsi Autokorelasi (Wiener-Khinchin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan kaitan transformasi Fourier antara domain waktu acak (autokorelasi) dan domain frekuensi (PSD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_xx(τ) mengukur seberapa mirip sinyal dengan dirinya sendiri yang digeser waktu τ.</li>
    <li>Transformasi Fourier dari R_xx(τ) adalah PSD S_xx(f).</li>
    <li>Nilai autokorelasi di τ = 0 tepat sama dengan nilai mean-square E[x²] = RMS².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_xx(τ) = E[x(t) x(t + τ)]; S_xx(f) = ∫_{-∞}^{∞} R_xx(τ) e^{-j2πfτ} dτ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk derau putih ideal: R_xx(τ) berupa impuls Dirac di τ = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal acak pita sempit berpusat di 50 Hz menunjukkan kurva autokorelasi berbentuk kosinus 50 Hz yang meluruh perlahan seiring τ membesar. Latihan: bila R_xx(0) = 9,0 g², hitung g_rms (kunci: 3,0 g).</p>

  <h4>Batas Cakupan</h4>
  <p>Disajikan konseptual tanpa pembuktian integral kompleks mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar teoretis perbedaan sinyal pita lebar vs pita sempit di Bab 5.</p>
  <p><strong>Sumber:</strong> Newland, D. E. (1993), An Introduction to Random Vibrations (Ed. 3), Bab 4 &amp; 5.</p>

  </details>

  <details>
  <summary><h3>E. Efek Normalisasi ENBW Jendela pada Estimasi PSD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan alat ukur membagi energi bin dengan lebar pita derau ekuivalen (ENBW), bukan sekadar Δf mentah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap fungsi jendela melebarkan pita derau: ENBW = k_w × Δf.</li>
    <li>Jendela Hanning memiliki faktor ENBW = 1,50.</li>
    <li>Jendela Flat-Top memiliki faktor ENBW = 3,77.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ENBW = k_w · Δf equivalent noise bandwidth (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_xx(f_k) = |X(f_k)|²_rms / (ENBW).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila memakai jendela Hanning pada Δf = 1,0 Hz, energi derau acak dibagi oleh 1,50 Hz agar tinggi PSD tetap akurat dan tidak menggelembung +50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Software analyzer modern mengoreksi ENBW otomatis, namun skrip manual Python/MATLAB wajib menyertakannya.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pengaturan akuisisi Bab 21 dan Bab 23.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

  <details>
  <summary><h3>F. Perbedaan PSD G_xx vs Spektrum Daya Linier (Power Spectrum)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan besar mengonversi angka dB atau g²/Hz langsung menjadi g² tanpa mengalikan lebar pita.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Power Spectrum bersatuan g² (luas sudah terintegrasi per bin Δf).</li>
    <li>PSD bersatuan g²/Hz (kepadatan per Hertz).</li>
    <li>Untuk sinyal sinus murni tunggal, gunakan Power Spectrum; untuk derau acak, gunakan PSD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PS(f_k) = G_xx(f_k) × ENBW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi selalu satuan sumbu Y grafik sebelum membandingkan dua laporan berbeda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melihat angka &#x27;0,01&#x27; pada sumbu Y PSD berarti 0,01 g²/Hz; pada Δf = 0,5 Hz energi bin tersebut hanya 0,005 g² (RMS bin = 0,071 g).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan mencampur keduanya menyebabkan galat perhitungan RMS sebesar √Δf.</p>

  <h4>Keterkaitan</h4>
  <p>Peringatan langsung sebelum perhitungan RMS di Bab 3.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 11.5.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Memasukkan Puncak Sinus ke dalam Skala PSD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa puncak deterministik murni pada kurva PSD tidak memiliki arti densitas tetap karena makin halus Δf makin tinggi puncaknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi sinus terkonsentrasi pada satu garis frekuensi nol-lebar (delta Dirac).</li>
    <li>Saat Δf dibelah 2, tinggi sinus pada plot PSD melonjak 2× lipat.</li>
    <li>Untuk sinyal campuran, laporkan sinus dalam satuan RMS dan derau dalam PSD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Puncak sinus (g RMS) vs lantai acak (g²/Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji dengan mengubah N_lines: bila puncak naik proporsional N_lines, ia adalah sinyal deterministik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal 1,0 g RMS pada 50 Hz tampil sebesar 1,0 g²/Hz pada Δf = 1 Hz, namun melonjak menjadi 4,0 g²/Hz saat resolusi diperhalus menjadi Δf = 0,25 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola uji ini adalah trik paling ampuh memisahkan puncak asli dari lantai derau acak.</p>

  <h4>Keterkaitan</h4>
  <p>Dipertegas kembali pada Bab 12.</p>
  <p><strong>Sumber:</strong> Newland, D. E. (1993), An Introduction to Random Vibrations (Ed. 3), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Nilai RMS Sinyal Acak dan Hubungannya dengan PSD Pita Lebar</h2></summary>

<p><strong>Catatan:</strong> Nilai RMS adalah ukuran tunggal energi getaran acak yang paling mudah dikomunikasikan, sedangkan integrasi segmen PSD mengungkapkan frekuensi mana yang paling banyak menyumbangkan energi tersebut.</p>

  <details>
  <summary><h3>A. Integrasi PSD Datar untuk Menghitung RMS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai RMS sinyal acak pita lebar ketika profil PSD konstan pada rentang f₁ sampai f₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas persegi panjang = G₀ × (f₂ - f₁).</li>
    <li>RMS = √[G₀ × (f₂ - f₁)].</li>
    <li>Trik cepat untuk estimasi orde magnitudo energi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G₀ tingkat PSD konstan (g²/Hz); BW = f₂ - f₁ lebar pita (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>x_rms = √(G₀ × BW).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil PSD datar G₀ = 0,02 g²/Hz dari 20 Hz hingga 520 Hz (BW = 500 Hz) memberi RMS = √(0,02 × 500) = 3,16 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksak bila nilai PSD datar; untuk kurva miring gunakan rumus trapesium linier atau logaritmik.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan lebih rinci dalam latihan Bab 15.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.5.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi PSD Segmen Miring (dB/oktaf)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung luas area di bawah garis lurus pada grafik log-log PSD tanpa galat trapesium kasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan m = 10 log₁₀(G₂/G₁) / log₂(f₂/f₁).</li>
    <li>Definisikan eksponen daya s = m / (10 log₁₀ 2) ≈ m / 3,0103.</li>
    <li>Integrasi eksak membedakan kasus s = -1 (kemiringan -3 dB/oktaf) vs s ≠ -1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G(f) = G₁ (f / f₁)^s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika s ≠ -1: Area = [G₁ f₁ / (s + 1)] × [(f₂/f₁)^{s+1} - 1].</li>
    <li>Jika s = -1 (-3 dB/oktaf): Area = G₁ f₁ ln(f₂ / f₁).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Segmen lereng -3 dB/oktaf dari f₁ = 100 Hz (G₁ = 0,04 g²/Hz) ke f₂ = 200 Hz (G₂ = 0,02 g²/Hz) memiliki luas 0,04×100×ln(2) = 2,773 g² (RMS = 1,67 g).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan memakai rata-rata aritmetika pada rentang dekade lebar dapat meleset &gt; 30%.</p>

  <h4>Keterkaitan</h4>
  <p>Standar perhitungan profil uji getaran acak transportasi Bab 18.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 20.</p>

  </details>

  <details>
  <summary><h3>C. Penjumlahan RMS dari Beberapa Pita Frekuensi Terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan nilai RMS dari beberapa sub-pita frekuensi menggunakan metode akar jumlah kuadrat (RSS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi (luas PSD) selalu dijumlahkan secara linier.</li>
    <li>RMS tidak pernah dijumlahkan langsung secara aljabar.</li>
    <li>Berguna untuk melacak persentase energi tiap pita (misal rendah, tengah, tinggi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RMS_i kontribusi RMS sub-pita ke-i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>RMS_total = √(RMS₁² + RMS₂² + ... + RMS_k²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga pita memiliki RMS 1,2 g, 2,0 g, dan 1,6 g. Totalnya adalah √(1,44 + 4,00 + 2,56) = 2,83 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Sub-pita tidak boleh saling tumpang tindih agar energi tidak terhitung ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip yang sama dengan hukum Parseval pada FFT.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>D. Batas Kepercayaan Statistik Nilai RMS Rekaman Pendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa nilai RMS dari rekaman sinyal acak berdurasi terlalu singkat masih berfluktuasi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif acak ε_r = 1 / (2 √(BT)).</li>
    <li>B = lebar pita analisis (Hz), T = durasi rekaman total (s).</li>
    <li>Makin besar produk BT, makin stabil angka RMS terukur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BT produk bandwidth-waktu (jumlah derajat kebebasan statistik n = 2BT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk galat standar ≤ 5%: BT ≥ 100.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sinyal pita lebar B = 100 Hz yang direkam T = 2 detik (BT = 200), galat relatif acak taksiran RMS adalah 1/(2√200) = 3,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sinyal pita sempit (B = 1 Hz), dibutuhkan perekaman jauh lebih panjang (T ≥ 100 detik).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penentuan panjang rekaman pada Bab 21.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 8, hal. 249-260.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan RMS dengan Simpangan Puncak 3σ (Distribusi Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir beban maksimum sesaat yang hampir pasti tidak terlampaui selama getaran acak Gaussian tunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang sinyal berada di dalam ±1σ adalah 68,3%.</li>
    <li>Di dalam ±2σ adalah 95,4%.</li>
    <li>Di dalam ±3σ adalah 99,73% (standar praktis puncak desain).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ = x_rms (bila μ = 0); batas desain puncak = 3 × x_rms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>a_peak,design ≈ 3 × G_rms.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen elektronik yang mengalami getaran acak 6,0 g RMS sebaiknya dirancang mampu menahan beban puncak statistik setara 3 × 6,0 = 18,0 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sinyal non-Gaussian berimpak (kurtosis &gt; 3), puncak nyata sering menembus 4σ hingga 6σ.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama kurtosis Bab 4 dan kelelahan tiga-pita Bab 19.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 3.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kurtosis Sinyal Getaran sebagai Petunjuk Impak Berkala Sekilas</h2></summary>

<p><strong>Catatan:</strong> Nilai RMS bisa tetap tampak tenang ketika bantalan mulai retak ringan dan memicu tumbukan mikro sesaat. Kurtosis menangkap keekoran puncak tajam sinyal tersebut jauh lebih dini.</p>

  <details>
  <summary><h3>A. Definisi Momen Keempat dan Nilai Kurtosis Baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kurtosis sebagai ukuran ketajaman distribusi amplitudo dan beratnya ekor (tail heaviness) sinyal waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurtosis baku (Pearson) K = E[(x - μ)⁴] / σ⁴.</li>
    <li>Excess kurtosis = K - 3 (bernilai 0 untuk distribusi Gaussian).</li>
    <li>Selalu pastikan perangkat lunak memakai definisi baku (3) atau excess (0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K kurtosis tanpa dimensi; μ rata-rata; σ standar deviasi (RMS bila μ = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>K = [ (1/N) Σ (x_i - μ)⁴ ] / [ (1/N) Σ (x_i - μ)² ]².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal derau acak Gaussian murni memiliki K = 3,0, sedangkan gelombang sinus murni memiliki K = 1,5 (lebih tumpul dari lonceng Gaussian).</p>

  <h4>Batas Cakupan</h4>
  <p>Karena berpangkat 4, satu glitch listrik atau ketukan sensor dapat mendongkrak K melonjak tajam.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan sebagai pelengkap crest factor Bab 1C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.3.</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi Nilai Kurtosis pada Kondisi Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rentang kurtosis tipikal untuk sinyal sehat, acak, hingga cacat impak dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>K ≈ 1,5: didominasi sinus murni (unbalance).</li>
    <li>K ≈ 3,0: derau acak Gaussian normal.</li>
    <li>K &gt; 3,5–5,0+: keberadaan lonjakan impak tajam (misal goresan awal bantalan/gigi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang perhatian awal K ≥ 4,0 (definisi baku).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pantau nilai K bersama RMS; K sensitif pada tahap dini cacat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat cacat kulit bantalan pertama kali muncul, RMS mungkin hanya naik dari 1,2 menjadi 1,3 mm/s, tetapi kurtosis dapat melonjak dari 3,0 menjadi 6,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada tahap cacat lanjut yang sudah sangat kasar, tumbukan saling bertindih sehingga K dapat kembali turun mendekati 3,0!</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan kurtosis bila dilihat sendirian tanpa RMS.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Wiley, Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Kurtosis Peka pada Impak Pendek Berenergi Kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pengaruh aljabar pangkat empat terhadap rasio lonjakan tinggi sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak 5σ menyumbang 5⁴ = 625× pada pembilang kurtosis, tetapi hanya 5² = 25× pada pembilang RMS.</li>
    <li>Impak jarang selama 1% durasi tetap mendongkrak K drastis.</li>
    <li>Lebih stabil terhadap satu puncak tunggal ekstrem dibanding crest factor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sensitivitas puncak: pangkat 4 (K) vs pangkat 2 (RMS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji pengaruh outlier: buang satu sampel artefak listrik dan hitung ulang K.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu lonjakan 10σ pada 1 sampel dari 10.000 sampel menambah varians hanya 1%, tetapi menaikkan nilai kurtosis sebesar +1,0 penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib memeriksa sinyal waktu untuk memastikan kenaikan K bukan berasal dari sentuhan kabel atau gangguan listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan pencegahan artefak kabel Buku 33 Bab 12.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 3.2.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Kurtosis vs Crest Factor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan statistik kurtosis yang merata-ratakan seluruh rekaman terhadap crest factor yang hanya memakai satu puncak tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Crest factor hanya bergantung pada satu titik |x|_max (sangat rapuh oleh outlier).</li>
    <li>Kurtosis mengikutsertakan seluruh N sampel rekaman.</li>
    <li>Keduanya ideal dipakai berdampingan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CF = x_peak / x_rms; K = momen ke-4 / σ⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk sinyal sinus murni: CF = 1,414 dan K = 1,5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rekaman uji yang memiliki satu glitch besar, CF melesat tidak wajar sementara kurtosis berubah lebih proporsional sesuai kepadatan impuls. Latihan: sinus 4,0 g peak memiliki CF = 1,414; tentukan g_rms (kunci: 2,83 g).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai CF dan K sama-sama kehilangan makna bila sinyal mengalami clipping ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemeriksaan statistik amplitudo Bab 16.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.3.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Bandpass Filter pada Nilai Kurtosis (Pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat mengapa kurtosis dihitung pada pita frekuensi tinggi lebih tajam mengungkap impak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di pita lebar penuh, sinus besar 1× RPM mengaburkan impuls mikro frekuensi tinggi (menarik K turun ke 1,5).</li>
    <li>Menyaring sinyal di atas 1–2 kHz mengisolasi impuls sehingga K melonjak.</li>
    <li>Dasar konseptual teknik spectral kurtosis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filtered kurtosis pada pita frekuensi resonansi bantalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu catat pita frekuensi yang dipakai saat melaporkan nilai kurtosis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan rusak pada kipas dengan unbalance kuat mungkin hanya memiliki K = 2,2 pada pita 10–1.000 Hz, namun melonjak ke K = 9,0 setelah difilter di pita 2–8 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis spectral kurtosis / kurtogram mendalam berada di ranah Perawatan Prediktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin batas cakupan analisis spektrum lanjut.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Bab 5.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Mengabaikan Jumlah Sampel dan Bias DC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan rekaman cukup panjang dan nilai rata-rata μ dikurangkan (detrend) sebelum menghitung kurtosis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Offset DC besar mendistorsi momen ke-2 dan ke-4 bila tidak dihilangkan.</li>
    <li>Rekaman terlalu pendek menghasilkan varians estimasi K yang besar.</li>
    <li>Gunakan minimal beberapa ribu sampel independen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Detrending pengurangan nilai rata-rata μ sebelum pemangkatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu hitung σ dan K pada sinyal y_i = x_i - mean(x).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung kurtosis pada rekaman pendek 200 sampel derau Gaussian dapat memberi nilai acak antara 2,2 hingga 4,5 tanpa ada cacat fisik. Latihan: untuk 10.000 sampel sinyal y dengan μ = 0, sebutkan langkah wajib sebelum pangkat 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan durasi rekaman panjang yang dibahas pada Bab 21.</p>

  <h4>Keterkaitan</h4>
  <p>Konsistensi akuisisi data statistik yang sahih.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Spektrum Pita Lebar dan Pita Sempit pada Data Getaran Acak</h2></summary>

<p><strong>Catatan:</strong> Membedakan energi acak pita lebar (white noise, turbulensi) dari proses acak pita sempit (struktur teresonansi) sangat penting karena keduanya memberi bentuk sinyal waktu dan respons lelah berbeda.</p>

  <details>
  <summary><h3>A. Karakteristik Proses Acak Pita Lebar (Broadband)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali sinyal acak yang energinya tersebar merata melintasi rentang frekuensi luas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derau putih ideal memiliki PSD konstan untuk semua frekuensi.</li>
    <li>Dalam praktik, band-limited white noise datar pada rentang tertentu (misal 20–2.000 Hz).</li>
    <li>Bentuk gelombang waktu tampak padat dan tidak teratur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BW / f_c rasio lebar pita terhadap frekuensi pusat besar (≫ 0,2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek kerataan kurva PSD melintasi satu dekade frekuensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Getaran kavitasi atau aliran fluida turbulen dalam pipa bertekanan menghasilkan PSD broadband mendatar di rentang 200–2.000 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Derau putih ideal tak berhingga tidak ada di alam karena energinya tak terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Pembanding utama terhadap spektrum pita sempit pada Subbab 5B.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.5.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik Proses Acak Pita Sempit (Narrowband)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali sinyal acak yang energinya terkumpul di sekitar satu frekuensi pusat f_0 (misalnya respons resonansi struktur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sinyal waktu mirip sinusoid berfrekuensi f_0 tetapi amplitudonya mengembang-kempis secara acak.</li>
    <li>Satu siklus waktu hanya berpotongan dengan sumbu nol sekitar 2× f_0 per detik.</li>
    <li>Selubung amplitudo mengikuti distribusi Rayleigh (bila sinyal Gaussian).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BW_3dB = 2ζ f_n lebar pita setengah daya pada resonansi SDOF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rasio lebar pita relatif = Δf_3dB / f_n = 2ζ = 1 / Q.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Struktur berfrekuensi alami 100 Hz (ζ = 0,02) yang diterpa white noise menghasilkan output pita sempit berlebar pita hanya 4 Hz (98–102 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Diperlukan durasi perekaman jauh lebih panjang untuk menstabilkan estimasi PSD puncak sempit.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat filter resonansi pada Bab 6.</p>
  <p><strong>Sumber:</strong> Newland, D. E. (1993), An Introduction to Random Vibrations (Ed. 3), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Derau Putih vs Derau Merah/Merah Muda (Pink Noise)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal pola penurunan energi PSD terhadap frekuensi pada sinyal alam dan lingkungan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>White noise: 0 dB/oktaf (PSD datar).</li>
    <li>Pink noise: -3 dB/oktaf (energi sama tiap pita oktaf).</li>
    <li>Brownian/red noise: -6 dB/oktaf (didominasi frekuensi sangat rendah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan spektrum PSD dalam dB/oktaf.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konversi kecepatan ke percepatan menaikkan kemiringan PSD sebesar +6 dB/oktaf (pengali ω²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>PSD perpindahan datar (0 dB/oktaf) setara dengan PSD kecepatan +6 dB/oktaf dan PSD percepatan +12 dB/oktaf.</p>

  <h4>Batas Cakupan</h4>
  <p>Penting diperhatikan saat mengonversi profil uji lintas satuan x, v, a.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan integrasi sinyal Bab 2C.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 20.</p>

  </details>

  <details>
  <summary><h3>D. Frekuensi Lintas-Nol (Zero-Crossing) dan Jumlah Puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan statistik rata-rata laju lintas-nol (f_0+) dan rasio ketidakteraturan α untuk menilai apakah sinyal mendekati pita sempit atau lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal pita sempit: jumlah puncak positif per detik ≈ f_0+ (α ≈ 1).</li>
    <li>Sinyal pita lebar: banyak puncak kecil menumpang di atas gelombang utama (α ≪ 1).</li>
    <li>Digunakan sebagai masukan perhitungan umur lelah (fatigue).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α = f_0+ / ν_p faktor ketidakteraturan (irregularity factor) ∈ [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung momen spektral m_k = ∫ f^k G(f) df; f_0+ = √(m₂ / m₀), ν_p = √(m₄ / m₂).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk respons resonansi murni berredaman kecil, nilai α sangat dekat dengan 0,98–0,99 sehingga siklus tegangan mudah dihitung.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sinyal pita lebar (α &lt; 0,7), perhitungan lelah wajib memakai metode rainflow atau Dirlik.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pengantar analisis kelelahan acak Bab 19.</p>
  <p><strong>Sumber:</strong> Dirlik, T. (1985) &amp; Newland, D. E. (1993), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Distribusi Selubung Rayleigh pada Proses Pita Sempit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peluang puncak amplitudo sinyal acak pita sempit Gaussian mengikuti kurva Rayleigh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak sesaat selalu positif dengan rata-rata puncak = 1,253 σ.</li>
    <li>Peluang puncak melebihi level a adalah exp(-a² / (2σ²)).</li>
    <li>Berguna untuk memprediksi berapa kali puncak melampaui batas kritis dalam 1 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p(A) = (A/σ²) exp(-A²/(2σ²)) fungsi rapat probabilitas Rayleigh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>P(A &gt; kσ) = exp(-k² / 2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang satu puncak melampaui 3σ adalah exp(-4,5) = 1,11%, dan melampaui 4σ hanya exp(-8) = 0,0335%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sahih untuk sinyal acak Gaussian pita sempit.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada estimasi puncak rekaman panjang Bab 16.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.3.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan Pita Lebar vs Pita Sempit pada Resolusi FFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan resolusi Δf jauh lebih sempit daripada lebar pita setengah daya Δf_3dB puncak resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila Δf &gt; Δf_3dB, puncak resonansi terpotong dan tinggi PSD terukur jauh lebih rendah dari aslinya.</li>
    <li>Aturan praktis: gunakan minimal 4–8 bin frekuensi di dalam puncak 3 dB (Δf ≤ BW_3dB / 4).</li>
    <li>Mengurangi bias error estimasi PSD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias error spektral akibat resolusi terlalu kasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek Δf ≤ (2ζ f_n) / 4 = 0,5 ζ f_n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Puncak resonansi f_n = 100 Hz dengan ζ = 0,02 memiliki BW_3dB = 4 Hz; resolusi FFT wajib diatur Δf ≤ 1,0 Hz (lebih baik 0,5 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan ini menjadi inti pemilihan lebar pita analisis pada Bab 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori pita sempit ke praktik setting analyzer.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 8.5.</p>

  </details>

  <details>
  <summary><h3>G. Mengapa Analisis Pita Oktaf Dipakai pada Getaran Lingkungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami penggunaan pita 1/1 dan 1/3 oktaf untuk merangkum energi lebar pita pada kabin kendaraan dan akustik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar pita 1/3 oktaf bertambah sebanding frekuensi pusat (23% f_c).</li>
    <li>Menyederhanakan kurva PSD bergerigi menjadi batang-batang bersih.</li>
    <li>Kurang tajam untuk memisahkan harmonik mesin rapat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_upper = 2^{1/3} f_lower ≈ 1,26 f_lower (1/3 oktaf).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan 1/3 oktaf untuk kenyamanan lingkungan dan PSD pita sempit untuk evaluasi resonansi komponen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f_c = 100 Hz, satu pita 1/3 oktaf mencakup frekuensi 89,1 Hz hingga 112,2 Hz (lebar pita 23,1 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai pita 1/3 oktaf untuk diagnosis celah bantalan atau 2× RPM vs 100 Hz.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan lebar pita spektrum sebelum respons SDOF Bab 6.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Respon Sistem Satu Derajat Kebebasan terhadap Eksitasi Acak Tingkat Pengantar</h2></summary>

<p><strong>Catatan:</strong> Sistem linier bertindak sebagai pengali fungsi transfer |H(f)|² terhadap PSD masukan. Bab ini memperkenalkan relasi input-output acak dan persamaan Miles sebagai alat hitung cepat klasik.</p>

  <details>
  <summary><h3>A. Relasi Input-Output PSD pada Sistem Linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan mendasar antara PSD masukan G_xx(f) dan PSD keluaran G_yy(f) melalui kuadrat fungsi respons frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>G_yy(f) = |H(f)|² · G_xx(f).</li>
    <li>Tidak bergantung pada informasi fasa masukan.</li>
    <li>Resonansi sistem memperkuat energi masukan lokal sebesar Q² = 1/(2ζ)².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H(f) fungsi respons frekuensi (FRF); Q = 1/(2ζ) faktor amplifikasi kualitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk sistem linier tanpa korelasi antar sumber: G_out(f) = |H(f)|² G_in(f).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika struktur memiliki Q = 10 (ζ = 0,05) di f_n = 50 Hz, PSD percepatan keluaran tepat di 50 Hz melonjak hingga 10² = 100× lebih tinggi dari PSD masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sistem linier invarian waktu (LTI).</p>

  <h4>Keterkaitan</h4>
  <p>Landasan penurunan persamaan Miles pada Subbab 6B.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 6.1, hal. 173-179.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Miles untuk Estimasi Cepat G_rms Keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai percepatan RMS keluaran sistem SDOF ketika diterpa masukan white noise datar di sekitar f_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Miles: G_rms,out = √[(π/2) · f_n · Q · P_in].</li>
    <li>Cocok untuk saringan cepat desain dudukan komponen elektronik atau braket.</li>
    <li>Sangat akurat bila PSD masukan datar dalam ±1 oktaf di sekitar f_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n frekuensi alami (Hz); Q = 1/(2ζ); P_in PSD percepatan masukan di f_n (g²/Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_rms,out = √[(π / 2) × f_n × Q × P_in].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Braket elektronik (f_n = 200 Hz, Q = 10) dikenai PSD datar P_in = 0,04 g²/Hz menghasilkan keluaran G_rms = √[(π/2)×200×10×0,04] = √125,66 = 11,21 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Miles mengasumsikan redaman ringan dan spektrum masukan datar; tidak bekerja terbalik dari output ke input.</p>

  <h4>Keterkaitan</h4>
  <p>Alat verifikasi cepat terhadap hasil simulasi random vibration FEA.</p>
  <p><strong>Sumber:</strong> Miles, J. W. (1954), J. Aeronaut. Sci. 21(11) &amp; Rao, S. S. (2018), Subbab 14.6.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Nilai Desain 3σ dari Hasil Persamaan Miles</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah G_rms hasil persamaan Miles menjadi beban percepatan puncak statistik 3σ untuk pemeriksaan tegangan statik ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>G_peak,3σ = 3 × G_rms,out.</li>
    <li>Peluang beban sesaat berada di bawah nilai ini adalah 99,73%.</li>
    <li>Gaya ekuivalen F_eq = m × G_peak,3σ × g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G_peak,3σ beban puncak 3-sigma (g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_peak,3σ = 3 × √[(π/2) · f_n · Q · P_in].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk braket 6B (G_rms = 11,21 g RMS), beban puncak desain 3σ adalah 33,63 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Bersifat konservatif untuk satu mode tunggal, namun tidak memperhitungkan kontribusi mode-mode tinggi pada sistem MDOF.</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan ke analisis kelelahan 3-pita Bab 19.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 3.5.</p>

  </details>

  <details>
  <summary><h3>D. Estimasi Simpangan Relatif RMS (X_rms)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung celah gerak bebas minimum agar komponen di atas isolator tidak membentur casing selama getaran acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>z_rms (m) = 9,81 × G_rms,out / (2π f_n)².</li>
    <li>Dalam milimeter: z_rms (mm) ≈ 248,4 × G_rms,out / f_n².</li>
    <li>Celah bebas desain minimum disarankan ≥ 3 × z_rms.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z_rms simpangan relatif RMS (mm); f_n frekuensi alami (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>z_3σ (mm) = 3 × 248,4 × G_rms,out / f_n².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dudukan isolator elektronik (f_n = 25 Hz) dengan G_rms,out = 2,0 g memiliki z_rms = 0,79 mm dan simpangan puncak 3σ = 2,38 mm (siapkan celah ≥ 2,5 mm).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini akurat untuk mode pertama dominan berredaman kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Pencegahan benturan stopper seperti pada Buku 33 Bab 3G.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.6.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Persamaan Miles Meleset (Aturan Satu Oktaf)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi saat spektrum PSD masukan miring tajam atau berlekuk sehingga wajib integrasi numerik penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika PSD berubah drastis di rentang [0,5 f_n; 2 f_n], rumus Miles dapat meleset besar.</li>
    <li>Pada sistem berredaman besar (Q &lt; 5), energi di luar puncak f_n ikut mendominasi.</li>
    <li>Lakukan integrasi numerik Σ |H(f_k)|² G_in(f_k) Δf untuk akurasi penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan satu oktaf (one-octave rule): cek kerataan PSD dari f_n/√2 ke √2·f_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bila rasio PSD maksimum/minimum di pita satu oktaf &gt; 2, gunakan integrasi numerik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika f_n berada tepat di tepi tebing cutoff PSD masukan (misal 20 Hz), Miles menaksir terlalu tinggi karena tidak tahu energi di bawah 20 Hz bernilai nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Miles hanyalah estimasi awal yang cepat, bukan pengganti analisis akhir untuk spektrum berbentuk kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi hasil getaran acak Bab 18.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 6.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Fenomena Berdenyut (Beating) dari Dua Harmonik Berfrekuensi Berdekatan</h2></summary>

<p><strong>Catatan:</strong> Suara dengung &#x27;wuu-wuu-wuu&#x27; pada ruangan berisi dua pompa kembar yang berputar sedikit berbeda adalah wujud nyata fenomena beating. Bab ini menjelaskan matematika dan bahaya salah ukurnya.</p>

  <details>
  <summary><h3>A. Persamaan Matematika dan Frekuensi Denyut f_beat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas penjumlahan trigonometri untuk dua gelombang sinus berfrekuensi f₁ dan f₂ yang berdekatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>A sin(2πf₁t) + A sin(2πf₂t) = 2A cos[π(f₁-f₂)t] sin[π(f₁+f₂)t].</li>
    <li>Frekuensi pembawa (carrier): f_avg = (f₁ + f₂) / 2.</li>
    <li>Frekuensi selubung denyut (beat): f_beat = |f₁ - f₂|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_beat = |f₁ - f₂| (Hz); T_beat = 1 / f_beat periode denyut (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Amplitudo puncak total naik hingga 2A saat sefasa, lalu turun ke nol saat berlawanan fasa 180°.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa identik berputar pada 1.480 RPM (24,67 Hz) dan 1.495 RPM (24,92 Hz) menciptakan denyutan keras setiap T_beat = 1 / 0,25 = 4,0 detik (f_beat = 0,25 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku paling dramatis bila kedua sumber memiliki amplitudo yang sebanding.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan superposisi harmonik Bab 8.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 3.2, hal. 270-273.</p>

  </details>

  <details>
  <summary><h3>B. Efek Amplitudo Tidak Sama (Beat Modulasi Parsial)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas maksimum dan minimum selubung ketika dua sumber memiliki amplitudo berbeda A₁ dan A₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo puncak maksimum: A_max = A₁ + A₂.</li>
    <li>Amplitudo lembah minimum: A_min = |A₁ - A₂|.</li>
    <li>Persen modulasi = [(A_max - A_min)/(A_max + A_min)] × 100%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A₁, A₂ amplitudo kedua komponen sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>RMS gabungan rata-rata jangka panjang = √[(A₁² + A₂²)/2] (bila A₁, A₂ adalah 0-P).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Campuran gelombang 3,0 mm/s dan 1,0 mm/s berfrekuensi selisih 0,5 Hz menghasilkan selubung berayun antara 2,0 mm/s dan 4,0 mm/s setiap 2 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan sesaat pada vibrometer saku dapat tampak berubah-ubah liar bila waktu rata-rata lebih pendek dari T_beat.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah catat nilai ISO 20816 saat mesin kembar berjalan.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 2.1.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Pengukuran Beating Memerlukan Waktu Rekam Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan durasi minimum perekaman spektrum FFT agar dua puncak f₁ dan f₂ tidak menyatu menjadi satu puncak lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resolusi wajib lebih halus daripada f_beat: Δf ≤ f_beat / 3.</li>
    <li>Karena T = 1/Δf, waktu rekam minimal T ≥ 3 / f_beat.</li>
    <li>Contoh: selisih 0,25 Hz butuh T ≥ 12 detik per blok!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δf ≤ |f₁ - f₂| / 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan N_lines besar (3.200 atau 6.400) dengan f_max rendah agar Δf cukup halus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f_beat = 0,5 Hz, merekam blok hanya 1 detik (Δf = 1,0 Hz) menyatukan kedua puncak menjadi satu bukit tunggal; merekam 6 detik (Δf = 0,167 Hz) memisahkan kedua puncak secara tajam.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung kriteria resolusi Bab 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi identifikasi dua mesin kembar atau frekuensi slip motor (Bab 11).</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 11.</p>

  </details>

  <details>
  <summary><h3>D. Beating pada Motor Induksi (Slip Frequency vs 2× Line Freq)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penyebab klasik denyut bunyi dan getaran pada motor listrik 2 kutub.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi sinkron 2-kutub (50 Hz) = 3.000 RPM; motor berputar di bawahnya (misal 2.970 RPM = 49,5 Hz).</li>
    <li>2× RPM (99,0 Hz) berdekatan dengan 2× frekuensi listrik (100,0 Hz).</li>
    <li>Menghasilkan f_beat = 1,0 Hz (atau 2× frekuensi slip f_s).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_slip = (N_sync - N_actual) / 60; f_p = p × f_slip (pole pass frequency).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji matikan daya listrik sesaat: komponen 2× line freq hilang instan (&lt; 0,1 s), sedangkan komponen mekanik meluruh lambat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 2.970 RPM pada grid 50 Hz menunjukkan denyut amplitudo 1 kali per detik akibat interferensi 99 Hz mekanis dan 100 Hz elektromagnetik.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan fenomena beating dengan harmonisa listrik Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan penting pada analisis spektrum motor listrik.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 2.1.</p>

  </details>

  <details>
  <summary><h3>E. Cara Mengurangi Gangguan Beating di Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan solusi operasional cepat untuk menghilangkan fenomena denyut yang mengganggu penghuni atau sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah kecepatan salah satu unit VFD sebesar 2–5% untuk menjauhkan f_beat ke rentang tidak mengganggu.</li>
    <li>Pasang isolator getaran agar energi dari unit A tidak merambat ke rangka unit B.</li>
    <li>Lakukan balancing presisi pada unit beramplitudo terbesar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Decoupling getaran mekanis antar dua fondasi mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi dengan uji ON/OFF tunggal masing-masing unit terlebih dahulu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggeser frekuensi VFD pompa kedua dari 49,0 Hz ke 47,0 Hz mengubah denyut lambat menjengkelkan 0,5 Hz menjadi 2,0 Hz yang jauh lebih tenang secara persepsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa agar frekuensi baru tidak jatuh tepat pada kecepatan kritis atau resonansi pipa.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan isolasi rangka Buku 33.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 3.2.</p>

  </details>

  <details>
  <summary><h3>F. Beating pada Respons Getaran Transien Mendekati Resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan beating yang terjadi saat gaya eksitasi harmonik ω sedikit berbeda dari frekuensi alami ω_n sistem berredaman sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi lengkap = respons transien bebas (ω_n) + respons tunak paksa (ω).</li>
    <li>Interferensi keduanya membentuk denyut f_beat = |ω - ω_n|/(2π).</li>
    <li>Denyut akhirnya menghilang seiring peluruhan redaman e^{-ζω_n t}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_decay = 1 / (ζ ω_n) konstanta waktu peluruhan transien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Amplitudo puncak sesaat beat dapat mencapai hampir 2× amplitudo tunak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem berredaman kecil (ζ = 0,01, f_n = 10 Hz, ω_n = 62,83 rad/s) yang didorong gaya 10,5 Hz mengalami denyut 0,5 Hz dengan τ = 1/(ζ·ω_n) = 1,59 detik sehingga peluruhan hingga tunak (~5τ) memakan waktu sekitar 8 detik (bukan 50 detik). Latihan: hitung 5τ bila f_n = 5 Hz dan ζ = 0,02 (kunci: 7,96 s).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada sistem berredaman sedang (ζ &gt; 0,05), transien cepat menghilang sehingga beating resonan jarang terlihat.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pemahaman respons transien sebelum nonlinier Bab 9.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 3.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Superposisi Harmonik dan Bentuk Gelombang Hasil Gabungannya</h2></summary>

<p><strong>Catatan:</strong> Satu spektrum FFT dengan 1× dan 2× RPM dapat menghasilkan bentuk gelombang waktu yang sangat berbeda tergantung beda fasa relatifnya. Bab ini menghubungkan spektrum frekuensi dengan bentuk gelombang waktu.</p>

  <details>
  <summary><h3>A. Pengaruh Beda Fasa pada Superposisi 1× dan 2×</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa amplitudo puncak (dan crest factor) sinyal waktu bergantung tajam pada sudut fasa φ di antara harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x(t) = A₁ sin(ωt) + A₂ sin(2ωt + φ).</li>
    <li>Walaupun RMS total tetap sama untuk semua nilai φ, puncak positif/negatif berubah drastis.</li>
    <li>Fasa φ penting saat membaca bentuk gelombang misalignment atau retak poros.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>φ beda fasa relatif harmonik ke-2 terhadap fundamental.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>RMS_total = √[(A₁² + A₂²)/2] tidak bergantung pada φ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A₁ = 2,0 mm/s dan A₂ = 1,0 mm/s, RMS selalu 1,58 mm/s, tetapi puncak maksimum berubah dari ~2,6 mm/s menjadi ~3,0 mm/s saat φ digeser.</p>

  <h4>Batas Cakupan</h4>
  <p>Spektrum amplitudo FFT biasa membuang informasi fasa φ sehingga tidak bisa membedakan kedua sinyal tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca memaknai spektrum non-linier dan kelonggaran Bab 17.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 2.3.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Gelombang Kotak dan Segitiga dari Deret Fourier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa gaya kejut periodik atau tumbukan menghasilkan deret harmonik ganjil/genap panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang kotak simetris tersusun dari harmonik ganjil (1, 3, 5, 7, ...) beramplitudo 1/n.</li>
    <li>Sudut tajam pada gelombang waktu selalu membutuhkan harmonik frekuensi tinggi.</li>
    <li>Ciri penting untuk mengenali benturan kelonggaran atau gesekan (rubbing).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret Fourier: x(t) = a₀ + Σ [a_n cos(nωt) + b_n sin(nωt)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Makin tajam puncak gelombang waktu (truncated/clipped), makin panjang ekor harmoniknya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal sinus yang terpotong rata di puncak atas (karena benturan stopper atau clipping ADC) langsung memunculkan deret puncak 3×, 5×, 7×, dan 9× RPM pada spektrum.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan inspeksi gelombang waktu untuk membedakan clipping alat dari kelonggaran mekanik nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke ketidaklinieran kelonggaran Bab 17 dan Bab 22.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 1.11.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip Superposisi pada Sistem Linier vs Runtuhnya pada Nonlinier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan syarat sahih superposisi: sistem linier memberi respons f(x₁ + x₂) = f(x₁) + f(x₂), sementara sistem nonlinier menciptakan frekuensi baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem linier, input 10 Hz + 25 Hz hanya menghasilkan output di 10 Hz dan 25 Hz.</li>
    <li>Pada sistem nonlinier, muncul frekuensi kombinasi penjumlahan/selisih (15 Hz, 35 Hz) dan harmonik baru (20 Hz, 30 Hz, 50 Hz).</li>
    <li>Ciri khas utama untuk mendeteksi perilaku nonlinier.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi kombinasi: |m·f₁ ± n·f₂| (intermodulation products).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji superposisi: gandakan amplitudo gaya masukan; jika keluaran tidak naik tepat 2× lipat, sistem bersifat nonlinier.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua frekuensi 10 Hz dan 25 Hz yang masuk ke bantalan longgar dapat membangkitkan puncak baru pada 15 Hz (25-10) dan 35 Hz (25+10) yang tidak ada pada masing-masing sumber.</p>

  <h4>Batas Cakupan</h4>
  <p>Superposisi gagal penuh bila terdapat celah benturan atau pegas nonlinier kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke Bab 9 (pegas nonlinier).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.1.</p>

  </details>

  <details>
  <summary><h3>D. Asimetri Gelombang Waktu (Truncated Waveform)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali puncak gelombang waktu yang terpotong hanya di satu sisi (atas atau bawah) sebagai tanda fisik pembatas gerak satu arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila poros membentur dinding/bantalan di sisi bawah saja, bagian bawah gelombang tampak rata/terpotong.</li>
    <li>Menciptakan komponen harmonik genap (2×, 4×, 6×) dan ganjil sekaligus.</li>
    <li>Nilai kemiringan distribusi (skewness) menyimpang dari nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skewness S_k = E[(x - μ)³] / σ³ (simetris = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa gelombang waktu mentah tanpa rata-rata saat terlihat banyak harmonik 1×–10× pada FFT.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros yang mengangkat dan memukul rumah bantalan hanya pada setengah siklus menghasilkan skewness negatif/positif mencolok beserta tangga harmonik panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa juga polaritas sensor bila melihat asimetri tak terduga.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan kelonggaran mekanik pada Bab 17 &amp; Bab 22.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Bab 4.</p>

  </details>

  <details>
  <summary><h3>E. Penjumlahan Vektor Fasor Dua Sumber Satu Frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penjumlahan dua gelombang sinus berfrekuensi sama menggunakan diagram fasor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R = √(A₁² + A₂² + 2 A₁ A₂ cos φ).</li>
    <li>Sefasa (φ = 0°): R = A₁ + A₂ (saling menguatkan).</li>
    <li>Berlawanan fasa (φ = 180°): R = |A₁ - A₂| (saling meniadakan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A₁, A₂ amplitudo fasor; φ sudut beda fasa (derajat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan aturan kosinus saat menggabungkan dua sinyal sinkron.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua sumber 2,0 mm/s dengan beda fasa 120° menghasilkan resultan √(4 + 4 + 2×4×(-0,5)) = 2,00 mm/s (tetap 2,0 mm/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip ini juga melandasi teknik active vibration control dan balancing.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup dasar penjumlahan harmonik sebelum memasuki materi nonlinier.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 2.1.</p>

  </details>

  <details>
  <summary><h3>F. Perbedaan Amplitudo RMS vs Peak-to-Peak pada Sinyal Multi-Harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa hubungan √2 tidak lagi berlaku bila sinyal terdiri dari beberapa harmonik sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor puncak (CF) sinyal dua harmonik dapat jauh melampaui 1,414 maupun turun di bawahnya.</li>
    <li>Selalu ukur RMS sejati (true RMS) dari domain waktu atau akar jumlah kuadrat FFT.</li>
    <li>Hindari membagi nilai P-P sembarang dengan 2,828.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>True RMS vs konversi sinus tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>RMS = √(Σ A_k,rms²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal 2,0 mm/s RMS (1×) + 2,0 mm/s RMS (2×) sefasa memiliki RMS gabungan √(4+4) = 2,83 mm/s RMS, sedangkan puncak masing-masing 2,83 mm/s sehingga puncak sesaat gabungan maksimum mencapai 5,66 mm/s (2× puncak satu komponen, atau 2,83× nilai RMS satu komponen). Latihan: hitung RMS dan puncak maksimum untuk 3,0 mm/s RMS (1×) + 1,0 mm/s RMS (2×) (kunci: 3,16 mm/s RMS; 5,66 mm/s puncak).</p>

  <h4>Batas Cakupan</h4>
  <p>Relevan terhadap evaluasi ISO 20816 dan batas simpangan mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin satuan Buku 33 Bab 8F.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 1.2.</p>

  </details>

  <details>
  <summary><h3>G. Latihan Membaca Pola Harmonik Singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan latihan cepat membedakan pola gelombang waktu sinus tunggal, beating, dan multi-harmonik terpotong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinus murni: 1 puncak FFT, CF ≈ 1,41, K ≈ 1,5.</li>
    <li>Beating: 2 puncak rapat FFT, selubung mengayun teratur.</li>
    <li>Terpotong/benturan: deret panjang harmonik FFT, K &gt; 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Triad diagnosis visual: FFT + Waveform + Statistik (CF, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Biasakan selalu membuka ketiga grafik bersama saat mengevaluasi data lapangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memeriksa gelombang waktu 1 detik di samping spektrum FFT, teknisi langsung membedakan sinyal unbalance murni dari deretan benturan kelonggaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum bagian deterministik-acak sebelum beralih ke dinamika nonlinier Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual menuju Bab 9 sampai Bab 10.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 1 &amp; 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pegas Nonlinier Mengeras (Hardening) dan Melunak (Softening)</h2></summary>

<p><strong>Catatan:</strong> Pada amplitudo besar, banyak elemen mesin tidak lagi mematuhi hukum Hooke linier. Bab ini memperkenalkan persamaan Duffing untuk membedakan pegas mengeras (hardening) dan melunak (softening).</p>

  <details>
  <summary><h3>A. Persamaan Pegas Duffing dan Tanda Parameter α</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan gaya pemulih kubik F(x) = k·x + α·x³ untuk memodelkan ketidaklinieran elastik simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>α &gt; 0: pegas mengeras (hardening spring), kekakuan bertambah saat simpangan membesar.</li>
    <li>α &lt; 0: pegas melunak (softening spring), kekakuan melemah saat simpangan membesar.</li>
    <li>α = 0: mereduksi menjadi hukum Hooke linier.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k kekakuan linier (N/m); α koefisien nonlinier kubik (N/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>m·ẍ + c·ẋ + k·x + α·x³ = F₀ cos(ωt).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan karet kompresi berdefleksi besar umumnya bersifat hardening (α &gt; 0), sedangkan pendulum gravitasi (sin θ ≈ θ - θ³/6) bersifat softening (α &lt; 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Model kubik paling akurat untuk simpangan sedang dan penampang simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi kurva resonansi loncat pada Bab 10.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.2-13.5.</p>

  </details>

  <details>
  <summary><h3>B. Ketergantungan Frekuensi Alami terhadap Amplitudo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada sistem nonlinier, frekuensi alami ω_eff bukan konstanta tetap melainkan bergantung pada amplitudo gerak A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hardening (α &gt; 0): makin besar amplitudo, makin tinggi frekuensi alami (kurva tulang belakang melengkung ke kanan).</li>
    <li>Softening (α &lt; 0): makin besar amplitudo, makin rendah frekuensi alami (melengkung ke kiri).</li>
    <li>Pendekatan orde satu: ω_eff² ≈ ω₀² + (3α / (4m)) A².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω₀ = √(k/m) frekuensi linier amplitudo kecil; A amplitudo puncak (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_eff ≈ ω₀ √[1 + (3α / (4k)) A²].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila pada amplitudo A = 0,02 m rasio αA²/k = 0,20 (hardening), maka frekuensi efektif naik menjadi ω₀ × √(1 + 0,15) = 1,072 ω₀ (+7,2%).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada getaran kecil (A → 0), pengaruh αA²/k menghilang sehingga teori linier kembali akurat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pergeseran puncak uji impak keras vs pelan.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 2.9, hal. 86-90.</p>

  </details>

  <details>
  <summary><h3>C. Contoh Fisik Pegas Hardening di Dunia Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali komponen mesin nyata yang menunjukkan kurva gaya-defleksi melengkung naik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantalan elastomer tebal yang hampir mencapai batas kompresi.</li>
    <li>Poros dengan tegangan membran akibat kedua ujung terkunci aksial.</li>
    <li>Isolator wire rope atau pegas yang mulai menyentuh stopper karet.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hardening spring: dF/dx meningkat seiring naiknya |x|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa kurva F(x) statik katalog pabrikan; bila kemiringan meningkat tajam di atas 50% defleksi, anggap hardening.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pegas daun kendaraan yang menyentuh bumper karet (jounce bumper) mengalami kenaikan kekakuan tajam ketika beban melewati lubang jalan. Latihan: bila F(x) = 1.000x + 5.000x³ (N), hitung F pada x = 0,1 m (kunci: 105 N).</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari memaksa operasi tunak pada zona hardening ekstrem tanpa evaluasi lelah.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait dengan perilaku stopper pada Buku 33 Bab 3G.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.2.</p>

  </details>

  <details>
  <summary><h3>D. Contoh Fisik Pegas Softening di Dunia Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi mekanis ketika kekakuan efektif turun seiring bertambahnya amplitudo getar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandul/ayunan gravitasi bersudut besar.</li>
    <li>Gaya magnetik tarik yang melemah tidak linier terhadap jarak celah.</li>
    <li>Pegas kolom yang mulai mendekati tekuk elastis (buckling).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Softening spring: dF/dx menurun seiring naiknya |x|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada softening kuat (α &lt; 0), pastikan amplitudo tidak melampaui titik puncak gaya pemulih agar tidak jatuh tak stabil (snap-through).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengayun berayun pada sudut 45° memiliki periode lebih lama sekitar ~4% dibanding sudut kecil karena sifat softening sinus. Latihan: untuk sin(0,5) = 0,4794 vs pendekatan linier 0,5, hitung selisih pelunakan (kunci: -4,1%).</p>

  <h4>Batas Cakupan</h4>
  <p>Kelonggaran baut juga dapat tampak seperti softening sementara di sekitar titik nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kemiringan puncak kiri pada Bab 10.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 1.10 &amp; 2.9.</p>

  </details>

  <details>
  <summary><h3>E. Cara Cepat Mendeteksi Nonlinieritas dalam Uji Laboratorium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan uji dua tingkat gaya (low force vs high force) untuk membuktikan apakah sistem bersikap linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur FRF pada gaya rendah (misal 10 N) dan gaya tinggi (misal 50 N).</li>
    <li>Pada sistem linier, kedua kurva FRF (X/F) berimpit identik.</li>
    <li>Pada sistem nonlinier, puncak resonansi bergeser ke kanan (hardening) atau ke kiri (softening).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Homogeneity test (uji homogenitas linearitas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat pergeseran frekuensi puncak Δf_n saat amplitudo eksitasi dinaikkan 2–5×.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila frekuensi puncak braket karet bergeser dari 42 Hz (uji pelan) menjadi 48 Hz (uji keras), itu bukti langsung perilaku hardening. Latihan: bila uji pelan f_n = 40 Hz dan uji keras f_n = 46 Hz, tentukan sifat pegas (kunci: hardening).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pemodelan linier diuraikan lanjut pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi linearitas uji modal Buku 31.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing (Ed. 2), Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Resonansi Loncat (Jump Resonance) pada Sistem Nonlinier secara Kualitatif</h2></summary>

<p><strong>Catatan:</strong> Kemiringan kurva resonansi sistem Duffing menciptakan daerah multi-nilai di mana satu frekuensi eksitasi dapat memiliki dua amplitudo stabil berbeda. Inilah sumber fenomena lompatan mendadak saat sweep naik dan turun.</p>

  <details>
  <summary><h3>A. Mekanisme Kurva Resonansi Membengkok (Overhang)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa puncak kurva amplitudo-frekuensi miring mengikuti kurva tulang belakang (backbone curve).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hardening: puncak miring ke kanan menciptakan daerah lipatan di sisi frekuensi tinggi.</li>
    <li>Softening: puncak miring ke kiri menciptakan daerah lipatan di sisi frekuensi rendah.</li>
    <li>Cabang tengah kurva bersifat tidak stabil sehingga tidak pernah muncul secara fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Backbone curve kurva frekuensi alami ω_eff(A) tanpa redaman dan gaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tiga akar amplitudo muncul di pita lipatan: atas stabil, tengah tidak stabil, bawah stabil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kipas berpegas hardening yang dinaikkan putarannya pelan, amplitudo terus merangkak tinggi melampaui f₀ sebelum tiba-tiba jatuh bebas. Latihan: identifikasi arah kemiringan puncak untuk pegas α = -200 N/m³ (kunci: ke kiri).</p>

  <h4>Batas Cakupan</h4>
  <p>Disajikan secara kualitatif tanpa penurunan perturbasi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar langsung fenomena hysteresis pada Subbab 10B.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.5.</p>

  </details>

  <details>
  <summary><h3>B. Fenomena Histeresis: Perbedaan Sweep Naik vs Sweep Turun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan titik lompatan saat kecepatan mesin dinaikkan (run-up) terhadap saat diturunkan (coast-down).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hardening run-up: mengikuti cabang atas hingga ujung kanan lalu melompat TURUN mendadak.</li>
    <li>Hardening coast-down: mengikuti cabang bawah lalu melompat NAIK pada frekuensi lebih rendah.</li>
    <li>Membentuk lup histeresis tertutup yang khas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jump-down frequency (ω_down) dan jump-up frequency (ω_up).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan selalu perekaman baik saat run-up maupun coast-down untuk mendeteksi histeresis resonansi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji penggetar shaker pada bantalan karet keras menunjukkan lompatan turun di 68 Hz saat sweep naik, tetapi baru melompat naik kembali di 58 Hz saat sweep turun. Latihan: pada run-up melompat turun di 68 Hz dan coast-down naik di 58 Hz, hitung lebar pita histeresis (kunci: 10 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem linier selalu memberikan kurva run-up dan coast-down yang berimpit sempurna (tanpa lup).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait dengan perilaku lompatan kelonggaran Bab 22.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 2.9.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Gangguan Kecil Dapat Memicu Lompatan di Pita Multi-Nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sensitivitas sistem di dalam zona dua amplitudo stabil terhadap sentuhan, hentakan beban, atau lonjakan arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin yang tenang di cabang bawah dapat terlempar ke cabang atas oleh satu guncangan kecil.</li>
    <li>Setelah berada di cabang atas, getaran tetap tinggi walaupun guncangan sudah hilang.</li>
    <li>Perlu menurunkan putaran di bawah ω_up untuk mengembalikannya ke cabang tenang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain of attraction wilayah kondisi awal menuju masing-masing cabang stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hindari mengoperasikan mesin terus-menerus tepat di dalam pita histeresis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu kejutan katup pada pompa nonlinier yang sedang tenang di 2,0 mm/s dapat melemparkannya ke kondisi stabil baru di 7,5 mm/s sampai mesin sempat dimatikan atau diperlambat.</p>

  <h4>Batas Cakupan</h4>
  <p>Peningkatan redaman ζ dapat memperkecil atau menghilangkan seluruh daerah lipatan multi-nilai.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bahaya operasional praktis pada Bab 22.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.5.</p>

  </details>

  <details>
  <summary><h3>D. Peran Redaman dan Amplitudo Gaya dalam Menghilangkan Jump</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana gaya kecil atau redaman lebih besar meluruskan kembali kurva resonansi nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin besar gaya eksitasi F₀, makin miring kurva dan makin lebar pita jump.</li>
    <li>Makin besar redaman ζ, makin tumpul puncak sehingga lipatan menghilang.</li>
    <li>Bila amplitudo kecil, perilaku nonlinier tidak sempat terpancing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio eksitasi terhadap kekakuan nonlinier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk meredam jump resonance, turunkan sumber gaya (balancing) atau naikkan redaman isolator.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan karet teredam tinggi (ζ = 0,15) hampir tidak memperlihatkan fenomena jump meskipun memiliki sedikit ketidaklinieran kekakuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis nilai ambang batas eksak berada di luar cakupan buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan trade-off redaman Buku 33 Bab 1C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.5.</p>

  </details>

  <details>
  <summary><h3>E. Subharmonik dan Superharmonik pada Sistem Nonlinier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kemunculan puncak setengah atau kelipatan bulat frekuensi eksitasi (½ω, 2ω, 3ω) sebagai penanda nonlinieritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tunggal ω dapat memicu respons superharmonik di 2ω, 3ω.</li>
    <li>Pada kondisi khusus, muncul subharmonik di ½ω atau ⅓ω.</li>
    <li>Ciri khas penting saat mengevaluasi spektrum mesin longgar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Superharmonik (n·f₀) dan subharmonik (f₀/n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah amplitudo puncak ½ω muncul mendadak saat putaran melewati kelipatan 2× frekuensi alami.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 3.000 RPM (50 Hz) dengan kelonggaran bantalan berat terkadang memperlihatkan lonjakan tajam di 25 Hz (½× RPM) tepat di atas setengah putaran kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi sistem nonlinier tingkat lanjut dan analisis chaos bukan cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sesuai Batas Cakupan header buku ini.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 3.10.</p>

  </details>

  <details>
  <summary><h3>F. Perbedaan Resonansi Loncat vs Beating di Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ciri khas waktu dan frekuensi agar dua fenomena unik ini tidak tertukar saat inspeksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beating: amplitudo naik-turun periodik teratur pada kecepatan mesin tetap.</li>
    <li>Jump resonance: lompatan satu arah mendadak saat kecepatan naik/turun atau akibat gangguan.</li>
    <li>Periksa perubahan RPM aktual di tachometer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji tachometer selama anomali getaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bila amplitudo berubah berulang saat RPM konstan → curigai beating. Bila berpindah tingkat dan bertahan saat sweep → curigai jump.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Merekam grafik tren RPM berdampingan dengan mm/s RMS langsung membedakan keduanya dalam satu layar.</p>

  <h4>Batas Cakupan</h4>
  <p>Melengkapi disiplin pencatatan operasi Bab 24.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan Bab 7 (beating).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 3 &amp; 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Harmonisa Listrik dan Mekanis pada Spektrum Mesin Berpenggerak Motor</h2></summary>

<p><strong>Catatan:</strong> Motor listrik menyumbangkan puncak elektromagnetik (f_L, 2 f_L, frekuensi slot rotor) di samping harmonik mekanis (1×, 2×, 3× RPM). Kemampuan memisahkannya mencegah pembongkaran mekanis yang sia-sia.</p>

  <details>
  <summary><h3>A. Frekuensi Jala-Jala Listrik f_L dan Gaya Tarik 2 f_L</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan timbulnya puncak getaran elektromagnetik pada dua kali frekuensi listrik (100 Hz di grid 50 Hz; 120 Hz di grid 60 Hz).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tarik magnetik celah udara proporsional kuadrat fluks (B²), sehingga berpulsa 2× tiap siklus listrik.</li>
    <li>Pada grid 50 Hz muncul di 100 Hz (6.000 CPM).</li>
    <li>Sensitif terhadap ketidakseimbangan tegangan fasa dan celah udara eksentris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_L frekuensi jala-jala listrik (50 Hz di Indonesia); 2 f_L = 100 Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat 2 f_L pada spektrum setiap motor induksi sebagai penanda tetap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor induksi 4-kutub 1.485 RPM (24,75 Hz) pada jaringan PLN 50 Hz sering memperlihatkan puncak kecil 100 Hz tepat di sebelah 4× RPM (99,0 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan resolusi Δf cukup halus (≤ 0,3 Hz) agar 99 Hz dan 100 Hz tidak menyatu.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung kriteria resolusi Bab 23.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022 &amp; Mobley, R. K. (2002), An Introduction to Predictive Maintenance.</p>

  </details>

  <details>
  <summary><h3>B. Uji Putus Daya Seketika (Power-Off Test)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan metode paling pasti dan cepat untuk membedakan puncak elektromagnetik dari getaran mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekam spektrum saat motor bekerja stabil.</li>
    <li>Matikan sakelar listrik dan amati layar real-time selama 1–2 detik pertama.</li>
    <li>Puncak listrik (100 Hz) lenyap seketika saat arus putus; puncak mekanik (1× RPM) meluruh perlahan mengikuti penurunan putaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Instant drop-off vs gradual coast-down decay.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan hanya bila aman secara operasional dan tidak mengganggu proses kritis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat breaker motor kipas diputus, puncak 100 Hz turun dari 3,2 mm/s menjadi 0,05 mm/s dalam sekejap sementara puncak 1× RPM turun bertahap dari 25 Hz ke 0 Hz selama 30 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tindakan paling efektif sebelum mengeluarkan perintah kerja perbaikan mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Disebut pula pada rujukan standar ISO 20816-3.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4 &amp; Mobley, R. K. (2002), An Introduction to Predictive Maintenance (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>C. Pita Samping Frekuensi Kutub (Pole Pass Sidebands)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola pita samping f_p di kiri-kanan puncak 1× RPM atau 100 Hz sebagai ciri modulasi elektromagnetik motor induksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>f_slip = f_sync - f_actual.</li>
    <li>Pole pass frequency: f_p = P × f_slip (P = jumlah kutub motor).</li>
    <li>Sideband tampak di f_1x ± f_p atau 2 f_L ± f_p.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P jumlah kutub (2, 4, 6, ...); N_sync = 120 f_L / P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Contoh motor 4 kutub 50 Hz: N_sync = 1.500 RPM (25 Hz). Jika N = 1.485 RPM (24,75 Hz), maka f_slip = 0,25 Hz dan f_p = 4 × 0,25 = 1,0 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kemunculan sideband ±1,0 Hz di sekeliling puncak 24,75 Hz menuntut resolusi spektrum halus (Δf ≤ 0,25 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Konfirmasi masalah kelistrikan lebih dalam dilakukan dengan analisis arus motor (MCSA).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan fenomena beating Bab 7D.</p>
  <p><strong>Sumber:</strong> Mobley, R. K. (2002), An Introduction to Predictive Maintenance (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Harmonisa Mekanis (1×, 2×, 3× RPM) pada Motor &amp; Beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pola umum kelipatan putaran poros untuk dibandingkan berdampingan dengan puncak listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1× RPM berasal dari ketidakseimbangan atau eksentrisitas.</li>
    <li>2× RPM sering muncul pada ketidaksejajaran kopling (misalignment).</li>
    <li>Harmonik panjang (1×–8×) dapat menandakan kelonggaran atau gaya nonlinier.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orders = f / f_1x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan tampilan kursor harmonik berbasis kecepatan RPM aktual, bukan RPM nominal pelat nama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 1.480 RPM (24,67 Hz) memiliki 4× RPM di 98,7 Hz; memakai angka nominal 1.500 RPM akan salah menempatkan kursor tepat di 100 Hz listrik!</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan diagnosis detail masuk ke ranah Perawatan Prediktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8B.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Inverter VFD terhadap Spektrum Harmonisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kemunculan puncak frekuensi switching PWM dan harmonisa listrik pada motor berpenggerak Variable Frequency Drive.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>VFD mengubah frekuensi dasar f_out sesuai kecepatan target (misal 35 Hz).</li>
    <li>Harmonisa listrik bergeser mengikuti 2 × f_out (70 Hz).</li>
    <li>Energi switching frekuensi tinggi (2–8 kHz) dapat menimbulkan bunyi desing halus pada lilitan motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_PWM frekuensi pembawa (carrier) VFD (umumnya 2–12 kHz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu catat frekuensi keluaran VFD pada lembar kondisi operasi Bab 24.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor yang dijalankan VFD pada 40 Hz (sekitar 1.180 RPM untuk 4-kutub) memiliki puncak listrik 2 f_out di 80 Hz, bukan lagi di 100 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari salah tafsir puncak switching 4 kHz sebagai kerusakan bantalan dini.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan disiplin pencatatan operasi Bab 24.</p>
  <p><strong>Sumber:</strong> Mobley, R. K. (2002), An Introduction to Predictive Maintenance (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>F. Memisahkan Harmonisa Listrik dari Lantai Derau Pita Lebar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan zoom-FFT resolusi tinggi guna melihat apakah puncak listrik tunggal menyembunyikan modulasi acak di sekitarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak listrik ideal sangat tajam (lebar hanya sesuai fungsi jendela).</li>
    <li>Puncak yang &#x27;berbahu lebar&#x27; (skirt) dapat menandakan fluktuasi beban listrik atau modulasi kecepatan.</li>
    <li>Gunakan jendela Hanning dengan 3.200–6.400 garis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zoom-FFT / High-resolution baseband FFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan ketajaman puncak di 100 Hz terhadap sinyal kalibrasi sinus bersih.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Puncak 100 Hz dengan dasar melebar 96–104 Hz pada beban kompresor menandakan modulasi arus akibat gaya kompresi bolak-balik.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menggabungkan puncak listrik dengan lantai derau acak saat menghitung PSD latar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 11 ke Bab 12.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 11.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Mengukur Motor Tanpa Tahu Jumlah Kutub &amp; RPM Aktual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah identifikasi antara 2× RPM, 4× RPM, dan 2 f_L akibat tidak mengecek tachometer atau pelat nama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor 2-kutub 50 Hz: 2× RPM ≈ 99 Hz (nyaris menempel 100 Hz!).</li>
    <li>Motor 4-kutub 50 Hz: 4× RPM ≈ 99 Hz (nyaris menempel 100 Hz!).</li>
    <li>Gunakan tachometer optik/laser untuk memastikan f_1x presisi ±0,05 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tachometer optik / strobo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur selalu RPM aktual sebelum mengaktifkan kursor harmonik perangkat lunak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada motor 4-kutub, beda 1,5 Hz antara 98,5 Hz (4× RPM) dan 100,0 Hz (2× listrik) tidak dapat dipisahkan tanpa tachometer akurat dan Δf ≤ 0,3 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari mengandalkan angka RPM di pelat nama saat motor bekerja di bawah beban variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci akurasi pencatatan kondisi operasi Bab 24.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Membaca Lantai Derau Acak sebagai Kumpulan Puncak Harmonik</h2></summary>

<p><strong>Catatan:</strong> Sinyal acak stasioner yang direkam terlalu singkat selalu tampak penuh gerigi tajam mirip kumpulan puncak harmonik. Bab ini mengajarkan cara membedakan puncak asli dari ilusi statistik.</p>

  <details>
  <summary><h3>A. Mengapa Spektrum Tunggal Sinyal Acak Selalu Bergerigi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan varians statistik 100% pada satu blok FFT mentah sinyal Gaussian acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 1 blok tunggal (N_avg = 1), standar deviasi estimasi PSD sama dengan nilainya sendiri (ε_r = 100%!).</li>
    <li>Akibatnya grafik tampak penuh puncak-puncak tajam acak.</li>
    <li>Puncak tajam tersebut berpindah lokasi secara acak setiap kali rekaman diulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε_r = 1 / √N_avg galat acak relatif estimasi PSD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk N_avg = 1: ε_r = 100%. Untuk N_avg = 16: ε_r = 25%. Untuk N_avg = 100: ε_r = 10%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan galat estimasi PSD acak ke ≤ 10% menuntut perataan minimal N_avg = 100 blok rata-rata linier.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka rata-rata 4–8 blok yang cukup untuk puncak sinus tidak cukup halus untuk kurva PSD acak.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan durasi rekam panjang Bab 21.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 8, hal. 262-270.</p>

  </details>

  <details>
  <summary><h3>B. Uji Dua Rekaman Independen (Repeatability Test)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan puncak harmonik nyata dari duri derau acak dengan membandingkan dua rekaman terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak deterministik asli selalu muncul di frekuensi tepat sama pada kedua rekaman.</li>
    <li>Duri derau acak muncul di lokasi berbeda dan tingginya melompat liar.</li>
    <li>Cara termudah menguji keaslian puncak lemah di dekat noise floor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overlay plot dua spektrum terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tumpuk dua spektrum dengan warna berbeda sebelum menandai puncak kecil sebagai harmonik mesin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah &#x27;puncak misterius&#x27; di 312 Hz pada rekaman pertama yang bergeser ke 318 Hz pada rekaman kedua langsung terbukti hanya gerigi acak biasa. Latihan: bila puncak 312 Hz bergeser ke 318 Hz pada rekaman kedua, simpulkan jenisnya (kunci: gerigi acak).</p>

  <h4>Batas Cakupan</h4>
  <p>Terutama wajib dilakukan saat mengevaluasi pipa turbulen (Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip validasi data lapangan yang sangat praktis.</p>
  <p><strong>Sumber:</strong> Newland, D. E. (1993), An Introduction to Random Vibrations (Ed. 3), Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Uji Perubahan Resolusi Δf (Sinus vs Acak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai efek perubahan lebar pita Δf terhadap tinggi puncak untuk memastikan jenis sumber energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada skala spektrum amplitudo (g RMS): sinus tetap tingginya; acak turun sebagai √Δf.</li>
    <li>Pada skala PSD (g²/Hz): acak tetap tingginya; sinus naik sebagai 1/Δf.</li>
    <li>Uji kuantitatif pasti terhadap ilusi puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola penskalaan energi terhadap resolusi Δf.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ulangi pengukuran dengan N_lines digandakan 2× (Δf dibagi 2) dan bandingkan tinggi puncak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat Δf dipersempit 4×, puncak asli 1× RPM di plot g RMS tetap 1,0 g, sementara bukit derau acak menyusut menjadi separuhnya (0,5×).</p>

  <h4>Batas Cakupan</h4>
  <p>Sinyal sinus berfrekuensi goyang sedikit (smearing) berperilaku di antara keduanya.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung konsep Bab 1E dan Bab 2G.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 11.5.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Menggunakan Peak Hold pada Sinyal Acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana mode Peak Hold memperbesar gerigi lantai derau dan menyesatkan pembacaan tingkat getaran sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peak Hold mempertahankan nilai tertinggi dari tiap bin sepanjang banyak blok.</li>
    <li>Pada sinyal acak, kurva naik merata +6 sampai +10 dB di atas rata-rata RMS sebenarnya.</li>
    <li>Hanya cocok untuk uji run-up/coast-down transien, bukan PSD tunak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linear RMS Averaging vs Peak Hold.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan selalu Linear Averaging untuk estimasi PSD dan evaluasi derau stasioner.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengaktifkan Peak Hold selama 1 menit pada pompa normal dapat membuat lantai derau tampak menakutkan seakan dua kali lebih tinggi dari kondisi sesungguhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Catat mode averaging di metadata laporan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari alarm palsu dalam pembacaan spektrum.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

  <details>
  <summary><h3>E. Efek Pengaturan Skala Linier vs Logaritmik pada Persepsi Visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bagaimana skala logaritmik (dB) membesar-besarkan gerigi lantai derau yang sebenarnya berenergi sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada skala logaritmik, noise 0,01 g dan 0,03 g tampak berbeda jauh (+10 dB) padahal keduanya nyaris nol dibanding puncak 1,0 g.</li>
    <li>Pada skala linier, lantai derau rendah tampak nyaris datar di garis nol.</li>
    <li>Periksa selalu keduanya sebelum membuat kesimpulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang dinamis visual dB vs linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan selalu porsi energi (%) tiap puncak terhadap overall RMS sebelum mencemaskan puncak kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Puncak kecil 0,05 g di samping puncak utama 1,0 g hanya menyumbang 0,05² / 1,0² = 0,25% dari total energi getaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan skala logaritmik untuk menemukan cacat dini berenergi kecil, lalu skala linier untuk menilai energi dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2C.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 11.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Hubungan Getaran Acak dengan Spektrum Diagnosis Buku 35</h2></summary>

<p><strong>Catatan:</strong> Buku 34 ini menyiapkan kosakata dan alat ukur sinyal acak (PSD, RMS, kurtosis) serta nonlinier agar pembaca siap memahami spektrum diagnosis kerusakan yang dibahas tuntas pada Buku 35.</p>

  <details>
  <summary><h3>A. Batas Peran Buku 34 terhadap Buku 35</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi Buku 34 sebagai jembatan teori sinyal acak-nonlinier menuju spektrum diagnosis mesin Buku 35.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 34: membedakan acak vs deterministik, menghitung PSD/RMS/kurtosis, beating, dan nonlinier kualitatif.</li>
    <li>Buku 35: identifikasi pola cacat spesifik dari spektrum (bantalan, roda gigi, kavitasi, kelonggaran lanjut).</li>
    <li>Mencegah tumpang tindih materi lintas buku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian cakupan seri Getaran Mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan metrik dasar Buku 34 sebagai langkah prapemrosesan sebelum masuk ke tabel diagnosis Buku 35.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menemui kenaikan lantai derau broadband di atas 1 kHz, Buku 34 mengukurnya secara akurat dalam g²/Hz; Buku 35 kemudian memakainya untuk mendiagnosis apakah penyebabnya kavitasi atau gesekan.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsisten dengan struktur seri Stepping-Stone.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga alur belajar bertahap dari Buku 33 → 34 → 35.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 10, 13 &amp; 14.</p>

  </details>

  <details>
  <summary><h3>B. Lantai Derau Tinggi sebagai Petunjuk Awal Aliran/Kavitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa energi acak pita lebar menjadi ciri umum fenomena fluida seperti kavitasi pompa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelembung uap yang pecah (implosion) menghasilkan ribuan mikro-impak acak per detik.</li>
    <li>Tampak di spektrum sebagai kenaikan merata lantai derau (karpet energi) terutama &gt; 500–2.000 Hz.</li>
    <li>Kurtosis biasanya ikut meningkat bila impak masih jarang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Broadband noise carpet kenaikan lantai derau merata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laporkan rasio energi pita tinggi terhadap pita rendah sebagai indikator awal bagi diagnosis Buku 35.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa yang mengalami kavitasi dapat menaikkan PSD pada rentang 1–5 kHz sebesar +15 hingga +25 dB di atas baseline normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi dengan perubahan tekanan hisap atau bukaan katup.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam langsung dalam studi kasus pipa Bab 14.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Bab 3.</p>

  </details>

  <details>
  <summary><h3>C. Keluarga Puncak Nonlinier sebagai Petunjuk Kelonggaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan deret harmonik panjang dan subharmonik dari Bab 8–10 ke pengenalan awal kelonggaran mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantalan atau baut kaki kendor menciptakan ketukan satu sisi tiap putaran.</li>
    <li>Melahirkan tangga harmonik 1×–10× dan terkadang ½× RPM.</li>
    <li>Buku 35 akan memperdalam pola fase untuk membedakan kelonggaran struktural vs internal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Harmonic ladder deret puncak kelipatan bulat panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Simpan selalu sinyal waktu dan spektrum bersama-sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kehadiran deret harmonik 1× sampai 8× disertai kurtosis &gt; 4,5 adalah tanda kuat nonlinieritas benturan yang perlu ditindaklanjuti di Buku 35.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan langsung menyimpulkan kelonggaran sebelum mengecek sinyal bebas clipping ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 17 &amp; Bab 22.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga Kualitas Baseline PSD untuk Perbandingan Masa Depan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan data acak disimpan dalam format PSD berparameter konsisten (Δf, window, N_avg) agar valid dipakai perbandingan tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan metadata lengkap bersamaan dengan kurva PSD.</li>
    <li>Catat kondisi beban fluida karena derau turbulen sangat peka laju alir.</li>
    <li>Bandingkan selalu terhadap kondisi beban sepadan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Normalized baseline PSD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan satu templat akuisisi standar untuk tiap keluarga aset.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan PSD pompa saat beban 100% terhadap baseline beban 50% menghasilkan alarm palsu kenaikan lantai derau yang sebenarnya hanya akibat perubahan aliran.</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung dengan disiplin pencatatan operasi Bab 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 33 (rute ukur) ke Buku 35 (diagnosis).</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 11.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa Analisis Kurtosis + RMS Menjadi Pasangan Wajib</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kedua metrik untuk memetakan empat kuadran kondisi awal mesin secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>RMS rendah + K rendah (≈1,5–3): tenang/sehat atau sinus ringan.</li>
    <li>RMS rendah + K tinggi (&gt; 4): awal impak lokal berenergi kecil.</li>
    <li>RMS tinggi + K tinggi (&gt; 4): impak parah berkembang.</li>
    <li>RMS tinggi + K rendah: getaran besar kontinu (unbalance/misalignment atau cacat sudah merata).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks saring 2×2 (RMS vs Kurtosis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Plot tren waktu kedua metrik secara paralel di laporan pemantauan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Transisi dari kuadran RMS rendah/K tinggi menuju RMS tinggi/K tinggi adalah sinyal perkembangan kerusakan klasik. Latihan: tempatkan mesin ber-RMS 1,2 mm/s dan K = 6,2 ke kuadran matriks (kunci: impak awal lokal).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis pasti komponen tetap mengikuti prosedur Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 3 dan Bab 4.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Bab 4.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Alur Analisis Sinyal Campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan kerja praktis 4 langkah saat menerima rekaman getaran lapangan campuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Periksa sinyal waktu bebas clipping dan bias DC.</li>
    <li>2. Hitung metrik statistik (RMS, CF, Kurtosis).</li>
    <li>3. Pisahkan puncak deterministik (spektrum amplitudo) vs pita acak (PSD).</li>
    <li>4. Periksa pola beating, harmonik listrik, atau indikasi nonlinier sebelum masuk diagnosis Buku 35.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol standar triase sinyal getaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan melompat langsung ke kesimpulan kerusakan tanpa melalui keempat langkah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Protokol ini mencegah kesalahan klasik mengira lonjakan akibat kabel sensor atau gerigi derau acak sebagai kerusakan bantalan mahal.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku umum untuk pompa, kipas, kompresor, dan perpipaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menjalankan studi kasus Bab 14.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Getaran Acak Pipa akibat Aliran dan Denyut Mesin di Dekatnya</h2></summary>

<p><strong>Catatan:</strong> Studi kasus terpadu ini menganalisis pipa discharge pompa proses yang bergetar keras akibat campuran turbulensi acak pita lebar dan denyutan dari dua pompa kembar yang bekerja berdekatan.</p>

  <details>
  <summary><h3>A. Deskripsi Sistem Pipa dan Kondisi Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendata geometri pipa, laju alir, tekanan kerja, serta dua mesin pompa kembar yang beroperasi serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa baja DN150 bertumpu pada dua penyangga berjarak 4,0 m (bentang bebas).</li>
    <li>Pompa A berjalan 1.480 RPM (24,67 Hz) dan Pompa B berjalan 1.498 RPM (24,97 Hz).</li>
    <li>Keluhan operator: bunyi gemuruh acak disertai denyutan getaran pipa setiap ~3 detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_1A = 24,67 Hz; f_1B = 24,97 Hz; f_beat = 0,30 Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung periode denyut perkiraan: T_beat = 1 / 0,30 = 3,33 detik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Periode denyut 3,33 detik langsung cocok dengan laporan operator di lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pipa diukur menggunakan akselerometer ringan (pad epoxy) agar tidak membebani dinding pipa.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin dokumentasi operasi Bab 24.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 10.</p>

  </details>

  <details>
  <summary><h3>B. Rencana Akuisisi Data Panjang untuk Sinyal Campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan pengaturan analyzer agar mampu menstabilkan PSD acak sekaligus memisahkan dua puncak berjarak 0,30 Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk memisahkan 24,67 Hz dan 24,97 Hz dibutuhkan Δf ≤ 0,10 Hz (T ≥ 10 detik per blok).</li>
    <li>Untuk menstabilkan PSD pita lebar, lakukan rata-rata linear minimal 20 blok dengan overlap 50%.</li>
    <li>Rekam pita 5–1.000 Hz menggunakan jendela Hanning.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_max = 1.000 Hz; Δf = 0,10 Hz (10.000 garis atau zoom 5–200 Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan mode Zoom-FFT pada pita 0–100 Hz (Δf = 0,0625 Hz) dan PSD pita lebar 5–1.000 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengaturan dual-mode ini menangkap ketajaman beating tanpa memperlambat perhitungan PSD pita lebar.</p>

  <h4>Batas Cakupan</h4>
  <p>Cegah aliasing dan bias akibat kabel bergoyang di sekitar aliran fluida.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan akuisisi Bab 7C, Bab 21, dan Bab 23.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 11.</p>

  </details>

  <details>
  <summary><h3>C. Hasil Pengukuran Domain Waktu &amp; Statistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bentuk gelombang waktu, nilai overall RMS, crest factor, dan kurtosis pada titik tengah bentang pipa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Overall percepatan: 0,45 g RMS; kecepatan: 4,8 mm/s RMS.</li>
    <li>Crest factor = 3,6; Kurtosis = 3,3 (mendekati acak Gaussian dengan sedikit modulasi).</li>
    <li>Selubung amplitudo mengayun naik-turun teratur setiap 3,3 detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a_rms = 0,45 g; v_rms = 4,8 mm/s; CF = 3,6; K = 3,3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan kurtosis terhadap batas 3,0 (Gaussian) dan &gt; 4,0 (impak).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai K = 3,3 menegaskan bahwa getaran didominasi turbulensi acak stasioner dan modulasi harmonik, bukan benturan logam tajam.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek kedua sumbu tegak lurus pipa (horizontal dan vertikal) untuk mencari arah dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan matriks evaluasi Bab 13E.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 14.</p>

  </details>

  <details>
  <summary><h3>D. Hasil Pemisahan PSD Pita Lebar vs Puncak Harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur persentase energi yang berasal dari turbulensi fluida acak dibanding energi denyut dari kedua pompa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zoom-FFT mengungkap dua puncak tajam di 24,67 Hz (2,9 mm/s) dan 24,97 Hz (2,5 mm/s).</li>
    <li>Pita acak 150–600 Hz memiliki PSD kecepatan rata-rata ≈ 0,02 (mm/s)²/Hz (luas = 9,0 (mm/s)² → 3,0 mm/s RMS).</li>
    <li>Energi total RSS: √(2,9² + 2,5² + 3,0²) = √23,66 = 4,86 mm/s RMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RSS kombinasi deterministik dan acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung porsi energi acak: 9,0 / 23,66 = 38,0% dari total energi getaran pipa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil pemisahan membuktikan 62% energi berasal dari interferensi dua pompa (beating) dan 38% berasal dari aliran turbulen acak di dalam pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi dengan uji matikan satu pompa secara bergantian.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung penjumlahan energi Bab 1D dan Bab 3C.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Risiko Resonansi Lokal &amp; Kelelahan Pipa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah bentang pipa 4,0 m berada dekat dengan frekuensi pompa ~25 Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ketuk (bump test) sederhana menunjukkan frekuensi alami lentur pipa berisi air ≈ 23,8 Hz.</li>
    <li>Sangat dekat dengan 24,67 Hz dan 24,97 Hz (rasio ~1,04×!).</li>
    <li>Memicu amplifikasi tinggi terhadap kedua pompa maupun turbulensi acak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio f_op / f_n = 24,8 / 23,8 = 1,04 (zona resonansi!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan metode Miles untuk memperkirakan penguatan energi acak di sekitar 23,8 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena frekuensi alami pipa nyaris tepat menyentuh kecepatan kedua pompa, energi acak dan denyut kecil diperkuat berkali-kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis lelah pipa lengkap memerlukan evaluasi tegangan dinamis elbow dan sambungan las.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan teori balok Buku 32 dan analisis Miles Bab 6B.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>F. Rencana Mitigasi Praktis dan Verifikasi Ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tindakan korektif berbiaya rendah untuk menjauhkan resonansi pipa dan meredam denyutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasang satu penyangga pipa tambahan (pipe support) di dekat x = 1,8 m untuk menaikkan f_n pipa &gt; 45 Hz.</li>
    <li>Periksa dan sesuaikan bukaan katup untuk mengurangi turbulensi aliran.</li>
    <li>Ukur ulang spektrum dan bandingkan terhadap baseline awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stiffening bentang bebas pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan penyangga tambahan memakai alas elastomer bila pipa terhubung ke rangka gedung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan satu klem penyangga menggeser frekuensi alami pipa ke atas 50 Hz, memangkas getaran keseluruhan dari 4,8 mm/s turun menjadi &lt; 1,2 mm/s RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan ekspansi termal pipa bila fluida bersuhu tinggi sebelum mengunci klem mati.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip isolasi Buku 33 Bab 4B.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>G. Pelajaran Utama dari Studi Kasus Sinyal Campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum mengapa pemisahan komponen deterministik, beating, dan acak menghasilkan solusi jauh lebih tepat sasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila hanya membaca overall 4,8 mm/s, tim mungkin keliru membongkar pompa.</li>
    <li>Analisis dual-mode membuktikan masalah utama adalah resonansi bentang pipa + beating kembar.</li>
    <li>Pengukuran panjang yang stabil menjaga akurasi keputusan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data-driven mitigation decision.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu pisahkan komponen deterministik dan acak sebelum mengusulkan perbaikan mahal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Solusi klem pipa hanya berbiaya kecil dibanding penggantian bantalan atau balancing ulang pompa yang sebenarnya masih sehat.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi standar berpikir sebelum memasuki latihan hitung Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian studi kasus utama Buku 34.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Menghitung RMS dari Kurva PSD Segi Empat Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpandu ini memandu pembaca menghitung overall G_rms dari profil PSD berbentuk segi empat tunggal, bertingkat (tangga), dan gabungan lereng sederhana.</p>

  <details>
  <summary><h3>A. Kasus 1: Satu Segi Empat Datar (Single Plateau)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung luas dan G_rms dari satu pita PSD konstan sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: G₀ = 0,04 g²/Hz dari f₁ = 20 Hz hingga f₂ = 220 Hz.</li>
    <li>Lebar pita BW = f₂ - f₁ = 200 Hz.</li>
    <li>Luas = G₀ × BW; RMS = √Luas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G₀ = 0,04 g²/Hz; BW = 200 Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_rms = √(0,04 × 200).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Luas = 0,04 × 200 = 8,0 g². Hasilnya G_rms = √8,0 = 2,83 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Satuan akhir adalah g RMS (bukan g²).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3A.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.5.</p>

  </details>

  <details>
  <summary><h3>B. Kasus 2: Profil Tangga Dua Tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan luas dua segmen PSD datar bersebelahan untuk memperoleh G_rms total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen 1: 0,02 g²/Hz pada 20–120 Hz (BW = 100 Hz → Luas = 2,0 g²).</li>
    <li>Segmen 2: 0,05 g²/Hz pada 120–320 Hz (BW = 200 Hz → Luas = 10,0 g²).</li>
    <li>Jumlahkan luas dulu baru tarik akar!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Area_tot = Area₁ + Area₂ = 12,0 g².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_rms = √(Area₁ + Area₂).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total luas = 2,0 + 10,0 = 12,0 g², sehingga G_rms = √12,0 = 3,46 g RMS (bukan √2 + √10 = 4,58 g!).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan paling sering adalah menjumlahkan RMS tiap segmen secara aritmetika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan hukum penjumlahan energi Bab 3C.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>C. Kasus 3: Menentukan Proporsi Energi (%) Tiap Pita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kontribusi persentase tiap segmen frekuensi terhadap total energi getaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan perbandingan luas Area_i / Area_total × 100%.</li>
    <li>Bukan perbandingan RMS_i / RMS_total!</li>
    <li>Menunjukkan pita mana yang paling penting ditangani.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>% Energi_i = (Area_i / Area_tot) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jumlah persentase seluruh pita harus tepat 100%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kasus 2 (Area_tot = 12,0 g²): Segmen 1 menyumbang 16,7% dan Segmen 2 menyumbang 83,3% total energi.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan metrik persentase energi ini untuk memprioritaskan isolasi atau pengaku.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada studi kasus Bab 14D.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 20.</p>

  </details>

  <details>
  <summary><h3>D. Kasus 4: Konversi Satuan dari g²/Hz ke (m/s²)²/Hz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konversi satuan PSD antara g²/Hz dan satuan SI murni (m/s²)²/Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena 1 g = 9,80665 m/s², maka 1 g² = 96,17 (m/s²)².</li>
    <li>Pengali konversi PSD sering terlupakan pangkat duanya!</li>
    <li>Gunakan faktor ≈ 96,2 (atau 9,81²).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 g²/Hz ≈ 96,17 (m/s²)²/Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_SI = G_g × 9,80665².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>PSD 0,04 g²/Hz setara dengan 0,04 × 96,17 = 3,85 (m/s²)²/Hz (bukan 0,39!).</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa ulang dimensi kuadrat sebelum memasukkan data ke skrip FEA.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan orde magnitudo ~10× lipat.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Mandiri dan Kunci Verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan satu soal profil tiga segmen segi empat lengkap dengan kunci jawaban cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen A: 0,01 g²/Hz (10–60 Hz); Segmen B: 0,04 g²/Hz (60–260 Hz); Segmen C: 0,005 g²/Hz (260–1.000 Hz).</li>
    <li>Hitung luas tiap segmen, total G_rms, dan nilai desain puncak 3σ.</li>
    <li>Periksa terhadap kunci di bawah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Area_A = 0,50 g²; Area_B = 8,00 g²; Area_C = 3,70 g².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G_rms = √(0,50 + 8,00 + 3,70); G_peak,3σ = 3 × G_rms.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: Area_tot = 12,20 g² → G_rms = 3,49 g RMS; puncak desain 3σ = 10,48 g. Segmen B mendominasi 65,6% energi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlatih pada profil datar sebelum mencoba profil miring dB/oktaf Bab 3B.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan inti PSD-RMS.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Statistik Amplitudo Sesaat dan Nilai Puncak Sinyal Acak Sekilas</h2></summary>

<p><strong>Catatan:</strong> Sinyal acak tidak memiliki satu nilai puncak tetap. Makin lama mesin beroperasi, makin besar peluang terjadinya satu puncak ekstrem langka. Bab ini memperkenalkan hukum pertumbuhan nilai puncak ekstrem.</p>

  <details>
  <summary><h3>A. Fungsi Kerapatan Peluang (PDF) Gaussian dan Histogram</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca bentuk kurva distribusi amplitudo sesaat sinyal waktu untuk menilai apakah proses benar-benar Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot histogram sampel waktu x(t) membentuk kurva lonceng simetris.</li>
    <li>Lebar lonceng ditentukan oleh standar deviasi σ (= RMS bila μ = 0).</li>
    <li>Bentuk lonceng dengan ekor melebar menandakan kurtosis &gt; 3 (non-Gaussian).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p(x) = [1 / (σ√(2π))] exp[-(x - μ)² / (2σ²)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek simetri kiri-kanan (skewness ≈ 0) dan ketajaman puncak (kurtosis ≈ 3).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram getaran pipa turbulen (Bab 14) membentuk lonceng simetris rapi dengan 95,4% data jatuh di rentang ±2σ.</p>

  <h4>Batas Cakupan</h4>
  <p>Sinyal sinus murni membentuk kurva berbentuk huruf U (dua puncak di ±A), bukan lonceng.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep kurtosis Bab 4.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 3.2.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Puncak Terukur Makin Besar Bila Rekaman Makin Lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep nilai ekstrem yang diharapkan (expected maximum peak) sebagai fungsi jumlah siklus N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam 10 detik mungkin muncul puncak 3,2σ.</li>
    <li>Dalam 1 jam (jutaan sampel) dapat muncul puncak 4,2σ hingga 4,5σ.</li>
    <li>Pendekatan cepat: Faktor puncak rata-rata CF_max ≈ √[2 ln(f_0+ · T)].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_0+ frekuensi lintas-nol (Hz); T durasi operasi total (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>CF_exp ≈ √[2 ln(f_0+ T)] + 0,5772 / √[2 ln(f_0+ T)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada getaran 100 Hz: selama T = 10 detik (N = 1.000 siklus), puncak ekstrem yang diharapkan adalah 3,72 + 0,16 = 3,87σ; selama 10 jam (N = 3,6×10⁶ siklus) naik menjadi 5,49 + 0,11 = 5,60σ. Latihan: hitung CF_exp untuk f₀₊ = 50 Hz dan T = 200 detik (kunci: 4,44σ).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan kaget bila puncak 4,5σ muncul sesekali pada uji ketahanan durasi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk batas aman tegangan lelah Bab 19.</p>
  <p><strong>Sumber:</strong> Newland, D. E. (1993), An Introduction to Random Vibrations (Ed. 3), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Konsep Peluang Terlampauinya Ambang (Level Crossing Rate)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata berapa kali per detik sinyal acak melintasi suatu batas amplitudo kritis a (Rumus Rice).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ν_a+ = f_0+ × exp[-a² / (2σ²)].</li>
    <li>Makin tinggi ambang a, makin jarang sinyal melintasinya secara eksponensial.</li>
    <li>Digunakan untuk memperkirakan frekuensi benturan stopper isolator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ν_a+ laju lintas-atas ambang a per detik (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>T_tunggu rata-rata antara dua pelampauan = 1 / ν_a+ (detik).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk getaran 50 Hz (σ = 1 mm), ambang a = 3 mm dilintasi rata-rata 50 × exp(-4,5) = 0,56 kali/detik (kira-kira sekali tiap 1,8 detik).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk proses Gaussian stasioner.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penentuan jarak aman celah stopper Bab 6D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 14.3 &amp; 14.7.</p>

  </details>

  <details>
  <summary><h3>D. Batas Puncak Non-Gaussian (Sinyal Impulsif/Terkonstriksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rumus 3σ meremehkan puncak nyata pada jalan berlubang atau mesin berbenturan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal dengan kurtosis K = 6–10 sering mengalami puncak 6σ–8σ.</li>
    <li>Penggunaan aturan baku 3σ pada desain braket kendaraan berisiko patah dini.</li>
    <li>Gunakan pengukuran rekaman lapangan untuk menentukan faktor puncak sebenarnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heavy-tailed distribution distribusi berekor panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bila K &gt; 4, laporkan nilai persentil 99,9% terukur sebagai acuan puncak tambahan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Getaran truk melintasi jalan berbatu bisa menghasilkan K = 8 dengan puncak sesaat 7× lebih tinggi dari nilai RMS rata-rata perjalanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Terkait erat dengan pengujian lingkungan kendaraan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke kurtosis Bab 4.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas Pengukuran Nilai RMS vs Nilai Puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan mengapa standar evaluasi mesin (seperti ISO 20816) memilih RMS alih-alih nilai puncak tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>RMS konvergen cepat dan stabil terhadap durasi rekaman.</li>
    <li>Nilai puncak tunggal selalu terus merangkak naik tanpa batas saat rekaman diperpanjang.</li>
    <li>Bandingkan puncak hanya pada durasi rekam yang persis sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas estimasi statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan selalu RMS sebagai indikator utama kondisi mesin tunak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah durasi ukur dari 2 detik menjadi 60 detik hanya menggeser RMS &lt; 2%, tetapi dapat menaikkan pembacaan puncak maksimum sebesar +30%.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsisten dengan Buku 33 Bab 8F.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar reliabilitas pencatatan Bab 21.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Angka Statistik Minimum untuk Laporan Getaran Acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan lima angka wajib yang merangkum domain waktu sinyal acak secara lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Mean (harus ≈ 0 setelah detrend).</li>
    <li>2. RMS (energi utama).</li>
    <li>3. Peak absolut dan Crest Factor.</li>
    <li>4. Kurtosis (deteksi impak).</li>
    <li>5. Durasi total T rekaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Summary statistics card.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lampirkan kelima angka ini di pojok grafik spektrum PSD.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyertakan T = 60 s bersama nilai Peak dan Kurtosis membuat pembaca dapat menilai keandalan statistik laporan secara instan.</p>

  <h4>Batas Cakupan</h4>
  <p>Cukup untuk keperluan verifikasi dan dokumentasi industri umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan batas analisis linear Bab 17.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas Analisis Linear untuk Mesin dengan Kelonggaran dan Benturan</h2></summary>

<p><strong>Catatan:</strong> Asumsi linearitas runtuh begitu poros menabrak celah bantalan atau kaki mesin terangkat dari pelat dasar. Bab ini memetakan gejala yang menandakan perlunya kewaspadaan terhadap analisis linear.</p>

  <details>
  <summary><h3>A. Model Kekakuan Sepotong-Sepotong (Piecewise-Linear Gap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif gaya pemulih yang bernilai nol di dalam celah bebas ±d lalu melonjak kaku saat menyentuh dinding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam rentang |x| &lt; d, gaya pegas F(x) = 0 (zona mati / deadband).</li>
    <li>Di luar |x| ≥ d, gaya melonjak curam k·(|x| - d).</li>
    <li>Ciri khas bantalan longgar atau baut jangkar kendor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d setengah celah bebas (clearance, m); k kekakuan kontak dinding (N/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>F(x) = 0 bila |x| ≤ d; F(x) = k·(x - d·sign(x)) bila |x| &gt; d.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Baut kaki pompa yang longgar 0,3 mm memungkinkan pelat bergerak bebas lalu membentur mur dengan suara ketukan tajam tiap putaran. Latihan: untuk d = 0,2 mm dan k = 50 kN/m, hitung gaya saat x = 0,5 mm (kunci: 15 N).</p>

  <h4>Batas Cakupan</h4>
  <p>Model eksak memerlukan simulasi numerik langkah waktu (time-stepping).</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam khusus mengenai lompatan amplitudo di Bab 22.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.2.</p>

  </details>

  <details>
  <summary><h3>B. Runtuhnya Uji Resiprositas dan Homogenitas Linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan dua uji praktis untuk mendeteksi kegagalan asumsi linear dalam analisis modal maupun pengujian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Homogenitas: menggandakan gaya input tidak lagi menggandakan output.</li>
    <li>Resiprositas: FRF H_ij ≠ H_ji akibat celah atau gesekan kering.</li>
    <li>Bentuk kurva FRF tampak miring atau pecah-pecah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_ij = H_ji syarat resiprositas Maxwell-Betti untuk sistem linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji dua arah dengan palu impak (titik A → B dan B → A); selisih besar menandakan nonlinieritas kuat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila memukul keras memberi frekuensi alami berbeda 10% dari memukul pelan, pemodelan modal linear tidak lagi akurat untuk memprediksi respons.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini wajib sebelum memakai data FRF untuk korelasi model.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pengujian modal Buku 31.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing (Ed. 2), Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Koherensi Rendah pada Pengukuran FRF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan nilai koherensi γ²(f) di bawah 0,8 sebagai indikator gangguan derau atau nonlinieritas lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koherensi γ²(f) bernilai 0 sampai 1 mengukur hubungan linear input-output.</li>
    <li>γ² ≈ 1 menandakan hubungan linear bersih.</li>
    <li>Penurunan γ² di puncak resonansi sering menandakan benturan celah atau kelonggaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ²(f) = |G_xy(f)|² / [G_xx(f) G_yy(f)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek selalu grafik koherensi berdampingan dengan FRF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan koherensi menjadi 0,45 tepat pada frekuensi 25 Hz walaupun energi input kuat merupakan tanda khas benturan nonlinier pada sambungan baut.</p>

  <h4>Batas Cakupan</h4>
  <p>Derau lingkungan juga menurunkan koherensi; lakukan uji ulang dengan rata-rata lebih banyak.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan verifikasi uji homogenitas Bab 9E.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 6.1.</p>

  </details>

  <details>
  <summary><h3>D. Peran Gesekan Kering (Coulomb) pada Sambungan Kendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan redaman viskos linear terhadap gesekan kering yang memiliki gaya konstan berlawanan arah kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada redaman viskos, amplitudo bebas meluruh eksponensial.</li>
    <li>Pada gesekan kering, amplitudo meluruh lurus (linier) dan dapat berhenti sebelum nol.</li>
    <li>Menyebabkan ketidakkonsistenan puncak pada getaran kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_f = μ_k N sign(ẋ) gaya gesek Coulomb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Peluruhan tiap setengah siklus: ΔA = 2 μ_k N / k (konstan).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros ringan pada bantalan kering menunjukkan peluruhan segitiga linier saat dipukul, bukan kurva melengkung eksponensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Perilaku gesekan ini lazim dijumpai pada isolator kabel baja (wire rope).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat peredaman isolator Buku 33 Bab 2C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 2.6 &amp; 3.6.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa Rumus Zona ISO 20816 Tetap Boleh Dipakai sebagai Saringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa meskipun sistem nonlinier melanggar teori linear, nilai mm/s RMS tetap sah dipakai sebagai indikator keparahan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi total tetap membesar saat benturan celah menguat.</li>
    <li>Namun spektrum FFT menampakkan deret harmonik panjang dan kurtosis melonjak.</li>
    <li>Gunakan tanda tersebut untuk segera memeriksa baut/celah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Severity screening vs linear modal prediction.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laporkan status zona ISO 20816 disertai catatan adanya indikasi nonlinieritas (harmonik panjang / K &gt; 4).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dengan baut longgar mungkin masih terukur 4,2 mm/s RMS (Zona C) tetapi nilai itu cukup memicu pemeriksaan kunci torsi tanpa perlu analisis nonlinier rumit.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi zona bukan diagnosis akhir akar masalah mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga relevansi praktis dengan Buku 33 Bab 9.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>F. Batas Frekuensi Terpengaruh oleh Benturan Mikro</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana energi benturan cepat tersebar melebar melampaui pita ISO 10–1.000 Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin singkat durasi benturan Δt, makin lebar spektrum frekuensinya (≈ 1 / Δt).</li>
    <li>Tumbukan logam-ke-logam (Δt ≈ 0,5 ms) melepaskan energi hingga &gt; 2.000 Hz.</li>
    <li>Akselerometer stud atau lem keras wajib dipakai bila ingin melihatnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_max,imp ≈ 1 / Δt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan overall percepatan (g) pita lebar terhadap kecepatan (mm/s) pita 10–1.000 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tumbukan durasi 0,2 ms dapat membangkitkan frekuensi hingga ~5 kHz yang hampir tidak menggerakkan angka mm/s pada pita 10–1.000 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemasangan magnet lemah menyaring habis energi benturan frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan pemasangan sensor Buku 33 Bab 6 dengan fisika benturan.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Bab 2.</p>

  </details>

  <details>
  <summary><h3>G. Kapan Memerlukan Simulasi Nonlinier Lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi saat analisis linear sudah gagal total dan perancang perlu beralih ke perangkat lunak dinamika nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Benturan rutin pada komponen presisi atau penggerak roda gigi bebas beban (backlash).</li>
    <li>Fenomena jump resonance yang membahayakan operasi normal.</li>
    <li>Analisis identifikasi sistem nonlinier tingkat lanjut berada di luar cakupan Buku 34.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Time-integration (Runge-Kutta / Newmark-β) untuk persamaan nonlinier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Mulai selalu dengan memperbaiki sumber fisik kelonggaran (kencangkan baut, ganti bantalan) sebelum membuat model nonlinier rumit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 90% kasus mesin industri, kelonggaran diperbaiki secara mekanis, bukan dimodelkan matematis.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan header buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kendaraan Bab 18.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Getaran Acak pada Kendaraan dan Peralatan Angkut Sekilas Lingkungan Kerjanya</h2></summary>

<p><strong>Catatan:</strong> Produk yang diangkut truk, kereta, atau pesawat mengalami getaran acak pita lebar terus-menerus selama perjalanan. Bab ini memperkenalkan lingkungan PSD transportasi secara ringkas.</p>

  <details>
  <summary><h3>A. Karakteristik PSD Jalan Raya (Truk &amp; Mobil)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali rentang frekuensi dominan getaran sasis kendaraan dari ketidakrataan jalan dan sistem suspensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak rendah 1–3 Hz: gerak bodi di atas suspensi utama (sprung mass).</li>
    <li>Puncak 10–20 Hz: resonansi ban dan poros roda (unsprung mass).</li>
    <li>Lantai acak lebar meluruh menuju 200–500 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil PSD transportasi (g²/Hz) menurut standar uji seperti ASTM D4169 / ISTA 3A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan profil PSD standar hanya untuk saringan desain awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Getaran bak truk umum memiliki overall percepatan di kisaran 0,5–0,8 g RMS dengan puncak energi terbesar di pita 3–5 Hz dan 12–18 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti uji random vibration produk lengkap sesuai standar resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Sesuai batas cakupan header buku ini.</p>
  <p><strong>Sumber:</strong> ASTM D4169 / ISO 16750-3 (Road vehicles - Mechanical loads).</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan Lingkungan Kereta, Kapal, dan Pesawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sebaran energi frekuensi dominan lintas moda transportasi utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kereta: energi rendah kuat disertai tumbukan sambungan rel.</li>
    <li>Kapal: energi rendah dari gelombang laut plus harmonik mesin diesel.</li>
    <li>Pesawat: energi acak frekuensi tinggi (100–2.000 Hz) dari aliran jet dan turbulensi udara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Envelope PSD lintas moda transportasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sesuaikan uji kemasan atau dudukan elektronik dengan moda angkut terberat yang akan dilalui.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen avionik umumnya diuji pada rentang 20–2.000 Hz dengan G_rms tinggi (3–10 g RMS), jauh lebih lebar daripada truk darat (1–200 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Data spesifik selalu mengacu pada spesifikasi klien atau standar industri terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi profil jalan raya Subbab 18A.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 20.</p>

  </details>

  <details>
  <summary><h3>C. Resonansi Kemasan dan Bahaya Amplifikasi di Atas Bak Truk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menempatkan barang berfrekuensi alami ~15 Hz langsung di atas truk memicu kerusakan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila frekuensi alami suspensi kemasan cocok dengan puncak 10–18 Hz jalan raya, gaya diperkuat berkali-kali.</li>
    <li>Gunakan bantalan busa/karet agar frekuensi sistem jauh di atas atau jauh di bawah puncak jalan.</li>
    <li>Periksa simpangan relatif agar tidak menekan dus hingga kempis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmissibilitas kemasan pada eksitasi acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan rumus Miles (Bab 6B) untuk menaksir G_rms yang sampai ke produk di dalam kotak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Produk f_n = 15 Hz (Q = 4) di atas truk ber-PSD 0,01 g²/Hz pada 15 Hz mengalami respons √[(π/2)×15×4×0,01] = 0,97 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu uji prototipe fisik bila produk bernilai tinggi dan mudah rusak.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung persamaan Miles Bab 6B.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 41.</p>

  </details>

  <details>
  <summary><h3>D. Komponen Kejut Non-Stasioner (Lubang Jalan / Handling Drop)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan getaran jalan tunak (PSD) dari guncangan tajam sesaat saat truk menghantam polisi tidur atau barang dijatuhkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PSD merata-ratakan energi sepanjang jam perjalanan sehingga menyamarkan satu hentakan keras.</li>
    <li>Hentakan singkat dicatat oleh kurtosis tinggi dan diuji terpisah dengan shock/SRS (Bab 20).</li>
    <li>Keduanya wajib ditinjau berdampingan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stasioner (PSD) vs non-stasioner impulsif (Shock).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur kurtosis rekaman jalan; bila K &gt; 4,5 pisahkan kejadian kejut dari PSD tunak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghilangkan rekaman polisi tidur mencegah PSD jalan raya tampak melenceng terlalu tinggi sepanjang perjalanan normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Data kejut tetap disimpan terpisah untuk analisis SRS.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan SRS pada Bab 20.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 12.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Batas Cakupan Pengujian Random Vibration Produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa pelaksanaan uji getar acak produk penuh di shaker elektrodinamik berada di luar lingkup buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku ini hanya memperkenalkan cara membaca profil PSD dan menaksir respons dasar.</li>
    <li>Perancangan fixture, notching, dan protokol uji penuh (MIL-STD-810H / ISO 16750-3) membutuhkan panduan uji tersendiri.</li>
    <li>Berguna sebagai wawasan sebelum berkolaborasi dengan laboratorium uji.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notching pembatasan daya shaker pada resonansi utama produk uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Siapkan selalu profil PSD beserta nilai G_rms total dan durasi tiap sumbu (X, Y, Z) saat meminta layanan lab.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melampirkan profil 20–2.000 Hz, 4,5 g RMS, 2 jam/sumbu memudahkan komunikasi teknis dengan laboratorium pengujian.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan header buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Lanjut ke dampak lelah jangka panjang Bab 19.</p>
  <p><strong>Sumber:</strong> ISO 16750-3 / MIL-STD-810H (Method 514.8).</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Lelah akibat Getaran Acak dan Penumpukan Siklus Kecil Sekilas</h2></summary>

<p><strong>Catatan:</strong> Komponen mesin jarang patah oleh satu beban puncak tunggal, melainkan oleh jutaan siklus tegangan acak yang menumpuk perlahan. Bab ini mengenalkan teknik tiga-pita Steinberg dan aturan Miner.</p>

  <details>
  <summary><h3>A. Aturan Akumulasi Kerusakan Palmgren-Miner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep penjumlahan fraksi umur lelah D dari berbagai tingkat tegangan acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap tingkat tegangan σ_i memicu n_i siklus dari kapasitas batas N_i pada kurva S-N.</li>
    <li>Kerusakan total: D = Σ (n_i / N_i).</li>
    <li>Kegagalan diprediksi terjadi saat D ≥ 1,0 (desain aman umumnya D ≤ 0,5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D indeks kerusakan lelah kumulatif (Miner sum); n_i siklus aktual; N_i siklus batas S-N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>D = n₁/N₁ + n₂/N₂ + n₃/N₃.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila suatu braket menghabiskan 0,30 umur pada tegangan tinggi dan 0,25 pada tegangan sedang, total kerusakan kumulatifnya D = 0,55 (masih menyisakan 45% umur teoretis).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Miner mengabaikan urutan kejadian beban tinggi vs rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi teknik tiga-pita Steinberg pada Subbab 19B.</p>
  <p><strong>Sumber:</strong> Steinberg, D. S. (2000), Vibration Analysis for Electronic Equipment (Ed. 3), Wiley, Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Teknik Tiga-Pita Steinberg (1σ, 2σ, dan 3σ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir cepat umur lelah getaran acak Gaussian menggunakan tiga pita probabilitas baku Steinberg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat 1σ (RMS) berlangsung 68,3% dari total waktu.</li>
    <li>Tingkat 2σ berlangsung 27,1% dari total waktu.</li>
    <li>Tingkat 3σ berlangsung 4,33% dari total waktu (sisa 0,27% &gt; 3σ diabaikan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n₁ = 0,683·f_0+·T; n₂ = 0,271·f_0+·T; n₃ = 0,0433·f_0+·T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>D = n₁/N₁ + n₂/N₂ + n₃/N₃, di mana N_i diambil dari kurva S-N material pada tegangan 1σ, 2σ, dan 3σ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada frekuensi 100 Hz selama T = 1 jam (360.000 siklus): n₁ = 245880, n₂ = 97560, dan n₃ = 15588 siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Walaupun hanya muncul 4,33% waktu, pita 3σ biasanya menyumbang kerusakan terbesar akibat kemiringan kurva S-N yang curam.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai nilai σ dari hasil Miles Bab 6B.</p>
  <p><strong>Sumber:</strong> Steinberg, D. S. (2000), Vibration Analysis for Electronic Equipment (Ed. 3), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Siklus Kecil di Bawah Batas Lelah Tetap Berbahaya pada Logam Tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan baja karbon (memiliki endurance limit jelas) terhadap aluminium/kuningan (tidak memiliki batas lelah mendatar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada baja, tegangan di bawah endurance limit hampir tidak menambah kerusakan.</li>
    <li>Pada aluminium dan lasan baja korosif, siklus kecil tetap mengikis umur lelah.</li>
    <li>Jangan membuang siklus 1σ pada komponen aluminium tanpa verifikasi S-N.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Endurance limit (batas lelah tak terhingga) vs kurva S-N terus menurun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan eksponen kemiringan Basquin m (umumnya 5–8 untuk baja/aluminium) untuk menghitung rasio kerusakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva S-N dengan eksponen m = 6, menaikkan tegangan sebesar 2× lipat mempercepat laju kerusakan lelah menjadi 2⁶ = 64× lebih cepat!</p>

  <h4>Batas Cakupan</h4>
  <p>Efek konsentrasi tegangan (takik/lasan) memperparah sensitivitas tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Pertimbangan kritis bagi desain braket ringan dan papan PCB.</p>
  <p><strong>Sumber:</strong> Steinberg, D. S. (2000), Vibration Analysis for Electronic Equipment (Ed. 3), Bab 8 &amp; Budynas, R. G., &amp; Nisbett, J. K. (2020), Shigley&#x27;s Mechanical Engineering Design (Ed. 11), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Umur Lelah dan Nilai RMS (Hukum Pangkat Curam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sensitivitas ekstrem umur lelah komponen terhadap sedikit kenaikan level G_rms.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk uji dipercepat (accelerated testing): T₁ / T₂ = (G₂ / G₁)^m.</li>
    <li>Umumnya eksponen m antara 4 hingga 8 (sering dipakai m = 4–6 dalam standar uji).</li>
    <li>Menurunkan getaran 20% saja dapat melipatgandakan umur lelah menjadi 3× lipat!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m eksponen akselerasi lelah (Basquin slope).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>G₂ = G₁ × (T₁ / T₂)^{1/m}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen harus bertahan 1.000 jam pada 1,0 g RMS dan diuji dipercepat selama 10 jam dengan m = 4, level uji yang diperlukan adalah 1,0 × (1000/10)^0.25 = 3,16 g RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan m yang terlalu tinggi dalam uji dipercepat dapat memicu mode gagal yang tidak realistis.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan praktis untuk perencanaan uji ketahanan produk.</p>
  <p><strong>Sumber:</strong> MIL-STD-810H (Method 514.8, Annex A).</p>

  </details>

  <details>
  <summary><h3>E. Pengenalan Metode Hitung Siklus (Rainflow vs Dirlik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan secara ringkas dua pendekatan standar saat sinyal acak bersifat pita lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain waktu: algoritma Rainflow counting menghitung pasangan siklus tertutup dari data mentah.</li>
    <li>Domain frekuensi: rumus analitik Dirlik menaksir distribusi siklus langsung dari momen spektral m₀, m₁, m₂, m₄ PSD.</li>
    <li>Keduanya dihitung oleh perangkat lunak FEA/fatigue modern.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_k = ∫ f^k G(f) df momen spektral ke-k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan Steinberg untuk estimasi cepat pita sempit; gunakan Dirlik atau Rainflow untuk pita lebar kritis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada spektrum ganda (dua puncak resonansi jauh terpisah), Rainflow dan Dirlik jauh lebih akurat daripada Steinberg.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail algoritma pemrograman berada di luar ruang lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep momen spektral Bab 5D.</p>
  <p><strong>Sumber:</strong> Dirlik, T. (1985), Application of Computers in Fatigue Analysis (PhD Thesis, University of Warwick).</p>

  </details>

  <details>
  <summary><h3>F. Peran Redaman dalam Memperpanjang Umur Lelah Acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa menaikkan redaman (menurunkan Q) secara langsung memangkas G_rms dan memperpanjang umur lelah drastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari Miles: G_rms ∝ √Q.</li>
    <li>Maka menaikkan redaman 4× (Q turun 4×) memangkas G_rms menjadi separuhnya.</li>
    <li>Dengan eksponen lelah m = 6, umur lelah melonjak menjadi 2⁶ = 64× lebih lama!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Redaman viskoelastik / constrained layer damping.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi apakah lapisan peredam murah lebih efektif daripada menebalkan pelat logam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempelkan lapisan karet peredam pada panel tipis dapat menggandakan ζ dan memperpanjang umur lelah sambungan las berkali-kali lipat tanpa menambah banyak berat.</p>

  <h4>Batas Cakupan</h4>
  <p>Sejalan dengan manfaat desain pengurangan Q pada Bab 6B.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar kelelahan sebelum beralih ke kejut SRS Bab 20.</p>
  <p><strong>Sumber:</strong> Steinberg, D. S. (2000), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Spektrum Kejut (Shock Response Spectrum) Sekilas di Luar PSD Stasioner</h2></summary>

<p><strong>Catatan:</strong> Guncangan singkat seperti jatuh, ledakan, atau tumbukan palu bersifat transien non-stasioner sehingga tidak cocok diringkas dengan PSD. Industri memakai Shock Response Spectrum (SRS) untuk menilainya.</p>

  <details>
  <summary><h3>A. Mengapa PSD Gagal Mendeskripsikan Pulsa Kejut Tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hilangnya ketajaman puncak energi akibat perataan waktu pada estimasi PSD untuk sinyal transien singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PSD mengasumsikan sinyal berlanjut stabil tanpa henti.</li>
    <li>Satu pulsa kejut 5 ms di dalam rekaman 10 detik akan terencerkan oleh faktor 2.000×.</li>
    <li>Kebutuhan alat ukur yang langsung menangkap respons puncak maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transien kejut (shock pulse) vs stasioner acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan SRS untuk peristiwa berdurasi sangat pendek (milidetik hingga puluhan milidetik).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji jatuh telepon genggam setinggi 1 m berlangsung hanya beberapa milidetik dan wajib dievaluasi dengan percepatan puncak/SRS, bukan nilai g RMS. Latihan: pulsa 5 ms dalam rekaman 10 s mengalami pengenceran faktor berapa? (kunci: 2.000×).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila pulsa kejut berulang periodik rapat, tetap cek spektrum energi total.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas pemakaian PSD dari Bab 1B.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 23.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Fisik Shock Response Spectrum (SRS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami SRS sebagai kumpulan nilai puncak percepatan maksimum yang dialami oleh deretan osilator SDOF berfrekuensi alami berbeda f_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu X: frekuensi alami osilator f_n (Hz).</li>
    <li>Sumbu Y: percepatan puncak maksimum |ẍ|_max (g).</li>
    <li>Umumnya dihitung dengan redaman standar Q = 10 (ζ = 0,05).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maximax SRS nilai terbesar dari respons positif dan negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Setiap titik di kurva SRS menjawab: berapa g puncak yang dirasakan komponen berfrekuensi alami f_n?</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen elektronik memiliki f_n = 300 Hz, cukup baca sumbu Y grafik SRS di 300 Hz untuk mengetahui beban puncak efektifnya.</p>

  <h4>Batas Cakupan</h4>
  <p>SRS tidak menyimpan informasi durasi atau jumlah siklus, hanya puncak maksimum.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan langsung terhadap kurva respon frekuensi acak Bab 6.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 3.6, hal. 255-260.</p>

  </details>

  <details>
  <summary><h3>C. Tiga Zona Kurva SRS (Rendah, Tengah, dan Tinggi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola klasik kurva SRS saat melintasi tiga rentang frekuensi dibanding durasi pulsa τ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi rendah (f_n τ ≪ 1): sistem lambat; respons naik miring proporsional f_n.</li>
    <li>Frekuensi menengah (f_n τ ≈ 0,5–1): zona amplifikasi maksimum (puncak bisa 1,5–2× puncak pulsa!).</li>
    <li>Frekuensi tinggi (f_n τ ≫ 1): sistem sangat kaku; respons mendatar tepat sama dengan puncak pulsa masukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ durasi pulsa kejut (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada frekuensi sangat tinggi, percepatan massa hampir sama persis dengan percepatan dasar (a_out ≈ a_in).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa setengah-sinus 100 g berdurasi τ = 10 ms mengalami amplifikasi puncak ~175 g pada komponen berfrekuensi alami sekitar 70–100 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip penting untuk menghindari frekuensi komponen tepat di puncak amplifikasi SRS.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan resonansi kejut terhadap batas aman isolator.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 4.3.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Pulsa Klasik (Half-Sine, Haversine, Sawtooth)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal bentuk pulsa kejut baku dalam spesifikasi pengujian mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Half-sine: karakteristik benturan elastis lunak/pabrik.</li>
    <li>Terminal peak sawtooth: banyak dipakai dalam uji militer untuk menghasilkan spektrum SRS merata.</li>
    <li>Setiap bentuk memiliki kurva SRS berbeda meski puncak g-nya sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔV luas area di bawah kurva percepatan-waktu (perubahan kecepatan, m/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk half-sine: ΔV = (2/π) × a_peak × τ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa half-sine 50 g berdurasi τ = 0,011 s menghasilkan ΔV = (2/π)×50×9,81×0,011 = 3,43 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>SRS dari pulsa singkat hanya dapat dipercaya hingga frekuensi maksimum di bawah batas aliasing f_s.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan standar uji transportasi dan penanganan barang Bab 18D.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Bab 23.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Laju Sampel Tinggi pada Pengukuran Kejut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan laju sampel f_s minimal 10× frekuensi tertinggi SRS agar puncak kejut tidak terlewat di antara sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari aturan Nyquist 2,56× untuk FFT, kejut membutuhkan oversampling tinggi.</li>
    <li>Aturan praktis ISO 18431-4: f_s ≥ 10 × f_max,SRS.</li>
    <li>Filter anti-aliasing tidak boleh meredam ujung depan pulsa terlalu tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Oversampling perekaman domain waktu kejut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk melihat SRS hingga 2.000 Hz, gunakan f_s ≥ 20.000 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila f_s terlalu rendah (hanya 5.000 Hz untuk kejut tajam 2 kHz), puncak aktual pulsa dapat lolos di antara dua titik sampling dan meremehkan SRS hingga 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu periksa sinyal bebas saturasi/clipping ADC (terutama sensor IEPE).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 21.</p>
  <p><strong>Sumber:</strong> ISO 18431-4 (Mechanical vibration and shock - Signal processing - Part 4: Shock-response spectrum analysis).</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan Cepat PSD vs SRS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perbedaan utama tujuan, satuan, dan kondisi pemakaian kedua spektrum dalam satu panduan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PSD: getaran acak tunak kontinu, satuan g²/Hz, untuk kelelahan (fatigue).</li>
    <li>SRS: pulsa kejut singkat, satuan g puncak, untuk ketahanan patah sesaat.</li>
    <li>Keduanya tidak dapat saling dipertukarkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan spektrum sesuai sifat waktu kejadian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek rekaman waktu mentah sebelum memutuskan menghitung PSD atau SRS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Guncangan start-up pompa berulang masuk ke analisis transien/kejut, sedangkan dengung pompa selama 8 jam dihitung sebagai PSD stasioner.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan pengantar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan akuisisi data panjang Bab 21.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 3.</p>

  </details>

  <details>
  <summary><h3>G. Batas Cakupan Terhadap Uji Kejut Pyrotechnic &amp; Produk Penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas wawasan SRS pada Buku 34 terhadap pengujian kejut ekstrem dirgantara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pyroshock mencapai puluhan ribu g di frekuensi puluhan kHz dan butuh akselerometer khusus.</li>
    <li>Buku ini hanya memberikan pemahaman dasar kurva SRS standar.</li>
    <li>Protokol uji lengkap merujuk ke MIL-STD-810H Method 516.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pyroshock di luar cakupan buku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rujuk standar khusus jika spesifikasi produk menuntut uji jatuh ekstrem atau pyroshock.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cukup untuk membedakan konsep PSD vs SRS dalam diskusi teknis teknik mesin umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga disiplin batas cakupan Buku 34.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 18E.</p>
  <p><strong>Sumber:</strong> MIL-STD-810H (Method 516.8).</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Perekaman Data Panjang dan Pemotongan Rekaman untuk Rata-Rata Spektrum Acak</h2></summary>

<p><strong>Catatan:</strong> Mencapai estimasi PSD acak yang halus dan jujur secara statistik menuntut perekaman data panjang, pemotongan ke segmen-segmen stasioner, serta perataan linear dengan overlap.</p>

  <details>
  <summary><h3>A. Menghitung Durasi Rekaman Total dari Target Galat ε_r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hubungan ε_r = 1 / √N_avg untuk merancang berapa lama perekaman yang wajib dilakukan di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin kecil galat acak yang diinginkan, makin banyak segmen independen yang dibutuhkan.</li>
    <li>Durasi total tanpa overlap: T_total = N_avg / Δf.</li>
    <li>Overlap 50% memangkas waktu rekam hampir setengahnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε_r = 1 / √N_avg; N_avg ≈ 1 / ε_r².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk Δf = 1,0 Hz dan target galat ≤ 10% (N_avg = 100): butuh T_total ≈ 50,5 detik (overlap 50%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ingin Δf = 0,5 Hz dan galat acak ≤ 15% (N_avg = 45), durasi tanpa overlap adalah 90 detik (atau ~46 detik dengan overlap 50%).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan kondisi operasi mesin benar-benar stasioner sepanjang waktu rekam tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pengurangan gerigi derau Bab 12A.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 8 &amp; 11.</p>

  </details>

  <details>
  <summary><h3>B. Pemotongan Rekaman ke Segmen Stasioner (Editing Transien)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membersihkan rekaman panjang dari kejadian tak terduga (orang tersandung kabel, pintu terbanting, atau lonjakan beban) sebelum menghitung PSD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu benturan asing dapat merusak seluruh rata-rata PSD.</li>
    <li>Tandai dan potong segmen anomali secara manual di domain waktu.</li>
    <li>Gunakan hanya segmen bersih yang stasioner untuk perhitungan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data editing / stationary segment selection.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat dalam laporan berapa detik data yang dibuang dan alasannya agar transparan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari rekaman 120 detik getaran pipa, membuang 3 detik saat teknisi lain memukul flange menjaga kurva PSD tetap murni mewakili aliran fluida.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan membuang puncak asli proses hanya untuk mempercantik grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan interpretasi kurtosis dan PSD.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 10.6.</p>

  </details>

  <details>
  <summary><h3>C. Manfaat dan Batas Overlap 50% dengan Jendela Hanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menumpuk segmen 50% mengembalikan energi di tepi jendela Hanning sekaligus mempercepat konvergensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jendela Hanning menekan nilai sinyal mendekati nol di kedua ujung segmen.</li>
    <li>Overlap 50% menempatkan bagian tengah segmen berikutnya tepat di ujung segmen sebelumnya.</li>
    <li>Overlap di atas 75% tidak lagi banyak menambah informasi independen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overlap ratio = 50% (standar Welch method).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Metode Welch adalah standar baku hampir semua analyzer dan pustaka SciPy (scipy.signal.welch).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 50% overlap, rekaman 60 detik dengan panjang blok 2 detik menghasilkan 59 segmen rata-rata (bukan hanya 30 segmen).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan selalu mengoreksi energi jendela (ENBW) saat menghitung PSD.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori jendela Bab 2E dengan praktik komputasi.</p>
  <p><strong>Sumber:</strong> Welch, P. D. (1967), IEEE Trans. Audio Electroacoust. 15(2).</p>

  </details>

  <details>
  <summary><h3>D. Menyimpan Rekaman Domain Waktu Mentah (Raw Time History)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pentingnya menyimpan data mentah alih-alih hanya gambar tangkapan layar PSD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan data mentah, pengguna dapat memproses ulang dengan Δf baru, menghitung kurtosis, atau membuang glitch kapan saja.</li>
    <li>Gambar PDF/PNG tidak dapat diintegrasikan ulang atau di-zoom.</li>
    <li>Ukuran berkas digital modern sudah sangat murah disimpan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format terbuka seperti WAV/CSV/HDF5 beserta metadata laju sampel f_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu arsipkan minimal f_s, satuan kalibrasi (m/s² atau g per unit), dan tanggal/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat muncul pertanyaan baru tentang beating sebulan setelah inspeksi, rekaman waktu mentah 60 detik dapat diolah ulang ke Zoom-FFT tanpa perlu kembali ke pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai disiplin pengarsipan Buku 33 Bab 16E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas riset dan jejak audit data.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 10.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan Stasioneritas Sederhana (Uji RMS per Sub-Blok)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi apakah rekaman panjang layak diperlakukan sebagai stasioner dengan membagi menjadi 5–10 sub-blok berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung RMS masing-masing sub-blok (misal per 10 detik).</li>
    <li>Bila nilai RMS antar blok stabil dalam rentang ±10–15%, proses cukup stasioner.</li>
    <li>Bila naik/turun drastis seiring waktu, proses bersifat non-stasioner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Run-test sederhana berbasis variasi RMS antar sub-blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laporkan rentang min–maks RMS sub-blok bersama rata-rata total.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekaman 60 detik dengan RMS sub-blok berturut-turut 2,1; 2,0; 2,2; 2,1; 2,0; 2,1 mm/s terbukti stasioner sangat baik.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk perubahan beban bertahap, pisahkan analisis per tingkat beban.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung syarat pencatatan kondisi operasi Bab 24.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 4.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Ketidaklinieran Kelonggaran yang Menghasilkan Lompatan Amplitudo Mendadak Sekilas</h2></summary>

<p><strong>Catatan:</strong> Di bengkel dan pabrik, penyebab paling umum lompatan getaran mendadak bukanlah pegas Duffing ideal, melainkan kelonggaran mekanis (baut kaki, celah bantalan, poros aus) yang memicu perilaku nonlinier tajam.</p>

  <details>
  <summary><h3>A. Mekanisme Baut Kaki Longgar (Structural Looseness)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana hilangnya gaya jepit baut memungkinkan rangka mesin terangkat dan menampar pelat dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghasilkan bentuk kurva kekakuan asimetris (jauh lebih lunak ke atas daripada ke bawah).</li>
    <li>Membangkitkan deret harmonik panjang (1×, 2×, 3×, 4×, ... hingga 10×).</li>
    <li>Arah vertikal umumnya jauh lebih besar daripada horizontal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soft foot vs structural looseness.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa kekencangan seluruh baut kaki dengan kunci torsi sebelum mengambil keputusan besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu baut pengikat motor 30 kW yang kendor dapat menaikkan getaran vertikal dari 1,5 mm/s menjadi 6,5 mm/s secara tiba-tiba saat beban berubah. Latihan: hitung rasio V/H bila V = 6,5 mm/s dan H = 1,8 mm/s (kunci: 3,61).</p>

  <h4>Batas Cakupan</h4>
  <p>Kencangkan baut dengan pola silang sesuai torsi spesifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke ketidaklinieran celah Bab 17A.</p>
  <p><strong>Sumber:</strong> Mobley, R. K. (2002), An Introduction to Predictive Maintenance (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Lompatan Amplitudo Mendadak Saat Beban Berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa mesin yang semula berjalan tenang bisa tiba-tiba melompat ke getaran tinggi hanya karena perubahan kecil tekanan/beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya statik proses sebelumnya menekan poros rapat ke satu sisi celah bantalan.</li>
    <li>Saat beban turun atau berubah arah, poros bebas melayang dan membentur dinding celah.</li>
    <li>Menciptakan lompatan amplitudo mendadak yang membingungkan operator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Preload kehilangan beban tekan awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat korelasi tajam antara perubahan arus/tekanan proses dan lonjakan getaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa sentrifugal dapat tenang di aliran 100%, namun tiba-tiba menghentak kasar pada aliran 40% saat gaya radial hidrolik berbalik dan membangkitkan kelonggaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa tanda serupa saat katup dibuka/tutup.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan fenomena jump Bab 10C.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 2 &amp; 3.</p>

  </details>

  <details>
  <summary><h3>C. Kelonggaran Bantalan Putar (Internal Rotating Looseness)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri khas munculnya subharmonik (½×, ⅓×) dan deret harmonik panjang akibat celah berlebih antara poros dan bantalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila celah dalam bantalan membesar akibat aus, poros menari membentuk lintasan tak teratur.</li>
    <li>Sinyal waktu menunjukkan potongan tajam berulang tidak simetris.</li>
    <li>Kurtosis melonjak tajam (&gt; 4,5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rotating looseness kelonggaran pada ring dalam/luar bantalan terhadap poros/rumah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan tren arah horizontal vs vertikal serta periksa suhu rumah bantalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Munculnya puncak ½× RPM yang kuat disertai harmonik 1× hingga 6× adalah penanda klasik untuk segera merencanakan inspeksi dudukan bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis mendalam jenis kelonggaran dilanjutkan pada Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan peralihan dari Buku 34 ke Buku 35.</p>
  <p><strong>Sumber:</strong> Mobley, R. K. (2002), An Introduction to Predictive Maintenance (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Fenomena Chaotic-Like pada Benturan Berulang Berat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali gejala sinyal yang tampak seperti lantai derau acak tinggi padahal sumbernya adalah benturan mekanis tak teratur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika kelonggaran sangat parah, selang waktu antar benturan menjadi tidak konsisten.</li>
    <li>Puncak harmonik melebar dan dasar spektrum terangkat naik (raised noise floor).</li>
    <li>Suara mesin terdengar seperti kaleng berisi kerikil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Broadband noise akibat tumbukan tidak periodik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan gelombang waktu mentah untuk melihat impuls-impuls tajam yang berjarak tak beraturan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan yang sangat kendor di dalam rumah cornya dapat menaikkan lantai derau di seluruh pita 50–1.500 Hz sehingga sekilas menyerupai kavitasi fluida.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dinamika chaos formal berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 13B.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 13.9.</p>

  </details>

  <details>
  <summary><h3>E. Uji Ketuk dan Cek Visual Saat Mesin Berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pemeriksaan mekanik sederhana (feeler gauge, dial indicator) untuk mengonfirmasi kelonggaran fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasang dial indicator di kaki motor lalu kendurkan satu baut untuk mendeteksi celah soft foot (&gt; 0,05 mm).</li>
    <li>Angkat poros perlahan dengan tuas aman (LOTO aktif) untuk merasakan celah bantalan.</li>
    <li>Cek keretakan las rangka skid.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LOTO Lockout/Tagout prosedur keselamatan wajib sebelum menyentuh mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan pernah memasukkan alat ukur celah ke dekat komponen berputar saat mesin masih berenergi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan celah 0,25 mm di bawah kaki depan motor langsung menjelaskan getaran nonlinier yang muncul sejak awal komisioning.</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah ini murah dan cepat sebelum melakukan uji spektrum lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan checklist eksternal Buku 33 Bab 23D.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Perbedaan Kelonggaran vs Resonansi Linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan cepat kedua gejala agar tindakan perbaikan tidak salah arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resonansi linier: satu puncak besar dominan di f_n, sensitif perubahan RPM, kurva simetris.</li>
    <li>Kelonggaran nonlinier: banyak harmonik (1×–10×) dan subharmonik, waveform terpotong, K &gt; 4.</li>
    <li>Pengukuran fasa dan run-up/coast-down mempertegas perbedaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan gejala frekuensi dan waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek selalu jumlah harmonik dan nilai kurtosis sebelum menyimpulkan resonansi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan pengaku rangka hanya memperbaiki resonansi, tetapi tidak menyembuhkan baut yang patah atau celah bantalan yang sudah aus.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup pembahasan nonlinier praktis sebelum bab pengaturan akuisisi Bab 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh Bab 9, 10, 17, dan 22.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Memilih Lebar Pita Analisis untuk Memisahkan Puncak Berdekatan pada Sinyal Acak</h2></summary>

<p><strong>Catatan:</strong> Pengaturan f_max dan jumlah garis N_lines menentukan resolusi frekuensi Δf. Bab ini merangkum cara menyeimbangkan resolusi tajam, durasi rekam, dan stabilitas statistik pada sinyal acak.</p>

  <details>
  <summary><h3>A. Rumus Dasar Pemilihan Δf, f_max, dan N_lines</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah garis spektrum minimum yang diperlukan untuk memisahkan dua puncak berdekatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Δf = f_max / N_lines = 1 / T.</li>
    <li>Aturan praktis Hanning: gunakan minimal 3–4 bin di antara dua puncak (Δf ≤ |f₂ - f₁| / 3).</li>
    <li>Pilih N_lines standar daya dua (400, 800, 1.600, 3.200, 6.400).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δf resolusi frekuensi (Hz); N_lines jumlah garis spektrum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>N_lines ≥ 3 × f_max / |f₂ - f₁|.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memisahkan 99 Hz (2× RPM) dari 100 Hz (2 f_L) pada f_max = 1.000 Hz: Δf ≤ 0,33 Hz → pilih N_lines = 3.200 garis (Δf = 0,3125 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memperbesar N_lines sembarangan tanpa mengecek lamanya waktu perekaman T.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung pada Bab 7C dan Bab 11A.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

  <details>
  <summary><h3>B. Trade-Off Resolusi Δf vs Galat Acak ε_r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dilema klasik: memperhalus Δf memperpanjang waktu per blok sehingga menurunkan jumlah rata-rata N_avg dalam durasi yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam total waktu ukur tetap T_tot, memperkecil Δf mengurangi N_avg.</li>
    <li>Akibatnya puncak menjadi lebih terpisah tetapi lantai derau acak menjadi lebih bergerigi.</li>
    <li>Atasi dengan perekaman dua mode (broadband PSD + zoom FFT).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_tot ≈ N_avg / (2 Δf) pada overlap 50%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih Δf cukup halus untuk memisahkan puncak target, lalu tambah durasi agar ε_r ≤ 15%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada waktu ukur tetap 30 detik: dengan Δf = 1 Hz didapat ~59 blok (ε_r = 13%), sedangkan dengan Δf = 0,1 Hz hanya didapat ~5 blok (ε_r = 45%, sangat bergerigi!).</p>

  <h4>Batas Cakupan</h4>
  <p>Keseimbangan ini sangat vital dalam pengujian lapangan berjadwal padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12A dengan Bab 21A.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 8.5.</p>

  </details>

  <details>
  <summary><h3>C. Pemakaian Zoom-FFT untuk Memisahkan Pita Sempit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memfokuskan seluruh resolusi garis analyzer pada jendela frekuensi kecil (misal 80–120 Hz) tanpa menaikkan ukuran FFT utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zoom-FFT menggeser pita tinjau ke 0 Hz secara digital lalu melakukan decimating.</li>
    <li>Memisahkan sideband halus (0,1–0,5 Hz) di sekitar puncak 1×, 2×, atau 100 Hz.</li>
    <li>Jauh lebih hemat memori dibanding FFT baseband raksasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zoom factor rasio f_span penuh terhadap lebar jendela zoom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan rentang zoom sekitar 20–50 Hz di sekeliling puncak target untuk mendiagnosis sideband slip motor atau beating.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Zoom 90–110 Hz dengan 400 garis memberi resolusi Δf = 0,05 Hz (sangat tajam untuk memisahkan 99,0 Hz dari 100,0 Hz dengan 20 bin pemisah!).</p>

  <h4>Batas Cakupan</h4>
  <p>Waktu rekam tetap mengikuti T = 1/Δf (20 detik per blok pada Δf = 0,05 Hz).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam studi kasus pipa Bab 14B.</p>
  <p><strong>Sumber:</strong> Randall, R. B. (2011), Vibration-Based Condition Monitoring, Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Batas Resolusi untuk Puncak Resonansi (BW_3dB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak terjadi underestimation tinggi puncak PSD resonansi akibat bin frekuensi terlalu lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak resonansi tajam (redaman kecil ζ) mudah terpotong bila Δf terlalu besar.</li>
    <li>Gunakan syarat Δf ≤ BW_3dB / 4 = 0,5 ζ f_n.</li>
    <li>Bias error berkurang drastis di bawah 2%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BW_3dB = 2 ζ f_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung estimasi lebar puncak 3 dB sebelum mengatur N_lines.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Puncak resonansi 50 Hz dengan ζ = 0,01 memiliki BW_3dB = 1,0 Hz; atur Δf ≤ 0,25 Hz agar puncak tergambar utuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi Δf menjadi keharusan bila puncak terlihat melandai tidak tajam.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5F.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Subbab 8.5.</p>

  </details>

  <details>
  <summary><h3>E. Efek Pengaturan Window Hanning terhadap Lebar Puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat bahwa jendela Hanning melebarkan puncak sinus tunggal sebesar ~1,5–2 bin sehingga perlu jarak pisah ekstra.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada jendela Hanning, energi puncak tunggal tersebar di 3 bin utama.</li>
    <li>Karena itu dua puncak hanya terpisah bersih bila berjarak ≥ 3–4 bin.</li>
    <li>Flat-Top membutuhkan jarak pisah lebih lebar lagi (~5 bin).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Main-lobe width lebar cuping utama fungsi jendela.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hindari memakai Flat-Top saat memisahkan dua puncak sangat rapat (seperti beating).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua puncak berjarak 2 bin pada jendela Hanning masih terlihat menyatu sebagai satu bukit tumpul berujung rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu pilih Hanning untuk analisis spektrum campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 2E.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

  <details>
  <summary><h3>F. Pengaturan Pita Lebar Minimum untuk Deteksi Energi Acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas bawah dan atas frekuensi analisis (f_min dan f_max) sesuai jenis sumber acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran/turbulensi pipa dan pompa: 5–2.000 Hz.</li>
    <li>Kendaraan/jalan raya: 1–500 Hz.</li>
    <li>Kavitasi/impak awal: 500–10.000 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth seleksi sesuai fisika sumber.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan batas f_max tidak melebihi batas frekuensi andal pemasangan sensor (Buku 33 Bab 6).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasang f_max = 10 kHz saat memakai magnet datar biasa hanya menangkap resonansi magnet palsu di atas 1,5 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga keterpaduan dengan standar pemasangan ISO 5348:2021.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan silang ke Buku 33 Bab 6G.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021.</p>

  </details>

  <details>
  <summary><h3>G. Tabel Panduan Cepat Pengaturan Δf Berdasarkan Kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat resep siap pakai untuk memudahkan teknisi memilih pengaturan di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi umum &amp; ISO 20816: f_max = 1.000 Hz, 800–1.600 garis.</li>
    <li>Pemisahan 2× RPM vs 2 f_L: Zoom 80–120 Hz, Δf ≤ 0,25 Hz.</li>
    <li>PSD acak pipa: f_max = 2.000 Hz, Δf = 1–2 Hz, N_avg ≥ 30.</li>
    <li>Beating lambat (0,3 Hz): Zoom ±10 Hz, Δf ≤ 0,10 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Field quick-reference setup table.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Simpan keempat pengaturan sebagai preset di dalam alat ukur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Preset meminimalkan kesalahan manusia saat mengambil data di ruang mesin yang bising dan panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuaikan jumlah rata-rata bila waktu proses berubah cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pencatatan kondisi operasi pada bab penutup Bab 24.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 11.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Pencatatan Kondisi Operasi saat Mengambil Data Getaran Acak Lapangan</h2></summary>

<p><strong>Catatan:</strong> Getaran acak dan nonlinier sangat peka terhadap beban proses, kecepatan, suhu, dan sumber lingkungan sekitar. Bab penutup ini menetapkan daftar pencatatan wajib agar data lapangan dapat dibandingkan secara adil.</p>

  <details>
  <summary><h3>A. Parameter Proses Wajib (Beban, Aliran, Tekanan, dan Arus)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan indikator beban aktual agar kenaikan energi turbulen acak dapat dibedakan dari kerusakan mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pompa: tekanan hisap, tekanan buang, laju alir, bukaan katup.</li>
    <li>Kompresor/kipas: tekanan diferensial, posisi damper.</li>
    <li>Motor: arus beban (Ampere) dan frekuensi VFD (Hz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operating point titik kerja pada kurva karakteristik mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat nilai proses tepat bersamaan dengan dimulainya perekaman waktu panjang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pompa sentrifugal, laju alir 30% di bawah BEP menaikkan lantai derau acak 5–10 dB meski tidak ada kerusakan komponen baru. Latihan: sebutkan 3 parameter proses wajib pompa saat mengambil PSD.</p>

  <h4>Batas Cakupan</h4>
  <p>Lengkapi standar pencatatan Buku 33 Bab 10B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari alarm palsu saat membandingkan tren PSD.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>B. Pencatatan Kecepatan Putar Aktual &amp; Mesin Tetangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat RPM aktual mesin target serta status ON/OFF seluruh mesin besar di sekelilingnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur RPM memakai tachometer optik, terutama pada motor beban berubah atau VFD.</li>
    <li>Catat apakah unit kembar (pompa B, kompresor B) sedang menyala bersamaan.</li>
    <li>Kunci penting untuk melacak sumber beating dan puncak non-sinkron.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Background status catatan lingkungan sekitar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis keterangan Pompa B: ON (1.498 RPM) langsung di lembar metadata.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat muncul puncak baru 24,97 Hz pada rekaman Pompa A, catatan status mesin sebelah langsung mengungkap sumbernya tanpa tebak-tebakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menerapkan pelajaran studi kasus Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan Bab 7 (beating).</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Kondisi Suhu, Pelumasan, dan Lingkungan Fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat suhu rumah bantalan, suhu fluida, serta faktor eksternal seperti cuaca atau lalu lintas berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan viskositas oli dan kekakuan elastomer karet sangat peka terhadap suhu.</li>
    <li>Getaran luar (truk lewat, derek beroperasi) dapat mencemari lantai derau frekuensi rendah.</li>
    <li>Catat apabila ada anomali bunyi atau bau panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Environmental context metadata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis suhu ruang dan suhu rumah bantalan bersama waktu pencatatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengujian getaran pipa di luar ruangan, hembusan angin kencang dapat menambah energi acak frekuensi rendah pada struktur tipis.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah salah tafsir fluktuasi musiman sebagai kerusakan jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi kualitas data Bab 21B.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi Parameter Akuisisi &amp; Statistik Kunci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh pengaturan perangkat lunak tersimpan bersama data agar analisis dapat direproduksi persis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat f_s, f_max, N_lines, Δf, jenis window, N_avg, dan % overlap.</li>
    <li>Catat mode averaging (linear RMS vs peak hold) dan definisi kurtosis (baku vs excess).</li>
    <li>Catat nilai mean, RMS, CF, dan K pada ringkasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reproducible measurement record.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan hanya menyimpan screenshot grafik tanpa sumbu dan parameter setting.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan yang menyertakan f_max = 1.000 Hz, 1.600 garis, Hanning, 30 rata-rata linear, dan overlap 50% siap direplikasi dengan galat minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku sama baiknya untuk uji pabrik maupun pemantauan berkala.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali seluruh Bab 2, 4, 21, dan 23.</p>
  <p><strong>Sumber:</strong> Bendat, J. S., &amp; Piersol, A. G. (2010), Random Data (Ed. 4), Bab 10 &amp; 11.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis Penutup Buku 34 dan Peta Jalan Menuju Buku 35</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh kemampuan inti Buku 34 yang siap dibawa ke tahap diagnosis spektrum lanjutan di Buku 35.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaca mampu membedakan sinyal deterministik vs acak dan memilih satuan (RMS vs PSD).</li>
    <li>Pembaca mampu menghitung G_rms, Miles, kurtosis, beating, dan mengenali gejala nonlinier (hardening/softening/jump/kelonggaran).</li>
    <li>Menjaga batas cakupan dengan teori probabilitas Bidang 01 dan diagnosis rinci Buku 35.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta jalan pembelajaran Getaran Mekanik (Buku 33 → 34 → 35).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Terapkan selalu protokol triase 4 langkah (Bab 13F) pada setiap rekaman lapangan baru.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan bekal Buku 34, insinyur tidak lagi tertipu oleh gerigi derau acak, fenomena beating, maupun puncak listrik saat mengevaluasi kesehatan mesin industri.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan cakupan 24 bab Buku 34 secara utuh dan konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi mulus menuju spektrum diagnosis Buku 35.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 13-14 &amp; Bendat &amp; Piersol (2010).</p>

  </details>

</details>
