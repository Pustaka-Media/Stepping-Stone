<h1>Rapuh atau Liat: Temperatur Transisi dan Uji Impak Charpy/Izod</h1>

<h2>Daftar Bab Buku 44</h2>

<p><strong>Batas Cakupan:</strong> Mekanisme patah liat versus patah getas pembelahan kristal; struktur BCC, FCC, dan HCP serta diagram Yoffee; temperatur transisi ulet-getas (DBTT), kurva energi serap S-curve, FATT50, dan ekspansi lateral; konsep uji impak Charpy V-notch dan Izod menurut ASTM E23/ISO 148-1 (tanpa mengulang prosedur kalibrasi mesin laboratorium milik Buku 53); pengaruh ketebalan/triaksialitas, laju regangan, ketajaman takik, anisotropi pengerolan (L-T vs T-L), komposisi kimia (rumus Pickering-Gladman), ukuran butir Hall-Petch/Cottrell-Petch; penentuan MDMT berdasarkan ASME BPVC Section VIII Div. 1 (UG-20(f), UCS-66, UCS-68(c)) dan perbandingan Eurocode 3 EN 1993-1-10; syarat energi 20 J/27 J/40 J dan spesimen sub-ukuran; pemilihan material tangki/pipa dingin, risiko HAZ las, penuaan regangan/radiasi; korelasi awal Barsom-Rolfe ke K_Ic; serta studi kasus kegagalan kapal Liberty, tangki LNG Cleveland, dan jembatan Hasselt. TIDAK membahas mekanika patahan lengkap K_Ic/CTOD/Paris Law (milik Buku 46), kelelahan siklus (Buku 42-43), dan creep suhu tinggi (milik Buku 45).</p>

<details>
<summary><h2>Bab 1: Mekanisme Patah Liat Berlubang Mikro dan Patah Getas Pembelahan Kristal</h2></summary>
<p><strong>Catatan:</strong> Membandingkan ciri mikrostruktur, penyerapan energi plastis, dan kecepatan rambat retak antara patah liat (dimple) dan patah getas (cleavage).</p>
  <details>
  <summary><h3>A. Tiga Tahap Patah Liat: Inisiasi, Pertumbuhan, dan Koalesensi Rongga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana deformasi plastis besar menghasilkan rongga mikro (microvoid) sebelum patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mekanisme patah liat cup-and-cone pada logam berkeuletan tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nukleasi rongga pada inklusi non-logam atau partikel karbida.</li>
    <li>Pertumbuhan rongga seiring peningkatan tegangan hidrostatik.</li>
    <li>Koalesensi membentuk lesung (dimple) pada permukaan patahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>RA (%): reduksi luas penampang; Dimple: cekungan mikro berbentuk cawan pada citra SEM patah liat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung reduksi luas RA = ((A_0 - A_f)/A_0)*100%. Umumnya logam dianggap berperilaku liat bila RA > 5% hingga 10% dan regangan patah besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen tarik baja karbon diameter awal d_0 = 12,5 mm (A_0 = 122,7 mm^2) mengecil menjadi d_f = 8,2 mm (A_f = 52,8 mm^2) saat patah. Nilai RA = 57,0% (sangat liat). Latihan: hitung RA jika d_f = 12,1 mm (kunci: 6,3%, menuju perilaku semi-getas).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi mekanisme desain; teknik fraktografi SEM laboratorium dirujuk ke Buku Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan fisis sebelum membandingkan patah pembelahan kristal pada Subbab 1B. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>B. Patah Getas Pembelahan (Cleavage) pada Bidang Kristal Berenergi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme putusnya ikatan atom seketika sepanjang bidang kristalografi tertentu tanpa leher plastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ciri visual dan kecepatan rambat patah pembelahan dari patah liat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pola sungai (river patterns) dan kilau datar seperti kristal pada permukaan patah.</li>
    <li>Bidang pembelahan utama {100} pada besi feritik BCC.</li>
    <li>Kecepatan retak mendekati kecepatan suara gelombang elastis di logam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cleavage: pemisahan cepat bidang atom; river markings: garis langkah yang menunjuk balik ke titik asal retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan batas teoritis rambat retak getas v_max sekitar 0,38 * sqrt(E / rho) (sekitar 1.500 hingga 2.000 m/s pada baja).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja (E = 207 GPa = 2,07x10^11 Pa, rho = 7.850 kg/m^3), kecepatan gelombang suara longitudinal c_L ≈ sqrt(E/rho) = 5.135 m/s, sehingga v_max ≈ 0,38*5.135 = 1.951 m/s. Retak sepanjang 1 m ditempuh dalam 0,51 milidetik! Latihan: hitung waktu tempuh retak pada pelat tangki selebar 3 m (kunci: sekitar 1,54 ms).</p>
  <h4>Batas Cakupan</h4><p>Analisis medan tegangan ujung retak tajam (K_I) diserahkan ke Buku 46.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembanding dari Subbab 1A dan menjadi alasan urgensi pencegahan patah getas di Bab 3. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Tanda Peringatan Makroskopik: Bibir Geser (Shear Lips) dan Pola Chevron</h3></summary>
  <p><strong>Catatan:</strong> Membaca permukaan patahan secara kasatmata untuk menaksir proporsi liat vs getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah rambat retak menggunakan tanda chevron pada pelat baja.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bibir geser miring 45 derajat di tepi permukaan patah liat.</li>
    <li>Pola V (chevron markings) yang ujung runcingnya selalu menunjuk ke titik awal retak.</li>
    <li>Porsi luas datar berkilau sebagai indikator kasar persentase pembelahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Shear lip: zona tepi bertegangan bidang (plane stress) yang gagal secara geser ulet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persentase luas getas secara visual dengan membagi luas area datar kristalin terhadap total luas penampang patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penampang pelat baja 20 x 50 mm (1.000 mm^2) menunjukkan bibir geser selebar rata-rata 2 mm di kedua tepi panjang (2 * 2 * 50 = 200 mm^2) dan sisa bagian tengah datar kristalin. Estimasi persentase patahan getas = 80%. Latihan: ke mana ujung huruf V pola chevron mengarah pada baja struktur? (kunci: menuju titik inisiasi retak).</p>
  <h4>Batas Cakupan</h4><p>Penilaian visual kasar wajib diverifikasi melalui kriteria standar FATT50 pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali saat membaca kegagalan historis kapal Liberty pada Bab 20. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Penyerapan Energi Patah pada Skala Makro</h3></summary>
  <p><strong>Catatan:</strong> Mengapa energi patah liat bisa puluhan kali lebih tinggi daripada patah getas pada baja yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi elastis tersimpan vs energi serap patahan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kerja plastis besar sebagai penyerap energi utama pada patah liat.</li>
    <li>Kerja permukaan sangat kecil pada pembelahan kristal.</li>
    <li>Perbandingan nilai energi Charpy tipikal 15 J (getas) vs 180 J (liat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>CVN (J): energi serap impak Charpy V-notch; gamma_s (J/m^2): energi permukaan retak baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada patah getas sempurna Griffith hanya butuh energi permukaan 2*gamma_s, sedangkan patah liat menambahkan kerja plastis gamma_p >> gamma_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja memikul tegangan tarik yang menghasilkan kerapatan energi elastis tersimpan u = sigma^2/(2E). Pada sigma = 200 MPa dan E = 207 GPa, u = 96,6 kJ/m^3. Pada volume struktur 1 m^3 tersimpan 96,6 kJ energi elastis yang sanggup memicu rambat retak panjang seketika bila material getas! Latihan: hitung kerapatan energi pada sigma = 300 MPa (kunci: 217,4 kJ/m^3).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung faktor intensitas tegangan K_Ic (milik Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menjadi latar belakang fisis kurva energi serap Charpy pada Bab 3. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Patah Intergranular akibat Segregasi Pengotor Batas Butir</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jalur patah rapuh kedua yang menelusuri batas butir alih-alih membelah butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan patah pembelahan transgranular dengan patah intergranular akibat temper embrittlement.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Segregasi fosfor (P), timah (Sn), atau antimon (Sb) pada batas butir baja paduan.</li>
    <li>Patah intergranular yang tidak selalu membutuhkan suhu kriogenik.</li>
    <li>Ciri visual butiran bersegi (rock-candy appearance) di bawah mikroskop.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Transgranular: retak memotong dalam butir; Intergranular: retak mengikuti batas antar-butir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi riwayat perlakuan panas (rentang 375 hingga 575 derajat C untuk baja Ni-Cr) bila terdeteksi kerapuhan tak terduga pada suhu kamar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros baja Ni-Cr yang didinginkan lambat melewati 450 derajat C mengalami penurunan energi Charpy dari 120 J ke 24 J (turun 80%) meski berada pada suhu ruang. Latihan: sebutkan satu unsur pengotor utama pemicu kerapuhan batas butir baja (kunci: fosfor atau timah/antimon).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan metalurgis rinci dirujuk ke bidang Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas material ke risiko pergeseran DBTT pada Bab 9 dan Bab 16. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Implikasi Desain: Mengapa Kekuatan Tinggi Tidak Sama dengan Ketangguhan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham umum antara kuat tarik (strength) dan ketangguhan impak (toughness).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa baja berkekuatan lebih tinggi justru bisa lebih rentan patah getas.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perbedaan sifat statik (Sy, Sut) dengan ketahanan terhadap cacat dan kejut.</li>
    <li>Korelasi terbalik tipikal antara kekerasan ekstrem dan energi serap Charpy.</li>
    <li>Kebutuhan batas energi minimum pada spesifikasi pengadaan baja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Strength (MPa): ketahanan terhadap luluh atau patah tarik mulus; Toughness (J): kemampuan menyerap energi saat cacat/takik hadir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasangkan syarat kekuatan minimum (misal Sy >= 355 MPa) dengan syarat energi impak minimum pada suhu uji tertentu (misal CVN >= 27 J pada -20 derajat C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural S355J2 memiliki Sy = 355 MPa dan dijamin KV >= 27 J pada -20 derajat C, sedangkan baja perkakas dikeraskan memiliki Sy > 1.500 MPa namun energi impak bisa di bawah 10 J pada suhu kamar. Latihan: pilih baja mana yang lebih aman untuk rangka jembatan daerah bersalju (kunci: baja struktural berketangguhan terjamin).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum berlaku untuk perancangan konstruksi beban statik maupun dinamik ringan.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan pengaruh struktur kristal BCC vs FCC pada Bab 2. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  <h4>Kesalahan umum</h4><p>Memilih grade baja semata karena nilai kuat tarik Sut lebih tinggi tanpa mengecek persyaratan ketangguhan impak pada suhu operasi terendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Kristal BCC, FCC, dan Mengapa Baja Mengalami Transisi Getas</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan susunan atom ruang kristal dengan sensitivitas suhu kuat luluh serta munculnya DBTT pada baja feritik.</p>
  <details>
  <summary><h3>A. Baja Feritik BCC dan Tegangan Gesek Kisi (Peierls-Nabarro) yang Peka Suhu</h3></summary>
  <p><strong>Catatan:</strong> Alasan fisika zat padat mengapa kuat luluh baja karbon melonjak drastis saat suhu turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan antara kenaikan kuat luluh akibat suhu rendah dan terjadinya patah pembelahan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gerakan dislokasi ulir pada BCC yang bergantung kuat pada aktivasi termal.</li>
    <li>Lonjakan kuat luluh sigma_y saat suhu mendekati nol derajat hingga negatif.</li>
    <li>Persilangan kurva tegangan luluh sigma_y dengan tegangan pembelahan sigma_f.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_y(T) (MPa): kuat luluh sebagai fungsi suhu; sigma_f (MPa): tegangan pembelahan kritis yang relatif tidak peka suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Patah liat terjadi bila sigma_y(T) < sigma_f; patah getas terjadi bila sigma_y(T) >= sigma_f. Titik potong kedua kurva mendefinisikan DBTT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon memiliki tegangan pembelahan sigma_f ≈ 620 MPa. Pada +20 derajat C, sigma_y = 260 MPa (selisih margin 360 MPa, liat). Pada -100 derajat C, sigma_y melonjak menjadi 640 MPa (>= 620 MPa), sehingga patah langsung terjadi secara getas! Latihan: apa yang terjadi bila tegangan lokal dinaikkan oleh faktor triaksialitas? (kunci: suhu transisi naik ke suhu lebih hangat).</p>
  <h4>Batas Cakupan</h4><p>Model kualitatif-semi kuantitatif untuk pemahaman rekayasa; mekanika dislokasi mikro dirujuk ke ilmu material.</p>
  <h4>Keterkaitan</h4><p>Menjadi penjelasan dasar bagi kurva DBTT Bab 3. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Logam FCC (Baja Tahan Karat Austenitik, Aluminium, Tembaga) Tanpa DBTT Tajam</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tangki kriogenik LNG (-162 derajat C) memakai baja austenitik 304L/316L atau aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku suhu rendah logam FCC dari logam BCC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kuat luluh FCC yang sangat lemah ketergantungannya terhadap penurunan suhu.</li>
    <li>Sistem selip melimpah {111}<110> yang tetap aktif pada suhu nitrogen cair.</li>
    <li>Stabilitas ketangguhan aluminium 5083 dan baja 304L pada suhu -196 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FCC: Face-Centered Cubic; contoh: baja tahan karat AISI 304L, paduan Al 5083, paduan nikel 9%Ni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk layanan kriogenik di bawah sekitar -100 derajat C, ganti baja karbon feritik dengan baja austenitik FCC atau baja 9% Ni sesuai kode bejana tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja tahan karat 304L tetap memiliki energi serap Charpy di atas 100 J bahkan pada suhu nitrogen cair (-196 derajat C), sedangkan baja karbon biasa A36 turun di bawah 10 J pada -60 derajat C. Latihan: sebutkan dua logam non-ferro FCC yang aman dipakai pada tangki kriogenik (kunci: aluminium dan tembaga/nikel).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan baja austenitik yang mengalami transformasi martensit akibat pengerjaan dingin ekstrem dapat menurunkan ketangguhan sebagian.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada pemilihan material tangki dingin di Bab 14. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku Logam HCP (Titanium, Magnesium, Seng) pada Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengapa keterbatasan jumlah bidang selip mempengaruhi kecenderungan getas logam HCP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan perilaku suhu rendah antara paduan magnesium/seng dan titanium.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Seng dan magnesium yang rentan getas mendekati suhu ruang.</li>
    <li>Pengecualian relatif pada paduan titanium alfa/alfa-beta tertentu.</li>
    <li>Pentingnya data uji spesifik grade paduan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>HCP: Hexagonal Close-Packed (rasio c/a menentukan bidang selip aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengasumsikan semua logam non-ferro bebas patah getas; periksa energi serap spesifik paduan HCP pada suhu layan terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paduan seng cor tekan dapat menunjukkan penurunan drastis ketahanan impak di bawah 0 derajat C, sementara paduan titanium Ti-6Al-4V ELI (Extra Low Interstitial) dirancang khusus untuk layanan kriogenik. Latihan: mengapa baja karbon tidak boleh disamakan dengan seng dalam hal rasio c/a? (kunci: baja karbon feritik berstruktur BCC, bukan HCP).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pembanding kelas kristalografi terhadap baja struktur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta kelas logam Bab 2A dan 2B. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>D. Diagram Persilangan Kurva Yoffee (Tegangan Alir vs Tegangan Patah)</h3></summary>
  <p><strong>Catatan:</strong> Visualisasi paling jelas untuk memahami bagaimana suhu, kecepatan beban, dan takik menggeser titik transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah pergeseran DBTT pada diagram Yoffee ketika parameter operasi berubah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kurva tegangan alir (flow stress) yang menurun terhadap suhu.</li>
    <li>Pergeseran ke atas kurva tegangan alir saat laju regangan meningkat atau takik menajam.</li>
    <li>Pergeseran ke kanan titik potong DBTT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram Yoffee: grafik tegangan terhadap suhu yang memotongkan kurva sigma_y(T) dengan sigma_f(T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap faktor yang menaikkan rasio sigma_max / tau_max (seperti penebalan pelat atau takik tajam) menggeser titik transisi ke suhu lebih tinggi (lebih berbahaya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah faktor laju beban menaikkan sigma_y sebesar 120 MPa pada baja dengan kemiringan kurva -3 MPa/derajat C, maka DBTT bergeser ke kanan sebesar 120/3 = 40 derajat C! Latihan: hitung pergeseran DBTT jika kenaikan sigma_y sebesar 90 MPa dengan kemiringan sama (kunci: +30 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Bersifat konseptual-analitis untuk memprediksi tren desain.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat baca utama bagi Bab 6 (ketebalan), Bab 7 (laju regangan), dan Bab 8 (takik). <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Konsekuensi Praktis pada Spesifikasi Material Struktur Daerah Dingin</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan fisika kristal BCC menjadi syarat pengadaan pelat baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntut sertifikat uji impak yang tepat saat memesan pelat baja karbon struktur.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bahaya mengasumsikan semua baja karbon lunak setara.</li>
    <li>Perbedaan grade S235JR (+20 C), S235J0 (0 C), dan S235J2 (-20 C) pada EN 10025.</li>
    <li>Pengaruh biaya kecil untuk kenaikan keandalan besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode huruf EN 10025: JR (27 J @ +20 C), J0 (27 J @ 0 C), J2 (27 J @ -20 C), K2 (40 J @ -20 C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sufiks ketangguhan impak yang suhu ujinya sama dengan atau lebih rendah daripada suhu operasi desain terendah (T_min).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jembatan baja dengan suhu desain terendah -15 derajat C, memesan baja S355JR (hanya diuji pada +20 derajat C) menyisakan celah risiko 35 derajat C tanpa verifikasi impak. Pilihan tepat adalah minimal S355J2 (diuji pada -20 derajat C). Latihan: grade mana yang dijamin pada 40 J di suhu -20 derajat C? (kunci: S355K2).</p>
  <h4>Batas Cakupan</h4><p>Detail penamaan penuh sesuai standar EN 10025-2 / ASTM A516.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kristal dengan spesifikasi kurva DBTT di Bab 3. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kurva Energi Serap terhadap Suhu dan Definisi DBTT</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bentuk kurva huruf S (sigmoidal) energi impak Charpy terhadap suhu serta membandingkan tiga definisi DBTT utama.</p>
  <details>
  <summary><h3>A. Tiga Wilayah Kurva Transisi: Lower Shelf, Zona Transisi, dan Upper Shelf</h3></summary>
  <p><strong>Catatan:</strong> Membaca arti fisis setiap bagian kurva S hasil pengujian Charpy berbagai suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi ketiga wilayah kurva energi impak dan posisi suhu layan aman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lower Shelf Energy (LSE): area patah pembelahan murni berenergi sangat rendah.</li>
    <li>Zona Transisi: area curam perubahan campuran getas-liat.</li>
    <li>Upper Shelf Energy (USE): area patah liat penuh yang stabil tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LSE (J): energi rak bawah; USE (J): energi rak atas; KV(T) (J): energi serap Charpy pada suhu T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain struktur kritis pada umumnya harus memposisikan suhu operasi terendah di dekat atau di atas bahu atas zona transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural memiliki LSE = 8 J (di bawah -60 derajat C), zona transisi curam antara -50 hingga +10 derajat C, dan USE = 140 J (di atas +20 derajat C). Pada suhu -30 derajat C energi turun cepat menjadi sekitar 42 J. Latihan: sebutkan mekanisme patah dominan bila komponen dioperasikan pada -70 derajat C (kunci: patah pembelahan getas penuh).</p>
  <h4>Batas Cakupan</h4><p>Sebaran data di tengah zona transisi sangat lebar sehingga perlu minimal tiga spesimen per suhu uji.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan mekanisme BCC Bab 2 ke bentuk kurva uji. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan Matematis Kurva Transisi dengan Fungsi Tangen Hiperbolik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kurva kontinu untuk menginterpolasi suhu transisi di antara titik uji diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung prediksi energi serap KV(T) dari parameter USE, LSE, DBTT, dan lebar transisi C.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan tanh simetris KV(T) = A + B*tanh((T - T_0)/C).</li>
    <li>Makna fisik C sebagai setengah lebar daerah transisi.</li>
    <li>Interpolasi suhu T_27J atau T_40J secara numerik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A = (USE + LSE)/2 (J); B = (USE - LSE)/2 (J); T_0 = DBTT (derajat C); C (derajat C): parameter kemiringan kurva.</p>
  <h4>Rumus &amp; prosedur</h4><p>KV(T) = (USE + LSE)/2 + (USE - LSE)/2 * tanh((T - T_0)/C). Kebalikannya: T = T_0 + C * atanh( (KV - A)/B ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk USE = 160 J, LSE = 10 J (A = 85 J, B = 75 J), T_0 = -20 derajat C, dan C = 25 derajat C. Pada T = -40 derajat C, KV = 85 + 75*tanh(-20/25) = 35,2 J. Pada T = 0 derajat C, KV = 134,8 J. Latihan: pada suhu berapa KV tepat 27 J? (kunci: -45,7 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Model tanh bersifat simetris; data uji nyata dengan ketidaksimetrisan besar dapat memerlukan regresi Weibull atau 4-parameter.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan latihan penentuan suhu layan minimum secara kuantitatif di Bab 14. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Definisi Umum DBTT: Titik Tengah Energi, Ambang Energi, dan FATT50</h3></summary>
  <p><strong>Catatan:</strong> Mengapa angka DBTT satu baja bisa berbeda hingga 30 derajat C tergantung definisi yang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan T_50 (energi tengah), T_27J/T_20J (ambang tetap), dan FATT50.</p>
  <h4>Poin bahasan</h4><ul>
    <li>T_50 = suhu saat KV = (USE + LSE)/2.</li>
    <li>T_27J (ISO/EN) dan T_20J atau 15 ft-lb (ASME) sebagai ambang kode.</li>
    <li>FATT50 = suhu saat 50% luas permukaan patah tampak liat (shear).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FATT50: Fracture Appearance Transition Temperature 50%; NDTT: Nil-Ductility Transition Temperature.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam laporan atau spesifikasi desain, selalu cantumkan definisi lengkap (contoh: T_27J = -35 derajat C), jangan sekadar menulis DBTT = -35 derajat C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kurva Subbab 3B (USE = 160 J, LSE = 10 J, T_0 = -20 derajat C, C = 25 derajat C), nilai T_50 = -20,0 derajat C, sedangkan nilai T_27J = -45,7 derajat C (selisih 25,7 derajat C!). Latihan: mengapa T_27J lebih rendah daripada T_50 pada baja ber-USE tinggi? (kunci: karena 27 J terletak jauh di bawah titik tengah 85 J).</p>
  <h4>Batas Cakupan</h4><p>Jangan mencampur T_27J dari satu laporan dengan T_50 dari laporan lain untuk menilai peringkat ketangguhan material.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke detail penampilan patahan pada Bab 4. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Variabilitas dan Sebaran (Scatter) Data Charpy di Dekat DBTT</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tiga spesimen identik pada suhu yang sama bisa memberi angka 25 J, 48 J, dan 82 J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan rata-rata dan syarat nilai minimum individu pada standar pengujian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perbedaan acak orientasi butir mikro tepat di bawah akar takik 0,25 mm.</li>
    <li>Aturan umum standar: rata-rata 3 spesimen >= E_min dan tak boleh ada > 1 spesimen di bawah E_min (atau batas bawah 70% E_min).</li>
    <li>Kegunaan uji ulang (retest) bila nilai perbatasan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>E_min (J): energi serap rata-rata minimum; batas individu minimum umumnya sekitar 70% dari E_min (misal 19 J untuk 27 J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata aritmetika tiga spesimen sekaligus periksa nilai individu terendah terhadap syarat standar ASTM A370 / EN 10025.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga uji Charpy pada -20 derajat C untuk syarat minimum 27 J memberi hasil: 22 J, 31 J, dan 37 J. Rata-rata = 30,0 J (>= 27 J), hanya 1 spesimen di bawah 27 J namun masih di atas 19 J (70%). Hasil: LULUS. Latihan: bagaimana statusnya jika hasilnya 16 J, 35 J, dan 39 J? (kunci: GAGAL/RETEST karena ada nilai di bawah 19 J).</p>
  <h4>Batas Cakupan</h4><p>Prosedur laboratorium uji ulang merujuk penuh ke standar ASTM E23 / A370.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan praktis bagi penerimaan sertifikat material di Bab 13. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa angka rata-rata tiga spesimen tanpa memverifikasi apakah ada satu spesimen jatuh sangat rendah di dekat rak bawah.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Suhu Baja Berkekuatan Rendah vs Baja Berkekuatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Bentuk kurva S yang makin landai dan rak atas yang turun saat kekuatan baja dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan risiko baja struktural karbon lunak terhadap baja paduan tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja karbon lunak memiliki zona transisi tajam dengan USE tinggi.</li>
    <li>Baja sangat keras memiliki USE rendah dan kurva relatif datar.</li>
    <li>Pentingnya menjaga rasio USE/Sy pada perancangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks kerentanan rak atas: perbandingan USE (J) terhadap kuat luluh Sy (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua kurva menggunakan parameter T_27J sekaligus besar USE; baja dengan USE terlalu rendah (< 40 J) rentan patah robek ulet berenergi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja A (Sy = 250 MPa) memiliki USE = 180 J dan DBTT tajam di 0 derajat C. Baja B (Sy = 800 MPa) memiliki USE = 45 J dengan kurva landai dari -40 hingga +40 derajat C. Pada suhu -20 derajat C baja B mungkin masih menyerap energi sedikit lebih tinggi daripada baja A, tetapi pada +20 derajat C baja A jauh lebih tahan kejut. Latihan: sebutkan kerugian utama baja dengan USE rendah (kunci: toleransi kecil terhadap beban sobek ulet).</p>
  <h4>Batas Cakupan</h4><p>Khusus pembandingan tren metalurgis baja feritik-perlitik vs baja martensit temper.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke Bab 9 (pengaruh komposisi kimia). <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>F. Penggunaan Konservatif Margin Suhu di Atas DBTT</h3></summary>
  <p><strong>Catatan:</strong> Berapa derajat Celcius suhu operasi harus ditempatkan di atas DBTT hasil spesimen kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan margin suhu untuk mengantisipasi perbedaan tebal pelat dan laju beban.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengapa DBTT spesimen 10 mm tidak boleh disamakan langsung dengan suhu layan pelat 40 mm.</li>
    <li>Contoh pendekatan margin suhu 15 hingga 30 derajat C atau rumus korelasi kode.</li>
    <li>Verifikasi kembali terhadap standar ASME UCS-66 dan EN 1993-1-10.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_margin (derajat C): selisih aman antara suhu layanan minimum dan DBTT uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_layan,min >= DBTT + Delta_T_margin (dengan Delta_T_margin disesuaikan oleh ketebalan, tegangan, dan kode proyek).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil uji Charpy memberikan T_27J = -30 derajat C. Bila spesifikasi proyek mensyaratkan margin aman 20 derajat C terhadap penebalan las, maka suhu layan minimum diizinkan adalah -30 + 20 = -10 derajat C. Latihan: jika suhu layan di lapangan adalah -25 derajat C, berapa target T_27J maksimum material? (kunci: -45 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Angka margin pasti wajib diambil dari kode konstruksi resmi (ASME/EN), bukan sekadar aturan jempol.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan bahasan standar kode resmi pada Bab 11 dan Bab 12. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kriteria Penampilan Patahan (FATT50) dan Ekspansi Lateral</h2></summary>
<p><strong>Catatan:</strong> Menguraikan dua indikator pelengkap energi serap Charpy: persentase area ulet (shear fracture) dan pelebaran sisi tekan (lateral expansion).</p>
  <details>
  <summary><h3>A. Definisi dan Pengukuran Persentase Area Geser (Percent Shear)</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara visual luas area datar berkilau dibanding tepi kusam berserabut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase area patahan liat dan getas pada penampang ligament Charpy 8 x 10 mm.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Luas total penampang patah di bawah akar takik: 8 mm x 10 mm = 80 mm^2.</li>
    <li>Area tengah datar berkilau (pembelahan) diukur panjang x lebarnya.</li>
    <li>Rumus % Shear = (1 - A_cleavage/A_total) * 100%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_total = 80 mm^2 (spesimen penuh 10x10x55 mm, takik 2 mm); A_cleavage (mm^2): luas area kristal datar.</p>
  <h4>Rumus &amp; prosedur</h4><p>% Shear = (1 - (a * b) / 80) * 100%, dengan a dan b dalam mm adalah dimensi rata-rata zona datar pembelahan tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan patah Charpy standar (8 x 10 mm) memiliki zona datar pembelahan tengah sekitar 5,0 mm x 6,0 mm (A_cleavage = 30 mm^2). Nilai % Shear = (1 - 30/80)*100% = 62,5% liat. Latihan: berapa % Shear jika zona datar berukuran 8,0 mm x 7,5 mm? (kunci: 25,0% liat, artinya 75% getas).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran visual manusia memiliki toleransi subjektif sekitar +-10%.</p>
  <h4>Keterkaitan</h4><p>Melengkapi indikator energi serap dari Bab 3. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
  <details>
  <summary><h3>B. FATT50 sebagai Indikator Fisik Bebas Skala USE</h3></summary>
  <p><strong>Catatan:</strong> Kelebihan kriteria FATT50 ketika membandingkan baja berbeda kekuatan atau ber-USE rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan FATT50 dari tabel data uji beberapa suhu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Interpolasi linear antar suhu yang mengapit 50% shear.</li>
    <li>Mengapa baja ber-USE 60 J dan baja ber-USE 180 J sama-sama jelas dievaluasi lewat FATT50.</li>
    <li>Keterbatasan FATT50 pada baja martensit temper tertentu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FATT50 (derajat C): suhu tepat saat patahan menunjukkan 50% area ulet dan 50% area pembelahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan interpolasi linear: FATT50 = T_1 + (50 - S_1)*(T_2 - T_1) / (S_2 - S_1), dengan S_1 < 50 < S_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data uji menunjukkan 30% shear pada -40 derajat C dan 65% shear pada -20 derajat C. Interpolasi linear memberi FATT50 = -40 + (50-30)*20/(65-30) = -28,6 derajat C. Latihan: hitung FATT50 jika data adalah 40% pada 0 derajat C dan 80% pada +20 derajat C (kunci: +5,0 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Pada sebagian baja sangat kuat, patahan bisa terlihat cukup datar meski suhu naik.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kriteria ekspansi lateral pada Subbab 4C. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi Lateral (Lateral Expansion) sebagai Ukuran Daktilitas Langsung</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pelebaran permanen sisi berlawanan takik akibat deformasi plastis lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami syarat minimum ekspansi lateral 0,38 mm (15 mils) pada ASME BPVC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mekanisme penonjolan sisi tekan batang Charpy saat melentur.</li>
    <li>Keunggulan sebagai ukuran deformasi geometris murni yang tidak peka tinggi kekuatan.</li>
    <li>Persyaratan standar ASME Section VIII: minimum 0,38 mm (0,015 inci) untuk baja berkekuatan tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LE (mm): ekspansi lateral, selisih lebar maksimum sisi tekan setelah patah terhadap lebar awal 10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>LE = w_akhir_max - w_awal (dalam mm). Pada standar ASME tertentu, desain aman menuntut LE >= 0,38 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen Charpy awal lebar 10,00 mm setelah patah diuji dengan dial gauge menunjukkan sisi tekan melebar menjadi 10,62 mm (sebelah kanan +0,30 mm, sebelah kiri +0,32 mm). Total LE = 0,62 mm (>= 0,38 mm, LULUS). Latihan: hitung LE jika lebar akhir maksimum 10,25 mm (kunci: 0,25 mm, tidak memenuhi syarat 0,38 mm).</p>
  <h4>Batas Cakupan</h4><p>Prosedur alat ukur ekspansi lateral merujuk langsung pada ASTM E23.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke standar ASME UCS-66 dan baja berkekuatan tinggi pada Bab 11. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Baja Kekuatan Tinggi Wajib Dinilai dengan Ekspansi Lateral</h3></summary>
  <p><strong>Catatan:</strong> Baja dengan Sy = 700 MPa bisa menghasilkan energi 27 J dengan regangan plastis sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kelemahan kriteria energi tunggal 20 J atau 27 J bagi baja berkekuatan tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Energi = gaya x perpindahan; gaya tinggi menutupi perpindahan plastis yang minim.</li>
    <li>Ekspansi lateral memaksa adanya regangan plastis nyata sebelum patah.</li>
    <li>Penggunaan serentak syarat LE + energi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip proporsionalitas: pada regangan yang sama, baja ber-Sy dua kali lipat menyerap energi kira-kira dua kali lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk baja dengan SMYS > 450 MPa, periksa apakah kode mewajibkan kriteria LE >= 0,38 mm sebagai pengganti atau pelengkap batas 20/27 J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja A (Sy = 250 MPa) dan baja B (Sy = 750 MPa) sama-sama memberi energi Charpy 27 J. Baja B memiliki gaya luluh 3 kali lebih besar, sehingga deformasi plastisnya kira-kira hanya sepertiga baja A! Latihan: parameter mana yang langsung mendeteksi minimnya regangan plastis baja B? (kunci: ekspansi lateral LE).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis ketangguhan patah kuantitatif K_Ic/CTOD pada baja struktur tebal.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke perbandingan alat uji pada Bab 5. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Interpretasi Terpadu Tiga Keluaran Uji Charpy</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pembacaan energi serap, % shear, dan ekspansi lateral dalam satu keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menarik kesimpulan konsisten dari laporan uji impak pabrik (MTC).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konsistensi ketiga sinyal: energi tinggi + % shear tinggi + LE tinggi.</li>
    <li>Deteksi anomali ketika energi tinggi tetapi LE atau % shear rendah.</li>
    <li>Format pencatatan hasil uji dalam dokumen desain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MTC: Mill Test Certificate (Sertifikat Uji Material dari pabrik baja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ketiga kolom pada MTC secara paralel pada suhu uji terendah sebelum menyetujui pemakaian material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada -30 derajat C, sebuah MTC melaporkan rata-rata KV = 45 J, % Shear = 60%, dan LE = 0,68 mm. Ketiganya melampaui ambang umum (27 J, 50%, 0,38 mm) sehingga sangat aman. Latihan: bila rata-rata KV = 29 J namun % Shear = 15% dan LE = 0,21 mm, tindakan apa yang bijak diambil? (kunci: minta verifikasi ulang atau pilih material dengan margin lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Pelaksanaan kalibrasi mesin uji dirujuk penuh ke buku laboratorium metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok definisi indikator DBTT sebelum beralih ke perbandingan Charpy dan Izod di Bab 5. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perbandingan Uji Charpy V-Notch dan Izod pada Tingkat Konsep Desain</h2></summary>
<p><strong>Catatan:</strong> Membedakan geometri tumpuan, posisi takik, dan alasan mengapa hanya Charpy yang praktis untuk pengujian suhu rendah logam.</p>
  <details>
  <summary><h3>A. Geometri Spesimen Standar Charpy Tipe A menurut ASTM E23</h3></summary>
  <p><strong>Catatan:</strong> Merangkum dimensi nominal dan toleransi penting spesimen Charpy V-notch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dimensi baku spesimen Charpy dan mengidentifikasi pengaruh penyimpangan takik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ukuran batang persegi 10 x 10 x 55 mm.</li>
    <li>Takik V bersudut 45 derajat, kedalaman 2 mm (ligamen 8 mm), jari-jari akar 0,25 mm.</li>
    <li>Tumpuan dua titik (three-point bending) dengan bentang 40 mm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ligamen: sisa tebal penampang tepat di bawah akar takik (8,00 +- 0,025 mm pada ASTM E23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas penampang patah standar A_net = 10 * 8 = 80 mm^2. Setiap penyimpangan jari-jari akar takik mengubah faktor konsentrasi tegangan lokal secara signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen Charpy V-notch memiliki ketelitian jari-jari akar 0,25 +- 0,025 mm. Bila takik salah bubut terlalu tumpul menjadi 0,50 mm, energi serap terukur bisa melambung tinggi secara semu sehingga menyamarkan sifat getas material! Latihan: berapa bentang tumpuan (anvil span) standar Charpy? (kunci: 40,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Prosedur verifikasi dan kalibrasi mesin berada di Buku 53 (Laboratorium Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan langsung terhadap spesimen Izod pada Subbab 5B. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Tumpuan dan Arah Pukul antara Charpy dan Izod</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan balok tumpuan sederhana (Charpy) dengan balok kantilever terjepit (Izod).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kedua metode uji berdasarkan orientasi takik dan cara penjepitan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Charpy: posisi horizontal, takik membelakangi pemukul (sisi tarik saat lentur).</li>
    <li>Izod: posisi vertikal terjepit ragum, takik menghadap pemukul (pukul 22 mm di atas takik).</li>
    <li>Konsekuensi kecepatan perpindahan spesimen dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Izod logam (ASTM E23 Tipe D): spesimen dijepit vertikal pada ragum tetap sehingga sulit didinginkan tanpa pemanasan balik oleh ragum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode Charpy V-notch untuk seluruh evaluasi DBTT suhu rendah logam; gunakan Izod terutama untuk perbandingan suhu ruang atau standar polimer (ASTM D256).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji Charpy suhu -78 derajat C (dry ice bath), spesimen dipindah dengan penjepit dingin dan dipukul dalam waktu kurang dari 5 detik. Pada ragum Izod, penjepitan manual akan memanaskan spesimen belasan derajat sebelum pemukul dilepas! Latihan: di sisi mana takik diletakkan pada pengujian Charpy? (kunci: sisi berlawanan dengan titik pukul hammer).</p>
  <h4>Batas Cakupan</h4><p>Standar polimer (ASTM D256, ISO 179) memiliki satuan energi per lebar (J/m), berbeda dari logam (J total).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pemilihan alat uji dengan syarat suhu layanan rendah di Bab 11. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung angka energi Izod (J/m atau J) dengan angka energi Charpy V-notch (J) tanpa memperhatikan perbedaan geometri dan ragum.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Takik V (CVN) vs Takik U (Charpy U-Notch)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa standar Eropa modern dan ASME menghindari takik U untuk evaluasi risiko patah getas kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa takik V memberi angka lebih konservatif daripada takik U.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jari-jari akar takik V = 0,25 mm vs takik U = 1,0 mm.</li>
    <li>Energi patah takik U didominasi energi inisiasi retak.</li>
    <li>Bahaya salah baca sertifikat lama yang memakai satuan KCU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>KV / CVN: Charpy V-notch; KU / KCU: Charpy U-notch (umumnya dalam J/cm^2 pada standar Eropa lama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengonversi KV dan KU dengan satu faktor tunggal tetap karena rasio keduanya sangat bergantung pada suhu dan keuletan baja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu baja karbon yang sama pada suhu 0 derajat C dapat mencatat KCU = 85 J/cm^2 (tampak sangat tangguh) sementara KV hanya 22 J (gagal syarat 27 J!). Latihan: mengapa takik V lebih tajam? (kunci: jari-jari akar 0,25 mm menciptakan konsentrasi tegangan jauh lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Uji takik U hanya dipakai pada kontrak spesifik lama atau komponen tertentu yang masih merujuk ISO/EN khusus.</p>
  <h4>Keterkaitan</h4><p>Mempertegas ketajaman takik yang dilanjutkan pada Bab 8. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Jari-Jari Ujung Pemukul (Striker 8 mm ASTM vs 2 mm ISO)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sumber selisih pembacaan hingga 10% antar laboratorium AS dan Eropa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa catatan jari-jari striker pada laporan pengujian ketika nilai mendekati batas spesifikasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Striker standar ASTM E23: R = 8 mm.</li>
    <li>Striker standar ISO 148-1: R = 2 mm.</li>
    <li>Selisih kecil di bawah 100 J namun dapat mencapai ~10% pada baja sangat tangguh (> 200 J).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Striker: ujung pisau pemukul bandul impak yang menghantam punggung spesimen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib cantumkan standar uji (ASTM E23 atau ISO 148-1) dan ukuran striker saat membandingkan data dua pemasok berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja sangat tangguh tercatat 220 J dengan striker 8 mm (ASTM) tetapi sekitar 200 J dengan striker 2 mm (ISO), selisih 9,1%. Pada nilai rendah dekat transisi (20 hingga 30 J), perbedaan kedua striker jauh lebih kecil. Latihan: standar mana yang menggunakan rentang kecepatan impak lebih ketat (5,0 hingga 5,5 m/s)? (kunci: ISO 148-1).</p>
  <h4>Batas Cakupan</h4><p>Prosedur verifikasi tak langsung dengan spesimen NIST/IRMM dirujuk ke Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketertelusuran data sebelum digunakan pada evaluasi ASME/EN Bab 11. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Batas Atas Kapasitas Bandul dan Waktu Transfer Spesimen Dingin</h3></summary>
  <p><strong>Catatan:</strong> Dua kontrol mutu utama agar angka uji Charpy yang masuk ke perancang benar-benar sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring laporan uji yang melanggar batas 80% kapasitas mesin atau batas 5 detik transfer.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Batas atas energi serap maksimum = 80% kapasitas bandul (menghindari perlambatan berlebih).</li>
    <li>Batas bawah resolusi alat (minimal 25x resolusi tampilan).</li>
    <li>Aturan transfer suhu bath ke landasan dalam <= 5 detik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pendulum capacity (J): energi potensial maksimum bandul (misal 300 J atau 400 J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi laporan: pastikan 25*resolusi <= KV <= 0,80*E_kapasitas dan suhu media pendingin (dry ice, alkohol, nitrogen cair) tercatat jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin impak berkapasitas 300 J hanya sah membaca hingga 240 J. Jika sebuah baja tahan karat menyerap 265 J (> 240 J), uji wajib diulang pada mesin berkapasitas minimal 400 J atau lebih tinggi. Latihan: berapa batas atas sah untuk mesin berkapasitas 150 J? (kunci: 120 J).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validitas data desain; kalibrasi fisik mesin ada di buku laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok dasar uji impak dan beralih ke pengaruh penebalan (Bab 6). <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengaruh Keadaan Tegangan Tiga Sumbu dan Efek Penebalan Pelat</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa pelat baja tebal jauh lebih mudah mengalami patah getas dibanding pelat tipis dari material yang persis sama.</p>
  <details>
  <summary><h3>A. Transisi Tegangan Bidang (Plane Stress) ke Regangan Bidang (Plane Strain)</h3></summary>
  <p><strong>Catatan:</strong> Peran ketebalan B dalam menghambat kontraksi Poisson di depan ujung retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kondisi tegangan di pelat tipis (bibir geser) dengan di inti pelat tebal (pembelahan datar).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada pelat tipis, arah tebal bebas berkontraksi (sigma_z = 0).</li>
    <li>Pada pelat tebal, inti logam terkekang sehingga timbul tegangan tarik sigma_z positif.</li>
    <li>Kenaikan tegangan hidrostatik yang menaikkan risiko patah pembelahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Plane strain: regangan arah tebal epsilon_z ≈ 0 sehingga sigma_z = nu*(sigma_x + sigma_y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada baja dengan rasio Poisson nu = 0,30, bila inti pelat terkekang sempurna, sigma_z = 0,30*(sigma_x + sigma_y).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di depan ujung takik pada pelat tebal, sigma_x = 400 MPa dan sigma_y = 500 MPa. Dengan nu = 0,30, timbul tegangan kekang ketiga sigma_z = 0,30*(400+500) = 270 MPa! Latihan: berapa sigma_z jika pelat sangat tipis (plane stress)? (kunci: 0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Penurunan batas tebal kuantitatif K_Ic dirujuk ke Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan fisis mengapa kurva pengecualian ASME UCS-66 turun tajam seiring tebal pelat. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Efek Triaksialitas terhadap Pengurangan Tegangan Geser Efektif (von Mises)</h3></summary>
  <p><strong>Catatan:</strong> Bukti aljabar mengapa tegangan tarik ketiga menaikkan tegangan normal puncak tanpa memicu luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor triaksialitas T_f dan tegangan ekivalen von Mises.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan rata-rata hidrostatik sigma_h = (sigma_1 + sigma_2 + sigma_3)/3.</li>
    <li>Ketergantungan luluh logam hanya pada tegangan deviatorik (selisih antar sigma).</li>
    <li>Bagaimana inti pelat mencapai sigma_f sebelum sempat meluluh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor triaksialitas eta_tri = sigma_h / sigma_vm (-); semakin tinggi eta_tri, semakin rentan patah getas.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_vm = sqrt( 0,5*[ (s1-s2)^2 + (s2-s3)^2 + (s3-s1)^2 ] ); sigma_h = (s1+s2+s3)/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan dua keadaan pada sigma_1 = 500 MPa. Tarik murni (500, 0, 0): sigma_vm = 500 MPa, sigma_h = 166,7 MPa, eta_tri = 0,333. Triaksial (500, 350, 250): sigma_vm = 217,9 MPa (hampir separuh!), tetapi sigma_h = 366,7 MPa dan eta_tri = 1,682! Latihan: kondisi mana yang lebih mudah meluluh liat? (kunci: tarik murni).</p>
  <h4>Batas Cakupan</h4><p>Diterapkan pada evaluasi kualitatif dan semi-kuantitatif ketebalan struktur.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan teori von Mises Buku 38 langsung ke fenomena patah getas Buku 44. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran DBTT akibat Peningkatan Ketebalan Pelat (Rule of Thumb & Standar)</h3></summary>
  <p><strong>Catatan:</strong> Seberapa besar suhu transisi bergeser naik saat tebal pelat meningkat dari 10 mm ke 50 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir bahaya ekstrapolasi hasil Charpy 10 mm ke struktur pelat tebal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ketebalan standar Charpy hanya 10 mm.</li>
    <li>Pelat 50 mm mengalami constraint lebih tinggi dan pendinginan las lebih cepat.</li>
    <li>Kurva ASME UCS-66 yang mewajibkan suhu layan jauh lebih hangat untuk pelat tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Governing thickness t_g (mm): ketebalan pengatur evaluasi MDMT pada sambungan las atau pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengasumsikan bahwa lulus Charpy 10 mm pada 0 derajat C menjamin pelat tebal 60 mm bebas patah getas pada 0 derajat C tanpa cek kode desain (Bab 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kurva B ASME UCS-66, pelat baja karbon tebal 10 mm mungkin dikecualikan dari uji impak hingga suhu sekitar -29 derajat C, tetapi saat tebal naik menjadi 50 mm, suhu pengecualian bergeser hangat ke sekitar +15 derajat C (selisih > 40 derajat C!). Latihan: mengapa pelat tebal punya risiko ganda? (kunci: efek triaksialitas mekanis dan laju pendinginan metalurgi/butir lebih kasar).</p>
  <h4>Batas Cakupan</h4><p>Angka eksak pengecualian wajib dibaca langsung dari tabel/kurva UCS-66 edisi terbaru.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 6 ke aturan praktis MDMT Bab 11 dan Bab 12. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Desain Multi-Lapis (Layered Wall) sebagai Solusi Penurunan Ketebalan Efektif</h3></summary>
  <p><strong>Catatan:</strong> Cara industri mengurangi risiko patah getas pada bejana tekan berdinding sangat tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan ketangguhan dari konsep dinding berlapis tipis dibanding satu pelat sangat tebal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengganti 1 pelat 80 mm dengan 4 lapisan pelat 20 mm.</li>
    <li>Setiap lapisan bekerja lebih dekat ke kondisi plane stress.</li>
    <li>Pengurangan laju penyebaran retak dari satu lapis ke lapis berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi dinding berlapis: lapisan pelat tipis terikat mekanis/terlas terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila satu lapisan tipis mengalami retak, energi tidak langsung memicu pembelahan menembus seluruh ketebalan dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding bejana 80 mm dibuat dari 4 lapis pelat 20 mm. Ketebalan pengatur lokal turun 75% dari 80 mm ke 20 mm, meningkatkan ketangguhan intrinsik sekaligus memudahkan pengendalian ukuran butir saat pengerolan pabrik. Latihan: sebutkan satu kekurangan utama konstruksi berlapis (kunci: proses manufaktur dan inspeksi celah antar lapis lebih rumit).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan konstruksi berlapis tunduk pada kode ASME Section VIII Div. 1 Part ULW.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan opsi desain alternatif bila material tebal tak mencukupi. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Batas Ekstrapolasi Uji Spesimen Kecil untuk Struktur Masif</h3></summary>
  <p><strong>Catatan:</strong> Kapan uji Charpy 10 mm harus didampingi uji CTOD, Drop-Weight Pellini, atau K_Ic.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali situasi ketika uji impak kecil sudah tidak memadai.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konstruksi jembatan, anjungan lepas pantai, dan bejana reaktor tebal (> 50 mm).</li>
    <li>Pemanfaatan uji Drop-Weight NDT (ASTM E208) untuk menentukan nil-ductility temperature.</li>
    <li>Pengenalan CTOD dan mekanika retakan Buku 46.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>NDTT: Nil-Ductility Transition Temperature; CTOD: Crack Tip Opening Displacement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tebal kritis > 50 mm pada struktur katastropik, tambahkan syarat uji ketangguhan patah mekanika retak (K_Ic atau CTOD) sesuai rekomendasi kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiang pancang anjungan lepas pantai berketebalan dinding 65 mm tidak cukup hanya mengandalkan uji Charpy 10 mm; standar DNV/API mewajibkan uji CTOD pada zona HAZ las pada suhu layanan terendah. Latihan: pada buku mana rumus K_Ic dan CTOD dibahas rinci? (kunci: Buku 46).</p>
  <h4>Batas Cakupan</h4><p>Detail pelaksanaan uji E208 dan CTOD berada di luar cakupan Buku 44.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas dengan Buku 46 (mekanika patahan). <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Efek Laju Regangan Tinggi dan Beban Kejut terhadap Pergeseran DBTT</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana kenaikan kecepatan pembebanan dari statik ke impak menggeser suhu transisi baja ke arah lebih hangat.</p>
  <details>
  <summary><h3>A. Perbedaan Uji Tarik Lambat (Statik) vs Uji Impak Cepat (Dinamik)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sebuah baja bisa terasa sangat liat saat ditarik perlahan tetapi patah getas saat dipukul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan orde laju regangan statik, gempa/kendaraan, dan impak Charpy.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Laju regangan uji tarik standar: ~10^-4 hingga 10^-3 s^-1.</li>
    <li>Laju regangan beban kejut/gempa: ~10^-1 hingga 10^1 s^-1.</li>
    <li>Laju regangan impak Charpy/ledakan: ~10^2 hingga 10^3 s^-1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>epsilon_dot (s^-1): laju regangan terhadap waktu (d_epsilon / dt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin tinggi epsilon_dot, waktu tersedia bagi dislokasi untuk bergerak melalui aktivasi termal semakin singkat sehingga sigma_y melonjak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rasio laju regangan antara uji impak Charpy (~500 s^-1) dan uji tarik standar (~0,001 s^-1) adalah 500.000 kali lipat (lebih dari lima orde besaran!). Latihan: jika baja jembatan mengalami beban truk melintas cepat (1 s^-1), posisinya lebih dekat ke uji statik atau impak? (kunci: di antara keduanya, sekitar 3 orde di atas statik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi pergeseran DBTT untuk desain.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali mekanisme aktivasi termal BCC Bab 2A. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Pergeseran Suhu Barsom-Rolfe akibat Laju Regangan</h3></summary>
  <p><strong>Catatan:</strong> Estimasi kuantitatif seberapa besar pergeseran suhu antara kurva K_Ic statik dan K_Id dinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran pergeseran suhu transisi Delta_T_shift dari nilai kuat luluh Sy.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus empiris Barsom-Rolfe untuk baja struktural.</li>
    <li>Mengapa baja ber-Sy rendah mengalami pergeseran suhu jauh lebih besar daripada baja ber-Sy tinggi.</li>
    <li>Contoh penerapan untuk merancang jembatan vs pelat tekan statik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_shift (derajat C): pergeseran suhu transisi antara pembebanan statik lambat dan dinamik impak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi Barsom-Rolfe (SI): Delta_T_shift (derajat C) ≈ 119 - 0,12 * Sy (dengan Sy dalam MPa, valid sekitar 250 <= Sy <= 965 MPa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural A36 (Sy = 250 MPa) memiliki pergeseran suhu statik-dinamik Delta_T_shift ≈ 119 - 0,12*250 = 89 derajat C! Artinya uji Charpy sangat konservatif terhadap beban statik murni. Bandingkan dengan baja kekuatan tinggi Sy = 700 MPa: Delta_T_shift ≈ 119 - 0,12*700 = 35 derajat C. Latihan: hitung Delta_T_shift untuk baja Sy = 355 MPa (kunci: 76,4 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Persamaan empiris ini hanya berlaku untuk baja karbon dan paduan rendah struktural, bukan baja tahan karat austenitik.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konversi data Charpy menuju K_Ic pada Bab 17. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Uji Impak Memberi Batas Keamanan Konservatif bagi Beban Statik</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan rekayasa mengapa jembatan dan tangki berbeban lambat tetap diuji dengan palu impak cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan filosofi konservatisme uji Charpy.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Margin bawaan akibat laju regangan Charpy jauh di atas beban layan normal.</li>
    <li>Fungsi sebagai jaring pengaman terhadap kejadian kejut tak terduga (tabrakan, gempa, water hammer).</li>
    <li>Batas agar perancang tidak menjadi terlena.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Water hammer: lonjakan tekanan kejut dalam pipa akibat penutupan katup mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengurangi persyaratan ketangguhan Charpy hanya karena beban normal bersifat statik apabila ada potensi beban kejut sesaat selama umur layanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki penyimpanan air panas statik tetap diuji impak karena bisa mengalami gempa atau guncangan pondasi saat suhu lingkungan turun drastis. Latihan: sebutkan satu kejadian kejut tak terduga pada sistem perpipaan industri (kunci: water hammer).</p>
  <h4>Batas Cakupan</h4><p>Untuk analisis dinamik gelombang impak penuh, gunakan simulasi eksplisit FEA.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke faktor bahaya ketiga: ketajaman takik di Bab 8. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Beban Impak Berulang vs Patah Getas Seketika</h3></summary>
  <p><strong>Catatan:</strong> Membedakan domain kegagalan satu pukulan (Buku 44) dengan kelelahan impak jutaan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas cakupan ke buku seri lainnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Patah getas terjadi pada satu kejadian beban puncak di bawah DBTT.</li>
    <li>Kelelahan beramplitudo siklik di atas DBTT dianalisis lewat Buku 42 dan 43.</li>
    <li>Bahaya retak lelah awal yang memicu patah getas saat suhu mendadak turun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Interaksi lelah-getas: retak mikro yang tumbuh perlahan selama musim panas lalu memicu patah getas seketika pada malam musim dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah komponen siklik yang berada di luar ruangan juga memenuhi syarat ketangguhan impak pada suhu musim dingin terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: crane pelabuhan memikul siklus lelah sepanjang tahun. Retak mikro 3 mm di lasan tidak berbahaya saat suhu +30 derajat C, namun ketika terjadi badai dingin -10 derajat C retak itu langsung patah getas dalam satu angkatan beban! Latihan: mengapa kedua buku (43 dan 44) saling melengkapi? (kunci: Buku 43 mencegah pertumbuhan retak lelah, Buku 44 mencegah patah cepat saat retak hadir di suhu dingin).</p>
  <h4>Batas Cakupan</h4><p>Pengujian kelelahan impak khusus berada di luar cakupan Buku 44.</p>
  <h4>Keterkaitan</h4><p>Menjaga koneksi konseptual ke Buku 43. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Peredaman Beban Kejut dalam Desain Struktur Dingin</h3></summary>
  <p><strong>Catatan:</strong> Cara menurunkan laju regangan efektif melalui fitur geometri dan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengusulkan langkah pengurangan kejut guna menjaga keamanan komponen suhu rendah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penggunaan bumper elastomer atau pegas peredam pada pengait derek dingin.</li>
    <li>Pengaturan waktu buka-tutup katup pipa untuk meredam water hammer.</li>
    <li>Pemilihan baja tahan impak tinggi untuk komponen yang tak dapat diredam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu henti impak Delta_t (s): semakin panjang Delta_t, semakin kecil gaya puncak F ≈ m*v / Delta_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbesar Delta_t kontak untuk memangkas gaya puncak dan laju regangan secara serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: massa 200 kg bergerak 2 m/s (momentum 400 kg.m/s) berhenti pada baja keras dalam 0,002 detik -> gaya puncak sekitar 200 kN. Jika diberi bantalan karet yang memperpanjang waktu henti menjadi 0,020 detik, gaya puncak anjlok ke 20 kN (-90%!). Latihan: bagaimana dampaknya terhadap laju regangan? (kunci: turun sekitar satu orde besaran).</p>
  <h4>Batas Cakupan</h4><p>Pastikan elastomer tidak mengeras dan kehilangan sifat peredam pada suhu dingin (periksa suhu transisi gelas Tg).</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi mitigasi desain pada Bab 14 dan Bab 20. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Takik Tajam dan Orientasi Pengerolan Pelat (L-T vs T-L)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana ketajaman cacat dan arah serat inklusi pelat mempengaruhi angka energi serap Charpy.</p>
  <details>
  <summary><h3>A. Sensitivitas Jari-Jari Akar Takik terhadap Energi Serap</h3></summary>
  <p><strong>Catatan:</strong> Mengapa goresan tajam lasan jauh lebih berbahaya daripada radius fillet halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kenaikan DBTT seiring mengecilnya jari-jari akar takik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Takik tumpul membolehkan zona plastis lebar sebelum patah.</li>
    <li>Takik tajam (retak las atau undercut) menaikkan tegangan puncak lokal drastis.</li>
    <li>Korelasi langsung dengan kebutuhan kontrol mutu las.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>r_t (mm): jari-jari akar takik; retak alami dianggap memiliki r_t mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hilangkan seluruh takik tajam (undercut, lack of fusion, goresan busur las) pada komponen konstruksi suhu rendah melalui standar NDT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian baja karbon pada suhu ruang dapat menghasilkan 140 J dengan spesimen takik tumpul (R = 2 mm), turun menjadi 45 J pada takik V (R = 0,25 mm), dan jatuh di bawah 15 J bila ada retak fatigue tajam di depan akar takik. Latihan: jenis takik mana yang paling mendekati kondisi retak nyata di struktur? (kunci: takik tajam/pre-crack).</p>
  <h4>Batas Cakupan</h4><p>Analisis konsentrasi tegangan elastis Kt dirujuk penuh ke Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri takik Buku 39 dengan risiko getas Buku 44. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Anisotropi Pelat Pengerolan: Orientasi L-T vs T-L menurut ASTM E23</h3></summary>
  <p><strong>Catatan:</strong> Mengapa spesimen memanjang arah rol (L-T) bisa dua kali lebih tangguh daripada melintang (T-L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode orientasi dua huruf ASTM E23/E399 pada sertifikat uji material.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Huruf pertama: arah sumbu panjang spesimen terhadap arah pengerolan.</li>
    <li>Huruf kedua: arah perambatan retak.</li>
    <li>Pola inklusi MnS pipih memanjang sejajar arah rol (L).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>L (Longitudinal/rolling), T (Transverse), S (Short-transverse/ketebalan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat retak merambat sejajar inklusi (orientasi T-L), energi serap jauh lebih rendah daripada saat retak memotong tegak lurus inklusi (orientasi L-T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja karbon diuji pada suhu -20 derajat C menghasilkan energi L-T = 92 J, sedangkan T-L hanya 44 J (rasio 0,48, kurang dari separuh!). Jika komponen memikul tegangan tarik melintang arah rol, memakai nilai L-T sangat berbahaya! Latihan: orientasi manakah yang paling lemah pada pelat tebal? (kunci: arah ketebalan S atau T-S/S-L).</p>
  <h4>Batas Cakupan</h4><p>Baja dengan kontrol inklusi kalsium dan kandungan sulfur ultra-rendah (< 0,005%) mampu memperkecil selisih L-T dan T-L.</p>
  <h4>Keterkaitan</h4><p>Berperan krusial dalam spesifikasi tangki dan pipa di Bab 14. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka energi impak arah memanjang (L-T) untuk menjamin keamanan sambungan yang justru terbebani tarik arah melintang (T-L).</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Delaminasi dan Sobekan Lamelar pada Arah Ketebalan (Z-Direction)</h3></summary>
  <p><strong>Catatan:</strong> Risiko sambungan T-joint las ketika tegangan tarik menarik ketebalan pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kebutuhan baja Z-grade (Z25/Z35) pada konstruksi kritis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemipihan inklusi sulfida sejajar permukaan pelat saat pengerolan panas.</li>
    <li>Pola sobekan bertingkat (lamellar tearing) di bawah las fillet tebal.</li>
    <li>Syarat uji tarik arah Z (reduksi luas >= 25% atau 35%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Z-grade (Z15, Z25, Z35): jaminan minimum reduksi luas arah ketebalan pelat sesuai EN 10164.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan baja ber-kadar sulfur rendah dan bersertifikat Z25/Z35 untuk sambungan silang dan T-joint pelat tebal bertegangan tarik tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sambungan pelat flens 45 mm yang ditarik tegak lurus permukaan mengalami robekan lamelar pada beban 60% kuat luluh nominal akibat inklusi MnS tinggi (0,035% S). Pergantian ke baja bersih (0,003% S, Z35) menghilangkan kegagalan. Latihan: kode huruf apa yang dipakai untuk arah tebal pada ASTM E23? (kunci: S, short-transverse).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran rinci kelayakan sambungan las dibahas dalam kode AWS D1.1 / EN 1993-1-10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman anisotropi Subbab 8B. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Lokasi Pengambilan Spesimen: Permukaan vs Seperempat Tebal vs Inti</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sampel uji dari dekat permukaan pelat tebal memberi hasil lebih baik daripada bagian inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa lokasi pemotongan kupon uji pada sertifikat material pelat tebal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Laju pendinginan lebih cepat di dekat permukaan menghasilkan butir lebih halus.</li>
    <li>Segregasi kimia cenderung berkumpul di garis tengah (mid-thickness).</li>
    <li>Standar pengambilan kupon uji pada posisi 1/4 tebal (t/4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Posisi t/4: jarak seperempat ketebalan dari permukaan atas pelat sebagai standar representatif sifat rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan laporan uji impak untuk pelat tebal >= 25 mm mencantumkan lokasi sampel uji sesuai standar (t/4), bukan hanya kulit permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat baja 60 mm, energi serap di permukaan mencapai 110 J, pada t/4 sebesar 68 J, dan di inti tengah hanya 34 J. Evaluasi desain yang mengambil angka permukaan terlalu optimis sebesar 62%! Latihan: di kedalaman mana kupon t/4 diambil pada pelat 40 mm? (kunci: 10 mm dari permukaan).</p>
  <h4>Batas Cakupan</h4><p>Khusus pelat tebal hasil pengerolan atau normalizing.</p>
  <h4>Keterkaitan</h4><p>Menjadi cek kualitas sebelum analisis Bab 11. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
  <details>
  <summary><h3>E. Takik Buatan akibat Kesalahan Perakitan: Arc Strike dan Stamping Keras</h3></summary>
  <p><strong>Catatan:</strong> Mencegah timbulnya pemicu patah getas di lapangan setelah pelat lulus uji pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan larangan arc strike dan stempel baja tajam ke dalam prosedur kerja lapangan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Arc strike menciptakan bintik martensit keras rapuh berretak mikro.</li>
    <li>Stamping nomor identifikasi keras pada area bertegangan tinggi.</li>
    <li>Solusi: gunakan spidol cat khusus atau stempel bulat tegangan rendah (low-stress stamp).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arc strike: goresan nyala busur listrik las liar di luar jalur sambungan utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika arc strike tak sengaja terjadi pada konstruksi suhu rendah, wajib digerinda halus hingga hilang zona keras lalu diperiksa dengan MPI/DPI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah kapal mengalami retak patah getas besar yang bermula dari satu arc strike kecil sedalam kurang dari 1 mm pada pelat lambung yang berada di bawah DBTT. Latihan: mengapa arc strike sangat rapuh? (kunci: pendinginan mendadak oleh massa pelat dingin menghasilkan martensit tak ditemper yang keras dan getas).</p>
  <h4>Batas Cakupan</h4><p>Prosedur perbaikan las mengikuti WPS/PQR standar proyek.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok faktor penggeser DBTT dan beralih ke metalurgi komposisi pada Bab 9. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengaruh Komposisi Kimia dan Rumus Empiris Pickering-Gladman</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana karbon, mangan, silikon, nitrogen bebas, dan fosfor menggeser suhu transisi baja feritik-perlitik.</p>
  <details>
  <summary><h3>A. Persamaan Empiris Pickering-Gladman untuk Memprediksi DBTT</h3></summary>
  <p><strong>Catatan:</strong> Rumus klasik metalurgi yang memisahkan kontribusi tiap unsur kimia dan ukuran butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran suhu transisi ITT dari komposisi kimia dan ukuran butir baja.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Suku silikon (+44*Si) dan nitrogen bebas (+700*sqrt(N_f)).</li>
    <li>Suku perlit/karbon (+2,2*P).</li>
    <li>Suku penghalus butir (-11,5*d^(-1/2)) sebagai satu-satunya penurun DBTT!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ITT (derajat C): Impact Transition Temperature; Si, N_f (% massa): silikon dan nitrogen bebas; P (%): fraksi perlit; d (mm): diameter butir ferit rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>ITT = -19 + 44*Si + 700*sqrt(N_f) + 2,2*P - 11,5*d^(-1/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon-mangan dengan Si = 0,30%, N_f = 0,002%, P = 20%, dan d = 0,020 mm (d^(-1/2) = 7,07 mm^(-1/2)). Suku: -19 + 13,2 + 31,3 + 44,0 - 81,3 = -11,8 derajat C. Latihan: hitung penurunan ITT jika N_f diikat habis oleh aluminium (N_f = 0) (kunci: turun 31,3 derajat C menjadi -43,1 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk baja feritik-perlitik karbon-mangan; jangan dipakai untuk baja austenitik atau martensit.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuantitatif bagi pengaruh ukuran butir Bab 10. <strong>Sumber:</strong> Pickering & Gladman (1963), Metallurgical Developments in Carbon Steels, ISI Special Report 81, hlm. 10-20.</p>
  </details>
  <details>
  <summary><h3>B. Peran Karbon (C) dan Mangan (Mn): Mengapa Rasio Mn/C Penting</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menaikkan karbon untuk mengejar kekuatan justru merusak ketangguhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio Mn/C sebagai indikator kasar ketahanan getas baja struktur.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Karbon tinggi menaikkan porsi perlit yang rapuh.</li>
    <li>Mangan menghaluskan butir dan mengurangi efek negatif karbon.</li>
    <li>Rekomendasi historis pasca-Liberty ship: rasio Mn/C >= 3 hingga 5 untuk konstruksi dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio Mn/C: perbandingan persentase massa mangan terhadap karbon pada komposisi kimia baja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio Mn/C dari MTC. Untuk aplikasi suhu rendah, utamakan baja rendah karbon (C <= 0,18%) dengan mangan memadai agar Mn/C >= 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktur lama (C = 0,25%, Mn = 0,45%) hanya memiliki rasio Mn/C = 1,80 (sangat buruk untuk suhu dingin). Baja modern S355J2 (C = 0,16%, Mn = 1,35%) memiliki rasio Mn/C = 8,44 (sangat baik!). Latihan: jika C = 0,20%, berapa Mn minimum agar rasio Mn/C = 4,0? (kunci: 0,80%).</p>
  <h4>Batas Cakupan</h4><p>Rasio Mn/C harus tetap diimbangi kontrol kemampuan las (CEV = carbon equivalent value).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke studi kasus kapal Liberty pada Bab 20. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Deoksidasi Aluminium (Killed Steel) dan Pengikatan Nitrogen Bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja rimmed bergelembung gagal pada suhu dingin sedangkan fully-killed steel tahan banting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami perbedaan rimmed steel, semi-killed, dan fully-killed fine grain steel.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aluminium mengikat nitrogen bebas menjadi endapan halus AlN.</li>
    <li>AlN sekaligus mencegah pertumbuhan butir saat pemanasan austenit.</li>
    <li>Hilangnya suku +700*sqrt(N_f) dalam persamaan Pickering-Gladman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Al-killed steel: baja yang dideoksidasi dengan aluminium (umumnya Al >= 0,020% pada MTC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk seluruh konstruksi dingin dan bejana tekan berisiko getas, wajib mensyaratkan baja fine-grain killed steel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keberadaan nitrogen bebas hanya 0,004% (40 ppm) menaikkan ITT sebesar 700*sqrt(0,004) = 44,3 derajat C! Penambahan aluminium secukupnya mengikat N_f mendekati nol. Latihan: mengapa rimmed steel tidak direkomendasikan untuk jembatan suhu dingin? (kunci: mengandung nitrogen bebas tinggi dan segregasi pengotor parah).</p>
  <h4>Batas Cakupan</h4><p>Bila baja tidak mengandung cukup Al, mikro-paduan Ti atau Nb dapat menjalankan fungsi pengikat serupa.</p>
  <h4>Keterkaitan</h4><p>Menjembatani komposisi kimia dengan penuaan regangan pada Bab 16. <strong>Sumber:</strong> Pickering & Gladman (1963), Metallurgical Developments in Carbon Steels, ISI Special Report 81, hlm. 10-20.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Nikel (Ni) dalam Menurunkan DBTT untuk Layanan Sangat Dingin</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana penambahan 2,25%, 3,5%, atau 9% Ni membuka jalan hingga suhu kriogenik LNG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kelas baja nikel terhadap rentang suhu layanan minimumnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja 2,25% Ni hingga sekitar -60 derajat C (ASTM A203 Gr. A/B).</li>
    <li>Baja 3,5% Ni hingga sekitar -101 derajat C (ASTM A203 Gr. D/E).</li>
    <li>Baja 9% Ni hingga -196 derajat C (ASTM A553 Type I) untuk tangki LNG.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Baja paduan Ni: baja feritik khusus yang nikelnya memudahkan selip dislokasi silang pada suhu sangat rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan baja berkandungan Ni bertingkat ketika suhu desain sudah melewati batas ekonomis baja karbon normalisasi (-46 hingga -50 derajat C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki penyimpanan etilena cair beroperasi pada -104 derajat C. Baja karbon normalisasi (batas sekitar -46 derajat C) akan patah getas. Pilihan ekonomis tepat adalah baja 9% Ni atau baja austenitik 304L, bukan sekadar baja 3,5% Ni. Latihan: sebutkan batas suhu layanan umum baja 3,5% Ni (kunci: sekitar -101 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Pengelasan baja 9% Ni membutuhkan elektroda khusus berbasis paduan nikel.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi pemilihan material Bab 14. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Pengotor Fosfor (P) dan Sulfur (S): Batas Maksimum Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja modern membatasi P <= 0,025% dan S <= 0,015% (bahkan lebih rendah untuk kriogenik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit kolom P dan S pada sertifikat uji material MTC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Fosfor meningkatkan tegangan alir namun memicu kerapuhan batas butir.</li>
    <li>Sulfur membentuk inklusi MnS yang menjatuhkan energi rak atas (USE).</li>
    <li>Target ketat S <= 0,005% pada pelat lepas pantai kualitas tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Inklusi MnS: sulfida mangan memanjang yang menjadi titik nukleasi rongga mikro lebih dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas maksimum P dan S pada MTC terhadap persyaratan standar (misal ASTM A516 atau EN 10025-2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MTC menunjukkan P = 0,012% dan S = 0,004% untuk pelat bejana tekan dingin (jauh di bawah batas 0,025% dan 0,015%), menandakan baja bersih dengan ketangguhan USE tinggi. Latihan: unsur mana yang paling merusak energi rak atas akibat pembentukan inklusi pipih? (kunci: sulfur melalui MnS).</p>
  <h4>Batas Cakupan</h4><p>Batas kimia spesifik harus mengacu pada edisi standar material yang dipesan.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis komposisi kimia dan menuju teknik penghalusan butir Bab 10. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ukuran Butir, Normalisasi, dan Kriteria Cottrell-Petch</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa penghalusan butir adalah satu-satunya mekanisme metalurgi yang menaikkan kekuatan sekaligus menurunkan DBTT.</p>
  <details>
  <summary><h3>A. Persamaan Hall-Petch untuk Kuat Luluh dan Pergeseran Ketangguhan</h3></summary>
  <p><strong>Catatan:</strong> Bukti fisis mengapa batas butir menghambat gerakan dislokasi sekaligus membelokkan retak pembelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kenaikan kuat luluh akibat penghalusan ukuran butir baja.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan sigma_y = sigma_0 + k_y * d^(-1/2).</li>
    <li>Peran batas butir sudut tinggi sebagai penghalang rambat retak pembelahan.</li>
    <li>Mengapa baja berbutir halus jauh lebih unggul dibanding pengerasan fasa perlit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_0 (MPa): tegangan gesek kisi; k_y (MPa.mm^(1/2)): koefisien penguncian batas butir; d (mm): diameter butir rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta_sigma_y = k_y * ( d_baru^(-1/2) - d_lama^(-1/2) ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon memiliki k_y = 20 MPa.mm^(1/2). Bila ukuran butir dihaluskan dari d = 0,040 mm (d^(-1/2) = 5,0) menjadi d = 0,010 mm (d^(-1/2) = 10,0), kuat luluh naik sebesar 20*(10-5) = 100 MPa sekaligus ITT Pickering-Gladman turun sebesar 11,5*(10-5) = 57,5 derajat C! Latihan: hitung penurunan ITT jika d dihaluskan dari 0,020 mm ke 0,010 mm (kunci: turun 33,7 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Valid pada skala butir mikrometer; tidak berlaku pada butir nanokristal di bawah ~20 nm (inverse Hall-Petch).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan suku butir Subbab 9A dengan teori kekuatan luluh. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Nomor Ukuran Butir ASTM (G) dan Konversinya ke Diameter d</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laporan laboratorium metalografi (ASTM G = 5 hingga 10) ke persamaan DBTT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nomor butir ASTM G menjadi perkiraan diameter d dan menilai dampaknya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Definisi n = 2^(G - 1) butir per inci kuadrat pada pembesaran 100x.</li>
    <li>Semakin besar angka G, semakin halus butirnya.</li>
    <li>Rentang target baja struktur dingin: G >= 8.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>G (-): nomor ukuran butir ASTM E112; d ≈ 10^(-(G+3,288)/6,644) (mm) atau hubungan aproksimasi panjang potong rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiap kenaikan G sebesar 1 menurunkan ukuran diameter butir sekitar faktor 1/sqrt(2) ≈ 0,707.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan ukuran butir dari G = 8 (l_bar ≈ 20 mikrometer = 0,020 mm) menjadi G = 10 (l_bar ≈ 10 mikrometer = 0,010 mm) menaikkan d^(-1/2) dari 7,07 menjadi 10,00 mm^(-1/2). Akibatnya ITT turun sekitar 33,7 derajat C! Latihan: apakah baja G = 4 lebih tahan patah getas dibanding G = 9? (kunci: tidak, G = 4 berbutir sangat kasar).</p>
  <h4>Batas Cakupan</h4><p>Penilaian resmi ukuran butir di laboratorium mengikuti ASTM E112.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi persyaratan fine-grain pada Bab 11. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi (Normalizing) vs As-Rolled untuk Pelat Baja Struktur</h3></summary>
  <p><strong>Catatan:</strong> Dampak perlakuan panas pendinginan udara tenang terhadap penurunan DBTT pelat tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan di balik kewajiban normalizing pada pelat bejana tekan ASTM A516 Gr. 70 tebal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Proses pemanasan di atas A_c3 (~900 derajat C) lalu pendinginan udara tenang.</li>
    <li>Rekristalisasi menghasilkan butir ferit-perlit halus dan seragam.</li>
    <li>Pergeseran ke bawah DBTT sebesar 20 hingga 40 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Normalizing (N): perlakuan panas penghalusan butir; TMCP: Thermo-Mechanical Controlled Processing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelat ketebalan > 38 mm pada bejana tekan dingin (ASME A516), wajib pilih kondisi Normalized (N), bukan As-Rolled.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat A516 Gr. 70 tebal 45 mm dalam kondisi As-Rolled dapat memiliki T_27J di sekitar 0 derajat C, namun setelah proses normalizing turun menjadi -35 derajat C (penurunan 35 derajat C!). Latihan: mengapa proses TMCP modern makin populer menggantikan normalizing? (kunci: memberi butir sangat halus dengan karbon rendah sekaligus mampu las lebih baik).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan normalizing dapat menurunkan sedikit kekuatan dibanding quench-and-temper (QT).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengolahan panas ke persyaratan Bab 11 dan Bab 14. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Martensit Temper (QT) vs Ferit-Perlit untuk Ketangguhan Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja quench-and-temper memiliki DBTT paling rendah di kelas kekuatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ketangguhan martensit tak ditemper (sangat getas) vs martensit ditemper (sangat tangguh).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Martensit segar rapuh akibat tegangan internal tinggi.</li>
    <li>Tempering di atas 550 derajat C mengendapkan karbida halus bulat yang menghentikan retak.</li>
    <li>Aplikasi baja HY-80, HY-100, dan ASTM A517 pada kapal selam dan rangka derek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>QT (Quenched and Tempered): pendinginan cepat diikuti pemanasan balik (tempering) terkontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengoperasikan baja QT jika suhu tempering terlalu rendah (atau terkena panas las yang tidak terkontrol melebihi suhu temper).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja paduan yang sama dalam kondisi martensit segar hanya menyerap energi impak < 10 J pada suhu kamar, tetapi setelah tempering pada 600 derajat C energi melonjak menjadi > 90 J dengan DBTT di bawah -50 derajat C. Latihan: apa yang terjadi jika baja QT menerima masukan panas las berlebih? (kunci: pelunakan dan penurunan ketangguhan pada zona HAZ).</p>
  <h4>Batas Cakupan</h4><p>Panduan kualifikasi prosedur las baja QT diatur oleh kode AWS D1.1 / ASME IX.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman struktur mikro sebelum memasuki pembahasan risiko HAZ di Bab 15. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Cottrell-Petch: Transisi Getas dalam Bentuk Neraca Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Pengantar ringkas hubungan antara parameter batas butir k_y dan munculnya patah pembelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan ketidaksamaan Cottrell-Petch secara konseptual.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan perkalian tegangan luluh, tegangan pembelahan, dan ukuran butir.</li>
    <li>Kondisi ketidakstabilan ketika energi batas butir gagal menahan tumbukan kelompok dislokasi.</li>
    <li>Makna praktis: kurangi k_y (pengikatan N_f) dan kecilkan d.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kondisi kritis Cottrell-Petch: (sigma_0*d^(1/2) + k_y) * k_y >= beta * G_s * gamma_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ruas kiri melebihi ruas kanan, retak pembelahan akan melintasi batas butir dan merambat tak terkendali. Menurunkan d (butir halus) atau k_y (mengikat nitrogen bebas) mengembalikan kondisi aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengikatan nitrogen bebas (N_f -> 0) menurunkan k_y sekaligus penghalusan butir menurunkan d^(1/2). Keduanya saling menguatkan dalam menurunkan ruas kiri persamaan sehingga batas patah getas menjauh. Latihan: sebutkan satu faktor mekanis yang menaikkan konstanta geometri beta (kunci: perubahan dari takik/regangan bidang ke tarik murni).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai kerangka teoritis tingkat buku rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok dasar fisika dan metalurgi (Bab 1 hingga Bab 10) sebelum masuk ke kode desain resmi (Bab 11 hingga Bab 20). <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kurva Pengecualian Impak ASME BPVC Section VIII Div. 1 (UCS-66)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cara membaca kurva A, B, C, dan D pada ASME UCS-66 untuk menetapkan apakah bejana tekan wajib menjalani uji impak.</p>
  <details>
  <summary><h3>A. Empat Kurva Material (A, B, C, dan D) pada Gambar UCS-66</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan baja karbon dan paduan rendah berdasarkan ketahanan intrinsik terhadap patah getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan grade baja umum (misal SA-516 Gr. 70) ke kurva UCS-66 yang tepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kurva A: baja karbon tanpa kontrol butir halus (paling berisiko).</li>
    <li>Kurva B: baja karbon umum termasuk SA-516 Gr. 70 as-rolled.</li>
    <li>Kurva C & D: baja killed fine-grain dan baja normalized (paling aman di suhu dingin).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>UCS-66: aturan pengecualian uji impak ASME Section VIII Div. 1; t_g (mm): ketebalan pengatur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kurva material dari catatan Gambar UCS-66, lalu baca suhu pengecualian minimum pada sumbu vertikal sesuai nilai t_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat SA-516 Gr. 70 tanpa normalizing berada pada Kurva B, sedangkan SA-516 Gr. 70 kondisi Normalized berada pada Kurva D (lebih aman sekitar 18 hingga 25 derajat C pada tebal yang sama!). Latihan: kurva mana yang paling rendah batas suhunya tanpa uji impak? (kunci: Kurva D).</p>
  <h4>Batas Cakupan</h4><p>Selalu verifikasi klasifikasi grade aktual terhadap edisi terbaru ASME Section VIII Div. 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perhitungan pengurangan suhu MDMT pada Bab 12. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>B. Pengecualian Tahap Pertama menurut UG-20(f)</h3></summary>
  <p><strong>Catatan:</strong> Lima syarat wajib agar bejana tekan kecil-sedang dibebaskan dari uji impak tanpa membuka kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelima syarat UG-20(f) secara berurutan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Material terbatas pada P-No. 1 Gr. 1 atau 2.</li>
    <li>Ketebalan pengatur <= 13 mm (Kurva A) atau <= 25 mm (Kurva B, C, atau D).</li>
    <li>Uji hidrostatik/pneumatik, rentang suhu -29 hingga +345 derajat C, dan tanpa beban kejut/siklik dominan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P-No. 1: pengelompokan baja karbon pada ASME Section IX.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika salah satu dari lima syarat UG-20(f) tidak terpenuhi, pengecualian gagal dan evaluasi wajib berlanjut ke UCS-66(a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki udara SA-516 Gr. 70 (Kurva B, P-No. 1) tebal 18 mm, suhu desain -20 hingga +100 derajat C, beban statik, diuji hidrostatik. Seluruh syarat UG-20(f) terpenuhi sehingga uji impak dikecualikan. Latihan: bagaimana jika tebal naik menjadi 30 mm? (kunci: gagal UG-20(f), lanjut ke UCS-66).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi bejana tekan berbeban kejut termal/mekanik atau siklik dominan.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang cepat sebelum membaca kurva UCS-66 secara lengkap. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Ketebalan Pengatur (Governing Thickness t_g) pada Sambungan Las</h3></summary>
  <p><strong>Catatan:</strong> Cara memilih nilai ketebalan t_g yang benar untuk butt joint, sudut nosel, dan pelat datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan t_g tanpa kesalahan meremehkan tebal efektif sambungan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk sambungan butt weld: tebal nominal bagian paling tebal yang dilas.</li>
    <li>Untuk pelat tak terlas (misal penutup baut/blind flange): t_g = t_nominal / 4.</li>
    <li>Batas maksimum: sambungan las > 100 mm (4 inci) pada suhu < 50 derajat C wajib uji impak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_g (mm): ketebalan pengatur yang dimasukkan ke sumbu horizontal Tabel/Gambar UCS-66.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi t_g untuk setiap komponen bejana (cangkang, tutup elips, nosel, flens) secara terpisah dan gunakan batas terberat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cangkang bejana tebal 20 mm disambung ke nosel tebal 32 mm dengan butt weld penetrasi penuh. Nilai t_g pada sambungan tersebut adalah 32 mm (bagian tertebal), sedangkan untuk tutup datar tak terlas tebal 40 mm nilai t_g = 40/4 = 10 mm. Latihan: kapan pelat tak terlas tebal > 152 mm (6 inci) wajib uji impak? (kunci: bila MDMT lebih dingin daripada +50 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Detail gambar sambungan sudut/corner joint wajib merujuk langsung ke Gambar UCS-66.3 ASME.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai input absis Bab 11A dan Bab 12A. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>D. Pengecualian Komponen Tipis (<= 2,5 mm) dan Flens Standar</h3></summary>
  <p><strong>Catatan:</strong> Aturan khusus yang meringankan beban pengujian untuk pelat sangat tipis dan flens tempa katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan pengecualian UCS-66(c) dan UCS-66(d) dengan batas suhunya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Material UCS ketebalan <= 2,5 mm bebas uji impak hingga -48 derajat C.</li>
    <li>Flens baja feritik standar ASME B16.5 dan B16.47 bebas uji impak hingga -29 derajat C.</li>
    <li>Pengecualian untuk baja berkekuatan tinggi SMYS > 450 MPa tetap wajib uji impak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>SMYS (MPa): Specified Minimum Yield Strength; ASME B16.5: standar flens pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah komponen memenuhi spesifikasi katalog dan apakah suhu layan tidak melampaui batas bawah pengecualian (-29 atau -48 derajat C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: flens leher las ASME B16.5 dari baja SA-105 dioperasikan pada MDMT -25 derajat C -> dikecualikan dari uji impak. Jika MDMT turun ke -40 derajat C -> pengecualian batal dan material harus diuji impak (atau diganti SA-350 LF2). Latihan: batas bawah suhu pengecualian material tipis 2,0 mm adalah? (kunci: -48 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Flens desain khusus (non-standar B16.5) tidak menerima pengecualian otomatis ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta pengecualian pada bejana tekan. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Pendekatan ASME UCS-66 dengan Eurocode 3 (EN 1993-1-10)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani pembaca yang bekerja di proyek migas AS (ASME) dan proyek struktur baja Eropa (Eurocode).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kesamaan konsep antara MDMT ASME dan tabel tebal maksimum Eurocode 3.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kedua standar memetakan tebal pelat, tingkat tegangan, dan suhu layanan minimum.</li>
    <li>Eurocode memakai tingkat tegangan 0,25*fy, 0,50*fy, dan 0,75*fy (mirip rasio koinsiden ASME).</li>
    <li>Kewajiban konsistensi: dilarang mencampur kurva ASME dan tabel EN dalam satu kalkulasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_Ed (derajat C): suhu referensi minimum Eurocode 3; sigma_Ed (MPa): tegangan desain terfaktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kode proyek sejak awal dokumen basis desain (Design Basis) dan gunakan satu standar penuh secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja S355J2 dengan tegangan layan rendah (0,25*fy), Eurocode 3 EN 1993-1-10 mengizinkan ketebalan pelat jauh lebih besar dibanding saat tegangan mencapai 0,75*fy pada suhu -20 derajat C yang sama. Latihan: mengapa tegangan yang lebih rendah mengizinkan pelat lebih tebal? (kunci: energi elastis dan gaya penggerak retak lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Tabel angka pasti wajib diambil dari edisi EN 1993-1-10:2005 yang disetujui otoritas proyek.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep rasio tegangan yang dibahas detail pada Bab 12. <strong>Sumber:</strong> EN 1993-1-10 (2005), Eurocode 3: Design of steel structures - Material toughness and through-thickness properties, CEN.</p>
  </details>
  <details>
  <summary><h3>F. Catatan Kritis: Kapan Pengecualian Uji Impak Tidak Menjamin Bebas Retak</h3></summary>
  <p><strong>Catatan:</strong> Batasan praktis asumsi kurva pengecualian ASME.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi luar biasa yang mengharuskan uji impak walau kurva UCS-66 memberi pengecualian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cacat las besar melebihi batas penerimaan kode.</li>
    <li>Korosi tegangan atau embrittlement hidrogen selama masa layanan.</li>
    <li>Siklus beban kejut berulang yang tak tercatat dalam Design Basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fitness-for-Service (FFS): evaluasi ulang struktur eksisting yang memiliki cacat atau penurunan sifat (API 579-1/ASME FFS-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi NDT 100% sesuai aturan kode agar asumsi bebas cacat makro di balik kurva UCS-66 tetap berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana tekan tua bertebalan 20 mm yang sebelumnya bebas uji impak pada -20 derajat C mengalami retak korosi sedalam 6 mm. Evaluasi tidak lagi boleh memakai UCS-66 melainkan harus memakai prosedur mekanika retakan API 579. Latihan: sebutkan satu faktor operasi yang membatalkan pengecualian UG-20(f) (kunci: beban kejut mekanik/termal dominan).</p>
  <h4>Batas Cakupan</h4><p>Prosedur FFS lengkap dirujuk ke Buku 46 dan standar API 579.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke perhitungan penurunan MDMT di Bab 12. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menentukan Suhu Layan Minimum (MDMT) dengan Rasio Koinsiden dan PWHT</h2></summary>
<p><strong>Catatan:</strong> Prosedur kuantitatif menghitung pengurangan suhu pengecualian MDMT melalui rasio tegangan UCS-66(b) dan bonus PWHT UCS-68(c).</p>
  <details>
  <summary><h3>A. Konsep Rasio Koinsiden (Coincident Ratio) pada UCS-66(b)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa komponen yang terbebani jauh di bawah tegangan izinnya boleh beroperasi lebih dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio koinsiden R_c dari ketebalan desain dan ketebalan nominal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus R_c = t_r * E / (t_n - c).</li>
    <li>Arti fisik cadangan ketebalan terhadap tegangan membran rendah.</li>
    <li>Penggunaan Gambar UCS-66.1 untuk membaca pengurangan suhu Delta_T_red.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_r (mm): tebal minimum perhitungan kode; E (-): efisiensi sambungan las; t_n (mm): tebal nominal aktual; c (mm): toleransi korosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_c = (t_r * E) / (t_n - c). Jika R_c <= 0,35, UCS-66(b) membolehkan penurunan suhu hingga -105 derajat C (dengan batas tegangan umum <= 0,35*allowable).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana tekan memiliki t_r = 12 mm, E = 0,85, t_n = 20 mm, dan c = 3 mm. Rasio koinsiden R_c = 12*0,85 / (20-3) = 0,600. Karena R_c = 0,60 < 1,0, perancang berhak membaca bonus penurunan suhu pada Gambar UCS-66.1 (sekitar 22 derajat C lebih dingin!). Latihan: hitung R_c bila c = 0 mm (kunci: R_c = 0,510).</p>
  <h4>Batas Cakupan</h4><p>Pastikan memakai efisiensi sambungan E yang benar sesuai tingkat radiografi (1,0 full RT, 0,85 spot RT, 0,70 no RT).</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil UCS-66(a) dari Bab 11A. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>B. Bonus Penurunan Suhu 17 Derajat C akibat PWHT (UCS-68(c))</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perlakuan panas pelepas tegangan las (Post-Weld Heat Treatment) menurunkan risiko getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan bonus reduksi 17 derajat C (30 derajat F) sah diterapkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penghilangan tegangan sisa tarik las melalui pemanasan ~600 derajat C.</li>
    <li>Syarat wajib: PWHT dilakukan padahal tidak diwajibkan oleh kode.</li>
    <li>Khusus material P-No. 1 dan ketebalan dalam batas tertentu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PWHT: Post-Weld Heat Treatment (perlakuan panas pasca-las).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila syarat UCS-68(c) terpenuhi, kurangkan 17 derajat C dari suhu dasar pengecualian UCS-66 setelah dikoreksi UCS-66(b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat SA-516 Gr. 70 (Kurva B, t_g = 25 mm) memiliki suhu dasar UCS-66 sekitar -7 derajat C. Jika dilakukan PWHT sukarela sesuai UCS-68(c), MDMT pengecualian turun menjadi -7 - 17 = -24 derajat C! Latihan: apakah bonus 17 derajat C boleh diambil jika PWHT sudah wajib karena ketebalan pelat? (kunci: tidak, hanya berlaku untuk PWHT yang tidak wajib).</p>
  <h4>Batas Cakupan</h4><p>Untuk baja karbon paduan tinggi tertentu, PWHT yang salah justru bisa menurunkan ketangguhan bila melebihi suhu temper.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tegangan sisa las ke Bab 15. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  <h4>Kesalahan umum</h4><p>Mengambil bonus pengurangan MDMT 17 derajat C padahal PWHT tersebut merupakan kewajiban kode akibat ketebalan atau layanan korosif.</p>
  </details>
  <details>
  <summary><h3>C. Alur Lengkap Menentukan MDMT Akhir satu Bejana Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan suhu dasar UCS-66, bonus rasio koinsiden, dan bonus PWHT dalam satu contoh numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit lengkap MDMT dari spesifikasi ketebalan hingga keputusan perlu/tidaknya uji impak.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Langkah 1: cek UG-20(f).</li>
    <li>Langkah 2: baca suhu dasar Tabel UCS-66.</li>
    <li>Langkah 3: terapkan pengurangan UCS-66(b) dan UCS-68(c) lalu bandingkan terhadap MDMT target proyek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MDMT_hitung (derajat C): suhu terendah yang diizinkan tanpa uji impak; MDMT_target (derajat C): suhu operasi terendah spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lulus tanpa uji impak bila MDMT_hitung <= MDMT_target. Jika tidak, wajib lakukan uji impak atau ganti grade material ke Kurva D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana P-No. 1 Kurva B, t_g = 25 mm (suhu dasar UCS-66 = -7 derajat C), rasio koinsiden R_c = 0,60 (ilustrasi reduksi = 22 derajat C), tanpa PWHT. MDMT_hitung = -7 - 22 = -29 derajat C. Bila MDMT_target = -25 derajat C, desain LULUS tanpa uji impak (margin 4 derajat C). Latihan: berapa margin jika MDMT_target = -35 derajat C? (kunci: gagal 6 derajat C, wajib uji impak atau naik ke Kurva D/PWHT).</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak reduksi suhu wajib dibaca dari Gambar UCS-66.1 asli ASME pada setiap proyek nyata.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pengambilan keputusan pemilihan material Bab 14. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>D. Suhu Desain Minimum untuk Kasus Depresurisasi Dingin (Auto-Refrigeration)</h3></summary>
  <p><strong>Catatan:</strong> Bahaya penurunan suhu mendadak akibat ekspansi gas bertekanan tinggi saat darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan suhu operasi normal dengan suhu terendah sementara (MDMT).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Efek Joule-Thomson saat gas propana atau metana bocor/melepas tekanan.</li>
    <li>Suhu dinding bejana bisa anjlok di bawah -40 derajat C dalam hitungan menit.</li>
    <li>Pemeriksaan tegangan yang bertepatan dengan penurunan suhu tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Auto-refrigeration: pendinginan mandiri fluida akibat penguapan/ekspansi cepat saat depressurization.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan MDMT berdasarkan skenario suhu terendah gabungan proses + lingkungan + depressurization, lalu cek rasio koinsiden pada tekanan saat kejadian itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: separator gas normalnya beroperasi pada +40 derajat C dan 60 bar. Saat katup blowdown dibuka cepat, suhu turun sesaat ke -35 derajat C pada tekanan sisa 15 bar (rasio tegangan sekitar 0,25). Karena rasio tegangan rendah, risiko patah getas bisa diminimalkan sesuai UCS-66(b). Latihan: mengapa berbahaya bila katup darurat memicu suhu -40 derajat C saat tekanan masih penuh? (kunci: tegangan puncak tinggi bertepatan dengan suhu di bawah DBTT).</p>
  <h4>Batas Cakupan</h4><p>Simulasi termodinamika depressurization berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks industri migas nyata pada penerapan MDMT. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Matriks MDMT per Komponen untuk Tinjauan Inspektor</h3></summary>
  <p><strong>Catatan:</strong> Format pelaporan standar yang mudah diaudit oleh pihak ketiga (Authorized Inspector).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa komponen lengkap dengan nilai t_g, kurva, R_c, dan keputusan uji impak.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kolom wajib: komponen, material, kurva UCS-66, t_g, R_c, PWHT, MDMT_hitung, status uji.</li>
    <li>Konsistensi dengan stamping nameplate bejana.</li>
    <li>Arsip sertifikat MTC uji impak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Nameplate MDMT: suhu terendah resmi yang terukir pada pelat nama bejana tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan MDMT akhir yang tercantum di nameplate sama dengan nilai terhangat (paling membatasi) dari seluruh komponen bejana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cangkang bejana memiliki MDMT_hitung = -30 derajat C, tutup elips -35 derajat C, dan flens leher las -29 derajat C. Maka MDMT nameplate bejana dibatasi oleh komponen terlemah, yaitu -29 derajat C! Latihan: komponen mana yang membatasi jika nosel kecil memiliki MDMT_hitung = -18 derajat C? (kunci: nosel tersebut membatasi seluruh bejana ke -18 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab evaluasi MDMT sebelum membahas angka energi serap minimum pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan bahasan spesifikasi angka 20 J, 27 J, dan 40 J di Bab 13. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Energi Serap Minimum Baku (20 J, 27 J, 40 J) dan Toleransi Spesimen Sub-Ukuran</h2></summary>
<p><strong>Catatan:</strong> Menguraikan arti angka standar energi Charpy di kontrak teknik serta aturan konversi untuk spesimen tipis di bawah 10 mm.</p>
  <details>
  <summary><h3>A. Mengapa Angka 20 J (15 ft-lb), 27 J (20 ft-lb), dan 40 J Menjadi Standar</h3></summary>
  <p><strong>Catatan:</strong> Asal historis angka energi minimum pasca investigasi kapal Liberty dan bejana tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan tingkat energi minimum dengan jenis baja dan kelas risiko.</p>
  <h4>Poin bahasan</h4><ul>
    <li>20 J (15 ft-lb): ambang klasik ASME untuk baja karbon rendah.</li>
    <li>27 J (20 ft-lb): ambang standar Eropa EN 10025 (J0/J2/JR).</li>
    <li>40 J (30 ft-lb): ambang untuk baja berkekuatan lebih tinggi (K2/NL) atau struktur kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konversi satuan: 1 ft-lb = 1,3558 J (sehingga 15 ft-lb ≈ 20,3 J; 20 ft-lb ≈ 27,1 J; 30 ft-lb ≈ 40,7 J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ambang energi sesuai kode yang mengikat; bila suhu layanan berubah, jangan menurunkan syarat energi tanpa persetujuan perancang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi mensyaratkan 20 ft-lb pada -20 derajat C. Dalam satuan SI nilainya adalah 20 * 1,3558 = 27,1 J (dibulatkan 27 J). Latihan: konversikan syarat 30 ft-lb ke satuan Joule (kunci: 40,7 J).</p>
  <h4>Batas Cakupan</h4><p>Untuk baja dengan Sy > 450 MPa pada ASME, tambahkan pengecekan ekspansi lateral 0,38 mm.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3C dan Bab 4C ke nilai baku industri. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Spesimen Charpy Sub-Ukuran (7,5 mm, 5 mm, 2,5 mm) dan Reduksi Energi</h3></summary>
  <p><strong>Catatan:</strong> Cara menguji pelat atau dinding pipa yang terlalu tipis untuk dipotong 10 x 10 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor reduksi energi dan pengurangan suhu uji wajib menurut ASME UG-84.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lebar standar sub-ukuran: 7,5 mm (3/4), 5,0 mm (1/2), 2,5 mm (1/4).</li>
    <li>Prorasi linear energi serap minimum sebanding lebar spesimen.</li>
    <li>Penurunan suhu uji wajib untuk mengompensasi berkurangnya constraint tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>w_sub (mm): lebar spesimen sub-ukuran; f_w = w_sub / 10 (-): faktor skala energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_min,sub = E_min,10mm * (w_sub / 10). Untuk spesimen <= 5 mm pada ASME, suhu uji wajib lebih dingin (contoh: 5 mm dikurangi ~5 hingga 11 derajat C sesuai tabel UG-84.1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa berketebalan 7 mm hanya muat dipotong spesimen sub-ukuran lebar 5,0 mm (setengah ukuran standar). Untuk target standar 27 J pada 10 mm, energi serap minimum spesimen 5 mm adalah 27 * (5/10) = 13,5 J (serta penurunan suhu uji sesuai tabel kode). Latihan: hitung E_min,sub untuk spesimen lebar 7,5 mm pada target 20 J (kunci: 15,0 J).</p>
  <h4>Batas Cakupan</h4><p>Jangan mencampur energi sub-ukuran langsung dengan grafik DBTT spesimen penuh tanpa normalisasi.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali efek penebalan dari Bab 6. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka 14 J dari spesimen sub-ukuran 5 mm secara mentah terhadap syarat 27 J spesimen penuh 10 mm lalu menolak material yang sebenarnya lulus.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Persyaratan Rata-Rata vs Nilai Tunggal Terendah (ASTM vs EN)</h3></summary>
  <p><strong>Catatan:</strong> Prosedur verifikasi angka ketiga batang uji Charpy pada laporan MTC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai status Lulus, Retest, atau Gagal dari tiga angka hasil pengujian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aturan umum: rata-rata 3 spesimen >= E_min.</li>
    <li>Tidak boleh ada lebih dari 1 spesimen di bawah E_min.</li>
    <li>Satu spesimen terendah wajib >= ~70% E_min (misal 14 J untuk 20 J; 19 J untuk 27 J).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>E_ind,min (J): batas bawah nilai individu terendah dari satu set uji tiga batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga kriteria berurutan: (1) rata-rata >= E_min, (2) cacah < E_min maksimal 1 batang, (3) min >= E_ind,min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat 27 J (rata-rata >= 27 J, tunggal >= 19 J). Set A: [25, 28, 31] -> rata-rata 28,0 J, 1 batang < 27 namun >= 19 -> LULUS. Set B: [22, 24, 38] -> rata-rata 28,0 J, tetapi 2 batang < 27 -> RETEST/GAGAL. Latihan: nilai status untuk Set C [17, 34, 36] (kunci: gagal/retest karena 17 < 19 J).</p>
  <h4>Batas Cakupan</h4><p>Detail syarat retest tiga batang tambahan diatur pada ASTM A370 / EN 10025.</p>
  <h4>Keterkaitan</h4><p>Mempertegas Subbab 3D dalam konteks penerimaan barang. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Konversi Suhu Uji Pengganti untuk Pelat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa standar Eropa dan Amerika memberi penurunan suhu uji ketika ketebalan spesimen diperkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan fisika di balik kewajiban uji lebih dingin bagi spesimen tipis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Spesimen tipis memiliki constraint triaksial lebih rendah sehingga DBTT-nya tampak lebih baik.</li>
    <li>Mendinginkan suhu uji mengompensasi efek plane stress.</li>
    <li>Batas ketebalan minimum untuk mengizinkan pengecualian total.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_sub (derajat C): penurunan suhu uji yang diwajibkan saat menggunakan spesimen sub-ukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_uji,sub = T_target - Delta_T_sub (mengikuti Tabel UG-84.1 ASME atau aturan ISO/EN).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat tebal 6 mm membutuhkan suhu layanan -10 derajat C. Jika kode menuntut penurunan suhu 11 derajat C untuk spesimen sub-ukuran 5 mm, maka pengujian Charpy dilakukan pada suhu -10 - 11 = -21 derajat C. Latihan: apa tujuan utama menguji pada -21 derajat C tersebut? (kunci: mengompensasi sifat lebih liat spesimen tipis).</p>
  <h4>Batas Cakupan</h4><p>Angka tabel wajib dicek pada edisi kode kontrak yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis sub-ukuran sebelum masuk ke kasus pemilihan material Bab 14. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Pengukuran Energi pada Suhu Perbatasan dan Toleransi Pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketidakpastian statistik laboratorium sekitar 2 hingga 8 J pada angka dekat ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyimpangan statistik normal dari cacat material.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Data presisi ASTM E23: repeatability sekitar 2,4 J pada level 16 J dan 8,3 J pada level 96 J.</li>
    <li>Mengapa desain sebaiknya tidak memilih material dengan angka pas-pasan di ambang 27 J.</li>
    <li>Rekomendasi margin desain 10 hingga 15 derajat C di bawah suhu layanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Repeatability (J): batas variasi wajar antar pengujian berulang pada laboratorium yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil rata-rata sangat dekat batas (misal 28 J pada syarat 27 J), pertimbangkan ketidakpastian +-3 hingga +-5 J dan minta verifikasi suhu lebih dingin bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada spesifikasi 27 J, sebuah baja mencatat 27,2 J, 27,5 J, dan 26,8 J. Meski lulus secara numerik, margin terhadap variasi alat hanya 0,17 J! Memilih baja satu tingkat lebih baik (misal rata-rata 55 J) menghapus risiko salah keputusan. Latihan: kira-kira berapa repeatability ASTM E23 pada level energi 16 J? (kunci: sekitar 2,4 J).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan ketidakpastian kalibrasi yang dicatat di Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menuju aplikasi pemilihan material tangki dan pipa dingin di Bab 14. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemilihan Material Tahan Patah Getas untuk Tangki dan Pipa Dingin</h2></summary>
<p><strong>Catatan:</strong> Panduan aplikatif memilih kelas baja karbon, baja paduan nikel, hingga baja austenitik berdasarkan suhu desain.</p>
  <details>
  <summary><h3>A. Baja Karbon Normalisasi untuk Layanan -20 hingga -46 Derajat C</h3></summary>
  <p><strong>Catatan:</strong> Pilihan paling ekonomis untuk penyimpanan amonia, LPG, dan pipa musim dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih grade ASTM pipa dan pelat untuk layanan suhu dingin sedang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pelat: ASTM A516 Gr. 60/70 Normalized (Kurva D).</li>
    <li>Pipa: ASTM A333 Gr. 6 (batas layanan sekitar -45 derajat C).</li>
    <li>Tempa/flens: ASTM A350 LF2 Class 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ASTM A333 Gr. 6: baja karbon-mangan khusus pipa suhu rendah dengan uji Charpy pada -45 derajat C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk layanan -30 hingga -45 derajat C, ganti kombinasi standar (A53/A106/A105) dengan pasangan bersertifikat uji impak dingin (A333 Gr. 6 / A350 LF2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saluran pipa LPG beroperasi pada -38 derajat C. Menggunakan pipa SA-106 Gr. B tanpa uji impak sangat berisiko gagal getas saat katup dibuka. Penggantian ke SA-333 Gr. 6 (diuji 18 hingga 20 J pada -45 derajat C) langsung memenuhi syarat keselamatan. Latihan: grade flens tempa mana yang dipasangkan dengan pipa A333 Gr. 6? (kunci: ASTM A350 LF2).</p>
  <h4>Batas Cakupan</h4><p>Periksa apakah komponen sambungan baut (misal A320 L7) juga sesuai suhu dingin.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2E, 9D, dan 10C ke paket perpipaan nyata. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>B. Baja Paduan Nikel untuk Layanan -46 hingga -196 Derajat C</h3></summary>
  <p><strong>Catatan:</strong> Transisi bertahap kelas baja feritik berkandungan nikel tinggi menuju suhu LNG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan 2,25% Ni, 3,5% Ni, dan 9% Ni terhadap fluida kriogenik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>A203 Gr. A/B (2,25% Ni): hingga ~ -60 derajat C.</li>
    <li>A203 Gr. D/E (3,5% Ni) & A333 Gr. 3: hingga ~ -101 derajat C.</li>
    <li>A553 Type I (9% Ni): hingga -196 derajat C untuk tangki LNG darat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LNG: Liquefied Natural Gas (suhu cair sekitar -162 derajat C pada tekanan atmosfer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kandungan nikel terendah yang tetap menjamin suhu layan aman dan memiliki catatan pengelasan mapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki penyimpanan etana (-89 derajat C) cukup memakai baja 3,5% Ni (batas -101 derajat C), sedangkan tangki LNG (-162 derajat C) memerlukan baja 9% Ni atau baja tahan karat 304L. Latihan: berapa batas suhu operasi aman baja 9% Ni? (kunci: hingga -196 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Baja 9% Ni membutuhkan bahan pengisi las berbasis paduan nikel tinggi yang mahal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan komposisi nikel dari Subbab 9D. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Baja Tahan Karat Austenitik (304L/316L) dan Paduan Aluminium 5083</h3></summary>
  <p><strong>Catatan:</strong> Material FCC pilihan untuk pipa transfer LNG, oksigen cair, dan tangki kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang biaya vs kemudahan las material FCC dibanding baja 9% Ni.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ketangguhan tinggi tanpa DBTT hingga -269 derajat C (helium cair).</li>
    <li>Tidak memerlukan perlakuan panas PWHT pasca-las.</li>
    <li>Paduan Al 5083 sangat ringan untuk tangki bola kapal LNG.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>L (Low Carbon): karbon <= 0,03% pada 304L/316L untuk mencegah sensitisasi korosi batas butir pasca-las.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 304L/316L untuk pipa kriogenik berdiameter kecil-sedang karena kemudahan fabrikasi dan tanpa perlu uji impak rutin pada kondisi anil standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pipa transfer nitrogen cair (-196 derajat C) diameter 6 inci, baja 304L Schedule 10S tidak memerlukan uji impak tambahan di suhu -196 derajat C menurut ASME B31.3 dan memiliki ketangguhan jauh di atas ambang minimum. Latihan: mengapa grade 304L dipilih daripada 304 biasa untuk konstruksi las? (kunci: mencegah presipitasi karbida kromium di zona HAZ).</p>
  <h4>Batas Cakupan</h4><p>Pada suhu kriogenik, periksa juga koefisien muai termal yang besar pada baja austenitik agar tak memicu tegangan termal berlebih.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat FCC Bab 2B ke aplikasi rekayasa nyata. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Baut Suhu Rendah (ASTM A320 L7 / L7M vs A193 B7)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baut berkekuatan tinggi standar A193 B7 bisa patah getas pada flens dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih grade baut yang tepat untuk flens bejana tekan suhu rendah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>A193 B7 umumnya untuk suhu >= -29 derajat C (terkadang hingga -40 derajat C dengan syarat).</li>
    <li>A320 Gr. L7 (diuji impak pada -101 derajat C) dan mur A194 Gr. 7.</li>
    <li>Baut austenitik A320 B8/B8M untuk layanan kriogenik di bawah -101 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ASTM A320: spesifikasi baut baja paduan dan tahan karat khusus layanan suhu rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan grade baut dan mur terhadap MDMT flens; jangan pernah mengganti L7 dengan B7 di lapangan tanpa verifikasi suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sambungan flens pipa -75 derajat C memakai pipa A333 Gr. 3 dan flens A350 LF3. Baut harus memakai minimal ASTM A320 L7 (teruji pada -101 derajat C), bukan A193 B7 standar. Latihan: grade mur standar apa yang menjadi pasangan resmi baut A320 L7? (kunci: ASTM A194 Gr. 7).</p>
  <h4>Batas Cakupan</h4><p>Nilai torsi pengencangan tetap dihitung memakai prinsip sambungan baut pada Buku 43 Bab 14A.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi seluruh komponen sistem flens. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menentukan Suhu Layan Minimum dari Kurva Transisi Satu Baja</h3></summary>
  <p><strong>Catatan:</strong> Latihan terpadu membaca data uji Charpy beberapa suhu dan menetapkan batas aman operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan T_min aman dari tabel data uji tiga suhu dengan menerapkan margin kode.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Plot atau interpolasi T_27J dari tabel data mentah.</li>
    <li>Penambahan margin ketebalan atau keselamatan proyek.</li>
    <li>Verifikasi silang terhadap syarat LE dan % shear.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_layan,aman = T_27J + Delta_T_margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T_27J dengan interpolasi linear atau tanh, lalu periksa apakah komponen memenuhi T_layan,aman <= T_desain proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data uji baja S355 (tebal 25 mm): 18 J (-40 C), 32 J (-20 C), 64 J (0 C). Interpolasi linear T_27J = -40 + (27-18)*20/(32-18) = -27,1 derajat C. Bila spesifikasi menambah margin +15 derajat C terhadap tebal pelat, suhu layan aman minimum = -12,1 derajat C. Latihan: hitung T_27J bila syarat energi dinaikkan ke 40 J (kunci: -15,0 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Catatan: pemilihan material untuk suhu tinggi dan creep berada di Buku 45.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok pemilihan material dan bersiap menuju risiko sambungan las di Bab 15. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Risiko Patah Getas pada Sambungan Las dan Daerah HAZ</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mengapa daerah terpengaruh panas (HAZ) dan logam las sering memiliki DBTT lebih buruk daripada pelat induk.</p>
  <details>
  <summary><h3>A. Empat Sub-Zona HAZ dan Titik Terlemah CGHAZ</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perubahan struktur mikro akibat siklus panas pengelasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi Coarse-Grained HAZ (CGHAZ) sebagai lokasi paling rentan patah getas.</p>
  <h4>Poin bahasan</h4><ul>
    <li>CGHAZ tepat di dekat garis fusi (suhu puncak 1100 hingga 1450 derajat C).</li>
    <li>Pertumbuhan butir austenit kasar diikuti pendinginan cepat membentuk martensit/bainit rapuh.</li>
    <li>Daerah interkritikal (ICHAZ) sebagai zona rapuh kedua (LBZ = Local Brittle Zone).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>CGHAZ: Coarse-Grained Heat-Affected Zone; LBZ: Local Brittle Zone.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat meninjau WPS/PQR untuk suhu rendah, pastikan uji impak Charpy dilakukan pada tiga lokasi: logam las (weld metal), garis fusi (FL), dan FL+2 mm / FL+5 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat induk baja karbon memiliki energi Charpy 95 J pada -20 derajat C, namun pada garis fusi las (CGHAZ) energi turun drastis menjadi 24 J (hilang 75% ketangguhan!). Latihan: zona HAZ manakah yang mengalami pertumbuhan butir paling parah? (kunci: CGHAZ tepat di sebelah garis fusi).</p>
  <h4>Batas Cakupan</h4><p>Prosedur kualifikasi pengelasan lengkap merujuk ke ASME Section IX atau ISO 15614.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran butir Bab 10 langsung ke realitas sambungan las. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Masukan Panas Las (Heat Input) terhadap Ketangguhan HAZ</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rentang optimum heat input agar pendinginan tidak terlalu cepat maupun terlalu lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung heat input pengelasan dalam kJ/mm dan menilai arah risikonya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Heat input terlalu rendah -> laju dingin sangat cepat -> martensit keras/retak dingin.</li>
    <li>Heat input terlalu tinggi -> butir CGHAZ sangat kasar -> DBTT naik tajam.</li>
    <li>Kontrol interpass temperature untuk menjaga kualitas las multi-layer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>HI = (eta_w * V * I) / (1000 * v_w) (kJ/mm); V (volt), I (ampere), v_w (mm/s), eta_w (efisiensi busur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung HI dari parameter las aktual dan bandingkan dengan batas maksimum pada WPS (misal 1,0 hingga 2,5 kJ/mm untuk baja suhu rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengelasan GMAW memakai V = 28 V, I = 220 A, efisiensi 0,85, kecepatan 4 mm/s. Diperoleh HI = 0,85*28*220 / (1000*4) = 1,31 kJ/mm (sangat ideal untuk menjaga butir halus). Latihan: hitung HI jika kecepatan melambat menjadi 2 mm/s (kunci: 2,62 kJ/mm, berisiko mengasarkan butir HAZ).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi busur tipikal: SAW ~1,0; GMAW/SMAW ~0,8 hingga 0,85; GTAW ~0,6.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi praktis antara perancang dan tim inspeksi las. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan Sisa Tarik Las dan Perannya Memicu Patah Getas</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sambungan las tanpa cacat besar tetap memiliki tegangan tarik setinggi kuat luluh di sepanjang jalur las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kombinasi tegangan sisa + cacat las + suhu di bawah DBTT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penyusutan termal logam las yang ditahan pelat dingin di sekitarnya.</li>
    <li>Tegangan sisa tarik lokal mendekati 100% kuat luluh Sy.</li>
    <li>Efek pemanasan PWHT yang merelaksasi tegangan sisa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_res (MPa): tegangan sisa tarik las (tipikal 0,6 hingga 1,0 * Sy dalam kondisi as-welded).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk struktur pelat tebal suhu dingin, kurangi tegangan sisa melalui PWHT (Bab 12B) atau urutan pengelasan seimbang (balanced welding sequence).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja Sy = 355 MPa yang dilas tanpa PWHT memiliki tegangan sisa tarik sekitar 300 MPa di dekat jalur las. Jika ditambah beban layan tarik 120 MPa, tegangan lokal total mencapai 420 MPa (> Sy) yang dengan cepat membuka retak mikro! Latihan: sebutkan satu manfaat PWHT selain merelaksasi tegangan sisa (kunci: men-temper martensit keras di zona HAZ).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kuantitatif tegangan sisa memerlukan metode difraksi sinar-X atau hole-drilling.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke bonus PWHT UCS-68(c) pada Bab 12B. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 9, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Kawat Las (Filler Metal) Berketangguhan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa logam las idealnya harus sedikit lebih kuat dan jauh lebih tangguh daripada pelat induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode suhu uji elektroda las AWS E7018-1 vs E7018 standar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>AWS E7018 standar: uji impak 27 J pada -29 derajat C.</li>
    <li>AWS E7018-1: uji impak ditingkatkan menjadi 27 J pada -46 derajat C.</li>
    <li>Penggunaan elektroda nikel (E8018-C1/-C2) untuk baja 2,25% dan 3,5% Ni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Overmatching: sifat kekuatan logam las sedikit melampaui pelat induk agar regangan plastis menjauhi las.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan elektroda las bersertifikat suhu uji <= MDMT komponen; jangan memakai kawat las biasa pada pelat baja suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyambung pipa A333 Gr. 6 untuk layanan -45 derajat C dengan elektroda E7018 standar (-29 derajat C) gagal memenuhi batas uji impak logam las. Solusinya adalah mengganti ke E7018-1 (-46 derajat C). Latihan: mengapa elektroda nikel diperlukan pada baja 3,5% Ni? (kunci: menjaga ketangguhan logam las setara pelat induk hingga -101 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Penyimpanan elektroda low-hydrogen dalam oven kering wajib untuk mencegah retak hidrogen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi paket pemilihan material Bab 14. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>E. Peran NDT (RT/UT/MPI) dalam Menyingkirkan Cacat Pemicu Retak Las</h3></summary>
  <p><strong>Catatan:</strong> Sinergi ketangguhan material dan deteksi cacat tak merusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan jenis cacat las paling berbahaya terhadap metode inspeksi yang tepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak dan lack of fusion sebagai cacat planar paling kritis (deteksi UT dan MPI/DPI).</li>
    <li>Porositas bulat sebagai cacat volumetrik yang relatif lebih jinak.</li>
    <li>Pengujian radiografi (RT) vs Ultrasonic (UT) untuk pelat tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cacat planar: cacat tipis berujung tajam (retak, lack of sidewall fusion) yang menjadi pemicu utama pembelahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk seluruh konstruksi di dekat DBTT, wajib lakukan inspeksi NDT terhadap cacat planar permukaan dan internal sebelum uji beban hidrostatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: porositas bulat berdiameter 2 mm memiliki konsentrasi tegangan rendah, sedangkan lack of fusion sepanjang 2 mm berujung tajam memiliki faktor intensitas tegangan K_I berkali-kali lebih tinggi dan sangat mudah memicu patah getas. Latihan: metode NDT mana yang paling peka mendeteksi retak permukaan halus? (kunci: MPI atau DPI).</p>
  <h4>Batas Cakupan</h4><p>Kriteria penerimaan ukuran cacat rinci diatur pada ASME Section VIII Div. 1 UW-51/UW-52.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke analisis retak awal di Bab 19. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Baja Struktur Lama, Penuaan Regangan, dan Embrittlement Radiasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mengapa DBTT material bisa bergeser naik selama puluhan tahun masa pakai akibat pengerjaan dingin dan lingkungan ekstrem.</p>
  <details>
  <summary><h3>A. Penuaan Regangan (Strain Aging) akibat Pembengkokan Dingin + Pemanasan</h3></summary>
  <p><strong>Catatan:</strong> Fenomena nitrogen/karbon bebas yang kembali mengunci dislokasi setelah pelat ditekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan pelat baja hasil cold-forming wajib dinormalisasi ulang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tahap 1: deformasi plastis dingin (misal rolling shell bejana tekan).</li>
    <li>Tahap 2: penuaan waktu lama atau pemanasan ringan (150 hingga 300 derajat C).</li>
    <li>Pergeseran ke atas DBTT sebesar 20 hingga 40 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Strain aging: kenaikan kekuatan dan penurunan ketangguhan akibat atom interstisi (N, C) bermigrasi ke dislokasi baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persen regangan serat luar cold-forming: epsilon = (50*t / R_f) * (1 - R_f/R_0)%. Bila melampaui 5% pada baja karbon, standar ASME UCS-79 mewajibkan perlakuan panas ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat datar baja karbon tebal t = 20 mm (R_0 tak hingga) digulung dingin menjadi tabung berjari-jari rata-rata R_f = 250 mm. Regangan serat luar = 50*20/250 = 4,0% (< 5%, aman). Jika digulung lebih tajam ke R_f = 150 mm, regangan naik ke 6,7% (> 5%, wajib PWHT/normalizing!). Latihan: mengapa baja aluminium-killed lebih tahan strain aging? (kunci: nitrogen bebas sudah terikat menjadi AlN).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan batas regangan eksak mengikuti ASME Section VIII Div. 1 UCS-79.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali efek nitrogen bebas Bab 9C ke fabrikasi. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 14 (Brittle Fracture & Impact), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Kerapuhan Temper (Temper Embrittlement) pada Baja Cr-Mo</h3></summary>
  <p><strong>Catatan:</strong> Risiko baja bejana reaktor yang beroperasi lama di rentang 375 hingga 575 derajat C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bahaya patah getas saat start-up/shut-down dingin pada bejana tua.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Segregasi bertahap pengotor P, Sn, Sb, dan As ke batas butir selama bertahun-tahun.</li>
    <li>Pergeseran DBTT naik bisa mencapai > 50 derajat C.</li>
    <li>Strategi pressurized thermal shock dan batas tekanan minimum saat masih dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>J-factor (Watanabe): (Si + Mn)*(P + Sn)*10^4 (indikator kerentanan temper embrittlement baja Cr-Mo).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk baja 2,25Cr-1Mo tua, batasi tekanan operasi pada suhu start-up hingga dinding bejana dipanaskan melewati DBTT barunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana hidrocracking tua awalnya memiliki T_40J = -30 derajat C. Setelah 20 tahun operasi pada 450 derajat C, T_40J bergeser naik ke +40 derajat C (geser +70 derajat C!). Oleh sebab itu, uji hidrostatik wajib memakai air hangat >= +65 derajat C agar bejana tidak pecah getas. Latihan: faktor kimia apa yang ditekan untuk mencegah temper embrittlement? (kunci: P, Sn, Sb, dan Si).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan material jangka panjang suhu tinggi dibahas penuh pada Buku 45.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke patah intergranular Bab 1E dan batas cakupan Buku 45. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Kerapuhan akibat Radiasi Neutron pada Bejana Reaktor Nuklir</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana tumbukan neutron cepat menciptakan cacat kisi yang menaikkan kuat luluh dan DBTT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami tujuan kapsul uji pengawasan (surveillance capsules) di dalam reaktor.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pembentukan kluster kekosongan (vacancies) dan endapan tembaga (Cu).</li>
    <li>Pergeseran kurva Charpy ke kanan sekaligus penurunan tajam rak atas (USE).</li>
    <li>Pengawasan berkala kapsul spesimen Charpy selama umur 40 hingga 60 tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Neutron fluence (n/cm^2): dosis terintegrasi neutron cepat berenergi > 1 MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemantauan shift Delta_RT_NDT dari kapsul pengawas dan perbarui kurva tekanan-suhu (P-T limit curve) operasi reaktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja bejana reaktor A533B dengan kandungan tembaga tinggi (0,25% Cu) dapat mengalami kenaikan DBTT sebesar 80 hingga 120 derajat C setelah terpapar fluensi neutron puluhan tahun. Baja modern membatasi Cu <= 0,06% untuk menekan pergeseran tersebut. Latihan: selain DBTT naik, perubahan apa lagi yang tampak pada kurva S? (kunci: energi rak atas USE ikut turun).</p>
  <h4>Batas Cakupan</h4><p>Analisis keselamatan nuklir rinci mengikuti ASME Section XI dan NRC 10 CFR 50.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan puncak aplikasi nyata pengawasan DBTT. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 9, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Jembatan dan Struktur Baja Pra-1960</h3></summary>
  <p><strong>Catatan:</strong> Menilai risiko patah getas pada baja tua yang dibuat sebelum standar uji impak modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun strategi asesmen awal struktur baja historis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rendahnya rasio Mn/C dan tingginya kadar P/S/N pada baja sebelum 1960.</li>
    <li>Tidak adanya dokumen MTC maupun hasil uji Charpy.</li>
    <li>Kebutuhan pengambilan sampel uji kecil (mini-Charpy) atau uji NDT ketat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penilaian historis: kombinasi kimia eksisting, ketebalan, suhu lingkungan minimum, dan ukuran retak terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jembatan atau rangka baja tua tanpa sertifikat, jangan mengasumsikan kelas S355J2; lakukan uji kimia dan impak aktual pada bagian yang tidak kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah jembatan kereta api buatan tahun 1940 memiliki pelat tebal 28 mm dengan komposisi C = 0,26%, Mn = 0,42% (Mn/C = 1,62), P = 0,05%. Suhu transisi bisa berada di sekitar +15 derajat C sehingga inspeksi retak pra-musim dingin mutlak diperlukan. Latihan: mengapa pengambilan kupon uji dilakukan di area bertegangan rendah? (kunci: agar tidak melemahkan struktur eksisting).</p>
  <h4>Batas Cakupan</h4><p>Asesmen struktur jembatan tua merujuk ke panduan AASHTO atau EN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke studi kasus kegagalan jembatan dan kapal Bab 20. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Penuaan Material dengan Efek Suhu Tinggi/Creep (Buku 45)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan antara pergeseran DBTT Buku 44 dengan deformasi creep Buku 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk pertanyaan desain suhu tinggi secara tepat ke buku yang bersangkutan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buku 44 fokus pada patah getas suhu rendah dan stabilitas DBTT.</li>
    <li>Buku 45 fokus pada mulur (creep), oksidasi, dan batas kekuatan suhu tinggi.</li>
    <li>Persimpangan pada kasus start-up/shut-down bejana reaktor panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Creep: deformasi plastis lambat bergantung waktu pada suhu tinggi (> 0,3 hingga 0,4 T_m absolut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua rezim: saat beroperasi panas -> analisis creep Buku 45; saat dingin/start-up/uji hidrostatik -> analisis DBTT Buku 44.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana tekan uap suhu 480 derajat C dirancang dengan kuat mulur (Buku 45), namun saat diuji hidrostatik pada air sungai bersuhu 10 derajat C ia bisa patah getas bila baja mengalami temper embrittlement (Buku 44). Latihan: mengapa air uji hidrostatik sering dipanaskan dulu untuk bejana tua? (kunci: menjaga suhu logam di atas DBTT).</p>
  <h4>Batas Cakupan</h4><p>Seluruh rumus Larson-Miller dan creep-rupture berada di Buku 45.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas dengan Buku 45. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Jembatan Korelasi Energi Charpy (CVN) menuju Ketangguhan Patah K_Ic (Buku 46)</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan persamaan korelasi empiris Barsom-Rolfe untuk menaksir K_Ic dari data Charpy ketika uji mekanika retak belum tersedia.</p>
  <details>
  <summary><h3>A. Mengapa Data Charpy Tetap Dihubungkan ke K_Ic meski Keduanya Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Realitas praktis di industri bahwa uji Charpy jauh lebih murah dan cepat daripada uji K_Ic.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat sekaligus keterbatasan estimasi K_Ic dari CVN.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji K_Ic (ASTM E399) memerlukan spesimen besar ber-pre-crack fatigue dan biaya tinggi.</li>
    <li>Uji Charpy tersedia pada hampir setiap sertifikat material MTC.</li>
    <li>Penggunaan korelasi empiris hanya untuk taksiran awal (screening).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_Ic (MPa.m^(1/2)): ketangguhan patah regangan bidang (dibahas tuntas di Buku 46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menggantikan uji K_Ic wajib dalam standar kritis dengan korelasi empiris; gunakan korelasi untuk skrining desain dan evaluasi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah proyek hanya memiliki data MTC CVN = 50 J pada suhu operasi. Sebelum mengeluarkan biaya besar untuk uji E399, perancang memakai korelasi Barsom-Rolfe guna memperkirakan apakah ukuran cacat 4 mm sudah berisiko. Latihan: mengapa K_Ic dan CVN tidak identik secara fisika? (kunci: CVN menggunakan takik tumpul 0,25 mm dan beban kejut cepat, sedangkan K_Ic menggunakan retak tajam statik).</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh teori intensitas tegangan K_I berada di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan yang sahih menuju Buku 46. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Barsom-Rolfe untuk Zona Rak Atas (Upper Shelf)</h3></summary>
  <p><strong>Catatan:</strong> Persamaan empiris terkenal yang menghubungkan K_Ic, kuat luluh Sy, dan energi CVN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran K_Ic rak atas dari CVN dan Sy.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk SI persamaan upper shelf Barsom-Rolfe.</li>
    <li>Syarat penggunaan: CVN berada pada rak atas (100% liat).</li>
    <li>Rentang validitas kekuatan baja (Sy ~ 760 hingga 1.700 MPa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus SI: (K_Ic / Sy)^2 = 0,64 * (CVN / Sy - 0,01) dengan K_Ic (MPa.m^(1/2)), Sy (MPa), CVN (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung K_Ic = Sy * sqrt( 0,64 * (CVN / Sy - 0,01) ) hanya bila data CVN benar-benar berada pada wilayah upper shelf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja paduan kuat tinggi pada rak atas memiliki Sy = 850 MPa dan CVN = 65 J. Nilai CVN/Sy - 0,01 = 65/850 - 0,01 = 0,0665. Maka K_Ic ≈ 850 * sqrt(0,64 * 0,0665) = 175,3 MPa.m^(1/2). Latihan: hitung K_Ic bila CVN = 45 J pada Sy sama (kunci: 140,9 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Tidak akurat untuk baja ber-Sy rendah (< 700 MPa) yang lebih cocok dengan korelasi transisi atau J-integral.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka cepat menuju persamaan retak kritis Buku 46. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Barsom-Rolfe untuk Zona Transisi (K_Id dan K_Ic)</h3></summary>
  <p><strong>Catatan:</strong> Estimasi ketangguhan patah dinamis dan pergeseran suhu ke kondisi statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran K_Id dari CVN di daerah transisi lalu menggesernya ke statik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus transisi dinamis: K_Id = sqrt(0,64 * E * CVN) (satuan SI tertentu) atau bentuk API 579.</li>
    <li>Pergeseran suhu statik-dinamik Delta_T_shift dari Subbab 7B.</li>
    <li>Kelebihan untuk skrining bejana tekan tua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_Id (MPa.m^(1/2)): ketangguhan patah beban dinamik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada API 579 / Barsom-Rolfe (SI dengan E dalam MPa, CVN dalam J): K_Id ≈ sqrt( 0,00064 * E * CVN ) dalam MPa.m^(1/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon (E = 207.000 MPa) pada suhu transisi memiliki CVN = 27 J. Diperoleh K_Id ≈ sqrt(0,00064 * 207.000 * 27) = 59,8 MPa.m^(1/2). Nilai ini menunjukkan ketangguhan moderat terhadap cacat kecil. Latihan: hitung K_Id jika CVN turun ke 10 J (kunci: 36,4 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Seluruh korelasi empiris memiliki pita ketidakpastian besar (+-20% hingga +-30%).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 7B dan 17A dalam satu langkah hitung. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 9, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Metode Master Curve (ASTM E1921) sebagai Standar Modern</h3></summary>
  <p><strong>Catatan:</strong> Pengantar singkat konsep statistik Weibull yang menggantikan korelasi empiris lama di industri nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami arti suhu referensi T_0 (100 MPa.m^(1/2)) pada Master Curve.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kurva standar K_Jc terhadap suhu T - T_0.</li>
    <li>Persamaan median K_Jc(med) = 30 + 70*exp(0,019*(T - T_0)).</li>
    <li>Keunggulan karena menggunakan uji benda kecil yang jauh lebih presisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_0 (derajat C): suhu saat median ketangguhan patah K_Jc bernilai 100 MPa.m^(1/2) untuk tebal acuan 25 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila data T_0 tersedia, nilai K_Jc median dapat dihitung langsung pada suhu operasi T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika baja memiliki T_0 = -60 derajat C, pada suhu operasi T = -40 derajat C (T - T_0 = +20 derajat C), prediksi median ketangguhan patah adalah 30 + 70*exp(0,019*20) = 132,4 MPa.m^(1/2). Latihan: berapa nilai K_Jc median tepat pada T = T_0? (kunci: 100,0 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Pelaksanaan uji ASTM E1921 dibahas lebih lanjut di literatur mekanika retak (Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perkembangan modern melampaui uji Charpy klasik. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 9, CRC Press.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Wajib Berhenti Menggunakan Korelasi dan Beralih ke Buku 46</h3></summary>
  <p><strong>Catatan:</strong> Batas etika rekayasa dalam mengandalkan angka estimasi CVN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat keputusan tepat kapan pengujian K_Ic/CTOD langsung wajib dilakukan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cacat terdeteksi melalui NDT mendekati batas kritis.</li>
    <li>Komponen berkonsekuensi katastropik (reaktor, jembatan utama, anjungan).</li>
    <li>Tebal pelat > 50 mm di bawah suhu kamar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gerbang keputusan: skrining awal (Buku 44) -> analisis cacat presisi (Buku 46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan setiap angka K_Ic hasil korelasi CVN dengan label jelas 'nilai taksiran empiris' dan rekomendasikan uji langsung bila margin aman < 1,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi UT mendeteksi retak sepanjang 12 mm pada nosel pelat 55 mm bersuhu -10 derajat C. Nilai taksiran CVN memberi margin hanya 1,15 -> WAJIB beralih ke analisis mekanika retakan penuh (Buku 46) dan uji CTOD. Latihan: sebutkan satu kondisi saat korelasi CVN saja sudah cukup (kunci: skrining awal saat margin besar dan tidak ada cacat makro).</p>
  <h4>Batas Cakupan</h4><p>Menjaga integritas pembagian cakupan terhadap Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok korelasi mekanika retak. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Perilaku Material Getas Murni pada Seluruh Rentang Suhu</h2></summary>
<p><strong>Catatan:</strong> Membedakan material tanpa transisi (besi cor kelabu, keramik, kaca) yang tetap rapuh bahkan pada suhu tinggi.</p>
  <details>
  <summary><h3>A. Besi Cor Kelabu: Pengaruh Serpih Grafit terhadap Ketiadaan DBTT</h3></summary>
  <p><strong>Catatan:</strong> Mengapa besi cor kelabu tidak memperlihatkan kurva huruf S seperti baja karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku impak besi cor kelabu (flake graphite) vs besi cor nodular (ductile iron).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Serpih grafit bertindak sebagai retak internal tajam sepanjang masa.</li>
    <li>Energi serap Charpy besi cor kelabu sangat rendah (biasanya < 5 J) pada semua suhu.</li>
    <li>Besi cor nodular/ulet kembali menunjukkan kurva transisi DBTT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Besi cor kelabu: grafit berbentuk serpih; Besi cor nodular: grafit berbentuk bulat (spheroidal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk katup/pompa di lingkungan dingin bersuhu di bawah -20 derajat C, hindari besi cor kelabu dan gunakan baja cor (WCB/LCB) atau besi cor nodular bersertifikat impak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bodi katup besi cor kelabu hanya memiliki energi impak ~3 J baik pada +20 maupun -40 derajat C. Sebuah hantaman water hammer ringan bisa langsung memecahkannya menjadi kepingan tajam. Latihan: mengapa besi cor nodular jauh lebih tangguh daripada besi cor kelabu? (kunci: bentuk grafit bulat tidak menciptakan konsentrasi tegangan setajam serpih).</p>
  <h4>Batas Cakupan</h4><p>Kriteria kegagalan statik material getas (Rankine/Mohr) dirujuk ke Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas jelas terhadap material non-baja feritik. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>B. Keramik Teknis, Kaca, dan Ketangguhan Patah Intrinsik Rendah</h3></summary>
  <p><strong>Catatan:</strong> Ikatan ionik-kovalen yang mencegah gerakan dislokasi sehingga selalu patah getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan besar energi patah keramik (~0,1 J) dibanding logam ulet (> 100 J).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tidak adanya deformasi plastis di ujung retak.</li>
    <li>Sensitivitas luar biasa terhadap goresan mikro permukaan.</li>
    <li>Penggunaan kekuatan tarik statistik Weibull untuk komponen keramik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Distribusi Weibull: pendekatan probabilitas patah berdasarkan cacat terbesar yang mungkin ada dalam volume keramik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang komponen keramik selalu dalam dominasi tegangan tekan, bukan tarik atau impak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural memiliki energi impak ~100 J, sedangkan kaca silika dan keramik alumina memiliki nilai K_Ic hanya ~0,7 hingga 4 MPa.m^(1/2) (energi patah di bawah 1 J). Latihan: bagaimana cara meningkatkan ketahanan kejut kaca jendela? (kunci: memberi tegangan sisa tekan permukaan melalui tempering termal).</p>
  <h4>Batas Cakupan</h4><p>Detail mekanika statistik Weibull keramik berada di luar cakupan inti buku.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan perbandingan kelas material. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Polimer dan Konsep Suhu Transisi Gelas (T_g)</h3></summary>
  <p><strong>Catatan:</strong> Padanan DBTT pada plastik: perubahan dari ulet lentur menjadi kaku getas di bawah T_g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan makna fisis T_g polimer dari DBTT logam BCC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gerakan rantai molekul polimer terhenti di bawah T_g.</li>
    <li>Pengujian Izod/Charpy plastik (ASTM D256 / D6110) dengan satuan J/m.</li>
    <li>Contoh nyata: retaknya segel elastomer dan casing PVC pada suhu dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_g (derajat C): suhu transisi gelas polimer amorf/semi-kristalin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan elastomer paking/sealant pada pipa dingin memiliki T_g jauh di bawah suhu operasi terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karet nitril (NBR) standar memiliki T_g sekitar -20 hingga -30 derajat C sehingga mengeras dan bocor bila dipasang pada pipa gas -45 derajat C; ganti dengan fluoroelastomer suhu rendah atau PTFE. Latihan: standar ASTM mana yang umum digunakan untuk uji Izod plastik? (kunci: ASTM D256).</p>
  <h4>Batas Cakupan</h4><p>Konversi angka satuan plastik (J/m) tidak boleh disamakan dengan satuan logam (J).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali catatan elastomer pada Subbab 7E. <strong>Sumber:</strong> ASTM E23-18 (2018), Standard Test Methods for Notched Bar Impact Testing of Metallic Materials, ASTM International.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Kegagalan Material Getas di Suhu Kamar vs Suhu Dingin</h3></summary>
  <p><strong>Catatan:</strong> Implikasi praktis terhadap inspeksi dan penyimpanan suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih prosedur penanganan aman bagi komponen besi cor dan keramik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Larangan menjatuhkan atau memukul langsung komponen besi cor dengan palu baja.</li>
    <li>Penggunaan palet empuk saat transportasi katup.</li>
    <li>Pengecekan retak permukaan sebelum pemasangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas kejut konstan: ketiadaan suhu 'aman' di atas DBTT bagi material getas murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan zero-impact handling untuk semua komponen berbahan besi cor kelabu, kaca, atau keramik tanpa memandang suhu lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah katup besi cor yang jatuh 0,5 m ke lantai beton saat suhu ruang +30 derajat C dapat membentuk retak mikro tersembunyi di flens yang kemudian pecah saat diberi tekanan uji 10 bar. Latihan: sebutkan satu pengganti besi cor untuk katup berisiko benturan (kunci: baja karbon cor A216 WCB atau ductile iron).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis balistik atau impak kecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman keselamatan praktis lapangan. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan: Kapan Material Getas Dilarang Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek larangan penggunaan besi cor kelabu pada sistem kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alasan penolakan desain berbasis bahaya patah getas.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Layanan fluida beracun, mudah terbakar, atau bertekanan tinggi.</li>
    <li>Struktur penahan beban kejut, crane, dan pengait angkat.</li>
    <li>Suhu layanan dingin di bawah -20 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan desain ASME B31.3: pembatasan ketat penggunaan besi cor pada pipa fluida kategori M dan suhu rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak setiap spesifikasi komponen besi cor kelabu pada sistem bertekanan/mudah terbakar dan ganti dengan baja tempa atau baja cor teruji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada instalasi pipa LPG luar ruangan bersuhu dingin, standar keselamatan melarang keras penggunaan flens besi cor kelabu dan mewajibkan flens baja tempa (A105/A350 LF2). Latihan: mengapa besi cor tetap populer untuk blok mesin atau rumah pompa air bersih statik? (kunci: murah, mudah dicor, dan memiliki redaman getaran baik).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab material getas murni sebelum memasuki cek retak awal Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju Bab 19. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Evaluasi Risiko Retak Awal sebelum Pembebanan Kejut Suhu Rendah</h2></summary>
<p><strong>Catatan:</strong> Menyusun prosedur pra-layanan untuk memeriksa dan mengelola cacat sebelum struktur dingin menerima beban puncak pertamanya.</p>
  <details>
  <summary><h3>A. Prinsip Proof Test (Uji Hidrostatik) sebagai Penyaring Retak Kritis</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pengujian tekanan berlebih pada suhu hangat menyingkirkan cacat berbahaya sebelum operasi dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat ganda uji hidrostatik (warm pre-stressing) dan batas risikonya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tekanan uji tipikal 1,3 hingga 1,5 kali tekanan desain.</li>
    <li>Suhu air uji wajib minimal 17 derajat C di atas MDMT (sesuai rekomendasi ASME).</li>
    <li>Risiko kegagalan katastropik bila uji dilakukan dengan air dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Warm pre-stressing: pembebanan di atas DBTT yang menumpulkan ujung retak dan meninggalkan tegangan sisa tekan pelindung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu kendalikan suhu air uji hidrostatik >= T_min_uji (umumnya >= 15 derajat C atau >= MDMT + 17 derajat C) agar tidak memicu patah getas saat uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana tekan besar dengan MDMT = -20 derajat C menjalani uji hidrostatik di musim dingin dengan air bersuhu +2 derajat C. Seharusnya air uji dipanaskan hingga minimal +15 derajat C atau sesuai kode (+17 derajat C di atas MDMT yaitu >= -3 derajat C, diutamakan hangat) agar aman. Latihan: mengapa uji pneumatik dengan udara jauh lebih berbahaya daripada hidrostatik? (kunci: gas menyimpan energi elastis ekspansi ratusan kali lebih besar daripada air).</p>
  <h4>Batas Cakupan</h4><p>Prosedur teknis keselamatan uji hidrostatik mengikuti ASME UG-99.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali efek tegangan sisa tekan dari Buku 43 Bab 8C. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji hidrostatik pada bejana tekan baja tebal memakai air dingin dekat 0 derajat C tanpa memeriksa DBTT pelat.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Cek Pra-Pembebanan untuk Peralatan Crane dan Pengait Dingin</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan lapangan sebelum mengangkat beban berat di pagi hari bersuhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat SOP ringkas pemeriksaan pra-operasi komponen angkat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Inspeksi visual retak di leher pengait, lasan boom, dan shackle.</li>
    <li>Pemanasan bertahap (warming up) mesin/hidrolik sebelum beban penuh.</li>
    <li>Pengurangan kapasitas angkat (derating) bila suhu jatuh melewati batas pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Derating suhu: penurunan batas beban kerja aman (WLL) saat suhu lingkungan turun mendekati DBTT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengangkat beban kejut puncak saat suhu logam masih berada jauh di bawah batas rekomendasi pabrikan alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah crane bersertifikat operasi -20 derajat C beroperasi pada badai dingin -30 derajat C. SOP aman mengharuskan penghentian angkatan berat hingga suhu naik atau membatasi angkatan pada beban sangat rendah tanpa hentakan. Latihan: bagian manakah pada pengait baja yang paling kritis diperiksa retak? (kunci: daerah pelengkungan dalam bertegangan tarik maksimum).</p>
  <h4>Batas Cakupan</h4><p>Panduan inspeksi berkala resmi merujuk ke ASME B30.10 / ISO.</p>
  <h4>Keterkaitan</h4><p>Aplikasi operasional praktis dari teori kejut Bab 7. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Tiga Lapisan Pertahanan Melawan Patah Getas</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kendali material (DBTT), kendali cacat (NDT), dan kendali tegangan (desain).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun argumen desain berlapis (defense-in-depth) untuk struktur dingin.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lapisan 1: pilih material ber-DBTT rendah (fine-grain, normalized, Ni, atau FCC).</li>
    <li>Lapisan 2: singkirkan cacat las tajam lewat NDT dan WPS baik.</li>
    <li>Lapisan 3: jaga tegangan nominal/residual rendah (PWHT, ketebalan proporsional).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Segitiga patah getas: tiga syarat simultan agar patah getas terjadi (material getas + cacat tajam + tegangan tarik tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus minimal satu, dan idealnya perlemah ketiga sisi segitiga patah getas pada komponen kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah struktur tua memiliki ketangguhan material terbatas (sisi 1 lemah), kompensasi dilakukan dengan inspeksi UT ketat untuk membatasi ukuran cacat (sisi 2) dan membatasi tekanan operasi saat dingin (sisi 3). Latihan: sebutkan tiga sisi segitiga patah getas! (kunci: suhu di bawah DBTT/material getas, cacat/takik tajam, dan tegangan tarik tinggi).</p>
  <h4>Batas Cakupan</h4><p>Menjadi kerangka kerja ringkas untuk studi kasus historis di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh isi Buku 44 dalam satu model mental. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Mitigasi Jika Penggantian Material Tidak Memungkinkan</h3></summary>
  <p><strong>Catatan:</strong> Opsi rekayasa untuk menyelamatkan peralatan eksisting yang terlanjur memakai baja ber-DBTT tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efektivitas insulasi/pemanas, PWHT, dan penurunan tekanan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemasangan jaket insulasi dan heat tracing agar suhu dinding selalu di atas DBTT.</li>
    <li>Pengurangan tegangan operasi maksimum saat suhu lingkungan turun.</li>
    <li>Pemantauan NDT berulang pada titik las paling rawan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Heat tracing: pemanas kabel listrik atau pipa uap yang menjaga suhu dinding logam di atas batas dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya operasional heat tracing sepanjang umur alat dibanding biaya penggantian total komponen ke baja tahan dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki penyimpanan tua ber-DBTT 0 derajat C di daerah bersuhu musim dingin -15 derajat C dijaga aman dengan menambahkan pemanas elektrik + insulasi sehingga suhu dinding selalu >= +10 derajat C. Latihan: apa risiko jika pemanas listrik padam mendadak saat badai dingin? (kunci: suhu dinding jatuh kembali di bawah DBTT, sehingga perlu alarm dan interlock tekanan).</p>
  <h4>Batas Cakupan</h4><p>Sistem pemanas wajib dilengkapi sensor suhu dan prosedur darurat bila daya padam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan mitigasi operasional. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Evaluasi Kelayakan Sebelum Start-Up Musim Dingin</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek teknis untuk insinyur pemeliharaan menjelang musim dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan kesiapan suhu rendah yang terukur.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Verifikasi suhu lingkungan terendah historis (min ambient temperature).</li>
    <li>Pengecekan seluruh MDMT nameplate vs fluida proses.</li>
    <li>Verifikasi catatan NDT terbaru pada sambungan las bertegangan tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Design ambient minimum: suhu udara terendah historis lokasi instalasi (sering dipakai basis 99% atau 100-year return).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat dan tanda tangani persetujuan start-up hanya setelah seluruh komponen utama terbukti memiliki margin aman terhadap suhu terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instalasi pabrik baru di dataran tinggi bersuhu malam -5 derajat C memiliki 10 bejana tekan: 9 unit memiliki MDMT -20 derajat C dan 1 unit memiliki MDMT 0 derajat C. Hanya 1 unit terakhir yang memerlukan pembatasan operasi atau heat tracing! Latihan: mengapa penting mengecek suhu terendah saat kejadian shutdown? (kunci: fluida panas berhenti mengalir sehingga logam mendingin ke suhu udara luar).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok evaluasi pra-layanan menuju studi kasus penutup Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan kegagalan historis Bab 20. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Penutup: Pelajaran Kegagalan Getas Kapal Liberty dan Tangki Penyimpanan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kasus nyata kegagalan patah getas legendaris dengan mengaplikasikan segitiga patah getas dan seluruh alat Buku 44.</p>
  <details>
  <summary><h3>A. Kasus Kapal Liberty (1943-1946): Gambaran Umum Kegagalan Lambung</h3></summary>
  <p><strong>Catatan:</strong> Mengapa ratusan kapal kargo las baru tiba-tiba terbelah dua bahkan saat bersandar di pelabuhan tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tiga faktor utama pemicu tragedi kapal Liberty.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dari ~2.700 kapal Liberty, lebih dari 1.000 mengalami retak dan ratusan retak serius/terbelah (seperti SS Schenectady).</li>
    <li>Penggantian sambungan paku keling menjadi las penuh yang meneruskan retak.</li>
    <li>Baja karbon rimmed/semi-killed ber-DBTT di sekitar suhu air laut dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>SS Schenectady (1943): kapal tanker T2 yang terbelah dua di dermaga Portland saat suhu air ~4 derajat C dan udara ~-3 derajat C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap tragedi melalui segitiga patah getas: (1) material (DBTT tinggi), (2) geometri (pojok palka persegi tajam), (3) tegangan (tegangan sisa las + suhu dingin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SS Schenectady patah seketika tanpa beban badai saat berada di suhu udara sekitar -3 derajat C. Pada suhu tersebut, energi impak Charpy baja lambung diketahui jatuh di bawah 15 J (area lower shelf!). Latihan: mengapa kapal lama ber-paku keling jarang terbelah total? (kunci: sambungan antar pelat menghentikan perambatan retak).</p>
  <h4>Batas Cakupan</h4><p>Kisah historis digunakan murni sebagai pelajaran teknis desain modern.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh konsep Bab 1, 2, 8, 9, dan 15. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Peran Sudut Palka Persegi dan Crack Arrestor pada Kapal Liberty</h3></summary>
  <p><strong>Catatan:</strong> Dua perubahan desain sederhana yang memangkas tingkat kegagalan secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan efektivitas pembulatan sudut palka dan pemasangan sabuk paku keling.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sudut palka persegi menciptakan konsentrasi tegangan sangat tinggi tempat retak selalu bermula.</li>
    <li>Pembulatan sudut palka (fillet besar) menurunkan puncak tegangan drastis.</li>
    <li>Pemasangan crack arrestor (pelat sambungan paku keling memanjang) memutus kontinuitas jalur retak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Crack arrestor: elemen geometris atau material sangat tangguh yang dirancang untuk menghentikan retak sebelum merambat fatal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari seluruh potongan sudut persegi tajam (cut-out) pada pelat struktur penahan beban tarik dan ganti dengan radius halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembulatan sudut bukaan pelat dari jari-jari mendekati 0 ke jari-jari besar (rasio r/w >= 0,1) menurunkan faktor konsentrasi tegangan elastis dari > 5 menjadi sekitar 2,5 sehingga energi pemicu retak menurun drastis. Latihan: sebutkan fungsi utama sabuk paku keling yang ditambahkan pada kapal Liberty (kunci: bertindak sebagai crack arrestor).</p>
  <h4>Batas Cakupan</h4><p>Konsep crack arrest modern berkembang menjadi analisis K_Ia pada mekanika retak (Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri takik Bab 8 dengan aplikasi kapal. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Tangki Penyimpanan Molase Boston & Tangki Gas Cleveland (1944)</h3></summary>
  <p><strong>Catatan:</strong> Bahaya kegagalan getas pada tangki silinder akibat pemilihan baja yang salah untuk suhu kriogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pemicu kegagalan baja biasa pada tangki gas cair (LNG) Cleveland.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tangki Cleveland 1944 memakai baja paduan rendah 3,5% Ni untuk menyimpan LNG (-162 derajat C).</li>
    <li>Pada -162 derajat C, baja 3,5% Ni sudah berada jauh di bawah batas amannya (-101 derajat C)!</li>
    <li>Konsekuensi bencana saat dinding tangki pecah seperti kaca.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gap suhu fatal: selisih antara suhu operasi LNG (-162 C) dan batas aman baja 3,5% Ni (-101 C) sebesar 61 derajat C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kecocokan kelas baja paduan nikel terhadap suhu terendah fluida tanpa toleransi kompromi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk LNG pada -162 derajat C, baja 3,5% Ni memiliki selisih defisit keamanan 61 derajat C! Pelajaran langsung dari tragedi ini melahirkan standar modern baja 9% Ni (A553) dan baja austenitik 304L (Bab 14B/14C). Latihan: berapa suhu batas aman baja 3,5% Ni? (kunci: sekitar -101 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum atau manajemen bencana sipil.</p>
  <h4>Keterkaitan</h4><p>Menegaskan alasan kuat pemilihan material Bab 14B. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Jembatan Hasselt (Belgia, 1938) dan Pelajaran Uji Impak Las</h3></summary>
  <p><strong>Catatan:</strong> Runtuhnya jembatan las baja Vierendeel akibat kombinasi suhu dingin dan pengotor baja Thomas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dampak negatif kombinasi nitrogen/fosfor tinggi dan pengelasan kaku.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja Thomas yang kaya nitrogen bebas dan fosfor.</li>
    <li>Pengelasan penuh bertegangan sisa tinggi di pagi musim dingin (-14 derajat C).</li>
    <li>Runtuh seketika meski beban lalu lintas ringan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Baja Thomas: proses konverter baja historis yang menghasilkan kadar nitrogen bebas tinggi (rawan penuaan dan DBTT tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jamin komposisi baja killed modern (Al-killed, P dan S rendah) pada setiap jembatan las.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan kadar nitrogen bebas tinggi (0,012% = 120 ppm), rumus Pickering-Gladman memprediksi kenaikan DBTT sebesar 700*sqrt(0,012) = 76,7 derajat C! Tidak heran jembatan langsung runtuh di suhu -14 derajat C. Latihan: unsur apa yang mengikat nitrogen bebas pada baja modern? (kunci: aluminium menjadi AlN).</p>
  <h4>Batas Cakupan</h4><p>Mengintegrasikan rumus Pickering-Gladman Bab 9A ke tragedi sejarah nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis sejarah kegagalan. <strong>Sumber:</strong> Pickering & Gladman (1963), Metallurgical Developments in Carbon Steels, ISI Special Report 81, hlm. 10-20.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Desain: Daftar Periksa Lima Poin Anti-Patah Getas</h3></summary>
  <p><strong>Catatan:</strong> Lima pertanyaan wajib sebelum menandatangani gambar kerja konstruksi baja suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan tinjauan desain akhir secara cepat namun menyeluruh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(1) Berapa suhu layanan terendah (termasuk depressurization/lingkungan)?</li>
    <li>(2) Apakah kelas baja (BCC/Ni/FCC) dan sertifikat Charpy cocok?</li>
    <li>(3) Apakah tebal pengatur t_g sudah dievaluasi dengan kode resmi (ASME/EN)?</li>
    <li>(4) Apakah detail las dan sudut bebas takik tajam?</li>
    <li>(5) Apakah NDT dan suhu air uji hidrostatik sudah ditetapkan?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sign-off desain: verifikasi formal seluruh lima gerbang keselamatan sebelum pabrikasi dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyetujui gambar fabrikasi jika satu saja dari lima pertanyaan di atas belum terjawab dengan angka dan standar rujukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinjauan cepat pada tangki propana (-42 derajat C): (1) MDMT = -42 C, (2) A516 Gr. 70 Normalized + uji impak -45 C, (3) t_g = 22 mm memenuhi Kurva D, (4) sudut nosel ber-fillet halus dan WPS lolos uji FL/HAZ, (5) RT 100% dan air uji >= +15 C. Status: SIAP FABRIKASI. Latihan: sebutkan dampak bila poin (4) diabaikan (kunci: cacat las atau sudut tajam tetap bisa memicu retak walau pelat induk tangguh).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh konstruksi baja karbon dan paduan suhu rendah.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur kerja Buku 44. <strong>Sumber:</strong> ASME BPVC Section VIII Division 1 (2023), UG-20(f), UCS-66, dan UCS-68(c), ASME.</p>
  </details>
  <details>
  <summary><h3>F. Penutup dan Batas Transisi menuju Buku 45 (Creep) dan Buku 46 (Mekanika Retak)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 44 secara akurat dalam peta besar seri Kekuatan Material dan Teori Kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan studi lanjutan sesuai rezim operasi komponen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buku 42: batas daya tahan kelelahan dan faktor Marin.</li>
    <li>Buku 43: kriteria tegangan rata-rata Goodman-Gerber-Soderberg dan Miner.</li>
    <li>Buku 44: patah getas suhu rendah, DBTT, dan Charpy.</li>
    <li>Buku 45: suhu tinggi/creep; Buku 46: mekanika patahan K_Ic/CTOD/Paris Law.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta seri Konstruksi dan Perancangan Mekanikal (Bidang 02. TEKNIK MESIN).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Buku 44 sebagai gerbang seleksi material anti-getas; lanjutkan ke Buku 46 apabila komponen memiliki cacat/retak awal terukur yang harus dihitung laju pertumbuhannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sebuah pipa gas dingin tanpa retak awal, Buku 44 (MDMT dan uji impak Charpy) sudah mencukupi untuk desain standar. Namun bila inspeksi UT menemukan retak las 8 mm pada pipa yang sedang beroperasi, perancang langsung berpindah ke Buku 46 (K_I vs K_Ic dan laju pertumbuhan retak Paris). Latihan: buku mana yang menjadi rujukan bila komponen bekerja pada suhu +550 derajat C? (kunci: Buku 45).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Blueprint Buku 44.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hubungan lintas buku pada rumpun Kekuatan Material dan Teori Kegagalan. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 5-6 & 14, ASTM.</p>
  </details>
</details>

