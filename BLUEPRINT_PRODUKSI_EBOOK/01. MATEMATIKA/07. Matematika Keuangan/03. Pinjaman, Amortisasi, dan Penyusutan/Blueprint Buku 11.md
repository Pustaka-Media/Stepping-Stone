<h1>Amortisasi Utang dan Perbandingan Metode Pelunasan</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas perbandingan sistematis metode pelunasan utang (angsuran tetap, pokok tetap, bunga saja lalu pokok, serta perbandingan ringkas dana pelunasan), amortisasi berbunga mengambang, audit tabel lintas metode, pelunasan dipercepat dan denda, valuasi nilai sekarang pada suku bunga pasar <em>j</em>, pengaruh inflasi, skema hibrida, serta kajian kasus restrukturisasi kredit. Anatomi dasar pinjaman berada di Buku 10, derivasi penuh dana pelunasan dan penyusutan di Buku 12, serta asuransi jiwa di Buku 13.</p>

<p><strong>Pustaka Rujukan Utama:</strong> Broverman, S. A. (2017), <em>Mathematics of Investment and Credit</em> (7th ed., Bab 3), ISBN 978-1-63588-221-6; Kellison, S. G. (2009), <em>The Theory of Interest</em> (3rd ed., Bab 6), ISBN 978-0-07-127627-6; Vaaler, L. J. F., Harper, S. K., &amp; Daniel, J. W. (2019), <em>Mathematical Interest Theory</em> (3rd ed., Bab 5), ISBN 978-1-4704-4393-1; Chan, W.-S., &amp; Tse, Y.-K. (2022), <em>Financial Mathematics for Actuaries</em> (3rd ed.), ISBN 978-981-124-327-1.</p>

<details>
<summary><h2>Bab 1: Landasan Amortisasi Utang dan Klasifikasi Metode</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menegaskan posisi buku ini dibanding Buku 10: bukan sekadar membuat satu skedul pinjaman, melainkan membandingkan mekanisme pelunasan pokok dan implikasi biayanya lintas metode. Rujukan utama: Broverman (2017), Bab 3 bagian 3.1; Kellison (2009), Bab 6 bagian 6.1.</p>

  <details>
  <summary><h3>A. Prinsip ekuivalensi nilai sekarang untuk seluruh skema pelunasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa setiap skema pelunasan sah wajib memenuhi persamaan keseimbangan PV(arus kas) = L pada suku bunga kontrak i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi umum pembayaran R_t untuk t = 1, 2, ..., n.</li>
    <li>Pengujian keabsahan skema sebelum membandingkan beban bunga nominal.</li>
    <li>Peran faktor diskonto v^t = (1 + i)^(-t) dalam menyetarakan waktu arus kas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema pelunasan disebut seimbang secara aktuaria pada tingkat i jika L = jumlah dari t=1 sampai n atas R_t v^t (Kellison, 2009).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung v = 1/(1+i), lalu verifikasi jumlah R_t * v^t sama dengan L hingga toleransi pembulatan sen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp100.000.000,00 dengan i = 8%/thn dan n = 5 thn: pada angsuran tetap R = Rp25.045.645,46, jumlah PV = Rp100.000.000,00; pada pokok tetap, jumlah PV = Rp100.000.000,00; pada bunga saja lalu pokok, jumlah PV = Rp100.000.000,00. Latihan: cek PV bila R_5 ditambah Rp1.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsep keseimbangan umum; penurunan a_n|i murni ada di Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pengujian semua metode di Bab 2 sampai Bab 18. Sumber: Kellison (2009), Bab 6 bagian 6.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu metode lebih murah hanya dari total bunga nominal tanpa memeriksa apakah PV pada i sama dengan L.</p>

  </details>

  <details>
  <summary><h3>B. Peta empat keluarga besar metode pelunasan utang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan empat arketipe pelunasan: angsuran tetap, pokok tetap, bunga saja lalu pokok (bullet), dan perbandingan singkat dana pelunasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil kecepatan penurunan saldo pokok B_t pada tiap metode.</li>
    <li>Perbandingan volatilitas beban arus kas berkala bagi debitur.</li>
    <li>Posisi metode dana pelunasan (sinking fund) sebagai tolok ukur terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode pelunasan dibedakan oleh aturan alokasi pokok P_t pada setiap periode pembayaran (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi aturan P_t: implisit dari R konstan (anuitas), P_t = L/n konstan (pokok tetap), P_t = 0 untuk t < n (bullet), atau setoran terpisah (sinking fund).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Rp100.000.000,00, 8%/thn, 5 thn: akhir tahun 1 saldo pokok menjadi Rp82.954.354,54 (angsuran tetap), Rp80.000.000,00 (pokok tetap), atau tetap Rp100.000.000,00 (bullet). Latihan: urutkan ketiga metode dari yang paling cepat menurunkan saldo.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode sinking fund dibahas hanya untuk perbandingan; derivasi penuh jadwal dan suku bunga ganda j berada di Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Peta navigasi Bab 2, 3, 4, dan 5. Sumber: Broverman (2017), Bab 3 bagian 3.1-3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan saldo akun dana pelunasan dengan pengurangan langsung pokok pinjaman di pembukuan kreditur.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan rekursif saldo, bunga, dan pokok lintas metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan relasi universal I_t = i B_{t-1}, P_t = R_t - I_t, dan B_t = B_{t-1} - P_t yang berlaku untuk sembarang arus kas R_t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga periode t selalu dihitung dari saldo akhir periode sebelumnya B_{t-1}.</li>
    <li>Kondisi batas wajib: B_0 = L dan B_n = 0.</li>
    <li>Kondisi amortisasi negatif saat R_t < I_t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saldo utang B_t adalah sisa kewajiban pokok tepat setelah pembayaran ke-t diselesaikan (Vaaler, Harper, & Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_t = B_{t-1}(1+i) - R_t; jika R_t = I_t maka B_t = B_{t-1}; jika R_t < I_t maka P_t < 0 (pokok membesar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 1 dengan B_0 = Rp100.000.000,00 dan i = 8%: I_1 = Rp8.000.000,00. Jika R_1 = Rp25.045.645,46, maka P_1 = Rp17.045.645,46 dan B_1 = Rp82.954.354,54. Jika R_1 hanya Rp5.000.000,00, maka B_1 naik menjadi Rp103.000.000,00. Latihan: hitung B_1 untuk R_1 = Rp20.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada relasi rekursif umum; pembuatan tabel 5 tahun dasar sudah dipelajari di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada amortisasi bunga berubah (Bab 6) dan restrukturisasi (Bab 18). Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung I_t dari pokok awal L untuk seluruh periode pada pinjaman efektif.</p>

  </details>

  <details>
  <summary><h3>D. Indikator kinerja perbandingan metode pelunasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan empat metrik perbandingan objektif: total bunga nominal, arus kas puncak, durasi rata-rata pokok, dan PV pada suku bunga pasar j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total bunga nominal = sum(R_t) - L sebagai biaya akuntansi.</li>
    <li>Beban arus kas maksimum max(R_t) sebagai uji likuiditas.</li>
    <li>Rata-rata tertimbang waktu pelunasan pokok (average life).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Average life pinjaman adalah sum(t * P_t) / L yang mengukur seberapa lama rata-rata pokok mengendap di tangan debitur (Chan & Tse, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Total Bunga, max(R_t), Average Life = sum(t*P_t)/L, dan PV_j = sum(R_t/(1+j)^t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn: Total bunga angsuran tetap Rp25.228.227,28, pokok tetap Rp24.000.000,00, bullet Rp40.000.000,00. Rasio bunga/pokok masing-masing 25,23%, 24,00%, dan 40,00%. Latihan: hitung average life pokok tetap (hasil eksak 3,00 tahun).</p>

  <h4>Batas Cakupan</h4>
  <p>Durasi portofolio obligasi lengkap (Macaulay/modified duration) berada di Rumpun 04 dan 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja Bab 5, 10, dan 13. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya total bunga nominal tanpa mengukur beban likuiditas tahun pertama.</p>

  </details>

  <details>
  <summary><h3>E. Demarkasi ruang lingkup terhadap Buku 10, 12, dan 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan secara eksplisit topik yang masuk dan keluar dari Buku 11 untuk menjaga kohesi seri Matematika Keuangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 10 menangani anatomi kontrak, uang muka, provisi, grace period dasar, dan tabel 5 tahun standar.</li>
    <li>Buku 11 fokus pada perbandingan lintas metode, bunga berubah, penalti, PV pasar j, inflasi, dan restrukturisasi.</li>
    <li>Buku 12 fokus penuh pada dana pelunasan dan penyusutan; Buku 13 pada asuransi jiwa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Demarkasi kurikulum mencegah duplikasi penurunan rumus di antara buku-buku yang saling merujuk dalam satu rumpun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap rujukan ke tabel anuitas dasar memakai simbol a_n|i dari Buku 06 tanpa menurunkan ulang deret geometrinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat membandingkan sinking fund dengan amortisasi pada Bab 5C, hanya rasio total kas tahunan yang dikutip; pembuatan jadwal saldo dana akumulasi dikembalikan ke Buku 12. Latihan: klasifikasikan 5 topik pinjaman ke Buku 10, 11, 12, atau 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Menetapkan batas ketat buku ini dari seluruh buku tetangga di Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan silang ke Buku 06, 10, 12, dan 13. Sumber: Kellison (2009), Bab 6 bagian 6.1-6.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin ulang penurunan lengkap anuitas atau jadwal penyusutan garis lurus di dalam bab amortisasi utang.</p>

  </details>

  <details>
  <summary><h3>F. Notasi baku dan konvensi pembulatan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan simbol L, R_t, I_t, P_t, B_t, i, j, f, dan aturan ketelitian minimal 6 desimal untuk faktor antara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>i untuk suku bunga kontrak per periode; j untuk suku bunga pasar/diskonto pembanding.</li>
    <li>f untuk laju inflasi per periode; r untuk suku bunga riil Fisher.</li>
    <li>Pembulatan rupiah dilakukan hanya pada angka tampilan akhir, tidak pada faktor antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi notasi standar mencegah kebingungan antara suku bunga pinjaman i dan biaya peluang investor j (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan minimal 6 angka desimal untuk v^t dan a_n|i sebelum mengalikan dengan pokok ratusan juta rupiah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika a_5|0,08 dibulatkan ke 4,212 (3 desimal) alih-alih 3,992710, kesalahan R pada L = Rp100.000.000,00 mencapai ratusan ribu rupiah. Latihan: hitung selisih R untuk pembulatan 4 vs 6 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh perhitungan kuantitatif di Bab 2 sampai Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan standar ketelitian dari Buku 06 Bab 13C. Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan faktor a_n|i menjadi 2 angka desimal sebelum menghitung angsuran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Dinamika Internal Metode Angsuran Tetap</h2></summary>

<p><strong>Catatan:</strong> Membongkar sifat matematis progresi bunga-pokok di dalam metode angsuran tetap (level payment), melampaui perhitungan R dasar di Buku 10. Rujukan utama: Kellison (2009), Bab 6 bagian 6.2; Broverman (2017), Bab 3 bagian 3.1.5.</p>

  <details>
  <summary><h3>A. Pola geometri bagian pokok P_t = P_1 (1 + i)^{t-1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menerapkan hukum pertumbuhan eksponensial bagian pokok antarperiode pada angsuran tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P_t = R v^{n-t+1} sehingga rasio P_{t+1}/P_t selalu sama dengan 1 + i.</li>
    <li>Jumlah deret geometri P_1 s_n|i tepat sama dengan pokok awal L.</li>
    <li>Konsekuensi lambatnya penurunan pokok di awal tenor jangka panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam amortisasi angsuran tetap, komponen pokok membentuk barisan geometri dengan rasio konstan (1 + i) (Kellison, 2009).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_t = R v^{n-t+1} = P_1 (1+i)^{t-1}; I_t = R(1 - v^{n-t+1}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, i=8%, n=5: P_1 = Rp17.045.645,46. Cek rasio P_2/P_1 = Rp18.409.297,09/Rp17.045.645,46 = 1,080000; P_5 = P_1 (1,08)^4 = Rp23.190.412,46. Latihan: hitung P_3 langsung dari P_1 tanpa menyusun tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk R konstan dan i konstan tanpa pembayaran tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar analisis titik balik dominasi pokok (Subbab 2B). Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bagian pokok naik dalam nominal rupiah yang sama (deret aritmetika).</p>

  </details>

  <details>
  <summary><h3>B. Titik balik saat bagian pokok melampaui bagian bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan periode k tempat P_k > I_k sebagai indikator akselerasi ekuitas debitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi P_t > I_t setara dengan v^{n-t+1} > 1/2.</li>
    <li>Solusi tertutup memakai logaritma terhadap rasio (1 + i).</li>
    <li>Pengaruh tenor panjang (20-30 tahun) terhadap tertundanya titik balik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik silang pokok-bunga (crossover period) adalah periode t terkecil saat porsi pokok melebihi setengah angsuran R (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan (1+i)^{n-t+1} < 2 sehingga t > n + 1 - ln(2)/ln(1+i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n=5, i=8%: ln(2)/ln(1,08) = 9,0065, sehingga t > -3,0065; artinya sejak t=1 pokok (Rp17.045.645,46) sudah melampaui bunga (Rp8.000.000,00). Untuk KPR n=240 bln, i=0,75%/bln: ln(2)/ln(1,0075)=92,76, titik balik baru tercapai di bulan t=149. Latihan: cari titik balik untuk n=120 bln, i=1%/bln.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya pada skema anuitas murni tanpa grace period.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan bagi keputusan refinancing di Bab 8 dan 14. Sumber: Broverman (2017), Bab 3 bagian 3.1.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak titik balik selalu jatuh tepat di tengah tenor (n/2).</p>

  </details>

  <details>
  <summary><h3>C. Kurva sisa saldo cekung ke bawah (concave balance curve)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bentuk geometris B_t terhadap t dan menjelaskan mengapa ekuitas tumbuh lambat di paruh pertama pinjaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan beda pertama delta B_t = -P_t makin besar secara magnitudo.</li>
    <li>Beda kedua delta^2 B_t = -i P_t < 0 membuktikan kecekungan ke bawah.</li>
    <li>Perbandingan proporsi saldo tersisa di t = n/2 untuk berbagai nilai i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva saldo amortisasi anuitas bersifat monoton turun dan cekung ke bawah terhadap waktu t (Vaaler, Harper, & Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_t / L = (1 - v^{n-t}) / (1 - v^n); bandingkan nilai pada t = n/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman 20 tahun: bila i=5%, saldo di tahun ke-10 masih 62,0%; bila i=10%, saldo di tahun ke-10 masih 72,2%; bila i=15%, saldo di tahun ke-10 masih 80,2%. Latihan: hitung rasio B_2/L pada contoh 5 tahun 8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis bentuk kurva diskret; tidak membahas model diferensial kontinu penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung dengan kurva linear pokok tetap di Bab 3A. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan melunasi setengah tenor berarti telah melunasi setengah pokok utang.</p>

  </details>

  <details>
  <summary><h3>D. Rasio total bunga terhadap pokok untuk berbagai tenor dan bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur elastisitas rasio Int/L = (n*i)/(1 - v^n) - 1 terhadap kenaikan tenor n maupun suku bunga i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan tenor menurunkan R per bulan tetapi mendongkrak total bunga.</li>
    <li>Rumus cepat batas rasio saat n*i cukup besar.</li>
    <li>Membaca trade-off antara keterjangkauan bulanan dan biaya total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio biaya bunga adalah perbandingan total bunga sepanjang tenor terhadap pokok awal L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Int / L = n / a_n|i - 1 = (n*i) / (1 - (1+i)^(-n)) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada i = 8%/thn: untuk n=5 rasio bunga/pokok = 25,23%; untuk n=10 = 49,03%; untuk n=20 = 103,70% (bunga melebihi pokok!). Latihan: hitung rasio bunga/pokok untuk n=15, i=10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengukur nominal tanpa penyesuaian inflasi (dibahas di Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan lintas metode di Bab 5. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penurunan cicilan bulanan akibat perpanjangan tenor otomatis menghemat biaya total.</p>

  </details>

  <details>
  <summary><h3>E. Sensitivitas saldo B_t terhadap perubahan kecil suku bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa jauh selisih saldo B_t saat membandingkan dua kontrak angsuran tetap berbeda suku bunga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan B_t pada i = 7%, 8%, dan 9% untuk L dan n sama.</li>
    <li>Dampak terhadap nilai ekuitas bersih saat debitur menjual aset.</li>
    <li>Interpretasi bagi keputusan memilih tenor pendek vs tenor panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas saldo mengukur perubahan nilai B_t per kenaikan 100 basis poin (1%) suku bunga kontrak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung B_t(i) = R(i) * a_{n-t}|i untuk masing-masing nilai i lalu ambil selisihnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk L=Rp100.000.000,00, n=5 thn pada t=2: pada i=7% B_2=Rp64.004.626,25; pada i=8% B_2=Rp64.545.057,45; pada i=9% B_2=Rp65.077.676,50. Latihan: hitung selisih saldo t=2 antara i=7% dan i=9%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk perbandingan dua kontrak tetap berbeda; bunga berubah dalam 1 kontrak ada di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 6 dan Bab 8 (pelunasan awal). Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan perbedaan saldo akibat suku bunga selalu sebanding dengan perubahan R.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Metode Pokok Tetap (Equal Principal Amortization)</h2></summary>

<p><strong>Catatan:</strong> Menguraikan metode pelunasan dengan cicilan pokok konstan P_t = L/n dan angsuran total yang menurun secara aritmetika. Rujukan utama: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Struktur linear saldo dan penurunan aritmetika angsuran R_t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup saldo B_t, bunga I_t, dan angsuran R_t pada metode pokok tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tetap P = L/n setiap periode tanpa memandang suku bunga.</li>
    <li>Saldo B_t = L(1 - t/n) turun secara garis lurus.</li>
    <li>Beda tetap antar-angsuran: R_{t+1} - R_t = -i(L/n).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Amortisasi pokok tetap membebankan pengurangan pokok konstan P = L/n disertai bunga atas saldo awal periode (Chan & Tse, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_{t-1} = L(n-t+1)/n; I_t = i L(n-t+1)/n; R_t = (L/n)[1 + i(n-t+1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, i=8%, n=5: P=Rp20.000.000,00. R_1=Rp28.000.000,00, R_2=Rp26.400.000,00, R_3=Rp24.800.000,00, R_4=Rp23.200.000,00, R_5=Rp21.600.000,00. Beda tetap antar-tahun tepat -Rp1.600.000,00. Latihan: hitung R_12 untuk L=Rp120.000.000, i=1%/bln, n=36 bln.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi masa tenggang pokok di awal.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan angsuran tetap di Bab 5. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan angsuran mengikuti deret geometri.</p>

  </details>

  <details>
  <summary><h3>B. Rumus tertutup total bunga metode pokok tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total bunga secara instan tanpa menyusun tabel menggunakan deret aritmetika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan I_1 + I_2 + ... + I_n membentuk deret bilangan asli.</li>
    <li>Faktor (n + 1)/2 sebagai masa rata-rata pengendapan pokok.</li>
    <li>Penghematan eksak dibanding bunga saja lalu pokok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total bunga pokok tetap adalah Int_PT = i L (n + 1) / 2 (Vaaler, Harper, & Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Int_PT = i * L * (n + 1) / 2; Total Bayar = L + Int_PT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, i=8%, n=5: Int_PT = 0,08 * 100.000.000 * 6 / 2 = Rp24.000.000,00. Bandingkan dengan total bunga bullet Rp40.000.000,00. Latihan: hitung Int_PT untuk L=Rp120.000.000, i=1%/bln, n=36 bln (hasil: Rp22.200.000,00).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk suku bunga konstan i sepanjang tenor.</p>

  <h4>Keterkaitan</h4>
  <p>Input utama rumus selisih bunga di Bab 5A. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor n/2 alih-alih (n+1)/2 karena salah menghitung batas awal saldo B_0 = L.</p>

  </details>

  <details>
  <summary><h3>C. Tabel lengkap metode pokok tetap dan pemeriksaan kolom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun jadwal 5 periode penuh dan memeriksa ketiga identitas jumlah kolom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: t, B_{t-1}, I_t, P_t, R_t, B_t.</li>
    <li>Verifikasi jumlah P_t = L, jumlah I_t = Int_PT, jumlah R_t = L + Int_PT.</li>
    <li>Pemeriksaan baris akhir B_n = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal pokok tetap selalu mencapai saldo nol secara eksak jika L habis dibagi n (atau selisih sen disesuaikan pada t = n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi P_t = L/n di setiap baris; hitung I_t = i*B_{t-1}; jumlahkan R_t = P_t + I_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris t=1: B_0=Rp100.000.000,00, I_1=Rp8.000.000,00, P_1=Rp20.000.000,00, R_1=Rp28.000.000,00, B_1=Rp80.000.000,00. Baris t=5: B_4=Rp20.000.000,00, I_5=Rp1.600.000,00, P_5=Rp20.000.000,00, R_5=Rp21.600.000,00, B_5=Rp0,00. Jumlah R_t = Rp124.000.000,00. Latihan: verifikasi baris t=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Skedul dasar angsuran tetap sudah dituntaskan di Buku 10 Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk audit perbandingan pada Bab 7. Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan P = L/n ke bawah lalu lupa menambahkan sisa pembulatan pada baris terakhir.</p>

  </details>

  <details>
  <summary><h3>D. Uji tekanan likuiditas awal (R_1) dibanding angsuran tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur tambahan beban kas pada periode pertama yang menjadi kendala utama pemilihan metode pokok tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih R_1 pokok tetap minus R anuitas.</li>
    <li>Periode silang t* saat R_t pokok tetap mulai lebih rendah dari R anuitas.</li>
    <li>Kesesuaian untuk bisnis dengan pendapatan tinggi di awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban puncak metode pokok tetap selalu terjadi pada periode pertama: R_1 = L(1/n + i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio lonjakan awal = R_1(PT) / R(AT) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn: R_1 pokok tetap = Rp28.000.000,00 vs R tetap = Rp25.045.645,46, selisih awal +Rp2.954.354,54 (+11,80%). Pada t=3, R_3 pokok tetap (Rp24.800.000,00) sudah lebih kecil dari R tetap. Latihan: cek periode silang untuk tenor 36 bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kelayakan kredit komersial penuh (DSCR perbankan) tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria keputusan di Bab 14. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Merekomendasikan pokok tetap semata-mata karena total bunga lebih rendah tanpa menguji kemampuan bayar R_1.</p>

  </details>

  <details>
  <summary><h3>E. Varian pokok tetap dengan periode pembayaran bulanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode pokok tetap pada pinjaman bulanan berjangka menengah dengan suku bunga nominal j_12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi i_m = j_12 / 12 sesuai konvensi kredit bulanan.</li>
    <li>Menghitung P_m = L/36, R_1, R_18, dan R_36.</li>
    <li>Perbandingan total bunga bulanan dengan angsuran tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kredit modal kerja bulanan dengan bunga nominal j_12, bunga per bulan adalah i_m = j_12 / 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_m = L/n_m; Int_PT = i_m * L * (n_m + 1) / 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Rp120.000.000,00, j_12=12% (i_m=1%/bln), n_m=36 bln: P_m = Rp3.333.333,33, R_1 = Rp4.533.333,33, R_36 = Rp3.366.666,67, total bunga = Rp22.200.000,00. Bandingkan dengan anuitas: Rp23.485.818,39. Latihan: hitung penghematan bunga nominal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya administrasi bulanan atau denda keterlambatan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung soal cerita Bab 14 dan 15. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan suku bunga tahunan 12% langsung ke dalam rumus bulanan tanpa membagi 12.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Metode Bunga Saja Lalu Pokok (Interest-Only dan Bullet)</h2></summary>

<p><strong>Catatan:</strong> Membahas skema pelunasan dengan pembayaran pokok ditunda seluruhnya ke akhir tenor serta risiko pembiayaan kembali (refinancing risk) yang menyertainya. Rujukan utama: Broverman (2017), Bab 3 bagian 3.3; Kellison (2009), Bab 6 bagian 6.3.</p>

  <details>
  <summary><h3>A. Arus kas datar bunga dan lonjakan pokok akhir (balloon/bullet)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan arus kas R_t = i L untuk t < n dan R_n = (1 + i) L serta memverifikasi ekuivalensi nilai sekarangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo pokok tetap B_t = L sepanjang periode 0 sampai n - 1.</li>
    <li>Total bunga nominal = n * i * L merupakan nilai maksimum di antara tiga metode dasar.</li>
    <li>Persamaan pembuktian PV = i L a_n|i + L v^n = L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pinjaman bunga saja (interest-only bullet loan) mewajibkan pembayaran bunga berkala dan pengembalian seluruh pokok sekaligus saat jatuh tempo (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_t = i L (t=1..n-1); R_n = (1+i)L; Int_IO = n * i * L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, i=8%, n=5: bayar bunga Rp8.000.000,00 setiap tahun 1-4, lalu Rp108.000.000,00 di tahun 5. Total bunga = Rp40.000.000,00, total bayar = Rp140.000.000,00. Latihan: verifikasi bahwa 8.000.000 * a_5|0,08 + 100.000.000 * v^5 = Rp100.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kupon obligasi korporasi atau harga pasar sekunder (Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan maksimum total bunga di Bab 5. Sumber: Broverman (2017), Bab 3 bagian 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cicilan bunga rendah berarti biaya pinjaman lebih murah dibanding amortisasi.</p>

  </details>

  <details>
  <summary><h3>B. Risiko jatuh tempo dan pembiayaan kembali (rollover risk)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan eksposur likuiditas dan risiko kenaikan suku bunga saat debitur harus melunasi atau memperpanjang pokok L di t = n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan kas R_n sering melebihi arus kas operasi satu tahun.</li>
    <li>Skenario refinancing pada suku bunga baru i' > i.</li>
    <li>Peran dana cadangan internal sebagai mitigasi risiko.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko rollover adalah ketidakpastian ketersediaan dana atau tingginya suku bunga pasar saat pokok bullet jatuh tempo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung beban bunga baru tahunan i' * L bila seluruh pokok diperpanjang tanpa dibayar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika di tahun ke-5 debitur gagal melunasi Rp100.000.000,00 dan harus memperpanjang dengan i'=11% (naik dari 8%), beban bunga tahunan melonjak dari Rp8.000.000,00 menjadi Rp11.000.000,00 (+37,5%). Latihan: hitung rasio beban bunga baru terhadap pendapatan tetap Rp20.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kuantitatif risiko kredit default (PD/LGD) tidak termasuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan perlunya sinking fund (dibahas ringkas di Bab 5C, lengkap di Buku 12). Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bank pasti menyetujui perpanjangan pokok di suku bunga awal.</p>

  </details>

  <details>
  <summary><h3>C. Kapan metode bunga saja masuk akal secara finansial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi skenario bisnis nyata tempat bullet loan rasional, seperti proyek jembatan (bridge loan) atau aset berganti tunai di t = n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek konstruksi/properti yang dijual sekaligus pada akhir periode.</li>
    <li>Perusahaan yang mengharapkan arus kas masuk tunggal besar di t = n.</li>
    <li>Penggunaan selisih kas awal (R_AT - I_IO) untuk investasi berimbal hasil j > i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interest-only optimal ketika proyek menghasilkan nilai terminal besar di t = n dan arus kas awal masih terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai akhir selisih kas yang diinvestasikan pada tingkat j: FV_selisih = (R_AT - i L) s_n|j terhadap L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih kas tahunan antara angsuran tetap dan bunga saja adalah Rp17.045.645,46. Jika selisih ini diinvestasikan pada j = 8%, di tahun ke-5 nilainya tepat Rp100.000.000,00 (cukup untuk menutup L!). Jika j = 10%, terkumpul Rp104.065.370,08. Latihan: hitung hasil bila j = 6%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pajak atas bunga investasi selisih kas tidak dimodelkan.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan PV pada tingkat pasar j di Bab 10. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan selisih kas untuk konsumsi alih-alih diinvestasikan, lalu terkejut saat jatuh tempo.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan profil saldo B_t dan rasio coverage</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan jalur saldo dan rasio debt-service coverage (DSCR) sementara antara interest-only dan amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada t=1..n-1, beban kas interest-only jauh lebih ringan.</li>
    <li>Pada t=n, rasio kebutuhan kas melompat drastis.</li>
    <li>Menghitung saldo rata-rata tertimbang sepanjang tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saldo rata-rata tertimbang = (1/n) sum(B_{t-1}); untuk interest-only nilainya konstan sebesar L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio DSCR_t = Arus Kas Operasi / R_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan arus kas operasi stabil Rp30.000.000,00/thn pada pinjaman Rp100.000.000,00, 8%, 5 thn: DSCR interest-only tahun 1-4 adalah 3,75x, tetapi tahun 5 jatuh ke 0,28x. Pada angsuran tetap DSCR stabil di 1,20x. Latihan: hitung DSCR pokok tetap tahun 1.</p>

  <h4>Batas Cakupan</h4>
  <p>DSCR dipakai sebagai ilustrasi kuantitatif sederhana, bukan analisis laporan keuangan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung evaluasi kelayakan di Bab 14. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keamanan kredit hanya dari DSCR tahun pertama tanpa memeriksa tahun jatuh tempo.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh suku bunga terhadap kelipatan bunga total bullet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pertumbuhan linear total bunga bullet Int_IO = n * i * L sebagai batas atas perbandingan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial terhadap i dan n bersifat konstan.</li>
    <li>Bandingkan dengan pertumbuhan konveks pada angsuran tetap.</li>
    <li>Gunakan sebagai patokan cepat (sanity check) saat memeriksa tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap i > 0 dan n >= 2, berlaku ketaksamaan ketat Int_PT < Int_AT < Int_IO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas: Int_PT = iL(n+1)/2 < Int_AT < iLn = Int_IO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, i=8%, n=5: Rp24.000.000,00 < Rp25.228.227,28 < Rp40.000.000,00. Selisih Int_IO terhadap Int_PT tepat sebesar Rp16.000.000,00 = iL(n-1)/2. Latihan: buktikan aljabar selisih Int_IO - Int_PT.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk suku bunga positif konstan i > 0 dan n >= 2.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian formal disajikan di Bab 5B. Sumber: Broverman (2017), Bab 3 bagian 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menduga angsuran tetap memiliki total bunga lebih kecil daripada pokok tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan Total Bunga dan Pengaruh Suku Bunga Dana</h2></summary>

<p><strong>Catatan:</strong> Membandingkan secara langsung ketiga metode amortisasi ditambah ringkasan pembanding metode sinking fund pada suku bunga j berbeda. Rujukan utama: Kellison (2009), Bab 6 bagian 6.3-6.4; Broverman (2017), Bab 3 bagian 3.3.</p>

  <details>
  <summary><h3>A. Matriks perbandingan tiga metode pada pinjaman yang sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan tabel berdampingan untuk angsuran tetap, pokok tetap, dan bunga saja lalu pokok pada L, i, dan n identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan R_1, R_n, total bayar, total bunga, dan average life.</li>
    <li>Selisih bunga nominal antar-pasangan metode.</li>
    <li>Persentase penghematan relatif terhadap metode bullet.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan adil (apples-to-apples) mewajibkan nilai pokok L, suku bunga i, tenor n, dan frekuensi pembayaran yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun metrik: R_1, R_n, Total Bayar, Total Bunga, Average Life, dan Rasio Bunga/Pokok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn: Pokok tetap (R_1=Rp28.000.000,00, Int=Rp24.000.000,00, AL=3,00 thn); Angsuran tetap (R=Rp25.045.645,46, Int=Rp25.228.227,28, AL=3,19 thn); Bullet (R_1=Rp8.000.000,00, R_5=Rp108.000.000,00, Int=Rp40.000.000,00, AL=5,00 thn). Latihan: hitung selisih bunga angsuran tetap vs pokok tetap (Rp1.228.227,28).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya provisi/administrasi (lihat Buku 10 Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Tabel rujukan utama untuk Bab 13 dan 14. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua skema dengan tenor berbeda seolah-olah berasal dari metode yang berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa pokok tetap selalu paling hemat bunga nominal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan bukti intuitif dan aljabar mengapa Int_PT < Int_AT < Int_IO untuk semua i > 0 dan n >= 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total bunga adalah i kali jumlah saldo awal periode sum(B_{t-1}).</li>
    <li>Pada setiap t >= 1, B_t(PT) < B_t(AT) < B_t(IO).</li>
    <li>Implikasi bahwa mempercepat pengurangan pokok selalu menekan total bunga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena I_t = i B_{t-1}, maka Int = i * sum_{t=0}^{n-1} B_t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan B_t(PT) < B_t(AT) untuk t = 1..n-1, lalu kalikan kedua ruas dengan i dan jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn, jumlah saldo awal periode: PT = Rp300.000.000,00; AT = Rp315.352.841,04; IO = Rp500.000.000,00. Mengalikan dengan 8% langsung menghasilkan total bunga masing-masing! Latihan: verifikasi angka tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyimpulkan bahwa pokok tetap selalu optimal secara nilai sekarang (lihat Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi miskonsepsi umum di Bab 11B. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan hemat bunga nominal dengan hemat nilai ekonomi saat biaya peluang uang tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Posisi pembanding ringkas metode dana pelunasan (sinking fund)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan total arus kas tahunan amortisasi vs sinking fund saat suku bunga tabungan j berbeda dari suku bunga utang i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus arus kas tahunan total SF: C_SF = i L + L / s_n|j.</li>
    <li>Kondisi ekuivalensi: bila j = i, maka C_SF tepat sama dengan R_AT.</li>
    <li>Dampak spread j < i (SF lebih mahal) vs j > i (SF lebih murah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode dana pelunasan memisahkan pembayaran bunga i L ke kreditur dan setoran pokok L/s_n|j ke rekening investasi berbunga j (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C_SF = i*L + L/s_n|j; bandingkan langsung dengan R_AT = L/a_n|i = i*L + L/s_n|i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn: R_AT = Rp25.045.645,46. Jika j=8%, C_SF = Rp25.045.645,46 (identik). Jika j=6%, C_SF = Rp25.739.640,04 (lebih mahal Rp693.994,59/thn). Jika j=10%, C_SF = Rp24.379.748,08. Latihan: hitung selisih 5 tahun bila j=5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya perbandingan tingkat atas; jadwal saldo sinking fund dan kasus khusus berada di Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung resmi antara Buku 11 dan Buku 12. Sumber: Broverman (2017), Bab 3 bagian 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan rekening tabungan bank selalu memberi j >= i sehingga sinking fund lebih menguntungkan.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas selisih bunga terhadap panjang tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati bagaimana jarak antara Int_AT dan Int_PT melebar pesat pada tenor 10, 20, dan 30 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan persentase selisih (Int_AT - Int_PT)/Int_PT lintas tenor.</li>
    <li>Pola pada kredit modal kerja pendek (1-3 tahun) dibanding KPR panjang.</li>
    <li>Kapan penghematan pokok tetap mulai sangat signifikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih bunga nominal antara angsuran tetap dan pokok tetap bersifat membesar seiring bertambahnya n maupun i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d(n) = (n/a_n|i - 1) - i(n+1)/2 untuk berbagai nilai n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada i=8%/thn: n=3 selisih 0,41% dari pokok; n=5 selisih 1,23%; n=10 selisih 5,03%; n=20 selisih 19,70%. Latihan: hitung selisih rupiah pada L=Rp500.000.000, n=10, i=8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan nilai waktu uang dari selisih kas awal (lihat Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Panduan cepat di Bab 15. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai selisih metode pada tenor 30 tahun memakai persentase dari simulasi tenor 3 tahun.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan lintas frekuensi (tahunan vs bulanan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji dampak peningkatan frekuensi pembayaran dari tahunan menjadi bulanan terhadap total bunga ketiga metode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin sering pembayaran dilakukan, semakin cepat saldo pokok turun.</li>
    <li>Konversi tepat untuk perbandingan adil antar-frekuensi.</li>
    <li>Dampak penurunan total bunga pada L=Rp120.000.000, 3 tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan frekuensi angsuran memperkecil rata-rata saldo tertimbang per tahun sehingga menekan total bunga nominal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dan bandingkan Int_PT, Int_AT, Int_IO pada n=3 tahunan (i=12%) vs n=36 bulanan (i_m=1%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Rp120.000.000,00, j_12=12% (i_m=1%), 36 bulan: Int_PT=Rp22.200.000,00, Int_AT=Rp23.485.818,39, Int_IO=Rp43.200.000,00. Bandingkan 3 tahunan dengan i=12%: Int_PT=Rp28.800.000,00, Int_AT=Rp29.885.633,00. Latihan: hitung selisih total bunga akibat pembayaran bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anuitas p-thly umum dari Buku 06 Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan konsep frekuensi dari Buku 06. Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan bunga nominal 12% per tahun dengan bunga efektif tahunan (1,01)^12 - 1 = 12,68% tanpa disamakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Amortisasi dengan Suku Bunga Berubah (Floating Rate)</h2></summary>

<p><strong>Catatan:</strong> Membahas mekanisme penghitungan ulang (reset/re-amortization) angsuran saat suku bunga pinjaman berubah selama masa tenor. Rujukan utama: Broverman (2017), Bab 3 bagian 3.2; Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <details>
  <summary><h3>A. Mekanisme reset angsuran (re-amortization) saat bunga berganti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang angsuran baru R_baru berdasarkan sisa saldo B_k dan sisa tenor n - k pada suku bunga baru i_baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan saldo tepat sebelum perubahan bunga B_k sebagai pokok baru.</li>
    <li>Terapkan tenor tersisa n - k sehingga utang tetap lunas di t = n.</li>
    <li>Prosedur berulang bila bunga berubah lebih dari satu kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Re-amortisasi adalah penyesuaian besar cicilan periodik setelah perubahan suku bunga agar sisa pokok terlunasi tepat pada jatuh tempo semula (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_k = R_lama * a_{n-k}|i_lama; lalu R_baru = B_k / a_{n-k}|i_baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp100.000.000,00, n=5 thn, bunga i=8% di thn 1-2, naik ke 10% di thn 3-4, lalu 9% di thn 5. R_12 = Rp25.045.645,46, B_2 = Rp64.545.057,45. Reset t=3..5 di 10%: R_34 = Rp25.954.523,10, B_4 = Rp23.595.021,00. Reset t=5 di 9%: R_5 = Rp25.718.572,89. Latihan: hitung total bunga skenario ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan pergerakan stokastik suku bunga acuan (Vasicek/CIR).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung rumus saldo Buku 10 Bab 4. Sumber: Broverman (2017), Bab 3 bagian 3.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung angsuran baru dari pokok awal L atau memakai tenor penuh n alih-alih sisa tenor n - k.</p>

  </details>

  <details>
  <summary><h3>B. Opsi mempertahankan angsuran tetap dengan memperpanjang tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis konsekuensi bila debitur menolak kenaikan cicilan saat bunga naik dan memilih memperpanjang tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak agar pinjaman tetap bisa lunas: R > i_baru * B_k.</li>
    <li>Menghitung sisa tenor baru n' menggunakan logaritma.</li>
    <li>Risiko amortisasi negatif bila R <= i_baru * B_k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika R dipertahankan saat suku bunga naik menjadi i_baru, tenor tersisa bertambah dan porsi bunga awal melonjak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>n' = -ln(1 - i_baru * B_k / R) / ln(1 + i_baru).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 6A, B_2 = Rp64.545.057,45 dan R_12 = Rp25.045.645,46. Jika bunga naik ke 10% tetapi R tetap dipertahankan, cek syarat: i_baru * B_2 = Rp6.454.505,75 < R_12. Hasil n' = 3,127 tahun (bertambah sekitar 0,13 tahun). Latihan: uji apa yang terjadi bila bunga melompat ke 40%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembulatan tenor ke pembayaran drop/balloon mengikuti Buku 06 Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip dasar restrukturisasi perpanjangan tenor di Bab 18. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus logaritma padahal bunga baru melebihi cicilan sehingga argumen ln bernilai negatif.</p>

  </details>

  <details>
  <summary><h3>C. Skema batas atas (interest rate cap) dan batas bawah (floor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan kontrak pinjaman bunga mengambang yang dilengkapi perlindungan cap dan floor per periode maupun seumur hidup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga efektif = min(max(i_pasar, i_floor), i_cap).</li>
    <li>Dampak batas kenaikan berkala (periodic cap, misal maks +1%/thn).</li>
    <li>Perbandingan eksposur kas dengan dan tanpa cap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interest rate cap membatasi suku bunga maksimum yang boleh dibebankan bank pada setiap tanggal penyesuaian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pemangkasan i_t = min(i_indeks + spread, cap) sebelum menghitung R_baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjutan Bab 6A: bila kontrak memasang cap 9% pada sisa tenor t=3..5, maka saat i_pasar=10%, bunga yang berlaku tetap 9%, sehingga R_baru = Rp25.498.832,01 (hemat Rp455.691,09/thn). Latihan: hitung total penghematan selama 3 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan harga opsi suku bunga (caplet Black-76) berada di Rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani soal cerita risiko bunga Bab 14. Sumber: Broverman (2017), Bab 3 bagian 3.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan periodic cap saat bunga pasar melonjak lebih dari batas kenaikan tahunan.</p>

  </details>

  <details>
  <summary><h3>D. Pokok tetap dengan suku bunga berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan kesederhanaan operasional metode pokok tetap ketika suku bunga berubah di tengah jalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo B_t = L(1 - t/n) tidak berubah sama sekali meski i berubah.</li>
    <li>Hanya kolom bunga I_t = i_t B_{t-1} yang diperbarui.</li>
    <li>Tidak memerlukan re-amortisasi atau perhitungan faktor a_n|i baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada amortisasi pokok tetap berbunga mengambang, tidak ada risiko perubahan jadwal pokok; hanya tagihan bunga yang menyesuaikan indeks pasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_t = L/n tetap; I_t = i_t * L(n-t+1)/n; R_t = P_t + I_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, n=5 thn, pokok tetap Rp20.000.000,00/thn. Di t=3 (saldo B_2=Rp60.000.000,00), jika bunga naik dari 8% ke 10%, bunga tahun 3 naik dari Rp4.800.000,00 menjadi Rp6.000.000,00 (R_3=Rp26.000.000,00). Latihan: selesaikan t=4 (10%) dan t=5 (9%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan opsi grace period pokok.</p>

  <h4>Keterkaitan</h4>
  <p>Alasan praktis bank korporasi menyukai pokok tetap untuk kredit sindikasi. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang P_t ketika hanya suku bunga yang berubah.</p>

  </details>

  <details>
  <summary><h3>E. Suku bunga promo awal (teaser rate) dan kejutan pembayaran (payment shock)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lonjakan angsuran ketika masa bunga tetap promo berakhir dan pinjaman beralih ke bunga pasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung saldo sisa tepat saat masa promo berakhir.</li>
    <li>Mengukur rasio payment shock = (R_reset - R_promo) / R_promo.</li>
    <li>Simulasi sensitivitas spread +2%, +3%, dan +4%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Payment shock adalah persentase lonjakan angsuran berkala saat suku bunga promo rendah berubah ke suku bunga mengambang pasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_promo, saldo B_k setelah masa promo, lalu R_reset = B_k / a_{n-k}|i_pasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kredit Rp120.000.000,00 tenor 36 bln: 12 bln pertama bunga promo 0,5%/bln (R_promo=Rp3.650.632,49). Sisa saldo B_12 = Rp82.368.732,59. Bulan 13-36 naik ke 1%/bln: R_reset = Rp3.877.382,25. Latihan: hitung persentase lonjakan R.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema KPR subsidi pemerintah spesifik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung di Bab 11 (kesalahan umum) dan Bab 14. Sumber: Broverman (2017), Bab 3 bagian 3.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keterjangkauan KPR hanya menggunakan cicilan masa promo tahun pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Audit dan Rekonsiliasi Tabel Amortisasi Lintas Metode</h2></summary>

<p><strong>Catatan:</strong> Berfokus pada teknik verifikasi silang, pemeriksaan baris acak tanpa menghitung seluruh tabel, dan rekonsiliasi pembulatan pada tabel amortisasi metode apa pun. Rujukan utama: Kellison (2009), Bab 6 bagian 6.2; Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <details>
  <summary><h3>A. Menghitung satu baris sembarang (baris ke-t) tanpa membangun tabel penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak B_{t-1}, I_t, P_t, R_t, dan B_t langsung untuk periode acak t dengan rumus tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan metode prospektif untuk B_{t-1} = R a_{n-t+1}|i.</li>
    <li>Hitung I_t = i B_{t-1} dan P_t = R - I_t.</li>
    <li>Uji silang bahwa P_t sama dengan R v^{n-t+1}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan baris tunggal memungkinkan auditor menguji kebenaran tabel ribuan baris (misal KPR 360 bulan) dalam hitungan detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_{t-1} = R * a_{n-t+1}|i; I_t = R(1 - v^{n-t+1}); P_t = R v^{n-t+1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada KPR L=Rp120.000.000,00, i_m=1%/bln, n=36 bln (R=Rp3.985.717,18), uji baris t=24: B_23 = R * a_13|0,01 = Rp48.361.656,24; I_24 = Rp483.616,56; P_24 = Rp3.502.100,62. Cek I_24 + P_24 = R. Latihan: hitung baris t=18.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk bunga berubah, perlu mengetahui saldo pada titik reset terakhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat waktu pada Bab 12 dan 13. Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sisa tenor (n - t) alih-alih (n - t + 1) untuk mencari saldo awal periode t.</p>

  </details>

  <details>
  <summary><h3>B. Rekonsiliasi empat identitas penjumlahan lintas seluruh metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeneralisasi empat cek keseimbangan kolom agar berlaku untuk angsuran tetap, pokok tetap, maupun arus kas tak beraturan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: sum(P_t) = L tepat.</li>
    <li>Cek 2: sum(R_t) = sum(I_t) + sum(P_t).</li>
    <li>Cek 3: B_n = 0 dan Cek 4: sum(I_t) = i * sum(B_{t-1}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel amortisasi dinyatakan konsisten secara internal hanya jika keempat identitas kolom terpenuhi hingga ketelitian satu sen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji jumlah kolom di akhir setiap jadwal, lalu cek apakah B_0 - sum(P_t) = B_n = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel angsuran tetap Bab 5: sum(P_t)=Rp100.000.000,00, sum(I_t)=Rp25.228.227,28, sum(R_t)=Rp125.228.227,28, dan B_5=Rp0,00. Latihan: temukan galat sengaja bila baris 3 salah mengurangkan I_3 dari B_2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengaudit keabsahan hukum suku bunga kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit dasar Buku 10 Bab 16. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa bahwa B_n mendekati nol tanpa memeriksa bahwa sum(I_t) cocok dengan i * sum(B_{t-1}).</p>

  </details>

  <details>
  <summary><h3>C. Menangani akumulasi selisih pembulatan pada tenor panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan mengalokasikan selisih pembulatan per baris (rounding drift) agar saldo akhir tepat nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih Rp0,01 per baris dapat menumpuk pada pinjaman 360 bulan.</li>
    <li>Konvensi penyesuaian pada pembayaran terakhir R_n.</li>
    <li>Membedakan drift pembulatan dari kesalahan rumus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rounding drift adalah selisih kecil akibat membulatkan I_t dan R_t ke rupiah/sen penuh di setiap periode berjalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di baris terakhir t = n, tetapkan P_n = B_{n-1} dan R_n = B_{n-1} + I_n agar B_n tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 360 baris masing-masing membulatkan R ke bawah sebesar Rp0,40, saldo sisa di t=360 mencapai sekitar Rp144,00 ditambah bunga majemuk. Menetapkan P_n = B_{n-1} menutup saldo tanpa merusak integritas jumlah pokok. Latihan: hitung akumulasi selisih bila R dibulatkan ke ribuan terdekat.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk pelunasan drop/balloon besar bukan akibat pembulatan, lihat Buku 10 Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan konvensi presisi Bab 1F. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan saldo akhir B_n bernilai negatif atau membuang selisih ke kolom bunga.</p>

  </details>

  <details>
  <summary><h3>D. Mencari jumlah bunga kumulatif dalam rentang periode [a, b]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total bunga atau pokok yang dibayar antara periode a dan b tanpa menjumlah manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total pokok terbayar dari a sampai b adalah B_{a-1} - B_b.</li>
    <li>Total bunga terbayar adalah total kas dibayar dikurangi pokok terbayar.</li>
    <li>Berlaku pada skema pembayaran tahunan maupun bulanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sub-rentang periode [a, b], berlaku Identitas Pembayaran: sum_{t=a}^b P_t = B_{a-1} - B_b dan sum_{t=a}^b I_t = sum_{t=a}^b R_t - (B_{a-1} - B_b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pokok[a..b] = B_{a-1} - B_b; Bunga[a..b] = (b - a + 1)*R - Pokok[a..b] (untuk R konstan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada KPR Rp120.000.000,00, 1%/bln, 36 bln (R=Rp3.985.717,18), hitung bunga tahun ke-2 (bulan 13-24): B_12 = Rp84.670.133,50, B_24 = Rp44.859.555,62. Pokok terbayar = Rp39.810.577,88. Bunga tahun ke-2 = 12*R - Pokok = Rp8.018.028,25. Latihan: hitung bunga tahun ke-3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan pelaporan pajak penghasilan bunga spesifik yurisdiksi.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna dalam restrukturisasi tengah jalan di Bab 18. Sumber: Broverman (2017), Bab 3 bagian 3.1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan B_a dari B_b alih-alih B_{a-1} dari B_b sehingga periode a terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Deteksi kesalahan umum pada tabel amortisasi dari pihak ketiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola penyimpangan yang sering muncul pada simulasi bank, seperti bunga flat tersamar atau hari hitung 360 vs 365.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendeteksi perhitungan bunga tetap atas pokok awal L.</li>
    <li>Mengecek perbedaan konvensi hari aktual/360 vs 30/360.</li>
    <li>Memverifikasi suku bunga efektif tersirat (implied IRR) dari jadwal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan forensik jadwal amortisasi memastikan bunga yang dikenakan konsisten dengan suku bunga kontrak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio I_t / B_{t-1} pada beberapa baris berbeda; untuk bunga efektif konstan, rasio ini wajib konstan sebesar i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jadwal mengklaim bunga 8%/thn namun I_1 = Rp8.000.000,00 dan I_2 = Rp8.000.000,00 saat B_1 = Rp82.954.354,54, maka rasio I_2/B_1 = 9,64% (bukan 8%!), tanda bunga flat tersamar. Latihan: uji rasio pada jadwal pokok tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit hukum perjanjian kredit.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke Bab 11 (kesalahan umum). Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima simulasi pihak ketiga hanya karena angka total cicilan tampak masuk akal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pelunasan Dipercepat Parsial dan Penuh</h2></summary>

<p><strong>Catatan:</strong> Menganalisis strategi mengurangi sisa utang sebelum jatuh tempo: pelunasan penuh vs pelunasan parsial dengan pilihan pangkas cicilan atau pangkas tenor. Rujukan utama: Broverman (2017), Bab 3 bagian 3.1; Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <details>
  <summary><h3>A. Menghitung nilai pelunasan penuh (payoff amount) pada tanggal acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah uang yang harus dibayar debitur untuk menutup seluruh utang pada akhir periode k atau di antara dua tanggal bayar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Payoff tepat di tanggal bayar k sama dengan saldo B_k.</li>
    <li>Payoff di antara k dan k+1 ditambah bunga berjalan (accrued interest).</li>
    <li>Perbandingan eksak (majemuk) vs aproksimasi linear bunga berjalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Payoff amount adalah total pokok tersisa B_k ditambah bunga berjalan sejak tanggal pembayaran terakhir (hingga hari pelunasan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di tanggal bayar: Payoff = B_k. Di pecahan periode s (0<s<1): Payoff ≈ B_k(1+i*s) atau eksak B_k(1+i)^s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn (tanpa denda), payoff akhir thn 2 = B_2 = Rp64.545.057,45. Bila dilunasi setengah tahun kemudian (s=0,5): bunga berjalan linear Rp2.581.802,30 atau eksak Rp2.532.133,88. Latihan: hitung payoff di t=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Denda pelunasan awal dibahas terpisah di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan rumus saldo prospektif/retrospektif. Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membayar sisa seluruh angsuran (n-k)*R tanpa mendiskontokan bunga masa depan yang belum terjadi.</p>

  </details>

  <details>
  <summary><h3>B. Pelunasan parsial: pangkas cicilan (recast) vs pangkas tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua opsi pasca-setoran ekstra sekaligus sebesar E terhadap total penghematan bunga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi pangkas cicilan (recast): tenor tetap n - k, cicilan baru R_baru turun.</li>
    <li>Opsi pangkas tenor: cicilan R tetap, tenor tersisa n' memendek.</li>
    <li>Membuktikan bahwa opsi pangkas tenor selalu menghemat bunga lebih besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah pelunasan parsial E di periode k, saldo pokok turun menjadi B_k' = B_k - E yang kemudian dijadwalkan ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Recast: R_baru = (B_k - E)/a_{n-k}|i. Pangkas tenor: n' = -ln(1 - i(B_k-E)/R)/ln(1+i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn: B_2 = Rp64.545.057,45. Setor ekstra E=Rp20.000.000,00 sehingga B_2'=Rp44.545.057,45. Opsi recast: R_baru = Rp17.284.975,18/thn (hemat bunga total Rp3.282.010,84). Opsi pangkas tenor: n' = 1,994 thn. Latihan: hitung total bunga opsi pangkas tenor.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan bank mengizinkan recast tanpa biaya administrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Pengembangan kasus pembayaran ekstra dari Buku 10 Bab 8. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong setoran E dari jumlah total cicilan tersisa alih-alih dari saldo pokok B_k.</p>

  </details>

  <details>
  <summary><h3>C. Dampak waktu pelunasan dipercepat (awal vs akhir tenor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa setoran tambahan E di awal tenor memberi penghematan bunga jauh lebih besar dibanding di akhir tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap rupiah E yang dibayar di periode t menghindari bunga majemuk selama n - t periode.</li>
    <li>Perbandingan efek setoran Rp10.000.000,00 di t=1 vs t=3.</li>
    <li>Visualisasi kurva nilai penghematan terhadap waktu penyetoran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek pengungkit (leverage) pelunasan awal menurun secara monoton seiring makin dekatnya tanggal jatuh tempo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai masa depan penghematan kotor = E * ((1+i)^{n-t} - 1) jika tenor tetap penuh sampai n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada i=8%/thn dan n=5, setoran E=Rp10.000.000,00 di t=1 menghemat bunga majemuk setara Rp3.604.889,60, sedangkan di t=4 hanya Rp800.000,00. Latihan: hitung penghematan untuk i=12%/thn di t=1 vs t=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan biaya peluang investasi alternatif (lihat Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar strategi prioritas pelunasan di Bab 15. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda pelunasan dipercepat ke tahun-tahun akhir ketika porsi bunga tinggal sedikit.</p>

  </details>

  <details>
  <summary><h3>D. Strategi pelunasan berulang: satu cicilan ekstra per tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur berapa cepat tenor pinjaman berkurang bila debitur konsisten membayar 13 kali setahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi arus kas bulanan R tetap dengan tambahan R pada setiap kelipatan 12.</li>
    <li>Menentukan bulan pelunasan penuh dan total bunga yang dihemat.</li>
    <li>Perbandingan terhadap membayar (13/12)R secara merata tiap bulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi biweekly equivalent mempercepat amortisasi dengan menambahkan setara satu kali angsuran penuh ekstra setiap tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bulan lunas dari simulasi rekursif B_t = B_{t-1}(1+i_m) - R_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman Rp120.000.000,00, 1%/bln, 36 bln (R=Rp3.985.717,18), menambah 1xR tiap bulan ke-12 mengurangi tenor menjadi 33 bulan (lebih cepat 3 bulan) dengan penghematan bunga signifikan. Latihan: cek sisa saldo setelah bulan ke-12 dengan pembayaran ekstra.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kreditur langsung mengkreditkan ekstra ke pokok tanpa menahan di rekening sementara.</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan dengan latihan Bab 13 dan 15. Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pembayaran dua mingguan setengah R menghemat bunga secara magis; penghematan utamanya datang dari pembayaran ekstra ke-13 per tahun.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan pelunasan dipercepat pada angsuran tetap vs pokok tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan pengurangan sisa bunga saat setoran ekstra E dilakukan pada dua metode tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada pokok tetap, E mengurangi pokok dan langsung memangkas bunga periode berikutnya sebesar i*E.</li>
    <li>Pada angsuran tetap, E menggeser rasio pokok/bunga sisa secara signifikan.</li>
    <li>Kapan pelunasan awal lebih menarik secara persentase.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kedua metode, setiap rupiah pokok yang dibayar lebih awal menghilangkan bunga i per periode untuk sisa waktu pinjaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pengurangan bunga periode berikutnya: tepat i*E pada keduanya bila pokok langsung dipotong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada B_2 pokok tetap (Rp60.000.000,00) maupun angsuran tetap (Rp64.545.057,45) dengan i=8%, setoran ekstra E=Rp20.000.000,00 sama-sama menurunkan bunga tahun ke-3 sebesar tepat Rp1.600.000,00. Latihan: hitung sisa bunga tahun 3-5 jika tenor dipotong.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika penalti pelunasan nol.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan memasukkan denda di Bab 9. Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira potongan bunga tahun berikutnya dari setoran ekstra E berbeda tarifnya antar-metode.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Denda Pelunasan Awal (Prepayment Penalty)</h2></summary>

<p><strong>Catatan:</strong> Membahas struktur denda pelunasan dipercepat (persentase tetap, menurun, dan yield maintenance) serta titik impas (break-even) agar pelunasan awal tetap menguntungkan. Rujukan utama: Broverman (2017), Bab 3 bagian 3.1; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Denda persentase tetap atas sisa saldo pokok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total biaya penutupan utang saat kontrak mengenakan penalti persentase p% atas sisa pokok B_k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya denda = p * B_k sehingga total kas keluar = (1 + p) B_k.</li>
    <li>Membandingkan denda dengan total bunga yang berhasil dihemat.</li>
    <li>Dampak bila penalti dikenakan atas pokok awal L (jauh lebih berat).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Denda persentase saldo membebankan biaya tambahan p * B_k kepada debitur saat menutup pinjaman lebih cepat dari jadwal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total Pelunasan = B_k * (1 + p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn di akhir thn 2: B_2 = Rp64.545.057,45. Dengan denda 2% atas sisa saldo, penalti = Rp1.290.901,15, sehingga total pelunasan = Rp65.835.958,60. Bandingkan dengan denda 2% atas pokok awal (Rp2.000.000,00). Latihan: hitung total pelunasan bila denda 3%.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan perlindungan konsumen mengenai batas maksimum denda per negara tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input keputusan refinancing di Subbab 9D. Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung denda atas total sisa angsuran (Pokok + Bunga) bukan atas sisa pokok B_k.</p>

  </details>

  <details>
  <summary><h3>B. Struktur denda menurun bertingkat (step-down penalty)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi jadwal penalti bertingkat (5%-4%-3%-2%-1%) untuk mencari jendela waktu optimal pelunasan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan tarif penalti seiring berjalannya tahun pinjaman.</li>
    <li>Perbandingan biaya menunggu 1 tahun agar tarif denda turun.</li>
    <li>Menghitung arus kas bersih antara membayar denda tinggi sekarang vs bunga tahun berjalan + denda lebih rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Step-down penalty mengurangi persentase denda secara bertahap tiap tahun (umum pada kredit korporasi dan KPR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan Denda_k terhadap I_{k+1} + Denda_{k+1} (setelah didiskontokan ke waktu k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn dengan skema denda thn 2=3%, thn 3=2%: melunasi di t=2 kena denda Rp1.936.351,72. Menunggu ke t=3 kena bunga thn 3 (Rp5.163.604,60) dan denda Rp893.260,33. Latihan: tentukan kapan menunggu lebih menguntungkan jika tersedia dana di 4%/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul pengecualian penalti untuk pelunasan sebagian kecil (annual allowance).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan nilai waktu uang di Bab 10. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menunggu penalti mencapai 0% tanpa menghitung beban bunga selama masa tunggu.</p>

  </details>

  <details>
  <summary><h3>C. Denda pemeliharaan imbal hasil (yield maintenance) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan logika ekonomi kompensasi kerugian bunga bagi kreditur saat debitur melunasi utang di tengah penurunan suku bunga pasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung PV sisa arus kas pada suku bunga pasar saat ini j < i.</li>
    <li>Penalti = max(0, PV_j(sisa angsuran) - B_k).</li>
    <li>Alasan mengapa denda ini nol ketika suku bunga pasar naik (j >= i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Yield maintenance mewajibkan debitur membayar selisih antara nilai sekarang sisa arus kas pada bunga pasar j dan sisa pokok buku B_k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>YM = max(0, R * a_{n-k}|j - B_k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, 8%, 5 thn pada t=2 (B_2=Rp64.545.057,45, R=Rp25.045.645,46). Jika bunga pasar turun ke j=6%, PV sisa 3 cicilan = Rp66.947.309,59, sehingga YM = Rp2.402.252,14. Bila j=9%, YM = Rp0,00. Latihan: hitung YM jika j=5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus make-whole call obligasi korporasi penuh berada di Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan valuasi pasar di Bab 10. Sumber: Broverman (2017), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung yield maintenance menggunakan selisih bunga nominal sederhana tanpa faktor diskonto a_{n-k}|j.</p>

  </details>

  <details>
  <summary><h3>D. Analisis titik impas (break-even) refinancing dengan denda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan berapa bulan waktu yang dibutuhkan agar penghematan cicilan dari bunga baru menutup penuh denda pelunasan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung cicilan baru R_baru atas saldo B_k (atau B_k + denda bila didanai).</li>
    <li>Payback period sederhana = Denda / (R_lama - R_baru).</li>
    <li>Uji NPV penghematan pada suku bunga baru untuk keputusan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Refinancing layak secara finansial jika nilai sekarang penghematan cicilan melebihi denda dan biaya transaksi penutupan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>NPV_refi = (R_lama - R_baru) * a_{n-k}|i_baru - Denda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisa utang B_2=Rp64.545.057,45, sisa 3 thn, R_lama=Rp25.045.645,46 (8%), denda 2%=Rp1.290.901,15. Tawaran refi baru 6%/thn: R_baru=Rp24.146.939,36. Hemat per thn = Rp898.706,10. Payback = 1,44 tahun. Latihan: hitung NPV_refi pada 6%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan biaya notaris dan pajak akta ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung topik refinancing dasar dari Buku 10 Bab 11. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan bunga 8% vs 6% tanpa memperhitungkan denda dan sisa tenor.</p>

  </details>

  <details>
  <summary><h3>E. Uji kelayakan pelunasan awal memakai suku bunga efektif sesungguhnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung IRR efektif (biaya utang riil) jika debitur melunasi lebih cepat disertai denda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun arus kas: +L di t=0, -R di t=1..k-1, -(R + B_k + denda) di t=k.</li>
    <li>Semakin cepat melunasi dengan denda tetap, semakin melonjak IRR efektif.</li>
    <li>Penerapan pada kredit jangka pendek dengan klausul kunci.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IRR efektif mencerminkan beban tahunan sejati pinjaman ketika kontrak ditutup lebih awal disertai penalti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan L = R*a_k|i* + (B_k + denda)*(1+i*)^{-k} untuk i*.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pinjaman L=Rp100.000.000,00, 8%, 5 thn ditutup di t=2 dengan denda 2% (Rp1.290.901,15), tambahan biaya Rp1.290.901,15 dibagi masa pakai 2 tahun mendorong IRR efektif naik dari 8% menjadi sekitar 8,70%/thn. Latihan: cek arah perubahan IRR jika denda 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman solver numerik penuh (dibahas di Buku 06 Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi indikator perbandingan Bab 1D. Sumber: Kellison (2009), Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan biaya bunga efektif tetap sama sebesar 8% padahal ada denda pelunasan awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Amortisasi dan Nilai Sekarang pada Suku Bunga Pasar</h2></summary>

<p><strong>Catatan:</strong> Membahas prinsip krusial bahwa metode yang paling hemat bunga nominal belum tentu memiliki nilai sekarang biaya termurah ketika suku bunga pasar (opportunity cost) j berbeda dari bunga pinjaman i. Rujukan utama: Kellison (2009), Bab 6 bagian 6.3; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Menilai biaya ekonomi tiga metode pada suku bunga pasar j</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung PV_j arus kas untuk angsuran tetap, pokok tetap, dan bullet ketika j < i, j = i, dan j > i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat j = i: ketiga metode memiliki PV tepat sama dengan L.</li>
    <li>Saat j < i (bunga pinjaman mahal): metode tercepat (pokok tetap) paling menguntungkan.</li>
    <li>Saat j > i (bunga pinjaman murah): metode terlambat (bullet) paling menguntungkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ekonomi bersih pinjaman bagi debitur diukur dari nilai sekarang arus kas pembayaran menggunakan biaya peluang modal j (Kellison, 2009).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PV_j = sum_{t=1}^n R_t / (1 + j)^t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn. Pada j=6%: PV(PT)=Rp105.250.908,10, PV(AT)=Rp105.501.369,91, PV(IO)=Rp108.424.727,57. Pada j=10%: PV(PT)=Rp95.163.147,08, PV(AT)=Rp94.942.701,43, PV(IO)=Rp92.418.426,46. Latihan: interpretasikan selisih PV pada j=10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kurva imbal hasil datar (flat yield curve) sebesar j.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak konseptual buku ini yang menyatukan Bab 1 sampai Bab 5. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pokok tetap secara otomatis padahal dana perusahaan dapat menghasilkan 12% sementara bunga utang hanya 8%.</p>

  </details>

  <details>
  <summary><h3>B. Uji keputusan melunasi utang lebih cepat vs berinvestasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan melunasi pokok lebih awal (return pasti sebesar i) melawan menempatkan kas pada instrumen berimbal hasil j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis: bila j_netto > i, investasikan; bila j_netto < i, lunasi utang.</li>
    <li>Memperhitungkan kepastian imbal hasil pelunasan utang (risk-free return i).</li>
    <li>Menghitung selisih kekayaan terminal di akhir tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melunasi utang berbunga i secara ekonomis setara dengan berinvestasi pada instrumen bebas risiko berimbal hasil pasti i (setelah pajak bila relevan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>FV_selisih = E*(1+j)^{n-k} - E*(1+i)^{n-k}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memiliki kas ekstra E=Rp20.000.000,00 pada t=2 (sisa 3 thn) untuk utang i=8%. Jika alternatif investasi memberi j=6%: tumbuh menjadi Rp23.820.320,00, kalah dari penghematan utang Rp25.194.240,00. Jika j=10%: investasi menang Rp1.425.760,00. Latihan: cek titik impas j.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan risiko volatilitas instrumen saham/kripto.</p>

  <h4>Keterkaitan</h4>
  <p>Terapan langsung pada Bab 14 dan 15. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan imbal hasil investasi bruto sebelum risiko/pajak langsung dengan bunga utang pasti.</p>

  </details>

  <details>
  <summary><h3>C. Nilai pasar pinjaman (secondary loan pricing) bagi kreditur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan harga jual portofolio pinjaman amortisasi saat diperdagangkan di pasar sekunder dengan imbal hasil target j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga pasar pinjaman = PV_j dari sisa pembayaran R_t.</li>
    <li>Jual di atas par (premium) bila i > j; di bawah par (discount) bila i < j.</li>
    <li>Kaitan langsung dengan amortisasi premi/diskon di Rumpun 04.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pasar sisa pinjaman adalah jumlah yang bersedia dibayar investor baru untuk membeli hak terima seluruh sisa cicilan pada yield j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Harga_k(j) = sum_{t=k+1}^n R_t / (1+j)^{t-k}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L=Rp100.000.000,00, i=8%, 5 thn di t=2 (B_2=Rp64.545.057,45). Jika dijual ke investor yang menuntut j=10%, harga pasarnya hanya Rp62.284.813,27 (diskon Rp2.260.244,18). Latihan: hitung harga jual jika j=7%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko gagal bayar dan biaya servis pinjaman.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar valuasi obligasi amortisasi di Rumpun 04. Sumber: Broverman (2017), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira harga jual pinjaman di pasar sekunder selalu sama dengan nilai buku sisa pokok B_k.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh pajak atas beban bunga efektif setelah pajak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan suku bunga pinjaman menjadi i_net = i (1 - T) ketika bunga pinjaman dapat dikurangkan dari pajak penghasilan badan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perisai pajak bunga (interest tax shield) = T * I_t.</li>
    <li>Perbandingan nilai sekarang perisai pajak di antara 3 metode.</li>
    <li>Penggeseran peringkat ekonomis akibat tarif pajak T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tax shield adalah pengurangan pajak penghasilan yang timbul karena beban bunga utang diakui sebagai biaya pengurang laba kena pajak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>i_setelah_pajak = i * (1 - T); PV_shield = sum(T * I_t / (1+j)^t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tarif pajak badan T=22% dan i=8%, biaya utang efektif turun menjadi 6,24%/thn. Pada bullet loan, perisai pajak tahunan konstan Rp1.760.000,00; pada pokok tetap, perisai pajak lebih besar di awal tetapi totalnya lebih kecil. Latihan: hitung PV_shield pokok tetap pada j=8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konseptual tarif tunggal T; aturan pembatasan rasio utang-modal (DER) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani materi manajemen keuangan korporasi. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan tarif pajak dari cicilan total R_t alih-alih hanya dari komponen bunga I_t.</p>

  </details>

  <details>
  <summary><h3>E. Kurva imbal hasil tak datar (term structure spot rates) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti suku bunga tunggal j dengan deret suku bunga spot s_1, s_2, ..., s_n saat menilai arus kas amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus PV = sum(R_t / (1 + s_t)^t).</li>
    <li>Perbandingan kurva normal (menanjak) vs terbalik (inverted).</li>
    <li>Dampak kurva menanjak terhadap daya tarik pembayaran lebih cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur jangka suku bunga (yield curve) mengaitkan setiap waktu jatuh tempo t dengan suku bunga spot s_t tersendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PV_spot = sum_{t=1}^n R_t / (1 + s_t)^t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 5 tahun dengan spot rates menanjak (s_1=6%, s_2=7%, s_3=8%, s_4=9%, s_5=10%), hitung PV angsuran tetap R=Rp25.045.645,46: tiap arus kas didiskonto dengan s_t masing-masing, menghasilkan PV=Rp98.680.186,97. Latihan: hitung PV pokok tetap dengan spot rates yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori forward rate dan imunisasi penuh ada di Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Wawasan lanjutan untuk Bab 16 dan 17. Sumber: Broverman (2017), Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika spot rates sebagai faktor diskonto tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum dalam Amortisasi dan Perbandingan Utang</h2></summary>

<p><strong>Catatan:</strong> Menginventarisasi jebakan konseptual dan matematis paling sering dilakukan debitur maupun analis saat membandingkan skema pelunasan utang. Rujukan utama: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2; Kellison (2009), Bab 6.</p>

  <details>
  <summary><h3>A. Menyamakan bunga flat dengan bunga efektif pada pinjaman amortisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan besarnya penyimpangan biaya asli (APR/efektif) dari angka bunga flat yang tertera di brosur pemasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada bunga flat, bunga selalu dihitung dari pokok awal L.</li>
    <li>Aproksimasi cepat i_eff ≈ 2n / (n + 1) * i_flat.</li>
    <li>Menghitung IRR akurat untuk memverifikasi klaim pemasaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bunga flat mengenakan beban i_flat * L konstan tiap periode meski sisa pokok terus menyusut (tidak setara dengan bunga efektif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Angsuran flat R = L/n + i_flat*L; selesaikan L = R * a_n|i_eff.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp120.000.000,00, 36 bln, bunga flat 10%/thn: R = 3.333.333,33 + 1.000.000,00 = Rp4.333.333,33/bln. Total bunga = Rp36.000.000,00. Suku bunga efektif bulanan tersirat sekitar 1,49%/bln (nominal ~17,92%/thn, hampir 1,8x angka flat!). Latihan: cek aproksimasi 2*36/37 * 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada deteksi jebakan perbandingan, bukan regulasi pemasaran bank.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung deteksi tabel Bab 7E. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kredit 'flat 8%' daripada 'efektif 12%' karena mengira angka 8% lebih murah.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi 'total bunga lebih kecil pasti selalu lebih baik'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kasus konkret saat metode dengan total bunga lebih besar justru unggul karena biaya peluang j > i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total bunga mengabaikan nilai waktu dari uang.</li>
    <li>Uji ulang dengan PV_j dari Bab 10A.</li>
    <li>Risiko kekurangan modal kerja akibat memaksakan cicilan tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan finansial rasional harus menimbang nilai sekarang (PV_j) dan keamanan likuiditas, bukan sekadar penjumlahan nominal bunga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan PV_j(AT) vs PV_j(PT) serta rasio likuiditas minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, i=8%, n=5 thn: pokok tetap hemat bunga nominal Rp1.228.227,28, tetapi jika usaha menghasilkan j=12%/thn, PV biaya pokok tetap (Rp90.698.508,02) justru lebih mahal daripada angsuran tetap (Rp90.283.946,71). Latihan: cek selisih PV pada j=12%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan estimasi j yang realistis.</p>

  <h4>Keterkaitan</h4>
  <p>Meluruskan interpretasi Bab 5B. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan seluruh cadangan kas operasional demi memangkas bunga nominal pinjaman berbunga rendah.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan perbedaan tenor dan frekuensi saat membandingkan cicilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperingatkan bahaya membandingkan dua tawaran pinjaman hanya dari besar cicilan bulanan R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tenor lebih panjang menyembunyikan lonjakan total bunga.</li>
    <li>Perbandingan harus menormalisasi tenor atau memakai NPV/IRR.</li>
    <li>Contoh jebakan 'cicilan ringan' pada kredit kendaraan 7 tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan angsuran R dari dua pinjaman bertenor berbeda mencampur efek ukuran bunga dengan efek penyebaran waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sajikan triad angka: (R_t, n, Total Bayar) dan IRR efektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp120.000.000,00, i_m=1%/bln: tenor 36 bln memberi R=Rp3.985.717,18 (total bunga Rp23.485.818,39); tenor 60 bln memberi R=Rp2.669.333,72 (total bunga Rp40.160.023,33). Cicilan turun Rp1,33 juta/bln, tetapi bunga melonjak Rp16,65 juta! Latihan: hitung untuk tenor 48 bln.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya asuransi kendaraan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis Bab 2D. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui tenor terpanjang yang ditawarkan penjual hanya karena cicilan per bulan pas di anggaran.</p>

  </details>

  <details>
  <summary><h3>D. Salah mengurangkan bunga masa depan saat pelunasan dini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkoreksi kekeliruan menghitung pelunasan dini dengan mengalikan sisa bulan dengan cicilan R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Angsuran masa depan mengandung bunga yang belum terjadi.</li>
    <li>Wajib memakai saldo pokok B_k ditambah denda kontrak (jika ada).</li>
    <li>Periksa hak rebate bunga pada perjanjian kredit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung payoff sebagai (n-k)*R berarti membayar ganda bunga yang belum terutang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih kesalahan = (n - k) * R - B_k = sisa bunga masa depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn di t=2: sisa 3 kali angsuran = Rp75.136.936,37, padahal sisa pokok B_2 hanya Rp64.545.057,45. Salah hitung membuat debitur membayar lebih Rp10.591.878,92! Latihan: hitung kesalahan serupa pada KPR 36 bln di t=12.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Rule of 78s kuno secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8A. Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima tagihan pelunasan awal yang tidak memisahkan sisa pokok dari sisa bunga masa depan.</p>

  </details>

  <details>
  <summary><h3>E. Mengacaukan bunga nominal tahunan (APR) dengan bunga efektif (EAR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan selisih sistematis antara suku bunga yang dikutip j_12 dan beban majemuk tahunan sebenarnya i = (1 + j_12/12)^12 - 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan tawaran bank A (kuartalan) vs bank B (bulanan).</li>
    <li>Rumus konversi cepat ke basis tahunan efektif EAR.</li>
    <li>Menghindari kesalahan membandingkan bunga nominal lintas frekuensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EAR = (1 + j_m / m)^m - 1 menyetarakan seluruh suku bunga nominal ke satu tolok ukur tahunan yang sebanding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>EAR = (1 + j_m/m)^m - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank A mengutip 12% majemuk semesteran (EAR = 1,06^2 - 1 = 12,36%). Bank B mengutip 11,8% majemuk bulanan (EAR = (1+0,118/12)^12 - 1 = 12,46%). Meskipun 11,8% < 12%, Bank B sebenarnya lebih mahal! Latihan: hitung EAR untuk 11,9% majemuk kuartalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi konversi nominal-efektif lengkap berada di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada perbandingan lintas frekuensi Bab 5E. Sumber: Kellison (2009), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih angka nominal terkecil saat frekuensi pemajemukannya berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Perhitungan Amortisasi</h2></summary>

<p><strong>Catatan:</strong> Kumpulan soal latihan bertingkat untuk menguasai eksekusi perhitungan saldo, bunga, pokok, bunga berubah, dan pelunasan awal secara mandiri. Rujukan utama: Broverman (2017), Bab 3 bagian 3.7; Vaaler, Harper, & Daniel (2019), Bab 5.</p>

  <details>
  <summary><h3>A. Latihan seri angsuran tetap dan ekstraksi baris acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan R, saldo B_k, serta pasangan (I_t, P_t) pada baris tunggal tanpa tabel penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>3 soal dengan tenor pendek (4-6 thn) dan menengah (36-60 bln).</li>
    <li>Validasi memakai metode prospektif dan retrospektif.</li>
    <li>Pemeriksaan kunci rasio P_{t+1}/P_t = 1 + i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan mengekstrak baris acak mencegah ketergantungan pada spreadsheet saat memverifikasi angka di lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R = L/a_n|i, B_{t-1} = R a_{n-t+1}|i, dan P_t = R v^{n-t+1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: L=Rp80.000.000,00, i=9%/thn, n=6 thn. Hitung R (Rp17.833.582,66), saldo B_3 (Rp45.142.052,67), dan I_4 (Rp4.062.784,74). Latihan: selesaikan ulang untuk i=10%/thn dan cek rasio P_4/P_3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup soal grace period (lihat Buku 10 Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2 dan 7A. Sumber: Broverman (2017), Bab 3 bagian 3.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan pangkat diskonto saat mencari P_t langsung.</p>

  </details>

  <details>
  <summary><h3>B. Latihan seri pokok tetap dan identifikasi periode silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuatan baris acak pokok tetap, perhitungan total bunga tertutup, dan periode silang terhadap angsuran tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung Int_PT langsung dengan rumus iL(n+1)/2.</li>
    <li>Hitung R_1, R_t tengah, dan R_n.</li>
    <li>Cari periode t saat R_t(PT) turun di bawah R(AT).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan rumus tertutup pokok tetap memangkas waktu perhitungan tabel hingga lebih dari separuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_t = (L/n)[1 + i(n-t+1)]; Int_PT = iL(n+1)/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: L=Rp90.000.000,00, i=10%/thn, n=6 thn. P=Rp15.000.000,00/thn; R_1=Rp24.000.000,00; R_6=Rp16.500.000,00; Int_PT=Rp31.500.000,00. Latihan: bandingkan dengan R angsuran tetap dan temukan di tahun berapa R_t(PT) < R(AT).</p>

  <h4>Batas Cakupan</h4>
  <p>Bunga konstan sepanjang tenor.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor (n-t) alih-alih (n-t+1) untuk sisa saldo awal periode t.</p>

  </details>

  <details>
  <summary><h3>C. Latihan reset suku bunga mengambang (floating rate)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih prosedur re-amortisasi multi-tahap saat suku bunga berubah dua kali dalam satu kontrak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung saldo di setiap tanggal penyesuaian bunga.</li>
    <li>Menghitung ulang angsuran baru memakai sisa tenor.</li>
    <li>Membandingkan total bunga dengan skenario bunga tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Re-amortisasi multi-tahap selalu memperlakukan saldo terakhir B_k sebagai pinjaman baru bertenor n - k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi R_baru = B_k / a_{n-k}|i_baru di setiap titik perubahan bunga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: L=Rp100.000.000,00, n=6 thn, i_1..2=7%, i_3..4=9%, i_5..6=11%. Hitung B_2, R_34, B_4, dan R_56 secara berurutan. Latihan: uji berapa total bunga tambahan akibat kenaikan suku bunga tersebut dibanding tetap 7%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa klausul cap/floor.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 6A. Sumber: Broverman (2017), Bab 3 bagian 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai faktor a_6 alih-alih a_4 saat mereset bunga di awal tahun ke-3.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pelunasan awal parsial dan denda refinancing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan opsi recast vs pangkas tenor disertai pengujian titik impas denda pelunasan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung B_k' = B_k - E untuk pelunasan parsial.</li>
    <li>Hitung R_baru (recast) dan n' (pangkas tenor).</li>
    <li>Uji NPV refinancing saat dikenai denda p%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan refinancing wajib memisahkan efek penurunan suku bunga dari beban denda dan perubahan tenor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>NPV_refi = (R_lama - R_baru) a_{n-k}|i_baru - p B_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: dari pinjaman Rp120.000.000,00, 1%/bln, 36 bln, di bulan ke-12 saldo B_12=Rp84.670.133,50. Diberikan pelunasan ekstra Rp25.000.000,00. Hitung R_baru bila recast ke 24 bulan tersisa (Rp2.808.880,37). Latihan: hitung n' jika R dipertahankan tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan biaya notaris pihak ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8 dan 9. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan nilai denda saat menghitung NPV refinancing.</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit tabel rusak dan rekonstruksi angka hilang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan mencari satu sel yang rusak atau kosong di dalam potongan tabel amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekonstruksi i dari rasio I_t / B_{t-1}.</li>
    <li>Rekonstruksi R dari P_t + I_t.</li>
    <li>Rekonstruksi L dari nilai sekarang seluruh cicilan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah potongan dua baris berurutan pada tabel amortisasi angsuran tetap cukup untuk merekonstruksi seluruh parameter L, i, dan R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari P_t dan P_{t+1}: i = P_{t+1}/P_t - 1; dari B_{t-1} dan I_t: i = I_t/B_{t-1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: diketahui P_2 = Rp18.400.000,00 dan P_3 = Rp19.872.000,00. Maka 1+i = 19.872/18.400 = 1,08 sehingga i = 8%/thn. Latihan: bila diketahui R = Rp25.045.645,46, tentukan B_1 dan L.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk tabel tanpa perubahan bunga di antara dua baris tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 2A dan 7E. Sumber: Kellison (2009), Bab 6 bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio menggunakan I_{t+1}/I_t (bunga tidak tumbuh secara geometri murni).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Perbandingan Metode dan Nilai Sekarang</h2></summary>

<p><strong>Catatan:</strong> Kumpulan latihan komparatif yang memaksa pembaca mengevaluasi metode pelunasan dari berbagai sudut: total bunga, likuiditas R_1, average life, dan PV_j pada suku bunga pasar. Rujukan utama: Kellison (2009), Bab 6 bagian 6.3; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Menyusun tabel perbandingan penuh empat metrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyusunan matriks perbandingan lengkap antara angsuran tetap, pokok tetap, dan interest-only bullet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan pokok L=Rp200.000.000,00, i=10%/thn, n=4 thn.</li>
    <li>Hitung R_1, R_4, total bayar, total bunga, dan average life.</li>
    <li>Susun urutan pemenang untuk masing-masing metrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu metode jarang memenangkan semua metrik sekaligus; matriks menunjukkan kompromi biaya vs likuiditas secara transparan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi keempat baris metrik untuk tiap metode dan periksa ketaksamaan Int_PT < Int_AT < Int_IO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp200.000.000, i=10%, n=4 thn: PT (R_1=Rp70.000.000, Int=Rp50.000.000); AT (R=Rp63.094.160,74, Int=Rp52.376.642,96); IO (R_1=Rp20.000.000, R_4=Rp220.000.000, Int=Rp80.000.000). Latihan: hitung average life ketiga metode.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan penyesuaian inflasi.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5A. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan perhitungan beban kas puncak R_1 atau R_n.</p>

  </details>

  <details>
  <summary><h3>B. Pemeringkatan ulang menggunakan suku bunga pasar j</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji pembalikan peringkat saat biaya peluang dana j dinaikkan dari bawah i ke atas i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pada j = 7%, 10%, dan 13% untuk pinjaman i = 10%.</li>
    <li>Verifikasi titik netral saat j = i = 10%.</li>
    <li>Jelaskan secara verbal alasan ekonomis pembalikan peringkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi biaya peluang dana j dibanding bunga utang i, semakin berharga menunda pembayaran pokok ke belakang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PV_j = sum(R_t / (1+j)^t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Subbab 13A (i=10%): saat j=7%, metode pokok tetap menghasilkan PV terendah; saat j=10%, ketiga metode tepat Rp200.000.000,00; saat j=13%, metode bullet menghasilkan PV terendah. Latihan: hitung angka eksak ketiga PV pada j=7% dan j=13%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan kurva datar j.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 10A. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menginterpretasikan PV biaya tinggi sebagai pilihan yang lebih menguntungkan.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan amortisasi dengan sinking fund pada j != i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih arus kas tahunan amortisasi anuitas terhadap sinking fund ketika suku bunga tabungan j lebih rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung C_SF = iL + L/s_n|j untuk j=6% dan j=8% saat i=10%.</li>
    <li>Bandingkan dengan R_AT = L/a_n|10%.</li>
    <li>Hitung total kerugian nominal selama tenor n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spread negatif (i - j) membuat sinking fund lebih mahal secara tahunan dibanding amortisasi langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih tahunan = C_SF - R_AT = L * (1/s_n|j - 1/s_n|i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp200.000.000, i=10%, n=4 thn: R_AT = Rp63.094.160,74. Jika j=6%: C_SF = Rp65.718.298,47, rugi Rp2.624.137,73/thn. Latihan: hitung titik j saat C_SF sama dengan R_AT.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya rumus pembanding; rincian tabel sinking fund berada di Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5C. Sumber: Broverman (2017), Bab 3 bagian 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor a_n|j alih-alih s_n|j pada komponen setoran dana pelunasan.</p>

  </details>

  <details>
  <summary><h3>D. Memilih metode dari kendala anggaran kas tahun pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode termurah yang masih memenuhi batas maksimum pembayaran kas tahun pertama R_1 <= R_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kelayakan R_1 untuk masing-masing metode.</li>
    <li>Tolak metode yang melanggar batas R_max.</li>
    <li>Pertimbangkan opsi gabungan (hybrid) bila ada ruang sisa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah optimasi terkendala meminimalkan total biaya bunga tunduk pada syarat kemampuan bayar R_t <= arus kas bebas_t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode dengan Int terkecil di antara metode yang memenuhi max(R_t) <= R_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L=Rp100.000.000,00, 8%, 5 thn dengan batas kas tahun pertama R_max = Rp30.000.000,00: Pokok tetap R_1=Rp28.000.000,00 memenuhi syarat (dan paling hemat); bila R_max = Rp26.000.000,00, pokok tetap gugur sehingga angsuran tetap R=Rp25.045.645,46 dipilih. Latihan: selesaikan bila R_max = Rp20.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi arus kas bebas stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke soal cerita Bab 14. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melanggar kendala kas R_1 hanya demi mengejar penghematan bunga di atas kertas.</p>

  </details>

  <details>
  <summary><h3>E. Uji perbandingan setelah pajak pada perusahaan kena pajak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang PV biaya bersih setelah memperhitungkan penghematan pajak atas bunga (tax shield).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus kas bersih = R_t - T * I_t.</li>
    <li>Perbandingan pada tarif T = 0% vs T = 22%.</li>
    <li>Mengamati bagaimana tax shield mempersempit jarak biaya antar-metode.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perisai pajak T * I_t mengembalikan sebagian beban bunga sehingga menekan selisih biaya efektif antara metode cepat dan lambat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PV_net = sum((R_t - T*I_t) / (1+j)^t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn, T=22%, j=8%: pada angsuran tetap, tax shield tahun 1 = Rp1.760.000,00; pada bullet, tax shield konstan Rp1.760.000,00/thn. Latihan: hitung total perisai pajak nominal dari pokok tetap dan bullet.</p>

  <h4>Batas Cakupan</h4>
  <p>Pajak penghasilan badan sederhana tanpa kompensasi rugi fiskal.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 10D. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan pajak dari total pembayaran pokok ditambah bunga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal Cerita Memilih Metode Pelunasan</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan kondisi keuangan nyata (keluarga, UMKM, pengembang properti, dan perusahaan jasa) menjadi pilihan metode pelunasan yang terukur. Rujukan utama: Broverman (2017), Bab 3 bagian 3.2; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Keluarga dengan penghasilan bulanan tetap membeli rumah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa angsuran tetap paling sesuai bagi rumah tangga berpendapatan tetap dibanding pokok tetap atau bullet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prediktabilitas anggaran belanja rumah tangga.</li>
    <li>Batas sehat rasio cicilan terhadap penghasilan (30-35%).</li>
    <li>Penggunaan bonus tahunan untuk pelunasan ekstra parsial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk debitur berpenghasilan tetap, kepastian nominal cicilan R menjaga stabilitas arus kas keluarga sepanjang puluhan tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji R / Pendapatan_Bulanan <= 0,35.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gaji bersih keluarga Rp15.000.000,00/bln (batas cicilan Rp5.250.000,00). Pada pinjaman Rp120.000.000,00, 1%/bln, 36 bln: angsuran tetap R=Rp3.985.717,18 (aman), sedangkan pokok tetap R_1=Rp4.533.333,33 (menembus batas 30%). Latihan: tentukan bonus tahunan minimum agar tenor turun 4 bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak jual-beli properti (BPHTB/PPh).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3D dan 8D. Sumber: Broverman (2017), Bab 3 bagian 3.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pokok tetap hanya karena brosur menonjolkan total bunga lebih rendah padahal R_1 memakan gaji.</p>

  </details>

  <details>
  <summary><h3>B. Perusahaan logistik yang mengantisipasi arus kas menurun seiring usia armada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode pokok tetap ketika produktivitas aset tinggi di awal dan biaya perawatan meningkat di akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan (matching) total beban: R_t turun sementara biaya servis naik.</li>
    <li>Menghindari penumpukan beban di tahun ke-4 dan ke-5.</li>
    <li>Keunggulan penghematan bunga nominal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matching principle menyarankan profil cicilan menurun (pokok tetap) untuk aset yang produktivitasnya tinggi di awal dan cepat menyusut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi Total Beban Armada_t = R_t + Biaya Servis_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Truk dibiayai pinjaman Rp100.000.000,00, 8%, 5 thn. Bila biaya servis naik dari Rp2.000.000,00 (thn 1) ke Rp10.000.000,00 (thn 5): dengan pokok tetap, total beban thn 1=Rp30.000.000,00 dan thn 5=Rp31.600.000,00 (jauh lebih rata!). Latihan: bandingkan dengan angsuran tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan penyusutan akuntansi armada berada di Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 3 dan 5A. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kenaikan biaya perawatan aset saat merencanakan arus kas cicilan tetap.</p>

  </details>

  <details>
  <summary><h3>C. Pengembang properti dengan penjualan unit serentak di akhir proyek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kelayakan metode interest-only bullet untuk pembiayaan konstruksi (bridge loan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus kas masuk proyek terpusat saat serah terima di t = n.</li>
    <li>Menjaga modal kerja konstruksi agar tidak terpotong cicilan pokok.</li>
    <li>Pengamanan skema cadangan jika penjualan tertunda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bridge loan berpola bullet tepat dipakai bila sumber pelunasan pokok sudah pasti berasal dari penjualan aset di akhir tenor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil penjualan bersih proyek dengan R_n = (1 + i) L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek dibiayai Rp100.000.000,00, 8%, 3 thn. Selama masa bangun, bayar bunga saja Rp8.000.000,00/thn; di akhir thn 3 jual aset Rp160.000.000,00 dan lunasi Rp108.000.000,00. Latihan: uji skenario keterlambatan jual 1 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembiayaan bertahap (drawdown loan) per progres fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 4B dan 4C. Sumber: Kellison (2009), Bab 6 bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil bullet loan untuk kebutuhan konsumtif tanpa rencana penjualan aset.</p>

  </details>

  <details>
  <summary><h3>D. UMKM musiman dengan lonjakan omzet dua kali setahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang skema hibrida: cicilan dasar ringan sepanjang tahun ditambah pembayaran pokok besar pada bulan panen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyelaraskan jadwal P_t dengan siklus kas usaha.</li>
    <li>Menekan risiko gagal bayar di bulan sepi (low season).</li>
    <li>Perbandingan total bunga dengan angsuran tetap bulanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Custom amortization memungkinkan pokok P_t bernilai nol di bulan sepi dan melonjak di bulan puncak penjualan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan sum(P_t) = L dan hitung I_t = i B_{t-1} setiap bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp120.000.000,00, 1%/bln, 12 bln: bayar bunga saja di bulan 1-5 & 7-11, dan setor pokok Rp60.000.000,00 di bulan 6 serta Rp60.000.000,00 di bulan 12. Latihan: hitung total bunga dan bandingkan dengan pokok tetap 12 bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kreditur menyetujui jadwal pembayaran kustom.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar ke Bab 17 (gabungan metode). Sumber: Broverman (2017), Bab 3 bagian 3.1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan cicilan rata bulanan pada bisnis pertanian yang hanya panen dua kali setahun.</p>

  </details>

  <details>
  <summary><h3>E. Perusahaan tumbuh cepat dengan biaya modal j > bunga bank i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan prinsip nilai sekarang PV_j untuk memilih metode yang memaksimalkan sisa kas untuk ekspansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ROI ekspansi yang melampaui suku bunga pinjaman.</li>
    <li>Membandingkan arus kas tersedia tahun 1-3 di antara 3 metode.</li>
    <li>Menghitung tambahan laba bersih dari menunda pelunasan pokok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika perusahaan mampu memutar modal dengan imbal hasil j jauh di atas bunga pinjaman i, penundaan pengurangan pokok menciptakan nilai tambah ekonomi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV selisih kas = PV_j(pokok tetap) - PV_j(angsuran tetap atau bullet).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan meminjam Rp100.000.000,00, i=8%, n=5 thn sementara ekspansi cabang menghasilkan j=15%. PV(PT)=Rp84.620.114,25, PV(AT)=Rp83.956.888,10, PV(IO)=Rp76.534.914,31. Memilih bullet menciptakan nilai tambah PV Rp8.085.199,93 dibanding pokok tetap! Latihan: hitung jika j turun ke 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Risiko kegagalan ekspansi tidak dimasukkan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 10A dan 10B. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan imbal hasil j=15% bersifat pasti tanpa memperhitungkan risiko bisnis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir Penghematan dan Prioritas Pelunasan Multi-Utang</h2></summary>

<p><strong>Catatan:</strong> Membahas strategi alokasi dana pelunasan ketika debitur memiliki lebih dari satu pinjaman sekaligus (debt avalanche vs debt snowball) dan estimasi cepat penghematan bunga. Rujukan utama: Chan & Tse (2022), Bab 4; Broverman (2017), Bab 3.</p>

  <details>
  <summary><h3>A. Strategi avalanche (suku bunga tertinggi lebih dulu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara matematis bahwa mengarahkan seluruh kas ekstra ke utang berbunga efektif tertinggi meminimalkan total bunga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bayar angsuran minimum untuk semua utang.</li>
    <li>Arahkan seluruh sisa anggaran E ke utang dengan i tertinggi.</li>
    <li>Setelah lunas, gulirkan seluruh cicilannya (rollover) ke prioritas berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debt avalanche adalah strategi pengalokasian surplus pelunasan berdasarkan urutan menurun suku bunga efektif setelah pajak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan utang: i_1 >= i_2 >= ... >= i_m; minimalkan sum(Int_k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua utang: A (saldo Rp30.000.000,00, 18%/thn) dan B (saldo Rp50.000.000,00, 9%/thn). Setiap Rp1.000.000,00 ekstra ke A langsung menghemat Rp180.000,00/thn (2x lipat dari B). Latihan: hitung penghematan setahun jika dana ekstra Rp10.000.000,00 dialokasikan ke A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan denda pelunasan awal yang berbeda antar-utang.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan prinsip marginal Bab 8C. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan berdasarkan angka bunga nominal flat tanpa mengubah ke efektif tahunan.</p>

  </details>

  <details>
  <summary><h3>B. Strategi snowball (saldo terkecil lebih dulu) dan biaya psikologisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih bunga nominal (biaya efisiensi) saat debitur memilih melunasi saldo terkecil lebih dulu demi motivasi perilaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan psikologis: menutup akun utang lebih cepat.</li>
    <li>Menghitung selisih total bunga Snowball minus Avalanche.</li>
    <li>Kapan selisih biaya kecil cukup wajar dibayar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debt snowball memprioritaskan utang dengan sisa saldo terkecil B_k terlebih dahulu tanpa memandang suku bunganya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya Perilaku = Total Bunga(Snowball) - Total Bunga(Avalanche).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua utang: A (saldo Rp30.000.000,00, 9%/thn) dan B (saldo Rp50.000.000,00, 18%/thn). Snowball mendahulukan A, kehilangan selisih penghematan 9%/thn atas dana ekstra yang dialokasikan (Rp900.000,00/thn per Rp10.000.000,00). Latihan: hitung kapan Snowball dan Avalanche memberi urutan identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis psikologi perilaku tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan langsung dengan Subbab 15A. Sumber: Broverman (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Snowball selalu jauh lebih hemat bunga karena akun utang lebih cepat berkurang.</p>

  </details>

  <details>
  <summary><h3>C. Aproksimasi cepat penghematan bunga dari setoran ekstra E</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan rumus saku untuk menaksir penghematan bunga kasar tanpa menyusun ulang tabel amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus batas bawah sederhana: E * i * (sisa tahun).</li>
    <li>Rumus lebih akurat dengan mempertimbangkan efek pemajemukan.</li>
    <li>Kalibrasi galat estimasi terhadap hitungan eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus taksiran cepat memberi gambaran orde besaran penghematan sebelum melakukan simulasi spreadsheet penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran konservatif: ΔInt ≈ E * [(1+i)^{n-k} - 1] (bila tenor penuh tetap dipegang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp100.000.000,00, 8%, sisa 3 thn. Setoran E=Rp20.000.000,00 memberi taksiran penghematan ΔInt ≈ 20.000.000 * (1,08^3 - 1) = Rp5.194.240,00. Bandingkan dengan hasil eksak recast Bab 8B. Latihan: taksir penghematan untuk E=Rp10.000.000,00, i=10%, sisa 4 thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk taksiran cepat; angka akhir wajib memakai simulasi eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Ringkasan praktis Bab 8C. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai bunga sederhana E * i * n untuk tenor 20 tahun sehingga jauh meremehkan efek majemuk.</p>

  </details>

  <details>
  <summary><h3>D. Konsolidasi utang (debt consolidation) dan uji kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah menggabungkan beberapa utang kecil ke satu pinjaman baru benar-benar menurunkan biaya efektif tertimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung suku bunga rata-rata tertimbang (weighted average rate) utang lama.</li>
    <li>Bandingkan dengan suku bunga efektif pinjaman konsolidasi baru (termasuk provisi).</li>
    <li>Waspada ilusi cicilan turun akibat perpanjangan tenor baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku bunga rata-rata tertimbang = sum(B_k * i_k) / sum(B_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konsolidasi hemat hanya jika IRR(pinjaman baru) < i_tertimbang(lama) pada tenor setara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 1: Rp20.000.000,00 (18%), Utang 2: Rp80.000.000,00 (10%). Rata-rata tertimbang = (3,6 + 8,0)/100 = 11,60%. Jika tawaran konsolidasi menawarkan 12% dengan tenor diperpanjang, total bunga justru membengkak! Latihan: hitung bunga tertimbang bila Utang 1 Rp40.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dampak skor kredit SLIK/OJK.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan refinancing Bab 9D dan kesalahan umum Bab 11C. Sumber: Broverman (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima konsolidasi berbunga lebih tinggi hanya karena satu tagihan bulanan terasa lebih praktis.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung penghematan riil setelah dikurangi biaya transaksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil bersih penghematan pelunasan setelah memperhitungkan denda, provisi, dan biaya administrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghematan Bersih = ΔInt_eksak - Denda - Biaya Admin.</li>
    <li>Hitung rasio manfaat terhadap biaya transaksi.</li>
    <li>Kriteria keputusan: eksekusi hanya bila bersih positif bermakna.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan kotor bunga harus selalu dikurangi seluruh biaya gesekan transaksi agar memberikan gambaran keuntungan bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hemat_Bersih = ΔInt_PV - Denda - Biaya_Admin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pelunasan dipercepat menghemat bunga PV sebesar Rp6.500.000,00 tetapi terkena denda Rp2.500.000,00 dan admin Rp500.000,00, maka hemat bersih tinggal Rp3.500.000,00. Latihan: hitung titik impas maksimum biaya admin agar transaksi tetap layak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyesuaian biaya transaksi; efek inflasi dikaji di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 9 dan Bab 16. Sumber: Kellison (2009), Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan penghematan bunga kotor tanpa mengurangkan biaya provisi/denda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Amortisasi dan Pengaruh Inflasi (Nominal vs Riil)</h2></summary>

<p><strong>Catatan:</strong> Menerapkan persamaan Fisher untuk menerjemahkan beban angsuran nominal menjadi daya beli riil di sepanjang masa tenor. Rujukan utama: Kellison (2009), Bab 9 bagian 9.3; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Persamaan Fisher: mengonversi bunga nominal i menjadi bunga riil r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suku bunga riil eksak r = (1 + i)/(1 + f) - 1 dan membandingkannya dengan aproksimasi r ≈ i - f.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna inflasi f sebagai penggerus daya beli angsuran tetap.</li>
    <li>Galat aproksimasi linier saat inflasi tinggi.</li>
    <li>Kondisi suku bunga riil negatif (f > i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Fisher menyatakan (1 + i) = (1 + r)(1 + f) sehingga r = (i - f) / (1 + f) (Kellison, 2009).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>r = (1 + i) / (1 + f) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bunga nominal i=10%/thn dan inflasi f=4%/thn, bunga riil eksak r = 1,10/1,04 - 1 = 5,7692% (aproksimasi i-f = 6,00%, selisih 23 bps). Bila f=12%, r = -1,79% (nilai riil utang tergerus inflasi). Latihan: hitung r untuk i=8%, f=3,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Inflasi f diasumsikan diketahui/konstan untuk simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan rumus Fisher pada Bab 16B-16E. Sumber: Kellison (2009), Bab 9 bagian 9.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu mengurangkan i - f begitu saja pada skenario inflasi dua digit.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan daya beli riil cicilan angsuran tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi angsuran nominal tetap R menjadi nilai rupiah konstan tahun 0: R_riil,t = R / (1 + f)^t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meski nominal tetap, beban riil cicilan turun secara eksponensial.</li>
    <li>Perbandingan R_riil tahun 1 vs tahun 5 vs tahun 20.</li>
    <li>Alasan mengapa utang tetap terasa makin ringan seiring waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai riil pembayaran ke-t adalah jumlah daya beli barang dan jasa setara rupiah dasar t = 0: R_riil,t = R / (1 + f)^t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_riil,t = R * (1 + f)^{-t}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=10%, n=5 thn (R=Rp26.379.748,08), inflasi f=4%/thn: daya beli R_1 = Rp25.365.142,38, sedangkan daya beli R_5 turun ke Rp21.682.230,02. Pada tenor 20 thn, daya beli cicilan ke-20 turun menjadi hanya 45,6% dari nominalnya! Latihan: hitung daya beli R_10 pada f=5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan gaji debitur selalu naik tepat sebesar inflasi.</p>

  <h4>Keterkaitan</h4>
  <p>Penjelasan ekonomi untuk kredit jangka panjang Bab 14A. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan cicilan nominal 20 tahun tanpa mendeflasinya ke nilai riil.</p>

  </details>

  <details>
  <summary><h3>C. Amortisasi terindeks inflasi (real-payment loan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang skema pelunasan dengan angsuran nominal naik sebesar inflasi (1 + f) tiap tahun sehingga beban riilnya konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung angsuran riil konstan R* = L / a_n|r.</li>
    <li>Angsuran nominal tahun t = R* (1 + f)^t.</li>
    <li>Mengapa saldo pokok nominal bisa naik di tahun-tahun awal saat f tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pinjaman terindeks inflasi menetapkan pembayaran riil tetap R* = L/a_n|r lalu menyesuaikannya secara nominal setiap tahun dengan (1 + f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_t = (L / a_n|r) * (1 + f)^t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=10%, f=4% (r=0,057692), n=5 thn: R* = Rp23.590.799,56. Tahun 1 nominal = Rp24.534.431,55, tahun 5 nominal = Rp28.701.814,76. Latihan: cek PV seluruh arus kas nominal pada i=10% (wajib tepat Rp100.000.000,00!).</p>

  <h4>Batas Cakupan</h4>
  <p>Anuitas bertumbuh geometri umum berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras terhadap angsuran tetap nominal di Bab 2. Sumber: Kellison (2009), Bab 9 bagian 9.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendiskontokan arus kas terindeks inflasi menggunakan r sementara memakai angka nominal.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan beban riil tiga metode saat inflasi positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana inflasi menguntungkan skema yang menunda pembayaran pokok ke belakang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan total pembayaran riil (sum R_riil,t) ketiga metode.</li>
    <li>Menilai perubahan average life riil.</li>
    <li>Menunjukkan bahwa dengan f=4%, selisih biaya riil makin menyempit dibanding nominal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah inflasi positif, setiap pembayaran yang ditunda dibayar dengan rupiah yang lebih murah daya belinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total_Riil = sum_{t=1}^n R_t / (1 + f)^t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn, inflasi f=4%: Total nominal pokok tetap (Rp124.000.000,00), angsuran tetap (Rp125.228.227,28), bullet (Rp140.000.000,00). Namun nilai riilnya: PT=Rp110.963.553,38, AT=Rp111.498.763,74, IO=Rp117.807.289,32. Latihan: bandingkan rasio selisih riil vs nominal.</p>

  <h4>Batas Cakupan</h4>
  <p>Inflasi diperlakukan sebagai laju tunggal f.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung perbandingan Bab 5A dan 10A. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan tabel nominal dan menyimpulkan dampak inflasi sama besar bagi semua metode.</p>

  </details>

  <details>
  <summary><h3>E. Efek risiko inflasi tak terduga (unexpected inflation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis transfer kekayaan antara kreditur dan debitur ketika inflasi aktual f_aktual menyimpang dari proyeksi f_ekspektasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat f_aktual > f_ekspektasi, debitur bunga tetap diuntungkan.</li>
    <li>Saat f_aktual < f_ekspektasi (disinflasi/deflasi), beban riil debitur melonjak.</li>
    <li>Alasan kreditur memakai bunga mengambang pada era inflasi bergejolak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pinjaman suku bunga tetap mengandung risiko inflasi bagi kreditur; suku bunga mengambang memindahkan risiko tersebut kembali ke debitur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih suku bunga riil eks-post: r_aktual = (1+i)/(1+f_aktual) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman bunga tetap 8%/thn: jika inflasi aktual naik dari 3% ke 6%, suku bunga riil yang diterima bank jatuh dari 4,85% menjadi 1,89%. Sebaliknya jika deflasi -2%, beban riil debitur melonjak menjadi 10,20%. Latihan: hitung perubahan nilai riil B_5 pada bullet Rp100.000.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis makroekonomi bank sentral berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kaitan Bab 6 (floating rate) dengan Bab 16. Sumber: Kellison (2009), Bab 9 bagian 9.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan utang tetap selalu berisiko rendah pada lingkungan deflasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Metode Pelunasan (Hybrid Amortization)</h2></summary>

<p><strong>Catatan:</strong> Membahas perancangan struktur pelunasan hibrida yang menggabungkan bunga saja, angsuran tetap, pokok tetap, dan pelunasan akhir sebagian (partial balloon). Rujukan utama: Broverman (2017), Bab 3 bagian 3.1; Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <details>
  <summary><h3>A. Skema dua fase: bunga saja di awal lalu angsuran tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun jadwal dua fase (IO selama k periode diikuti amortisasi selama n - k periode) dan menghitung total bunganya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (t=1..k): R_t = i L, saldo tetap L.</li>
    <li>Fase 2 (t=k+1..n): R = L / a_{n-k}|i.</li>
    <li>Membandingkan total bunga hibrida di antara AT penuh dan bullet penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pinjaman hibrida dua fase menunda dimulainya amortisasi pokok selama k periode tanpa memperpanjang tanggal jatuh tempo akhir n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Int_hibrida = k * i * L + [(n - k) * (L / a_{n-k}|i) - L].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn (2 thn IO + 3 thn anuitas): thn 1-2 bayar Rp8.000.000,00, thn 3-5 bayar Rp38.803.351,40. Total bunga = Rp32.410.054,21 (terletak tepat di antara Rp25.228.227,28 dan Rp40.000.000,00!). Latihan: uji bila IO diperpanjang jadi 3 thn + 2 thn anuitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kapitalisasi bunga (masa tenggang tanpa bayar bunga).</p>

  <h4>Keterkaitan</h4>
  <p>Pengembangan dari grace period dasar Buku 10 Bab 7. Sumber: Broverman (2017), Bab 3 bagian 3.1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi amortisasi fase 2 dengan n alih-alih sisa tenor (n - k).</p>

  </details>

  <details>
  <summary><h3>B. Amortisasi sebagian disertai pelunasan akhir (amortizing + balloon)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung angsuran menggunakan jadwal amortisasi panjang N (10 thn) namun melunasi sisa saldo sebagai balloon di tahun ke-n (5 thn).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan cicilan R memakai N panjang: R = L / a_N|i.</li>
    <li>Nilai balloon pada t = n: B_n = R * a_{N-n}|i.</li>
    <li>Penggunaan praktis pada kredit komersial properti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pinjaman semi-amortisasi menghitung cicilan bulanan seolah berjangka N, tetapi mewajibkan pelunasan sisa pokok B_n pada jatuh tempo n < N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R = L / a_N|i; Balloon_n = R * a_{N-n}|i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, diangsur jadwal N=10 thn namun jatuh tempo n=5 thn: R = Rp14.902.948,87/thn, balloon di t=5 = Rp59.503.153,53. Latihan: hitung total bunga selama 5 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelunasan balloon akibat pembulatan logaritma sudah dibahas di Buku 06 Bab 7 dan Buku 10 Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung risiko jatuh tempo Bab 4B. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung balloon dengan mengurangkan n*R dari L tanpa memasukkan efek bunga.</p>

  </details>

  <details>
  <summary><h3>C. Skema bertingkat naik (step-up) dan bertingkat turun (step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan besar angsuran dasar R saat pembayaran pada blok tahun kedua adalah kelipatan c dari blok pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun persamaan nilai sekarang dua segmen anuitas.</li>
    <li>Memecahkan R untuk k periode pertama dan c*R untuk sisanya.</li>
    <li>Pemeriksaan apakah terjadi amortisasi negatif pada blok awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada amortisasi bertingkat, angsuran berubah secara diskret antar-blok waktu sesuai proyeksi pertumbuhan pendapatan debitur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L = R * [a_k|i + c * v^k * a_{n-k}|i].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn: angsuran thn 1-2 adalah R, thn 3-5 adalah 1,5R. Faktor = 5,097433. Diperoleh R = Rp19.617.718,61 dan 1,5R = Rp29.426.577,92. Latihan: cek saldo akhir tahun 1 dan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pertumbuhan kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan rumus anuitas bertahap Buku 06 Bab 9. Sumber: Kellison (2009), Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor diskonto v^k pada segmen anuitas kedua.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan pokok tetap di awal lalu pindah ke angsuran tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang peralihan metode di tengah tenor dari pokok tetap menuju angsuran tetap untuk menekan total bunga sekaligus menstabilkan sisa cicilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (t=1..k): potong pokok agresif dengan P tetap.</li>
    <li>Fase 2 (t=k+1..n): sisa saldo B_k diamortisasi dengan angsuran tetap.</li>
    <li>Membandingkan total bunga terhadap metode tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transisi metode di titik k menurunkan saldo pokok lebih cepat di awal, lalu memberi kepastian angsuran tetap untuk sisa tenor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_k = L - k*P_fase1; lalu R_fase2 = B_k / a_{n-k}|i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=Rp100.000.000,00, i=8%, n=5 thn: thn 1-2 pokok tetap Rp25.000.000,00/thn (B_2=Rp50.000.000,00). Thn 3-5 pindah angsuran tetap: R = Rp19.401.675,70/thn. Total bunga jauh lebih rendah dari angsuran tetap penuh! Latihan: hitung total bunga eksaknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk skema kontrak yang memperbolehkan peralihan tanpa denda.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan opsi restrukturisasi di Bab 18. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan B_k dari jadwal angsuran tetap alih-alih sisa pokok riil pasca-fase 1.</p>

  </details>

  <details>
  <summary><h3>E. Audit keseimbangan nilai sekarang skema hibrida sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa setiap skema gabungan yang dirancang benar-benar melunasi pokok L tepat ke nol pada periode n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian rekursif B_0 -> B_1 -> ... -> B_n = 0.</li>
    <li>Pengujian PV(R_1..R_n) = L pada tingkat i.</li>
    <li>Membandingkan efisiensi bunga dan puncak kas dengan tiga metode dasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi ganda (rekursif saldo dan diskonto PV) memastikan rancangan hibrida bebas kesalahan matematis sebelum diajukan ke kreditur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa |B_n| < Rp1,00 dan |PV(R) - L| < Rp1,00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji skema hibrida Bab 17A (thn 1-2: Rp8.000.000,00; thn 3-5: Rp38.803.351,40): hitung PV = Rp100.000.000,00, tepat sama dengan Rp100.000.000,00. Latihan: uji PV skema bertingkat Bab 17C.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji numerik standar tanpa pajak.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek validasi sebelum kajian kasus Bab 18. Sumber: Kellison (2009), Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi tahun transisi tanpa memeriksa saldo penutup B_n.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu Restrukturisasi Kredit</h2></summary>

<p><strong>Catatan:</strong> Kajian kasus ujung ke ujung untuk menyelamatkan pinjaman usaha Rp500.000.000,00 yang mengalami penurunan arus kas pada bulan ke-24 dengan membandingkan tiga paket restrukturisasi. Rujukan utama: Broverman (2017), Bab 3 bagian 3.1-3.2; Chan & Tse (2022), Bab 4.</p>

  <details>
  <summary><h3>A. Profil pinjaman awal dan posisi saldo saat krisis (t = 24)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan baseline kontrak awal sebelum restrukturisasi dan menghitung saldo pokok tertunggak B_24 serta total bunga yang sudah dibayar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok L = Rp500.000.000,00, bunga 1%/bln (j_12=12%), tenor 60 bln.</li>
    <li>Cicilan awal R_awal dan sisa saldo B_24.</li>
    <li>Kendala arus kas baru debitur pasca-krisis: maks Rp7.500.000,00/bln.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik baseline restrukturisasi adalah saldo pokok bersih B_k tepat pada saat modifikasi kontrak disepakati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_awal = L / a_60|0,01; B_24 = R_awal * a_36|0,01.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R_awal = Rp11.122.223,84/bln. Setelah 24 bulan membayar tepat waktu, sisa saldo B_24 = Rp334.862.410,36. Total kas yang sudah dibayar = Rp266.933.372,22, pokok lunas = Rp165.137.589,64, bunga terbayar = Rp101.795.782,58. Latihan: hitung rasio B_24/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan tunggakan denda keterlambatan sebelum t=24.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 7D dan 8A. Sumber: Broverman (2017), Bab 3 bagian 3.1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pokok awal Rp500.000.000,00 untuk menghitung opsi restrukturisasi alih-alih B_24.</p>

  </details>

  <details>
  <summary><h3>B. Opsi A: perpanjangan tenor menjadi 60 bulan tanpa potongan bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung cicilan baru, tambahan total bunga, dan nilai sekarang bagi bank bila suku bunga tetap 1%/bln namun tenor sisa diperpanjang dari 36 ke 60 bulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_A = B_24 / a_60|0,01.</li>
    <li>Uji kelayakan terhadap batas arus kas Rp7.500.000,00/bln.</li>
    <li>Evaluasi kenaikan total beban bunga nominal akibat perpanjangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perpanjangan tenor (term extension) menurunkan cicilan bulanan segera namun memperbesar total bunga nominal sepanjang sisa kontrak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_A = B_24 / a_60|0,01; Int_A = 60 * R_A - B_24.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R_A = Rp7.448.829,37/bln (lulus batas Rp7.500.000,00!). Total bunga sisa = Rp112.067.351,77 dibanding sisa bunga kontrak awal Rp65.537.647,97. Kenaikan bunga nominal = Rp46.529.703,81. Latihan: cek PV opsi A bagi bank pada diskonto 1%/bln (tetap tepat B_24).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi biaya administrasi restrukturisasi nol.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 2D dan 6B. Sumber: Chan & Tse (2022), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perpanjangan tenor di suku bunga tetap mengurangi nilai ekonomi (PV) yang diterima bank.</p>

  </details>

  <details>
  <summary><h3>C. Opsi B: penurunan suku bunga menjadi 0,75%/bln dengan tenor tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung cicilan baru, penghematan bagi debitur, serta kerugian nilai sekarang (haircut implisit) bagi bank saat bunga diturunkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_B = B_24 / a_36|0,0075.</li>
    <li>Uji kelayakan terhadap batas Rp7.500.000,00/bln.</li>
    <li>Hitung PV arus kas baru bagi bank pada biaya dana 1%/bln.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan suku bunga (rate concession) secara langsung memindahkan nilai ekonomi dari kreditur ke debitur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_B = B_24 / a_36|0,0075; PV_bank = R_B * a_36|0,01.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R_B = Rp10.648.535,13/bln (MASIH melanggar batas Rp7.500.000,00!). Total bunga sisa = Rp48.484.854,22. Kerugian PV bank pada diskonto 1%/bln = Rp14.261.585,37. Latihan: hitung penurunan bunga minimum agar R_B <= Rp7.500.000,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas restrukturisasi potongan pokok (principal haircut).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 10C. Sumber: Broverman (2017), Bab 3 bagian 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penurunan bunga ke 0,75%/bln saja cukup tanpa memeriksa batas likuiditas bulanan.</p>

  </details>

  <details>
  <summary><h3>D. Opsi C: hibrida 6 bulan bunga saja lalu 42 bulan amortisasi (1%/bln)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi paket pemulihan sementara (grace period bunga saja 6 bulan) diikuti amortisasi 42 bulan pada suku bunga kontrak awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bulan 25-30: bayar bunga saja I = 1% * B_24.</li>
    <li>Bulan 31-72: amortisasi penuh dengan R_C = B_24 / a_42|0,01.</li>
    <li>Evaluasi ruang napas awal dan lonjakan cicilan bulan ke-31.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket hibrida IO sementara memberikan ruang pemulihan kas segera namun menggeser tekanan cicilan ke fase pasca-pemulihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_grace = 0,01 * B_24; R_C = B_24 / a_42|0,01.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bulan 25-30 bayar bunga saja Rp3.348.624,10/bln (sangat ringan!). Bulan 31-72 naik ke R_C = Rp9.803.306,70/bln (lebih tinggi dari batas krisis saat ini, membutuhkan pemulihan omzet). Total bunga sisa = Rp96.968.215,62. Latihan: cek PV bagi bank pada 1%/bln.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan usaha pulih setelah 6 bulan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 17A. Sumber: Vaaler, Harper, & Daniel (2019), Bab 5 bagian 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan total bunga 6 bulan fase awal ke dalam perhitungan total bunga paket.</p>

  </details>

  <details>
  <summary><h3>E. Matriks rekomendasi akhir bagi debitur dan kreditur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum keempat opsi (Baseline, Opsi A, Opsi B, Opsi C) dalam satu tabel keputusan kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan R_awal, R_puncak, total bunga sisa, dan PV bagi bank.</li>
    <li>Rekomendasi bersyarat untuk krisis berkepanjangan vs sementara.</li>
    <li>Checklist audit akhir sebelum menandatangani addendum kredit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Negosiasi restrukturisasi terbaik menyeimbangkan kemampuan bayar debitur dengan pelestarian nilai ekonomi (PV) kreditur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan semua metrik di atas satu basis saldo awal yang sama: B_24.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Opsi A (perpanjang ke 60 bln, R=Rp7.448.829,37) lulus kendala likuiditas sekarang tanpa haircut PV bagi bank. Opsi C (Rp3.348.624,10 lalu Rp9.803.306,70) optimal bila krisis hanya 6 bulan. Opsi B (Rp10.648.535,13) tetap tidak terjangkau tanpa tambahan perpanjangan tenor. Latihan: rancang Opsi D (kombinasi tenor 48 bln dan bunga 0,75%/bln).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh materi Buku 11; topik sinking fund dan penyusutan dilanjutkan ke Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis penuh Bab 1 sampai Bab 17. Sumber: Kellison (2009), Bab 6; Broverman (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui addendum restrukturisasi tanpa memverifikasi ulang saldo pokok B_24 dan PV arus kas baru.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed., Chapter 3: Loan Repayment, Sections 3.1-3.4). New Hartford, CT: ACTEX Learning. ISBN 978-1-63588-221-6.</li>
  <li>Chan, W.-S., &amp; Tse, Y.-K. (2022). <em>Financial Mathematics for Actuaries</em> (3rd ed.). Singapore: World Scientific Publishing. ISBN 978-981-124-327-1.</li>
  <li>Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed., Chapter 6: Amortization Schedules and Sinking Funds). New York: McGraw-Hill. ISBN 978-0-07-127627-6.</li>
  <li>Vaaler, L. J. F., Harper, S. K., &amp; Daniel, J. W. (2019). <em>Mathematical Interest Theory</em> (3rd ed., Chapter 5: Loan Repayment, Section 5.2). Providence, RI: AMS/MAA Press. ISBN 978-1-4704-4393-1.</li>
</ul>
