<h1>Siklus Brayton: Turbin Gas</h1>

<h2>Daftar Bab Buku 66</h2>

<p><strong>Batas Cakupan:</strong> Siklus Brayton: siklus gas turbin — kompresi adiabatik, pembakaran tekanan konstan, ekspansi turbin; efisiensi termal ideal (suhu maksimum dan perbandingan tekanan); regenerator (recuperator) dan reheat Brayton; siklus gabungan gas–uap sekilas (PLTGU — detail milik Buku 26 (Konversi Energi dan Termofluida)); back-work ratio; efisiensi isentropik kompresor dan turbin; pengaruh inlet temperature dan pressure ratio; contoh dari unit daya; konfigurasi PLTG/PLTGU dan operasi pembangkit ada di Buku 26 (Konversi Energi dan Termofluida). TIDAK membahas siklus Brayton detail perangkat turbin dan kompresor (milik rumpun Turbin, Pompa, dan Kompresor), tidak membahas PLTG/PLTGU operasi (milik Buku 26 (Konversi Energi dan Termofluida)), dan tidak membahas termokimia dan reaksi pembakaran (milik Buku 69 (Konversi Energi dan Termofluida) dan Buku 71 (Konversi Energi dan Termofluida)).</p>

<details>
<summary><h2>Bab 1: Kedudukan Siklus Brayton dan Arsitektur Sistem Turbin Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi Siklus Brayton sebagai fondasi termodinamika mesin turbin gas daya dan industri, serta batasnya terhadap perangkat fluida, operasi pembangkit, dan termokimia.</p>
  <details>
  <summary><h3>A. Konsep dasar turbin gas dan alasan penggunaan siklus terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan empat fungsi pokok unit turbin gas sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arsitektur siklus Brayton terbuka dan tertutup serta mengidentifikasi aliran massa dan energi pada kompresor, ruang bakar, dan turbin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat proses pokok: kompresi, penambahan kalor, ekspansi, dan pembuangan gas buang.</li>
    <li>Perbedaan siklus terbuka (udara segar masuk, gas buang keluar) dengan siklus tertutup (fluida kerja bersirkulasi melalui penukar kalor).</li>
    <li>Keunggulan rasio daya terhadap bobot turbin gas untuk daya puncak dan industri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turbin gas adalah mesin kalor aliran tunak kontinu; kompresor (C), ruang bakar (CC), turbin (T), tekanan statis <em>P</em> (kPa atau bar), temperatur absolut <em>T</em> (K), laju aliran massa <em>ṁ</em> (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan batas kendali (control volume) di sekeliling tiap komponen: (1) titik 1–2 kompresor, (2) titik 2–3 ruang bakar, (3) titik 3–4 turbin, (4) titik 4–1 pembuangan ke atmosfer atau pendingin pada siklus tertutup. Catat apakah kerja poros kompresor dipasok langsung oleh turbin pada satu poros (single-shaft) atau poros terpisah (split-shaft).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unit turbin gas industri satu poros 50 MW menarik udara ambien pada titik 1, menekannya ke ruang bakar, mengekspansi gas panas melalui turbin daya yang juga memutar kompresor dan generator. Latihan: Gambar diagram skematik siklus terbuka dan tandai arah aliran massa, kalor masuk <em>Q̇<sub>in</sub></em>, serta kerja poros bersih <em>Ẇ<sub>net</sub></em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan arsitektur termodinamika; tidak membahas konstruksi bantalan, sistem pelumasan, atau desain sudu kompresor dan turbin (milik rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk seluruh buku menuju model udara-standar pada Bab 2 dan memanfaatkan prinsip aliran tunak dari Buku 65 (<em>Aliran Tunak</em>). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang bakar berada pada tekanan yang terus meningkat seperti pembakaran volume konstan pada motor bakar torak.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan siklus daya gas: Brayton versus Otto dan Diesel</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Brayton sebagai siklus aliran kontinu tekanan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan mekanisme pemasukan kalor, jenis kerja aliran, dan profil tekanan-volume antara siklus Brayton, Otto, dan Diesel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan kalor isobarik (Brayton) vs isokorik (Otto) vs gabungan (Diesel).</li>
    <li>Komponen terpisah untuk tiap proses pada Brayton vs satu silinder bergantian pada motor torak.</li>
    <li>Rentang rasio tekanan tipikal dan implikasi dimensi ruang ekspansi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tekanan Brayton <em>r<sub>p</sub></em> = <em>P</em><sub>2</sub>/<em>P</em><sub>1</sub>; rasio kompresi volumetrik <em>r</em> = <em>V</em><sub>1</sub>/<em>V</em><sub>2</sub> (untuk motor torak, tidak digunakan sebagai parameter utama turbin gas daya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks perbandingan empat baris: (1) wujud aliran (tunak vs siklik-tertutup), (2) proses pemasukan kalor (isobarik vs isokorik), (3) kerja aliran poros <em>−∫v dP</em> vs kerja batas <em>∫P dv</em>, (4) batas temperatur kontinu vs puncak sesaat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus Otto puncak suhu 2.200 K hanya berlangsung beberapa milidetik per siklus sehingga logam dinding silinder terlindungi pendingin; pada Brayton, sudu turbin baris pertama terpapar 1.400–1.700 K terus-menerus. Latihan: Jelaskan mengapa batas temperatur masuk turbin (TIT) lebih ketat daripada suhu puncak pembakaran motor bensin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus efisiensi termal Otto atau Diesel; perbandingan hanya bersifat kualitatif-termodinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman awal dari Bab 1A sebelum memasuki asumsi pemodelan ideal pada Bab 2. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio kompresi volumetrik <em>r</em> dalam rumus efisiensi termal Siklus Brayton.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi unit daya darat, mekanis, dan propulsi sekilas</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan spektrum pemakaian turbin gas agar konteks angka buku jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan optimasi daya poros bersih (heavy-duty &amp; aeroderivative) versus gaya dorong (mesin jet).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turbin gas heavy-duty (frame) untuk pembangkit beban puncak dan PLTGU.</li>
    <li>Turbin gas aeroderivative untuk penggerak kompresor pipa dan pembangkit beban fleksibel.</li>
    <li>Perbedaan indikator kinerja: efisiensi termal &amp; <em>heat rate</em> untuk daya poros vs dorong spesifik untuk propulsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Heat rate</em> (HR) dalam kJ/kWh = 3.600 / <em>η<sub>th</sub></em>; daya poros bersih <em>Ẇ<sub>net</sub></em> (kW atau MW); daya penggerak mekanis vs elektrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi keluaran utama sistem: bila seluruh ekspansi dimanfaatkan menghasilkan daya poros generator, gunakan kerangka Brayton daya; bila gas panas diekspansi sebagian di turbin lalu dipercepat lewat nosel, gunakan kerangka propulsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit dengan efisiensi termal 41,36% memiliki <em>heat rate</em> HR = 3.600 / 0,4136 = 8.704 kJ/kWh (dibulatkan 8.703 kJ/kWh dari nilai presisi 41,364%). Latihan: Hitung <em>heat rate</em> jika efisiensi termal unit naik menjadi 45% dan tafsirkan penghematan bahan bakar relatifnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi gardu listrik, dispatch grid, maupun operasi pembangkit PLTG/PLTGU (milik Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi <em>heat rate</em> ke Bab 18 (pengantar uji kinerja ASME PTC 22-2023) dan studi kasus Bab 20. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan nilai <em>heat rate</em> tanpa menyertakan basis kalor atas (HHV) atau bawah (LHV) saat membandingkan unit industri.</p>
  </details>
  <details>
  <summary><h3>D. Peta komponen utama dan konvensi penomoran stasiun</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi penomoran titik keadaan yang konsisten di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menomori stasiun termodinamika siklus sederhana, regeneratif, intercooling, dan reheat tanpa kerancuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stasiun standar 1–2–3–4 untuk siklus Brayton sederhana.</li>
    <li>Notasi tambahan 2<em>s</em>, 2<em>a</em>, 4<em>s</em>, 4<em>a</em> untuk membedakan keluaran isentropik dan aktual.</li>
    <li>Stasiun 5 dan 6 ketika regenerator disisipkan; penomoran bertahap untuk intercooling dan reheat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Subskrip <em>s</em> menandakan keadaan ideal isentropik; subskrip <em>a</em> menandakan keadaan aktual; <em>x</em> atau <em>5</em> untuk keluaran udara sisi dingin regenerator; <em>y</em> atau <em>6</em> untuk keluaran gas panas regenerator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gambar diagram <em>T-s</em> berdampingan dengan diagram blok alir dan tulis tabel properti stasiun berisi kolom: Stasiun, <em>P</em> (kPa), <em>T</em> (K), <em>h</em> (kJ/kg), dan <em>s</em> (kJ/kg·K) atau <em>P<sub>r</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus sederhana aktual, kompresor bekerja dari 1 ke 2<em>a</em> (dengan referensi 2<em>s</em> pada <em>s</em><sub>2<em>s</em></sub> = <em>s</em><sub>1</sub>), ruang bakar dari 2<em>a</em> ke 3, dan turbin dari 3 ke 4<em>a</em> (dengan referensi 4<em>s</em>). Latihan: Buat skema penomoran untuk siklus satu tahap intercooling ditambah regenerator.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan konvensi notasi siklus daya; tidak memakai standar penomoran stasiun mesin turbofan pesawat (SAE AS755).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar notasi wajib untuk seluruh rumus di Bab 2 hingga Bab 20. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar label <em>T</em><sub>3</sub> dan <em>T</em><sub>4</sub> saat menyalin rumus efisiensi regenerator dari buku teks berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan buku dan peta prasyarat Termodinamika Teknik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas irisan Buku 66 terhadap buku tetangga di cabang Konversi Energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pokok yang dikuasai di buku ini dari topik yang dirujuk ke Buku 26, 61–65, 69, 70, dan 71.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prasyarat wajib: Hukum I (Buku 61), Hukum II (Buku 62), Gas Ideal (Buku 64), dan Aliran Tunak (Buku 65).</li>
    <li>Irisan yang dibatasi: PLTGU operasional (Buku 26), kimia pembakaran rinci (Buku 69 &amp; 71), eksergi umum (Buku 70).</li>
    <li>Perbedaan fokus buku siklus (termodinamika sistem) versus rumpun permesinan fluida (aerodinamika sudu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta silabus lintas buku: Buku 66 berada di simpul aplikasi siklus gas antara perangkat aliran tunak (Buku 65) dan siklus uap Rankine (Buku 67).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghadapi soal turbin gas industri, pisahkan pertanyaan menjadi tiga lapis: (1) neraca siklus termodinamika (Buku 66), (2) stoikiometri pembakaran &amp; nyala api (Buku 69/71), (3) mekanika fluida internal sudu &amp; operasi pembangkit (Buku 26 / rumpun Turbin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung penurunan efisiensi akibat rugi tekanan ruang bakar 4% adalah domain Buku 66; merancang geometri liner pembakar untuk menekan NO<sub>x</sub> berada di luar cakupan. Latihan: Kelompokkan lima pertanyaan rekayasa turbin gas ke dalam domain Buku 66, Buku 26, atau Buku 69.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat teori pembakaran kinetika kimia atau dinamika rotor mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi orientasi Bab 1 sebelum memulai permodelan matematis ketat pada Bab 2. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan soal termodinamika siklus sambil menghitung geometri sudu tanpa data efisiensi isentropik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Asumsi Udara-Standar dan Model Siklus Brayton Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan asumsi udara-standar serta udara-standar dingin untuk mengubah unit turbin gas nyata menjadi model siklus tertutup ideal yang dapat dianalisis secara analitis.</p>
  <details>
  <summary><h3>A. Empat asumsi udara-standar dan maknanya dalam analisis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyederhanaan fluida kerja dan proses pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan keempat asumsi udara-standar dan menilai kapan asumsi tersebut masih memadai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluida kerja adalah udara yang selalu berperilaku sebagai gas ideal.</li>
    <li>Semua proses dalam siklus bersifat reversibel internal.</li>
    <li>Proses pembakaran digantikan oleh penambahan kalor dari sumber luar.</li>
    <li>Proses pembuangan gas digantikan oleh pelepasan kalor menuju keadaan awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gas ideal: <em>Pv = RT</em>, dengan konstanta gas udara <em>R</em> = 0,287 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa validitas tiap asumsi terhadap unit nyata: (1) tekanan 10–30 bar pada suhu tinggi masih dekat sifat gas ideal (<em>Z</em> ≈ 1), (2) rasio bahan bakar-udara rendah (AFR massa ≈ 40–60) membuat massa gas buang dekat udara, (3) rugi gesekan ditunda ke Bab 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rasio udara-bahan bakar 50:1, penambahan massa bahan bakar hanya sekitar 2% sehingga asumsi aliran massa konstan memberi galat awal kecil. Latihan: Urutkan keempat asumsi udara-standar dari yang paling besar dampaknya terhadap galat efisiensi termal ideal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat gas nyata pada tekanan sangat tinggi atau disosiasi termal di atas 2.000 K.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan fondasi gas ideal Buku 64 untuk menyusun siklus tertutup ekuivalen sebelum masuk ke asumsi kalor jenis konstan di Bab 2B. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara-standar dingin berarti siklus benar-benar bekerja pada suhu ruangan sepanjang waktu.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi udara-standar dingin (cold-air-standard)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan sifat termal udara menggunakan nilai kalor jenis tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan nilai <em>c<sub>p</sub></em>, <em>c<sub>v</sub></em>, dan <em>k</em> pada suhu referensi 25 °C (298–300 K) untuk derivasi analitis cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian kalor jenis konstan pada 25 °C: <em>c<sub>p</sub></em> = 1,005 kJ/(kg·K), <em>c<sub>v</sub></em> = 0,718 kJ/(kg·K), <em>k</em> = 1,4.</li>
    <li>Hubungan Mayer: <em>c<sub>p</sub> − c<sub>v</sub> = R</em> dan <em>k = c<sub>p</sub> / c<sub>v</sub></em>.</li>
    <li>Kelebihan untuk tren parametrik vs kelemahan kuantitatif pada TIT tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>c<sub>p</sub></em> = kalor jenis tekanan konstan (kJ/kg·K); <em>c<sub>v</sub></em> = kalor jenis volume konstan; <em>k</em> = rasio kalor jenis; eksponen isentropik <em>(k−1)/k</em> = 0,2857 untuk <em>k</em> = 1,4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>Δh = c<sub>p</sub>ΔT</em> dan <em>T</em><sub>2</sub>/<em>T</em><sub>1</sub> = (<em>P</em><sub>2</sub>/<em>P</em><sub>1</sub>)<sup>(<em>k</em>−1)/<em>k</em></sup> hanya saat asumsi udara-standar dingin dinyatakan eksplisit. Bila akurasi suhu tinggi dibutuhkan, beralih ke Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk udara pada 300 K, <em>c<sub>p</sub></em> = 1,005 kJ/(kg·K); pada 1.400 K nilai aktual naik mendekati 1,20 kJ/(kg·K), selisih sekitar 19%. Latihan: Hitung kesalahan relatif <em>Δh</em> pada pemanasan 300–1.400 K bila memakai <em>c<sub>p</sub></em> tetap 1,005 vs rata-rata 1,10 kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan tabel properti udara lengkap; tabel dibahas pada Bab 7 mengacu pada Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan rumus tertutup di Bab 3–6 sebelum dikoreksi sifat variabel pada Bab 7. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <em>k</em> = 1,4 untuk gas buang panas di turbin saat melakukan evaluasi audit kinerja aktual.</p>
  </details>
  <details>
  <summary><h3>C. Diagram P-v dan T-s Siklus Brayton Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan representasi geometris empat proses ideal pada dua bidang properti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar dan membaca luas kerja serta kalor pada diagram <em>P-v</em> dan <em>T-s</em> Siklus Brayton ideal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis 1–2 dan 3–4 vertikal pada <em>T-s</em> (isentropik, <em>s</em> konstan).</li>
    <li>Garis 2–3 dan 4–1 isobarik (<em>P</em><sub>2</sub> = <em>P</em><sub>3</sub> dan <em>P</em><sub>4</sub> = <em>P</em><sub>1</sub>).</li>
    <li>Divergensi garis isobarik ke arah kanan atas pada diagram <em>T-s</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien kurva tekanan konstan pada diagram <em>T-s</em>: (∂<em>T</em>/∂<em>s</em>)<sub><em>P</em></sub> = <em>T</em>/<em>c<sub>p</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menggambar diagram <em>T-s</em>: (1) tarik dua garis tekanan konstan yang makin melebar ke atas, (2) hubungkan vertikal 1–2 di sisi kiri dan vertikal 3–4 di sisi kanan, (3) beri arsiran luas di bawah 2–3 sebagai <em>q<sub>in</sub></em> dan luas di dalam 1–2–3–4 sebagai <em>w<sub>net</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena (∂<em>T</em>/∂<em>s</em>)<sub><em>P</em></sub> berbanding lurus dengan <em>T</em>, selisih entalpi ekspansi turbin (3–4) secara geometris lebih besar dari kerja kompresi (1–2) pada rasio tekanan yang sama. Latihan: Sketsa diagram <em>P-v</em> dan <em>T-s</em> untuk dua siklus bertekanan sama tetapi berbeda <em>T</em><sub>3</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup garis kubah uap jenuh (domain Buku 63 dan Siklus Rankine Buku 67).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas secara visual mengapa turbin mampu menggerakkan kompresor dan masih menghasilkan kerja bersih. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva isobarik 2–3 dan 4–1 sejajar horizontal pada diagram <em>T-s</em> seperti siklus Carnot.</p>
  </details>
  <details>
  <summary><h3>D. Neraca energi aliran tunak per satuan massa</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Hukum I Termodinamika sistem terbuka untuk keempat komponen ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun neraca energi spesifik dan tanda konvensi kerja serta kalor pada tiap komponen siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Abaikan perubahan energi kinetik dan potensial pada unit daya stasioner.</li>
    <li>Persamaan kompresor <em>w<sub>c</sub> = h<sub>2</sub> − h<sub>1</sub></em> dan turbin <em>w<sub>t</sub> = h<sub>3</sub> − h<sub>4</sub></em>.</li>
    <li>Persamaan ruang bakar <em>q<sub>in</sub> = h<sub>3</sub> − h<sub>2</sub></em> dan buang <em>q<sub>out</sub> = h<sub>4</sub> − h<sub>1</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi besaran positif: <em>w<sub>c</sub></em> = kerja masuk kompresor (kJ/kg); <em>w<sub>t</sub></em> = kerja keluar turbin (kJ/kg); <em>w<sub>net</sub> = w<sub>t</sub> − w<sub>c</sub> = q<sub>in</sub> − q<sub>out</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis neraca per komponen dengan tanda positif arah aliran fisik: (1) pastikan <em>w<sub>net</sub> = q<sub>in</sub> − q<sub>out</sub></em> sebagai cek konsistensi neraca siklus tertutup, (2) kalikan dengan <em>ṁ</em> (kg/s) untuk memperoleh daya dalam kW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <em>w<sub>c</sub></em> = 280,61 kJ/kg, <em>w<sub>t</sub></em> = 678,25 kJ/kg, <em>q<sub>in</sub></em> = 824,90 kJ/kg, dan <em>q<sub>out</sub></em> = 427,25 kJ/kg, maka <em>w<sub>t</sub> − w<sub>c</sub></em> = 397,64 kJ/kg sama dengan <em>q<sub>in</sub> − q<sub>out</sub></em> = 397,65 kJ/kg (selisih pembulatan 0,01). Latihan: Verifikasi neraca energi untuk <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.600 K, <em>r<sub>p</sub></em> = 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan energi kinetik nosel/diffuser (milik mesin jet dan Buku 65).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke perhitungan efisiensi termal ideal Bab 5 dan BWR Bab 6. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>u</em> (energi dalam) alih-alih <em>h</em> (entalpi) untuk neraca sistem aliran tunak kompresor dan turbin.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Carnot sebagai batas atas teoritis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan suhu rata-rata penambahan kalor Brayton dengan siklus Carnot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa efisiensi Brayton ideal lebih rendah daripada Carnot antara <em>T</em><sub>1</sub> dan <em>T</em><sub>3</sub> yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efisiensi Carnot: <em>η<sub>Carnot</sub> = 1 − T<sub>1</sub>/T<sub>3</sub></em>.</li>
    <li>Temperatur rata-rata termodinamika pemasukan kalor <em>T̄<sub>in</sub></em> pada Brayton lebih rendah dari <em>T</em><sub>3</sub>.</li>
    <li>Arah perbaikan siklus: menaikkan <em>T̄<sub>in</sub></em> (regenerasi/reheat) dan menurunkan <em>T̄<sub>out</sub></em> (intercooling).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T̄<sub>in</sub> = q<sub>in</sub> / (s<sub>3</sub> − s<sub>2</sub>)</em>; <em>T̄<sub>out</sub> = q<sub>out</sub> / (s<sub>4</sub> − s<sub>1</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai numerik <em>η<sub>Carnot</sub></em> dan <em>η<sub>th,Brayton</sub></em> untuk pasangan <em>T</em><sub>1</sub>–<em>T</em><sub>3</sub> yang identik. Jelaskan kesenjangan efisiensi sebagai akibat perpindahan kalor tidak isotermal pada 2–3 dan 4–1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T</em><sub>1</sub> = 300 K dan <em>T</em><sub>3</sub> = 1.400 K, batas Carnot adalah 1 − 300/1.400 = 78,57%, sedangkan Brayton ideal pada <em>r<sub>p</sub></em> = 10 mencapai 48,20%. Latihan: Hitung <em>η<sub>Carnot</sub></em> untuk <em>T</em><sub>3</sub> = 1.600 K dan bandingkan dengan <em>η<sub>th</sub></em> Brayton ideal pada <em>r<sub>p</sub></em> = 18 (56,21%).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada batas Hukum II ideal klasik; analisis eksergi rinci dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan fisis di balik modifikasi regenerator, intercooling, dan reheat pada Bab 10–13. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan <em>r<sub>p</sub></em> terus-menerus akan menghasilkan daya bersih yang ikut meningkat tanpa batas.</p>
  </details>
  <details>
  <summary><h3>F. Uji validasi batasan model udara-standar terhadap sistem nyata</h3></summary>
  <p><strong>Catatan:</strong> Melatih penilaian kritis mengenai kapan model ideal harus ditinggalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi deviasi utama model ideal akibat perubahan massa bahan bakar, kebocoran pendinginan sudu, dan irreversibilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar sumber deviasi utama: gesekan fluida, rugi tekanan, kalor jenis variabel, dan udara pendingin sudu.</li>
    <li>Perbandingan orde besaran efisiensi ideal vs aktual pada rasio tekanan yang sama.</li>
    <li>Strategi pemodelan bertingkat sesuai kebutuhan studi awal vs desain rinci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyimpangan model: <em>δ<sub>η</sub> = (η<sub>ideal</sub> − η<sub>aktual</sub>)/η<sub>ideal</sub></em> × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan alur seleksi model tiga tingkat: (1) udara-standar dingin untuk intuisi parametrik, (2) udara-standar variabel untuk akurasi gas panas, (3) model komponen aktual dengan efisiensi isentropik dan rugi tekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10, efisiensi ideal 48,20% turun menjadi 34,40% saat efisiensi kompresor 0,85 dan turbin 0,88 dimasukkan—deviasi relatif 28,6%. Latihan: Identifikasi komponen penyumbang deviasi terbesar jika efisiensi kompresor turun dari 0,85 ke 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pemodelan CFD tiga dimensi atau pemetaan peta kinerja kompresor pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi transisi dari Bab 3–6 (ideal) menuju Bab 7–9 (variabel &amp; aktual). <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka efisiensi siklus Brayton ideal langsung sebagai jaminan kinerja unit komersial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Analisis Termodinamika Kompresi Adiabatik dan Ekspansi Turbin Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami dua proses isentropik utama Siklus Brayton: kenaikan tekanan pada kompresor dan ekspansi gas panas pada turbin ideal.</p>
  <details>
  <summary><h3>A. Persamaan proses isentropik untuk kompresor gas ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan tekanan-suhu dan kerja kompresor ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu keluar kompresor isentropik <em>T</em><sub>2<em>s</em></sub> dan kerja spesifik <em>w<sub>c,s</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi adiabatik dan reversibel berarti <em>Δs</em> = 0.</li>
    <li>Hubungan <em>T<sub>2s</sub>/T<sub>1</sub> = r<sub>p</sub><sup>(k−1)/k</sup></em>.</li>
    <li>Pengaruh suhu masuk kompresor <em>T</em><sub>1</sub> terhadap besar kerja kompresi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>r<sub>p</sub> = P<sub>2</sub>/P<sub>1</sub></em>; <em>w<sub>c,s</sub> = c<sub>p</sub>(T<sub>2s</sub> − T<sub>1</sub>)</em> dalam kJ/kg.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) pastikan <em>T</em><sub>1</sub> dalam Kelvin, (2) hitung eksponen <em>(k−1)/k</em>, (3) cari <em>T</em><sub>2<em>s</em></sub>, (4) kalikan <em>(T<sub>2s</sub> − T<sub>1</sub>)</em> dengan <em>c<sub>p</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T</em><sub>1</sub> = 300 K, <em>r<sub>p</sub></em> = 10, <em>k</em> = 1,4, <em>c<sub>p</sub></em> = 1,005 kJ/(kg·K), diperoleh <em>T</em><sub>2<em>s</em></sub> = 300 × 10<sup>0,28571</sup> = 579,21 K dan <em>w<sub>c,s</sub></em> = 280,61 kJ/kg. Latihan: Ulangi untuk <em>r<sub>p</sub></em> = 16 pada <em>T</em><sub>1</sub> = 288,15 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas model aliran satu dimensi ideal; tidak mengurai sudut sudu kompresor aksial atau sentrifugal.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan fondasi aliran tunak Buku 65 dan diterapkan ke analisis rugi aktual pada Bab 8. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu <em>T</em><sub>1</sub> dalam °C langsung ke persamaan pangkat isentropik.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi adiabatik reversibel pada turbin gas ideal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan suhu dan kerja poros ekspansi turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan <em>T</em><sub>4<em>s</em></sub> dan kerja turbin spesifik <em>w<sub>t,s</sub></em> dari kondisi masuk TIT dan rasio ekspansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan <em>T<sub>4s</sub>/T<sub>3</sub> = (P<sub>4</sub>/P<sub>3</sub>)<sup>(k−1)/k</sup> = r<sub>p</sub><sup>−(k−1)/k</sup></em>.</li>
    <li>Besaran kerja turbin proporsional langsung dengan <em>T</em><sub>3</sub>.</li>
    <li>Konsep dasar mengapa suhu keluar turbin masih sangat tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>w<sub>t,s</sub> = c<sub>p</sub>(T<sub>3</sub> − T<sub>4s</sub>)</em>; rasio ekspansi turbin <em>r<sub>p,t</sub> = P<sub>3</sub>/P<sub>4</sub></em> (sama dengan <em>r<sub>p</sub></em> pada siklus ideal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>T</em><sub>4<em>s</em></sub> dari <em>T</em><sub>3</sub> dibagi <em>r<sub>p</sub><sup>(k−1)/k</sup></em>. Verifikasi bahwa <em>T</em><sub>4<em>s</em></sub> &gt; <em>T</em><sub>1</sub> selalu terpenuhi agar kalor dapat dibuang ke lingkungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>T</em><sub>3</sub> = 1.400 K dan <em>r<sub>p</sub></em> = 10, <em>T</em><sub>4<em>s</em></sub> = 1.400 / 10<sup>0,28571</sup> = 725,13 K dan <em>w<sub>t,s</sub></em> = 1,005 × (1.400 − 725,13) = 678,25 kJ/kg. Latihan: Hitung <em>T</em><sub>4<em>s</em></sub> dan <em>w<sub>t,s</sub></em> bila <em>T</em><sub>3</sub> dinaikkan ke 1.600 K pada <em>r<sub>p</sub></em> yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung profil kecepatan gas atau kehilangan shock pada transonik sudu turbin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung Bab 3A dalam membentuk kerja bersih <em>w<sub>net</sub></em> di Bab 5. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi <em>T</em><sub>3</sub> dengan <em>r<sub>p</sub></em> langsung tanpa pangkat <em>(k−1)/k</em>.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan suhu dan perbandingan kerja kompresor terhadap turbin</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa kerja ekspansi melampaui kerja kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara aljabar bahwa <em>w<sub>t,s</sub>/w<sub>c,s</sub> = T<sub>3</sub>/T<sub>2s</sub></em> pada siklus ideal udara-standar dingin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dari <em>T<sub>2s</sub>/T<sub>1</sub> = T<sub>3</sub>/T<sub>4s</sub></em>.</li>
    <li>Arti fisis volume spesifik <em>v = RT/P</em> yang lebih besar saat ekspansi panas.</li>
    <li>Kaitan langsung dengan kerja poros aliran tunak <em>w = −∫v dP</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kerja spesifik: <em>w<sub>t,s</sub>/w<sub>c,s</sub> = (T<sub>3</sub> − T<sub>4s</sub>)/(T<sub>2s</sub> − T<sub>1</sub>) = T<sub>3</sub>/T<sub>2s</sub> = T<sub>4s</sub>/T<sub>1</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan <em>T<sub>4s</sub> = T<sub>3</sub>/α</em> dan <em>T<sub>2s</sub> = T<sub>1</sub>α</em> (dengan <em>α = r<sub>p</sub><sup>(k−1)/k</sup></em>) untuk menyederhanakan rasio kerja. Bandingkan dengan kondisi saat <em>T<sub>2s</sub></em> mendekati <em>T<sub>3</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10, <em>T</em><sub>2<em>s</em></sub> = 579,21 K, sehingga <em>T</em><sub>3</sub>/<em>T</em><sub>2<em>s</em></sub> = 2,417, persis sama dengan 678,25 / 280,61 = 2,417. Latihan: Buktikan bahwa jika <em>T<sub>2s</sub> = T<sub>3</sub></em>, kerja bersih menjadi nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan aljabar ini hanya eksak bila <em>c<sub>p</sub></em> konstan dan tidak ada rugi tekanan maupun rugi isentropik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi langsung untuk <em>back-work ratio</em> (BWR) pada Bab 6. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira udara yang dipanaskan mengalami penurunan volume jenis saat tekanan konstan.</p>
  </details>
  <details>
  <summary><h3>D. Energi aliran tunak, tekanan total (stagnasi), dan tekanan statis</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah properti stagnasi yang lazim di spesifikasi turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tekanan/suhu stagnasi (<em>P</em><sub>0</sub>, <em>T</em><sub>0</sub>) dan statis (<em>P</em>, <em>T</em>) pada pintu masuk/keluar komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi entalpi stagnasi <em>h<sub>0</sub> = h + V<sup>2</sup>/2</em>.</li>
    <li>Penggunaan rasio tekanan total <em>P<sub>02</sub>/P<sub>01</sub></em> pada buku rekayasa turbin gas.</li>
    <li>Kapan perbedaan properti statis dan stagnasi dapat diabaikan pada analisis siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>0</sub> = T + V<sup>2</sup>/(2c<sub>p</sub>)</em>; <em>P<sub>0</sub>/P = (T<sub>0</sub>/T)<sup>k/(k−1)</sup></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pembacaan datasheet turbin gas daya, cek apakah suhu buang dan rasio tekanan dinyatakan dalam basis stagnasi atau statis. Gunakan basis yang konsisten di seluruh neraca komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara mengalir pada <em>T</em> = 300 K dengan kecepatan 100 m/s memiliki kenaikan suhu stagnasi <em>ΔT</em> = 100<sup>2</sup> / (2 × 1.005) = 4,98 K sehingga <em>T</em><sub>0</sub> = 304,98 K. Latihan: Hitung <em>T</em><sub>0</sub> jika kecepatan aliran buang mencapai 180 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis penuh aliran kompresibel dan bilangan Mach dibahas dalam Buku 65, bukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data pengujian ASME PTC 22-2023 pada Bab 18 dengan persamaan siklus Bab 3. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur tekanan statis di sisi masuk kompresor dengan tekanan stagnasi di sisi keluar.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas kerja kompresor dan turbin terhadap nilai k</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak variasi rasio kalor jenis pada gas buang panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan hasil antara memakai <em>k</em> = 1,4 dan <em>k</em> = 1,33 untuk proses ekspansi turbin gas buang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gas hasil pembakaran pada 1.000–1.500 K memiliki <em>c<sub>p</sub></em> lebih tinggi dan <em>k</em> lebih rendah (~1,33).</li>
    <li>Efek penurunan <em>k</em> pada eksponen <em>(k−1)/k</em>: dari 0,2857 menjadi 0,2481.</li>
    <li>Pendekatan dua-properti (udara di kompresor, gas di turbin) sebagai jembatan sebelum Bab 7.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Udara: <em>k<sub>a</sub></em> = 1,40, <em>c<sub>pa</sub></em> = 1,005 kJ/(kg·K); gas buang pendekatan: <em>k<sub>g</sub></em> = 1,33, <em>c<sub>pg</sub></em> = 1,15 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kompresor menggunakan <em>k<sub>a</sub>, c<sub>pa</sub></em> dan turbin menggunakan <em>k<sub>g</sub>, c<sub>pg</sub></em> sebagai koreksi praktis industri. Bandingkan dengan hasil udara-standar dingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T</em><sub>3</sub> = 1.400 K dan <em>r<sub>p</sub></em> = 10, pemakaian <em>k<sub>g</sub></em> = 1,33 memberi <em>T</em><sub>4<em>s</em></sub> = 1.400 / 10<sup>0,24812</sup> = 790,69 K dan <em>w<sub>t,s</sub></em> = 1,15 × (1.400 − 790,94) = 700,70 kJ/kg (lebih tinggi dari 678,25 kJ/kg). Latihan: Hitung selisih persen suhu buang turbin antara dua nilai <em>k</em> tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan komposisi kimia gas buang rinci tidak dilakukan di sini (milik Buku 69).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar praktis menuju analisis udara-standar variabel eksak di Bab 7. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>c<sub>pg</sub></em> tinggi untuk ekspansi tetapi lupa menyesuaikan <em>k<sub>g</sub></em> sehingga suhu keluar turbin salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pembakaran Tekanan Konstan sebagai Masukan Kalor dan Batas Metalurgi TIT</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas proses pemasukan kalor isobarik 2–3, hubungan laju bahan bakar terhadap kenaikan temperatur, dan batas termal maksimum sudu turbin.</p>
  <details>
  <summary><h3>A. Model penambahan kalor isobarik pada ruang bakar</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pembakaran bahan bakar menjadi laju kalor masuk <em>Q̇<sub>in</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju kalor masuk dan kebutuhan bahan bakar pendekatan menggunakan nilai kalor bawah (LHV).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca energi ruang bakar ideal: <em>Q̇<sub>in</sub> = ṁ(h<sub>3</sub> − h<sub>2</sub>)</em>.</li>
    <li>Pendekatan massa bahan bakar <em>ṁ<sub>f</sub> ≈ Q̇<sub>in</sub> / (η<sub>b</sub> · LHV)</em>.</li>
    <li>Peran udara berlebih (excess air) dalam menjaga suhu <em>T</em><sub>3</sub> di bawah batas material.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>LHV</em> = nilai kalor bawah bahan bakar (kJ/kg, mis. gas alam/metana ≈ 50.000 kJ/kg); <em>η<sub>b</sub></em> = efisiensi ruang bakar (tipikal 0,98–0,995).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan <em>q<sub>in</sub> = c<sub>p</sub>(T<sub>3</sub> − T<sub>2</sub>)</em> terlebih dahulu. Selanjutnya estimasi rasio bahan bakar-udara <em>f = ṁ<sub>f</sub>/ṁ<sub>a</sub> ≈ q<sub>in</sub> / (η<sub>b</sub> · LHV)</em> untuk memeriksa kelayakan asumsi aliran massa konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>q<sub>in</sub></em> = 824,90 kJ/kg, <em>η<sub>b</sub></em> = 0,99, dan LHV = 50.000 kJ/kg, diperoleh <em>f</em> ≈ 0,0167 (AFR ≈ 60:1). Latihan: Hitung kebutuhan laju bahan bakar dalam kg/s untuk aliran udara 400 kg/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme kinetika nyala api, pembentukan emisi CO/NO<sub>x</sub>, atau entalpi pembentukan rinci (milik Buku 69 dan 71).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data masukan kalor untuk perhitungan efisiensi termal Bab 5. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kalor atas (HHV) pada perbandingan efisiensi turbin gas Eropa/ISO yang memakai LHV.</p>
  </details>
  <details>
  <summary><h3>B. Temperatur masuk turbin (TIT) dan batas metalurgi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batasan fisik terpenting dalam desain Siklus Brayton modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan kelas turbin gas (E, F, H/J) dengan batas TIT dan implikasinya terhadap efisiensi siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan suhu pembakaran stoikiometrik (~2.200 K) terhadap batas paduan super berbasis nikel (~1.150–1.250 K tanpa pendingin).</li>
    <li>Peran pendinginan film dan pelapis penghalang termal (TBC) secara konseptual.</li>
    <li>Dampak kenaikan TIT terhadap kerja bersih dan efisiensi termal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>TIT</em> (Turbine Inlet Temperature) = suhu gas panas pada sisi masuk sudu pengarah pertama; dibedakan dari <em>RIT</em> (Rotor Inlet Temperature) pada beberapa pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tetapkan batas <em>T</em><sub>3,max</sub> sebagai kendala optimasi saat memvariasikan rasio tekanan <em>r<sub>p</sub></em> di Bab 5 dan Bab 19.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan TIT dari 1.400 K ke 1.600 K pada siklus ideal dengan <em>T</em><sub>1</sub> = 300 K menaikkan rasio tekanan optimal dari 14,82 menjadi 18,72 dan menaikkan kerja bersih maksimum secara signifikan. Latihan: Jelaskan mengapa kenaikan TIT menuntut sistem pendinginan sudu yang makin kompleks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang metalurgi kristal tunggal atau saluran pendingin internal sudu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas batas desain <em>T</em><sub>3</sub> yang menjadi pembatas utama pada Bab 5B dan Bab 16. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara suhu nyala ruang bakar dan suhu TIT setelah pengenceran udara sekunder.</p>
  </details>
  <details>
  <summary><h3>C. Rasio bahan bakar-udara (AFR) dan pengenceran udara dingin</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan distribusi udara primer dan sekunder di ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan rasio udara-bahan bakar yang dibutuhkan untuk mencapai target <em>T</em><sub>3</sub> dari <em>T</em><sub>2</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona primer untuk pembakaran stabil mendekati stoikiometrik.</li>
    <li>Zona pengenceran (dilution zone) untuk menurunkan suhu ke target TIT.</li>
    <li>Nilai tipikal AFR massa turbin gas: 40:1 hingga 80:1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>AFR = ṁ<sub>a</sub> / ṁ<sub>f</sub> = 1/f</em>; fraksi massa gas buang <em>ṁ<sub>g</sub> = ṁ<sub>a</sub> + ṁ<sub>f</sub> = ṁ<sub>a</sub>(1 + f)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun neraca entalpi sederhana di ruang bakar untuk mengestimasi <em>f</em>. Bandingkan hasil bila massa bahan bakar diabaikan vs disertakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>f</em> = 0,02, laju aliran massa turbin <em>ṁ<sub>g</sub></em> = 1,02 <em>ṁ<sub>a</sub></em>; efek ini menambah sedikit kerja turbin relatif terhadap model udara murni. Latihan: Hitung selisih kerja turbin jika <em>f</em> = 0,025 disertakan pada perhitungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas atomisasi nozel injektor bahan bakar cair atau premixing gas kering rendah emisi (DLN).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke koreksi sifat gas buang pada Bab 7 dan uji kinerja ASME PTC 22 pada Bab 18. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara yang masuk ke ruang bakar seluruhnya terbakar pada rasio stoikiometrik.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi ruang bakar dan rugi kalor kulit (casing loss)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan ketidaksempurnaan konversi energi kimia menjadi entalpi gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan bahan bakar akibat efisiensi pembakaran &lt; 100% dan rugi kalor radiasi/konveksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efisiensi ruang bakar <em>η<sub>b</sub> = (ṁ<sub>g</sub>h<sub>3</sub> − ṁ<sub>a</sub>h<sub>2</sub>)/(ṁ<sub>f</sub>·LHV)</em>.</li>
    <li>Rugi kalor melalui selubung luar ruang bakar (umumnya &lt; 0,5–1% dari input bahan bakar).</li>
    <li>Pembakaran tak sempurna dan pengaruhnya terhadap <em>Q̇<sub>in</sub></em> aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Q̇<sub>f</sub> = ṁ<sub>f</sub>·LHV</em>; <em>Q̇<sub>in,efektif</sub> = η<sub>b</sub> Q̇<sub>f</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan rugi pembakaran (<em>1 − η<sub>b</sub></em>) dari efisiensi siklus termal gas: efisiensi total unit adalah perkalian <em>η<sub>b</sub> · η<sub>th,siklus</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika siklus menghasilkan efisiensi termal 41,36% dan ruang bakar memiliki <em>η<sub>b</sub></em> = 0,99, efisiensi energi bahan bakar ke poros turun menjadi 0,99 × 41,36% = 40,95%. Latihan: Hitung tambahan MW bahan bakar untuk unit 150 MW bila <em>η<sub>b</sub></em> turun dari 0,995 ke 0,975.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perpindahan panas dinding liner secara terperinci berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi neraca ruang bakar sebelum membahas rugi tekanan pada Bab 9. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan efisiensi pembakaran dengan efisiensi termal seluruh unit turbin gas.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan tekanan konstan vs drop tekanan aktual di ruang bakar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penyebab terjadinya penurunan tekanan antara titik 2 dan 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan parameter penurunan tekanan relatif ruang bakar sebagai persiapan menuju Bab 9.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab fisis: turbulensi pencampuran udara-bahan bakar dan akselerasi panas (Rayleigh loss).</li>
    <li>Besaran tipikal penurunan tekanan ruang bakar: 2–5% dari <em>P</em><sub>2</sub>.</li>
    <li>Pengaruh langsung terhadap rasio ekspansi turbin <em>P</em><sub>3</sub>/<em>P</em><sub>4</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ΔP<sub>comb</sub> = P<sub>2</sub> − P<sub>3</sub></em>; fraksi rugi tekanan <em>f<sub>ΔP</sub> = ΔP<sub>comb</sub>/P<sub>2</sub></em> sehingga <em>P<sub>3</sub> = P<sub>2</sub>(1 − f<sub>ΔP</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat <em>P</em><sub>3</sub> secara eksplisit saat data rugi tekanan tersedia. Bila diabaikan pada analisis ideal, nyatakan asumsi <em>P</em><sub>3</sub> = <em>P</em><sub>2</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>P</em><sub>2</sub> = 1.000 kPa dan <em>f<sub>ΔP</sub></em> = 4%, maka <em>P</em><sub>3</sub> = 960 kPa sehingga rasio ekspansi turbin turun dari 10,0 ke 9,6 (jika <em>P</em><sub>4</sub> = 100 kPa). Latihan: Hitung <em>P</em><sub>3</sub> untuk <em>P</em><sub>2</sub> = 16 bar dengan rugi tekanan 3,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik penuh dampak rugi tekanan terhadap efisiensi siklus dikerjakan pada Bab 9A.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan asumsi isobarik ideal (Bab 2) ke penyimpangan tekanan aktual (Bab 9). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan temperatur di ruang bakar menyebabkan tekanan di dalamnya naik.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan singkat bahan bakar gas alam versus distilat cair</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan jenis bahan bakar dengan nilai kalor dan kondisi operasional ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan parameter LHV dan sifat pembakaran gas alam dibanding minyak solar/distilat pada perhitungan siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai LHV tipikal gas alam (~48.000–50.000 kJ/kg) vs distilat/diesel (~42.000–43.500 kJ/kg).</li>
    <li>Dampak kandungan hidrogen dan air terhadap panas jenis gas buang.</li>
    <li>Pertimbangan praktis operasi dual-fuel untuk keandalan daya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi rasio <em>LHV<sub>gas</sub>/LHV<sub>cair</sub></em> ≈ 1,15 (berbasis massa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi laju massa bahan bakar pada keluaran termal sama, gunakan <em>ṁ<sub>f</sub> = Q̇<sub>in</sub> / (η<sub>b</sub>·LHV)</em> dengan nilai LHV spesifik bahan bakar yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memasok <em>Q̇<sub>in</sub></em> = 362,63 MW (unit 150 MW, Bab 20) dengan <em>η<sub>b</sub></em> = 0,99, dibutuhkan 7,33 kg/s gas alam (LHV 50 MJ/kg) atau 8,62 kg/s bahan bakar distilat (LHV 42,5 MJ/kg). Latihan: Hitung selisih laju massa bahan bakar per jam antara keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi kadar sulfur, viskositas pompa bahan bakar, atau pengolahan air pencuci bahan bakar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data masukan bahan bakar yang realistis bagi studi kasus Bab 20. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan laju massa bahan bakar gas dan cair dengan menganggap LHV keduanya sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Efisiensi Termal Ideal, Perbandingan Tekanan, dan Optimasi Kerja Bersih</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus efisiensi termal Siklus Brayton ideal sebagai fungsi rasio tekanan serta mencari rasio tekanan optimal untuk kerja bersih maksimum.</p>
  <details>
  <summary><h3>A. Penurunan efisiensi termal Siklus Brayton ideal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa efisiensi Brayton ideal udara-standar dingin hanya bergantung pada <em>r<sub>p</sub></em> dan <em>k</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan <em>η<sub>th,Brayton</sub> = 1 − 1/r<sub>p</sub><sup>(k−1)/k</sup></em> dari definisi Hukum I.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimulai dari <em>η<sub>th</sub> = 1 − q<sub>out</sub>/q<sub>in</sub> = 1 − (T<sub>4</sub> − T<sub>1</sub>)/(T<sub>3</sub> − T<sub>2</sub>)</em>.</li>
    <li>Substitusi kesamaan rasio temperatur isentropik <em>T<sub>2</sub>/T<sub>1</sub> = T<sub>3</sub>/T<sub>4</sub> = r<sub>p</sub><sup>(k−1)/k</sup></em>.</li>
    <li>Interpretasi fisis: menaikkan <em>r<sub>p</sub></em> selalu menaikkan efisiensi ideal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>η<sub>th,Brayton</sub> = 1 − r<sub>p</sub><sup>−(k−1)/k</sup></em>; <em>r<sub>p</sub> = P<sub>2</sub>/P<sub>1</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan: (1) tulis <em>η<sub>th</sub> = 1 − (T<sub>4</sub> − T<sub>1</sub>)/(T<sub>3</sub> − T<sub>2</sub>)</em>, (2) faktorkan <em>T<sub>1</sub></em> di pembilang dan <em>T<sub>2</sub></em> di penyebut, (3) terapkan kesamaan rasio isentropik <em>T<sub>4</sub>/T<sub>1</sub> = T<sub>3</sub>/T<sub>2</sub></em> sehingga suku kurung saling meniadakan, (4) substitusi <em>T<sub>1</sub>/T<sub>2</sub> = r<sub>p</sub><sup>−(k−1)/k</sup></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>k</em> = 1,4 dan <em>r<sub>p</sub></em> = 10, <em>η<sub>th</sub></em> = 1 − 10<sup>−0,28571</sup> = 0,4820 (48,20%). Pada <em>r<sub>p</sub></em> = 18, <em>η<sub>th</sub></em> = 1 − 18<sup>−0,28571</sup> = 0,5621 (56,21%). Latihan: Hitung <em>r<sub>p</sub></em> yang dibutuhkan agar efisiensi ideal mencapai 60% pada <em>k</em> = 1,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini hanya sah untuk siklus ideal sederhana udara-standar dingin tanpa regenerator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur analitis utama untuk membandingkan kinerja siklus aktual pada Bab 8 dan regenerasi Bab 10. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi ideal bergantung pada <em>T</em><sub>3</sub> saat memakai asumsi udara-standar dingin.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan rasio tekanan optimal untuk kerja bersih maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kompromi antara efisiensi termal dan besar kerja spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan <em>r<sub>p,opt</sub></em> untuk kerja bersih maksimum dengan <em>T</em><sub>1</sub> dan <em>T</em><sub>3</sub> tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis <em>w<sub>net</sub> = c<sub>p</sub>[T<sub>3</sub>(1 − r<sub>p</sub><sup>−e</sup>) − T<sub>1</sub>(r<sub>p</sub><sup>e</sup> − 1)]</em> dengan <em>e = (k−1)/k</em>.</li>
    <li>Turunkan <em>dw<sub>net</sub>/dr<sub>p</sub> = 0</em> untuk mendapatkan syarat <em>T<sub>2</sub> = T<sub>4</sub></em>.</li>
    <li>Rumus <em>r<sub>p,opt</sub> = (T<sub>3</sub>/T<sub>1</sub>)<sup>k/[2(k−1)]</sup></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>2</sub> = T<sub>4</sub> = √(T<sub>1</sub>T<sub>3</sub>)</em> saat kerja bersih maksimum tercapai; <em>e = (k−1)/k</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur optimasi: (1) nyatakan <em>w<sub>net</sub></em> sebagai fungsi <em>r<sub>p</sub></em> pada <em>T<sub>1</sub></em> dan <em>T<sub>3</sub></em> tetap, (2) ambil turunan pertama <em>dw<sub>net</sub>/dr<sub>p</sub> = 0</em>, (3) selesaikan <em>r<sub>p</sub><sup>2e</sup> = T<sub>3</sub>/T<sub>1</sub></em> untuk memperoleh <em>r<sub>p,opt</sub></em>, (4) uji turunan kedua negatif sebagai konfirmasi titik maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>k</em> = 1,4, eksponen <em>k/[2(k−1)]</em> = 1,75 sehingga <em>r<sub>p,opt</sub></em> = (1.400/300)<sup>1,75</sup> = 14,817. Di titik ini <em>T</em><sub>2</sub> = <em>T</em><sub>4</sub> = 648,07 K, <em>w<sub>net,max</sub></em> = 405,87 kJ/kg, dan <em>η<sub>th</sub></em> = 53,71%. Latihan: Hitung <em>r<sub>p,opt</sub></em> untuk <em>T</em><sub>3</sub> = 1.600 K (verifikasi: 18,717).</p>
  <h4>Batas Cakupan</h4>
  <p>Kondisi <em>T</em><sub>2</sub> = <em>T</em><sub>4</sub> juga menandakan titik batas di mana regenerator tidak dapat lagi memindahkan kalor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konflik desain antara memaksimalkan efisiensi (<em>r<sub>p</sub></em> tinggi) dan memaksimalkan kerja spesifik (<em>r<sub>p,opt</sub></em>). <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio tekanan optimal kerja maksimum pada siklus ber-regenerator tanpa mengecek <em>T</em><sub>4</sub> &gt; <em>T</em><sub>2</sub>.</p>
  </details>
  <details>
  <summary><h3>C. Kurva efisiensi vs kerja bersih terhadap perbandingan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan daerah operasi siklus Brayton pada berbagai nilai <em>r<sub>p</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva <em>w<sub>net</sub>(r<sub>p</sub>)</em> dan <em>η<sub>th</sub>(r<sub>p</sub>)</em> untuk menetapkan jendela desain awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah <em>r<sub>p</sub></em> rendah: kerja bersih naik cepat, efisiensi masih rendah.</li>
    <li>Titik puncak <em>w<sub>net</sub></em> di <em>r<sub>p,opt</sub></em>; kenaikan <em>r<sub>p</sub></em> lebih lanjut menurunkan <em>w<sub>net</sub></em>.</li>
    <li>Batas atas <em>r<sub>p,max</sub> = (T<sub>3</sub>/T<sub>1</sub>)<sup>k/(k−1)</sup></em> di mana <em>T</em><sub>2</sub> = <em>T</em><sub>3</sub> dan <em>w<sub>net</sub></em> = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>r<sub>p,max</sub> = r<sub>p,opt</sub><sup>2</sup></em> pada siklus ideal udara-standar dingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kedua fungsi pada sumbu mendatar <em>r<sub>p</sub></em> = 1 hingga 40. Tandai titik <em>r<sub>p,opt</sub></em> dan <em>r<sub>p,max</sub></em> sebagai panduan batas fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T</em><sub>1</sub> = 300 K dan <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p,max</sub></em> = 14,817<sup>2</sup> ≈ 219,5; meski efisiensi teoretisnya tinggi, turbin tidak menghasilkan kerja bersih apa pun. Latihan: Evaluasi <em>w<sub>net</sub></em> pada <em>r<sub>p</sub></em> = 6, 10, 14,82, dan 25 lalu gambarkan sketsa kurvanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan penurunan puncak <em>r<sub>p,opt</sub></em> akibat irreversibilitas kompresor/turbin (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis parametrik sensitivitas multi-variabel di Bab 19. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih <em>r<sub>p</sub></em> setinggi mungkin tanpa memeriksa apakah laju aliran massa yang dibutuhkan menjadi terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh rasio temperatur maksimum t = T3/T1 terhadap efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji peran batas suhu metalurgi pada ruang gerak desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek kenaikan <em>T</em><sub>3</sub>/<em>T</em><sub>1</sub> terhadap kerja bersih maksimum dan efisiensi optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter tak berdimensi <em>t = T<sub>3</sub>/T<sub>1</sub></em>.</li>
    <li>Efisiensi pada kerja bersih maksimum: <em>η<sub>th@wmax</sub> = 1 − 1/√t</em>.</li>
    <li>Dampak langsung terhadap ukuran fisik mesin untuk daya target yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>η<sub>th@wmax</sub> = 1 − (T<sub>1</sub>/T<sub>3</sub>)<sup>1/2</sup></em>; <em>w<sub>net,max</sub>/(c<sub>p</sub>T<sub>1</sub>) = (√t − 1)<sup>2</sup></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>t</em> lalu substitusi langsung ke rumus kerja bersih maksimum tak berdimensi untuk melihat sensitivitas terhadap kenaikan <em>T</em><sub>3</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat <em>T</em><sub>3</sub> naik dari 1.400 K ke 1.600 K (<em>T</em><sub>1</sub> = 300 K), <em>t</em> naik dari 4,667 ke 5,333. Kerja bersih maksimum naik dari 405,87 kJ/kg ke 516,95 kJ/kg (+27,4%)! Latihan: Hitung persentase kenaikan daya bersih jika <em>T</em><sub>1</sub> turun 15 K pada <em>T</em><sub>3</sub> tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus <em>1 − 1/√t</em> hanya berlaku tepat di titik <em>r<sub>p,opt</sub></em> siklus ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman mengapa industri turbin gas selalu berlomba menaikkan TIT. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan <em>T</em><sub>3</sub> otomatis memperkecil rasio tekanan optimal.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi luas aliran massa terhadap dimensi mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kerja spesifik <em>w<sub>net</sub></em> dengan kebutuhan laju aliran massa <em>ṁ</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan <em>ṁ</em> untuk daya keluaran target dan dampaknya terhadap ukuran kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan <em>ṁ = Ẇ<sub>net</sub> / w<sub>net</sub></em>.</li>
    <li>Kerja spesifik tinggi = laju aliran massa rendah = ukuran mesin lebih kompak.</li>
    <li>Pertimbangan biaya modal mesin vs biaya bahan bakar jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ẇ<sub>net</sub></em> (kW), <em>w<sub>net</sub></em> (kJ/kg), <em>ṁ</em> (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan target daya (misal 100 MW), hitung <em>w<sub>net</sub></em> dari siklus, lalu bagi daya dengan <em>w<sub>net</sub></em> untuk memperoleh <em>ṁ</em>. Bandingkan kebutuhan <em>ṁ</em> antara <em>r<sub>p</sub></em> optimal kerja dan <em>r<sub>p</sub></em> tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 150 MW menggunakan siklus aktual <em>r<sub>p</sub></em> = 16, <em>T</em><sub>1</sub> = 288,15 K, <em>T</em><sub>3</sub> = 1.500 K (<em>w<sub>net</sub></em> = 335,50 kJ/kg), dibutuhkan <em>ṁ</em> = 150.000 / 335,50 = 447,10 kg/s. Latihan: Hitung <em>ṁ</em> bila <em>w<sub>net</sub></em> turun 10% karena cuaca panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung diameter luar selubung kompresor secara rinci (milik rumpun permesinan fluida).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani analisis termodinamika per-kilogram menuju perhitungan ukuran unit daya Bab 20. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan konversi MW ke kW saat membagi daya terhadap <em>w<sub>net</sub></em> (kJ/kg).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Back-Work Ratio (BWR) dan Implikasinya pada Unit Daya Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rasio kerja balik yang sangat tinggi pada turbin gas dibanding siklus uap Rankine serta kepekaannya terhadap irreversibilitas.</p>
  <details>
  <summary><h3>A. Definisi Back-Work Ratio dan bentuk aljabar ideal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fraksi kerja turbin yang harus dikembalikan ke kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung BWR ideal baik dari rasio kerja maupun dari temperatur siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi umum: <em>BWR = w<sub>c</sub> / w<sub>t</sub> = Ẇ<sub>c</sub> / Ẇ<sub>t</sub></em>.</li>
    <li>Bentuk ideal udara-standar dingin: <em>BWR<sub>ideal</sub> = (T<sub>1</sub>/T<sub>3</sub>) · r<sub>p</sub><sup>(k−1)/k</sup></em>.</li>
    <li>Rentang BWR tipikal unit turbin gas modern: 40–65%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>BWR</em> tak berdimensi (dinyatakan sebagai desimal atau persentase). Kerja bersih <em>w<sub>net</sub> = w<sub>t</sub>(1 − BWR)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>w<sub>c</sub></em> dan <em>w<sub>t</sub></em> terlebih dahulu, lalu bagi. Lakukan uji silang menggunakan <em>(T<sub>1</sub>/T<sub>3</sub>)r<sub>p</sub><sup>(k−1)/k</sup></em> pada kasus ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10 ideal, BWR = 280,61 / 678,25 = 0,4137 (41,4%). Pada titik optimal <em>r<sub>p</sub></em> = 14,82, BWR = 349,81 / 755,69 = 0,4629 (46,3%). Latihan: Hitung BWR ideal untuk <em>r<sub>p</sub></em> = 18 dan <em>T</em><sub>3</sub> = 1.600 K (verifikasi: 42,8%).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai BWR aktual selalu lebih tinggi dari rumus ideal karena efisiensi isentropik &lt; 100%.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama mengapa sejarah turbin gas tertunda hingga kompresor ber-efisiensi tinggi berhasil dibuat (Bab 8). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar penyebut BWR dengan <em>w<sub>net</sub></em> atau <em>q<sub>in</sub></em>.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan BWR: turbin gas versus siklus uap Rankine</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan fisika kerja pemompaan cairan vs kompresi gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa BWR Brayton puluhan kali lipat lebih besar dari BWR Rankine.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja aliran tunak <em>∫v dP</em> sangat kecil untuk cairan tak termampatkan pada pompa Rankine.</li>
    <li>Volume jenis gas udara ratusan kali lebih besar dibanding air cair.</li>
    <li>BWR Rankine tipikal 0,5–2% vs Brayton 40–65%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>gas</sub> / v<sub>cair</sub> ≈ 10<sup>2</sup>–10<sup>3</sup></em> pada tekanan dekat atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai BWR dan kerja spesifik kedua siklus sebagai persiapan membandingkan integrasi PLTGU di Bab 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghasilkan 100 MW bersih, turbin gas dengan BWR 55% memerlukan turbin internal sekitar 222 MW dan kompresor 122 MW; siklus Rankine dengan BWR 1% hanya memerlukan turbin 101 MW dan pompa 1 MW. Latihan: Hitung daya turbin internal untuk unit 150 MW bila BWR = 54,81%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan siklus Rankine penuh berada pada Buku 67.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kontras konseptual dengan siklus uap tetangga sebelum masuk ke Bab 16. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi kompresor tidak terlalu kritis sebagaimana efisiensi pompa air pada pembangkit uap.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas BWR terhadap penurunan efisiensi komponen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efek pengali saat <em>η<sub>c</sub></em> atau <em>η<sub>t</sub></em> turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan BWR dan jatuhnya kerja bersih akibat rugi isentropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus <em>BWR<sub>aktual</sub> = w<sub>c,s</sub> / (η<sub>c</sub> η<sub>t</sub> w<sub>t,s</sub>) = BWR<sub>ideal</sub> / (η<sub>c</sub> η<sub>t</sub>)</em>.</li>
    <li>Bila <em>η<sub>c</sub></em> = 0,70 dan <em>η<sub>t</sub></em> = 0,70, nilai BWR menjadi lebih dari dua kali BWR ideal.</li>
    <li>Batas kritis <em>η<sub>c</sub> η<sub>t</sub> = BWR<sub>ideal</sub></em> di mana daya bersih tepat nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>w<sub>net,aktual</sub> = w<sub>t,s</sub> η<sub>t</sub> [1 − BWR<sub>ideal</sub>/(η<sub>c</sub> η<sub>t</sub>)]</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor <em>1/(η<sub>c</sub> η<sub>t</sub>)</em> untuk memeriksa kelayakan awal sebuah unit turbin gas. Bila mendekati 1, siklus tidak mampu menghasilkan daya bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus ideal <em>r<sub>p</sub></em> = 10 (BWR ideal 0,4137), saat <em>η<sub>c</sub></em> = 0,85 dan <em>η<sub>t</sub></em> = 0,88, BWR aktual naik menjadi 0,4137 / (0,85 × 0,88) = 0,5531 (55,3%). Latihan: Cari nilai minimum produk <em>η<sub>c</sub>η<sub>t</sub></em> agar unit masih menghasilkan kerja positif pada <em>r<sub>p</sub></em> = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis memakai asumsi udara-standar dingin untuk kejelasan tren aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan efisiensi isentropik mendalam pada Bab 8. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan efisiensi kompresor 5% hanya menurunkan efisiensi siklus sebesar 5%.</p>
  </details>
  <details>
  <summary><h3>D. BWR terhadap temperatur masuk kompresor dan TIT</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa cuaca panas menekan daya turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan BWR ketika <em>T</em><sub>1</sub> naik di musim panas atau <em>T</em><sub>3</sub> diturunkan pada beban parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan <em>T</em><sub>1</sub> memperbesar volume jenis udara sehingga kerja kompresi naik.</li>
    <li>Penurunan <em>T</em><sub>3</sub> pada beban parsial menaikkan BWR dan menjatuhkan efisiensi.</li>
    <li>Kaitan langsung dengan teknik <em>inlet air cooling</em> (pengantar konseptual menuju Bab 14).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>r<sub>p</sub></em> tetap, <em>BWR ∝ T<sub>1</sub>/T<sub>3</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan BWR pada dua titik <em>T</em><sub>1</sub> berbeda menggunakan rumus aktual untuk melihat berapa persen daya bersih hilang akibat udara panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus aktual <em>r<sub>p</sub></em> = 16, <em>T</em><sub>3</sub> = 1.500 K, <em>η<sub>c</sub></em> = 0,86, <em>η<sub>t</sub></em> = 0,90, saat <em>T</em><sub>1</sub> naik dari 288,15 K (15 °C) ke 313,15 K (40 °C), BWR melonjak dari 54,81% ke 59,56% dan kerja bersih turun dari 335,50 menjadi 300,20 kJ/kg (−10,5%). Latihan: Hitung BWR jika <em>T</em><sub>1</sub> turun menjadi 273,15 K (verifikasi: 51,95%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung penurunan kerapatan massa yang ikut mengurangi laju aliran massa kompresor (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan BWR secara langsung ke operasi lingkungan tropis Indonesia pada Bab 14. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim kinerja turbin gas pada suhu ambien 35 °C sama dengan angka rating ISO 15 °C.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi BWR terhadap sistem start-up dan kontrol kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tingginya kerja balik dengan kebutuhan motor starter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara termodinamik mengapa turbin gas tidak dapat berputar sendiri dari diam tanpa sistem starter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada putaran awal, rasio tekanan rendah dan efisiensi kompresor/turbin belum cukup untuk melampaui BWR.</li>
    <li>Kebutuhan daya motor starter atau generator sebagai starter hingga kecepatan <em>self-sustaining</em> (~50–60% putaran nominal).</li>
    <li>Peran poros tunggal vs poros ganda (<em>split-shaft</em>) pada beban mekanis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan <em>self-sustaining</em>: kondisi saat <em>Ẇ<sub>t</sub> ≥ Ẇ<sub>c</sub> + Ẇ<sub>rugi mekanis</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau neraca daya poros selama fase start-up sebagai fungsi putaran <em>N</em>: sebelum titik potong kurva daya turbin dan kompresor, torsi eksternal wajib dipasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada unit 150 MW dengan kompresor nominal ~182 MW, starter tidak memasok 182 MW penuh karena start-up dilakukan pada putaran rendah, lazimnya sekitar 1–3% daya nominal. Latihan: Jelaskan perbedaan perilaku beban kompresor saat start-up pada unit satu poros vs dua poros.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang rangkaian elektronika penggerak VFD starter atau sistem bahan bakar sekuensial.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek fisik BWR sebelum beralih ke analisis properti akurat Bab 7. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira unit turbin gas hanya butuh baterai starter kecil setara mobil penumpang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Analisis Udara-Standar Variabel (Kalor Jenis Berubah terhadap Suhu)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengganti asumsi kalor jenis konstan dengan tabel properti udara gas ideal (h, Pr, vr, s°) untuk meningkatkan ketelitian siklus bertemperatur tinggi.</p>
  <details>
  <summary><h3>A. Ketidakakuratan kalor jenis tetap pada rentang 300–1.700 K</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi galat asumsi <em>c<sub>p</sub></em> = 1,005 kJ/(kg·K).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai mengapa suhu tinggi memerlukan integral <em>c<sub>p</sub>(T)</em> atau tabel properti udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan derajat kebebasan vibrasi molekul udara (N<sub>2</sub>, O<sub>2</sub>) pada suhu tinggi.</li>
    <li>Kenaikan <em>c<sub>p</sub></em> udara dari 1,005 (300 K) hingga ~1,20 kJ/(kg·K) (1.400 K).</li>
    <li>Selisih hasil perhitungan <em>T</em><sub>2<em>s</em></sub>, <em>T</em><sub>4<em>s</em></sub>, dan <em>η<sub>th</sub></em> dibanding asumsi dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Δh = ∫<sub>T<sub>1</sub></sub><sup>T<sub>2</sub></sup> c<sub>p</sub>(T) dT = h(T<sub>2</sub>) − h(T<sub>1</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi rentang temperatur siklus: bila selisih <em>T</em><sub>3</sub> − <em>T</em><sub>1</sub> &gt; 600 K dan dibutuhkan presisi di bawah 2%, beralih dari rumus <em>c<sub>p</sub></em> konstan ke tabel properti udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemanasan udara 579 K ke 1.400 K, pemakaian <em>c<sub>p</sub></em> = 1,005 memberi <em>q<sub>in</sub></em> = 824,9 kJ/kg, padahal dari tabel udara nilai aktualnya mendekati ~930 kJ/kg (selisih &gt; 10%). Latihan: Bandingkan nilai <em>c<sub>p</sub>(T)</em> udara pada 300 K, 800 K, dan 1.500 K dari tabel properti buku teks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus mekanika statistik energi vibrasi kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar udara-standar Bab 2 dan mempersiapkan penggunaan <em>P<sub>r</sub></em> di Bab 7B. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai <em>c<sub>p</sub></em> pada suhu 300 K untuk menghitung kalor masuk di ruang bakar 1.500 K.</p>
  </details>
  <details>
  <summary><h3>B. Konsep tekanan relatif (Pr) dan volume relatif (vr)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter tak berdimensi khusus proses isentropik gas ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rasio <em>P<sub>r2</sub>/P<sub>r1</sub> = P<sub>2</sub>/P<sub>1</sub></em> untuk menyelesaikan kompresi dan ekspansi isentropik dengan kalor jenis variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi entropi standar <em>s°(T) = ∫<sub>0</sub><sup>T</sup> [c<sub>p</sub>(T)/T] dT</em>.</li>
    <li>Persamaan isentropik <em>s°(T<sub>2</sub>) − s°(T<sub>1</sub>) = R ln(P<sub>2</sub>/P<sub>1</sub>)</em>.</li>
    <li>Definisi <em>P<sub>r</sub>(T) = exp[s°(T)/R]</em> sehingga <em>P<sub>r2</sub>/P<sub>r1</sub> = r<sub>p</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>P<sub>r</sub></em> = tekanan relatif tak berdimensi (fungsi temperatur saja); <em>h</em> (kJ/kg); <em>s°</em> (kJ/kg·K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kompresi isentropik: (1) baca <em>h</em><sub>1</sub> dan <em>P<sub>r1</sub></em> di <em>T</em><sub>1</sub>, (2) hitung <em>P<sub>r2</sub> = P<sub>r1</sub> × r<sub>p</sub></em>, (3) interpolasi <em>T</em><sub>2<em>s</em></sub> dan <em>h</em><sub>2<em>s</em></sub> dari nilai <em>P<sub>r2</sub></em> di tabel udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>T</em><sub>1</sub> = 300 K (<em>P<sub>r1</sub></em> = 1,386) dan <em>r<sub>p</sub></em> = 8, diperoleh <em>P<sub>r2</sub></em> = 11,088; interpolasi tabel udara memberi <em>T</em><sub>2<em>s</em></sub> ≈ 540 K dan <em>h</em><sub>2<em>s</em></sub> ≈ 544 kJ/kg (sebagai ilustrasi urutan baca tabel). Latihan: Terapkan prosedur yang sama untuk ekspansi turbin dari <em>T</em><sub>3</sub> = 1.300 K dengan <em>r<sub>p</sub></em> = 8 menggunakan <em>P<sub>r4</sub> = P<sub>r3</sub>/r<sub>p</sub></em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter <em>P<sub>r</sub></em> tidak memiliki satuan tekanan nyata; hanya digunakan dalam rasio untuk proses isentropik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menuntaskan siklus udara-standar variabel di Bab 7C. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca <em>P<sub>r2</sub></em> langsung sebagai tekanan keluar kompresor dalam kPa atau bar.</p>
  </details>
  <details>
  <summary><h3>C. Langkah lengkap analisis Siklus Brayton variabel</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pembacaan tabel udara dari titik 1 hingga 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>w<sub>c</sub>, w<sub>t</sub>, w<sub>net</sub>, q<sub>in</sub>, BWR</em>, dan <em>η<sub>th</sub></em> memakai tabel properti udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan stasiun 1 dan 3 dari kondisi desain.</li>
    <li>Pencarian stasiun 2<em>s</em> dan 4<em>s</em> lewat <em>P<sub>r</sub></em>.</li>
    <li>Koreksi stasiun aktual 2<em>a</em> dan 4<em>a</em> langsung pada entalpi <em>h</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>h<sub>2a</sub> = h<sub>1</sub> + (h<sub>2s</sub> − h<sub>1</sub>)/η<sub>c</sub></em>; <em>h<sub>4a</sub> = h<sub>3</sub> − η<sub>t</sub>(h<sub>3</sub> − h<sub>4s</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu terapkan efisiensi isentropik pada besaran <em>h</em> (bukan langsung pada <em>T</em>) saat memakai tabel udara variabel, lalu baca kembali <em>T</em><sub>2<em>a</em></sub> dan <em>T</em><sub>4<em>a</em></sub> dari entalpi hasil koreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dibanding rumus dingin, efisiensi termal ideal yang diperoleh dari tabel udara pada <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10 turun beberapa persen akibat nilai <em>k</em> efektif gas panas yang lebih rendah dari 1,4. Latihan: Susun lembar kerja tabel 4 baris berisi <em>T, P<sub>r</sub>, h</em> untuk siklus <em>r<sub>p</sub></em> = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek uap air lembap atau produk pembakaran dengan rasio bahan bakar tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode standar perhitungan siklus pada Bab 8, Bab 10, dan Bab 20 bila perangkat lunak properti tersedia. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan interpolasi linier pada dua titik suhu yang berjauhan (&gt; 200 K) sehingga galat numerik membesar.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan polinomial NASA dan kalor jenis rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan alternatif komputasi untuk spreadsheet dan skrip teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara tabel udara, <em>c<sub>p</sub></em> rata-rata pada suhu tengah, dan polinomial NASA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan <em>c<sub>p,avg</sub></em> pada <em>T<sub>avg</sub> = (T<sub>in</sub> + T<sub>out</sub>)/2</em>.</li>
    <li>Polinomial <em>c<sub>p</sub>(T)/R = a<sub>1</sub> + a<sub>2</sub>T + a<sub>3</sub>T<sup>2</sup> + a<sub>4</sub>T<sup>3</sup> + a<sub>5</sub>T<sup>4</sup></em>.</li>
    <li>Kepraktisan integrasi numerik pada skrip Python atau Excel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>avg</sub></em> (K); koefisien polinomial NASA-7 berlaku pada rentang 200–1.000 K dan 1.000–6.000 K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk hitung tangan cepat, hitung suhu awal dengan <em>k</em> = 1,4, cari <em>T<sub>avg</sub></em> tiap komponen, lalu ulangi sekali memakai <em>c<sub>p</sub></em> dan <em>k</em> pada <em>T<sub>avg</sub></em> tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kompresor 300–579 K, <em>T<sub>avg</sub></em> ≈ 440 K di mana <em>c<sub>p</sub></em> udara mendekati 1,02 kJ/(kg·K); pada turbin 1.400–790 K, <em>T<sub>avg</sub></em> ≈ 1.095 K di mana <em>c<sub>p</sub></em> mendekati 1,16 kJ/(kg·K). Latihan: Bandingkan <em>w<sub>c</sub></em> dan <em>w<sub>t</sub></em> antara iterasi satu kali dan nilai dingin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar lengkap koefisien polinomial untuk seluruh spesies kimia pembakaran.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan otomatisasi analisis parametrik di Bab 19. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan koefisien polinomial rentang 200–1.000 K untuk menghitung titik TIT 1.500 K.</p>
  </details>
  <details>
  <summary><h3>E. Efek komposisi gas buang (CO2, H2O) terhadap kalor jenis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil pembakaran dengan properti fluida kerja di turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arah perubahan <em>c<sub>p</sub></em> dan <em>k</em> ketika udara berubah menjadi gas buang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehadiran uap air (H<sub>2</sub>O) dan karbon dioksida (CO<sub>2</sub>) menaikkan <em>c<sub>p</sub></em> campuran.</li>
    <li>Dampak penurunan <em>k</em> terhadap rasio suhu ekspansi.</li>
    <li>Signifikansi terutama pada unit dengan bahan bakar gas alam kaya hidrogen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Campuran gas ideal: <em>c<sub>p,mix</sub> = ∑ y<sub>i</sub> c<sub>p,i</sub></em> (basis fraksi massa <em>y<sub>i</sub></em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila data komposisi gas buang tersedia dari uji atau perhitungan Buku 69, gunakan sifat campuran tersebut di sisi turbin dan sifat udara di sisi kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap air pada 1.000 K memiliki <em>c<sub>p</sub></em> hampir dua kali lipat udara kering, sehingga kehadiran 5–6% massa H<sub>2</sub>O menaikkan entalpi spesifik ekspansi gas buang secara terukur. Latihan: Hitung <em>c<sub>p,mix</sub></em> untuk campuran 95% udara dan 5% uap air pada <em>c<sub>p</sub></em> masing-masing 1,14 dan 2,28 kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4>
  <p>Stoikiometri pembentukan CO<sub>2</sub> dan H<sub>2</sub>O dari bahan bakar dibahas terperinci pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan selisih kecil antara prediksi udara murni dan hasil uji kinerja ASME PTC 22 di Bab 18. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan antara gas buang dan udara semata-mata karena temperatur tanpa memperhatikan komposisi molekul.</p>
  </details>
  <details>
  <summary><h3>F. Bandingkan akurasi: model dingin, dua-properti, dan tabel variabel</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan pemilihan metode sesuai tujuan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat kompleksitas perhitungan yang seimbang antara kecepatan dan akurasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan tiga metode terhadap kecepatan, alat hitung, dan ketepatan.</li>
    <li>Kapan udara-standar dingin sudah cukup (studi tren konsep awal).</li>
    <li>Kapan tabel/perangkat lunak wajib (uji kinerja dan perbandingan vendor).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat toleransi galat: studi konsep (±5–10%) vs verifikasi desain (&lt; 1%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu deklarasikan asumsi properti di awal setiap laporan perhitungan agar hasil dapat direproduksi dan dibandingkan secara adil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengecek apakah efisiensi naik atau turun ketika <em>r<sub>p</sub></em> diubah dari 10 ke 15, udara-standar dingin memberi kesimpulan arah yang tepat; untuk menyusun neraca energi kontrak 150 MW, wajib memakai sifat gas variabel. Latihan: Tentukan metode yang tepat untuk tiga skenario: tugas kelas awal, evaluasi awal PLTGU, dan audit jaminan efisiensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pustaka perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan properti gas sebelum masuk ke rugi komponen Bab 8 dan Bab 9. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan laporan dengan lima angka desimal padahal memakai asumsi <em>c<sub>p</sub></em> tetap 1,005 kJ/(kg·K).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Irreversibilitas dan Efisiensi Isentropik Kompresor serta Turbin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan rugi gesekan fluida dan turbulensi internal yang dimodelkan melalui efisiensi isentropik serta politropik kompresor dan turbin.</p>
  <details>
  <summary><h3>A. Definisi efisiensi isentropik kompresor (ηc)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan kerja kompresi dan kenaikan suhu keluar akibat rugi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menerapkan <em>η<sub>c</sub></em> untuk menghitung keadaan keluar aktual 2<em>a</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: <em>η<sub>c</sub> = (h<sub>2s</sub> − h<sub>1</sub>)/(h<sub>2a</sub> − h<sub>1</sub>)</em>.</li>
    <li>Untuk <em>c<sub>p</sub></em> tetap: <em>η<sub>c</sub> = (T<sub>2s</sub> − T<sub>1</sub>)/(T<sub>2a</sub> − T<sub>1</sub>)</em>.</li>
    <li>Nilai tipikal industri kompresor aksial modern: 84–90%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>η<sub>c</sub></em> selalu &lt; 1; kerja kompresor aktual <em>w<sub>c,a</sub> = w<sub>c,s</sub>/η<sub>c</sub></em>; entropi naik <em>s<sub>2a</sub> &gt; s<sub>2s</sub> = s<sub>1</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung <em>T<sub>2s</sub></em> secara isentropik, (2) cari kenaikan suhu ideal <em>ΔT<sub>s</sub> = T<sub>2s</sub> − T<sub>1</sub></em>, (3) bagi dengan <em>η<sub>c</sub></em> dan tambahkan ke <em>T<sub>1</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>T</em><sub>1</sub> = 300 K, <em>r<sub>p</sub></em> = 10 (<em>T<sub>2s</sub></em> = 579,21 K), dan <em>η<sub>c</sub></em> = 0,85, diperoleh <em>T<sub>2a</sub></em> = 300 + (579,21 − 300)/0,85 = 628,48 K serta <em>w<sub>c,a</sub></em> = 330,12 kJ/kg (+49,52 kJ/kg dibanding ideal). Latihan: Hitung <em>T<sub>2a</sub></em> dan <em>w<sub>c,a</sub></em> untuk <em>r<sub>p</sub></em> = 16, <em>T</em><sub>1</sub> = 288,15 K, <em>η<sub>c</sub></em> = 0,86 (verifikasi: 692,96 K; 406,83 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung peta surge/stall atau rugi aerodinamika per tingkat sudu (milik rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan fondasi aliran tunak Buku 65 dan menentukan titik awal ruang bakar aktual di Bab 4 dan Bab 9. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kenaikan suhu ideal <em>(T<sub>2s</sub> − T<sub>1</sub>)</em> dengan <em>η<sub>c</sub></em> alih-alih membaginya.</p>
  </details>
  <details>
  <summary><h3>B. Definisi efisiensi isentropik turbin (ηt)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengurangan kerja poros dan naiknya suhu gas buang aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menerapkan <em>η<sub>t</sub></em> untuk menghitung keadaan keluar aktual 4<em>a</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: <em>η<sub>t</sub> = (h<sub>3</sub> − h<sub>4a</sub>)/(h<sub>3</sub> − h<sub>4s</sub>)</em>.</li>
    <li>Untuk <em>c<sub>p</sub></em> tetap: <em>η<sub>t</sub> = (T<sub>3</sub> − T<sub>4a</sub>)/(T<sub>3</sub> − T<sub>4s</sub>)</em>.</li>
    <li>Nilai tipikal industri turbin gas daya modern: 87–92%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>η<sub>t</sub></em> selalu &lt; 1; kerja turbin aktual <em>w<sub>t,a</sub> = η<sub>t</sub> w<sub>t,s</sub></em>; <em>T<sub>4a</sub> &gt; T<sub>4s</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung <em>T<sub>4s</sub></em> secara isentropik, (2) cari penurunan suhu ideal <em>ΔT<sub>s</sub> = T<sub>3</sub> − T<sub>4s</sub></em>, (3) kalikan dengan <em>η<sub>t</sub></em> lalu kurangkan dari <em>T<sub>3</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10 (<em>T<sub>4s</sub></em> = 725,13 K), dan <em>η<sub>t</sub></em> = 0,88, diperoleh <em>T<sub>4a</sub></em> = 1.400 − 0,88 × (1.400 − 725,13) = 806,11 K dan <em>w<sub>t,a</sub></em> = 596,86 kJ/kg. Latihan: Verifikasi bahwa untuk <em>T</em><sub>3</sub> = 1.500 K, <em>r<sub>p</sub></em> = 16, <em>η<sub>t</sub></em> = 0,90 diperoleh <em>T<sub>4a</sub></em> = 761,36 K dan <em>w<sub>t,a</sub></em> = 742,33 kJ/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan pencampuran udara pendingin sudu secara terpisah per baris sudu.</p>
  <h4>Keterkaitan</h4>
  <p>Kenaikan <em>T<sub>4a</sub></em> yang dihasilkan menjadi potensi tambahan bagi regenerator (Bab 10) dan HRSG PLTGU (Bab 16). <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi penurunan suhu turbin ideal dengan <em>η<sub>t</sub></em> sehingga <em>T<sub>4a</sub></em> tampak lebih dingin daripada ideal.</p>
  </details>
  <details>
  <summary><h3>C. Dampak gabungan ηc dan ηt terhadap efisiensi siklus dan kerja bersih</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kedua efisiensi komponen ke dalam kinerja siklus utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menguraikan penurunan tajam efisiensi serta kerja bersih akibat rugi isentropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>w<sub>net,a</sub> = w<sub>t,a</sub> − w<sub>c,a</sub></em>.</li>
    <li><em>q<sub>in,a</sub> = c<sub>p</sub>(T<sub>3</sub> − T<sub>2a</sub>)</em> sedikit menurun karena <em>T<sub>2a</sub></em> naik.</li>
    <li>Penurunan tajam <em>w<sub>net</sub></em> tetap mendominasi sehingga <em>η<sub>th,a</sub></em> anjlok jauh di bawah ideal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>η<sub>th,a</sub> = (w<sub>t,a</sub> − w<sub>c,a</sub>) / q<sub>in,a</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi seluruh empat stasiun (1, 2<em>a</em>, 3, 4<em>a</em>) secara berurutan, lalu hitung rasio terhadap kasus ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10, <em>η<sub>c</sub></em> = 0,85, <em>η<sub>t</sub></em> = 0,88: <em>w<sub>net</sub></em> = 596,86 − 330,12 = 266,73 kJ/kg (−32,9% dari ideal 397,64), <em>q<sub>in</sub></em> = 775,38 kJ/kg, sehingga <em>η<sub>th,a</sub></em> = 34,40% (turun dari 48,20%). Latihan: Bandingkan kepekaan <em>η<sub>th,a</sub></em> bila <em>η<sub>c</sub></em> naik +2% vs <em>η<sub>t</sub></em> naik +2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan rugi tekanan saluran dan rugi mekanis (Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur siklus aktual sederhana sebelum memasuki modifikasi siklus Bab 10–13. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi siklus aktual sama dengan perkalian <em>η<sub>th,ideal</sub> × η<sub>c</sub> × η<sub>t</sub></em>.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi politropik (tahap-kecil) pada rasio tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa <em>η<sub>c</sub></em> turun sedangkan <em>η<sub>t</sub></em> naik saat <em>r<sub>p</sub></em> diperbesar pada kualitas aerodinamika sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi efisiensi politropik (<em>η<sub>pc</sub>, η<sub>pt</sub></em>) menjadi efisiensi isentropik keseluruhan pada berbagai <em>r<sub>p</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek pemanasan ulang internal kompresor (<em>preheat effect</em>): membuat <em>η<sub>c</sub> &lt; η<sub>pc</sub></em>.</li>
    <li>Efek pemanasan ulang internal turbin (<em>reheat factor</em>): membuat <em>η<sub>t</sub> &gt; η<sub>pt</sub></em>.</li>
    <li>Pentingnya efisiensi politropik saat membandingkan mesin berbeda rasio tekanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor: <em>η<sub>c</sub> = (r<sub>p</sub><sup>e</sup> − 1) / (r<sub>p</sub><sup>e/η<sub>pc</sub></sup> − 1)</em>; Turbin: <em>η<sub>t</sub> = (1 − r<sub>p</sub><sup>−e·η<sub>pt</sub></sup>) / (1 − r<sub>p</sub><sup>−e</sup>)</em>, dengan <em>e = (k−1)/k</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat melakukan sapuan <em>r<sub>p</sub></em> lebar (misal 4 hingga 40) di Bab 19, tahan <em>η<sub>pc</sub></em> dan <em>η<sub>pt</sub></em> tetap agar perbandingan mutu aerodinamika antar-desain adil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>η<sub>pc</sub></em> = 0,88 dan <em>k</em> = 1,4, pada <em>r<sub>p</sub></em> = 10 diperoleh <em>η<sub>c</sub></em> = 0,842, sedangkan pada <em>r<sub>p</sub></em> = 25 turun menjadi 0,822. Latihan: Hitung <em>η<sub>t</sub></em> untuk <em>η<sub>pt</sub></em> = 0,88 pada <em>r<sub>p</sub></em> = 10 dan <em>r<sub>p</sub></em> = 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi diferensial tahap-kecil mendetail mengacu pada Buku 64 (<em>Gas Ideal dan Proses Politropik</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis parametrik perbandingan tekanan pada Bab 19. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai <em>η<sub>c</sub></em> tetap pada sapuan <em>r<sub>p</sub></em> ekstrem dari 2 sampai 50.</p>
  </details>
  <details>
  <summary><h3>E. Pergeseran rasio tekanan optimal pada siklus aktual</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana irreversibilitas menurunkan <em>r<sub>p,opt</sub></em> dan memunculkan puncak efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa efisiensi termal siklus aktual memiliki titik maksimum (tidak naik terus seperti ideal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada siklus ideal, <em>η<sub>th</sub></em> naik monoton dengan <em>r<sub>p</sub></em>.</li>
    <li>Pada siklus aktual, di <em>r<sub>p</sub></em> sangat tinggi kerja kompresi tumbuh lebih cepat dari manfaat panas.</li>
    <li>Puncak <em>η<sub>th,aktual</sub></em> selalu terletak pada <em>r<sub>p</sub></em> lebih tinggi dari puncak <em>w<sub>net,aktual</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi desain kompromi: <em>r<sub>p,wmax</sub> &lt; r<sub>p,desain</sub> ≤ r<sub>p,ηmax</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perhitungan numerik <em>w<sub>net,a</sub></em> dan <em>η<sub>th,a</sub></em> pada <em>r<sub>p</sub></em> = 6, 10, 14, 18, 24, 30 untuk <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>η<sub>c</sub></em> = 0,85, <em>η<sub>t</sub></em> = 0,88 guna menemukan kedua puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>T</em><sub>1</sub> = 288,15 K, <em>T</em><sub>3</sub> = 1.500 K, <em>η<sub>c</sub></em> = 0,86, <em>η<sub>t</sub></em> = 0,90, memilih <em>r<sub>p</sub></em> = 16 memberi efisiensi 41,36% dan kerja bersih 335,50 kJ/kg—mendekati kompromi optimal unit beban menengah. Latihan: Cari titik <em>r<sub>p</sub></em> yang memaksimalkan efisiensi untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan optimasi biaya investasi modal (LCC).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pemilihan titik desain pada Bab 19. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi aktual terus meningkat hingga mendekati batas <em>r<sub>p,max</sub></em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rugi Tekanan, Kebocoran Aliran, dan Efisiensi Mekanis-Elektrik pada Siklus Aktual</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi model siklus aktual di luar komponen kompresor dan turbin dengan memperhitungkan rugi aliran saluran, kebocoran/bleed, dan transmisi daya poros.</p>
  <details>
  <summary><h3>A. Pemodelan rugi tekanan saluran masuk, ruang bakar, dan buang</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pengurangan rasio ekspansi turbin akibat hambatan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi <em>P</em><sub>1</sub>, <em>P</em><sub>3</sub>, dan <em>P</em><sub>4</sub> untuk menghitung penurunan <em>w<sub>t</sub></em> dan <em>η<sub>th</sub></em> akibat rugi tekanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tekanan filter/saluran masuk (<em>ΔP<sub>inlet</sub></em>): tipikal 0,5–1,5 kPa (~0,5–1,5%).</li>
    <li>Rugi tekanan ruang bakar (<em>ΔP<sub>comb</sub></em>): tipikal 2–5% dari <em>P</em><sub>2</sub>.</li>
    <li>Rugi tekanan balik saluran buang/HRSG (<em>ΔP<sub>exhaust</sub></em>): tipikal 1–4 kPa (~1–4%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>r<sub>p,t</sub> = P<sub>3</sub>/P<sub>4</sub> = r<sub>p,c</sub> · (1 − f<sub>comb</sub>) · (P<sub>1</sub>/P<sub>4</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan faktor rugi tekanan di setiap sambungan sebelum menghitung <em>T<sub>4s</sub></em>. Bandingkan kerja turbin dengan dan tanpa rugi tekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus aktual Bab 8C (<em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p,c</sub></em> = 10, <em>η<sub>c</sub></em> = 0,85, <em>η<sub>t</sub></em> = 0,88), rugi tekanan ruang bakar 4% menurunkan <em>r<sub>p,t</sub></em> dari 10,0 ke 9,6. Hasilnya <em>T<sub>4a</sub></em> naik ke 813,60 K, <em>w<sub>t</sub></em> turun ke 589,33 kJ/kg, <em>w<sub>net</sub></em> turun ke 259,21 kJ/kg, dan <em>η<sub>th</sub></em> turun dari 34,40% menjadi 33,43% (−0,97 poin persen). Latihan: Hitung dampaknya bila ditambah rugi tekanan balik buang 2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kerugian gesekan pipa atau perancangan filter udara secara mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan selisih efisiensi antara konfigurasi siklus terbuka sederhana dan yang dilengkapi HRSG di Bab 16. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi <em>ΔP</em> dari tekanan keluaran dalam satuan gauge dan lupa mengonversi ke absolut.</p>
  </details>
  <details>
  <summary><h3>B. Rugi mekanis bantalan, gearbox, dan efisiensi generator</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan daya poros bersih menjadi daya listrik aktual di terminal generator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya listrik keluaran <em>Ẇ<sub>el</sub></em> dengan menyertakan <em>η<sub>m</sub></em> dan <em>η<sub>gen</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi mekanis bantalan/poros <em>η<sub>m</sub></em>: tipikal 0,98–0,99.</li>
    <li>Efisiensi gearbox (jika dipakai pada unit kecil/aeroderivative): 0,97–0,985.</li>
    <li>Efisiensi generator listrik <em>η<sub>gen</sub></em>: tipikal 0,97–0,988.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ẇ<sub>el</sub> = η<sub>gen</sub> · [η<sub>m</sub> Ẇ<sub>t</sub> − Ẇ<sub>c</sub>]</em> (atau disederhanakan <em>η<sub>m</sub> η<sub>gen</sub> Ẇ<sub>net</sub></em> untuk estimasi awal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan rugi transmisi mekanis dengan kerja turbin sebelum dikurangi kerja kompresor pada neraca poros yang teliti; cantumkan apakah efisiensi yang dikutip adalah basis poros atau terminal listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <em>Ẇ<sub>net</sub></em> = 150 MW poros, <em>η<sub>m</sub></em> = 0,985 dan <em>η<sub>gen</sub></em> = 0,98, maka daya listrik terminal ≈ 144,8 MW. Latihan: Hitung daya poros minimum yang harus dihasilkan siklus agar keluaran terminal tetap 150 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain kelistrikan generator sinkron berada di Bidang 04 (Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan kesetaraan basis saat membandingkan hasil siklus dengan rating pabrikan pada Bab 18. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi siklus poros (tanpa rugi generator) langsung dengan efisiensi bersih pembangkit.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi udara pendingin sudu dan kebocoran (bleed air)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak termodinamik pengambilan udara bertekanan dari kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengurangan aliran massa efektif di ruang bakar akibat fraksi udara pendingin <em>β</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian udara kompresor (5–15% pada unit modern) dialihkan untuk mendinginkan sudu turbin baris awal.</li>
    <li>Udara ini menerima kerja kompresi tetapi tidak ikut dibakar di ruang bakar utama.</li>
    <li>Penurunan suhu gas akibat pencampuran udara pendingin di dalam turbin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi bleed <em>β = ṁ<sub>cool</sub> / ṁ<sub>c</sub></em>; aliran masuk ruang bakar <em>ṁ<sub>cc</sub> = (1 − β) ṁ<sub>c</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model sederhana dua aliran: kompresor menekan <em>ṁ<sub>c</sub></em>, ruang bakar memanaskan <em>(1−β)ṁ<sub>c</sub></em>, lalu keduanya bercampur kembali secara adiabatik sebelum atau selama ekspansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <em>ṁ<sub>c</sub></em> = 400 kg/s dan <em>β</em> = 0,08, sebanyak 32 kg/s udara bertekanan melewati ruang bakar sehingga efisiensi siklus sedikit turun namun sudu bertahan di suhu TIT lebih tinggi. Latihan: Hitung kerja kompresi yang diserap oleh udara pendingin tersebut bila <em>w<sub>c</sub></em> = 406,83 kJ/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Model pencampuran pendinginan film per tingkat sudu tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kompromi metalurgi Bab 4B terhadap penalti aliran massa siklus aktual. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kerja kompresi yang telah dikonsumsi udara pendingin dalam neraca daya poros.</p>
  </details>
  <details>
  <summary><h3>D. Daya bantu (auxiliaries) dan pemakaian sendiri unit</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan efisiensi kotor (gross) dari efisiensi bersih (net) unit daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan daya <em>gross</em> di terminal generator dan daya <em>net</em> setelah beban bantu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban bantu umum: pompa pelumas, kipas pendingin, kompresor gas bahan bakar (bila tekanan pasok rendah), dan kontrol.</li>
    <li>Orde besaran beban bantu unit siklus sederhana: 1–3% dari daya kotor.</li>
    <li>Dampak kompresor bahan bakar gas bila tekanan pipa gas &lt; tekanan ruang bakar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ẇ<sub>net,plant</sub> = Ẇ<sub>gross</sub> − Ẇ<sub>aux</sub></em>; <em>η<sub>net</sub> = Ẇ<sub>net,plant</sub> / Q̇<sub>f</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membaca dokumen spesifikasi, catat apakah angka efisiensi dan daya mengacu pada kondisi <em>gross</em> atau <em>net</em> agar perbandingan adil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unit dengan daya kotor 150 MW dan beban bantu 3 MW (2%) menghasilkan 147 MW bersih; efisiensi 41,36% kotor turun menjadi 40,53% bersih. Latihan: Hitung penurunan efisiensi bersih jika sebuah kompresor bahan bakar membutuhkan tambahan 2 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail operasional gardu dan sistem bantu pembangkit milik Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memahami batas kendali pengujian pada ASME PTC 22-2023 di Bab 18. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka efisiensi kotor unit A dengan efisiensi bersih unit B tanpa normalisasi.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi neraca energi total siklus aktual</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh rugi dari bahan bakar hingga terminal listrik bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun diagram neraca kerugian (Sankey sederhana) untuk memvalidasi tidak ada energi yang hilang tanpa penjelasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan 100% energi bahan bakar (LHV).</li>
    <li>Pembagian ke daya listrik bersih, rugi pembakaran, rugi mekanis/generator, beban bantu, dan panas gas buang.</li>
    <li>Dominasi energi panas gas buang (50–60%) sebagai alasan lahirnya regenerator dan PLTGU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Q̇<sub>f</sub> = Ẇ<sub>net,plant</sub> + Q̇<sub>exhaust</sub> + Q̇<sub>comb,loss</sub> + Ẇ<sub>mech/gen</sub> + Ẇ<sub>aux</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan semua keluaran dan rugi; selisih penutupan neraca harus di bawah 0,1% (dalam perhitungan teoretis harus tepat 0%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 100% input bahan bakar unit siklus sederhana aktual, ~34–41% menjadi listrik, ~1% rugi pembakaran, ~2–3% rugi mekanis/elektrik &amp; bantu, dan ~55–63% keluar sebagai panas gas buang pada 500–550 °C. Latihan: Susun persentase tiap komponen neraca untuk unit 150 MW Bab 9D.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan kualitas energi berbasis entropi/eksergi dibahas secara terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuantitatif langsung mengapa Bab 10 (regenerasi) dan Bab 16 (PLTGU) sangat berharga. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut panas gas buang sebagai rugi efisiensi tanpa menyadari tingginya potensi suhu gas tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Siklus Brayton dengan Regenerator (Recuperator)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan panas gas buang turbin untuk memanaskan awal udara keluar kompresor sehingga kebutuhan bahan bakar di ruang bakar menurun drastis.</p>
  <details>
  <summary><h3>A. Prinsip kerja regenerator dan syarat temperatur T4 &gt; T2</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi fisis mutlak agar pemulihan panas internal dapat terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan regenerator bermanfaat secara termodinamika dan kapan ia justru merugikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran udara keluar kompresor (titik 2) dipanaskan oleh gas buang turbin (titik 4) di dalam penukar kalor lawan arah.</li>
    <li>Syarat termodinamika: <em>T<sub>4</sub> &gt; T<sub>2</sub></em> (sisi kanan bawah titik perpotongan <em>r<sub>p,opt</sub></em>).</li>
    <li>Regenerator menghemat <em>q<sub>in</sub></em> tanpa mengubah kerja bersih ideal <em>w<sub>net</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stasiun baru: 5 (keluaran udara dingin regenerator menuju ruang bakar), 6 (keluaran gas panas regenerator menuju atmosfer).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek <em>T<sub>4</sub> − T<sub>2</sub></em> sebelum memasang regenerator dalam model. Bila <em>T<sub>4</sub> ≤ T<sub>2</sub></em>, regenerator akan mendinginkan udara dan menurunkan efisiensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus ideal <em>T</em><sub>1</sub> = 300 K, <em>T</em><sub>3</sub> = 1.400 K, <em>r<sub>p</sub></em> = 10, <em>T</em><sub>2</sub> = 579,21 K &lt; <em>T</em><sub>4</sub> = 725,13 K (selisih +145,92 K), sehingga regenerasi bekerja baik. Pada <em>r<sub>p</sub></em> = 16, <em>T</em><sub>2</sub> = 662,45 K &gt; <em>T</em><sub>4</sub> = 634,01 K, sehingga regenerasi tidak mungkin dilakukan. Latihan: Tentukan batas rasio tekanan maksimum untuk regenerasi pada <em>T</em><sub>1</sub> = 300 K dan <em>T</em><sub>3</sub> = 1.600 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang dimensi pelat, sirip, atau kelelahan termal penukar kalor (milik perpindahan panas).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kondisi titik <em>T</em><sub>2</sub> = <em>T</em><sub>4</sub> dari Bab 5B sebagai batas atas penggunaan regenerator. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang persamaan regenerator pada siklus rasio tekanan tinggi (mis. <em>r<sub>p</sub></em> = 25) tanpa memeriksa <em>T</em><sub>4</sub> &gt; <em>T</em><sub>2</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Efektivitas regenerator (ε) dan penentuan titik T5</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat kinerja penukar kalor nyata terhadap batas ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung temperatur <em>T</em><sub>5</sub> dan <em>T</em><sub>6</sub> menggunakan definisi efektivitas regenerator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efektivitas: <em>ε = (h<sub>5</sub> − h<sub>2</sub>)/(h<sub>4</sub> − h<sub>2</sub>)</em>.</li>
    <li>Untuk <em>c<sub>p</sub></em> konstan: <em>ε = (T<sub>5</sub> − T<sub>2</sub>)/(T<sub>4</sub> − T<sub>2</sub>)</em>.</li>
    <li>Rentang efektivitas praktis industri: 0,70–0,85 (nilai lebih tinggi menuntut luas permukaan sangat besar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>5</sub> = T<sub>2</sub> + ε(T<sub>4</sub> − T<sub>2</sub>)</em>; dari neraca kalor adiabatik <em>T<sub>6</sub> = T<sub>4</sub> − (T<sub>5</sub> − T<sub>2</sub>)</em> (bila <em>ṁc<sub>p</sub></em> kedua sisi sama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>T</em><sub>5</sub> dari <em>T</em><sub>2</sub>, <em>T</em><sub>4</sub>, dan <em>ε</em>. Lalu ganti batas bawah masukan kalor ruang bakar dari <em>T</em><sub>2</sub> menjadi <em>T</em><sub>5</sub>: <em>q<sub>in,reg</sub> = c<sub>p</sub>(T<sub>3</sub> − T<sub>5</sub>)</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus ideal <em>r<sub>p</sub></em> = 10 (<em>T</em><sub>2</sub> = 579,21 K, <em>T</em><sub>4</sub> = 725,13 K) dengan <em>ε</em> = 0,80: <em>T</em><sub>5</sub> = 579,21 + 0,80 × (725,13 − 579,21) = 695,94 K. Masukan kalor turun dari 824,90 ke 707,58 kJ/kg sehingga <em>η<sub>th,reg</sub></em> melonjak dari 48,20% ke 56,20%. Latihan: Hitung <em>T</em><sub>5</sub> dan <em>η<sub>th,reg</sub></em> untuk <em>ε</em> = 0,70 dan 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi <em>C<sub>min</sub> = C<sub>max</sub></em> (laju kapasitas kalor kedua aliran sama) digunakan pada bentuk dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke penerapan pada siklus aktual (Bab 10C) dan ICR (Bab 13). <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>T</em><sub>5</sub> dapat melampaui <em>T</em><sub>4</sub> pada penukar kalor lawan arah.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi termal siklus regenerasi ideal versus aktual</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembalikan tren efisiensi terhadap rasio tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menafsirkan rumus <em>η<sub>th,reg,ideal</sub> = 1 − (T<sub>1</sub>/T<sub>3</sub>) r<sub>p</sub><sup>(k−1)/k</sup></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada regenerasi ideal (<em>ε</em> = 1), efisiensi justru tertinggi saat <em>r<sub>p</sub></em> rendah!</li>
    <li>Pada siklus aktual, rugi isentropik menaikkan <em>T<sub>4a</sub></em> sehingga manfaat regenerator justru makin besar pada siklus nyata.</li>
    <li>Kompromi ukuran fisik: di <em>r<sub>p</sub></em> terlalu rendah, efisiensi tinggi tetapi kerja bersih sangat kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ideal (<em>ε</em> = 1): <em>η<sub>th,reg</sub> = 1 − (T<sub>1</sub>/T<sub>3</sub>)r<sub>p</sub><sup>e</sup> = 1 − BWR<sub>ideal</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan <em>η<sub>th</sub></em> tanpa dan dengan regenerator pada siklus aktual: pastikan <em>q<sub>in</sub></em> dihitung dari <em>T</em><sub>3</sub> − <em>T</em><sub>5</sub> dan kerja bersih tidak berubah bila rugi tekanan diabaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus aktual <em>r<sub>p</sub></em> = 10, <em>η<sub>c</sub></em> = 0,85, <em>η<sub>t</sub></em> = 0,88 (<em>T<sub>2a</sub></em> = 628,48 K, <em>T<sub>4a</sub></em> = 806,11 K, <em>w<sub>net</sub></em> = 266,73 kJ/kg), regenerator <em>ε</em> = 0,80 menghasilkan <em>T</em><sub>5</sub> = 770,59 K dan <em>q<sub>in</sub></em> = 632,56 kJ/kg, sehingga <em>η<sub>th</sub></em> melonjak dari 34,40% menjadi 42,17% (+7,77 poin persen). Latihan: Bandingkan kenaikan efisiensi regenerator pada <em>r<sub>p</sub></em> = 6 vs <em>r<sub>p</sub></em> = 12 aktual.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ringkas <em>1 − (T<sub>1</sub>/T<sub>3</sub>)r<sub>p</sub><sup>e</sup></em> hanya sah bila <em>ε</em> = 1 dan siklus ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerangkan alasan unit mikroturbin bertekanan rendah (~3–5 bar) hampir selalu memakai recuperator. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus <em>1 − (T<sub>1</sub>/T<sub>3</sub>)r<sub>p</sub><sup>e</sup></em> untuk menghitung regenerator dengan efektivitas 0,75.</p>
  </details>
  <details>
  <summary><h3>D. Penalti penurunan tekanan pada kedua sisi regenerator</h3></summary>
  <p><strong>Catatan:</strong> Menilai kompromi antara tambahan efektivitas dan kerugian tekanan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa besar penurunan tekanan regenerator menggerus kerja bersih turbin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran udara sisi dingin menambah rugi tekanan antara kompresor dan ruang bakar (2–3%).</li>
    <li>Saluran gas panas menambah tekanan balik di sisi keluar turbin (2–4%).</li>
    <li>Dampak penurunan <em>η<sub>th</sub></em> akibat kedua rugi tekanan tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>P<sub>3</sub> = P<sub>2</sub>(1 − f<sub>reg,c</sub> − f<sub>comb</sub>)</em>; <em>P<sub>4</sub> = P<sub>amb</sub>(1 + f<sub>reg,h</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi perhitungan ekspansi turbin menggunakan <em>r<sub>p,t</sub></em> yang telah dikurangi kedua sisi rugi tekanan, lalu bandingkan dengan manfaat penghematan <em>q<sub>in</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rugi tekanan kedua sisi regenerator secara total menurunkan rasio ekspansi efektif turbin dari 10,0 menjadi 9,3, sebagian dari kenaikan +7,77 poin persen efisiensi di Bab 10C akan terkikis sekitar 1–2 poin persen. Latihan: Hitung persis nilai <em>w<sub>t</sub></em> dan <em>η<sub>th</sub></em> untuk kasus Bab 10C bila <em>r<sub>p,t</sub></em> turun ke 9,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Rugi tekanan sisi pelat dihitung empiris dalam mata kuliah Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan evaluasi realistis modifikasi siklus sebelum dibandingkan dengan PLTGU (Bab 16). <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai efektivitas regenerator setinggi mungkin (mis. 0,95) tanpa memperhitungkan biaya modal dan rugi tekanannya.</p>
  </details>
  <details>
  <summary><h3>E. Recuperator versus regenerator putar (rotary)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua tipe fisik penukar kalor gas-ke-gas yang dipakai di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakteristik kebocoran, berat, dan aplikasi antara recuperator statis dan regenerator putar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Recuperator (statis): tidak ada bagian bergerak, dua fluida terpisah dinding logam, umum pada unit daya darat &amp; mikroturbin.</li>
    <li>Regenerator putar (matriks berputar): kompak, efektivitas tinggi, namun rentan kebocoran segel antara udara bertekanan dan gas buang.</li>
    <li>Dalam istilah Buku 66 dan buku teks termodinamika, keduanya lazim disebut regenerator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi kebocoran segel <em>η<sub>seal</sub></em> pada regenerator putar; beda tekanan antar-sisi ≈ <em>P</em><sub>2</sub> − <em>P</em><sub>atm</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih recuperator statis bila keandalan segel dan tekanan tinggi (&gt; 8 bar) diprioritaskan; tinjau regenerator putar hanya pada unit kompak tekanan rendah tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin gas stasiun kompresor pipa gas alam lazim menggunakan recuperator baja tahan karat atau paduan super statis karena beroperasi 8.000 jam/tahun tanpa henti. Latihan: Susun tabel perbandingan 4 kriteria antara recuperator statis dan regenerator putar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan tegangan termal lasan manifold recuperator.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan wawasan pemilihan perangkat keras konseptual untuk siklus ICR pada Bab 13. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua regenerator turbin gas stasioner berbentuk roda keramik berputar.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi siklus regenerasi dan konflik dengan PLTGU</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan regenerator tepat dipasang dan kapan harus dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pembangkit besar PLTGU jarang memakai regenerator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Regenerator menurunkan <em>T</em><sub>6</sub> (suhu gas buang) ke ~250–350 °C.</li>
    <li>Jika unit dipasangkan dengan siklus uap (PLTGU), suhu gas buang turbin dibutuhkan tinggi (~550–620 °C) untuk menguapkan air di HRSG.</li>
    <li>Aplikasi ideal regenerator: siklus tunggal daya kecil-menengah (mikroturbin, stasiun pipa gas terpencil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan pemanfaatan kalor buang: internal (regenerator) vs eksternal (HRSG siklus gabungan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan satu pertanyaan penentu: apakah gas buang masih akan dipakai untuk menghasilkan uap proses/listrik di hilir? Jika ya, hindari regenerator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unit aeroderivative atau mikroturbin 200 kW di lokasi terpencil tidak memiliki jaringan uap, sehingga recuperator menjadi solusi utama menaikkan efisiensi dari ~18% ke ~30%. Latihan: Beri alasan termodinamik mengapa memasang regenerator sebelum HRSG menurunkan kinerja keseluruhan PLTGU.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis termodinamika siklus gabungan dibahas lengkap pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan desain Bab 10 langsung ke kompromi sistem Bab 16. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa regenerator selalu harus dipasang pada setiap turbin gas modern.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Siklus Brayton dengan Pendinginan Antara (Intercooling) Multitahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengurangan kerja kompresor melalui kompresi bertahap dengan pendinginan isobarik di antara tahap, menuju pendekatan kompresi isotermal.</p>
  <details>
  <summary><h3>A. Prinsip kompresi bertahap dan pendekatan isotermal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mendinginkan udara di tengah kompresi menghemat kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan termodinamik penurunan <em>w<sub>c</sub></em> lewat pendinginan antara (intercooling) pada diagram <em>P-v</em> dan <em>T-s</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja kompresi aliran tunak <em>w<sub>c</sub> = ∫v dP</em> proporsional dengan volume jenis <em>v</em>.</li>
    <li>Mendinginkan udara pada tekanan menengah <em>P<sub>x</sub></em> menurunkan <em>v</em> sebelum tahap kedua.</li>
    <li>Batas teoretis jumlah tahap tak hingga = kompresi isotermal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stasiun: 1 (masuk LP), 2 (keluar LP), 3 (keluar intercooler, <em>T<sub>3</sub> ≈ T<sub>1</sub></em>), 4 (keluar HP); rasio tekanan tahap <em>r<sub>p1</sub> = P<sub>x</sub>/P<sub>1</sub></em> dan <em>r<sub>p2</sub> = P<sub>2</sub>/P<sub>x</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan dua garis isobarik <em>P<sub>1</sub></em>, <em>P<sub>2</sub></em> dan satu garis antara <em>P<sub>x</sub></em> pada diagram <em>P-v</em>. Arsir luas penghematan kerja di antara kurva politropik/isentropik tunggal dan kurva bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus ideal <em>T<sub>1</sub></em> = 300 K dan <em>r<sub>p</sub></em> = 10, kompresi tunggal membutuhkan <em>w<sub>c</sub></em> = 280,61 kJ/kg. Kompresi dua tahap dengan intercooling sempurna ke 300 K pada tekanan optimal <em>r<sub>p,s</sub> = √10</em> = 3,162 hanya membutuhkan <em>w<sub>c,ic</sub></em> = 2 × 1,005 × (416,85 − 300) = 234,87 kJ/kg (hemat 45,74 kJ/kg atau 16,3%). Latihan: Hitung persentase penghematan kerja jika total <em>r<sub>p</sub></em> = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung dimensi koil pendingin air/udara intercooler.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hubungan kerja aliran tunak Buku 65 dan menyiapkan siklus ICR pada Bab 13. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira intercooling mengurangi kerja kompresi sekaligus otomatis menaikkan efisiensi termal tanpa regenerator.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan tekanan menengah optimal intercooling</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan syarat pembagian rasio tekanan sama antar-tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menerapkan syarat <em>P<sub>x,opt</sub> = √(P<sub>1</sub>P<sub>2</sub>)</em> untuk intercooling sempurna dua tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi intercooling sempurna (<em>T<sub>3</sub> = T<sub>1</sub></em>) dan <em>c<sub>p</sub></em> konstan.</li>
    <li>Total kerja kompresi <em>w<sub>c</sub> = c<sub>p</sub>T<sub>1</sub>[(P<sub>x</sub>/P<sub>1</sub>)<sup>e</sup> + (P<sub>2</sub>/P<sub>x</sub>)<sup>e</sup> − 2]</em>.</li>
    <li>Turunan pertama terhadap <em>P<sub>x</sub></em> menghasilkan <em>P<sub>x</sub>/P<sub>1</sub> = P<sub>2</sub>/P<sub>x</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>P<sub>x,opt</sub> = √(P<sub>1</sub>P<sub>2</sub>)</em>; untuk <em>n</em> tahap simetris, rasio tekanan tiap tahap <em>r<sub>p,s</sub> = r<sub>p</sub><sup>1/n</sup></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa apakah <em>T<sub>3</sub> = T<sub>1</sub></em> terpenuhi, (2) hitung <em>r<sub>p,s</sub> = r<sub>p</sub><sup>1/n</sup></em>, (3) hitung kerja satu tahap lalu kalikan <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>P<sub>1</sub></em> = 100 kPa dan <em>P<sub>2</sub></em> = 1.600 kPa (<em>r<sub>p</sub></em> = 16), tekanan menengah optimal adalah <em>√(100 × 1.600)</em> = 400 kPa (rasio 4:1 pada tiap tahap). Latihan: Tentukan tekanan menengah tiga tahap simetris untuk <em>P<sub>1</sub></em> = 1 bar hingga <em>P<sub>2</sub></em> = 27 bar.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika pendinginan tidak sempurna (<em>T<sub>3</sub> &gt; T<sub>1</sub></em>) atau efisiensi kedua tahap berbeda, syarat simetris bergeser sedikit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris dari optimasi reheat di Bab 12B. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih tekanan secara aritmetika <em>(P<sub>1</sub> + P<sub>2</sub>)/2</em> alih-alih rata-rata geometrik.</p>
  </details>
  <details>
  <summary><h3>C. Dampak intercooling terhadap efisiensi termal tanpa regenerator</h3></summary>
  <p><strong>Catatan:</strong> Mengklarifikasi efek samping turunnya temperatur masuk ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa intercooling saja dapat menurunkan efisiensi termal meski kerja bersih meningkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena <em>T<sub>4</sub></em> (keluar kompresor HP) lebih rendah daripada <em>T<sub>2</sub></em> tunggal, ruang bakar membutuhkan tambahan <em>q<sub>in</sub></em>.</li>
    <li>Kalor tambahan ini dimasukkan pada suhu rata-rata lebih rendah sehingga menurunkan efisiensi termal siklus sederhana.</li>
    <li>Kerja bersih tetap naik signifikan karena penghematan kerja kompresor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan kalor: <em>Δq<sub>in</sub> = c<sub>p</sub>(T<sub>2,tunggal</sub> − T<sub>4,ic</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung <em>q<sub>in</sub></em> baru dan <em>w<sub>net</sub></em> baru untuk memeriksa rasio <em>η<sub>th</sub> = w<sub>net</sub>/q<sub>in</sub></em>; jangan hanya melihat penurunan <em>w<sub>c</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus ideal <em>r<sub>p</sub></em> = 10, <em>T<sub>1</sub></em> = 300 K, <em>T<sub>3</sub></em> = 1.400 K, kompresi dua tahap menurunkan suhu keluar kompresor dari 579,21 K menjadi 416,85 K (selisih 162,36 K!). Tanpa regenerator, kebutuhan bahan bakar melonjak sehingga efisiensi termal justru turun di bawah 48,20%. Latihan: Hitung persis <em>η<sub>th</sub></em> siklus intercooling murni tersebut tanpa regenerator.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada evaluasi siklus tanpa pemulihan panas eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisis mengapa intercooling hampir selalu dipasangkan dengan regenerator (Bab 13). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Merekomendasikan penambahan intercooler pada turbin gas sederhana murni demi menghemat bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Intercooling tak sempurna dan kebutuhan media pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak keterbatasan suhu air atau udara pendingin lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai penurunan penghematan kerja saat suhu keluar intercooler <em>T<sub>ic</sub> &gt; T<sub>1</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan suhu (approach temperature) tipikal 10–20 K di atas suhu air pendingin.</li>
    <li>Ketersediaan air pendingin di lokasi pembangkit darat vs keterbatasan pada unit bergerak.</li>
    <li>Rugi tekanan sisi udara di dalam intercooler (tipikal 1–2%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas intercooler: <em>ε<sub>ic</sub> = (T<sub>2</sub> − T<sub>ic</sub>)/(T<sub>2</sub> − T<sub>1</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>T<sub>ic</sub></em> aktual untuk memulai kompresi tahap kedua. Bandingkan laju kalor buang intercooler <em>Q̇<sub>ic</sub> = ṁc<sub>p</sub>(T<sub>2</sub> − T<sub>ic</sub>)</em> untuk memperkirakan kebutuhan air pendingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <em>ṁ</em> = 200 kg/s, <em>T<sub>2</sub></em> = 416,85 K, dan <em>T<sub>ic</sub></em> = 315 K (<em>ΔT</em> = 101,85 K), intercooler harus membuang kalor sebesar 200 × 1,005 × 101,85 = 20,47 MW ke lingkungan. Latihan: Hitung tambahan kerja kompresi tahap 2 bila <em>T<sub>ic</sub></em> naik dari 300 K ke 320 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ukuran menara pendingin atau laju penguapan air makeup.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pertimbangan rekayasa praktis untuk siklus intercooling industri dan Bab 13. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan air sungai tropis 30 °C selalu sanggup mendinginkan udara ke 15 °C ISO.</p>
  </details>
  <details>
  <summary><h3>E. Metode pendinginan semprotan kabut (fogging/wet compression) sekilas</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan alternatif praktis pendinginan di dalam atau di depan kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan intercooling permukaan (penukar kalor kering) dari pendinginan evaporatif langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kalor laten penguapan air menurunkan suhu udara sebelum/selama kompresi.</li>
    <li>Keunggulan instalasi lebih ringan &amp; tanpa penukar kalor besar.</li>
    <li>Risiko erosi sudu, korosi garam, dan kebutuhan air demineralisasi murni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas pendinginan evaporatif: temperatur bola basah (<em>T<sub>wb</sub></em>) udara ambien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kelayakan fogging pada daerah kering berkelembapan rendah dibanding daerah tropis lembap sebelum memasukkan ke model siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di lingkungan panas kering (40 °C, RH 20%), fogging mampu menurunkan suhu masuk kompresor lebih dari 12 K, sedangkan pada udara tropis lembap (32 °C, RH 80%) penurunannya hanya sekitar 2–3 K. Latihan: Bandingkan keuntungan operasional fogging terhadap intercooler kering untuk lokasi pantai lembap.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis psikrometrik rinci untuk tata udara berada pada rumpun Refrigerasi dan Tata Udara (Buku 54–59).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pembahasan pengaruh kelembapan ambien pada Bab 14C. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan semprotan air kran biasa tanpa demineralisasi untuk pendinginan langsung kompresor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Siklus Brayton dengan Pemanasan Ulang (Reheat)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penambahan energi melalui ruang bakar kedua di antara dua tahap ekspansi turbin untuk meningkatkan kerja bersih dan suhu gas buang.</p>
  <details>
  <summary><h3>A. Prinsip ekspansi bertahap dengan pemanasan ulang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan termodinamik ekspansi mendekati proses isotermal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan kerja turbin spesifik akibat satu tahap reheat pada diagram <em>T-s</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi sebagian di turbin tekanan tinggi (HPT), pemanasan ulang di ruang bakar kedua ke <em>T<sub>reheat</sub> ≤ T<sub>3</sub></em>, lalu ekspansi lanjut di turbin tekanan rendah (LPT).</li>
    <li>Divergensi garis isobarik pada diagram <em>T-s</em> menyebabkan garis ekspansi bertahap memberi total <em>w<sub>t</sub></em> lebih besar.</li>
    <li>Suhu keluar turbin akhir meningkat tajam dibanding ekspansi tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>w<sub>t,rh</sub> = w<sub>HPT</sub> + w<sub>LPT</sub></em>; <em>q<sub>in,total</sub> = q<sub>in,1</sub> + q<sub>in,reheat</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tekanan antara <em>P<sub>y</sub></em>, hitung ekspansi HPT dari <em>P<sub>3</sub></em> ke <em>P<sub>y</sub></em>, panaskan ulang isobarik ke <em>T<sub>reheat</sub></em>, lalu hitung ekspansi LPT ke <em>P<sub>4</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus ideal <em>T<sub>1</sub></em> = 300 K, <em>T<sub>3</sub></em> = 1.400 K, <em>r<sub>p</sub></em> = 10, ekspansi tunggal menghasilkan <em>w<sub>t</sub></em> = 678,25 kJ/kg dan <em>T<sub>4</sub></em> = 725,13 K. Dengan reheat sempurna dua tahap (<em>r<sub>p,s</sub> = √10</em> = 3,162, <em>T<sub>reheat</sub></em> = 1.400 K), kerja turbin naik menjadi <em>w<sub>t,rh</sub></em> = 2 × 1,005 × (1.400 − 1.007,56) = 788,80 kJ/kg (+110,55 kJ/kg atau +16,3%) dengan suhu buang akhir 1.007,56 K! Latihan: Hitung persentase kenaikan kerja bersih bila <em>w<sub>c</sub></em> tetap 280,61 kJ/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pendinginan ruang bakar sekuensial (sequential combustion).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pelengkap intercooling (Bab 11) menuju siklus gabungan ICR (Bab 13). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira reheat selalu menurunkan konsumsi bahan bakar pada siklus sederhana tanpa regenerator atau HRSG.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan antara optimal untuk reheat dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan pembagian rasio ekspansi sama menghasilkan kerja turbin maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat <em>P<sub>y,opt</sub> = √(P<sub>3</sub>P<sub>4</sub>)</em> pada ekspansi reheat sempurna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi batas: <em>T<sub>reheat</sub> = T<sub>3</sub></em> dan efisiensi kedua tahap sama.</li>
    <li>Total kerja turbin maksimum saat <em>P<sub>3</sub>/P<sub>y</sub> = P<sub>y</sub>/P<sub>4</sub></em>.</li>
    <li>Dalam unit daya nyata, tekanan antara sering digeser untuk mencocokkan batas suhu sudu LPT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>r<sub>p,HPT</sub> = r<sub>p,LPT</sub> = √r<sub>p,total</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>r<sub>p,s</sub> = √r<sub>p,total</sub></em> lalu cari suhu keluar tiap tahap. Pastikan suhu keluar LPT masih cukup tinggi untuk pemulihan panas bila memakai regenerator atau HRSG.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rasio ekspansi total <em>r<sub>p</sub></em> = 16, pembagian optimal ideal memberi <em>r<sub>p,HPT</sub> = r<sub>p,LPT</sub></em> = 4,0. Latihan: Buktikan dengan satu titik uji (misal <em>r<sub>p,HPT</sub></em> = 2 dan <em>r<sub>p,LPT</sub></em> = 8) bahwa total kerja turbin lebih kecil dari titik 4:4.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan simetris tidak eksak bila <em>T<sub>reheat</sub> &lt; T<sub>3</sub></em> atau <em>c<sub>p</sub></em> berubah tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan metode optimasi intercooling pada Bab 11B. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi tekanan masuk dan keluar secara linear untuk menentukan tekanan masuk ruang bakar reheat.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa reheat murni menurunkan efisiensi siklus tanpa regenerator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan neraca suhu rata-rata kalor masuk dan keluar pada reheat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara fisis mengapa reheat tanpa pemulihan panas menurunkan <em>η<sub>th</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan kalor reheat diberikan pada tekanan menengah sehingga temperatur rata-rata pemasukan kalor turun.</li>
    <li>Suhu keluar turbin akhir naik tinggi (mis. &gt; 1.000 K), memperbesar rugi kalor buang ke atmosfer.</li>
    <li>Reheat hanya meningkatkan efisiensi secara nyata bila dipasangkan dengan regenerator atau siklus bawah uap (PLTGU).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan: <em>η<sub>th,rh</sub> &lt; η<sub>th,sederhana</sub></em> pada <em>r<sub>p</sub></em> sama tanpa pemulihan panas buang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi <em>η<sub>th,rh</sub> = (w<sub>t,rh</sub> − w<sub>c</sub>)/(q<sub>in,1</sub> + q<sub>in,rh</sub>)</em> lalu bandingkan langsung terhadap efisiensi siklus sederhana di Bab 5A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus ideal Bab 12A (<em>r<sub>p</sub></em> = 10), kerja bersih naik dari 397,64 ke 508,19 kJ/kg, namun <em>q<sub>in</sub></em> naik dari 824,90 ke 824,90 + 394,40 = 1.219,30 kJ/kg sehingga <em>η<sub>th,rh</sub></em> turun dari 48,20% ke 41,68%! Latihan: Jelaskan ke mana perginya selisih efisiensi tersebut dalam bentuk potensi panas gas buang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada siklus terbuka tanpa HRSG atau regenerator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuat bagi konfigurasi siklus gabungan ICR (Bab 13) dan PLTGU (Bab 16). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan modifikasi reheat hanya dari kenaikan daya poros tanpa menghitung laju bahan bakar ruang bakar kedua.</p>
  </details>
  <details>
  <summary><h3>D. Ruang bakar kedua dan batasan oksigen sisa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kelayakan reheat dengan kelebihan udara (excess air) turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa gas keluar HPT masih dapat menyalakan bahan bakar tanpa pasokan udara luar tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>AFR tinggi turbin gas (40–80:1) menyisakan ~13–15% volume oksigen dalam gas buang HPT.</li>
    <li>Penghematan ini tidak mungkin dilakukan pada motor torak stoikiometrik tanpa udara tambahan.</li>
    <li>Batas pembentukan NO<sub>x</sub> dan tantangan penyalaan ulang pada suhu tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar O<sub>2</sub> sisa tipikal gas keluar HPT: 13–15% vol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ketersediaan oksigen secara kualitatif dalam skema ruang bakar berurutan: pastikan jumlah total bahan bakar ruang bakar 1 dan 2 tetap jauh di bawah batas stoikiometrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ruang bakar pertama bekerja pada AFR = 60:1 (ekivalensi ~0,25), masih tersedia sekitar 75% oksigen bebas yang lebih dari cukup untuk memanaskan ulang gas di ruang bakar kedua. Latihan: Jelaskan mengapa kenaikan suhu gas buang LPT sangat menguntungkan bagi efisiensi pembangkit PLTGU.</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia pembakaran rinci dan reaksi kesetimbangan NO<sub>x</sub> berada di Buku 69 dan Buku 71.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek teknis ruang bakar Bab 4 terhadap skema reheat. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gas keluar turbin HPT sudah bebas oksigen seperti gas buang boiler stoikiometrik.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan reheat pada unit turbin gas heavy-duty kelas lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh nyata konsep sequential combustion dalam industri daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan teori reheat dengan aplikasi pembangkit berdaya tinggi dan efisiensi PLTGU tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep ruang bakar berurutan (<em>sequential combustion</em>) untuk menjaga suhu nyala moderat tetapi mempertahankan suhu gas buang tinggi.</li>
    <li>Manfaat fleksibilitas beban parsial: mengurangi pemanasan di ruang bakar kedua menjaga efisiensi HRSG.</li>
    <li>Kompromi kerumitan konstruksi dan rugi tekanan tambahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ΔP<sub>reheat</sub></em> tipikal: 2–4% dari tekanan antara <em>P<sub>y</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan rugi tekanan ruang bakar kedua ke perhitungan tekanan masuk LPT saat melakukan pemodelan mendekati aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus PLTGU, menjaga suhu gas buang turbin gas tetap ~600 °C pada beban parsial dengan mengatur bahan bakar reheat membantu menstabilkan produksi uap HRSG. Latihan: Sebutkan dua keunggulan dan dua tantangan mekanis utama turbin gas ber-reheat dibanding siklus tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyebut spesifikasi kepemilikan vendor atau biaya pemeliharaan kontrak LTSA.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks industri untuk Bab 13 (ICR) dan Bab 16 (PLTGU). <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penalti penurunan tekanan dari ruang bakar kedua saat membandingkan reheat aktual vs sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Integrasi Regenerasi, Intercooling, dan Reheat (Siklus ICR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketiga modifikasi siklus Brayton untuk memperlihatkan sinergi lonjakan kerja bersih dan efisiensi termal menuju batas siklus Ericsson.</p>
  <details>
  <summary><h3>A. Arsitektur dan diagram T-s Siklus Brayton ICR</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan aliran kedelapan titik stasiun siklus ICR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar skema blok alir dan diagram <em>T-s</em> lengkap siklus dengan intercooling, reheat, dan regenerator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stasiun 1–4: kompresi LP, intercooling, kompresi HP.</li>
    <li>Stasiun 4–5–6: pemanasan awal di regenerator dan ruang bakar utama.</li>
    <li>Stasiun 6–9: ekspansi HPT, ruang bakar reheat, ekspansi LPT, dan pemulihan panas di regenerator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penomoran terpadu 10 titik: 1→2 (LP C), 2→3 (IC), 3→4 (HP C), 4→5 (Reg dingin), 5→6 (CC1), 6→7 (HPT), 7→8 (CC2), 8→9 (LPT), 9→10 (Reg panas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan aliran searah jarum jam pada diagram <em>T-s</em>. Tandai selisih suhu besar antara keluar LPT (titik 9) dan keluar kompresor HP (titik 4) sebagai pendorong utama regenerasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus ICR ideal <em>r<sub>p</sub></em> = 10, <em>T<sub>1</sub></em> = 300 K, <em>T<sub>max</sub></em> = 1.400 K: <em>T<sub>4</sub></em> = 416,85 K (turun karena IC) sementara <em>T<sub>9</sub></em> = 1.007,56 K (naik karena RH), menghasilkan beda suhu penggerak regenerator luar biasa besar sebesar 590,71 K! Latihan: Gambar diagram blok alir dan tandai semua aliran kalor masuk, keluar, dan internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung susunan perpipaan fisik atau panjang saluran interkoneksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 10, Bab 11, dan Bab 12 menjadi satu sistem terintegrasi. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis regenerator dari titik 2 (LP) alih-alih dari titik 4 (keluar HP).</p>
  </details>
  <details>
  <summary><h3>B. Menuju Siklus Ericsson ideal pada jumlah tahap tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas efisiensi teoretis tertinggi modifikasi Brayton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa siklus Brayton ICR dengan tahap tak hingga dan regenerator ideal mencapai efisiensi Carnot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresi isotermal pada <em>T<sub>1</sub></em> (intercooling tak hingga).</li>
    <li>Ekspansi isotermal pada <em>T<sub>3</sub></em> (reheat tak hingga).</li>
    <li>Pemulihan panas internal penuh pada <em>ε</em> = 1 (regenerator ideal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Ericsson ideal: <em>η<sub>Ericsson</sub> = 1 − T<sub>1</sub>/T<sub>3</sub> = η<sub>Carnot</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva <em>T-s</em> Brayton ICR dua tahap dengan persegi panjang siklus Ericsson untuk mengidentifikasi sisa luas irreversibilitas eksternal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>T<sub>1</sub></em> = 300 K dan <em>T<sub>3</sub></em> = 1.400 K, batas Ericsson adalah 78,57%. Dengan hanya dua tahap IC, dua tahap RH, dan regenerator <em>ε</em> = 0,80 pada <em>r<sub>p</sub></em> = 10, efisiensi ideal telah mencapai 61,04%—melonjak dari 48,20% siklus sederhana! Latihan: Hitung jarak efisiensi ICR dua tahap terhadap batas Carnot.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merupakan batas termodinamika teoretis; mesin tahap tak hingga tidak praktis secara mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan perbandingan batas Carnot yang diperkenalkan di Bab 2E. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi Carnot hanya dapat dicapai oleh siklus Carnot dan tidak oleh siklus Ericsson ideal.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan numerik lengkap Siklus ICR ideal</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan kalkulasi bertahap neraca kerja dan kalor ICR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>w<sub>c</sub>, w<sub>t</sub>, w<sub>net</sub>, q<sub>in</sub></em>, BWR, dan <em>η<sub>th</sub></em> siklus ICR secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>w<sub>c,ic</sub> = 2 c<sub>p</sub>(T<sub>2</sub> − T<sub>1</sub>)</em>.</li>
    <li><em>w<sub>t,rh</sub> = 2 c<sub>p</sub>(T<sub>6</sub> − T<sub>7</sub>)</em>.</li>
    <li><em>q<sub>in</sub> = c<sub>p</sub>(T<sub>6</sub> − T<sub>5</sub>) + c<sub>p</sub>(T<sub>8</sub> − T<sub>7</sub>)</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <em>ε</em> = 0,80: <em>T<sub>5</sub> = T<sub>4</sub> + ε(T<sub>9</sub> − T<sub>4</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel properti untuk 10 titik stasiun terlebih dahulu, lalu hitung kerja tiap mesin, kalor masuk ruang bakar 1 dan 2, dan akhirnya efisiensi serta BWR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>T<sub>1</sub></em> = 300 K, <em>T<sub>6</sub> = T<sub>8</sub></em> = 1.400 K, <em>r<sub>p</sub></em> = 10 (<em>r<sub>p,s</sub></em> = 3,162), <em>ε</em> = 0,80: <em>w<sub>c,ic</sub></em> = 234,87 kJ/kg, <em>w<sub>t,rh</sub></em> = 788,80 kJ/kg, <em>w<sub>net</sub></em> = 553,94 kJ/kg (BWR anjlok ke 29,8%!). <em>T<sub>5</sub></em> = 416,85 + 0,80 × (1.007,56 − 416,85) = 889,42 K, sehingga <em>q<sub>in</sub></em> = 513,14 + 394,40 = 907,54 kJ/kg dan <em>η<sub>th</sub></em> = 61,04%. Latihan: Ulangi perhitungan bila <em>ε</em> = 1,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ideal ini belum memasukkan efisiensi isentropik maupun rugi tekanan komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur atas sebelum evaluasi ICR aktual pada Bab 13D. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjumlahkan masukan kalor dari ruang bakar reheat (<em>CC2</em>) saat membagi <em>w<sub>net</sub></em>.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Siklus ICR dengan komponen aktual dan rugi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan performa saat rugi nyata dimasukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur seberapa besar rugi isentropik dan tiga kelompok rugi tekanan (IC, RH, Reg) memangkas efisiensi ICR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar rugi tekanan tambahan: intercooler, kedua sisi regenerator, dan ruang bakar kedua.</li>
    <li>Total penurunan rasio ekspansi turbin gabungan bisa mencapai 8–12% dibanding <em>r<sub>p,c</sub></em>.</li>
    <li>Meskipun turun dari ideal, ICR aktual tetap melampaui siklus sederhana aktual pada rasio tekanan sedang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>r<sub>p,t,eff</sub> = r<sub>p,c</sub> · ∏(1 − f<sub>ΔP,i</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ICR aktual terhadap siklus sederhana aktual pada <em>T<sub>max</sub></em> dan <em>T<sub>1</sub></em> yang sama. Hitung juga penurunan BWR sebagai nilai tambah ukuran mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengasumsikan efisiensi isentropik 0,85/0,88 dan rugi tekanan total gabungan, efisiensi ICR aktual dua tahap lazim berada di kisaran ~42–48% tergantung <em>r<sub>p</sub></em> dan <em>ε</em>—tetap unggul atas siklus sederhana 34,40% pada Bab 8C. Latihan: Identifikasi dua komponen ICR yang menyumbang rugi tekanan terbesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung berat dan biaya modal investasi per kW.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung teori ideal Bab 13C ke kendala rekayasa nyata Bab 9. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi ICR ideal langsung dengan siklus sederhana aktual.</p>
  </details>
  <details>
  <summary><h3>E. Dampak jumlah tahap terhadap biaya modal vs keuntungan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hukum hasil yang semakin berkurang (diminishing returns).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa unit komersial jarang memakai lebih dari satu intercooler atau satu reheat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan efisiensi terbesar terjadi dari 1 tahap ke 2 tahap.</li>
    <li>Penambahan tahap ke-3 dan ke-4 memberi kenaikan kerja kecil tetapi menambah rugi tekanan dan kerumitan poros.</li>
    <li>Perbandingan skenario aplikasi darat, kapal perang, dan kompresor pipa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip <em>diminishing returns</em> termodinamik dan ekonomi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau trade-off tiga sumbu: (1) efisiensi termal, (2) kompleksitas pemipaan/poros, (3) waktu start-up dan biaya pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melompat dari 1 tahap ke 2 tahap kompresi pada <em>r<sub>p</sub></em> = 10 menghemat 45,74 kJ/kg (16,3%); melompat dari 2 tahap ke 3 tahap hanya menambah penghematan ~14 kJ/kg lagi. Latihan: Beri alasan mengapa pembangkit beban puncak singkat lebih memilih siklus sederhana dibanding ICR penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan analisis ekonomi NPV atau LCOE penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kebijaksanaan rekayasa dalam pemilihan arsitektur titik desain Bab 19. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan konfigurasi paling kompleks selalu menjadi solusi ekonomi terbaik.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan ringkas ICR terhadap Siklus Gabungan (PLTGU)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi kompetitif kedua pendekatan efisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan ICR (tanpa air kondensor besar / tanpa turbin uap) vs PLTGU (efisiensi puncak tertinggi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ICR: kompak, start-up lebih cepat, dapat bekerja tanpa siklus uap besar.</li>
    <li>PLTGU: efisiensi pembangkitan darat melampaui 60% dengan memanfaatkan panas buang dalam siklus Rankine.</li>
    <li>Contoh pemakaian ICR di kapal (seperti konsep mesin maritim) dan beban menengah fleksibel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan indikator: <em>η<sub>net</sub></em>, rasio daya/bobot, konsumsi air, dan waktu start.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria lokasi dan kapasitas: untuk daya dasar skala besar &gt; 200 MW dengan pasokan air memadai, PLTGU umumnya unggul; untuk unit kompak/maritim efisiensi tinggi, ICR sangat menarik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin kapal tidak dapat membawa HRSG besar dan kondensor uap masif, sehingga arsitektur intercooled-recuperated jauh lebih cocok dibanding PLTGU. Latihan: Buat matriks 4 kriteria perbandingan antara siklus sederhana, ICR, dan PLTGU.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail rekayasa sistem PLTGU berada pada Bab 16 dan Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus menuju pengaruh lingkungan Bab 14 dan pengantar PLTGU Bab 16. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim siklus ICR selalu lebih efisien daripada PLTGU modern di semua skala daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengaruh Kondisi Ambien: Suhu Masuk, Ketinggian, dan Kelembapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyimpangan daya dan efisiensi turbin gas ketika beroperasi di luar kondisi referensi standar ISO (15 °C, 101,325 kPa, 60% RH).</p>
  <details>
  <summary><h3>A. Kondisi referensi standar ISO 3977 dan maknanya</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan patokan pembanding rating daya dan efisiensi turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan parameter referensi ISO dan menjelaskan mengapa spesifikasi pabrikan harus dikoreksi di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Temperatur udara masuk: 15 °C (288,15 K).</li>
    <li>Tekanan atmosfer permukaan laut: 101,325 kPa (1,01325 bar).</li>
    <li>Kelembapan relatif (RH): 60%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi ISO = 288,15 K, 101,325 kPa, 60% RH; kerapatan udara kering pendekatan <em>ρ<sub>ISO</sub> = P/(RT)</em> ≈ 1,225 kg/m³.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membaca lembar data turbin gas, selalu cek apakah angka kapasitas tertera adalah <em>ISO rating</em> atau <em>site rating</em>. Lakukan koreksi atmosfer sebelum menjanjikan daya desain lokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kota dataran rendah tropis di Indonesia rata-rata bersuhu 30–32 °C (303–305 K) dengan RH 75–85%, sehingga daya keluaran nyata unit akan lebih rendah daripada angka katalog ISO 15 °C. Latihan: Hitung kerapatan udara kering pada 288,15 K vs 308,15 K pada tekanan 101,325 kPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar desain mekanis ISO 3977 tidak dibahas pasal per pasal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi prosedur koreksi uji kinerja ASME PTC 22-2023 di Bab 18. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka daya katalog ISO berlaku otomatis di lingkungan tropis Indonesia.</p>
  </details>
  <details>
  <summary><h3>B. Efek suhu udara masuk (T1) terhadap kerja spesifik dan laju massa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efek ganda cuaca panas pada turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan daya bersih akibat berkurangnya <em>w<sub>net</sub></em> sekaligus menurunnya kerapatan massa <em>ρ<sub>1</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turbin gas adalah mesin bervolume aliran konstan (<em>V̇ ≈ konstan</em> pada putaran tetap).</li>
    <li>Saat <em>T<sub>1</sub></em> naik, <em>ρ<sub>1</sub></em> turun sehingga laju aliran massa <em>ṁ = ρ<sub>1</sub> V̇</em> turun.</li>
    <li>Bersamaan dengan itu, kerja spesifik <em>w<sub>net</sub></em> turun dan BWR naik (lihat Bab 6D).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aliran massa pendekatan: <em>ṁ / ṁ<sub>ISO</sub> ≈ T<sub>ISO</sub> / T<sub>1</sub></em> (pada <em>P<sub>1</sub></em> tetap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan kedua efek: <em>Ẇ<sub>net</sub> / Ẇ<sub>ISO</sub> ≈ (w<sub>net</sub>/w<sub>net,ISO</sub>) × (T<sub>ISO</sub>/T<sub>1</sub>)</em>. Efek gabungan selalu lebih besar dari salah satu efek saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus aktual Bab 6D (<em>r<sub>p</sub></em> = 16, <em>T<sub>3</sub></em> = 1.500 K, <em>η<sub>c</sub></em> = 0,86, <em>η<sub>t</sub></em> = 0,90), saat <em>T<sub>1</sub></em> naik dari 288,15 K (15 °C) ke 303,15 K (30 °C): <em>w<sub>net</sub></em> turun dari 335,50 ke 314,32 kJ/kg (−6,3%) dan <em>ṁ</em> turun faktor 288,15/303,15 = 0,9505 (−4,95%), sehingga total daya bersih anjlok ~11%! Efisiensi juga turun dari 41,36% ke 40,57%. Latihan: Hitung persentase penurunan daya total pada suhu ambien 40 °C (313,15 K).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan <em>V̇</em> konstan adalah estimasi orde pertama sebelum membaca kurva koreksi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas analisis BWR Bab 6D dengan efek massa volumetrik. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperhitungkan penurunan kerja spesifik <em>w<sub>net</sub></em> dan melupakan penurunan laju massa <em>ṁ</em> pada cuaca panas.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh ketinggian lokasi (tekanan barometrik P1)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penurunan daya turbin gas di daerah dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunnya kerapatan udara dan daya bersih terhadap elevasi lokasi <em>z</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tekanan atmosfer turun eksponensial terhadap ketinggian (~10–12% per 1.000 m).</li>
    <li>Karena <em>r<sub>p</sub></em> mesin hampir tetap, efisiensi termal hampir tidak berubah, namun daya turun proporsional terhadap <em>P<sub>1</sub></em>.</li>
    <li>Kompensasi suhu: di dataran tinggi suhu sering lebih dingin sehingga sebagian rugi tekanan terkompensasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan barometrik troposfer: <em>P<sub>1</sub>/P<sub>0</sub> = (1 − 2,25577 × 10<sup>−5</sup> z)<sup>5,25588</sup></em> (<em>z</em> dalam meter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>P<sub>1</sub></em> pada elevasi lokasi, lalu estimasi <em>ṁ/ṁ<sub>ISO</sub> ≈ (P<sub>1</sub>/P<sub>0</sub>)(T<sub>ISO</sub>/T<sub>1</sub>)</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketinggian 1.000 m (misal wilayah dataran tinggi pegunungan), tekanan atmosfer turun menjadi ~89,87 kPa (~88,7% dari permukaan laut), sehingga laju aliran massa dan daya bersih turbin gas turun sekitar 11,3% pada suhu sama. Latihan: Hitung tekanan atmosfer dan estimasi penurunan daya pada ketinggian 2.000 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi tidak mencakup perubahan kecepatan angin atau efek gunung setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi faktor koreksi kondisi tapak selain suhu masuk (Bab 14B). <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi termal Siklus Brayton turun drastis di dataran tinggi sebesar penurunan dayanya.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kelembapan udara terhadap properti dan kinerja</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan efek fisis uap air di udara ambien terhadap kerja kompresor dan turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arah perubahan daya dan massa jenis akibat udara lembap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa molar uap air (18 kg/kmol) lebih ringan dari udara kering (29 kg/kmol).</li>
    <li>Pada suhu dan tekanan sama, udara lembap memiliki kerapatan sedikit lebih rendah.</li>
    <li>Nilai <em>c<sub>p</sub></em> uap air lebih tinggi sehingga sedikit menaikkan kerja spesifik ekspansi turbin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa uap air (humidity ratio) <em>ω = ṁ<sub>v</sub>/ṁ<sub>a</sub></em> (kg uap/kg udara kering).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi siklus awal pada RH normal, pengaruh kelembapan kecil (&lt; 1–2%); namun pada pengujian resmi ASME PTC 22 wajib dikoreksi lewat grafik koreksi kelembapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu tinggi 35 °C dan RH 85%, fraksi uap air udara mencapai ~3% massa, cukup untuk memengaruhi pembacaan kerapatan dan kalor jenis gas buang. Latihan: Jelaskan mengapa efek kelembapan lebih nyata di suhu 35 °C dibanding 15 °C pada RH 80%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan psikrometrik mendalam dibahas pada rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ketiga parameter ISO (<em>T, P, RH</em>) yang dipakai dalam kurva koreksi Bab 18. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara lembap lebih berat daripada udara kering pada suhu dan tekanan sama.</p>
  </details>
  <details>
  <summary><h3>E. Teknik pendinginan udara masuk (inlet cooling) untuk memulihkan daya</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji solusi operasional memulihkan daya turbin gas saat cuaca puncak panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan metode pendinginan evaporatif, fogging, dan chiller koil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendinginan evaporatif media basah (terbatas suhu bola basah <em>T<sub>wb</sub></em>).</li>
    <li>Chiller koil (pendingin mekanis/absorpsi): mampu menurunkan <em>T<sub>1</sub></em> hingga 10–12 °C di iklim lembap.</li>
    <li>Pertimbangan energi parasit pompa/chiller dan tambahan rugi tekanan saluran masuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemulihan daya bersih: <em>ΔẆ<sub>net</sub> = Ẇ<sub>pulih</sub> − Ẇ<sub>chiller</sub> − ΔẆ<sub>ΔP,inlet</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya dan manfaat energi listrik selama jam beban puncak untuk menentukan teknologi pendinginan masuk yang layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurunkan suhu udara masuk dari 33 °C ke 15 °C pada unit 150 MW di iklim lembap menggunakan chiller dapat memulihkan ~15–18 MW daya kotor, tetapi mengonsumsi sekitar 3–5 MW beban listrik chiller. Latihan: Hitung daya bersih tambahan jika chiller memulihkan 16 MW dan menyerap 4 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung desain refrigerasi chiller (milik rumpun Refrigerasi dan Tata Udara, Buku 68).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara praktis penalti BWR (Bab 6D) dan suhu ambien (Bab 14B) ke operasi pembangkit. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penalti tambahan rugi tekanan akibat pemasangan koil pendingin atau media basah di saluran masuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Siklus Brayton Tertutup dan Fluida Kerja Alternatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan siklus Brayton tertutup di mana fluida kerja bersirkulasi kembali melalui penukar kalor sumber dan pembuang panas.</p>
  <details>
  <summary><h3>A. Skema dan keunggulan Siklus Brayton tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sirkulasi tertutup dengan unit pembakaran terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan situasi teknis yang mewajibkan penggunaan siklus Brayton tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gas tidak bercampur dengan produk pembakaran; panas masuk melalui penukar kalor sumber eksternal.</li>
    <li>Dapat memanfaatkan sumber panas nuklir, surya terkonsentrasi (CSP), atau biomassa kotor.</li>
    <li>Fleksibilitas menaikkan tekanan dasar <em>P<sub>1</sub></em> untuk memadatkan dimensi mesin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stasiun tertutup sama dengan 1–2–3–4 ideal, namun 4→1 adalah pendingin gas (<em>precooler</em>) bukan pembuangan ke atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan hukum termodinamika siklus yang sama; perbedaan utama terletak pada kebebasan memilih fluida kerja dan tekanan dasar <em>P<sub>1</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tekanan dasar <em>P<sub>1</sub></em> dinaikkan dari 1 bar ke 10 bar pada <em>r<sub>p</sub></em> = 3, kerapatan fluida meningkat sepuluh kali lipat sehingga laju aliran massa besar dapat dialirkan lewat pipa dan turbin yang jauh lebih kecil. Latihan: Sebutkan dua keunggulan dan dua kelemahan utama siklus tertutup dibanding siklus terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain reaktor nuklir atau cermin heliostat surya.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa prinsip siklus Brayton (Bab 2) berlaku melampaui pembakaran udara terbuka. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan tekanan dasar <em>P<sub>1</sub></em> pada rasio tekanan tetap akan mengubah efisiensi ideal.</p>
  </details>
  <details>
  <summary><h3>B. Gas mulia (Helium) dan pengaruh rasio kalor jenis k = 1,67</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dampak pemakaian gas monoatomik terhadap efisiensi dan jumlah tahap mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek nilai <em>k</em> = 1,67 (He) dibanding <em>k</em> = 1,40 (udara) pada efisiensi ideal dan kerja spesifik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Helium bersifat inert, konduktivitas termal tinggi, tidak korosif pada suhu sangat tinggi.</li>
    <li>Kalor jenis tinggi (<em>c<sub>p</sub></em> ≈ 5,193 kJ/kg·K) dan <em>k</em> = 1,667 menghasilkan eksponen <em>(k−1)/k</em> = 0,40.</li>
    <li>Untuk efisiensi ideal yang sama, helium membutuhkan <em>r<sub>p</sub></em> jauh lebih rendah dibanding udara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Helium: <em>c<sub>p</sub></em> = 5,193 kJ/(kg·K), <em>k</em> = 1,667, <em>(k−1)/k</em> = 0,400.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>η<sub>th</sub> = 1 − r<sub>p</sub><sup>−0,40</sup></em> untuk helium dan bandingkan dengan <em>1 − r<sub>p</sub><sup>−0,2857</sup></em> untuk udara pada <em>r<sub>p</sub></em> yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>r<sub>p</sub></em> = 4, udara hanya mencapai efisiensi ideal 32,70%, sedangkan helium mencapai <em>1 − 4<sup>−0,40</sup></em> = 42,57%. Pada <em>r<sub>p</sub></em> = 10, helium mencapai 60,20% dibanding udara 48,20%. Latihan: Hitung <em>r<sub>p</sub></em> yang dibutuhkan helium agar efisiensi ideal mencapai 50%.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek kesulitan perapatan segel molekul helium sangat kecil hanya disinggung kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan peran penting parameter <em>k</em> (Bab 3E dan Bab 5A) lintas jenis fluida. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai <em>c<sub>p</sub></em> = 1,005 kJ/(kg·K) atau <em>k</em> = 1,4 pada perhitungan siklus helium.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Siklus Brayton CO2 superkritis (sCO2)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan siklus generasi lanjut berdensitas tinggi dekat titik kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan termodinamik efisiensi tinggi siklus CO<sub>2</sub> superkritis dibanding uap dan udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kritis CO<sub>2</sub>: 31,0 °C (304,1 K) dan 7,38 MPa (73,8 bar).</li>
    <li>Kompresi dilakukan di dekat titik kritis di mana CO<sub>2</sub> berperilaku padat seperti cairan sehingga kerja kompresi (BWR) turun drastis.</li>
    <li>Dimensi turbin sCO<sub>2</sub> sangat kompak untuk daya puluhan hingga ratusan MW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>P<sub>c</sub></em> = 7,38 MPa, <em>T<sub>c</sub></em> = 304,1 K (CO<sub>2</sub>); fluida dikompresi pada fase superkritis padat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa rumus gas ideal <em>Pv = RT</em> tidak berlaku dekat titik kritis CO<sub>2</sub>; wajib gunakan tabel/basis data fluida nyata (seperti NIST REFPROP/CoolProp).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena kerja kompresi di sekitar titik kritis berkurang drastis, rasio kerja balik siklus sCO<sub>2</sub> dapat ditekan ke rentang ~20–30%, jauh di bawah siklus Brayton udara (40–65%). Latihan: Jelaskan mengapa sifat kompak turbin sCO<sub>2</sub> sangat menarik untuk pembangkit surya terkonsentrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung sifat gas nyata dekat titik kritis secara numerik manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep kompresi fluida padat (seperti pompa Rankine Bab 6B) ke generasi baru siklus Brayton. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus gas ideal <em>T<sub>2</sub>/T<sub>1</sub> = r<sub>p</sub><sup>(k−1)/k</sup></em> pada kompresor sCO<sub>2</sub> di dekat titik kritis.</p>
  </details>
  <details>
  <summary><h3>D. Batas perpindahan panas penukar kalor sumber dan pembuang</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji tantangan penukar kalor primer bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penalti beda temperatur (<em>ΔT<sub>pinch</sub></em>) yang membatasi suhu maksimum siklus tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada siklus terbuka, pembakaran memanaskan gas langsung dari dalam.</li>
    <li>Pada siklus tertutup, seluruh kalor <em>Q̇<sub>in</sub></em> harus melewati dinding logam penukar kalor sehingga <em>T<sub>3</sub> &lt; T<sub>sumber</sub></em>.</li>
    <li>Penukar kalor pembuang (<em>precooler</em>) menambah beban air/udara pendingin dan biaya investasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>3</sub> = T<sub>sumber,efektif</sub> − ΔT<sub>approach</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan selisih pendekatan temperatur pada sisi panas dan sisi dingin sebelum menghitung efisiensi siklus tertutup aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sumber panas beroperasi pada 1.100 K dan dibutuhkan <em>ΔT<sub>approach</sub></em> = 50 K melewati dinding penukar kalor paduan suhu tinggi, siklus hanya bekerja dengan <em>T<sub>3</sub></em> = 1.050 K. Latihan: Jelaskan mengapa penukar kalor sumber sering menjadi komponen paling mahal dalam siklus tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan koefisien perpindahan panas konveksi dan radiasi pipa tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pembahasan keterbatasan temperatur maksimum (Bab 4B) dan eksergi perpindahan kalor (Bab 17). <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan temperatur masuk turbin siklus tertutup sama persis dengan temperatur inti sumber panas.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan panas buang dan kriogenik (siklus Brayton terbalik sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan siklus tertutup dengan aplikasi kogenerasi dan catatan tentang arah terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan kerja daya poros (Brayton) vs pendinginan gas (Brayton terbalik).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panas buang pada <em>precooler</em> siklus tertutup dapat dimanfaatkan untuk pemanas distrik atau proses industri.</li>
    <li>Bila arah siklus dibalik (kerja dimasukkan ke kompresor), diperoleh siklus refrigerasi gas (detail di Buku 68).</li>
    <li>Penegasan batas cakupan agar tidak tumpang tindih dengan siklus refrigerasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus daya: keluaran bersih <em>Ẇ<sub>net</sub></em>; siklus refrigerasi gas: beban pendinginan <em>Q̇<sub>L</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan orientasi arah panah pada diagram <em>T-s</em>: searah jarum jam selalu berarti siklus daya, berlawanan arah jarum jam berarti siklus refrigerasi/pompa kalor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siklus Brayton terbalik dipakai untuk sistem pengondisian udara kabin pesawat dan pencairan gas kriogenik. Latihan: Bandingkan arah aliran energi di keempat komponen antara siklus Brayton daya dan Brayton terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh analisis numerik COP dan desain refrigerasi gas berada di Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penunjuk arah lintas buku ke Buku 68 (<em>Siklus Refrigerasi dan Pompa Kalor</em>). <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan efisiensi termal siklus daya dengan koefisien kinerja (COP) siklus refrigerasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengantar Siklus Gabungan Gas–Uap (PLTGU) dari Perspektif Termodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara ringkas prinsip penggabungan Siklus Brayton (atas) dan Siklus Rankine (bawah) untuk memaksimalkan efisiensi pembangkitan. Detail konfigurasi dan operasi PLTGU diserahkan ke Buku 26.</p>
  <details>
  <summary><h3>A. Motivasi termodinamika: pemanfaatan panas buang suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menumpuk dua siklus menghasilkan efisiensi melampaui 60%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sinergi rentang temperatur antara siklus atas (gas) dan siklus bawah (uap).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus Brayton bekerja pada suhu atas tinggi (~1.400–1.700 K) namun membuang gas pada suhu masih tinggi (~800–900 K).</li>
    <li>Siklus Rankine uap bekerja optimal pada rentang suhu lebih rendah (~800 K turun ke ~305 K).</li>
    <li>Penggabungan menghasilkan <em>T̄<sub>in</sub></em> tinggi dan <em>T̄<sub>out</sub></em> rendah secara bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus atas (<em>topping</em>) = Brayton; siklus bawah (<em>bottoming</em>) = Rankine; penghubung = <em>Heat Recovery Steam Generator</em> (HRSG).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua diagram <em>T-s</em> bertumpuk vertikal dengan garis pemisah energi panas gas buang yang ditransfer melewati HRSG.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gas buang turbin gas pada 550–620 °C terlalu tinggi untuk dibuang langsung ke atmosfer; menyerap energi ini hingga ~90–100 °C di HRSG memberi energi gratis tanpa membakar bahan bakar tambahan. Latihan: Jelaskan mengapa efisiensi PLTGU selalu lebih tinggi daripada efisiensi masing-masing siklus berdiri sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar termodinamika sekilas; skema perpipaan, tata letak turbin uap, dan operasi PLTGU berada di Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan panas buang besar pada neraca Bab 9E menuju solusi pemanfaatan energi skala besar. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi siklus gabungan adalah penjumlahan langsung <em>η<sub>GT</sub> + η<sub>ST</sub></em>.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan rumus efisiensi siklus gabungan ideal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan persamaan kopling antara efisiensi turbin gas dan turbin uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi total siklus gabungan dari <em>η<sub>GT</sub></em> dan <em>η<sub>ST</sub></em> tanpa pembakaran tambahan (unfired HRSG).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya total: <em>Ẇ<sub>CC</sub> = Ẇ<sub>GT</sub> + Ẇ<sub>ST</sub></em>.</li>
    <li>Kalor masuk siklus bawah: <em>Q̇<sub>in,ST</sub> = Q̇<sub>in</sub>(1 − η<sub>GT</sub>)</em> (bila rugi HRSG diabaikan).</li>
    <li>Rumus kopling: <em>η<sub>CC</sub> = η<sub>GT</sub> + (1 − η<sub>GT</sub>) η<sub>ST</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>η<sub>CC</sub> = η<sub>GT</sub> + η<sub>ST</sub> − η<sub>GT</sub>η<sub>ST</sub></em> (untuk HRSG ideal tanpa rugi buang cerobong).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi langsung nilai efisiensi siklus atas dan bawah; bila efisiensi serapan panas HRSG <em>ε<sub>HRSG</sub></em> diketahui, kalikan suku kedua dengan <em>ε<sub>HRSG</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila turbin gas memiliki <em>η<sub>GT</sub></em> = 0,38 (38%) dan siklus uap bawah memiliki <em>η<sub>ST</sub></em> = 0,32 (32%), maka <em>η<sub>CC</sub></em> = 0,38 + (1 − 0,38) × 0,32 = 0,5784 (57,84%). Latihan: Hitung <em>η<sub>CC</sub></em> jika <em>η<sub>GT</sub></em> = 0,41 dan <em>η<sub>ST</sub></em> = 0,34.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup <em>duct firing</em> (pembakaran tambahan di HRSG) atau ekstraksi uap pemanas proses.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan alat hitung cepat untuk mengevaluasi manfaat integrasi PLTGU pada Bab 20. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung 38% + 32% = 70% seolah seluruh bahan bakar dipakai ulang 100% di siklus uap.</p>
  </details>
  <details>
  <summary><h3>C. Neraca energi penghubung HRSG dan titik pinch</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan syarat perpindahan panas dasar antara gas buang dan air/uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju aliran massa uap <em>ṁ<sub>s</sub></em> yang dapat dibangkitkan oleh gas buang turbin gas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca kalor HRSG: <em>ṁ<sub>g</sub> c<sub>pg</sub> (T<sub>4</sub> − T<sub>stack</sub>) = ṁ<sub>s</sub> (h<sub>uap</sub> − h<sub>air</sub>)</em>.</li>
    <li>Definisi <em>pinch point</em>: selisih suhu terkecil antara gas buang dan air mendidih di evaporator.</li>
    <li>Batas bawah suhu cerobong (<em>T<sub>stack</sub></em>) untuk mencegah kondensasi asam sulfat/air.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ΔT<sub>pinch</sub></em> tipikal: 8–15 K; <em>T<sub>stack</sub></em> tipikal gas alam: 85–110 °C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis neraca entalpi total HRSG terlebih dahulu untuk mencari rasio massa <em>ṁ<sub>s</sub>/ṁ<sub>g</sub></em>, lalu periksa titik suhu tersempit pada evaporator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <em>ṁ<sub>g</sub></em> = 447 kg/s, <em>c<sub>pg</sub></em> = 1,10 kJ/(kg·K), <em>T<sub>4</sub></em> = 761 K, dan <em>T<sub>stack</sub></em> = 383 K, panas gas yang diserap ≈ 447 × 1,10 × 378 = 185,9 MW. Bila <em>Δh<sub>uap</sub></em> = 3.000 kJ/kg, laju uap ≈ 62 kg/s. Latihan: Hitung laju uap bila <em>T<sub>stack</sub></em> dinaikkan menjadi 400 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain HRSG dua atau tiga tekanan rinci berada di Buku 26 dan Buku 67.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung <em>T<sub>4a</sub></em> hasil perhitungan Bab 8B dengan kapasitas uap siklus bawah. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan <em>T<sub>stack</sub></em> di bawah titik embun asam pada bahan bakar bersulfur tanpa material tahan korosi.</p>
  </details>
  <details>
  <summary><h3>D. Kompromi rasio tekanan turbin gas untuk siklus tunggal vs PLTGU</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa optimasi <em>r<sub>p</sub></em> berubah saat dipasangkan dengan siklus uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa PLTGU memilih <em>r<sub>p</sub></em> sedikit lebih rendah daripada puncak efisiensi siklus tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada siklus tunggal, <em>r<sub>p</sub></em> sangat tinggi menekan rugi panas gas buang karena <em>T<sub>4</sub></em> turun.</li>
    <li>Pada PLTGU, <em>T<sub>4</sub></em> yang agak tinggi justru mengoptimalkan kerja turbin uap di siklus bawah.</li>
    <li>Dampak pemilihan kelas TIT (F, H, J) pada kedua siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>4</sub> ∝ T<sub>3</sub> / r<sub>p</sub><sup>(k−1)/k</sup></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kurva <em>η<sub>CC</sub></em> terhadap variasi <em>r<sub>p</sub></em> turbin gas sambil menahan <em>T<sub>3</sub></em> tetap, dan bandingkan posisi puncaknya terhadap <em>η<sub>GT</sub></em> tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin gas beban puncak tunggal mungkin dioptimalkan pada <em>r<sub>p</sub></em> = 25–30 (aeroderivative), sementara turbin gas frame PLTGU kelas F lazim berada di kisaran <em>r<sub>p</sub></em> = 15–20 agar suhu gas buangnya tetap ideal (~580–620 °C) untuk uap superheat. Latihan: Bandingkan <em>T<sub>4a</sub></em> pada <em>r<sub>p</sub></em> = 16 vs <em>r<sub>p</sub></em> = 25 untuk <em>T<sub>3</sub></em> = 1.600 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan pemilihan merek atau tipe pembangkit komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat perbedaan filosofi optimasi Bab 5 dan Bab 10F. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan turbin gas dengan efisiensi tunggal tertinggi selalu menghasilkan efisiensi PLTGU tertinggi.</p>
  </details>
  <details>
  <summary><h3>E. Rasio pembagian daya gas versus uap dalam PLTGU</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi orde besaran kontribusi kedua pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan perbandingan daya turbin gas dan turbin uap (tipikal 2:1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara kasar dua pertiga daya PLTGU berasal dari turbin gas dan sepertiga dari turbin uap.</li>
    <li>Rasio dapat dihitung langsung dari <em>Ẇ<sub>ST</sub> / Ẇ<sub>GT</sub> = [(1 − η<sub>GT</sub>) ε<sub>HRSG</sub> η<sub>ST</sub>] / η<sub>GT</sub></em>.</li>
    <li>Dampak efisiensi turbin gas tinggi terhadap porsi daya siklus bawah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio daya tipikal: <em>Ẇ<sub>GT</sub> : Ẇ<sub>ST</sub> ≈ 2 : 1</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus rasio daya untuk memverifikasi kelayakan angka keluaran siklus gabungan dalam soal atau laporan awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>η<sub>GT</sub></em> = 0,38, <em>η<sub>ST</sub></em> = 0,32, dan <em>ε<sub>HRSG</sub></em> = 0,90, rasio <em>Ẇ<sub>ST</sub>/Ẇ<sub>GT</sub></em> = (0,62 × 0,90 × 0,32)/0,38 = 0,470 (~68% daya dari turbin gas, ~32% dari turbin uap). Latihan: Untuk turbin gas 300 MW, taksir daya turbin uap dan total daya PLTGU-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian operasi beban parsial dan konfigurasi poros tunggal/multi-poros PLTGU milik Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemeriksaan kewajaran cepat bagi integrasi konsep siklus di Bab 20. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan turbin uap bawah menghasilkan daya lebih besar daripada turbin gas tanpa pembakaran tambahan.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan batas cakupan antara Buku 66 dan Buku 26</h3></summary>
  <p><strong>Catatan:</strong> Menutup pengantar PLTGU tanpa melanggar wilayah buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah topik termodinamika antarmuka yang selesai di Buku 66 dari topik sistem pembangkit di Buku 26.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan Buku 66: prinsip kopling <em>η<sub>CC</sub></em>, neraca kalor dasar HRSG, dan pemilihan <em>r<sub>p</sub></em> siklus atas.</li>
    <li>Cakupan Buku 26: konfigurasi multi-shaft vs single-shaft, tata letak plant, operasi beban, kontrol uap, dan pemeliharaan PLTGU.</li>
    <li>Cakupan Buku 67: seluruh analisis rinci Siklus Rankine, superheat, reheat uap, dan feedwater heater.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta serah terima topik lintas buku: Buku 66 → Buku 67 (uap) → Buku 26 (pembangkit PLTG/PLTGU).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar cek ini bila merancang modul ajar atau membagi lingkup kajian rekayasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung penurunan efisiensi PLTGU akibat rugi tekanan balik HRSG 3 kPa di sisi keluar turbin gas masih termasuk domain Buku 66; menyusun prosedur start-up dingin turbin uap HRSG adalah domain Buku 26. Latihan: Tentukan buku rujukan utama untuk topik kondensor air laut dan menara pendingin PLTGU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat studi kasus operasional PLTGU lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan batas cabang Konversi Energi dan Termofluida tanpa duplikasi materi. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh bab Siklus Rankine (Buku 67) di dalam dokumen blueprint Siklus Brayton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pendekatan Eksergi dan Pemetaan Rugi Hukum II pada Siklus Brayton</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan konsep eksergi dari Buku 70 secara khusus pada komponen Siklus Brayton untuk menunjukkan di mana kualitas energi paling banyak hilang.</p>
  <details>
  <summary><h3>A. Pengantar neraca eksergi aliran tunak pada komponen turbin gas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan entropi yang dibangkitkan dengan kerja yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan laju destruksi eksergi <em>İ = T<sub>0</sub> Ṡ<sub>gen</sub></em> untuk kompresor, ruang bakar, dan turbin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca energi hanya menghitung jumlah panas; eksergi menghitung potensi kerja maksimum.</li>
    <li>Teorema Gouy-Stodola: <em>Ẋ<sub>destroyed</sub> = T<sub>0</sub> Ṡ<sub>gen</sub></em>.</li>
    <li>Keadaan lingkungan mati (<em>dead state</em>): <em>T<sub>0</sub></em> = 288,15–298,15 K, <em>P<sub>0</sub></em> = 101,325 kPa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ẋ<sub>dest</sub></em> (kW); <em>Ṡ<sub>gen</sub></em> (kW/K); <em>T<sub>0</sub></em> suhu lingkungan mati absolut (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis neraca entropi untuk tiap komponen (1→2<em>a</em>, 2<em>a</em>→3, 3→4<em>a</em>), hitung <em>s<sub>gen</sub></em> per kg, lalu kalikan dengan <em>T<sub>0</sub></em> dan laju massa <em>ṁ</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kompresor aktual <em>r<sub>p</sub></em> = 10, <em>T<sub>1</sub> = T<sub>0</sub></em> = 300 K, <em>T<sub>2a</sub></em> = 628,48 K, perubahan entropi <em>s<sub>2a</sub> − s<sub>1</sub></em> = <em>c<sub>p</sub> ln(T<sub>2a</sub>/T<sub>2s</sub>)</em> = 1,005 × ln(628,48/579,21) = 0,0821 kJ/(kg·K), sehingga destruksi eksergi <em>x<sub>dest,c</sub></em> = 300 × 0,0821 = 24,62 kJ/kg. Latihan: Hitung destruksi eksergi turbin aktual pada kasus yang sama (<em>T<sub>4s</sub></em> = 725,13 K, <em>T<sub>4a</sub></em> = 806,11 K).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi teori eksergi umum berada pada Buku 70 (<em>Eksergi</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi neraca energi Hukum I (Bab 9E) dengan peta kualitas energi Hukum II. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu fluida lokal alih-alih suhu lingkungan mati <em>T<sub>0</sub></em> pada teorema Gouy-Stodola.</p>
  </details>
  <details>
  <summary><h3>B. Dominasi destruksi eksergi pada ruang bakar</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap bahwa sumber kerugian terbesar turbin gas berada di proses pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ruang bakar menyumbang porsi destruksi eksergi jauh lebih besar dari kompresor maupun turbin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada model Hukum I, efisiensi ruang bakar sangat tinggi (~99%).</li>
    <li>Pada model Hukum II (eksergi), reaksi kimia tak reversibel dan beda suhu pencampuran besar memusnahkan ~25–35% eksergi bahan bakar!</li>
    <li>Peran kenaikan TIT dalam menurunkan destruksi eksergi ruang bakar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ψ<sub>f</sub> ≈ 1,04 × LHV</em> (pendekatan eksergi kimia spesifik gas alam/metana).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan persentase rugi destruksi eksergi antar-komponen dalam diagram batang untuk melihat prioritas perbaikan sejati unit turbin gas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus turbin gas tipikal, sekitar 60–70% total destruksi eksergi internal terjadi di ruang bakar, sementara kompresor dan turbin masing-masing hanya menyumbang sekitar 10–15%. Latihan: Jelaskan secara fisis mengapa pemanasan awal udara di regenerator membantu menurunkan destruksi eksergi ruang bakar.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan potensial kimia reaksi pembakaran rinci dirujuk ke Buku 69 dan Buku 70.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali nilai strategis riset kenaikan TIT (Bab 4B) dan regenerasi (Bab 10). <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai ruang bakar hampir sempurna secara termodinamika hanya karena rugi kalor kulitnya &lt; 1%.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi eksergi (Hukum II) siklus dan tiap komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kualitas pemanfaatan potensi kerja dibandingkan batas reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan efisiensi Hukum II kompresor, turbin, dan keseluruhan siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor: <em>ε<sub>c</sub> = (ψ<sub>2</sub> − ψ<sub>1</sub>)/w<sub>c</sub></em>.</li>
    <li>Turbin: <em>ε<sub>t</sub> = w<sub>t</sub>/(ψ<sub>3</sub> − ψ<sub>4</sub>)</em>.</li>
    <li>Siklus penuh: <em>η<sub>II</sub> = w<sub>net</sub> / x<sub>in</sub></em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi aliran fisik: <em>ψ = (h − h<sub>0</sub>) − T<sub>0</sub>(s − s<sub>0</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>ψ</em> untuk tiap titik stasiun, lalu gunakan rasio eksergi yang diinginkan dibagi eksergi yang dikeluarkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila destruksi eksergi kompresor adalah 24,62 kJ/kg dari total kerja masuk 330,12 kJ/kg, maka efisiensi Hukum II kompresor adalah (330,12 − 24,62)/330,12 = 92,5%—lebih tinggi dari efisiensi isentropik 85% karena sebagian energi panas gesekan masih berpotensi dipakai di ruang bakar. Latihan: Hitung efisiensi Hukum II turbin aktual dari data Bab 17A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung indeks eksergoekonomi (biaya moneter per unit eksergi).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi indikator kinerja siklus Bab 5 dan Bab 8. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai efisiensi isentropik komponen dengan efisiensi eksergi komponen tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Potensi eksergi gas buang dan alasan lahirnya PLTGU</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kualitas kerja yang terbuang bersama asap panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung eksergi aliran gas buang pada stasiun 4<em>a</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari air pendingin kondensor uap (suhu rendah, eksergi kecil), gas buang turbin gas bersuhu ~500–600 °C memiliki eksergi tinggi.</li>
    <li>Eksergi gas buang: <em>x<sub>4</sub> = c<sub>p</sub>[(T<sub>4</sub> − T<sub>0</sub>) − T<sub>0</sub> ln(T<sub>4</sub>/T<sub>0</sub>)]</em>.</li>
    <li>Persentase besar eksergi buang ini menjadi pendorong kuat siklus gabungan (Bab 16).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu mati <em>T<sub>0</sub></em> dalam Kelvin; <em>x<sub>4</sub></em> (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>x<sub>4</sub></em> dan bandingkan dengan <em>w<sub>net</sub></em> siklus untuk memperlihatkan seberapa besar potensi kerja yang masih tertinggal di cerobong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <em>T<sub>4a</sub></em> = 806,11 K, <em>T<sub>0</sub></em> = 300 K, <em>c<sub>p</sub></em> = 1,005 kJ/(kg·K), diperoleh <em>x<sub>4</sub></em> = 1,005 × [506,11 − 300 × ln(806,11/300)] = 210,63 kJ/kg—hampir 79% dari kerja bersih siklusnya sendiri (266,73 kJ/kg)! Latihan: Hitung <em>x<sub>4</sub></em> bila suhu gas buang diturunkan menjadi 383 K di ujung HRSG.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan eksergi kimia akibat komposisi CO<sub>2</sub>/H<sub>2</sub>O gas buang.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi bukti kuantitatif hukum II di balik efektivitas HRSG (Bab 16C). <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi panas gas buang hanya dengan nilai entalpi <em>c<sub>p</sub>(T<sub>4</sub> − T<sub>0</sub>)</em> tanpa mengurangkan suku entropi <em>T<sub>0</sub> ln(T<sub>4</sub>/T<sub>0</sub>)</em>.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas optimasi berbasis pemetaan eksergi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan hasil audit eksergi menjadi keputusan desain rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan strategi perbaikan turbin gas berdasarkan dampak eksergi terbesarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas 1: menekan ireversibilitas pembakaran (kenaikan TIT &amp; pemanasan awal regeneratif).</li>
    <li>Prioritas 2: memulihkan eksergi gas buang (PLTGU / kogenerasi / regenerator).</li>
    <li>Prioritas 3: meningkatkan efisiensi aerodinamika kompresor/turbin dan menekan rugi tekanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram perbandingan destruksi eksergi sebelum dan sesudah perbaikan siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun urutan prioritas mulai dari persentase destruksi terbesar yang masih layak secara teknologi dan biaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memperbaiki ruang bakar dengan menaikkan TIT dan memasang HRSG sering kali memulihkan jauh lebih banyak daya dibanding sekadar menaikkan efisiensi mekanis bantalan dari 98,5% ke 99%. Latihan: Urutkan dampak termodinamik dari tiga opsi investasi: regenerator, perbaikan filter masuk, dan pemeliharaan kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pertimbangan kelayakan finansial tidak dibahas secara kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pengambilan keputusan untuk analisis parametrik Bab 19. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Berfokus pada rugi kecil yang mudah diukur sambil mengabaikan destruksi eksergi ruang bakar dan cerobong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengantar Uji Kinerja Turbin Gas Mengacu pada ASME PTC 22-2023</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan kerangka pengujian penerimaan lapangan turbin gas berdasarkan standar ASME PTC 22-2023 sebagai jembatan dari teori siklus ke verifikasi aktual.</p>
  <details>
  <summary><h3>A. Ruang lingkup dan batas kendali pengujian ASME PTC 22-2023</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas sistem standar saat mengukur daya dan heat rate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cakupan standar ASME PTC 22-2023 serta parameter wajib batas kendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi terbaru ASME PTC 22-2023 merevisi edisi 2014 untuk pengujian kinerja termodinamika turbin gas.</li>
    <li>Meliputi penentuan keluaran daya terkoreksi (<em>corrected power</em>) dan <em>heat rate</em> / efisiensi termal.</li>
    <li>Batas kendali standar (<em>test boundary</em>): sisi masuk filter udara, suplai bahan bakar, keluaran gas buang, dan terminal listrik/poros.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ASME PTC 22-2023</em>: Kode Uji Kinerja Turbin Gas (ANSI approved 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memulai uji, pastikan seluruh titik ukur tekanan, temperatur, aliran bahan bakar, dan beban bantu terletak tepat pada atau dikoreksi ke batas kendali standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbedaan penempatan sensor temperatur ambien sebelum atau sesudah filter udara akan mengubah penalti rugi tekanan masuk yang dibebankan ke mesin. Latihan: Tandai empat titik batas kendali wajib pada skema turbin gas siklus sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar konseptual; teks lengkap dan prosedur detail statistik harus merujuk dokumen resmi ASME PTC 22-2023.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter model Bab 9D (<em>gross</em> vs <em>net</em>) dan Bab 14A (kondisi ISO) ke praktik standar industri. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan prosedur uji edisi usang tanpa memeriksa pembaruan metode koreksi di edisi 2023.</p>
  </details>
  <details>
  <summary><h3>B. Parameter pengukuran utama dan ketidakpastian instrumen</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi variabel terukur kritis dalam audit termodinamika turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan instrumen utama dan menjelaskan mengapa akurasi aliran bahan bakar serta daya sangat menentukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran utama: daya listrik terminal, laju aliran bahan bakar &amp; LHV (analisis kromatografi gas), <em>P<sub>amb</sub>, T<sub>amb</sub>, RH</em>.</li>
    <li>Pengukuran tambahan diagnostik: tekanan keluar kompresor (<em>P<sub>2</sub></em>), suhu gas buang (<em>T<sub>4</sub></em>).</li>
    <li>Ketidakpastian terukur wajib dilaporkan sesuai standar uji (ASME PTC 19.1 sebagai acuan umum).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Q̇<sub>f</sub> = ṁ<sub>f</sub> · LHV</em>; ketidakpastian gabungan dari aliran bahan bakar dan analisis nilai kalor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan verifikasi kestabilan kondisi tunak (steady-state) sebelum mengambil data: pantau fluktuasi daya, putaran, dan suhu ambien selama jendela uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Galat 1% dalam pengukuran laju aliran gas alam langsung menimbulkan galat 1% dalam nilai <em>heat rate</em> dan efisiensi termal unit. Latihan: Urutkan empat parameter ukur dari yang paling besar pengaruhnya terhadap ketidakpastian efisiensi unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi elektrik meteran energi atau spesifikasi detail laboratorium kromatografi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar perhitungan <em>heat rate</em> pada Bab 1C dan neraca ruang bakar Bab 4A. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata data saat unit baru saja mengubah beban sebelum mencapai kesetimbangan termal casing.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi kondisi uji lapangan ke kondisi referensi (ISO/jaminan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kurva koreksi agar uji di cuaca panas dapat dibandingkan dengan kontrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor koreksi multiparameter pada daya dan <em>heat rate</em> terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi uji jarang persis sama dengan kondisi desain kontrak.</li>
    <li>Rumus koreksi: <em>P<sub>corr</sub> = P<sub>meas</sub> × (∏ CF<sub>i</sub>)</em> dan <em>HR<sub>corr</sub> = HR<sub>meas</sub> × (∏ CF<sub>HR,i</sub>)</em>.</li>
    <li>Faktor koreksi meliputi suhu ambien, tekanan barometrik, kelembapan, rugi tekanan masuk/buang, dan jenis bahan bakar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>CF</em> = faktor koreksi tak berdimensi (<em>Correction Factor</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan nilai faktor koreksi dari kurva pabrikan terverifikasi pada titik uji aktual, kalikan seluruh faktor independen, dan catat batas toleransi validitas kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika daya terukur pada 32 °C adalah 136 MW dan faktor koreksi suhu+tekanan untuk kembali ke ISO 15 °C adalah 1,105, maka daya terkoreksi unit adalah 136 × 1,105 = 150,28 MW. Latihan: Hitung <em>heat rate</em> terkoreksi bila <em>HR<sub>meas</sub></em> = 8.950 kJ/kWh dan faktor koreksi <em>CF<sub>HR</sub></em> = 0,975.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan kurva koreksi spesifik pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan aplikasi langsung dari analisis efek lingkungan Bab 14. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung daya terukur 32 °C dengan angka garansi 15 °C tanpa melakukan koreksi.</p>
  </details>
  <details>
  <summary><h3>D. Indikasi penurunan kinerja (degradation) dan pengotoran kompresor</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji bagaimana pemantauan siklus mengungkap masalah mekanis ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan gejala penurunan tekanan keluar kompresor dan kenaikan suhu gas buang terhadap fouling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengotoran (<em>fouling</em>) sudu kompresor menurunkan laju aliran massa, rasio tekanan, dan <em>η<sub>c</sub></em>.</li>
    <li>Akibatnya BWR naik dan efisiensi siklus turun (daya dapat turun 3–5% sebelum pencucian).</li>
    <li>Manfaat pencucian kompresor (<em>offline/online water wash</em>) untuk memulihkan kinerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator fouling: kenaikan suhu keluar kompresor <em>T<sub>2a</sub></em> pada <em>r<sub>p</sub></em> sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tren parameter terkoreksi (daya, <em>P<sub>2</sub></em>, <em>T<sub>2</sub></em>, dan <em>HR</em>) terhadap kurva referensi unit baru (<em>baseline</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila efisiensi kompresor turun dari 0,86 menjadi 0,83 akibat lapisan debu dan uap minyak, BWR akan melonjak sehingga daya bersih dan efisiensi termal merosot secara terukur. Latihan: Jelaskan perbedaan tanda diagnostik antara filter masuk yang kotor (<em>ΔP<sub>inlet</sub></em> naik) dan pengotoran sudu kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur teknis pencucian mekanis dan bahan kimia sabun tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sensitivitas <em>η<sub>c</sub></em> (Bab 8A) dengan pemantauan operasi nyata. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan konsumsi bahan bakar terus-menerus untuk mengejar daya target saat kompresor sudah sangat kotor.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi hasil uji dengan simulasi termodinamika siklus</h3></summary>
  <p><strong>Catatan:</strong> Menutup kesenjangan antara model komputasi teoretis dan data lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan penyetelan awal (model tuning) parameter efisiensi komponen agar selaras dengan data uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan data terukur <em>T<sub>1</sub>, P<sub>1</sub>, P<sub>2</sub>, T<sub>2</sub>, T<sub>4</sub>, ṁ<sub>f</sub></em> untuk menyelesaikan neraca balik.</li>
    <li>Hitung efisiensi isentropik efektif kompresor dari <em>T<sub>2</sub>/T<sub>1</sub></em> dan <em>P<sub>2</sub>/P<sub>1</sub></em>.</li>
    <li>Validasi kewajaran TIT hasil estimasi neraca ruang bakar terhadap kelas turbin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Error model: <em>e = |(Nilai<sub>model</sub> − Nilai<sub>uji</sub>)/Nilai<sub>uji</sub>| × 100%</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian model terhadap daya dan <em>heat rate</em> hingga selisih di bawah 1–2%; dokumentasikan parameter efektif yang disesuaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena sensor TIT di dalam gas panas ekstrem sulit diukur langsung, insinyur kinerja umumnya menghitung TIT secara tidak langsung dari neraca energi ruang bakar dan pengukuran <em>T<sub>4</sub></em> serta <em>ṁ<sub>f</sub></em>. Latihan: Jelaskan mengapa estimasi <em>η<sub>c</sub></em> dari <em>T<sub>2</sub></em> lebih akurat dibanding menebak <em>TIT</em> langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perangkat lunak simulasi komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode verifikasi model bagi studi kasus Bab 20. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah-ubah angka sembarang tanpa dasar fisis agar keluaran simulasi cocok dengan data uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Analisis Parametrik, Sensitivitas Desain, dan Pemilihan Titik Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonsolidasikan seluruh variabel utama Siklus Brayton untuk melakukan analisis sensitivitas sistematis guna memilih titik desain terbaik.</p>
  <details>
  <summary><h3>A. Matriks variabel desain dan batas kendala fisik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh tombol kendali termodinamika dalam satu tabel kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan variabel bebas desain, parameter lingkungan, dan kendala material.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel bebas desain: <em>r<sub>p</sub></em>, konfigurasi (sederhana/regen/ICR/PLTGU), <em>ε<sub>reg</sub></em>.</li>
    <li>Kendala fisik/material: <em>T<sub>3,max</sub></em> (TIT), batas efisiensi komponen (<em>η<sub>c</sub>, η<sub>t</sub></em>), rugi tekanan.</li>
    <li>Parameter lingkungan tetap (batas lokasi): <em>T<sub>1</sub>, P<sub>1</sub>, RH</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi objektif ganda: maksimalkan <em>η<sub>th</sub></em> sekaligus jaga <em>w<sub>net</sub></em> tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menjalankan sapuan parameter, kunci seluruh kendala lingkungan dan batas metalurgi agar setiap opsi desain dibandingkan di lapangan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk unit 150 MW di iklim tropis 30 °C, kunci <em>T<sub>1</sub></em> = 303,15 K, <em>T<sub>3,max</sub></em> = 1.500 K, <em>η<sub>pc</sub> = η<sub>pt</sub></em> = 0,88, lalu sapu <em>r<sub>p</sub></em> dari 8 hingga 28. Latihan: Susun daftar lengkap variabel input dan output untuk analisis parametrik siklus Brayton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan simulasi dinamika transien saat perubahan beban mendadak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan parameter dari Bab 4 hingga Bab 14 ke dalam satu kerangka kerja keputusan. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua desain yang memakai nilai <em>T<sub>3</sub></em> dan <em>T<sub>1</sub></em> berbeda tanpa menormalisasinya.</p>
  </details>
  <details>
  <summary><h3>B. Analisis sensitivitas satu arah (tornado chart)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui variabel mana yang paling berpengaruh terhadap <em>η<sub>th</sub></em> dan <em>w<sub>net</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gradien sensitivitas relatif untuk <em>η<sub>t</sub>, η<sub>c</sub>, T<sub>3</sub>, T<sub>1</sub>, ΔP<sub>comb</sub></em>, dan <em>r<sub>p</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan kecil seragam (mis. ±1% atau ±2 poin persen) pada satu variabel sambil menahan variabel lain tetap.</li>
    <li>Urutan pengaruh terbesar pada siklus aktual umumnya: <em>η<sub>t</sub> &gt; η<sub>c</sub> &gt; T<sub>3</sub> &gt; ΔP &gt; T<sub>1</sub></em> (basis poin persen).</li>
    <li>Penyajian hasil dalam bentuk tabel atau diagram tornado.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas ternormalisasi: <em>S<sub>x</sub> = (Δη<sub>th</sub>/η<sub>th</sub>) / (Δx/x)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kasus dasar (<em>baseline</em>), ubah satu parameter dalam satu waktu, catat <em>Δη<sub>th</sub></em> dan <em>Δw<sub>net</sub></em>, lalu urutkan dari dampak absolut terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus aktual <em>r<sub>p</sub></em> = 10, <em>T<sub>1</sub></em> = 300 K, <em>T<sub>3</sub></em> = 1.400 K (<em>η<sub>th</sub></em> = 34,40%), rugi tekanan ruang bakar 4% menurunkan efisiensi sebesar 0,97 poin persen (Bab 9A), menyoroti pentingnya menekan hambatan aliran. Latihan: Hitung perubahan <em>η<sub>th</sub></em> bila <em>η<sub>t</sub></em> turun 2 poin persen vs bila <em>η<sub>c</sub></em> turun 2 poin persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan satu arah mengabaikan efek interaksi silang antar-variabel ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan prioritas pengujian dan pengembangan desain komponen. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua asumsi efisiensi komponen memiliki pengaruh yang sama kecilnya.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan kurva 2D: efisiensi versus kerja spesifik</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan grafik klasik pemilihan titik desain mesin turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menggambar peta <em>η<sub>th</sub></em> (sumbu Y) terhadap <em>w<sub>net</sub></em> (sumbu X) dengan garis kontur <em>r<sub>p</sub></em> dan <em>T<sub>3</sub></em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu X mewakili kepadatan daya / kekompakan ukuran mesin.</li>
    <li>Sumbu Y mewakili penghematan bahan bakar.</li>
    <li>Garis kontur menunjukkan lompatan drastis saat <em>T<sub>3</sub></em> dinaikkan dibanding saat <em>r<sub>p</sub></em> saja yang dinaikkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kerja desain: <em>(w<sub>net</sub>, η<sub>th</sub>)</em> berparameter <em>(r<sub>p</sub>, T<sub>3</sub>)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot beberapa titik untuk <em>T<sub>3</sub></em> = 1.200 K, 1.400 K, dan 1.600 K pada <em>r<sub>p</sub></em> = 6, 10, 14, 18, dan 24. Pilih daerah lutut kurva (<em>knee of the curve</em>) sebagai kompromi terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kurva <em>T<sub>3</sub></em> = 1.400 K, menaikkan <em>r<sub>p</sub></em> dari 18 ke 26 hanya menambah efisiensi sedikit tetapi memangkas kerja bersih cukup besar—menunjukkan daerah di atas <em>r<sub>p</sub></em> = 18 mulai kurang ekonomis untuk siklus sederhana. Latihan: Tentukan zona operasi ideal bagi unit pembangkit beban puncak portabel vs unit beban dasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuat grafik perangkat lunak secara otomatis; berfokus pada cara menyusun dan membaca peta.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum secara visual pelajaran Bab 5C dan Bab 8E. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat nilai puncak <em>η<sub>th</sub></em> dan mengabaikan turunnya <em>w<sub>net</sub></em> di sisi kanan kurva.</p>
  </details>
  <details>
  <summary><h3>D. Strategi operasi beban parsial (part-load) sekilas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana turbin gas menurunkan daya dari 100% ke 50%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua cara penurunan beban (pengurangan bahan bakar vs <em>IGV throttling</em>) dan dampaknya terhadap efisiensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan aliran bahan bakar menurunkan <em>T<sub>3</sub></em> (TIT), menaikkan BWR, dan menjatuhkan efisiensi tajam.</li>
    <li>Penggunaan <em>Inlet Guide Vanes</em> (IGV) mengurangi aliran massa udara masuk untuk mempertahankan <em>T<sub>3</sub></em> dan <em>T<sub>4</sub></em> tetap lebih tinggi.</li>
    <li>Sangat penting bagi efisiensi PLTGU saat beban menengah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ẇ<sub>net</sub> = ṁ · w<sub>net</sub></em>: kendali daya lewat <em>ṁ</em> (IGV) lebih hemat dibanding hanya menurunkan <em>w<sub>net</sub></em> (TIT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan perubahan efisiensi termal dan suhu gas buang <em>T<sub>4</sub></em> pada beban 75% saat <em>T<sub>3</sub></em> diturunkan vs saat <em>ṁ</em> diturunkan lewat IGV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada beban 70%, menurunkan bahan bakar tanpa menutup IGV dapat menurunkan efisiensi siklus sederhana dari 41% ke bawah 33% karena BWR membengkak. Menjaga <em>T<sub>4</sub></em> dengan IGV turut menjaga efisiensi siklus uap HRSG di belakangnya. Latihan: Jelaskan alasan penghematan energi penggunaan IGV pada pembangkit PLTGU.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail kontrol aktuator IGV dan proteksi surge kompresor berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori BWR (Bab 6D) dan HRSG (Bab 16) dengan operasi harian. <strong>Sumber:</strong> Rogers, Cohen, Saravanamuttoo, Straznicky, &amp; Nix (2017/2018), <em>Gas Turbine Theory</em>, ed. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi turbin gas pada beban 50% sama dengan efisiensi pada beban 100%.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan konfigurasi berdasarkan profil operasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan ringkas pemilihan arsitektur siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara siklus sederhana, regeneratif, ICR, dan PLTGU berdasarkan jam operasi dan daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban puncak (&lt; 1.000 jam/tahun): siklus sederhana berbiaya modal rendah.</li>
    <li>Daya terpencil skala kecil-menengah tanpa uap: siklus regeneratif / recuperated.</li>
    <li>Beban dasar skala besar (&gt; 5.000 jam/tahun): PLTGU (atau ICR bila tanpa sumber air/uap besar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kapasitas (CF) = energi tahunan aktual / (daya nominal × 8.760 jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan durasi jam operasi tahunan sebagai saringan awal: semakin tinggi jam operasi, semakin besar porsi biaya bahan bakar sehingga efisiensi tinggi menjadi penentu utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembangkit darurat rumah sakit atau penunjang beban puncak yang hanya beroperasi 300 jam/tahun tidak akan pernah balik modal bila dipasangi HRSG/PLTGU mahal. Sebaliknya, pembangkit beban dasar 7.500 jam/tahun akan menghemat jutaan dolar per tahun dari tambahan beberapa poin efisiensi. Latihan: Rekomendasikan satu konfigurasi siklus untuk tiga kasus: kilang terpencil 10 MW, beban puncak 50 MW, dan pembangkit kota 400 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekomendasi bersifat kualitatif-termodinamik sebelum studi kelayakan finansial rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup konseptual sebelum mengerjakan studi kasus perhitungan terpadu penuh di Bab 20. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai pilihan arsitektur siklus murni dari efisiensi tertinggi tanpa mempertimbangkan profil jam operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Komputasi Terpadu Unit Turbin Gas Daya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh prosedur dari Bab 1 hingga Bab 19 dalam satu studi kasus unit turbin gas daya 150 MW lengkap dengan audit neraca energi, eksergi, kondisi tropis, dan proyeksi PLTGU.</p>
  <details>
  <summary><h3>A. Definisi spesifikasi kasus dasar 150 MW kondisi ISO</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan seluruh data input yang konsisten untuk perhitungan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar spesifikasi input dan mengidentifikasi asumsi dasar yang dipakai dalam studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target daya poros bersih: <em>Ẇ<sub>net</sub></em> = 150 MW pada kondisi ISO (<em>T<sub>1</sub></em> = 288,15 K, <em>P<sub>1</sub></em> = 101,325 kPa).</li>
    <li>Parameter siklus: <em>r<sub>p</sub></em> = 16, <em>T<sub>3</sub></em> = 1.500 K, <em>η<sub>c</sub></em> = 0,86, <em>η<sub>t</sub></em> = 0,90.</li>
    <li>Asumsi dasar perhitungan tahap 1: udara-standar dingin (<em>c<sub>p</sub></em> = 1,005 kJ/kg·K, <em>k</em> = 1,4), tanpa rugi tekanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahan bakar acuan: gas alam dengan <em>LHV</em> = 50.000 kJ/kg dan efisiensi ruang bakar <em>η<sub>b</sub></em> = 0,99.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh data input dalam satu blok parameter agar semua tahapan perhitungan di Bab 20B–20E konsisten dan dapat diaudit ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus dasar ini mewakili unit turbin gas kelas F/menengah sederhana yang umum dipakai di jaringan listrik nasional. Latihan: Siapkan spreadsheet kosong dengan sel input terpisah untuk <em>T<sub>1</sub>, P<sub>1</sub>, r<sub>p</sub>, T<sub>3</sub>, η<sub>c</sub>, η<sub>t</sub></em>, dan target daya.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus menggunakan angka generik edukatif, bukan data kontrak rahasia pabrikan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan semua variabel dari Bab 2–8 dan Bab 14A sebagai fondasi kalkulasi Bab 20B. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur asumsi properti <em>c<sub>p</sub></em> dan <em>k</em> berbeda di tengah rangkaian studi kasus tanpa dokumentasi.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian stasiun, laju aliran massa, bahan bakar, dan heat rate</h3></summary>
  <p><strong>Catatan:</strong> Mengeksekusi perhitungan neraca penuh titik 1 hingga 4 untuk kasus ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memverifikasi seluruh suhu, kerja spesifik, laju massa, bahan bakar, dan <em>heat rate</em> unit 150 MW.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stasiun 2: <em>T<sub>2s</sub></em> = 636,29 K, <em>T<sub>2a</sub></em> = 692,96 K, <em>w<sub>c</sub></em> = 406,83 kJ/kg.</li>
    <li>Stasiun 4: <em>T<sub>4s</sub></em> = 679,29 K, <em>T<sub>4a</sub></em> = 761,36 K, <em>w<sub>t</sub></em> = 742,33 kJ/kg.</li>
    <li>Kinerja: <em>w<sub>net</sub></em> = 335,50 kJ/kg, <em>q<sub>in</sub></em> = 811,08 kJ/kg, <em>η<sub>th</sub></em> = 41,36%, BWR = 54,81%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya panas masuk <em>Q̇<sub>in</sub> = ṁ q<sub>in</sub></em>; laju bahan bakar <em>ṁ<sub>f</sub> = Q̇<sub>in</sub> / (η<sub>b</sub> · LHV)</em>; <em>HR = 3.600 / η<sub>th</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan urutan: (1) stasiun 1–4, (2) kerja/kalor spesifik, (3) <em>ṁ = 150.000 / w<sub>net</sub></em>, (4) <em>Q̇<sub>in</sub></em> dan <em>ṁ<sub>f</sub></em>, (5) <em>HR</em> dan cek penutupan neraca energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil perhitungan presisi memberi <em>ṁ</em> = 447,10 kg/s, <em>Q̇<sub>in</sub></em> = 362,63 MW, <em>Ẇ<sub>c</sub></em> = 181,90 MW, <em>Ẇ<sub>t</sub></em> = 331,90 MW (selisih = 150,00 MW tepat!), <em>HR</em> = 8.703,2 kJ/kWh, dan <em>ṁ<sub>f</sub></em> = 362.630 / (0,99 × 50.000) = 7,33 kg/s. Latihan: Hitung konsumsi bahan bakar unit dalam ton per hari jika beroperasi 24 jam penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan rugi tekanan saluran, bleed air, atau daya bantu listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi angka acuan utama bagi uji sensitivitas kondisi tapak di Bab 20C. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 150 MW langsung dengan <em>w<sub>net</sub></em> dalam kJ/kg tanpa konversi 10<sup>3</sup> kW/MW.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi kondisi operasi tropis Indonesia (30–40 °C)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kinerja unit yang sama di lingkungan iklim panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi penurunan daya, efisiensi, dan lonjakan BWR unit 150 MW saat suhu udara naik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan pada <em>T<sub>1</sub></em> = 288,15 K (15 °C), 303,15 K (30 °C), dan 313,15 K (40 °C).</li>
    <li>Suhu 30 °C: <em>w<sub>net</sub></em> = 314,32 kJ/kg, <em>η<sub>th</sub></em> = 40,57%, BWR = 57,66%.</li>
    <li>Suhu 40 °C: <em>w<sub>net</sub></em> = 300,20 kJ/kg, <em>η<sub>th</sub></em> = 39,99%, BWR = 59,56%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi koreksi laju massa <em>ṁ<sub>site</sub> = ṁ<sub>ISO</sub> × (T<sub>ISO</sub>/T<sub>1</sub>)</em> pada tekanan permukaan laut sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang stasiun 2<em>a</em> pada tiap <em>T<sub>1</sub></em>, lalu kalikan <em>w<sub>net</sub></em> baru dengan <em>ṁ<sub>site</sub></em> untuk memperoleh estimasi daya kotor lokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat cuaca puncak siang mencapai 40 °C (313,15 K), <em>ṁ</em> turun menjadi 447,10 × (288,15/313,15) = 411,42 kg/s sehingga daya bersih jatuh menjadi 411,42 × 300,20 = 123,5 MW (kehilangan 26,5 MW atau −17,7% dibanding rating ISO 150 MW!). Latihan: Hitung daya bersih pada suhu malam tropis 25 °C (298,15 K).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka estimasi ini mengasumsikan laju volumetrik masuk kompresor konstan dan belum memasukkan kelembapan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan secara utuh teori Bab 6D dan Bab 14B dalam skenario nyata Indonesia. <strong>Sumber:</strong> ASME (2023), <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan kapasitas beban listrik kota menggunakan angka rating ISO 150 MW tanpa cadangan penurunan suhu tropis.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi opsi perbaikan: regenerator versus PLTGU</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah unit 150 MW ini cocok dipasangi regenerator atau digabung dengan siklus uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara numerik mengapa pada <em>r<sub>p</sub></em> = 16 aktual unit ini lebih tepat dikembangkan ke PLTGU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek syarat regenerasi: <em>T<sub>2a</sub></em> = 692,96 K &lt; <em>T<sub>4a</sub></em> = 761,36 K (selisih hanya 68,40 K).</li>
    <li>Dengan <em>ε</em> = 0,80, regenerator hanya menaikkan <em>T<sub>5</sub></em> ke 747,68 K (hemat <em>q<sub>in</sub></em> tipis, rentan tergerus rugi tekanan).</li>
    <li>Sebaliknya, suhu gas buang 761,36 K (488 °C) sangat ideal untuk dipasangkan dengan siklus uap bawah (PLTGU).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan PLTGU: <em>η<sub>CC</sub> = η<sub>GT</sub> + (1 − η<sub>GT</sub>) η<sub>ST</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selisih <em>T<sub>4a</sub> − T<sub>2a</sub></em> terlebih dahulu, lalu hitung efisiensi kopling PLTGU dengan asumsi efisiensi siklus uap bawah <em>η<sub>ST</sub></em> = 0,32 (dengan atau tanpa <em>ε<sub>HRSG</sub></em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan unit 150 MW (<em>η<sub>GT</sub></em> = 41,36%) dengan siklus uap bawah <em>η<sub>ST</sub></em> = 0,32 secara ideal menaikkan efisiensi total menjadi 0,4136 + (1 − 0,4136) × 0,32 = 60,12% (potensi daya total ~218 MW tanpa bahan bakar tambahan). Latihan: Bandingkan kenaikan efisiensi dari regenerator <em>ε</em> = 0,80 (abaikan Δ<em>P</em>) dengan opsi PLTGU tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian ekonomi dan perancangan uap HRSG rinci berada di Buku 26 dan Buku 67.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan pelajaran Bab 10A, Bab 10F, dan Bab 16B dalam satu keputusan rekayasa. <strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), <em>Thermodynamics: An Engineering Approach</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemasangan regenerator mahal pada turbin gas ber-rasio tekanan tinggi dengan selisih suhu <em>T<sub>4a</sub> − T<sub>2a</sub></em> sempit.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit akhir dan validasi studi kasus</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan protokol pengecekan kualitas rekayasa yang dapat dipakai ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit sendiri perhitungan Siklus Brayton untuk menangkap galat satuan, tanda, asumsi, dan konsistensi fisika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi seluruh suhu absolut berada dalam satuan Kelvin sebelum pangkat isentropik.</li>
    <li>Cek penutupan neraca energi: <em>|w<sub>t</sub> − w<sub>c</sub> − (q<sub>in</sub> − q<sub>out</sub>)| ≈ 0</em>.</li>
    <li>Pastikan konsistensi basis HHV/LHV, gross/net, serta catatan kondisi lingkungan referensi (ISO vs lokasi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi penutupan neraca teoretis &lt; 0,05 kJ/kg (pembulatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan enam cek berurutan: (1) satuan SI &amp; Kelvin, (2) eksponen <em>(k−1)/k</em>, (3) arah <em>η<sub>c</sub></em> dan <em>η<sub>t</sub></em>, (4) syarat <em>T<sub>4</sub> &gt; T<sub>2</sub></em> untuk regenerator, (5) konversi MW↔kW, (6) kejelasan status asumsi ideal vs aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada studi kasus Bab 20B, uji cek cepat: <em>w<sub>t</sub> − w<sub>c</sub></em> = 742,33 − 406,83 = 335,50 kJ/kg; <em>q<sub>in</sub> − q<sub>out</sub></em> = 811,08 − 475,58 = 335,50 kJ/kg (penutupan tepat 0,00 kJ/kg!). Latihan: Gunakan daftar periksa enam langkah ini untuk mengaudit perhitungan teman atau laporan proyek turbin gas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan desain bersertifikat atau sertifikasi pengujian resmi ASME.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup komprehensif seluruh rangkaian Bab 1–20 Siklus Brayton. <strong>Sumber:</strong> Moran, Shapiro, Boettner, &amp; Bailey (2018), <em>Fundamentals of Engineering Thermodynamics</em>, ed. 9, Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil perhitungan akhir tanpa pernah memeriksa apakah <em>w<sub>net</sub></em> sama dengan <em>q<sub>in</sub> − q<sub>out</sub></em>.</p>
  </details>
</details>

<details>
<summary><h2>Rujukan Utama Terverifikasi</h2></summary>
<ul>
  <li>ASME (2023). <em>ASME PTC 22-2023: Gas Turbines — Performance Test Codes</em> (revisi atas ASME PTC 22-2014). New York: American Society of Mechanical Engineers. ISBN 978-0-7918-7532-2.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (ed. 9, Bab 9: Gas Power Cycles). New York: McGraw-Hill Education. ISBN 978-1-259-82267-4 / 978-1-260-09268-4.</li>
  <li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (ed. 9, Bab 9: Gas Power Systems). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-39138-8.</li>
  <li>Rogers, G. F. C., Cohen, H., Saravanamuttoo, H. I. H., Straznicky, P., &amp; Nix, A. (2017/2018). <em>Gas Turbine Theory</em> (ed. 7). Harlow: Pearson Education. ISBN 978-1-292-09309-3.</li>
</ul>
</details>
