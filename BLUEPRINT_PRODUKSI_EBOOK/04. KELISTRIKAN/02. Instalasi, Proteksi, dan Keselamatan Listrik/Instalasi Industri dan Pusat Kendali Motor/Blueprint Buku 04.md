<h1>Proteksi Motor: Overload, Thermal, dan Electronic</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Overload relay (thermal bimetal); electronic overload (adjustable); phase failure protection; ground fault; IEC 60947-4-1. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>

<p><strong>Sumber Utama:</strong> <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>; <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>; <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>; <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>; <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>; <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>

<details>
<summary><h2>Bab 1: Fundamental Proteksi Motor AC dan Karakteristik Termal</h2></summary>
<p><strong>Catatan:</strong> Klasifikasi gangguan motor AC, model pemanasan-pendinginan belitan, serta batas ketahanan termal isolasi.</p>
  <details>
  <summary><h3>A. Statistik dan Taksonomi Kegagalan Motor Induksi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan proporsi gangguan bantalan, stator, rotor, dan kegagalan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan penyebab kegagalan utama motor induksi tiga fasa dan mengaitkannya dengan perangkat proteksi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Data survei keandalan industri IEEE C37.96 menunjukkan mayoritas kegagalan motor berasal dari bantalan (sekitar 40-50%), kerusakan isolasi belitan stator akibat panas berlebih atau hubung singkat fasa-tanah (30-40%), serta gangguan rotor dan suplai daya (10-15%). Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>F_bantalan: proporsi kegagalan mekanis bantalan (%). F_stator: proporsi kegagalan belitan stator (%). F_lain: gangguan rotor, ketidakseimbangan, dan faktor lingkungan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total_insiden = N_bantalan + N_stator + N_lain; MTBF = Total_jam_operasi / Total_insiden.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pabrik kertas mencatat 20 kegagalan motor dalam setahun (9 bantalan, 7 belitan stator, 4 rotor/suplai) pada total 160.000 jam operasi populasi motor, sehingga pangsa gangguan stator = (7 / 20) x 100% = 35% dan MTBF populasi = 160.000 / 20 = 8.000 jam. Latihan: hitung persentase kegagalan stator dan MTBF untuk pabrik semen dengan 25 kegagalan motor (11 bantalan, 9 stator, 5 lainnya) dalam 250.000 jam operasi.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1A (Statistik dan Taksonomi Kegagalan Motor Induksi): Berfokus pada fundamental proteksi motor AC dan karakteristik termal; standar IEC 60947-4-1 dan kelas trip dibahas di Bab 2. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penentuan prioritas lapis proteksi overload, phase loss, dan ground fault pada Bab 2–12.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua trip motor disebabkan oleh beban lebih mekanis semata tanpa memeriksa kegagalan fasa atau kondisi bantalan.</p>
  </details>
  <details>
  <summary><h3>B. Model Termal Satu Konstanta Waktu (Pemanasan &amp; Pendinginan)</h3></summary>
  <p><strong>Catatan:</strong> Persamaan eksponensial kenaikan suhu belitan saat beban lebih dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodelkan kenaikan suhu belitan motor terhadap waktu menggunakan konstanta waktu termal tau.</p>
  <h4>Poin bahasan</h4><p>Kapasitas termal motor yang besar menyebabkan suhu belitan naik mengikuti kurva eksponensial orde satu saat dialiri arus lebih I melebihi I_n. Saat motor berhenti atau beban turun, pendinginan berlangsung lebih lambat (tau_cool biasanya 2–4 kali tau_heat pada motor berpendingin kipas poros). Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>theta(t): kenaikan suhu terhadap suhu lingkungan (K). theta_inf: kenaikan suhu tunak pada arus I (K). tau_h: konstanta waktu pemanasan (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>theta(t) = theta_inf x (1 - e^(-t / tau_h)) dengan theta_inf = theta_n x (I / I_n)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor dengan kenaikan suhu nominal theta_n = 80 K dan tau_h = 20 menit diberi arus 1,25 x I_n (theta_inf = 80 x 1,25^2 = 125 K); setelah t = 20 menit dari kondisi dingin, theta(20) = 125 x (1 - e^-1) = 125 x 0,632 = 79,0 K. Latihan: hitung theta(15) untuk motor dengan theta_n = 75 K, tau_h = 15 menit, dan arus beban lebih 1,2 x I_n dari kondisi dingin.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1B (Model Termal Satu Konstanta Waktu (Pemanasan &amp; Pendinginan)): Berfokus pada fundamental proteksi motor AC dan karakteristik termal; standar IEC 60947-4-1 dan kelas trip dibahas di Bab 2. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis memori termal pada relai overload elektronik di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan suhu belitan berbanding lurus dengan arus (linier) padahal rugi tembaga I^2R bersifat kuadratik.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Isolasi Belitan dan Aturan Umur Separuh (10 °C Rule)</h3></summary>
  <p><strong>Catatan:</strong> Hubungan suhu titik panas isolasi IEC 60034-1 terhadap sisa umur pakai stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penurunan umur isolasi belitan akibat operasi kontinu di atas batas suhu kelas isolasinya.</p>
  <h4>Poin bahasan</h4><p>Standar IEC 60034-1 membatasi suhu titik panas (hot-spot) belitan Kelas B (130 °C), Kelas F (155 °C), dan Kelas H (180 °C). Berdasarkan hukum Arrhenius (aturan praktis Montsinger), setiap kenaikan 10 °C di atas batas kelas memangkas umur isolasi menjadi separuhnya. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L_aktual: estimasi umur isolasi (jam). L_nominal: umur desain pada suhu batas (umumnya 20.000 jam). delta_T: kelebihan suhu terhadap batas kelas (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_aktual = L_nominal x 2^(-delta_T / 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor Kelas F (batas 155 °C, L_nominal = 20.000 jam) dioperasikan kontinu pada suhu hot-spot 175 °C (delta_T = +20 °C), sehingga L_aktual = 20.000 x 2^(-20/10) = 20.000 / 4 = 5.000 jam (seperempat umur desain). Latihan: hitung estimasi L_aktual jika motor Kelas B (batas 130 °C, L_nominal = 20.000 jam) bekerja terus-menerus pada suhu 145 °C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1C (Kelas Isolasi Belitan dan Aturan Umur Separuh (10 °C Rule)): Berfokus pada fundamental proteksi motor AC dan karakteristik termal; standar IEC 60947-4-1 dan kelas trip dibahas di Bab 2. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urgensi penyetelan arus overload tepat 1,0 x FLA dan penggunaan sensor PTC pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan overload 15–20% secara permanen pada motor Kelas F tanpa memantau suhu aktual belitan.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Kerusakan Termal Stator/Rotor dan Limit I²t</h3></summary>
  <p><strong>Catatan:</strong> Batas aman saat motor mengalami locked rotor, start berat, dan beban lebih berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca batas ketahanan termal I^2t stator dan rotor untuk menempatkan kurva trip relai di bawah kurva kerusakan.</p>
  <h4>Poin bahasan</h4><p>Kurva proteksi motor harus selalu berada di sebelah kiri/bawah kurva batas kerusakan termal (thermal damage curve) dan di sebelah kanan/atas kurva arus asut (starting curve). Pada rotor sangkar tupai berkapasitas besar, pemanasan rotor sering lebih membatasi saat kondisi locked rotor dibanding stator. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_LR: arus rotor terkunci (pu atau A). t_LR_panas: waktu maksimum aman rotor terkunci dari kondisi panas (s). t_LR_dingin: dari kondisi dingin (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas energi termal konstan: I_LR^2 x t_LR = K_damage; syarat koordinasi: t_trip(I) ≤ 0,85 x t_LR(I).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 75 kW memiliki arus rotor terkunci I_LR = 6,5 x FLA dan waktu aman kondisi panas t_LR_panas = 14 detik, sehingga konstanta batas K_damage = 6,5^2 x 14 = 591,5 pu^2·s; relai wajib trip maksimum pada t_trip ≤ 0,85 x 14 = 11,9 detik. Latihan: hitung K_damage dan batas waktu trip relai untuk motor dengan I_LR = 6,0 x FLA dan t_LR_panas = 18 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1D (Kurva Kerusakan Termal Stator/Rotor dan Limit I²t): Berfokus pada fundamental proteksi motor AC dan karakteristik termal; standar IEC 60947-4-1 dan kelas trip dibahas di Bab 2. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan Trip Class 10, 20, atau 30 sesuai IEC 60947-4-1 pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih Trip Class 30 hanya untuk menghindari nuisance trip saat start tanpa memverifikasi apakah waktu aman rotor terkunci mencukupi.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Service Factor (SF) dan Altitude terhadap Batas Arus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perlakuan SF = 1,0 vs SF = 1,15 serta derating ketinggian lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyesuaikan setelan arus kerja maksimum motor berdasarkan Service Factor NEMA/IEC dan ketinggian di atas permukaan laut.</p>
  <h4>Poin bahasan</h4><p>Motor dengan Service Factor SF = 1,15 mampu memikul beban lebih kontinu 15% dengan kenaikan suhu di atas nominal, namun penyetelan ideal relai proteksi tetap dianjurkan pada 1,0 x FLA untuk menjaga umur isolasi maksimal (dan tidak pernah melebihi batas 115%–125% sesuai standar). Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>SF: faktor layanan pada nameplate. H: ketinggian instalasi (mdpl). k_alt: faktor derating ketinggian di atas 1.000 mdpl.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_max_SF = SF x I_FLA; k_alt = 1 - 0,01 x ((H - 1.000) / 100) untuk H &gt; 1.000 mdpl.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor dengan I_FLA = 50 A dan SF = 1,15 dipasang pada ketinggian H = 2.000 mdpl, maka k_alt = 1 - 0,01 x (1.000 / 100) = 0,90 sehingga arus nominal terderating I_FLA_eff = 50 x 0,90 = 45,0 A (dan batas absolut pada SF 1,15 = 45 x 1,15 = 51,75 A). Latihan: hitung I_FLA_eff untuk motor 80 A yang dipasang pada ketinggian 1.800 mdpl.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1E (Pengaruh Service Factor (SF) dan Altitude terhadap Batas Arus): Berfokus pada fundamental proteksi motor AC dan karakteristik termal; standar IEC 60947-4-1 dan kelas trip dibahas di Bab 2. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Dipakai bersama faktor kompensasi suhu ambien panel pada Bab 4 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel relai di 125% FLA pada motor SF = 1,0 yang membuat belitan cepat mengalami degradasi termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Standar IEC 60947-4-1 dan Kelas Trip Relai Overload</h2></summary>
<p><strong>Catatan:</strong> Persyaratan uji trip/non-trip, definisi Kelas Trip 10A/10/20/30, serta koordinasi Tipe 1 dan Tipe 2.</p>
  <details>
  <summary><h3>A. Definisi dan Batas Uji IEC 60947-4-1 untuk Trip Class</h3></summary>
  <p><strong>Catatan:</strong> Titik uji wajib 1,05x, 1,2x, 1,5x, dan 7,2x arus setelan I_r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kinerja relai beban lebih berdasarkan empat titik uji standar IEC 60947-4-1.</p>
  <h4>Poin bahasan</h4><p>Menurut IEC 60947-4-1, seluruh kelas trip harus TIDAK trip dalam 2 jam pada 1,05 x I_r (mulai dari kondisi dingin), namun WAJIB trip dalam kurang dari 2 jam pada 1,2 x I_r (mulai dari kondisi hangat). Pengujian 1,5 x I_r dan 7,2 x I_r membedakan Kelas 10A, 10, 20, dan 30. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_r: arus setelan relai (A). t_p(1,5): batas waktu trip maksimum dari kondisi hangat pada 1,5 x I_r. t_p(7,2): rentang waktu trip dari kondisi dingin pada 7,2 x I_r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelas 10: 4 s &lt; t_p(7,2) ≤ 10 s; Kelas 20: 6 s &lt; t_p(7,2) ≤ 20 s; Kelas 30: 9 s &lt; t_p(7,2) ≤ 30 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor dengan I_FLA = 40 A diproteksi relai Kelas 10 (I_r = 40 A); ambang tak-trip 2 jam = 1,05 x 40 = 42,0 A, ambang wajib trip 2 jam = 1,2 x 40 = 48,0 A, dan saat uji 7,2 x 40 = 288 A relai harus trip di antara 4 hingga 10 detik. Latihan: tentukan ambang arus 1,05x, 1,2x, dan 7,2x I_r untuk relai Kelas 20 yang disetel pada I_r = 65 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2A (Definisi dan Batas Uji IEC 60947-4-1 untuk Trip Class): Berfokus pada standar IEC 60947-4-1 serta kelas trip 10A/10/20/30; konstruksi relai bimetal dibahas di Bab 3. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung saat pengujian injeksi arus sekunder di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira relai Kelas 10 berarti trip tepat pada 10 detik di semua level arus beban lebih.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Trip Class 10A, 10, 20, dan 30</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan kelas trip terhadap inersia beban dan waktu asut motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kelas trip yang sesuai antara start normal, start sedang, dan start berat berinersia tinggi.</p>
  <h4>Poin bahasan</h4><p>Kelas 10A (t_p 2–10 s pada 7,2x) dipakai untuk motor submersible dan pompa kecil. Kelas 10 (4–10 s) umum di standar IEC untuk motor umum. Kelas 20 (6–20 s) umum untuk pompa besar dan kipas sedang (sering menjadi standar NEMA). Kelas 30 (9–30 s) khusus untuk beban inersia sangat tinggi seperti crusher atau sentrifugal berat. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_start: waktu akselerasi motor dari diam hingga kecepatan penuh (s). k_inersia: rasio momen inersia beban terhadap rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat awal pemilihan: t_start &lt; t_p_min(kelas) pada arus asut aktual I_start.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah blower industri memiliki I_start = 6,5 x FLA dan membutuhkan waktu start t_start = 13 detik; Kelas 10 (maks 10 s pada 7,2x) akan memicu trip palsu, sedangkan Kelas 20 (t_trip pada 6,5x sekitar 16–22 s) mampu menampung akselerasi dengan aman asalkan t_LR_panas ≥ 25 detik. Latihan: pilih Trip Class yang tepat untuk motor pompa air dengan t_start = 4,5 detik dan motor crusher dengan t_start = 19 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2B (Perbandingan Trip Class 10A, 10, 20, dan 30): Berfokus pada standar IEC 60947-4-1 serta kelas trip 10A/10/20/30; konstruksi relai bimetal dibahas di Bab 3. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan karakteristik termal motor dari Bab 1 dengan pilihan produk bimetal/elektronik di Bab 3–6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan relai Kelas 20 standar NEMA untuk motor submersible IEC yang hanya tahan beberapa detik saat rotor terkunci.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Uji Panas vs Dingin (Hot vs Cold Curve)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan waktu trip saat motor baru menyala dibanding setelah beroperasi tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengestimasi pengurangan waktu trip pada kondisi hangat dibanding kondisi dingin akibat akumulasi panas awal.</p>
  <h4>Poin bahasan</h4><p>Pada kondisi dingin (cold state), belitan dan bimetal masih berada pada suhu ruang sehingga waktu trip paling panjang. Setelah beroperasi kontinu pada arus nominal I_r (hot state), waktu trip pada arus gangguan yang sama dapat menyusut menjadi sekitar 30–50% dari waktu kondisi dingin. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_cold: waktu trip dari suhu ambien (s). t_hot: waktu trip dari kondisi beban penuh tunak (s). r_hc: rasio t_hot / t_cold.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_hot ≈ r_hc x t_cold dengan r_hc tipikal 0,35 sampai 0,50 pada arus ≥ 4 x I_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: relai overload Kelas 20 trip dalam t_cold = 18 detik pada arus 6 x I_r; bila gangguan yang sama terjadi segera setelah motor beroperasi penuh selama 3 jam (r_hc = 0,40), waktu trip menyusut menjadi t_hot = 0,40 x 18 = 7,2 detik. Latihan: hitung perkiraan t_hot jika t_cold = 9,5 detik pada arus 7,2 x I_r dan r_hc = 0,38.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2C (Karakteristik Uji Panas vs Dingin (Hot vs Cold Curve)): Berfokus pada standar IEC 60947-4-1 serta kelas trip 10A/10/20/30; konstruksi relai bimetal dibahas di Bab 3. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penting saat mengevaluasi frekuensi start berulang (hot restarts) pada Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kurva dingin saat merancang aplikasi start-stop berulang dalam satu jam.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Kegagalan Fasa (Phase-Loss Sensitivity) IEC</h3></summary>
  <p><strong>Catatan:</strong> Persyaratan uji dua fasa berarus dan satu fasa putus pada IEC 60947-4-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan syarat trip relai dengan sensitivitas kegagalan fasa versus tanpa sensitivitas tersebut.</p>
  <h4>Poin bahasan</h4><p>IEC 60947-4-1 mewajibkan relai dengan phase-loss sensitivity untuk TIDAK trip pada 1,0 x I_r di dua fasa (satu fasa 0 A) dalam 2 jam, tetapi WAJIB trip dalam kurang dari 2 jam apabila arus pada dua fasa yang tersisa mencapai 1,15 x I_r (jauh lebih cepat dibanding syarat standar 1,2 x I_r tiga fasa). Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_2ph: arus pada dua fasa sehat saat satu fasa terbuka (A). k_unb: rasio kenaikan arus saluran saat kehilangan satu fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan arus fasa sehat saat 1 fasa putus pada beban penuh: I_2ph ≈ √3 x I_load = 1,732 x I_load.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 30 kW (I_FLA = 56 A) sedang memikul beban 70% (I_load = 39,2 A) ketika satu sekring putus; arus pada dua fasa tersisa melonjak menjadi I_2ph ≈ 1,732 x 39,2 = 67,9 A (121% FLA), yang segera melampaui ambang trip sensitif 1,15 x 56 = 64,4 A. Latihan: hitung I_2ph untuk motor dengan I_FLA = 90 A yang bekerja pada beban 65% saat satu fasa terbuka.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2D (Sensitivitas Kegagalan Fasa (Phase-Loss Sensitivity) IEC): Berfokus pada standar IEC 60947-4-1 serta kelas trip 10A/10/20/30; konstruksi relai bimetal dibahas di Bab 3. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Diuraikan mendalam mekanisme mekanis differential-bar dan elektronik pada Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai relai overload murah tanpa mekanisme diferensial pada motor terhubung delta yang sangat rentan terbakar saat beban parsial.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Hubung Singkat Tipe 1 dan Tipe 2 (IEC 60947-4-1)</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan mandiri relai beban lebih terhadap arus hubung singkat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan batas kerusakan yang diizinkan pada relai overload untuk koordinasi Tipe 1 dan Tipe 2.</p>
  <h4>Poin bahasan</h4><p>Relai overload tidak didesain memutus arus hubung singkat, melainkan wajib dilindungi perangkat SCPD (sekring/MCCB/MPCB). Pada koordinasi Tipe 1, relai boleh rusak asal tidak membahayakan personel; pada Tipe 2, relai harus tetap utuh dan karakteristik trip-nya tidak bergeser pasca-hubung singkat. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_q: arus hubung singkat bersyarat yang teruji bersama SCPD (kA). I_cu: kapasitas pemutusan SCPD (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keamanan instalasi: I_q_kombinasi ≥ I_sc_tersedia_panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: panel MCC memiliki arus hubung singkat prospektif I_sc = 22 kA pada 400 V; tabel pabrikan menyatakan kombinasi sekring gG 63 A + kontaktor + relai overload menghasilkan Tipe 2 hingga I_q = 50 kA, sehingga margin keamanan = 50 - 22 = 28 kA (aman). Latihan: evaluasi kecukupan kombinasi Tipe 2 ber-rating I_q = 35 kA pada panel dengan I_sc = 28 kA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2E (Koordinasi Hubung Singkat Tipe 1 dan Tipe 2 (IEC 60947-4-1)): Berfokus pada standar IEC 60947-4-1 serta kelas trip 10A/10/20/30; konstruksi relai bimetal dibahas di Bab 3. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan proteksi overload dengan koordinasi SCPD yang dibahas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan relai overload dan MCCB beda merek atau di luar tabel koordinasi pabrikan sehingga kehilangan jaminan Tipe 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Relai Overload Termal Bimetal: Konstruksi dan Prinsip Kerja</h2></summary>
<p><strong>Catatan:</strong> Mekanisme strip bimetal, pemanasan tak langsung, kontak bantu 95-96/97-98, dan mode reset.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Strip Bimetal dan Pemanasan Tak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Defleksi termal dua logam dengan koefisien muai berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung defleksi ujung strip bimetal akibat perbedaan koefisien muai termal dan kenaikan suhu dari elemen pemanas.</p>
  <h4>Poin bahasan</h4><p>Strip bimetal tersusun dari dua logam terikat (misalnya baja Invar bermuai rendah dan nikel-krom bermuai tinggi). Arus motor mengalir melalui kawat pemanas (heater coil) yang membungkus bimetal; panas proporsional I^2R membengkokkan strip hingga menggeser tuas trip mekanis. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_1, alpha_2: koefisien muai termal dua logam (1/K). L: panjang aktif strip (m). s: tebal total strip (m). delta_T: kenaikan suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Defleksi ujung (pendekatan kantilever): d ≈ (3 x (alpha_2 - alpha_1) x delta_T x L^2) / (4 x s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: strip bimetal panjang L = 25 mm (0,025 m), tebal s = 0,5 mm (0,0005 m), selisih muai (alpha_2 - alpha_1) = 1,4 x 10^-5 /K mengalami kenaikan suhu delta_T = 80 K; maka d ≈ (3 x 1,4e-5 x 80 x 0,025^2) / (4 x 0,0005) = 2,1e-6 / 0,002 = 0,00105 m = 1,05 mm. Latihan: hitung defleksi d jika panjang strip L = 30 mm, tebal s = 0,6 mm, selisih muai 1,5 x 10^-5 /K, dan delta_T = 70 K.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3A (Prinsip Kerja Strip Bimetal dan Pemanasan Tak Langsung): Berfokus pada konstruksi dan prinsip kerja relai overload termal bimetal; kompensasi suhu ambien dibahas di Bab 4. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penggerak mekanisme diferensial phase-loss pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel berpenampang terlalu kecil pada terminal relai yang menambah panas konduksi liar ke strip bimetal.</p>
  </details>
  <details>
  <summary><h3>B. Daya Hilang (Power Loss) per Fasa dan Efek Pemanasan Panel</h3></summary>
  <p><strong>Catatan:</strong> Estimasi rugi daya panas dari elemen heater bimetal di dalam panel MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rugi daya termal relai overload bimetal untuk perhitungan kebutuhan pendinginan panel.</p>
  <h4>Poin bahasan</h4><p>Setiap kutub bimetal memiliki resistansi pemanas kecil yang menghasilkan rugi daya kontinu (umumnya 1,5 sampai 3,5 W per fasa pada beban penuh). Dalam panel berisi puluhan starter motor, akumulasi panas relai overload harus dijumlahkan bersama panas kontaktor dan kabel. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_pole: resistansi satu fasa heater (ohm). I_op: arus kerja motor (A). P_tot: total disipasi daya 3 kutub (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_tot = 3 x I_op^2 x R_pole.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: relai overload bimetal memiliki R_pole = 1,5 miliohm (0,0015 ohm) dan dilewati arus I_op = 32 A tiga fasa; maka rugi daya panasnya P_tot = 3 x 32^2 x 0,0015 = 4,61 W. Untuk 12 starter identik dalam satu lemari panel, total panas relai saja = 12 x 4,61 = 55,3 W. Latihan: hitung P_tot satu relai dan 10 starter identik untuk R_pole = 0,8 miliohm dan I_op = 50 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3B (Daya Hilang (Power Loss) per Fasa dan Efek Pemanasan Panel): Berfokus pada konstruksi dan prinsip kerja relai overload termal bimetal; kompensasi suhu ambien dibahas di Bab 4. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan terhadap rugi daya jauh lebih rendah pada relai elektronik (CT toroidal) di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panas kumulatif relai bimetal dalam panel tertutup rapat (IP54) yang memicu derating suhu lokal.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Kontak Bantu: NC 95-96 dan NO 97-98</h3></summary>
  <p><strong>Catatan:</strong> Pengkabelan rangkaian kendali trip dan lampu/alarm indikator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengintegrasikan kontak NC 95-96 ke jalur koil kontaktor dan NO 97-98 ke sistem peringatan operator/PLC.</p>
  <h4>Poin bahasan</h4><p>Sesuai standar penomoran IEC/EN 50012, kontak NC 95-96 memutus suplai koil kontaktor KM saat terjadi trip beban lebih, sedangkan kontak NO 97-98 menutup untuk menyalakan lampu indikator trip (kuning/merah) atau mengirim sinyal gangguan ke input digital PLC. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_th: arus termal kontak bantu (umumnya 5–6 A). AC-15: kategori pemutusan koil kontaktor induktif pada tegangan kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban koil: S_hold = V_ctrl x I_hold ≤ rating VA AC-15 kontak 95-96.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontak NC 95-96 ber-rating AC-15 = 2 A pada 230 V AC (460 VA) digunakan untuk mengendalikan koil kontaktor yang memiliki daya tarik sesaat S_inrush = 210 VA dan daya tahan S_hold = 22 VA; margin beban sesaat = (460 - 210) / 460 = 54,3% (sangat aman). Latihan: periksa apakah kontak 95-96 ber-rating 1,5 A pada 230 V AC cukup untuk koil besar dengan S_inrush = 390 VA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3C (Konfigurasi Kontak Bantu: NC 95-96 dan NO 97-98): Berfokus pada konstruksi dan prinsip kerja relai overload termal bimetal; kompensasi suhu ambien dibahas di Bab 4. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan rancang bangun tombol Test/Stop/Reset pada Subbab 3D dan logika PLC Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontak NO 97-98 secara terbalik atau memasang sekring kontrol lebih besar dari rating I_th kontak bantu.</p>
  </details>
  <details>
  <summary><h3>D. Mode Reset Manual vs Reset Otomatis serta Waktu Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan keselamatan mesin terhadap restart tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih mode Manual (H) atau Automatic (A) reset sesuai standar keselamatan mesin dan waktu pendinginan bimetal.</p>
  <h4>Poin bahasan</h4><p>Mode Manual Reset mewajibkan operator memeriksa penyebab trip sebelum menekan tombol reset, sedangkan mode Auto Reset hanya boleh dipakai pada sistem tanpa risiko cedera akibat restart tiba-tiba (seperti pompa tertutup atau kompresor jarak jauh dengan kontrol 2-kawat). Bimetal memerlukan waktu pendinginan 1–3 menit sebelum dapat direset. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_cool_relai: waktu pendinginan minimum strip bimetal pasca-trip (s). H/A: selektor Hand/Auto reset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tersedia untuk restart aman: t_delay_restart ≥ max(t_cool_relai, t_cool_motor_kritis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: setelah trip beban lebih pada 1,5 x I_r, relai bimetal membutuhkan t_cool_relai = 120 detik untuk kembali ke posisi netral, sementara motor pompa besar butuh waktu pendinginan minimal 300 detik untuk menghindari overheat; maka jeda aman restart harus ≥ 300 detik (diatur timer interlock PLC atau prosedur SOP). Latihan: tentukan waktu jeda restart minimum jika t_cool_relai = 90 detik dan t_cool_motor_kritis = 420 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3D (Mode Reset Manual vs Reset Otomatis serta Waktu Pendinginan): Berfokus pada konstruksi dan prinsip kerja relai overload termal bimetal; kompensasi suhu ambien dibahas di Bab 4. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan keselamatan kerja dan prosedur LOTO sebelum reset pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyetel mode Auto Reset pada konveyor atau mesin pemotong tanpa interlock penahan start yang dapat mencelakakan teknisi.</p>
  </details>
  <details>
  <summary><h3>E. Batas Pemakaian Pemasangan Langsung vs Dudukan Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Close-coupled mounting pada kontaktor vs separate DIN-rail mounting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi pengaruh getaran mekanis dan konduksi panas pada pilihan pemasangan langsung versus dudukan terpisah.</p>
  <h4>Poin bahasan</h4><p>Pemasangan langsung (close-coupled) ke terminal T1-T2-T3 kontaktor menghemat ruang panel dan kabel penghubung, namun mentransfer panas kontak kontaktor ke elemen bimetal. Pada motor besar atau arus tinggi dengan kabel fleksibel panjang, dudukan terpisah (separate base mounting) memudahkan pemeliharaan dan mengurangi stres termal silang. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_T_konduksi: kenaikan suhu ekstra di terminal atas relai akibat disipasi kontak kontaktor (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan suhu efektif bimetal: T_eff = T_panel + delta_T_konduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada panel MCC bersuhu ambien T_panel = 42 °C, pemasangan close-coupled di bawah kontaktor berbeban penuh menambah delta_T_konduksi = 8 °C sehingga suhu lingkungan lokal terminal relai mencapai T_eff = 42 + 8 = 50 °C (harus dipastikan dalam rentang kompensasi relai -25 °C sampai +55 °C). Latihan: hitung T_eff jika T_panel = 48 °C dan delta_T_konduksi = 9 °C lalu bandingkan terhadap batas atas 55 °C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3E (Batas Pemakaian Pemasangan Langsung vs Dudukan Terpisah): Berfokus pada konstruksi dan prinsip kerja relai overload termal bimetal; kompensasi suhu ambien dibahas di Bab 4. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan analisis tata letak dan derating termal panel pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang relai overload bimetal terbalik (di atas kontaktor) sehingga udara panas kontaktor langsung naik memanaskan strip bimetal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kompensasi Suhu Ambien dan Mekanisme Diferensial Bimetal</h2></summary>
<p><strong>Catatan:</strong> Pencegahan trip palsu akibat suhu ruang panel dan deteksi kehilangan fasa berbasis tuas geser.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Strip Bimetal Kompensasi Suhu</h3></summary>
  <p><strong>Catatan:</strong> Penambahan strip pasif untuk membatalkan defleksi akibat suhu ruang panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan dan menghitung kerja strip kompensasi pasif pada relai overload bimetal.</p>
  <h4>Poin bahasan</h4><p>Relai terkompensasi menambahkan satu strip bimetal pasif (tidak dialiri arus) yang dipasang berlawanan arah dengan tuas trip utama. Ketika suhu panel naik, kedua strip membengkok searah sehingga jarak celah mekanis tetap konstan pada rentang kompensasi (-25 °C hingga +55 °C menurut spesifikasi ABB TA/TF). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>d_aktif: defleksi akibat arus + suhu ruang (mm). d_komp: defleksi strip pasif akibat suhu ruang saja (mm). d_net: defleksi pemicu trip (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>d_net = d_aktif(I, T_amb) - d_komp(T_amb) = f(I^2) saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada kenaikan suhu ruang +25 K tanpa beban, strip aktif melengkung d_aktif = 0,40 mm dan strip kompensasi ikut melengkung d_komp = 0,38 mm; simpangan residual hanya d_net = 0,40 - 0,38 = 0,02 mm (5% dari batas trip 0,40 mm), sehingga tidak terjadi trip palsu. Latihan: hitung simpangan residual dan persentase terhadap batas trip 0,50 mm bila d_aktif = 0,46 mm dan d_komp = 0,43 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4A (Prinsip Kerja Strip Bimetal Kompensasi Suhu): Berfokus pada kompensasi suhu ambien dan mekanisme diferensial bimetal; arsitektur relai elektronik dibahas di Bab 5. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan relai terkompensasi dibanding tipe non-compensated (batang reset merah pada Eaton Type A).</p>
  <h4>Kesalahan umum</h4><p>Memakai relai non-compensated di dalam panel berventilasi buruk yang berbeda +25 °C dari lokasi motor.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Setelan Arus pada Suhu Ambien Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Faktor koreksi bila suhu panel melampaui rentang kompensasi nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ulang faktor koreksi arus setelan I_r apabila suhu di dalam panel melampaui +55 °C atau motor berada di suhu dingin.</p>
  <h4>Poin bahasan</h4><p>Walaupun relai terkompensasi stabil hingga +55 °C, suhu ruang di atas batas tersebut tetap mempercepat pembengkokan. Sebaliknya, jika relai berada di panel ber-AC (20 °C) sementara motor bekerja di ruang tungku (50 °C), proteksi bimetal tidak dapat merasakan kenaikan suhu ruang motor tanpa sensor PTC tambahan. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>k_T: faktor koreksi arus terhadap suhu ambien (umumnya -0,5%/°C di atas 55 °C). I_r_corr: setelan terkoreksi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_trip_eff = I_r x (1 - 0,005 x (T_panel - 55)) untuk mengevaluasi arus trip efektif relai pada suhu panel ekstrem (tanpa menaikkan setelan I_r di atas FLA motor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika relai tanpa kompensasi khusus diuji pada suhu panel T_panel = 65 °C (+10 °C di atas batas 55 °C), arus trip efektif turun sekitar 5% (0,005 x 10 = 0,05); untuk motor 40 A, relai yang disetel 40 A akan bekerja seolah-olah disetel pada 40 x 0,95 = 38,0 A. Latihan: hitung arus trip efektif relai ber-setelan 60 A jika suhu panel mencapai 70 °C (penurunan 0,5%/°C di atas 55 °C).</p>
  <h4>Batas Cakupan</h4><p>Subbab 4B (Koreksi Setelan Arus pada Suhu Ambien Ekstrem): Berfokus pada kompensasi suhu ambien dan mekanisme diferensial bimetal; arsitektur relai elektronik dibahas di Bab 5. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menegaskan pentingnya perhitungan ventilasi panel di Bab 16 dan sensor suhu belitan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan dial setelan relai sembarangan di atas FLA tanpa menyelidiki mengapa suhu internal panel melonjak di atas 55 °C.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Batang Geser Diferensial (Differential Slide Bar)</h3></summary>
  <p><strong>Catatan:</strong> Cara dua batang geser mendeteksi ketidakseimbangan mekanis saat 1 fasa putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung percepatan trip dari mekanisme dua batang geser (bawah dan atas) pada kondisi single-phasing.</p>
  <h4>Poin bahasan</h4><p>Relai sensitif kehilangan fasa memakai dua batang geser terpisah: saat ketiga fasa seimbang, ketiga bimetal bergerak bersama; saat satu fasa putus, bimetal fasa mati mendingin dan menahan batang bawah sementara dua bimetal berarus mendorong batang atas, menciptakan aksi pengungkit (leverage) yang mempercepat trip. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1, d_2, d_3: posisi defleksi tiga strip bimetal (mm). s_diff: gerak relatif kedua batang geser (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>s_diff = max(d_1, d_2, d_3) - min(d_1, d_2, d_3); aksi tuas memperbesar gaya gerak efektif ≈ 1,2 sampai 1,4 kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat satu fasa terbuka, dua bimetal sehat mencapai defleksi d_1 = d_2 = 0,85 mm sementara fasa putus mendingin ke d_3 = 0,15 mm; selisih relatif s_diff = 0,85 - 0,15 = 0,70 mm. Dengan faktor ungkit 1,3, gerak efektif ke mekanisme trip menjadi 0,70 x 1,3 = 0,91 mm (melampaui ambang trip 0,80 mm). Latihan: hitung s_diff dan gerak efektif jika d_1 = d_2 = 0,78 mm, d_3 = 0,18 mm, dan faktor ungkit = 1,25.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4C (Mekanisme Batang Geser Diferensial (Differential Slide Bar)): Berfokus pada kompensasi suhu ambien dan mekanisme diferensial bimetal; arsitektur relai elektronik dibahas di Bab 5. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Memenuhi syarat uji sensitivitas kegagalan fasa 1,15 x I_r IEC 60947-4-1 dari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan hanya dua kutub relai bimetal tiga kutub untuk mengendalikan beban satu fasa tanpa menjumper kutub ketiga.</p>
  </details>
  <details>
  <summary><h3>D. Pengkabelan Seri Kutub Ketiga pada Beban Motor Satu Fasa</h3></summary>
  <p><strong>Catatan:</strong> Teknik loop-back arus agar mekanisme diferensial tidak salah membaca single-phasing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan memverifikasi pengkabelan loop kutub ketiga relai overload 3-fasa ketika dipakai pada motor 1-fasa.</p>
  <h4>Poin bahasan</h4><p>Apabila relai overload 3-fasa berfitur diferensial digunakan untuk melindungi motor 1-fasa dan salah satu kutubnya dibiarkan kosong (I = 0 A), mekanisme diferensial akan mendeteksi ketidakseimbangan palsu dan trip prematur. Solusinya adalah menyambungkan arus fasa netral melewati kutub ketiga secara seri. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_L1, I_L2, I_L3: arus yang melintasi ketiga kutub relai (A). P_relai_1ph: rugi panas total saat seri 3 kutub (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan loop seri: I_L1 = I_L2 = I_L3 = I_motor; P_relai_1ph = 3 x I_motor^2 x R_pole.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 1-fasa 2,2 kW dengan arus I_motor = 13,5 A dihubungkan melalui L1-T1 ke motor, lalu dari motor kembali ke T3-L3 (atau seri L1-T1 -&gt; L2-T2 -&gt; L3-T3) sehingga ketiganya membawa 13,5 A dan s_diff = 0 mm; bila R_pole = 6 miliohm, rugi daya total = 3 x 13,5^2 x 0,006 = 3,28 W. Latihan: hitung arus pada tiap kutub dan rugi daya total untuk motor 1-fasa berarus 9,2 A dengan R_pole = 8 miliohm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4D (Pengkabelan Seri Kutub Ketiga pada Beban Motor Satu Fasa): Berfokus pada kompensasi suhu ambien dan mekanisme diferensial bimetal; arsitektur relai elektronik dibahas di Bab 5. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan proteksi motor fase tunggal pada panel bantu di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyambung fasa ke L1 dan netral ke L2 sembari membiarkan L3 kosong sehingga relai trip pada ~85% arus nominal.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Relai Bimetal pada Arus Harmonisa Tinggi (VFD)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa arus puncak nonsinusoidal membuat bimetal salah ukur atau terlalu panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan efek harmonisa dan skin effect pada elemen heater bimetal serta alasan penggunaan relai elektronik pada sistem berharmonisa.</p>
  <h4>Poin bahasan</h4><p>Pada instalasi yang mengandung harmonisa tinggi (THD_i lebih dari 15%), arus RMS sejati meningkat dan efek kulit (skin effect) menaikkan resistansi efektif pemanas bimetal. Selain itu, relai bimetal tidak disarankan dipasang di sisi keluaran VFD karena frekuensi rendah mengubah pendinginan motor dan frekuensi carrier memicu pemanasan liar. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_rms: arus RMS total termasuk harmonisa (A). I_1: arus fundamental (A). THD_i: distorsi harmonisa arus (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_rms = I_1 x √(1 + (THD_i / 100)^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: arus fundamental motor I_1 = 50 A tercemar harmonisa THD_i = 30%; maka I_rms = 50 x √(1 + 0,30^2) = 50 x 1,044 = 52,2 A (naik +4,4% sehingga elemen heater memanas ekstra (1,044)^2 = 1,09 atau +9%). Latihan: hitung I_rms dan persen kenaikan pemanasan heater untuk I_1 = 60 A dan THD_i = 40%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4E (Keterbatasan Relai Bimetal pada Arus Harmonisa Tinggi (VFD)): Berfokus pada kompensasi suhu ambien dan mekanisme diferensial bimetal; arsitektur relai elektronik dibahas di Bab 5. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama beralih ke relai overload elektronik true-RMS di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tang ampere average-sensing untuk mengkalibrasi relai bimetal pada beban terdistorsi harmonisa.</p>
  </details>
  <details>
  <summary><h3>F. Toleransi Manufaktur dan Pengaruh Getaran Panel terhadap Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran titik trip mekanis akibat vibrasi kontinu di dekat mesin berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung dampak penyimpangan toleransi mekanis relai bimetal terhadap batas proteksi motor dan cara mitigasinya.</p>
  <h4>Poin bahasan</h4><p>Relai overload bimetal memiliki toleransi mekanis tipikal sekitar ±5% terhadap arus setelan. Pada panel yang dipasang menempel langsung pada rangka pompa atau crusher bergetar hebat, keausan tuas dan pegas dapat menggeser titik trip lebih jauh lagi hingga memicu trip dini atau keterlambatan proteksi. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/a200-series/size-1-or-2-type-a-3-pole-thermal-overload-relay-instructions-ambient-compensated-or-non-compensated-il14568.pdf">Eaton Size 1 or 2 Type A 3-Pole Thermal Overload Relay Instructions (IL14568)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_tol: toleransi manufaktur relatif (%). I_trip_min, I_trip_max: batas arus trip efektif terburuk (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang trip batas 1,2 x I_r: I_trip_min = 1,2 x I_r x (1 - delta_tol); I_trip_max = 1,2 x I_r x (1 + delta_tol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: relai bimetal dengan I_r = 45 A dan toleransi ±5% memiliki batas nominal 1,2 x 45 = 54,0 A; akibat toleransi dan vibrasi, rentang trip aktual dapat bergeser dari I_trip_min = 54,0 x 0,95 = 51,3 A hingga I_trip_max = 54,0 x 1,05 = 56,7 A. Latihan: hitung rentang I_trip_min dan I_trip_max pada titik 1,2 x I_r untuk relai bimetal dengan I_r = 72 A dan toleransi ±4%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4F (Toleransi Manufaktur dan Pengaruh Getaran Panel terhadap Kalibrasi): Berfokus pada kompensasi suhu ambien dan mekanisme diferensial bimetal; arsitektur relai elektronik dibahas di Bab 5. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Membandingkan akurasi mekanis bimetal terhadap akurasi digital ±1%–2% relai elektronik pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang relai bimetal langsung pada boks mesin bergetar tanpa peredam karet (anti-vibration mount).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Relai Overload Elektronik: Arsitektur, CT, dan Akurasi</h2></summary>
<p><strong>Catatan:</strong> Sensor arus toroidal/Hall, pemrosesan True-RMS, rentang setelan lebar, dan efisiensi energi.</p>
  <details>
  <summary><h3>A. Arsitektur Internal Relai Overload Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Transformator arus (CT), pengkondisi sinyal, ADC, dan mikroprosesor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan alur sinyal arus mulai dari sensor CT internal hingga aktuasi relai trip keluaran.</p>
  <h4>Poin bahasan</h4><p>Relai overload elektronik (seperti seri ABB EF atau Eaton C440) melewatkan konduktor daya melalui inti CT internal tanpa elemen pemanas resistif. Sinyal tegangan proporsional arus dicuplik ADC untuk menghitung True-RMS, ketidakseimbangan fasa, dan memori termal digital di dalam mikrokontroler. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_CT: rasio belitan CT internal. f_s: frekuensi pencuplikan ADC (Hz). I_samp: arus sesaat hasil konversi digital (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_RMS = √((1 / N) x sum(I_samp[k]^2)) untuk k = 1 sampai N dalam satu atau beberapa siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika pencuplikan 1 siklus gelombang sinus 50 Hz memakai N = 16 sampel (interval 1,25 ms) dan jumlah kuadrat sampel arus sum(I_k^2) = 16.200 A^2, maka I_RMS = √(16.200 / 16) = √1.012,5 = 31,82 A. Latihan: hitung I_RMS untuk N = 20 sampel dengan jumlah kuadrat arus sum(I_k^2) = 28.800 A^2.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5A (Arsitektur Internal Relai Overload Elektronik): Berfokus pada arsitektur, sensor CT, dan akurasi relai overload elektronik; model memori termal digital dibahas di Bab 6. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemrosesan algoritma thermal memory dan trip class selectable pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan suplai tegangan kontrol eksternal pada tipe relai elektronik yang tidak bersifat self-powered.</p>
  </details>
  <details>
  <summary><h3>B. Rentang Penyetelan Lebar (Wide Adjustment Range 4:1 hingga 5:1)</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan inventaris suku cadang dibanding rentang sempit 1,4:1 bimetal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan jumlah SKU suku cadang dengan memanfaatkan rasio setelan lebar relai elektronik.</p>
  <h4>Poin bahasan</h4><p>Relai bimetal umumnya hanya mencakup rasio arus sekitar 1,3:1 sampai 1,6:1 per unit, sehingga pabrik membutuhkan banyak SKU berbeda. Relai overload elektronik menyediakan rentang lebar 3:1 hingga 5:1 (misalnya 10–50 A atau 100–500 A dalam satu modul) sehingga penyetelan menjadi jauh lebih fleksibel. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_adj: rasio I_max / I_min dalam satu model relai elektronik. N_SKU: jumlah varian stok yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_adj = I_max / I_min; jika rentang kebutuhan adalah [I_a, I_b], jumlah SKU minimum = ceil(log(I_b / I_a) / log(R_adj)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: fasilitas membutuhkan proteksi motor dari 1 A hingga 125 A (rasio total 125:1). Dengan relai bimetal ber-rasio 1,5:1 dibutuhkan ceil(log(125)/log(1,5)) = ceil(11,9) = 12 SKU; dengan relai elektronik ber-rasio 5:1 hanya dibutuhkan ceil(log(125)/log(5)) = ceil(3,0) = 3 SKU (hemat 75% jenis stok). Latihan: hitung jumlah SKU minimum untuk rentang 2 A hingga 250 A dengan relai ber-rasio 4:1.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5B (Rentang Penyetelan Lebar (Wide Adjustment Range 4:1 hingga 5:1)): Berfokus pada arsitektur, sensor CT, dan akurasi relai overload elektronik; model memori termal digital dibahas di Bab 6. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mendukung standarisasi pemeliharaan dan BOM panel industri pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih model relai terlalu besar sehingga arus motor berada di ujung bawah 10% di mana akurasi resolusi CT berkurang.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Daya Rendah (Low Power Loss) dan Self-Powered vs Externally Powered</h3></summary>
  <p><strong>Catatan:</strong> Penghematan energi termal di dalam lemari MCC berkapasitas padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan penghematan disipasi panas dan biaya listrik tahunan antara relai elektronik dan bimetal.</p>
  <h4>Poin bahasan</h4><p>Karena tidak memakai kawat pemanas, relai overload elektronik hanya membuang panas sangat kecil dari induksi CT dan rugi konduktor (umumnya ≤ 0,1 sampai 0,5 W per fasa pada tipe self-powered). Hal ini menurunkan suhu dalam kabinet MCC dan memungkinkan pengurangan kapasitas AC panel. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_bim: rugi daya relai bimetal (W). P_el: rugi daya relai elektronik (W). E_hemat: energi listrik hemat per tahun (kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_hemat = (P_bim - P_el) x N_unit x H_op / 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 40 starter motor 30 kW masing-masing mengganti relai bimetal (P_bim = 6,0 W) menjadi elektronik (P_el = 0,6 W) selama H_op = 8.000 jam/tahun; daya panas yang dihilangkan = (6,0 - 0,6) x 40 = 216 W, menghasilkan penghematan energi langsung E_hemat = 216 x 8.000 / 1.000 = 1.728 kWh/tahun (belum termasuk penghematan beban AC panel). Latihan: hitung penghematan energi tahunan untuk 25 starter (P_bim = 7,5 W, P_el = 0,9 W) selama 6.000 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5C (Rugi Daya Rendah (Low Power Loss) dan Self-Powered vs Externally Powered): Berfokus pada arsitektur, sensor CT, dan akurasi relai overload elektronik; model memori termal digital dibahas di Bab 6. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mengurangi kebutuhan derating suhu kabinet MCC pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tipe self-powered pada motor yang sering berarus sangat rendah (&lt; 10% rating) di mana daya CT tidak cukup menyalakan prosesor.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Trip Class yang Dapat Dipilih (Selectable 10E/20E/30E)</h3></summary>
  <p><strong>Catatan:</strong> Fleksibilitas konfigurasi kelas trip melalui sakelar DIP atau perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengatur sakelar kelas trip elektronik 10E/20E/30E serta memahami penamaan akhiran E pada IEC.</p>
  <h4>Poin bahasan</h4><p>Relai elektronik modern dilengkapi selektor DIP untuk memilih kelas trip 10E, 20E, atau 30E (terkadang termasuk 5E untuk motor submersible) pada satu unit fisik yang sama. Akhiran huruf E menandakan akurasi lebih ketat dan sensitivitas terintegrasi sesuai IEC 60947-4-1 untuk perangkat elektronik. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Class 10E/20E/30E: kelas trip elektronik dengan toleransi sempit. t_trip_7,2: waktu trip pada 7,2 x I_r (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sama dengan IEC 60947-4-1: 10E (4–10 s), 20E (6–20 s), 30E (9–30 s) dengan ketepatan arus setelan ±2–5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat komisioning pabrik, motor kipas awalnya direncanakan berwaktu start 5 detik (setelan 10E), namun setelah damper tambahan dipasang waktu start naik menjadi 12 detik; teknisi cukup mengubah sakelar DIP ke 20E tanpa mengganti hardware relai, menghemat waktu henti dan biaya pembelian unit baru. Latihan: tentukan rentang waktu trip wajib pada 7,2 x I_r bila sakelar DIP diubah dari 10E ke 30E pada arus setelan I_r = 55 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5D (Pemilihan Trip Class yang Dapat Dipilih (Selectable 10E/20E/30E)): Berfokus pada arsitektur, sensor CT, dan akurasi relai overload elektronik; model memori termal digital dibahas di Bab 6. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mempermudah penyesuaian lapangan saat uji komisioning FAT/SAT di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengubah posisi sakelar DIP trip class dalam keadaan relai bertegangan tanpa melakukan siklus power reset agar setting baru aktif.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan CT Eksternal untuk Motor Arus Tinggi (&gt; 100 A)</h3></summary>
  <p><strong>Catatan:</strong> Pemakaian relai kecil ber-rating 1–5 A dipasangkan dengan CT rasio eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio CT eksternal dan setelan arus sekunder pada relai overload elektronik untuk motor berdaya besar.</p>
  <h4>Poin bahasan</h4><p>Untuk motor arus besar (di atas 100–200 A), melewatkan kabel utama langsung ke bodi relai menjadi tidak praktis. Sebagai gantinya, digunakan tiga CT eksternal (misalnya 300/5 A atau 600/5 A) dengan kelas akurasi proteksi (5P10 atau 10P10) yang terhubung ke modul input relai elektronik. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>CTR: rasio transformator arus eksternal (I_p / I_s). I_FLA: arus nominal primer motor (A). I_r_sec: arus setelan sekunder pada relai (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_r_sec = I_FLA / CTR; pastikan arus sekunder nominal berada dalam rentang kerja relai (umumnya 1–5 A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 200 kW (400 V) memiliki I_FLA = 355 A dan menggunakan tiga CT eksternal rasio 400/5 A (CTR = 80); arus setelan sekunder pada relai elektronik adalah I_r_sec = 355 / 80 = 4,44 A. Pada beban lebih 1,2 x, arus sekunder mencapai 1,2 x 4,44 = 5,33 A. Latihan: hitung I_r_sec dan arus sekunder pada kondisi 7,2 x FLA untuk motor dengan I_FLA = 260 A yang memakai CT rasio 300/5 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5E (Penggunaan CT Eksternal untuk Motor Arus Tinggi (&gt; 100 A)): Berfokus pada arsitektur, sensor CT, dan akurasi relai overload elektronik; model memori termal digital dibahas di Bab 6. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada pembahasan kejenuhan CT dan burden kabel sekunder pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai CT metering (kelas 0,5/1,0) yang cepat jenuh pada arus asut 6–8x sehingga relai elektronik gagal mendeteksi locked rotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Model Memori Termal Digital dan Kurva Proteksi Elektronik</h2></summary>
<p><strong>Catatan:</strong> Integrasi algoritma I²t, rasio pemanasan/pendinginan, dan komunikasi status thermal capacity used.</p>
  <details>
  <summary><h3>A. Algoritma Kapasitas Termal Terpakai (Thermal Capacity Used, TCU)</h3></summary>
  <p><strong>Catatan:</strong> Representasi persentase akumulasi panas belitan motor 0–100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai Thermal Capacity Used (TCU) pada setiap selang waktu beban lebih menggunakan integrasi numerik.</p>
  <h4>Poin bahasan</h4><p>Relai elektronik memodelkan motor sebagai akumulator panas (bucket) bernilai 0% (dingin) sampai 100% (trip). Laju pengisian sebanding dengan kuadrat arus ekivalen dikurangi laju pendinginan konstan motor, sehingga seluruh riwayat beban sebelumnya tersimpan secara akurat. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>TCU: persentase kapasitas termal terpakai (%). I_eq: arus pemanasan ekivalen (pu). tau_h: konstanta waktu pemanasan (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>d(TCU)/dt = ((I_eq / I_pickup)^2 - TCU/100) x (100 / tau_h); trip terjadi saat TCU mencapai 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika motor mulai dari dingin (TCU = 0%) dengan konstanta waktu tau_h = 600 s lalu menerima arus beban lebih konstan I_eq = 1,5 x I_pickup, pada langkah pertama dt = 60 s kenaikan awal delta_TCU ≈ (1,5^2 - 0) x (60 / 600) x 100% = 22,5%, dan batas tunaknya adalah 225% (trip akan tercapai saat t = -600 x ln(1 - 1/2,25) = 353 detik). Latihan: hitung waktu trip t dari dingin jika tau_h = 900 s dan I_eq = 1,4 x I_pickup.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6A (Algoritma Kapasitas Termal Terpakai (Thermal Capacity Used, TCU)): Berfokus pada model memori termal digital dan kurva proteksi elektronik; sizing CT dan relai numerik dibahas di Bab 7. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fitur alarm pra-trip (thermal pre-alarm 80–90%) di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol force reset memori termal berulang kali ketika motor baru saja trip panas sehingga belitan cepat terbakar.</p>
  </details>
  <details>
  <summary><h3>B. Arus Pemanasan Ekivalen dengan Kontribusi Urutan Negatif</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan panas tambahan rotor dari komponen urutan negatif I_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus pemanasan ekivalen I_eq pada kondisi ketidakseimbangan arus fasa.</p>
  <h4>Poin bahasan</h4><p>Arus urutan negatif (I_2) menimbulkan medan putar berlawanan arah rotor dengan frekuensi slip ganda (~2f), menyebabkan rugi tembaga dan arus eddy jauh lebih tinggi di batang rotor dibanding arus urutan positif (I_1). Relai proteksi numerik memasukkan bobot faktor K_unb (umumnya 3 sampai 6) ke dalam perhitungan I_eq. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_1: arus urutan positif (pu). I_2: arus urutan negatif (pu). K_unb: faktor pembobot pemanasan urutan negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_eq = √(I_1^2 + K_unb x I_2^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah motor beroperasi pada I_1 = 0,95 pu namun mengalami ketidakseimbangan sehingga I_2 = 0,15 pu; dengan K_unb = 6, arus pemanasan ekivalen menjadi I_eq = √(0,95^2 + 6 x 0,15^2) = √(0,9025 + 0,135) = √1,0375 = 1,019 pu (melampaui batas termal nominal meski arus urutan positif masih di bawah 1,0 pu!). Latihan: hitung I_eq jika I_1 = 0,92 pu, I_2 = 0,20 pu, dan K_unb = 5.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6B (Arus Pemanasan Ekivalen dengan Kontribusi Urutan Negatif): Berfokus pada model memori termal digital dan kurva proteksi elektronik; sizing CT dan relai numerik dibahas di Bab 7. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan fungsi proteksi unbalance (ANSI 46) pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan kompensasi I_2 pada model termal untuk motor rotor sangkar tupai berbeban berat.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Waktu Pendinginan saat Berjalan vs Berhenti</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan rasio tau_cool_stop terhadap tau_cool_run pada motor kipas poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan waktu tunggu aman (cool-down time) sebelum motor yang trip boleh dinyalakan kembali.</p>
  <h4>Poin bahasan</h4><p>Pada motor berpendingin kipas poros (IC411), aliran udara pendingin hilang saat motor berhenti sehingga konstanta waktu pendinginan tau_stop bisa 2–5 kali lebih lambat dibanding saat berputar (tau_run). Relai elektronik modern membedakan laju pendinginan berdasarkan status kontak bantu atau arus di bawah 5%. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_run: konstanta waktu pendinginan saat berputar (menit). tau_stop: konstanta waktu saat berhenti (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>TCU(t) = TCU_0 x e^(-t / tau_stop); waktu turun dari 100% ke ambang izin start TCU_allow: t = tau_stop x ln(100 / TCU_allow).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor trip pada TCU_0 = 100% dan langsung berhenti dengan tau_stop = 40 menit; untuk mendinginkan memori termal hingga ambang izin restart TCU_allow = 60%, dibutuhkan waktu t = 40 x ln(100 / 60) = 40 x 0,511 = 20,4 menit. Latihan: hitung waktu tunggu pendinginan jika tau_stop = 30 menit dan TCU_allow = 50%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6C (Konstanta Waktu Pendinginan saat Berjalan vs Berhenti): Berfokus pada model memori termal digital dan kurva proteksi elektronik; sizing CT dan relai numerik dibahas di Bab 7. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menyusun logika start-inhibit dan batas start per jam pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengatur tau_stop sama dengan tau_run pada motor IC411 sehingga relai mengizinkan restart terlalu cepat.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Termal Terkendali Tegangan vs Berbasis Arus (Standar ANSI 49)</h3></summary>
  <p><strong>Catatan:</strong> Kelebihan kurva terukur berbasis kurva kerusakan pabrikan (I²t / thermal replica).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kapan model termal arus 49 mencukupi dan kapan perlu ditambah sensor RTD/PTC belitan.</p>
  <h4>Poin bahasan</h4><p>Model ANSI 49 berbasis arus sangat efektif memantau kenaikan suhu akibat arus lebih dan ketidakseimbangan, namun tidak mampu mendeteksi kegagalan ventilasi motor (kipas patah atau kisi udara tersumbat debu) karena arus bisa tetap normal. Oleh sebab itu, motor kritis dilengkapi kombinasi ANSI 49 + PTC/RTD. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>ANSI 49: fungsi relai termal arus. delta_T_vent: kenaikan suhu ekstra akibat penurunan aliran udara pendingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu riil stator = T_amb + delta_T_arus(I^2) + delta_T_vent(aliran_udara).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 110 kW bekerja normal pada 90% FLA (model 49 membaca TCU = 81%), namun kisi pendingin tertutup debu semen sehingga kenaikan suhu ekstra mencapai delta_T_vent = +35 °C yang mendorong suhu hot-spot dari 125 °C menjadi 160 °C (melewati batas Kelas F 155 °C) tanpa terdeteksi arus! Latihan: hitung suhu hot-spot motor Kelas B (batas 130 °C) bila suhu operasi normal 112 °C mengalami penyumbatan debu yang menambah delta_T_vent = +26 °C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6D (Kurva Termal Terkendali Tegangan vs Berbasis Arus (Standar ANSI 49)): Berfokus pada model memori termal digital dan kurva proteksi elektronik; sizing CT dan relai numerik dibahas di Bab 7. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mendasari integrasi proteksi suhu langsung PTC/PT100 pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap relai elektronik paling canggih pun sudah cukup melindungi motor dari bahaya kipas pendingin patah.</p>
  </details>
  <details>
  <summary><h3>E. Thermal Pre-Alarm dan Penanganan Beban Berlebih Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan ambang 80–90% TCU untuk pencegahan downtime mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang ambang peringatan dini (pre-alarm) agar operator dapat mengurangi beban sebelum terjadi trip penuh.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari bimetal yang hanya memberikan satu aksi trip keras, relai elektronik mampu memicu alarm peringatan pada 80%–90% TCU. Operator atau sistem SCADA dapat secara otomatis menurunkan katup/umpan beban sehingga produksi tetap berjalan tanpa trip mendadak. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>TCU_alarm: ambang pra-alarm (%). t_sisa: perkiraan sisa waktu hingga trip jika beban tetap konstan (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada beban lebih konstan I_eq &gt; 1,0 pu: t_sisa = tau_h x ln((I_eq^2 - TCU_alarm/100) / (I_eq^2 - 1)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor dengan tau_h = 1.200 s mencapai pre-alarm TCU_alarm = 85% saat bekerja pada I_eq = 1,15 pu (I_eq^2 = 1,3225); sisa waktu sebelum trip penuh 100% adalah t_sisa = 1.200 x ln((1,3225 - 0,85) / (1,3225 - 1)) = 1.200 x ln(0,4725 / 0,3225) = 1.200 x 0,382 = 458 detik (~7,6 menit). Latihan: hitung t_sisa jika tau_h = 900 s, TCU_alarm = 80%, dan I_eq = 1,20 pu.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6E (Thermal Pre-Alarm dan Penanganan Beban Berlebih Bertahap): Berfokus pada model memori termal digital dan kurva proteksi elektronik; sizing CT dan relai numerik dibahas di Bab 7. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan ke panel SCADA/DCS melalui protokol Modbus RTU atau Profinet di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang pre-alarm terlalu rendah (mis. 50%) yang justru menimbulkan kelelahan alarm (alarm fatigue) bagi operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sizing Transformator Arus (CT) dan Relai Proteksi Numerik</h2></summary>
<p><strong>Catatan:</strong> Pemilihan kelas akurasi CT, burden sekunder, tegangan lutut (knee-point), dan risiko saturasi.</p>
  <details>
  <summary><h3>A. Pemilihan Rasio CT dan Kelas Akurasi Proteksi (5P/10P)</h3></summary>
  <p><strong>Catatan:</strong> Standar IEC 61869-2 untuk CT proteksi motor dan batas kesalahan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih rasio primer/sekunder dan kelas proteksi CT (5P10/10P20) untuk motor AC tegangan rendah maupun menengah.</p>
  <h4>Poin bahasan</h4><p>Rasio primer CT umumnya dipilih 120%–150% di atas FLA motor agar tidak jenuh saat start tetapi tetap akurat di arus beban nominal. Untuk proteksi motor, wajib digunakan kelas proteksi seperti 5P10 (kesalahan komposit ≤ 5% pada 10x arus nominal) atau 10P10, bukan kelas pengukuran. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_pn: arus primer nominal CT (A). I_sn: arus sekunder nominal (1 A atau 5 A). ALF: Accuracy Limit Factor (mis. 10 atau 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_pn ≈ (1,2 sampai 1,5) x I_FLA; batas linearitas arus primer = ALF x I_pn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 160 kW (400 V) memiliki I_FLA = 285 A; rasio CT standar terdekat pada 1,2–1,5x adalah 400/5 A (400 / 285 = 1,40). Dengan kelas 5P10, CT tetap linier hingga 10 x 400 = 4.000 A (cukup untuk arus asut 7 x 285 = 1.995 A). Latihan: tentukan rasio CT standar (kelipatan 50 A) dan batas arus linier kelas 5P10 untuk motor dengan I_FLA = 210 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7A (Pemilihan Rasio CT dan Kelas Akurasi Proteksi (5P/10P)): Berfokus pada sizing transformator arus (CT) dan relai proteksi numerik; ketidakseimbangan arus ANSI 46 dibahas di Bab 8. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjamin akurasi input arus untuk proteksi locked rotor Bab 9 dan unbalance Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih CT ber-rating 1.000/5 A untuk motor kecil 40 A sehingga sinyal nominal hanya 0,2 A dan rawan error noise.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Burden Total Rangkaian Sekunder CT</h3></summary>
  <p><strong>Catatan:</strong> Penjumlahan impedansi kabel tembaga, konektor, dan input relai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung total burden (VA) rangkaian sekunder CT dan memastikan berada di bawah rating VA CT.</p>
  <h4>Poin bahasan</h4><p>Burden sekunder terdiri atas beban internal relai (biasanya sangat kecil ≤ 0,5 VA pada relai digital modern) ditambah rugi resistansi kawat tembaga pulang-pergi dari CT ke relai. Pemilihan CT 1 A jauh menurunkan rugi kabel dibanding 5 A karena daya berbanding lurus dengan I_sn^2. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_kabel: resistansi bolak-balik kawat sekunder (ohm). S_relai: beban VA relai. S_tot: burden total (VA).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_kabel = I_sn^2 x (2 x rho x L / A); S_tot = S_kabel + S_relai ≤ S_rated_CT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: CT 5 A dihubungkan dengan kabel 2,5 mm^2 (rho = 0,0178 ohm·mm^2/m) sepanjang L = 12 m (pulang-pergi 24 m) ke relai ber-burden S_relai = 0,4 VA; R_kabel = 0,0178 x 24 / 2,5 = 0,171 ohm, maka S_kabel = 5^2 x 0,171 = 4,27 VA dan S_tot = 4,27 + 0,4 = 4,67 VA (aman pada CT 10 VA). Latihan: hitung S_tot apabila CT 5 A tersebut memakai kabel 2,5 mm^2 sepanjang L = 20 m ke relai 0,5 VA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7B (Perhitungan Burden Total Rangkaian Sekunder CT): Berfokus pada sizing transformator arus (CT) dan relai proteksi numerik; ketidakseimbangan arus ANSI 46 dibahas di Bab 8. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Jika panjang kabel &gt; 25 m, pertimbangkan beralih ke CT sekunder 1 A atau perbesar penampang kabel.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung panjang kabel satu arah (L) bukan bolak-balik (2 x L) saat memeriksa burden CT.</p>
  </details>
  <details>
  <summary><h3>C. Accuracy Limit Factor Efektif (ALF') akibat Burden Aktual</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan kemampuan anti-saturasi CT ketika burden aktual lebih kecil dari nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai ALF' efektif dari perbandingan rating VA CT terhadap burden aktual.</p>
  <h4>Poin bahasan</h4><p>Jika CT digital dipasang dengan burden aktual jauh lebih kecil dari burden pengenal (misalnya CT 15 VA hanya dibebani 3 VA), kemampuan CT menghindari saturasi naik secara proporsional. Sebaliknya, jika burden berlebih, CT akan jenuh jauh di bawah angka ALF nominalnya. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>ALF_nom: ALF nameplate. S_CT: rating VA CT. S_i: rugi belitan internal CT (VA). S_tot: burden eksternal aktual (VA).</p>
  <h4>Rumus &amp; prosedur</h4><p>ALF' = ALF_nom x ((S_i + S_CT) / (S_i + S_tot)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: CT 5P10 (15 VA) memiliki rugi internal S_i = 2 VA dan dihubungkan ke beban aktual S_tot = 3 VA; maka ALF' = 10 x ((2 + 15) / (2 + 3)) = 10 x (17 / 5) = 34 (CT tetap linier hingga 34x arus nominal!). Latihan: hitung ALF' untuk CT 5P10 (10 VA, S_i = 1,5 VA) yang memikul beban aktual S_tot = 4,5 VA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7C (Accuracy Limit Factor Efektif (ALF') akibat Burden Aktual): Berfokus pada sizing transformator arus (CT) dan relai proteksi numerik; ketidakseimbangan arus ANSI 46 dibahas di Bab 8. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjamin reliabilitas elemen proteksi instant short-circuit (ANSI 50) pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ALF' tetap sama dengan ALF nominal ketika panjang kabel sekunder ditambah dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Saturasi CT terhadap Proteksi dan Keamanan Terminal Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Risiko distorsi arus saat start/fault serta bahaya tegangan tinggi bila sekunder CT terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan akibat saturasi CT terhadap salah kerja relai dan menghitung prosedur aman shorting block.</p>
  <h4>Poin bahasan</h4><p>Saturasi CT memotong puncak gelombang arus sehingga pembacaan RMS menjadi lebih rendah dari aktual (berisiko gagal trip atau delay terlalu lama saat rotor terkunci). Selain itu, membuka rangkaian sekunder CT saat sisi primer berarus memicu lonjakan tegangan puncak ribuan volt yang mematikan dan merusak isolasi. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_k: tegangan titik lutut (knee-point voltage, V). E_sec: tegangan paksa sekunder saat beban penuh/gangguan (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat non-saturasi: V_k &gt; I_f_sec x (R_CT + R_lead + R_relay).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: CT 600/1 A memiliki R_CT = 2,5 ohm, R_lead = 1,2 ohm, dan R_relay = 0,3 ohm (total 4,0 ohm); pada arus gangguan maksimum 12 kA (I_f_sec = 20 A), tegangan sekunder paksa mencapai E_sec = 20 x 4,0 = 80 V, sehingga tegangan knee-point CT wajib dipilih V_k &gt; 80 V (misal ≥ 120 V). Latihan: hitung E_sec minimum untuk CT 400/1 A dengan resistansi loop total 3,5 ohm pada arus gangguan 8 kA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7D (Dampak Saturasi CT terhadap Proteksi dan Keamanan Terminal Terbuka): Berfokus pada sizing transformator arus (CT) dan relai proteksi numerik; ketidakseimbangan arus ANSI 46 dibahas di Bab 8. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur pemeliharaan aman dan uji injeksi memakai blok hubung singkat (test block) pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melepas terminal sekunder relai saat motor sedang beroperasi tanpa menutup sakelar hubung singkat CT (shorting link).</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan CT Urutan Nol (Core-Balance CT / CBCT) untuk Ground Fault</h3></summary>
  <p><strong>Catatan:</strong> Mengapa CBCT jauh lebih sensitif dibanding metode penjumlahan residual tiga CT fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan pemasangan kabel daya dan perisai (shield) melewati jendela CBCT agar tidak memicu trip palsu.</p>
  <h4>Poin bahasan</h4><p>CBCT (Core-Balance CT) melingkari seluruh tiga konduktor fasa sekaligus sehingga dalam keadaan normal jumlah fluks magnetiknya nol. Berbeda dari 3-CT residual yang rawan error saturasi saat arus start besar, CBCT mampu mendeteksi arus bocor tanah sekecil 0,1–0,5 A. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_0: arus gangguan tanah yang melewati jendela CBCT (A). I_ground_pickup: ambang setelan relai 50G/51G (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah vektor tiga fasa: I_L1 + I_L2 + I_L3 = I_0 (sama dengan nol saat kondisi sehat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 90 kW (I_FLA = 162 A) menggunakan CBCT 100/1 A ber-pickup 5% (5 A primer), jauh lebih sensitif dibanding residual 3-CT 200/5 A yang ambang minimumnya umumnya ≥ 20% (40 A) untuk menghindari trip palsu saat asut 6x (972 A). Latihan: bandingkan arus primer minimum yang dapat dideteksi CBCT 50/1 A (setelan 10%) vs 3-CT 300/5 A (setelan 20%).</p>
  <h4>Batas Cakupan</h4><p>Subbab 7E (Pemasangan CT Urutan Nol (Core-Balance CT / CBCT) untuk Ground Fault): Berfokus pada sizing transformator arus (CT) dan relai proteksi numerik; ketidakseimbangan arus ANSI 46 dibahas di Bab 8. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat utama untuk pembahasan proteksi gangguan tanah (ANSI 50G/51G) di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kawat pembumian selubung logam kabel (armor/shield) melewati jendela CBCT tanpa memutar balik (return pass) yang membatalkan arus bocor sesungguhnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Proteksi Ketidakseimbangan Arus (ANSI 46) dan Kegagalan Fasa</h2></summary>
<p><strong>Catatan:</strong> Dampak unbalance tegangan terhadap arus negatif, deteksi fasa hilang, dan urutan fasa terbalik.</p>
  <details>
  <summary><h3>A. Hubungan Ketidakseimbangan Tegangan dan Lonjakan Arus Negatif</h3></summary>
  <p><strong>Catatan:</strong> Impedansi urutan negatif yang kecil melipatgandakan unbalance arus 6–10x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perkiraan ketidakseimbangan arus motor dari data ketidakseimbangan tegangan saluran.</p>
  <h4>Poin bahasan</h4><p>Impedansi urutan negatif motor induksi (Z_2) mendekati impedansi rotor terkunci (~1/6 hingga 1/8 impedansi normal). Akibatnya, ketidakseimbangan tegangan sekecil 2% dapat menghasilkan ketidakseimbangan arus 12% sampai 16% dan memanaskan rotor secara drastis. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_unb: persen ketidakseimbangan tegangan (%). I_unb: persen ketidakseimbangan arus (%). I_LR_pu: arus rotor terkunci dalam pu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan cepat NEMA MG 1: I_unb ≈ I_LR_pu x V_unb; kenaikan rugi panas tambahan ≈ 2 x V_unb^2 (%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: suplai tiga fasa menunjukkan V_unb = 2,5% pada motor ber-I_LR = 6,4 pu; maka ketidakseimbangan arus mencapai I_unb ≈ 6,4 x 2,5 = 16% dan tambahan panas belitan ≈ 2 x (2,5)^2 = 12,5% (wajib derating daya motor sekitar 7–8%). Latihan: hitung perkiraan I_unb dan tambahan pemanasan belitan jika V_unb = 3,0% pada motor dengan I_LR = 6,0 pu.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8A (Hubungan Ketidakseimbangan Tegangan dan Lonjakan Arus Negatif): Berfokus pada proteksi ketidakseimbangan arus (ANSI 46) dan kegagalan fasa; locked rotor dan jam/stall dibahas di Bab 9. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan pemisahan setelan alarm dan trip unbalance pada relai numerik.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur tegangan fasa-netral alih-alih ketiga tegangan saluran fasa-fasa saat menginvestigasi trip unbalance.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Ketidakseimbangan Arus: NEMA vs Komponen Simetris IEC</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan formula deviasi maksimum terhadap rata-rata dan rasio I_2/I_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung persentase unbalance arus baik menggunakan metode deviasi NEMA maupun metode rasio urutan negatif.</p>
  <h4>Poin bahasan</h4><p>Relai sederhana memakai rumus persentase deviasi maksimum terhadap arus rata-rata, atau (I_max - I_min)/I_max x 100%. Relai numerik profesional (seperti ABB REM610) menghitung rasio fasor komponen simetris I_2/I_1 yang kebal terhadap pergeseran sudut fasa murni. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_avg: rata-rata arus ketiga fasa (A). I_max_dev: selisih terbesar terhadap I_avg (A). I_2/I_1: rasio urutan negatif terhadap positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>U_NEMA = (I_max_dev / I_avg) x 100%; U_IEC_relai = (I_2 / I_1) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga arus saluran terukur I_a = 48 A, I_b = 51 A, dan I_c = 54 A; arus rata-rata I_avg = (48 + 51 + 54) / 3 = 51 A, deviasi maksimum = |54 - 51| = 3 A, sehingga U_NEMA = (3 / 51) x 100% = 5,88%. Bila memakai rumus (I_max - I_min)/I_max = (54 - 48)/54 = 11,1%. Latihan: hitung U_NEMA untuk arus terukur I_a = 76 A, I_b = 80 A, dan I_c = 84 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8B (Rumus Ketidakseimbangan Arus: NEMA vs Komponen Simetris IEC): Berfokus pada proteksi ketidakseimbangan arus (ANSI 46) dan kegagalan fasa; locked rotor dan jam/stall dibahas di Bab 9. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menegaskan pentingnya membaca manual pabrikan relai agar ambang setelan sesuai rumus internalnya.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan setelan 10% dengan asumsi rumus U_NEMA padahal relai menggunakan definisi (I_max - I_min)/I_max.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Kehilangan Fasa (Single-Phasing) pada Motor Delta vs Wye</h3></summary>
  <p><strong>Catatan:</strong> Mengapa arus belitan dalam konfigurasi delta melonjak lebih berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus belitan aktual motor terhubung delta ketika satu fasa saluran suplai terputus.</p>
  <h4>Poin bahasan</h4><p>Ketika satu sekring putus pada suplai motor terhubung delta yang sedang bekerja di 60%–80% beban, arus saluran yang dipantau relai mungkin masih di sekitar 1,0–1,35x FLA, namun arus di satu fasa belitan dalam segitiga delta melonjak jauh lebih tinggi hingga berisiko membakar satu fase stator. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_line_2ph: arus saluran fasa sehat (A). I_winding_max: arus puncak pada salah satu belitan delta (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk delta saat beban parsial p: I_line ≈ √3 x p x I_FLA, sedangkan salah satu belitan dapat mencapai ≈ 2/√3 x I_line.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor delta 55 kW (I_FLA = 100 A, arus belitan nominal 57,7 A) sedang bekerja pada beban p = 65% saat satu fasa terbuka; arus saluran tersisa melonjak ke ≈ 1,732 x 65 = 112,6 A, namun satu belitan dalam delta dapat memikul hingga ≈ 1,15 x 65 = 74,8 A (130% dari rating termal belitan!). Latihan: hitung arus saluran tersisa dan arus belitan puncak perkiraan untuk motor delta I_FLA = 80 A pada beban 70%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8C (Deteksi Kehilangan Fasa (Single-Phasing) pada Motor Delta vs Wye): Berfokus pada proteksi ketidakseimbangan arus (ANSI 46) dan kegagalan fasa; locked rotor dan jam/stall dibahas di Bab 9. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar wajibnya fungsi deteksi cepat phase loss (2–5 detik) pada relai elektronik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menunggu relai overload termal standar trip dalam beberapa menit padahal belitan delta sudah mengalami panas lokal ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Penyetelan Waktu Tunda dan Ambang Pickup ANSI 46</h3></summary>
  <p><strong>Catatan:</strong> Mencegah trip palsu akibat unbalance transien saat starting atau gangguan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan ambang alarm, trip, serta waktu tunda proteksi ANSI 46 untuk operasi motor kontinu.</p>
  <h4>Poin bahasan</h4><p>Setelan umum ANSI 46 pada relai motor elektronik adalah alarm pada 10–15% unbalance (waktu tunda 5–10 detik) dan trip pada 20–30% (waktu tunda 2–5 detik), atau trip cepat ≤ 3 detik bila salah satu fasa turun di bawah 10–20% (phase loss). Proteksi ini umumnya diaktifkan hanya setelah waktu start berakhir. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_ub_set: ambang unbalance trip (%). t_ub: waktu tunda trip (s). t_loss: waktu tunda phase loss (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilihan aman: I_ub_alarm &gt; I_ub_normal_jaringan + 3%; t_ub &gt; waktu clearing gangguan saluran utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pabrik memiliki unbalance jaringan normal maksimum 4% (sekitar 8–10% pada arus); ambang alarm disetel pada I_ub_alarm = 15% (t = 8 s), trip unbalance pada 25% (t = 4 s), dan phase loss pada &gt; 50% (t = 2 s). Saat satu fasa putus di t = 0, motor langsung diamankan dalam 2 detik. Latihan: rancang setelan I_ub_alarm, trip, dan waktu tunda jika unbalance arus normal jaringan mencapai 12%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8D (Penyetelan Waktu Tunda dan Ambang Pickup ANSI 46): Berfokus pada proteksi ketidakseimbangan arus (ANSI 46) dan kegagalan fasa; locked rotor dan jam/stall dibahas di Bab 9. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Dikoordinasikan dengan waktu start dan transien penutupan kontaktor pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu tunda ANSI 46 pada 0,1 detik sehingga motor sering trip saat ada sag tegangan sesaat di gardu.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Urutan Fasa Terbalik (Phase Reversal, ANSI 47)</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan putaran balik berbahaya pada pompa, kompresor, dan konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan prinsip deteksi urutan fasa ABC vs ACB dan skenario bahaya putaran balik motor.</p>
  <h4>Poin bahasan</h4><p>Kesalahan pemasangan kabel saat perawatan panel atau perubahan sumber genset dapat menukar dua fasa (ABC menjadi ACB), memutar motor ke arah berlawanan. Fungsi ANSI 47 memantau sudut fasa tegangan atau arus dan mengunci kontaktor (block start / trip instan kurang dari 0,5 detik) sebelum kerusakan mekanis terjadi. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_2: tegangan urutan negatif (V). phi_ab, phi_bc: sudut fasa antar saluran (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan positif normal: phi_ab = 0°, phi_bc = -120°, phi_ca = +120°; terbalik jika urutan berbalik menjadi +120° dan -120°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat pergantian kabel suplai di MCC, relai mendeteksi arus fasa B mendahului fasa A sebesar +120° (sehingga urutan menjadi ACB bukan ABC) dan memicu trip ANSI 47 dalam 0,3 detik sebelum pompa sentrifugal mengalami pelepasan mur impeler. Latihan: jelaskan risiko mekanis jika pompa ulir atau kompresor sekrup berputar balik selama 10 detik dan tentukan batas waktu tunda ANSI 47 yang aman.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8E (Proteksi Urutan Fasa Terbalik (Phase Reversal, ANSI 47)): Berfokus pada proteksi ketidakseimbangan arus (ANSI 46) dan kegagalan fasa; locked rotor dan jam/stall dibahas di Bab 9. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi pemeriksaan wajib pada prosedur komisioning FAT/SAT di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan proteksi phase reversal permanen pada panel sementara yang sering memindah sumber daya ke genset cadangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Proteksi Locked Rotor (50LR), Jam/Stall (51LR), dan Start Berat</h2></summary>
<p><strong>Catatan:</strong> Pembedaan kondisi gagal berputar saat start versus macet mendadak saat beroperasi normal.</p>
  <details>
  <summary><h3>A. Membedakan Kondisi Locked Rotor vs Stall (Jam) Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Kapan proteksi aktif saat akselerasi versus saat kecepatan kerja tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan syarat deteksi antara Locked Rotor saat start (50LR) dan Stall/Jam saat motor sudah berjalan (51LR).</p>
  <h4>Poin bahasan</h4><p>Locked Rotor terjadi ketika motor diberi tegangan tetapi poros gagal berakselerasi melampaui waktu start normal (t_start). Stall/Jam terjadi ketika motor yang sudah berputar penuh tiba-tiba tertahan oleh benda asing (misalnya batu masuk crusher atau pompa tersumbat) sehingga arus melonjak di atas 2–3x FLA. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_start_max: arus asut maksimum (pu). t_s: waktu start terpanjang aman (s). I_jam: ambang arus stall (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>50LR aktif jika I &gt; I_LR_set selama t &gt; t_s; 51LR aktif setelah t_s bila I &gt; I_jam selama t &gt; t_jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: konveyor batu bara memiliki t_s = 8 detik dengan arus start 6,0 pu; fungsi 50LR disetel pada I_LR = 4,0 pu dan t_LR = 10 detik, sedangkan fungsi 51LR (jam) disetel pada I_jam = 2,5 pu dengan t_jam = 2,0 detik (hanya aktif setelah t = 8 detik). Jika batu menyumbat saat jalan, relai trip dalam 2,0 detik tanpa menunggu kurva termal. Latihan: rancang setelan I_LR, t_LR, I_jam, dan t_jam untuk mixer dengan I_start = 5,5 pu dan t_s = 12 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9A (Membedakan Kondisi Locked Rotor vs Stall (Jam) Mekanis): Berfokus pada proteksi locked rotor (50LR), jam/stall (51LR), dan start berat; koordinasi kurva TCC dibahas di Bab 10. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menurunkan kerusakan poros dan sabuk mekanis jauh sebelum kurva termal I^2t tercapai.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan proteksi Jam (51LR) pada saat fase starting sehingga motor selalu trip saat akselerasi.</p>
  </details>
  <details>
  <summary><h3>B. Pemasangan Speed Switch untuk Membedakan Start Berat dari Locked Rotor</h3></summary>
  <p><strong>Catatan:</strong> Kasus motor berinersia ekstrem di mana waktu start lebih lama dari waktu aman rotor terkunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan prinsip interlock speed switch ketika t_start melebihi t_LR_panas.</p>
  <h4>Poin bahasan</h4><p>Pada beberapa motor berdaya besar dengan beban inersia sangat tinggi (kipas induced draft, penggiling bola), waktu akselerasi (t_start) dapat melebihi waktu aman rotor terkunci (t_LR_panas). Dalam kondisi tersebut, relai arus saja tidak bisa membedakan start sah dari poros terkunci, sehingga diperlukan speed switch (sensor putaran) yang mengirim sinyal ke input digital relai. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_LR: waktu aman rotor terkunci (s). t_start: waktu akselerasi penuh (s). n_min: kecepatan deteksi minimum switch (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pemakaian speed switch: t_start ≥ t_LR_panas (dengan waktu trip instan bila n &lt; n_min setelah t_deteksi ~2–4 s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor kipas ID berdaya 500 kW memiliki t_LR_panas = 18 detik, namun waktu akselerasi beban penuh mencapai t_start = 24 detik; speed switch dipasang untuk mendeteksi putaran n ≥ 15% (225 rpm pada motor 1.500 rpm) dalam t_deteksi = 3 detik. Bila poros macet total (0 rpm), relai trip di t = 3 detik. Latihan: evaluasi apakah motor dengan t_LR_panas = 20 detik dan t_start = 26 detik memerlukan speed switch dan hitung 15% kecepatan sinkron motor 6 kutub 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9B (Pemasangan Speed Switch untuk Membedakan Start Berat dari Locked Rotor): Berfokus pada proteksi locked rotor (50LR), jam/stall (51LR), dan start berat; koordinasi kurva TCC dibahas di Bab 10. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan dengan input digital relai proteksi multifungsi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan speed switch dengan menaikkan waktu tunda 50LR di atas t_LR_panas yang berisiko merusak batang rotor.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Tegangan Jatuh Saat Start terhadap Torsi dan Waktu Akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Hukum kuadrat torsi terhadap tegangan yang memperpanjang waktu arus tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung dampak penurunan tegangan bus saat start terhadap torsi asut dan perpanjangan waktu akselerasi.</p>
  <h4>Poin bahasan</h4><p>Torsi motor induksi berbanding lurus dengan kuadrat tegangan terminal (V^2). Jika tegangan suplai turun ke 85% saat start, torsi asut menyusut menjadi 72,25%, sehingga motor berakselerasi lebih lambat dan memaksa relai overload menerima arus tinggi lebih lama. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_start: tegangan terminal aktual saat start (pu). T_start: torsi asut (pu). t_start_baru: perkiraan waktu asut baru (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_start_baru = T_start_nom x V_start^2; perkiraan kasar t_start_baru ≈ t_start_nom / V_start^2 (bila torsi beban kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor memiliki waktu start nominal t_start_nom = 7 detik pada 100% tegangan; saat beberapa mesin lain menyala bersamaan tegangan bus turun ke V_start = 0,82 pu, sehingga torsi asut jatuh ke 0,82^2 = 67,2% dan waktu start melonjak menjadi t_start_baru ≈ 7 / 0,672 = 10,4 detik (memicu trip dini pada relai Kelas 10). Latihan: hitung persen torsi tersisa dan t_start_baru jika V_start = 0,85 pu dan t_start_nom = 8 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9C (Pengaruh Tegangan Jatuh Saat Start terhadap Torsi dan Waktu Akselerasi): Berfokus pada proteksi locked rotor (50LR), jam/stall (51LR), dan start berat; koordinasi kurva TCC dibahas di Bab 10. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis trip palsu saat start pada komisioning panel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung memvonis motor atau relai rusak tanpa mengukur tegangan bus sesaat pada terminal starter ketika start.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Underload / Beban Kering (ANSI 37)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pompa kehilangan air (dry running), sabuk putus, atau poros patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan ambang arus bawah (undercurrent) untuk melindungi pompa dan peralatan mekanis dari beban kosong.</p>
  <h4>Poin bahasan</h4><p>Kebalikan dari overload, penurunan arus tiba-tiba di bawah arus tanpa-beban atau batas operasi minimum menandakan pompa kehilangan pancingan (dry run), sabuk konveyor putus, atau pipa hisap tertutup. Proteksi ANSI 37 memutus motor sebelum segel mekanis pompa rusak akibat panas kering. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_NL: arus tanpa beban motor (pu). I_UL_set: ambang trip undercurrent (pu). t_UL: waktu tunda (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang tipikal: I_UL_set ≈ (0,6 sampai 0,75) x I_load_normal, dengan syarat I_UL_set &gt; I_NL_motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa sentrifugal beroperasi normal pada 45 A dengan arus tanpa-beban motor I_NL = 16 A dan arus saat kering (dry run) ~20 A; maka setelan I_UL_set = 26 A dengan waktu tunda t_UL = 5 detik akan memutus pompa kering tanpa terganggu fluktuasi aliran normal. Latihan: tentukan I_UL_set yang tepat untuk kipas berarus normal 60 A, arus sabuk putus 22 A, dan arus tanpa-beban 18 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9D (Proteksi Underload / Beban Kering (ANSI 37)): Berfokus pada proteksi locked rotor (50LR), jam/stall (51LR), dan start berat; koordinasi kurva TCC dibahas di Bab 10. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan lapis proteksi motor pada aplikasi pompa dan kipas industri di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetel I_UL_set di bawah arus tanpa-beban sehingga relai tidak pernah mendeteksi sabuk penggerak yang putus.</p>
  </details>
  <details>
  <summary><h3>E. Batas Jumlah Start dan Penguncian Restart (ANSI 66)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan termal kumulatif akibat start-stop berulang dalam satu jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonfigurasi batas jumlah start dingin/hangat per jam serta waktu jeda antar-start (time between starts).</p>
  <h4>Poin bahasan</h4><p>Setiap kali motor di-start langsung, energi panas yang tersimpan di belitan setara beberapa menit operasi beban lebih berat. Fungsi ANSI 66 membatasi maksimum jumlah start per jam (misalnya 3 start dingin atau 2 start hangat) dan menerapkan waktu kunci restart (anti-cycling) bila batas terlampaui. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_cold: batas start dari dingin per jam. N_hot: batas start dari hangat per jam. t_wait: waktu tunda antar-start (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total energi start berturut-turut: E_tot = N_start x (I_start^2 x t_start); t_wait_min = 60 / N_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor memiliki batas N_hot = 2 start/jam berturut-turut dengan waktu tunggu pendinginan minimum t_wait = 15 menit antar-start. Jika operator gagal menyalakan pompa pada t = 0 dan t = 16 menit, upaya ketiga otomatis diblokir oleh fungsi ANSI 66 hingga t = 60 menit (sisa lockout 44 menit). Latihan: hitung waktu tunggu minimum antar-start dan lockout sisa jika N_hot = 3 start/jam dan tiga start terjadi pada menit ke-0, 12, dan 25.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9E (Batas Jumlah Start dan Penguncian Restart (ANSI 66)): Berfokus pada proteksi locked rotor (50LR), jam/stall (51LR), dan start berat; koordinasi kurva TCC dibahas di Bab 10. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Bekerja berdampingan dengan model memori termal TCU dan waktu pendinginan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksa tombol override saat fungsi ANSI 66 aktif yang dapat memecahkan sambungan ujung batang rotor (end-ring cracking).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Koordinasi Kurva Waktu-Arus (TCC) Sistem Proteksi Motor</h2></summary>
<p><strong>Catatan:</strong> Menyelaraskan kurva overload, locked rotor, SCPD, serta pemutus induk pada satu bidang log-log.</p>
  <details>
  <summary><h3>A. Urutan Koordinasi Kurva dari Bawah ke Atas (Log-Log Plot)</h3></summary>
  <p><strong>Catatan:</strong> Penempatan kurva start, overload, kurva kerusakan, dan SCPD secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi urutan kiri-ke-kanan kurva waktu-arus pada bidang log-log agar tidak terjadi trip palsu maupun celah proteksi.</p>
  <h4>Poin bahasan</h4><p>Urutan ideal dari kiri/bawah ke kanan/atas pada koordinat waktu-arus adalah: (1) kurva arus asut motor, (2) kurva proteksi overload/locked rotor relai, (3) kurva batas kerusakan termal motor, dan (4) kurva proteksi hubung singkat (SCPD) yang memotong di atas arus locked rotor maksimum. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_LR_max: arus rotor terkunci maksimum (A). I_inst: pickup seketika pemutus hubung singkat (A). t_margin: selisih waktu aman (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koordinasi asimetri: I_inst ≥ 1,25 x √2 x I_LR (untuk pemutus magnetik) atau t_trip_relai &lt; 0,85 x t_damage.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 45 kW (I_FLA = 82 A) memiliki arus rotor terkunci simetris I_LR = 6,5 x 82 = 533 A; dengan faktor asimetri dan margin aman 1,7x, pickup magnetik instan MCCB harus disetel di atas I_inst ≥ 1,7 x 533 = 906 A (umumnya dipilih 1.000 A atau ~12,2 x FLA). Latihan: hitung ambang minimum pickup instan MCCB (faktor 1,7x) untuk motor dengan I_FLA = 65 A dan I_LR = 6,2 x FLA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10A (Urutan Koordinasi Kurva dari Bawah ke Atas (Log-Log Plot)): Berfokus pada koordinasi kurva waktu-arus (TCC) proteksi motor; proteksi ground fault 50G/51G dibahas di Bab 11. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi pemilihan rating SCPD pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetel pickup instan pemutus terlalu rendah di dekat I_LR sehingga pemutus sering trip pada puncak gelombang asut pertama.</p>
  </details>
  <details>
  <summary><h3>B. Titik Potong Antara Relai Overload dan SCPD (Takeover Current)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kontaktor tidak dipaksa memutus arus di atas kapasitas breaking AC-3/AC-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung titik potong (takeover current) antara kurva relai overload dan kurva sekring atau MCCB.</p>
  <h4>Poin bahasan</h4><p>Arus hubung singkat kecil hingga sedang di bawah titik potong (takeover current, I_takeover) diputus oleh kontaktor yang diperintah relai overload. Oleh karena itu, nilai I_takeover harus selalu berada di bawah kapasitas pemutusan aman kontaktor (I_c_contactor, biasanya 8x–10x rating AC-3). Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_takeover: arus saat t_trip_overload = t_clearing_SCPD (A). I_c_max: kapasitas pemutusan kontaktor (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman kontaktor: I_takeover ≤ I_c_max_contactor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontaktor 50 A (AC-3) memiliki kapasitas pemutusan aman I_c_max = 8 x 50 = 400 A. Pada kombinasi dengan MCCB tertentu, kurva relai overload dan kurva termal-magnetik MCCB berpotongan pada I_takeover = 360 A (t = 1,8 s); karena 360 A ≤ 400 A, kontaktor terlindungi dengan baik. Latihan: periksa apakah kombinasi dengan I_takeover = 520 A aman untuk kontaktor AC-3 ber-rating 60 A (I_c_max = 8 x I_e).</p>
  <h4>Batas Cakupan</h4><p>Subbab 10B (Titik Potong Antara Relai Overload dan SCPD (Takeover Current)): Berfokus pada koordinasi kurva waktu-arus (TCC) proteksi motor; proteksi ground fault 50G/51G dibahas di Bab 11. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan syarat koordinasi Tipe 1 dan Tipe 2 IEC 60947-4-1 dari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekring atau MCCB terlalu besar sehingga I_takeover melebihi kapasitas pemutusan kontaktor dan memicu las kontak (contact welding).</p>
  </details>
  <details>
  <summary><h3>C. Margin Waktu Selektivitas Terhadap Pemutus Induk (Incomer MCCB)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar gangguan pada satu motor tidak memadamkan seluruh panel MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung selisih waktu (grading margin) antara proteksi feeder motor dan pemutus utama panel MCC.</p>
  <h4>Poin bahasan</h4><p>Agar gangguan hubung singkat atau stall pada satu motor hanya memutus feeder motor tersebut, kurva proteksi feeder harus berada di bawah kurva pemutus utama dengan jarak waktu minimum 0,15–0,25 detik untuk pemutus elektronik atau 0,3–0,4 detik untuk kombinasi elektromekanis. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_upstream: waktu trip pemutus utama (s). t_feeder: waktu clearing proteksi cabang motor (s). CTI: Coordinating Time Interval (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>CTI = t_upstream - t_feeder ≥ 0,20 s (untuk relai elektronik modern).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada arus gangguan 2.000 A di feeder motor, MCCB cabang memutus dalam t_feeder = 0,04 detik; apabila pemutus utama panel MCC memiliki waktu tunda short-time t_upstream = 0,30 detik, maka margin selektivitas CTI = 0,30 - 0,04 = 0,26 detik (memenuhi syarat ≥ 0,20 detik). Latihan: hitung CTI dan nilai kecukupannya jika t_feeder = 0,08 detik dan t_upstream = 0,25 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10C (Margin Waktu Selektivitas Terhadap Pemutus Induk (Incomer MCCB)): Berfokus pada koordinasi kurva waktu-arus (TCC) proteksi motor; proteksi ground fault 50G/51G dibahas di Bab 11. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Mencegah downtime produksi total pada studi kasus MCC Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan elemen trip instan tanpa tunda pada incomer MCCB yang melumpuhkan seluruh jalur saat terjadi hubung singkat cabang.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Waktu Operasi pada Arus Beban Lebih Menengah (2x–4x FLA)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan relai overload lebih cepat dari kerusakan termal kabel feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kurva trip relai overload terhadap kapasitas termal adiabatik kabel daya pada beban lebih menengah.</p>
  <h4>Poin bahasan</h4><p>Selain melindungi motor, relai overload yang disetel tepat harus melindungi kabel tembaga/PVC/XLPE feeder motor dari panas berlebih kontinu dan hubung singkat rendah. Waktu trip relai pada 3x atau 4x FLA harus selalu berada jauh di bawah batas adiabatik kabel (I^2t ≤ k^2 S^2). Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>k: konstanta material/isolasi kabel (115 untuk Cu/PVC, 143 untuk Cu/XLPE). S: luas penampang kabel (mm^2). t_kabel: batas waktu adiabatik (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_kabel = (k x S / I)^2; syarat aman: t_trip_relai(I) &lt; t_kabel(I).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: feeder motor 37 kW memakai kabel Cu/XLPE 25 mm^2 (k = 143), sehingga energi batas kabel k^2 S^2 = (143 x 25)^2 = 12,78 x 10^6 A^2·s. Pada arus beban lebih 4x FLA (4 x 70 = 280 A), batas aman kabel adalah t_kabel = 12,78e6 / 280^2 = 163 detik, jauh lebih panjang dari waktu trip relai Kelas 10 (~25–30 detik). Latihan: hitung t_kabel pada arus 350 A untuk kabel Cu/PVC 16 mm^2 (k = 115).</p>
  <h4>Batas Cakupan</h4><p>Subbab 10D (Evaluasi Waktu Operasi pada Arus Beban Lebih Menengah (2x–4x FLA)): Berfokus pada koordinasi kurva waktu-arus (TCC) proteksi motor; proteksi ground fault 50G/51G dibahas di Bab 11. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan koordinasi SCPD dan penampang konduktor di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan ukuran penampang kabel karena mengandalkan proteksi overload padahal arus gangguan rendah melampaui batas suhu isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan Dokumen Kurva TCC untuk Persetujuan Konsultan</h3></summary>
  <p><strong>Catatan:</strong> Standar penyajian label, tegangan referensi, dan verifikasi lembar data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar kelengkapan wajib pada gambar kurva koordinasi proteksi (TCC) sebelum tahap fabrikasi panel.</p>
  <h4>Poin bahasan</h4><p>Dokumen TCC yang siap disetujui konsultan harus mencantumkan tegangan referensi (mis. 400 V AC), arus hubung singkat prospektif maksimum dan minimum, merk/tipe/kurva pabrikan setiap perangkat (sekring, MCCB, relai overload), serta tabel rangkuman setelan (setting sheet) yang siap diinput saat komisioning. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc_max: arus gangguan maksimum dekat trafo (kA). I_sc_min: arus gangguan ujung kabel terjauh (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sensitivitas minimum: I_sc_min ≥ 1,25 x pickup_magnetik_SCPD (memastikan trip cepat di ujung kabel).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah feeder pompa jarak jauh sepanjang 120 m memiliki arus gangguan minimum di terminal motor I_sc_min = 1,45 kA (1.450 A), sedangkan MCCB disetel pickup instan pada 1.000 A; rasio = 1.450 / 1.000 = 1,45 ≥ 1,25 sehingga MCCB dijamin trip magnetik seketika. Latihan: periksa apakah pickup instan 1.250 A masih sensitif untuk I_sc_min = 1.500 A (batas rasio ≥ 1,25).</p>
  <h4>Batas Cakupan</h4><p>Subbab 10E (Penyusunan Dokumen Kurva TCC untuk Persetujuan Konsultan): Berfokus pada koordinasi kurva waktu-arus (TCC) proteksi motor; proteksi ground fault 50G/51G dibahas di Bab 11. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian tak terpisahkan dari paket pengujian FAT/SAT pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva TCC tanpa menyertakan batas kurva arus start dan arus gangguan minimum pada motor terjauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Proteksi Ground Fault Motor (50G/51G) dan Core Balance CT</h2></summary>
<p><strong>Catatan:</strong> Membahas deteksi gangguan hubung singkat ke tanah pada stator dan kabel motor menggunakan CBCT serta skema residual, berikut batasan arus bocor dan stabilitas terhadap arus inrush.</p>
  <details>
  <summary><h3>A. Karakteristik Gangguan Tanah Stator dan Pengaruh Pentanahan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar arus gangguan tanah berdasarkan sistem TN, TT, IT, dan pentanahan resistansi rendah atau tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana sistem pentanahan menentukan arus gangguan tanah motor dan batas sensitivitas proteksi 50G/51G.</p>
  <h4>Poin bahasan</h4><p>Gangguan tanah stator merupakan salah satu mode kegagalan isolasi paling sering akibat degradasi termal, kelembapan, dan kontaminasi. Pada sistem solid grounded (TN), arus gangguan dapat mencapai ratusan hingga ribuan ampere dan berpotensi merusak inti laminasi stator dengan cepat. Pada sistem low-resistance grounded (LRG) atau high-resistance grounded (HRG), arus gangguan dibatasi oleh resistor netral sehingga membutuhkan proteksi sensitif. Pemilihan setelan waktu dan arus harus mempertimbangkan risiko kerusakan termal besi stator. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_g adalah arus gangguan tanah (A); R_n adalah resistansi pentanahan netral (Ω); V_ln adalah tegangan fasa-netral (V); t_clr adalah waktu pemutusan gangguan (s); E_arc adalah energi gangguan busur (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_g ≈ V_ln / (R_n + Z_f) dengan Z_f impedansi gangguan; batas energi kerusakan inti didekati oleh I_g^2 · t_clr ≤ K_Fe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor 400 V (V_ln = 231 V) pada sistem HRG memiliki R_n = 46 Ω dan Z_f = 0 Ω. Arus gangguan tanah maksimum I_g = 231 / 46 = 5,02 A. Jika relai trip pada 0,8 s, nilai I_g^2 · t = 5,02^2 × 0,8 = 20,2 A^2·s. Latihan: Sistem 690 V (V_ln = 398 V) menggunakan LRG R_n = 10 Ω dengan impedansi gangguan 3,2 Ω. Hitung arus gangguan tanah I_g dan nilai I_g^2 · t jika waktu pemutusan 0,5 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11A (Karakteristik Gangguan Tanah Stator dan Pengaruh Pentanahan Sistem): Berfokus pada proteksi ground fault (50G/51G) dan Core Balance CT (CBCT); koordinasi SCPD Tipe 1/2 dibahas di Bab 12. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Dasar koordinasi TCC dari Bab 10 menjadi acuan waktu trip gangguan tanah agar tidak mendahului proteksi kabel cabang bila diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan setelan ground fault terlalu tinggi pada sistem HRG sehingga gangguan tanah kecil tidak pernah terdeteksi sampai meluas menjadi gangguan fasa-ke-fasa.</p>
  </details>
  <details>
  <summary><h3>B. Skema Residual 3-CT versus Core Balance CT (CBCT)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi, sensitivitas, dan kerentanan false trip antara skema residual dan trafo arus urutan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih topologi sensor arus tanah antara residual 3-CT dan CBCT sesuai kebutuhan sensitivitas dan arus start motor.</p>
  <h4>Poin bahasan</h4><p>Skema residual menjumlahkan arus sekunder tiga CT fasa sehingga secara ideal bernilai nol saat kondisi seimbang. Namun ketidakcocokan rasio dan saturasi asimetris CT saat start DOL dapat menghasilkan arus semu (false residual current) yang memicu trip palsu. Core Balance CT (CBCT) melingkupi ketiga konduktor fasa sekaligus sehingga hanya membaca fluks resultan urutan nol. Oleh karena itu CBCT mampu mendeteksi arus tanah sangat kecil (mulai sekitar 0,1 A hingga beberapa ampere) secara stabil. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_res adalah arus residual (A); I_0 adalah arus urutan nol (A); I_err adalah arus kesalahan akibat saturasi CT (A); I_set,g adalah setelan trip ground fault (A); k_sec adalah faktor keamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_res = |I_a + I_b + I_c| = 3 · I_0; syarat stabilitas residual: I_set,g ≥ k_sec · I_err,max saat I_start = 6–8 × FLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor FLC 200 A memakai tiga CT fasa 250/5 A dengan arus start 1.400 A. Jika kesalahan saturasi asimetris mencapai 8% dari I_start, maka I_err = 0,08 × 1.400 = 112 A. Dengan faktor keamanan 1,25, setelan residual minimum 140 A (70% FLC), jauh lebih kasar dibanding CBCT yang dapat disetel 10 A (5% FLC). Latihan: Motor FLC 120 A memiliki arus start 780 A dan kesalahan ketidakseimbangan CT 6%. Hitung setelan minimum skema residual dengan faktor keamanan 1,2.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11B (Skema Residual 3-CT versus Core Balance CT (CBCT)): Berfokus pada proteksi ground fault (50G/51G) dan Core Balance CT (CBCT); koordinasi SCPD Tipe 1/2 dibahas di Bab 12. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Saturasi CT dan pemilihan kelas akurasi dari Bab 7 secara langsung menentukan batas bawah setelan skema residual.</p>
  <h4>Kesalahan umum</h4><p>Memasang CBCT di sekeliling kabel berpelindung (screen/armor) tanpa mengembalikan kawat ground shield melalui jendela CBCT sehingga arus bocor shield terbaca sebagai gangguan stator.</p>
  </details>
  <details>
  <summary><h3>C. Instalasi Konduktor Kabel, Pelindung (Shield), dan Pembumian pada CBCT</h3></summary>
  <p><strong>Catatan:</strong> Aturan fisik pemasangan CBCT pada panel MCC untuk menghilangkan arus pembatalan dan kopling elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik perutean kabel daya, shield, dan konduktor PE yang benar melewati jendela CBCT.</p>
  <h4>Poin bahasan</h4><p>Ketiga konduktor fasa motor wajib menembus jendela CBCT pada arah yang sama agar fluks beban normal saling meniadakan. Jika kabel menggunakan pelindung logam (shield atau armor), konduktor pembumian pelindung harus ditarik kembali melewati jendela CBCT sebelum menuju bus PE agar arus balik pelindung tidak terbaca sebagai arus urutan nol. Konduktor fasa harus diposisikan seterpusat mungkin terhadap inti CBCT untuk meminimalkan kesalahan posisi. Jarak minimum terhadap busbar arus besar di luar jendela perlu dijaga agar tidak terjadi induksi silang. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sh adalah arus induksi pelindung kabel (A); I_PE adalah arus ke tanah melalui konduktor proteksi (A); d_cen adalah eksentrisitas konduktor di dalam jendela CT (mm); I_f adalah arus gangguan aktual (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan fluks bersih: ΣI_jendela = (I_a + I_b + I_c + I_sh_masuk) − I_sh_balik = I_f (bila sh dikembalikan melewati jendela).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada kabel motor sepanjang 120 m, arus kapasitif pelindung saat start terukur I_sh = 1,4 A sementara setelan CBCT adalah 1,0 A. Bila kawat tanah pelindung dibumikan langsung setelah melewati jendela tanpa dikembalikan, fluks bersih terbaca 1,4 A sehingga terjadi trip palsu. Setelah dikembalikan melewati jendela, pembacaan bersih menjadi 1,4 − 1,4 = 0,0 A. Latihan: Sebuah kabel motor memiliki arus bocor shield 2,2 A dan setelan CBCT 1,5 A. Jelaskan hasil pembacaan bersih CBCT sebelum dan sesudah pengembalian konduktor ground shield.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11C (Instalasi Konduktor Kabel, Pelindung (Shield), dan Pembumian pada CBCT): Berfokus pada proteksi ground fault (50G/51G) dan Core Balance CT (CBCT); koordinasi SCPD Tipe 1/2 dibahas di Bab 12. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pemasangan kabel daya pada MCC harus selaras dengan tata letak kompartemen kabel yang dibahas lebih lanjut di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konduktor PE utama motor ke dalam jendela CBCT bersama ketiga fasa sehingga arus gangguan yang kembali lewat PE saling meniadakan dan relai gagal trip.</p>
  </details>
  <details>
  <summary><h3>D. Setelan Kurva 50G/51G, Tunda Waktu, dan Imunitas Arus Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang arus pick-up dan waktu tunda agar kebal terhadap kapasitansi kabel panjang serta lonjakan transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung setelan arus pick-up dan waktu tunda proteksi 50G/51G agar aman terhadap arus kapasitif kabel motor.</p>
  <h4>Poin bahasan</h4><p>Setiap kabel motor memiliki kapasitansi terhadap tanah yang mengalirkan arus pengisian (charging current) secara kontinu dan meningkat saat terjadi gangguan tanah di penyulang lain. Setelan pick-up ground fault harus berada di atas nilai arus kapasitif normal maupun transien dengan margin memadai. Pada relai elektronik modern, elemen 50G (instantaneous/definite time) biasanya diberi tunda waktu 0,05–0,2 s untuk melewati lonjakan transien awal. Elemen 51G digunakan bila koordinasi bertingkat dengan relai penyulang hulu diperlukan. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_c adalah arus pengisian kapasitif fasa-tanah (A); C_0 adalah kapasitansi urutan nol per kilometer (μF/km); L adalah panjang kabel (km); f adalah frekuensi sistem (Hz); I_pickup,g adalah ambang pick-up 50G/51G (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_c = 2 · π · f · C_0 · L · V_ln; rekomendasi setelan: I_pickup,g ≥ 1,5 × 3 · I_c (bila terjadi pergeseran netral).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor 400 V (V_ln = 231 V, 50 Hz) disuplai kabel sepanjang 0,25 km dengan C_0 = 0,4 μF/km. Arus kapasitif per fasa I_c = 2 × 3,1416 × 50 × 0,4×10^-6 × 0,25 × 231 = 0,0072 A (7,2 mA). Pada kondisi normal nilai ini sangat kecil; namun bila motor disuplai sistem 6,6 kV (V_ln = 3.810 V) dengan panjang 1,2 km dan C_0 = 0,5 μF/km, I_c = 0,718 A sehingga 3·I_c = 2,16 A dan setelan minimum disarankan 3,24 A. Latihan: Hitung I_c dan setelan minimum I_pickup,g untuk motor 3,3 kV (V_ln = 1.905 V, 50 Hz) dengan panjang kabel 0,8 km dan C_0 = 0,45 μF/km.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11D (Setelan Kurva 50G/51G, Tunda Waktu, dan Imunitas Arus Kapasitif): Berfokus pada proteksi ground fault (50G/51G) dan Core Balance CT (CBCT); koordinasi SCPD Tipe 1/2 dibahas di Bab 12. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Panjang kabel dan kapasitansi ini juga berinteraksi dengan proteksi ketidakseimbangan arus (ANSI 46) pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai setelan tunda waktu 0,00 s tanpa filter harmonisa pada relai 50G sehingga lonjakan arus harmonisa urutan ketiga atau kapasitif saat switching kontaktor memicu nuisance tripping.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Proteksi Ground Fault dengan Kontaktor dan Pemutus Arus</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perangkat pemutus mampu memotong arus gangguan tanah tanpa melebihi kapasitas breaking kontaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa pemutus arus gangguan tanah selalu terkoordinasi dengan kemampuan pemutusan kontaktor sesuai IEC 60947-4-1.</p>
  <h4>Poin bahasan</h4><p>Pada rangkaian starter DOL dengan kontaktor, kemampuan pemutusan arus lebih kontaktor umumnya terbatas sekitar 8–10 kali arus operasional motor (kategori AC-3). Bila arus gangguan tanah melebihi kapasitas breaking kontaktor, relai overload atau relai ground fault tidak boleh memerintahkan kontaktor membuka secara langsung. Pemutusan gangguan besar harus diserahkan kepada pemutus hulu (MCCB atau sekering SCPD) yang memiliki kapasitas pemutusan tinggi. Pada relai modern, fitur inhibisi ground fault blocking dipakai untuk menahan trip kontaktor pada arus di atas batas pemutusannya. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_brk,k adalah kapasitas pemutusan kontaktor (A); I_g,max adalah arus gangguan tanah maksimum (A); I_block adalah ambang inhibisi trip kontaktor (A); t_scpd adalah waktu pemutusan SCPD (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: trip kontaktor hanya diizinkan bila I_g ≤ I_brk,k; bila I_g lebih besar dari I_block, relai menahan sinyal koil kontaktor hingga SCPD bekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Starter motor FLC 65 A menggunakan kontaktor AC-3 dengan kapasitas pemutusan 10 × 65 = 650 A. Jika arus gangguan tanah hubung singkat sistem TN mencapai 4.200 A, kontaktor dilarang memutus arus tersebut. Relai disetel dengan fungsi block pada 550 A dan tunda waktu 0,15 s sehingga MCCB hulu memutus gangguan 4.200 A dalam 0,02 s. Latihan: Motor FLC 95 A memiliki kontaktor dengan batas breaking 8 × FLC dan arus gangguan tanah maksimum 3.500 A. Tentukan batas aman I_block (margin 15% di bawah batas breaking) dan perangkat mana yang harus memutus gangguan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11E (Koordinasi Proteksi Ground Fault dengan Kontaktor dan Pemutus Arus): Berfokus pada proteksi ground fault (50G/51G) dan Core Balance CT (CBCT); koordinasi SCPD Tipe 1/2 dibahas di Bab 12. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Koordinasi Tipe 1 dan Tipe 2 antara SCPD, kontaktor, dan relai overload dirinci secara sistematis pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran relai 50G langsung ke koil kontaktor pada sistem TN berarus hubung singkat tinggi sehingga kontak kontaktor meleleh dan menimbulkan busur api di dalam kompartemen MCC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: SCPD dan Koordinasi Proteksi Tipe 1 dan Tipe 2 (IEC 60947-4-1)</h2></summary>
<p><strong>Catatan:</strong> Membahas peran Short-Circuit Protective Device (MCCB, MPCBs, dan sekering aM/gG) bersama kontaktor dan relai overload untuk memenuhi persyaratan keselamatan serta keberlanjutan operasi IEC 60947-4-1.</p>
  <details>
  <summary><h3>A. Perbedaan Fundamental Koordinasi Tipe 1 dan Tipe 2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria kerusakan yang diizinkan pasca gangguan hubung singkat menurut standar IEC 60947-4-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan persyaratan teknis, keamanan, dan kesiapan operasi kembali antara koordinasi Tipe 1 dan Tipe 2.</p>
  <h4>Poin bahasan</h4><p>Dalam koordinasi Tipe 1, setelah terjadi hubung singkat, kontaktor dan relai overload diperbolehkan mengalami kerusakan komponen selama tidak menimbulkan bahaya bagi personel atau merusak peralatan lain di luar selungkup. Perbaikan atau penggantian kontaktor maupun relai mungkin diperlukan sebelum motor dapat dioperasikan kembali. Pada koordinasi Tipe 2, tidak boleh ada kerusakan berarti pada relai overload atau bagian lain, kecuali pengelasan ringan pada kontak kontaktor yang mudah dipisahkan tanpa deformasi. Koordinasi Tipe 2 sangat disarankan untuk lini produksi kontinu dengan biaya downtime tinggi. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_q adalah arus hubung singkat terkoordinasi (kA); I_r adalah arus setelan relai overload (A); T1 adalah koordinasi Tipe 1; T2 adalah koordinasi Tipe 2; t_downtime adalah durasi henti operasi (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan ekonomis sederhana: nilai risiko tahunan = f_sc · (C_komponen + t_downtime · C_produksi) dibandingkan terhadap selisih harga paket Tipe 2 minus Tipe 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selisih biaya paket Tipe 2 dibanding Tipe 1 untuk starter motor 75 kW adalah Rp3.500.000. Bila biaya henti produksi Rp12.000.000/jam dan penggantian starter Tipe 1 pascagangguan membutuhkan 2 jam serta komponen Rp4.500.000, maka sekali gangguan menimbulkan kerugian Rp28.500.000 (8,1× lebih mahal dari selisih investasi). Latihan: Bandingkan selisih investasi Rp1.800.000 untuk starter Tipe 2 terhadap potensi kerugian bila downtime 1,5 jam bernilai Rp6.000.000/jam dan biaya komponen Rp2.200.000.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12A (Perbedaan Fundamental Koordinasi Tipe 1 dan Tipe 2): Berfokus pada SCPD serta koordinasi Tipe 1 dan Tipe 2 IEC 60947-4-1; proteksi suhu langsung PTC/RTD dibahas di Bab 13. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan standar IEC 60947-4-1 dari Bab 2 menjadi payung hukum dan pengujian laboratorium untuk klaim koordinasi pabrikan.</p>
  <h4>Kesalahan umum</h4><p>Mencampur komponen lintas merek (misalnya MCCB merek A dengan kontaktor merek B) lalu mengklaim koordinasi Tipe 2 tanpa tabel uji pabrikan yang sah.</p>
  </details>
  <details>
  <summary><h3>B. Energi Lolos (Let-Through I^2t) dan Pembatasan Arus oleh SCPD</h3></summary>
  <p><strong>Catatan:</strong> Menilai kecocokan karakteristik pembatasan arus sekering atau MCCB terhadap ketahanan termal elemen pemanas relai overload.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa energi lolos (I^2t) SCPD berada di bawah batas tahanan relai overload pada arus hubung singkat prospektif.</p>
  <h4>Poin bahasan</h4><p>Relai overload termal memiliki elemen pemanas resistif berpenampang kecil yang mudah putus atau berubah kalibrasi jika dilalui energi hubung singkat berlebih. Sekering kelas aM atau gG serta MCCB current-limiting memotong puncak arus sebelum gelombang pertama selesai sehingga nilai I^2t lolos menjadi rendah. Kurva let-through I^2t SCPD harus selalu dibandingkan dengan nilai ketahanan maksimum I^2t relai overload yang tercantum pada katalog pabrikan. Koordinasi hanya sah jika I^2t SCPD tetap di bawah batas ketahanan relai hingga level I_q yang ditargetkan. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I^2t_scpd adalah energi lolos maksimum SCPD (A^2·s); I^2t_olr adalah batas ketahanan termal relai overload (A^2·s); I_p adalah puncak arus hubung singkat (kA); I_k adalah arus hubung singkat prospektif RMS (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat mutlak proteksi relai: I^2t_scpd(I_k) ≤ I^2t_olr dan I_p,cut-off ≤ I_p,max_olr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor FLC 40 A memiliki relai overload dengan ketahanan I^2t_olr = 18.000 A^2·s pada gangguan 50 kA. Sekering aM 63 A membatasi I^2t menjadi 11.200 A^2·s, sedangkan MCCB termal-magnetik tipe standar meloloskan 24.500 A^2·s. Dengan demikian sekering aM 63 A memenuhi syarat koordinasi Tipe 2 (margin 37,8%), sedangkan MCCB standar berisiko merusak relai. Latihan: Relai overload memiliki batas I^2t_olr = 32.000 A^2·s. Bandingkan dua pilihan SCPD dengan let-through 27.500 A^2·s dan 35.800 A^2·s, serta hitung persentase margin masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12B (Energi Lolos (Let-Through I^2t) dan Pembatasan Arus oleh SCPD): Berfokus pada SCPD serta koordinasi Tipe 1 dan Tipe 2 IEC 60947-4-1; proteksi suhu langsung PTC/RTD dibahas di Bab 13. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data I^2t ini melengkapi analisis kurva TCC di Bab 10 yang biasanya hanya akurat pada rentang waktu di atas 0,01 detik.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perpotongan kurva TCC konvensional untuk memastikan koordinasi Tipe 2 di bawah 10 ms tanpa memeriksa grafik energi lolos I^2t dan arus cut-off puncak.</p>
  </details>
  <details>
  <summary><h3>C. Sekering Kelas aM dan gG dalam Rangkaian Proteksi Motor</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe dan rating sekering yang tepat untuk menghindari putus dini saat start namun tetap cepat pada hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ukuran sekering aM maupun gG berdasarkan arus start motor, durasi akselerasi, dan kapasitas hubung singkat.</p>
  <h4>Poin bahasan</h4><p>Sekering gG adalah sekering full-range yang melindungi terhadap beban lebih maupun hubung singkat, tetapi umumnya harus berukuran 1,5–2,0 kali FLC agar tahan lonjakan arus start motor. Sekering aM (accompanied motor) adalah sekering partial-range yang dirancang khusus menahan arus start berulang dan hanya bekerja pada arus di atas sekitar 4 kali ratingnya untuk hubung singkat. Oleh karena itu sekering aM dapat dipilih lebih dekat ke arus nominal motor (sekitar 1,0–1,25 kali FLC) dan memberikan ukuran fisik serta I^2t lolos lebih kecil. Sekering aM wajib selalu dipasang seri dengan relai overload karena tidak memproteksi beban lebih. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_n,f adalah rating arus sekering (A); I_start adalah arus start motor (A); t_start adalah waktu start (s); k_start adalah faktor penuaan termal start berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan start: I_start · √t_start dibandingkan kurva leleh minimum sekering dengan faktor margin minimal 1,15–1,25 (untuk aM biasanya I_n,f ≈ 1,0–1,25 × FLC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor FLC 55 A memiliki arus start 385 A selama 8 s. Jika menggunakan sekering aM 63 A, rasio I_start / I_n,f = 385 / 63 = 6,11. Pada kurva waktu-arus aM, pada 6,11 × I_n waktu leleh minimum melebihi 25 s sehingga aman terhadap start 8 s (margin lebih dari 3×). Sebagai perbandingan, sekering gG harus dinaikkan ke sekitar 100 A agar tidak meleleh saat start. Latihan: Motor FLC 82 A memiliki arus start 533 A selama 10 s. Tentukan rating sekering aM standar (80 A atau 100 A) yang disarankan dan hitung rasio I_start / I_n,f untuk kedua pilihan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12C (Sekering Kelas aM dan gG dalam Rangkaian Proteksi Motor): Berfokus pada SCPD serta koordinasi Tipe 1 dan Tipe 2 IEC 60947-4-1; proteksi suhu langsung PTC/RTD dibahas di Bab 13. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan sekering aM harus selalu berpasangan dengan kurva overload Bab 6 atau Bab 3 karena fungsi beban lebih sepenuhnya didelegasikan ke relai.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekering aM tanpa relai overload dengan anggapan sekering tersebut mampu melindungi lilitan motor dari beban lebih 130%.</p>
  </details>
  <details>
  <summary><h3>D. MCCB Magnetic-Only versus Motor Protection Circuit Breaker (MPCB)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi keuntungan teknis pemutus khusus motor untuk efisiensi ruang panel dan koordinasi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penggunaan kombinasi MCCB magnetic-only + kontaktor + relai overload terhadap MPCB terpadu.</p>
  <h4>Poin bahasan</h4><p>MCCB magnetic-only (MA) menghilangkan elemen termal ganda sehingga mengurangi disipasi panas dan menghindari tumpang tindih kurva beban lebih dengan relai overload. Ambang trip magnetiknya disetel sekitar 12–14 kali FLC agar meloloskan arus asimetris inrush awal motor. Motor Protection Circuit Breaker (MPCB) menggabungkan fungsi isolasi, proteksi hubung singkat magnetik, dan proteksi beban lebih termal atau elektronik dalam satu unit ringkas. Untuk daya besar di atas sekitar 45–55 kW atau motor yang memerlukan komunikasi jaringan, kombinasi MCCB magnetik plus kontaktor dan relai elektronik lebih fleksibel. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_m adalah setelan trip magnetik sesaat (A); I_inrush,pk adalah puncak arus inrush sub-transien (A); P_loss adalah daya rugi termal perangkat (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan aman magnetic trip: I_m ≥ 1,25 × √2 × I_start,RMS ≈ 1,77 × I_start (atau rekomendasi katalog 12–14 × FLC pada tegangan 400 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor 30 kW, 400 V, FLC 56 A memiliki arus start simetris 392 A (7 × FLC). Puncak arus asimetris pertama saat penutupan kontaktor dapat mencapai 1,75 × 392 = 686 A. Setelan magnetik RMS minimum untuk menghindari trip sesaat adalah 1,25 × 392 = 490 A, namun nilai katalog standar umumnya disetel 13 × 56 = 728 A. Latihan: Motor 45 kW, FLC 84 A memiliki arus start 546 A. Hitung estimasi puncak asimetris (faktor 1,8) dan bandingkan terhadap setelan trip magnetik 12 × FLC dan 14 × FLC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12D (MCCB Magnetic-Only versus Motor Protection Circuit Breaker (MPCB)): Berfokus pada SCPD serta koordinasi Tipe 1 dan Tipe 2 IEC 60947-4-1; proteksi suhu langsung PTC/RTD dibahas di Bab 13. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pemanfaatan fitur pemutus termal terpadu ini beririsan erat dengan desain disipasi panas ruang panel MCC di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel trip magnetik MCCB terlalu rendah (misalnya 8 × FLC) sehingga saat motor distart terjadi nuisance trip sesaat akibat lonjakan magnetisasi siklus pertama.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Tabel Koordinasi Pabrikan dan Verifikasi Arus I_q</h3></summary>
  <p><strong>Catatan:</strong> Prosedur membaca matriks koordinasi IEC 60947-4-1 dan memastikan kecocokan tegangan serta kapasitas hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi validitas kombinasi SCPD, kontaktor, dan relai overload menggunakan tabel koordinasi resmi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Tabel koordinasi pabrikan berlaku spesifik untuk tegangan operasional tertentu (misalnya 400/415 V atau 690 V), frekuensi, dan arus hubung singkat teruji (I_q, misalnya 50 kA atau 100 kA). Kombinasi untuk sistem 400 V tidak boleh langsung diasumsikan berlaku pada sistem 690 V karena busur api pemutusan lebih sulit dipadamkan pada tegangan tinggi. Jika arus hubung singkat panel MCC aktual melebihi I_q tabel, koordinasi harus ditingkatkan ke pemutus berkapasitas lebih tinggi atau sekering pembatas arus. Dokumentasi nomor dokumen tabel koordinasi wajib dilampirkan pada berkas penyerahan panel. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc,panel adalah arus hubung singkat prospektif pada busbar MCC (kA); I_q,tabel adalah batas arus hubung singkat teruji pabrikan (kA); U_e adalah tegangan operasional pengenal (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validitas tabel: I_sc,panel ≤ I_q,tabel pada tegangan U_e,sistem ≤ U_e,tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Busbar MCC 400 V disuplai trafo 1.600 kVA dengan impedansi Z_k = 6%. Arus hubung singkat trafo I_sc = (1.600.000 / (√3 × 400)) / 0,06 = 38.490 A (38,5 kA). Paket starter dengan klaim Tipe 2 pada I_q = 50 kA (400 V) memiliki margin aman (50 − 38,5) / 50 = 23,0%. Latihan: Trafo 2.000 kVA, 400 V memiliki Z_k = 5%. Hitung arus hubung singkat prospektif pada busbar dan tentukan apakah tabel koordinasi dengan I_q = 50 kA masih memenuhi syarat.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12E (Membaca Tabel Koordinasi Pabrikan dan Verifikasi Arus I_q): Berfokus pada SCPD serta koordinasi Tipe 1 dan Tipe 2 IEC 60947-4-1; proteksi suhu langsung PTC/RTD dibahas di Bab 13. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data I_sc busbar dan nomor referensi tabel koordinasi ini menjadi bagian wajib dokumen uji FAT dan komisioning pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi arus hubung singkat dari motor-motor induksi besar lain yang terhubung paralel pada busbar MCC saat menghitung I_sc aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Proteksi Suhu Langsung: PTC, PT100, dan Sensor RTD</h2></summary>
<p><strong>Catatan:</strong> Membahas proteksi termal langsung yang tertanam pada lilitan stator dan bantalan motor sebagai pelengkap relai overload berbasis arus saat pendinginan terhambat atau lingkungan ekstrem.</p>
  <details>
  <summary><h3>A. Keterbatasan Proteksi Berbasis Arus dan Keunggulan Sensor Langsung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi gangguan termal yang tidak dapat dideteksi hanya dari pembacaan arus stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skenario gangguan motor yang memerlukan proteksi suhu langsung PTC atau RTD di samping relai overload.</p>
  <h4>Poin bahasan</h4><p>Relai overload termal maupun elektronik mengestimasi suhu stator secara tidak langsung berdasarkan arus dan waktu (I^2t). Apabila lubang ventilasi motor tersumbat debu, kipas pendingin internal patah, atau suhu ruang jauh melebihi desain, lilitan stator dapat mengalami panas berlebih meski arus beban tetap normal atau di bawah FLC. Selain itu, operasi start-stop berulang sangat rapat membuat panas menumpuk lebih cepat daripada model disipasi sederhana. Sensor suhu tertanam mengukur temperatur aktual lilitan dan bantalan secara langsung sehingga memberikan proteksi lapisan kedua yang independen. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_amb adalah suhu ambien aktual (°C); ΔT_rise adalah kenaikan suhu lilitan akibat beban (°C); T_max,ins adalah batas suhu kelas isolasi (°C); T_hot adalah suhu hot-spot lilitan (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_hot = T_amb + ΔT_rise; bila pendinginan turun ke faktor η_cool (kurang dari 1), maka ΔT_rise,baru ≈ ΔT_rise / η_cool.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor kelas isolasi F (batas 155 °C, kenaikan nominal ΔT = 105 °C pada T_amb = 40 °C) beroperasi pada beban nominal namun ventilasi tersumbat sehingga efektivitas pendinginan turun ke 0,75. Kenaikan suhu menjadi 105 / 0,75 = 140 °C sehingga suhu lilitan mencapai 40 + 140 = 180 °C (melebihi batas isolasi 25 °C) meski arus tetap 100% FLC. Latihan: Motor kelas B (batas 130 °C, ΔT_nom = 80 °C pada 40 °C) mengalami penurunan pendinginan menjadi 0,80. Hitung suhu lilitan aktual dan selisihnya terhadap batas isolasi kelas B.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13A (Keterbatasan Proteksi Berbasis Arus dan Keunggulan Sensor Langsung): Berfokus pada proteksi suhu langsung PTC, PT100, dan sensor RTD; antarmuka I/O dan PLC/SCADA dibahas di Bab 14. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Batas suhu kelas isolasi ini merujuk kembali pada konsep umur pakai isolasi hukum Arrhenius pada Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus relai overload berbasis arus dengan alasan motor sudah dilengkapi sensor PTC; sensor PTC memiliki respons lambat saat terjadi locked rotor cepat.</p>
  </details>
  <details>
  <summary><h3>B. Termistor PTC (DIN 44081/44082) dan Relai Pengamat Termistor</h3></summary>
  <p><strong>Catatan:</strong> Membahas karakteristik resistansi non-linear PTC, sambungan tiga fasa seri, dan ambang trip serta reset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja rangkaian seri termistor PTC dan ambang resistansi pada relai termistor standar.</p>
  <h4>Poin bahasan</h4><p>Termistor PTC (Positive Temperature Coefficient) standar DIN 44081/44082 memiliki resistansi rendah sekitar 20–100 Ω per sensor pada suhu normal. Saat suhu lilitan mendekati suhu respons nominal (NAT, misalnya 130 °C atau 150 °C), resistansi melonjak tajam hingga di atas beberapa ribu ohm. Tiga sensor PTC ditanam pada masing-masing fasa lilitan dan dihubungkan seri sehingga gangguan panas di satu fasa saja langsung memicu relai. Relai termistor standar trip saat resistansi total mencapai sekitar 3.000–4.000 Ω dan reset di bawah sekitar 1.500–1.800 Ω, sekaligus mendeteksi putus kabel maupun hubung singkat sensor. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>NAT adalah Nominal Response Temperature (°C); R_25 adalah resistansi pada 25 °C (Ω); R_trip adalah ambang resistansi trip relai (Ω); R_rst adalah ambang reset relai (Ω); R_sc adalah batas deteksi hubung singkat sensor (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga sensor seri pada suhu normal: R_total ≈ 3 × R_sensor; syarat kabel normal: R_sc lebih kecil dari R_total lebih kecil dari R_trip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tiga buah PTC NAT 150 °C masing-masing memiliki resistansi 65 Ω pada 25 °C dihubungkan seri dengan kabel sepanjang 100 m (resistansi bolak-balik kabel 12 Ω). Resistansi total pada 25 °C adalah 3 × 65 + 12 = 207 Ω. Ambang hubung singkat relai umumnya 20 Ω dan trip 3.600 Ω sehingga sistem normal dengan margin luas. Latihan: Jika panjang kabel diperpanjang menjadi 300 m dengan resistansi per 100 m sebesar 14 Ω (bolak-balik) dan tiga PTC memiliki R_25 = 80 Ω, hitung resistansi total pada 25 °C serta periksa keamanannya terhadap ambang trip 3.000 Ω.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13B (Termistor PTC (DIN 44081/44082) dan Relai Pengamat Termistor): Berfokus pada proteksi suhu langsung PTC, PT100, dan sensor RTD; antarmuka I/O dan PLC/SCADA dibahas di Bab 14. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Sinyal trip kontak kering dari relai termistor nantinya diintegrasikan ke logika interlocking PLC/SCADA pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang PTC dengan NAT melebihi batas kelas isolasi motor (misalnya NAT 155 °C pada motor kelas B berbatas 130 °C) sehingga isolasi rusak sebelum relai bekerja.</p>
  </details>
  <details>
  <summary><h3>C. Sensor RTD PT100: Karakteristik Linier, Kabel 2/3/4 Kawat, dan Alarm Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Membahas prinsip pengukuran suhu presisi dengan PT100 untuk motor berdaya menengah-besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan PT100 untuk pemantauan suhu kontinu dan menghitung kompensasi resistansi kabel dengan sistem 3-kawat.</p>
  <h4>Poin bahasan</h4><p>Sensor RTD PT100 berbahan platina murni memiliki resistansi tepat 100 Ω pada 0 °C dan berubah secara hampir linier sekitar 0,385 Ω/°C sesuai IEC 60751. Berbeda dengan PTC yang bersifat biner, PT100 memungkinkan pengaturan ambang ganda: peringatan (alarm) dan pemutusan (trip), serta pencatatan tren suhu jangka panjang untuk pemeliharaan prediktif. Pada sambungan 2-kawat, resistansi kabel menambah kesalahan pembacaan suhu secara langsung. Sambungan 3-kawat atau 4-kawat menghilangkan kesalahan akibat resistansi kabel sehingga wajib dipakai pada bentangan kabel MCC ke motor yang panjang. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_T adalah resistansi PT100 pada suhu T (Ω); R_0 adalah 100 Ω pada 0 °C; α adalah koefisien suhu platina (0,00385 /°C); R_lead adalah resistansi satu inti kabel (Ω); ΔT_err adalah galat suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan linier: R_T ≈ R_0 · (1 + α · T); galat pembacaan 2-kawat: ΔT_err ≈ (2 · R_lead) / (R_0 · α).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor PT100 pada suhu lilitan 120 °C memiliki resistansi R_120 ≈ 100 × (1 + 0,00385 × 120) = 146,2 Ω. Jika dihubungkan memakai sistem 2-kawat dengan resistansi satu inti kabel R_lead = 1,5 Ω, resistansi terbaca menjadi 146,2 + 3,0 = 149,2 Ω sehingga galat suhu sebesar 3,0 / 0,385 = +7,8 °C. Dengan sambungan 3-kawat, R_lead terkompensasi dan galat mendekati 0 °C. Latihan: Hitung resistansi PT100 pada 135 °C serta besar galat pembacaan suhu (°C) pada sistem 2-kawat bila resistansi tiap inti kabel 2,2 Ω.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13C (Sensor RTD PT100: Karakteristik Linier, Kabel 2/3/4 Kawat, dan Alarm Bertingkat): Berfokus pada proteksi suhu langsung PTC, PT100, dan sensor RTD; antarmuka I/O dan PLC/SCADA dibahas di Bab 14. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data suhu kontinu PT100 dapat dibaca langsung oleh modul analog relai proteksi motor numerik seperti dibahas di Bab 5 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel sinyal tanpa pelindung (unshielded) untuk PT100 yang ditarik paralel satu tray dengan kabel daya VFD atau motor sehingga timbul derau tegangan dan pembacaan suhu melompat-lompat.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Suhu Bantalan (Bearing) dan Pemantauan Pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Penerapan sensor PT100 atau termokopel pada rumah bantalan untuk mencegah kegagalan mekanis beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ambang alarm dan trip suhu bantalan motor serta membedakannya dari suhu lilitan stator.</p>
  <h4>Poin bahasan</h4><p>Kegagalan bantalan (bearing) pada motor besar dapat berkembang dari keausan pelumas, ketidaksejajaran poros (misalignment), hingga penguncian rotor yang merusak stator. Sensor RTD tipe pegas (spring-loaded) dipasang menekan bagian luar outer race bantalan agar perpindahan panas optimal. Batas suhu bantalan biasanya lebih rendah daripada lilitan stator karena batas ketahanan termal gemuk pelumas (grease). Umumnya alarm disetel pada 80–90 °C dan trip pada 95–105 °C sesuai rekomendasi pabrikan motor dan spesifikasi pelumas. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_brg,alm adalah suhu alarm bantalan (°C); T_brg,trip adalah suhu trip bantalan (°C); ΔT_brg adalah kenaikan suhu bantalan di atas suhu ruang (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_brg,est = T_amb + ΔT_brg; margin terhadap trip: M_T = T_brg,trip − T_brg,est.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bantalan motor pompa besar memiliki T_brg,alm = 85 °C dan T_brg,trip = 100 °C. Saat beroperasi di ruang 38 °C, kenaikan suhu normal terukur 34 °C sehingga T_brg,est = 72 °C (margin 28 °C terhadap trip). Ketika pelumas mulai terdegradasi dan kenaikan suhu meningkat menjadi 51 °C, suhu bantalan mencapai 89 °C dan memicu alarm pemeliharaan. Latihan: Motor blower memiliki batas alarm bantalan 80 °C dan trip 95 °C pada T_amb = 42 °C. Jika suhu aktual mencapai 86 °C akibat misalignment, hitung ΔT_brg dan sisa margin terhadap trip.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13D (Proteksi Suhu Bantalan (Bearing) dan Pemantauan Pelumasan): Berfokus pada proteksi suhu langsung PTC, PT100, dan sensor RTD; antarmuka I/O dan PLC/SCADA dibahas di Bab 14. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pemanasan bantalan yang berkelanjutan dapat meningkatkan torsi gesek hingga memicu elemen overload atau proteksi jam/stall pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor bantalan tanpa pasta penghantar panas atau ujung pegas tidak menyentuh rumah bantalan sehingga pembacaan tertinggal 10–15 °C dari suhu sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Suhu Ruang Motor, Pemanas Anti-Kondensasi (Space Heater)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan isolasi akibat uap air saat motor berhenti pada lingkungan lembap atau luar ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang logika interlock pemanas ruang motor (space heater) dengan kontaktor utama agar suhu internal tetap di atas titik embun.</p>
  <h4>Poin bahasan</h4><p>Motor yang berhenti pada lingkungan lembap rentan mengalami kondensasi uap air di permukaan lilitan stator yang menurunkan resistansi isolasi (IR). Pemanas anti-kondensasi (space heater) berdaya kecil dipasang di dalam rumah motor dan hanya diaktifkan saat motor dalam kondisi berhenti. Pemanas wajib dimatikan secara otomatis melalui kontak bantu NC kontaktor utama ketika motor mulai beroperasi agar tidak menambah beban panas berlebih. Pengawasan arus atau kontaktor bantu heater sering ditambahkan untuk memastikan heater tidak putus diam-diam selama shutdown panjang. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_htr adalah daya pemanas anti-kondensasi (W); T_dew adalah titik embun udara (°C); ΔT_safe adalah kenaikan suhu target di atas suhu ruang (°C); R_htr adalah resistansi elemen pemanas (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus normal heater 1-fasa: I_htr = P_htr / V_htr; resistansi verifikasi: R_htr = V_htr^2 / P_htr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor 90 kW dilengkapi dua buah space heater 230 V, 100 W terpasang paralel (total 200 W). Arus total normal I_htr = 200 / 230 = 0,87 A dan resistansi ekivalen R_htr = 230^2 / 200 = 264,5 Ω. Bila teknisi mengukur resistansi 529 Ω, dapat dipastikan salah satu elemen pemanas telah putus. Latihan: Motor 160 kW menggunakan satu space heater 230 V, 250 W. Hitung arus operasional dan resistansi verifikasi normal saat pengukuran dengan ohmmeter.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13E (Proteksi Suhu Ruang Motor, Pemanas Anti-Kondensasi (Space Heater)): Berfokus pada proteksi suhu langsung PTC, PT100, dan sensor RTD; antarmuka I/O dan PLC/SCADA dibahas di Bab 14. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pengecekan resistansi isolasi dan kondisi space heater terintegrasi dalam daftar periksa komisioning dan pemeliharaan di Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan space heater tetap menyala saat motor bekerja penuh sehingga menambah panas internal di dekat lilitan bawah dan mengurangi margin kapasitas termal.</p>
  </details>
  <details>
  <summary><h3>F. Pengintegrasian Sinyal Suhu dengan Model Termal Elektronik (Dual Protection)</h3></summary>
  <p><strong>Catatan:</strong> Strategi menggabungkan sensor RTD/PTC dengan model memori termal I^2t agar tidak terjadi trip palsu maupun blind spot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema logika AND/OR dan kalibrasi bias termal antara model arus digital dan pembacaan RTD aktual.</p>
  <h4>Poin bahasan</h4><p>Pada relai proteksi motor numerik kelas industri, sinyal RTD dapat diumpankan ke algoritma thermal biasing untuk mengoreksi konstanta memori termal saat suhu aktual melampaui perkiraan arus. Untuk keandalan tinggi, logika trip biasanya disusun dengan fungsi OR (trip bila model I^2t mencapai 100% atau RTD melebihi T_trip), sementara alarm suhu disetel 10–15 °C lebih rendah. Pada lingkungan bising atau sensor tunggal yang rentan rusak, fitur sensor supervision (open/short circuit) disetel menjadi alarm agar tidak mematikan produksi tanpa sebab. Namun pada motor kritis, skema voting 2-dari-3 RTD (2oo3) sering dipakai untuk mencegah trip palsu akibat kerusakan satu sensor. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_bias adalah kapasitas termal terkalibrasi dari RTD (%); T_trip adalah ambang trip RTD (°C); T_alm adalah ambang alarm RTD (°C); N_rtd adalah jumlah sensor aktif dalam logika voting.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan voting 2oo3: trip terjadi bila minimal 2 dari 3 sensor memenuhi T_i ≥ T_trip; jika 1 sensor open-circuit, sistem memberi alarm dan menurunkan voting menjadi 1oo2 atau 2oo2 sesuai kebijakan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor 250 kW memakai tiga PT100 lilitan (satu per fasa) dengan T_alm = 135 °C dan T_trip = 150 °C. Jika fasa U terbaca 152 °C akibat sensor lepas, sedangkan fasa V = 112 °C dan fasa W = 114 °C, logika 2oo3 menahan trip dan mengeluarkan alarm sensor abnormal. Bila fasa U = 151 °C dan fasa V = 153 °C secara bersamaan akibat panas nyata, logika 2oo3 segera memicu trip. Latihan: Jelaskan perbedaan respons sistem antara logika 1oo3 dan 2oo3 ketika satu sensor PT100 putus kabel sehingga terbaca melebihi skala maksimum, sementara dua sensor lain membaca 108 °C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13F (Pengintegrasian Sinyal Suhu dengan Model Termal Elektronik (Dual Protection)): Berfokus pada proteksi suhu langsung PTC, PT100, dan sensor RTD; antarmuka I/O dan PLC/SCADA dibahas di Bab 14. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pengaturan fungsi bias termal ini menyempurnakan model memori termal digital pada Bab 6 dan terhubung ke manajemen alarm SCADA pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan trip langsung dari satu sensor RTD tanpa tunda waktu (misalnya 3–5 s) atau tanpa validasi putus kabel sehingga gangguan koneksi terminal menyebabkan penghentian mendadak pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Antarmuka I/O, Komunikasi Fieldbus, PLC/SCADA, dan Logika Trip</h2></summary>
<p><strong>Catatan:</strong> Membahas perancangan pengkabelan kontrol, pilihan kontak fail-safe, protokol komunikasi industri, serta arsitektur telemetri diagnostik relai overload elektronik modern.</p>
  <details>
  <summary><h3>A. Rangkaian Kontrol Trip Hardwired dan Konsep Fail-Safe (NC vs NO)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengkabelan kontak trip relai overload selalu mengutamakan keselamatan saat terjadi putus kabel atau kehilangan daya kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian trip hardwired yang fail-safe dengan membedakan fungsi kontak bantu 95-96 (NC) dan 97-98 (NO).</p>
  <h4>Poin bahasan</h4><p>Kontak 95-96 (Normally Closed) pada relai overload dirangkai seri langsung dengan koil kontaktor sehingga setiap kondisi overload atau putus kabel kontrol segera memutus suplai motor. Kontak 97-98 (Normally Open) dimanfaatkan khusus untuk sinyal indikasi lampu trip atau masukan digital PLC. Pada relai elektronik bertenaga eksternal, penting memahami mode fail-safe (normally energized) versus non-fail-safe (normally de-energized) untuk kontak relai trip. Untuk proteksi motor kritis, kehilangan tegangan suplai kontrol tidak boleh meninggalkan motor berjalan tanpa proteksi. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>95-96 adalah terminal kontak trip NC standar; 97-98 adalah terminal kontak alarm NO standar; V_ctrl adalah tegangan rangkaian kontrol (V); I_inrush,coil adalah arus tarik koil kontaktor (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan jatuh tegangan rangkaian kontrol: ΔV_ctrl = I_inrush,coil · R_loop; harus dijaga kurang dari 10–15% V_ctrl agar koil kontaktor dapat menarik mantap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian kontrol 24 VDC memasok koil kontaktor dengan arus tarik 1,2 A melalui kabel total bolak-balik sepanjang 60 m berpenampang 1,5 mm^2 (R_loop = 1,45 Ω). Jatuh tegangan ΔV_ctrl = 1,2 × 1,45 = 1,74 V atau 7,25% dari 24 VDC (masih di bawah batas 10% sehingga aman). Latihan: Jika panjang kabel kontrol bolak-balik menjadi 110 m dengan R_loop = 2,66 Ω dan arus koil 1,1 A pada 24 VDC, hitung jatuh tegangan absolut dan persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14A (Rangkaian Kontrol Trip Hardwired dan Konsep Fail-Safe (NC vs NO)): Berfokus pada antarmuka I/O, fieldbus, PLC/SCADA, dan logika trip; aplikasi khusus pompa/kipas/konveyor dibahas di Bab 15. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Terminal 95-96 menjadi titik verifikasi utama dalam uji kontinuitas dan injeksi sekunder saat komisioning Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sinyal trip hanya melalui PLC tanpa memutus koil kontaktor secara hardwired sehingga saat PLC hang atau komunikasi putus, motor tidak dapat diproteksi.</p>
  </details>
  <details>
  <summary><h3>B. Reset Manual, Reset Otomatis, dan Remote Reset yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Aturan keselamatan kerja untuk menentukan metode reset relai overload sesuai kategori risiko mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode reset relai overload yang memenuhi standar keselamatan mesin agar motor tidak hidup mendadak pascatrip.</p>
  <h4>Poin bahasan</h4><p>Mode manual reset mewajibkan operator memeriksa penyebab gangguan secara fisik di lokasi panel MCC sebelum motor dapat dijalankan kembali. Auto-reset hanya diperbolehkan untuk aplikasi tanpa pengawasan dengan risiko cedera mekanis rendah (misalnya kipas ventilasi tertutup atau pompa drainase berpelindung) dan harus dirancang agar tidak memicu siklus start berulang yang merusak lilitan. Remote reset melalui tombol ruang kontrol atau HMI hanya boleh diizinkan setelah operator memastikan area kerja bebas personel serta suhu model termal telah turun di bawah ambang reset. Penggunaan kunci seleksi (selector switch) membantu membatasi akses reset hanya bagi petugas berwenang. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_cool,rst adalah waktu pendinginan minimum sebelum reset diizinkan (s); θ_rst adalah ambang kapasitas termal izin reset (%); N_rst,max adalah batas percobaan reset dalam satu jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman pendinginan: relai mengizinkan reset saat θ(t) = θ_0 · e^(−t/τ_cool) ≤ θ_rst.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor trip pada θ_0 = 100% dengan konstanta waktu pendinginan τ_cool = 600 s dan ambang izin reset θ_rst = 60%. Waktu tunggu minimum sebelum tombol reset berfungsi adalah t = −600 × ln(0,60) = −600 × (−0,5108) = 306,5 s (sekitar 5,1 menit). Latihan: Jika sebuah motor besar memiliki τ_cool = 900 s dan ambang izin reset θ_rst = 50%, hitung berapa menit waktu tunggu minimum sebelum relai dapat direset.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14B (Reset Manual, Reset Otomatis, dan Remote Reset yang Aman): Berfokus pada antarmuka I/O, fieldbus, PLC/SCADA, dan logika trip; aplikasi khusus pompa/kipas/konveyor dibahas di Bab 15. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pencegahan start mendadak akibat auto-reset beririsan langsung dengan prosedur keselamatan kerja dan LOTO pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan auto-reset pada mesin konveyor atau mixer yang bisa diakses operator sehingga mesin tiba-tiba berputar saat teknisi sedang membersihkan hambatan mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Penginderaan Status Digital, Tegangan, dan Masukan Analog PLC</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan sinyal run, ready, fault, alarm, serta arus fasa untuk pemantauan beban proses di HMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang daftar I/O (I/O list) standar dari starter motor MCC menuju PLC termasuk penskalaan sinyal 4–20 mA.</p>
  <h4>Poin bahasan</h4><p>Starter motor modern umumnya mengirimkan minimal empat sinyal diskrit ke PLC: Run (kontak bantu kontaktor), Fault/Trip (97-98), Ready/Remote (selector switch), dan Alarm/Pre-alarm. Untuk pemantauan tren beban tanpa jaringan fieldbus, keluaran analog 4–20 mA digunakan untuk mengirimkan arus fasa rata-rata atau persentase kapasitas termal. Keunggulan arus 4–20 mA adalah tahan terhadap derau elektromagnetik serta mampu mendeteksi kabel putus ketika sinyal jatuh ke 0 mA. Sinyal isolasi galvanis perlu diterapkan untuk mencegah ground loop antar-panel. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_ao adalah sinyal keluaran analog (mA); I_meas adalah nilai terukur aktual (A atau %); I_fs adalah batas skala penuh (full scale); R_burden adalah resistansi beban masukan analog PLC (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi linear 4–20 mA: I_ao = 4 + 16 × (I_meas / I_fs); sebaliknya I_meas = I_fs × (I_ao − 4) / 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Transduser relai elektronik diskalakan 0–200 A pada keluaran 4–20 mA. Jika PLC membaca arus sinyal 13,6 mA, maka arus motor aktual I_meas = 200 × (13,6 − 4) / 16 = 200 × 0,60 = 120 A. Latihan: Sebuah relai memetakan kapasitas termal 0–120% ke sinyal 4–20 mA. Berapa nilai mA yang seharusnya terbaca saat beban termal mencapai 90%?</p>
  <h4>Batas Cakupan</h4><p>Subbab 14C (Penginderaan Status Digital, Tegangan, dan Masukan Analog PLC): Berfokus pada antarmuka I/O, fieldbus, PLC/SCADA, dan logika trip; aplikasi khusus pompa/kipas/konveyor dibahas di Bab 15. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data tren arus dan beban termal ini sangat bermanfaat bagi diagnosis dini penyimpangan mekanis pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran analog tanpa memeriksa batas impedansi beban maksimum (misalnya beban PLC 500 Ω melebihi batas driver 300 Ω) sehingga sinyal jenuh sebelum mencapai 20 mA.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Fieldbus: Modbus RTU, Modbus TCP, Profinet, dan EtherNet/IP</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan topologi jaringan, kecepatan pembacaan diagnostik, dan pengurangan kabel kontrol pada panel MCC cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih protokol komunikasi industri yang sesuai dengan arsitektur PLC/SCADA dan menghitung waktu siklus polling jaringan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan komunikasi serial seperti Modbus RTU (RS-485) atau berbasis Ethernet seperti Modbus TCP, Profinet, dan EtherNet/IP secara drastis memangkas jumlah kabel kontrol di dalam panel MCC. Melalui satu kabel komunikasi, PLC dapat membaca arus ketiga fasa, persentase ketidakseimbangan, kapasitas termal, hitungan start, serta kode gangguan spesifik (last trip record). Pada RS-485 daisy-chain, panjang maksimum, resistor terminasi 120 Ω di kedua ujung, dan kecepatan baud rate harus diperhitungkan agar waktu pembaruan data tidak lambat. Pada Ethernet industri, topologi ring (MRP/DLR) memberikan redundansi jalur komunikasi bila satu kabel terputus. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_dev adalah jumlah relai dalam satu segmen serial; B adalah laju baud (bps); t_frame adalah waktu kirim satu frame request-response (ms); t_scan adalah waktu siklus total seluruh segmen (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi waktu siklus Modbus RTU: t_scan ≈ N_dev × (t_tx + t_rx + t_delay) dengan 1 byte ≈ 11 bit (start + 8 data + parity + stop).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah segmen Modbus RTU berisi 20 relai pada 19.200 bps. Setiap transaksi membaca register memakai 8 byte request + 21 byte response = 29 byte = 319 bit (16,6 ms), ditambah jeda turnaround 15 ms per perangkat sehingga total t_frame ≈ 31,6 ms. Waktu siklus total t_scan = 20 × 31,6 = 632 ms. Latihan: Hitung waktu siklus t_scan jika jumlah perangkat meningkat menjadi 32 relai dengan laju 9.600 bps (t_frame ≈ 48,2 ms per perangkat).</p>
  <h4>Batas Cakupan</h4><p>Subbab 14D (Komunikasi Fieldbus: Modbus RTU, Modbus TCP, Profinet, dan EtherNet/IP): Berfokus pada antarmuka I/O, fieldbus, PLC/SCADA, dan logika trip; aplikasi khusus pompa/kipas/konveyor dibahas di Bab 15. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pencatatan data telemetri fieldbus melengkapi fitur diagnostik relai elektronik yang dijelaskan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membuat percabangan bintang (star topology) yang panjang pada kabel RS-485 Modbus RTU dan lupa memasang resistor terminasi 120 Ω sehingga muncul refleksi sinyal dan error CRC terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas Penandaan Gangguan (Sequence of Events) dan Manajemen Alarm</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengelompokan alarm agar operator mudah membedakan penyebab utama dari akibat berantai saat gangguan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun hierarki prioritas alarm proteksi motor serta pencatatan stempel waktu (SOE) untuk analisis akar masalah.</p>
  <h4>Poin bahasan</h4><p>Pada sistem MCC besar, gangguan satu motor kritis sering memicu trip motor lain yang saling terkunci secara proses. Tanpa stempel waktu (time-stamping) resolusi milidetik pada relai numerik, operator kesulitan membedakan trip primer dan trip sekunder akibat interlock. Manajemen alarm yang baik membagi sinyal menjadi tiga tingkat: Peringatan Pemeliharaan (seperti alarm RTD atau ketidakseimbangan awal), Peringatan Kritis (beban termal di atas 90% atau arus fasa tidak seimbang berat), dan Trip Darurat (overload, locked rotor, ground fault). Pemetaan ini mencegah alarm banjir (alarm flooding) di ruang kontrol. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>SOE adalah Sequence of Events; Δt_res adalah resolusi stempel waktu (ms); t_deb adalah waktu debounce sinyal masukan (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membedakan urutan dua trip berjarak 20 ms, resolusi sinkronisasi jam relai harus memenuhi Δt_res lebih kecil dari 10 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat gangguan suplai menyebabkan tiga motor pompa trip berurutan, relai berfitur SOE dengan resolusi 1 ms mencatat: t = 0,000 s (Pompa 1 Undervoltage), t = 0,045 s (Pompa 2 Interlock Trip), t = 0,090 s (Pompa 3 Thermal Alarm). Analisis segera menunjuk gangguan tegangan di Pompa 1 sebagai pemicu utama. Latihan: Tentukan kategorisasi alarm (Pemeliharaan / Kritis / Trip) untuk empat kejadian berikut: space heater putus, beban termal 92%, ground fault 50G, dan arus bantalan naik ke 84 °C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14E (Prioritas Penandaan Gangguan (Sequence of Events) dan Manajemen Alarm): Berfokus pada antarmuka I/O, fieldbus, PLC/SCADA, dan logika trip; aplikasi khusus pompa/kipas/konveyor dibahas di Bab 15. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Catatan SOE dan fault record menjadi bukti forensik utama selama proses troubleshooting pascagangguan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jam internal relai proteksi tidak tersinkronisasi (melalui NTP atau PTP) sehingga catatan waktu kejadian antar-panel MCC meleset beberapa menit dan membingungkan investigasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Khusus: Pompa, Kipas, Konveyor, Kompresor, dan Submersible</h2></summary>
<p><strong>Catatan:</strong> Membahas adaptasi setelan kelas trip, proteksi beban kurang (underload), proteksi jam/stall, serta karakteristik start untuk berbagai jenis beban mekanis industri.</p>
  <details>
  <summary><h3>A. Proteksi Motor Pompa Sentrifugal: Kavitasi, Dry-Run, dan Underload</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi proteksi overload dengan deteksi hilangnya aliran air akibat hisapan kosong atau katup tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel elemen proteksi beban kurang (underload / ANSI 37) dan overload untuk mencegah kerusakan seal dan impeller pompa.</p>
  <h4>Poin bahasan</h4><p>Pompa sentrifugal memiliki karakteristik torsi kuadratik sehingga arus start cenderung ringan apabila katup keluar tertutup, tetapi dapat mengalami kavitasi atau operasi kering (dry-run) saat tangki hisap habis. Saat dry-run, arus motor turun drastis jauh di bawah arus beban normal (biasanya di bawah 45–60% FLC), namun gesekan mekanis merusak mechanical seal dalam hitungan detik. Relai overload standar tidak akan bekerja pada kondisi dry-run karena arus lebih rendah dari FLC. Oleh karena itu elemen underload (ANSI 37) atau deteksi daya rendah sangat penting dipasang dengan tunda waktu start agar tidak trip saat akselerasi awal. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_ul adalah setelan ambang arus underload (A); I_dry adalah arus terukur saat pompa tanpa beban cair (A); t_inh adalah waktu blokir start (inhibit time) (s); t_ul adalah tunda waktu trip underload (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman underload: I_dry kurang dari I_ul kurang dari 0,80 × I_op,min (margin 15–20% di bawah arus operasi minimum normal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pompa transfer 37 kW (FLC 68 A) beroperasi normal pada 52–62 A dan turun menjadi 28 A saat dry-run. Setelan underload dipilih I_ul = 40 A (58,8% FLC) dengan tunda waktu 5 s serta waktu inhibit start 10 s. Margin di bawah operasi minimum adalah (52 − 40) / 52 = 23,1%, dan di atas dry-run sebesar (40 − 28) / 28 = 42,9%. Latihan: Pompa sentrifugal memiliki arus operasi normal 80–95 A dan arus saat katup isap tertutup (dry-run) sebesar 36 A. Tentukan rentang setelan I_ul yang disarankan beserta alasan marginnya.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15A (Proteksi Motor Pompa Sentrifugal: Kavitasi, Dry-Run, dan Underload): Berfokus pada aplikasi khusus pompa, kipas, konveyor, kompresor, dan submersible; tata letak panel dibahas di Bab 16. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan fitur proteksi arus rendah melengkapi arsitektur multifungsi relai elektronik yang dijelaskan di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan elemen underload tanpa tunda waktu inhibit saat start sehingga ketika motor baru akselerasi atau pompa baru mengisi pipa (priming), proteksi langsung mematikan motor.</p>
  </details>
  <details>
  <summary><h3>B. Kipas Inersia Tinggi (Heavy-Duty Fans) dan Kelas Trip 20/30</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi durasi start panjang pada blower besar tanpa mengorbankan proteksi beban lebih saat kondisi kerja penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas trip 20 atau 30 serta memverifikasi batas aman waktu start terhadap kemampuan termal rotor.</p>
  <h4>Poin bahasan</h4><p>Blower dan kipas industri berdiameter besar memiliki momen inersia (GD^2 atau J) tinggi yang membutuhkan waktu akselerasi 15 hingga 35 detik pada tegangan penuh. Penggunaan relai overload kelas 10 pada kipas jenis ini hampir pasti menyebabkan trip dini sebelum kipas mencapai kecepatan nominal. Kelas trip 20 atau 30 dipilih agar kurva I^2t tetap berada di atas arus start, namun harus dipastikan waktu penghentian maksimum rotor (locked rotor safe stall time) lebih besar dari waktu start aktual. Apabila waktu start mendekati batas aman rotor, metode soft starter, star-delta, atau VFD diperlukan untuk mengurangi energi panas. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_acc adalah waktu akselerasi hingga kecepatan nominal (s); t_safe adalah waktu aman rotor terkunci (s); J_tot adalah momen inersia total motor dan kipas (kg·m^2); I_start adalah arus start (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjauan energi panas start: E_start ∝ I_start^2 · t_acc; syarat wajib proteksi: t_acc lebih kecil dari t_trip(I_start) lebih kecil dari t_safe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Blower 110 kW (FLC 195 A) memiliki waktu start t_acc = 18 s pada arus 5,5 × FLC, sedangkan t_safe panas rotor adalah 28 s. Kelas 10 memicu trip pada 11 s (gagal start). Kelas 20 memicu trip pada 23 s sehingga memenuhi urutan 18 s lebih kecil dari 23 s lebih kecil dari 28 s. Latihan: Kipas ID fan 75 kW memerlukan waktu akselerasi 24 s pada arus 6 × FLC dan memiliki batas t_safe = 34 s. Jelaskan mengapa kelas 20 berisiko tidak cukup dan hitung margin antara waktu start serta kelas 30 (misal t_trip = 31 s pada 6 × FLC).</p>
  <h4>Batas Cakupan</h4><p>Subbab 15B (Kipas Inersia Tinggi (Heavy-Duty Fans) dan Kelas Trip 20/30): Berfokus pada aplikasi khusus pompa, kipas, konveyor, kompresor, dan submersible; tata letak panel dibahas di Bab 16. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pencocokan kelas trip terhadap waktu akselerasi dan batas rotor terkunci mengacu langsung pada Bab 2 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan arus I_r di atas 105% FLC demi mencegah trip saat start blower, padahal hal itu menghilangkan proteksi beban lebih pada operasi kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Konveyor, Crusher, dan Beban Kejut Mekanis (Jam/Stall Protection)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah patahnya poros atau terbakarnya lilitan saat material menyumbat secara tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel fungsi proteksi jam/stall (51LR) agar cepat merespons penyumbatan mekanis tanpa menunggu kurva overload lambat.</p>
  <h4>Poin bahasan</h4><p>Konveyor batubara, crusher, dan auger screw sering menghadapi lonjakan torsi mendadak saat material asing menyangkut di ruang gerak. Jika hanya mengandalkan kurva overload termal biasa, motor dapat tertahan pada arus 200–350% FLC selama puluhan detik sehingga kopling mekanis atau sabuk konveyor rusak berat. Fungsi Jam/Stall (ANSI 51LR) diaktifkan otomatis hanya setelah fase start selesai (transition to running). Setelan ambang biasanya berada di 150–250% FLC dengan tunda waktu singkat 1–3 detik agar cepat memutus suplai sebelum kerusakan mekanis meluas. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_jam adalah ambang arus proteksi jam (A); t_jam adalah tunda waktu trip jam (s); I_run,pk adalah puncak arus beban kerja normal sesaat (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman jam: I_jam ≥ 1,25 × I_run,pk dan selalu di bawah arus locked rotor (I_lr).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor crusher 45 kW (FLC 84 A) mengalami puncak arus beban normal hingga 120 A saat memecah batu besar, sedangkan arus locked rotor 504 A. Setelan proteksi jam dipilih 200% FLC (168 A) dengan tunda waktu 2,0 s. Margin di atas beban normal puncak adalah (168 − 120) / 120 = 40%. Latihan: Motor konveyor (FLC 50 A) memiliki puncak arus normal 72 A saat startup muatan penuh. Tentukan apakah setelan jam 150% FLC (75 A) aman atau berisiko false trip, lalu usulkan nilai ambang yang lebih tepat (dalam % FLC).</p>
  <h4>Batas Cakupan</h4><p>Subbab 15C (Konveyor, Crusher, dan Beban Kejut Mekanis (Jam/Stall Protection)): Berfokus pada aplikasi khusus pompa, kipas, konveyor, kompresor, dan submersible; tata letak panel dibahas di Bab 16. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Detail kerja elemen 50LR/51LR dan pembedaannya dari fase start telah diuraikan tuntas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan fungsi jam aktif selama fase akselerasi motor sehingga saat arus start 6 × FLC muncul, motor langsung trip dalam 2 detik sebelum mencapai kecepatan kerja.</p>
  </details>
  <details>
  <summary><h3>D. Kompresor Pendingin, Piston, dan Pembatasan Frekuensi Start</h3></summary>
  <p><strong>Catatan:</strong> Menjaga lilitan stator kompresor dari panas berlebih akibat start berulang dalam waktu singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menyetel fitur Starts-per-Hour (ANSI 66) serta waktu tunggu antar-start pada kompresor reciprocating dan screw.</p>
  <h4>Poin bahasan</h4><p>Kompresor piston maupun screw bekerja pada tekanan balik tinggi saat start sehingga membutuhkan torsi awal besar. Apabila sakelar tekanan mengalami hunting atau pemadaman daya singkat berulang, motor dapat dipaksa melakukan start berturut-turut sebelum panas rotor sempat terbuang. Relai proteksi elektronik modern dilengkapi penghitung jumlah start per jam (ANSI 66) serta waktu tunda minimum antar-start (time between starts). Pembatasan ini mengunci koil kontaktor sementara waktu setelah batas maksimum start tercapai sehingga menjaga integritas batang rotor dan isolasi. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_cold adalah izin start dingin berurutan; N_hot adalah izin start panas berurutan; t_tbs adalah waktu tunggu minimum antar-start (s atau menit); N_sph adalah batas start per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interval minimum rata-rata bila batas N_sph start per jam diterapkan: t_avg = 60 / N_sph (menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor kompresor 55 kW diizinkan melakukan maksimum 2 start dingin, 1 start panas, dan 4 start per jam (N_sph = 4). Bila t_tbs disetel 12 menit, dalam rentang 1 jam maksimum start terkontrol baik dan rotor memiliki jeda pendinginan merata (60 / 4 = 15 menit rata-rata). Latihan: Jika kompresor memiliki spesifikasi pabrik maksimum 6 start per jam dengan jeda minimum 8 menit antar-start, berapa total energi start kumulatif relatif yang terjadi dalam satu jam dibanding batas 4 start?</p>
  <h4>Batas Cakupan</h4><p>Subbab 15D (Kompresor Pendingin, Piston, dan Pembatasan Frekuensi Start): Berfokus pada aplikasi khusus pompa, kipas, konveyor, kompresor, dan submersible; tata letak panel dibahas di Bab 16. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Model panas kumulatif dari start berulang berinteraksi langsung dengan memori termal digital yang dibahas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan batas starts-per-hour saat komisioning demi mempercepat uji lapangan lalu lupa mengaktifkannya kembali saat serah terima ke operator.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Motor Submersible dan Lingkungan Berat</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan khusus kabel panjang, sensor kelembapan ruang oli, serta kebutuhan proteksi tanah sensitif pada pompa celup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema proteksi lengkap motor submersible termasuk sensor kebocoran air, temperatur lilitan, dan ground fault sensitif.</p>
  <h4>Poin bahasan</h4><p>Motor pompa submersible bekerja terendam air atau limbah sehingga mengandalkan media fluida di sekelilingnya untuk pendinginan. Jika air menyusut atau masuk ke ruang stator melalui mechanical seal yang bocor, risiko kegagalan isolasi dan bahaya sengatan listrik meningkat tajam. Proteksi motor submersible umumnya menggabungkan tiga lapis: relai overload kelas 10 (karena inersia rendah dan pendinginan cepat sensitif bila terpapar udara), sensor kelembapan (moisture/seal leak sensor) di ruang oli atau junction box, dan proteksi ground fault sensitif (CBCT). Kabel daya yang panjang juga membutuhkan evaluasi kapasitansi agar tidak memicu trip palsu ground fault. Sumber: <a href="https://library.e.abb.com/public/a9cd1c3f07dc1870852573a300738595/1SXU106043B0201.pdf">ABB Thermal Overload Relays — Tripping Class 20 (1SXU106043B0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_seal adalah resistansi sensor kebocoran ruang oli (kΩ); I_g,sub adalah setelan trip ground fault pompa submersible (A); L_cab adalah panjang kabel bawah air (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang deteksi kebocoran segel umumnya aktif bila resistansi probe ruang oli turun di bawah 10–100 kΩ (sesuai spesifikasi pabrik pompa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pompa limbah submersible 15 kW (FLC 29 A) memiliki kabel sepanjang 85 m, sensor PTC di lilitan, dan probe kelembapan di ruang oli dengan ambang trip 30 kΩ. Ketika air limbah mulai merembes, resistansi ruang oli turun dari 500 kΩ ke 18 kΩ sehingga sinyal alarm bocor segel segera aktif sebelum air merusak isolasi stator. Latihan: Tentukan kombinasi lapisan proteksi wajib (minimal tiga fungsi) beserta alasan pemilihan kelas trip 10 untuk pompa submersible sumur dalam 22 kW.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15E (Proteksi Motor Submersible dan Lingkungan Berat): Berfokus pada aplikasi khusus pompa, kipas, konveyor, kompresor, dan submersible; tata letak panel dibahas di Bab 16. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan CBCT dan imunitas arus kapasitif kabel panjang mengacu pada perhitungan terperinci di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai relai overload kelas 20 pada motor submersible dengan anggapan semua pompa membutuhkan perlindungan berat, padahal motor celup memiliki massa termal kecil dan cepat panas jika beroperasi di luar air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Layout Panel MCC, Disipasi Panas, dan Derating Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Membahas tata letak fisik perangkat proteksi motor di dalam panel MCC, perhitungan rugi daya termal, serta penyesuaian rating arus akibat suhu ruang dan ketinggian lokasi.</p>
  <details>
  <summary><h3>A. Tata Letak Fisik, Jarak Bebas (Clearance), dan Segregasi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penempatan kontaktor, relai overload, CBCT, dan pemisah daya untuk kemudahan servis serta keamanan busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak kompartemen starter motor MCC yang memenuhi jarak rambat, pemisahan daya-kontrol, dan akses perawatan.</p>
  <h4>Poin bahasan</h4><p>Di dalam laci atau kompartemen MCC (form 2b, 3b, atau 4b), relai overload umumnya dipasang langsung di bawah kontaktor untuk menghemat ruang dan meminimalkan panjang konduktor. Jarak bebas minimal di atas dan di bawah relai bimetal maupun CBCT harus dipatuhi agar ventilasi alami tidak terhalang dan gas panas hasil pemutusan kontaktor tidak langsung memanaskan bimetal. Kabel daya tiga fasa wajib dipisahkan dari kabel kontrol, RTD, dan komunikasi Modbus/Profinet untuk menekan interferensi elektromagnetik. Bila keduanya harus bersilangan, lakukan pada sudut tegak lurus (90°). Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>d_clr adalah jarak bebas minimum komponen (mm); d_sep adalah jarak pemisahan jalur kabel daya dan sinyal (mm); Form adalah tingkat pemisahan internal MCC sesuai IEC 61439-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tata letak: disipasi panas komponen berdaya besar (resistor, trafo kontrol) diletakkan di bagian atas panel agar konveksi panas tidak memanaskan relai di atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Satu kompartemen laci MCC berukuran lebar 600 mm × tinggi 400 mm menampung MCCB, kontaktor 30 kW, dan relai overload termal. Dengan jarak bebas ventilasi atas 50 mm dan bawah 40 mm, ruang vertikal bersih tersisa 400 − 90 = 310 mm. Bila tinggi gabungan kontaktor plus relai adalah 215 mm, masih tersisa ruang kabel 95 mm untuk kelengkungan konduktor 16 mm^2. Latihan: Kompartemen setinggi 350 mm membutuhkan clearance atas 45 mm dan bawah 35 mm. Jika tinggi rakitan MCCB+kontaktor+relai mencapai 240 mm, hitung sisa ruang vertikal untuk terminasi kabel.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16A (Tata Letak Fisik, Jarak Bebas (Clearance), dan Segregasi Kabel): Berfokus pada tata letak panel MCC, disipasi panas, dan derating lingkungan; keselamatan kerja LOTO dibahas di Bab 17. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pengaturan rute kabel daya dan shield pada ruang ini harus selaras dengan aturan pemasangan CBCT di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk duct kabel tepat di atas ventilasi relai termal bimetal sehingga udara panas terperangkap dan memicu pergeseran titik trip ke bawah (nuisance tripping).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Disipasi Panas Total dalam Kompartemen Starter</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan rugi daya I^2R dan konsumsi koil dari seluruh komponen proteksi motor di satu panel MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung disipasi panas total (Watt) di dalam panel MCC untuk menilai kebutuhan ventilasi alami atau pendingin paksa.</p>
  <h4>Poin bahasan</h4><p>Setiap perangkat proteksi motor menyumbangkan rugi daya panas selama beroperasi: koil kontaktor, kontak utama, pemanas relai bimetal, resistansi kontak MCCB, serta catu daya kontrol. Meskipun relai overload elektronik mengonsumsi rugi daya jauh lebih rendah daripada bimetal termal, dalam panel MCC padat dengan puluhan starter akumulasi panas tetap signifikan. Suhu udara internal panel dapat naik 15–25 °C di atas suhu ruang jika tidak ada pertukaran udara yang memadai. Kenaikan suhu internal ini wajib dijadikan acuan dasar saat melakukan derating komponen. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_tot adalah total rugi daya dalam panel (W); P_olr adalah rugi daya relai overload (W); P_k adalah rugi daya kontaktor termasuk koil (W); P_scpd adalah rugi daya sekering/MCCB (W); ΔT_panel adalah kenaikan suhu internal panel (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_tot = Σ(P_scpd + P_k + P_olr + P_aux); estimasi aliran udara pendingin paksa: V_air = (3,1 × P_tot) / ΔT_target (m^3/jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah kolom MCC berisi 6 starter motor identik. Tiap starter menyumbang rugi daya: MCCB 18 W, kontaktor 14 W, dan relai bimetal 9 W (total 41 W per starter). Ditambah rugi busbar dan catu daya 64 W, maka P_tot = 6 × 41 + 64 = 310 W. Jika target kenaikan suhu ΔT_target = 10 K, dibutuhkan kipas panel dengan aliran udara V_air = (3,1 × 310) / 10 = 96,1 m^3/jam. Latihan: Jika relai bimetal (9 W) diganti relai elektronik (2 W) pada 6 starter yang sama, hitung P_tot baru, persentase penghematan panas, dan aliran udara minimum baru untuk ΔT_target = 10 K.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16B (Perhitungan Disipasi Panas Total dalam Kompartemen Starter): Berfokus pada tata letak panel MCC, disipasi panas, dan derating lingkungan; keselamatan kerja LOTO dibahas di Bab 17. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penghematan disipasi panas ini merupakan salah satu keunggulan praktis arsitektur relai elektronik pada Bab 5 dibanding bimetal pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor efisiensi kipas filter yang kotor sehingga kapasitas aliran udara aktual turun 30–50% dan suhu dalam panel melampaui batas spesifikasi relai.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Derating Suhu Internal Panel dan Konsekuensi Trip Dini</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kapasitas arus relai overload dan kontaktor ketika suhu dalam panel melampaui 40 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus terpasang maksimum (derated current) dari komponen starter berdasarkan kurva derating suhu pabrikan.</p>
  <h4>Poin bahasan</h4><p>Peringkat arus katalog komponen IEC 60947-4-1 biasanya ditentukan pada suhu referensi ambien 40 °C (atau 35 °C untuk standar tertentu). Jika suhu internal panel MCC mencapai 55–60 °C, kapasitas hantar arus kontaktor maupun relai overload harus diturunkan menggunakan faktor derating suhu (k_T). Relai bimetal berkompensasi suhu tetap memiliki batas atas kompensasi (biasanya 60 °C); di atas suhu tersebut titik trip dapat bergeser dan menyebabkan trip dini. Komponen yang dipasang rapat berdampingan (side-by-side mounting) juga memerlukan faktor derating tambahan karena pemanasan silang. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_n,ref adalah rating arus pada suhu referensi (°C); k_T adalah faktor derating suhu; k_side adalah faktor pemasangan rapat; I_n,der adalah rating efektif setelah derating (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_n,der = I_n,ref × k_T × k_side; syarat aman: FLC_motor ≤ I_n,der.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Relai elektronik memiliki rating maksimum 100 A pada 40 °C dengan faktor derating suhu k_T = 0,90 pada 55 °C dan k_side = 0,95 akibat pemasangan rapat tanpa jeda. Rating efektif relai menjadi I_n,der = 100 × 0,90 × 0,95 = 85,5 A. Untuk motor dengan FLC 90 A, relai ini sudah tidak memenuhi syarat dan harus dinaikkan satu ukuran rangka. Latihan: Kontaktor rating 65 A (pada 40 °C) dipasang di dalam panel bersuhu 60 °C dengan k_T = 0,85 dan jarak samping penuh (k_side = 1,0). Hitung rating efektif I_n,der dan tentukan apakah aman untuk motor FLC 58 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16C (Faktor Derating Suhu Internal Panel dan Konsekuensi Trip Dini): Berfokus pada tata letak panel MCC, disipasi panas, dan derating lingkungan; keselamatan kerja LOTO dibahas di Bab 17. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Batas kompensasi termal bimetal terhadap suhu ambien panel berhubungan langsung dengan mekanisme diferensial Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu luar ruangan (misalnya 32 °C) sebagai dasar pemilihan komponen tanpa menambahkan kenaikan suhu internal laci MCC (+18 °C hingga +25 °C).</p>
  </details>
  <details>
  <summary><h3>D. Derating Ketinggian Lokasi (Altitude) di Atas 2.000 Meter</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh penurunan kerapatan udara terhadap kemampuan pendinginan dan ketahanan dielektrik komponen proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor koreksi ketinggian (k_alt) untuk kapasitas arus dan tegangan isolasi perangkat proteksi motor di dataran tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada ketinggian di atas 2.000 meter di atas permukaan laut (mdpl), kerapatan udara menurun sehingga efektivitas pendinginan konveksi serta kekuatan dielektrik udara berkurang. Standar IEC 60947 menetapkan bahwa sebagian besar komponen kontrol tidak memerlukan derating hingga 2.000 mdpl (berbeda dari ambang pendinginan motor 1.000 mdpl pada IEC 60034-1 yang dibahas di Subbab 1E karena standar switchgear IEC 60947 menetapkan batas uji ketinggian perangkat kontrol tersendiri). Di atas batas tersebut, baik kapasitas arus operasional (I_e) maupun tegangan isolasi (U_i) harus diturunkan menggunakan tabel koreksi pabrikan. Pengaruh ketinggian juga berlaku pada kemampuan pemadaman busur kontaktor dan MCCB sehingga verifikasi koordinasi hubung singkat perlu diperiksa ulang. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>h_alt adalah ketinggian lokasi instalasi (mdpl); k_I,alt adalah faktor derating arus akibat ketinggian; k_U,alt adalah faktor derating tegangan akibat ketinggian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pendekatan umum (perlu dikonfirmasi katalog pabrikan): di atas 2.000 m, tegangan turun sekitar 1% per 100 m dan arus turun sekitar 0,5% per 100 m (nilai tepat mengikuti IEC/katalog).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Panel MCC dipasang di fasilitas tambang pada ketinggian 3.000 mdpl (1.000 m di atas ambang 2.000 m). Dengan faktor pendekatan penurunan arus 0,5% per 100 m, k_I,alt = 1 − (10 × 0,005) = 0,95. Untuk kontaktor 150 A, arus efektif menjadi 150 × 0,95 = 142,5 A. Dengan penurunan tegangan 1% per 100 m, tegangan isolasi 690 V turun menjadi 690 × 0,90 = 621 V. Latihan: Hitung faktor k_I,alt dan k_U,alt pada ketinggian 2.800 mdpl menggunakan aturan pendekatan di atas, lalu tentukan arus efektif untuk relai rating 80 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16D (Derating Ketinggian Lokasi (Altitude) di Atas 2.000 Meter): Berfokus pada tata letak panel MCC, disipasi panas, dan derating lingkungan; keselamatan kerja LOTO dibahas di Bab 17. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data lokasi pemasangan (altitude dan suhu ruang) menjadi input wajib pada spesifikasi studi kasus desain terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasang panel MCC spesifikasi permukaan laut pada proyek pertambangan pegunungan tanpa derating tegangan maupun arus sehingga terjadi flashover antar-fasa.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Lingkungan IP (Ingress Protection) dan Kondisi Korosif</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat kekedapan panel terhadap debu, semprotan air, dan uap kimia industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rating IP panel MCC yang sesuai serta memahami dampak selungkup kedap (IP54/IP65) terhadap disipasi panas.</p>
  <h4>Poin bahasan</h4><p>Lingkungan pabrik semen, pertambangan, atau pengolahan air menuntut panel dengan rating kekedapan debu dan air tinggi (seperti IP54, IP55, atau IP65). Semakin kedap selungkup panel, semakin sulit panas alami keluar sehingga kenaikan suhu internal cenderung lebih tinggi daripada panel IP31 berventilasi. Pada area korosif yang mengandung gas hidrogen sulfida (H2S) atau klorin, papan sirkuit elektronik (PCB) relai overload memerlukan lapisan conformal coating khusus (IEC 60721-3-3 kelas 3C2/3C3). Pemasangan filter penyerap panas atau air conditioner panel (AC enclosure) sering menjadi keharusan bagi MCC IP55 berbeban padat. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>IPxx adalah kode Ingress Protection (digit pertama proteksi benda padat, digit kedua air); 3C2/3C3 adalah kelas ketahanan korosi gas industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pendinginan selungkup kedap: P_dis,max = k_encl × A_eff × ΔT_max dengan k_encl koefisien perpindahan panas dinding baja (sekitar 5,5 W/(m^2·K)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Panel baja IP55 berdiri bebas memiliki luas pembuangan panas efektif A_eff = 3,2 m^2 dengan target ΔT_max = 15 K. Daya panas maksimum yang dapat dibuang secara alami tanpa kipas atau AC adalah P_dis,max = 5,5 × 3,2 × 15 = 264 W. Bila total panas internal 340 W, kekurangan 76 W harus dibuang dengan heat exchanger atau pendingin panel. Latihan: Sebuah panel dinding IP65 memiliki A_eff = 1,8 m^2 dan batas ΔT_max = 12 K. Hitung daya disipasi alami maksimumnya (k_encl = 5,5 W/(m^2·K)) dan tentukan apakah rugi daya 150 W memerlukan pendingin tambahan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16E (Perlindungan Lingkungan IP (Ingress Protection) dan Kondisi Korosif): Berfokus pada tata letak panel MCC, disipasi panas, dan derating lingkungan; keselamatan kerja LOTO dibahas di Bab 17. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Keputusan penggunaan AC enclosure atau heat exchanger ini juga dimasukkan ke dalam daftar material (BOM) pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih panel IP65 di area luar ruang yang terpapar sinar matahari langsung tanpa memperhitungkan beban panas radiasi matahari tambahan (solar gain).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keselamatan Kerja Listrik, LOTO, dan Bahaya Sekunder CT Terbuka</h2></summary>
<p><strong>Catatan:</strong> Membahas prosedur keselamatan kerja di panel MCC bertegangan, tahapan Lockout/Tagout, bahaya tegangan tinggi akibat sekunder CT terbuka, serta perlindungan busur api (arc flash).</p>
  <details>
  <summary><h3>A. Prosedur Lockout/Tagout (LOTO) dan Isolasi Energi Panel MCC</h3></summary>
  <p><strong>Catatan:</strong> Langkah sistematis mematikan, mengunci, memberi label, dan memverifikasi ketiadaan tegangan sebelum menyentuh relai overload.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur isolasi energi enam langkah LOTO yang benar pada rangkaian starter motor sebelum perawatan.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan pengujian, penggantian relai overload, atau pengencangan terminal di panel MCC wajib diawali prosedur Lockout/Tagout (LOTO). Urutan baku mencakup: pemberitahuan personel terdampak, pematian beban motor, pembukaan pemutus utama dan isolasi sumber daya tambahan (termasuk tegangan kontrol eksternal dan space heater), pemasangan gembok plus label identitas, pelepasan energi tersisa (seperti kapasitor koreksi faktor daya), serta pengujian ketiadaan tegangan (Test-Before-Touch). Jangan pernah mengandalkan posisi indikator mekanis sakelar atau lampu panel saja sebagai bukti sirkuit tidak bertegangan. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO adalah Lockout/Tagout; ZEV adalah Zero Energy Verification (pengujian ketiadaan tegangan); TBT adalah metode Test-Live-Dead-Live.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan verifikasi TBT: ukur sumber hidup diketahui (Live) → ukur titik kerja target (Dead) → ukur kembali sumber hidup diketahui (Live) untuk memastikan alat ukur tidak rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Teknisi hendak mengganti relai overload motor 400 V yang memakai tegangan kontrol 230 V eksternal dan space heater 230 V terpisah. Terdapat total 3 sumber energi listrik terpisah yang semuanya harus diisolasi dan dikunci gembok (MCCB daya utama, MCB kontrol, dan MCB space heater). Jika hanya MCCB utama yang dimatikan, risiko tersengat tegangan 230 V tetap 100% ada. Latihan: Sebutkan seluruh sumber energi potensial (listrik dan mekanis/gravitasi) yang harus diisolasi sebelum membongkar kabel pada motor penggerak kipas blower atau pompa bertekanan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17A (Prosedur Lockout/Tagout (LOTO) dan Isolasi Energi Panel MCC): Berfokus pada keselamatan kerja listrik, LOTO, dan bahaya sekunder CT terbuka; komisioning FAT/SAT dibahas di Bab 18. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pencegahan bahaya start tak terduga selama LOTO juga berkaitan dengan larangan mode auto-reset pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mematikan motor hanya melalui tombol STOP lokal atau kontak PLC (membiarkan MCCB dalam kondisi ON) lalu bekerja di dekat terminal relai overload.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Mematikan Sirkuit Sekunder CT Terbuka (Open-Circuit CT)</h3></summary>
  <p><strong>Catatan:</strong> Fisika terjadinya lonjakan tegangan puncak ribuan volt ketika beban sekunder CT dilepas saat arus primer mengalir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya sekunder CT terbuka dan menerapkan blok terminal hubung singkat (shorting block) yang benar.</p>
  <h4>Poin bahasan</h4><p>Transformator arus (CT) selalu bekerja pada prinsip menyeimbangkan fluks primer dengan fluks sekunder. Jika rangkaian sekunder CT terputus atau dilepas saat motor masih berarus, seluruh arus primer menjadi arus magnetisasi inti sehingga inti mengalami saturasi berat pada setiap siklus. Perubahan fluks yang sangat curam di sekitar titik nol menghasilkan pulsa tegangan puncak tinggi (ratusan hingga ribuan volt) di terminal sekunder CT. Kondisi ini membahayakan nyawa teknisi, merusak isolasi kabel, dan dapat meledakkan blok terminal akibat busur api. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_oc,pk adalah tegangan puncak sekunder saat sirkuit CT terbuka (V); N_s/N_p adalah rasio lilitan CT; I_p adalah arus primer (A); B_sat adalah kerapatan fluks saturasi inti (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan induksi mengikuti hukum Faraday: v_s(t) = N_s · dΦ/dt; ketika arus melintasi nol, laju dΦ/dt melonjak tajam dan menciptakan puncak tegangan tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah CT 400/5 A (rasio lilitan 80:1) mengalirkan arus primer beban normal 320 A. Saat sekunder terhubung normal ke relai berimpedansi 0,2 Ω, tegangan sekunder hanya I_s × Z = 4,0 × 0,2 = 0,8 V RMS. Namun bila sambungan sekunder terbuka tiba-tiba, seluruh 320 A menjadi arus magnetisasi sehingga tegangan puncak impuls bisa melonjak melampaui 1.500–2.500 V. Latihan: CT 600/5 A mengalirkan arus primer 450 A dengan beban normal 0,25 Ω. Hitung tegangan sekunder RMS normal dan jelaskan apa yang terjadi secara fisik bila teknisi melepas kabel relai tanpa menutup shorting link.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17B (Bahaya Mematikan Sirkuit Sekunder CT Terbuka (Open-Circuit CT)): Berfokus pada keselamatan kerja listrik, LOTO, dan bahaya sekunder CT terbuka; komisioning FAT/SAT dibahas di Bab 18. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan terminal uji/shorting block ini menjadi komponen standar pada pemasangan CT eksternal dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan sekering atau MCB pada rangkaian sekunder CT; jika sekering tersebut putus saat motor berjalan, rangkaian sekunder berubah menjadi terbuka (open-circuit) dan memicu bahaya besar.</p>
  </details>
  <details>
  <summary><h3>C. Energi Busur Api (Arc Flash) dan Zona Batas Keselamatan MCC</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya energi termal busur api dan perlengkapan pelindung diri (APD) saat mengoperasikan atau menguji panel MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan parameter energi insiden (cal/cm^2), batas pendekatan arc flash, dan cara meminimalkan risiko saat bekerja di MCC.</p>
  <h4>Poin bahasan</h4><p>Gangguan busur api di dalam panel MCC dapat melepaskan suhu di atas ribuan derajat Celsius, gelombang tekanan ledakan, dan percikan logam cair. Besarnya energi insiden (cal/cm^2) bergantung pada arus hubung singkat busur, jarak kerja pekerja, dan lama waktu pemutusan proteksi hulu (clearing time). Semakin lambat perangkat proteksi bekerja, semakin tinggi kategori APD (PPE category) yang diwajibkan. Penyetelan proteksi ground fault maupun instant trip yang responsif, serta penerapan mode pemeliharaan (arc-flash maintenance mode), membantu memangkas energi insiden secara signifikan. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>E_inc adalah energi insiden busur api (cal/cm^2); D_afb adalah Arc Flash Boundary (jarak di mana energi mencapai 1,2 cal/cm^2); t_arc adalah durasi busur api (s); I_arc adalah arus busur api (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan pengaruh waktu: E_inc berbanding lurus dengan t_arc; memangkas waktu pemutusan dari 0,5 s menjadi 0,1 s menurunkan energi insiden sekitar 80%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada sebuah panel MCC 400 V, energi insiden saat waktu pemutusan MCCB 0,35 s terhitung 11,2 cal/cm^2 (memerlukan APD kategori 3). Ketika sakelar maintenance mode diaktifkan dan memangkas waktu pemutusan menjadi 0,08 s, energi insiden turun secara proporsional menjadi 11,2 × (0,08 / 0,35) = 2,56 cal/cm^2 (turun ke APD kategori 1). Latihan: Jika energi insiden terukur 16,0 cal/cm^2 pada durasi busur 0,40 s, hitung estimasi energi insiden baru bila pemutus hulu dipercepat menjadi 0,10 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17C (Energi Busur Api (Arc Flash) dan Zona Batas Keselamatan MCC): Berfokus pada keselamatan kerja listrik, LOTO, dan bahaya sekunder CT terbuka; komisioning FAT/SAT dibahas di Bab 18. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Kecepatan pemutusan arus hubung singkat oleh SCPD dan koordinasi Tipe 2 dibahas secara mendalam pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membuka pintu panel MCC bertegangan untuk membaca layar relai elektronik tanpa APD tahan busur api; idealnya pembacaan dilakukan melalui jendela inspeksi atau layar eksternal tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Tegangan Induksi dan Pentanahan Peralatan Uji</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan area uji injeksi sekunder maupun pengukuran tahanan isolasi (megger) dari risiko tegangan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan prosedur pelepasan muatan kapasitif dan isolasi peralatan uji pada motor serta kabel panjang.</p>
  <h4>Poin bahasan</h4><p>Setelah pengujian tahanan isolasi (insulation resistance / megger) menggunakan tegangan DC 500 V atau 1.000 V, lilitan stator dan kabel daya panjang menyimpan muatan listrik layaknya kapasitor. Sebelum melepas kabel atau menyentuh terminal, lilitan wajib dihubungkan singkat ke tanah (discharge) selama minimal 4× durasi pengujian hingga tegangan turun mendekati nol. Apabila terdapat kabel uji yang melintasi pintu panel, pastikan relai elektronik sensitif tidak terkena tegangan injeksi megger DC agar tidak merusak papan sirkuit. Pembumian kerangka panel MCC dan rumah motor harus diverifikasi kontinu dengan nilai resistansi rendah. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_test adalah tegangan uji isolasi DC (V); t_dis adalah waktu pembuangan muatan (s); R_pe adalah resistansi jalur pembumian protektif (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman pengosongan muatan: t_dis ≥ 4 × t_charge (misalnya uji 60 s memerlukan pembumian minimal 240 s atau hingga pembacaan voltmeter kurang dari 10 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Teknisi melakukan uji Polarization Index (PI) selama 10 menit (600 s) dengan tegangan 1.000 VDC pada kabel dan motor besar. Menurut aturan aman 4× waktu uji, dibutuhkan pelepasan muatan sekitar 40 menit (atau gunakan resistor discharge terverifikasi hingga tegangan terukur di bawah 10 V sebelum ditangani). Latihan: Setelah uji megger 1 menit pada tegangan 500 VDC, berapa lama waktu discharge minimum yang direkomendasikan sebelum teknisi memasang kembali kabel ke terminal relai?</p>
  <h4>Batas Cakupan</h4><p>Subbab 17D (Keselamatan Tegangan Induksi dan Pentanahan Peralatan Uji): Berfokus pada keselamatan kerja listrik, LOTO, dan bahaya sekunder CT terbuka; komisioning FAT/SAT dibahas di Bab 18. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Prosedur megger dan pelepasan muatan ini diterapkan langsung pada tahapan uji FAT/SAT komisioning pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji megger tegangan tinggi pada kabel motor sementara kabel tegangan atau terminal proteksi ground fault pada relai elektronik masih tersambung sehingga modul elektronik rusak seketika.</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan Label Peringatan, Pelatihan Teknisi, dan Audit Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Standarisasi dokumentasi lapangan agar siapa pun yang bekerja di MCC memahami batas operasi dan risiko panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar elemen wajib pada label keselamatan panel MCC serta kriteria kompetensi petugas pemeliharaan proteksi.</p>
  <h4>Poin bahasan</h4><p>Setiap pintu kompartemen starter motor wajib dilengkapi label permanen yang memuat tegangan operasional, arus FLC motor, kode tag peralatan, batas energi insiden arc flash, dan peringatan sumber tegangan ganda jika terdapat daya kontrol eksternal. Semua modifikasi setelan relai overload (seperti I_r atau kelas trip) harus dicatat pada logsheet panel agar teknisi piket berikutnya tidak keliru saat melakukan troubleshooting. Audit keselamatan berkala memastikan pelindung terminal finger-safe (IP20) terpasang utuh dan tidak ada celah terbuka menuju busbar bertegangan. Hanya personel terkualifikasi yang berwenang membuka blok shorting CT dan mengubah parameter proteksi. Sumber: <a href="https://www.pes-psrc.org/kb/report/1015.pdf">IEEE PES-PSRC Report on C37.96-2012 Guide for AC Motor Protection</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Tag ID adalah penomoran unik starter motor; IP20 adalah standar perlindungan terhadap sentuhan jari tidak sengaja; log_rev adalah catatan riwayat perubahan setelan proteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan kelengkapan label per kompartemen: rasio kepatuhan = (jumlah label lengkap dan terbaca / total kompartemen MCC) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dari 24 kompartemen starter pada sebuah MCC, ditemukan 3 kompartemen tanpa label peringatan tegangan ganda kontrol dan 1 label nilai FLC memudar. Tingkat kepatuhan label adalah (20 / 24) × 100% = 83,3%, sehingga memerlukan tindakan perbaikan label sebelum serah terima operasi. Latihan: Sebuah MCC baru memiliki 18 laci starter; 16 laci memiliki label arc flash lengkap, sedangkan 2 laci belum diberi penandaan Tag ID. Hitung persentase kepatuhan label saat inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17E (Kepatuhan Label Peringatan, Pelatihan Teknisi, dan Audit Keselamatan): Berfokus pada keselamatan kerja listrik, LOTO, dan bahaya sekunder CT terbuka; komisioning FAT/SAT dibahas di Bab 18. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pencatatan perubahan setelan dan verifikasi label masuk ke dalam berkas serah terima akhir proyek pada Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan penutup akrilik pelindung busbar atau tutup terminal relai hilang setelah perawatan sehingga meningkatkan risiko kontak tidak sengaja oleh operator lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Komisioning, Uji FAT/SAT, dan Injeksi Arus Sekunder</h2></summary>
<p><strong>Catatan:</strong> Membahas tahapan verifikasi proteksi motor di pabrik pembuat panel (FAT) maupun di lokasi proyek (SAT), termasuk prosedur uji injeksi arus primer/sekunder dan pencatatan hasil.</p>
  <details>
  <summary><h3>A. Daftar Periksa Inspeksi Visual dan Verifikasi Nilai Setelan (Settings Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Tahapan awal sebelum memberi tegangan guna memastikan kesesuaian fisik perangkat terhadap gambar desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan inspeksi mekanis, pengecekan torsi baut, dan verifikasi parameter relai overload terhadap settings sheet resmi.</p>
  <h4>Poin bahasan</h4><p>Sebelum pengujian elektrik dimulai, seluruh komponen pada starter motor harus diverifikasi terhadap single-line diagram dan motor datasheet: rating MCCB/sekering, ukuran kontaktor, rasio CT, serta setelan I_r dan kelas trip relai overload. Kekencangan baut terminal daya harus dicek menggunakan kunci torsi (torque wrench) sesuai spesifikasi katalog dan diberi tanda garis inspeksi (torque seal) agar pelonggaran termal mudah terlihat di kemudian hari. Arah lilitan dan polaritas kabel pada CBCT serta sambungan shield diperiksa secara visual. Pastikan pula tidak ada serpihan kawat tembaga atau debu pengeboran tertinggal di dalam kompartemen. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_bolt adalah torsi pengencangan terminal (N·m); SLD adalah Single-Line Diagram; FAT adalah Factory Acceptance Test; SAT adalah Site Acceptance Test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan validasi nilai setting: |I_r,panel − I_r,desain| = 0 dan rasio CT fisik = rasio CT pada parameter relai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Settings sheet menetapkan motor 55 kW (FLC 98 A) memakai CT 150/5 A dan setelan relai elektronik I_r = 98 A, Kelas 10. Saat inspeksi panel ditemukan CT fisik terpasang 100/5 A sementara parameter relai terisi 150 A. Kesalahan ini membuat relai membaca arus 1,5× lebih tinggi dari kenyataan dan memicu trip palsu meski beban normal. Latihan: Motor FLC 72 A dirancang memakai CT 100/5 A dan disetel I_r = 72 A. Jika teknisi salah memasukkan rasio CT 200/5 A di menu relai, berapa arus aktual motor yang dibutuhkan agar relai melihat arus 72 A?</p>
  <h4>Batas Cakupan</h4><p>Subbab 18A (Daftar Periksa Inspeksi Visual dan Verifikasi Nilai Setelan (Settings Sheet)): Berfokus pada komisioning FAT/SAT, tahanan isolasi, dan uji injeksi arus; pemeliharaan dan BOM dibahas di Bab 19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Seluruh nilai acuan dalam settings sheet diturunkan dari perhitungan koordinasi dan pemilihannya pada Bab 2, 7, 10, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan torsi baut terminal daya sehingga sambungan kendor menimbulkan resistansi kontak tinggi, pemanasan lokal, dan trip palsu pada relai bimetal.</p>
  </details>
  <details>
  <summary><h3>B. Uji Tahanan Isolasi (IR) dan Kontinuitas Pembumian</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kondisi isolasi lilitan motor dan kabel bebas kebocoran arus sebelum penyalaan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengukuran tahanan isolasi (megger) pada motor dan kabel daya serta menilai kelayakannya terhadap batas minimum standar.</p>
  <h4>Poin bahasan</h4><p>Pengukuran tahanan isolasi dilakukan antara masing-masing fasa terhadap tanah (U-PE, V-PE, W-PE) dan antar-fasa setelah kabel dilepas dari terminal kontaktor/relai elektronik sensitif. Untuk motor tegangan rendah 400 V, uji dilakukan pada 500 VDC selama 1 menit. Nilai minimum kelayakan umumnya merujuk IEEE 43 (minimal R_1min = kV + 1 MΩ untuk lilitan lama atau jauh di atas 5–100 MΩ untuk lilitan baru). Apabila nilai IR rendah akibat kelembapan penyimpanan panjang, motor wajib dikeringkan menggunakan space heater atau oven pemanas sebelum dijalankan. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_1min adalah resistansi isolasi pada detik ke-60 (MΩ); PI adalah Polarization Index (R_10min / R_1min); R_min adalah batas kelayakan minimum (MΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas IEEE 43 (sistem modern): PI = R_10min / R_1min (nilai baik ≥ 2,0); konversi suhu mendekati 40 °C: R_40 = R_T × 0,5^((40 − T)/10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor baru 400 V menunjukkan tahanan isolasi R_1min = 180 MΩ pada suhu lilitan 30 °C. Koreksi ke suhu standar 40 °C menghasilkan R_40 = 180 × 0,5^((40 − 30)/10) = 180 × 0,5 = 90 MΩ. Nilai ini masih jauh di atas batas minimum 5 MΩ sehingga lilitan dinyatakan sehat dan siap operasi. Latihan: Jika pengukuran pada suhu 20 °C menghasilkan R_1min = 120 MΩ, hitung estimasi nilai terkoreksi pada suhu 40 °C menggunakan rumus pendekatan di atas.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18B (Uji Tahanan Isolasi (IR) dan Kontinuitas Pembumian): Berfokus pada komisioning FAT/SAT, tahanan isolasi, dan uji injeksi arus; pemeliharaan dan BOM dibahas di Bab 19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan prosedur pengosongan muatan pasca-megger wajib mematuhi aturan keselamatan yang telah ditetapkan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai tahanan isolasi motor yang diukur saat pagi dingin (22 °C) langsung terhadap angka tahun lalu saat motor masih hangat (55 °C) tanpa koreksi suhu sehingga salah mendiagnosis penurunan isolasi.</p>
  </details>
  <details>
  <summary><h3>C. Uji Injeksi Arus Sekunder pada Relai Elektronik dan Numerik</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi akurasi kurva trip I^2t, phase failure, dan ground fault tanpa menyalakan motor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji injeksi arus sekunder pada dua atau tiga titik kurva (misalnya 1,5×, 3×, dan 6× I_r) serta membandingkan waktu trip aktual terhadap toleransi katalog.</p>
  <h4>Poin bahasan</h4><p>Pengujian injeksi arus sekunder menggunakan alat injeksi arus (relay test set) yang dihubungkan langsung ke terminal CT input relai elektronik. Minimal dua hingga tiga titik kurva diuji: titik pick-up (1,05–1,20 × I_r untuk memastikan batas tidak trip dan batas trip), titik beban menengah (2–3 × I_r), dan titik beban berat (6 × I_r). Waktu trip terukur dicatat lalu dibandingkan dengan batas toleransi standar IEC 60947-4-1 atau ±5–10% spesifikasi pabrikan. Fungsi tambahan seperti phase loss (salah satu fasa di-nolkan) dan ground fault (suntikan arus ke input CBCT) juga diverifikasi hingga kontak 95-96 benar-benar membuka koil kontaktor. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_meas adalah waktu trip terukur saat uji (s); t_calc adalah waktu trip teoretis dari kurva relai (s); Err_t adalah deviasi waktu (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Err_t = ((t_meas − t_calc) / t_calc) × 100%; batas penerimaan tipikal untuk relai elektronik adalah |Err_t| ≤ 10% (atau lebih ketat sesuai manual pabrikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Relai elektronik Kelas 10 (I_r = 100 A, rasio CT 100/5 A) diuji pada titik 6 × I_r dengan injeksi sekunder 6 × 5 = 30 A. Waktu trip kurva teoretis adalah 8,5 s, dan hasil uji terukur t_meas = 8,85 s. Deviasi waktu Err_t = ((8,85 − 8,5) / 8,5) × 100% = +4,12%, sehingga dinyatakan lulus dalam batas ±10%. Latihan: Titik uji kedua dilakukan pada 3 × I_r dengan waktu teoretis 32,0 s. Jika alat uji mencatat trip pada 30,2 s, hitung deviasi persentase dan tentukan status lulus atau gagal (batas ±10%).</p>
  <h4>Batas Cakupan</h4><p>Subbab 18C (Uji Injeksi Arus Sekunder pada Relai Elektronik dan Numerik): Berfokus pada komisioning FAT/SAT, tahanan isolasi, dan uji injeksi arus; pemeliharaan dan BOM dibahas di Bab 19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Bentuk kurva teoretis dan batas toleransi trip merujuk langsung pada IEC 60947-4-1 di Bab 2 serta model termal Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa me-reset memori termal relai ke 0% (cold state) di antara pengujian titik pertama dan titik kedua sehingga waktu trip pengujian berikutnya menjadi jauh lebih cepat dan dianggap relai rusak.</p>
  </details>
  <details>
  <summary><h3>D. Uji Injeksi Primer untuk Relai Bimetal dan Verifikasi CBCT</h3></summary>
  <p><strong>Catatan:</strong> Menguji rantai proteksi secara menyeluruh dari busbar/kabel daya melewati CT hingga mekanisme trip mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi fungsi trip termal bimetal dan polaritas rangkaian CBCT dengan injeksi arus primer langsung.</p>
  <h4>Poin bahasan</h4><p>Pada relai overload termal bimetal yang tidak memiliki port injeksi sekunder, pengujian dilakukan dengan injeksi arus primer (primary injection test set) langsung melewati terminal daya L1-L2-L3. Injeksi primer juga dipakai untuk memverifikasi keutuhan jalur kabel, rasio aktual, dan pemasangan konduktor pada CBCT. Untuk uji CBCT, kawat uji dilewatkan satu kali melalui jendela CBCT lalu dialiri arus sebesar 1,2–1,5 × setelan I_pickup,g guna membuktikan relai trip tepat waktu. Pengujian injeksi ketiga fasa secara bergantian memastikan tidak ada fasa terbalik atau konektor terlepas. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_inj,p adalah arus uji primer (A); N_turn adalah jumlah lilitan kawat uji melewati jendela CBCT; I_eff,cbct adalah arus efektif terbaca CBCT (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perkalian lilitan CBCT: I_eff,cbct = I_inj,p × N_turn (membantu menguji setelan besar menggunakan alat injeksi berarus kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah CBCT disetel pada I_pickup,g = 12 A, sementara alat uji hanya mampu mengeluarkan 4 A kontinu. Teknisi melilitkan kabel uji sebanyak N_turn = 4 kali menembus jendela CBCT dan mengalirkan arus 3,5 A. Arus efektif yang dirasakan CBCT menjadi 3,5 × 4 = 14,0 A (116,7% dari setelan) sehingga memverifikasi elemen 50G bekerja dengan akurat. Latihan: Setelan CBCT adalah 20 A dan alat uji mampu memberikan arus 5 A. Berapa jumlah lilitan minimum kabel uji melewati jendela CBCT agar arus efektif mencapai minimal 25 A (125% dari setelan)?</p>
  <h4>Batas Cakupan</h4><p>Subbab 18D (Uji Injeksi Primer untuk Relai Bimetal dan Verifikasi CBCT): Berfokus pada komisioning FAT/SAT, tahanan isolasi, dan uji injeksi arus; pemeliharaan dan BOM dibahas di Bab 19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Pemasangan lilitan balik dan posisi kabel pada jendela CBCT harus mengikuti kaidah fisik pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan arus uji primer tinggi pada relai bimetal dalam durasi lama tanpa menunggu pendinginan penuh sehingga terjadi perubahan sifat pegas atau deformasi permanen pada strip bimetal.</p>
  </details>
  <details>
  <summary><h3>E. Uji Fungsional Start-Stop, Pencatatan Arus Operasi, dan Berita Acara</h3></summary>
  <p><strong>Catatan:</strong> Penyalaan perdana motor terhubung beban guna memvalidasi keseimbangan arus, suhu, dan tanda tangan serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan uji jalan perdana (no-load dan full-load run) serta menyusun dokumen berita acara komisioning yang lengkap.</p>
  <h4>Poin bahasan</h4><p>Setelah semua pengujian proteksi statis lulus, motor dijalankan pertama kali tanpa beban kopling (solo run) untuk memeriksa arah putaran, getaran awal, dan arus tanpa beban. Setelah kopling terpasang, pengujian beban penuh dilakukan sambil mencatat arus ketiga fasa, tegangan busbar, persentase ketidakseimbangan, suhu bantalan, dan waktu akselerasi aktual (t_acc). Nilai waktu start dan arus puncak ini dibandingkan dengan asumsi perhitungan awal guna memastikan kelas trip benar-benar aman. Seluruh data uji, foto panel, dan perubahan setelan terakhir dibukukan dalam Berita Acara Komisioning yang ditandatangani kontraktor serta pemilik fasilitas. Sumber: <a href="https://library.e.abb.com/public/af1f5d638ffddcdec12579f7002d30c7/REM610_TRM_752263_ENh_IEC.pdf">ABB Motor Protection Relay REM610 Technical Reference Manual (752263)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_avg adalah arus rata-rata ketiga fasa (A); %Unb adalah ketidakseimbangan arus fasa (%); t_acc,act adalah waktu start aktual terukur (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>%Unb = (|I_max,dev − I_avg| / I_avg) × 100%; nilai sehat operasi kontinu biasanya kurang dari 2–5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat uji beban penuh motor pompa 75 kW, arus fasa terukur: I_R = 112 A, I_S = 115 A, dan I_T = 113 A. Arus rata-rata I_avg = (112 + 115 + 113) / 3 = 113,33 A. Deviasi maksimum adalah |115 − 113,33| = 1,67 A sehingga ketidakseimbangan arus (1,67 / 113,33) × 100% = 1,47% (sangat baik). Latihan: Pengukuran beban penuh menunjukkan I_R = 82 A, I_S = 88 A, dan I_T = 85 A. Hitung I_avg dan persentase ketidakseimbangan arus %Unb.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18E (Uji Fungsional Start-Stop, Pencatatan Arus Operasi, dan Berita Acara): Berfokus pada komisioning FAT/SAT, tahanan isolasi, dan uji injeksi arus; pemeliharaan dan BOM dibahas di Bab 19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data baseline arus dan suhu dari komisioning perdana ini akan menjadi pembanding utama selama pemeliharaan berkala pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menutup berita acara komisioning hanya berdasarkan uji solo run tanpa beban, padahal masalah trip saat akselerasi dan ketidaksesuaian kelas trip umumnya baru muncul pada beban penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pemeliharaan, Troubleshooting, dan Daftar Material (BOM)</h2></summary>
<p><strong>Catatan:</strong> Membahas jadwal pemeliharaan preventif, pohon keputusan diagnosis trip berulang, analisis data fault record, serta penyusunan Bill of Materials (BOM) panel starter motor.</p>
  <details>
  <summary><h3>A. Jadwal Pemeliharaan Preventif dan Inspeksi Termografi Inframerah</h3></summary>
  <p><strong>Catatan:</strong> Kegiatan rutin bulanan dan tahunan untuk mencegah kegagalan sambungan maupun penurunan performa proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana pemeliharaan preventif panel proteksi motor termasuk ambang prioritas temuan suhu termografi.</p>
  <h4>Poin bahasan</h4><p>Pemeliharaan preventif mencakup inspeksi visual kebersihan filter udara panel, pembacaan catatan alarm/trip dari layar relai elektronik, dan uji fungsi tombol TEST manual setiap 6–12 bulan. Inspeksi termografi inframerah (IR) wajib dilakukan saat panel berbeban normal tanpa mengganggu operasi untuk mendeteksi hot-spot pada sambungan kabel, terminal relai bimetal, atau busbar. Penilaian selisih suhu (ΔT) antara satu fasa dengan fasa lain atau terhadap suhu referensi menentukan tingkat urgensi perbaikan. Jadwal pengujian injeksi ulang dan pengencangan torsi baut umumnya diterapkan setiap 2–3 tahun atau saat shutdown besar pabrik. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_ir adalah selisih suhu hot-spot terhadap fasa sejenis yang normal (°C); P1/P2/P3 adalah prioritas tindak lanjut perbaikan termografi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan umum prioritas termografi: ΔT 1–3 °C (normal/pantau), 4–15 °C (perbaiki terjadwal), di atas 15 °C (segera perbaiki karena risiko kegagalan tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hasil pemindaian IR pada kontaktor starter 90 kW menunjukkan suhu terminal L1 = 44 °C, L2 = 45 °C, dan L3 = 68 °C. Selisih suhu fasa L3 dibanding fasa sehat terdekat adalah ΔT_ir = 68 − 45 = 23 °C. Temuan ini masuk kategori kritis (di atas 15 °C) dan mengindikasikan baut kendor atau permukaan kontak mulai aus. Latihan: Pemindaian IR pada terminal relai overload mencatat suhu L1 = 49 °C, L2 = 51 °C, dan L3 = 61 °C. Hitung ΔT_ir terbesar dan tentukan kategori prioritas tindak lanjutnya.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19A (Jadwal Pemeliharaan Preventif dan Inspeksi Termografi Inframerah): Berfokus pada pemeliharaan preventif, troubleshooting, dan penyusunan BOM; studi kasus terpadu dibahas di Bab 20. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Suhu terminal yang tidak normal ini sangat berkaitan dengan keakuratan kompensasi dan kalibrasi elemen termal bimetal Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melakukan inspeksi termografi melalui pintu panel tertutup atau segera setelah beban dimatikan sehingga hot-spot sambungan tidak terlihat oleh kamera inframerah.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Terstruktur: Mengapa Relai Overload Terus Trip?</h3></summary>
  <p><strong>Catatan:</strong> Alur troubleshooting sistematis membedakan gangguan beban mekanis, kelistrikan, suhu panel, dan salah setelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode eliminasi berlapis untuk menemukan akar masalah ketika relai overload mengalami trip berulang.</p>
  <h4>Poin bahasan</h4><p>Langkah pertama dalam menghadapi trip berulang adalah memeriksa kode trip terakhir pada relai elektronik (OL, PF, UB, LR, GF) dan dilarang langsung menaikkan setelan arus I_r. Pengukuran arus dengan tang ampere True-RMS dan tegangan ketiga fasa dilakukan saat motor beroperasi untuk menilai apakah arus melebihi FLC atau terjadi ketidakseimbangan. Bila arus normal tetapi relai tetap trip, periksa suhu internal panel, kekencangan baut terminal, serta kondisi sambungan CT. Bila arus tinggi, lepaskan kopling mekanis guna memastikan apakah masalah bersumber dari beban mekanis (bantalan macet, pompa tersumbat) atau gangguan lilitan stator. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>OL adalah Overload; PF adalah Phase Failure; UB adalah Current Unbalance; LR adalah Locked Rotor; GF adalah Ground Fault.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan daya input aktual saat diagnosis: P_in = √3 · V_ll · I_avg · cosφ; rasio beban = (I_avg / FLC) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Motor 30 kW, 400 V (FLC 56 A) mengalami trip OL setiap 20 menit. Pengukuran tang ampere saat beroperasi menunjukkan arus 64 A (114,3% FLC) yang seimbang pada ketiga fasa dengan tegangan 398 V. Setelah kopling pompa dilepas, arus tanpa beban turun ke 18 A (normal). Diagnosis memastikan beban pompa meningkat (misalnya penyumbatan impeller atau katup keluar terbuka penuh melebihi kurva desain). Latihan: Motor 45 kW (FLC 84 A) trip berulang; pengukuran mencatat I_R = 82 A, I_S = 80 A, dan I_T = 2 A pada tegangan 400 V/399 V/398 V. Tentukan akar masalah paling mungkin dari pola arus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19B (Diagnosis Terstruktur: Mengapa Relai Overload Terus Trip?): Berfokus pada pemeliharaan preventif, troubleshooting, dan penyusunan BOM; studi kasus terpadu dibahas di Bab 20. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penggunaan kode gangguan spesifik memaksimalkan kapabilitas logging dan SOE yang telah dijelaskan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan dial setelan I_r di atas 110–120% FLC sebagai jalan pintas agar motor berhenti trip; tindakan ini justru memicu kebakaran lilitan stator.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Fault Record, Trend Memori Termal, dan Analisis Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rekaman arus sesaat saat trip untuk membedakan start berat, hubung singkat, dan gangguan proses bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan parameter rekaman gangguan (fault record) relai elektronik untuk menentukan tindakan korektif permanen.</p>
  <h4>Poin bahasan</h4><p>Relai proteksi motor numerik mampu menyimpan beberapa catatan gangguan terakhir (last 5–10 trip records) lengkap dengan nilai arus tiap fasa, tegangan, arus tanah, suhu RTD, dan nilai kapasitas termal (%) sesaat sebelum trip. Perbandingan nilai arus saat trip terhadap arus nominal memberikan petunjuk langsung: trip pada 115–130% FLC setelah beberapa puluh menit menunjukkan beban lebih kontinu, sedangkan trip pada 400–600% FLC dalam beberapa detik mengarah ke locked rotor atau start terlalu lambat. Perekaman tren suhu RTD harian juga mampu memperingatkan penurunan performa pendinginan berminggu-minggu sebelum trip pertama terjadi. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_trip adalah arus fasa tercatat tepat saat trip (A); θ_trip adalah nilai kapasitas termal saat trip (%); t_run adalah lama operasi sebelum trip (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio keparahan arus trip: k_trip = I_trip / I_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Fault record motor 110 kW (I_r = 195 A) mencatat trip dengan I_R = 540 A, I_S = 550 A, I_T = 545 A pada t_run = 3,2 detik dengan kode trip LR dan kapasitas termal 42%. Rasio k_trip = 545 / 195 = 2,79×; nilai ini jauh di bawah arus locked rotor start awal namun cukup tinggi untuk memastikan gangguan macet mekanis/jam di tengah putaran sehingga melampaui batas stall. Tindakan perbaikan diarahkan ke pemeriksaan mekanis beban. Latihan: Fault record menampilkan I_trip = 228 A untuk motor I_r = 195 A pada t_run = 48 menit dengan θ_trip = 100%. Hitung rasio k_trip dan jelaskan kategori gangguan yang terjadi.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19C (Membaca Fault Record, Trend Memori Termal, dan Analisis Kegagalan): Berfokus pada pemeliharaan preventif, troubleshooting, dan penyusunan BOM; studi kasus terpadu dibahas di Bab 20. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data tren suhu RTD dan kapasitas termal melengkapi pemahaman model memori termal pada Bab 6 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol clear fault history sebelum mencatat atau mengunduh data gangguan ke komputer sehingga bukti krusial analisis akar masalah hilang.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Suku Cadang (Spare Parts) dan Strategi Penggantian Relai</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jenis dan jumlah suku cadang kritis agar downtime pemeliharaan tetap rendah tanpa penumpukan modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan minimum suku cadang relai overload, kontaktor, CT, dan sekering berdasarkan kekritisan motor.</p>
  <h4>Poin bahasan</h4><p>Penggantian relai bimetal tua dengan relai elektronik modern memerlukan perhatian terhadap dimensi pemasangan (adapter plate), tegangan suplai kontrol eksternal, serta kisaran rentang arus CT. Untuk panel MCC industri, stok suku cadang biasanya diklasifikasikan berdasarkan jumlah populasi unit terpasang dan tingkat kekritisan proses (vital, essential, non-essential). Sekering aM merupakan barang habis pakai sehingga stok satu set (3 buah) per ukuran rating wajib tersedia di ruang listrik. Menyimpan cadangan file konfigurasi parameter relai numerik (offline backup file) memangkas waktu pemulihan ketika satu unit relai elektronik harus diganti total. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_pop adalah jumlah unit starter identik terpasang; r_sp adalah rasio cadangan rekomendasi (%); N_sp adalah jumlah unit cadangan minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_sp = pembulatan ke atas(N_pop × r_sp) dengan minimum 1 unit untuk tipe kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah pabrik memiliki 18 unit relai overload elektronik ukuran rangka sama (r_sp = 10%) serta 24 buah sekering aM 63 A terpasang (r_sp = 25%). Kebutuhan cadangan minimum adalah ⌈18 × 0,10⌉ = 2 unit relai elektronik dan ⌈24 × 0,25⌉ = 6 buah sekering aM 63 A (2 set). Latihan: Jika terpasang 12 unit relai termistor PTC yang sama untuk motor kritis (r_sp = 15%), berapa unit cadangan minimum yang harus disimpan di gudang?</p>
  <h4>Batas Cakupan</h4><p>Subbab 19D (Manajemen Suku Cadang (Spare Parts) dan Strategi Penggantian Relai): Berfokus pada pemeliharaan preventif, troubleshooting, dan penyusunan BOM; studi kasus terpadu dibahas di Bab 20. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan strategi backup file parameter mempermudah pemulihan ulang saat verifikasi pascaganti di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengganti relai overload dengan merek berbeda yang tidak terdaftar dalam tabel koordinasi Tipe 2 (Bab 12) saat kondisi darurat sehingga menurunkan tingkat keselamatan hubung singkat.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan Daftar Material (BOM) Paket Proteksi Motor</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh item teknis, aksesoris pemasangan, dan spesifikasi agar siap proses pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun Bill of Materials (BOM) yang lengkap dan bebas celah aksesoris untuk satu laci starter motor terproteksi.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling umum dalam pengadaan panel proteksi motor adalah hanya mencantumkan unit utama (MCCB, kontaktor, relai overload) tanpa aksesoris penting. Aksesoris esensial mencakup: blok terminal hubung singkat (shorting block) untuk CT, konektor busbar atau adapter pemasangan relai, kontak bantu tambahan NO/NC, relai termistor PTC atau modul RTD, CBCT beserta ukuran diameter jendela sesuai kabel, serta modul komunikasi fieldbus. Pencantuman kode koordinasi Tipe 2 dan suhu referensi derating pada keterangan BOM mencegah pemasok menawarkan komponen di bawah standar. Verifikasi ulang kesesuaian tegangan koil kontaktor (24 VDC, 110 VAC, atau 230 VAC) wajib dilakukan sebelum pemesanan. Sumber: <a href="https://library.e.abb.com/public/cf3dd46efd5e42b583732c693113038e/2CDC107045D0201_Rev.%20D%2011.01.2018.pdf?x-sign=3PE33towrieu3vyxv7DLqjDHes0rUTIBkYkAkpmimuDZ4uIZzT8qRDSnqS8ilhKT">ABB Electronic Overload Relays EF460 and EF750 Data Sheet (2CDC107045D0201)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>BOM adalah Bill of Materials; Qty adalah jumlah komponen per starter; Spec adalah spesifikasi pengenal lengkap (Arus, Tegangan, IP, Kelas Trip).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi subtotal per laci starter: C_starter = Σ(Qty_i × Harga_satuan_i); total MCC = N_laci × C_starter + biaya perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Estimasi BOM ilustratif untuk satu starter 30 kW (400 V) Tipe 2 meliputi: MCCB magnetik 80 A (Rp2.400.000), kontaktor AC-3 65 A koil 230 VAC (Rp1.650.000), relai overload elektronik 25–100 A (Rp2.100.000), CBCT dia. 65 mm (Rp850.000), dan aksesoris/shorting block/kabel (Rp600.000). Total komponen per starter adalah Rp7.600.000. Latihan: Jika terdapat 4 unit starter 30 kW identik dan ditambah 1 modul komunikasi Ethernet bersama seharga Rp3.200.000 serta biaya perakitan 15% dari total komponen, hitung estimasi total biaya paket tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19E (Penyusunan Daftar Material (BOM) Paket Proteksi Motor): Berfokus pada pemeliharaan preventif, troubleshooting, dan penyusunan BOM; studi kasus terpadu dibahas di Bab 20. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Struktur BOM ini diterapkan secara lengkap untuk menghitung kebutuhan nyata dua studi kasus terpadu di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memesan CBCT berdasarkan ukuran arus saja tanpa memeriksa diameter luar (OD) bundel ketiga kabel fasa motor sehingga kabel tidak muat masuk ke dalam jendela CBCT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Desain Terpadu: Motor Pompa 90 kW dan Konveyor 15 kW</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh rumus, standar IEC 60947-4-1, pemilihan sensor, koordinasi TCC/ground fault, derating lingkungan, dan BOM ke dalam dua desain nyata siap produksi.</p>
  <details>
  <summary><h3>A. Spesifikasi Proyek dan Perhitungan Arus Dasar Kedua Motor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan data pelat nama, kondisi lingkungan panel MCC, serta arus hubung singkat sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus nominal (FLC), arus start, dan arus hubung singkat busbar sebagai fondasi perhitungan kedua studi kasus.</p>
  <h4>Poin bahasan</h4><p>Studi kasus A adalah motor pompa sentrifugal pendingin 90 kW, 400 V, 3-fasa, 50 Hz, efisiensi 94,2%, cosφ 0,87, SF 1,15, arus start 6,5× FLC (t_acc = 9 s), dilengkapi PTC &amp; PT100 bantalan. Studi kasus B adalah motor konveyor material 15 kW, 400 V, 3-fasa, 50 Hz, efisiensi 90,5%, cosφ 0,84, SF 1,0, arus start 7,0× FLC (t_acc = 12 s) dengan risiko sumbatan mekanis. Kedua starter berada dalam panel MCC IP54 bersuhu internal maksimum 50 °C pada ketinggian 400 mdpl dengan arus hubung singkat busbar prospektif 36 kA. Seluruh komponen ditargetkan memenuhi koordinasi Tipe 2 IEC 60947-4-1. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>FLC_A adalah arus nominal motor pompa 90 kW (A); FLC_B adalah arus nominal motor konveyor 15 kW (A); I_sc,bus adalah arus hubung singkat busbar (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>FLC = P_out / (√3 × V_ll × η × cosφ); I_start = k_start × FLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk Motor A (90 kW): FLC_A = 90.000 / (√3 × 400 × 0,942 × 0,87) = 90.000 / 567,8 = 158,5 A; arus start I_start,A = 6,5 × 158,5 = 1.030,3 A. Untuk Motor B (15 kW): FLC_B = 15.000 / (√3 × 400 × 0,905 × 0,84) = 15.000 / 526,7 = 28,5 A; arus start I_start,B = 7,0 × 28,5 = 199,5 A. Latihan: Jika Motor A diubah efisiensinya menjadi 95,5% dan cosφ menjadi 0,89, hitung kembali FLC_A dan I_start,A baru (k_start = 6,5).</p>
  <h4>Batas Cakupan</h4><p>Subbab 20A (Spesifikasi Proyek dan Perhitungan Arus Dasar Kedua Motor): Berfokus pada sintesis perhitungan, koordinasi Tipe 2, derating, dan BOM studi kasus pompa 90 kW serta konveyor 15 kW dari Bab 1–19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Data FLC dan faktor layanan (SF) ini menerapkan rumus dasar dari Bab 1 dan kondisi lingkungan derating dari Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perkiraan kasar 2 A/kW untuk motor 90 kW (180 A) tanpa menghitung nilai efisiensi dan faktor daya aktual sehingga salah memilih rentang arus CT dan relai.</p>
  </details>
  <details>
  <summary><h3>B. Desain Proteksi Studi Kasus A: Motor Pompa 90 kW (Relai Elektronik)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan relai overload elektronik berbasis CT, kelas trip, proteksi dry-run, ground fault CBCT, dan integrasi PTC/PT100.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun setelan lengkap proteksi Motor A meliputi I_r, CT, kelas trip, 46, 37 (underload), 50G/51G, serta suhu.</p>
  <h4>Poin bahasan</h4><p>Motor pompa 90 kW memerlukan proteksi lengkap terhadap beban lebih, dry-run, ketidakseimbangan fasa, dan gangguan tanah sensitif. Dipilih relai overload elektronik berbasis komunikasi Modbus RTU dengan CT eksternal rasio 200/5 A (FLC 158,5 A berada pada 79,3% rating CT). Dengan SF 1,15 dan pertimbangan suhu ambien ruang, setelan I_r ditetapkan pada 158,5 A (100% FLC) dengan kelas trip 10E (waktu start 9 s cukup aman). Proteksi tambahan diaktifkan: Phase Unbalance (ANSI 46) 15% tunda 5 s, Underload dry-run (ANSI 37) 55% FLC (87 A) tunda 5 s dengan inhibit start 12 s, serta Ground Fault CBCT 10% FLC (16 A) tunda 0,2 s. Sinyal PTC stator dan PT100 bantalan (alarm 85 °C, trip 100 °C) diintegrasikan ke relai. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_r,A adalah setelan arus nominal (A); %CT_load adalah pemanfaatan kapasitas CT (%); I_ul,A adalah ambang dry-run (A); I_gf,A adalah ambang ground fault CBCT (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan pemanfaatan CT: %CT_load = (FLC_A / I_ct,p) × 100% (ideal antara 60–85%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pemanfaatan CT 200/5 A adalah (158,5 / 200) × 100% = 79,25% (optimal). Ambang trip beban lebih minimum pada 1,20 × I_r = 190,2 A dan batas tidak trip pada 1,05 × I_r = 166,4 A. Pada arus start 1.030,3 A, rasio terhadap I_r adalah 6,5× yang diselesaikan dalam 9 s tanpa memicu kurva Kelas 10E. Latihan: Periksa rasio pemanfaatan CT seandainya dipilih CT 250/5 A, lalu hitung nilai ambang tidak trip (1,05 × I_r) dan ambang pasti trip (1,20 × I_r) jika I_r = 158,5 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20B (Desain Proteksi Studi Kasus A: Motor Pompa 90 kW (Relai Elektronik)): Berfokus pada sintesis perhitungan, koordinasi Tipe 2, derating, dan BOM studi kasus pompa 90 kW serta konveyor 15 kW dari Bab 1–19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Desain ini menyatukan pemilihan CT (Bab 7), memori termal elektronik (Bab 6), underload pompa (Bab 15), CBCT (Bab 11), dan RTD bantalan (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memakai relai termal bimetal kelas 10 sederhana pada pompa 90 kW kritis tanpa proteksi dry-run, ground fault sensitif, maupun pemantauan bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Desain Proteksi Studi Kasus B: Motor Konveyor 15 kW (Start Berat dan Jam)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan proteksi untuk motor 15 kW dengan durasi start 12 s dan risiko sumbatan mekanis berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jenis relai, kelas trip, dan setelan proteksi jam/stall (51LR) pada motor konveyor 15 kW.</p>
  <h4>Poin bahasan</h4><p>Motor konveyor 15 kW (FLC 28,5 A) memiliki waktu start 12 detik pada arus 7× FLC akibat inersia sabuk bermuatan penuh dan berisiko mengalami penyumbatan material. Bila menggunakan relai bimetal kelas 10, waktu trip pada 7× FLC berkisar 6–9 detik sehingga pasti gagal start. Oleh karena itu dipilih relai overload elektronik langsung (range 10–40 A) atau bimetal kelas 20; dipilih versi elektronik agar memiliki elemen proteksi Jam/Stall (ANSI 51LR) yang akurat. Setelan I_r = 28,5 A, Kelas 20E (t_trip pada 7× FLC sekitar 18–20 s sehingga margin di atas 12 s memadai), serta elemen Jam diaktifkan pasca-start pada 200% FLC (57 A) dengan tunda waktu 2,0 s. Mode reset dikunci ke Manual Reset demi keselamatan operator konveyor. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_r,B adalah setelan arus nominal (A); I_jam,B adalah ambang jam/stall (A); t_jam,B adalah tunda waktu jam (s); t_trip,20E adalah estimasi waktu trip kurva 20E (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan margin waktu start: Δt_start = t_trip,20E − t_acc,B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan waktu akselerasi aktual t_acc,B = 12 s dan estimasi waktu trip kurva 20E pada 7× FLC sebesar 18,5 s, tersedia margin waktu start Δt_start = 18,5 − 12,0 = 6,5 s (35,1% margin terhadap batas trip). Pada gangguan sumbatan saat berjalan (arus 65 A), elemen Jam 57 A segera trip dalam 2,0 s. Latihan: Jika akibat muatan dingin pagi hari waktu akselerasi konveyor naik menjadi 15 s, hitung sisa margin waktu start Δt_start dan evaluasi apakah kelas 20E masih layak.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20C (Desain Proteksi Studi Kasus B: Motor Konveyor 15 kW (Start Berat dan Jam)): Berfokus pada sintesis perhitungan, koordinasi Tipe 2, derating, dan BOM studi kasus pompa 90 kW serta konveyor 15 kW dari Bab 1–19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Penerapan kelas 20 dan elemen jam/stall mengacu langsung pada Bab 2, Bab 9, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan auto-reset pada konveyor 15 kW tanpa sirine peringatan sehingga berpotensi mencederai pekerja yang sedang membersihkan material macet.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi SCPD Tipe 2, Derating Panel 50 °C, dan Disipasi Panas</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kecukupan kapasitas hubung singkat 36 kA, derating suhu internal panel IP54, serta beban panas kedua starter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa paket SCPD dan kontaktor untuk Motor A dan Motor B lulus koordinasi Tipe 2 serta batas suhu 50 °C.</p>
  <h4>Poin bahasan</h4><p>Arus hubung singkat busbar adalah 36 kA pada 400 V; keduanya memakai kombinasi MCCB magnetic-only plus kontaktor AC-3 yang teruji Tipe 2 hingga I_q = 50 kA (margin 28%). Untuk Motor A (FLC 158,5 A), karena suhu internal panel 50 °C memiliki faktor derating k_T = 0,92, maka rating kontaktor dan MCCB minimum adalah 158,5 / 0,92 = 172,3 A; dipilih kontaktor AC-3 185 A dan MCCB magnetik 200 A (setelan trip magnetik 13 × 158,5 ≈ 2.060 A). Untuk Motor B (FLC 28,5 A), rating minimum pascaderating 50 °C adalah 28,5 / 0,92 = 31,0 A; dipilih kontaktor AC-3 38 A dan MCCB magnetik 40 A. Total disipasi panas kedua starter (termasuk relai elektronik dan koil) sekitar 118 W. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_min,der adalah kapasitas arus minimum pada 40 °C sebelum derating (A); I_q,marg adalah margin hubung singkat (%); P_dis,AB adalah total rugi daya kedua starter (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_min,der = FLC / k_T; I_q,marg = ((I_q,tabel − I_sc,bus) / I_q,tabel) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk Motor A: I_min,der = 158,5 / 0,92 = 172,3 A; kontaktor 185 A pada 50 °C menghasilkan I_e,der = 185 × 0,92 = 170,2 A (lebih besar dari FLC 158,5 A sehingga aman dengan margin 7,4%). Margin hubung singkat I_q,marg = ((50 − 36) / 50) × 100% = 28,0%. Latihan: Hitung rating efektif I_e,der pada 50 °C (k_T = 0,92) untuk kontaktor Motor B 38 A serta persentase marginnya terhadap FLC 28,5 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20D (Koordinasi SCPD Tipe 2, Derating Panel 50 °C, dan Disipasi Panas): Berfokus pada sintesis perhitungan, koordinasi Tipe 2, derating, dan BOM studi kasus pompa 90 kW serta konveyor 15 kW dari Bab 1–19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Seluruh kalkulasi I_q,tabel, derating suhu, dan disipasi panas ini menerapkan prosedur Bab 12 dan Bab 16 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menentukan ukuran kontaktor Motor A tepat 160 A berdasarkan FLC 158,5 A pada suhu 40 °C tanpa memperhitungkan faktor derating 0,92 pada suhu panel 50 °C (160 × 0,92 = 147,2 A di bawah FLC).</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi BOM Akhir, Ceklis Komisioning, dan Penyerahan</h3></summary>
  <p><strong>Catatan:</strong> Daftar material final ilustratif beserta ringkasan target uji injeksi sekunder sebelum operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan rekapitulasi BOM terpadu dan parameter target uji SAT untuk kedua studi kasus sebelum serah terima produksi.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi BOM menggabungkan seluruh komponen proteksi utama, CT, CBCT, relai PTC/RTD, dan aksesoris keselamatan (shorting block CT, kontak fail-safe, label peringatan). Pada tahap komisioning SAT, Motor A diuji injeksi sekunder melalui CT 200/5 A pada 1,2× I_r (190,2 A primer / 4,76 A sekunder) dan 6× I_r (951 A primer / 23,78 A sekunder) serta uji injeksi CBCT pada 1,25 × 16 = 20 A. Motor B diuji pada 1,2× I_r (34,2 A) dan 7× I_r (199,5 A) untuk memverifikasi kurva 20E plus uji elemen Jam pada 65 A selama 2,0 s. Kedua starter dilengkapi dokumentasi SLD, settings sheet, serta catatan baseline arus beban penuh untuk mendukung pemeliharaan prediktif jangka panjang. Sumber: <a href="https://library.e.abb.com/public/f41e2875c6bc9af3c1257a3000342be5/06_Overload%20Relays.pdf">ABB Overload Relays Catalogue (06_Overload Relays)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sec,test adalah arus uji sekunder (A); C_tot,AB adalah total biaya komponen ilustratif kedua starter; SAT_list adalah daftar periksa verifikasi akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus injeksi sekunder uji: I_sec,test = (I_test,primer / I_ct,p) × 5 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Estimasi biaya komponen ilustratif Motor A (MCCB magnetik 200 A + kontaktor 185 A + relai elektronik + 3 CT 200/5 A + CBCT + modul PTC/PT100 + aksesoris) sebesar Rp22.500.000. Estimasi Motor B (MCCB magnetik 40 A + kontaktor 38 A + relai elektronik 10–40 A + aksesoris) sebesar Rp6.200.000. Total komponen gabungan adalah Rp28.700.000. Untuk uji Motor A pada 6× I_r (951 A primer), arus injeksi sekunder = (951 / 200) × 5 = 23,78 A. Latihan: Hitung arus injeksi sekunder untuk titik uji 1,05 × I_r (non-trip) dan 1,20 × I_r (trip) pada Motor A (FLC 158,5 A, CT 200/5 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 20E (Rekapitulasi BOM Akhir, Ceklis Komisioning, dan Penyerahan): Berfokus pada sintesis perhitungan, koordinasi Tipe 2, derating, dan BOM studi kasus pompa 90 kW serta konveyor 15 kW dari Bab 1–19. TIDAK membahas relai diferensial (dibahas di rumpun Sistem Proteksi dan Relai (Instalasi, Proteksi, dan Keselamatan Listrik)).</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan alur perancangan dari Bab 1 hingga Bab 19 menjadi satu paket dokumentasi rekayasa yang siap produksi dan terverifikasi.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan panel MCC kepada operator tanpa melampirkan settings sheet tercetak dan arsip nilai uji injeksi sekunder sebagai pembanding saat terjadi trip perdana di lapangan.</p>
  </details>
</details>
