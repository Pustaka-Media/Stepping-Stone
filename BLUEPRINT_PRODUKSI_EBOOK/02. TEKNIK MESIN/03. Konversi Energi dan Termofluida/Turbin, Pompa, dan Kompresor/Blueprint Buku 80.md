<h1>Kompresor Aksial dan Anti-Surge Stasiun</h1>

<h2>Daftar Bab Buku 80</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas kompresor aliran aksial industri dan stasiun kompresi berkapasitas besar: arsitektur tingkat subsonik dan transonik, segitiga kecepatan, penumpukan tingkat (<em>stage stacking</em>), karakteristik peta operasi, deteksi dini gejala aliran minimum dan batas <em>surge</em>, perancangan dan pengoperasian strategi anti-<em>surge</em> (katup daur ulang/<em>recycle</em>, <em>blow-off</em>, pemodelan garis kendali), pendinginan antartingkat dan pendingin akhir (<em>intercooler/aftercooler</em>), integrasi pada unit pemisahan udara (ASU) dan stasiun kompresor pipa gas, pencocokan kompresor dengan penggerak turbin, pengendalian kecepatan variabel pengantar, serta penelusuran gangguan getaran mekanis awal. Buku ini tidak membahas fisika ketidakstabilan dinamis <em>surge cycle hysteresis</em> dan <em>rotating stall</em> mendalam maupun dinamika rotor penuh (milik Buku 81), tidak membahas pemrograman pengendali PLC/SCADA anti-<em>surge</em> terperinci (milik rumpun PLC, SCADA, dan Otomasi Pabrik), tidak membahas perancangan aerodinamika sudu tiga dimensi CFD mendalam, dan tidak membahas <em>water hammer</em> sistem pompa (milik Buku 78).</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
<li><strong>[S-1]</strong> Dixon, S. L., &amp; Hall, C. A. (2013/2014). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (edisi ke-7). Butterworth-Heinemann / Elsevier. ISBN 978-0-12-415954-9. <a href="https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9">https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9</a></li>
<li><strong>[S-2]</strong> American Petroleum Institute. (2022). <em>API Standard 617: Axial and Centrifugal Compressors and Expander-Compressors</em> (edisi ke-9, April 2022). <a href="https://www.intertekinform.com/en-au/standards/api-std-617-2022-97044_saig_api_api_3131109/">https://www.intertekinform.com/en-au/standards/api-std-617-2022-97044_saig_api_api_3131109/</a></li>
<li><strong>[S-3]</strong> ASME. (2022/2023). <em>ASME PTC 10-2022: Axial and Centrifugal Compressors</em> (Performance Test Code). ISBN 978-0-7918-7558-2. <a href="https://www.asme.org/codes-standards/find-codes-standards/axial-and-centrifugal-compressors">https://www.asme.org/codes-standards/find-codes-standards/axial-and-centrifugal-compressors</a></li>
<li><strong>[S-4]</strong> American Petroleum Institute. (2020/2021). <em>API Standard 670: Machinery Protection Systems</em> (edisi ke-6; ringkasan teknis Emerson tentang pembedaan deteksi <em>surge</em> dan kontrol anti-<em>surge</em>). <a href="https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf">https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf</a></li>
<li><strong>[S-5]</strong> Çengel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (edisi ke-4). McGraw-Hill Education. <a href="https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html">https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html</a></li>
</ul>


<details>
<summary><h2>Bab 1: Kedudukan Kompresor Aksial dalam Industri Proses dan Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan kompresor aliran aksial terhadap kompresor sentrifugal dan perpindahan positif dalam skala laju aliran massa besar, rasio tekanan per tingkat, dan aplikasi utama industri.</p>
  <details>
  <summary><h3>A. Lanskap kompresor aksial berkapasitas besar</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kompresor aksial mendominasi laju aliran udara dan gas sangat besar dengan rasio tekanan moderat hingga tinggi multi-tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rentang operasi kompresor aksial terhadap kompresor sentrifugal dan resiprokal berdasarkan laju aliran volumetrik dan rasio tekanan.</p>
  <h4>Poin bahasan</h4><p>Karakteristik laju aliran massa tinggi (>50.000 Nm³/jam hingga ratusan ribu Nm³/jam); efisiensi politropik tinggi pada desain; ukuran frontal ringkas dibandingkan kompresor sentrifugal ekivalen; sektor pengguna utama (ASU, blast furnace, FCCU, turbin gas). [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{V}_1$ (m³/s): laju aliran volumetrik isap; $\Pi = P_2/P_1$: rasio tekanan total; $\eta_p$: efisiensi politropik; $n_s$: kecepatan spesifik tak berdimensi. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemilihan awal: bandingkan $\dot{V}_1$ dan $\Pi$ terhadap peta cakupan standar API 617 untuk menentukan kandidat aksial versus sentrifugal multi-tingkat. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit ASU berkapasitas 3.000 ton O₂/hari membutuhkan udara masuk ~180.000 Nm³/jam pada 6 bar(a), cocok bagi kompresor aksial 10–14 tingkat. Latihan: klasifikasikan 4 kebutuhan proses berbeda berdasarkan $\dot{V}_1$ dan $\Pi$. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kompresor piston, screw, dan sentrifugal rinci (dibahas pada Buku 79) maupun kompresor refrigerasi khusus (Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pemilihan konfigurasi mekanis pada Bab 2 dan pemetaan aplikasi stasiun pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kompresor aksial selalu lebih unggul daripada sentrifugal tanpa mempertimbangkan rentang <em>turndown</em> yang lebih sempit.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi umum kompresor aksial industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali komponen struktural utama dari nosel masuk hingga difusor keluar dan sistem bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi setiap subsistem mekanis kompresor aksial dan hubungannya dengan aliran gas serta integritas tekanan.</p>
  <h4>Poin bahasan</h4><p>Rumah belah horizontal (<em>horizontally split casing</em>); rotor cakram/drum bertingkat; sudu rotor dan stator (<em>fixed</em> vs <em>variable stator vanes</em>/VSV); <em>inlet guide vanes</em> (IGV); bantalan jurnal dan aksial; perapat poros (<em>labyrinth</em>/<em>dry gas seal</em>). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{tip}$ (m): diameter ujung sudu; $D_{hub}$ (m): diameter pangkal sudu; $\nu = D_{hub}/D_{tip}$: rasio hub-to-tip; IGV: <em>inlet guide vanes</em>. [S-1], [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi skematik: telusuri lintasan gas dari flensa isap, IGV, baris rotor–stator, difusor buang, hingga flensa tekan serta catat lokasi instrumentasi suhu dan tekanan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor udara tanur tinggi dengan 12 tingkat dan $\nu$ meningkat dari 0,58 di tingkat pertama ke 0,84 di tingkat terakhir guna menjaga tinggi sudu memadai. Latihan: petakan fungsi 8 komponen utama pada diagram potongan memanjang. [S-1], [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail perancangan elemen mesin rotor, pemilihan material baja tahan karat khusus, atau toleransi permesinan API 617.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan struktur fisik dengan analisis segitiga kecepatan (Bab 3) dan integrasi perapat/bantalan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melupakan peran difusor keluar dalam memulihkan energi kinetik menjadi tekanan statis sehingga efisiensi tampak lebih rendah.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur tingkat subsonik versus transonik</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan fisik bilangan Mach relatif masuk pada tingkat depan dan implikasinya terhadap efisiensi serta rugi kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik aerodinamis, keunggulan, dan risiko tingkat kompresor aksial subsonik dan transonik.</p>
  <h4>Poin bahasan</h4><p>Bilangan Mach relatif $M_{1r}$ di ujung sudu; pembentukan gelombang kejut normal/miring lemah pada $M_{1r} \gt  1$; keuntungan kenaikan tekanan per tingkat pada tahap transonik; konsekuensi sensitivitas terhadap perubahan kerapatan dan kekasaran sudu. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{1r} = w_1 / a_1$: bilangan Mach relatif masuk; $a_1 = \sqrt{\gamma R T_1}$ (m/s): kecepatan suara lokal; $\gamma = c_p/c_v$: rasio kalor jenis. [S-1], [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $M_{1r}$ dari komponen kecepatan aksial $c_x$, kecepatan keliling ujung sudu $U_{tip}$, dan suhu statis masuk $T_1$; klasifikasikan sebagai subsonik ($M_{1r} \lt 0,85$), transonik ($0,85 \le M_{1r} \le 1,2$), atau supersonik. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara pada $T_1 = 288\text{ K}$ ($a_1 \approx 340\text{ m/s}$), jika $w_1 = 374\text{ m/s}$ maka $M_{1r} = 1,10$ (transonik di ujung sudu). Latihan: hitung batas kecepatan keliling $U_{tip}$ agar $M_{1r} \le 0,90$ pada suhu isap 25 °C dan 40 °C. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Rankine–Hugoniot gelombang kejut miring ataupun merancang profil airfoil supersonik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi perhitungan kerja Euler (Bab 3) dan analisis rugi tingkat kompresibel (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu total $T_{01}$ sebagai pengganti suhu statis $T_1$ saat menghitung kecepatan suara lokal sehingga meremehkan $M_{1r}$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kurva karakteristik aksial dan sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kurva head–flow kompresor aksial jauh lebih curam dan rentang stabilnya lebih sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan perbedaan bentuk kurva performa aksial vs sentrifugal untuk strategi pengaturan kapasitas di lapangan.</p>
  <h4>Poin bahasan</h4><p>Kemiringan $\partial \Pi / \partial \dot{V}$; batas <em>choke</em> (<em>stonewall</em>) pada laju aliran tinggi; margin <em>surge</em> pada laju aliran rendah; dampak penggunaan IGV/VSV terhadap pergeseran kurva. [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$S_M$: margin <em>surge</em> (%); $Q_{surge}$: laju aliran volumetrik batas <em>surge</em>; $Q_{op}$: laju aliran operasi normal. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca dua peta performa berdampingan: hitung persentase penurunan aliran dari titik desain ke batas <em>surge</em> pada kecepatan konstan untuk kedua jenis kompresor. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan 100%, kompresor sentrifugal dapat beroperasi hingga 65% aliran desain sebelum <em>surge</em>, sedangkan kompresor aksial murni dengan IGV tetap hanya hingga ~82–88%. Latihan: tafsirkan mengapa VSV menjadi standar pada kompresor aksial industri. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme histeresis <em>surge cycle</em> dinamis yang merupakan pokok Buku 81.</p>
  <h4>Keterkaitan</h4><p>Langsung mendasari strategi kendali laju aliran pada Bab 8 dan penentuan garis anti-<em>surge</em> pada Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup cekik (<em>throttling</em>) di sisi isap saja cukup hemat energi untuk mengatur kompresor aksial pada beban parsial lebar.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan standar API 617 dan ASME PTC 10-2022</h3></summary>
  <p><strong>Catatan:</strong> Peran kedua standar utama dalam spesifikasi desain, penerimaan pabrik, dan verifikasi performa kompresor aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ruang lingkup standar API Standard 617 (edisi ke-9, 2022) dan ASME PTC 10-2022 pada siklus hidup kompresor aksial.</p>
  <h4>Poin bahasan</h4><p>API 617: ketentuan minimum mekanis, material, perapat, pengujian mekanis dan performa untuk kompresor proses aksial/sentrifugal; ASME PTC 10-2022: kode uji performa termodinamika fluida satu fasa dengan model gas nyata dan proses politropik. [S-2], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji Tipe 1 (gas desain, deviasi sempit) vs Uji Tipe 2 (gas substitusi/keserupaan, koreksi bilangan Reynolds & Mach). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kepatuhan spesifikasi: pastikan lembar data (<em>datasheet</em>) merujuk edisi API 617:2022 serta memilih persamaan keadaan (EOS) yang identik untuk desain dan uji penerimaan ASME PTC 10-2022. [S-2], [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergantian dari ASME PTC 10-1997 ke edisi 2022 mewajibkan koreksi bilangan Reynolds tambahan untuk koefisien aliran dan koefisien kerja pada uji Tipe 2. Latihan: susun daftar periksa perbedaan 5 item antara dokumen API 617 dan ASME PTC 10-2022. [S-2], [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak mengutip pasal berhak cipta penuh maupun melakukan desain mekanis bejana tekan ASME BPVC Section VIII.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kepatuhan pada Bab 19 (<em>commissioning</em> dan uji performa) serta Bab 21 (audit keandalan).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan hasil efisiensi isentropik model gas ideal lama dengan efisiensi politropik gas nyata PTC 10-2022 tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>F. Peta keputusan ruang lingkup Buku 80 vs Buku 81</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan ranah rekayasa kompresor/anti-<em>surge</em> stasiun dari analisis dinamika rotor dan ketidakstabilan fluida mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan batas kompetensi operasional antara pengelolaan stasiun kompresor aksial dan analisis kegagalan rotor/ketidakstabilan dinamis.</p>
  <h4>Poin bahasan</h4><p>Cakupan Buku 80: termodinamika tingkat, <em>stage stacking</em>, kontrol anti-<em>surge</em>, utilitas stasiun; cakupan Buku 81: fisika <em>rotating stall</em>, siklus histeresis <em>surge</em>, getaran subsinkron, kecepatan kritis rotor, dan <em>field balancing</em>. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal DCS (<em>process control</em>) vs sinyal proteksi MPS (API 670 <em>Machinery Protection System</em>). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks rujukan silang untuk menentukan apakah suatu masalah lapangan ditangani lewat penyetelan kurva anti-<em>surge</em> (Buku 80) atau diagnosis dinamika rotor/getaran (Buku 81). [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan tekanan berosilasi saat <em>startup</em> ditangani sementara dengan membuka katup <em>recycle</em> (Buku 80), sedangkan getaran subsinkron persisten 0,42X pada bantalan jurnal dirujuk ke analisis stabilitas rotor (Buku 81). Latihan: klasifikasikan 6 gejala lapangan ke ranah Buku 80 atau Buku 81. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan dinamika rotor Jeffcott atau pengujian keseimbangan dua bidang (milik Buku 81).</p>
  <h4>Keterkaitan</h4><p>Mengikat batas cakupan seluruh Bab 2–21 agar tidak terjadi tumpang tindih dengan Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan sistem deteksi <em>surge</em> proteksi (API 670) ke dalam satu <em>loop</em> tunggal bersama katup kontrol anti-<em>surge</em> tanpa independensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Termodinamika Kompresi Gas Nyata dan Proses Politropik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan fondasi termodinamika gas ideal dan gas nyata untuk kompresor aksial multi-tingkat sesuai pendekatan politropik modern ASME PTC 10-2022.</p>
  <details>
  <summary><h3>A. Persamaan energi aliran tunak pada kompresor aksial</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan entalpi total, kerja poros, dan rugi panas radiasi/konveksi pada rumah kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kebutuhan kerja spesifik poros kompresor aksial dari hukum pertama termodinamika untuk sistem terbuka.</p>
  <h4>Poin bahasan</h4><p>Hubungan kerja poros $\dot{W}_s = \dot{m}(h_{02}-h_{01}) + \dot{Q}_{loss}$; peran kecepatan fluida pada entalpi stagnasi; asumsi proses adiabatik pada kompresor aksial besar tanpa pendingin internal. [S-1], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$h_0 = h + c^2/2$ (J/kg): entalpi total/stagnasi; $\dot{m}$ (kg/s): laju aliran massa; $\dot{W}_s$ (W): daya poros internal gas. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya gas dari perubahan entalpi total antara flensa isap dan tekan, lalu tambahkan rugi mekanis bantalan dan perapat untuk memperoleh daya penggerak (<em>brake power</em>). [S-1], [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\dot{m}=45\text{ kg/s}$, $\Delta h_0 = 215\text{ kJ/kg}$, rugi mekanis 180 kW menghasilkan daya poros penggerak 9.855 kW. Latihan: hitung galat jika suku energi kinetik diabaikan pada $c_1=45\text{ m/s}$ dan $c_2=110\text{ m/s}$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi transmisi roda gigi atau efisiensi motor/turbin penggerak (dibahas pada Bab 17).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi definisi efisiensi isentropik dan politropik pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan dan suhu statis flensa alih-alih nilai stagnasi ketika kecepatan pipa keluar cukup tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi isentropik versus efisiensi politropik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa efisiensi politropik menjadi standar pembanding lebih adil pada kompresor aksial banyak tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan efisiensi isentropik keseluruhan ($\eta_s$) dari efisiensi politropik tingkat kecil ($\eta_p$) beserta fenomena <em>reheat effect</em>.</p>
  <h4>Poin bahasan</h4><p>Divergensi isobar pada diagram $T\text{-}s$ menyebabkan $\eta_s \lt \eta_p$ untuk kompresor dengan banyak tingkat; hubungan eksponen politropik $n$ dengan rasio kalor jenis $\gamma$ dan $\eta_p$. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_s = (h_{02s}-h_{01})/(h_{02}-h_{01})$; $\frac{n}{n-1} = \eta_p \frac{\gamma}{\gamma-1}$; $h_p$: kerja politropik (J/kg). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi efisiensi tingkat $\eta_p$ menjadi $\eta_s$ keseluruhan untuk rasio tekanan $\Pi = 2, 4, 8, 16$ guna melihat magnitudo efek pemanasan ulang. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara ($\gamma=1,40$), $\Pi=10$, $\eta_p=0,87$ memberikan $\eta_s \approx 0,824$—selisih sekitar 4,6 poin persen akibat efek pemanasan ulang. Latihan: buktikan secara numerik bahwa selisih $\eta_p - \eta_s$ membesar saat $\Pi$ meningkat. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral kerja politropik gas nyata Schultz secara penuh pada subbab ini (dibahas pada subbab 2C).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menilai rugi aerodinamika tingkat pada Bab 5 dan penyusunan kurva performa pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi kompresor rasio tekanan rendah dengan rasio tekanan tinggi menggunakan $\eta_s$ bukannya $\eta_p$.</p>
  </details>
  <details>
  <summary><h3>C. Properti gas nyata dan faktor kompresibilitas</h3></summary>
  <p><strong>Catatan:</strong> Penanganan deviasi dari gas ideal menggunakan faktor $Z$ dan eksponen volume isentropik sesuai ASME PTC 10-2022.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja politropik untuk gas hidrokarbon/proses bertekanan tinggi yang menyimpang dari hukum gas ideal.</p>
  <h4>Poin bahasan</h4><p>Faktor kompresibilitas $Z = Pv/(RT)$; fungsi kompresibilitas Schultz $X$ dan $Y$; pentingnya pemilihan <em>Equation of State</em> (EOS) yang konsisten (Peng–Robinson, SRK, atau GERG-2008 untuk gas alam). [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$Z$: faktor kompresibilitas; $n_v$: eksponen volume isentropik; $h_p = \int_{P_1}^{P_2} v\,dP$ (integral sepanjang lintasan politropik). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ASME PTC 10-2022: hitung densitas, entalpi, entropi, dan parameter $X, Y$ dari EOS terverifikasi pada stasiun isap dan tekan sebelum mengevaluasi kerja politropik $h_p$. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas alam kaya pada $P_1=35\text{ bar(a)}$, $T_1=300\text{ K}$ memiliki $Z_1 \approx 0,91$; mengasumsikan $Z=1$ menimbulkan galat daya kompresor sekitar 9–10%. Latihan: identifikasi parameter EOS apa saja yang wajib disepakati antara vendor dan pemilik sebelum uji FAT. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi kimia kuantum parameter interaksi biner EOS.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat uji penerimaan performa gas nyata pada Bab 19 dan perhitungan daya stasiun pipa pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $k = c_p/c_v$ gas ideal pada tekanan tinggi tanpa menggantinya dengan eksponen volume isentropik $n_v$.</p>
  </details>
  <details>
  <summary><h3>D. Densitas fluida, kondisi standar, dan konversi laju aliran</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani bahasa proses (Nm³/jam, MMSCFD) dengan bahasa mesin (ACFM, Am³/jam, kg/s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi laju aliran volumetrik standar ke laju aliran aktual di nosel isap kompresor aksial pada berbagai suhu ambient.</p>
  <h4>Poin bahasan</h4><p>Perbedaan basis kondisi normal ($0\text{ °C}, 1,01325\text{ bar}$) vs standar ($15\text{ °C}$ atau $60\text{ °F}$); dampak musiman suhu udara masuk terhadap laju aliran massa dan rasio tekanan. [S-2], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m} = \rho_1 \dot{V}_1 = \rho_{std} \dot{V}_{std}$; $\rho_1 = P_1 / (Z_1 R T_1)$ (kg/m³). [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi dari $\dot{V}_{std}$ ke laju aliran aktual isap $\dot{V}_1$ pada kondisi musim panas (38 °C) dan musim dingin (10 °C), lalu periksa pergeseran titik operasi pada peta kompresor. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju aliran volumetrik aktual tetap $\dot{V}_1$, kenaikan suhu udara masuk dari 15 °C ke 40 °C menurunkan densitas $\rho_1$ dan laju aliran massa $\dot{m}$ sekitar 8,0%. Latihan: konversi 120.000 Nm³/jam udara kering ke m³/s aktual pada 35 °C, 1,00 bar(a). [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika kelembaban dan kondensasi air secara rinci (ditangani pada subbab 2E dan Bab 14).</p>
  <h4>Keterkaitan</h4><p>Prasyarat dasar penentuan titik operasi aktual pada Bab 7 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan Nm³/jam langsung di sumbu mendatar peta performa kompresor tanpa mengonversi ke aliran aktual isap.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh kelembaban, uap air, dan potensi kondensasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa massa jenis udara lembab berbeda dari udara kering dan kapan titik embun memengaruhi kompresor serta <em>intercooler</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh kelembaban relatif udara terhadap berat molekul campuran, densitas, dan risiko kondensasi di saluran isap atau <em>aftercooler</em>.</p>
  <h4>Poin bahasan</h4><p>Tekanan parsial uap air $P_v = \phi P_{sat}(T)$; penurunan berat molekul efektif saat kelembaban tinggi; peringatan kondensasi di <em>intercooler</em> yang memicu erosi sudu tingkat hilir bila pemisah tetes (<em>demister</em>) gagal. [S-3], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega = 0,622 \frac{P_v}{P - P_v}$ (kg uap/kg udara kering); $\phi$: kelembaban relatif. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tekanan parsial uap air, rasio kelembaban $\omega$, dan laju massa kondensat yang harus dibuang pada pendingin antartingkat bertekanan $P_{ic}$ dan suhu $T_{ic}$. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara tropis 32 °C dengan $\phi=85\%$ memiliki $P_v \approx 4,04\text{ kPa}$ sehingga saat dikompresi ke 4 bar(a) dan didinginkan ke 40 °C, sebagian besar uap air mengembun dan wajib dipisahkan. Latihan: hitung kg/jam air kondensat pada aliran 30 kg/s udara kering. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang mekanisme demister siklon secara mekanis (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Langsung terkait dengan sistem <em>intercooler/aftercooler</em> dan drainase kondensat pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembuangan kondensat saat menguji kompresor udara berkapasitas besar di iklim tropis sehingga memicu galat neraca massa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Segitiga Kecepatan dan Transfer Energi Euler pada Tingkat Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan hubungan kinematika fluida melalui baris rotor dan stator serta bagaimana defleksi aliran mengubah entalpi stagnasi gas.</p>
  <details>
  <summary><h3>A. Konvensi vektor kecepatan absolut, relatif, dan keliling</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan notasi standar dan bidang proyeksi kecepatan pada jari-jari rata-rata (<em>mean-line</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menghitung komponen aksial ($c_x$), tangensial ($c_\theta, w_\theta$), serta sudut aliran ($\alpha, \beta$) di sisi masuk dan keluar rotor.</p>
  <h4>Poin bahasan</h4><p>Hubungan vektor $\vec{c} = \vec{w} + \vec{U}$; asumsi kecepatan aksial $c_x$ konstan pada analisis <em>mean-line</em>; konvensi sudut diukur dari arah aksial menurut Dixon & Hall. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$U = \omega r$ (m/s): kecepatan keliling sudu; $c$: kecepatan absolut; $w$: kecepatan relatif; $\alpha$: sudut absolut; $\beta$: sudut relatif. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan seluruh komponen segitiga kecepatan stasiun 1 (masuk rotor) dan 2 (keluar rotor) dari data $U, c_x, \alpha_1, \beta_2$. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $U=220\text{ m/s}$, $c_x=140\text{ m/s}$, $\alpha_1=15^\circ$, maka $c_{\theta 1}=37,5\text{ m/s}$, $w_{\theta 1}=182,5\text{ m/s}$, dan $\beta_1=52,5^\circ$. Latihan: lengkapi segitiga kecepatan keluar untuk $\beta_2=30^\circ$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran sekunder tiga dimensi atau lapisan batas dinding ujung (<em>end-wall boundary layer</em>).</p>
  <h4>Keterkaitan</h4><p>Dasar mutlak bagi perhitungan kerja Euler (3B), derajat reaksi (3C), dan analisis <em>diffusion factor</em> (3E).</p>
  <h4>Kesalahan umum</h4><p>Mencampur konvensi sudut terhadap garis aksial dengan konvensi sudut terhadap garis tangensial dari buku teks berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan kerja Euler dan kenaikan suhu stagnasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perubahan komponen kecepatan tangensial (<em>swirl</em>) dengan kerja spesifik poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja spesifik dan kenaikan suhu stagnasi $\Delta T_0$ satu tingkat kompresor aksial menggunakan persamaan Euler.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\Delta h_0 = U(c_{\theta 2}-c_{\theta 1}) = U c_x (\tan\beta_1 - \tan\beta_2)$; hubungan $c_p \Delta T_0 = \Delta h_0$; keterbatasan kenaikan $\Delta T_0$ per tingkat pada kompresor aksial (umumnya 15–35 K subsonik). [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi = \Delta h_0 / U^2$: koefisien beban (<em>stage loading</em>); $\phi = c_x / U$: koefisien aliran. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kenaikan entalpi total dan estimasi rasio tekanan tingkat dari koefisien $\phi$, sudut $\alpha_1, \beta_2$, dan efisiensi tingkat $\eta_{st}$. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $U=220\text{ m/s}$, $c_x=140\text{ m/s}$, $\beta_1=52,5^\circ$, $\beta_2=30^\circ$ memberi $\Delta c_\theta = 101,7\text{ m/s}$, $\Delta h_0 = 22,4\text{ kJ/kg}$, dan $\Delta T_0 = 22,3\text{ K}$ (udara). Latihan: tentukan rasio tekanan tingkat bila $T_{01}=300\text{ K}$ dan $\eta_{st}=0,88$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung variasi distribusi kerja terhadap jari-jari (dibahas pada Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung penumpukan tingkat (<em>stage stacking</em>) pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan rasio tekanan per tingkat setinggi kompresor sentrifugal tanpa mempertimbangkan batas separasi lapisan batas difusi.</p>
  </details>
  <details>
  <summary><h3>C. Derajat reaksi tingkat dan implikasinya</h3></summary>
  <p><strong>Catatan:</strong> Pembagian beban kenaikan tekanan statis antara baris rotor dan baris stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derajat reaksi $R$ dan menjelaskan keunggulan desain simetris $R = 0,50$ pada kompresor aksial.</p>
  <h4>Poin bahasan</h4><p>Definisi $R = (h_2-h_1)/(h_3-h_1)$; kesimetrian segitiga kecepatan pada $R=0,50$ ($\alpha_1=\beta_2, \alpha_2=\beta_1$); meminimalkan risiko separasi dini di salah satu baris sudu. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$R = 1 - \frac{c_{\theta 2}+c_{\theta 1}}{2U} = \frac{c_x}{2U}(\tan\beta_1+\tan\beta_2)$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi apakah kombinasi $\phi, \alpha_1, \beta_2$ menghasilkan derajat reaksi seimbang ($0,45 \le R \le 0,55$ di jari-jari rata-rata). [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\phi=0,636$, $\beta_1=52,5^\circ$, $\beta_2=30^\circ$, diperoleh $R = 0,598$, menunjukkan rotor memikul hampir 60% kenaikan entalpi statis. Latihan: cari $\beta_2$ agar $R=0,50$ pada $\phi=0,60$ dan $\alpha_1=18^\circ$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi radial derajat reaksi hukum <em>free vortex</em> (dibahas di Bab 4).</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi distribusi bilangan Mach relatif pada rotor vs stator dan rugi profil pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira derajat reaksi $R=0$ cocok untuk kompresor aksial padahal akan membebani stator dengan difusi berlebihan.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien aliran dan beban pada diagram Smith-type</h3></summary>
  <p><strong>Catatan:</strong> Peta operasional tak berdimensi untuk menilai proporsi tingkat kompresor aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan titik desain tingkat pada koordinat $\phi\text{--}\psi$ dan memahami trade-off antara efisiensi dan jumlah tingkat.</p>
  <h4>Poin bahasan</h4><p>Nilai tipikal industri: $\phi \approx 0,45\text{--}0,75$, $\psi \approx 0,25\text{--}0,45$; $\psi$ lebih tinggi mengurangi jumlah tingkat namun memperbesar sudut belok dan risiko <em>stall</em>. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi = \phi (\tan\alpha_2 - \tan\alpha_1) = 1 - \phi(\tan\alpha_1 + \tan\beta_2)$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan $(\phi, \psi)$ untuk tingkat berulang (<em>repeating stage</em>) lalu evaluasi apakah desain masih berada di zona efisiensi tinggi. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\phi=0,60$, $\psi=0,35$ memberi $\Delta h_0 = 0,35 U^2$; jika ingin $\Delta T_0$ lebih tinggi tanpa menaikkan $\psi$, $U$ harus dinaikkan dengan konsekuensi kenaikan $M_{1r}$. Latihan: bandingkan jumlah tingkat yang dibutuhkan pada $\psi=0,30$ vs $\psi=0,42$ untuk $\Delta h_{total}=250\text{ kJ/kg}$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis CFD atau peta uji kaskade sudu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri awal tingkat (Bab 4) dengan estimasi batas beban aerodinamika (subbab 3E).</p>
  <h4>Kesalahan umum</h4><p>Memilih $\psi$ terlalu tinggi hanya demi memendekkan poros tanpa memeriksa faktor difusi Lieblein.</p>
  </details>
  <details>
  <summary><h3>E. Faktor difusi Lieblein dan kriteria de Haller</h3></summary>
  <p><strong>Catatan:</strong> Indikator cepat terjadinya separasi aliran lapisan batas akibat perlambatan fluida di dalam saluran sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio de Haller dan faktor difusi Lieblein ($D$-factor) untuk menilai kesehatan aerodinamis baris sudu.</p>
  <h4>Poin bahasan</h4><p>Kriteria de Haller: $w_2/w_1 \ge 0,72$ (awal); faktor difusi Lieblein mempertimbangkan perlambatan kecepatan sekaligus soliditas $\sigma = c/s$; batas empiris $D \le 0,45\text{--}0,60$. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$D = \left(1 - \frac{w_2}{w_1}\right) + \frac{\Delta w_\theta}{2 \sigma w_1}$; $\sigma = \text{chord}/\text{pitch}$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua rancangan sudut defleksi dan soliditas sudu menggunakan $w_2/w_1$ dan $D$-factor; naikkan soliditas bila $D$ melampaui ambang batas. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $w_1=230\text{ m/s}$, $w_2=162\text{ m/s}$ memberi $w_2/w_1=0,704$ (di bawah 0,72, berisiko). Dengan $\Delta w_\theta=101,7\text{ m/s}$ dan $\sigma=1,1$, diperoleh $D = 0,296 + 0,201 = 0,497$ (marginal). Latihan: hitung soliditas minimum agar $D \le 0,45$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan aliran transonik dengan interaksi kejut–lapisan batas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pemodelan kerugian gesek dan separasi tingkat pada Bab 5 serta gejala <em>stall</em> awal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kriteria de Haller tunggal untuk memprediksi <em>stall</em> padahal jarak antar-sudu (soliditas) sangat menentukan beban difusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Variasi Aliran Radial dan Geometri Sudu Multi-Tingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa sudu panjang pada tingkat depan memerlukan puntiran (twist) radial berdasarkan kesetimbangan radial sederhana.</p>
  <details>
  <summary><h3>A. Persamaan kesetimbangan radial sederhana</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan gaya sentrifugal fluida pusaran dengan gradien tekanan statis sepanjang tinggi sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan syarat gradien tekanan radial $\partial P / \partial r = \rho c_\theta^2 / r$ dan implikasinya bagi kecepatan aksial $c_x(r)$.</p>
  <h4>Poin bahasan</h4><p>Kondisi tanpa komponen kecepatan radial berarti ($c_r \approx 0$); bentuk energi konstan $\partial h_0/\partial r = 0$ menghasilkan persamaan radial kecepatan tangensial dan aksial. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{\rho}\frac{dP}{dr} = \frac{c_\theta^2}{r}$; $c_x \frac{dc_x}{dr} + \frac{c_\theta}{r}\frac{d(rc_\theta)}{dr} = 0$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi distribusi kecepatan $c_x(r)$ dari pangkal (<em>hub</em>) hingga ujung (<em>tip</em>) berdasarkan hukum distribusi pusaran $c_\theta(r)$ yang dipilih. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rasio $\nu=0,55$ di tingkat pertama, kecepatan keliling ujung sudu 1,82 kali lipat pangkal sehingga tanpa puntiran sudut sudu akan terjadi insidensi parah. Latihan: turunkan nilai $c_\theta$ di <em>hub</em> dan <em>tip</em> untuk $r c_\theta = \text{konstan}$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan kesetimbangan radial penuh (<em>streamline curvature</em>) dengan kelengkungan garis arus meridional.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan antara analisis <em>mean-line</em> (Bab 3) dan perancangan geometri tingkat depan hingga belakang (Bab 4C–4E).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan segitiga kecepatan jari-jari rata-rata berlaku seragam dari pangkal ke ujung pada tingkat dengan rasio $\nu \lt 0,75$.</p>
  </details>
  <details>
  <summary><h3>B. Desain free vortex versus forced vortex</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan implikasi sudut puntir sudu, derajat reaksi di pangkal, dan kehilangan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik aerodinamis hukum <em>free vortex</em> ($r c_\theta = C$) dan distribusi <em>forced/constant reaction</em>.</p>
  <h4>Poin bahasan</h4><p><em>Free vortex</em> mempertahankan $c_x$ konstan terhadap jari-jari tetapi membuat $R_{hub}$ turun drastis (bisa negatif bila terlalu rendah); <em>forced vortex</em> dan <em>half-vortex</em> mengurangi puntiran sudu dan menjaga $R_{hub} \ge 0,2$. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$R(r) = 1 - (1 - R_m)(r_m/r)^2$ (untuk <em>free vortex</em> dengan $\Delta h_0$ konstan). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $R_{hub}$ dari nilai $R_m$ dan $\nu = r_{hub}/r_{tip}$; bila $R_{hub}$ terlalu kecil atau $M_{1r,tip}$ terlalu tinggi, terapkan distribusi pusaran alternatif. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $R_m=0,50$ dan $\nu=0,55$, rasio $(r_m/r_{hub})^2 = (0,775/0,55)^2 = 1,986$, sehingga $R_{hub} = 1 - 0,50(1,986) = 0,007$ (nyaris nol!). Latihan: cari $\nu$ minimum agar $R_{hub} \ge 0,25$ pada desain <em>free vortex</em> dengan $R_m=0,55$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan optimasi sudut tiga dimensi CFD untuk pengendalian kebocoran ujung (<em>tip leakage</em>).</p>
  <h4>Keterkaitan</h4><p>Menentukan batasan rasio $\nu$ di tingkat awal kompresor aksial berkapasitas besar.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan <em>free vortex</em> murni pada sudu sangat panjang sehingga derajat reaksi pangkal bernilai negatif dan memicu <em>hub stall</em>.</p>
  </details>
  <details>
  <summary><h3>C. Kontraksi anulus meridional dan tipe geometri saluran</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana luas penampang aliran mengecil dari tingkat pertama hingga terakhir seiring meningkatnya densitas gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lintasan anulus (diameter luar konstan, jari-jari rata-rata konstan, atau diameter dalam konstan) guna menjaga $c_x$ stabil.</p>
  <h4>Poin bahasan</h4><p>Persamaan kontinuitas $\dot{m} = \rho_x c_x A_x$; pilihan <em>constant outer diameter</em> (umum di industri karena mudah dibuat rumah silinder/konis), <em>constant mean radius</em>, atau <em>constant inner diameter</em>. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$A_x = \pi (r_{tip}^2 - r_{hub}^2) = 2\pi r_m h_{blade}$; $h_{blade}$: tinggi sudu. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tinggi sudu $h_{blade}$ pada setiap tingkat dari stasiun 1 hingga $N$ berdasarkan kenaikan densitas $\rho$ dan target kecepatan aksial $c_x$. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika densitas naik 5 kali lipat dari tingkat 1 ke tingkat 12 dengan $c_x$ tetap dan $r_m$ konstan, maka tinggi sudu menyusut 5 kali lipat. Latihan: periksa batas praktis tinggi sudu minimum (umumnya $\ge 20\text{--}25\text{ mm}$) agar rugi celah ujung tidak dominan. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang kekuatan struktur sambungan akar sudu (<em>dovetail/fir-tree</em>).</p>
  <h4>Keterkaitan</h4><p>Langsung menyediakan luas anulus $A_i$ untuk perhitungan <em>stage stacking</em> pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rasio celah ujung terhadap tinggi sudu membengkak di tingkat terakhir akibat menyusutnya $h_{blade}$ secara berlebihan.</p>
  </details>
  <details>
  <summary><h3>D. Sudu pemandu masuk (IGV) dan stator variabel (VSV)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme mekanis dan aerodinamis untuk memperlebar rentang stabilitas kompresor aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana rotasi IGV dan VSV tingkat depan menggeser sudut masuk $\alpha_1$ guna mencegah <em>stall</em> pada beban parsial dan kecepatan rendah.</p>
  <h4>Poin bahasan</h4><p>Pengaturan <em>pre-swirl</em> positif mengurangi sudut serang relatif dan beban kerja tingkat depan; aktuator mekanis <em>unison ring</em> penggerak VSV serentak di 4–6 tingkat awal; penjadwalan bukaan VSV terhadap kecepatan terkoreksi. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{corr} = N / \sqrt{T_1 / T_{ref}}$: kecepatan putar terkoreksi; $\Delta\alpha_{IGV}$: perubahan sudut putar IGV. [S-1], [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot efek pemutaran IGV $+15^\circ$ pada segitiga kecepatan tingkat 1 di aliran 75% desain untuk menunjukkan penurunan insidensi rotor. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada saat <em>startup</em> 70% kecepatan, tingkat depan mengalami insidensi positif tinggi; menutup VSV beberapa derajat memindahkan garis operasi menjauhi zona <em>surge</em>. Latihan: bandingkan efisiensi beban parsial antara <em>throttling</em> isap dan regulasi VSV. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan servo-hidrolik penggerak <em>unison ring</em> maupun algoritma PLC penjadwalan VSV.</p>
  <h4>Keterkaitan</h4><p>Berperan sentral pada Bab 8 (pengendalian kapasitas) dan Bab 12 (<em>startup/shutdown</em> stasiun).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>hysteresis/backlash</em> tautan mekanis VSV yang menyebabkan sudut antar-baris sudu tidak seragam dan memicu ketidakstabilan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh bilangan Reynolds, kekasaran permukaan, dan fouling</h3></summary>
  <p><strong>Catatan:</strong> Penurunan performa tingkat akibat endapan partikel di udara atau hidrokarbon pada sudu kompresor aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai sensitivitas kompresor aksial terhadap <em>fouling</em> permukaan sudu serta kebutuhan filtrasi udara masuk.</p>
  <h4>Poin bahasan</h4><p>Erosi dan penumpukan kotoran meningkatkan kekasaran permukaan, menebalkan lapisan batas, menaikkan rugi tekanan, dan mempersempit margin <em>surge</em> secara progresif; koreksi efisiensi berbasis bilangan Reynolds tali busur $Re_c$. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$Re_c = \rho w_1 c / \mu$: bilangan Reynolds berbasis <em>chord</em> sudu; $k_s/c$: kekasaran relatif permukaan. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva performa bersih dan ter-<em>fouling</em> untuk memperkirakan kapan jadwal pencucian <em>online/offline</em> harus dieksekusi sebelum margin <em>surge</em> menipis. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan efisiensi politropik 3% akibat <em>fouling</em> pada kompresor aksial 15 MW meningkatkan biaya listrik tahunan ratusan ribu dolar AS. Latihan: identifikasi parameter operasional DCS yang paling sensitif terhadap <em>fouling</em> awal. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi kimia cairan pencuci sudu (<em>detergent wash</em>) atau standar filter ISO 16890 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan Bab 15 (filtrasi udara ASU), Bab 19 (uji berkala), dan Bab 20 (pemeliharaan prediktif).</p>
  <h4>Kesalahan umum</h4><p>Mengira pencucian <em>online</em> selalu mampu mengembalikan 100% performa padahal endapan berminyak di tingkat tengah sering memerlukan pencucian <em>offline</em> (<em>crank wash</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rugi Aerodinamika, Efisiensi Tingkat, dan Batas Kompresibel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan sumber kehilangan energi di dalam tingkat aksial agar engineer dapat mengevaluasi performa aktual dan batas efisiensi.</p>
  <details>
  <summary><h3>A. Rugi profil sudu dan kaskade (profile loss)</h3></summary>
  <p><strong>Catatan:</strong> Gesekan lapisan batas pada permukaan hisap dan tekan serta tebal jejak (<em>wake</em>) di tepi belakang sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan komponen rugi profil kaskade dan hubungannya dengan sudut insidensi ($i$) serta ketebalan relatif sudu.</p>
  <h4>Poin bahasan</h4><p>Koefisien rugi tekanan total $\omega_p = (P_{01r}-P_{02r})/(P_{01r}-P_1)$; bentuk kurva <em>bucket</em> rugi terhadap sudut insidensi; pengaruh titik transisi laminar ke turbulen. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$i = \beta_1 - \beta_{1,blade}$: sudut insidensi; $\delta = \beta_2 - \beta_{2,blade}$: sudut deviasi; $\omega_p$: koefisien rugi tekanan total. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data korelasi kaskade (mis. Howell/Lieblein) untuk membaca kenaikan drastis $\omega_p$ ketika $|i - i_{opt}| \gt 4^\circ\text{--}6^\circ$. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kondisi desain ($i \approx i_{opt}$), $\omega_p$ bernilai sekitar 0,035; jika insidensi naik $+7^\circ$ akibat penurunan aliran, $\omega_p$ melonjak lebih dari 2 kali lipat. Latihan: estimasi penurunan efisiensi tingkat akibat lonjakan $\omega_p$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus korelasi Lieblein untuk ratusan variasi keluarga airfoil NACA 65.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa kurva efisiensi kompresor aksial jatuh tajam di luar titik desain (Bab 6–7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sudut deviasi $\delta$ sehingga mengira gas keluar sejajar sempurna dengan sudut logam tepi belakang sudu.</p>
  </details>
  <details>
  <summary><h3>B. Rugi aliran sekunder dan celah ujung (tip clearance loss)</h3></summary>
  <p><strong>Catatan:</strong> Pusaran kebocoran ujung sudu akibat beda tekanan sisi tekan–isap dan rugi lapisan batas dinding anulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai seberapa besar celah radial ujung sudu menurunkan efisiensi dan margin <em>surge</em> kompresor aksial.</p>
  <h4>Poin bahasan</h4><p>Kebocoran ujung menghasilkan <em>tip leakage vortex</em> yang menyumbat lorong aliran ujung; kenaikan 1% pada rasio celah terhadap tinggi sudu ($t_c/h$) dapat memangkas efisiensi ~1–2% sekaligus menggeser batas <em>stall</em> ke aliran lebih besar. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau = t_c / h_{blade}$: rasio celah ujung terhadap tinggi sudu; $\omega_{sec}$: koefisien rugi sekunder. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi sensitivitas efisiensi terhadap pelebaran celah ujung akibat gesekan (<em>rub</em>) atau erosi partikel di tingkat akhir yang bersudu pendek. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tinggi sudu tingkat akhir 25 mm, celah ujung 0,75 mm sudah berarti $\tau = 3,0\%$; setiap tambahan 0,25 mm berdampak jauh lebih parah dibanding di tingkat 1 ($h=180\text{ mm}$). Latihan: hitung dampak ekonomis kenaikan celah 0,3 mm pada kompresor 12 MW. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain lapisan gesek abradable secara metalurgis.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemantauan getaran/gesekan rotor dan strategi overhaul pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan toleransi celah ujung radial seragam dari tingkat 1 hingga tingkat terakhir tanpa mempertimbangkan perbedaan tinggi sudu.</p>
  </details>
  <details>
  <summary><h3>C. Rugi gelombang kejut pada tingkat transonik</h3></summary>
  <p><strong>Catatan:</strong> Rugi entropi mendadak akibat interaksi gelombang kejut dengan lapisan batas permukaan hisap sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana peningkatan bilangan Mach relatif di atas kritis memunculkan rugi kejut dan membatasi rasio tekanan.</p>
  <h4>Poin bahasan</h4><p><em>Drag divergence Mach number</em>; pembentukan <em>passage shock</em>; peningkatan rugi tekanan total drastis ketika $M_{1r} \gt 1,15$; risiko <em>shock-induced separation</em>. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{crit}$: bilangan Mach kritis; $\Delta s_{shock}$: kenaikan entropi melintasi gelombang kejut. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah tingkat depan beroperasi di bawah atau di atas $M_{crit}$ dan periksa dampaknya saat suhu ambient turun (kecepatan suara $a_1$ mengecil sehingga $M_{1r}$ naik). [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan suhu udara masuk dari 30 °C ke 0 °C menurunkan kecepatan suara sekitar 5%, sehingga pada rpm konstan bilangan Mach ujung sudu naik dari 1,03 ke 1,08. Latihan: evaluasi perlunya pembatasan rpm atau penyesuaian IGV pada cuaca dingin. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi CFD kompresibel Navier–Stokes tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas <em>choke</em> pada Bab 6 dengan efek termodinamika suhu ambient rendah di Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira kinerja udara dingin selalu hanya menguntungkan tanpa memeriksa kenaikan $M_{1r}$ dan lonjakan daya poros penggerak.</p>
  </details>
  <details>
  <summary><h3>D. Efek <em>choke</em> (<em>stonewall</em>) pada laju aliran tinggi</h3></summary>
  <p><strong>Catatan:</strong> Kondisi batas aliran massa maksimum ketika leher saluran antar-sudu mencapai bilangan Mach 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penyebab fisik batas aliran maksimum pada peta kompresor aksial dan dampaknya terhadap kurva efisiensi.</p>
  <h4>Poin bahasan</h4><p>Pada laju aliran sangat tinggi, insidensi bernilai negatif besar dan luas leher (<em>throat area</em>) mencapai kondisi sonik ($M=1$); peningkatan aliran lebih lanjut tidak mungkin terjadi pada kecepatan putar konstan, menyebabkan penurunan tajam rasio tekanan. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_{max}$: laju aliran massa tercekik (<em>choked</em>); $A^*$: luas leher kritis antar-sudu. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan apakah turunnya tekanan keluar di sisi kanan peta disebabkan oleh naiknya aliran melewati batas <em>choke</em> atau oleh kerusakan mekanis/<em>blow-off</em> terbuka. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat stasiun mengalami kehilangan tekanan balik (<em>depressurization</em>) pipa keluar, kompresor aksial terdorong ke kanan mendekati <em>stonewall</em> yang ditandai suara bising frekuensi tinggi dan efisiensi anjlok. Latihan: jelaskan tindakan proteksi cepat untuk menarik titik operasi kembali ke zona desain. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan korelasi rasio <em>throat-to-inlet</em> khusus profil sudu berpaten.</p>
  <h4>Keterkaitan</h4><p>Membentuk batas kanan peta operasi pada Bab 7 dan skenario gangguan stasiun pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyangka operasi jauh di sisi kanan (jauh dari <em>surge</em>) selalu aman tanpa memantau arus motor/turbin dan potensi <em>stonewall</em>.</p>
  </details>
  <details>
  <summary><h3>E. Neraca rugi keseluruhan dan konversi ke efisiensi politropik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan rugi profil, sekunder, celah ujung, dan kejut ke dalam efisiensi tingkat tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan seluruh komponen koefisien rugi $\omega_{tot}$ menjadi perkiraan efisiensi isentropik dan politropik tingkat.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan $\omega_{tot} = \omega_p + \omega_{sec} + \omega_{tip} + \omega_{shock}$; hubungan linier awal antara kenaikan rugi tekanan total dan penurunan efisiensi tingkat; konversi ke $\eta_{p,st}$. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{st} \approx 1 - \frac{\omega_{tot} \cdot (w_1^2/2)}{c_p \Delta T_0}$ (pendekatan orde pertama untuk gas berkecepatan rendah/menengah). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel dekomposisi rugi satu tingkat untuk mengidentifikasi kontributor kerugian terbesar yang paling layak ditingkatkan pada program <em>retrofit</em>. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\omega_{tot}=0,065$, $w_1=210\text{ m/s}$, dan $\Delta h_0=22\text{ kJ/kg}$, diperoleh penurunan efisiensi sekitar 1 - (0,065 × 22,05 / 22) ≈ 0,935 (atau ~93,5% sebelum rugi tambahan difusor). Latihan: hitung ulang jika $\omega_{tip}$ naik akibat keausan dari 0,02 ke 0,045. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan perpindahan panas lintas cakram rotor atau rugi <em>windage</em> di dalam rongga belakang.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup analisis aerodinamika tingkat tunggal sebelum masuk ke penumpukan multi-tingkat di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi tekanan pada nosel masuk dan difusor keluar sehingga melebih-lebihkan efisiensi flensa-ke-flensa kompresor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penumpukan Tingkat (Stage Stacking) dan Operasi Off-Design</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa tingkat depan dan tingkat belakang bekerja berbeda jauh ketika kompresor aksial keluar dari kecepatan atau aliran desain.</p>
  <details>
  <summary><h3>A. Metode penumpukan tingkat satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta keseluruhan kompresor multi-tingkat dari karakteristik tiap tingkat tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan perhitungan <em>stage stacking</em> berurutan dari stasiun masuk tingkat 1 hingga keluar tingkat terakhir.</p>
  <h4>Poin bahasan</h4><p>Output suhu, tekanan, densitas, dan $c_x$ dari tingkat $k$ menjadi kondisi masuk tingkat $k+1$; pemakaian kurva karakteristik $\phi\text{--}\psi$ dan $\phi\text{--}\eta$ per tingkat untuk memprediksi kurva total. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_{k+1} = \phi_k \frac{\rho_k A_k}{\rho_{k+1} A_{k+1}} \frac{U_k}{U_{k+1}}$ (relasi kontinuitas antar-tingkat). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lembar kerja iteratif untuk 3–4 tingkat pertama: hitung $\phi$, baca $\psi$ dan $\eta$, perbarui $T_0, P_0, \rho$, lalu lanjutkan ke tingkat berikutnya. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila aliran masuk dikurangi 5% di bawah desain, kerapatan keluar tingkat awal turun sehingga $\phi$ tingkat belakang turun lebih drastis dibanding tingkat depan pada kecepatan rendah—efek amplifikasi berantai. Latihan: jalankan 3 langkah penumpukan tingkat sederhana dengan spreadsheet. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan <em>radial mixing</em> maupun umpan balik gelombang tekanan tak tunak antar-tingkat.</p>
  <h4>Keterkaitan</h4><p>Fondasi langsung dalam membaca peta kompresor keseluruhan pada Bab 7 dan kebutuhan <em>bleed valve</em> di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan rasio tekanan setiap tingkat secara aditif bukannya perkalian berantai ($\Pi_{tot} = \prod \Pi_k$).</p>
  </details>
  <details>
  <summary><h3>B. Ketidakcocokan tingkat pada kecepatan rendah</h3></summary>
  <p><strong>Catatan:</strong> Fenomena klasik mengapa tingkat depan mengalami <em>stall</em> sedangkan tingkat belakang mendekati <em>choke</em> saat <em>startup</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mekanisme <em>front-stage stall / rear-stage choking</em> pada kompresor rasio tekanan tinggi di kecepatan putar parsial.</p>
  <h4>Poin bahasan</h4><p>Pada kecepatan rendah, kompresi tingkat awal tidak cukup menaikkan densitas sesuai rancangan luas anulus menyempit; volume gas masuk tingkat belakang terlalu besar sehingga $c_x$ melaju cepat (<em>choke</em>), membatasi aliran masuk ke tingkat depan (<em>stall</em>). [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$N/N_{des} \lt 0,80$: zona kritis ketidakcocokan tingkat pada kompresor aksial multi-tingkat berasio tekanan tinggi. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis pergeseran $\phi_1$ (ke kiri/rendah) dan $\phi_N$ (ke kanan/tinggi) pada kecepatan 70% desain untuk merencanakan kebutuhan VSV dan katup buang antartingkat (<em>interstage bleed</em>). [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor aksial 12 tingkat saat 65% rpm memerlukan pembukaan <em>bleed</em> tengah (~tingkat 5 dan 8) untuk membuang kelebihan volume sehingga tingkat depan kembali mendapat aliran cukup. Latihan: gambar pergeseran titik operasi tingkat 1, 6, dan 12 pada satu peta $\phi\text{--}\psi$. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika gelombang <em>rotating stall</em> sel tunggal/multi-sel (dibahas pada Buku 81).</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur <em>startup</em> aman pada Bab 12 dan penjadwalan VSV/<em>bleed</em>.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menahan kompresor aksial berasio tekanan tinggi pada 60–75% kecepatan tanpa membuka <em>bleed</em> atau menutup VSV.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakcocokan tingkat pada kecepatan berlebih (overspeed)</h3></summary>
  <p><strong>Catatan:</strong> Pembalikan pola di mana tingkat belakang terdorong ke batas <em>stall</em> ketika laju putar melewati desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran aliran antar-tingkat ketika kecepatan melebihi 100% desain dan risikonya terhadap stabilitas tingkat akhir.</p>
  <h4>Poin bahasan</h4><p>Pada rpm berlebih, rasio tekanan tingkat awal melampaui desain sehingga gas masuk tingkat akhir menjadi jauh lebih padat; $c_x$ tingkat akhir turun ke kiri menuju batas <em>stall</em>. [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Pi_{front} \gt \Pi_{des} \implies \rho_{rear} \gt \rho_{des} \implies \phi_{rear} \downarrow$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi batas kecepatan maksimum kontinu (MCOS) dan batas <em>trip overspeed</em> API 617/670 terhadap margin <em>surge</em> tingkat akhir. [S-2], [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan 105%, peningkatan densitas tingkat awal mendorong tingkat terakhir memasuki daerah rugi tinggi bahkan saat aliran masuk total tampak aman. Latihan: bandingkan dampak kenaikan rpm +5% pada tingkat 1 dan tingkat akhir. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan sentrifugal patah akar sudu pada <em>overspeed</em> (dibahas di ranah perancangan mekanis).</p>
  <h4>Keterkaitan</h4><p>Menentukan batas atas kurva kecepatan pada peta operasi Bab 7 dan proteksi <em>overspeed</em> Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan kecepatan selalu menambah kapasitas dan stabilitas di seluruh tingkat tanpa mengecek tingkat belakang.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan interstage bleed valves</h3></summary>
  <p><strong>Catatan:</strong> Strategi mekanis membuang sebagian gas di tingkat menengah untuk menyelamatkan tingkat depan saat akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penempatan, ukuran awal, dan logika pembukaan katup buang antartingkat (<em>bleed</em>) selama <em>startup</em> dan <em>unload</em>.</p>
  <h4>Poin bahasan</h4><p>Penempatan tipikal di sepertiga hingga setengah perjalanan tingkat kompresi; hubungan laju aliran <em>bleed</em> terhadap penurunan <em>backpressure</em> tingkat depan; kebisingan dan kebutuhan peredam (<em>silencer</em>) pada pembuangan ke atmosfer. [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$m_{bleed} / m_{in}$: fraksi massa gas yang dibuang (sering 10–30% selama transisi kecepatan kritis). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dampak pembukaan <em>bleed</em> pada penurunan tekanan antara tingkat $k$ dan $k+1$ serta kenaikan sementara kebutuhan daya per ton gas produk. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuka dua katup <em>bleed</em> 15% pada tingkat 5 saat <em>startup</em> menghilangkan dengung awal dan menstabilkan kenaikan rpm melewati kecepatan 75–85%. Latihan: identifikasi alasan penutupan <em>bleed</em> harus bertahap, bukan mendadak. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang peredam bising akustik (<em>muffler</em>) pembuangan uap/udara.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap utama strategi <em>anti-surge</em> dan <em>blow-off</em> di Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menutup katup <em>bleed</em> terlalu dini sebelum kecepatan operasi nominal tercapai sehingga langsung memicu lonjakan ke daerah <em>surge</em>.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu gas masuk dan koreksi kecepatan aerodinamis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa performa kompresor aksial tidak boleh dibaca dari rpm mekanis mentah tanpa koreksi suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi kecepatan mekanis $N$ dan laju aliran $\dot{m}$ ke besaran terkoreksi standar untuk memetakan operasi lintas musim.</p>
  <h4>Poin bahasan</h4><p>Koreksi kecepatan $N_{corr}$ dan laju aliran massa terkoreksi $\dot{m}_{corr}$ menjaga keserupaan bilangan Mach pada peta performa; pengaruh penurunan suhu ambient (musim dingin) menaikkan $N_{corr}$ efektif. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{corr} = N \sqrt{\frac{T_{ref}}{T_1}}$; $\dot{m}_{corr} = \dot{m} \frac{P_{ref}}{P_1} \sqrt{\frac{T_1}{T_{ref}}}$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik operasi terkoreksi pada dua kondisi ekstrem musim panas dan dingin agar posisi sebenarnya terhadap garis <em>surge</em> terbaca akurat. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor berputar 3.000 rpm tetap pada $T_1=273\text{ K}$ ($T_{ref}=288\text{ K}$) memiliki $N_{corr} = 3.081\text{ rpm}$ (+2,7% lebih cepat secara aerodinamis). Latihan: hitung $\dot{m}_{corr}$ untuk udara masuk 35 °C pada 0,98 bar(a). [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan koreksi gas nyata multi-komponen kompleks selain referensi PTC 10-2022.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan utama invariansi garis kontrol anti-<em>surge</em> di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengatur <em>setpoint</em> batas <em>surge</em> berbasis aliran massa mentah tanpa kompensasi suhu dan tekanan isap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peta Performa Kompresor Aksial dan Sistem Jaringan Pipa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca, mengoreksi, dan mengawinkan peta performa kompresor dengan kurva resistansi jaringan proses.</p>
  <details>
  <summary><h3>A. Membaca peta performa head–flow dan pressure ratio</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan sumbu, garis kecepatan tetap, kontur efisiensi, batas <em>surge</em>, dan batas <em>choke</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak titik desain, efisiensi politropik, daya poros, dan jarak aman dari <em>surge</em> pada peta vendor API 617.</p>
  <h4>Poin bahasan</h4><p>Format sumbu: rasio tekanan $\Pi$ atau <em>polytropic head</em> $H_p$ versus aliran volumetrik aktual isap $\dot{V}_1$ atau aliran terkoreksi; kontur efisiensi membentuk elips di sekitar BEP; garis kontrol VSV pada kompresor kecepatan konstan. [S-2], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$H_p = h_p / g$ (m): head politropik; BEP: <em>best efficiency point</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan 4 koordinat kunci dari peta vendor (<em>guaranteed point</em>, <em>rated point</em>, <em>normal point</em>, dan <em>surge point</em> pada rpm/sudut VSV yang sama). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aliran desain 32 m³/s dan $\Pi=4,2$, titik <em>surge</em> berada di 27,8 m³/s sehingga margin <em>surge</em> aliran adalah $(32-27,8)/32 = 13,1\%$. Latihan: baca ulang margin jika tekanan buang naik 8%. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan peta CFD mentah dari nol.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi perancangan garis <em>anti-surge</em> pada Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Mengukur margin <em>surge</em> secara vertikal (tekanan) dan horizontal (aliran) secara tertukar tanpa mendefinisikan basisnya.</p>
  </details>
  <details>
  <summary><h3>B. Kurva resistansi sistem proses dan titik operasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keseimbangan hidraulik/pneumatik antara kompresor aksial dan jaringan pipa atau reaktor hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan kurva hambatan sistem (tekanan statis + rugi gesek kuadratik) dan menemukan titik potong stabil dengan kurva kompresor.</p>
  <h4>Poin bahasan</h4><p>Model $\Delta P_{sys} = \Delta P_{static} + K \dot{V}^2$; perbedaan perilaku sistem dominan-gesek (pipa gas panjang) versus sistem dominan-tekanan statis (kolom distilasi/ASU/reaktor bertekanan tetap). [S-1], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$K$: koefisien resistansi jaringan pipa; $\Delta P_{static}$: selisih tekanan statis batas hilir–hulu. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar dua kurva sistem berbeda (statis tinggi vs gesek murni) pada peta kompresor untuk melihat mana yang lebih cepat memotong garis <em>surge</em> saat aliran turun. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem dengan $\Delta P_{static}$ tinggi (seperti header udara bertekanan konstan 6 bar), kurva sistem sangat datar sehingga sedikit penurunan kapasitas segera mendekati garis <em>surge</em>. Latihan: hitung perubahan titik operasi bila katup hilir ditutup parsial. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis transien gelombang tekanan pipa berpanjang kilometer (<em>pipeline transient hydraulic</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu penting strategi kontrol kapasitas (Bab 8) dan respons <em>recycle</em> (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan titik operasi kompresor akan mengikuti garis resistansi kuadratik melewati titik nol padahal sistem proses memiliki tekanan statis tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Margin surge versus margin stonewall</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan jarak aman di kedua ujung kurva performa agar mesin fleksibel terhadap variasi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan definisi margin <em>surge</em> aliran ($SM_Q$) dan margin head/tekanan ($SM_H$).</p>
  <h4>Poin bahasan</h4><p>Definisi standar industri $SM_Q = (Q_{op}-Q_{surge})/Q_{op}$ atau terhadap $Q_{surge}$; API 617 menetapkan persyaratan jaminan <em>turndown</em> dan stabilitas; pentingnya margin <em>stonewall</em> untuk lonjakan aliran darurat. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$SM_Q = \frac{Q_{op}-Q_{surge}}{Q_{op}} \times 100\%$; $S_s = \frac{H_{p,surge}/Q_{surge}^2}{H_{p,op}/Q_{op}^2} - 1$. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan definisi $SM_Q$ dan parameter invarian $S_s$ pada dua kecepatan putar berbeda agar garis kontrol memiliki jarak pengaman konsisten. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $Q_{op}=30\text{ m³/s}$ dan $Q_{surge}=25,5\text{ m³/s}$, maka $SM_Q=15\%$; untuk operasi stabil di luar jangkauan katup anti-<em>surge</em>, biasanya disisakan margin tambahan 8–12% (<em>control margin</em>). Latihan: hitung perubahan $SM_Q$ saat laju aliran turun 10% akibat pengurangan beban pabrik. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang batas alarm trip API 670 (dibahas di Bab 11).</p>
  <h4>Keterkaitan</h4><p>Langsung diterjemahkan menjadi <em>Surge Control Line</em> (SCL) pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan titik operasi aman hanya karena $SM_Q$ 10% padahal instrumen laju aliran memiliki ketidakpastian dan osilasi $\pm 4\%$.</p>
  </details>
  <details>
  <summary><h3>D. Operasi paralel dan seri kompresor aksial</h3></summary>
  <p><strong>Catatan:</strong> Kaidah pembagian beban (<em>load sharing</em>) dan risiko satu unit masuk <em>surge</em> saat dijalankan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis interaksi kurva gabungan dua kompresor paralel atau seri serta perlunya sistem anti-<em>surge</em> terkoordinasi.</p>
  <h4>Poin bahasan</h4><p>Paralel: tekanan header sama, aliran dijumlahkan; risiko <em>chasing</em> dan satu mesin memikul beban lebih besar hingga mesin lainnya terdorong ke <em>surge</em>; seri: aliran massa sama, rasio tekanan dikalikan. [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{dis,1} = P_{dis,2}$; $\dot{V}_{tot} = \dot{V}_1 + \dot{V}_2$ (paralel). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan skenario dua kompresor paralel tidak identik ketika beban total turun: identifikasi unit mana yang lebih dahulu menyentuh SCL. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua kompresor udara paralel berkapasitas sama, perbedaan sudut kalibrasi VSV sebesar 2° saja cukup membuat unit A beroperasi di 52% beban dan unit B terdorong mendekati batas <em>surge</em>. Latihan: rumuskan urutan <em>start/stop</em> unit kedua saat demand turun. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang logika algoritma <em>decoupling load-sharing</em> PLC (ranah otomasi).</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan aplikasi stasiun pipa gas dan ASU multi-train (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan dua kompresor paralel pada satu katup anti-<em>surge</em> bersama sehingga ketidakseimbangan tekanan tidak terdeteksi cepat.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh variasi berat molekul gas pada peta performa</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perubahan komposisi gas proses menggeser kurva $\Pi$ secara dramatis meskipun head politropik hampir sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran rasio tekanan dan daya ketika berat molekul ($MW$) gas berubah di stasiun kompresi.</p>
  <h4>Poin bahasan</h4><p>Secara pendekatan, kurva head politropik $H_p\text{--}\dot{V}$ relatif tidak berubah, tetapi $\Pi = \left[1 + \frac{g H_p (n-1)}{n Z R_u T_1 / MW}\right]^{n/(n-1)}$ sangat peka terhadap $MW$; gas lebih berat menaikkan $\Pi$ dan daya poros. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$MW$ (kg/kmol): berat molekul campuran gas; $R_u = 8,314\text{ kJ/(kmol·K)}$. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang rasio tekanan $\Pi$ dan daya poros bila $MW$ gas pipa naik dari 18 menjadi 20 kg/kmol pada suhu isap dan head tetap. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan $MW$ sebesar 11% menyebabkan kenaikan $\Pi$ signifikan dan potensi kelebihan beban (<em>overload</em>) pada turbin penggerak jika kecepatan tidak dikurangi. Latihan: identifikasi parameter instrumen apa yang wajib ditambahkan jika komposisi gas berfluktuasi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kromatografi gas daring (<em>online gas chromatograph</em>) secara instrumental.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama algoritma garis anti-<em>surge</em> terkompensasi berat molekul pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kurva rasio tekanan terhadap aliran volumetrik tetap ketika komposisi gas tidak konstan (mis. gas kilang/<em>associated gas</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Deteksi Dini Gejala Aliran Minimum dan Pra-Surge</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada gejala operasional dan sinyal instrumen yang mendahului terjadinya <em>surge</em> penuh agar stasiun dapat bereaksi sebelum kerusakan.</p>
  <details>
  <summary><h3>A. Indikator tekanan, aliran, dan arus penggerak</h3></summary>
  <p><strong>Catatan:</strong> Tanda-tanda awal di ruang kontrol DCS ketika kompresor aksial mulai mendekati batas stabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola sinyal pra-<em>surge</em> pada laju aliran isap/tekan, rasio tekanan, serta fluktuasi daya/arus penggerak.</p>
  <h4>Poin bahasan</h4><p>Penurunan $\Delta P$ nosel aliran; kenaikan fluktuasi berfrekuensi rendah (<em>noise floor</em>) tekanan keluar; suara dengung periodik; penurunan tajam arus/torsi penggerak sesaat jika aliran mulai membalik. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P_{fe}$: beda tekanan elemen aliran (orifis/venturi); $\sigma_P$: deviasi standar tekanan buang. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks pemantauan tren 5 detik–1 menit untuk membedakan gangguan beban normal dari pendekatan batas <em>surge</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: osilasi aliran $\pm 3\%$ yang diikuti kenaikan fluktuasi tekanan keluar sebelum menyentuh SCL menandakan perlunya verifikasi bukaan katup <em>recycle</em>. Latihan: urutkan 4 sinyal berdasarkan kecepatan respons terhadap gangguan aliran minimum. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika gelombang histeresis <em>surge</em> atau <em>rotating stall</em> mendalam (milik Buku 81).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar masukan instrumen untuk sistem kontrol anti-<em>surge</em> di Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan rata-rata pembacaan 1 menit di DCS sehingga lonjakan pra-<em>surge</em> berdurasi 1–2 detik tidak terlihat operator.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan kenaikan suhu buang dan profil termal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa efisiensi yang merosot saat pra-<em>surge</em> tampak sebagai kenaikan suhu keluar abnormal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara kerja aerodinamis yang terbuang akibat aliran resirkulasi dan lonjakan suhu gas buang $T_2$.</p>
  <h4>Poin bahasan</h4><p>Pada aliran minimum atau resirkulasi internal, energi mekanis poros terkonversi menjadi panas di dalam gas; kenaikan $T_2$ tajam dapat mengancam integritas material sudu/bantalan serta memicu batas suhu tinggi. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_{act} / \Delta T_s = 1/\eta_s$: lonjakan rasio kenaikan suhu saat efisiensi anjlok. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau selisih antara $T_2$ terukur dan $T_2$ prediksi politropik berdasarkan rasio tekanan aktual; lonjakan selisih $\gt 10\text{--}15\text{ K}$ menandakan resirkulasi atau <em>fouling</em> berat. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor yang beroperasi terlalu lama pada katup <em>recycle</em> tanpa <em>intercooler/aftercooler</em> di jalur daur ulang akan mengalami peningkatan suhu isap $T_1$ berantai hingga <em>trip</em> suhu tinggi. Latihan: jelaskan mengapa titik tap <em>recycle</em> harus diambil setelah <em>aftercooler</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sensor RTD/termokopel khusus tahan getaran tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pendinginan <em>aftercooler</em> (Bab 14) dengan loop daur ulang anti-<em>surge</em> (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jalur <em>recycle</em> tanpa pendingin sehingga gas panas terkompresi terus diputar balik dan memicu kenaikan suhu eksponensial.</p>
  </details>
  <details>
  <summary><h3>C. Gejala akustik dan sinyal getaran awal non-spektral</h3></summary>
  <p><strong>Catatan:</strong> Tanda-tanda fisik yang dapat dikenali operator di lantai mesin dan melalui pembacaan getaran keseluruhan (<em>overall vibration</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bunyi desis/dengung rendah pra-<em>surge</em> dan lonjakan amplitudo getaran radial/aksial keseluruhan sebagai alarm awal.</p>
  <h4>Poin bahasan</h4><p>Perubahan nada akustik dari desing aliran halus ke bunyi berdenyut/<em>chugging</em>; lonjakan pembacaan <em>overall vibration</em> (mm/s RMS atau $\mu\text{m}$ pk-pk) dan posisi aksial rotor (<em>thrust shift</em>) saat beban aerodinamis berubah cepat. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>API 670 <em>Alert</em> vs <em>Danger</em>; batas pergeseran aksial rotor. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan protokol respons operator: bila bunyi <em>chugging</em> atau kenaikan getaran mendadak terjadi saat <em>turndown</em>, segera paksa bukaan <em>recycle/blow-off</em> ke mode aman sebelum memeriksa spektrum. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor aksial besar yang sedang diturunkan bebannya mengalami kenaikan getaran bantalan radial dari 2,1 mm/s ke 4,8 mm/s dalam hitungan detik sebelum mencapai batas trip—tindakan cepat membuka <em>blow-off</em> menstabilkan getaran kembali. Latihan: tulis 4 langkah respons darurat operator di ruang kontrol. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis spektrum FFT subsinkron, <em>blade passing frequency</em>, atau orbit poros (seluruhnya milik Buku 81).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemeriksaan awal kompresor di Buku 80 menuju diagnosis dinamika rotor lanjut di Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Menunggu konfirmasi grafik spektrum FFT di ruang teknik ketika gejala <em>surge</em> terdengar jelas di lantai mesin.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan dan penempatan instrumen laju aliran dan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Akurasi sensor menentukan seberapa dekat titik operasi dapat didekatkan ke batas <em>surge</em> tanpa risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persyaratan waktu tanggap, rentang ukur, dan tata letak pipa lurus minimum untuk sensor aliran dan tekanan anti-<em>surge</em>.</p>
  <h4>Poin bahasan</h4><p>Pemancar tekanan diferensial ($\Delta P$) respons cepat (<100–200 ms); penempatan elemen aliran di sisi isap (lebih stabil terhadap pulsasi keluar) vs sisi tekan; kompensasi suhu dan tekanan langsung di lokasi dekat flensa. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_s$: konstanta waktu respons sensor; rasio <em>turndown</em> akurasi orifis/venturi. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit rantai pengukuran anti-<em>surge</em>: periksa apakah ada filter peredam (<em>damping</em>) elektronik yang disetel terlalu besar (mis. 2–5 detik) sehingga membutakan pengendali. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan <em>damping</em> transmitter $\Delta P$ dari 2,0 detik ke 0,2 detik membuat pengendali anti-<em>surge</em> mampu membuka katup daur ulang lebih awal sebelum lonjakan tekanan terjadi. Latihan: bandingkan keunggulan venturi dibanding orifis pada nosel isap kompresor aksial. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perancangan mekanis lubang tap ASTM/ISO 5167 secara detail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat akurasi perhitungan titik operasi terhadap garis kontrol di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>transmitter</em> dengan <em>damping</em> bawaan tinggi atau menggunakan sinyal aliran yang sama dari sistem penagihan lambat.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan deteksi surge proteksi (API 670) dan kontrol anti-surge</h3></summary>
  <p><strong>Catatan:</strong> Mengapa industri memisahkan sistem pencegah (<em>control</em>) dari sistem pelindung independen (<em>protection</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arsitektur pertahanan berlapis antara <em>anti-surge controller</em> dan detektor <em>surge</em> pada MPS API 670.</p>
  <h4>Poin bahasan</h4><p>API 670 (edisi ke-6) menegaskan bahwa deteksi <em>surge</em> untuk proteksi harus terpisah dari kontrol anti-<em>surge</em>; proteksi menghitung jumlah kejadian <em>surge</em> dalam jendela waktu tertentu (<em>surge counter</em>) untuk membunyikan alarm atau memicu <em>trip</em> aman bila kontrol gagal. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Surge detection</em> (proteksi/trip) vs <em>anti-surge control</em> (pencegahan/modulasi). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi diagram blok arsitektur instrumen agar terdapat independensi daya, <em>transmitter</em>, dan <em>logic solver</em> antara sistem kontrol dan proteksi sesuai praktik keselamatan. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila katup <em>recycle</em> macet tertutup saat penurunan beban, sistem kontrol gagal mencegah <em>surge</em>; sinyal proteksi independen pada arsitektur MPS mengambil alih pemutusan unit untuk melindungi bantalan aksial dan sudu (detail penalaan parameter <em>surge counter</em> dibahas di Bab 11E). Latihan: identifikasi potensi titik kegagalan tunggal (<em>single point of failure</em>) pada konfigurasi sensor bersama. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan studi perhitungan tingkat integritas keselamatan (SIL/LOPA) IEC 61511.</p>
  <h4>Keterkaitan</h4><p>Langsung melengkapi Bab 11 (pengamanan dan uji <em>trip</em>) serta Bab 19 (<em>commissioning</em>).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan deteksi <em>surge</em> dan kontrol anti-<em>surge</em> pada satu perangkat tunggal dengan sensor tunggal sehingga kegagalan sensor melumpuhkan keduanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Strategi Anti-Surge: Katup Recycle dan Blow-Off</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik untuk menyelamatkan kompresor aksial dari aliran minimum melalui jalur daur ulang tertutup atau pembuangan terbuka.</p>
  <details>
  <summary><h3>A. Arsitektur katup recycle (closed-loop) versus blow-off (open-loop)</h3></summary>
  <p><strong>Catatan:</strong> Kapan gas harus dikembalikan ke sisi isap dan kapan udara cukup dibuang ke atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konfigurasi sistem <em>recycle</em> gas proses (pipa gas, hidrokarbon) dan <em>blow-off</em> udara (ASU, tanur tinggi).</p>
  <h4>Poin bahasan</h4><p><em>Blow-off</em> dipakai untuk fluida aman dan murah seperti udara bersih (dengan <em>silencer</em>); <em>recycle</em> wajib bagi gas beracun, mudah terbakar, atau berharga (gas alam, hidrogen, N₂). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{dis} \to P_{suc}$ melalui pendingin dan katup daur ulang (<em>closed-loop</em>); $P_{dis} \to P_{atm}$ (<em>open-loop</em>). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih konfigurasi jalur berdasarkan karakteristik bahaya fluida, biaya kehilangan produk, serta kebutuhan kestabilan tekanan isap selama <em>transient</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stasiun kompresor pipa gas alam wajib menggunakan <em>recycle</em> tertutup melalui <em>aftercooler</em>, sedangkan kompresor udara utama ASU umumnya membuang udara ke atmosfer melalui peredam bising besar. Latihan: identifikasi 3 keuntungan dan 3 kekurangan sistem <em>recycle</em> dibanding <em>blow-off</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sistem suar bakar (<em>flare</em>) darurat atau bejana tekan pemisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis mekanis untuk pemodelan volume terperangkap pada subbab 9D dan aplikasi Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan gas <em>blow-off</em> udara bertekanan tinggi ke ruang terbuka tanpa peredam bising sehingga melanggar ambang keselamatan pendengaran.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan karakteristik katup anti-surge dan aktuator</h3></summary>
  <p><strong>Catatan:</strong> Mengapa katup anti-<em>surge</em> harus sangat cepat, <em>fail-open</em>, dan memiliki profil aliran linier atau cepat membuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi teknis utama katup kontrol anti-<em>surge</em> (tipe, ukuran $C_v$, waktu langkah, mode gagal aman).</p>
  <h4>Poin bahasan</h4><p>Katup gagal terbuka (<em>fail-open</em> / spring-return); waktu langkah penuh terbuka (<em>full-stroke open</em>) umumnya 1–2 detik (bahkan <1 detik pada sistem volume kecil), sedangkan penutupan dibuat lambat terkendali; profil karakteristik <em>linear</em> atau <em>modified quick-opening</em> agar tidak memicu osilasi. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$C_v$: koefisien kapasitas aliran katup; $t_{open}$: waktu langkah buka penuh (detik). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kapasitas $C_v$ minimum agar katup mampu melewatkan minimal 100% aliran <em>surge</em> kompresor pada rasio tekanan operasi terendah yang mungkin terjadi (<em>choke/shutdown margin</em>). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika katup anti-<em>surge</em> disetel dengan posisi terbuka 100% hanya sanggup melewatkan 80% aliran <em>surge</em> pada <em>trip</em> darurat, tekanan keluar tidak turun cukup cepat sehingga rotor tetap terhantam <em>surge</em>. Latihan: jelaskan alasan penggunaan <em>volume booster</em> pada aktuator pneumatik katup anti-<em>surge</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain internal trim anti-kavitasi cairan atau metalurgi dudukan katup.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemodelan kontrol cepat (Bab 10) dan pengujian respons katup (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Memakai katup kontrol proses standar dengan waktu buka 8–12 detik sebagai katup anti-<em>surge</em>.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan cooler pada loop recycle dan hot gas bypass</h3></summary>
  <p><strong>Catatan:</strong> Dampak suhu gas daur ulang terhadap stabilitas kompresor dan kompromi <em>cold recycle</em> vs <em>hot recycle</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi <em>cold recycle</em> (diambil sesudah <em>aftercooler</em>) dan <em>hot recycle</em> (diambil langsung dari nosel buang).</p>
  <h4>Poin bahasan</h4><p><em>Cold recycle</em> mencegah kenaikan suhu isap berantai dan menjaga operasi tak terbatas; <em>hot recycle</em> bereaksi lebih cepat mengurangi volume terperangkap saat <em>emergency shutdown</em> (ESD) karena dekat flensa buang. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{trap}$ (m³): volume gas terperangkap antara nosel buang dan katup searah (<em>check valve</em>). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kapan sistem besar memerlukan kombinasi keduanya: katup <em>cold recycle</em> untuk modulasi operasi kontinu dan katup <em>hot recycle</em> cepat sebagai jalur ESD tambahan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada stasiun pipa besar dengan <em>aftercooler</em> jauh di luar gedung (volume pipa besar), menambahkan jalur <em>hot recycle</em> pendek di dekat kompresor memangkas <em>decompression lag</em> secara drastis saat ESD. Latihan: gambarkan skema pipa <em>cold</em> vs <em>hot recycle</em> lengkap dengan <em>check valve</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ekspansi termal penyangga pipa <em>stress analysis</em> ASME B31.3.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 14 (<em>aftercooler</em>) dan Bab 12 (<em>trip/ESD</em>).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan <em>hot recycle</em> untuk operasi aliran minimum berkepanjangan hingga gas daur ulang memanas melampaui suhu desain bantalan.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh volume pipa keluar dan posisi check valve</h3></summary>
  <p><strong>Catatan:</strong> Mengapa volume gas terperangkap yang terlalu besar memperbesar bahaya <em>surge</em> saat penutupan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh volume pipa antara flensa buang kompresor dan <em>check valve</em> terhadap laju pelambatan aliran.</p>
  <h4>Poin bahasan</h4><p>Semakin besar volume $V_{trap}$, semakin banyak energi elastis gas tersimpan yang mendorong aliran balik saat rpm turun atau beban putus; <em>check valve</em> berrespons cepat harus diletakkan sedekat mungkin dengan flensa buang (tetapi sesudah cabang <em>recycle</em>). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{dep} \propto V_{trap} / C_v$: indikasi kasar waktu pelambatan tekanan keluar. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi tata letak pipa buang pada P&ID: periksa jarak flensa buang–cabang <em>recycle</em>–<em>check valve</em> dan pastikan tidak ada volume bejana besar tak terlindungi di sisi kompresor. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan <em>check valve</em> sejauh 30 meter ke hilir setelah <em>aftercooler</em> menambah volume terperangkap beberapa kali lipat dan memaksa katup <em>recycle</em> menjadi jauh lebih besar. Latihan: identifikasi lokasi ideal <em>check valve</em> pada konfigurasi <em>cold recycle</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi dinamika fluida tak tunak satu dimensi <em>transient surge</em>.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi kriteria penerimaan tata letak mekanis stasiun pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan katup <em>recycle</em> di sisi hilir <em>check valve</em> sehingga saat katup searah menutup, jalur pelindung terputus dari kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Kebisingan, getaran pipa, dan erosi pada jalur daur ulang</h3></summary>
  <p><strong>Catatan:</strong> Tantangan mekanis ketika gas bertekanan tinggi melintasi katup anti-<em>surge</em> pada rasio penurunan tekanan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko kebisingan aerodinamis dan kecepatan gas sonik di hilir katup <em>recycle/blow-off</em> serta mitigasi dasarnya.</p>
  <h4>Poin bahasan</h4><p>Penurunan tekanan tinggi menghasilkan kecepatan jet supersonik lokal dan kebisingan $\gt 100\text{ dBA}$; perlunya trim katup <em>low-noise multi-stage</em>, diffuser pelat berlubang (<em>restrictor/silencer</em>), dan penopang pipa kaku untuk mencegah kelelahan akustik (<em>acoustic-induced vibration</em>/AIV). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{dis}/P_{suc} \gt 1,9$: ambang tipikal aliran tercekik (<em>choked flow</em>) pada gas diatomik di dalam katup. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kondisi operasi dengan $\Delta P$ tertinggi (mis. <em>blow-off</em> penuh pada beban desain) dan periksa batas kecepatan pipa keluar (umumnya $\le 0,3$ Mach) serta kelas insulasi akustik. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa <em>blow-off</em> bertekanan 6 bar(a) yang menyembur ke atmosfer menghasilkan aliran sonik; penggunaan pelat diffuser bertingkat memangkas puncak frekuensi kebisingan dan getaran dinding pipa. Latihan: sebutkan 3 risiko mekanis bila pipa <em>recycle</em> kurang ditopang. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perhitungan simulasi getaran kelelahan akustik (Energy Institute AIV guideline).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan keselamatan mekanis instalasi stasiun pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan gaya dorong reaksi saat katup <em>blow-off</em> terbuka penuh mendadak sehingga penyangga pipa retak atau tergeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemodelan Garis Batas Surge dan Kurva Kontrol Anti-Surge</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep matematis invariansi koordinat untuk menggambar garis batas <em>surge</em> (SLL) dan garis kontrol anti-<em>surge</em> (SCL) yang stabil.</p>
  <details>
  <summary><h3>A. Garis batas surge (SLL) dan garis kontrol (SCL)</h3></summary>
  <p><strong>Catatan:</strong> Definisi geometris zona aman, zona modulasi, dan zona bahaya pada bidang operasi kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi <em>Surge Limit Line</em> (SLL), <em>Surge Control Line</em> (SCL), <em>Recycle Trip Line</em> (RTL), dan batas alarm operator.</p>
  <h4>Poin bahasan</h4><p>SLL diperoleh dari uji pabrik/lapangan; SCL digeser ke kanan (ke arah aliran lebih tinggi) sebesar <em>safety margin</em> (tipikal 8–12%); RTL (<em>open-loop backup line</em>) diletakkan di antara SCL dan SLL untuk bukaan cepat saat laju pendekatan ekstrem. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$SM_{ctrl}$: margin kontrol (%) antara SCL dan SLL; $DEV = S_{op} - S_{SCL}$: sinyal deviasi jarak ke garis kontrol. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar peta garis paralel di sebelah kanan SLL (urutan dari kiri ke kanan: SLL → RTL → SCL → zona operasi normal). [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika margin kontrol disetel 10%, ketika aliran aktual turun mendekati $1,10 \times Q_{surge}$ pada head tertentu, pengendali mulai membuka katup daur ulang untuk menahan deviasi $\ge 0$. Latihan: jelaskan konsekuensi memilih margin kontrol terlalu kecil (3%) vs terlalu besar (25%). [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan sintaks pemrograman blok fungsi DCS/PLC vendor pengendali tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung kerja dari strategi pengendalian dinamis di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyetel margin kontrol terlalu lebar secara permanen sehingga katup <em>recycle</em> sedikit terbuka terus-menerus dan memboroskan daya listrik/bahan bakar.</p>
  </details>
  <details>
  <summary><h3>B. Koordinat invarian terhadap suhu, tekanan, dan berat molekul</h3></summary>
  <p><strong>Catatan:</strong> Mengapa menggunakan koordinat $(\dot{V}_1, H_p)$ mentah rawan bergeser saat gas berubah komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan formulasi koordinat tak berdimensi untuk menjaga posisi SLL relatif tetap pada beragam kondisi proses.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal: rasio head politropik terhadap parameter suhu-berat molekul (<em>reduced head</em> $h_r$ atau fungsi $R_c$); sumbu horizontal: laju aliran aktual kuadratik dikoreksi ($\Delta P_{fe}/P_1$ atau $q_r^2$); keuntungan invariansi menghilangkan ketergantungan eksplisit pada $MW$ dan $Z$. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$q_r^2 \propto \frac{\Delta P_{fe}}{P_1}$; $h_r \propto \frac{R_c^{\sigma} - 1}{\sigma}$ dengan $\sigma = \frac{n-1}{n}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan secara aljabar bahwa parameter rasio tekanan $\sigma$ dan $\Delta P_{fe}/P_1$ secara otomatis mengompensasi perubahan suhu isap $T_1$ dan berat molekul $MW$ pada orde pertama. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila komposisi gas pipa berubah dari $MW=17,5$ ke $MW=19,0$, koordinat aliran massa dan $\Pi$ mentah bergeser jauh, sedangkan koordinat $(\Delta P_{fe}/P_1, h_r)$ menjaga garis SLL tetap sangat rapat. Latihan: evaluasi dua variabel sensor minimal untuk membentuk koordinat invarian. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan polinomial koreksi gas non-ideal tingkat tinggi untuk gas hampir kritis.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan kontrol pada stasiun pipa gas dengan sumber multi-sumur di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi suhu isap $T_1$ saat membentuk parameter rasio aliran massa pada sistem bervariasi cuaca ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan slope dan offset garis kontrol (margin dinamis)</h3></summary>
  <p><strong>Catatan:</strong> Memilih apakah garis kontrol sejajar dengan jarak konstan ($b$ tetap) atau proporsional persentase ($k$ tetap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter margin keamanan yang cukup untuk menahan gangguan proses tercepat tanpa membebani efisiensi.</p>
  <h4>Poin bahasan</h4><p>Pendekatan margin tetap vs margin proporsional; penyesuaian margin otomatis lebih besar bila terdeteksi lonjakan gangguan tekanan atau setelah kejadian <em>surge</em> terdeteksi (<em>adaptive margin</em>). [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$q_{SCL}^2 = k \cdot q_{SLL}^2 + b$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $q_{SCL}$ dari $q_{SLL}$ pada beban 60%, 80%, dan 100% menggunakan margin tetap vs proporsional untuk melihat konsistensi jarak aman. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $k=1,21$ (setara 10% aliran) dan $b=0$, margin selalu sebanding 10% di seluruh rasio tekanan; penambahan sedikit <em>offset</em> $b$ membantu di beban sangat rendah di mana kesalahan sensor $\Delta P$ membesar. Latihan: bandingkan galat sensor relatif pada aliran 100% vs 50% untuk orifis. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas identifikasi sistem adaptif berbasis jaringan saraf tiruan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pengujian lapangan batas <em>surge</em> pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $b=0$ pada instalasi dengan sensor $\Delta P$ berresolusi rendah sehingga margin aliran menjadi terlalu tipis di sisi bawah kurva.</p>
  </details>
  <details>
  <summary><h3>D. Respons aksi proporsional-integral (PI) plus open-loop backup</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pengendali anti-<em>surge</em> tidak boleh hanya mengandalkan PI biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kombinasi kontrol tertutup (PI lambat-stabil) dan respons cepat terbuka (<em>open-loop step</em>) saat gangguan mendadak.</p>
  <h4>Poin bahasan</h4><p>Saat aliran turun perlahan, PI memodulasi katup <em>recycle</em> dengan mulus di sepanjang SCL; saat terjadi gangguan cepat (mis. katup hilir menutup tiba-tiba) dan titik operasi melompati SCL menuju RTL, aksi <em>open-loop</em> langsung melonjakkan bukaan katup sebesar langkah tetap lalu meluruh perlahan. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$u(t) = u_{PI}(t) + u_{OL}(t)$; $u_{OL}$ meluruh eksponensial dengan konstanta waktu pemulihan. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri kurva respons dua skenario (gangguan pelan 5%/menit vs penutupan katup hilir 2 detik) untuk memverifikasi bagaimana $u_{OL}$ menyelamatkan mesin dari <em>surge</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila titik operasi menembus RTL, sinyal $u_{OL}$ langsung membuka katup <em>recycle</em> +25% dalam <0,5 detik tanpa menunggu akumulasi galat integral PI. Latihan: jelaskan risiko bila waktu peluruhan $u_{OL}$ disetel terlalu cepat. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan penyetelan numerik konstanta $K_p, T_i$ pada simulator PLC.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan respons katup (Bab 9) dengan prosedur uji trip & beban (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menyetel aksi derivatif (D) tinggi pada sinyal $\Delta P$ bising sehingga katup <em>recycle</em> bergetar terus-menerus (<em>hunting</em>) dan merusak <em>packing</em>.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh posisi VSV dan kecepatan pada garis batas surge</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perubahan geometri sudu pemandu menggeser garis SLL aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perlunya penyesuaian/kompensasi sudut VSV dalam persamaan garis batas <em>surge</em> pada kompresor aksial kecepatan konstan.</p>
  <h4>Poin bahasan</h4><p>Menutup VSV menurunkan aliran batas <em>surge</em> sekaligus sedikit mengubah bentuk kurva; pada kompresor aksial ber-VSV, SLL merupakan fungsi sudut $\alpha_{VSV}$ (atau kurva tiga dimensi). [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$q_{SLL} = f(h_r, \alpha_{VSV})$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva SLL pada bukaan VSV 100%, 80%, dan 60% agar pengendali tidak menganggap operasi beban rendah dengan VSV tertutup sebagai kondisi pra-<em>surge</em> palsu. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa kompensasi posisi VSV, menutup VSV ke 70% untuk menghemat daya justru memicu bukaan katup <em>recycle</em> yang tidak perlu karena sistem mengira titik operasi terlalu dekat SLL terbuka penuh. Latihan: identifikasi akibat putusnya sinyal umpan balik posisi VSV (<em>fail-safe</em> ke kurva terburuk). [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kinematika tautan mekanis umpan balik LVDT/potensiometer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem VSV (Bab 4D) dengan operasi efisien ASU (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu garis SLL tunggal statis untuk seluruh rentang sudut VSV sehingga kehilangan manfaat efisiensi utama VSV.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Pengendalian Kapasitas, VSV, dan Proteksi Anti-Surge Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan koordinasi antara pengendalian kapasitas produksi (<em>capacity control</em>) dengan sistem anti-<em>surge</em> dan proteksi independen.</p>
  <details>
  <summary><h3>A. Hierarki capacity control, anti-surge, dan decoupling</h3></summary>
  <p><strong>Catatan:</strong> Mencegah konflik ketika pengendali tekanan proses meminta aliran dikurangi saat pengendali anti-<em>surge</em> berusaha membuka <em>recycle</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan interaksi antara <em>loop</em> kontrol kapasitas (VSV/VFD/<em>throttle</em>) dan <em>loop</em> anti-<em>surge</em> serta mekanisme <em>decoupling</em> sinyal.</p>
  <h4>Poin bahasan</h4><p>Pengendali kapasitas mengatur aliran/tekanan header proses; pengendali anti-<em>surge</em> bekerja lebih cepat dan berprioritas keselamatan (<em>override</em>) untuk menahan titik operasi di kanan SCL; kopling silang <em>feedforward</em> dari posisi <em>recycle</em> ke pengendali kapasitas mencegah osilasi ganda. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$u_{cap}$: perintah kendali kapasitas; $u_{asc}$: perintah bukaan katup anti-<em>surge</em>. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang alur prioritas sinyal saat beban pabrik turun dari 100% ke 60%: VSV menutup terlebih dahulu → bila tetap mendekati SCL, <em>recycle</em> mulai membuka → <em>capacity controller</em> tidak boleh terus menutup VSV tanpa batas minimum. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa <em>decoupling</em>, saat <em>recycle</em> membuka 20%, tekanan header turun sehingga pengendali kapasitas menutup VSV lebih jauh, mendorong siklus osilasi (<em>hunting</em>) berkepanjangan. Latihan: gambar diagram blok interaksi <em>capacity</em> dan <em>anti-surge</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode blok fungsi PID vendor PLC/DCS (ranah otomasi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan SCL (Bab 10) dengan pengoperasian stasiun industri (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pengendali tekanan proses memiliki waktu respons lebih cepat dibanding pengendali anti-<em>surge</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian beban dengan VSV versus throttled suction</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan konsumsi daya antara menggeser sudut sudu pemandu masuk dengan mencekik aliran di katup isap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi energi dan rentang <em>turndown</em> kedua metode kontrol kapasitas pada kompresor aksial kecepatan konstan.</p>
  <h4>Poin bahasan</h4><p><em>Suction throttling</em> menurunkan tekanan isap $P_1$, memaksa rasio tekanan $\Pi$ naik dan membuang energi gesek di katup; VSV mengubah sudut masuk $\alpha_1$ sehingga mengurangi kerja Euler dengan rugi tekanan jauh lebih kecil. [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P_{throttle}$: rugi tekanan ireversibel pada katup isap; $\eta_{overall}$: efisiensi sistem beban parsial. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya poros pada 75% aliran desain untuk kompresor udara 10 MW menggunakan metode <em>throttling</em> versus VSV. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aliran 75%, kompresor aksial dengan VSV biasanya menghemat 8–15% daya poros dibanding metode pencekikan isap sederhana. Latihan: evaluasi waktu pengembalian investasi (<em>payback</em>) upgrade VSV jika tarif listrik industri diketahui. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain aktuator elektrik/hidrolik penggerak VSV.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan efisiensi energi stasiun ASU (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memilih <em>discharge throttling</em> pada kompresor aksial yang langsung menaikkan tekanan buang dan cepat memicu <em>surge</em>.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar pengendalian kecepatan variabel (VFD / turbin)</h3></summary>
  <p><strong>Catatan:</strong> Kapan penggunaan kecepatan variabel lebih menguntungkan daripada motor kecepatan tetap ber-VSV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelebihan dan batas penerapan <em>variable frequency drive</em> (VFD) atau penggerak turbin kecepatan variabel pada kompresor aksial.</p>
  <h4>Poin bahasan</h4><p>Hukum keserupaan fan/kompresor (pada titik ekuivalen $\dot{V} \propto N$, $H_p \propto N^2$, $P \propto N^3$); penghematan daya besar pada sistem dominan gesek (pipa gas); kendala kecepatan kritis rotor dan harmonik motor/VFD pada daya >15–20 MW. [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{min}/N_{max}$: rentang kecepatan operasi aman terhadap frekuensi resonansi rotor. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva kecepatan dari 70% hingga 105% terhadap rentang kecepatan kritis rotor (<em>critical speed exclusion band</em>) agar operasi stasiun tidak pernah parkir di resonansi. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada stasiun kompresor pipa gas berpenggerak turbin gas 25 MW, pengurangan rpm 10% menurunkan daya poros secara substansial dibandingkan mempertahankan rpm 100% dengan <em>recycle</em> sebagian. Latihan: bandingkan keunggulan VFD vs VSV untuk jaringan bertekanan statis tinggi. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi elektronika daya inverter VFD (ranah Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi bahasan pencocokan turbin penggerak pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hukum kubik $P \propto N^3$ berlaku akurat pada sistem dengan tekanan statis balik tinggi ($\Delta P_{static} \gg 0$).</p>
  </details>
  <details>
  <summary><h3>D. Sistem fallback dan mode degradasi instrumen</h3></summary>
  <p><strong>Catatan:</strong> Perilaku aman ketika pemancar aliran, suhu, atau posisi VSV mengalami kegagalan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang logika <em>fail-safe</em> anti-<em>surge</em> saat satu atau lebih instrumen kehilangan sinyal (4–20 mA <em>bad quality</em>).</p>
  <h4>Poin bahasan</h4><p>Deteksi <em>transmitter fault</em> (nilai <3,6 mA atau >21 mA); pengalihan otomatis ke sensor redundan (<em>2oo3</em> atau <em>select-low flow</em>); bila seluruh sensor aliran gagal, katup <em>recycle</em> digerakkan terbuka penuh atau bertahap ke posisi aman; penguncian alarm prioritas tinggi. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Bad Quality / Sensor Fail</em> $\to$ <em>Force Recycle Open</em> (atau beralih ke kurva konservatif). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji skenario <em>what-if</em> untuk kegagalan setiap sensor ($P_1, P_2, T_1, \Delta P_{fe}, \alpha_{VSV}$) guna memastikan tidak ada kegagalan tunggal yang menutup katup <em>recycle</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika selisih dua <em>transmitter</em> $\Delta P_{fe}$ melebihi 5%, sistem otomatis memilih pembacaan aliran lebih rendah (<em>conservative select-low</em>) sembari membunyikan alarm pemeliharaan. Latihan: susun tabel aksi <em>fallback</em> untuk 5 jenis sensor utama. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perhitungan matriks FMEA kuantitatif IEC 61508.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan uji FAT/SAT pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal sensor aliran yang terputus terbaca sebagai angka terakhir (<em>hold last value</em>) sehingga pengendali tidak sadar aliran telah jatuh.</p>
  </details>
  <details>
  <summary><h3>E. Pengaman sekunder: surge counter dan proteksi trip</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme lapis terakhir sesuai API 670 ketika kontrol anti-<em>surge</em> gagal mencegah kejadian <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan logika <em>surge detection counter</em> untuk melindungi kompresor aksial dari kelelahan siklik dan kerusakan aksial fatal.</p>
  <h4>Poin bahasan</h4><p>Penghitung kejadian <em>surge</em> (mis. 2–3 kali dalam 60–120 detik) yang memicu alarm kritis atau <em>trip</em> otomatis; setiap kali <em>surge</em> terdeteksi, sebagian pengendali otomatis menggeser margin SCL ke kanan (<em>margin step-up</em>) untuk mencegah kejadian berulang. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{surge}$: jumlah siklus <em>surge</em> dalam jendela waktu $T_w$ sebelum proteksi <em>trip</em> aktif. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan protokol pemulihan setelah <em>surge counter</em> aktif: larangan reset otomatis buta, inspeksi tren tekanan/getaran/posisi aksial, dan peninjauan ulang pemicu sebelum menormalkan SCL. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah kejadian <em>surge</em> tunggal akibat gangguan listrik sesaat, SCL otomatis melebar +5% sehingga mesin stabil di aliran aman sementara tim teknik menyelidiki penyebab akar. Latihan: sebutkan 3 komponen mekanis paling rentan rusak akibat <em>surge</em> berulang. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kelelahan fraktur sudu pasca-<em>surge</em> (ranah metalurgi).</p>
  <h4>Keterkaitan</h4><p>Menutup arsitektur proteksi Bab 8–11 sebelum masuk ke prosedur transien Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengatur ambang <em>surge counter</em> terlalu longgar (mis. 10 kali) hingga bantalan aksial telah hancur sebelum <em>trip</em> bekerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Prosedur Startup, Pressurizing, Shutdown, dan Emergency ESD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tahapan operasi transien paling rawan bagi kompresor aksial di stasiun industri.</p>
  <details>
  <summary><h3>A. Persiapan pra-startup dan verifikasi posisi katup</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa mekanis, pelumasan, perapat, dan jalur katup sebelum poros mulai berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan verifikasi wajib pra-<em>startup</em> untuk mencegah <em>dry start</em>, aliran balik, atau <em>surge</em> seketika saat akselerasi.</p>
  <h4>Poin bahasan</h4><p>Verifikasi sistem oli pelumas dan tekanan <em>dry gas seal</em>; VSV berada di posisi tertutup/<em>startup</em>; seluruh katup <em>bleed</em> dan <em>recycle/blow-off</em> terbuka 100%; jalur isap bersih dan <em>discharge isolation valve</em> dalam posisi benar; pengujian langkah katup anti-<em>surge</em>. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Permissives</em> pra-<em>start</em>: tekanan oli bantalan, suhu oli, aliran gas perapat, status katup anti-<em>surge</em> terbuka penuh. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit daftar periksa <em>pre-start permissive</em> untuk memastikan semua interlock mekanis dan instrumentasi terpenuhi sebelum memberi perintah <em>start</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan memverifikasi katup <em>blow-off</em> terbuka 100% sebelum memutar rotor berkapasitas besar menyebabkan lonjakan tekanan instan saat melewati 50% rpm. Latihan: identifikasi 5 syarat <em>permissive</em> kritis untuk <em>gas compressor station</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur pengelasan atau pembersihan kimia awal pipa (<em>pickling</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang masuk sebelum urutan akselerasi pada subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mem-<em>bypass</em> syarat <em>permissive</em> suhu oli pelumas dingin di bawah batas minimum demi mengejar jadwal produksi.</p>
  </details>
  <details>
  <summary><h3>B. Akselerasi melewati kecepatan kritis dan jadwal VSV/bleed</h3></summary>
  <p><strong>Catatan:</strong> Manajemen stabilitas aerodinamis sekaligus keamanan getaran rotor saat kecepatan naik dari 0 ke 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan percepatan melewati zona ketidakcocokan tingkat rendah dan kecepatan kritis pertama tanpa memicu <em>surge</em> maupun resonansi.</p>
  <h4>Poin bahasan</h4><p><em>Warm-up / slow roll</em> (bila berpenggerak turbin uap/gas); akselerasi cepat namun halus melewati zona kecepatan kritis rotor; menjaga <em>bleed</em> terbuka hingga mendekati rpm nominal; penjadwalan bertahap VSV agar tingkat depan terhindar dari <em>stall</em>. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{cr1}$: kecepatan kritis lateral pertama rotor (dibahas detail pada Buku 81). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kombinasi parameter selama <em>ramp-up</em>: kecepatan putar, getaran radial/aksial, suhu bantalan, posisi <em>bleed</em>, dan selisih tekanan buang–isap. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kompresor aksial 14 tingkat, <em>bleed</em> tingkat 6 dan 10 baru ditutup bertahap sesudah mencapai 95% rpm dan aliran melebihi SCL. Latihan: jelaskan bahaya menahan rpm di dekat $N_{cr1}$ terlalu lama. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung frekuensi pribadi rotor atau respon tak seimbang (milik Buku 81).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ketidakcocokan tingkat (Bab 6B) dengan pencapaian kondisi desain stasiun (Bab 12C).</p>
  <h4>Kesalahan umum</h4><p>Menutup katup <em>bleed</em> lebih cepat sebelum aliran masuk stabil melewati batas aman sehingga memicu getaran hebat.</p>
  </details>
  <details>
  <summary><h3>C. Loading, pressurizing, dan transisi ke header proses</h3></summary>
  <p><strong>Catatan:</strong> Cara memasukkan kompresor aksial dari operasi <em>recycle/blow-off</em> ke jaringan pipa atau proses bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur penutupan bertahap katup <em>recycle/blow-off</em> agar titik operasi meluncur mulus melintasi <em>check valve</em> menuju header proses.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan tekanan buang kompresor terhadap tekanan header hilir; penutupan lambat katup anti-<em>surge</em> sambil menjaga margin aliran di kanan SCL; pemantauan arus motor/turbin agar tidak melampaui batas daya. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{dis} \ge P_{header} + \Delta P_{check}$: syarat pembukaan <em>check valve</em> secara mulus. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan urutan <em>loading</em>: verifikasi stabilitas pada <em>minimum governor speed</em> → tutup <em>recycle</em> bertahap hingga <em>check valve</em> terbuka → serahkan kendali tekanan header ke <em>capacity controller</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menutup katup <em>blow-off</em> secara agresif saat <em>header</em> ASU masih kosong membuat kompresor meloncat mendekati batas <em>stonewall</em> dan memicu lonjakan arus motor. Latihan: jelaskan perbedaan strategi <em>pressurizing</em> header kosong vs header sudah bertekanan penuh. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengeringan gas atau <em>purging</em> nitrogen pra-operasi pipa gas alam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan operasi transien dengan operasi kontinu paralel (Bab 7D) dan pengoperasian stasiun (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Memaksa membuka katup isolasi keluar sebelum tekanan buang kompresor hampir menyamai tekanan header sehingga terjadi aliran balik keras.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur shutdown normal (unload dan coast-down)</h3></summary>
  <p><strong>Catatan:</strong> Penurunan beban terkendali untuk menjaga suhu merata dan menghindari <em>surge</em> saat deselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan <em>unloading</em>, pembukaan <em>recycle/blow-off</em>, pemutusan penggerak, dan pendinginan akhir bantalan.</p>
  <h4>Poin bahasan</h4><p>Turunkan beban produksi secara bertahap; buka penuh katup <em>recycle/blow-off</em> sebelum mematikan penggerak; buka katup <em>bleed</em> saat kecepatan turun di bawah ambang; biarkan pompa oli pelumas dan kipas pendingin berjalan selama <em>post-lube / coast-down</em> untuk mencegah lengkungan rotor termal (<em>thermal bow</em>). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{post\text{-}lube}$: durasi pelumasan pasca-hentian (umumnya hingga suhu bantalan turun dan rotor berhenti berputar). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan kronologi 6 langkah <em>shutdown</em> normal dari penekanan tombol <em>stop</em> hingga <em>turning gear</em> aktif (bila tersedia). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mematikan penggerak kompresor aksial berdaya besar ketika katup <em>recycle</em> masih tertutup rapat mendorong seluruh sistem langsung menghantam beberapa siklus <em>surge</em> keras selama <em>coast-down</em>. Latihan: sebutkan dua alasan mengapa pompa oli tidak boleh dimatikan segera saat motor putus daya. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengawetan (<em>preservation</em>) jangka panjang selama <em>turnaround</em> berbulan-bulan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan keandalan rotor dan bantalan pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menutup katup isolasi isap dan tekan sebelum poros benar-benar berhenti dan sebelum gas terjebak mengalami depresurisasi aman.</p>
  </details>
  <details>
  <summary><h3>E. Respons Emergency Shutdown (ESD) dan depresurisasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Penanganan keadaan darurat seperti kebakaran, listrik padam total, atau getaran ekstrem tanpa merusak rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan otomatis saat sinyal ESD aktif serta peran kritis katup anti-<em>surge fail-open</em> dan <em>check valve</em>.</p>
  <h4>Poin bahasan</h4><p>Pada ESD: pemutusan daya/bahan bakar penggerak simultan dengan pembukaan paksa katup <em>recycle/blow-off</em> (hilang daya/udara instrumen memicu <em>spring-return fail-open</em>); penutupan katup isolasi isap/tekan otomatis setelah jeda terukur; <em>blowdown</em> darurat ke <em>flare</em> pada stasiun gas mudah terbakar. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>De-energize to trip</em>; <em>fail-open</em> (anti-<em>surge</em>) vs <em>fail-close</em> (isolasi gas masuk). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi waktu langkah pembukaan katup anti-<em>surge</em> pada simulasi <em>blackout</em> total (tanpa pasokan udara instrumen) untuk membuktikan tidak ada lonjakan <em>backflow</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat listrik stasiun padam total, pegas aktuator katup <em>recycle</em> mendorong buka 100% dalam 0,8 detik sementara <em>check valve</em> menutup dalam 0,2 detik sehingga aliran balik dari pipa transmisi tertahan. Latihan: evaluasi bahaya jika katup <em>isolation</em> isap menutup terlalu cepat saat ESD sebelum rotor berhenti. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain jaringan pemadam kebakaran maupun perhitungan kapasitas <em>flare</em> API 521.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keselamatan utama pada <em>acceptance test</em> stasiun di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup solenoid udara instrumen yang menghambat laju buang udara aktuator sehingga waktu buka darurat melambat drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Troubleshooting Getaran Awal dan Gejala Mekanis Stasiun</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan getaran dan tanda mekanis tingkat operasional pada kompresor aksial sebelum dirujuk ke analisis dinamika rotor mendalam pada Buku 81.</p>
  <details>
  <summary><h3>A. Pembacaan tren getaran keseluruhan (overall vibration)</h3></summary>
  <p><strong>Catatan:</strong> Cara membaca indikator kesehatan mekanis harian pada rumah bantalan dan poros menggunakan standar praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan lonjakan atau tren merangkak pada pembacaan getaran keseluruhan (RMS kecepatan atau perpindahan poros) untuk tindakan awal.</p>
  <h4>Poin bahasan</h4><p>Sensor <em>proximity probe</em> poros (X–Y) vs sensor <em>casing</em> (akselerometer); tren mendadak vs tren bertahap; perbedaan antara gangguan akibat proses aerodinamis (<em>surge/stall</em>) dengan gangguan mekanis (<em>unbalance/misalignment</em>). [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Overall vibration</em>: $\mu\text{m}$ pk-pk (poros) atau mm/s RMS (rumah bantalan). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penapisan cepat saat getaran naik: apakah kenaikan bertepatan dengan perubahan beban/aliran/bukaan VSV (cenderung aerodinamis) atau konstan seiring waktu/kecepatan (cenderung mekanis)? [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran naik cepat saat laju aliran mendekati SCL dan langsung reda ketika katup <em>recycle</em> dibuka 15% menandakan pemicu aerodinamis, bukan kerusakan bantalan. Latihan: susun pohon keputusan 3 langkah pemilahan pemicu aerodinamis vs mekanis. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis spektrum FFT subsinkron, <em>waterfall</em>, orbit poros, atau evaluasi zona ISO 20816-3 lengkap (milik Buku 81).</p>
  <h4>Keterkaitan</h4><p>Menjembatani gejala operasional di Buku 80 menuju diagnosis rotor mendalam pada Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar bantalan atau menyeimbangkan rotor saat akar masalah sebenarnya adalah <em>backpressure</em> dan posisi VSV.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakseimbangan akibat fouling dan erosi sudu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penumpukan kotoran tidak merata atau patahnya serpihan sudu memicu kenaikan getaran 1X cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hubungan antara lingkungan operasi/filtrasi buruk, penumpukan deposit pada rotor aksial, dan gejala ketidakseimbangan awal.</p>
  <h4>Poin bahasan</h4><p>Deposit lumpur berminyak/garam yang mengendap atau terkelupas sebagian saat pencucian menciptakan ketidakseimbangan massa; erosi pasir di tingkat awal mengubah profil sekaligus massa sudu. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal ketidakseimbangan $F_u = m_u r_u \omega^2$: naik kuadratik terhadap kecepatan putar. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren getaran sebelum dan sesudah pencucian <em>online</em> serta inspeksi kondisi filter udara masuk (beda tekan $\Delta P_{filter}$). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan getaran poros secara tiba-tiba seusai pencucian <em>online</em> dapat menandakan kotoran terkelupas tidak simetris di satu sisi rotor; bila getaran terus meningkat, jadwalkan <em>offline crank wash</em> dan inspeksi boroskop. Latihan: identifikasi penyebab utama penumpukan garam pada kompresor ASU pesisir. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknik penyeimbangan lapangan dua bidang atau toleransi kelas ISO 21940-11 (dibahas pada Buku 81).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan filtrasi udara ASU (Bab 15) dan pemeliharaan berkala (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan getaran sesaat setelah penyemprotan air cuci berlebihan yang dapat memicu kejut termal atau <em>liquid slugging</em>.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran posisi aksial dan kesehatan thrust bearing</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perubahan tekanan lintas tingkat aksial cepat membebani bantalan aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau suhu pad dan posisi aksial (<em>axial displacement</em>) bantalan tekan sebagai indikator bahaya aerodinamis maupun mekanis.</p>
  <h4>Poin bahasan</h4><p>Gaya dorong aksial neto = gaya tekanan fluida arah belakang − gaya drum penyeimbang (<em>balance piston</em>); kebocoran perapat <em>balance piston</em>, <em>fouling</em> tingkat, atau <em>surge</em> membalikkan/melipatgandakan gaya dorong aksial secara drastis. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta z$: pergeseran posisi aksial rotor (mm); $T_{pad}$: suhu logam pad <em>thrust bearing</em> (°C). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa secara bersamaan tren posisi aksial, suhu pad sisi aktif/inaktif, dan tekanan rongga <em>balance piston</em> untuk mendeteksi keausan labirin penyeimbang. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan tekanan rongga <em>balance piston</em> yang diikuti pergeseran aksial +0,25 mm dan kenaikan suhu pad +12 °C menandakan peningkatan kebocoran labirin penyeimbang. Latihan: sebutkan dampak fatal jika pelindung <em>axial displacement trip</em> dinonaktifkan. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang geometri <em>tilting-pad thrust bearing</em> atau perhitungan ketebalan lapisan film oli hidrodinamis.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemantauan <em>safety interlock</em> pada Bab 11 dan integritas perapat Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melihat hanya suhu oli keluar bantalan umum tanpa memantau suhu RTD yang tertanam langsung di pad bantalan aksial.</p>
  </details>
  <details>
  <summary><h3>D. Gejala gesekan rotor-stator (rubbing) dan casing distortion</h3></summary>
  <p><strong>Catatan:</strong> Dampak gradien suhu rumah belah horizontal dan <em>piping strain</em> terhadap celah ujung sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi awal yang memicu gesekan antara ujung sudu rotor dan dinding <em>casing</em> atau perapat labirin.</p>
  <h4>Poin bahasan</h4><p>Distorsi <em>casing</em> akibat pemanasan/pendinginan tidak merata (<em>thermal stratification</em>); beban momen berlebih dari flensa pipa (<em>pipe stress</em>) karena penyangga pegas rusak; gejala bunyi gesekan metalik dan lonjakan suhu buang lokal. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_{top\text{-}bot}$: beda suhu puncak dan dasar rumah kompresor. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan <em>casing</em> memiliki insulasi termal merata dan verifikasi kelonggaran kopling serta beban pipa sesuai kriteria API 617 selama <em>turnaround</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah <em>hot restart</em> tanpa <em>slow roll</em> memadai, bagian atas <em>casing</em> lebih panas 30 °C dari bagian bawah (<em>hogging</em>) sehingga celah bawah menyempit dan berpotensi menimbulkan <em>rub</em>. Latihan: sebutkan dua langkah pencegahan <em>thermal bow</em> saat jeda operasi singkat. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika <em>sub-synchronous rub</em> atau respons harmonik fraksional (milik Buku 81).</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur <em>restart</em> aman Bab 12 dan perawatan mekanis Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan <em>startup</em> ulang langsung segera setelah <em>trip</em> panas tanpa memverifikasi kesimetrian suhu dan putaran bebas poros.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria eskalasi ke analisis dinamika rotor (Buku 81)</h3></summary>
  <p><strong>Catatan:</strong> Kapan seorang insinyur proses/operasi harus menghentikan penyesuaian stasiun dan memanggil spesialis vibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang keputusan eskalasi dari pemecahan masalah lapangan umum ke investigasi dinamika rotor dan spektrum penuh.</p>
  <h4>Poin bahasan</h4><p>Indikator eskalasi wajib: getaran melampaui batas <em>Alert</em> berulang; munculnya puncak frekuensi non-sinkron (di bawah 1X); ketidaksesuaian fase 1X; lonjakan getaran saat melintasi kecepatan tertentu yang tidak hilang setelah <em>recycle</em> penuh. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Data wajib untuk eskalasi: tren <em>overall</em>, rekaman waktu kejadian, kondisi proses ($P, T, \dot{V}, \alpha_{VSV}$), dan hasil <em>buffered output</em> API 670. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan paket data 15 menit sebelum dan sesudah lonjakan getaran untuk diserahkan kepada spesialis getaran sebelum membongkar peralatan. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kompresor mengalami getaran tinggi konstan pada kecepatan 92% bahkan ketika katup <em>recycle</em> terbuka 100%, masalah bukan pada garis SCL melainkan kemungkinan ketidakstabilan rotor atau bantalan—eskalasi ke Buku 81. Latihan: susun daftar data minimum yang wajib dilampirkan saat meminta audit vibrasi. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melaksanakan analisis akar masalah dinamika rotor lengkap (cakupan Buku 81).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas kolaborasi lintas-buku antara Buku 80 dan Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyesuaian parameter anti-<em>surge</em> berulang-ulang untuk menutupi masalah mekanis sejati pada kopling atau bantalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Intercooler, Aftercooler, dan Manajemen Kondensat Stasiun</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan peran penukar panas dalam menurunkan daya kompresi, menjaga keselamatan loop <em>recycle</em>, dan mencegah masuknya cairan ke sudu kompresor.</p>
  <details>
  <summary><h3>A. Termodinamika intercooling pada kompresi bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mendinginkan gas di antara dua bagian kompresi memangkas kerja spesifik poros secara signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan daya dari penggunaan <em>intercooler</em> dan menentukan pembagian rasio tekanan antar-bagian yang mendekati optimum.</p>
  <h4>Poin bahasan</h4><p>Kompresi mendekati isotermal memperkecil volume spesifik masuk tingkat berikutnya; untuk gas ideal tanpa rugi tekanan, rasio tekanan optimum per bagian bernilai sama ($\Pi_1 = \Pi_2 = \sqrt{\Pi_{tot}}$); kompromi praktis mempertimbangkan rugi gesek pipa dan penukar panas. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$W_{total,min}$ tercapai saat $\Pi_1 = \Pi_2$ (bila $T_{1} = T_{ic}$ dan $\eta_1 = \eta_2$). [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya kompresi adiabatik satu blok ($\Pi=9$) terhadap kompresi dua blok dengan <em>intercooler</em> ideal ($\Pi_1=\Pi_2=3$) pada udara masuk 300 K. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\Pi=9$ dan udara 300 K, pendinginan kembali ke 300 K di antara dua blok mengurangi kerja kompresi teoritis sekitar 14–16% dan menjaga suhu buang aman. Latihan: hitung dampak jika rugi tekanan <em>intercooler</em> meningkat dari 0,15 bar ke 0,5 bar akibat <em>fouling</em>. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi mekanis susunan tabung <em>shell-and-tube</em> sesuai standar TEMA.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan neraca energi stasiun ASU (Bab 15) dan perhitungan daya gas nyata (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kenaikan rugi tekanan (<em>pressure drop</em>) <em>intercooler</em> yang memakan habis sebagian besar penghematan daya pendinginan.</p>
  </details>
  <details>
  <summary><h3>B. Peran aftercooler terhadap loop recycle dan hilir proses</h3></summary>
  <p><strong>Catatan:</strong> Menjaga suhu keluar kompresor di bawah batas pipa hilir sekaligus menyediakan gas dingin bagi daur ulang anti-<em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana <em>aftercooler</em> mencegah akumulasi panas dalam sistem <em>cold recycle</em> dan menjaga efisiensi pengeringan gas.</p>
  <h4>Poin bahasan</h4><p>Tanpa <em>aftercooler</em> pada loop daur ulang, kerja poros yang terus disirkulasikan akan memanaskan gas secara tak terbatas; <em>aftercooler</em> juga membatasi suhu masuk ke kolom adsorpsi/pengering ASU atau pelapisan epoksi pipa gas alam (biasanya $\lt 50\text{--}60\text{ °C}$). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{cooler} = \dot{m} c_p (T_{in} - T_{out}) + \dot{m}_{cond} h_{fg}$. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beban panas maksimum <em>aftercooler</em> saat kompresor berjalan 100% pada mode <em>recycle</em> penuh di suhu lingkungan puncak musim panas. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kondisi <em>recycle</em> penuh kompresor 15 MW, hampir seluruh energi poros 15 MW harus dibuang oleh <em>aftercooler</em> untuk mempertahankan suhu isap konstan. Latihan: hitung laju aliran air pendingin jika $\Delta T_{air} = 10\text{ K}$. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang menara pendingin (<em>cooling tower</em>) atau sistem sirkulasi air pendingin pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengikat langsung kinerja termal Bab 9C (<em>cold vs hot recycle</em>) dengan keandalan stasiun.</p>
  <h4>Kesalahan umum</h4><p>Merancang kapasitas <em>aftercooler</em> hanya berdasarkan suhu buang normal tanpa memeriksa beban panas penuh pada mode <em>recycle</em> kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Jenis penukar panas stasiun: water-cooled vs air-cooled</h3></summary>
  <p><strong>Catatan:</strong> Memilih teknologi pendinginan yang cocok dengan iklim lokasi, ketersediaan air, dan kebutuhan <em>approach temperature</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik <em>shell-and-tube</em> berpendingin air terhadap <em>fin-fan air-cooled heat exchanger</em> (ACHE) pada stasiun kompresi.</p>
  <h4>Poin bahasan</h4><p><em>Water-cooled</em> unggul pada ukuran ringkas dan suhu keluar rendah namun butuh air baku & kimia antikerak; <em>air-cooled</em> (ACHE) lazim di stasiun pipa gas terpencil tanpa air, namun peka terhadap suhu bola kering siang hari dan membutuhkan kipas berdaya listrik. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Approach temperature</em>: selisih $T_{gas,out} - T_{media,in}$. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih konfigurasi pendingin berdasarkan lokasi stasiun (pesisir/kilang vs gurun/pipa transmisi terpencil) dan evaluasi biaya energi kipas atau pompa. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stasiun kompresor pipa di pedalaman terpencil menggunakan ACHE dengan kipas VFD agar saat malam dingin tidak terjadi pendinginan berlebih (<em>overcooling</em>) yang memicu kondensat hidrokarbon berat. Latihan: sebutkan 3 risiko operasional akibat <em>fouling</em> biologis pada <em>shell-and-tube</em> air laut. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar desain struktural API 661 untuk <em>air-cooled heat exchanger</em> secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan tata letak stasiun pipa gas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menentukan batas suhu keluar gas dari ACHE hanya memakai suhu lingkungan rata-rata tahunan bukannya suhu puncak siang musim panas.</p>
  </details>
  <details>
  <summary><h3>D. Pemisah kelembaban (demister/scrubber) dan drainase kondensat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah masuknya tetesan cairan (<em>liquid carryover</em>) yang mampu merusak sudu aksial berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja pemisah cairan (<em>knock-out drum/vane/mesh demister</em>) dan sistem pembuangan otomatis pasca-<em>intercooler</em>.</p>
  <h4>Poin bahasan</h4><p>Tetesan air atau kondensat hidrokarbon yang terbawa ke tingkat hilir memicu erosi tepi depan sudu (<em>leading edge erosion</em>), ketidakseimbangan massa, serta <em>slugging</em>; perlunya perangkap uap/kondensat otomatis (<em>level-controlled drain</em>) plus alarm <em>high-high level trip</em>. [S-2], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$v_g \le K_s \sqrt{(\rho_L - \rho_g)/\rho_g}$: persamaan Souders–Brown untuk batas kecepatan gas pemisah. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kapasitas pembuangan perangkap kondensat pada hari paling lembab dan pastikan terdapat katup <em>bypass</em> serta indikator level redundan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat <em>level switch</em> pemisah gagal di iklim tropis lembab, air terkumpul hingga terbawa masuk ke rotor kompresor berkecepatan tinggi dan menghancurkan sudu tingkat pertama bagian bertekanan tinggi. Latihan: hitung ulang kapasitas <em>knock-out drum</em> bila kecepatan gas naik 25%. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan rekayasa rinci dimensi bejana tekan ASME BPVC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan kelembaban (Bab 2E) dengan pencegahan kegagalan mekanis (Bab 13B).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pengurasan manual sekali per giliran kerja (<em>shift</em>) pada <em>intercooler</em> berkelembaban tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian korosi dan pemantauan fouling penukar panas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga efisiensi perpindahan panas dan mencegah kebocoran fluida pendingin ke aliran gas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan indikator pemantauan <em>fouling</em> ($\Delta P$ dan <em>approach temperature</em>) serta jadwal pembersihan preventif.</p>
  <h4>Poin bahasan</h4><p>Penumpukan kerak atau korosi menaikkan tahanan termal ($R_f$) sekaligus menaikkan $\Delta P$; pemantauan selisih tekanan sisi gas/air dan efektivitas termal mendeteksi degradasi jauh sebelum <em>trip</em> suhu tinggi. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$UA_{eff} = Q / \Delta T_{lm}$: konduktansi termal efektif sebagai indikator penuaan/<em>fouling</em>. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tren $UA_{eff}$ dan $\Delta P$ bulanan untuk menentukan kapan pembersihan mekanis (<em>hydro-jetting</em>) atau kimia wajib dilakukan. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan $\Delta T$ keluar <em>aftercooler</em> sebesar 8 °C di atas desain pada beban sama disertai penurunan $\Delta T$ air pendingin mengonfirmasi terjadinya <em>fouling</em> berat pada sisi tabung. Latihan: jelaskan risiko jika tekanan sisi gas jauh lebih tinggi dari sisi air saat tabung bocor. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia perawatan air boiler atau inhibitor korosi berpaten.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pemeliharaan stasiun pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan hanya satu sisi penukar panas tanpa memeriksa potensi penyumbatan oleh kerak/lumpur di sisi lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi pada Unit Pemisahan Udara (ASU) dan Blast Furnace</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakteristik khusus kompresor aksial udara utama (MAC) pada pabrik gas industri dan metalurgi.</p>
  <details>
  <summary><h3>A. Kebutuhan udara utama (MAC) pada pabrik pemisahan udara</h3></summary>
  <p><strong>Catatan:</strong> Profil beban konstan bervolume sangat besar dengan efisiensi sebagai pendorong utama biaya operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran <em>Main Air Compressor</em> (MAC) dalam memasok udara bersih bertekanan stabil ke kolom distilasi kriogenik ASU.</p>
  <h4>Poin bahasan</h4><p>Operasi kontinu 24/7 sepanjang tahun; kapasitas lazim 100.000 hingga >500.000 Nm³/jam pada tekanan 5–7 bar(a); konfigurasi aksial murni atau aksial-sentrifugal gabungan (<em>AX-RAD</em>) untuk efisiensi optimal di tekanan akhir. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>SEC (<em>Specific Energy Consumption</em>): kWh per Nm³ atau per ton O₂ produk. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan rentang operasi musiman ASU (variasi suhu 20–38 °C di daerah tropis) dan periksa bagaimana VSV menahan aliran massa oksigen tetap konstan tanpa memicu <em>blow-off</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghemat 1% daya poros pada MAC 25 MW yang beroperasi 8.500 jam/tahun menghemat lebih dari 2,1 GWh listrik per tahun. Latihan: sebutkan alasan mengapa konfigurasi <em>AX-RAD</em> populer pada ASU modern. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses distilasi kriogenik oksigen/nitrogen di dalam <em>cold box</em>.</p>
  <h4>Keterkaitan</h4><p>Menerapkan dasar efisiensi Bab 2–5 dan regulasi VSV Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dampak perubahan kepadatan udara siang–malam terhadap kebutuhan bukaan VSV sehingga memicu fluktuasi tekanan kolom distilasi.</p>
  </details>
  <details>
  <summary><h3>B. Sistem filtrasi udara masuk dan proteksi debu/garam</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kualitas udara masuk menentukan umur sudu, kestabilan margin <em>surge</em>, dan frekuensi pencucian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tahap filtrasi udara masuk, batas beda tekan ($\Delta P_{filter}$), dan proteksi terhadap kabut garam atau partikel abrasif.</p>
  <h4>Poin bahasan</h4><p>Rumah filter bertingkat (<em>pre-filter</em>, filter halus EPA/F9, pemisah kabut di daerah pesisir); setiap kenaikan $\Delta P_{filter}$ langsung menurunkan tekanan isap $P_1$, menaikkan rasio tekanan $\Pi$, dan memakan daya ekstra; bahaya kolaps filter atau korosi pitting klorida. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P_{filter,clean}$ vs $\Delta P_{filter,changeout}$ (mis. 250 Pa → 600–800 Pa). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dampak kenaikan $\Delta P_{filter}$ sebesar 500 Pa pada laju aliran massa dan rasio tekanan kompresor 6 bar(a). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi pantai, masuknya aerosol garam ke kompresor aksial menyebabkan kerak lengket di tingkat awal dan korosi retak tegang pada sudu baja tahan karat. Latihan: hitung kerugian daya kira-kira jika tekanan isap turun 1 kPa akibat filter tersumbat. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian laboratorium efisiensi filter partikulat EN 779/ISO 16890.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan <em>fouling</em> sudu (Bab 4E) dengan keandalan jangka panjang stasiun (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian filter udara masuk melampaui batas beda tekan desain demi menghemat biaya filter.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi VSV dan sistem blow-off senyap pada ASU</h3></summary>
  <p><strong>Catatan:</strong> Mengelola penurunan beban produk oksigen tanpa merusak ketenangan lingkungan atau tekanan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan strategi perpaduan VSV dan <em>blow-off silencer</em> saat permintaan O₂ turun mendadak atau terjadi gangguan hilir.</p>
  <h4>Poin bahasan</h4><p>VSV menangani variasi beban lambat (~70–100% aliran) secara hemat energi; <em>blow-off</em> cepat ke atmosfer melindungi kompresor saat laju penurunan melewati batas bawah VSV atau saat <em>cold box trip</em>; integrasi peredam suara bertingkat agar aman di area pabrik. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{min,VSV}$: aliran minimum stabil dengan VSV tertutup penuh tanpa <em>blow-off</em>. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan urutan kontrol saat konsumsi O₂ pabrik baja mendadak anjlok 40%: tutup VSV hingga batas minimum → buka <em>blow-off</em> sisa aliran untuk tetap di kanan SCL. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama <em>turnaround</em> sebagian, <em>blow-off</em> mempertahankan aliran minimum MAC agar unit kriogenik tidak harus dimatikan penuh bila gangguan hanya beberapa jam. Latihan: jelaskan konsekuensi memilih katup <em>blow-off</em> tanpa <em>silencer</em> yang sesuai. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penampungan oksigen cair (LOX tank) cadangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 9A–9E (<em>blow-off</em> & kebisingan).</p>
  <h4>Kesalahan umum</h4><p>Membuka <em>blow-off</em> secara prematur sebelum VSV mencapai bukaan minimum sehingga membuang udara terkompresi secara sia-sia.</p>
  </details>
  <details>
  <summary><h3>D. Kompresor udara tanur tinggi (blast furnace blower)</h3></summary>
  <p><strong>Catatan:</strong> Tantangan beban dinamis bertekanan fluktuatif akibat siklus penyalaan kompor panas (<em>hot blast stoves</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami gangguan aliran cepat khas <em>blast furnace</em> (pergantian <em>stove</em>) dan dampaknya pada stabilitas anti-<em>surge</em>.</p>
  <h4>Poin bahasan</h4><p>Pergantian antar-<em>hot blast stove</em> (<em>changeover</em>) menimbulkan lonjakan tekanan dan perubahan volume pipa seketika; aliran udara juga sangat besar sehingga respons katup <em>blow-off</em> dan margin SCL harus disetel tangguh menghadapi gangguan periodik. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus <em>stove changeover</em>: fluktuasi $\Delta P_{sys}$ berulang setiap 30–60 menit. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis titik operasi kompresor selama transisi <em>stove</em> dan pastikan terdapat margin dinamis cukup agar katup anti-<em>surge</em> tidak <em>hunting</em> setiap jam. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika katup <em>stove</em> yang sedang diisi udara dingin menutup tidak sinkron dengan katup keluar, tekanan header melompat tajam dan langsung menguji kecepatan aksi <em>open-loop backup</em> anti-<em>surge</em>. Latihan: usulkan strategi mitigasi agar transisi <em>stove</em> tidak memicu <em>blow-off</em> berulang. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi metalurgi peleburan bijih besi di dalam tanur tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan konsep margin dinamis Bab 10C pada kondisi proses nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyetel garis kontrol anti-<em>surge</em> terlalu mepet ke SLL hanya berdasarkan kondisi tunak tanpa memperhitungkan lonjakan <em>stove changeover</em>.</p>
  </details>
  <details>
  <summary><h3>E. Pengoperasian udara bebas minyak (oil-free) dan keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Alasan mengapa pencemaran uap minyak pada udara tekan ASU merupakan bahaya ledakan serius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan desain perapat dan pencegahan migrasi kabut minyak pelumas ke jalur aliran udara ASU.</p>
  <h4>Poin bahasan</h4><p>Hidrokarbon/minyak dari sistem pelumas bantalan yang terbawa ke <em>cold box</em> kriogenik dapat mengendap di zona oksigen cair dan memicu ledakan; penggunaan perapat labirin bertekanan udara penyangga (<em>buffer air</em>), ventilasi atmosfer, dan sistem <em>oil mist eliminator</em> tangki oli. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan <em>buffer seal</em> > tekanan kabut oli rumah bantalan. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit skema perapat poros dan pastikan aliran udara penyangga selalu aktif selama mesin beroperasi maupun saat <em>turning gear</em> berputar. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tersumbatnya ventilasi rongga drainase antara labirin gas dan labirin oli membuat kabut minyak masuk ke aliran udara menuju <em>intercooler</em>—pelanggaran keselamatan kritis pada ASU. Latihan: sebutkan 3 instrumen pengaman untuk mencegah kontaminasi minyak pada kompresor ASU. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas analitik ppm hidrokarbon total (THC) di dalam <em>reboiler</em> oksigen cair.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan perapat poros di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran tipis oli pada perapat poros udara hanya masalah kebersihan biasa padahal pada ASU berisiko kebakaran/ledakan oksigen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi pada Stasiun Kompresor Pipa Gas Alam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tantangan kompresor di stasiun transmisi pipa gas: fluktuasi aliran, perubahan komposisi gas, jarak antar-stasiun, dan keamanan gas mudah terbakar.</p>
  <details>
  <summary><h3>A. Tata letak dan arsitektur stasiun kompresor pipa</h3></summary>
  <p><strong>Catatan:</strong> Aliran gas dari pipa utama melewati pemisah cairan, kompresor, pendingin, hingga kembali ke jaringan transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi subsistem utama stasiun kompresor pipa gas dan fungsi setiap elemen terhadap keandalan kompresor.</p>
  <h4>Poin bahasan</h4><p><em>Inlet scrubber / filter-separator</em> (mencegah cairan dan debu las/karat masuk); katup isolasi stasiun dan <em>bypass</em>; susunan unit paralel atau seri; <em>gas cooler</em> (umumnya ACHE); jalur <em>recycle</em> tertutup; sistem <em>blowdown</em> darurat ke <em>vent/flare</em>. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tekanan tipikal stasiun pipa transmisi: $\Pi \approx 1,2\text{--}1,8$ per stasiun (single/multi-stage); aplikasi tekanan sangat tinggi/injeksi jauh lebih besar. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri jalur aliran gas saat stasiun dalam mode operasi normal, mode <em>recycle</em> tertutup, dan mode <em>station bypass</em> penuh. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada stasiun transmisi gas jarak jauh, ketika rasio tekanan rendah namun aliran sangat tinggi, kompresor paralel lebih sesuai; ketika terjadi penurunan tekanan sumur drastis di masa tua lapangan, konfigurasi dapat diubah ke seri. Latihan: identifikasi alasan mutlak keberadaan <em>inlet scrubber</em> sebelum kompresor pipa gas. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perencanaan jaringan pipa transmisi nasional atau standar keselamatan pipa ASME B31.8 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyatukan tata letak pipa Bab 9D dan pendingin Bab 14C ke dalam satu sistem stasiun.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur <em>recycle</em> tanpa melewati <em>inlet scrubber</em> sehingga partikel pipa baru terisap berulang kali.</p>
  </details>
  <details>
  <summary><h3>B. Perubahan komposisi gas dan pengaruhnya terhadap titik operasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa gas dari banyak sumur atau pencampuran LNG mengubah densitas, $Z$, dan batas daya stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak variasi berat molekul gas alam ($MW$) dan suhu tanah musiman terhadap performa kompresor serta keakuratan SCL.</p>
  <h4>Poin bahasan</h4><p>Gas kaya hidrokarbon berat menaikkan $MW$ dan rasio tekanan $\Pi$, sekaligus menaikkan konsumsi daya; pentingnya pembaruan data komposisi berkala atau penggunaan koordinat invarian (Bab 10B) pada anti-<em>surge controller</em>. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$SG = MW / 28,97$: berat jenis gas relatif terhadap udara. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perubahan daya poros dan tekanan buang jika $SG$ naik dari 0,58 ke 0,68 pada laju aliran volumetrik aktual dan kecepatan putar konstan. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: masuknya pasokan gas terkait (<em>associated gas</em>) lebih berat meningkatkan tekanan keluar melebihi batas pipa (MAOP) jika pengendali tidak membatasi rpm. Latihan: sebutkan dua instrumen lapangan untuk mendeteksi perubahan densitas gas secara langsung. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan nilai kalor gas untuk transaksi jual beli (custody transfer AGA 8).</p>
  <h4>Keterkaitan</h4><p>Menerapkan formulasi gas nyata Bab 2C dan invariansi SCL Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $SG$ tetap dari dokumen proyek awal selama bertahun-tahun padahal sumber sumur telah berubah.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen variasi permintaan dan line-packing</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana operator memanfaatkan kapasitas penyimpanan pipa untuk meredam fluktuasi harian tanpa memaksa kompresor masuk <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep <em>line-pack</em> dan koordinasi kecepatan kompresor menghadapi puncak beban pagi/malam serta penurunan beban akhir pekan.</p>
  <h4>Poin bahasan</h4><p>Pengaturan tekanan buang dan laju aliran mengikuti jadwal pengiriman gas; menjaga operasi di luar zona <em>recycle</em> sebisa mungkin demi menekan pemakaian bahan bakar turbin; penggunaan <em>lead-lag</em> multi-unit paralel. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Line-pack</em>: massa gas yang tersimpan secara elastis di dalam volume pipa transmisi di antara dua stasiun. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun strategi pengurangan beban stasiun 3 unit saat demand turun dari 100% ke 55%: turunkan rpm bersama hingga batas efisien → matikan 1 unit → sesuaikan dua unit sisa agar terhindar dari <em>recycle</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan sedikit tekanan pipa sebelum puncak beban malam (<em>packing</em>) menghindarkan stasiun menyalakan unit cadangan hanya untuk beberapa jam. Latihan: sebutkan kerugian energi jika 3 unit dibiarkan berjalan paralel pada beban masing-masing 40% dengan <em>recycle</em> terbuka. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model optimasi harga gas pasar atau kontrak penalti pengiriman (<em>nomination</em>).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip operasi paralel Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh unit paralel berjalan terus saat beban rendah hanya demi kenyamanan operator sehingga memboroskan gas bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan gas kering dan perapat poros (dry gas seal)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa stasiun pipa modern meninggalkan <em>oil film seal</em> dan beralih ke <em>dry gas seal</em> (DGS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip dasar keselamatan, kebutuhan gas penyaring, dan pemantauan kebocoran <em>dry gas seal</em> pada kompresor gas alam.</p>
  <h4>Poin bahasan</h4><p>DGS menggunakan alur mikro spiral pada cincin silikon karbida yang mengangkat permukaan dengan film gas tipis (~3–5 $\mu\text{m}$); menghilangkan kontaminasi oli ke pipa gas; wajib menggunakan gas perapat kering, bersih, dan terfiltrasi (>1 $\mu\text{m}$ absolut) dengan pemanas di atas titik embun. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Primary vent</em> vs <em>secondary vent</em> DGS; batas margin titik embun gas perapat ($\ge 15\text{--}20\text{ K}$ di atas dew point). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sistem pengondisian gas perapat selama <em>startup/shutdown</em> (ketika tekanan isap rendah) di mana gas eksternal bertekanan atau <em>booster</em> diperlukan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gas perapat dingin membawa kondensat cair ke antara cincin DGS, film gas rusak seketika dan memicu gesekan fatal serta lonjakan aliran <em>primary vent</em> menuju trip ESD. Latihan: sebutkan dua alasan mengapa gas nitrogen kering sering dipakai pada <em>secondary barrier seal</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang profil mikro alur spiral hidrodinamika DGS.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan pembahasan perapat Bab 18 dan prosedur <em>startup</em> Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Mengambil gas perapat langsung dari pipa sebelum pemanas dan filter halus saat stasiun baru mulai bertekanan.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan kebocoran, depressurization, dan area berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi zona bahaya gas mudah terbakar dan prosedur pelepasan tekanan aman pada stasiun kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mitigasi utama kebakaran, ledakan, dan bahaya aliran balik pada stasiun kompresor pipa gas.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi area berbahaya (Zone 1/2 atau Class I Div 1/2); detektor gas dan api di dalam ruang kompresor; sistem <em>vent/blowdown</em> cepat saat ESD untuk membatasi bahan bakar saat kebakaran; pencegahan <em>air ingress</em> setelah <em>blowdown</em> dengan pengisian nitrogen. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Laju depresurisasi darurat API 521 (target turun ke setengah tekanan desain atau 7 bar dalam ~15 menit sesuai kasus; standar API 521 berada di luar rujukan utama [S-1]–[S-5] dan disebut sebagai konteks keselamatan fasilitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit daftar <em>safety shutdown</em> stasiun: pastikan penutupan katup isolasi batas pagar (<em>station ESD valves</em>) dan pembukaan katup <em>blowdown</em> terkoordinasi dengan aman. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat detektor gas mengonfirmasi kebocoran di gedung kompresor (2oo3 voting), sistem langsung memicu ESD, menutup katup isolasi stasiun, dan membuang gas terperangkap ke <em>stack</em> tinggi yang aman. Latihan: jelaskan mengapa katup <em>blowdown</em> harus terbuka dengan kontrol suara dan arah angin aman. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail pipa pembuangan api (<em>flare radiation</em> API 521).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keselamatan transien ESD pada Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan ventilasi <em>primary vent</em> DGS di area rendah tertutup tanpa memperhatikan penyebaran gas dan arah angin dominan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pencocokan Kompresor ke Penggerak (Turbin Gas, Uap, dan Motor)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana kurva torsi, daya, dan kecepatan kompresor aksial harus cocok dengan karakteristik mesin penggeraknya.</p>
  <details>
  <summary><h3>A. Pencocokan kompresor dengan turbin gas dua poros</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan turbin gas <em>split-shaft</em> dalam menyediakan fleksibilitas kecepatan lebar bagi stasiun kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kesetimbangan daya dan kecepatan antara turbin daya (<em>power turbine</em>) dengan kurva penyerapan daya kompresor.</p>
  <h4>Poin bahasan</h4><p>Pada turbin dua poros, <em>gas generator</em> bebas menyesuaikan kecepatan sementara <em>power turbine</em> memutar kompresor; kurva daya turbin berubah terhadap suhu ambient (saat ambient panas, daya turbin turun tajam padahal gas lebih ringan dan aliran volumetrik naik). [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{avail}(T_{amb}) \ge P_{req} / \eta_{mech}$: syarat pencocokan daya kontinu. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva daya tersedia turbin gas pada 15 °C dan 40 °C terhadap kurva daya kompresor aksial pada berbagai aliran untuk melihat batas operasi maksimum di musim panas. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat suhu ambient naik dari 15 °C ke 40 °C, daya turbin gas dapat merosot 15–20% sehingga kompresor terpaksa menurunkan rpm atau mengurangi kapasitas pengiriman. Latihan: jelaskan mengapa turbin satu poros kurang cocok untuk beban kompresor yang butuh rentang rpm lebar. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan siklus termodinamika Brayton turbin gas secara mendalam (milik buku turbin gas).</p>
  <h4>Keterkaitan</h4><p>Langsung berhubungan dengan koreksi suhu masuk Bab 2D dan kontrol kecepatan Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Merancang kapasitas daya penggerak hanya pada kondisi ISO 15 °C tanpa menyisakan margin daya untuk suhu lingkungan puncak lokasi.</p>
  </details>
  <details>
  <summary><h3>B. Pencocokan dengan turbin uap penggerak langsung</h3></summary>
  <p><strong>Catatan:</strong> Keandalan tinggi di pabrik kimia/kilang/ASU yang memiliki suplai uap proses melimpah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan dan batas pengaturan kecepatan turbin uap penggerak kompresor aksial.</p>
  <h4>Poin bahasan</h4><p>Rentang kecepatan sangat lebar dan torsi awal besar; efisiensi sangat bergantung pada tekanan/suhu uap masuk dan vakum kondensor; sering digunakan di kilang/ASU untuk mengurangi beban puncak jaringan listrik dan memanfaatkan uap limbah proses. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Steam rate</em> spesifik (kg uap/kWh); rasio <em>turndown</em> kecepatan governor turbin uap. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas daya governor turbin uap saat terjadi kondisi terberat (mis. udara dingin di kompresor aksial yang membuat densitas dan daya poros melonjak naik). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor udara ASU berdaya 20 MW yang digerakkan turbin uap tetap sanggup melewati kecepatan kritis dengan halus selama <em>warm-up</em> uap dikendalikan baik. Latihan: identifikasi penyebab turunnya daya tersedia turbin uap saat vakum kondensor memburuk di musim panas. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sudu turbin uap maupun sistem kondensor uap (milik Buku 74–75).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem uap pabrik dengan keandalan kontinu ASU Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan kebutuhan daya kompresor udara pada pagi dingin hingga katup governor turbin uap membuka penuh (<em>wide open</em>).</p>
  </details>
  <details>
  <summary><h3>C. Motor listrik sinkron/induksi dan masalah starting torque</h3></summary>
  <p><strong>Catatan:</strong> Tantangan menarik rotor kompresor aksial berinersia tinggi dari diam ke kecepatan sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah kurva torsi awal motor melampaui kurva torsi beban aerodinamis kompresor termasuk inersia total.</p>
  <h4>Poin bahasan</h4><p>Kompresor berkapasitas besar membutuhkan motor sinkron/induksi tegangan menengah; torsi inersia ($J \alpha$) mendominasi saat akselerasi; keharusan membuka <em>blow-off/recycle</em> 100% dan menutup VSV untuk meminimalkan torsi beban selama <em>start</em>; batas <em>locked-rotor thermal time</em>. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{motor}(N) - T_{load}(N) = J_{tot} \frac{d\omega}{dt}$: syarat percepatan positif di semua rpm. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu akselerasi perkiraan dari kurva torsi bersih dan inersia total (motor + kopling + gear + kompresor) serta pastikan masih di bawah batas pemanasan lilitan motor. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila katup <em>recycle</em> gagal membuka penuh saat motor 18 MW melakukan <em>direct-on-line start</em>, torsi aerodinamis di 85% rpm melampaui torsi motor sehingga motor macet dan <em>trip</em> termal. Latihan: jelaskan keunggulan <em>soft starter</em> atau VFD selama <em>startup</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang transformator listrik atau proteksi relai arus lebih (milik Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa <em>permissive</em> katup anti-<em>surge</em> terbuka 100% wajib pada Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kebutuhan torsi <em>start</em> hanya dari torsi gesek bantalan tanpa memperhitungkan momen inersia rotor dan torsi aerodinamis.</p>
  </details>
  <details>
  <summary><h3>D. Gearbox penaik kecepatan dan kopling fleksibel</h3></summary>
  <p><strong>Catatan:</strong> Antarmuka mekanis penting saat motor 1.500/1.800 rpm harus memutar kompresor aksial 4.000–7.000 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi, rugi daya mekanis, dan pemeriksaan operasional <em>speed-increasing gearbox</em> serta kopling diafragma.</p>
  <h4>Poin bahasan</h4><p>Rugi mekanis roda gigi tipikal 1,5–2,5%; pentingnya pendinginan dan penyaringan oli bersama; kopling fleksibel tanpa pelumasan (<em>dry metallic disc/diaphragm coupling</em>) untuk meminimalkan ketidaksejajaran termal dan gaya aksial antar-poros. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{driver} = P_{gas} + P_{bearing/seal} + P_{gear}$; $P_{gear} \approx (0,015\text{--}0,025) P_{comp}$. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan rugi mekanis <em>gearbox</em> dan periksa batas torsi maksimum sesaat saat terjadi hubungan singkat listrik atau <em>surge</em> keras. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 10 MW membutuhkan tambahan daya ~200 kW hanya untuk mengatasi rugi gesek dan pengadukan oli (<em>windage</em>) di dalam <em>gearbox</em> kecepatan tinggi. Latihan: sebutkan dua gejala awal keausan roda gigi sebelum kerusakan gigi fatal terjadi. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kekuatan lentur/pitting gigi AGMA atau analisis dinamika torsi (torsional vibration penuh).</p>
  <h4>Keterkaitan</h4><p>Melengkapi neraca daya total dari Bab 2A hingga spesifikasi sistem pelumasan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan tinggi poros akibat ekspansi termal (<em>thermal growth</em>) saat melakukan penyelarasan (<em>alignment</em>) kopling dingin.</p>
  </details>
  <details>
  <summary><h3>E. Margin daya API 617 dan analisis beban puncak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapasitas cadangan mesin penggerak agar aman terhadap deviasi gas, keausan, dan cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria margin daya minimum API 617 dalam memilih ukuran penggerak kompresor aksial.</p>
  <h4>Poin bahasan</h4><p>API 617 mensyaratkan penggerak memiliki margin daya tambahan di atas titik daya maksimum terjamin (umumnya minimal +10% untuk penggerak listrik/uap, disesuaikan untuk kondisi <em>fouling</em>, variasi densitas, dan mode <em>recycle</em>); verifikasi titik <em>end-of-curve</em> / <em>overload</em>. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{driver,rated} \ge 1,10 \times P_{max,guaranteed}$ (acuan umum untuk penggerak non-turbin gas atau sesuai kontrak API 617). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya penggerak minimum yang dibutuhkan pada titik operasi paling berat (suhu dingin, <em>fouling</em> 3%, rugi <em>gearbox</em> 2%, ditambah margin 10%). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila daya gas desain 10 MW, namun pada kondisi dingin + <em>fouling</em> daya naik ke 10,8 MW dan rugi mekanis 0,35 MW, maka penggerak minimal harus $\ge 1,10 \times 11,15 = 12,27\text{ MW}$. Latihan: identifikasi skenario mana yang biasanya menghasilkan konsumsi daya terbesar pada kompresor udara aksial. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail klausul komersial garansi daya kontrak EPC.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup dimensi pemilihan penggerak sebelum masuk ke subsistem mekanis pendukung (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan margin 10% hanya pada kondisi desain ISO tanpa memeriksa kondisi suhu ambient paling ekstrem atau <em>choke/stonewall</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Subsistem Pendukung: Pelumasan, Perapat, dan Proteksi Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum subsistem utilitas mekanis yang menjaga poros kompresor aksial tetap melayang aman selama puluhan ribu jam operasi.</p>
  <details>
  <summary><h3>A. Sistem oli pelumas (lube oil console) berstandar API 614</h3></summary>
  <p><strong>Catatan:</strong> Jantung sirkulasi pendinginan dan pembentukan lapisan film hidrodinamis di seluruh bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen wajib konsol oli pelumas API 614 dan filosofi redundansi untuk mencegah <em>dry bearing</em> saat darurat.</p>
  <h4>Poin bahasan</h4><p>Pompa utama & cadangan otomatis (<em>auto-start</em> saat tekanan turun); pendingin oli ganda; filter dupleks tanpa henti aliran; akumulator pulsa atau <em>rundown tank</em> (tangki gravitasi di ketinggian) guna melumasi bantalan selama <em>coast-down</em> saat listrik padam total. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lube oil supply pressure</em> tipikal 1,5–2,5 bar(g) pada header bantalan; filtrasi umum $\le 10\text{--}25\text{ }\mu\text{m}$ absolut. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keandalan peralihan pompa cadangan dan waktu aliran gravitasi <em>rundown tank</em> agar mencukupi seluruh durasi perlambatan rotor. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat terjadi pemadaman listrik total, <em>rundown tank</em> menyediakan aliran oli gravitasi selama 15–20 menit hingga rotor berhenti berputar total tanpa merusak logam putih (<em>babbitt</em>) bantalan. Latihan: sebutkan alasan pemasangan filter oli dupleks alih-alih filter tunggal. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian kimia/viskositas oli pelumas laboratorium (TAN, partikel ISO 4406).</p>
  <h4>Keterkaitan</h4><p>Prasyarat keselamatan pra-<em>startup</em> pada Bab 12A dan prosedur <em>post-lube</em> Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan pendingin oli dengan tekanan oli lebih rendah dari tekanan air pendingin sehingga jika bocor, air masuk mencemari seluruh tangki oli.</p>
  </details>
  <details>
  <summary><h3>B. Bantalan jurnal dan bantalan aksial (tilting-pad bearings)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kompresor aksial berkecepatan tinggi memilih bantalan <em>tilting-pad</em> daripada <em>plain sleeve</em> sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan stabilitas dinamis bantalan <em>tilting-pad</em> dan batas pemantauan suhu logam pad.</p>
  <h4>Poin bahasan</h4><p>Bantalan <em>tilting-pad</em> memiliki kekakuan silang (<em>cross-coupled stiffness</em>) sangat kecil sehingga jauh lebih tahan terhadap ketidakstabilan pusaran oli (<em>oil whirl/whip</em>); bantalan aksial ganda (aktif dan inaktif) menahan variasi gaya dorong aerodinamis saat transien. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{pad}$: alarm tipikal 95–105 °C, trip 110–120 °C (tergantung spesifikasi OEM dan kelas oli). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau sebaran suhu antar-pad (bukan hanya nilai tertinggi): perbedaan mencolok antar-pad pada sisi yang sama dapat menandakan ketidaksejajaran poros atau defleksi dukungan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu pad bantalan aksial sisi aktif sebesar 15 °C disertai naiknya beda tekanan rongga <em>balance piston</em> menunjukkan keausan perapat internal yang membebani bantalan tekan. Latihan: bedakan fungsi bantalan aktif vs inaktif saat kondisi <em>surge</em> terjadi. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Reynolds hidrodinamis tipis untuk desain celah bantalan (milik buku tribologi/dinamika rotor).</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan kesehatan aksial Bab 13C dan pengantar Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan suhu oli buang gabungan (<em>drain oil temperature</em>) untuk mendeteksi <em>overheat</em> lokal pada satu pad bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Perapat labirin, carbon ring, dan dry gas seal</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan opsi teknologi penahan kebocoran gas di sepanjang poros kompresor aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknologi perapat poros sesuai sifat bahaya fluida, tekanan operasi, dan persyaratan keandalan stasiun.</p>
  <h4>Poin bahasan</h4><p><em>Labyrinth seal</em>: bebas kontak, sederhana, cocok bagi udara ASU (ada kebocoran terkontrol); <em>carbon ring</em>: celah lebih rapat dengan rugi minimal; <em>dry gas seal</em> (DGS): standar utama gas proses/hidrokarbon bertekanan tinggi karena nyaris tanpa kebocoran dan bebas minyak. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Leakage rate</em>: fungsi celah radial, jumlah gigi labirin, dan rasio tekanan. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit jalur ventilasi dan gas penyangga (<em>buffer gas</em>) sesuai bahaya fluida (udara beracun, mudah terbakar, atau oksigen/ASU). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian gigi labirin <em>balance piston</em> yang aus akibat gesekan selama overhaul memulihkan efisiensi internal kompresor sekaligus menurunkan beban bantalan aksial. Latihan: susun tabel perbandingan 3 tipe perapat berdasarkan tekanan, kebocoran, dan biaya. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan simulasi aliran kompresibel Fanno pada celah gigi labirin.</p>
  <h4>Keterkaitan</h4><p>Menyatu dengan aplikasi khusus ASU (Bab 15E) dan pipa gas (Bab 16D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan udara instrumen lembab sebagai <em>buffer gas</em> pada kompresor bertekanan rendah sehingga menimbulkan korosi dan karat pada poros.</p>
  </details>
  <details>
  <summary><h3>D. Instrumentasi proteksi mesin API 670</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur sensor permanen yang menjaga kompresor aksial beroperasi di bawah ambang kerusakan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan konfigurasi minimum sensor getaran radial, posisi aksial, <em>keyphasor</em>, dan suhu bantalan sesuai API 670 edisi ke-6.</p>
  <h4>Poin bahasan</h4><p>Dua <em>proximity probe</em> X–Y di setiap bantalan jurnal; dua probe aksial di kerah <em>thrust bearing</em>; probe <em>keyphasor</em> (referensi fase & rpm); modul alarm <em>Alert</em> dan trip <em>Danger</em> dengan logika <em>voting</em> (mis. <em>2oo2</em>) untuk menghindari <em>false trip</em> akibat kerusakan satu sensor; keluaran <em>buffered</em> untuk diagnostik lanjut. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas standar probe arus eddy: $7,87\text{ V/mm}$ ($200\text{ mV/mil}$); tegangan celah tengah (<em>gap</em>) sekitar $-10\text{ V DC}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tegangan celah (<em>gap voltage</em>) seluruh probe sebelum mesin ditutup, serta pastikan panjang kabel ekstensi cocok sempurna dengan driver (<em>proximitor</em>) kalibrasinya. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan memasang driver 5 m pada kabel probe 9 m mengacaukan faktor skala pembacaan sehingga mesin tampak aman padahal sudah mendekati batas trip. Latihan: jelaskan manfaat logika <em>2oo2 voting</em> antara probe X dan Y. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi SIL fungsional detail pada modul trip elektronik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data pemantauan primer untuk Bab 8E, Bab 13A, dan eskalasi ke Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Memotong atau menyambung kabel ekstensi probe arus eddy di lapangan seperti kabel sinyal DC biasa.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian proteksi, interlock, dan audit keandalan subsistem</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh jalur pengamanan bekerja akurat saat benar-benar dibutuhkan dalam keadaan darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal uji fungsional (<em>proof test</em>) bagi pompa oli cadangan, <em>rundown tank</em>, katup anti-<em>surge</em>, dan relai trip API 670.</p>
  <h4>Poin bahasan</h4><p>Uji putar/hidup otomatis pompa oli cadangan saat operasi (melalui katup uji tekanan rendah terkendali); verifikasi posisi <em>fail-open</em> katup anti-<em>surge</em> saat simulasi hilang udara instrumen selama <em>turnaround</em>; audit catatan <em>bypass</em> agar tidak ada interlock penting yang tertinggal nonaktif. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Bypass register</em>: daftar resmi tertulis dan berbatas waktu bagi setiap interlock yang dinonaktifkan sementara. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit bulanan atas seluruh <em>active bypass</em> dan verifikasi kalibrasi ulang sensor aliran/tekanan anti-<em>surge</em> setiap jadwal penghentian pabrik. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulasi penurunan tekanan header oli menunjukkan pompa cadangan baru menyala terlalu lambat akibat udara terjebak di rumah pompa (<em>air-bound</em>)—temuan yang menyelamatkan bantalan di insiden nyata. Latihan: susun daftar uji fungsional 5 interlock utama selama <em>turnaround</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi hukum bejana tekan oleh lembaga pengawas setempat.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat lulus <em>commissioning</em> (Bab 19) dan disiplin keselamatan operasional (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan suatu sensor getaran rusak berada dalam mode <em>bypass</em> berbulan-bulan tanpa penggantian atau pemantauan pengganti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Commissioning, Uji Performa (ASME PTC 10), dan Uji Surge</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana membuktikan di pabrik (FAT) dan lapangan (SAT) bahwa kompresor aksial memenuhi janji performa dan stabilitas.</p>
  <details>
  <summary><h3>A. Rencana FAT mekanis (mechanical run test) API 617</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian awal integritas mekanis, suhu bantalan, getaran, dan keutuhan perapat sebelum dikirim dari pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cakupan dan kriteria penerimaan <em>mechanical run test</em> berdurasi penuh sesuai API 617 edisi ke-9.</p>
  <h4>Poin bahasan</h4><p>Pengujian selama minimum 4 jam kontinu pada kecepatan maksimum kontinu (MCOS) dan uji <em>overspeed</em> singkat (115% atau sesuai ketentuan); pemantauan getaran poros X–Y, stabilitas suhu bantalan, runout listrik/mekanis, dan kebocoran oli/perapat; pembuatan <em>Bode plot</em> saat <em>run-up/coast-down</em> untuk memverifikasi lokasi kecepatan kritis. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>MCOS: <em>Maximum Continuous Operating Speed</em>; uji <em>overspeed</em> trip terverifikasi. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau laporan <em>mechanical run test</em> vendor: periksa apakah getaran selama seluruh pengujian berada di bawah batas izin API 617 dan apakah suhu bantalan telah stabil (<em>thermal equilibrium</em>). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila puncak resonansi terukur ternyata terlalu dekat dengan rentang operasi kontinu (<em>separation margin</em> kurang dari persyaratan API 617), rotor harus dimodifikasi sebelum dikirim ke lokasi. Latihan: identifikasi 4 data wajib yang harus tercatat pada laporan FAT mekanis. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian non-destruktif (NDT) ultrasonik/radiografi baja casing saat manufaktur.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pengiriman unit sebelum uji performa termodinamika (19B) dan instalasi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui pengiriman kompresor hanya karena getaran rendah pada uji singkat 30 menit sebelum suhu bantalan dan rumah mencapai kesetimbangan termal.</p>
  </details>
  <details>
  <summary><h3>B. Uji performa termodinamika ASME PTC 10-2022 (Tipe 1 vs Tipe 2)</h3></summary>
  <p><strong>Catatan:</strong> Standar utama pembuktian head politropik, efisiensi, daya poros, dan rasio tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan persyaratan Uji Tipe 1 dan Uji Tipe 2 beserta koreksi bilangan Reynolds sesuai ASME PTC 10-2022.</p>
  <h4>Poin bahasan</h4><p>Tipe 1: memakai gas asli/mendekati kondisi spesifikasi; Tipe 2: memakai gas substitusi (mis. CO₂, N₂, campuran inert) dengan keserupaan volume rasio, koefisien aliran, bilangan Mach, dan Reynolds; ASME PTC 10-2022 menggunakan persamaan gas nyata dan mewajibkan koreksi Reynolds tambahan bagi koefisien aliran dan koefisien kerja. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter keserupaan Tipe 2: $\phi$, $v_1/v_2$, $M_m$, $Re_m$ (seluruhnya wajib masuk toleransi Tabel ASME PTC 10-2022). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit dokumen prosedur uji vendor: pastikan EOS yang sama dipakai untuk desain dan evaluasi uji, dan periksa ketidakpastian pengukuran suhu/tekanan/laju aliran. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan EOS berbeda antara tahap desain dan tahap evaluasi uji gas alam dapat menghasilkan selisih efisiensi politropik palsu yang melampaui ketidakpastian instrumen. Latihan: jelaskan kapan Uji Tipe 2 lebih dipilih daripada Tipe 1 untuk kompresor gas alam bertekanan tinggi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan tabel toleransi berhak cipta ASME PTC 10-2022 secara verbatim.</p>
  <h4>Keterkaitan</h4><p>Menerapkan dasar termodinamika gas nyata dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan stabilisasi termal aliran gas (minimal 15–30 menit tunak) sebelum merekam satu titik uji performa.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur uji batas surge (surge test) lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menemukan koordinat SLL sejati dengan risiko kerusakan seminimal mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan protokol uji <em>surge</em> lapangan yang terkendali untuk memvalidasi dan mengkalibrasi garis kontrol anti-<em>surge</em>.</p>
  <h4>Poin bahasan</h4><p>Uji dilakukan secara bertahap dengan menyempitkan laju aliran pelan-pelan sambil memantau tren tekanan buang, $\Delta P$ aliran, getaran, dan bunyi; gunakan mode <em>manual/bias</em> terbatas dan pastikan tombol <em>open-loop dump</em> siap dibuka seketika saat tanda <em>incipient surge</em> muncul; catat koordinat minimal 3–5 titik sepanjang kurva kecepatan/VSV. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria henti uji: lonjakan fluktuasi $\Delta P$, penurunan mendadak $P_2$, atau alarm getaran/aksial. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan simulasi kering (<em>dry run</em>) respons katup <em>recycle</em> sebelum benar-benar mendorong aliran mendekati SLL aktual. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat uji lapangan menemukan SLL aktual berada 4% lebih ke kanan dari prediksi awal vendor akibat pengaruh tata letak pipa isap (<em>inlet elbow</em>), garis SCL langsung dikoreksi sehingga stasiun terlindungi sejak hari pertama. Latihan: susun daftar peran tim (operator DCS, insinyur anti-<em>surge</em>, pengamat lokal) selama uji <em>surge</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak mendorong kompresor ke dalam <em>deep surge</em> berkali-kali.</p>
  <h4>Keterkaitan</h4><p>Langsung memvalidasi garis kontrol SCL Bab 10 dan respons katup Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hanya satu titik uji <em>surge</em> di kecepatan penuh tanpa memeriksa bagaimana garis SLL melengkung pada kecepatan rendah atau bukaan VSV berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Uji respons katup anti-surge dan simulasi ESD/trip</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kecepatan buka penuh katup daur ulang cukup cepat menahan energi gas terperangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji langkah (<em>step test</em>) katup anti-<em>surge</em> dan uji penerimaan situs (SAT) skenario <em>trip</em> penggerak.</p>
  <h4>Poin bahasan</h4><p>Ukur waktu tunda mati (<em>dead time</em>) dan waktu langkah buka penuh (<em>full-stroke open</em>) katup secara langsung; verifikasi perilaku saat suplai udara instrumen diputus; uji <em>load rejection</em> untuk membuktikan tekanan buang dan aliran tetap stabil tanpa memicu <em>surge</em> keras. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dead time</em> ideal $\lt 0,2\text{ s}$; <em>full stroke open</em> $\lt 1\text{--}2\text{ s}$ sesuai ukuran dan volume pipa. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam posisi umpan balik katup dan sinyal perintah dengan laju pencuplikan cepat ($\ge 10\text{ Hz}$) selama uji langkah dan uji <em>blackout</em> instrumen. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian rekaman cepat mengungkap <em>dead time</em> 0,9 detik akibat saringan regulator udara instrumen kecil; penggantian ke selang lebih besar dan penambahan <em>volume booster</em> memangkas total waktu buka ke 1,1 detik. Latihan: bedakan hasil yang diukur pada <em>dead time</em> vs <em>stroking time</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian koordinasi relai listrik gardu induk.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan pembuktian keandalan skenario ESD Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecepatan katup hanya dari pengamatan mata di lapangan tanpa perekaman tren frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengambilan data baseline (benchmarking) pasca-komisioning</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan tolok ukur awal saat kompresor masih 100% bersih sebagai pembanding sepanjang umur operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan catatan <em>baseline</em> performa termodinamika, posisi VSV, dan getaran saat serah terima operasi.</p>
  <h4>Poin bahasan</h4><p>Simpan peta titik operasi bersih ($\eta_p, H_p, \Pi, \dot{V}_1, \Delta P_{filter}, UA_{cooler}$, suhu bantalan, dan getaran dasar API 670) pada beberapa beban; data inilah yang dipakai mendeteksi <em>fouling</em>, keausan labirin, dan degradasi efisiensi bertahun-tahun kemudian. [S-2], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Baseline signature</em> = kondisi referensi awal mesin sehat untuk perbandingan tren ($t=0$). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan paket data <em>baseline</em> bersama dokumentasi manual OEM dan hasil uji PTC 10 ke dalam sistem CMMS atau basis data teknik stasiun. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2 tahun setelah komisioning, insinyur dapat langsung membuktikan penurunan efisiensi politropik 3,2% dengan membandingkan titik operasi hari ini terhadap kurva <em>baseline</em> pada $\phi$ dan $N_{corr}$ sama. Latihan: sebutkan 6 parameter kunci yang wajib masuk lembar <em>baseline</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan kontrak jaminan ketersediaan suku cadang OEM.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal aktivitas pemantauan kinerja Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan kondisi suhu dan komposisi gas saat mengambil data <em>baseline</em> sehingga perbandingan masa depan menjadi bias.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Pemeliharaan, Pencucian Sudu, dan Manajemen Umur Kompresor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rutinitas perawatan untuk mempertahankan efisiensi, margin <em>surge</em>, dan ketersediaan stasiun kompresor aksial jangka panjang.</p>
  <details>
  <summary><h3>A. Pemantauan degradasi performa dan indeks fouling</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan penurunan efisiensi dan margin <em>surge</em> memerlukan tindakan pembersihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyimpangan efisiensi politropik dan head aktual terhadap <em>baseline</em> sebagai pemicu perawatan berbasis kondisi.</p>
  <h4>Poin bahasan</h4><p><em>Fouling</em> meningkatkan kekasaran sudu, mempertebal lapisan batas, menurunkan $\eta_p$ dan head sekaligus menggeser SLL ke kanan; pemantauan berkala pada aliran dan kecepatan terkoreksi sama memisahkan efek cuaca dari degradasi mekanis sesungguhnya. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \eta_p = \eta_{p,actual} - \eta_{p,baseline}$ (poin persen). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot tren $\Delta \eta_p$ dan beda tekan filter setiap minggu; jadwalkan pencucian sebelum penurunan efisiensi melewati ambang ekonomis (~2–3%) atau sebelum margin <em>surge</em> menyempit berbahaya. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehilangan efisiensi 2,5% pada kompresor aksial 15 MW meningkatkan biaya listrik/gas bahan bakar ratusan ribu dolar per tahun—jauh melampaui biaya satu kali pencucian. Latihan: sebutkan gejala mana yang membedakan <em>fouling</em> sudu dari kebocoran perapat labirin internal. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang model pembelajaran mesin untuk prediksi sisa umur pakai (<em>RUL</em>).</p>
  <h4>Keterkaitan</h4><p>Meneruskan langsung data <em>baseline</em> dari Bab 19E.</p>
  <h4>Kesalahan umum</h4><p>Menunggu terjadinya <em>surge</em> atau <em>trip</em> suhu tinggi baru menjadwalkan pemeriksaan <em>fouling</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pencucian online versus offline (crank wash)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan risiko dan efektivitas dua teknik pembersihan sudu kompresor aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan pencucian <em>online</em> cukup dan kapan pencucian <em>offline</em> (<em>crank wash</em>) wajib dilaksanakan.</p>
  <h4>Poin bahasan</h4><p><em>Online wash</em> menyemprotkan kabut halus cairan demineralisasi/deterjen ringan saat operasi kecepatan penuh—efektif mencegah penumpukan awal tingkat depan namun kurang menjangkau tingkat belakang yang panas; <em>offline crank wash</em> dilakukan saat mesin berhenti diputar rendah (<em>turning gear</em>), mampu membersihkan kerak tebal lebih tuntas dengan diikuti bilas dan pengeringan. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Laju aliran cairan cuci dan ukuran tetesan dibatasi ketat guna mencegah erosi sudu (umumnya tetesan halus $\lt 50\text{--}100\text{ }\mu\text{m}$). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh drainase <em>intercooler/casing</em> dibuka saat <em>offline wash</em> agar cairan tidak menggenang dan memicu korosi atau ketidakseimbangan saat <em>restart</em>. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lingkungan udara industri berminyak, kombinasi <em>online wash</em> ringan tiap 2 minggu dan <em>offline crank wash</em> saat penghentian terencana tiap 6–12 bulan menjaga efisiensi mendekati baru. Latihan: identifikasi dua bahaya terbesar jika laju semprot <em>online wash</em> terlalu besar. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menyebutkan merek dagang kimia deterjen khusus.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan filtrasi udara Bab 15B dan pencegahan <em>unbalance</em> Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>online wash</em> di lingkungan bersuhu mendekati titik beku tanpa sistem pencegahan es (<em>anti-icing</em>).</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi boroskopik dan pemeriksaan celah sudu</h3></summary>
  <p><strong>Catatan:</strong> Melihat kondisi internal kompresor tanpa membuka rumah belah horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik pemeriksaan boroskop rutin untuk mendeteksi dini retak, erosi, deposit, atau gesekan ujung sudu.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan melalui <em>borescope port</em> di tingkat awal, tengah, dan akhir saat jeda operasi; identifikasi <em>pitting</em> korosi, <em>foreign object damage</em> (FOD), keretakan tepi belakang, dan akumulasi deposit berminyak; catat perbandingan visual tiap inspeksi. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p><em>FOD</em>: kerusakan akibat benda asing (baut lepas, serpihan filter, kerikil). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemetaan visual sistematis per baris rotor dan stator, lalu bandingkan lebar goresan/retak terhadap batas penerimaan manual OEM. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi boroskop rutin menemukan satu baut pelapisan saluran isap yang hampir lepas—temuan yang mencegah kehancuran total seluruh 12 tingkat rotor aksial. Latihan: jelaskan mengapa pemeriksaan boroskop sangat disarankan segera setelah terjadinya <em>surge</em> keras. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian radiografi atau pewarna penetran (dye penetrant) saat overhaul penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tindak lanjut dari insiden <em>rubbing</em> Bab 13D atau <em>surge counter</em> Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menutup lubang port boroskop dengan torsi berlebihan atau tanpa mengunci kawat pengaman (<em>lock-wire</em>).</p>
  </details>
  <details>
  <summary><h3>D. Overhaul besar (major turnaround) dan rekondisi rotor</h3></summary>
  <p><strong>Catatan:</strong> Tahapan pembongkaran terencana rumah belah horizontal untuk memulihkan keandalan puluhan tahun berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan cakupan teknis utama pada <em>major turnaround</em> kompresor aksial (pembukaan <em>casing</em>, inspeksi rotor, bantalan, dan perapat).</p>
  <h4>Poin bahasan</h4><p>Pembukaan penutup atas <em>casing</em> dengan kontrol kesimetrian; pencatatan seluruh celah radial ujung sudu dan celah labirin sebelum/sesudah (<em>as-found / as-left</em>); NDT sudu dan akar sudu; pelapisan ulang lapisan abradable bila aus; penyeimbangan ulang rotor sebelum pemasangan. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Data <em>as-found</em> (sebelum perbaikan) vs <em>as-left</em> (sesudah perbaikan). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun paket pekerjaan overhaul yang menyinkronkan pemeliharaan kompresor dengan penggerak (turbin/motor) dan <em>gearbox</em> guna meminimalkan waktu henti pabrik. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pencatatan celah <em>as-found</em> membuktikan celah ujung tingkat 10–12 melebar 0,6 mm dibanding spesifikasi awal—alasan pasti di balik turunnya margin <em>surge</em> sebesar 4% sebelum overhaul. Latihan: sebutkan 3 suku cadang <em>long-lead</em> yang wajib tersedia sebelum membuka <em>casing</em>. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail teknik las perbaikan (<em>weld repair</em>) sudu berpaduan khusus.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengelolaan celah ujung (Bab 5B) dan integritas perapat (Bab 18C).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan dimensi <em>as-found</em> sehingga akar penyebab degradasi efisiensi tidak pernah terungkap.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan suku cadang kritis dan analisis keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya inventori dengan risiko waktu henti stasiun bernilai jutaan dolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan suku cadang kompresor aksial ke dalam kategori habis pakai, strategis, dan rotor cadangan lengkap.</p>
  <h4>Poin bahasan</h4><p>Barang habis pakai (filter, O-ring, pad bantalan); komponen strategis waktu tunggu lama (<em>dry gas seal cartridge</em>, katup anti-<em>surge</em>/trim, aktuator VSV); keputusan menyimpan rotor cadangan penuh (<em>spare rotor</em>) berdasarkan biaya <em>downtime</em> produksi harian. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF (<em>Mean Time Between Failures</em>); biaya <em>downtime</em> harian stasiun. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai ekonomis menyimpan satu <em>spare DGS cartridge</em> dan <em>spare rotor</em> dengan membandingkan biaya modal simpan terhadap kerugian berhentinya pabrik selama 8–16 minggu. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ASU tunggal pemasok kilang besar, ketiadaan <em>spare bearing/seal</em> saat kegagalan dapat memaksa penghentian pabrik kilang dengan kerugian harian jauh melampaui harga suku cadang itu sendiri. Latihan: sebutkan aturan penyimpanan <em>spare rotor</em> (rotasi periodik, kontrol kelembaban, pelapisan antikarat). [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pemodelan simulasi Monte Carlo inventori suku cadang.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek perawatan operasional sebelum tinjauan retrofit dan evaluasi masa depan (Bab 21).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan rotor cadangan secara horizontal bertahun-tahun tanpa memutarnya berkala atau mengontrol kelembaban ruang penyimpanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Retrofit, Peningkatan Efisiensi, dan Studi Kasus Stasiun</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep rekayasa kompresor aksial dan anti-<em>surge</em> ke dalam keputusan peningkatan performa, modernisasi kontrol, serta evaluasi kasus nyata.</p>
  <details>
  <summary><h3>A. Re-rating dan upgrade aerodinamika sudu</h3></summary>
  <p><strong>Catatan:</strong> Kapan mengganti profil sudu atau memperbarui tingkat lebih ekonomis daripada membeli mesin baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelayakan <em>re-rating</em> (penggantian bundel sudu/rotor) ketika kebutuhan tekanan atau aliran pabrik berubah permanen.</p>
  <h4>Poin bahasan</h4><p>Perubahan proses permanen membuat kompresor lama terus beroperasi di dekat <em>surge</em> atau <em>choke</em> dengan efisiensi buruk; retrofit profil airfoil modern (<em>3D bowed/swept blades</em>) atau penyesuaian sudut stator meningkatkan efisiensi 2–5% sekaligus memperlebar margin <em>surge</em>. [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>LCC (<em>Life Cycle Cost</em>) = biaya modal + NPV biaya energi + biaya pemeliharaan. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kajian kelayakan awal: periksa apakah rumah kompresor (<em>casing</em>), bantalan, dan daya penggerak lama masih cukup menampung profil <em>re-rate</em> baru. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stasiun kompresor pipa yang sumber gasnya turun tekanan berhasil dipulihkan kapasitasnya melalui <em>restaging</em> rotor baru tanpa mengganti fondasi beton atau penggerak turbin. Latihan: sebutkan 3 batasan mekanis utama dalam melakukan <em>re-rate</em> di <em>casing</em> lama. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang simulasi CFD <em>custom airfoil</em> (dibahas di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4><p>Terkait dengan bahasan seleksi dan retrofit umum pada Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>re-rate</em> menaikkan laju aliran/rasio tekanan tanpa memeriksa kecukupan kapasitas katup anti-<em>surge</em> dan pendingin <em>aftercooler</em>.</p>
  </details>
  <details>
  <summary><h3>B. Modernisasi sistem anti-surge lama ke pengendali digital cepat</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan keselamatan dan penghematan energi paling cepat pada stasiun tua yang masih memakai kontrol pneumatik/analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur keuntungan teknis dan finansial pembaruan pengendali anti-<em>surge</em> beserta pemancar cepat dan katup respons tinggi.</p>
  <h4>Poin bahasan</h4><p>Pengendali analog/DCS lambat memaksa operator menetapkan margin kontrol sangat lebar (mis. 20–25%) sehingga katup sering bocor/<em>recycle</em>; sistem modern berbasis koordinat invarian dan waktu siklus <50 ms memangkas margin aman ke ~8–10%, menghilangkan kejadian <em>trip</em> palsu dan menghemat energi besar. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan energi dari penurunan aliran <em>recycle</em> kontinu $\propto \Delta \dot{V}_{recycle} \cdot h_p / \eta_p$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung potensi penghematan daya tahunan bila pembaruan anti-<em>surge</em> memungkinkan penutupan kebocoran/bukaan <em>recycle</em> rata-rata sebesar 5% dari kapasitas desain. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti aktuator katup lambat (waktu buka 6 detik) dan pengendali DCS lambat pada kompresor 12 MW menjadi paket digital khusus (waktu buka 1,2 detik) memulihkan kapasitas produksi yang hilang sekaligus menurunkan frekuensi <em>surge</em> hingga nol. Latihan: sebutkan 3 komponen kunci yang harus ikut diperbarui bersama pengendali baru. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail spesifikasi jaringan komunikasi industri Ethernet/Modbus.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan kembali konsep Bab 9B, 10B, dan 11E ke dalam keputusan bisnis.</p>
  <h4>Kesalahan umum</h4><p>Memasang komputer pengendali anti-<em>surge</em> modern tetapi mempertahankan <em>transmitter</em> ber-<em>damping</em> tinggi dan katup lambat.</p>
  </details>
  <details>
  <summary><h3>C. Audit penghematan energi sistem kompresor aksial</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pemborosan daya tersembunyi di seluruh rantai dari filter isap hingga header hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun metodologi audit energi cepat untuk stasiun kompresor aksial guna memprioritaskan proyek perbaikan ber-<em>payback</em> tercepat.</p>
  <h4>Poin bahasan</h4><p>Pos pemborosan utama: bukaan <em>recycle/blow-off</em> terus-menerus, rugi tekanan filter isap/<em>intercooler</em> tinggi, kebocoran header distribusi, <em>fouling</em> sudu yang tertunda, serta operasi paralel tidak efisien. [S-2], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Potensi penghematan (kW/MW) per titik rugi berdasarkan uji lapangan vs <em>baseline</em>. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur dan peringkat 5 titik pemborosan daya terbesar di stasiun menggunakan neraca energi flensa-ke-flensa dan perhitungan aliran daur ulang aktual. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit menemukan katup <em>recycle</em> tidak menutup rapat (<em>passing</em> 3% aliran) sehingga membuang daya sekitar 400 kW tanpa henti sepanjang tahun—perbaikan dudukan katup terbayar dalam hitungan minggu. Latihan: hitung kerugian tahunan jika tarif listrik USD 0,08/kWh selama 8.000 jam. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme perdagangan karbon atau sertifikasi ISO 50001 menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh analisis termodinamika (Bab 2) dan pemeliharaan (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Fokus mengejar peningkatan efisiensi internal 0,5% melalui perombakan rotor mahal padahal katup <em>blow-off</em> masih bocor 4%.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 1: Instabilitas startup pada unit ASU tropis</h3></summary>
  <p><strong>Catatan:</strong> Rekonstruksi gangguan nyata pra-<em>surge</em> saat akselerasi dan penutupan <em>bleed</em> dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur analisis buku untuk memecahkan masalah getaran dan <em>surge</em> berulang saat <em>startup</em> MAC di iklim tropis.</p>
  <h4>Poin bahasan</h4><p>Gejala: bunyi <em>chugging</em> dan alarm arus tinggi saat melewati 82% rpm di siang hari lembab; akar masalah: penjadwalan penutupan <em>bleed</em> terlalu awal ditambah histeresis tautan VSV sebesar 4° dan kondensat berlebih di <em>intercooler</em>; tindakan koreksi: kalibrasi ulang VSV, tunda penutupan <em>bleed</em> hingga aliran melewati SCL, dan optimalkan perangkap kondensat. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci kasus: suhu isap 34 °C, $\phi=85\%$, deviasi posisi VSV aktual vs perintah. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penelusuran sebab-akibat bertingkat dari gejala getaran menuju penjadwalan tingkat rendah (Bab 6B) dan kelemahan instrumen (Bab 8D). [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sesudah koreksi jadwal penutupan <em>bleed</em> dan eliminasi <em>backlash</em> tautan VSV, <em>startup</em> berjalan mulus tanpa satu pun bunyi <em>chugging</em> selama satu tahun penuh. Latihan: identifikasi satu risiko tambahan jika katup <em>bleed</em> dibiarkan terbuka terlalu lama pada 100% rpm. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan data rahasia identitas fasilitas industri tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2E, 4D, 6B, 12B, dan 14D dalam satu alur penyelesaian masalah.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan batas alarm getaran atau menyalahkan rotor pabrik sebelum memeriksa kalibrasi aktual sudut VSV.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus 2: Kegagalan kontrol anti-surge stasiun pipa gas</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi rantai kegagalan saat penutupan katup isolasi hilir memicu lonjakan ke arah SLL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi desain ulang perlindungan anti-<em>surge</em> setelah insiden penutupan mendadak katup hilir pada stasiun kompresor gas.</p>
  <h4>Poin bahasan</h4><p>Kronologi: katup isolasi pipa hilir menutup dalam 3 detik saat <em>upset</em>; volume pipa besar sebelum <em>check valve</em> menahan tekanan tinggi; katup <em>recycle</em> lama (6 detik) dan kurang besar sehingga kompresor mengalami 3 siklus <em>surge</em> sebelum trip; perbaikan: tambah jalur <em>hot recycle</em> cepat, ganti aktuator (<1,5 detik), aktifkan <em>open-loop RTL</em> dan proteksi <em>surge counter</em> API 670 terpisah. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Decompression lag</em> vs waktu buka katup <em>recycle</em> ($t_{open} \lt t_{upset}$). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbaikan melalui audit tata letak P&ID (posisi <em>check valve</em>), kapasitas $C_v$ katup baru, dan independensi sensor proteksi API 670. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji simulasi ulang penutupan hilir, jalur <em>hot recycle</em> berkecepatan tinggi menarik titik operasi kembali ke zona aman sebelum sempat menyentuh SLL. Latihan: identifikasi dua perubahan non-fisik (logika kontrol) yang paling efektif dalam studi kasus ini. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan laporan investigasi resmi lembaga keselamatan energi negara.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan pentingnya integrasi mekanis (Bab 9), kontrol (Bab 10), dan proteksi (Bab 11E).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan alarm operator di ruang kontrol sudah cukup untuk menangani gangguan yang terjadi dalam tempo 2–3 detik.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa audit teknis stasiun kompresor aksial</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman operasional menyeluruh untuk mengevaluasi desain, operasi, dan keselamatan stasiun eksisting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan daftar periksa lintas-disiplin untuk mengaudit kesiapan dan keandalan kompresor aksial serta sistem anti-<em>surge</em>.</p>
  <h4>Poin bahasan</h4><p>Lima domain audit: (1) termodinamika & peta performa terkoreksi; (2) kualitas instrumentasi & invariansi SCL; (3) kecepatan & kapasitas katup <em>recycle/blow-off</em> serta posisi <em>check valve</em>; (4) independensi proteksi API 670 & konsol oli API 614; (5) rekam jejak <em>baseline</em>, jadwal cuci, dan kompetensi respons transien operator. [S-2], [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan: Terpenuhi / Perlu Perbaikan / Kritis (harus tuntas sebelum operasi penuh). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan audit stasiun tahunan menggunakan daftar periksa 5 domain ini dan dokumentasikan rencana tindak lanjut beserta penanggung jawabnya. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit menemukan seluruh item domain 1–4 memenuhi standar kecuali bukti uji <em>blackout</em> pompa oli cadangan yang sudah kedaluwarsa 2 tahun—langsung dijadwalkan pada jendela pemeliharaan berikutnya. Latihan: sesuaikan 5 item daftar periksa khusus untuk stasiun ASU atau pipa gas di tempat Anda. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi sertifikasi kelaikan operasi resmi dari regulator nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 80 dan mengarahkan pembaca ke Buku 81 (<em>Surge, Stall, dan Getaran</em>) serta Buku 82 (<em>Seleksi dan Retrofit</em>).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan daftar periksa audit hanya sebagai formalitas administratif di atas meja tanpa verifikasi fisik di lapangan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
<li><strong>[S-1]</strong> Dixon, S. L., &amp; Hall, C. A. (2013/2014). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (edisi ke-7). Butterworth-Heinemann / Elsevier. ISBN 978-0-12-415954-9. <a href="https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9">https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9</a></li>
<li><strong>[S-2]</strong> American Petroleum Institute. (2022). <em>API Standard 617: Axial and Centrifugal Compressors and Expander-Compressors</em> (edisi ke-9, April 2022). <a href="https://www.intertekinform.com/en-au/standards/api-std-617-2022-97044_saig_api_api_3131109/">https://www.intertekinform.com/en-au/standards/api-std-617-2022-97044_saig_api_api_3131109/</a></li>
<li><strong>[S-3]</strong> ASME. (2022/2023). <em>ASME PTC 10-2022: Axial and Centrifugal Compressors</em> (Performance Test Code). ISBN 978-0-7918-7558-2. <a href="https://www.asme.org/codes-standards/find-codes-standards/axial-and-centrifugal-compressors">https://www.asme.org/codes-standards/find-codes-standards/axial-and-centrifugal-compressors</a></li>
<li><strong>[S-4]</strong> American Petroleum Institute. (2020/2021). <em>API Standard 670: Machinery Protection Systems</em> (edisi ke-6; ringkasan teknis Emerson tentang arsitektur proteksi dan pemisahan deteksi <em>surge</em> dari kontrol anti-<em>surge</em>). <a href="https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf">https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf</a></li>
<li><strong>[S-5]</strong> Çengel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (edisi ke-4). McGraw-Hill Education. <a href="https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html">https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html</a></li>
</ol>
