<h1>Metode Lain: Mikrolensing, Timing, dan Direct Imaging</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Mikrolensing gravitasi: peluang langka, radius Einstein, kaustik, degenerasi, planet dingin, dan survei Roman GBTDS; ringkasan konseptual timing pulsar (PSR B1257+12) serta variasi waktu dan durasi transit (TTV/TDV); astrometri orbit Gaia DR3 dan DR4; pencitraan langsung (direct imaging): kontras tinggi, optik adaptif ekstrem, koronagraf, reduksi noise speckle, dan sistem muda panas; evaluasi komparatif keunggulan dan keterbatasan tiap metode; serta kombinasi multi-metode untuk karakterisasi penuh sistem planet. TIDAK membahas penurunan relativitas umum yang mendasari lensa gravitasi (milik Buku 53, Relativitas Umum dan Gravitasi), tidak membahas fisika bintang neutron atau timing pulsar relativistik secara mendetail (milik rumpun Lubang Hitam dan Bintang Neutron), serta tidak mengulang geometri transit dasar (milik Buku 18) maupun ekstraksi Doppler kecepatan radial (milik Buku 19).</p>

<details>
<summary><h2>Bab 1: Peta Metode Pelengkap dan Ruang Parameter Deteksi Eksoplanet</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memosisikan mikrolensing, timing, astrometri, dan direct imaging terhadap metode transit dan kecepatan radial serta memetakan batas ruang parameter dan konversi satuan.</p>

  <details>
  <summary><h3>A. Kedudukan Metode Pelengkap di Luar Transit dan Kecepatan Radial</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan peran strategis empat metode pelengkap terhadap dominasi transit dan RV dalam katalog eksoplanet modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara kuantitatif rezim fisis (massa planet, jarak orbit, dan umur bintang) yang hanya dapat dijangkau oleh mikrolensing, timing, astrometri, atau pencitraan langsung dibanding transit dan RV.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan metode langsung vs tidak langsung; celah populasi planet berjarak jauh dan dingin di luar 1 AU; peran pulsar timing sebagai penemuan historis pertama; kontribusi TTV pada sistem kompak multi-planet; sinergi dengan arsip NASA Exoplanet Archive (>5.800 planet terkonfirmasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode tidak langsung (deteksi lewat gangguan posisi, waktu tiba, kecerlangan, atau gerak bintang induk); metode langsung (penangkapan foton pantulan atau emisi termal planet); massa planet m_p (M_Jup atau M_Earth); sumbu semimayor a (AU).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) identifikasi besaran fisis terukur tiap metode (magnifikasi A(t), residu waktu O-C, simpangan sudut alpha, rasio fluks F_p/F_*); (2) nyatakan ketergantungan skala terhadap massa m_p, jarak a, dan jarak bintang d; (3) tentukan zona kepekaan unik tiap teknik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bintang mirip Matahari pada d = 10 pc dengan planet bermassa 1 M_Jup di a = 5 AU memiliki periode 11,2 tahun. Transit berpeluang hanya R_*/a ≈ 0,09%, sementara astrometri memberi sinyal 0,48 mas dan pencitraan langsung di inframerah dapat menargetkan sistem sejenis bila berumur <50 Myr. Latihan: klasifikasikan metode paling efisien untuk menemukan planet 1 M_Earth di a = 3 AU sekitar katai M pada jarak 4 kpc.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi peta orientasi lintas metode; tidak menurunkan ulang geometri transit (milik Buku 18) maupun ekstraksi pergeseran Doppler RV (milik Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari sintesis metode utama pada Buku 17 dan menjadi kerangka komparatif untuk Bab 2–15. Sumber: Perryman, M. (2018), The Exoplanet Handbook (edisi ke-2), Cambridge University Press; NASA Exoplanet Archive (2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap metode berjumlah deteksi lebih kecil pasti kurang bernilai secara ilmiah, padahal setiap metode menutupi rezim populasi yang buta bagi metode lain.</p>

  </details>

  <details>
  <summary><h3>B. Garis Salju dan Populasi Planet Dingin di Luar 1 AU</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan arti astrofisika garis salju dalam pembentukan planet raksasa dan mengapa metode pelengkap krusial di zona ini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perkiraan lokasi garis salju (snow line) untuk bintang deret utama bermassa berbeda dan mengaitkannya dengan kepekaan puncak mikrolensing serta astrometri.</p>
  <h4>Poin bahasan</h4>
  <p>Kondensasi air es pada suhu cakram protoplanet sekitar 150–170 K; peningkatan kerapatan permukaan padatan untuk akresi inti; kaitan dengan lokasi planet raksasa Jupiter (5,2 AU) dan Saturnus (9,5 AU); ketiadaan cakupan memadai dari Kepler/TESS di zona ini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis salju a_ice (AU); luminositas bolometrik bintang L_* (L_Sun); suhu ekuilibrium cakram T_eq(r) (K); rasio massa planet terhadap bintang q = m_p / M_*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan skala sederhana garis salju: a_ice ≈ 2,7 (M_*/M_Sun)^2 AU (atau a_ice ≈ 2,7 (L_*/L_Sun)^(1/2) AU untuk model cakram teriradiasi optik tipis). Gunakan rasio Einstein terhadap a_ice untuk memeriksa apakah suatu survei melintasi zona akresi inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagi katai M bermassa M_* = 0,3 M_Sun (L_* ≈ 0,012 L_Sun), a_ice ≈ 0,30 AU; radius Einstein tipikal pada jarak lensa 4 kpc dan sumber 8 kpc adalah r_E ≈ 2,2 AU, sehingga puncak kepekaan mikrolensing tepat memayungi planet dingin di luar garis salju. Latihan: hitung a_ice untuk bintang tipe A ber-luminositas 20 L_Sun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan evolusi termal cakram protoplanet atau migrasi tipe I/II secara hidrodinamik (materi buku pembentukan planet).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar motivasi fisis untuk Bab 2–5 (mikrolensing) dan Bab 9–10 (astrometri Gaia). Sumber: Gaudi, B. S. (2012), Exoplanetary Microlensing, ARA&amp;A 50, 411–453, https://arxiv.org/abs/1002.0332.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan garis salju sebagai batas statis yang sama untuk semua bintang tanpa memperhitungkan luminositas dan pemanasan viskos cakram.</p>

  </details>

  <details>
  <summary><h3>C. Peta Massa terhadap Sumbu Semimayor dan Bias Seleksi</h3></summary>

  <p><strong>Catatan:</strong> Analisis visual dan matematis atas daerah terisi dan daerah kosong pada diagram log(m_p)–log(a).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca kurva batas deteksi tiap metode pada bidang massa–sumbu semimayor dan menjelaskan sumber bias seleksi pengamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Bias transit dan RV ke periode pendek (a < 1 AU); puncak mikrolensing di sekitar radius Einstein (1–10 AU); sensitivitas astrometri meningkat seiring a; dominasi pencitraan langsung pada m_p > 1 M_Jup dan a > 10 AU; peran durasi misi dalam memotong periode panjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kelengkapan deteksi C(m_p, a); ambang rasio sinyal terhadap derau (SNR_min); periode orbit P (tahun); jarak pengamat ke sistem d (pc).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembacaan diagram sensitivitas: (1) plot log_10(m_p / M_Jup) terhadap log_10(a / AU); (2) turunkan gradien batas minimum m_p,min(a) untuk RV (~a^(1/2)), astrometri (~a^(-1) hingga batas durasi misi T_obs), dan transit (~R_p^2 bukan langsung m_p); (3) tandai area buta di kuadran massa rendah–jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan misi berdurasi T_obs = 5 tahun, sinyal astrometri bertambah kuat untuk a hingga ~2,9 AU (periode ≈ 5 tahun pada M_* = 1 M_Sun), lalu melandai karena kurva orbit tidak tertutup penuh. Latihan: bandingkan gradien m_p,min(a) antara RV presisi 1 m/s dan astrometri presisi 20 μas pada d = 10 pc.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan metodologi dekonvolusi populasi atau koreksi bias Malmquist secara rinci pada level statistik Bayesian hierarkis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi evaluasi komparatif di Bab 16 dan strategi gabungan di Bab 17. Sumber: Winn, J. N., &amp; Fabrycky, D. C. (2015), The Occurrence and Architecture of Exoplanetary Systems, ARA&amp;A 53, 409–447.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa kelangkaan analog Bumi pada jarak 1 AU dalam katalog saat ini berarti planet tersebut jarang di alam, padahal faktor penyebab utamanya adalah bias seleksi.</p>

  </details>

  <details>
  <summary><h3>D. Sistem Satuan Astronomi, SI, dan Analisis Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Standarisasi konversi satuan antara SI dan satuan astrofisika untuk seluruh kalkulasi buku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan konversi bebas galat antara satuan SI (m, kg, s, rad) dan satuan astrofisika (AU, pc, M_Sun, M_Jup, M_Earth, mas, μas) dalam rumus mikrolensing, timing, dan astrometri.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta astronomi IAU 2012/2015; definisi eksak 1 AU = 1,495978707 × 10^11 m; hubungan 1 pc = 206.265 AU; konversi radian ke milidetik busur (mas) dan mikrodetik busur (μas); pemeriksaan dimensi pada persamaan sudut Einstein dan amplitudo astrometri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radian (rad); detik busur (arcsec = 4,8481 × 10^(-6) rad); 1 mas = 10^(-3) arcsec; 1 μas = 10^(-6) arcsec; konstanta gravitasi G = 6,67430 × 10^(-11) m^3 kg^(-1) s^(-2); c = 2,99792458 × 10^8 m s^(-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan dimensi standar: untuk setiap persamaan sudut (theta_E, alpha), pastikan ruas kanan tak berdimensi (rad) sebelum dikalikan 206.265 × 10^3 untuk mas atau 206.265 × 10^6 untuk μas. Rasio massa standar: M_Sun/M_Jup ≈ 1047,6 dan M_Jup/M_Earth ≈ 317,8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konversi sudut 1 × 10^(-8) rad ke milidetik busur menghasilkan 10^(-8) × 206.265 × 10^3 = 2,06 mas (setara 2.063 μas). Latihan: verifikasi dimensi ekspresi sqrt(4 G M / (c^2 D)) untuk membuktikan satuannya murni radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi skala waktu relativistik TCB/TDB tingkat ephemeris tata surya secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi konversi yang dipakai berulang di Bab 2, 4, 7, 9, 10, dan 11. Sumber: IAU 2015 Resolution B3 (nominal solar and planetary constants); Prša, A. et al. (2016), AJ 152, 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan diameter dan radius saat memakai batas difraksi 1,22 lambda/D atau lupa mengalikan faktor 206.265 saat mengubah AU/pc menjadi detik busur.</p>

  </details>

  <details>
  <summary><h3>E. Hierarki Bukti dan Kriteria Konfirmasi Lintas Teknik</h3></summary>

  <p><strong>Catatan:</strong> Aturan epistemologis untuk membedakan kandidat sinyal, validasi statistik, dan konfirmasi fisis eksoplanet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan perbedaan antara deteksi kandidat, penyingkiran positif palsu (*false positive*), dan konfirmasi penuh pada metode mikrolensing, timing, astrometri, dan pencitraan langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Positif palsu spesifik per metode (variabilitas intrinsik/bintang latar pada mikrolensing; pergeseran dispersi medium antar-bintang pada pulsar; artefak sudut pindai pada Gaia; bintang latar bergerak sejajar/speckle pada DI); kebutuhan gerak diri bersama (*common proper motion*) pada pencitraan langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas positif palsu (FPP); faktor Bayes ln(B); gerak diri bersama (Delta mu_alpha*, Delta mu_delta); kurva kontras 5-sigma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur validasi umum: (1) tetapkan hipotesis nol H_0 (tanpa planet: lensa tunggal, ephemeris linear, bintang tunggal, atau speckle stasioner); (2) hitung peningkatan kecocokan Delta chi^2 atau Delta BIC; (3) uji mekanisme alternatif non-planet secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pencitraan langsung, objek redup 1 arcsec dari bintang dengan gerak diri 100 mas/yr akan tampak bergeser relatif terhadap bintang sejauh 100 mas dalam 1 tahun jika ia bintang latar jauh; pengamatan ulang 12 bulan kemudian langsung membedakan pendamping terikat. Latihan: identifikasi penyebab non-planet yang harus disingkirkan untuk sinyal TTV periodik 2 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pipeline validasi statistik khusus transit seperti VESPA atau TRICERATOPS (cakupan Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan falsifikasi di Bab 6, pemodelan Bayesian di Bab 17, dan filter Gaia DR4 di Bab 10. Sumber: Sahlmann, J. et al. (2026), Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery, https://www.themoonlight.io/en/review/gaia-data-release-4-astrometric-orbit-determination-for-exoplanet-discovery.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai Delta chi^2 besar otomatis membuktikan keberadaan planet tanpa memeriksa sistematika instrumen atau variasi intrinsik bintang.</p>

  </details>

  <details>
  <summary><h3>F. Batas Cakupan Buku 20 dan Sambungan Antar-Buku</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan pembagian tugas tegas antara Buku 20 dengan Buku 17, 18, 19, dan Buku 53 serta rumpun Lubang Hitam dan Bintang Neutron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menavigasi keterkaitan topik tanpa duplikasi pembahasan dengan buku tetangga di cabang Astrofisika, Kosmologi, dan Relativitas.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian cakupan Buku 20 (mikrolensing planet, TTV/TDV, ringkasan timing pulsar, astrometri Gaia, direct imaging, kombinasi metode); topik yang diserahkan ke Buku 53 (pembuktian relativitas umum defleksi cahaya); topik yang diserahkan ke rumpun Lubang Hitam dan Bintang Neutron (fisika magnetosfer pulsar dan timing relativistik biner).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas disiplin fungsional; kontrak prasyarat antar-buku; rujukan silang (cross-reference).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan cakupan: sebelum membahas suatu penurunan matematis, tanyakan apakah ia mendeskripsikan (a) mekanisme deteksi/karakterisasi planet (masuk Buku 20), atau (b) fisika dasar relativitas/bintang kompak (dirujuk ke buku pemilik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat membahas mikrolensing di Bab 2, sudut defleksi Einstein alpha_def = 4GM/(c^2 b) dipakai sebagai input terapan tanpa menurunkan tensor Ricci dan metrik Schwarzschild. Latihan: tentukan buku tujuan yang tepat bila pembaca ingin mempelajari profil pulsa radio dan efek Shapiro pada biner pulsar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat konten naskah tambahan di luar peta koordinasi lintas buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontrak struktur yang mengikat seluruh Bab 2–18 dalam berkas ini. Sumber: Dokumen struktur kurikulum cabang 01. Astrofisika, Kosmologi, dan Relativitas, Pustaka-Media/Stepping-Stone (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan derivasi panjang tensor energi-momentum atau struktur dalam bintang neutron ke dalam buku metode deteksi eksoplanet.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Dasar Fisika Mikrolensing Gravitasi untuk Eksoplanet</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme lensa titik Paczyński, definisi radius Einstein, skala waktu kejadian, dan alasan mikrolensing sangat langka namun sensitif pada jarak jauh.</p>

  <details>
  <summary><h3>A. Geometri Pembelokan Cahaya Titik dan Persamaan Lensa</h3></summary>

  <p><strong>Catatan:</strong> Formulasi lensa gravitasi tipis titik sebagai landasan optika geometri mikrolensing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan lensa titik dari sudut defleksi Einstein dan menghitung posisi kedua citra yang terbentuk untuk suatu sudut sumber tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan lensa tipis; jarak pengamat-lensa D_L, pengamat-sumber D_S, lensa-sumber D_LS; persamaan beta = theta - theta_E^2/theta; sifat dua citra pada sisi berlawanan (citra mayor di luar dan citra minor di dalam cincin Einstein).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut sumber tanpa lensa beta; sudut posisi citra theta; sudut defleksi 4 G M_L / (c^2 b); parameter dampak tak berdimensi u = beta / theta_E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan lensa titik ternormalisasi: u = y - 1/y dengan y = theta/theta_E. Akar kuadratnya memberikan posisi kedua citra: y_± = (u ± sqrt(u^2 + 4)) / 2. Kedua citra memiliki separasi tak teruraikan (~1 mas) oleh teleskop optik standar sehingga hanya total fluksnya yang terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat sumber berada pada u = 0,5, posisi citra mayor adalah y_+ = (0,5 + sqrt(4,25))/2 = 1,281 dan citra minor y_- = -0,781. Latihan: tunjukkan bahwa ketika u -> 0, kedua citra menyatu membentuk cincin Einstein berjejari y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sudut defleksi Einstein dari metrik Schwarzschild (diserahkan ke Buku 53, Relativitas Umum dan Gravitasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konversi satuan Bab 1.D dan menjadi dasar penurunan magnifikasi di Bab 2.C. Sumber: Gould, A. (2000/2014), Exoplanet microlensing, Cambridge University Press, https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/5D4712F83723C7F1E33763C3332753F9/9781139940306c2_p31-50_CBO.pdf/exoplanet-microlensing.pdf.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan mikrolensing dapat memperbesar ukuran sudut citra bintang seperti teleskop kaca tanpa menyadari citra tetap tak terpecahkan secara optik.</p>

  </details>

  <details>
  <summary><h3>B. Radius Einstein Sudut, Fisik, dan Proyeksi</h3></summary>

  <p><strong>Catatan:</strong> Tiga definisi radius Einstein yang mengatur skala magnifikasi, jarak planet sensitif, dan paralaks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung radius sudut Einstein theta_E, radius fisik di bidang lensa r_E, dan radius proyeksi di bidang pengamat r_tilde_E untuk konfigurasi bintang tipikal di tonjolan Galaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan theta_E pada massa lensa M_L dan paralaks relatif pi_rel; mengapa jarak tonjolan Galaksi (D_S ≈ 8 kpc, D_L ≈ 4 kpc) optimal; perbandingan skala r_E dengan garis salju bintang katai M.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paralaks relatif pi_rel = AU (1/D_L - 1/D_S); radius sudut theta_E (mas); radius fisik Einstein r_E = D_L theta_E (AU); radius proyeksi r_tilde_E = AU / pi_E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>theta_E = sqrt(kappa M_L pi_rel), dengan konstanta kappa = 4 G / (c^2 AU) ≈ 8,144 mas / M_Sun. Untuk M_L = 0,3 M_Sun, D_L = 4 kpc, D_S = 8 kpc, maka pi_rel = 0,125 mas dan theta_E ≈ 0,55 mas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada D_L = 4 kpc dan theta_E = 0,55 mas, radius fisik Einstein adalah r_E = 4000 × 0,00055 = 2,2 AU. Planet pada separasi proyeksi 0,6 r_E hingga 1,6 r_E (1,3–3,5 AU) berada tepat di zona sensitivitas tertinggi. Latihan: hitung theta_E dan r_E jika lensa adalah planet bebas bermassa 1 M_Jup pada D_L = 4 kpc.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran sudut Einstein lewat interferometri VLTI/GRAVITY secara teknis instrumentasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter skala utama untuk Bab 3 (rasio s = r_perp / r_E) dan Bab 4 (paralaks mikrolensa). Sumber: Gaudi, B. S. (2012), Exoplanetary Microlensing, ARA&amp;A 50, 411–453, https://arxiv.org/abs/1002.0332.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak mutlak D_L dalam meter langsung pada rumus kappa tanpa menyesuaikan satuan AU dan mas.</p>

  </details>

  <details>
  <summary><h3>C. Kurva Cahaya Paczyński dan Magnifikasi Sumber Titik</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan profil kecerlangan simetris klasik sebagai dasar pendeteksian anomali planet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung magnifikasi total A(u) dan profil waktu A(t) untuk peristiwa lensa tunggal titik (PSPL) serta menentukan parameter dampak minimum u_0 dan waktu puncak t_0.</p>
  <h4>Poin bahasan</h4>
  <p>Kekekalan kecerlangan permukaan dalam lensa gravitasi; faktor magnifikasi tiap citra dari determinan Jacobian; simetri waktu kurva PSPL; pengenceran cahaya latar (*blending*) f_S dan f_B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Magnifikasi total A(u); parameter dampak minimum u_0; waktu puncak t_0; fraksi fluks sumber terhadap total f_S; waktu melintas Einstein t_E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>A(u) = (u^2 + 2) / (u sqrt(u^2 + 4)), dengan u(t) = sqrt(u_0^2 + ((t - t_0)/t_E)^2). Untuk u kecil (u << 1), A(u) ≈ 1/u. Fluks teramati F(t) = F_S A(t) + F_B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat sumber mencapai u_0 = 0,1, magnifikasi puncak adalah A = (0,01 + 2)/(0,1 × sqrt(4,01)) ≈ 10,04 kali (peningkatan sekitar 2,50 mag). Pada u = 1, A = 3/sqrt(5) ≈ 1,34 kali (+0,32 mag). Latihan: hitung nilai u_0 yang diperlukan untuk menghasilkan lonjakan puncak A_max = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sumber titik dan lensa tunggal statis; deviasi akibat ukuran bintang hingga dan gerak orbital dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan kurva dasar yang kemudian dibandingkan dengan anomali lensa biner pada Bab 3. Sumber: Paczyński, B. (1986), Gravitational microlensing by the galactic halo, ApJ 304, 1–5; Gould, A. (2014), Cambridge Univ. Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan parameter blending F_B saat mencocokkan kurva cahaya di ladang padat tonjolan Galaksi sehingga u_0 dan t_E terukur keliru.</p>

  </details>

  <details>
  <summary><h3>D. Skala Waktu Kejadian t_E dan Degenerasi Parameter Fisik</h3></summary>

  <p><strong>Catatan:</strong> Membedah bagaimana t_E menyatukan massa, jarak, dan kecepatan relatif lensa dalam satu besaran terukur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu melintas Einstein t_E dan menjelaskan mengapa satu kurva PSPL tidak cukup untuk memisahkan M_L, D_L, dan gerak diri relatif mu_rel.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi t_E = theta_E / mu_rel; rentang tipikal t_E (~20 hari untuk katai M, ~1–2 hari untuk planet bebas bermassa Jupiter, <1 jam untuk planet bebas bermassa Bumi); distribusi kecepatan di Bima Sakti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerak diri relatif geosentris mu_rel (mas/yr); kecepatan tangensial relatif v_perp (km/s); kedalaman optik mikrolensing tau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>t_E = theta_E / mu_rel = r_E / v_perp. Karena theta_E ∝ sqrt(M_L pi_rel), satu besaran t_E mengandung tiga besaran tak diketahui (M_L, pi_rel, mu_rel). Mengukur M_L secara unik memerlukan dua konstrain tambahan (biasanya theta_E dan pi_E).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lensa bermassa 0,3 M_Sun dengan theta_E = 0,55 mas dan mu_rel = 5 mas/yr menghasilkan t_E = 0,11 tahun ≈ 40 hari. Jika lensa bermassa 1 M_Jup dengan mu_rel yang sama, theta_E turun sebesar sqrt(1/314) ≈ 0,056 kali sehingga t_E ≈ 2,3 hari. Latihan: hitung t_E jika v_perp = 100 km/s dan r_E = 2,2 AU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik kinematika galaksi secara rinci untuk inferensi prior massa.</p>
  <h4>Keterkaitan</h4>
  <p>Degenerasi yang muncul di sini akan dipecahkan pada Bab 4 menggunakan efek sumber hingga dan paralaks mikrolensa. Sumber: Mao, S., &amp; Paczyński, B. (1991), Gravitational microlensing by double stars and planetary systems, ApJ 374, L37–L40.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkirakan massa lensa secara pasti hanya dari durasi t_E tanpa menyadari ketidakpastian besar dari distribusi D_L dan v_perp.</p>

  </details>

  <details>
  <summary><h3>E. Kedalaman Optik, Peluang Langka, dan Alasan Menatap Tonjolan Galaksi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan probabilitas sangat kecil ~10^(-6) per bintang sumber dan konsekuensi desain survei.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pengertian kedalaman optik mikrolensing tau dan menghitung jumlah bintang yang wajib dipantau untuk menemukan puluhan kejadian planet per tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa Einstein (1936) sempat menganggap fenomena ini tak akan teramati; estimasi tau ≈ 10^(-6) hingga 3×10^(-6) di tonjolan Galaksi; laju kejadian Gamma ∝ tau / <t_E>; kebutuhan survei jutaan bintang secara berulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman optik tau (fraksi langit yang tertutup cakram Einstein lensa); laju kejadian Gamma (kejadian bintang^(-1) tahun^(-1)); jumlah bintang terpantau N_*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan laju kejadian: Gamma ≈ (2/pi) (tau / <t_E>). Untuk tau = 2 × 10^(-6) dan <t_E> = 25 hari, Gamma ≈ 1,86 × 10^(-5) kejadian per bintang per tahun. Memantau N_* = 10^8 bintang menghasilkan ~1.860 peristiwa lensa bintang per tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika hanya 1–5% peristiwa lensa bintang menunjukkan anomali planet terdeteksi akibat geometri kaustik, maka 1.860 kejadian memberi sekitar 20–90 kandidat planet per tahun. Latihan: hitung berapa bintang harus dipantau agar menghasilkan minimal 500 kejadian/tahun bila tau = 1 × 10^(-6) dan <t_E> = 30 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan kepadatan massa Bima Sakti atau distribusi materi gelap di halo (fokus studi struktur galaksi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke desain jaringan teleskop darat dan misi Roman pada Bab 5. Sumber: Gould, A., &amp; Loeb, A. (1992), Discovering planetary systems through gravitational microlenses, ApJ 396, 104–114; Einstein, A. (1936), Science 84, 506.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan suatu kejadian mikrolensing pada satu bintang tertentu akan berulang secara periodik seperti transit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Geometri Lensa Ganda dan Kaustik Planet</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah perubahan dari lensa titik tunggal menjadi lensa biner bintang–planet beserta kurva kritis, kaustik, dan anomali berdurasi pendek.</p>

  <details>
  <summary><h3>A. Persamaan Lensa Biner dalam Koordinat Kompleks</h3></summary>

  <p><strong>Catatan:</strong> Formulasi standar Witt (1990) yang memungkinkan pemodelan kurva cahaya biner secara cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan lensa biner dalam notasi bilangan kompleks dengan parameter rasio massa q dan separasi proyeksi s.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan bidang kompleks untuk menyederhanakan dua koordinat (x, y); lokasi dua lensa bermassa m_1/(m_1+m_2) dan m_2/(m_1+m_2); jumlah citra menjadi 3 (di luar kaustik) atau 5 (di dalam kaustik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan kompleks posisi sumber zeta = xi + i eta; posisi citra z = x + i y; rasio massa q = m_p / M_*; separasi proyeksi ternormalisasi s = r_perp / r_E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>zeta = z - sum_j (epsilon_j / (z_bar - z_j_bar)), dengan epsilon_1 = 1/(1+q), epsilon_2 = q/(1+q), dan |z_1 - z_2| = s. Persamaan ini ekuivalen dengan polinomial derajat 5 dalam z sehingga paling banyak menghasilkan 5 citra.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk planet bermassa Neptunus (q = 10^(-4)) di sekitar katai M pada s = 1,2, kontribusi langsung lensa planet hanya epsilon_2 ≈ 10^(-4) kecuali saat citra bintang induk melewati dekat z_2. Latihan: verifikasi bahwa bila q = 0 dan z_1 = 0, persamaan kembali ke bentuk lensa titik zeta = z - 1/z_bar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi analitik sistem tiga benda (bintang + dua planet atau biner bintang + planet) secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan persamaan lensa titik dari Bab 2.A menuju analisis kurva kritis di Bab 3.B. Sumber: Gaudi, B. S. (2012), ARA&amp;A 50, 411–453; Gould, A. (2014), Exoplanet microlensing, Cambridge University Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan separasi proyeksi s dengan sumbu semimayor 3D a/r_E tanpa mempertimbangkan sudut proyeksi orbit.</p>

  </details>

  <details>
  <summary><h3>B. Kurva Kritis, Kaustik, dan Magnifikasi Tak Hingga</h3></summary>

  <p><strong>Catatan:</strong> Membedah asal-usul lonjakan tajam pada kurva cahaya saat sumber melintasi batas kaustik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kaitan determinan Jacobian dengan lokasi kurva kritis di bidang lensa serta pemetaannya menjadi kurva kaustik di bidang sumber.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi det(J) = 0; lonjakan magnifikasi secara teoretis tak hingga untuk sumber titik; bentuk lipatan (*fold*) dan titik lancip (*cusp*); pembatasan tinggi puncak oleh ukuran sudut bintang sumber hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Jacobian J = 1 - |d zeta / d z_bar|^2; kurva kritis (bidang lensa); kaustik (bidang sumber); magnifikasi lintasan fold ~ d^(-1/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan kaustik: (1) selesaikan |d zeta / d z_bar| = 1 untuk mendapatkan kurva kritis z(phi) dalam parameter sudut phi ∈ [0, 2pi); (2) substitusikan z(phi) ke persamaan lensa untuk memperoleh koordinat kaustik zeta(phi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat sumber titik mendekati lipatan kaustik pada jarak tegak lurus d_perp, pasangan citra tambahan muncul dan magnifikasi melonjak mengikuti A_fold ∝ d_perp^(-1/2). Puncak berbentuk huruf 'U' khas terjadi di antara masuk (*entry*) dan keluar (*exit*) kaustik. Latihan: sketsakan bentuk kualitatif kurva cahaya lintasan sumber yang melewati dua sisi fold.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ekspansi deret Taylor lokal dekat titik cusp orde tinggi (umbilic) yang jarang dipakai dalam analisis dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk klasifikasi topologi tiga rezim kaustik pada Bab 3.C. Sumber: Gaudi, B. S. (2012), ARA&amp;A 50, 411–453; Gould, A. (2014), Cambridge University Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan lonjakan kaustik bersifat tak hingga di data nyata, padahal radius sudut bintang sumber selalu meredam dan membulatkan puncak.</p>

  </details>

  <details>
  <summary><h3>C. Topologi Tiga Rezim: Close, Resonant, dan Wide</h3></summary>

  <p><strong>Catatan:</strong> Klasifikasi geometri kaustik planet berdasarkan nilai separasi proyeksi s.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ukuran, jumlah, dan posisi kaustik pada rezim dekat (s < 1), resonan (s ≈ 1), dan lebar (s > 1).</p>
  <h4>Poin bahasan</h4>
  <p>Zona resonan s ≈ 1 ± 1,5 q^(1/3) berupa satu kaustik tertutup berbentuk enam sisi; rezim lebar memiliki satu kaustik sentral berbentuk berlian dan satu kaustik planet berlian; rezim dekat memiliki satu kaustik sentral dan dua kaustik planet segitiga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaustik sentral (dekat bintang induk); kaustik planet (posisi s - 1/s); batas rezim resonan s_c dan s_w.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lokasi pusat kaustik planet untuk q << 1: u_p ≈ s - 1/s. Skala ukuran kaustik planet sebanding dengan sqrt(q) (relatif terhadap theta_E), sedangkan skala kaustik sentral sebanding dengan q (relatif terhadap theta_E).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk planet Jupiter (q = 10^(-3)) pada s = 1,5, kaustik planet terletak di u_p = 1,5 - 0,667 = 0,833 dan berukuran ~q^(1/2) ≈ 0,032 theta_E. Jika t_E = 30 hari, durasi anomali sekitar 0,9 hari (~22 jam). Latihan: hitung posisi kaustik planet u_p untuk rezim dekat s = 0,8 dan periksa sisi letaknya terhadap bintang induk.</p>
  <h4>Batas Cakupan</h4>
  <p>Hampiran q^(1/2) dan s - 1/s tidak akurat untuk rasio massa bintang biner besar (q > 0,1).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan strategi penangkapan anomali berkecepatan tinggi pada Bab 5.B dan degenerasi s ↔ s^(-1) di Bab 4.C. Sumber: Gould, A. (2014), Exoplanet microlensing, Cambridge University Press, https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/5D4712F83723C7F1E33763C3332753F9/9781139940306c2_p31-50_CBO.pdf/exoplanet-microlensing.pdf.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kaustik planet pada rezim dekat berada di sisi yang sama dengan planet, padahal ia mengganggu citra minor pada sisi berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Perturbasi Citra Mayor vs Minor dan Kurva Cahaya Planet</h3></summary>

  <p><strong>Catatan:</strong> Membedakan anomali positif (lonjakan) dan anomali negatif (penurunan sementara) akibat planet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi tanda anomali (positif atau negatif) pada kurva cahaya berdasarkan posisi s dan lintasan sumber terhadap kaustik planet.</p>
  <h4>Poin bahasan</h4>
  <p>Perturbasi citra mayor (s > 1) cenderung menghasilkan anomali magnifikasi positif; perturbasi citra minor (s < 1) di antara kedua kaustik planet segitiga dapat menghasilkan penurunan fluks (*dip*); kepekaan terhadap planet bermassa Bumi saat sumber melewati dekat kaustik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Residual magnifikasi Delta A = (A_biner - A_PSPL) / A_PSPL; anomali tipe-dip; durasi anomali t_p ≈ t_E sqrt(q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan durasi khas anomali planet: t_p ≈ sqrt(q) t_E. Prosedur identifikasi: (1) cocokkan baseline PSPL di luar anomali; (2) ukur amplitudo dan tanda Delta A; (3) periksa apakah durasi sesuai skala planet (jam hingga ~2 hari) bukan bintang pendamping (minggu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada t_E = 30 hari, planet bermassa Bumi (q = 10^(-5)) sekitar bintang 0,3 M_Sun menghasilkan t_p ≈ 30 × 0,00316 = 0,095 hari ≈ 2,3 jam. Karena sangat singkat, pengamatan ber-kadens ≤15 menit mutlak diperlukan. Latihan: perkirakan durasi anomali planet Neptunus (q = 5×10^(-5)) jika t_E = 40 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma *inverse ray shooting* (IRS) secara detail tingkat pemrograman GPU.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke kebutuhan kadens 12 menit Roman GBTDS di Bab 5.D. Sumber: Gaudi, B. S. (2012), Exoplanetary Microlensing, ARA&amp;A 50, 411–453.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan penurunan fluks (*dip*) jangka pendek sebagai transit planet padahal sebenarnya gangguan citra minor oleh planet pada s < 1.</p>

  </details>

  <details>
  <summary><h3>E. Efek Kaustik Sentral pada Kejadian Magnifikasi Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Mengapa peristiwa u_0 << 1 menjadi saluran emas pendeteksian planet bermassa rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana sumber yang melintas sangat dekat bintang induk (u_0 < 0,01) hampir selalu memeriksa keberadaan planet di dekat cincin Einstein.</p>
  <h4>Poin bahasan</h4>
  <p>Peluang deteksi mendekati 100% pada A_max > 100 untuk planet raksasa dekat zona resonan; tidak perlu menebak sudut lintasan planet phi seperti pada kaustik planet; sensitivitas terhadap sistem multi-planet sekaligus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kejadian magnifikasi tinggi (*high-magnification event*, A_max > 50–100); sudut lintasan sumber alpha_traj; lebar kaustik sentral w_c ≈ 4 q / (s - 1/s)^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran kaustik sentral sangat peka pada jarak dari cincin Einstein: w_c ≈ 4q / (s - s^(-1))^2 untuk |s - 1| >> q^(1/3). Oleh sebab itu peristiwa dengan u_0 ≈ 0,003–0,01 sangat sensitif terhadap rasio massa q hingga 10^(-5) di dekat s ≈ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peristiwa OGLE-2006-BLG-109L mencapai magnifikasi tinggi yang mendeteksi analog Jupiter sekaligus Saturnus dalam satu kurva cahaya berkat gangguan ganda pada kaustik sentral. Latihan: bandingkan lebar kaustik sentral untuk s = 1,2 dan s = 2,0 pada q = 10^(-3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan efek paralaks dan gerak orbital bersamaan yang sering muncul pada peristiwa magnifikasi tinggi berdurasi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar strategi *alert* &amp; *follow-up* teleskop jaringan di Bab 5.B. Sumber: Gaudi, B. S. et al. (2008), Discovery of a Jupiter/Saturn Analog with Gravitational Microlensing, Science 319, 927–930.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kejadian magnifikasi tinggi selalu menunjukkan sinyal planet dengan lokasi sudut tunggal tanpa menguji degenerasi s ↔ s^(-1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Efek Orde Tinggi, Degenerasi, dan Penentuan Massa Lensa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memecahkan degenerasi massa–jarak menggunakan ukuran sumber hingga, paralaks mikrolensa, serta pencitraan adaptif pasca-kejadian.</p>

  <details>
  <summary><h3>A. Efek Sumber Hingga dan Pengukuran Radius Einstein Sudut</h3></summary>

  <p><strong>Catatan:</strong> Konversi dari durasi lintasan kaustik menjadi nilai fisis theta_E.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung theta_E dari parameter ukuran sumber ternormalisasi rho = theta_*/theta_E dan radius sudut bintang sumber theta_* yang diperoleh lewat diagram warna–magnitudo.</p>
  <h4>Poin bahasan</h4>
  <p>Pengenceran puncak kaustik akibat integrasi fluks pada piringan bintang sumber; penentuan theta_* dari warna (V-I)_0 dan magnitudo I_0 yang dikoreksi ekstingsi debu; peran *limb darkening* linear/kuadratik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius sudut sumber theta_* (μas); radius sumber ternormalisasi rho = theta_* / theta_E; waktu lintasan jari-jari sumber t_* = rho t_E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>theta_E = theta_* / rho, dan gerak diri relatif mu_rel = theta_E / t_E = theta_* / t_*. Bila rho terukur akurat dari lintasan kaustik dan theta_* diketahui dari fotometri multiband, theta_E langsung diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah bintang raksasa di tonjolan Galaksi memiliki theta_* = 6,0 μas. Jika pemodelan kaustik menghasilkan rho = 0,012, maka theta_E = 6,0 / 0,012 = 500 μas = 0,50 mas. Latihan: hitung mu_rel (mas/yr) apabila t_E = 25 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi empiris relasi warna–kecerlangan permukaan secara rinci untuk seluruh kelas spektral.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi satu dari dua komponen utama (bersama pi_E) untuk memperoleh M_L di Bab 4.B. Sumber: Yoo, J. et al. (2004), OGLE-2003-BLG-262: Finite-Source Effects from a Point-Mass Lens, ApJ 603, 139–151.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan koreksi kemerahan debu antar-bintang (*extinction* A_I dan E(V-I)) sebelum menghitung theta_* sehingga theta_E meleset signifikan.</p>

  </details>

  <details>
  <summary><h3>B. Paralaks Mikrolensa (Orbital, Satelit, dan Terestrial)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan gerak pengamat untuk mematahkan simetri PSPL dan mengukur jarak lensa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa M_L dan jarak D_L ketika baik theta_E maupun vektor paralaks mikrolensa pi_E berhasil diukur secara bersamaan.</p>
  <h4>Poin bahasan</h4>
  <p>Asimetri kurva cahaya akibat percepatan orbit Bumi mengelilingi Matahari pada kejadian berdurasi panjang (t_E > 40 hari); pengukuran simultan dari Bumi dan teleskop ruang angkasa (Spitzer/Roman); penentuan arah pi_E.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor paralaks mikrolensa pi_E (magnitudo pi_E = pi_rel / theta_E = AU / r_tilde_E); komponen (pi_E,N, pi_E,E); paralaks sumber pi_S = AU/D_S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>M_L = theta_E / (kappa pi_E) dan pi_rel = theta_E pi_E, sehingga D_L = AU / (pi_rel + pi_S). Dengan kappa ≈ 8,144 mas/M_Sun, kombinasi theta_E dan pi_E memecahkan degenerasi lensa tunggal sepenuhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan theta_E = 0,50 mas dan pi_E = 0,20, diperoleh M_L = 0,50 / (8,144 × 0,20) ≈ 0,31 M_Sun dan pi_rel = 0,10 mas. Jika D_S = 8 kpc (pi_S = 0,125 mas), maka D_L = 1 / 0,225 ≈ 4,44 kpc. Latihan: hitung massa planet jika rasio massa hasil fit kaustik adalah q = 1,5 × 10^(-3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan detail geometri paralaks satelit untuk orbit L2 dibandingkan orbit heliosentris.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke Bab 5.D terkait pengukuran paralaks massa di era Roman. Sumber: Gould, A. (2014), Exoplanet microlensing, Cambridge University Press; Terry, S. K. et al. (2025), Predictions of the Nancy Grace Roman Space Telescope Galactic Exoplanet Survey IV, https://arxiv.org/abs/2510.13974.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tanda atau komponen (pi_E,N, pi_E,E) tanpa memverifikasi degenerasi *ecliptic* antara solusi u_0 > 0 dan u_0 < 0.</p>

  </details>

  <details>
  <summary><h3>C. Degenerasi Dekat–Lebar (s ↔ s^(-1)) dan Degenerasi Lainnya</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan ambiguitas matematis yang sering memunculkan dua solusi separasi orbit berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan menjelaskan penyebab fisik degenerasi close–wide pada kaustik sentral serta degenerasi *offset* (inner–outer) pada anomali planet.</p>
  <h4>Poin bahasan</h4>
  <p>Simetri potensial geser (*shear*) pada kaustik sentral untuk s dan s^(-1); degenerasi *inner–outer* saat sumber melintas di luar atau di dalam celah kaustik; cara membedakan dua solusi lewat titik data tambahan di sayap anomali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Degenerasi diskret s_+ ≈ s_-^(-1); parameter geser gamma = q / s^2; metrik pemilihan Delta chi^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji degenerasi: (1) lakukan pencarian grid awal meliputi log_10(s) ∈ [-0,6, 0,6] dan log_10(q) ∈ [-5, -1]; (2) jalankan optimisasi terpisah untuk kedua akar lokal s < 1 dan s > 1; (3) laporkan kedua solusi lengkap jika Delta chi^2 < 9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila satu model menghasilkan s = 0,72 (a_perp ≈ 1,6 AU) dan model kedua menghasilkan s = 1,39 (a_perp ≈ 3,1 AU) dengan Delta chi^2 = 2, keduanya harus dilaporkan sebagai dua kemungkinan orbit fisik yang setara. Latihan: hitung pasangan s_wide yang berdegenerasi dengan s_close = 0,65.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori topologi degenerasi kurva cahaya polinomial secara aljabar kompleks murni.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan ketidakpastian pengukuran sumbu semimayor dalam katalog perbandingan Bab 16. Sumber: Griest, K., &amp; Safizadeh, N. (1998), The Use of High-Magnification Microlensing Events in Discovering Extrasolar Planets, ApJ 500, 37–50.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan satu solusi pemodelan terbaik dari algoritma optimisasi lokal tanpa memeriksa cermin s^(-1).</p>

  </details>

  <details>
  <summary><h3>D. Gerak Orbital Planet Selama Kejadian Mikrolensing</h3></summary>

  <p><strong>Catatan:</strong> Kapan asumsi lensa statis runtuh dan bagaimana informasi inklinasi/eksentrisitas kecil terekam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan efek gerak relatif planet terhadap bintang induk (ds/dt dan d alpha/dt) dan syarat terdeteksinya pada kurva cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan ukuran dan orientasi kaustik selama peristiwa berlangsung; kaitan rasio energi kinetik terhadap energi potensial proyeksi (beta_orb) sebagai uji keterikatan gravitasi; degenerasi dengan paralaks mikrolensa pi_E.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan separasi ds/dt (yr^(-1)); laju rotasi sudut d alpha/dt (rad/yr); rasio energi proyeksi beta_orb = (KE_perp / |PE_perp|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat terikat orbital: beta_orb < 1, dihitung dari ((ds/dt)^2 + (s d alpha/dt)^2) (s^3 r_E^3) / (2 G M_L). Bila gerak orbital terukur bersamaan dengan paralaks, kedua komponen dapat dipisahkan lewat pemodelan waktu panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah planet pada a = 2,5 AU mengelilingi bintang 0,5 M_Sun (P ≈ 5,6 tahun) mengalami perubahan sudut sekitar 64°/tahun (~0,18°/hari); pada peristiwa dengan dua anomali terpisah 20 hari, rotasi sebesar 3,6° dapat terdeteksi secara fotometris. Latihan: hitung laju rotasi sudut rata-rata planet di 1 AU sekitar bintang 0,3 M_Sun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekonstruksi penuh keenam elemen orbit Keplerian dari satu peristiwa mikrolensing tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pada sinergi batas kesalahan massa di Bab 4.B dan perbandingan dengan astrometri di Bab 9. Sumber: Batista, V. et al. (2011), MOA-2009-BLG-387Lb: A Massive Planet Orbiting an M Dwarf, A&amp;A 529, A102.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan parameter ds/dt bebas tanpa memverifikasi syarat terikat beta_orb < 1 sehingga menghasilkan orbit tak terikat yang tidak fisis.</p>

  </details>

  <details>
  <summary><h3>E. Pencitraan Optik Adaptif Pasca-Kejadian (Resolusi Lensa–Sumber)</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana memotret bintang lensa bertahun-tahun kemudian mengunci massa tanpa bergantung pada paralaks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang perhitungan waktu tunggu agar bintang lensa dan sumber berpisah cukup jauh untuk diukur terpisah dengan Keck/VLT/JWST/Roman.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan sudut Delta theta = mu_rel × Delta t; penentuan fluks bintang lensa terpisah dari sumber dan *blend*; pencocokan hubungan massa–luminositas bintang lensa; verifikasi independen terhadap prediksi model paralaks (kesepakatan ~1 sigma).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih waktu pengamatan Delta t (tahun); separasi sudut yang dibutuhkan Delta theta_min (~50–70 mas untuk Keck/JWST); kontras lensa–sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Delta t_min = Delta theta_min / mu_rel. Jika mu_rel terukur 6 mas/yr dan resolusi AO 60 mas dibutuhkan, lensa dan sumber baru dapat dipisahkan setelah Delta t ≈ 10 tahun. Mengukur magnitudo lensa dan mu_rel langsung memberikan theta_E = mu_rel t_E dan M_L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: studi simulasi Roman Galactic Exoplanet Survey menunjukkan kombinasi pengukuran fluks lensa dan astrometri memberi estimasi massa dan jarak yang konsisten dalam ~1 sigma dengan metode paralaks+sumber hingga. Latihan: hitung separasi sudut antara lensa dan sumber setelah 6 tahun bila mu_rel = 7,5 mas/yr.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci algoritma dekonvolusi PSF untuk optik adaptif darat di bidang sangat padat bintang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke teknik optik adaptif di Bab 12 dan metode gabungan di Bab 17.D. Sumber: Terry, S. K. et al. (2025), arXiv:2510.13974, https://arxiv.org/abs/2510.13974.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua cahaya berlebih (*excess flux*) pada lokasi kejadian dengan bintang lensa tanpa memeriksa kemungkinan adanya bintang pendamping terikat atau bintang latar acak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Survei Mikrolensing Darat dan Ruang Angkasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas operasional survei darat (OGLE, MOA, KMTNet), populasi planet bebas, serta desain misi ruang angkasa Roman GBTDS.</p>

  <details>
  <summary><h3>A. Jaringan Survei Darat: OGLE, MOA, dan KMTNet</h3></summary>

  <p><strong>Catatan:</strong> Perkembangan observatorium fotometri lapangan lebar dari alert ke monitoring kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan cakupan geografis, aperture teleskop, kadens pencitraan, dan strategi deteksi antara OGLE, MOA, dan jaringan tiga benua KMTNet.</p>
  <h4>Poin bahasan</h4>
  <p>OGLE (Chile, 1,3 m); MOA (Selandia Baru, 1,8 m); KMTNet (Chile, Afrika Selatan, Australia, 3×1,6 m dengan bidang pandang 4 deg^2); pengurangan kesenjangan waktu siang–malam untuk menangkap anomali berdurasi beberapa jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadens pengamatan Delta t_cad (menit); bidang pandang (FOV, deg^2); fotometri pengurangan citra (*difference imaging analysis*, DIA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur deteksi berbasis DIA: (1) bangun citra referensi tajam dari puluhan paparan terbaik; (2) konvolusikan PSF citra referensi agar cocok dengan citra sains baru; (3) kurangi kedua citra untuk mengisolasi perubahan fluks bintang tunggal di medan padat bintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jaringan KMTNet memantau bidang pusat tonjolan Galaksi dengan kadens 15 menit sepanjang 24 jam selama musim observasi tonjolan Galaksi (~8 bulan/tahun), menaikkan laju deteksi planet bermassa rendah secara drastis dibanding era alert saja. Latihan: hitung berapa titik data KMTNet dalam anomali planet Bumi berdurasi 2,5 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur CCD atau pipeline kalibrasi *dark/flat* tingkat rekayasa instrumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dari persyaratan durasi anomali di Bab 3.D menuju misi ruang angkasa di Bab 5.D. Sumber: Gaudi, B. S. (2012), ARA&amp;A 50, 411–453; Kim, S.-L. et al. (2016), KMTNet, JKAS 49, 37.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fotometri aperture biasa dapat bekerja akurat di medan tonjolan Galaksi yang penuh bintang saling tumpang tindih.</p>

  </details>

  <details>
  <summary><h3>B. Strategi Alert, Follow-Up, dan Pemanfaatan Kejadian Ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana sistem peringatan waktu-nyata menggerakkan teleskop global saat anomali mulai muncul.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang alur keputusan *alert–follow-up* untuk memaksimalkan karakterisasi peristiwa magnifikasi tinggi dan anomali kaustik awal.</p>
  <h4>Poin bahasan</h4>
  <p>Peringatan real-time OGLE EWS dan MOA Alerts; pemodelan cepat untuk memprediksi t_0 dan A_max; pengamatan multiband (I, V, H) untuk menentukan theta_* sebelum kejadian berakhir; pengamatan *inter-telescope* menghindari celah cuaca.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang pemicu alert (penyimpangan >3 sigma berturut-turut); latensi respons teleskop tindak lanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengambilan keputusan: (1) pantau prediksi A_max = 1/u_0; (2) bila prediksi A_max > 50, alokasikan kadens tinggi (≤5 menit) ±1 hari di sekitar t_0; (3) sisipkan minimal beberapa paparan pita V atau H guna memastikan warna bintang sumber terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kegagalan mengambil data pita V saat bintang sumber masih bermagnifikasi tinggi sering memaksa peneliti memakai estimasi warna tidak langsung, yang memperbesar galat theta_E dari ±5% menjadi ±20%. Latihan: hitung jendela waktu kritis puncak FWHM ≈ 2 sqrt(3) u_0 t_E untuk A_max = 100 dan t_E = 30 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak broker alert otomatis berbasis protokol VOEvent secara teknis jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan sensitivitas kaustik sentral pada Bab 3.E. Sumber: Gould, A. et al. (2010), Frequency of Solar-like Systems and of Ice and Gas Giants Beyond the Snow Line from High-magnification Microlensing Events, ApJ 720, 1073.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pengamatan intensif baru setelah puncak lewat sehingga cabang masuk kaustik terlewat seluruhnya.</p>

  </details>

  <details>
  <summary><h3>C. Statistik Rasio Massa q dan Populasi Planet Bebas (Free-Floating)</h3></summary>

  <p><strong>Catatan:</strong> Temuan demografis utama mikrolensing mengenai kelimpahan planet dingin dan planet tak terikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fitur patahan (*break*) dalam distribusi rasio massa q dan membedakan peristiwa planet bebas (*free-floating*) dari planet berjarak sangat lebar.</p>
  <h4>Poin bahasan</h4>
  <p>Puncak frekuensi planet bermassa Neptunus dingin di luar garis salju (q ≈ 10^(-4)); patahan fungsi massa Suzuki et al. (2016); peristiwa ultrasingkat (t_E < 2 hari hingga ~0,1 hari) sebagai kandidat planet bebas; ambiguitas terhadap planet terikat pada orbit >10–100 AU.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi massa planet d^2 N / (d log q d log s); peristiwa ultrasingkat (*short-duration event*); planet bebas (*free-floating planet*, FFP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk peristiwa tanpa tanda bintang induk di sekitar lensa, batas bawah jarak proyeksi s_min ditentukan oleh ketiadaan deviasi bintang induk pada kurva cahaya maupun ketidakmunculan cahaya bintang pada pencitraan pasca-kejadian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peristiwa OGLE-2016-BLG-1928 memiliki t_E ≈ 41,5 menit (~0,029 hari) dan efek sumber hingga yang konsisten dengan objek bermassa ~0,3–2 M_Earth tanpa bintang induk dekat. Latihan: perkirakan batas atas theta_E jika lensa FFP bermassa 1 M_Earth pada D_L = 4 kpc dan D_S = 8 kpc.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi N-benda pelemparan (*ejection*) planet saat fase ketidakstabilan sistem muda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input statistik penting bagi perbandingan demografis di Bab 16.C. Sumber: Suzuki, D. et al. (2016), The Exoplanet Mass-ratio Function from the MOA-II Survey, ApJ 833, 145; Mróz, P. et al. (2020), ApJ 903, L11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim setiap peristiwa t_E < 1 hari pasti tidak punya bintang induk tanpa menguji apakah planet tersebut sebenarnya mengorbit sangat jauh (>15 AU).</p>

  </details>

  <details>
  <summary><h3>D. Nancy Grace Roman Space Telescope dan Survei GBTDS</h3></summary>

  <p><strong>Catatan:</strong> Lompatan besar mikrolensing ruang angkasa dengan resolusi inframerah stabil dan kadens tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan parameter teknis utama *Galactic Bulge Time Domain Survey* (GBTDS) Roman serta mengapa ia mampu memetakan populasi planet dari massa Mars hingga Jupiter di luar garis salju.</p>
  <h4>Poin bahasan</h4>
  <p>Bidang survei 1,7 deg^2 (6 mosaik ubin di sekitar tonjolan Galaksi); pencitraan filter lebar F146 tiap ~12 menit selama ~70,5 hari per musim kadens tinggi; enam musim sepanjang misi 5 tahun (awal dan akhir misi kadens tinggi, tengah kadens rendah tiap 5 hari); *Photometric* &amp; *Spectroscopic Snapshots*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter F146 (0,93–2,00 μm); musim kadens tinggi vs rendah; *baseline* temporal 5 tahun untuk astrometri dan pengukuran gerak diri lensa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi titik pengukuran dalam 1 musim kadens tinggi: N_epoch ≈ (70,5 hari × 1440 menit) / 12 menit ≈ 8.460 titik per bintang. Resolusi ruang angkasa (~0,11 arcsec pada 1,5 μm) memangkas *blending* dan langsung menangkap gerak diri lensa–sumber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anomali planet bermassa Bumi berdurasi ~2 jam menghasilkan sekitar 10 titik data berpresisi milimagnitudo pada filter F146 Roman, bahkan mampu mendeteksi satelit atau planet bermassa Mars. Latihan: hitung total waktu paparan bersih dalam 6 musim jika tiap musim kadens tinggi berlangsung 70,5 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jadwal rinci misi lain Roman seperti Coronagraph Instrument (dibahas ringkas di Bab 18.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak evolusi teknik mikrolensing dari Bab 2–5 dan terkait dengan pengukuran massa di Bab 4.E. Sumber: STScI Roman User Documentation (2026), Galactic Bulge Time-Domain Survey, https://roman-docs.stsci.edu/roman-community-defined-surveys/galactic-bulge-time-domain-survey; Terry, S. K. et al. (2025), arXiv:2510.13974.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira survei Roman hanya mencari planet terikat; faktanya ia juga dirancang menjadi sensus pertama planet bebas bermassa sub-Bumi.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Fundamental Mikrolensing</h3></summary>

  <p><strong>Catatan:</strong> Evaluasi jujur terhadap batas praktis yang membuat mikrolensing tidak cocok untuk karakterisasi atmosfer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum keterbatasan inheren metode mikrolensing terkait sifat non-berulang, jarak bintang induk, dan kelangkaan tindak lanjut spektral.</p>
  <h4>Poin bahasan</h4>
  <p>Kejadian hanya terjadi sekali seumur hidup bintang; bintang induk dan planet berada ribuan parsec jauhnya sehingga redup untuk spektroskopi atmosfer; bias hanya menghasilkan q dan s proyeksi tanpa jejari planet R_p; ketidakpastian massa jika efek orde tinggi absen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-repeatability; rasio massa q tanpa informasi densitas rho_p; jarak tipikal 3–8 kpc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi keterbatasan: bandingkan informasi keluaran mikrolensing (q, s, kadang M_L &amp; D_L) dengan daftar besaran karakterisasi penuh (M_p, R_p, rho_p, e, i, spektrum atmosfer). Mikrolensing kuat untuk sensus statistik, lemah untuk karakterisasi individual mendalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun puluhan planet dingin telah ditemukan oleh OGLE/MOA/KMTNet pada d > 3 kpc, hampir tidak ada yang dapat diukur spektrum transmisinya atau kecepatan radialnya dengan instrumen saat ini. Latihan: jelaskan mengapa kombinasi mikrolensing dan transit pada bintang yang sama hampir mustahil secara praktis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas usulan eksperimen interferometer jarak jauh masa depan di luar teknologi 2030-an.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan objektif terhadap metode lain di Bab 16. Sumber: Gaudi, B. S. (2012), ARA&amp;A 50, 411–453.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan data mikrolensing dapat memberi kerapatan curah (*bulk density*) planet seperti gabungan transit dan RV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Timing Pulsar sebagai Tonggak Deteksi Eksoplanet</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara ringkas konsep pengukuran waktu tiba pulsa (TOA) pada PSR B1257+12 sebagai penemuan eksoplanet terkonfirmasi pertama tanpa menduplikasi fisika bintang neutron.</p>

  <details>
  <summary><h3>A. Konsep Waktu Tiba Pulsa (TOA) dan Pergeseran Roemer</h3></summary>

  <p><strong>Catatan:</strong> Prinsip jam kosmis dan modulasi geometris lintasan cahaya akibat planet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung amplitudo pergeseran waktu tiba pulsa (efek Roemer klasik) akibat planet yang mengorbit pulsar bermassa 1,4 M_Sun.</p>
  <h4>Poin bahasan</h4>
  <p>Stabilitas rotasi pulsar milidetik (periode beberapa milidetik); keterlambatan atau percepatan waktu tiba pulsa akibat gerak refleks pulsar terhadap pusat massa sistem; analogi langsung antara amplitudo waktu Delta t_R dan amplitudo kecepatan radial RV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tiba pulsa (TOA); residu timing Delta t = TOA_obs - TOA_model; keterlambatan Roemer tau_R (s atau ms); jarak refleks a_* = (m_p / M_*) a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk orbit lingkaran berinklinasi i: tau_R(t) = (a_* sin i / c) sin(2 pi t / P) = (m_p sin i / M_*^(2/3)) (G / (4 pi^2))^(1/3) (P^(2/3) / c). Untuk M_* = 1,4 M_Sun, tau_R ∝ m_p sin i × P^(2/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: planet bermassa 1 M_Earth (m_p = 3×10^(-6) M_Sun) pada orbit 0,36 AU sekitar pulsar 1,4 M_Sun (sin i ≈ 0,8) menggeser pulsar sejauh a_* ≈ 1,15 × 10^5 m, sehingga amplitudo modulasi waktu adalah tau_R = (a_* sin i) / c ≈ 0,385 × 0,8 ≈ 0,31 ms. Presisi timing ~10 μs langsung menghasilkan deteksi >30 sigma. Latihan: hitung amplitudo tau_R untuk planet bermassa Bulan (0,012 M_Earth) pada a = 0,2 AU sekitar pulsar 1,4 M_Sun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan efek relativistik Einstein, Shapiro, atau *dispersion measure* secara penuh (diserahkan ke rumpun Lubang Hitam dan Bintang Neutron).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan sejarah ringkas Buku 17 dan menjadi pembanding metode timing terhadap TTV di Bab 7. Sumber: Wolszczan, A., &amp; Frail, D. A. (1992), A planetary system around the millisecond pulsar PSR1257+12, Nature 355, 145–147; Wikipedia/SIMBAD data PSR B1257+12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pulsar timing peka ke periode pendek seperti transit; justru amplitudo tau_R membesar seiring P^(2/3) selama periode masih lebih pendek dari rentang pengamatan.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus PSR B1257+12: Tiga Planet Ekstrasurya Pertama</h3></summary>

  <p><strong>Catatan:</strong> Membedah struktur residu periodik dan parameter sistem planet PSR B1257+12.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi periode, rasio massa, dan interaksi resonansi pada sistem Draugr (b), Poltergeist (c), dan Phobetor (d).</p>
  <h4>Poin bahasan</h4>
  <p>Periode rotasi pulsar 6,2185 ms pada jarak ~710 pc; penemuan planet B (4,3 M_Earth, 66,54 hari) dan C (3,9 M_Earth, 98,21 hari) pada 1992 serta planet A (0,020 M_Earth, 25,26 hari) pada 1994; pemecahan degenerasi inklinasi lewat perturbasi gravitasi antar-planet (resonansi dekat 3:2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resonansi 3:2 (98,21/66,54 ≈ 1,476); inklinasi orbit i (~47°–53°); massa sejati vs massa minimum m_p sin i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi dua planet: kurangi komponen periodik pertama (66,54 hari) dari residu TOA lalu analisis spektrum daya Fourier untuk mencari sinyal kedua (98,21 hari) dan suku kopling resonansi tiga benda guna membatasi inklinasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: amplitudo residu pulsar akibat planet Poltergeist (4,3 M_Earth di 0,36 AU) mencapai ~1,3 ms — ratusan kali di atas derau instrumen Arecibo era 1990-an. Planet terkecil Draugr (~2× massa Bulan) tetap dapat diukur presisi. Latihan: cek rasio periode antara planet C dan B dan bandingkan dengan jarak relatif terhadap resonansi tepat 3:2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori pembentukan planet pasca-supernova atau penggabungan katai putih secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep interaksi resonansi untuk membatasi massa sejati berhubungan erat dengan prinsip TTV di Bab 7–8. Sumber: Wolszczan, A. et al. (2000), ApJ 528, 907–912; Wolszczan, A., &amp; Frail, D. A. (1992), Nature 355, 145.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut 51 Pegasi b sebagai planet ekstrasurya pertama secara mutlak tanpa menambahkan kualifikasi 'di sekitar bintang deret utama mirip Matahari'.</p>

  </details>

  <details>
  <summary><h3>C. Uji Falsifikasi dan Kasus Penarikan Planet Keempat</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana membedakan sinyal planet sejati dari gangguan propagasi medium antar-bintang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana variasi ukuran dispersi (*dispersion measure*, DM) dan gangguan intrinsik pulsar dapat meniru sinyal planet.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab non-planet yang harus disingkirkan (seismologi bintang neutron, presesi sumbu spin, fenomena magnetosfer); penarikan klaim benda keempat PSR B1257+12 yang ternyata merupakan variasi lambat non-periodik DM; ketergantungan dispersi pada frekuensi radio nu^(-2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran dispersi DM (pc cm^(-3)); penundaan dispersi Delta t_DM = 4,1488 × 10^3 × DM × nu_MHz^(-2) s; sifat akromatik sinyal planet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal gravitasi planet bersifat akromatik (tidak bergantung pada frekuensi pengamatan radio nu), sedangkan efek medium antar-bintang mengikuti skala nu^(-2). Pengamatan multi-frekuensi memisahkan keduanya secara tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika perubahan DM sebesar 10^(-4) pc cm^(-3) terjadi pada frekuensi 430 MHz, ia menggeser TOA sebesar ~2,2 μs, sedangkan pada 1400 MHz hanya ~0,21 μs. Ketidakcocokan amplitudo lintas frekuensi membongkar positif palsu. Latihan: hitung perbandingan penundaan dispersi antara frekuensi 327 MHz dan 1400 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan *red noise* pulsar timing array (PTA) untuk gelombang gravitasi nanohertz.</p>
  <h4>Keterkaitan</h4>
  <p>Menggambarkan langsung standar falsifikasi hierarki bukti pada Bab 1.E. Sumber: Wolszczan, A. et al. (2000), ApJ 528, 907–912.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima sinyal residu jangka panjang sebagai planet periode dekade hanya dari satu pita frekuensi radio.</p>

  </details>

  <details>
  <summary><h3>D. Kelangkaan Planet Pulsar dan Bias Pembentukan</h3></summary>

  <p><strong>Catatan:</strong> Mengapa survei lanjutan ratusan pulsar hampir tidak menemukan sistem serupa PSR B1257+12.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan faktor astrofisika mengapa hanya segelintir planet pulsar terkonfirmasi meskipun metode timing sangat sensitif.</p>
  <h4>Poin bahasan</h4>
  <p>Hancurnya atau terlemparnya planet primordial akibat ledakan supernova; lingkungan radiasi partikel berenergi tinggi dan angin pulsar; skenario cakram sisa penggabungan katai putih ganda atau evaporasi bintang pendamping (*black widow*); perbandingan singkat dengan *eclipse timing variations* (ETV) pada biner kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Supernova kick; evaporasi biner *black widow*; tingkat kejadian planet pulsar (<1% dibanding bintang deret utama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila bintang kehilangan lebih dari separuh massa sistem secara tiba-tiba (Delta M > M_total/2) saat supernova simetris, orbit planet menjadi tak terikat (e ≥ 1) dan terlepas ke ruang antar-bintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ledakan yang menurunkan massa bintang induk dari 8 M_Sun menjadi bintang neutron 1,4 M_Sun membuang >82% massa total; hampir seluruh planet primordial langsung lepas kecuali bila terbentuk ulang di cakram sisa. Latihan: hitung fraksi massa hilang maksimum yang masih mengizinkan orbit lingkaran awal tetap terikat pada ledakan simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas dinamika biner kompak tipe *black widow* atau evolusi sistem bintang neutron ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup sejarah timing sebelum memasuki TTV pada bintang deret utama di Bab 7. Sumber: Perryman, M. (2018), The Exoplanet Handbook, Cambridge University Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa kepekaan tinggi suatu metode otomatis menghasilkan jumlah penemuan melimpah.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Pulsar Timing dengan Timing Bintang Deret Utama</h3></summary>

  <p><strong>Catatan:</strong> Menarik garis batas mengapa konsep timing yang sama kemudian bertransformasi menjadi TTV dan *pulsation timing*.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sumber jam alami (rotasi pulsar, denyut bintang delta Scuti/katai putih, atau konjungsi transit planet) dalam hal presisi dan jenis target.</p>
  <h4>Poin bahasan</h4>
  <p>Pulsar milidetik (presisi sub-mikrodetik, sangat jarang berplanet); *stellar pulsation timing* (presisi detik, sensitif pada planet raksasa orbit lebar di bintang tipe A/F); *transit timing* (presisi menit, hanya perlu sistem transit, sangat kaya target dari Kepler/TESS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas jam astronomi; frekuensi pencuplikan sinyal timing; *phase modulation* (PM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketiga varian memakai pola yang sama: tau_mod(t) = (a_* sin i / c) sin(phi(t)) untuk pulsar/pulsasi, atau deviasi non-Keplerian antar-planet Delta t_TTV untuk transit. Perbedaannya terletak pada sifat fisik sinyal jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jam denyut bintang delta Scuti bermassa 2 M_Sun berosilasi dengan periode ~1–2 jam; planet 5 M_Jup di a = 2 AU menghasilkan pergeseran waktu ~4 detik yang terukur dari Kepler. Latihan: bandingkan presisi waktu minimum yang diperlukan antara mendeteksi 1 M_Earth di PSR B1257+12 vs mendeteksi planet 5 M_Jup via modulasi fasa delta Scuti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan teori asteroseismologi bintang delta Scuti secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka transisi langsung ke Bab 7 (Variasi Waktu Transit / TTV). Sumber: Fabrycky, D. C., &amp; Agol, E. (2025), Transit Timing and Duration Variations for the Discovery and Characterization of Exoplanets, https://britastro.org/wp-content/uploads/2022/11/Fabrycky_Agol_TTVs_2025.pdf.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penyebab fisik TTV (interaksi gravitasi antar-planet) dengan efek Roemer pada pulsar (gerak bintang terhadap pusat massa).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Variasi Waktu Transit (TTV) dan Durasi Transit (TDV)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan mekanisme deviasi periodisitas transit akibat interaksi gravitasi non-Keplerian dalam sistem multi-planet serta analisis durasi transit.</p>

  <details>
  <summary><h3>A. Ephemeris Linear dan Residual Observed minus Calculated (O−C)</h3></summary>

  <p><strong>Catatan:</strong> Langkah dasar mengisolasi sinyal TTV dari deret waktu titik tengah transit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu tengah transit terprediksi dari ephemeris linear dan mengekstrak kurva residual O−C beserta ketidakpastiannya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi indeks transit E (epoch), waktu referensi T_0, periode rata-rata P; pencocokan kuadrat terkecil berbobot; sumber derau waktu akibat ingress/egress dan bintik bintang; analogi historis dengan anomali orbit Uranus sebelum penemuan Neptunus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks transit E ∈ Z; waktu tengah transit t_c(E); residual TTV = t_obs(E) - (T_0 + E × P); skala waktu ingress/egress tau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_calc(E) = T_0 + E × P. Untuk tiap transit teramati, bentuk residu (O−C)_E = t_obs(E) - T_calc(E). Ketepatan penentuan t_c terutama dikendalikan oleh penurunan fluks saat ingress dan kenaikan saat egress pada skala waktu tau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah planet memiliki T_0 = 2455000,100 BJD dan P = 10,0000 hari. Jika transit ke-15 terjadi pada 2455150,118 BJD, maka O−C = +0,018 hari (+25,9 menit). Bila galat pengukuran ±2 menit, sinyal tersebut signifikan pada ~13 sigma. Latihan: hitung residu O−C untuk deret 5 transit dengan galat derau putih 3 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan kurva transit fotometrik penuh dengan koefisien limb darkening (materi Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dari konsep jam periodik Bab 6.E dan menjadi input pemodelan inversi di Bab 8. Sumber: Fabrycky, D. C., &amp; Agol, E. (2025), Transit Timing and Duration Variations for the Discovery and Characterization of Exoplanets, https://britastro.org/wp-content/uploads/2022/11/Fabrycky_Agol_TTVs_2025.pdf.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai waktu UTC atau JD tanpa koreksi ke Barycentric Julian Date (BJD_TDB) sehingga menimbulkan sinyal semu ~16 menit sepanjang orbit Bumi.</p>

  </details>

  <details>
  <summary><h3>B. Interaksi Gravitasi Non-Keplerian dan Pertukaran Energi</h3></summary>

  <p><strong>Catatan:</strong> Mengapa percepatan planet pada hukum Newton membuat TTV peka terhadap massa planet pengganggu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pertukaran energi orbit antara dua planet menghasilkan perubahan periode yang terukur besarnya pada planet bermassa lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum gravitasi Newton: percepatan satu planet hanya bergantung pada massa benda lain (bukan massanya sendiri); pertukaran energi orbital Keplerian saat konjungsi; sifat anti-korelasi fase TTV antara planet dalam dan planet luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa mu_i = m_i / M_*; perubahan sumbu semimayor Delta a; anti-korelasi sinyal TTV_1 vs TTV_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pasangan dua planet bermassa sebanding dengan energi total hampir kekal, amplitudo TTV planet luar cenderung lebih besar karena perubahan ukuran orbitnya harus lebih besar guna mengimbangi pertukaran energi planet dalam: Delta E_1 = -Delta E_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dua planet seukuran Saturnus Kepler-9, sinyal TTV kedua planet berosilasi berlawanan fase (anti-korelasi) dengan amplitudo puluhan menit selama siklus ratusan hari, membuktikan keduanya berinteraksi gravitasi. Latihan: jelaskan secara kualitatif mengapa jika m_1 = 0,1 m_2, amplitudo TTV planet 1 jauh melampaui planet 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem hierarkis bintang tiga atau gangguan pasang surut relativistik bintang induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisis penurunan aproksimasi super-periode pada Bab 7.C. Sumber: Holman, M. J. et al. (2010), Kepler-9: A System of Multiple Planets Transiting a Sun-Like Star, Confirmed by Timing Variations, Science 330, 51.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira TTV sebuah planet bergantung langsung pada massanya sendiri seperti kecepatan radial RV yang sebanding dengan m_p pengamat.</p>

  </details>

  <details>
  <summary><h3>C. Resonansi Gerak Rata-Rata (MMR) dan Super-Periode</h3></summary>

  <p><strong>Catatan:</strong> Amplifikasi besar sinyal TTV ketika rasio periode mendekati bilangan bulat kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung super-periode P_sup dan jarak relatif dari resonansi Delta untuk pasangan planet dekat resonansi orde pertama j:j-1.</p>
  <h4>Poin bahasan</h4>
  <p>Resonansi gerak rata-rata (2:1, 3:2, 4:3, 5:4); penumpukan impuls gravitasi koheren pada sudut kritis yang bergerak lambat; hubungan terbalik antara amplitudo TTV dan jarak dari resonansi Delta; dominasi satu resonansi terdekat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak ternormalisasi dari resonansi Delta = (P_2 / P_1) × ((j - 1) / j) - 1; super-periode P_sup; sudut resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pasangan dekat resonansi orde pertama j:j-1: P_sup = 1 / |j / P_2 - (j - 1) / P_1|. Dalam hampiran amplitudo kecil, TTV ≈ mu_pengganggu × (P / Delta) × fungsi(eksentrisitas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan planet dengan P_1 = 10,00 hari dan P_2 = 20,60 hari berada dekat resonansi 2:1 (j = 2). Nilai Delta = (20,60/10,00)(1/2) - 1 = +0,03 (+3%), dan super-periode P_sup = 1 / |2/20,60 - 1/10,00| = 343,3 hari. Latihan: hitung P_sup untuk pasangan P_1 = 6,10 hari dan P_2 = 9,00 hari dekat resonansi 3:2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hampiran super-periode tidak berlaku jika sistem terkunci dalam librasi resonansi dalam (Delta ≈ 0) atau memiliki eksentrisitas tinggi (e > 0,15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter input untuk model analitik degenerasi massa–eksentrisitas di Bab 8.B. Sumber: Lithwick, Y., Xie, J., &amp; Wu, Y. (2012), Extracting Planet Mass and Eccentricity from TTV Data, ApJ 761, 122; Agol, E. et al. (2005), MNRAS 359, 567.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai P_sup dari resonansi 2:1 ketika pasangan sebenarnya berada lebih dekat ke resonansi 3:2 atau 5:3.</p>

  </details>

  <details>
  <summary><h3>D. Sinyal Chopping Frekuensi Tinggi di Sekitar Konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Komponen zigzag berperiode pendek yang membawa informasi rasio massa murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan komponen super-periode (halus, frekuensi rendah) dari sinyal *chopping* (zigzag, skala waktu sinodik antar-konjungsi).</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab fisik *chopping*: tarikan gravitasi terdekat saat kedua planet berkonjungsi; ketergantungan kuat pada rasio massa m_p/M_* tanpa tercampur vektor eksentrisitas bebas; syarat presisi fotometri dan kontinuitas waktu untuk mendeteksinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode sinodik P_syn = 1 / (1/P_1 - 1/P_2); komponen chopping (zigzag); rasio massa m_p/M_*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua planet berkonjungsi berkala, frekuensi sinyal chopping dikendalikan oleh selisih frekuensi orbit: f_chop = |1/P_1 - 1/P_2| (atau kelipatannya). Amplitudo chopping berskala langsung ~mu_pengganggu × P sehingga menjadi pemecah degenerasi alami.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dengan P_1 = 10 hari dan P_2 = 15 hari, P_syn = 30 hari. Planet dengan eksentrisitas rendah namun bermassa lebih besar menghasilkan pola zigzag yang jauh lebih tajam dibanding planet ringan ber-eksentrisitas tinggi meskipun keduanya memberi amplitudo super-periode serupa. Latihan: hitung P_syn untuk pasangan Kepler dengan P_1 = 7,0 hari dan P_2 = 10,8 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ekspansi deret gangguan orde tinggi Jacobi untuk menghitung koefisien Fourier chopping secara eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pemecahan degenerasi massa–eksentrisitas pada Bab 8.C. Sumber: Deck, K. M., &amp; Agol, E. (2015), Measurement of Planet Masses with Transit Timing Variations Due to Synodic Chopping, ApJ 802, 116.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfilter kurva O−C dengan *smoothing* berlebihan sehingga menghapus sinyal chopping yang justru penting untuk mengunci massa.</p>

  </details>

  <details>
  <summary><h3>E. Variasi Durasi Transit (TDV) dan Presesi Bidang Orbit</h3></summary>

  <p><strong>Catatan:</strong> Informasi tiga dimensi dari perubahan lama transit akibat pergeseran inklinasi atau argumen periapsis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme TDV-V (variasi kecepatan akibat eksentrisitas/sumbu semimayor) dari TDV-TIP (presesi parameter dampak b akibat inklinasi saling miring).</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab TDV paling dramatis: reorientasi bidang orbit (TDV-TIP) oleh planet pengganggu berinklinasi; perbandingan amplitudo TDV dengan TTV; aplikasi pada pencarian eksomoon atau biner sirkumbiner (misalnya Kepler-16).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi transit total T_14; parameter dampak b = (a/R_*) cos i; TDV akibat kecepatan (TDV-V) dan akibat inklinasi (TDV-TIP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan durasi akibat perubahan parameter dampak: Delta T_14 / T_14 ≈ -b Delta b / (1 - b^2). Bila planet mengalami presesi nodal, b(t) berubah perlahan dan bahkan dapat menyebabkan planet berhenti bertransit sama sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dengan planet miring beberapa derajat, perubahan b dari 0,3 menjadi 0,35 mengubah faktor sqrt(1 - b^2) dari 0,954 menjadi 0,937 (~1,8% perubahan durasi). Jika T_14 = 4 jam, pergeseran durasi mencapai ~4,3 menit. Latihan: hitung sensitivitas relatif Delta T_14 / T_14 pada b = 0,8 vs b = 0,2 untuk Delta b = 0,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan dinamis eksomoon (seperti kandidat Kepler-1625 b) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis waktu tengah transit (TTV) dengan dimensi ke-3 inklinasi saling miring (mutual inclination). Sumber: Miralda-Escudé, J. (2002), Orbital Perturbations of Transiting Planets, ApJ 564, 1019; Fabrycky &amp; Agol (2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perubahan durasi transit akibat bintik bintang saat mengklaim deteksi TDV kecil.</p>

  </details>

  <details>
  <summary><h3>F. Aliasing Pencuplikan Transit dan Celah Data Observasi</h3></summary>

  <p><strong>Catatan:</strong> Efek stroboskopik akibat orbit planet hanya dicuplik setiap satu kali transit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pencuplikan diskret per periode orbit dapat menyamarkan sinyal TTV frekuensi tinggi menjadi sinyal periodik palsu berperiode panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi Nyquist pada pencuplikan transit f_Nyq = 1 / (2 P); fenomena pelipatan spektrum (*aliasing*) seperti diungkap Kipping (2020); dampak celah data pada misi survei seperti TESS (sektor 27 hari) dibanding Kepler (4 tahun kontinu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi pencuplikan f_s = 1 / P; frekuensi alias f_alias = |f_sinyal - k × f_s| untuk integer k; periode alias.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal berperiode lebih pendek dari 2P (f_sinyal > 1/(2P)) terlipat masuk ke pita frekuensi rendah [0, 1/(2P)]. Misalnya gangguan berperiode mendekati P teramati sebagai variasi lambat berperiode panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal periodik akibat rotasi bintang dengan periode 11 hari yang mengganggu transit planet P = 10 hari muncul sebagai alias berfrekuensi |1/11 - 1/10| = 1/110 hari^(-1), yaitu siklus semu 110 hari. Latihan: hitung periode alias yang muncul bila gangguan sebenarnya berperiode 8,5 hari dan dicuplik tiap transit P = 10 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma Lomb–Scargle berbobot penuh untuk deret waktu tak merata.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke tantangan pemodelan deret data tak lengkap di Bab 8.A. Sumber: Kipping, D. (2020), An Independent Analysis of the Aliasing of TTVs; Fabrycky &amp; Agol (2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengidentifikasi puncak periode panjang di periodogram O−C sebagai planet luar jauh tanpa memeriksa alias terhadap periode rotasi bintang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pemodelan Inversi TTV, Degenerasi, dan Studi Kasus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara mengekstrak massa dan eksentrisitas dari data TTV/TDV, cara memecahkan degenerasi, serta studi kasus kunci Kepler dan TRAPPIST-1.</p>

  <details>
  <summary><h3>A. Integrator N-Benda dan Pemodelan Fotodinamik</h3></summary>

  <p><strong>Catatan:</strong> Pendekatan numerik standar untuk mencocokkan kurva cahaya dan waktu transit secara serentak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alur kerja pemodelan inversi TTV menggunakan integrator N-benda (seperti TTVFast/REBOUND) dan perbedaan dengan pemodelan fotodinamik penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan gerak gravitasi Newtonian N+1 benda; mengapa koordinat Jacobi lebih stabil dibanding heliosentris; keunggulan metode fotodinamik (mencocokkan fotometri mentah langsung) pada sistem rasio SNR rendah per transit seperti TRAPPIST-1; penaksiran ketidakpastian via MCMC/nested sampling.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat Jacobi; langkah waktu integrasi (timestep, biasanya ≤P_1/30); model fotodinamik (*photodynamical model*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemodelan: (1) tetapkan vektor parameter awal (m_i/M_*, P_i, t_c0, e_i cos omega_i, e_i sin omega_i, i_i, Omega_i); (2) integrasikan posisi 3D seluruh benda; (3) cari momen proyeksi jarak langit minimum untuk waktu transit t_c,model; (4) evaluasi log-likelihood terhadap data observasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem kompak berperiode 3–10 hari, integrator symplectic dengan langkah waktu 0,1 hari memodelkan rentang 4 tahun Kepler (1.460 hari) hanya dalam 14.600 langkah, memungkinkan jutaan iterasi MCMC. Latihan: identifikasi keuntungan memakai (sqrt(e) cos omega, sqrt(e) sin omega) sebagai parameter sampling MCMC dibanding (e, omega).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan algoritma symplectic Yoshida/Wisdom–Holman secara numerik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mengolah residual O−C yang dihasilkan di Bab 7.A. Sumber: Deck, K. M. et al. (2014), TTVFast: An Efficient and Accurate Code for Transit Timing Inversion Problems, ApJ 787, 132.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan langkah integrasi terlalu besar (>P_1/10) sehingga energi sistem menyimpang dan waktu transit buatan bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Degenerasi Massa–Eksentrisitas pada Sistem Dekat Resonansi</h3></summary>

  <p><strong>Catatan:</strong> Membedah akar matematis mengapa TTV sinusoidal saja tak memisahkan massa dan eksentrisitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan parameter eksentrisitas kompleks relatif Z dan mengapa solusi massa tinggi ber-eksentrisitas rendah dapat meniru massa rendah ber-eksentrisitas tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus analitik Lithwick, Xie, &amp; Wu (2012) untuk amplitudo TTV |V_1| dan |V_2| dekat resonansi orde pertama; definisi Z = e_2* - e_1*; implikasi terhadap pengukuran kerapatan curah planet (*bulk density*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor eksentrisitas kompleks z_j = e_j exp(i omega_j); kombinasi linier Z = f z_1 + g z_2; magnitudo amplitudo TTV |V|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi orde pertama dekat resonansi: V_1 ≈ P_1 (mu_2 / (pi j Delta)) × (-f - (3/2) Z*/Delta). Jika |Z| tidak diketahui secara independen, peningkatan |Z| dapat dikompensasi dengan penurunan mu_2 sehingga menghasilkan profil sinusoidal hampir identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pasangan planet dekat resonansi 3:2 yang hanya diukur amplitudo super-periodenya dapat cocok dengan massa 5 M_Earth pada e = 0,01 maupun massa 2 M_Earth pada e = 0,05. Ambiguitas faktor 2,5 ini dapat mengubah tafsir planet dari batuan padat menjadi mini-Neptunus berair/gas. Latihan: jelaskan secara kualitatif mengapa batas atas eksentrisitas dari syarat stabilitas Hill membantu membatasi degenerasi ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Lithwick et al. terbatas pada dua planet koplanar dekat resonansi orde pertama dengan e kecil (<0,1).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pemecahan degenerasi via chopping di Bab 8.C. Sumber: Lithwick, Y., Xie, J., &amp; Wu, Y. (2012), ApJ 761, 122.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan massa planet TTV dengan galat sempit memakai asumsi eksentrisitas eksak nol tanpa memeriksa apakah data benar-benar membatasi |Z|.</p>

  </details>

  <details>
  <summary><h3>C. Memecahkan Degenerasi Melalui Chopping dan Stabilitas Dinamik</h3></summary>

  <p><strong>Catatan:</strong> Strategi empiris dan teoretis untuk memisahkan massa sejati dari eksentrisitas bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tiga saluran independen untuk mematahkan degenerasi massa–eksentrisitas: sinyal chopping, kombinasi RV, dan syarat kestabilan orbit jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Ekstraksi komponen chopping (Deck &amp; Agol 2015); pengukuran RV paralel untuk menetapkan skala massa mutlak; batas stabilitas dinamik N-benda; batas prior eksentrisitas berbasis populasi Kepler.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas stabilitas Lagrange/Hill; kombinasi prior Bayesian; rasio kepadatan planet–bintang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemecahan: (1) uji keberadaan sinyal Fourier pada frekuensi sinodik P_syn^(-1); (2) jalankan integrasi stabilitas ~10^6–10^7 orbit untuk membuang pasangan (m, e) yang bertabrakan atau terlempar; (3) gabungkan dengan data RV bila bintang cukup terang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dengan data chopping berpresisi tinggi, ketidakpastian massa dapat dipangkas dari ±50% menjadi di bawah ±10% meskipun eksentrisitas hanya berorde 0,02. Latihan: jelaskan mengapa kombinasi TTV+RV jauh lebih sulit untuk bintang redup Kepler (V ≈ 14–16) dibanding target terang TESS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi evolusi pasang surut peredaman eksentrisitas selama miliaran tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke kerangka sinergi multi-metode Bab 17.A. Sumber: Deck, K. M., &amp; Agol, E. (2015), ApJ 802, 116; Fabrycky &amp; Agol (2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan prior eksentrisitas seragam terlalu lebar [0, 0,9] pada sistem kompak tanpa filter stabilitas sehingga posterior melenceng ke solusi tak fisis.</p>

  </details>

  <details>
  <summary><h3>D. Penemuan Planet Non-Transit: Kepler-19 dan Kepler-46</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana TTV mengungkap 'planet hantu' yang tak pernah melintas di depan bintang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan metode rekonstruksi massa dan periode planet pengganggu non-transit dari sinyal TTV non-sinusoidal.</p>
  <h4>Poin bahasan</h4>
  <p>Kepler-19 b (Ballard et al. 2011): deteksi pertama TTV oleh pengganggu tak teridentifikasi; Kepler-46 / KOI-872 (Nesvorný et al. 2012): karakterisasi penuh planet non-transit pertama melalui dekomposisi Fourier ≥4 komponen sinusoidal; keunggulan terhadap RV pada bintang redup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Planet pengganggu non-transit; dekomposisi multi-frekuensi Fourier; solusi unik vs solusi multi-modal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inferensi non-transit: bila kurva O−C jauh dari sinus tunggal, lakukan uji grid periode P_perturber di seluruh rasio resonansi (2:1, 3:2, 5:3, dll.) dan cocokkan model 3-benda untuk memetakan puncak likelihood di bidang (P_perturber, m_perturber).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kepler-46 b (berukuran ~Saturnus) menunjukkan TTV beramplitudo hingga ~1 jam yang tak berbentuk sinus sederhana; analisis Nesvorný et al. mengunci planet non-transit Kepler-46 c pada periode 57,0 hari (~1,69 × P_b) dengan massa ~0,38 M_Jup. Latihan: sebutkan dua alasan mengapa planet pengganggu bisa gagal bertransit meskipun memiliki massa besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem bintang sirkumbiner yang mengalami variasi waktu gerhana (ETV).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi analogi modern penemuan Neptunus dari gangguan orbit Uranus di tata surya. Sumber: Ballard, S. et al. (2011), ApJ 743, 200; Nesvorný, D. et al. (2012), Science 336, 1133.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap sinyal TTV berasal dari resonansi orde pertama dengan pengganggu tepat di luar orbit planet transit, padahal pengganggu bisa berada di dalam orbit atau di resonansi orde lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Karakterisasi Densitas Sistem Multi-Transit: Kepler-9 dan TRAPPIST-1</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus paling berdampak dari metode TTV terhadap pemahaman planet batuan dan raksasa gas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan bagaimana TTV menentukan massa dan kerapatan curah pada sistem gas raksasa (Kepler-9) dan sistem tujuh planet batuan (TRAPPIST-1).</p>
  <h4>Poin bahasan</h4>
  <p>Kepler-9 (konfirmasi TTV pertama 2010, dua planet seukuran Saturnus); TRAPPIST-1 (rantai resonansi tujuh planet seukuran Bumi, akurasi massa ~2–5% dari gabungan Spitzer/Kepler/TESS); bias kepadatan TTV vs RV (*puffier* sub-Neptunus di sampel TTV?).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai resonansi (*resonant chain*); kerapatan curah rho_p = 3 M_p / (4 pi R_p^3); batas ketepatan massa terhadap jari-jari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidakpastian relatif kerapatan planet: (sigma_rho / rho) = sqrt((sigma_M / M)^2 + (3 sigma_R / R)^2). Untuk planet TRAPPIST-1 dengan galat massa ~3% dan galat jari-jari ~1,5%, galat kerapatan mencapai ~5,4%, cukup untuk membedakan komposisi inti besi-silikat dari lapisan air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan TTV presisi tinggi, kepadatan planet-planet TRAPPIST-1 terukur pada kisaran ~4,0–5,5 g/cm^3 (sedikit lebih rendah dari Bumi 5,51 g/cm^3), memberi konstrain kuat bagi model interior dan atmosfer JWST. Latihan: hitung ketidakpastian relatif kerapatan jika sigma_M/M = 8% dan sigma_R/R = 2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan interior struktur lapisan inti-mantel secara termodinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke sintesis studi kasus TRAPPIST-1 pada Bab 18.B. Sumber: Holman, M. J. et al. (2010), Science 330, 51; Agol, E. et al. (2021), Planetary Science Journal 2, 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan rata-rata kepadatan sampel TTV dan RV tanpa mengoreksi bahwa TTV secara alami lebih peka pada sistem kompak dingin ber-eksentrisitas rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Prinsip Astrometri Orbit dan Sinyal Refleks di Bidang Langit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan gerak refleks dua benda di bidang langit, tanda tangan astrometri, parameter Thiele–Innes, dan keunggulan pengukuran massa sejati.</p>

  <details>
  <summary><h3>A. Model Gerak Bintang Tunggal: Posisi, Gerak Diri, dan Paralaks</h3></summary>

  <p><strong>Catatan:</strong> Pemisahan komponen dasar astrometri sebelum mengekstrak simpangan orbit planet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan gerak sudut satu bintang tunggal pada bidang langit akibat gerak diri dan paralaks tahunan Bumi.</p>
  <h4>Poin bahasan</h4>
  <p>Lima parameter astrometri standar (alpha_0, delta_0, mu_alpha*, mu_delta, varpi); bentuk elips paralaks tahunan; proyeksi sudut pindai 1D (along-scan angle psi); efek percepatan perspektif bagi bintang sangat dekat (varpi > 5 mas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paralaks trigonometri varpi (mas); gerak diri dalam asensio rekta mu_alpha* = mu_alpha cos delta (mas/yr); sudut pindai psi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model bintang tunggal 1D along-scan: w_ss(t) = (Delta alpha* + mu_alpha* t) sin psi + (Delta delta + mu_delta t) cos psi + varpi f_varpi(t). Residu signifikan terhadap model ini membuka jalan bagi sinyal gerak orbit planet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bintang pada jarak d = 10 pc memiliki paralaks varpi = 100 mas — sekitar 200 kali lebih besar dari sinyal planet Jupiter di 5 AU (0,48 mas). Oleh karena itu pemodelan paralaks dan gerak diri harus sangat presisi agar residu orbit tidak tercemar. Latihan: hitung jarak bintang dalam parsec jika varpi = 25,4 mas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi kerangka acuan langit ICRF3 radio VLBI secara historis mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi pemodelan 21 model orbit Gaia DR4 pada Bab 10.C. Sumber: Sahlmann, J. et al. (2026), Gaia DR4 astrometric orbit determination, https://www.themoonlight.io/en/review/gaia-data-release-4-astrometric-orbit-determination-for-exoplanet-discovery.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor cos(delta) pada komponen Delta alpha dan mu_alpha di dekat kutub langit.</p>

  </details>

  <details>
  <summary><h3>B. Tanda Tangan Astrometri (alpha) dan Hukum Skala</h3></summary>

  <p><strong>Catatan:</strong> Menghitung besar goyangan sudut bintang induk di langit akibat planet pendamping.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tanda tangan astrometri alpha (dalam mas dan μas) dan menilai keterdeteksiannya untuk berbagai massa, jarak orbit, dan jarak bintang.</p>
  <h4>Poin bahasan</h4>
  <p>Skala berbanding lurus dengan massa planet dan sumbu semimayor, berbanding terbalik dengan massa bintang dan jarak d; mengapa astrometri sangat peka pada bintang dekat dan planet raksasa orbit lebar (1–5 AU); perbandingan tajam dengan bias periode pendek transit/RV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda tangan astrometri alpha (arcsec atau μas); sumbu semimayor fotosenter a_0 = a (m_p / M_*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>alpha = (m_p / M_*) (a / d), dengan a dalam AU, d dalam pc, dan alpha dalam detik busur (arcsec). Dalam satuan mikrodetik busur: alpha (μas) = 10^6 × (m_p / M_*) × (a_AU / d_pc). Untuk orbit lingkaran, a_0 sama dengan radius sudut refleks bintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: analog Jupiter (m_p = 1 M_Jup ≈ 9,55×10^(-4) M_Sun) di a = 5,2 AU sekitar bintang 1 M_Sun pada jarak d = 10 pc menghasilkan alpha = 9,55×10^(-4) × (5,2/10) × 10^6 ≈ 497 μas (≈0,50 mas). Sementara Bumi di 1 AU pada jarak 10 pc hanya ~0,30 μas — jauh di bawah batas Gaia saat ini. Latihan: hitung alpha untuk planet 2 M_Jup di a = 3 AU sekitar katai M bermassa 0,4 M_Sun pada d = 15 pc.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi planet gelap (fluks planet << fluks bintang); bila pendamping adalah bintang redup atau katai cokelat terang, fotosenter bergeser lebih kecil dari pusat massa.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pemetaan ruang parameter pada Bab 1.C dan Bab 16.B. Sumber: Perryman, M. et al. (2014), Astrometric Exoplanet Detection with Gaia, ApJ 797, 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satuan parsec dan meter bercampur di rumus alpha tanpa memastikan a/d menghasilkan radian/detik busur.</p>

  </details>

  <details>
  <summary><h3>C. Parameter Thiele–Innes dan Elemen Orbit Campbell</h3></summary>

  <p><strong>Catatan:</strong> Transformasi matematis linearisasi pemodelan orbit astrometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan memakai konstanta Thiele–Innes (A, B, F, G) dalam regresi kuadrat terkecil orbit astrometri dan konversinya ke elemen Campbell (a_0, i, omega, Omega).</p>
  <h4>Poin bahasan</h4>
  <p>Linearisasi bagian geometri orbit terhadap (X, Y) dari anomali eksentrik E; pemisahan parameter linear (A, B, F, G) dari parameter non-linear (P, e, T_p); konversi balik ke sudut inklinasi i dan bujur simpul naik Omega.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta Thiele–Innes A, B, F, G (mas); koordinat elips ternormalisasi X(t) = cos E - e dan Y(t) = sqrt(1 - e^2) sin E; elemen Campbell.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>w_K = (B X + G Y) sin psi + (A X + F Y) cos psi. Untuk satu set (P, e, T_p) tertentu, (A, B, F, G) bersama parameter bintang tunggal dapat diselesaikan secara linear analitik, sehingga mempercepat pencarian periode secara dramatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari nilai (A, B, F, G) terukur, kuadrat jumlah u = (A^2+B^2+F^2+G^2)/2 dan determinan v = AG - BF menghasilkan nilai a_0 dan |cos i|, memungkinkan penentuan inklinasi 3D penuh orbit bintang. Latihan: tunjukkan bahwa untuk orbit lingkaran tepat menghadap pengamat (*face-on*, i = 0°), nilai A = G dan B = -F.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ekspansi aljabar penuh solusi akar kuadrat balik dari (A, B, F, G) ke sudut (omega, Omega) untuk seluruh kuadran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung algoritma Gaia DR4 di Bab 10.C. Sumber: Sahlmann, J. et al. (2026), Gaia DR4 astrometric orbit pipeline; Perryman, M. (2018), Cambridge University Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan ambiguitas 180° antara omega dan Omega ketika data hanya berasal dari astrometri tanpa RV pelengkap.</p>

  </details>

  <details>
  <summary><h3>D. Keunggulan Penentuan Inklinasi i dan Massa Sejati</h3></summary>

  <p><strong>Catatan:</strong> Mengapa astrometri mematahkan hambatan terbesar metode kecepatan radial (degenerasi sin i).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana proyeksi dua dimensi di bidang langit langsung memberi inklinasi orbit i dan menghasilkan massa sejati m_p tanpa batas bawah m_p sin i.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk elips proyeksi 2D sebagai pengukur cos i; penentuan orientasi ruang 3D (Omega) untuk memeriksa koplanaritas sistem multi-planet; penghitungan fungsi massa astrometri f_m; kepastian dalam memisahkan planet raksasa dari katai cokelat dan bintang pendamping ber-inklinasi rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi massa astrometri f_m = (a_0 / varpi)^3 / P^2 (dalam M_Sun dengan P tahun); degenerasi inklinasi RV; batas katai cokelat ~13 M_Jup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Melalui hukum Kepler III untuk m_p << M_*: m_p = M_*^(2/3) × (a_0 / varpi) / P^(2/3). Tidak seperti RV yang hanya memberi m_p sin i, astrometri menghasilkan m_p sejati bahkan untuk orbit yang menghadap langsung (*face-on*, i = 0°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu sinyal RV memiliki m_p sin i = 3 M_Jup. Jika astrometri Gaia mengungkap inklinasi orbit sangat kecil i = 10° (sin 10° ≈ 0,174), massa sejatinya melambung menjadi 3 / 0,174 ≈ 17,3 M_Jup — berubah status dari planet menjadi katai cokelat. Latihan: hitung massa sejati bila f_m = 10^(-6) M_Sun dan M_* = 1,0 M_Sun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan bintang ganda bermassa sama secara spektroskopik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama sinergi Astrometri + RV di Bab 17.B. Sumber: Sahlmann, J. et al. (2026), Gaia DR4 astrometric orbit determination; Perryman et al. (2014), ApJ 797, 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan fungsi massa astrometri kecil (<10^(-6) M_Sun) pasti bebas dari kontaminasi biner bintang terang bermassa sebanding yang fotosenternya nyaris diam.</p>

  </details>

  <details>
  <summary><h3>E. Astrometri vs Kecepatan Radial: Komplementaritas Vektor Kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan komponen gerak sejajar garis pandang (RV) dan tegak lurus bidang langit (astrometri).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketergantungan skala jarak, periode, dan orientasi orbit antara metode astrometri dan metode kecepatan radial.</p>
  <h4>Poin bahasan</h4>
  <p>RV mengukur komponen radial (v_r ∝ P^(-1/3)), tak bergantung jarak bintang d (selama SNR spektrum cukup); astrometri mengukur komponen tangensial (alpha ∝ P^(2/3) / d), kuat pada bintang dekat dan periode beberapa tahun; sinergi 3D lengkap saat digabungkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerak radial v_r (m/s); gerak tangensial bidang langit v_perp = d × mu (km/s); ambang silang efisiensi periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio skala sensitivitas terhadap periode orbit P: alpha / K ∝ P / d. Karena amplitudo astrometri naik seiring P^(2/3) sedangkan K turun seiring P^(-1/3), astrometri unggul mutlak pada planet raksasa berperiode 1–10 tahun di sekitar bintang dekat (d < 50–100 pc).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: analog Jupiter di 5 AU pada jarak 10 pc memiliki K ≈ 12,5 m/s dan alpha ≈ 497 μas. Jika dipindahkan ke 1 AU, K naik menjadi ~28 m/s sementara alpha jatuh menjadi ~96 μas. Latihan: pada jarak d = 20 pc, tentukan pada jarak orbit a berapakah sinyal alpha melampaui 200 μas untuk planet bermassa 2 M_Jup sekitar bintang 1 M_Sun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas efek aktivitas bintang (bintik/plage) terhadap ekstraksi RV (materi Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke kombinasi Astrometri + RV di Bab 17.B dan evaluasi di Bab 16. Sumber: Perryman, M. (2018), The Exoplanet Handbook, Cambridge University Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kemampuan RV dan astrometri tanpa mencantumkan jarak bintang d sebagai parameter penentu utama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Astrometri Ruang Angkasa: Hipparcos hingga Gaia DR3 dan DR4</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan instrumentasi astrometri presisi mikrodetik busur, transisi dari Hipparcos ke Gaia DR3/DR4, dan kontrol sistematika.</p>

  <details>
  <summary><h3>A. Warisan Hipparcos–Gaia (HGCA) dan Percepatan Astrometri</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana membandingkan posisi jarak jauh 25 tahun mengungkap pendamping raksasa berperiode dekade.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan metode anomali gerak diri (*proper motion anomaly*, PMa) antara katalog Hipparcos (epoch ~1991,25) dan Gaia (epoch ~2016,0–2017,5).</p>
  <h4>Poin bahasan</h4>
  <p>Rentang waktu ~25 tahun antara Hipparcos dan Gaia; perbedaan antara gerak diri jangka panjang (mu_HG) dan gerak diri sesaat Gaia; kepekaan tinggi terhadap planet raksasa pada 3–30 AU; pengurangan kalibrasi bias sistematis dalam HGCA (Brandt 2018/2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anomali gerak diri Delta mu (mas/yr); percepatan astrometri; *baseline* Hipparcos–Gaia (~24,75 tahun untuk DR3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Delta mu_Gaia = mu_Gaia - mu_HG, di mana mu_HG = (x_Gaia - x_Hipparcos) / (t_Gaia - t_Hipparcos). Bila |Delta mu| / sigma_Delta mu > 3, bintang memiliki percepatan signifikan akibat pendamping gravitasi tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kombinasi Hipparcos–Gaia berhasil mengukur percepatan bintang beta Pictoris dan HR 8799 serta mengonfirmasi massa sejati planet hasil pencitraan langsung seperti beta Pictoris b dan c. Latihan: hitung besar perubahan kecepatan tangensial Delta v (dalam m/s) jika Delta mu = 0,20 mas/yr pada jarak d = 20 pc.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekonstruksi penuh kalibrasi bingkai Hipparcos versi lama ESA 1997.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan historis menuju pemodelan deret waktu penuh Gaia DR4 dan sinergi DI di Bab 17.C. Sumber: Brandt, T. D. (2021), The Hipparcos-Gaia Catalog of Accelerations, ApJS 254, 42; Kervella, P. et al. (2022), A&amp;A 657, A7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai gerak diri mentah Hipparcos dan Gaia tanpa mengoreksi perbedaan *reference frame* dan *zero-point* antar-katalog.</p>

  </details>

  <details>
  <summary><h3>B. Kerangka Acuan Langit ICRF dan Koreksi Bintang Terang DR3 ke DR4</h3></summary>

  <p><strong>Catatan:</strong> Memahami sumber kesalahan sistematis global yang membatasi presisi astrometri bintang terang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana Gaia menambatkan kerangka acuannya pada kuasar jauh (ICRF3) dan perbaikan *spin* bintang terang dari DR3 ke DR4.</p>
  <h4>Poin bahasan</h4>
  <p>Pengamatan kuasar redup (median G = 18,92) vs modus jendela pengamatan bintang terang (G < 13); kalibrasi offset orientasi dan rotasi bingkai (*spin*) antara DR3 dan DR4 terhadap ICRF3; dampak langsung pada kestabilan pencarian planet jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ICRF3 (International Celestial Reference Frame); rotasi bingkai (*frame spin*, μas/yr); koreksi titik nol paralaks (*parallax zero-point*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji konsistensi bingkai bintang terang, selisih posisi dan gerak diri bintang radio VLBI terhadap Gaia dicocokkan menggunakan transformasi rotasi 6 parameter (3 orientasi dan 3 laju putar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan kerangka acuan optik Gaia dengan VLBI radio menunjukkan perlunya koreksi bias titik nol paralaks dan laju putar (*spin*) bingkai puluhan μas/yr pada bintang terang (G < 13) guna mencegah sinyal semu jangka panjang. Latihan: hitung akumulasi pergeseran sudut selama 5 tahun akibat *spin* sisa 24 μas/yr.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi interferometri VLBI pita S/X/K secara teknis radio astronomi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jaminan kualitas data sebelum sinyal diolah pada pipeline orbit di Bab 10.C. Sumber: Lindegren, L. et al. (2021), Gaia Early Data Release 3: Parallax bias versus magnitude, colour, and position, A&amp;A 649, A4; Gaia Collaboration (2023), Gaia DR3 Summary, A&amp;A 674, A1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan paralaks bintang terang Gaia mentah tanpa koreksi titik nol (*zero-point*) saat menentukan massa planet presisi tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Pipeline Orbit Astrometri Gaia DR4 (66 Bulan Data)</h3></summary>

  <p><strong>Catatan:</strong> Arsitektur pemrosesan data mentah pemindaian Gaia menjadi katalog orbit eksoplanet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan tahapan utama pipeline eksoplanet astrometri Gaia DR4: prapemrosesan, perbandingan 21 model, seleksi BIC, dan penambahan parameter *jitter*.</p>
  <h4>Poin bahasan</h4>
  <p>Pengolahan ~66 bulan data pemindaian; pembuangan data SkyMapper dan penerapan *ccd_proc_flags*; evaluasi 21 model bertingkat (bintang tunggal, percepatan kuadratik/kubik, hingga orbit Keplerian); kriteria informasi Bayesian (BIC); estimasi derau tak termodelkan sigma_jit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bayesian Information Criterion (BIC = -2 ln L + k ln n); *astrometric jitter* sigma_jit; koreksi percepatan perspektif (varpi > 5 mas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidakpastian total per observasi: sigma_total = sqrt(sigma_formal^2 + sigma_jit^2). Model terbaik dipilih dengan meminimalkan BIC sehingga kompleksitas tambahan (parameter k) harus dibayar dengan peningkatan likelihood yang signifikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila sebuah bintang memiliki n = 100 lintasan medan pandang, penambahan 4 parameter orbit Keplerian harus menurunkan -2 ln L lebih dari 4 × ln(100) ≈ 18,4 poin hanya untuk menyamai BIC model lebih sederhana. Latihan: hitung penalti BIC untuk penambahan 7 parameter pada n = 150 observasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan data fotometri BP/RP atau spektroskopi RVS Gaia secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari model bintang tunggal Bab 9.A dan filter artefak Bab 10.D. Sumber: Sahlmann, J. et al. (2026), Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery, https://www.themoonlight.io/en/review/gaia-data-release-4-astrometric-orbit-determination-for-exoplanet-discovery.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan parameter formal *error bar* CCD mentah tanpa memperhitungkan sigma_jit sehingga menghasilkan lonjakan deteksi palsu.</p>

  </details>

  <details>
  <summary><h3>D. Filter Artefak Harmonik Sudut Pindai dan Validasi Kandidat</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana membedakan orbit planet nyata dari goyangan sistematik hukum pemindaian satelit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria filter empiris untuk menyingkirkan deteksi palsu akibat korelasi sudut pindai Gaia.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab artefak: ketergantungan posisi fotosenter pada sudut pindai psi saat melintasi CCD; uji signifikansi sumbu semimayor (a_0 / sigma_a0 > 0,5); uji kekokohan periode saat harmonik sudut pindai dimasukkan (Delta nu_1,best < 0,0015 hari^(-1)); klasifikasi kandidat berdasarkan fungsi massa f_m < 10^(-6) M_Sun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonik sudut pindai; signifikansi a_0 / sigma_a0; stabilitas frekuensi Delta nu_1,best.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembersihan: (1) cocokkan model orbit murni untuk memperoleh frekuensi nu_orbit; (2) cocokkan ulang dengan menyertakan suku harmonik psi; (3) buang kandidat jika pergeseran frekuensi |Delta nu| ≥ 0,0015 hari^(-1) atau rasio a_0/sigma_a0 gagal melampaui ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hukum pemindaian Gaia berulang pada siklus ~63 hari dan setengah tahun (~183 hari); kandidat berperiode mendekati 183 hari wajib melewati uji harmonik ketat dan verifikasi RV tindak lanjut. Latihan: hitung batas perubahan periode maksimum (dalam hari) yang diizinkan oleh Delta nu = 0,0015 hari^(-1) pada periode kandidat P = 300 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tabel ambang khusus seluruh kategori biner bintang (seperti *non-single stars* kelas SB1/SB2).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan nyata konsep validasi positif palsu Bab 1.E. Sumber: Sahlmann, J. et al. (2026), Gaia DR4 astrometric orbit determination.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima katalog kandidat f_m < 10^(-6) M_Sun langsung sebagai planet terkonfirmasi tanpa memverifikasi kemungkinan kontaminasi biner berjarak dekat.</p>

  </details>

  <details>
  <summary><h3>E. Potensi Sensus Planet Raksasa Beriklim Sedang Era Gaia</h3></summary>

  <p><strong>Catatan:</strong> Implikasi ilmiah puluhan ribu kandidat planet raksasa pada 1–5 AU.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memproyeksikan wilayah populasi planet baru yang dibuka oleh Gaia DR4 dan batasan fisik yang tetap membutuhkan observasi tindak lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan sensus planet raksasa 1–10 M_Jup di jarak 1–5 AU (di sekitar bintang F, G, K, M dekat hingga ~100–200 pc); pemetaan demografi inklinasi dan eksentrisitas; target ideal untuk pencitraan langsung masa depan (Roman CGI / ELT); batas terhadap planet berbatu bermassa Bumi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kepekaan massa Gaia terhadap d; kelengkapan deteksi pada P ≈ 1–5 tahun; sinergi target pra-seleksi DI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencapai SNR astrometri > 5 dengan presisi per-lintasan tipikal ~30–50 μas dan n ≈ 70–100 lintasan, amplitudo minimum yang dapat dideteksi adalah a_0,min ≈ 5 × (sigma_1 / sqrt(n)) ≈ 15–25 μas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_0,min = 20 μas, planet bermassa 1 M_Jup di a = 2 AU sekitar bintang 1 M_Sun dapat dideteksi hingga jarak d ≈ 95 pc. Sebaliknya, Bumi (3×10^(-6) M_Sun) di 1 AU sekitar bintang bermassa 1 M_Sun pada jarak 1,3 pc hanya menghasilkan ~2,3 μas (sementara di sekitar Proxima Centauri bermassa 0,122 M_Sun pada 1,3 pc sinyalnya ~19 μas, tepat di batas bawah kepekaan a_0,min). Latihan: hitung jarak maksimum deteksi planet 5 M_Jup di 3 AU jika a_0,min = 25 μas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas usulan misi astrometri mikrodetik busur pasca-Gaia (seperti proyek Theia) secara teknis rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke sinergi pra-seleksi target untuk Direct Imaging di Bab 17.C. Sumber: Perryman, M. et al. (2014), ApJ 797, 14; Sahlmann, J. et al. (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan Gaia DR4 menemukan analog Bumi pada jarak 1 AU sekitar bintang mirip Matahari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Prinsip Fisika Direct Imaging dan Tantangan Kontras Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tantangan ekstrem memotret foton langsung dari planet di samping bintang induk yang jutaan hingga miliaran kali lebih terang.</p>

  <details>
  <summary><h3>A. Rasio Kontras Planet terhadap Bintang (10^(−4) hingga 10^(−10))</h3></summary>

  <p><strong>Catatan:</strong> Kuantifikasi besar perbedaan kecerlangan antara cahaya pantulan dan emisi termal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio kontras fluks F_p/F_* baik pada rezim cahaya pantulan optik maupun emisi termal inframerah.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa rasio kontras cahaya pantulan Bumi–Matahari di panjang gelombang tampak mencapai ~10^(-10); perbandingan dengan Jupiter pantulan (~10^(-9)); keuntungan besar mengamati emisi termal inframerah planet raksasa muda (kontras 10^(-4) hingga 10^(-6)); ketergantungan kuat pada umur dan ukuran planet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio fluks C = F_p / F_*; albedo geometris A_g; fungsi fasa Phi(alpha_ph); radius planet R_p; suhu efektif planet T_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk cahaya pantulan: F_p/F_* = A_g (R_p / a)^2 Phi(alpha_ph). Untuk emisi termal (hampiran benda hitam): F_p/F_* = (R_p / R_*)^2 × [B_lambda(T_p) / B_lambda(T_*)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagi Bumi (R_p = 6.371 km, A_g ≈ 0,3) di a = 1 AU (1,496×10^8 km) pada fasa setengah (Phi ≈ 0,3), rasio pantulan adalah 0,3 × (4,26×10^(-5))^2 × 0,3 ≈ 1,6 × 10^(-10). Sebaliknya, planet raksasa muda 1000 K (R_p ≈ 1,3 R_Jup) di sekitar bintang tipe A (9000 K) pada pita K (2,2 μm) memberi kontras ~10^(-4) hingga 10^(-5). Latihan: hitung rasio kontras pantulan Jupiter (R_p = 71.492 km, A_g = 0,5, a = 5,2 AU) pada fasa kuadratur (Phi ≈ 0,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan hamburan awan non-isotropik atau profil spektral serapan molekul secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan langsung mengapa pencitraan saat ini didominasi sistem muda panas di Bab 15. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), Imaging exoplanets with coronagraphic instruments, Comptes Rendus. Physique 24 (S2), 69–113, https://doi.org/10.5802/crphys.133.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kontras bolometrik dengan kontras monokromatik pada panjang gelombang tertentu (seperti 0,5 μm vs 3,8 μm).</p>

  </details>

  <details>
  <summary><h3>B. Batas Difraksi, Separasi Sudut, dan IWA/OWA</h3></summary>

  <p><strong>Catatan:</strong> Keterbatasan resolusi sudut teleskop terhadap ukuran orbit planet pada jarak parsec.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung elemen resolusi sudut lambda/D, separasi planet theta_p = a/d, serta menilai apakah planet terletak antara *inner working angle* (IWA) dan *outer working angle* (OWA).</p>
  <h4>Poin bahasan</h4>
  <p>Pola difraksi Airy (jari-jari cincin gelap pertama 1,22 lambda/D); definisi IWA (sudut terdalam transmisi koronagraf ≥50%, biasanya 2–4 lambda/D); definisi OWA (batas luar area koreksi cermin deformable DM, ≈ N_act/2 × lambda/D); trade-off panjang gelombang inframerah (kontras membaik, resolusi lambda/D melebar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter cermin utama D (m); panjang gelombang lambda (μm); separasi ternormalisasi (lambda/D); IWA dan OWA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>theta_diff = lambda / D (radian). Dalam milidetik busur: (lambda/D)_mas ≈ 206.265 × (lambda_m / D_m) × 10^3. Planet teramati bila IWA < a/d < OWA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teleskop 8 m (VLT/Gemini) pada pita H (1,6 μm) memiliki lambda/D ≈ 41 mas. Dengan koronagraf ber-IWA = 3 lambda/D ≈ 123 mas, planet di bintang berjarak 30 pc harus berada di luar a ≈ 3,7 AU agar lolos dari masker. Teleskop ELT 39 m memangkas lambda/D menjadi hanya ~8,5 mas. Latihan: hitung IWA dalam satuan AU pada jarak d = 50 pc untuk JWST (D = 6,5 m, lambda = 4,0 μm, IWA = 4 lambda/D).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferometri ruang angkasa *nulling* (seperti usulan LIFE) di luar arsitektur bukaan tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan dimensi fisik koronagraf di Bab 13 dan pemilihan bintang target di Bab 15. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), https://doi.org/10.5802/crphys.133.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih panjang gelombang terlalu panjang untuk meningkatkan kontras emisi termal tanpa menyadari IWA ikut membesar dan menutupi planet orbit dekat.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi Energi Spektral (SED) dan Pemilihan Pita Pengamatan</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan jendela transmisi atmosfer Bumi dan puncak pancaran termal planet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pita gelombang optimal (optik, J/H/K, L'/M', atau inframerah tengah 10 μm) berdasarkan suhu efektif planet dan latar termal teleskop.</p>
  <h4>Poin bahasan</h4>
  <p>Jendela inframerah dekat (1,1–2,4 μm: J, H, K) untuk planet muda panas 800–2000 K; pita L' (3,8 μm) dan M' (4,7 μm) untuk planet lebih dingin 300–700 K; kelebihan ruang angkasa (JWST) yang bebas emisi termal atmosfer dan hamburan air.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pergeseran Wien lambda_max ≈ 2898 / T (μm); latar termal langit (*sky thermal background*); penyerapan uap air/metana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan puncak termal planet dari lambda_max ≈ 2898 / T_p (μm). Bandingkan fluks planet terhadap jumlah foton halo bintang dan foton latar langit pada pita tersebut untuk memilih filter dengan SNR tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: planet ber-suhu efektif 500 K memuncak pada lambda_max ≈ 5,8 μm — tepat berada di luar pita K darat sehingga jauh lebih mudah dideteksi dengan filter F444W/MIRI pada JWST atau pita L'/M' pada teleskop darat bermuatan AO termal. Latihan: hitung puncak emisi termal Wien untuk planet Jupiter saat berumur 20 Myr (T ≈ 700 K) dan saat berumur 4,5 Gyr (T ≈ 130 K).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi *radiative transfer* lapisan atmosfer non-LTE secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke karakterisasi spektral tipe L/T/Y pada Bab 15.D. Sumber: Traub, W. A., &amp; Oppenheimer, B. R. (2010), Direct Imaging of Exoplanets, Exoplanets (Univ. Arizona Press).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan emisi planet selalu mengikuti benda hitam mulus tanpa memperhitungkan pita serapan dalam metana (CH4) pada 1,6 μm dan 3,3 μm.</p>

  </details>

  <details>
  <summary><h3>D. Anggaran Rasio Sinyal terhadap Derau (SNR) Foton</h3></summary>

  <p><strong>Catatan:</strong> Batas teoretis fundamental dari statistik Poisson foton bintang dan planet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu integrasi eksposur yang diperlukan untuk mencapai SNR = 5 pada deteksi planet terbatas derau foton (*photon-noise limited*).</p>
  <h4>Poin bahasan</h4>
  <p>Laju foton planet N_p, residu halo bintang N_*, dan latar langit N_sky; rumus SNR batas foton; ketergantungan waktu eksposur t_exp ∝ C^(-2) (ketika didominasi derau foton halo bintang atau kontras rendah); konsekuensi praktis untuk target kontras 10^(-9) hingga 10^(-10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontras mentah instrumen C_raw (di lokasi planet); transmisi throughput eta_p; laju foton bintang sebelum koronagraf N_0 (foton/s); waktu eksposur t_exp (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam rezim terbatas foton halo bintang (N_p << C_raw N_0): SNR ≈ (eta_p C_p sqrt(N_0 t_exp)) / sqrt(C_raw). Oleh karena itu waktu integrasi yang dibutuhkan adalah t_exp ∝ (SNR^2 × C_raw) / (eta_p^2 C_p^2 N_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurunkan kontras mentah halo bintang sebesar 100 kali (misal dari 10^(-4) ke 10^(-6) melalui koronagraf lebih baik) langsung memangkas waktu pengamatan yang dibutuhkan sebesar faktor 100. Sebaliknya, mencari planet 10 kali lebih redup membutuhkan waktu 100 kali lebih lama. Latihan: hitung perbandingan t_exp untuk mencapai SNR = 5 bagi C_p = 10^(-6) jika C_raw diperbaiki dari 10^(-3) menjadi 10^(-5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan komponen *readout noise*, arus gelap (*dark current*), dan korelasi *speckle* kuasi-statis (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi performa koronagraf di Bab 13 dan pengurangan speckle di Bab 14. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), Comptes Rendus. Physique 24 (S2), 69–113, https://doi.org/10.5802/crphys.133.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung SNR hanya berdasarkan foton planet sqrt(N_p) dan melupakan derau tembakan (*shot noise*) dari halo cahaya bintang yang bocor.</p>

  </details>

  <details>
  <summary><h3>E. Darat vs Ruang Angkasa untuk Pencitraan Langsung</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan fundamental stabilitas muka gelombang, diameter cermin, dan latar termal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan kelemahan teleskop darat raksasa (VLT, Keck, ELT) melawan teleskop ruang angkasa (HST, JWST, Roman, HWO) untuk pencitraan langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Darat: diameter cermin besar (8–39 m) menghasilkan lambda/D super sempit, tetapi terkendala turbulensi atmosfer berubah cepat dan emisi termal langit; Ruang angkasa: muka gelombang ultrastabil dan latar gelap inframerah, tetapi terkendala diameter cermin (2,4–6,5 m) dan biaya peluncuran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas muka gelombang (nm RMS per jam); diameter bukaan D; pita gelombang aksesibel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi platform: pilih teleskop darat ber-AO ekstrem untuk planet muda di dekat bintang pada jarak sudut sempit (30–200 mas, pita H/K/L'); pilih teleskop ruang angkasa untuk kontras ekstrem (10^(-9)–10^(-10)) dan inframerah tengah (λ > 4 μm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun diameter JWST (6,5 m) lebih kecil dari Keck (10 m) dan VLT (8,2 m), stabilitas luar biasa serta suhu dingin ruang angkasa membuat JWST jauh mengungguli teleskop darat dalam mendeteksi planet ber-suhu dingin (<400 K) pada separasi >1 arcsec. Latihan: tentukan platform terbaik (darat 39 m ELT vs ruang angkasa 2,4 m Roman) untuk mencitrakan planet analog Bumi di 10 pc pada 0,5 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekayasa termal pelindung matahari (*sunshield*) pesawat antariksa.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jembatan ke teknologi AO ekstrem (Bab 12) dan koronagraf ruang angkasa (Bab 13). Sumber: Oppenheimer, B. R., &amp; Hinkley, S. (2009), High-Contrast Observations in Optical and Infrared Astronomy, ARA&amp;A 47, 253.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan ruang angkasa selalu unggul di semua panjang gelombang dan separasi sudut meskipun diameter cerminnya lebih kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Optik Adaptif Ekstrem dan Peredaman Cahaya Bintang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah sistem koreksi muka gelombang waktu nyata (ExAO) yang memungkinkan teleskop darat mendekati batas difraksi di tengah turbulensi atmosfer.</p>

  <details>
  <summary><h3>A. Turbulensi Atmosfer: Parameter Fried r_0 dan Waktu Koherensi tau_0</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi kecepatan dan skala spasial kerusakan muka gelombang akibat atmosfer Bumi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter Fried r_0 dan waktu koherensi tau_0 pada panjang gelombang inframerah dekat dari nilai standar optik (500 nm).</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan turbulensi Kolmogorov; skala ukuran sel koheren r_0 (skala lambda^(6/5)); waktu koherensi tau_0 = 0,314 r_0 / v_wind (beberapa milidetik); konsekuensi resolusi terbatasi *seeing* (~0,5–1,0 arcsec) tanpa koreksi AO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Fried r_0 (cm); waktu koherensi tau_0 (ms); *seeing* FWHM ≈ 0,98 lambda / r_0; kecepatan angin efektif v_wind (m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum skala panjang gelombang: r_0(lambda) = r_0(500 nm) × (lambda / 500 nm)^(6/5), dan tau_0(lambda) ∝ lambda^(6/5). Jumlah aktuator minimum pada cermin deformable sebanding dengan (D / r_0)^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lokasi observatorium terbaik memiliki r_0 = 15 cm pada 500 nm. Di pita H (1,6 μm), r_0 membesar menjadi 15 × (1600/500)^(1,2) ≈ 60,6 cm. Untuk teleskop 8 m, jumlah elemen koheren (D/r_0)^2 ≈ (8/0,606)^2 ≈ 174 elemen pada pita H dibanding ~2.840 elemen pada 500 nm. Latihan: hitung tau_0 pada 1,6 μm bila kecepatan angin efektif 10 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan profil vertikal turbulensi C_n^2(h) di situs gunung secara meteorologis.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan persyaratan kecepatan dan jumlah aktuator sistem DM/WFS di Bab 12.B. Sumber: Oppenheimer, B. R., &amp; Hinkley, S. (2009), ARA&amp;A 47, 253.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai r_0 pita V langsung pada perhitungan kebutuhan aktuator inframerah pita H atau K.</p>

  </details>

  <details>
  <summary><h3>B. Sensor Muka Gelombang (WFS) dan Cermin Deformable (DM)</h3></summary>

  <p><strong>Catatan:</strong> Komponen loop tertutup ExAO yang mengoreksi muka gelombang ribuan kali per detik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara kerja loop tertutup Shack–Hartmann/Pyramid WFS, komputer real-time (RTC), dan cermin deformable beraktuator ribuan.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor Shack–Hartmann vs sensor Pyramid (kepekaan lebih tinggi untuk bintang lebih redup); DM piezoelektrik/MEMS (mis. 40×40 hingga 64×64 aktuator); frekuensi koreksi loop 1–3 kHz; penentuan batas luar *control radius* = (N_act/2) × (lambda/D).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah aktuator linier N_act; frekuensi loop f_loop (kHz); latensi sistem; radius kontrol (control radius).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas radius koreksi sudut cermin DM: theta_control = (N_act / 2) × (lambda / D). Di dalam radius ini terbentuk zona gelap (*dark hole*) berhamburan rendah; di luarnya halo turbulensi atmosfer kembali mendominasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: instrumen VLT/SPHERE memakai DM ber-41×41 aktuator sehingga menciptakan *control radius* sekitar 20 lambda/D (≈0,82 arcsec di pita H). Planet pada jarak lebih jauh tidak mendapat keuntungan peredaman halo AO penuh. Latihan: hitung *control radius* dalam arcsec untuk sistem ber-64×64 aktuator di teleskop 8 m pada 2,2 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma aljabar matriks rekonstruksi kontroler LQG secara pemrograman GPU.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pencapaian rasio Strehl di Bab 12.C. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), https://doi.org/10.5802/crphys.133.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cermin DM dengan jumlah aktuator sedikit tetap mampu menekan *speckle* jauh di atas 10 lambda/D.</p>

  </details>

  <details>
  <summary><h3>C. Rasio Strehl dan Hampiran Maréchal</h3></summary>

  <p><strong>Catatan:</strong> Metrik standar pengukur seberapa mendekati sempurna koreksi optik adaptif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio Strehl S dari galat fase muka gelombang RMS (sigma_phi atau WFE dalam nanometer) menggunakan hampiran Maréchal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi rasio Strehl (perbandingan puncak intensitas PSF nyata terhadap PSF batas difraksi sempurna); syarat ExAO (Strehl > 85–90% di pita H); anggaran kesalahan kuadratur (fitting, lag, measurement, aliasing).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio Strehl S ∈ (0, 1]; galat muka gelombang RMS sigma_WFE (nm); galat fase sigma_phi = 2 pi sigma_WFE / lambda (rad).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hampiran Maréchal (berlaku untuk sigma_phi << 1 rad): S ≈ exp(-sigma_phi^2) = exp(-(2 pi sigma_WFE / lambda)^2). Total varian galat adalah jumlah kuadrat dari seluruh kontributor independen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem ExAO dengan galat sisa sigma_WFE = 80 nm pada pita H (1.600 nm) memiliki sigma_phi = 2 pi (80/1600) = 0,314 rad, sehingga rasio Strehl S ≈ exp(-0,0987) ≈ 0,906 (90,6%). Namun di cahaya tampak (550 nm), sigma_WFE yang sama menjatuhkan Strehl ke ~0,43. Latihan: hitung batas maksimum sigma_WFE (nm) yang diperlukan agar Strehl mencapai 95% pada 2,2 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hampiran Maréchal kehilangan akurasi pada sigma_phi > 1,5 rad (kondisi Strehl rendah).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke efisiensi penekanan cahaya koronagraf di Bab 13. Sumber: Oppenheimer, B. R., &amp; Hinkley, S. (2009), ARA&amp;A 47, 253.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran Maréchal pada pita V ber-Strehl < 20% dan menganggap angka eksponensialnya akurat.</p>

  </details>

  <details>
  <summary><h3>D. Aberasi Non-Common-Path (NCPA) dan Speckle Kuasi-Statis</h3></summary>

  <p><strong>Catatan:</strong> Mengapa kesalahan kecil di luar jalur sensor WFS membatasi kontras ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sumber NCPA antara jalur sensor muka gelombang dan kamera sains serta mengapa ia menciptakan *speckle* berumur panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan lintasan optik pasca-*beamsplitter* menuju WFS vs detektor sains/koronagraf; efek lenturan gravitasi, perubahan suhu, dan cacat polesan cermin; umur *speckle* kuasi-statis (menit hingga jam) yang jauh lebih berbahaya daripada *speckle* atmosfer cepat (milidetik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NCPA (Non-Common-Path Aberration); sensor muka gelombang bidang fokal (FPWFS); *speckle* kuasi-statis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kalibrasi NCPA: ukur intensitas citra bidang fokal koronagraf menggunakan teknik modulasi fase (seperti *phase diversity* atau *pairwise probing*), lalu kirimkan kompensasi *offset* balik ke titik acuan WFS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aberasi NCPA hanya sebesar 20 nm RMS pada pita H menghasilkan kebocoran kontras ~10^(-4) di dalam *dark hole*, sepenuhnya menyembunyikan planet ber-kontras 10^(-5) meskipun rata-rata Strehl sudah di atas 90%. Latihan: jelaskan mengapa *speckle* kuasi-statis tidak meluruh secepat 1/sqrt(t_exp) seperti derau foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrologi interferometri pabrikasi cermin ruang angkasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi teknik pascapemrosesan ADI/KLIP di Bab 14. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), https://doi.org/10.5802/crphys.133.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pembacaan WFS sempurna menjamin citra di detektor sains bebas dari aberasi optik.</p>

  </details>

  <details>
  <summary><h3>E. Kontrol Kontras Non-Linear dan Dark Hole Real-Time</h3></summary>

  <p><strong>Catatan:</strong> Pergeseran paradigma dari 'meratakan muka gelombang' ke 'meminimalkan cahaya sisa langsung di dark hole'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep efek *frequency folding* dan bagaimana kontrol kontras berbasis GPU modern menekan cahaya residu lebih dalam di zona pencarian planet.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan perataan muka gelombang linear tradisional; fenomena *frequency folding* (aberasi frekuensi spasial tinggi yang tak terkoreksi tetap menumpahkan cahaya ke *dark hole*); algoritma *electric field conjugation* (EFC) dan kontrol kontras real-time berbasis GPU (penelitian 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dark hole (zona sudut gelap terkontrol); frequency folding; electric field conjugation (EFC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip optimisasi: alih-alih meminimalkan varian fase <phi^2> di bidang pupil, pengontrol real-time meminimalkan energi medan listrik kompleks |E_DM + E_aberasi|^2 secara langsung pada piksel *dark hole* bidang fokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi kontrol kontras non-linear berbasis GPU menunjukkan peningkatan kontras nyata pada kecepatan angin rendah dengan mengkompensasi lipatan frekuensi yang sebelumnya tidak tercapai oleh sistem perataan DM linear biasa. Latihan: sebutkan perbedaan utama antara tujuan kontrol AO konvensional dan kontrol *dark hole* EFC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Jacobian matriks respons EFC untuk banyak saluran panjang gelombang sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan AO dan menjadi jembatan mulus ke arsitektur koronagraf di Bab 13. Sumber: Universiteit Leiden (2024), Towards real-time contrast control for direct exoplanet imaging, https://scholarlypublications.universiteitleiden.nl/download/1887/4292179/1?col=81522199370002711.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap meratakan muka gelombang selalu setara dengan menghasilkan kontras terdalam pada piksel bidang fokal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Koronagraf dan Arsitektur Instrumen Pencitraan Langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas berbagai desain koronagraf modern beserta instrumen terdepan di darat dan ruang angkasa untuk menekan difraksi cahaya bintang.</p>

  <details>
  <summary><h3>A. Prinsip Koronagraf Lyot Klasik dan Bidang Pupil/Fokal</h3></summary>

  <p><strong>Catatan:</strong> Konsep dasar Bernard Lyot (1939) yang diadaptasi untuk peredaman difraksi eksoplanet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi berurutan dari empat bidang optik koronagraf Lyot (pupil masuk, bidang fokal masker, pupil Lyot stop, dan detektor sains).</p>
  <h4>Poin bahasan</h4>
  <p>Penghambatan inti PSF bintang di bidang fokal; difraksi ulang cahaya bintang ke tepi pupil kedua; fungsi diafragma *Lyot stop* dalam membuang cincin tepi terang tersebut; keterbatasan *throughput* dan IWA lebar (4–6 lambda/D) pada desain klasik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masker bidang fokal (*focal plane mask*, FPM); *Lyot stop*; transmisi planet (*throughput* eta_p); rasio peredaman inti bintang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur optik Fourier: E_B = FT[P_A E_A], lalu dikalikan fungsi transmisi masker (1 - M_B) di bidang fokal, ditransformasi balik ke bidang pupil C, dikalikan *Lyot stop* L_C, dan akhirnya ditransformasi Fourier ke detektor sains D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bintang pada pusat sumbu (on-axis) diblokir oleh masker 3 lambda/D sehingga >95% energinya terdifraksi ke tepi *Lyot stop* dan dibuang. Planet pada jarak 6 lambda/D meleset jauh dari masker sehingga >70% fotonnya lolos utuh ke detektor. Latihan: sebutkan perbedaan nasib cahaya bintang di tepi pupil C dibanding cahaya planet yang datang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fabrikasi kromium atau dielektrik mikro-litografi masker bidang fokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari koreksi muka gelombang AO di Bab 12 dan menjadi dasar APLC di Bab 13.B. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), Imaging exoplanets with coronagraphic instruments, Comptes Rendus. Physique 24 (S2), 69–113, https://doi.org/10.5802/crphys.133.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira koronagraf Lyot cukup berupa satu cakram hitam di depan kamera tanpa perlu *Lyot stop* di bidang pupil terkonjugasi berikutnya.</p>

  </details>

  <details>
  <summary><h3>B. Apodized Pupil Lyot Coronagraph (APLC) dan Shaped Pupil</h3></summary>

  <p><strong>Catatan:</strong> Memodifikasi amplitudo pupil masuk untuk memangkas cincin difraksi dan memperkecil IWA.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan cara kerja *pupil apodizer* pada APLC dari masker biner *shaped pupil* dan menjelaskan aplikasinya pada teleskop ber-obstruksi sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan apodisasi transmisi bertahap di pupil A; kompatibilitas tinggi terhadap teleskop ber-penyangga sekunder (*spider*) dan cermin tersegmentasi (seperti VLT/SPHERE, Gemini/GPI, dan Roman CGI); trade-off antara kedalaman kontras dan kehilangan foton.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi apodisasi pupil P_A(r); zona *dark hole* terdesain; obstruksi sekunder (*central obscuration*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi desain: (1) petakan geometri pupil teleskop (rasio obstruksi dan tebal spider); (2) optimisasikan profil transmisi apodizer agar meminimalkan energi bintang di pita IWA–OWA; (3) verifikasi sisa *throughput* planet >30–50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: VLT/SPHERE menggunakan APLC untuk menangani obstruksi sekunder 14% dan *spider* teleskop 8,2 m, menghasilkan kontras mentah ~10^(-4) pada 0,2 arcsec sebelum pascapemrosesan ADI. Latihan: jelaskan mengapa pupil berbentuk bundar utuh (tanpa spider) jauh lebih mudah ditekan difraksinya dibanding bukaan bersegmen heksagonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan optimisasi konveks untuk menghitung topeng *shaped pupil* biner secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding terhadap koronagraf fasa pada Bab 13.C. Sumber: Soummer, R. (2005), Apodized Pupil Lyot Coronagraphs for Arbitrary Telescope Apertures, ApJ 618, L161; Galicher &amp; Mazoyer (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang APLC pada pupil bersegmen tanpa mempertimbangkan getaran antar-segmen yang mengacaukan bentuk *dark hole*.</p>

  </details>

  <details>
  <summary><h3>C. Koronagraf Fasa Vortex dan Four-Quadrant Phase Mask (FQPM)</h3></summary>

  <p><strong>Catatan:</strong> Memakai interferensi destruktif fasa untuk mencapai IWA ultra-sempit (~1–2 lambda/D).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme pergeseran fasa azimutal pada *vector vortex coronagraph* (VVC) dan keunggulan IWA kecilnya dibanding masker amplitudo.</p>
  <h4>Poin bahasan</h4>
  <p>FQPM (pergeseran fasa 0 dan pi pada empat kuadran, dipakai di JWST/MIRI); *vector vortex* bermuatan topologis l = 2 atau 4 dengan profil fasa exp(i l theta); sensitivitas tinggi terhadap *pointing jitter* dan ukuran sudut bintang pada l = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Muatan topologis l (genap); profil fasa vortex phi(theta) = l theta; sensitivitas *tip-tilt*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk VVC ideal pada bukaan melingkar penuh, seluruh cahaya bintang di pusat sumbu terlempar ke luar tepi pupil Lyot (*self-canceling*). Namun bila bintang memiliki jari-jari sudut theta_* atau *jitter* sigma_tt, kebocoran kontras berskala (theta_*/(lambda/D))^l — membuat l = 4 jauh lebih tangguh terhadap *jitter* daripada l = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: VVC bermuatan l = 2 pada Keck/NIRC2 (pita L') memungkinkan pencitraan hingga IWA ~1,5 lambda/D (≈120 mas pada 3,8 μm), mendekati setengah jarak masker Lyot klasik. Latihan: bandingkan kebocoran relatif akibat *jitter* 0,05 lambda/D antara VVC l = 2 dan VVC l = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optik kristal cair (*liquid crystal polymer*) untuk fabrikasi *half-wave plate* akromatik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kebutuhan stabilitas *pointing* di teleskop ruang angkasa pada Bab 13.E. Sumber: Mawet, D. et al. (2005), Annular Groove Phase Mask Coronagraph, ApJ 633, 1191; Galicher &amp; Mazoyer (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih VVC l = 2 tanpa memeriksa apakah bintang target berjarak sangat dekat dan cukup besar sehingga resolusi sudut piringannya membocorkan cahaya.</p>

  </details>

  <details>
  <summary><h3>D. Okulter Eksternal (Starshade) sebagai Alternatif Koronagraf</h3></summary>

  <p><strong>Catatan:</strong> Membendung cahaya bintang puluhan ribu kilometer di depan teleskop ruang angkasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan fundamental *starshade* eksternal (pita lebar, kontras 10^(-10), tanpa perlu DM) terhadap keterbatasan operasional penargetannya.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk kelopak *petal* teroptimasi untuk memadamkan difraksi Fresnel; jarak terbang formasi 20.000–50.000 km di depan teleskop; ketiadaan gangguan muka gelombang internal cermin; keterbatasan waktu manuver bahan bakar (*slewing*) antar-target bintang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Fresnel F_N = r^2 / (lambda z); jarak formasi z (km); anggaran propelan manuver (*delta-v*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencapai IWA yang diinginkan pada jarak z, jari-jari *starshade* adalah R_ss ≈ z × IWA. Contoh pada z = 40.000 km dan IWA = 75 mas (~3,6×10^(-7) rad), diameter *starshade* mencapai 2 R_ss ≈ 29 meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: desain *starshade* untuk misi ruang angkasa mampu memberikan *throughput* planet tinggi dan pita spektral kontinu sangat lebar tanpa cermin deformable rumit, tetapi hanya dapat mengunjungi beberapa belas bintang per tahun akibat lambatnya perpindahan formasi. Latihan: hitung diameter *starshade* yang diperlukan untuk IWA = 60 mas pada jarak formasi z = 30.000 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika kontrol orbit formasi di titik Lagrange Matahari–Bumi L2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding konsep masa depan terhadap koronagraf internal HWO di Bab 18.D. Sumber: Seager, S. et al. (2015), Exo-S: Starshade Probe-Class Exoplanet Direct Imaging Mission Concept Report, NASA.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira *starshade* dapat langsung disinergikan untuk survei ratusan bintang secara cepat dalam satu misi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Instrumen Utama: SPHERE, GPI, SCExAO, dan JWST</h3></summary>

  <p><strong>Catatan:</strong> Spesifikasi dan peran operasional empat instrumen pencitraan langsung paling berpengaruh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan aperture, rentang panjang gelombang, jenis koronagraf, dan kinerja kontras antara SPHERE, GPI, SCExAO, dan JWST (NIRCam/MIRI).</p>
  <h4>Poin bahasan</h4>
  <p>VLT/SPHERE (8,2 m, optik+IR dekat, APLC, SAXO 41×41 DM, IFS+IRDIS); Gemini/GPI (8 m, IR dekat, APLC, MEMS 43×43 DM, upgrade GPI 2.0); Subaru/SCExAO (8,2 m, bangku uji ekstrem Pyramid WFS + beragam koronagraf); JWST/NIRCam &amp; MIRI (6,5 m ruang angkasa, masker baji &amp; FQPM, inframerah dekat–tengah hingga 15 μm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spektrograf medan integral (IFS); pencitraan diferensial ganda (IRDIS); mode koronagraf pita lebar ruang angkasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan instrumen: (1) periksa lokasi belahan langit bintang target (utara: Subaru/Keck; selatan: VLT/Gemini); (2) sesuaikan suhu planet dengan panjang gelombang (muda panas: SPHERE/GPI pita H/K; lebih dingin <500 K: JWST/NIRCam–MIRI); (3) cocokkan separasi planet dengan IWA instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: JWST/NIRCam berhasil mencitrakan planet raksasa dingin HIP 65426 b di pita 2–5 μm hingga separasi ~0,8 arcsec dengan presisi kontras lebih dalam dari teleskop darat pada λ > 3 μm, sementara SPHERE/GPI unggul di jarak sudut lebih sempit 0,15–0,4 arcsec. Latihan: tentukan instrumen paling tepat untuk mengukur spektrum pita L'/M' planet bermassa 2 M_Jup berusia 30 Myr di langit selatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instrumen yang baru direncanakan pasca-2035 di luar konteks peta jalan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi contoh pengamatan nyata pada Bab 15 dan Bab 18. Sumber: Galicher, R., &amp; Mazoyer, J. (2023), https://doi.org/10.5802/crphys.133; Beichman, C. et al. (2010), PASP 122, 162.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kontras mentah 1 jam JWST di 4,4 μm langsung dengan kontras SPHERE di 1,6 μm tanpa mengoreksi perbedaan panjang gelombang dan latar termal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Noise Speckle dan Pemrosesan Citra Kontras Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan strategi pascapemrosesan yang menyingkirkan *speckle* kuasi-statis dari data mentah hingga mengungkap sinyal planet redup.</p>

  <details>
  <summary><h3>A. Statistik Non-Gaussian Speckle Kuasi-Statis</h3></summary>

  <p><strong>Catatan:</strong> Mengapa batas 5 sigma klasik Gaussian tidak memadai untuk *speckle* pada jarak sudut dekat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sifat distribusi intensitas *speckle* (distribusi Rician/modified Rician) dan koreksi jumlah elemen resolusi independen (efek Mawet) pada separasi kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Ekor panjang (*heavy tail*) distribusi intensitas *speckle* yang menaikkan peluang positif palsu ratusan kali dibanding Gaussian; koreksi statistik t-Student untuk sampel kecil (Mawet et al. 2014) di sekitar 2–5 lambda/D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi Rician; jumlah elemen resolusi N_res = floor(2 pi r / (lambda/D)) - 1; tingkat positif palsu (*false alarm probability*, FAP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji sinyal pada jarak sudut r (dalam satuan lambda/D), SNR terkoreksi sampel kecil (t-Student dengan derajat kebebasan nu = N_res - 1) harus memperhitungkan faktor sqrt(1 + 1/N_res). Pada r = 2 lambda/D hanya ada ~11 aperture resolusi independen sehingga ambang 5 sigma Gaussian tak lagi setara FAP = 3×10^(-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada separasi 2 lambda/D, sinyal dengan SNR nominal 5,0 memiliki tingkat positif palsu lebih dari 100 kali lebih tinggi dibandingkan pada 10 lambda/D akibat sedikitnya sampel aperture pembanding di sekeliling bintang. Latihan: hitung jumlah elemen resolusi N_res pada cincin berjejari 3 lambda/D dan 12 lambda/D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi kerapatan probabilitas (*PDF*) Rician termodifikasi secara integral Bessel lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari sumber *speckle* NCPA di Bab 12.D. Sumber: Mawet, D. et al. (2014), Fundamental Limitations of High Contrast Imaging Set by Small Sample Statistics, ApJ 792, 97.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan klaim deteksi planet pada 2 lambda/D hanya karena satu piksel menunjukkan SNR = 5 tanpa menerapkan koreksi sampel kecil Mawet.</p>

  </details>

  <details>
  <summary><h3>B. Pencitraan Diferensial Sudut (ADI) dan Spektral (SDI)</h3></summary>

  <p><strong>Catatan:</strong> Dua trik geometris dan kromatik utama untuk memisahkan planet nyata dari *speckle* instrumen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara kerja *Angular Differential Imaging* (ADI) dan *Spectral Differential Imaging* (SDI) beserta syarat rotasi medan dan skalabilitas panjang gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>ADI (mematikan rotator bidang pada teleskop alt-azimuth sehingga *speckle* tetap diam sementara langit dan planet berotasi dengan sudut paralaktik); SDI (memanfaatkan posisi *speckle* difraksi yang berskala proporsional terhadap lambda sedangkan posisi fisik planet tetap di langit); kelemahan *self-subtraction* pada rotasi kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut paralaktik (parallactic angle, PA); perpindahan linier planet r × Delta PA; skala kromatik *speckle* r(lambda) ∝ lambda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat minimal perpindahan planet pada ADI agar lolos *self-subtraction* (minimal ~1 lambda/D): r × Delta PA ≥ lambda / D, sehingga Delta PA_min ≈ (lambda/D) / r (radian). Untuk SDI, perbedaan panjang gelombang Delta lambda harus memenuhi (Delta lambda / lambda) × r ≥ lambda/D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada separasi r = 5 lambda/D, planet membutuhkan rotasi medan minimal Delta PA ≈ 1/5 = 0,20 rad ≈ 11,5° agar bergeser sejauh 1 elemen resolusi PSF. Pada r = 2 lambda/D, dibutuhkan rotasi hingga ~28,6° — sering kali sulit tercapai saat transit meridian jauh dari zenit. Latihan: hitung Delta PA_min (derajat) yang dibutuhkan untuk planet pada jarak 10 lambda/D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *Reference Star Differential Imaging* (RDI) secara mendalam untuk disk sirkumstelar luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input deret bingkai citra yang dimasukkan ke algoritma LOCI dan KLIP di Bab 14.C. Sumber: Marois, C. et al. (2006), Angular Differential Imaging: A Powerful High-Contrast Imaging Technique, ApJ 641, 556.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan ADI pada separasi <2 lambda/D ketika total rotasi medan malam itu hanya 8° sehingga sinyal planet habis terpotong sendiri.</p>

  </details>

  <details>
  <summary><h3>C. Reduksi PSF Berbasis Subruang: LOCI, PCA, dan KLIP</h3></summary>

  <p><strong>Catatan:</strong> Algoritma aljabar linear modern yang memodelkan dan mengurangkan halo bintang optimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan prinsip pengurangan PSF kuadrat terkecil lokal (LOCI) dengan dekomposisi komponen utama / *Karhunen–Loève Image Projection* (KLIP/PCA).</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan pustaka citra referensi R; optimisasi koefisien bobot lokal per annulus pada LOCI; proyeksi ortogonal pada mode eigen teratas dalam KLIP/PCA; pilihan jumlah mode eigen K_klip (terlalu sedikit menyisakan *speckle*, terlalu banyak menghapus foton planet).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks pustaka referensi; dekomposisi nilai singular (SVD); jumlah mode Karhunen–Loève K_klip; *forward modeling* (KLIP-FM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam KLIP, setiap citra target T diproyeksikan ke ruang eigen yang dibangun oleh K_klip mode utama pustaka referensi {Z_k}: I_res = T - sum_{k=1}^{K_klip} <T, Z_k> Z_k. Seluruh bingkai residu kemudian diputar balik menyelaraskan Utara ke atas dan digabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kumpulan 100 bingkai SPHERE, memakai K_klip = 5–20 biasanya optimal untuk mendeteksi planet di 0,3–0,6 arcsec. Memakai K_klip = 80 memang membersihkan latar sangat bersih namun dapat menghancurkan >70% fluks planet (*over-subtraction*). Latihan: jelaskan mengapa *forward modeling* penting saat mengukur posisi dan magnitudo planet hasil reduksi KLIP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaringan saraf dalam (*deep learning* / *autoencoder*) kontras tinggi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan kalibrasi *throughput* di Bab 14.D. Sumber: Soummer, R., Pueyo, L., &amp; Larkin, J. (2012), Detection and Characterization of Exoplanets and Disks Using Projections on Karhunen–Loève Eigenimages, ApJ 755, L28.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan K_klip sangat besar tanpa kalibrasi injeksi planet palsu sehingga melebih-lebihkan kedalaman sensitivitas.</p>

  </details>

  <details>
  <summary><h3>D. Injeksi Planet Sintetis dan Kalibrasi Throughput</h3></summary>

  <p><strong>Catatan:</strong> Mengukur dengan jujur berapa fraksi cahaya planet yang benar-benar bertahan setelah pemrosesan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang prosedur injeksi–pemulihan (*injection–recovery*) planet sintetis untuk menghitung *algorithmic throughput* dan ketidakpastian astrometri/fotometri.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab hilangnya fluks (*self-subtraction* dan *over-subtraction*); penyuntikan PSF bintang tak ber-koronagraf berskala kecil pada berbagai azimuth dan radius; perhitungan fraksi pemulihan fluks eta_algo(r); penggunaan *negative fake planet injection* untuk mengukur magnitudo planet sejati tanpa bias.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Algorithmic throughput eta_algo ∈ (0, 1]; injeksi planet negatif (NEGFC); bias astrometri akibat KLIP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput dihitung sebagai rasio fluks pulih terhadap fluks suntik: eta_algo(r) = F_pulih / F_suntik. Untuk planet terdeteksi, posisi (r, PA) dan kontras C sejati diperoleh dengan menyuntikkan PSF negatif hingga residu di lokasi planet bernilai minimum secara kuadrat terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila suatu planet tampak memiliki fluks terukur 2×10^(-6) F_* setelah reduksi PCA, tetapi uji injeksi pada radius sama menghasilkan eta_algo = 0,40, maka kontras sejatinya adalah 2×10^(-6) / 0,40 = 5×10^(-6) F_* (2,5 kali lebih terang!). Latihan: hitung perubahan magnitudo Delta m akibat faktor koreksi *throughput* eta_algo = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan *PSF template* ketika inti bintang mengalami saturasi detektor tanpa bingkai kalibrasi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib untuk menghitung kurva kontras 5-sigma di Bab 14.E. Sumber: Mawet, D. et al. (2014), ApJ 792, 97; Pueyo, L. (2016), ApJ 824, 117.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kurva batas deteksi langsung dari simpangan baku latar residu tanpa membaginya dengan *throughput* eta_algo.</p>

  </details>

  <details>
  <summary><h3>E. Membaca dan Menafsirkan Kurva Kontras 5-Sigma</h3></summary>

  <p><strong>Catatan:</strong> Produk standar utama survei pencitraan langsung untuk melaporkan sensitivitas atau batas atas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi kurva kontras 5-sigma C_5sigma(theta) menjadi batas atas massa planet m_p,max(a) menggunakan model evolusi termal dan umur bintang.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk khas kurva log_10(C_5sigma) terhadap separasi sudut (curam dekat IWA, melandai di domain *background-limited*); koreksi *throughput* dan sampel kecil Mawet; pemetaan ke satuan massa (M_Jup) untuk survei tanpa deteksi (batas atas kelimpahan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kontras 5-sigma; *background-limited regime*; *speckle-limited regime*; batas atas magnitudo absolut Delta m_5sigma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontras batas: C_5sigma(r) = 5 × sigma_res(r) / (F_* × eta_algo(r) × sqrt(1 + 1/N_res)). Ubah ke selisih magnitudo Delta m(r) = -2,5 log_10(C_5sigma(r)), lalu tambahkan ke magnitudo absolut bintang M_* dan interpolasikan pada tabel isokron umur bintang untuk memperoleh massa batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada survei Gemini/GPIES, kurva kontras median mencapai ~10^(-5) pada 0,4 arcsec dan ~10^(-6) di atas 0,8 arcsec (pita H). Bagi bintang muda 30 Myr, kontras 10^(-6) membatasi planet hingga ~2 M_Jup, sedangkan bagi bintang tua 5 Gyr hanya ~20 M_Jup (katai cokelat). Latihan: ubah kontras C_5sigma = 2×10^(-6) ke selisih magnitudo Delta m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode penggabungan statistik batas atas populasi seluruh survei GPIES/SHINE.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke model pendinginan planet muda pada Bab 15. Sumber: Nielsen, E. L. et al. (2019), The Gemini Planet Imager Exoplanet Survey: Giant Planet and Brown Dwarf Demographics from 10 to 100 AU, AJ 158, 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kurva kontras dua instrumen secara langsung tanpa memverifikasi apakah keduanya sama-sama sudah memasukkan koreksi *throughput* dan sampel kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Fisika Sistem Muda Panas dan Model Evolusi Planet</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa planet hasil pencitraan langsung saat ini didominasi objek muda panas berjarak jauh serta ketidakpastian konversi cahaya ke massa.</p>

  <details>
  <summary><h3>A. Mengapa Pencitraan Langsung Didominasi Planet Muda Panas</h3></summary>

  <p><strong>Catatan:</strong> Hubungan fisika pendinginan Kelvin–Helmholtz dengan batas kontras instrumen modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana radiasi sisa panas pembentukan membuat planet raksasa berusia <50 Myr ribuan hingga ratusan ribu kali lebih terang daripada planet berusia 4,5 Gyr.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak adanya fusi hidrogen (hanya fusi deuterium sementara di atas ~13 M_Jup); peluruhan luminositas kontinu L_p(t) ∝ t^(-1,2) hingga t^(-1,4); pengaruh umur bintang target (asosiasi muda seperti beta Pictoris, TW Hydrae, Tucana–Horologium).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan Kelvin–Helmholtz; batas fusi deuterium (~13 M_Jup); kelompok bintang bergerak muda (*young moving group*, YMG).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan skala evolusi luminositas planet raksasa: L_p(M_p, t) ∝ M_p^(~2,3) × t^(~-1,3). Akibat pangkat negatif umur yang curam, planet berumur 10 Myr sekitar 2.500 kali lebih terang dibanding planet bermassa sama pada umur 4,5 Gyr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bintang HR 8799 hanya berumur ~30–40 Myr sehingga keempat planet raksasanya (5–10 M_Jup) masih memancarkan cahaya inframerah dekat kuat (T_eff ≈ 900–1200 K) dan dapat difoto langsung dari Bumi. Latihan: perkirakan penurunan kecerlangan planet raksasa ketika menua dari 20 Myr menjadi 200 Myr memakai skala t^(-1,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan umur bintang lewat giro-kronologi atau kelimpahan litium secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan rasio kontras emisi termal Bab 11.A dan menentukan interpretasi kurva kontras Bab 14.E. Sumber: Baraffe, I. et al. (2003), Evolutionary models for cool brown dwarfs and extrasolar giant planets, A&amp;A 402, 701; Bowler, B. P. (2016), PASP 128, 102001.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan populasi planet muda berjarak jauh hasil DI sebagai representatif terhadap planet sekitar bintang tua tipe Matahari.</p>

  </details>

  <details>
  <summary><h3>B. Model Hot-Start vs Cold-Start dan Ambiguitas Massa</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana sejarah pembentukan awal mengubah terang planet pada umur yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan prediksi luminositas model *hot-start* (instabilitas cakram / keruntuhan entropi tinggi) melawan *cold-start* (akresi inti klasik / entropi rendah) pada 100 Myr pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Entropi awal gas akresi; mengapa *hot-start* lebih terang pada 1–50 Myr dibanding *cold-start* akibat hilangnya energi melalui kejutan akresi; konvergensi kedua model setelah ~100–500 Myr; implikasi ketidakpastian faktor 2–3 dalam menaksir massa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entropi awal spesifik (k_B per barion); *warm-start* (model antara); kejutan akresi (*accretion shock*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penafsiran massa: ukur luminositas bolometrik L_bol planet dan umur bintang t_*. Plot pada kisi kurva pendinginan *hot-start* dan *cold-start*. Perbedaan massa kedua titik perpotongan menggambarkan ketidakpastian sistematis model pembentukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: planet ber-luminositas log(L/L_Sun) = -5,0 pada umur 20 Myr ditafsirkan bermassa ~3 M_Jup pada model *hot-start* tetapi bisa bermassa ~8–10 M_Jup pada model *cold-start* ekstrem. Pengukuran massa dinamis (astrometri/RV) sangat diperlukan untuk mengkalibrasinya. Latihan: jelaskan secara fisis mengapa kedua model akhirnya menyatu pada umur >1 Gyr.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan struktur hidrostatik interior entropi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama mengapa sinergi Astrometri + Direct Imaging pada Bab 17.C sangat krusial. Sumber: Marley, M. S. et al. (2007), On the Luminosity of Young Jupiters, ApJ 655, 541; Spiegel, D. S., &amp; Burrows, A. (2012), ApJ 745, 174.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan massa planet pencitraan langsung dengan galat sempit ±0,5 M_Jup tanpa menyatakan ketergantungan pada asumsi *hot-start* atau ketidakpastian umur bintang.</p>

  </details>

  <details>
  <summary><h3>C. Awan Silikat, Gravitasi Permukaan Rendah, dan Warna Merah</h3></summary>

  <p><strong>Catatan:</strong> Mengapa atmosfer planet muda pencitraan langsung tampak jauh lebih merah dan redup di pita tertentu dibanding katai cokelat tua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan efek gravitasi permukaan rendah (log g ~ 3,5–4,2) terhadap retensi awan debu silikat, penghambatan serapan metana, dan pergeseran spektrum L/T.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa planet muda lebih besar (R_p ≈ 1,2–1,5 R_Jup) sehingga gravitasi permukaan lebih rendah daripada katai cokelat lapangan; awan silikat bertahan tinggi di atmosfer; penghambatan reaksi kimia kesetimbangan CO ↔ CH4 (disequilibrium chemistry); warna inframerah jauh lebih merah (contoh: 2M1207 b dan HR 8799 b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gravitasi permukaan log g (cm/s^2); transisi kelas spektral L → T; kimia tak-setimbang (*vertical mixing*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>log g = log_10(G M_p / R_p^2). Untuk M_p = 5 M_Jup dan R_p = 1,3 R_Jup, gravitasi permukaan hanya g ≈ 73 m/s^2 (log g ≈ 3,86 cgs), jauh lebih rendah dibanding katai cokelat lapangan tua ber-log g ≈ 5,0 cgs.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada beta Pictoris b, sifat spektral sesuai dengan objek muda bergravitasi rendah berdebu tipe L awal dengan log(L/L_Sun) = -3,90 ± 0,07. Pada HR 8799 b, planet tampak lebih merah dan *underluminous* dibanding katai lapangan tipe spektral yang sama akibat awan tebal. Latihan: hitung perbandingan gravitasi permukaan planet 8 M_Jup berjejari 1,3 R_Jup terhadap katai cokelat tua 40 M_Jup berjejari 0,9 R_Jup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan *atmospheric retrieval* Bayesian multi-lapisan untuk mengekstrak rasio C/O secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pada data fotometri pita sempit/IFS dari Bab 13.E. Sumber: Bonnefoy, M. et al. (2013), A&amp;A 555, A107; Bowler, B. P. (2016), Imaging Extrasolar Giant Planets, PASP 128, 102001; Faherty, J. K. et al. (2016), Population Properties of Brown Dwarf Analogs to Exoplanets, ApJS 225, 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan spektrum planet muda secara langsung dengan templat katai cokelat tua tanpa mengoreksi efek gravitasi rendah dan ketebalan awan.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus Ikonik: HR 8799, beta Pictoris b, dan 2M1207 b</h3></summary>

  <p><strong>Catatan:</strong> Tiga tonggak penemuan pencitraan langsung yang mengubah pemahaman arsitektur planet luar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan parameter fisis (jarak, massa, separasi, umur, dan stabilitas dinamik) ketiga sistem pencitraan langsung ikonik tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>2M1207 b (Chauvin et al. 2005, pendamping massa planet pertama terfoto dekat katai cokelat); HR 8799 bcde (Marois et al. 2008/2010, empat planet raksasa ~7–10 M_Jup pada 14, 24, 38, dan 68 AU dengan stabilitas resonansi); beta Pictoris b (Lagrange et al. 2009/2010, ~8 M_Jup di ~8–9 AU di dalam cakram puing tepi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakram puing (*debris disk*); rantai resonansi HR 8799 (8:4:2:1); pemantauan orbit bertahun-tahun (astrometri relatif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan kestabilan resonansi: pada sistem HR 8799 dengan separasi ~14, 24, 38, dan 68 AU, rasio periode ~1:2:4:8 (berurutan 2:1) menunda kekacauan tumbukan gravitasi antar-planet raksasa berumur ~30–40 Myr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemantauan astrometri relatif bertahun-tahun pada HR 8799 d (Pueyo et al. 2015) mengisyaratkan sedikit kemiringan (15–20°) dan eksentrisitas ~0,3 dibanding saudara-saudaranya, menyimpan jejak interaksi dinamik awal sistem. Latihan: gunakan hukum Kepler III (M_* ≈ 1,5 M_Sun) untuk menghitung perkiraan periode orbit HR 8799 e pada 14 AU dan HR 8799 b pada 68 AU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas mekanisme interaksi planet–cakram puing (*spiral arms/warps*) secara hidrodinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pemodelan multi-metode beta Pictoris di Bab 18.A. Sumber: Marois, C. et al. (2010), Nature 468, 1080; Lagrange, A.-M. et al. (2010), Science 329, 57; Chauvin, G. et al. (2005), A&amp;A 438, L25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut 2M1207 b terbentuk persis seperti planet tata surya tanpa mencatat rasio massanya yang tinggi terhadap katai cokelat induk (lebih mirip biner rendah).</p>

  </details>

  <details>
  <summary><h3>E. Menjembatani ke Planet Lebih Tua dan Berukuran Sub-Jupiter</h3></summary>

  <p><strong>Catatan:</strong> Keterbatasan survei generasi sekarang dan transisi ke target ber-kontras 10^(−7)–10^(−10).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kelangkaan planet raksasa berjarak jauh (>10 AU) dari survei besar GPIES/SHINE serta teknologi yang dibutuhkan untuk menjangkau planet mirip Jupiter atau Bumi.</p>
  <h4>Poin bahasan</h4>
  <p>Tingkat kejadian planet raksasa 5–13 M_Jup pada 10–100 AU hanya ~1–9% tergantung massa bintang; peran JWST untuk planet lebih dingin (~200–400 K, mis. di dekat bintang terdekat alpha Centauri/Epsilon Indi); kebutuhan peningkatan kontras 3–4 orde besaran untuk cahaya pantulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kelimpahan planet raksasa luar; kontras cahaya pantulan vs termal dingin; *Roman CGI* (demonstrasi kontras 10^(−9)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk planet dingin berjarak 5 AU di sekitar bintang mirip Matahari, fluks pantulan turun ~1/a^2 sementara jarak sudut naik ~a. Mengoptimalkan target memerlukan keseimbangan antara pemisahan IWA dan kecerlangan pantulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: survei SHINE (VLT/SPHERE) dan GPIES (Gemini/GPI) sama-sama menunjukkan bahwa planet raksasa >5 M_Jup di luar 10 AU jauh lebih umum di sekitar bintang bermassa tinggi (tipe A/F) dibanding katai M. Latihan: identifikasi dua perubahan instrumen utama yang wajib tercapai agar pencitraan langsung dapat melihat analog Saturnus berumur 4,5 Gyr.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biosignature atmosfer O2/CH4/O3 secara kimia astrobiologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke peta jalan misi ELT dan HWO di Bab 18.D. Sumber: Nielsen, E. L. et al. (2019), AJ 158, 13; Vigan, A. et al. (2021), A&amp;A 651, A72.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiadaan planet terdeteksi pada jarak 30 AU di sekitar katai M berarti tidak ada planet bermassa Neptunus di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Evaluasi Komparatif Keunggulan dan Keterbatasan Setiap Metode</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun matriks evaluasi lintas seluruh enam metode deteksi (Transit, RV, Mikrolensing, Timing/TTV, Astrometri, dan Direct Imaging) berdasarkan besaran fisis dan biasnya.</p>

  <details>
  <summary><h3>A. Matriks Besaran Fisis Terukur per Metode</h3></summary>

  <p><strong>Catatan:</strong> Tabel dan pemetaan tegas atas parameter planet apa yang langsung diukur oleh tiap teknik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pemetaan tepat antara tiap metode deteksi dengan besaran fisis yang langsung terukur tanpa asumsi tambahan (R_p, m_p sin i, m_p, q, a, P, e, i, spektrum).</p>
  <h4>Poin bahasan</h4>
  <p>Transit → rasio jari-jari R_p/R_*, P, inklinasi mendekati 90°; RV → m_p sin i, P, e; Mikrolensing → rasio massa q, separasi proyeksi s; TTV → rasio massa pengganggu m_p/M_*, dinamika resonansi; Astrometri → massa sejati m_p, a, P, e, i, Omega; Direct Imaging → luminositas, warna/spektrum, separasi proyeksi r_perp.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Observabel primer (langsung dari data); parameter turunan (butuh parameter bintang atau model); parameter terdegenerasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit besaran: setiap kali membaca makalah eksoplanet, pisahkan (a) rasio tanpa dimensi yang terukur langsung, (b) besaran fisik yang mewarisi ketidakpastian parameter bintang (M_*, R_*, umur), dan (c) asumsi model yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada satu pun metode tunggal yang langsung menghasilkan seluruh trio (massa sejati m_p, jari-jari R_p, dan spektrum atmosfer) sekaligus. Misalnya transit+RV memberi m_p dan R_p (sehingga kerapatan curah rho_p), namun tetap butuh transmisi/DI untuk komposisi atmosfer. Latihan: lengkapi baris besaran terukur untuk metode Direct Imaging dan Astrometri saat dipakai terpisah vs gabungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan metode minor non-arus utama seperti *ellipsoidal variations* atau *relativistic beaming*.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rancangan kombinasi multi-metode pada Bab 17. Sumber: Perryman, M. (2018), The Exoplanet Handbook, Cambridge University Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan 'massa planet' sebagai keluaran langsung metode transit murni tanpa kehadiran RV atau TTV.</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas terhadap Umur, Jarak, dan Tipe Spektral Bintang</h3></summary>

  <p><strong>Catatan:</strong> Kapan suatu metode unggul mutlak atau justru lumpuh akibat sifat bintang induknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode paling sesuai berdasarkan sifat bintang induk (aktif/muda/tua, terang/redup, dekat/jauh, tipe O/B/A/F/G/K/M).</p>
  <h4>Poin bahasan</h4>
  <p>Bintang muda aktif → RV terganggu bintik, DI justru optimal; bintang tua redup tipe M dekat → transit dan RV inframerah kuat; bintang jarak kpc → hanya mikrolensing efektif; bintang tipe A/F berotasi cepat → RV sangat sulit, astrometri dan DI jauh lebih unggul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jitter aktivitas bintang (*stellar activity jitter*); pelebaran rotasi spektral (v sin i); jarak efektif d_eff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan: buat saringan tiga langkah: (1) periksa jarak d (<50 pc buka peluang DI &amp; astrometri; >1 kpc hanya mikrolensing &amp; transit); (2) periksa umur (<50 Myr buka DI); (3) periksa rotasi/aktivitas bintang (v sin i > 20 km/s menghambat RV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bintang tipe A seperti beta Pictoris (d = 19,4 pc, umur ~20 Myr, v sin i ≈ 130 km/s) sangat sulit untuk RV berpresisi tinggi, tetapi menjadi target paling ideal bagi pencitraan langsung dan astrometri Hipparcos–Gaia. Latihan: tentukan metode terbaik untuk mencari planet dingin di sekitar katai M tua berjarak 5 kpc.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deteksi planet di sekitar bintang raksasa merah evolusioner secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan kondisi fisis dari Bab 5.E, 9.E, dan 15.A. Sumber: Winn, J. N., &amp; Fabrycky, D. C. (2015), ARA&amp;A 53, 409–447.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan spektrografi RV optik presisi sub-m/s pada bintang tipe A yang hampir tidak memiliki garis serapan logam tajam.</p>

  </details>

  <details>
  <summary><h3>C. Bias Seleksi dan Koreksi Kelengkapan Populasi</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana membandingkan laju kejadian planet (*occurrence rate*) antar-survei berbeda metode.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana perbedaan probabilitas geometri dan efisiensi deteksi harus dikoreksi sebelum menggabungkan hasil statistik transit, RV, mikrolensing, dan DI.</p>
  <h4>Poin bahasan</h4>
  <p>Peluang transit P_tr ≈ R_*/a; peluang kaustik mikrolensing; jendela *completeness* GPIES/SHINE dan Kepler; mengapa laju kejadian planet raksasa memuncak di sekitar 1–5 AU sebelum meluruh tajam di atas 10 AU (indikasi batas efisiensi akresi inti).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju kejadian intrinsik eta = N_deteksi / sum(C_i); fungsi kelengkapan C(m_p, a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan laju kejadian terkoreksi: eta(bin) = N_planet / sum_{j=1}^{N_bintang} C_j(m_p, a), di mana C_j mencakup probabilitas geometri sekaligus probabilitas deteksi pipa analisis pada bintang ke-j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: survei Kepler mendeteksi ribuan planet dalam <0,5 AU, sementara mikrolensing mendeteksi ~100 planet pada 1–10 AU. Setelah koreksi kelengkapan, keduanya justru mengonfirmasi bahwa planet ber-massa Neptunus/super-Bumi sangat melimpah baik di dalam maupun di luar garis salju. Latihan: jelaskan mengapa mengabaikan probabilitas geometri transit membuat rasio planet periode 100 hari tampak 10 kali lebih jarang dari periode 10 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kerangka statistik titik Poisson tak-homogen secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali ke diagram ruang parameter awal Bab 1.C. Sumber: Suzuki, D. et al. (2016), ApJ 833, 145; Nielsen, E. L. et al. (2019), AJ 158, 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan mentah jumlah planet dari arsip katalog berdasarkan metode untuk menyimpulkan mana jenis planet paling umum di Galaksi.</p>

  </details>

  <details>
  <summary><h3>D. Biaya Waktu Teleskop, Kadens, dan Risiko Operasional</h3></summary>

  <p><strong>Catatan:</strong> Pertimbangan realistis manajemen sumber daya observatorium untuk masing-masing teknik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi alokasi waktu teleskop, kebutuhan panjang *baseline* pengamatan, serta risiko kehilangan jendela waktu di tiap metode.</p>
  <h4>Poin bahasan</h4>
  <p>Survei fotometri transit/mikrolensing (efisien karena memantau ribuan/jutaan bintang sekaligus); TTV (memerlukan *baseline* tahunan kontinu); RV (waktu mahal, 1 bintang per waktu eksposur kecuali multi-serat); DI (waktu sangat mahal, hanya target terpilih + butuh cuaca *seeing* luar biasa); astrometri ruang angkasa (misi tunggal memindai seluruh langit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya waktu per planet terkonfirmasi; *baseline* minimal T_min ≥ P; ketergantungan kondisi atmosfer (*seeing*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi kelayakan program observasi: hitung rasio (waktu integrasi total × jumlah bintang yang disurvei) dibagi (jumlah deteksi yang diharapkan × tingkat nilai ilmiah karakterisasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu malam di VLT/SPHERE dapat memeriksa ~10–15 bintang muda terpilih dalam mode ADI dengan syarat *seeing* <0,8 arcsec; sebaliknya KMTNet memantau jutaan bintang di tonjolan Galaksi setiap 15 menit secara otomatis tanpa harus memilih target planet terlebih dahulu. Latihan: susun strategi alokasi waktu untuk mengonfirmasi kandidat planet berperiode 2 tahun dari Gaia DR4 menggunakan RV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembiayaan anggaran instrumen NASA/ESA dalam satuan mata uang.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan strategi *alert–follow-up* Bab 5.B dan arsitektur observasi Bab 17.F. Sumber: Gaudi, B. S. (2012), ARA&amp;A 50, 411–453; Galicher &amp; Mazoyer (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang proposal pemantauan TTV pada bintang dengan hanya 1 malam waktu teleskop darat tanpa memperhitungkan periode super-periode berdurasi ratusan hari.</p>

  </details>

  <details>
  <summary><h3>E. Pohon Keputusan Pemilihan Metode Berdasarkan Sasaran Ilmiah</h3></summary>

  <p><strong>Catatan:</strong> Panduan praktis menentukan teknik paling efektif untuk pertanyaan riset eksoplanet spesifik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria keputusan terstruktur guna memilih satu atau kombinasi metode yang paling tepat untuk lima kelas pertanyaan sains utama.</p>
  <h4>Poin bahasan</h4>
  <p>Sensus statistik planet dingin/bebas → Mikrolensing; Pengukuran massa planet batuan kompak → TTV atau RV; Spektrum atmosfer raksasa muda → Direct Imaging; Demografi raksasa beriklim sedang &amp; inklinasi 3D → Astrometri Gaia; Densitas curah presisi tinggi → Transit + RV/TTV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan metodologis; sasaran karakterisasi vs sasaran demografi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pertanyaan keputusan: (1) Apakah tujuannya statistik populasi atau karakterisasi 1 sistem? (2) Di zona jarak orbit mana target berada (<0,5 AU, 1–5 AU, atau >10 AU)? (3) Berapa umur dan jarak bintang induk? (4) Parameter fisis apa yang wajib terukur?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sasaran ilmiah adalah menentukan perbandingan massa sejati antara model *hot-start* dan *cold-start* pada planet 15 Myr di 10 AU, pohon keputusan menunjuk gabungan **Direct Imaging** (untuk L_bol dan suhu) + **Astrometri/RV** (untuk massa dinamis sejati). Latihan: gunakan pohon keputusan untuk menentukan metode terbaik mengukur atmosfer planet batuan zona laik huni sekitar katai M dekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rancangan proposal eksperimen observatorium spesifik secara administratif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 17 (Kombinasi Multi-Metode). Sumber: Winn, J. N., &amp; Fabrycky, D. C. (2015), ARA&amp;A 53, 409–447.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu metode favorit untuk semua masalah astrofisika tanpa menguji batas fisik dan kepekaan terhadap sasaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kombinasi Multi-Metode untuk Karakterisasi Penuh Sistem Planet</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana menggabungkan dua atau lebih metode saling mengunci parameter yang sebelumnya terdegenerasi sehingga tercapai karakterisasi fisis penuh.</p>

  <details>
  <summary><h3>A. Sinergi Transit + Kecepatan Radial + TTV</h3></summary>

  <p><strong>Catatan:</strong> Tiga serangkai klasik untuk mengukur kerapatan curah dan memvalidasi massa planet kompak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana gabungan transit, RV, dan TTV mematahkan degenerasi massa–eksentrisitas sekaligus menguji konsistensi massa lintas teknik.</p>
  <h4>Poin bahasan</h4>
  <p>Transit memberi R_p/R_* dan fase eksak; RV mengunci skala massa mutlak m_p (sin i ≈ 1 sudah diketahui dari transit!); TTV memvalidasi interaksi dinamis serta mendeteksi planet pengganggu non-transit; pemecahan rasio kepadatan planet terhadap bintang (Agol et al. 2005; Montet &amp; Johnson 2013).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi massa dinamis (m_TTV vs m_RV); batas bawah kerapatan; komposisi inti/selubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika transit dan TTV serta RV hadir bersamaan, skala panjang sistem absolut terkunci lewat dimensi kecepatan RV, sedangkan inklinasi ~90° dari transit menghilangkan degenerasi sin i pada RV. Galat kerapatan turun drastis menuju batas presisi parameter bintang (M_*, R_*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem Kepler-9 dan beberapa target TESS berperiode kompak menguji kecocokan massa dari RV dan TTV secara independen; kesepakatan kedua metode mengonfirmasi tidak ada bias *jitter* bintang besar yang menipu RV maupun planet tersembunyi yang memicu TTV. Latihan: sebutkan besaran fisis yang gagal ditentukan apabila kita hanya memiliki transit dan TTV tanpa parameter bintang M_*, R_*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan transmisi atmosfer JWST secara spektroskopis (topik karakterisasi atmosfer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari Buku 18 (Transit), Buku 19 (RV), dan Bab 8 (TTV). Sumber: Fabrycky, D. C., &amp; Agol, E. (2025), https://britastro.org/wp-content/uploads/2022/11/Fabrycky_Agol_TTVs_2025.pdf; Montet &amp; Johnson (2013), ApJ 762, 112.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan massa TTV dan RV tanpa menyamakan asumsi massa bintang M_* yang digunakan kedua pemodelan.</p>

  </details>

  <details>
  <summary><h3>B. Sinergi Astrometri (Gaia) + Kecepatan Radial</h3></summary>

  <p><strong>Catatan:</strong> Memecahkan degenerasi sin i dan menentukan orientasi orbit tiga dimensi penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pencocokan simultan deret waktu astrometri 2D dan kecepatan radial 1D mengunci seluruh tujuh elemen orbit Keplerian dan massa sejati m_p.</p>
  <h4>Poin bahasan</h4>
  <p>RV mengunci periode P, eksentrisitas e, argumen periapsis omega, dan m_p sin i secara tajam; astrometri mengunci inklinasi i dan bujur simpul naik Omega serta menghilangkan ambiguitas 180° antara omega dan Omega; deteksi planet ber-periode lebih panjang dari *baseline* Gaia lewat kelengkungan RV + percepatan astrometri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh elemen orbit 3D (P, T_p, e, omega, Omega, i, m_p); eliminasi degenerasi sin i dan ambiguitas 180°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Melalui pencocokan bersama: m_p = (m_p sin i)_RV / sin(i_astro). Dengan RV mengikat komponen sumbu garis pandang z(t) dan astrometri mengikat bidang langit (x(t), y(t)), vektor posisi dan kecepatan 3D bintang diketahui utuh pada setiap waktu t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: banyak kandidat RV bermassa minimum 3–8 M_Jup pada orbit >1 AU dapat berubah status menjadi katai cokelat (>13 M_Jup) begitu astrometri Gaia DR4 mengungkap inklinasi kecil (<20°). Sebaliknya, RV juga membersihkan kandidat astrometri palsu yang berasal dari artefak sudut pindai. Latihan: bila m_p sin i = 6 M_Jup dan astrometri mengukur i = 30°, hitung massa sejati m_p.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan bintang tiga hierarkis dengan percepatan ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari Bab 9.D–E dan Bab 10.A. Sumber: Brandt, T. D. (2021), ApJS 254, 42; Sahlmann, J. et al. (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih fasa antara RV dan astrometri tanpa menyamakan konvensi definisi omega (bintang vs planet).</p>

  </details>

  <details>
  <summary><h3>C. Sinergi Astrometri + Direct Imaging untuk Menguji Model Evolusi</h3></summary>

  <p><strong>Catatan:</strong> Kunci emas yang mengubah foto planet menjadi laboratorium kalibrasi massa–luminositas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kombinasi astrometri absolut bintang (Hipparcos–Gaia), astrometri relatif planet (SPHERE/GPI/GRAVITY), dan fotometri langsung menentukan massa dinamis independen dari model.</p>
  <h4>Poin bahasan</h4>
  <p>Astrometri absolut mengukur percepatan bintang induk; astrometri relatif memetakan lintasan lengkung planet di sekitar bintang; gabungan keduanya langsung mengunci massa dinamis planet m_p tanpa asumsi *hot-start*/*cold-start*; pengukuran posisi pra-target dari Gaia untuk meningkatkan efisiensi pencitraan langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa dinamis (model-independent dynamical mass); *accelerating star selection* untuk DI; presisi astrometri relatif GRAVITY (~10–50 μas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Astrometri relatif memberi posisi vektor r_rel(t) = r_p - r_*, sementara astrometri absolut bintang memberi r_*(t) = -(m_p / (M_*+m_p)) r_rel(t). Rasio keduanya langsung memberikan massa planet m_p secara murni berdasarkan hukum gravitasi Newton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: survei pencitraan langsung modern yang memilih bintang berdasarkan percepatan Hipparcos–Gaia (HGCA) meningkatkan tingkat keberhasilan deteksi pendamping ber-massa rendah berkali-kali lipat dibanding survei buta (*blind survey*), sekaligus mengkalibrasi kurva pendinginan planet muda. Latihan: sebutkan dua alasan mengapa sinergi ini jauh lebih efisien untuk planet raksasa berjarak 5–15 AU dibanding survei buta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferometri optik VLTI/GRAVITY tingkat detail *fringe tracking*.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah ambiguitas *hot-start*/*cold-start* yang diangkat di Bab 15.B. Sumber: Brandt, T. D. (2021), ApJS 254, 42; Lagrange, A.-M. et al. (2019), Nature Astronomy 3, 1135.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan percepatan bintang pada HGCA selalu berasal dari planet yang berhasil difoto di luar IWA, padahal bisa saja ada planet dalam yang belum terlihat.</p>

  </details>

  <details>
  <summary><h3>D. Sinergi Mikrolensing + Pencitraan Adaptif Pasca-Kejadian</h3></summary>

  <p><strong>Catatan:</strong> Memecahkan degenerasi massa tunggal mikrolensing tanpa menunggu paralaks orbital.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alur kerja gabungan antara parameter kurva cahaya (t_E, q, s) dengan pengukuran fluks dan pemisahan sudut bintang lensa menggunakan optik adaptif atau Roman.</p>
  <h4>Poin bahasan</h4>
  <p>Menyingkirkan degenerasi M_L–D_L–mu_rel; penggunaan hubungan massa–luminositas empiris bintang lensa; pemisahan bintang lensa dari bintang sumber dan *blend* asing bertahun-tahun kemudian; konfirmasi konsistensi terhadap prediksi paralaks (uji ~1 sigma di simulasi Roman).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks bintang lensa terurai; vektor gerak diri relatif mu_rel pasca-kejadian; hubungan massa–luminositas isokron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungan t_E (dari mikrolensing) dan mu_rel (dari AO pasca-kejadian) langsung menghasilkan theta_E = mu_rel t_E. Dipadukan dengan magnitudo lensa M_L(D_L), keduanya membentuk dua persamaan independen yang berpotongan tepat di nilai unik (M_L, D_L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem simulasi RGES Roman, kombinasi pemisahan citra pasca-kejadian dan metode paralaks menghasilkan pengukuran massa serta jarak planet dingin yang saling konsisten pada level ~1 sigma. Latihan: bila mu_rel terukur 5,0 mas/yr pada AO 8 tahun pasca-kejadian dan t_E = 36,5 hari, hitung theta_E dalam mas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila bintang lensa adalah benda gelap sepenuhnya (planet bebas atau lubang hitam terisolasi tanpa emisi inframerah).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari Bab 4.E dan Bab 5.D. Sumber: Terry, S. K. et al. (2025), arXiv:2510.13974, https://arxiv.org/abs/2510.13974.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim berhasil mengukur fluks lensa apabila ada bintang latar ketiga berjarak <50 mas yang menyamar sebagai kelebihan cahaya.</p>

  </details>

  <details>
  <summary><h3>E. Kerangka Inferensi Bayesian Gabungan Lintas Data</h3></summary>

  <p><strong>Catatan:</strong> Bagaimana menyatukan data heterogen (fotometri, spektrum, sudut pindai, residu waktu) secara konsisten secara statistik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan fungsi *joint log-likelihood* untuk penggabungan dua atau lebih himpunan data berbeda dengan parameter *jitter* masing-masing.</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan likelihood independen: ln L_total = ln L_transit + ln L_RV + ln L_astro + ln L_DI; perlakuan bobot sistematis (*jitter* term) agar himpunan data berjumlah ribuan titik (mis. TESS) tidak menenggelamkan data penting berjumlah sedikit (mis. astrometri DI); penggunaan *prior* fisik bersama (M_*, R_*, varpi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi log-likelihood gabungan; *hyperparameter jitter*; MCMC / *nested sampling*; posterior bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ln L_total(Theta) = sum_k [-0,5 sum_i ((y_{k,i} - f_k(t_{k,i}; Theta))^2 / (sigma_{k,i}^2 + sigma_{jit,k}^2) + ln(2 pi (sigma_{k,i}^2 + sigma_{jit,k}^2)))]. Seluruh data berbagi satu vektor parameter fisik orbit bersama Theta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menggabungkan 100 titik RV (galat 1 m/s) dengan 6 titik astrometri relatif GRAVITY (galat 0,05 mas), penggunaan suku varians total (termasuk *jitter*) memastikan kedua tipe data berkontribusi sebanding pada batas parameter orbit. Latihan: sebutkan dampak buruk jika *error bar* satu instrumen dikecilkan secara tidak realistis dalam *joint fit*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan teorema Bayes atau algoritma *Hamiltonian Monte Carlo* secara pemrograman statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pemodelan numerik dari Bab 8.A, 10.C, dan 14.D. Sumber: Brandt, T. D. et al. (2021), orvara: An Efficient Code to Fit Orbits using Radial Velocity, Absolute, and/or Relative Astrometry, AJ 162, 186.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencocokkan satu dataset terlebih dahulu lalu memasukkan hasilnya sebagai nilai konstan tanpa merambatkan ketidakpastian (korelasi antar-parameter hilang).</p>

  </details>

  <details>
  <summary><h3>F. Arsitektur Observasi Lintas Gelombang untuk Karakterisasi Penuh</h3></summary>

  <p><strong>Catatan:</strong> Menyusun rantai observasi dari penemuan awal hingga pengukuran komposisi atmosfer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang urutan langkah observasi multi-instrumen lintas gelombang untuk mengubah kandidat planet baru menjadi sistem terkarakterisasi penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1: Penemuan awal (Transit/RV/Gaia/Mikrolensing/DI); Tahap 2: Konfirmasi dan eliminasi positif palsu (AO/speckle imaging, gerak diri bersama, RV tindak lanjut); Tahap 3: Pengukuran massa &amp; jari-jari presisi (TTV/RV/Astrometri); Tahap 4: Karakterisasi atmosfer (spektroskopi transmisi/emisi JWST atau spektroskopi DI resolusi tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja penemuan–konfirmasi–karakterisasi; *target prioritization*; anggaran foton atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penjadwalan rantai: verifikasi bahwa metrik prioritas target (seperti *Transmission Spectroscopy Metric* TSM untuk transit atau SNR kontras untuk DI) terhitung akurat menggunakan massa dan jari-jari hasil tahap 3 sebelum mengajukan waktu teleskop mahal tahap 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: banyak planet raksasa berjarak menengah akan ditemukan oleh Gaia DR4 (Tahap 1), dikonfirmasi serta diperketat orbitnya dengan RV darat (Tahap 2–3), lalu difoto langsung dan diambil spektrum atmosfernya oleh Roman CGI atau ELT (Tahap 4). Latihan: rancang alur 4 tahap untuk kandidat planet ber-periode 4 tahun sekitar bintang F berjarak 15 pc.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik spesifik *Emission Spectroscopy Metric* (ESM) sekunder transit secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju sintesis sistem nyata pada Bab 18. Sumber: Kempton, E. M.-R. et al. (2018), PASP 130, 114401; Perryman, M. (2018), Cambridge Univ. Press.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta waktu spektroskopi atmosfer mahal di JWST sebelum memastikan massa planet dan kepastian ketiadaan bintang pendamping tak teruraikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Sistem Multi-Metode Nyata, dan Peta Jalan Misi Masa Depan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengulas studi kasus nyata keberhasilan multi-metode serta meninjau teknologi generasi berikutnya (Roman, ELT, dan HWO) beserta pertanyaan terbuka utama.</p>

  <details>
  <summary><h3>A. Studi Kasus Terpadu: Sistem beta Pictoris b dan c</h3></summary>

  <p><strong>Catatan:</strong> Salah satu sistem planet muda paling lengkap yang terkarakterisasi lintas tiga metode.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana gabungan Direct Imaging (VLT/SPHERE, VLTI/GRAVITY), RV (HARPS), dan Astrometri (Hipparcos–Gaia) mengunci massa dinamis dan arsitektur kedua planet.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan beta Pictoris b melalui pencitraan langsung (Lagrange et al. 2009/2010) di ~9 AU; penemuan planet dalam beta Pictoris c (~2,7 AU) melalui RV (Lagrange et al. 2019) lalu terkonfirmasi lewat interferometri GRAVITY; kalibrasi massa dinamis beta Pic b (~9–11 M_Jup) dan c (~8 M_Jup) memvalidasi model evolusi termal muda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Astrometri interferometri (GRAVITY); interaksi planet–cakram puing; koplanaritas orbit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis terpadu: lakukan *joint fit* dari data posisi relatif (SPHERE+GRAVITY), deret RV 10+ tahun (HARPS), dan percepatan absolut bintang (HGCA) guna menghasilkan posterior massa dinamis kedua planet secara simultan tanpa mengandalkan asumsi model pendinginan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengukuran interferometri GRAVITY pada beta Pic c berhasil memisahkan orbitnya hanya pada jarak sudut ~130 mas di dekat bintang terang, membuktikan sinergi kuat antara deteksi tidak langsung (RV) yang memprediksi posisi dan instrumen langsung yang mengonfirmasi fotonnya. Latihan: sebutkan perbedaan jarak orbit dan periode antara beta Pic b dan beta Pic c.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena jatuhnya eksokomet (*falling evaporating bodies*) di sekitar beta Pictoris secara spektroskopis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti empiris utama dari seluruh konsep sinergi Bab 17.B–C. Sumber: Lagrange, A.-M. et al. (2019), Nature Astronomy 3, 1135; Nowak, M. et al. (2020), A&amp;A 642, L2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira beta Pictoris c ditemukan pertama kali melalui pencitraan langsung seperti planet b.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus Terpadu: Sistem TRAPPIST-1 (Transit + TTV)</h3></summary>

  <p><strong>Catatan:</strong> Puncak pencapaian metode Transit + TTV untuk memetakan tujuh planet batuan sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kombinasi ribuan jam fotometri transit (Spitzer, Kepler, TESS, JWST) dan pemodelan fotodinamik TTV menghasilkan kepadatan planet batuan dengan akurasi terbaik di luar tata surya.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh planet b–h di sekitar katai ultradingin M8V; rantai resonansi Laplace-like yang menjaga stabilitas orbit dan memperkuat TTV; akurasi massa ~2–5% dan kerapatan curah seragam sedikit di bawah Bumi; fondasi penentuan ada/tidaknya atmosfer sekunder di JWST.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai resonansi tiga benda; pemodelan fotodinamik N-benda; komposisi curah batuan vs air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Melalui integrasi 7 planet simultan dalam model fotodinamik, setiap transit mengikat fase, waktu tengah, dan durasi secara serentak, memotong degenerasi massa–eksentrisitas yang biasanya terjadi pada pasangan dua planet tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengukuran TTV presisi tinggi Agol et al. (2021) menyimpulkan seluruh tujuh planet TRAPPIST-1 memiliki kerapatan yang sangat konsisten satu sama lain (kemungkinan rasio Fe/Si sedikit lebih rendah dari Bumi atau mengandung beberapa persen fraksi air). Latihan: jelaskan mengapa metode RV optik sangat sulit mencapai akurasi massa yang sama pada TRAPPIST-1 (V ≈ 18,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hasil akhir perdebatan keberadaan atmosfer tiap planet individual di JWST di luar peran TTV sebagai fondasi massa.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan pembahasan TTV dari Bab 7–8 dan menunjukkan kekuatan sinergi Bab 17.A. Sumber: Agol, E. et al. (2021), Refining the Transit-timing and Photometric Analysis of TRAPPIST-1, Planetary Science Journal 2, 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rendahnya densitas TRAPPIST-1 dibandingkan Bumi otomatis berarti seluruh planet memiliki lautan global tebal tanpa memperhitungkan kemungkinan inti besi lebih kecil.</p>

  </details>

  <details>
  <summary><h3>C. Peran JWST dan Roman Coronagraph Instrument (CGI)</h3></summary>

  <p><strong>Catatan:</strong> Transisi era observasi inframerah tengah ruang angkasa dan demonstrasi kontras ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran ilmiah spesifik JWST (NIRCam/MIRI) dan demonstrasi teknologi *Roman Coronagraph Instrument* (CGI) dalam membuka rezim planet dingin dan cahaya pantulan.</p>
  <h4>Poin bahasan</h4>
  <p>JWST: spektroskopi atmosfer planet muda dan pencitraan raksasa dingin (3–15 μm); Roman CGI: *active wavefront control* pertama dengan dua cermin deformable berkecepatan tinggi di ruang angkasa untuk menguji kontras ~10^(-8)–10^(-9) pada planet raksasa cahaya pantulan (sekitar 47 Uma / Epsilon Eridani).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Active wavefront control di ruang angkasa; kontras 10^(-8)–10^(-9) cahaya pantulan; *Hybrid Lyot* dan *Shaped Pupil Coronagraph* di Roman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbaikan kontras dari ~10^(-6) (JWST/SPHERE) ke ~10^(-9) (Roman CGI) mewakili penurunan 1.000 kali lipat batas kebocoran cahaya bintang, yang secara resmi memindahkan pencitraan langsung dari rezim 'emisi termal muda' menuju 'cahaya pantulan dewasa'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Roman membawa dua instrumen pelengkap luar biasa sekaligus: Wide Field Instrument (WFI) untuk sensus mikrolensing GBTDS (Bab 5.D) dan CGI sebagai jembatan teknologi wajib sebelum misi pemburu analog Bumi. Latihan: sebutkan perbedaan tujuan sains antara WFI dan CGI pada teleskop Roman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jadwal teknis pengamatan *Guest Observer* Roman secara administratif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari Bab 5.D (Roman GBTDS) dan Bab 13.E (JWST). Sumber: STScI Roman User Documentation (2026); Kasdin, N. J. et al. (2020), Proc. SPIE 11443.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Roman CGI dirancang untuk langsung menemukan dan mengukur spektrum lusinan Bumi kembar; ia adalah demonstrator teknologi untuk planet seukuran Jupiter/Neptunus cahaya pantulan.</p>

  </details>

  <details>
  <summary><h3>D. Era ELT (39 m) dan Habitable Worlds Observatory (HWO)</h3></summary>

  <p><strong>Catatan:</strong> Menuju pencitraan langsung dan spektroskopi planet berbatu zona laik huni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana ukuran bukaan raksasa ELT (darat) dan stabilitas kontras ekstrem 10^(-10) HWO (ruang angkasa) melengkapi satu sama lain pada dekade 2030–2040.</p>
  <h4>Poin bahasan</h4>
  <p>Teleskop raksasa darat (ELT 39 m, TMT 30 m, GMT 25 m): lambda/D sangat kecil (~8,5 mas di pita H), kuat untuk planet berbatu dekat bintang katai M terdekat (mis. Proxima Cen b di ~37 mas); Habitable Worlds Observatory (HWO, ~6 m ruang angkasa): dirancang khusus mencapai kontras 10^(-10) di panjang gelombang optik/UV/NIR untuk ~25 analog Bumi sekitar bintang mirip Matahari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi sudut ELT (~8,5 mas pada 1,6 μm); kontras target HWO (10^(-10)); zona laik huni (*habitable zone*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bintang mirip Matahari di 10 pc, analog Bumi di 1 AU berjarak sudut 100 mas dan ber-kontras pantulan ~1,6×10^(-10). Pada HWO (D = 6 m, lambda = 0,5 μm), lambda/D ≈ 17 mas sehingga 1 AU terletak sangat nyaman pada ~5,8 lambda/D (jauh di luar IWA 3 lambda/D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun ELT memiliki bukaan 6,5 kali lebih lebar dari HWO sehingga resolusinya jauh lebih tajam, stabilitas termal dan ketiadaan atmosfer Bumi menjadikan HWO satu-satunya cara praktis untuk mendeteksi analog Bumi di sekitar bintang tipe G dalam cahaya pantulan optik. Latihan: hitung posisi dalam satuan lambda/D untuk Proxima Cen b (separasi ~37 mas) pada ELT 39 m di pita H (1,6 μm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembiayaan rekayasa atau arsitektur cermin tersegmentasi ultra-stabil secara mekanik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dari perbandingan darat vs ruang angkasa Bab 11.E. Sumber: National Academies of Sciences, Engineering, and Medicine (2021), Pathways to Discovery in Astronomy and Astrophysics for the 2020s (Astro2020 Decadal Survey).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teleskop darat 39 m dapat menggantikan misi ruang angkasa HWO sepenuhnya untuk analog Bumi sekitar bintang mirip Matahari.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan Terbuka dan Agenda Riset Dekade Mendatang</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan peta kesenjangan pengetahuan yang menjadi alasan terus berkembangnya metode pelengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan lima pertanyaan terbuka utama di bidang deteksi dan karakterisasi eksoplanet yang bergantung pada mikrolensing, timing/TTV, astrometri, dan pencitraan langsung.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Berapa kelimpahan sejati planet bebas (*free-floating*) bermassa Bumi hingga Mars? (2) Seberapa umum sistem mirip Tata Surya (planet batuan dalam + Jupiter dingin di luar)? (3) Bagaimana sejarah entropi awal *hot-start* vs *cold-start* bagi seluruh rentang massa raksasa? (4) Apakah eksomoon dapat dikonfirmasi secara tak terbantahkan lewat TTV/TDV atau astrometri? (5) Bagaimana menyinkronkan target pra-seleksi Gaia/RV untuk spektroskopi HWO/ELT?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan empiris; konfirmasi lintas metode; evolusi arsitektur sistem planet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan riset: kaitkan setiap pertanyaan terbuka dengan (a) metode utama yang diperlukan, (b) instrumen yang akan menyediakan data dalam 10–15 tahun mendatang, dan (c) kriteria falsifikasi atau konfirmasi terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan 'seberapa umum Jupiter sejati pada 5 AU di sekitar bintang mirip Matahari' belum terjawab penuh karena batas waktu survei RV dan celah jarak Kepler; jawaban tegas akan muncul serentak dari gabungan Gaia DR4 (d < 100 pc) dan Roman GBTDS (d ~ 4 kpc). Latihan: pilih satu dari lima pertanyaan terbuka di atas lalu susun rencana observasi gabungan dua metode untuk menjawabnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan sintesis penutup tanpa memperkenalkan penurunan matematis baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke buku-buku lanjutan mengenai pembentukan planet, dinamika, dan atmosfer eksoplanet di rumpun ini (Buku 21–24). Sumber: Winn, J. N., &amp; Fabrycky, D. C. (2015), ARA&amp;A 53, 409–447; Astro2020 Decadal Survey (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup kajian metode deteksi dengan anggapan bahwa survei transit Kepler/TESS sudah menyelesaikan sebagian besar pertanyaan arsitektur planet.</p>

  </details>

</details>

<h2>Daftar Pustaka dan Sumber Primer</h2>
<ol>
  <li>Agol, E., Steffen, J., Sari, R., &amp; Clarkson, W. (2005). On detecting terrestrial planets with timing of giant planet transits. <em>MNRAS</em>, 359, 567–579.</li>
  <li>Agol, E., Dorn, C., Grimm, S. L., et al. (2021). Refining the Transit-timing and Photometric Analysis of TRAPPIST-1: Masses, Radii, Densities, Dynamics, and Ephemerides. <em>The Planetary Science Journal</em>, 2(1), 1.</li>
  <li>Ballard, S., Fabrycky, D., Fressin, F., et al. (2011). The Kepler-19 System: A Transiting 2.2 R_Earth Planet and a Second Planet Detected via Transit Timing Variations. <em>ApJ</em>, 743, 200.</li>
  <li>Baraffe, I., Chabrier, G., Barman, T. S., Allard, F., &amp; Hauschildt, P. H. (2003). Evolutionary models for cool brown dwarfs and extrasolar giant planets. <em>A&amp;A</em>, 402, 701–712.</li>
  <li>Batista, V., Gould, A., Dieters, S., et al. (2011). MOA-2009-BLG-387Lb: A Massive Planet Orbiting an M Dwarf. <em>A&amp;A</em>, 529, A102.</li>
  <li>Bowler, B. P. (2016). Imaging Extrasolar Giant Planets. <em>PASP</em>, 128, 102001.</li>
  <li>Brandt, T. D. (2021). The Hipparcos-Gaia Catalog of Accelerations: Gaia EDR3 Edition. <em>ApJS</em>, 254, 42.</li>
  <li>Brandt, T. D., Dupuy, T. J., Li, Y., et al. (2021). orvara: An Efficient Code to Fit Orbits using Radial Velocity, Absolute, and/or Relative Astrometry. <em>AJ</em>, 162, 186.</li>
  <li>Chauvin, G., Lagrange, A.-M., Dumas, C., et al. (2005). Giant planet companion to 2MASSW J1207334-393254. <em>A&amp;A</em>, 438, L25–L28.</li>
  <li>Deck, K. M., Agol, E., Holman, M. J., &amp; Nesvorný, D. (2014). TTVFast: An Efficient and Accurate Code for Transit Timing Inversion Problems. <em>ApJ</em>, 787, 132.</li>
  <li>Deck, K. M., &amp; Agol, E. (2015). Measurement of Planet Masses with Transit Timing Variations Due to Synodic Chopping. <em>ApJ</em>, 802, 116.</li>
  <li>Fabrycky, D. C., &amp; Agol, E. (2025). Transit Timing and Duration Variations for the Discovery and Characterization of Exoplanets. https://britastro.org/wp-content/uploads/2022/11/Fabrycky_Agol_TTVs_2025.pdf</li>
  <li>Galicher, R., &amp; Mazoyer, J. (2023). Imaging exoplanets with coronagraphic instruments. <em>Comptes Rendus. Physique</em>, 24(S2), 69–113. https://doi.org/10.5802/crphys.133</li>
  <li>Gaudi, B. S. (2012). Microlensing Surveys for Exoplanets. <em>ARA&amp;A</em>, 50, 411–453. https://arxiv.org/abs/1002.0332</li>
  <li>Gaudi, B. S., Bennett, D. P., Udalski, A., et al. (2008). Discovery of a Jupiter/Saturn Analog with Gravitational Microlensing. <em>Science</em>, 319, 927–930.</li>
  <li>Gould, A. (2014). Exoplanet microlensing. Cambridge University Press. https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/5D4712F83723C7F1E33763C3332753F9/9781139940306c2_p31-50_CBO.pdf/exoplanet-microlensing.pdf</li>
  <li>Gould, A., &amp; Loeb, A. (1992). Discovering planetary systems through gravitational microlenses. <em>ApJ</em>, 396, 104–114.</li>
  <li>Holman, M. J., Fabrycky, D. C., Ragozzine, D., et al. (2010). Kepler-9: A System of Multiple Planets Transiting a Sun-Like Star, Confirmed by Timing Variations. <em>Science</em>, 330, 51.</li>
  <li>Lagrange, A.-M., Gratadour, D., Chauvin, G., et al. (2009). A probable giant planet imaged in the β Pictoris disk. <em>A&amp;A</em>, 493, L21–L25.</li>
  <li>Lagrange, A.-M., Bonnefoy, M., Chauvin, G., et al. (2010). A Giant Planet Imaged in the Disk of the Young Star β Pictoris. <em>Science</em>, 329, 57–59.</li>
  <li>Lagrange, A.-M., Meunier, N., Rubini, P., et al. (2019). Evidence for an additional planet in the β Pictoris system. <em>Nature Astronomy</em>, 3, 1135–1142.</li>
  <li>Lithwick, Y., Xie, J., &amp; Wu, Y. (2012). Extracting Planet Mass and Eccentricity from TTV Data. <em>ApJ</em>, 761, 122.</li>
  <li>Mao, S., &amp; Paczyński, B. (1991). Gravitational microlensing by double stars and planetary systems. <em>ApJ</em>, 374, L37–L40.</li>
  <li>Marois, C., Lafrenière, D., Doyon, R., Macintosh, B., &amp; Nadeau, D. (2006). Angular Differential Imaging: A Powerful High-Contrast Imaging Technique. <em>ApJ</em>, 641, 556–564.</li>
  <li>Marois, C., Zuckerman, B., Konopacky, Q. M., Macintosh, B., &amp; Barman, T. (2010). Images of a fourth planet orbiting HR 8799. <em>Nature</em>, 468, 1080–1083.</li>
  <li>Mawet, D., Milli, J., Wahhaj, Z., et al. (2014). Fundamental Limitations of High Contrast Imaging Set by Small Sample Statistics. <em>ApJ</em>, 792, 97.</li>
  <li>National Academies of Sciences, Engineering, and Medicine (2021). Pathways to Discovery in Astronomy and Astrophysics for the 2020s (Astro2020).</li>
  <li>Nesvorný, D., Kipping, D. M., Buchhave, L. A., et al. (2012). The Detection and Characterization of a Nontransiting Planet by Transit Timing Variations. <em>Science</em>, 336, 1133–1136.</li>
  <li>Nielsen, E. L., De Rosa, R. J., Macintosh, B., et al. (2019). The Gemini Planet Imager Exoplanet Survey: Giant Planet and Brown Dwarf Demographics from 10 to 100 AU. <em>AJ</em>, 158, 13.</li>
  <li>Oppenheimer, B. R., &amp; Hinkley, S. (2009). High-Contrast Observations in Optical and Infrared Astronomy. <em>ARA&amp;A</em>, 47, 253–289.</li>
  <li>Perryman, M., Hartman, J., Bakos, G. Á., &amp; Lindegren, L. (2014). Astrometric Exoplanet Detection with Gaia. <em>ApJ</em>, 797, 14.</li>
  <li>Perryman, M. (2018). <em>The Exoplanet Handbook</em> (edisi ke-2). Cambridge University Press.</li>
  <li>Sahlmann, J., Delisle, J.-B., et al. (2026). Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery. https://www.themoonlight.io/en/review/gaia-data-release-4-astrometric-orbit-determination-for-exoplanet-discovery</li>
  <li>STScI Roman User Documentation (2026). Galactic Bulge Time-Domain Survey. https://roman-docs.stsci.edu/roman-community-defined-surveys/galactic-bulge-time-domain-survey</li>
  <li>Suzuki, D., Bennett, D. P., Sumi, T., et al. (2016). The Exoplanet Mass-ratio Function from the MOA-II Survey. <em>ApJ</em>, 833, 145.</li>
  <li>Terry, S. K., et al. (2025). Predictions of the Nancy Grace Roman Space Telescope Galactic Exoplanet Survey. IV. Lens Mass and Distance Measurements. https://arxiv.org/abs/2510.13974</li>
  <li>Winn, J. N., &amp; Fabrycky, D. C. (2015). The Occurrence and Architecture of Exoplanetary Systems. <em>ARA&amp;A</em>, 53, 409–447.</li>
  <li>Wolszczan, A., &amp; Frail, D. A. (1992). A planetary system around the millisecond pulsar PSR1257+12. <em>Nature</em>, 355, 145–147.</li>
  <li>Wolszczan, A., Doroshenko, O., Konacki, M., et al. (2000). Timing Observations of Four Millisecond Pulsars with the Arecibo and Effelsberg Radio Telescopes. <em>ApJ</em>, 528, 907–912.</li>
</ol>
