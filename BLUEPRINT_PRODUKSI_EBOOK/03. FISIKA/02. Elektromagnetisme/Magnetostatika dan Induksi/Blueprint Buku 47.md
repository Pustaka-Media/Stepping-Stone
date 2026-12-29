<h1>Studi Kasus Magnetostatika: Merancang Motor Listrik Sederhana</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 02. Elektromagnetisme<br>
<strong>Rumpun:</strong> Magnetostatika dan Induksi<br>
<strong>Identitas Buku:</strong> No. 102 — <em>Blueprint Buku 47.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Studi integrasi: dari gaya Lorentz ke torsi; segmen aktif dan ujung kumparan; momen dipol magnetik; hukum Biot–Savart dan Ampere; desain kumparan dan komutator; dinamika rotasi dan momen inersia; medan magnet stator dan inti besi laminasi; GGL balik (back-EMF) dan kesetaraan <em>k_t = k_e</em>; kurva kecepatan–torsi dan penyesuaian gearbox; efisiensi dan rugi energi; panduan purwarupa motor DC sederhana; troubleshooting; studi kasus pengangkat beban; serta ringkasan cabang Magnetostatika. TIDAK membahas desain motor industri 3-fasa/kontrol elektronika daya lengkap (bidang <em>04 KELISTRIKAN</em>), dan TIDAK membahas elektrostatika (milik rumpun <em>Elektrostatika</em> pada cabang ini).</p>

<p><strong>Sumber Primer &amp; Akademik Utama:</strong> Griffiths, D. J. (2017), <em>Introduction to Electrodynamics</em>, 4th ed., Cambridge University Press (<a href="https://www.ifsc.usp.br/~strontium/Publication/Scripts/ElectroDynamicsScript.pdf">Referensi Kuliah</a>); Tong, D. (2015), <em>Lectures on Electromagnetism</em>, DAMTP University of Cambridge (<a href="https://www.damtp.cam.ac.uk/user/tong/em/em.pdf">DAMTP Cambridge PDF</a>); NIST CODATA 2022, <em>Fundamental Physical Constants</em> (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">NIST SP 961 PDF</a>).</p>

<details>
<summary><h2>Bab 1: Peta Integrasi Magnetostatika pada Motor Listrik Sederhana</h2></summary>
<p><strong>Catatan:</strong> Menempatkan motor DC sederhana sebagai sintesis nyata gaya Lorentz, momen dipol magnetik, induksi Faraday, dan hukum kekekalan energi.</p>
  <details>
  <summary><h3>A. Anatomi Dasar Motor Listrik Arus Searah (DC)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal komponen fisik minimal yang membentuk pengubah energi listrik menjadi gerak putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi stator, rotor (armatur), lilitan (coil), sikat, dan komutator belah.</p>
  <h4>Poin bahasan</h4><p>Stator penghasil medan B tetap; rotor berarus I yang berputar; sikat penghubung sumber DC; komutator cincin belah pembalik arah arus tiap setengah putaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Stator (magnet diam); Rotor/Armatur (kumparan berputar); Komutator (sakelar mekanis sinkron).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri jalur arus dari kutub positif baterai → sikat A → belahan komutator → kumparan rotor → belahan komutator seberang → sikat B → kutub negatif. 2. Identifikasi sisi kumparan yang memotong garis medan magnet secara tegak lurus. 3. Tentukan arah putaran menggunakan kaidah tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor mainan 3 V memakai dua magnet ferit lengkung (stator) dan jangkar kawat tembaga berinti besi berlapis (rotor). Latihan: komponen mana yang mencegah kumparan berbalik arah setiap 180 derajat? (Kunci: komutator cincin belah yang membalik arah arus tiap setengah putaran). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mesin industri 3-fasa atau belitan terdistribusi kompleks (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju mekanisme gaya Lorentz pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira kutub magnet permanen stator ikut berputar bersama rotor.</p>
  </details>
  <details>
  <summary><h3>B. Jalur Perubahan Energi: Listrik → Magnetik → Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri transformasi energi serta kerugian panas dan gesekan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan neraca daya sederhana P_listrik = P_mekanik + P_rugi pada motor DC.</p>
  <h4>Poin bahasan</h4><p>Daya masukan V·I; daya rugi Joule I^2·R; gaya gerak listrik balik (back-EMF) E_b; daya mekanik P_m = E_b·I = tau·omega.</p>
  <h4>Definisi &amp; notasi</h4><p>P_in = V·I (watt); P_Cu = I^2·R (watt); P_m = tau·omega (watt); eta = P_out / P_in × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tegangan terminal V, arus I, dan hambatan kumparan R. 2. Hitung rugi tembaga P_Cu = I^2·R. 3. Estimasi daya elektromagnetik yang dikonversi menjadi mekanik P_m = V·I - I^2·R = E_b·I. 4. Kurangi rugi gesekan bantalan dan hambatan udara untuk memperoleh daya poros bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor DC 6 V menarik arus 0,5 A (P_in = 3,0 W) dengan hambatan kumparan R = 4 ohm. Rugi Joule I^2·R = 1,0 W, sehingga daya elektromagnetik ke mekanik adalah 2,0 W (efisiensi konversi listrik-ke-mekanik ≈ 66,7%). Latihan: ke mana sebagian besar energi berubah saat poros motor ditahan diam (stall)? (Kunci: hampir seluruhnya menjadi panas Joule I^2·R di kumparan karena back-EMF nol). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Efek rugi inti besi (histeresis dan arus eddy) hanya dibahas kualitatif pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya mekanik dengan analisis beban dan efisiensi pada Bab 11–14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh daya baterai V·I berubah 100% menjadi energi putar.</p>
  </details>
  <details>
  <summary><h3>C. Besaran Pokok SI dan Satuan dalam Analisis Motor</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan satuan SI agar seluruh perhitungan gaya, torsi, fluks, dan daya konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi satuan praktis (rpm, mN·m, gauss, mT) ke satuan baku SI.</p>
  <h4>Poin bahasan</h4><p>Medan magnet B (tesla, T = N/(A·m) = Wb/m^2); fluks Phi (weber, Wb); arus I (ampere, A); torsi tau (N·m); kecepatan sudut omega (rad/s).</p>
  <h4>Definisi &amp; notasi</h4><p>1 T = 10^4 gauss; omega = (2·pi·N_rpm) / 60 (rad/s); 1 N·m = 1000 mN·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap angka masukan sebelum dimasukkan ke rumus torsi atau GGL balik. 2. Konversikan kecepatan dari rpm ke rad/s menggunakan omega = 2·pi·N/60. 3. Konversikan medan magnet dari gauss atau mT ke tesla (T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: putaran motor 1.200 rpm setara dengan omega = (2 × 3,1416 × 1.200) / 60 = 125,66 rad/s; medan 2.500 gauss setara 0,25 T. Latihan: konversikan torsi 50 mN·m dan putaran 600 rpm ke daya mekanik dalam watt. (Kunci: omega = 62,83 rad/s; P = 0,050 × 62,83 = 3,14 W). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Notasi vektor medan H dan magnetisasi M dalam sistem CGS/Gaussian tidak digunakan di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi konvensi satuan yang berlaku sepanjang Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan torsi (N·m) langsung dengan putaran dalam rpm tanpa mengonversi ke rad/s.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Studi Kasus Magnetostatika vs Elektrostatika</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas antara buku ini, rumpun Elektrostatika, dan rekayasa mesin listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bahasan fisika magnetostatika terapan dari desain motor industri 04 KELISTRIKAN.</p>
  <h4>Poin bahasan</h4><p>Fokus di sini: model gaya Lorentz, torsi kawat &amp; dipol, medan stator ideal, komutasi dasar, back-EMF, dan efisiensi konseptual. Di luar cakupan: elektrostatika, kapasitansi, belitan AC/BLDC kompleks, dan termal industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan batas disiplin: Fisika (03) vs Kelistrikan (04).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan buku ini untuk memahami 'mengapa motor berputar' dari hukum dasar fisika. 2. Untuk pemilihan driver elektronik, inverter, atau desain slot-pole industri, rujuk bidang 04 KELISTRIKAN.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung torsi satu loop kawat persegi 5 × 4 cm dalam medan 0,2 T termasuk cakupan studi kasus ini, sedangkan merancang pengendali PID motor industri masuk bidang 04 KELISTRIKAN. Latihan: mengapa rumpun Elektrostatika tidak dibahas di buku ini? (Kunci: karena sudah menjadi topik khusus rumpun Elektrostatika pada cabang Elektromagnetisme). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas tegas tanpa pengulangan lintas rumpun maupun lintas bidang.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman lingkup pada seluruh bab.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perhitungan ideal satu loop kawat sudah siap dijadikan gambar kerja pabrik motor industri.</p>
  </details>
  <details>
  <summary><h3>E. Peta Urutan Belajar: Dari Kawat Lurus ke Motor Utuh</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur logis 18 bab dari gaya pada muatan tunggal hingga evaluasi efisiensi dan proyek purwarupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan prasyarat hukum Lorentz, Biot–Savart, Ampere, dan Faraday ke model motor DC.</p>
  <h4>Poin bahasan</h4><p>Bab 1–3 (Gaya Lorentz &amp; kawat berarus); Bab 4–6 (Torsi, dipol, &amp; geometri coil); Bab 7–8 (Komutator &amp; dinamika putaran); Bab 9–10 (Medan stator &amp; inti magnetik); Bab 11–13 (Back-EMF, kecepatan, &amp; beban); Bab 14–18 (Efisiensi, purwarupa, batas model, studi kasus, &amp; sintesis).</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur berjenjang: hukum dasar → torsi → komutasi → medan stator → beban &amp; efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami satu hukum fisik sebelum menggabungkannya pada bab berikutnya. 2. Catat konstanta motor k_t dan k_e sebagai penghubung antara bagian elektromagnetik dan mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa memahami mengapa arus harus dibalik di posisi vertikal (Bab 7), pembaca tidak dapat menjelaskan mengapa torsi rata-rata satu loop bernilai positif terus-menerus. Latihan: hukum fisika mana yang menghasilkan gaya balik listrik (back-EMF) saat rotor berputar? (Kunci: hukum induksi Faraday). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Prasyarat matematika meliputi perkalian silang vektor dan kalkulus dasar satu variabel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 dengan penurunan gaya Lorentz Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke rumus karakteristik kecepatan-torsi tanpa mengerti asal gaya Lorentz dan back-EMF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dari Gaya Lorentz ke Gaya pada Kawat Berarus</h2></summary>
<p><strong>Catatan:</strong> Menurunkan gaya magnetik pada penghantar berarus dari jumlah gaya Lorentz pada pembawa muatan bergerak.</p>
  <details>
  <summary><h3>A. Hukum Gaya Lorentz pada Muatan Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memulai dari persamaan dasar interaksi muatan listrik terhadap medan listrik dan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah gaya magnetik pada muatan q yang bergerak dengan kecepatan v di medan B.</p>
  <h4>Poin bahasan</h4><p>Rumus vektor F = q(E + v × B); sifat gaya magnetik selalu tegak lurus v sehingga tidak melakukan usaha langsung terhadap muatan bebas; makna sudut theta antara v dan B.</p>
  <h4>Definisi &amp; notasi</h4><p>F_B = q·v × B; besarnya |F_B| = |q|·v·B·sin(theta) (newton, N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tanda muatan q dan arah vektor kecepatan v serta medan magnet B. 2. Hitung perkalian silang v × B memakai kaidah tangan kanan (ibu jari v, telunjuk B, jari tengah atau telapak arah gaya). 3. Bila q negatif (elektron), balikkan arah gaya 180 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan q = +1,60 × 10^-19 C bergerak v = 2,0 × 10^6 m/s tegak lurus medan B = 0,50 T. Maka F_B = 1,60 × 10^-19 × 2,0 × 10^6 × 0,50 = 1,60 × 10^-13 N. Latihan: berapa gaya magnetik jika muatan bergerak sejajar dengan garis medan B? (Kunci: 0 N karena sin(0°) = 0). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi relativistik kecepatan mendekati cahaya c.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi gaya pada kawat berarus pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa medan magnet dapat mempercepat laju (energi kinetik) muatan bebas secara langsung.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Gaya pada Kawat Lurus Berarus (F = I·L × B)</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan gaya Lorentz pada seluruh pembawa muatan bebas di dalam segmen kawat lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah gaya pada segmen kawat berarus di dalam medan magnet seragam.</p>
  <h4>Poin bahasan</h4><p>Kerapatan muatan pembawa n·q; kecepatan hanyut (drift velocity) v_d; hubungan arus I = n·q·A·v_d; substitusi volume kawat A·L menghasilkan F = I·L × B.</p>
  <h4>Definisi &amp; notasi</h4><p>F = I·L × B; besarnya F = I·L·B·sin(theta); L vektor panjang searah arus konvensional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan panjang segmen L berada seluruhnya di dalam medan B seragam. 2. Tentukan sudut theta antara arah arus I dan arah medan B. 3. Hitung F = I·L·B·sin(theta) dan tentukan arahnya dengan kaidah tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat lurus sepanjang L = 0,10 m membawa arus I = 2,0 A tegak lurus medan B = 0,40 T. Gaya magnetiknya adalah F = 2,0 × 0,10 × 0,40 = 0,080 N (80 mN). Latihan: jika sudut kawat terhadap medan diubah menjadi 30 derajat, berapa gaya baru? (Kunci: 0,080 × sin(30°) = 0,040 N). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan B seragam dan kawat lurus kaku; kawat melengkung dihitung dengan integral dF = I·dl × B (Subbab D).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mikroskopik elektron (Subbab A) ke rekayasa rotor motor.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kawat yang bergerak tegak lurus terhadap B tidak membutuhkan energi listrik dari sumber untuk mempertahankan arusnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Gaya Magnetik Tidak Melakukan Usaha, Namun Motor Tetap Berputar?</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan paradoks klasik Griffiths mengenai siapa penyedia kerja mekanik pada kawat berarus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran sumber tegangan (baterai) dalam memasok energi mekanik ketika kawat bergerak memotong medan magnet.</p>
  <h4>Poin bahasan</h4><p>Total gaya pada muatan di kawat bergerak adalah tegak lurus gerak total sehingga kerja magnetik murni tetap nol; komponen gaya sejajar kawat melawan arus (motional EMF) sehingga baterai harus melakukan kerja sebesar W = I·B·L·v·dt.</p>
  <h4>Definisi &amp; notasi</h4><p>Usaha mekanik kawat: dW_m = F·dx = I·L·B·v·dt; kerja listrik baterai melawan GGL gerak: dW_e = (B·L·v)·I·dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan kecepatan elektron menjadi kecepatan hanyut sepanjang kawat (v_d) dan kecepatan gerak kawat (v). 2. Perlihatkan komponen gaya magnetik melawan arus v_d (sumber back-EMF). 3. Tunjukkan bahwa daya listrik I·epsilon sama persis dengan daya mekanik F·v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat 0,10 m berarus 2,0 A dalam medan 0,40 T (F = 0,080 N) bergerak 0,50 m/s searah gaya. Daya mekaniknya 0,080 × 0,50 = 0,040 W; GGL geraknya epsilon = 0,40 × 0,10 × 0,50 = 0,020 V sehingga daya listrik baterai untuk melawan GGL juga tepat 2,0 × 0,020 = 0,040 W. Latihan: siapa sesungguhnya yang melakukan usaha mekanik pada rotor motor DC? (Kunci: sumber listrik/baterai, sedangkan medan magnet bertindak sebagai perantara pengubah arah gaya). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat gaya Lorentz pada bahan magnetik diamagnetik/paramagnetik kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan fisika terdalam menuju konsep back-EMF pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis di buku teks bahwa gaya magnetik langsung menjadi sumber energi bebas motor.</p>
  </details>
  <details>
  <summary><h3>D. Gaya pada Kawat Lengkung dan Loop Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan integral garis untuk menghitung gaya resultan pada lintasan kawat sebarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa gaya neto pada loop tertutup di medan magnet seragam selalu bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Bentuk integral F = I·integral(dl × B); sifat tertutup integral(dl) = 0 dalam medan B konstan; konsekuensi pentingnya bagi rotor motor: tidak ada gaya translasi neto, melainkan momen kopel (torsi).</p>
  <h4>Definisi &amp; notasi</h4><p>F_neto = I·(oint dl) × B = 0 (khusus medan B seragam).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi loop menjadi segmen lurus atau parameterkan dl. 2. Keluarkan B dari integral bila B seragam. 3. Hitung integral tertutup oint(dl) = 0 untuk membuktikan tidak ada gaya dorong linier ke satu sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kumparan persegi 4 × 5 cm di dalam medan B seragam 0,30 T mengalami gaya +0,03 N ke atas pada sisi kiri dan -0,03 N ke bawah pada sisi kanan sehingga gaya totalnya 0 N, namun menghasilkan pasangan gaya (kopel) yang memutar kumparan. Latihan: apakah gaya neto pada loop tertutup tetap nol bila medan magnet stator tidak seragam? (Kunci: tidak, medan tak seragam dapat menghasilkan gaya tarik neto). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis medan magnet radial tak seragam (celah udara melengkung) dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan langsung konsep torsi pasangan gaya pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya neto nol berarti loop tidak dapat bergerak sama sekali (melupakan momen kopel/torsi).</p>
  </details>
  <details>
  <summary><h3>E. Kaidah Tangan Kanan dan Konvensi Arah pada Desain Rotor</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi penentuan arah gaya, torsi, dan putaran untuk menghindari kesalahan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kaidah tangan kanan konsisten pada ketiga tahap analisis motor DC.</p>
  <h4>Poin bahasan</h4><p>Arah gaya (v/I × B), arah normal bidang loop dan momen dipol (m = N·I·A·n_hat), serta arah torsi (m × B); perbedaan arus konvensional vs aliran elektron.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipol n_hat mengikuti ibu jari saat keempat jari mengikuti arah arus konvensional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selalu gunakan arah arus konvensional (dari kutub positif ke negatif di luar baterai). 2. Periksa arah gaya pada sisi aktif kiri dan sisi aktif kanan loop secara terpisah. 3. Konfirmasikan bahwa kedua gaya membentuk putaran searah (keduanya menghasilkan torsi searah jarum jam atau berlawanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila arus masuk di sisi kiri (menjauhi pengamat) dan medan B ke kanan, maka sisi kiri terdorong ke bawah dan sisi kanan (arus mendekati pengamat) terdorong ke atas, menghasilkan putaran berlawanan jarum jam. Latihan: jika kutub magnet stator dibalik sekaligus kutub baterai dibalik, ke mana arah putaran motor berubah? (Kunci: arah putaran tetap sama karena dua pembalikan saling meniadakan). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Konvensi motor/generator Fleming kiri-kanan tidak wajib dipakai bila vektor perkalian silang digunakan konsisten.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 menuju contoh geometri gaya pada segmen aktif Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan tangan kanan dengan arah aliran elektron sehingga tanda putaran terbalik 180 derajat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Analisis Segmen Aktif vs Segmen Ujung (End-Turn) pada Kumparan</h2></summary>
<p><strong>Catatan:</strong> Membedakan bagian kawat yang menghasilkan torsi berguna dari bagian kawat penghubung yang hanya menambah hambatan panas.</p>
  <details>
  <summary><h3>A. Gaya pada Dua Sisi Aktif Kumparan Persegi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sisi kumparan yang sejajar sumbu putar sebagai penghasil utama torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya Lorentz pada kedua sisi panjang l kumparan persegi berarus I.</p>
  <h4>Poin bahasan</h4><p>Geometri panjang aktif l sejajar sumbu rotasi dan lebar w tegak lurus sumbu rotasi; sudut terhadap medan B tetap 90° saat berputar dalam medan seragam datar; arah gaya selalu vertikal berlawanan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_sisi = N·I·l·B (N = jumlah lilitan kawat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jumlah lilitan N, arus I, panjang sisi aktif l di dalam medan B. 2. Hitung gaya satu sisi F_sisi = N·I·l·B. 3. Perhatikan bahwa kedua sisi aktif selalu mendapat gaya sama besar namun berlawanan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kumparan N = 50 lilitan, panjang aktif l = 0,04 m, arus I = 1,0 A, dalam medan B = 0,25 T menghasilkan F_sisi = 50 × 1,0 × 0,04 × 0,25 = 0,50 N pada masing-masing sisi aktif. Latihan: jika jumlah lilitan digandakan menjadi 100 dengan arus tetap 1,0 A, berapa gaya per sisi aktif? (Kunci: 1,00 N). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan seluruh panjang l berada efektif di dalam zona medan B stator.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan hitung lengan torsi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan keliling total kumparan 2(l+w) sebagai panjang aktif penghasil torsi.</p>
  </details>
  <details>
  <summary><h3>B. Peran Segmen Ujung (End-Turns) yang Sejajar Sumbu Medan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gaya pada sisi lebar w tidak menyumbang torsi putar terhadap poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan gaya pada kedua sisi ujung selalu berarah sejajar sumbu rotasi dan saling meniadakan.</p>
  <h4>Poin bahasan</h4><p>Arah gaya I·w × B pada sisi depan dan belakang sejajar sumbu poros; tidak memiliki lengan momen terhadap sumbu putar; kontribusi negatifnya berupa penambahan panjang kawat (hambatan R dan panas Joule I^2·R).</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi sisi ujung: tau_ujung = 0 N·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan vektor gaya pada kedua sisi ujung menggunakan I·w × B. 2. Amati bahwa kedua gaya bekerja saling menarik/menekan di sepanjang garis sumbu putar. 3. Hitung tambahan hambatan tembaga akibat panjang total end-turn = 2·w·N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kumparan l = 4 cm dan w = 3 cm, sisi ujung w tidak menghasilkan torsi tetapi menyumbang 3/(4+3) = 42,9% dari total panjang dan hambatan tembaga kumparan. Latihan: mengapa motor industri umumnya dirancang berbentuk silinder memanjang (l lebih besar dari w) untuk mengejar efisiensi? (Kunci: agar rasio panjang sisi aktif terhadap end-turn lebih tinggi sehingga rugi panas relatif lebih kecil). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Rugi frekuensi tinggi (skin effect) pada AC tidak dibahas pada motor DC sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan optimasi rasio bentuk kumparan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisi ujung tidak ada pengaruhnya sama sekali terhadap performa efisiensi motor.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Sudut Torsi dan Gaya Efektif terhadap Posisi Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana lengan momen berubah mengikuti fungsi sinus sudut orientasi rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan lengan momen efektif (w/2)·sin(theta) saat kumparan berputar.</p>
  <h4>Poin bahasan</h4><p>Definisi sudut theta antara vektor normal bidang loop n_hat dan medan B; posisi theta = 90° (bidang sejajar B → torsi maksimum); posisi theta = 0° atau 180° (bidang tegak lurus B → lengan momen nol, titik mati).</p>
  <h4>Definisi &amp; notasi</h4><p>Lengan momen tiap sisi = (w/2)·sin(theta); jarak antar garis kerja dua gaya = w·sin(theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambarkan penampang kumparan dilihat dari ujung poros. 2. Ukur sudut theta antara normal bidang n_hat dan garis medan B. 3. Proyeksikan jari-jari w/2 ke arah tegak lurus garis gaya untuk mendapatkan (w/2)·sin(theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika bidang loop membentuk sudut 30° terhadap medan (sehingga normal bidang membentuk theta = 60° terhadap B), lengan momen efektif adalah sin(60°) = 0,866 kali maksimum. Latihan: pada sudut theta berapakah torsi instan bernilai tepat nol? (Kunci: theta = 0° dan 180°, ketika bidang loop tegak lurus medan B). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Konsekuensi 'titik mati' (dead spot) ditangani oleh desain multi-kutub dan komutator pada Bab 7–8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penurunan rumus torsi lengkap Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai sudut bidang loop (alpha) alih-alih sudut normal bidang (theta = 90° - alpha) pada rumus sin(theta).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Hambatan Kawat Tembaga (Lilitan Rotor)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri fisik lilitan dengan hambatan listrik R yang menentukan arus awal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hambatan kumparan dari resistivitas tembaga, panjang total kawat, dan luas penampang kawat.</p>
  <h4>Poin bahasan</h4><p>Rumus R = rho·L_total / A_kawat; L_total = N × 2(l + w); suhu operasi meningkatkan resistivitas tembaga (~0,00393/°C).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_Cu (20°C) ≈ 1,68 × 10^-8 ohm·m; A_kawat = pi·d^2 / 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung keliling satu lilitan K = 2(l + w) lalu kalikan jumlah lilitan N. 2. Hitung luas penampang kawat dari diameternya d. 3. Substitusikan ke R = rho_Cu·L_total / A_kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N = 50 lilitan persegi l = 0,04 m, w = 0,03 m memberi L_total = 50 × 0,14 = 7,0 m. Dengan kawat diameter 0,4 mm (A = 1,257 × 10^-7 m^2), hambatan R = (1,68 × 10^-8 × 7,0) / 1,257 × 10^-7 = 0,94 ohm. Latihan: apa yang terjadi pada hambatan bila kawat diganti berdiameter setengahnya? (Kunci: luas penampang menjadi 1/4 kali sehingga hambatan naik 4 kali lipat). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ketebalan isolasi email kawat (enamel) membatasi faktor pengisian slot pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dimensi geometris langsung ke rugi panas I^2·R Bab 1.B dan arus start Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panjang tambahan ujung kawat menuju cincin komutator saat mengukur hambatan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Gaya dan Batas Arus Aman Kawat</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan batas pemanasan kawat tembaga agar kumparan purwarupa tidak meleleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat arus listrik J = I / A_kawat sebagai patokan keamanan termal sederhana.</p>
  <h4>Poin bahasan</h4><p>Rapat arus aman kawat berenamel motor kecil terbuka (sekitar 3–6 A/mm^2 kontinu; lebih tinggi untuk pulsa singkat); bahaya isolasi meleleh menyebabkan hubung singkat antar-lilitan.</p>
  <h4>Definisi &amp; notasi</h4><p>J = I / A_kawat (A/mm^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung luas penampang kawat dalam mm^2. 2. Bagi arus operasi maksimum dengan A_kawat. 3. Bandingkan dengan ambang aman 3–6 A/mm^2 untuk operasi kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat d = 0,4 mm (A = 0,126 mm^2) membawa arus 0,5 A memberi J = 3,97 A/mm^2 (aman). Jika arus dinaikkan ke 2,0 A saat macet, J = 15,9 A/mm^2 sehingga kawat cepat panas. Latihan: mengapa motor macet (stall) berisiko tinggi membakar lilitan? (Kunci: karena arus maksimum mengalir tanpa pendinginan putaran udara rotor). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis perpindahan panas konveksi dan kelas isolasi IEC berada di bidang Teknik Mesin termal &amp; 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 menuju torsi dan momen dipol magnetik pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih kawat sangat tipis demi memperbanyak lilitan tanpa mengecek rapat arus dan pemanasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Torsi Elektromagnetik dan Momen Dipol Magnetik</h2></summary>
<p><strong>Catatan:</strong> Menyatukan hasil gaya dua sisi aktif ke dalam bentuk elegan vektor momen dipol tau = m × B.</p>
  <details>
  <summary><h3>A. Menurunkan Rumus Torsi Kopel dari Gaya Dua Sisi</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan gaya Lorentz dengan lengan momen untuk mendapatkan torsi total pada poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tau = N·I·A·B·sin(theta) untuk kumparan persegi.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan torsi sisi kiri F·(w/2)·sin(theta) dan sisi kanan F·(w/2)·sin(theta); penggantian hasil kali panjang kali lebar (l·w) menjadi luas penampang loop A.</p>
  <h4>Definisi &amp; notasi</h4><p>tau = 2 × (N·I·l·B) × (w/2)·sin(theta) = N·I·A·B·sin(theta) (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung luas satu lilitan A = l × w (m^2). 2. Kalikan dengan N, arus I, dan medan B. 3. Kalikan dengan sin(theta) untuk memperoleh torsi sesaat pada posisi sudut theta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kumparan N = 50, A = 0,04 × 0,03 = 0,0012 m^2, I = 1,0 A, B = 0,25 T menghasilkan torsi puncak (theta = 90°) sebesar tau_max = 50 × 1,0 × 0,0012 × 0,25 = 0,015 N·m (15 mN·m). Latihan: berapa torsi sesaat pada theta = 30°? (Kunci: 15 × sin(30°) = 7,5 mN·m). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan efek saturasi magnetik inti besi (lihat Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama untuk seluruh perancangan torsi motor DC.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor jumlah lilitan N atau memakai luas dalam cm^2 alih-alih m^2.</p>
  </details>
  <details>
  <summary><h3>B. Momen Dipol Magnetik (m) dan Bentuk Vektor Universal</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus kumparan persegi ke bentuk kumparan melingkar, oval, atau geometri sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan m = N·I·A dan tau = m × B untuk menyelesaikan torsi pada bentuk loop apa pun.</p>
  <h4>Poin bahasan</h4><p>Definisi momen dipol magnetik m (satuan A·m^2); sifat universal tau = m × B yang tidak bergantung bentuk kurva tertutup selama B seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>m = N·I·A·n_hat (A·m^2); tau = m × B (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung luas bidang tertutup A (lingkaran pi·r^2, persegi l·w, dll.). 2. Kalikan dengan N dan arus I untuk memperoleh besar momen dipol m. 3. Gunakan tau = m·B·sin(theta) untuk besar torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kumparan bundar berjari-jari r = 2 cm (A = 1,257 × 10^-3 m^2) dengan N = 80 lilitan dan I = 0,5 A memiliki momen dipol m = 0,0503 A·m^2. Dalam medan B = 0,20 T, torsi maksimumnya adalah 0,0101 N·m. Latihan: apakah rumus tau = m × B berlaku untuk kumparan berbentuk segitiga dalam medan seragam? (Kunci: ya, selama A adalah luas daerah segitiga tersebut). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Untuk medan tak seragam, muncul tambahan gaya translasi F = grad(m·B).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri rotor dengan konsep energi potensial magnetik pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya kumparan berbentuk persegi panjang yang dapat menghasilkan torsi motor.</p>
  </details>
  <details>
  <summary><h3>C. Energi Potensial Magnetik dan Kestabilan Posisi Keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami kecenderungan alami dipol magnetik untuk menyejajarkan diri dengan medan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi potensial U = -m·B·cos(theta) dan membedakan keseimbangan stabil dari tak stabil.</p>
  <h4>Poin bahasan</h4><p>Posisi stabil (theta = 0°, U minimum = -m·B); posisi tak stabil (theta = 180°, U maksimum = +m·B); alasan rotor berhenti berosilasi di theta = 0° tanpa adanya komutator.</p>
  <h4>Definisi &amp; notasi</h4><p>U = -m·B·cos(theta) (joule, J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung nilai U pada theta = 0°, 90°, dan 180°. 2. Tunjukkan bahwa arah torsi selalu mendorong rotor menuju energi potensial terendah (theta = 0°). 3. Simpulkan mengapa pembalikan arah arus tepat di theta = 0° melontarkan kembali energi potensial ke posisi puncak tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk m = 0,05 A·m^2 dan B = 0,20 T, energi potensial bergerak dari -10 mJ (theta = 0°) ke +10 mJ (theta = 180°). Saat komutator membalik arus tepat di 0°, dipol seolah langsung melompat dari lembah (-10 mJ) ke puncak bukit (+10 mJ) sehingga motor terus berputar. Latihan: di posisi mana energi potensial bernilai nol? (Kunci: theta = 90° dan 270°, saat torsi justru maksimum). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Momen inersia dan redaman gerak rotor menentukan dinamika osilasi di sekitar theta = 0° (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Memberikan penjelasan energetik elegan bagi fungsi komutator pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor tetap bisa berputar penuh tanpa mekanisme pembalik arus hanya dengan dorongan awal tangan.</p>
  </details>
  <details>
  <summary><h3>D. Torsi Rata-Rata Satu Kumparan vs Riak Torsi (Torque Ripple)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi rata-rata satu siklus penuh setelah proses pembalikan arus komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan selisih antara torsi puncak dan torsi rata-rata (faktor 2/pi) serta penyebab getaran putaran.</p>
  <h4>Poin bahasan</h4><p>Setelah arus dibalik tiap 180°, grafik torsi berbentuk gelombang |sin(theta)|; nilai rata-rata satu setengah siklus adalah (2/pi)·tau_max ≈ 0,637·tau_max; riak torsi besar pada satu kumparan.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_rata = (2/pi)·N·I·A·B ≈ 0,637·tau_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung torsi puncak tau_max = N·I·A·B. 2. Integralkan sin(theta) dari 0 hingga pi lalu bagi pi untuk memperoleh faktor 2/pi. 3. Hitung tau_rata = 0,637·tau_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor satu kumparan dengan tau_max = 15 mN·m hanya menghasilkan torsi rata-rata 0,637 × 15 = 9,55 mN·m dan memiliki lembah nol tiap setengah putaran. Latihan: berapa faktor rata-rata dibandingkan puncak pada gelombang |sin(theta)|? (Kunci: 2/pi ≈ 0,637). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pengurangan riak torsi memakai 3 atau lebih kutub armatur dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu perancangan multi-coil pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai torsi puncak sebagai torsi terus-menerus yang sanggup diangkat beban.</p>
  </details>
  <details>
  <summary><h3>E. Konstanta Torsi Motor (k_t) dan Hubungannya dengan Arus</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan seluruh sifat geometri dan magnetik motor ke dalam satu angka tunggal k_t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta torsi motor k_t = tau / I (N·m/A).</p>
  <h4>Poin bahasan</h4><p>Sifat proporsional linier torsi terhadap arus pada motor DC magnet permanen; pengaruh langsung jumlah lilitan N, luas A, dan medan B terhadap k_t.</p>
  <h4>Definisi &amp; notasi</h4><p>tau = k_t · I; k_t ≈ (2/pi)·N·A·B (untuk satu kumparan dalam medan seragam datar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan parameter geometri efektif dan medan stator B. 2. Hitung konstanta k_t dari rasio torsi rata-rata terhadap arus I. 3. Gunakan tau = k_t·I untuk memprediksi torsi pada sembarang nilai arus beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor dengan tau_rata = 9,55 mN·m pada arus 1,0 A memiliki k_t = 9,55 mN·m/A. Bila arus naik ke 1,5 A, torsi rata-rata naik ke 14,3 mN·m. Latihan: dalam satuan SI murni, apakah nilai k_t (N·m/A) secara numerik sama dengan konstanta GGL balik k_e (V·s/rad)? (Kunci: ya, k_t = k_e akibat kekekalan energi!). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan k_t = k_e hanya tepat jika seluruh daya konversi bersih dari rugi magnetik/gesekan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung kunci antara magnetostatika (Bab 4) dan kurva beban-kecepatan (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta k_t dalam mN·m/A langsung bersama arus mA tanpa penyesuaian orde pangkat.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Desain Parameter Geometri terhadap Torsi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan trade-off rekayasa ketika ingin memperbesar nilai torsi motor sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh menaikkan N, A, B, atau I terhadap torsi sekaligus terhadap hambatan dan panas.</p>
  <h4>Poin bahasan</h4><p>Menaikkan B (pakai magnet neodymium lebih kuat) memberi torsi lebih tinggi tanpa menambah panas Joule; menaikkan N menambah torsi linear tetapi juga menambah hambatan R dan membatasi arus pada tegangan tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off utama: B kuat (efisien), I besar (panas I^2·R naik kuadratik), N besar (R naik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Prioritaskan penguatan medan magnet celah udara B terlebih dahulu. 2. Sesuaikan jumlah lilitan N dengan tegangan baterai yang tersedia agar arus dan kecepatan cocok. 3. Hindari mengejar torsi hanya dengan menaikkan arus melampaui batas termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti magnet ferit 0,15 T ke magnet neodymium 0,45 T di celah udara melipattigakan torsi motor pada arus dan rugi panas I^2·R yang persis sama. Latihan: mengapa meningkatkan torsi dengan menaikkan arus 2 kali lipat jauh lebih boros panas? (Kunci: karena rugi Joule I^2·R melonjak 4 kali lipat). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya dan rantai pasok magnet tanah jarang berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 menuju perhitungan desain kumparan dan multi-coil Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah lilitan tak terbatas pada tegangan baterai tetap akan selalu menaikkan torsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hukum Biot–Savart dan Medan Magnet Buatan Kawat Berarus</h2></summary>
<p><strong>Catatan:</strong> Menghitung medan magnet yang dibangkitkan oleh kawat lurus, kumparan melingkar, dan solenoida sebagai dasar elektromagnet stator.</p>
  <details>
  <summary><h3>A. Hukum Biot–Savart untuk Elemen Arus</h3></summary>
  <p><strong>Catatan:</strong> Menentukan medan magnet dB yang dihasilkan elemen kawat Idl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan menerapkan hukum Biot–Savart.</p>
  <h4>Poin bahasan</h4><p>Permeabilitas ruang hampa mu_0 = 4·pi × 10^-7 T·m/A; ketergantungan kuadrat terbalik 1/r^2.</p>
  <h4>Definisi &amp; notasi</h4><p>dB = (mu_0·I / 4·pi) · (dl × r_hat) / r^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi arah dl dan vektor posisi r ke titik pengamatan. 2. Hitung perkalian silang dl × r_hat. 3. Integralkan sepanjang seluruh jalur kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat panjang I = 5 A pada jarak d = 2 cm menghasilkan B = (2×10^-7 × 5)/0,02 = 5,0 × 10^-5 T (50 uT). Latihan: jika jarak digandakan jadi 4 cm, berapa B? (Kunci: 25 uT). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Dikhususkan bagi arus tunak (magnetostatika murni); arus berubah cepat dan suku perpindahan Maxwell tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengawali kalkulasi medan dari elemen kawat berarus menuju kumparan melingkar (5.B) serta solenoida (5.C).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan perkalian silang antara elemen panjang kawat dan vektor satuan jarak saat menghitung kontribusi dB.</p>
  </details>
  <details>
  <summary><h3>B. Medan Magnet di Pusat Kumparan Melingkar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung medan magnet aksial pada kumparan rotor maupun stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan B = (mu_0·N·I)/(2·R) di pusat lingkaran.</p>
  <h4>Poin bahasan</h4><p>Pengaruh jari-jari R dan jumlah lilitan N; ketegaklurusan vektor medan terhadap bidang kumparan.</p>
  <h4>Definisi &amp; notasi</h4><p>B_pusat = mu_0·N·I / (2·R).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jari-jari kumparan R dalam meter. 2. Kalikan mu_0, N, dan arus I. 3. Bagi hasilnya dengan 2·R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kumparan N = 100 lilitan, R = 0,05 m, I = 1,0 A memberi B = (4·pi×10^-7 × 100 × 1)/(0,10) = 1,26 mT. Latihan: mengapa medan di pusat kumparan mengecil bila jari-jari diperbesar? (Kunci: jarak elemen arus ke pusat makin jauh). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan medan magnet di pusat kumparan melingkar dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep medan magnet di pusat kumparan melingkar di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada medan magnet di pusat kumparan melingkar, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Solenoida Panjang dan Kerapatan Lilitan n</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kumparan elektromagnet stator yang menghasilkan medan dalam seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung B = mu_0·n·I di dalam solenoida ideal.</p>
  <h4>Poin bahasan</h4><p>Kerapatan lilitan n = N/L_sol; keseragaman medan di pusat vs penurunan di ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>B = mu_0·n·I (n = lilitan per meter).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kerapatan lilitan n = N / panjang solenoida. 2. Kalikan dengan mu_0 dan arus I. 3. Perhatikan medan di luar solenoida ideal mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: solenoida panjang 0,10 m berisi 500 lilitan (n = 5.000/m) berarus 2,0 A memberi B = 12,57 mT. Latihan: apa yang terjadi pada B jika panjang dan jumlah lilitan sama-sama digandakan? (Kunci: tetap sama karena n tidak berubah). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan solenoida panjang dan kerapatan lilitan n dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep solenoida panjang dan kerapatan lilitan n di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada solenoida panjang dan kerapatan lilitan n, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Superposisi Medan dari Beberapa Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan vektor medan stator dan armatur secara geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan resultan medan magnet di celah udara.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi vektor linier B_total = B_1 + B_2; pengantar distorsi medan (armature reaction) kualitatif.</p>
  <h4>Definisi &amp; notasi</h4><p>B_total = sum(B_i) secara vektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung masing-masing vektor medan secara terpisah. 2. Jumlahkan komponen x dan y-nya secara vektor. 3. Evaluasi pergeseran sudut bidang netral akibat interaksi medan rotor dan stator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: medan stator 200 mT sepanjang +x dan medan rotor 20 mT sepanjang +y menghasilkan sudut geser arctan(0,1) = 5,7°. Latihan: kapan prinsip superposisi murni tidak lagi berlaku langsung? (Kunci: pada inti feromagnetik yang sudah memasuki saturasi non-linier). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan superposisi medan dari beberapa kumparan dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep superposisi medan dari beberapa kumparan di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada superposisi medan dari beberapa kumparan, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Ampere untuk Simetri Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan lintasan tertutup Amperian untuk mempercepat perhitungan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lintasan Amperian pada solenoida dan toroida.</p>
  <h4>Poin bahasan</h4><p>Integral garis tertutup B·dl = mu_0·I_enc; kemudahan dibanding integral Biot–Savart.</p>
  <h4>Definisi &amp; notasi</h4><p>oint(B·dl) = mu_0·I_enc.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih lintasan tertutup di mana B sejajar atau tegak lurus dl. 2. Hitung arus total terlingkupi I_enc. 3. Pecahkan nilai besar B secara aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toroida N = 200 lilitan berjari-jari rata-rata 0,04 m berarus 1,5 A memiliki B = (mu_0 × 200 × 1,5)/(2·pi×0,04) = 1,50 mT. Latihan: mengapa hukum Ampere sulit dipakai menghitung medan kawat persegi tunggal? (Kunci: kurang memiliki simetri seragam sepanjang lintasan tertutup). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Efektif hanya pada sistem bersimetri tinggi (kawat sangat panjang, solenoida ideal, toroida); geometri asimetris kembali memakai Biot–Savart.</p>
  <h4>Keterkaitan</h4><p>Menawarkan jalan pintas aljabar atas integral Biot–Savart (5.A) sebelum membahas desain inti magnetik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memilih lintasan Amperian di mana besar medan B tidak konstan sepanjang garis integrasi sehingga tak boleh dikeluarkan dari integral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Geometri Kumparan, Jumlah Lilitan, dan Desain Multi-Coil</h2></summary>
<p><strong>Catatan:</strong> Mengoptimalkan bentuk, rasio panjang-lebar, dan konfigurasi 3-kutub armatur agar torsi rata-rata lebih halus dan bebas titik mati.</p>
  <details>
  <summary><h3>A. Efek Rasio Aspek (l/w) terhadap Efisiensi Geometris</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan proporsi sisi aktif terhadap sisi ujung end-turn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio aspek kumparan agar porsi kawat penghasil torsi optimal.</p>
  <h4>Poin bahasan</h4><p>Rasio aktif = l / (l + w); kawat berlebih di sisi ujung meningkatkan hambatan R tanpa menambah torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>f_aktif = l / (l + w).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan batasan ruang panjang dan diameter rotor. 2. Maksimalkan panjang aktif l di dalam magnet stator. 3. Hitung ulang panjang total dan hambatan kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada luas konstan 12 cm^2, bentuk 6 × 2 cm memiliki fraksi aktif 75% dibanding bentuk 2 × 6 cm yang hanya 25%. Latihan: bentuk mana yang lebih boros rugi Joule untuk luas lilitan yang sama? (Kunci: bentuk melebar dengan l pendek dan w panjang). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan efek rasio aspek (l/w) terhadap efisiensi geometris dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep efek rasio aspek (l/w) terhadap efisiensi geometris di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada efek rasio aspek (l/w) terhadap efisiensi geometris, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Pengisian Lilitan (Slot Fill Factor)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa banyak lilitan kawat berenamel yang benar-benar muat di ruang rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan batas fisik jumlah lilitan N dalam penampang slot rotor.</p>
  <h4>Poin bahasan</h4><p>Kawat bundar menyisakan celah udara dan lapisan isolasi; fill factor praktis 0,4–0,6 untuk lilitan manual.</p>
  <h4>Definisi &amp; notasi</h4><p>N_max ≈ (k_fill · A_slot) / A_kawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung luas ruang jendela lilitan A_slot. 2. Kalikan faktor pengisian k_fill (mis. 0,45 untuk gulungan tangan). 3. Bagi dengan luas penampang kawat termasuk ketebalan isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: slot 40 mm^2 dengan k_fill = 0,45 dan kawat luas total 0,18 mm^2 memuat maksimal sekitar 100 lilitan. Latihan: mengapa lilitan tangan tidak mungkin mencapai fill factor 1,0? (Kunci: adanya celah geometris antar-silinder bundar, isolasi email, dan kerapian susunan). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan faktor pengisian lilitan (slot fill factor) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep faktor pengisian lilitan (slot fill factor) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada faktor pengisian lilitan (slot fill factor), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Motor Satu Kumparan Memiliki Titik Mati</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kegagalan start mandiri ketika satu kumparan berhenti tepat di theta = 0°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis posisi mati mekanis dan cara mengatasinya.</p>
  <h4>Poin bahasan</h4><p>Saat theta = 0° atau 180°, sin(theta) = 0 sehingga torsi start nol; tidak dapat mulai berputar sendiri tanpa dorongan.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_start = 0 saat theta = 0°, 180°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot kurva torsi terhadap sudut 0°–360°. 2. Tandai perpotongan dengan sumbu nol. 3. Catat posisi di mana motor gagal start sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor edukasi satu lilitan sederhana berhenti di sudut vertikal sehingga perlu disentuh jari untuk memulai putaran. Latihan: berapa jumlah kumparan minimal berbeda sudut untuk menghapus posisi torsi nol? (Kunci: dua kumparan tegak lurus 90° atau konfigurasi standar tiga kumparan 120°). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mengapa motor satu kumparan memiliki titik mati dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep mengapa motor satu kumparan memiliki titik mati di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada mengapa motor satu kumparan memiliki titik mati, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi Tiga Kumparan (120°) untuk Start Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Merancang armatur klasik 3-slot yang digunakan pada hampir seluruh motor DC mainan dan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reduksi riak torsi saat tiga kumparan digeser 120° satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Torsi selalu bernilai positif di semua sudut putar; torsi minimum tidak pernah menyentuh nol; pembagian beban arus antar cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase kumparan: 0°, 120°, 240°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambarkan tiga kurva torsi tergeser 120°. 2. Jumlahkan nilai instan pada setiap sudut. 3. Bandingkan nilai minimum dan maksimum terhadap desain satu kumparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor DC 3-kutub menjaga torsi start selalu positif di sudut mana pun sehingga langsung berputar saat sakelar ditekan. Latihan: berapa sudut pisah antar-segmen komutator pada motor 3-kumparan? (Kunci: 360° / 3 = 120°). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan konfigurasi tiga kumparan (120°) untuk start mandiri dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep konfigurasi tiga kumparan (120°) untuk start mandiri di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada konfigurasi tiga kumparan (120°) untuk start mandiri, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Desain Kumparan Ideal untuk Motor Edukasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun spesifikasi satu kumparan atau tiga kumparan yang siap dirakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan N, ukuran kawat, dan hambatan target untuk catu daya 3–6 V.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi praktis motor 3–6 V: kawat enamel AWG 26–30, hambatan 1–6 ohm, lilitan rapat seimbang secara massa agar tidak bergetar.</p>
  <h4>Definisi &amp; notasi</h4><p>Balance mekanis + target arus start I_s = V / R.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih tegangan baterai sasaran. 2. Tetapkan batas arus start aman. 3. Hitung target R = V / I_s lalu tentukan diameter dan jumlah lilitan kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baterai 3 V dan target arus start 1,5 A menuntut hambatan lilitan sekitar 2 ohm. Latihan: mengapa keseimbangan massa rotor penting saat putaran tinggi? (Kunci: ketidakseimbangan massa memicu getaran dan kerugian gesekan bantalan). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan desain kumparan ideal untuk motor edukasi dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan desain kumparan ideal untuk motor edukasi di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan desain kumparan ideal untuk motor edukasi, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Komutator dan Mekanisme Pembalikan Arus</h2></summary>
<p><strong>Catatan:</strong> Membedah cara kerja cincin belah mekanis sebagai penyearah/pembalik arus otomatis yang sinkron dengan posisi sudut rotor.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Cincin Belah (Split-Ring Commutator)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan urutan posisi 0° → 90° → 180° → 270° → 360°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan saat tepat sikat berpindah dari segmen A ke segmen B.</p>
  <h4>Poin bahasan</h4><p>Celah isolasi tepat saat torsi melewati nol; polaritas arus di sisi aktif kiri/kanan selalu tetap sama relatif terhadap kutub stator.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut komutasi optimal: theta = 0° dan 180°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lacak kontak sikat positif/negatif pada empat kuadran sudut. 2. Tandai perpindahan segmen di posisi vertikal. 3. Konfirmasikan bahwa gaya pada sisi dekat kutub Utara selalu berarah sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah rotor berputar 180°, sisi kumparan A kini berada di dekat kutub Selatan, namun arusnya otomatis dibalik sehingga tetap terdorong meneruskan putaran yang sama. Latihan: apa yang terjadi jika sikat tidak pernah berpindah segmen (cincin utuh)? (Kunci: torsi berbalik arah setiap setengah putaran sehingga rotor hanya berayun lalu berhenti). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan prinsip kerja cincin belah (split-ring commutator) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep prinsip kerja cincin belah (split-ring commutator) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada prinsip kerja cincin belah (split-ring commutator), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Komutator Setengah-Kupas pada Motor Kawat Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan trik pengupasan isolasi setengah lingkaran pada proyek motor baterai AA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerja 'pulsa satu arah' setengah-kupas dari pembalikan penuh cincin belah.</p>
  <h4>Poin bahasan</h4><p>Satu sisi kawat dikupas penuh, sisi lain hanya separuh; arus menyala saat torsi positif dan mati saat torsi seharusnya negatif; rotor meluncur lewat inersia.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle 50% (denyut torsi positif saja).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kupas penuh satu ujung as kawat kumparan. 2. Kupas hanya 180° pada ujung as lainnya. 3. Pastikan bagian yang dikupas menghadap penopang logam saat bidang loop sejajar medan magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 1,5 V satu baterai hanya butuh klip kertas dan magnet koin; ia berputar halus akibat momentum putar (flywheel effect) selama separuh putaran off. Latihan: mengapa mengupas penuh kedua ujung as kawat justru membuat motor kawat gagal berputar? (Kunci: karena torsi negatif pada separuh putaran akan menghentikan dan membalikkan rotor). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan komutator setengah-kupas pada motor kawat sederhana dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep komutator setengah-kupas pada motor kawat sederhana di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada komutator setengah-kupas pada motor kawat sederhana, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Gesekan Sikat, Percikan Api (Sparking), dan Induktansi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan rugi energi nyata akibat kontak mekanis sikat dan energi induktif kumparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab munculnya percikan kecil di komutator saat arus diputus mendadak.</p>
  <h4>Poin bahasan</h4><p>Energi tersimpan di induktansi L sebesar (1/2)·L·I^2; lonjakan tegangan V = -L·dI/dt saat sikat membuka celah; rugi jatuh tegangan sikat karbon (~0,5–2 V total).</p>
  <h4>Definisi &amp; notasi</h4><p>E_ind = (1/2)·L·I^2; V_spike = -L·(dI/dt).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perkirakan penurunan tegangan pada kontak sikat. 2. Amati percikan biru kecil pada celah komutator saat beban berat. 3. Kurangi percikan dengan bahan sikat karbon yang sesuai dan posisi sudut netral tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor DC 6 V dengan jatuh tegangan sikat 1,0 V menyisakan hanya 5,0 V efektif bagi lilitan armatur. Latihan: mengapa percikan makin besar ketika arus beban meningkat? (Kunci: karena energi magnetik (1/2)·L·I^2 yang harus dilepas saat komutasi naik kuadratik terhadap arus). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan gesekan sikat, percikan api (sparking), dan induktansi dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep gesekan sikat, percikan api (sparking), dan induktansi di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada gesekan sikat, percikan api (sparking), dan induktansi, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Sikat (Brush Advance) dan Reaksi Jangkar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pergeseran medan netral akibat arus armatur pada motor beban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual mengapa sudut kontak sikat mempengaruhi besarnya percikan.</p>
  <h4>Poin bahasan</h4><p>Arus rotor menghasilkan medan tegak lurus stator sehingga sumbu netral bergeser sedikit; penempatan sikat tetap dapat memicu arus hubung singkat sementara di koil yang sedang dikomutasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut geser netral delta_theta.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan arah medan stator saja vs medan gabungan saat berbeban penuh. 2. Identifikasi arah pergeseran sumbu netral. 3. Evaluasi posisi optimal sikat untuk satu arah putar dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor DC kecil yang selalu berputar searah kadang menggeser dudukan sikat beberapa derajat ke arah belakang putaran untuk memperkecil percikan pada beban nominal. Latihan: apakah pergeseran sudut sikat tetap baik jika motor harus berputar dua arah secara simetris? (Kunci: tidak, motor dua arah memakai sudut sikat netral simetris). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan pergeseran sikat (brush advance) dan reaksi jangkar dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep pergeseran sikat (brush advance) dan reaksi jangkar di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada pergeseran sikat (brush advance) dan reaksi jangkar, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Motor DC Sikat vs Tanpa Sikat (BLDC)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan konteks modern mengapa elektronik menggantikan komutator mekanis pada drone dan kendaraan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keausan, perawatan, kebisingan listrik, dan efisiensi dasar DC sikat vs BLDC.</p>
  <h4>Poin bahasan</h4><p>DC sikat (murah, tanpa pengendali rumit, sikat aus &amp; percikan); BLDC (magnet di rotor, lilitan di stator, komutasi elektronik dengan sensor Hall, awet &amp; efisien).</p>
  <h4>Definisi &amp; notasi</h4><p>Komutasi mekanis vs komutasi elektronik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih motor DC sikat untuk edukasi dan beban ringan berbiaya rendah. 2. Sebutkan keunggulan BLDC bila kebutuhan mencakup umur panjang dan efisiensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor kipas komputer memakai BLDC karena harus berputar ribuan jam tanpa penggantian sikat karbon. Latihan: pada motor BLDC, komponen apa yang menggantikan fungsi sikat dan cincin belah? (Kunci: rangkaian sakelar elektronik/inverter yang dikendalikan posisi rotor). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan perbandingan motor dc sikat vs tanpa sikat (bldc) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan perbandingan motor dc sikat vs tanpa sikat (bldc) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan perbandingan motor dc sikat vs tanpa sikat (bldc), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dinamika Putaran Rotor dan Momen Inersia</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan torsi elektromagnetik dengan hukum II Newton untuk gerak rotasi.</p>
  <details>
  <summary><h3>A. Persamaan Gerak Rotasi Rotor (J·d(omega)/dt)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan percepatan sudut rotor saat motor mulai dihidupkan hingga mencapai putaran stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan memakai persamaan dinamika torsi neto = J·alpha.</p>
  <h4>Poin bahasan</h4><p>Torsi elektromagnetik tau_e melawan torsi beban tau_L dan torsi gesekan viscous b·omega; momen inersia rotor J (kg·m^2).</p>
  <h4>Definisi &amp; notasi</h4><p>J · (d(omega)/dt) = tau_e - tau_L - b·omega.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan torsi penggerak positif dan torsi penghambat negatif. 2. Bagi torsi neto dengan momen inersia J untuk memperoleh percepatan sudut alpha (rad/s^2). 3. Amati kondisi tunak (steady state) saat d(omega)/dt = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor dengan J = 2,0 × 10^-5 kg·m^2 mengalami torsi neto awal 0,010 N·m → percepatan sudut awal alpha = 0,010 / 2,0×10^-5 = 500 rad/s^2. Latihan: pada saat kecepatan motor sudah konstan, berapa nilai torsi neto total? (Kunci: 0 N·m karena tau_e seimbang dengan tau_L + b·omega). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan persamaan gerak rotasi rotor (j·d(omega)/dt) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep persamaan gerak rotasi rotor (j·d(omega)/dt) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada persamaan gerak rotasi rotor (j·d(omega)/dt), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Momen Inersia Rotor Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi J untuk silinder pejal maupun loop kawat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung momen inersia komponen utama rotor purwarupa.</p>
  <h4>Poin bahasan</h4><p>Silinder pejal J = (1/2)·m·r^2; loop kawat persegi sekitar sumbu tengah J = (1/12)·m·w^2 + massa dua sisi aktif pada jarak w/2.</p>
  <h4>Definisi &amp; notasi</h4><p>J_silinder = (1/2)·m·r^2 (kg·m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Timbang massa rotor m (kg) dan ukur jari-jari atau setengah lebarnya r (m). 2. Pilih rumus geometri yang paling mendekati. 3. Jumlahkan inersia kawat dan inti besi jika ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inti silinder besi bermassa 0,04 kg dan jari-jari 0,015 m memiliki J = 0,5 × 0,04 × (0,015)^2 = 4,5 × 10^-6 kg·m^2. Latihan: jika jari-jari rotor digandakan pada massa sama, naik berapa kali momen inersianya? (Kunci: 4 kali lipat). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menghitung momen inersia rotor sederhana dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep menghitung momen inersia rotor sederhana di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada menghitung momen inersia rotor sederhana, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Waktu Mekanik (tau_m)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa cepat motor merespons perintah tegangan hingga mendekati kecepatan tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta waktu mekanik dari J, R, dan k_t·k_e.</p>
  <h4>Poin bahasan</h4><p>Hubungan tau_m = (J·R) / (k_t·k_e); pada t = tau_m kecepatan mencapai ~63,2% nilai akhir; setelah 5·tau_m mencapai lebih dari 99%.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_m = (J·R) / (k_t^2) (detik, s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan satuan J (kg·m^2), R (ohm), dan k_t (N·m/A) dalam SI murni. 2. Substitusikan ke rumus tau_m. 3. Perkirakan waktu akselerasi total ≈ 4–5 kali tau_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: J = 2,0×10^-5 kg·m^2, R = 2 ohm, dan k_t = 0,02 N·m/A menghasilkan tau_m = (4,0×10^-5)/(4,0×10^-4) = 0,10 s (mencapai tunak sekitar 0,5 s). Latihan: bagaimana cara mempercepat respons start motor? (Kunci: perkecil inersia J atau hambatan R, atau perkuat medan magnet sehingga k_t naik). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan konstanta waktu mekanik (tau_m) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep konstanta waktu mekanik (tau_m) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada konstanta waktu mekanik (tau_m), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Energi Kinetik Rotasi dan Efek Roda Gila (Flywheel)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana inersia menstabilkan putaran motor satu kumparan saat melewati titik mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kinetik rotasi E_k = (1/2)·J·omega^2.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan energi rotasi saat torsi puncak; pelepasan untuk melampaui celah komutator dan titik mati; trade-off inersia besar (halus tapi lambat start).</p>
  <h4>Definisi &amp; notasi</h4><p>E_k = (1/2)·J·omega^2 (joule, J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan sudut omega dalam rad/s. 2. Kuadratkan lalu kalikan dengan 0,5·J. 3. Bandingkan E_k dengan energi gesekan per setengah putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada omega = 100 rad/s dan J = 2,0×10^-5 kg·m^2, energi kinetik rotasi adalah 0,10 J (100 mJ). Latihan: mengapa motor kawat satu lilitan sering gagal melewati titik mati saat baru mulai berputar lambat? (Kunci: karena energi kinetik rotasi E_k belum cukup besar untuk melawan gesekan melewati sudut mati). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan energi kinetik rotasi dan efek roda gila (flywheel) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep energi kinetik rotasi dan efek roda gila (flywheel) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada energi kinetik rotasi dan efek roda gila (flywheel), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Redaman Gesekan Bantalan dan Hambatan Udara</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan rugi mekanik yang menentukan kecepatan maksimum tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gesekan kering konstan (Coulomb) dari gesekan viscous proporsional kecepatan.</p>
  <h4>Poin bahasan</h4><p>Torsi gesekan bantalan/sikat hampir konstan; hambatan udara (drag) naik bersama kuadrat kecepatan; keduanya memakan arus tanpa beban I_0.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_gesek ≈ tau_c + b·omega.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur arus tanpa beban I_0 saat poros dibiarkan bebas. 2. Hitung torsi rugi mekanik = k_t·I_0. 3. Evaluasi kelonggaran bantalan agar tidak mengunci poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor dengan k_t = 0,02 N·m/A menyerap I_0 = 0,08 A saat kosong; artinya torsi gesekan internalnya sekitar 1,6 mN·m. Latihan: apa tanda fisik jika bantalan motor terlalu seret? (Kunci: arus tanpa beban I_0 naik tinggi dan kecepatan maksimum merosot). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan redaman gesekan bantalan dan hambatan udara dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep redaman gesekan bantalan dan hambatan udara di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada redaman gesekan bantalan dan hambatan udara, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Medan Magnet Stator dan Desain Celah Udara</h2></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana bentuk sepatu kutub magnet stator menciptakan medan radial merata di sekitar rotor.</p>
  <details>
  <summary><h3>A. Magnet Permanen Stator: Ferit vs Neodymium</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua jenis magnet paling umum pada motor DC kecil dan edukasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bahan magnet berdasarkan kerapatan fluks sisa B_r, suhu kerja, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Ferit/keramik (murah, tahan karat, B_r ≈ 0,35–0,45 T); Neodymium NdFeB (sangat kuat, B_r ≈ 1,1–1,4 T, butuh pelapisan anti-karat, sensitif panas tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>B_r = remanensi magnetik (T); H_c = koersivitas (A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan target medan celah udara B_g. 2. Bandingkan kekuatan B_r terhadap ukuran ruang stator. 3. Pastikan suhu operasi motor tidak mendekati batas demagnetisasi magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti sepasang magnet ferit dengan NdFeB pada geometri stator yang sama sering menggandakan kerapatan fluks celah udara B_g. Latihan: apa kelemahan utama magnet neodymium kelas standar pada motor yang sangat panas? (Kunci: rentan mengalami demagnetisasi permanen di atas suhu kerja maksimumnya). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan magnet permanen stator: ferit vs neodymium dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep magnet permanen stator: ferit vs neodymium di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada magnet permanen stator: ferit vs neodymium, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Medan Datar vs Medan Radial Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan bentuk sepatu kutub melengkung terhadap kelancaran torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa celah udara seragam menjaga arah B selalu tegak lurus permukaan rotor.</p>
  <h4>Poin bahasan</h4><p>Pada medan datar, torsi turun mengikuti sin(theta); pada medan radial stator melengkung, kawat selalu memotong fluks tegak lurus sehingga torsi datar mendekati nilai konstan sepanjang busur kutub.</p>
  <h4>Definisi &amp; notasi</h4><p>B_radial ≈ konstan sepanjang busur kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati profil permukaan magnet stator (datar vs cekung). 2. Perkirakan besar sudut busur kutub di mana kawat aktif mengalami B maksimum. 3. Bandingkan lebar celah udara terhadap ketebalan magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: magnet lengkung yang membungkus 130° di kiri dan kanan menjaga kawat aktif memotong medan tegak lurus selama 72% putaran penuh. Latihan: mengapa sepatu kutub tidak boleh menutup 180° penuh hingga saling bersentuhan? (Kunci: agar jalur fluks magnetik tidak langsung memintas dari Utara ke Selatan tanpa melewati rotor). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan medan datar vs medan radial celah udara dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep medan datar vs medan radial celah udara di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada medan datar vs medan radial celah udara, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Fluks Magnetik (Phi) dan Celah Udara (Air Gap)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fluks total Phi = B·A dan menjelaskan hambatan magnetik celah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa celah udara dibuat sekecil mungkin tanpa menyentuh rotor.</p>
  <h4>Poin bahasan</h4><p>Udara memiliki permeabilitas sangat rendah dibanding besi sehingga celah udara menjadi penentu utama penurunan B; prinsip kekekalan fluks Phi pada rangkaian magnetik sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Phi = integral(B·dA) ≈ B_g · A_kutub (weber, Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung luas penampang kutub stator A_kutub. 2. Kalikan dengan B_g di celah udara untuk memperoleh fluks per kutub Phi. 3. Jaga celah udara mekanis minimal (mis. 0,3–1,0 mm) agar fluks tidak bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kutub magnet seluas 4 × 3 cm (0,0012 m^2) dengan B_g = 0,25 T menghasilkan fluks Phi = 3,0 × 10^-4 Wb (0,3 mWb). Latihan: apa akibat langsung pada torsi jika celah udara diperlebar dari 0,5 mm menjadi 3,0 mm? (Kunci: medan B_g turun tajam sehingga torsi motor ikut melemah). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan konsep fluks magnetik (phi) dan celah udara (air gap) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep konsep fluks magnetik (phi) dan celah udara (air gap) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada konsep fluks magnetik (phi) dan celah udara (air gap), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Jalur Balik Fluks (Back-Iron / Yoke Stator)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi rangka silinder baja tipis di bagian luar magnet stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan peran stator housing sebagai jalur reluktansi rendah penutup rangkaian magnetik.</p>
  <h4>Poin bahasan</h4><p>Tanpa back-iron baja, garis medan kembali lewat udara dengan reluktansi tinggi; casing besi lunak memusatkan fluks ke rotor dan sekaligus berfungsi sebagai perisai medan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Reluktansi R_m = L / (mu_0·mu_r·A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa ketebalan dinding baja casing luar stator. 2. Pastikan bahan bersifat feromagnetik lunak (bukan aluminium atau plastik). 3. Amati kenaikan medan celah udara ketika magnet dipasang di dalam tabung besi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan magnet ferit stator di dalam kaleng baja lunak tipis meningkatkan medan magnet celah udara secara signifikan dibanding menahan magnet di rangka plastik. Latihan: mengapa rangka plastik tidak membantu memperkecil reluktansi magnetik? (Kunci: plastik memiliki mu_r ≈ 1 seperti udara). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan jalur balik fluks (back-iron / yoke stator) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep jalur balik fluks (back-iron / yoke stator) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada jalur balik fluks (back-iron / yoke stator), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Pengukuran Medan Stator dengan Hall Sensor</h3></summary>
  <p><strong>Catatan:</strong> Memberikan langkah verifikasi eksperimental besar medan B di celah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur B_g menggunakan gaussmeter atau sensor Hall murah secara akurat.</p>
  <h4>Poin bahasan</h4><p>Posisi ujung sensor tepat tegak lurus garis medan; pengukuran di tengah dan tepi kutub untuk mengecek keseragaman (fringing); pencatatan dalam mT atau tesla.</p>
  <h4>Definisi &amp; notasi</h4><p>B_ukur = V_Hall / sensitivitas sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalibrasi nol sensor Hall jauh dari magnet. 2. Sisipkan ujung probe ke tengah celah udara tegak lurus arah fluks. 3. Geser ke kiri/kanan untuk memeriksa distribusi dan hitung rata-rata B_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: probe Hall di tengah celah udara membaca 210 mT dan di tepi 140 mT, sehingga rata-rata efektifnya sekitar 185 mT untuk dimasukkan ke rumus torsi. Latihan: mengapa pembacaan sensor bisa jauh lebih kecil jika ujung probe miring 45° terhadap medan? (Kunci: sensor hanya mengukur komponen tegak lurus B·cos(45°)). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan praktik pengukuran medan stator dengan hall sensor dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan praktik pengukuran medan stator dengan hall sensor di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan praktik pengukuran medan stator dengan hall sensor, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peran Inti Besi Lunak (Feromagnetik) dan Laminasi</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa kumparan motor nyata dililitkan pada inti baja berlapis, bukan di udara kosong.</p>
  <details>
  <summary><h3>A. Penguatan Medan oleh Permeabilitas Relatif Inti (mu_r)</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas fungsi inti besi lunak sebagai pemusat fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kenaikan tajam kerapatan fluks B dengan inti feromagnetik.</p>
  <h4>Poin bahasan</h4><p>Baja silikon lunak memiliki mu_r ratusan hingga ribuan; memperkecil celah udara efektif dan mengarahkan fluks tepat ke sisi kawat aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>B = mu_0·mu_r·H.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan desain inti udara (coreless) terhadap inti besi. 2. Perhatikan bahwa pada motor utuh, celah udara tetap membatasi penguatan total B. 3. Gunakan besi lunak agar cepat kehilangan magnet saat arus dibalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inti udara menghasilkan B beberapa mT saja, sedangkan inti besi lunak di stator ber-back-iron mengangkat B celah udara ke ratusan mT. Latihan: mengapa baja keras magnet permanen tidak boleh dipakai sebagai inti rotor? (Kunci: sifat histeresisnya tinggi sehingga susah membalik polaritas magnetik dengan cepat). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan penguatan medan oleh permeabilitas relatif inti (mu_r) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep penguatan medan oleh permeabilitas relatif inti (mu_r) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada penguatan medan oleh permeabilitas relatif inti (mu_r), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Saturasi Magnetik dan Batas Linearitas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batas atas kenaikan B ketika seluruh domain magnetik inti telah sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa menggandakan arus pada kondisi saturasi tidak lagi menggandakan torsi.</p>
  <h4>Poin bahasan</h4><p>Kurva B–H melandai setelah titik lutut (knee); baja listrik jenuh sekitar 1,5–2,0 T; pemanasan tak perlu bila memaksa arus melampaui batas saturasi.</p>
  <h4>Definisi &amp; notasi</h4><p>B_sat baja silikon ≈ 1,6–2,0 T.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan nilai B_g operasi berada jauh di bawah ambang saturasi inti. 2. Perhatikan bahwa kenaikan arus berlebih hanya menaikkan rugi panas I^2·R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada arus 1–2 A torsi naik linier; pada arus 10 A inti jenuh sehingga torsi hanya naik tipis sementara suhu melonjak drastis. Latihan: apa makna fisik dari kondisi saturasi magnetik? (Kunci: hampir seluruh domain magnetik material sudah tersusun sejajar dengan medan luar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan saturasi magnetik dan batas linearitas dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep saturasi magnetik dan batas linearitas di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada saturasi magnetik dan batas linearitas, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Histeresis saat Polaritas Rotor Berbalik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sumber panas yang timbul dari gesekan domain magnetik bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan luas loop B–H dan frekuensi putaran f terhadap rugi histeresis.</p>
  <h4>Poin bahasan</h4><p>Setiap satu putaran motor, inti rotor mengalami pembalikan kutub; daya rugi proporsional frekuensi f (Steinmetz kualitatif); pemilihan baja silikon ber-loop sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>P_h ~ f · B_max^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih bahan inti dengan koersivitas H_c rendah. 2. Perkirakan kenaikan rugi inti saat kecepatan motor dinaikkan dua kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat putaran dinaikkan dari 1.000 rpm ke 3.000 rpm, laju pembalikan fluks di inti rotor naik tiga kali lipat sehingga rugi histeresis ikut naik kira-kira tiga kali lipat. Latihan: bagian motor mana yang paling merasakan pembalikan fluks magnetik terus-menerus pada motor DC? (Kunci: inti rotor/armatur yang berputar melintasi kutub tetap stator). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan rugi histeresis saat polaritas rotor berbalik dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep rugi histeresis saat polaritas rotor berbalik di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada rugi histeresis saat polaritas rotor berbalik, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Arus Eddy dan Pentingnya Struktur Inti Berlapis (Laminasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arus pusar terinduksi di dalam logam konduktif inti dan cara menekannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa menumpuk lembaran baja tipis berisolasi memangkas rugi arus eddy.</p>
  <h4>Poin bahasan</h4><p>Arus eddy memicu panas I^2·R tanpa torsi berguna; memotong tebal inti menjadi pelat tipis (laminasi) menaikkan hambatan jalur arus eddy secara drastis (P_e ~ t^2).</p>
  <h4>Definisi &amp; notasi</h4><p>P_e ~ f^2 · B_max^2 · t^2 (t = tebal pelat laminasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati garis-garis tipis berlapis pada inti besi rotor motor DC nyata. 2. Bandingkan ketebalan 0,5 mm laminasi terhadap inti padat 5 mm (rugi eddy turun 100 kali!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti inti padat 5 mm dengan 10 pelat laminasi berisolasi masing-masing 0,5 mm memangkas rugi arus eddy secara teoretis hingga faktor (0,5/5)^2 = 1/100. Latihan: mengapa lembaran laminasi harus dilapisi pernis isolasi tipis? (Kunci: agar arus eddy tidak melompat antar-pelat membentuk kembali jalur padat besar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan arus eddy dan pentingnya struktur inti berlapis (laminasi) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep arus eddy dan pentingnya struktur inti berlapis (laminasi) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada arus eddy dan pentingnya struktur inti berlapis (laminasi), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Gaya Tarik Reluktansi (Cogging) dan Kehalusan Putar</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan getaran kecil saat poros diputar tangan dalam keadaan mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cogging torque dari torsi elektromagnetik arus.</p>
  <h4>Poin bahasan</h4><p>Gigi besi rotor tertarik ke tepi magnet stator meski arus nol; terasa seperti 'klik' saat poros diputar pelan; dapat dikurangi dengan slot miring (skewing) atau desain coreless.</p>
  <h4>Definisi &amp; notasi</h4><p>Cogging torque = variasi energi magnetik terhadap sudut saat I = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Putar poros motor mati perlahan dengan jari untuk merasakan efek cogging. 2. Amati perbedaan antara motor berinti besi dan motor coreless yang berputar mulus tanpa hambatan klik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor getar ponsel berinti besi kecil memiliki cogging terasa, sedangkan motor optik presisi sering memakai desain coreless untuk gerak sangat halus. Latihan: apakah cogging torque membutuhkan arus listrik baterai? (Kunci: tidak, cogging murni berasal dari gaya tarik magnet stator ke gigi besi rotor). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan gaya tarik reluktansi (cogging) dan kehalusan putar dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep gaya tarik reluktansi (cogging) dan kehalusan putar di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada gaya tarik reluktansi (cogging) dan kehalusan putar, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hukum Induksi Faraday dan Gaya Gerak Listrik Balik (Back-EMF)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan gerak putar rotor kembali ke rangkaian listrik melalui munculnya tegangan balik E_b.</p>
  <details>
  <summary><h3>A. Asal Fisik Back-EMF dari Hukum Faraday</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tegangan terinduksi dari laju perubahan fluks magnetik yang melingkupi kumparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung GGL balik rata-rata dan sesaat pada rotor berputar.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday epsilon = -d(Phi_total)/dt; tanda minus Lenz (selalu melawan penyebab gerak); kesetaraan dengan rumus GGL gerak B·L·v.</p>
  <h4>Definisi &amp; notasi</h4><p>E_b = k_e · omega (volt, V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis fluks magnetik Phi(theta) = N·B·A·cos(theta). 2. Turunkan terhadap waktu: epsilon = N·B·A·omega·sin(theta). 3. Perhatikan nilai puncaknya sebanding langsung dengan kecepatan sudut omega.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kumparan N = 50, A = 0,0012 m^2, B = 0,25 T berputar 100 rad/s menghasilkan puncak GGL balik E_max = 50 × 0,25 × 0,0012 × 100 = 1,50 V. Latihan: berapa nilai back-EMF ketika rotor diam (omega = 0)? (Kunci: 0 V). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan asal fisik back-emf dari hukum faraday dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep asal fisik back-emf dari hukum faraday di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada asal fisik back-emf dari hukum faraday, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Rangkaian Ekivalen Motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sumber baterai V, hambatan R, dan back-EMF E_b dalam satu persamaan Kirchhoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus armatur I pada berbagai kondisi kecepatan putar.</p>
  <h4>Poin bahasan</h4><p>Model tunak: V = E_b + I·R → I = (V - E_b) / R; saat start (E_b = 0), arus awal I_start = V/R sangat besar; saat berputar cepat, E_b mendekati V sehingga arus mengecil otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>I = (V - k_e·omega) / R.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tegangan baterai V dan hambatan R. 2. Hitung E_b = k_e·omega pada kecepatan saat itu. 3. Hitung arus armatur I = (V - E_b)/R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 6 V, R = 2 ohm, dan E_b = 4 V menarik arus operasi hanya (6 - 4)/2 = 1,0 A; namun saat baru dinyalakan dari diam (E_b = 0), arus sesaat melonjak ke 6/2 = 3,0 A. Latihan: mengapa lampu ruangan sedikit meredup sesaat ketika motor besar mulai dinyalakan? (Kunci: karena lonjakan arus start I = V/R saat back-EMF masih nol). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan persamaan rangkaian ekivalen motor dc dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep persamaan rangkaian ekivalen motor dc di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada persamaan rangkaian ekivalen motor dc, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Kesetaraan Konstanta k_t = k_e</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara elegan hukum kekekalan energi di dalam motor listrik ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa daya listrik E_b·I identik dengan daya mekanik tau·omega.</p>
  <h4>Poin bahasan</h4><p>Daya listrik ke mekanik = E_b·I = (k_e·omega)·I; daya mekanik = tau·omega = (k_t·I)·omega; pembatalan I·omega menghasilkan k_e = k_t dalam SI.</p>
  <h4>Definisi &amp; notasi</h4><p>k_t (N·m/A) = k_e (V·s/rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur kecepatan tanpa beban pada tegangan V untuk menaksir k_e ≈ V / omega_0. 2. Gunakan nilai numerik k_e tersebut langsung sebagai k_t untuk memperkirakan torsi macet tau_stall = k_t · (V/R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 6 V berputar bebas 300 rad/s (2.865 rpm) memberi k_e ≈ 6/300 = 0,020 V·s/rad; berarti k_t ≈ 0,020 N·m/A. Latihan: jika hambatan motor 2 ohm, perkirakan torsi macetnya pada 6 V. (Kunci: I_stall = 3 A → tau_stall = 0,020 × 3 = 0,060 N·m). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan pembuktian kesetaraan konstanta k_t = k_e dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep pembuktian kesetaraan konstanta k_t = k_e di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada pembuktian kesetaraan konstanta k_t = k_e, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku Self-Regulating Motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keajaiban umpan-balik alami pada motor DC ketika beban berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis respons arus dan back-EMF saat beban poros mendadak ditambah.</p>
  <h4>Poin bahasan</h4><p>Beban naik → kecepatan omega turun sedikit → E_b turun → arus I = (V - E_b)/R otomatis naik → torsi tau = k_t·I naik menyeimbangkan beban baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan-balik negatif intrinsik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri rantai sebab-akibat saat beban dinaikkan. 2. Hitung penurunan kecepatan dan kenaikan arus hingga tercapai keseimbangan torsi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika roda mainan mulai menanjak, putaran melambat sedikit dari 300 ke 240 rad/s, E_b turun dari 6,0 ke 4,8 V, arus naik otomatis untuk memberi torsi tambahan mendaki. Latihan: mengapa motor DC bisa terbakar jika beban terlalu berat hingga poros terkunci berhenti? (Kunci: E_b jatuh ke nol sehingga arus macet I = V/R mengalir terus menerus memanaskan lilitan). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan perilaku self-regulating motor dc dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep perilaku self-regulating motor dc di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada perilaku self-regulating motor dc, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Motor Menjadi Generator Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat reversibel penuh sistem elektromagnetik motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arah aliran arus saat poros dipaksa berputar lebih cepat dari kecepatan tanpa beban.</p>
  <h4>Poin bahasan</h4><p>Jika gaya luar memutar poros sehingga E_b lebih besar dari V, arus berbalik arah I = (E_b - V)/R dan mengisi kembali baterai (pengereman regeneratif).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode motor: V lebih besar dari E_b; Mode generator: E_b lebih besar dari V.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan nilai E_b dan tegangan terminal V. 2. Jika E_b melebihi V, tandai aliran daya berbalik dari mekanik kembali ke listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sepeda listrik menuruni bukit curam, roda memutar motor hingga E_b lebih tinggi daripada tegangan baterai sehingga energi gerak diubah kembali mengisi baterai. Latihan: mengapa dua motor DC mainan yang porosnya disambung langsung dapat saling menyalakan LED? (Kunci: motor yang diputar tangan bekerja sebagai generator karena hukum Faraday). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan transisi motor menjadi generator listrik dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep transisi motor menjadi generator listrik di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada transisi motor menjadi generator listrik, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Hubungan Tegangan, Kecepatan, Arus, dan Beban (Kurva T–omega)</h2></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan garis lurus karakteristik motor DC magnet permanen yang sangat berguna dalam perancangan.</p>
  <details>
  <summary><h3>A. Menurunkan Kurva Kecepatan vs Torsi (omega–tau)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rumus back-EMF dan torsi menjadi satu persamaan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar garis lurus hubungan antara kecepatan putar dan torsi beban.</p>
  <h4>Poin bahasan</h4><p>Substitusi I = tau/k_t ke V = k_e·omega + I·R menghasilkan omega = (V/k_e) - (R/(k_t·k_e))·tau.</p>
  <h4>Definisi &amp; notasi</h4><p>omega = omega_0 · (1 - tau / tau_stall).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan titik potong sumbu kecepatan (omega_0 ≈ V/k_e saat tau = 0). 2. Tentukan titik potong sumbu torsi (tau_stall = k_t·V/R saat omega = 0). 3. Tarik garis lurus penghubung kedua titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 6 V, R = 2 ohm, k_t = k_e = 0,02 SI memiliki omega_0 = 300 rad/s dan tau_stall = 0,060 N·m. Pada beban tau = 0,020 N·m, kecepatannya turun ke 300×(1 - 1/3) = 200 rad/s. Latihan: berapa arus pada titik beban tersebut? (Kunci: I = 0,020/0,020 = 1,0 A). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menurunkan kurva kecepatan vs torsi (omega–tau) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep menurunkan kurva kecepatan vs torsi (omega–tau) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada menurunkan kurva kecepatan vs torsi (omega–tau), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Titik Daya Mekanik Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kalkulus pada beban berapa motor menghasilkan tenaga mekanik terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung P_max = (tau_stall · omega_0) / 4.</p>
  <h4>Poin bahasan</h4><p>Daya P = tau·omega berbentuk parabola simetris; mencapai puncak tepat di separuh kecepatan tanpa beban (omega = omega_0/2) dan separuh torsi macet (tau = tau_stall/2); efisiensi listrik di titik ini hanya 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>P_max = V^2 / (4·R) pada tau = tau_stall/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung omega_0 dan tau_stall. 2. Evaluasi titik tengah keduanya. 3. Hitung P_max = 0,25 × tau_stall × omega_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan omega_0 = 300 rad/s dan tau_stall = 0,060 N·m, daya mekanik maksimum adalah 0,25 × 0,060 × 300 = 4,5 W (terjadi pada 150 rad/s, torsi 0,030 N·m, arus 1,5 A, efisiensi listrik 50%). Latihan: mengapa motor tidak ideal dijalankan terus pada titik daya maksimum? (Kunci: separuh energi hilang sebagai panas 4,5 W di lilitan). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menentukan titik daya mekanik maksimum dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep menentukan titik daya mekanik maksimum di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada menentukan titik daya mekanik maksimum, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Arus dan Efisiensi terhadap Torsi Beban</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan posisi titik efisiensi puncak terhadap titik daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa efisiensi puncak terletak jauh di area beban ringan (arus rendah).</p>
  <h4>Poin bahasan</h4><p>Arus naik lurus bersama torsi; rugi tembaga I^2·R naik kuadratik; efisiensi maksimum selalu terjadi di dekat omega tinggi (sekitar 80–90% omega_0) pada motor kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>eta = P_mekanik / (V·I) = (tau·omega) / (V·I).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung V·I, P_out = tau·omega, dan rasio eta pada beberapa beban (10%, 25%, 50%, 75% tau_stall). 2. Plot kurva berbentuk kubah efisiensi dan identifikasi titik operasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila rugi mekanik diabaikan, pada beban 20% tau_stall (omega = 80% omega_0), efisiensi listrik mencapai 80% jauh lebih tinggi dibanding 50% pada daya maksimum. Latihan: mengapa efisiensi jatuh kembali ke nol saat beban terlalu ringan (tau mendekati nol)? (Kunci: karena seluruh daya hanya habis melawan rugi gesekan internal tanpa daya keluaran poros). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan kurva arus dan efisiensi terhadap torsi beban dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep kurva arus dan efisiensi terhadap torsi beban di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada kurva arus dan efisiensi terhadap torsi beban, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Mengubah Tegangan Suplai V terhadap Kurva</h3></summary>
  <p><strong>Catatan:</strong> Mengamati pergeseran sejajar garis T–omega ketika baterai diganti dari 3 V ke 6 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi kecepatan dan torsi baru saat tegangan sumber diubah.</p>
  <h4>Poin bahasan</h4><p>Menaikkan tegangan menggeser seluruh garis sejajar ke atas/kanan: omega_0 dan tau_stall keduanya naik linear bersama V; kemiringan kurva (-R/k^2) tetap sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan m = -R / (k_t·k_e) tidak bergantung pada V.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung omega_0 baru dan tau_stall baru sebanding rasio V_baru / V_lama. 2. Pastikan arus dan panas pada beban baru masih aman bagi kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan V dari 3 V ke 6 V menggandakan kecepatan tanpa beban dari 150 menjadi 300 rad/s dan torsi macet dari 0,030 menjadi 0,060 N·m. Latihan: apakah mengubah tegangan baterai mengubah konstanta torsi k_t motor magnet permanen? (Kunci: tidak, k_t hanya bergantung pada geometri dan magnet stator). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan pengaruh mengubah tegangan suplai v terhadap kurva dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep pengaruh mengubah tegangan suplai v terhadap kurva di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada pengaruh mengubah tegangan suplai v terhadap kurva, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Cara Membaca Datasheet Motor DC Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tabel angka komersial ke parameter fisika model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R dan k_t dari empat angka standar datasheet (V_nom, I_0, omega_0, tau_stall).</p>
  <h4>Poin bahasan</h4><p>Penggunaan titik tanpa beban dan titik macet untuk mengekstrak seluruh kurva performa motor nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>k_t ≈ tau_stall / I_stall; R ≈ V_nom / I_stall.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat tegangan nominal, arus macet, torsi macet, dan kecepatan kosong. 2. Hitung R dan k_t. 3. Bangun kurva estimasi T–omega dan efisiensi untuk memilih rasio roda gigi yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 6 V dengan arus macet 2,0 A dan torsi macet 0,040 N·m memberi R = 3,0 ohm dan k_t = 0,020 N·m/A. Latihan: mengapa dua angka 'tegangan nominal' dan 'putaran tanpa beban' saja sudah cukup memperkirakan k_e? (Kunci: karena pada tanpa beban E_b ≈ V_nom sehingga k_e ≈ V_nom / omega_0). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan cara membaca datasheet motor dc kecil dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan cara membaca datasheet motor dc kecil di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan cara membaca datasheet motor dc kecil, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Rasio Roda Gigi (Gearbox) dan Penyesuaian Beban</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa motor kecil berputar cepat namun bertorsi kecil sehingga membutuhkan transmisi roda gigi.</p>
  <details>
  <summary><h3>A. Trade-off Kecepatan vs Torsi pada Rasio G</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum kekekalan daya ideal pada pasangan roda gigi reduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi dan kecepatan keluaran setelah reduksi rasio G.</p>
  <h4>Poin bahasan</h4><p>Kecepatan turun dibagi G; torsi naik dikali G × efisiensi gearbox eta_g; menyesuaikan beban mekanik ke daerah efisiensi puncak motor.</p>
  <h4>Definisi &amp; notasi</h4><p>omega_out = omega_m / G; tau_out = tau_m · G · eta_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan rasio reduksi G = z_out / z_in. 2. Hitung kecepatan poros keluaran dan torsi yang tersedia. 3. Pastikan daya keluaran selalu lebih kecil dari daya poros motor akibat rugi gesekan gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 3.000 rpm ber-torsi 10 mN·m dihubungkan ke gearbox G = 10 dengan eta_g = 0,85 menghasilkan putaran 300 rpm dan torsi 85 mN·m. Latihan: jika rasio reduksi G diperbesar dua kali, apa yang terjadi pada daya ideal poros? (Kunci: tetap sama, karena torsi naik dua kali sementara kecepatan turun setengahnya). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan trade-off kecepatan vs torsi pada rasio g dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep trade-off kecepatan vs torsi pada rasio g di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada trade-off kecepatan vs torsi pada rasio g, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Motor di Daerah Efisiensi Tinggi Lewat Gearbox</h3></summary>
  <p><strong>Catatan:</strong> Menghindari motor bekerja lambat dan panas akibat beban langsung terlalu berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio G agar torsi motor berada di kisaran 15–30% tau_stall.</p>
  <h4>Poin bahasan</h4><p>Perbandingan langsung penggerak direct-drive (motor tersiksa panas) vs geared (motor berputar cepat ringan dan hemat baterai).</p>
  <h4>Definisi &amp; notasi</h4><p>Target kerja: tau_motor ≈ tau_beban / (G·eta_g).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan torsi beban nyata dan kecepatan putar yang dibutuhkan alat. 2. Hitung rasio G yang menempatkan arus motor jauh di bawah batas termal dan mendekati efisiensi puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mobil mainan butuh torsi roda 0,10 N·m; direct-drive memaksa motor macet dan panas, sedangkan gearbox G = 20 menurunkan beban motor menjadi hanya 5 mN·m (ringan dan irit baterai). Latihan: mengapa tidak ada satu motor pun yang sanggup menghemat baterai di segala beban tanpa penyesuaian rasio transmisi? (Kunci: karena efisiensi puncak hanya berada pada pita sempit kecepatan-torsi tertentu). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menjaga motor di daerah efisiensi tinggi lewat gearbox dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep menjaga motor di daerah efisiensi tinggi lewat gearbox di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada menjaga motor di daerah efisiensi tinggi lewat gearbox, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Inersia Pantul (Reflected Inertia) pada Poros Motor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak besar rasio reduksi terhadap kemudahan motor berakselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung J_refleksi = J_beban / G^2.</p>
  <h4>Poin bahasan</h4><p>Penurunan kuadratik inersia beban yang dirasakan motor; alasan gearbox mempermudah kendali start-stop presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>J_total = J_motor + J_beban / G^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung momen inersia beban. 2. Bagi dengan kuadrat rasio reduksi G^2. 3. Jumlahkan dengan inersia rotor motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda berat dengan J_beban = 4,0×10^-3 kg·m^2 melalui gearbox G = 20 hanya terasa sebagai 4,0×10^-3 / 400 = 1,0×10^-5 kg·m^2 di poros motor. Latihan: jika G diubah dari 5 menjadi 10, berkurang berapa kali inersia pantulnya? (Kunci: 4 kali lebih kecil karena faktor G^2). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan inersia pantul (reflected inertia) pada poros motor dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep inersia pantul (reflected inertia) pada poros motor di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada inersia pantul (reflected inertia) pada poros motor, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Mekanik Transmisi dan Jenis Gearbox Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi perkiraan spur gear, planetary, dan worm gear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhitungkan kerugian nyata pada perhitungan akhir daya baterai.</p>
  <h4>Poin bahasan</h4><p>Spur gear satu tingkat (~90–95%); multi-tingkat (dikalikan tiap tahap); worm gear (rasio tinggi tapi efisiensi rendah ~50–70% dan dapat mengunci sendiri).</p>
  <h4>Definisi &amp; notasi</h4><p>eta_total = eta_motor × eta_gearbox.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan efisiensi tiap tingkat roda gigi secara beruntun. 2. Gunakan efisiensi total untuk menaksir arus baterai aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor efisien 70% dipadukan gearbox 3 tahap masing-masing 90% (0,9^3 = 0,729) menghasilkan efisiensi sistem total 0,70 × 0,729 = 51%. Latihan: jenis roda gigi mana yang tidak mudah diputar balik dari sisi poros keluaran (self-locking)? (Kunci: worm gear / roda gigi cacing). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan rugi mekanik transmisi dan jenis gearbox sederhana dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep rugi mekanik transmisi dan jenis gearbox sederhana di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada rugi mekanik transmisi dan jenis gearbox sederhana, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Gearbox untuk Proyek Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hitungan torsi, kecepatan, dan rugi baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rasio reduksi G secara cepat untuk prototipe kendaraan/alat.</p>
  <h4>Poin bahasan</h4><p>Langkah 3 tahap: hitung kebutuhan roda → pilih motor uji → hitung rasio G = omega_m / omega_roda dan periksa torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist: G, eta_g, I_operasi, suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan kecepatan jalan dan torsi tanjakan sama-sama tercapai. 2. Uji ukur arus nyata saat prototipe berjalan membawa beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prototipe robot pemilah memakai motor 6 V N20 rasio 1:50 untuk menjaga arus operasi di bawah 0,15 A dengan daya tahan baterai beberapa jam. Latihan: apa dampak jika rasio G dipilih terlalu besar? (Kunci: torsi berlimpah tetapi kecepatan gerak alat menjadi sangat lambat). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan pemilihan gearbox untuk proyek sederhana dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan pemilihan gearbox untuk proyek sederhana di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan pemilihan gearbox untuk proyek sederhana, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Mengapa Motor Efisien (dan Ke Mana Rugi Energi Pergi)</h2></summary>
<p><strong>Catatan:</strong> Membedah keempat sumber kerugian energi utama dan alasan motor listrik jauh melampaui efisiensi mesin bakar.</p>
  <details>
  <summary><h3>A. Empat Sumber Utama Kerugian Energi Motor DC</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan rugi listrik, rugi inti magnetik, dan rugi mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kontribusi rugi tembaga, inti, sikat, dan gesekan.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga I^2·R (dominan saat beban berat); rugi inti besi/histeresis &amp; eddy (naik bersama kecepatan); rugi kontak sikat (V_sikat·I); rugi gesekan bantalan &amp; angin.</p>
  <h4>Definisi &amp; notasi</h4><p>P_in = P_out + P_Cu + P_inti + P_sikat + P_mek.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur daya masuk V·I dan daya poros keluaran tau·omega. 2. Hitung selisihnya sebagai rugi total. 3. Pisahkan I^2·R untuk menilai porsi panas kumparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 6 V menarik 1,0 A (6,0 W) menghasilkan 4,0 W mekanik; rugi total 2,0 W terbagi misalnya 1,2 W tembaga, 0,3 W inti, 0,3 W sikat, dan 0,2 W gesekan. Latihan: rugi mana yang paling cepat melonjak bila arus beban dinaikkan dua kali lipat? (Kunci: rugi tembaga I^2·R karena naik empat kali lipat). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan empat sumber utama kerugian energi motor dc dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep empat sumber utama kerugian energi motor dc di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada empat sumber utama kerugian energi motor dc, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Motor Listrik Lebih Efisien daripada Mesin Kalor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan batas Carnot termodinamika terhadap konversi langsung elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual keunggulan efisiensi motor 70–95% dibanding mesin bensin 25–35%.</p>
  <h4>Poin bahasan</h4><p>Mesin bakar dibatasi efisiensi Carnot (1 - T_c/T_h) dan kerugian panas buang; motor listrik mengubah energi teratur (listrik) langsung menjadi energi teratur (gerak) tanpa melalui panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ideal konversi elektromagnetik mendekati 100% (tanpa batas Carnot).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan jalur transformasi energi kedua sistem. 2. Catat bahwa kerugian motor listrik hanyalah efek parasitik yang bisa diperkecil dengan desain baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor traksi EV modern dapat mencapai efisiensi lebih dari 90%, sementara mesin pembakaran dalam jarang melampaui 40% di kondisi jalan nyata. Latihan: mengapa motor listrik tidak dibatasi oleh hukum efisiensi Carnot? (Kunci: karena bukan merupakan mesin kalor yang bekerja memindahkan panas antara dua tandon suhu). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mengapa motor listrik lebih efisien daripada mesin kalor dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep mengapa motor listrik lebih efisien daripada mesin kalor di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada mengapa motor listrik lebih efisien daripada mesin kalor, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Efisiensi Nyata Purwarupa Motor Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengujian laboratorium meja sederhana memakai beban angkat tali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya mekanik dari massa beban m yang ditarik naik setinggi h dalam waktu t.</p>
  <h4>Poin bahasan</h4><p>Pengukuran V, I dengan multimeter; pengukuran m, g, h, t dengan penggaris dan stopwatch; perhitungan P_out = (m·g·h)/t.</p>
  <h4>Definisi &amp; notasi</h4><p>eta = ((m·g·h)/t) / (V·I) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lilitkan benang pada poros motor untuk mengangkat beban kecil bermassa m. 2. Catat waktu t untuk ketinggian h pada kondisi kecepatan mantap. 3. Catat V dan I serentak lalu hitung eta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 6 V, 0,4 A (2,4 W) mengangkat beban 0,10 kg setinggi 0,80 m dalam 1,0 s → P_out = 0,10 × 9,81 × 0,80 = 0,785 W → efisiensi eta = 32,7% (khas motor rakitan edukasi). Latihan: mengapa pengukuran tidak boleh diambil saat benang baru mulai bergerak dari diam? (Kunci: karena sebagian daya dipakai untuk akselerasi awal sehingga bukan kondisi tunak). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mengukur efisiensi nyata purwarupa motor sederhana dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep mengukur efisiensi nyata purwarupa motor sederhana di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada mengukur efisiensi nyata purwarupa motor sederhana, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Sederhana Meningkatkan Efisiensi Motor Rakitan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan empat modifikasi murah yang langsung menaikkan performa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih perbaikan berdampak terbesar sesuai sumber rugi utama.</p>
  <h4>Poin bahasan</h4><p>Perkuat magnet stator (NdFeB), perkecil celah udara, rapikan lilitan dan pakai kawat sedikit lebih tebal (turunkan R), kurangi gesekan poros/sikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas: reduksi celah udara &amp; R terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan audit sumber rugi terbesar (panas di kawat vs seret di poros). 2. Perbaiki satu faktor tiap uji coba lalu ukur ulang arus tanpa beban dan daya angkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti kawat penopang bengkok yang seret dengan bushing licin langsung menurunkan arus tanpa beban dari 0,30 A menjadi 0,12 A. Latihan: langkah mana yang paling efektif untuk mengurangi rugi panas tembaga tanpa mengurangi ukuran motor? (Kunci: memperbesar diameter kawat atau memperkuat magnet stator sehingga arus kerja lebih kecil). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan strategi sederhana meningkatkan efisiensi motor rakitan dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep strategi sederhana meningkatkan efisiensi motor rakitan di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada strategi sederhana meningkatkan efisiensi motor rakitan, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Ideal vs Motor Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ekspektasi ilmiah saat membandingkan rumus buku dengan alat rakitan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan selisih angka teori terhadap hasil ukur meja.</p>
  <h4>Poin bahasan</h4><p>Faktor nyata penyebab selisih: fringing medan stator, resistansi kontak sikat tinggi, ketidakrapian lilitan, dan gesekan bantalan sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi empiris k_exp = tau_ukur / tau_teori.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung prediksi teori dulu sebagai tolok ukur. 2. Ukur hasil nyata dan bandingkan rasionya. 3. Catat tiga penyebab deviasi terbesar pada laporan eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: torsi teori 15 mN·m menghasilkan torsi nyata 10 mN·m (faktor realisasi 67%), terutama akibat celah udara yang lebar dan gesekan sikat. Latihan: apakah selisih ini berarti hukum Lorentz salah? (Kunci: tidak, selisih muncul karena model ideal awal mengabaikan fringing, gesekan, dan rugi kontak). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan batas ideal vs motor nyata dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan batas ideal vs motor nyata di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan batas ideal vs motor nyata, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Panduan Merancang Purwarupa Motor DC Sederhana</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan seluruh teori Bab 1–14 menjadi prosedur rakit dan perhitungan langkah demi langkah.</p>
  <details>
  <summary><h3>A. Menentukan Spesifikasi Sasaran Purwarupa</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegangan, ukuran, dan biaya aman untuk proyek edukasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar spesifikasi singkat sebelum membeli bahan.</p>
  <h4>Poin bahasan</h4><p>Sumber daya 3–6 V (baterai AA/power supply terbatas arus); ukuran rotor 3–5 cm; tujuan demonstrasi putaran stabil dan pengukuran arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: V = 3 V, I_max ≤ 1,5 A, R ≈ 2–4 ohm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tegangan aman rendah (≤ 6 V). 2. Tentukan ukuran magnet stator yang tersedia. 3. Hitung target panjang lilitan berdasarkan hambatan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai dua baterai AA seri (3 V) dan dua magnet ferit balok kecil dengan rotor bingkai persegi 4 × 3 cm. Latihan: mengapa proyek pemula tidak dianjurkan langsung memakai adaptor daya 12 V arus besar? (Kunci: risiko kawat cepat panas terbakar jika rotor tersangkut). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menentukan spesifikasi sasaran purwarupa dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep menentukan spesifikasi sasaran purwarupa di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada menentukan spesifikasi sasaran purwarupa, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Lilitan, Diameter Kawat, dan Perkiraan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan hitungan pra-rakit sebelum menggulung kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi N, L_total, R, arus start, dan torsi teoritis.</p>
  <h4>Poin bahasan</h4><p>Langkah sistematis memakai rumus Bab 3–4 dengan nilai B_g magnet stator yang diketahui atau diukur.</p>
  <h4>Definisi &amp; notasi</h4><p>N → L_total → R → I_start → tau_max → tau_rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan N = 50–80 lilitan. 2. Hitung L_total dan R dari Bab 3.D. 3. Hitung I_start = V/R dan periksa batas termal. 4. Hitung tau_rata = 0,637·N·I·A·B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan V = 3 V, N = 60, R = 2,5 ohm (I_start = 1,2 A), A = 0,0012 m^2, dan B = 0,15 T, torsi puncak awal mencapai 6,5 mN·m (torsi rata-rata 4,1 mN·m). Latihan: jika N digandakan dengan kawat yang sama, apa yang terjadi pada I_start dan torsi start? (Kunci: L dan R naik 2×, I_start turun setengah, sehingga torsi start tetap hampir sama sementara panas turun!). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan perhitungan lilitan, diameter kawat, dan perkiraan torsi dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep perhitungan lilitan, diameter kawat, dan perkiraan torsi di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada perhitungan lilitan, diameter kawat, dan perkiraan torsi, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Poros, Penyangga, dan Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Memastikan stabilitas mekanis dan kelonggaran putar yang simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah perakitan rotor seimbang tanpa menggesek magnet.</p>
  <h4>Poin bahasan</h4><p>Jarak celah udara merata 1–2 mm; sumbu poros lurus melewati pusat massa; dudukan sikat fleksibel menekan ringan namun konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi mekanis celah udara &amp; keseimbangan statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji putar rotor bebas dengan tangan sebelum menyalakan daya. 2. Pastikan tidak ada bunyi gesekan logam atau magnet. 3. Seimbangkan posisi kawat agar poros tidak berat sebelah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih 1 mm pada posisi salah satu sisi kawat sudah cukup membuat kawat membentur magnet dan mengunci rotor. Latihan: mengapa tekanan sikat ke komutator tidak boleh terlalu kuat? (Kunci: karena gesekan mekanis besar akan memakan sebagian besar torsi motor kecil). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan konstruksi poros, penyangga, dan celah udara dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep konstruksi poros, penyangga, dan celah udara di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada konstruksi poros, penyangga, dan celah udara, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Awal, Pengukuran, dan Pencatatan Data</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan uji nyala aman dan mengambil data untuk dibandingkan terhadap teori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat V, I_start, I_0, putaran, dan gejala percikan atau panas.</p>
  <h4>Poin bahasan</h4><p>Penggunaan amperemeter seri dan voltmeter paralel; uji sebentar saat start untuk menghindari panas; pengamatan dengan kamera slow-motion atau takometer optik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel uji: V, I_0, N_rpm, suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan rangkaian benar sebelum menghubungkan baterai. 2. Ukur arus kosong I_0 dan kecepatan putar. 3. Bandingkan nilai terukur terhadap prediksi Bab 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: takometer optik membaca 1.800 rpm (188,5 rad/s) pada 3 V sehingga k_e empiris terhitung 3 / 188,5 = 0,016 V·s/rad. Latihan: jika motor hanya berdengung dan tidak berputar saat baterai dipasang, apa tiga hal pertama yang harus dicek? (Kunci: posisi awal sudut mati, kontak sikat/isolasi belum terkupas baik, dan arah magnet stator). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan pengujian awal, pengukuran, dan pencatatan data dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep pengujian awal, pengukuran, dan pencatatan data di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada pengujian awal, pengukuran, dan pencatatan data, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Kerja Proyek Magnetostatika Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan pengguna dari bahaya magnet kuat, panas kawat, dan baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa keselamatan dasar sebelum perakitan.</p>
  <h4>Poin bahasan</h4><p>Bahaya jepitan jari oleh magnet neodymium kuat; risiko percikan/luka bakar akibat hubung singkat baterai; perlindungan mata saat memotong kawat pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>K3 dasar laboratorium magnetostatika.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jauhkan magnet neodymium dari kartu magnetik dan perangkat elektronik sensitif. 2. Pasang sakelar atau cabut baterai saat melakukan penyesuaian rotor. 3. Jangan membiarkan rotor terkunci berarus lebih dari beberapa detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong kawat enamel berujung tajam dilakukan menghadap ke bawah sambil memakai kacamata pelindung. Latihan: mengapa baterai tidak boleh terhubung terus pada motor yang macet? (Kunci: arus hubung singkat tinggi dapat memanaskan kawat, sikat, bahkan merusak baterai). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan keselamatan kerja proyek magnetostatika sederhana dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep keselamatan kerja proyek magnetostatika sederhana di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada keselamatan kerja proyek magnetostatika sederhana, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Troubleshooting dan Kegagalan Umum Motor DC Sederhana</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis secara logis mengapa motor purwarupa lambat, panas, bergetar, atau gagal berputar.</p>
  <details>
  <summary><h3>A. Motor Tidak Berputar Sama Sekali</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri penyebab paling umum dari urutan pemeriksaan listrik lalu mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rangkaian putus dari gesekan berlebih dan posisi titik mati.</p>
  <h4>Poin bahasan</h4><p>Cek tegangan baterai, kontinuitas lilitan (ohmmeter), pengupasan isolasi email, kontak sikat, dan hambatan mekanis poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik: I = 0 (putus) vs I tinggi tapi diam (macet/gesekan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur arus saat daya menyala. 2. Bila I = 0, periksa kabel, sakelar, dan lapisan email yang belum bersih. 3. Bila I tinggi, segera matikan dan periksa apakah poros macet atau terjepit magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor terlihat tersambung rapi namun I = 0 A; pemeriksaan ohmmeter mengungkap lapisan pernis bening pada kawat as belum terkupas tuntas. Latihan: apa makna jika arus terukur normal tinggi tetapi motor hanya bergoyang sedikit tanpa berputar penuh? (Kunci: cincin belah/komutator salah posisi sudut sehingga torsi berbalik arah di tengah putaran). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan motor tidak berputar sama sekali dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep motor tidak berputar sama sekali di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada motor tidak berputar sama sekali, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Putaran Lambat dan Torsi Lemah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penyebab turunnya k_t atau tingginya hambatan rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan sumber pelemahan performa (baterai lemah, celah lebar, magnet terbalik).</p>
  <h4>Poin bahasan</h4><p>Tegangan drop baterai lama; celah udara terlalu lebar; satu pasang magnet dipasang saling menolak; jumlah lilitan terlalu sedikit atau salah arah sebagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji: bandingkan omega_0 ukur terhadap V/k_e.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tegangan baterai langsung saat motor BERJALAN (bukan saat kosong). 2. Cek apakah kedua kutub magnet stator benar saling tarik (Utara menghadap Selatan). 3. Periksa keseimbangan jumlah lilitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baterai tampak 3,0 V saat kosong, namun anjlok ke 1,8 V saat motor berjalan karena hambatan dalam baterai sudah besar (baterai habis). Latihan: apa yang terjadi pada medan di tengah rotor jika kedua magnet stator dipasang menghadap dengan kutub yang sama (U–U)? (Kunci: garis medan saling meniadakan di tengah sehingga torsi merosot hampir nol). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan putaran lambat dan torsi lemah dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep putaran lambat dan torsi lemah di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada putaran lambat dan torsi lemah, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Panas Berlebihan dan Bau Gosong pada Lilitan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan permanen akibat beban lebih atau hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan panas operasi wajar dari panas kegagalan termal.</p>
  <h4>Poin bahasan</h4><p>Rugi I^2·R akibat stall; isolasi terkelupas memicu short antar-lilitan; arus tanpa beban terlalu besar akibat gesekan bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang deteksi cepat: kawat terlalu panas untuk disentuh lebih dari 1 detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Segera putus daya bila tercium bau pernis panas. 2. Ukur hambatan lilitan dingin dan bandingkan terhadap nilai awal. 3. Periksa kelonggaran poros agar motor berputar bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hambatan motor turun tiba-tiba dari 2,5 ohm menjadi 0,8 ohm disertai panas ekstrem menandakan isolasi antar-lilitan sudah terbakar dan terhubung singkat. Latihan: mengapa hubung singkat sebagian lilitan justru menaikkan panas dan menurunkan torsi sekaligus? (Kunci: hambatan total turun menaikkan arus drastis sementara lilitan yang terhubung singkat tidak lagi ikut menghasilkan torsi efektif). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan panas berlebihan dan bau gosong pada lilitan dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep panas berlebihan dan bau gosong pada lilitan di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada panas berlebihan dan bau gosong pada lilitan, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Getaran Kuat dan Kebisingan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ketidakseimbangan rotor dan kelonggaran dudukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber getaran mekanis vs dengung elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Massa lilitan tak simetris; poros bengkok; celah udara timpang di satu sisi; cogging kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji statis: rotor harus diam di posisi mana pun bila diletakkan horisontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan poros rotor di atas dua rel datar sejajar; jika satu sisi selalu jatuh ke bawah, sisi itu terlalu berat. 2. Tambah sedikit pemberat penyeimbang atau rapikan gulungan. 3. Kencangkan dudukan magnet stator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: merapikan ujung kawat terurai yang menonjol 5 mm keluar langsung menurunkan getaran pada 2.000 rpm. Latihan: mengapa ketidakseimbangan kecil terasa jauh lebih parah saat putaran naik dua kali? (Kunci: gaya sentrifugal sebanding kuadrat kecepatan omega^2). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan getaran kuat dan kebisingan mekanis dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep getaran kuat dan kebisingan mekanis di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada getaran kuat dan kebisingan mekanis, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Matriks Gejala ke Akar Penyebab</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel pemecahan masalah cepat satu halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat diagnosis motor purwarupa di meja praktikum.</p>
  <h4>Poin bahasan</h4><p>Empat gejala utama (diam I=0, diam I tinggi, lambat/lemah, panas/bergetar) langsung dipetakan ke 2 tindakan pemeriksaan pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 4 gejala × cek listrik/magnetik/mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat gejala fisik pertama. 2. Jalankan pemeriksaan listrik dengan multimeter. 3. Lanjutkan pemeriksaan magnet dan mekanis secara sistematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gejala 'motor hanya berputar setelah disentuh tangan dan sedikit lambat' memetakan langsung ke cek posisi komutasi sudut sikat dan posisi mati 1-kumparan. Latihan: alat ukur apa yang paling penting dimiliki untuk troubleshooting motor DC sederhana? (Kunci: multimeter untuk mengukur V, I, dan R). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan matriks gejala ke akar penyebab dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep ringkasan matriks gejala ke akar penyebab di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada ringkasan matriks gejala ke akar penyebab, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Integrasi Lengkap: Motor DC 6 V untuk Pengangkat Beban</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh rumus gaya Lorentz, torsi, back-EMF, gearbox, dan efisiensi dalam satu studi hitung penuh dari awal hingga akhir.</p>
  <details>
  <summary><h3>A. Tahap 1: Menentukan Target Beban dan Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengawali perancangan dari kebutuhan nyata mengangkat massa 0,25 kg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya mekanik minimum yang harus tersedia di poros drum.</p>
  <h4>Poin bahasan</h4><p>Massa beban m = 0,25 kg (F_g = 2,45 N); kecepatan angkat v = 0,20 m/s; jari-jari drum gulung r = 0,01 m; daya poros P_out = F_g·v = 0,49 W.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_drum = F_g · r = 0,0245 N·m; omega_drum = v / r = 20 rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya berat F_g = m·g. 2. Hitung daya keluaran P_out = F_g·v. 3. Hitung torsi drum tau_drum = F_g·r dan kecepatan sudut drum omega_drum = v/r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebutuhan poros keluaran adalah 0,0245 N·m pada 20 rad/s (191 rpm) dengan daya 0,49 W. Latihan: berapa putaran per menit (rpm) yang setara dengan 20 rad/s? (Kunci: 20 × 60 / (2·pi) ≈ 191 rpm). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan tahap 1: menentukan target beban dan energi dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep tahap 1: menentukan target beban dan energi di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada tahap 1: menentukan target beban dan energi, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Pemilihan Motor DC 6 V dan Rasio Gearbox</h3></summary>
  <p><strong>Catatan:</strong> Memilih rasio reduksi agar motor berputar ringan dan efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus, back-EMF, dan efisiensi titik kerja.</p>
  <h4>Poin bahasan</h4><p>Motor kandidat: V = 6 V, R = 2,5 ohm, k_t = k_e = 0,020 SI (omega_0 = 300 rad/s, tau_stall = 0,048 N·m); pilih gearbox G = 12, eta_g = 0,85.</p>
  <h4>Definisi &amp; notasi</h4><p>omega_m = 20 × 12 = 240 rad/s; tau_m = 0,0245 / (12 × 0,85) = 0,00240 N·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan motor dibutuhkan omega_m = G·omega_drum. 2. Hitung torsi motor dibutuhkan tau_m = tau_drum / (G·eta_g). 3. Periksa arus I = tau_m / k_t = 0,120 A dan cek apakah V ≈ E_b + I·R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada G = 12, E_b = 0,020 × 240 = 4,80 V dan I·R = 0,120 × 2,5 = 0,30 V → butuh tegangan terminal 5,10 V (aman dalam batas suplai 6 V!). Latihan: apakah motor cukup kuat pada suplai 6 V? (Kunci: ya, masih ada margin tegangan 0,9 V untuk mengatasi gesekan ekstra dan akselerasi). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan tahap 2: pemilihan motor dc 6 v dan rasio gearbox dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep tahap 2: pemilihan motor dc 6 v dan rasio gearbox di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada tahap 2: pemilihan motor dc 6 v dan rasio gearbox, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Analisis Daya Masuk, Rugi Panas, dan Efisiensi Total</h3></summary>
  <p><strong>Catatan:</strong> Menghitung neraca daya lengkap dari baterai hingga tali pengangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi motor saja vs efisiensi sistem motor+gearbox.</p>
  <h4>Poin bahasan</h4><p>Pada tegangan kerja 5,10 V dan arus 0,120 A: P_in = 0,612 W; rugi tembaga I^2·R = 0,036 W; daya mekanik motor = 0,576 W; daya angkat bersih = 0,490 W.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_motor = 0,576 / 0,612 = 94,1%; eta_total = 0,490 / 0,612 = 80,1%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung P_in = V_kerja·I. 2. Hitung P_Cu = I^2·R dan P_m = tau_m·omega_m. 3. Hitung efisiensi motor dan efisiensi total sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan memilih rasio gearbox G = 12 sehingga arus hanya 0,120 A, rugi panas tembaga ditekan sangat kecil (0,036 W). Latihan: bagaimana efisiensi sistem berubah bila rugi mekanik internal motor ternyata memakan 0,08 W? (Kunci: P_in naik menjadi ~0,692 W dan efisiensi total turun ke ~70,8%). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan tahap 3: analisis daya masuk, rugi panas, dan efisiensi total dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep tahap 3: analisis daya masuk, rugi panas, dan efisiensi total di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada tahap 3: analisis daya masuk, rugi panas, dan efisiensi total, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4: Evaluasi Kondisi Gagal (Beban Terkunci / Stall)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa batas keamanan saat tali tersangkut pada ketinggian maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus macet dan panas puncak untuk memilih sekering atau pembatas arus.</p>
  <h4>Poin bahasan</h4><p>Saat macet (omega = 0), E_b = 0 sehingga I_stall = 6,0 / 2,5 = 2,40 A dan daya panas P_stall = I^2·R = 14,4 W (melonjak 400× dibanding rugi normal 0,036 W!).</p>
  <h4>Definisi &amp; notasi</h4><p>P_stall = V^2 / R = 14,4 W.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung arus macet I_stall = V / R. 2. Hitung daya panas P_stall = V^2 / R. 3. Tetapkan batas waktu aman atau proteksi arus (sekering / PTC resettable).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tali tersangkut tanpa sakelar batas atas, daya panas 14,4 W akan cepat membakar motor kecil; pemasangan sakelar limit atas memutus arus secara otomatis. Latihan: mengapa arus saat normal (0,12 A) jauh lebih aman dibanding arus macet (2,40 A)? (Kunci: karena 94% tegangan baterai ditahan oleh back-EMF saat motor berputar cepat). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan tahap 4: evaluasi kondisi gagal (beban terkunci / stall) dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep tahap 4: evaluasi kondisi gagal (beban terkunci / stall) di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada tahap 4: evaluasi kondisi gagal (beban terkunci / stall), mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Tahap 5: Ringkasan Validasi Eksperimen vs Teori</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kesimpulan angka terpadu dan celah antara model ideal dengan pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tabel prediksi vs realisasi prototipe nyata.</p>
  <h4>Poin bahasan</h4><p>Faktor selisih paling wajar: gesekan drum, rugi sikat ~0,5 V, rugi inti besi, dan drop tegangan baterai; rekomendasi penyempurnaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan 5 parameter: I, V, rpm, P_out, eta.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat setiap asumsi ideal yang digunakan (mis. jatuh tegangan sikat diabaikan). 2. Bandingkan hasil hitung terhadap hasil uji meja. 3. Perbarui parameter empiris untuk iterasi desain berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prediksi tegangan kerja 5,10 V menjadi ~5,6 V saat jatuh tegangan sikat 0,5 V ikut diperhitungkan, tetap pas di bawah baterai 6 V. Latihan: apa pelajaran terpenting dari studi kasus pengangkat beban ini? (Kunci: desain motor tidak bisa dilepaskan dari kecocokan beban, rasio gearbox, back-EMF, dan proteksi kondisi macet). (Sumber: Tong, D. (2015), Lectures on Electromagnetism, DAMTP University of Cambridge).</p>
  <h4>Batas Cakupan</h4><p>Cakupan tahap 5: ringkasan validasi eksperimen vs teori dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep tahap 5: ringkasan validasi eksperimen vs teori di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada tahap 5: ringkasan validasi eksperimen vs teori, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Ringkasan Cabang Magnetostatika dan Peta Jalan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh hukum dasar magnetostatika dan induksi yang bekerja bersama di dalam sebuah motor listrik.</p>
  <details>
  <summary><h3>A. Sintesis Empat Hukum Utama pada Satu Motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan Lorentz, Biot–Savart/Ampere, Faraday, dan Kekekalan Energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran spesifik tiap hukum fisika di dalam satu siklus kerja motor.</p>
  <h4>Poin bahasan</h4><p>Lorentz → gaya dan torsi pada rotor; Biot–Savart &amp; Ampere → medan magnet stator/elektromagnet; Faraday/Lenz → GGL balik (back-EMF) &amp; pengaturan arus; Kekekalan energi → k_t = k_e dan batas efisiensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat pilar elektromagnetisme terapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat satu bagan blok alur: Listrik → Lorentz → Torsi → Putaran → Faraday (back-EMF) → Arus stabil. 2. Identifikasi di mana tiap rumus masuk dalam alur tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa hukum Faraday, motor DC tak akan memiliki pembatas arus alami maupun kesetaraan k_t = k_e. Latihan: hukum mana yang menjelaskan mengapa lilitan tembaga stator menghasilkan medan magnet? (Kunci: hukum Biot–Savart dan hukum Ampere). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan sintesis empat hukum utama pada satu motor dc dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep sintesis empat hukum utama pada satu motor dc di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada sintesis empat hukum utama pada satu motor dc, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>B. Batas Validitas Model Magnetostatika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengakui di mana penyederhanaan statis mulai digantikan elektrodinamika penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fenomena yang tidak tertangkap oleh model motor DC sederhana.</p>
  <h4>Poin bahasan</h4><p>Frekuensi komutasi tinggi &amp; emisi gelombang radio; efek kulit (skin effect) pada arus AC; model non-linier saturasi dan histeresis magnetik kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kuasi-statis: panjang gelombang jauh lebih besar dari ukuran motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah laju perubahan arus cukup lambat sehingga radiasi elektromagnetik dapat diabaikan. 2. Untuk frekuensi tinggi atau desain AC/inverter modern, gunakan elektrodinamika penuh dan simulasi elemen hingga (FEA).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 50 Hz berukuran 10 cm memiliki panjang gelombang ~6.000 km sehingga pendekatan kuasi-statis sangat akurat; tetapi percikan komutator dapat memancarkan derau RF frekuensi MHz. Latihan: mengapa model magnetostatika murni tetap sangat ampuh untuk merancang motor DC dasar? (Kunci: karena perubahan medan di dalam struktur jauh lebih lambat daripada waktu tempuh cahaya melintasi motor). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan batas validitas model magnetostatika klasik dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep batas validitas model magnetostatika klasik di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada batas validitas model magnetostatika klasik, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa 10 Poin Pembelajar &amp; Praktisi</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi penguasaan menyeluruh isi Blueprint Buku 47.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit kesiapan pembaca sebelum melangkah ke rekayasa kelistrikan atau elektrodinamika lanjut.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin: gaya Lorentz &amp; kaidah tangan kanan; F = I·L×B; kerja dilakukan baterai bukan B; torsi m×B; peran komutator; inti besi &amp; laminasi; back-EMF &amp; k_t=k_e; kurva T–omega; gearbox &amp; inersia pantul; efisiensi &amp; proteksi stall.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor penguasaan mandiri: 10/10.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji diri menjelaskan tiap butir dengan satu kalimat dan satu contoh angka nyata. 2. Tinjau ulang bab terkait bila ada konsep yang masih kabur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang sanggup menurunkan hubungan omega = omega_0(1 - tau/tau_stall) dari V = k_e·omega + I·R telah menguasai inti buku ini. Latihan: mana hubungan paling penting antara bagian listrik dan mekanik motor? (Kunci: tau = k_t·I dan E_b = k_e·omega dengan k_t = k_e dalam SI). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan daftar periksa 10 poin pembelajar &amp; praktisi dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep daftar periksa 10 poin pembelajar &amp; praktisi di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada daftar periksa 10 poin pembelajar &amp; praktisi, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Bidang 04 KELISTRIKAN dan Elektrodinamika Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan arah belajar lanjutan sesuai minat pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bacaan tepat antara rekayasa mesin listrik, elektronika daya, dan fisika teoretis.</p>
  <h4>Poin bahasan</h4><p>Desain motor AC/induksi/BLDC &amp; kendali PWM → bidang 04 KELISTRIKAN; persamaan Maxwell penuh &amp; gelombang elektromagnetik → rumpun Elektrodinamika cabang ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta transisi lintas cabang &amp; bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika ingin merancang rangkaian penggerak dan PCB pengendali motor, lanjutkan ke bidang 04 KELISTRIKAN. 2. Jika ingin mendalami persamaan Maxwell dan radiasi, lanjutkan ke rumpun Elektrodinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perancangan driver H-bridge dengan PWM untuk mengatur kecepatan dan arah motor DC adalah langkah lanjutan alami di bidang 04 KELISTRIKAN. Latihan: di bidang mana perancangan belitan motor induksi 3-fasa industri dibahas? (Kunci: bidang 04 KELISTRIKAN). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan jembatan ke bidang 04 kelistrikan dan elektrodinamika lanjut dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep jembatan ke bidang 04 kelistrikan dan elektrodinamika lanjut di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada jembatan ke bidang 04 kelistrikan dan elektrodinamika lanjut, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Mengapa Memahami Motor Sederhana Membuka Pintu Teknologi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus integrasi dengan apresiasi terhadap keindahan fisika terapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum relevansi abadi konsep motor DC dalam robotika, kendaraan listrik, dan energi terbarukan.</p>
  <h4>Poin bahasan</h4><p>Dari motor kawat baterai 1,5 V hingga motor traksi EV ratusan kW dan generator turbin angin, prinsip dasarnya tetap sama: interaksi arus, medan magnet, torsi, dan hukum Faraday.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu hukum universal dari skala mainan hingga skala industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulailah dengan membangun satu motor sederhana di meja kerja. 2. Ukur, hitung, dan bandingkan hasilnya dengan prediksi teoretis buku ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penutup: kemampuan menghitung torsi, kecepatan, dan efisiensi motor kecil dari hukum pertama adalah modal langsung untuk memahami seluruh sistem elektromekanik modern. Latihan: sebutkan satu aplikasi kebalikan langsung dari motor DC yang menopang pembangkit listrik terbarukan. (Kunci: generator listrik pada turbin angin maupun hidro). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan penutup: mengapa memahami motor sederhana membuka pintu teknologi modern dibatasi pada rezim kuasi-statis dan parameter motor DC magnet permanen skala kecil tanpa analisis elemen hingga (FEA) ataupun desain mesin AC industri.</p>
  <h4>Keterkaitan</h4><p>Membangun konsep penutup: mengapa memahami motor sederhana membuka pintu teknologi modern di atas prasyarat subbab sebelumnya dan menerapkannya pada evaluasi performa motor DC pada bab lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Keliru menafsirkan asumsi ideal pada penutup: mengapa memahami motor sederhana membuka pintu teknologi modern, mencampur satuan non-SI (rpm atau gauss), atau mengabaikan rugi fisik nyata di sistem uji.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (4th ed.). Cambridge: Cambridge University Press. Referensi silabus tersedia di: https://www.ifsc.usp.br/~strontium/Publication/Scripts/ElectroDynamicsScript.pdf</li>
  <li>Tong, D. (2015). <em>Lectures on Electromagnetism</em>. Department of Applied Mathematics and Theoretical Physics, University of Cambridge. Tersedia di: https://www.damtp.cam.ac.uk/user/tong/em/em.pdf</li>
  <li>NIST. (2024). <em>CODATA Recommended Values of the Fundamental Physical Constants: 2022</em> (NIST Special Publication 961). Gaithersburg: National Institute of Standards and Technology. Tersedia di: https://physics.nist.gov/cuu/pdf/wall_2022.pdf</li>
</ul>
