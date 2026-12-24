<h1>Pompa Kalor: Dari Dingin Menjadi Hangat</h1>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> 03. Konversi Energi dan Termofluida | <strong>Kelompok:</strong> Refrigerasi dan Tata Udara | <strong>Berkas:</strong> Blueprint Buku 56.md</p>

<p><strong>Batas Cakupan:</strong> Siklus pompa kalor (<em>heat pump</em>): udara-ke-udara (AC reversibel), udara-ke-air, air-ke-air, <em>ground-source</em> (tinjauan mesin dan beban); COP pemanasan versus pendinginan; ambang batas (<em>defrost</em>); <em>heat pump water heater</em> (HPWH); integrasi dengan sistem pemanas gedung; teknologi CO₂ (R-744) transkritis; perbandingan dengan boiler/listrik; prospek di Indonesia tropis. Definisi dasar COP dan perbandingan siklus teoretis dibahas pada Buku 68 (Konversi Energi dan Termofluida); di sini berfokus pada penerapan pompa kalor. <strong>TIDAK</strong> membahas geologi <em>ground-source</em> dan rancangan rinci <em>ground loop</em>, <strong>TIDAK</strong> membahas psikrometri udara lembap (milik Buku 53), dan <strong>TIDAK</strong> membahas kebijakan energi bangunan atau skema subsidi pemerintah.</p>

<p><strong>Standar Rujukan Utama:</strong> AHRI Standard 210/240 (peringkat kinerja pompa kalor udara-ke-udara, COP/HSPF/SEER) dan ISO 13256-2 (pengujian pompa kalor air-ke-air dan <em>ground-source</em>).</p>

<h2>Daftar Bab Buku 56</h2>
<ul>
  <li>Bab 1: Kedudukan, Peta Sistem, dan Neraca Energi Pompa Kalor (5 subbab)</li>
  <li>Bab 2: COP Pemanasan versus Pendinginan dan Efisiensi Sistem Nyata (5 subbab)</li>
  <li>Bab 3: Pompa Kalor Udara-ke-Udara (AC Reversibel) (5 subbab)</li>
  <li>Bab 4: Pompa Kalor Udara-ke-Air (Air-to-Water Hydronic) (5 subbab)</li>
  <li>Bab 5: Pompa Kalor Air-ke-Air dan Pemulihan Panas Buang (6 subbab)</li>
  <li>Bab 6: Pompa Kalor Sumber Tanah (Ground-Source Heat Pump) (5 subbab)</li>
  <li>Bab 7: Karakteristik Kompresor, Penukar Kalor, dan Refrigeran (5 subbab)</li>
  <li>Bab 8: Pembentukan Bunga Es (Frost) dan Ambang Batas Defrost (5 subbab)</li>
  <li>Bab 9: Titik Bivalen, Kapasitas Puncak, dan Sistem Hibrida (5 subbab)</li>
  <li>Bab 10: Heat Pump Water Heater (HPWH) untuk Domestik dan Komersial (5 subbab)</li>
  <li>Bab 11: Integrasi Pompa Kalor dengan Sistem Pemanas Gedung (5 subbab)</li>
  <li>Bab 12: Teknologi Pompa Kalor CO₂ (R-744) Transkritis: Termodinamika & Gas Cooler (6 subbab)</li>
  <li>Bab 13: Penerapan CO₂ (R-744) Heat Pump Water Heater & Skala Industri (5 subbab)</li>
  <li>Bab 14: Perbandingan Tekno-Ekonomi: Pompa Kalor vs Boiler dan Pemanas Listrik (5 subbab)</li>
  <li>Bab 15: Instrumentasi, Pengujian Lapangan, dan Audit Kinerja Pompa Kalor (5 subbab)</li>
  <li>Bab 16: Komisioning, Pemeliharaan, dan Keandalan Operasional (5 subbab)</li>
  <li>Bab 17: Prospek dan Strategi Penerapan Pompa Kalor di Indonesia Tropis (5 subbab)</li>
  <li>Bab 18: Sintesis Desain, Batas Validitas, dan Langkah Lanjutan (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan, Peta Sistem, dan Neraca Energi Pompa Kalor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan peran pompa kalor dalam teknik konversi energi dan tata udara, membedakannya dari pemanas resistansi dan boiler, serta menetapkan konvensi satuan SI dan batas cakupan buku terhadap Buku 68 dan Buku 53.</p>

  <details>
  <summary><h3>A. Prinsip Memindahkan Panas Melawan Gradien Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dasar pompa kalor sebagai mesin pemindah energi termal dari sumber bersuhu rendah ke penyerap bersuhu lebih tinggi menggunakan masukan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pompa kalor tidak menciptakan energi panas dari nol; ia menyerap kalor $\dot{Q}_L$ dari lingkungan dingin dan membuang $\dot{Q}_H$ ke ruang atau air panas dengan bantuan kerja kompresor $\dot{W}_{\mathrm{in}}$. Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 6.</li>
    <li>Penerapan praktis menuntut pemisahan jelas antara batas teoretis siklus (dibahas mendasar pada Buku 68) dan kinerja terukur perangkat nyata lengkap dengan rugi kipas, pompa, dan kontrol. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Arah perpindahan kalor ditentukan oleh tingkat tekanan saturasi refrigeran pada evaporator dan kondensor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_L$ (kW): laju serap kalor sumber dingin; $\dot{Q}_H$ (kW): laju buang kalor ke beban panas; $\dot{W}_{\mathrm{in}}$ (kW): daya listrik kompresor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca energi tunak sistem tertutup: $\dot{Q}_H = \dot{Q}_L + \dot{W}_{\mathrm{in}}$; syarat validitas: operasi tunak tanpa kebocoran refrigeran maupun akumulasi termal pada komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit berkapasitas serap $\dot{Q}_L = 9{,}0\ \mathrm{kW}$ dengan daya kompresor $\dot{W}_{\mathrm{in}} = 3{,}0\ \mathrm{kW}$ membuang $\dot{Q}_H = 12{,}00\ \mathrm{kW}$ ($\mathrm{COP}_H = 4{,}000$ vs $\mathrm{COP}_C = 3{,}000$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi pompa kalor; penurunan hukum kedua termodinamika dan siklus Carnot terperinci merupakan cakupan Buku 68.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh perhitungan neraca beban pada Bab 2 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira pompa kalor melanggar hukum kekekalan energi karena nilai $\mathrm{COP}_H$ melampaui $1{,}0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Klasifikasi Berdasarkan Sumber dan Penyerap Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan arsitektur pompa kalor udara-ke-udara, udara-ke-air, air-ke-air, dan sumber tanah (ground-source) menurut media pertukaran termalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penamaan standar menggunakan pasangan <em>sumber–penyerap</em> (mis. udara-ke-air berarti panas diambil dari udara luar dan diserahkan ke air hidronik). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pemilihan sumber menentukan kestabilan temperatur evaporasi sepanjang tahun: udara luar paling murah secara investasi tetapi paling fluktuatif, sedangkan air tanah dan tanah lebih stabil. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Tipe udara-ke-udara reversibel mendominasi sistem AC split/VRF gedung komersial dan hunian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ASHP: <em>Air-Source Heat Pump</em>; WSHP: <em>Water-Source Heat Pump</em>; GSHP: <em>Ground-Source Heat Pump</em>; HPWH: <em>Heat Pump Water Heater</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan evaluasi awal: (1) identifikasi ketersediaan sumber (udara/air/tanah); (2) tentukan suhu keluaran beban ($T_H$); (3) hitung rentang angkat suhu $\Delta T_{\mathrm{lift}} = T_H - T_L$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila ruang membutuhkan air $T_H = 35^\circ\mathrm{C}$ saat udara luar $T_L = 7^\circ\mathrm{C}$, maka $\Delta T_{\mathrm{lift}} = 28\ \mathrm{K}$ dan $\mathrm{COP}_{\mathrm{Carnot},H} = 308{,}15 / 28 = 11{,}005$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geologi formasi batuan maupun perancangan rinci jaringan pipa tanah (di luar cakupan seri ini).</p>

  <h4>Keterkaitan</h4>
  <p>Dirujuk secara rinci pada Bab 3 (udara-ke-udara), Bab 4 (udara-ke-air), Bab 5 (air-ke-air), dan Bab 6 (sumber tanah).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan sistem udara-ke-air dengan chiller konvensional tanpa memperhitungkan kebutuhan suhu pasokan kondensor yang lebih tinggi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Konvensi Satuan SI dan Daya Termal vs Daya Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penulisan satuan SI yang konsisten agar tidak mencampur daya termal ($\mathrm{kW_{th}}$), daya listrik ($\mathrm{kW_e}$), dan energi ($\mathrm{kWh}$ atau $\mathrm{MJ}$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam rekayasa pompa kalor, $\mathrm{kW}$ tanpa pembeda sering memicu kesalahan fatal saat menghitung efisiensi sistem atau biaya operasi. Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 1.</li>
    <li>Konversi baku: $1\ \mathrm{kWh} = 3600\ \mathrm{kJ} = 3{,}6\ \mathrm{MJ}$; $1\ \mathrm{RT}$ (ton refrigerasi) $= 3{,}517\ \mathrm{kW_{th}}$. Sumber: Stoecker &amp; Jones (1982), Bab 1.</li>
    <li>Suhu absolut dalam rasio Carnot wajib dikonversi ke Kelvin ($T[\mathrm{K}] = T[^\circ\mathrm{C}] + 273{,}15$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{kW_{th}}$: laju kalor termal; $\mathrm{kW_e}$: daya listrik input; $\mathrm{kWh_{th}}$: energi panas kumulatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dimensi: $\mathrm{COP} = \dot{Q}_H[\mathrm{kW_{th}}] / \dot{W}_{\mathrm{in}}[\mathrm{kW_e}]$ (tak berdimensi); $E[\mathrm{kWh}] = \dot{Q}[\mathrm{kW}] \times t[\mathrm{jam}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit pemanas $14{,}80\ \mathrm{kW_{th}}$ dengan input listrik $2{,}80\ \mathrm{kW_e}$ yang beroperasi $5\ \mathrm{jam}$ menghasilkan $74{,}0\ \mathrm{kWh_{th}}$ dari $14{,}0\ \mathrm{kWh_e}$ ($\mathrm{COP}_H = 5{,}286$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan satuan imperial (BTU/h, °F) hanya disebutkan sebagai konversi rujukan standar AHRI bila diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Konvensi satuan SI ini mengikat seluruh bab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan nilai suhu dalam derajat Celsius langsung ke rumus rasio Carnot $T_H / (T_H - T_L)$ sehingga menghasilkan nilai tak fisis.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Terhadap Buku 68 dan Buku 53</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan batasan tegas materi agar tidak tumpang tindih dengan teori siklus dasar (Buku 68) dan psikrometri udara lembap (Buku 53).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dasar COP, penurunan rumus siklus kompresi uap ideal, serta perbandingan dengan siklus absorpsi atau Carnot dibahas penuh di Buku 68. Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 11.</li>
    <li>Perhitungan kelembapan relatif, titik embun, dan diagram psikrometri udara koil dingin menjadi ranah Buku 53; di sini hanya digunakan kondisi operasional untuk menilai risiko embun beku (<em>frost</em>) dan beban laten.</li>
    <li>Kebijakan subsidi energi, tarif listrik politis, dan analisis geologi sumur dalam berada di luar lingkup buku teknis ini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas sistem fisik: dari fluida sumber masuk evaporator hingga fluida beban keluar kondensor beserta daya bantu langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilahan: masukkan suatu topik ke buku ini jika ia mengubah pemilihan perangkat, titik operasi, kendali <em>defrost</em>, atau efisiensi sistem pompa kalor nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada kasus air panas $1000\ \mathrm{L}$ dari $28^\circ\mathrm{C}$ ke $60^\circ\mathrm{C}$, energi termal terhitung sebesar $37{,}19\ \mathrm{kWh_{th}}$ dihitung sebagai penerapan nyata tanpa mengulang penurunan sifat uap jenuh.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan sesuai tajuk utama buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejelasan alur baca terhadap Buku 53 dan Buku 68 di cabang Konversi Energi dan Termofluida.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghabiskan terlalu banyak porsi buku untuk menghitung kelembapan mutlak dari tekanan uap parsial alih-alih fokus pada desain pompa kalor.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Komponen Inti dan Fungsi Katup Pembalik 4-Arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen utama pompa kalor reversibel—kompresor, kondensor, katup ekspansi, evaporator, akumulator, dan katup pembalik empat arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Katup pembalik empat arah (<em>four-way reversing valve</em>) menukar peran koil dalam dan koil luar saat beralih antara mode pemanasan, pendinginan, dan pencairan bunga es (<em>defrost</em>). Sumber: Stoecker &amp; Jones (1982), Bab 10.</li>
    <li>Akumulator sisi isap wajib dipasang pada pompa kalor reversibel untuk menahan cairan refrigeran berlebih saat transisi perpindahan mode sehingga mencegah <em>liquid slugging</em> ke kompresor. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Katup ekspansi elektronik (EXV) memberi rentang kendali superheat lebih luas pada variasi suhu sumber ekstrem.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EXV: <em>Electronic Expansion Valve</em>; TXV: <em>Thermostatic Expansion Valve</em>; <em>Check valve</em>: katup searah aliran refrigeran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan jalur fluida mode pemanasan: gas panas keluar kompresor $\to$ port katup 4-arah $\to$ koil dalam (berfungsi sebagai kondensor) $\to$ alat ekspansi $\to$ koil luar (evaporator) $\to$ akumulator $\to$ sisi isap kompresor.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada unit $12{,}0\ \mathrm{kW_{th}}$ ($\dot{Q}_L=9{,}0\ \mathrm{kW}$, $\dot{W}=3{,}0\ \mathrm{kW}$), pergantian mode ke pendinginan menurunkan kapasitas efektif menjadi $9{,}0\ \mathrm{kW}$ karena daya kompresor tidak lagi menambah panas ruang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mekanika katup sebatas skema aliran fungsional, bukan gambar manufaktur toleransi permesinan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis <em>defrost</em> siklus balik pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melupakan pemasangan akumulator isap pada sistem reversibel sehingga kompresor rusak akibat hantaman cairan saat pergantian mode.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 2: COP Pemanasan versus Pendinginan dan Efisiensi Sistem Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara operasional COP pemanasan, COP pendinginan, efisiensi hukum kedua, serta perbedaan antara efisiensi unit sesaat dan efisiensi musiman terukur.</p>

  <details>
  <summary><h3>A. Hubungan $\mathrm{COP}_H = \mathrm{COP}_C + 1$ pada Sistem Ideal dan Nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hubungan energi antara mode pemanasan dan pendinginan beserta penyimpangannya akibat rugi panas kulit kompresor dan daya bantu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk siklus ideal yang memindahkan panas antara dua reservoir sama, seluruh daya kompresor menjadi panas berguna di kondensor sehingga $\mathrm{COP}_H = \mathrm{COP}_C + 1$. Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 6.</li>
    <li>Pada perangkat nyata, sebagian panas terbuang melalui selubung kompresor (<em>shell loss</em>) sehingga penambahan aktual berkisar $0{,}8$–$0{,}95$ kali daya kompresor. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Daya kipas evaporator/kondensor serta pompa sirkulasi menurunkan $\mathrm{COP}_{\mathrm{sys}}$ dibandingkan $\mathrm{COP}_{\mathrm{kompresor}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{COP}_H$: koefisien kinerja pemanasan; $\mathrm{COP}_C$: koefisien kinerja pendinginan; $\dot{W}_{\mathrm{aux}}$ (kW): daya kipas, pompa, dan kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathrm{COP}_{H,\mathrm{sys}} = \frac{\dot{Q}_H}{\dot{W}_{\mathrm{comp}} + \dot{W}_{\mathrm{aux}}}$; selalu verifikasi apakah katalog mencantumkan daya bantu.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila $\dot{Q}_L = 15{,}5\ \mathrm{kW}$ dan $\dot{W}_{\mathrm{comp}} = 4{,}5\ \mathrm{kW}$, maka $\dot{Q}_H = 20{,}00\ \mathrm{kW}$, $\mathrm{COP}_C = 3{,}444$, dan $\mathrm{COP}_H = 4{,}444$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang derivasi entropi mikroskopik (ranah Buku 68).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perbandingan lintas sistem pada Bab 3 hingga Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membandingkan angka $\mathrm{COP}_H$ katalog yang belum mencakup daya pompa air dengan efisiensi boiler bersih.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Efisiensi Hukum Kedua ($\eta_{II}$) untuk Penilaian Kinerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rasio terhadap batas Carnot untuk membandingkan mutu teknis dua pompa kalor yang bekerja pada rentang suhu berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Angka COP mentah tidak dapat dibandingkan langsung jika satu unit beroperasi pada A7/W35 dan unit lain pada A-7/W45. Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 8.</li>
    <li>Efisiensi hukum kedua $\eta_{II}$ umumnya berada di kisaran $35\%$–$55\%$ untuk unit komersial modern. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Penurunan $\eta_{II}$ menandakan rugi ireversibilitas besar di kompresor, katup ekspansi, atau perbedaan suhu jepit (<em>pinch</em>) penukar kalor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{II} = \mathrm{COP}_{H,\mathrm{act}} / \mathrm{COP}_{\mathrm{Carnot},H}$ (tanpa satuan atau persentase).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: hitung $\mathrm{COP}_{\mathrm{Carnot},H} = \frac{T_H[\mathrm{K}]}{T_H[\mathrm{K}] - T_L[\mathrm{K}]}$, lalu bagi $\mathrm{COP}_{H,\mathrm{act}}$ dengan hasil tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit ASHP pada A7/W35 ($\mathrm{COP}_{\mathrm{act}}=4{,}10$, $\mathrm{COP}_{\mathrm{Carnot}}=11{,}005$) memiliki $\eta_{II}=37{,}3\%$, sedangkan pada A-7/W45 ($\mathrm{COP}_{\mathrm{act}}=2{,}45$, $\mathrm{COP}_{\mathrm{Carnot}}=6{,}118$) memiliki $\eta_{II}=40{,}0\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk evaluasi keseragaman termodinamika titik uji; tidak menggantikan indeks musiman.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menguji kinerja pompa kalor air panas tropis pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan pompa kalor suhu tinggi (65 °C) berkualitas buruk hanya karena COP-nya lebih rendah daripada unit pemanas lantai 35 °C.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Dampak Kenaikan Suhu Angkat ($\Delta T_{\mathrm{lift}}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi penurunan eksponensial COP saat selisih suhu antara sumber dingin dan penyerap panas melebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kenaikan suhu pasokan kondensor $1\ \mathrm{K}$ menurunkan COP sekitar $2\%$–$3\%$ pada pompa kalor kompresi uap standar. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Hal yang sama berlaku saat suhu evaporasi turun: volume spesifik uap refrigeran meningkat sehingga laju aliran massa kompresor anjlok. Sumber: Stoecker &amp; Jones (1982), Bab 11.</li>
    <li>Desain pemancar panas suhu rendah (pemanas lantai $35^\circ\mathrm{C}$ dibanding radiator $60^\circ\mathrm{C}$) secara drastis menaikkan efisiensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\mathrm{lift}} = T_H - T_L$ (K atau °C); $P_{\mathrm{cond}}/P_{\mathrm{evap}}$: rasio tekanan kompresor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan polinomial kinerja pabrikan atau estimasi Carnot dengan $\eta_{II}$ konstan untuk membaca tren sensitivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada $T_L = -5^\circ\mathrm{C} \to T_H = 45^\circ\mathrm{C}$, $\mathrm{COP}_{\mathrm{Carnot},H} = 6{,}363$; ketika $T_L$ turun ke $-15^\circ\mathrm{C}$ dan $T_H$ naik ke $55^\circ\mathrm{C}$, nilainya jatuh ke $4{,}688$ (turun $26{,}3\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis berbasis tren kuasi-tunak; dinamika start-stop dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi argumen utama pemilihan temperatur pasokan gedung pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menaikkan set-point air panas tangki ke 65 °C padahal kebutuhan mandi cukup 45–50 °C dengan siklus anti-legionella terjadwal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Indeks Musiman: SCOP, HSPF, dan Standar Uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami metrik efisiensi tahunan berdasarkan standar pengujian internasional AHRI 210/240 dan metode bin temperatur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai COP sesaat (pada satu titik uji seperti A7/W35) sering melebih-lebihkan penghematan energi tahunan aktual. Sumber: AHRI 210/240.</li>
    <li>SCOP (<em>Seasonal COP</em>) membagi total energi panas tersuplai sepanjang musim dengan total listrik terpakai termasuk beban bantu dan pemanas cadangan. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pengujian air-ke-air dan <em>ground-source</em> mengikuti prosedur kondisi baku seperti ISO 13256-2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{SCOP} = \sum Q_{H,j} / \sum W_{\mathrm{tot},j}$; $h_j$: jam operasi dalam bin suhu $j$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Metode bin 3-langkah: (1) bagi musim ke rentang suhu luar; (2) hitung beban $Q_j$ dan COP$_j$ tiap bin; (3) jumlahkan rasio total energi panas terhadap total energi listrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: untuk 3 bin $(10^\circ\mathrm{C}, 1000\ \mathrm{jam}, 2{,}5\ \mathrm{kW}, \mathrm{COP}\ 4{,}6)$, $(2^\circ\mathrm{C}, 1500\ \mathrm{jam}, 4{,}5\ \mathrm{kW}, \mathrm{COP}\ 3{,}6)$, dan $(-5^\circ\mathrm{C}, 500\ \mathrm{jam}, 6{,}25\ \mathrm{kW}, \mathrm{COP}\ 2{,}5)$, total panas $12\,375{,}0\ \mathrm{kWh}$ dan listrik $3\,668{,}5\ \mathrm{kWh}$, menghasilkan $\mathrm{SCOP} = 3{,}373$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pelabelan subsidi energi pemerintah tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai dasar analisis biaya siklus hidup pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan nilai COP uji tunggal pada suhu sedang $7^\circ\mathrm{C}$ untuk memproyeksikan konsumsi tahunan iklim dingin.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Rugi Parasitik: Kipas, Pompa, dan Kontrol Standby</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh beban listrik tambahan terhadap penurunan efisiensi bersih tingkat sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pompa sirkulasi air hidronik dengan beda tekan berlebih atau kipas kecepatan tetap dapat memangkas $\mathrm{COP}_{\mathrm{sys}}$ sebesar $5\%$–$15\%$ saat beban parsial. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pada laju aliran air yang sama, penurunan $\Delta T$ air dari $10\ \mathrm{K}$ ke $5\ \mathrm{K}$ menggandakan laju alir dan menaikkan daya pompa hingga mendekati delapan kali lipat untuk pipa yang sama.</li>
    <li>Pemanas karter oli (<em>crankcase heater</em>) saat unit siaga di malam dingin juga menyumbang rugi listrik tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\mathrm{pump}} = \frac{\dot{V}\,\Delta p}{\eta_p}$ (W); $\dot{V}$ ($\mathrm{m^3/s}$): debit volumetrik; $\Delta p$ (Pa): rugi tekan; $\eta_p$: efisiensi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi debit dari kapasitas termal: $\dot{m} = \dot{Q}_H / (c_p \Delta T_w)$; kemudian hitung daya pompa dan tambahkan ke penyebut COP.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: sistem $12{,}0\ \mathrm{kW}$ ($\Delta T_w = 5\ \mathrm{K}$, $\dot{m}=0{,}574\ \mathrm{kg/s}$, $\Delta p=35\ \mathrm{kPa}$, $\eta_p=0{,}55$) membutuhkan daya pompa $36{,}5\ \mathrm{W}$, menurunkan $\mathrm{COP}_{\mathrm{sys}}$ dari $4{,}000$ menjadi $3{,}952$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya daya bantu yang langsung melayani loop pompa kalor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan pada Bab 11 (integrasi hidronik gedung).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih pompa berkapasitas terlalu besar tanpa pengatur kecepatan (VSD) pada sistem beban parsial.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pompa Kalor Udara-ke-Udara (AC Reversibel)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sistem pompa kalor udara-ke-udara reversibel dari unit split hunian hingga konfigurasi inverter dan multi-ruang, termasuk perilaku rasio tekanan dan kapasitas pada suhu luar rendah.</p>

  <details>
  <summary><h3>A. Arsitektur Split, Packaged, dan Multi-Split / VRF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan susunan peralatan udara-ke-udara reversibel berdasarkan panjang pipa, zoning beban, dan fleksibilitas instalasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem split tunggal menyambungkan satu unit luar dan satu unit dalam dengan batas panjang pipa refrigeran umumnya $15$–$30\ \mathrm{m}$. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Unit <em>packaged rooftop</em> menyatukan seluruh siklus di luar ruangan dan mengalirkan udara terolah melalui saluran (<em>ducting</em>). Sumber: McQuiston et al. (2023), Bab 2.</li>
    <li>Sistem VRF (<em>Variable Refrigerant Flow</em>) memungkinkan satu unit luar melayani puluhan unit dalam, termasuk mode pemulihan panas simultan (<em>heat recovery</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>VRF: <em>Variable Refrigerant Flow</em>; AHU: <em>Air Handling Unit</em>; EEV: katup ekspansi elektronik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan awal: jumlah zona beban independen, panjang maksimum perpipaan tanpa rugi tekan berlebih, dan kebutuhan operasi simultan dingin–panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: gedung perkantoran dengan beban serap ruang dingin $9{,}0\ \mathrm{kW}$ dan ruang hangat $12{,}0\ \mathrm{kW}$ pada VRF pemulihan panas mampu memindahkan energi silang tanpa membuang seluruh panas ke udara luar, memangkas daya kompresor bersih sekitar $30\%$–$50\%$ dibanding dua unit terpisah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak akustik peredaman ruang dan desain diffuser (ranah tata udara gedung).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari perbandingan sistem berbasis air pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyatukan ruang yang sangat berbeda orientasi matahari ke dalam satu termostat tunggal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Karakteristik Kapasitas dan Rasio Tekanan Kompresor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis penurunan kapasitas pemanasan dan kenaikan suhu gas buang kompresor saat suhu udara luar turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat suhu evaporasi turun, densitas uap isap turun tajam sehingga laju aliran massa refrigeran berkurang drastis. Sumber: Stoecker &amp; Jones (1982), Bab 11.</li>
    <li>Rasio tekanan tinggi menaikkan suhu buang isentropik kompresor ($T_{2s}$) yang berisiko merusak oli pelumas jika melampaui batas pabrikan (sekitar $120^\circ\mathrm{C}$–$130^\circ\mathrm{C}$).</li>
    <li>Injeksi uap (<em>vapor injection / EVI</em>) membantu menurunkan suhu buang sekaligus meningkatkan kapasitas pemanasan pada suhu minus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{PR} = P_2 / P_1$: rasio tekanan; $k = c_p / c_v$: eksponen isentropik; $T_{2s}$ (K): suhu buang isentropik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{2s} = T_1 \cdot \mathrm{PR}^{(k-1)/k}$; periksa perbandingan suhu buang aktual terhadap batas aman oli pelumas.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada $-10^\circ\mathrm{C}$ evaporasi dan $45^\circ\mathrm{C}$ kondensasi dengan $T_1 = 0^\circ\mathrm{C}$, R-32 ($k=1{,}18$, $\mathrm{PR}=4{,}79$) menghasilkan $T_{2s}=73{,}7^\circ\mathrm{C}$ sedangkan R-410A ($k=1{,}17$, $\mathrm{PR}=4{,}76$) memberi $T_{2s}=69{,}6^\circ\mathrm{C}$ (keduanya sebelum efek efisiensi isentropik kompresor).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas termal mengacu pada refrigeran HFC/HFO komersial standar; R-744 dibahas terpisah pada Bab 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kebutuhan pemanas cadangan dan titik bivalen pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan suhu buang kompresor saat mengoperasikan unit R-32 non-EVI pada kondisi suhu luar sangat rendah.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Kendali Kompresor Inverter vs Kecepatan Tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi beban parsial dan kenyamanan termal antara kendali on-off dan modulasi frekuensi inverter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor kecepatan tetap mengalami rugi siklus start-stop yang menurunkan efisiensi musiman bila kapasitas sering berlebih terhadap beban ruang. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Kompresor inverter menyesuaikan kecepatan putar (mis. $20$–$100\ \mathrm{Hz}$) sehingga perbedaan suhu di penukar kalor mengecil pada beban parsial dan COP naik tajam.</li>
    <li>Modulasi kecepatan rendah mengurangi fluktuasi suhu udara pasokan hingga $\pm 0{,}5^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$f$ (Hz): frekuensi penggerak kompresor; PLR: <em>Part-Load Ratio</em> ($\dot{Q}_{\mathrm{aktual}}/\dot{Q}_{\mathrm{maks}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi beban parsial: hitung rasio beban $PLR$; pada PLR $0{,}4$–$0{,}6$, efisiensi inverter lazim naik $15\%$–$30\%$ relatif terhadap operasi beban penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit $12{,}0\ \mathrm{kW}$ beroperasi pada beban $4{,}8\ \mathrm{kW}$ ($\mathrm{PLR}=0{,}40$) dengan inverter menarik $1{,}00\ \mathrm{kW_e}$ ($\mathrm{COP}=4{,}80$), dibandingkan unit on-off pada $\mathrm{COP}_{\mathrm{rata}}=3{,}60$ yang menarik $1{,}33\ \mathrm{kW_e}$ (hemat $25{,}0\%$ daya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rancangan elektronika daya papan PCB inverter.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan strategi kontrol hibrida Bab 9 dan penerapan tropis Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih kapasitas unit terlalu besar (<em>oversizing</em>) yang membuat kompresor inverter tetap sering mati-hidup di batas frekuensi minimum.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Strategi Aliran Udara dan Comfort Supply Temperature</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari keluhan <em>cold draft</em> pada mode pemanasan melalui pemilihan laju aliran udara dan suhu sembur yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada mode pemanasan, suhu udara keluar unit dalam ($35^\circ\mathrm{C}$–$45^\circ\mathrm{C}$) terasa hangat jika bergerak lambat, namun terasa dingin bila laju alir terlalu tinggi. Sumber: McQuiston et al. (2023), Bab 11.</li>
    <li>Selama fase awal start-up dan segera setelah siklus <em>defrost</em>, kipas unit dalam ditahan mati (<em>cold blow prevention</em>) hingga suhu koil melampaui ambang nyaman sekitar $28^\circ\mathrm{C}$–$32^\circ\mathrm{C}$.</li>
    <li>Posisi sirip pengarah (<em>louver</em>) diarahkan ke bawah pada mode pemanasan karena udara hangat cenderung naik ke plafon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_H = \dot{m}_a c_{p,a} (T_{\mathrm{sup}} - T_{\mathrm{room}})$; $c_{p,a} \approx 1{,}006\ \mathrm{kJ/(kg\cdot K)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi laju alir massa udara: pastikan $\Delta T_a = T_{\mathrm{sup}} - T_{\mathrm{room}}$ berada pada rentang nyaman $12$–$20\ \mathrm{K}$ untuk mode pemanasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit $12{,}0\ \mathrm{kW}$ pada kenaikan suhu udara $\Delta T_a = 15\ \mathrm{K}$ membutuhkan laju alir massa $\dot{m}_a = 12{,}0 / (1{,}006 \times 15) = 0{,}795\ \mathrm{kg/s}$ (sekitar $2\,400\ \mathrm{m^3/jam}$ pada densitas $1{,}19\ \mathrm{kg/m^3}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis kelembapan udara dan pencampuran psikrometri mengacu pada Buku 53.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan desain kendali kenyamanan selama <em>defrost</em> pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan kipas unit dalam berputar penuh saat koil masih dingin seusai pencairan bunga es.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Penempatan Unit Luar, Resirkulasi, dan Drainase Kondensat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jarak bebas aliran udara, penghindaran hubung singkat termal, serta saluran pembuangan air lelehan es.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit luar membuang udara dingin saat mode pemanasan; penghalang dinding di depan atau atas unit menyebabkan resirkulasi udara dingin sehingga kapasitas jatuh drastis. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Dudukan unit luar di iklim dingin wajib ditinggikan minimal $150$–$300\ \mathrm{mm}$ dari permukaan tanah agar air lelehan <em>defrost</em> tidak membeku menyumbat sirip bawah.</li>
    <li>Kelembapan tinggi dan udara pantai memerlukan lapisan pelindung anti-korosi (<em>hydrophilic/epoxy fin</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak bebas minimum tipikal: sisi hisap belakang $\ge 300\ \mathrm{mm}$, sisi buang depan $\ge 1000\ \mathrm{mm}$ (ikuti manual pabrikan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan tapak: pastikan arah angin dominan tidak meniup balik udara dingin langsung ke koil dan saluran drainase memiliki kemiringan kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: resirkulasi udara buang yang menurunkan suhu udara masuk evaporator dari $7^\circ\mathrm{C}$ menjadi $2^\circ\mathrm{C}$ pada pasokan $35^\circ\mathrm{C}$ menurunkan $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $11{,}005$ ke $9{,}338$ (penurunan potensi $15{,}1\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan struktur fondasi beton tahan gempa.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan frekuensi <em>defrost</em> pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang beberapa unit luar berhadapan langsung dalam lorong sempit tanpa jalur pembuangan udara dingin.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pompa Kalor Udara-ke-Air (Air-to-Water Hydronic)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sistem udara-ke-air untuk distribusi hidronik pemanas lantai, radiator suhu rendah, dan tangki air panas domestik, termasuk konfigurasi monoblok versus split.</p>

  <details>
  <summary><h3>A. Konfigurasi Monoblok vs Split Hidronik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan letak penukar kalor refrigeran-ke-air (<em>plate heat exchanger</em>) beserta implikasi proteksi beku dan pemasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tipe <strong>monoblok</strong>, seluruh rangkaian refrigeran tersegel di pabrik dalam unit luar sehingga teknisi hanya menyambung pipa air. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pada tipe <strong>split hidronik</strong>, penukar kalor pelat berada di modul dalam ruangan (<em>hydrobox</em>) sehingga risiko pipa air membeku saat listrik padam di musim dingin lebih kecil.</li>
    <li>Sistem monoblok wajib diberi katup anti-beku mekanis atau campuran glikol bila dipasang di lokasi bersuhu di bawah $0^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BPHE: <em>Brazed Plate Heat Exchanger</em>; LWT: <em>Leaving Water Temperature</em>; RWT: <em>Return Water Temperature</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua parameter utama: biaya instalasi refrigeran vs kebutuhan proteksi pembekuan fluida air pada suhu lingkungan terendah lokasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: larutan propilen glikol $25\%$ menurunkan titik beku air hingga sekitar $-10^\circ\mathrm{C}$ namun menurunkan kapasitas kalor jenis sekitar $5\%$, sehingga laju alir pompa harus dinaikkan $5{,}3\%$ agar $\Delta T_w$ tetap $5\ \mathrm{K}$ pada beban $12{,}0\ \mathrm{kW}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan jenis pompa glikol sebatas dampak termal dan hidraulik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perancangan pipa hidronik Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang unit monoblok air murni di daerah beku tanpa perlindungan glikol atau katup buang otomatis saat mati listrik.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penentuan Suhu Pasokan Air ($T_{\mathrm{LWT}}$) dan Kurva Kompensasi Cuaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur suhu air keluar pompa kalor mengikuti suhu udara luar (<em>weather compensation curve</em>) agar efisiensi tahunan maksimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu air konstan $55^\circ\mathrm{C}$ sepanjang musim dingin membuang efisiensi karena beban ruangan saat suhu luar sedang jauh lebih kecil. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Kurva kompensasi cuaca menurunkan $T_{\mathrm{LWT}}$ secara linear saat suhu udara luar naik, menjaga kenyamanan sekaligus menaikkan COP harian.</li>
    <li>Pemanas lantai radiasi optimal pada $T_{\mathrm{LWT}} = 30^\circ\mathrm{C}$–$35^\circ\mathrm{C}$, sedangkan radiator eksisting umumnya memerlukan $45^\circ\mathrm{C}$–$55^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{LWT}}$ (°C): suhu air pasokan keluar kondensor; $T_a$ (°C): suhu udara luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpolasi linear kurva cuaca: $T_{\mathrm{LWT}}(T_a) = T_{\mathrm{LWT,des}} - S \cdot (T_a - T_{a,\mathrm{des}})$, dibatasi $T_{\mathrm{min}}$ dan $T_{\mathrm{maks}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila $T_{\mathrm{LWT,des}} = 45^\circ\mathrm{C}$ pada $T_a = -5^\circ\mathrm{C}$ dan $T_{\mathrm{LWT}} = 30^\circ\mathrm{C}$ pada $T_a = 15^\circ\mathrm{C}$ ($S = 0{,}75$), maka pada $T_a = 5^\circ\mathrm{C}$ suhu air turun ke $37{,}5^\circ\mathrm{C}$ dan $\mathrm{COP}_{\mathrm{Carnot},H}$ naik dari $6{,}363$ ke $9{,}558$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi kurva dilakukan dengan asumsi isolasi selubung gedung tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi strategi efisiensi utama integrasi pemanas gedung Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengunci suhu air pasokan di nilai maksimum desain pada seluruh hari musim dingin.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Desain Debit Air, $\Delta T_w$, dan Tangki Penyangga (Buffer Tank)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju alir massa air hidronik dan fungsi tangki penyangga untuk mencegah siklus pendek serta mendukung <em>defrost</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penukar kalor pelat pompa kalor membutuhkan selisih suhu air masuk–keluar standar $\Delta T_w = 5\ \mathrm{K}$ (sebagian sistem baru mendukung $7$–$10\ \mathrm{K}$). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Tangki penyangga (<em>buffer tank</em>) menyediakan volume air minimum (umumnya $10$–$20\ \mathrm{L/kW_{th}}$) sebagai cadangan energi saat siklus <em>defrost</em> dan peredam <em>short cycling</em> pada beban rendah.</li>
    <li>Penurunan laju alir di bawah batas minimum pabrikan dapat memicu trip sakelar aliran (<em>flow switch</em>) atau pembekuan lokal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_w = \frac{\dot{Q}_H}{c_{p,w} \Delta T_w}$ ($\mathrm{kg/s}$); $c_{p,w} = 4{,}184\ \mathrm{kJ/(kg\cdot K)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: tentukan $\dot{Q}_H$ dan $\Delta T_w$, hitung $\dot{m}_w$, lalu kalikan kapasitas desain dengan faktor volume minimum (mis. $15\ \mathrm{L/kW}$) untuk ukuran tangki penyangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: beban $12{,}0\ \mathrm{kW}$ pada $\Delta T_w = 5{,}0\ \mathrm{K}$ memerlukan $\dot{m}_w = 0{,}574\ \mathrm{kg/s}$ ($34{,}4\ \mathrm{L/menit}$), sedangkan beban $20{,}0\ \mathrm{kW}$ pada $\Delta T_w = 5{,}0\ \mathrm{K}$ memerlukan $0{,}956\ \mathrm{kg/s}$ ($57{,}4\ \mathrm{L/menit}$); tangki penyangga $15\ \mathrm{L/kW}$ untuk $12\ \mathrm{kW}$ berukuran $180\ \mathrm{L}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain bejana tekan ASME untuk tangki penyimpanan besar.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan pasokan energi <em>defrost</em> pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghubungkan pompa kalor langsung ke beberapa katup zona kecil tanpa tangki penyangga atau katup <em>bypass</em> tekanan diferensial.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Produksi Air Panas Domestik dengan Katup 3-Arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur prioritas antara pemanasan ruang dan pemanasan tangki air panas domestik (DHW) menggunakan katup pengalih tiga arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebanyakan unit udara-ke-air melayani dua beban pada suhu berbeda (ruang $35^\circ\mathrm{C}$ dan DHW $50^\circ\mathrm{C}$–$60^\circ\mathrm{C}$) secara bergantian lewat katup pengalih 3-arah (<em>diverter valve</em>). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Selama pemanasan tangki DHW, COP turun sementara karena suhu kondensasi naik, tetapi kapasitas ruang gedung tertahan hanya $20$–$45\ \mathrm{menit}$ berkat inersia termal struktur.</li>
    <li>Untuk koil spiral dalam tangki DHW, luas permukaan transfer panas wajib jauh lebih besar dibanding koil boiler ($2$–$3\times$) karena suhu pasokan pompa kalor lebih rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DHW: <em>Domestic Hot Water</em>; $A_{\mathrm{koil}}$ ($\mathrm{m^2}$): luas permukaan koil penukar kalor tangki.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan mode DHW di luar jam puncak beban ruang dan jadwalkan siklus pemanasan anti-legionella ($60^\circ\mathrm{C}$) sekali seminggu bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: memanaskan tangki $300\ \mathrm{L}$ dari $27^\circ\mathrm{C}$ ke $60^\circ\mathrm{C}$ membutuhkan $E = 300 \times 4{,}184 \times 33 = 41\,421{,}6\ \mathrm{kJ} = 11{,}506\ \mathrm{kWh_{th}}$; dengan kapasitas pompa kalor $3{,}6\ \mathrm{kW}$, waktu pemulihan adalah $3{,}196\ \mathrm{jam}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sanitasi air minum dibatasi pada ambang suhu termal.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke unit khusus <em>heat pump water heater</em> pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai tangki boiler lama berkoil kecil sehingga pompa kalor terus trip tekanan tinggi sebelum air tangki mencapai target suhu.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Proteksi Kebisingan, Getaran, dan Ruang Servis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penempatan unit udara-ke-air memenuhi batas akustik hunian dan memudahkan pembersihan berkala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kipas aksial besar dan kompresor berkecepatan tinggi pada unit udara-ke-air menghasilkan tingkat tekanan suara $45$–$65\ \mathrm{dB(A)}$ pada jarak $1\ \mathrm{m}$. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Bantalan karet anti-getaran (<em>vibration isolator</em>) dan sambungan pipa fleksibel wajib dipasang agar getaran kompresor tidak merambat melalui struktur beton maupun pipa logam.</li>
    <li>Mode senyap malam (<em>night silent mode</em>) membatasi frekuensi maksimum kompresor dan kecepatan kipas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$L_p$ (dB(A)): tingkat tekanan suara; $r$ (m): jarak pengamatan dari sumber titik bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi pelemahan jarak ruang terbuka (<em>free field</em>): $\Delta L_p = 20\log_{10}(r_2/r_1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit dengan tingkat tekanan suara $58\ \mathrm{dB(A)}$ pada jarak $1\ \mathrm{m}$ mengalami pelemahan $14{,}0\ \mathrm{dB}$ pada jarak $5\ \mathrm{m}$ (menjadi sekitar $44{,}0\ \mathrm{dB(A)}$ di ruang terbuka tanpa pantulan dinding).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan akustik ruang dalam tiga dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan tapak unit luar Bab 3E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Meletakkan unit luar langsung di bawah jendela kamar tidur tanpa memperhitungkan pantulan dinding sudut.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pompa Kalor Air-ke-Air dan Pemulihan Panas Buang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pompa kalor air-ke-air (water-to-water) yang memanfaatkan sumber air permukaan, air limbah, loop pendingin gedung, atau panas buang proses industri dengan efisiensi tinggi dan tanpa kebutuhan defrost.</p>

  <details>
  <summary><h3>A. Karakteristik Sumber Air Stabil Tanpa Siklus Defrost</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan termodinamika air sebagai sumber kalor dibanding udara luar dalam hal stabilitas suhu dan ketiadaan bunga es.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas kalor volumetrik air jauh melampaui udara sehingga ukuran evaporator air-ke-air sangat ringkas. Sumber: Stoecker &amp; Jones (1982), Bab 10.</li>
    <li>Karena sumber air dijaga di atas titik beku (umumnya $5^\circ\mathrm{C}$–$30^\circ\mathrm{C}$), sistem ini tidak memerlukan siklus <em>defrost</em> sehingga kapasitas dan COP stabil sepanjang hari. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pengendalian utama berfokus pada pencegahan pembekuan lokal di evaporator ketika suhu air keluar mendekati $0^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{w,\mathrm{in}}$ (°C): suhu air sumber masuk evaporator; $T_{w,\mathrm{out}}$ (°C): suhu air keluar evaporator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain aman: jaga $T_{w,\mathrm{out}} \ge 4^\circ\mathrm{C}$ untuk air tawar murni, atau tambahkan antibeku glikol bila bekerja pada sumber dingin mendekati nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: sumber air buangan gedung pada $T_L = 20^\circ\mathrm{C}$ yang dinaikkan ke air panas $T_H = 50^\circ\mathrm{C}$ memberi $\Delta T_{\mathrm{lift}} = 30\ \mathrm{K}$ dan $\mathrm{COP}_{\mathrm{Carnot},H} = 323{,}15 / 30 = 10{,}772$ (stabil sepanjang tahun).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup hidrologi aliran sungai dan izin lingkungan pengambilan air.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding efisiensi terhadap udara-ke-air Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan air sumur keruh atau berkapur tinggi langsung ke evaporator pelat rapat tanpa saringan dan penukar kalor antara.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Open-Loop vs Closed-Loop Sumber Air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sistem sirkuit terbuka (air langsung melewati penukar kalor) terhadap sirkuit tertutup menggunakan penukar kalor pemisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem <em>open-loop</em> memiliki COP lebih tinggi karena tidak ada penalti suhu penukar kalor antara, namun rentan terhadap kerak (<em>scaling</em>), korosi, dan penyumbatan biologis. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Sistem <em>closed-loop</em> melindungi evaporator pompa kalor memakai fluida bersih di sisi internal, mengorbankan sekitar $2$–$4\ \mathrm{K}$ beda suhu tambahan.</li>
    <li>Penggunaan pelat yang dapat dibongkar (<em>gasketed plate heat exchanger</em>) pada sisi pemisah memudahkan pembersihan berkala.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\mathrm{hx}}$ (K): penalti beda suhu penukar kalor pemisah antara fluida sumber dan evaporator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih <em>closed-loop</em> jika padatan terlarut, kekeruhan, atau kandungan klorida air sumber melampaui ambang aman material SS316/titanium evaporator.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: penalti $\Delta T_{\mathrm{hx}} = 3\ \mathrm{K}$ yang menurunkan suhu sumber efektif dari $15^\circ\mathrm{C}$ ke $12^\circ\mathrm{C}$ pada pasokan $50^\circ\mathrm{C}$ memangkas $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $9{,}233$ ke $8{,}504$ (turun $7{,}9\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pengolahan kimia pemurnian air limbah secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan proteksi korosi dan pemeliharaan pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan penurunan tekanan dan penyumbatan bertahap akibat lumut pada penukar kalor sirkuit terbuka.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Integrasi Water-Loop Heat Pump (WLHP) pada Gedung Bertingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami arsitektur loop air bersama yang menghubungkan banyak zona pendinginan dan pemanasan dalam satu gedung komersial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem WLHP mengalirkan loop air bersuhu netral ($18^\circ\mathrm{C}$–$32^\circ\mathrm{C}$) ke seluruh lantai; zona dingin membuang panas ke loop sementara zona hangat menyerapnya. Sumber: McQuiston et al. (2023), Bab 2.</li>
    <li>Menara pendingin (<em>cooling tower</em>) hanya bekerja saat panas buang melebihi serapan, dan pemanas bantu hanya aktif ketika serapan melampaui buangan.</li>
    <li>Efisiensi puncak tercapai pada gedung berbeban campuran (mis. zona inti gedung didinginkan sementara sisi perimeter dipanaskan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{loop}}$ (°C): rentang suhu loop air gedung bersama; $Q_{\mathrm{net}}$ (kW): selisih buangan dan serapan total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan loop: $Q_{\mathrm{net}} = \sum \dot{Q}_{H,\mathrm{tolak}} - \sum \dot{Q}_{L,\mathrm{serap}}$; jika $Q_{\mathrm{net}} \approx 0$, baik menara pendingin maupun pemanas tetap siaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: gedung bertingkat dengan zona inti membuang $80\ \mathrm{kW_{th}}$ dan zona tepi membutuhkan $65\ \mathrm{kW_{th}}$ hanya memerlukan pelepasan neto $15\ \mathrm{kW_{th}}$ melalui menara pendingin (hemat pelepasan panas $81{,}3\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perancangan psikrometri menara pendingin berada di luar cakupan bab ini (lihat Buku 53 untuk udara lembap).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan integrasi gedung pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengoperasikan loop WLHP di luar rentang suhu desain tanpa batas interlock aliran air.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Pemulihan Panas dari Air Limbah dan Proses Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi potensi pemulihan kalor derajat rendah ($20^\circ\mathrm{C}$–$40^\circ\mathrm{C}$) dari limbah hotel, binatu, atau air pendingin mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Air buangan kamar mandi hotel atau proses pencucian industri membawa energi termal tinggi yang biasanya terbuang percuma ke saluran kota. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Memanfaatkan air buangan $28^\circ\mathrm{C}$ sebagai sumber untuk menghasilkan air panas $60^\circ\mathrm{C}$ menekan $\Delta T_{\mathrm{lift}}$ menjadi $32\ \mathrm{K}$, jauh lebih efisien dibanding sumber udara luar dingin.</li>
    <li>Penukar kalor pemulihan wajib memakai desain anti-sumbat dan akses pembersihan mudah karena residu sabun dan serat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\mathrm{rec}} = \dot{m}_{\mathrm{limbah}} c_{p,w} (T_{\mathrm{in}} - T_{\mathrm{out}})$ (kW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: ukur debit dan suhu harian limbah, hitung potensi serap $\dot{Q}_{\mathrm{rec}}$, lalu padankan kapasitas pompa kalor sesuai beban puncak pasokan air panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: aliran air limbah hangat $0{,}50\ \mathrm{kg/s}$ yang didinginkan dari $30^\circ\mathrm{C}$ menjadi $20^\circ\mathrm{C}$ memasok $\dot{Q}_L = 0{,}50 \times 4{,}184 \times 10 = 20{,}92\ \mathrm{kW_{th}}$ ke evaporator; pada $\mathrm{COP}_H = 4{,}50$, sistem menghasilkan $\dot{Q}_H = 26{,}90\ \mathrm{kW_{th}}$ air panas dengan daya listrik hanya $5{,}98\ \mathrm{kW_e}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengolahan biologi atau kimia limbah.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan untuk hotel dan industri tropis pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengasumsikan debit limbah selalu simultan dengan kebutuhan air panas tanpa menyediakan tangki penyimpan termal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pompa Kalor Simultan Pendinginan dan Pemanasan (4-Pipa)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas unit <em>heat recovery chiller / multipurpose heat pump</em> yang menghasilkan air dingin dan air panas serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit 4-pipa memiliki dua bundel penukar kalor sisi beban (air dingin $7/12^\circ\mathrm{C}$ dan air panas $45/50^\circ\mathrm{C}$) sehingga satu kali kerja kompresor menghasilkan dua keluaran berguna sekaligus. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Total rasio kinerja gabungan (TER, <em>Total Efficiency Ratio</em>) didefinisikan sebagai jumlah kapasitas dingin dan panas dibagi daya kompresor.</li>
    <li>Konfigurasi ini ideal untuk hotel, rumah sakit, dan pusat data yang membutuhkan pendinginan ruangan serta pemanasan air sepanjang tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{TER} = \frac{\dot{Q}_C + \dot{Q}_H}{\dot{W}_{\mathrm{in}}}$ (tak berdimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keseimbangan: pastikan ada jalur pembuangan kelebihan panas atau beban alternatif ketika permintaan dingin dan panas tidak seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit 4-pipa dengan daya listrik $25{,}0\ \mathrm{kW_e}$ menghasilkan air dingin $\dot{Q}_C = 75{,}0\ \mathrm{kW_{th}}$ dan air panas $\dot{Q}_H = 100{,}0\ \mathrm{kW_{th}}$ serentak, menghasilkan $\mathrm{TER} = 175{,}0 / 25{,}0 = 7{,}000$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada neraca energi mode gabungan; strategi kontrol PID diulas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur utama untuk aplikasi komersial Indonesia pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengklaim TER setinggi $7{,}0$ berlaku pada seluruh waktu operasi padahal beban air panas hanya aktif beberapa jam per hari.</li>
  </ul>

  </details>

  <details>
  <summary><h3>F. Batas Keamanan Kualitas Air, Material, dan Saringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan spesifikasi saringan, batas aliran minimum, dan pemilihan material penukar kalor untuk mencegah kerusakan evaporator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel pasir atau kerak besi dapat menyumbat kanal mikro pada penukar kalor pelat patri (BPHE) sehingga menimbulkan titik beku lokal yang memecahkan pelat. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Saringan tipe-Y (<em>Y-strainer</em>) berukuran jaring standar $20$–$40\ \mathrm{mesh}$ dan sakelar aliran diferensial (<em>differential pressure flow switch</em>) wajib dipasang sebelum sisi masuk evaporator.</li>
    <li>Batas konsentrasi klorida bebas di atas $50\ \mathrm{mg/L}$ pada suhu tinggi memerlukan pelat titanium atau paduan khusus tahan korosi sumuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesh 20–40: ukuran bukaan saringan sekitar $0{,}4$–$0{,}85\ \mathrm{mm}$; $\Delta p_{\mathrm{strainer}}$: beda tekan indikasi saringan kotor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan inspeksi beda tekan berkala; bersihkan saringan jika $\Delta p_{\mathrm{strainer}}$ naik lebih dari $50\%$ dari nilai komisioning awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: penyumbatan sebagian yang menurunkan debit air dari $0{,}574\ \mathrm{kg/s}$ menjadi $0{,}380\ \mathrm{kg/s}$ pada beban evaporator tetap $12{,}0\ \mathrm{kW}$ menaikkan penurunan suhu air $\Delta T_w$ dari $5{,}0\ \mathrm{K}$ menjadi $7{,}55\ \mathrm{K}$ dan meningkatkan risiko pembekuan permukaan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar korosi kimia mendetail mengikuti pedoman metalurgi pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan pemeliharaan keandalan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melepas saringan Y secara permanen setelah komisioning demi mengurangi beban pompa.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pompa Kalor Sumber Tanah (Ground-Source Heat Pump)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan karakteristik termal dan kinerja sistem pompa kalor sumber tanah (GSHP) di sisi mesin dan beban secara ringkas, tanpa masuk ke geologi tanah maupun detail desain sumur dalam.</p>

  <details>
  <summary><h3>A. Stabilitas Suhu Tanah dan Implikasinya pada COP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa temperatur tanah beberapa meter di bawah permukaan lebih stabil dibandingkan suhu udara luar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inersia termal tanah meredam fluktuasi suhu udara harian dan musiman sehingga suhu sumber mendekati suhu udara rata-rata tahunan setempat. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Akibatnya, GSHP mencapai rasio tekanan lebih rendah dan $\eta_{II}$ lebih tinggi dibanding ASHP saat puncak dingin atau panas. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Kinerja pengujian standar untuk GSHP mengacu pada ISO 13256-2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B0/W35: kondisi uji fluida brine $0^\circ\mathrm{C}$ masuk evaporator dan air beban $35^\circ\mathrm{C}$ keluar kondensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\Delta T_{\mathrm{lift}}$ musim puncak antara udara luar dan suhu tanah rata-rata untuk mengestimasi penghematan daya kompresor.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit GSHP pada titik B0/W35 ($\mathrm{COP}_{\mathrm{act}} = 4{,}65$) memiliki $\mathrm{COP}_{\mathrm{Carnot},H} = 308{,}15 / 35 = 8{,}804$ dan efisiensi hukum kedua $\eta_{II} = 52{,}8\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Geologi lapisan batuan dan perhitungan resistivitas tanah tidak dibahas (di luar cakupan seri ini).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum klasifikasi Bab 1B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan keunggulan GSHP iklim empat musim secara mentah di wilayah tropis yang suhu udaranya sudah hangat dan stabil.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Loop Tertutup Horizontal vs Vertikal (Tinjauan Sistem)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali perbedaan umum jejak lahan, biaya instalasi awal, dan profil suhu kerja loop horizontal dan vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Loop horizontal dangkal ($1$–$2\ \mathrm{m}$) membutuhkan lahan terbuka luas tetapi biaya penggalian lebih rendah; suhunya masih sedikit terpengaruh musim. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Loop vertikal (<em>borehole</em>) menghemat lahan dan memiliki suhu lebih konstan, tetapi biaya pengeboran jauh lebih tinggi.</li>
    <li>Di sisi ruang mesin, keduanya bekerja sebagai pompa kalor brine-ke-air atau air-ke-air.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Brine: campuran air dan antibeku (etilen/propilen glikol atau etanol) pada sisi sumber tanah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih konfigurasi berdasarkan ketersediaan lahan dan perkiraan rasio investasi awal terhadap biaya energi tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: peralihan dari loop horizontal musim dingin ($T_L = -2^\circ\mathrm{C}$) ke loop vertikal ($T_L = 6^\circ\mathrm{C}$) pada pasokan $35^\circ\mathrm{C}$ menaikkan $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $8{,}328$ menjadi $10{,}626$ (naik $27{,}6\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tata cara pengeboran, grouting, dan desain hidrolik borehole tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan analisis biaya siklus hidup Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Merencanakan loop horizontal di bawah area parkir beton padat tanpa mempertimbangkan keterbatasan regenerasi panas matahari.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Ketidakseimbangan Beban Tahunan dan Drift Suhu Tanah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis efek jangka panjang jika panas yang diambil tidak seimbang dengan panas yang dikembalikan ke tanah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gedung yang dominan pemanasan, pengambilan panas terus-menerus menurunkan suhu tanah di sekitar pipa dari tahun ke tahun (<em>thermal depletion</em>). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Sebaliknya, pada iklim tropis yang dominan pendinginan, penolakan panas berlebih akan menaikkan suhu tanah sehingga efisiensi mode dingin menurun.</li>
    <li>Solusi sistem hibrida menambahkan menara pendingin kecil atau kolektor surya termal untuk menyeimbangkan neraca panas tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ketidakseimbangan tahunan: $|E_H - E_C| / \max(E_H, E_C)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi total energi tahunan yang diekstraksi vs diinjeksikan sebelum menyetujui ukuran sistem loop tanah tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: jika gedung mengambil $120\ \mathrm{MWh_{th}}$ untuk pemanasan dan hanya mengembalikan $40\ \mathrm{MWh_{th}}$ saat pendinginan, rasio ketidakseimbangan mencapai $(120-40)/120 = 66{,}7\%$ (risiko penurunan suhu sumber jangka panjang).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya analisis neraca energi sistem tingkat makro, bukan simulasi numerik difusi panas tanah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kewaspadaan penerapan GSHP di Indonesia tropis pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan ketidakseimbangan beban tahunan karena hanya menguji desain selama satu tahun pertama.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Fluida Antibeku Brine dan Penalti Viskositas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh konsentrasi antibeku pada penurunan kapasitas kalor jenis dan kenaikan kebutuhan daya pompa sisi sumber.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan propilen glikol melindungi evaporator dari pembekuan, namun menaikkan viskositas cairan sehingga rugi tekan gesek membesar terutama di bawah $5^\circ\mathrm{C}$. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Sifat termal brine yang lebih rendah daripada air murni menuntut penyesuaian debit pompa agar beda suhu tetap terjaga.</li>
    <li>Konsentrasi glikol berlebihan membuang daya listrik pompa sepanjang tahun tanpa memberi manfaat keamanan tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mu$ (Pa·s): viskositas dinamik; $P_{\mathrm{pump}}$ (W): daya pemompaan sisi sumber.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih konsentrasi antibeku terendah yang memberi margin keamanan $3$–$5\ \mathrm{K}$ di bawah suhu operasi terdingin.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada debit $0{,}574\ \mathrm{kg/s}$, kenaikan rugi tekan akibat viskositas brine dari $35\ \mathrm{kPa}$ menjadi $48\ \mathrm{kPa}$ ($\eta_p=0{,}55$) menaikkan daya pompa dari $36{,}5\ \mathrm{W}$ menjadi $50{,}1\ \mathrm{W}$ (naik $37{,}1\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji toksisitas bahan kimia glikol secara laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan evaluasi rugi parasitik Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengisi propilen glikol $50\%$ secara asal pada iklim yang suhu sumber terendahnya tidak pernah menyentuh $0^\circ\mathrm{C}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Perbandingan Awal ASHP vs WSHP vs GSHP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum matriks keputusan teknis antara ketiga arsitektur pompa kalor utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ASHP unggul pada biaya modal rendah dan kemudahan pemasangan, tetapi kinerjanya paling terpengaruh oleh suhu ekstrem dan <em>defrost</em>. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>WSHP sangat ideal bila tersedia sumber panas buang atau air proses yang stabil dan bersih.</li>
    <li>GSHP memberikan efisiensi musiman tertinggi dan umur pakai loop panjang, namun menuntut investasi awal tinggi dan keseimbangan beban tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan: CAPEX, COP musiman, kebutuhan lahan, risiko <em>defrost</em>, dan kompleksitas pemeliharaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skoring berbobot harus menyesuaikan iklim lokal: di wilayah tropis Indonesia, keunggulan anti-<em>defrost</em> GSHP tidak relevan karena suhu udara tidak pernah membeku.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: perbandingan COP pada titik kerja tipikal menunjukkan ASHP A7/W35 sebesar $4{,}10$ ($\eta_{II}=37{,}3\%$), GSHP B0/W35 sebesar $4{,}65$ ($\eta_{II}=52{,}8\%$), dan ASHP A-7/W45 sebesar $2{,}45$ ($\eta_{II}=40{,}0\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup harga pasar vendor spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bagian I (Bab 1–6) sebelum memasuki topik komponen, <em>defrost</em>, dan sistem lanjut.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih GSHP semata-mata karena angka katalog tertinggi tanpa menghitung rasio penghematan terhadap selisih biaya modal.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 7: Karakteristik Kompresor, Penukar Kalor, dan Refrigeran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah dampak pilihan komponen perangkat keras—kompresor, penukar kalor, alat ekspansi, dan kelas refrigeran modern—terhadap kinerja nyata dan keamanan operasi pompa kalor.</p>

  <details>
  <summary><h3>A. Perbandingan Kompresor Scroll, Rotary, dan Screw</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tipe kompresor berdasarkan rentang kapasitas, efisiensi isentropik, dan kemampuan bertahan pada rasio tekanan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor <em>rotary</em> (sering <em>twin-rotary</em>) mendominasi unit hunian hingga $15\ \mathrm{kW}$ karena ringkas, getaran rendah, dan sangat cocok untuk operasi inverter. Sumber: Stoecker &amp; Jones (1982), Bab 11.</li>
    <li>Kompresor <em>scroll</em> mendominasi rentang $10$–$150\ \mathrm{kW}$ dengan ketahanan baik terhadap kebocoran balik dan opsi injeksi uap (EVI).</li>
    <li>Kompresor <em>screw</em> dan sentrifugal digunakan pada pompa kalor kapasitas besar gedung atau industri ($>150\ \mathrm{kW}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_s$: efisiensi isentropik kompresor; $\eta_v$: efisiensi volumetrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kurva peta operasi (<em>operating envelope</em>) kompresor untuk memastikan kombinasi $T_{\mathrm{evap}}$ dan $T_{\mathrm{cond}}$ tetap berada di dalam batas aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: penurunan $\eta_s$ dari $0{,}75$ menjadi $0{,}65$ pada beban kondensor $12{,}0\ \mathrm{kW}$ meningkatkan kerja kompresor aktual dari sekitar $3{,}00\ \mathrm{kW}$ menjadi $3{,}46\ \mathrm{kW}$, menurunkan $\mathrm{COP}_H$ dari $4{,}000$ ke $3{,}468$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain toleransi geometris involut scroll.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan rasio tekanan pada Bab 3B dan kompresor CO₂ pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengoperasikan kompresor AC standar di luar peta tekanan kondensasi tinggi sehingga pelindung termal trip berulang.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penukar Kalor Sirip-Pipa, Pelat Patri, dan Microchannel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efektivitas transfer panas, risiko beku, dan kemudahan pembuangan air pada tiap jenis koil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koil sirip-pipa (<em>fin-and-tube</em>) lebih unggul dalam pengeringan air lelehan saat <em>defrost</em> dibandingkan koil <em>microchannel</em> yang alur drainasenya lebih sempit. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Penukar kalor pelat patri (BPHE) memberi koefisien transfer panas sangat tinggi untuk sisi air dengan jejak ruang kecil.</li>
    <li>Jarak sirip (<em>fin pitch</em>) pada evaporator udara pompa kalor iklim dingin dibuat sedikit lebih jarang agar tidak cepat tersumbat bunga es.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q} = U A \Delta T_{\mathrm{lm}}$ (kW); $\Delta T_{\mathrm{lm}}$: beda suhu rata-rata logaritmik (LMTD).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa beda suhu jepit (<em>approach</em>) kondensor air berkisar $2$–$5\ \mathrm{K}$ agar suhu kondensasi tidak melonjak.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: memperbesar luas penukar kalor $UA$ sehingga beda suhu kondensasi terhadap air turun $4\ \mathrm{K}$ (dari $T_{\mathrm{cond}} = 49^\circ\mathrm{C}$ menjadi $45^\circ\mathrm{C}$ saat $T_L = 7^\circ\mathrm{C}$) menaikkan $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $7{,}670$ ke $8{,}372$ (naik $9{,}2\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Korelasi perpindahan kalor dua fasa mendetail menjadi ranah buku perpindahan kalor.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pembahasan <em>gas cooler</em> transkritis pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang koil <em>microchannel</em> dengan sirip sangat rapat sebagai evaporator pompa kalor luar ruangan di lingkungan lembap dan dingin.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Alat Ekspansi: Kapiler, TXV, dan EXV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak keakuratan pengendalian <em>superheat</em> oleh katup ekspansi terhadap efisiensi dan keselamatan kompresor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa kapiler hanya optimal pada satu titik operasi desain dan menurun tajam efisiensinya ketika suhu sumber berubah lebar. Sumber: Stoecker &amp; Jones (1982), Bab 14.</li>
    <li>TXV mengatur <em>superheat</em> secara mekanis, sedangkan EXV memakai motor stepper digital untuk beradaptasi cepat terhadap inverter dan variasi beban lebar.</li>
    <li>Pada pompa kalor CO₂ (R-744), katup ekspansi mengendalikan <em>high-side pressure</em> untuk mengoptimalkan COP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SH (K): derajat panas lanjut (<em>superheat</em>) uap keluar evaporator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga target SH stabil pada $4$–$7\ \mathrm{K}$: terlalu rendah berisiko membawa cairan ke kompresor, terlalu tinggi mengurangi luas aktif penguapan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: kenaikan tekanan kondensasi tidak perlu sebesar $0{,}25\ \mathrm{MPa}$ akibat setelan katup buruk menurunkan COP sekitar $5\%$–$8\%$ pada sistem R-32 residensial.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup algoritma kontrol PID internal mikrokontroler katup.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan kendali tekanan tinggi transkritis Bab 12C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan pipa kapiler tunggal tanpa katup searah khusus untuk pompa kalor iklim berfluktuasi besar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Refrigeran GWP Rendah dan Klasifikasi Keselamatan ASHRAE 34</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi transisi dari R-410A menuju R-32, R-290 (propana), dan R-744 (CO₂) berdasarkan sifat termodinamika, GWP, dan sifat mudah terbakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R-32 (kelas A2L, mudah terbakar ringan) memiliki kapasitas volumetrik lebih tinggi dari R-410A (kelas A1) dan GWP jauh lebih rendah. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>R-290 (propana, kelas A3, mudah terbakar) sangat efisien untuk pompa kalor suhu tinggi namun dibatasi muatan massa ketat untuk pemasangan dalam ruangan.</li>
    <li>R-744 (CO₂, kelas A1, tak mudah terbakar, GWP = 1) membutuhkan tekanan desain tinggi hingga $10$–$13\ \mathrm{MPa}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A1: toksisitas rendah, tak mudah terbakar; A2L: mudah terbakar ringan; A3: mudah terbakar tinggi; GWP: <em>Global Warming Potential</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas muatan refrigeran aman ruang (<em>charge limit</em>) dan standar ventilasi sebelum memilih refrigeran kelas A2L atau A3.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: perbandingan rasio tekanan pada $-10^\circ\mathrm{C}$/$45^\circ\mathrm{C}$ menghasilkan R-32 $\mathrm{PR}=4{,}79$ ($T_{2s}=73{,}7^\circ\mathrm{C}$) dan R-410A $\mathrm{PR}=4{,}76$ ($T_{2s}=69{,}6^\circ\mathrm{C}$), menunjukkan perlunya pemantauan suhu buang lebih cermat pada R-32.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas regulasi kuota impor refrigeran nasional secara administratif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis khusus R-744 pada Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melakukan penggantian (<em>retrofit</em>) refrigeran A2L/A3 langsung ke dalam rangka mesin A1 eksisting tanpa penyesuaian komponen kelistrikan anti-percikan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Proteksi Keselamatan Tekanan, Suhu, dan Kebocoran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan lapisan pengaman fisik wajib untuk operasi pompa kalor yang aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap sistem wajib memiliki sakelar tekanan tinggi (HPS), sakelar tekanan rendah (LPS), sensor suhu buang kompresor, dan katup pelepas tekanan (PRV). Sumber: Stoecker &amp; Jones (1982), Bab 15.</li>
    <li>Pada sistem dengan muatan A2L/A3 di ruang tertutup, detektor kebocoran dan kipas ekstraksi otomatis harus terhubung ke sistem kontrol.</li>
    <li>Pada sistem CO₂ transkritis, komponen sisi bertekanan tinggi wajib dirancang dan diuji khusus untuk tekanan kerja hingga $\sim 13\ \mathrm{MPa}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HPS: <em>High Pressure Switch</em>; LPS: <em>Low Pressure Switch</em>; PRV: <em>Pressure Relief Valve</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ambang trip HPS berada minimal $10\%$ di bawah tekanan buka PRV agar sistem mati teratur sebelum refrigeran dibuang ke atmosfer.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada sistem R-744 transkritis bertekanan kerja $10{,}0\ \mathrm{MPa}$ ($\mathrm{PR}=3{,}77$, $T_{2s}=98{,}0^\circ\mathrm{C}$), pemilihan batas HPS sekitar $11{,}5$–$12{,}0\ \mathrm{MPa}$ menjaga jarak aman di bawah PRV $13{,}0\ \mathrm{MPa}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas konstruksi bejana tekan mendetail mengikuti kode ASME Section VIII atau EN 378.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek keselamatan instalasi Bab 12–13 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menonaktifkan sementara sakelar tekanan tinggi (<em>jumpering</em>) saat memecahkan masalah trip pada komisioning.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pembentukan Bunga Es (Frost) dan Ambang Batas Defrost</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara teknis kondisi terjadinya pembekuan pada koil evaporator udara, mekanisme pencairan bunga es (defrost), penalti energi bersihnya, serta strategi pengendalian untuk meminimalkan defrost palsu.</p>

  <details>
  <summary><h3>A. Ambang Temperatur dan Mekanisme Terbentuknya Frost</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi suhu permukaan koil dan kelembapan udara luar yang memicu penumpukan bunga es.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga es terbentuk ketika suhu permukaan sirip evaporator turun di bawah $0^\circ\mathrm{C}$ sekaligus di bawah titik embun udara masuk. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Laju pertumbuhan <em>frost</em> paling cepat lazim terjadi bukan pada suhu sangat beku ($-15^\circ\mathrm{C}$), melainkan pada rentang kelembapan tinggi sekitar $-2^\circ\mathrm{C}$ hingga $+5^\circ\mathrm{C}$ karena kandungan uap air udara masih tinggi.</li>
    <li>Lapisan es meningkatkan tahanan termal sekaligus menyumbat jalur aliran udara kipas sehingga tekanan evaporasi jatuh makin cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{coil}}$ (°C): suhu permukaan koil; $T_{\mathrm{dp}}$ (°C): titik embun udara luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat perlu pembentukan frost: $T_{\mathrm{coil}} \lt 0^\circ\mathrm{C}$ dan $T_{\mathrm{coil}} \lt T_{\mathrm{dp}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila udara luar bersuhu $3^\circ\mathrm{C}$ dengan $T_{\mathrm{dp}} = 1{,}5^\circ\mathrm{C}$, suhu evaporasi sekitar $-4^\circ\mathrm{C}$ ($7\ \mathrm{K}$ di bawah udara) langsung melintasi kedua syarat tersebut dan memicu akumulasi frost cepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan psikrometri titik embun terperinci mengacu pada Buku 53.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa di Indonesia tropis fenomena <em>defrost</em> tidak menjadi masalah pada aplikasi udara luar.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira bunga es tidak akan terbentuk selama suhu udara luar masih sedikit di atas $0^\circ\mathrm{C}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penalti Energi dan Penurunan COP Akibat Siklus Defrost</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas pemanasan bersih rata-rata dan COP efektif ketika sebagian waktu dipakai untuk mencairkan bunga es.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama <em>defrost</em> siklus balik, unit mengambil panas dari dalam gedung atau tangki penyangga untuk melelehkan es di luar ruangan sehingga keluaran pemanasan bernilai negatif sementara. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Akibatnya, nilai $\mathrm{COP}_{\mathrm{eff}}$ rata-rata satu siklus jauh lebih rendah dibandingkan nilai katalog tunak.</li>
    <li>Frekuensi <em>defrost</em> berlebihan akibat sensor salah posisi sangat merugikan efisiensi musiman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\mathrm{net}} = \frac{\dot{Q}_H t_{\mathrm{run}} - \dot{Q}_{\mathrm{def}} t_{\mathrm{def}}}{t_{\mathrm{run}} + t_{\mathrm{def}}}$ (kW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pula daya listrik rata-rata $\dot{W}_{\mathrm{avg}}$ dengan bobot waktu yang sama, lalu tentukan $\mathrm{COP}_{\mathrm{eff}} = \dot{Q}_{\mathrm{net}} / \dot{W}_{\mathrm{avg}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: siklus $55\ \mathrm{menit}$ pemanasan ($10{,}0\ \mathrm{kW}$, $3{,}2\ \mathrm{kW_e}$) diikuti $5\ \mathrm{menit}$ defrost ($-6{,}0\ \mathrm{kW}$, $2{,}5\ \mathrm{kW_e}$) menghasilkan $\dot{Q}_{\mathrm{net}} = 8{,}667\ \mathrm{kW}$ (turun $13{,}33\%$) dan $\mathrm{COP}_{\mathrm{eff}} = 2{,}759$ dibanding nominal $3{,}125$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan rata-rata kuasi-tunak satu siklus lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk pemodelan tahunan bin temperatur Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengurangkan durasi defrost dari waktu jalan tanpa memperhitungkan energi panas yang ditarik kembali dari ruang atau tangki.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Metode Defrost: Siklus Balik, Gas Panas, dan Pemanas Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan pencairan, kebutuhan energi, dan dampak kenyamanan tiga metode <em>defrost</em> utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Siklus balik (<em>reverse-cycle</em>)</strong> paling umum dipakai karena cepat ($3$–$7\ \mathrm{menit}$) dan memanfaatkan katup 4-arah bawaan. Sumber: Stoecker &amp; Jones (1982), Bab 10.</li>
    <li><strong><em>Hot-gas bypass</em></strong> mengalirkan gas buang kompresor langsung ke koil luar tanpa membalik fungsi ruang dalam, menjaga kenyamanan lebih baik.</li>
    <li><strong>Pemanas listrik eksternal</strong> mudah dikendalikan namun boros listrik ($\mathrm{COP}=1{,}0$) dan lambat mencairkan es tebal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi pelelehan es murni: $L_f = 334\ \mathrm{kJ/kg}$ (panas laten fusi air).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu pencairan, kebutuhan energi laten + sensibel, dan apakah suhu ruangan berfluktuasi saat defrost berlangsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: mencairkan $2{,}0\ \mathrm{kg}$ bunga es murni membutuhkan energi laten minimum $2{,}0 \times 334 = 668\ \mathrm{kJ}$ ($0{,}186\ \mathrm{kWh}$); pada efisiensi pencairan aktual $35\%$, panas masuk koil minimal $1\,909\ \mathrm{kJ}$ ($0{,}530\ \mathrm{kWh}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain mekanis pelat pemanas defrost nampan bawah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi mekanisme katup 4-arah Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai pemanas listrik nampan bawah secara kontinu sepanjang malam tanpa termostat batas.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Kontrol Berbasis Waktu-Suhu vs Berbasis Permintaan (Demand Defrost)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan logika pemicu <em>defrost</em> sederhana terhadap logika adaptif berbasis beda suhu udara–koil atau kenaikan arus kipas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontrol <em>time-temperature</em> memicu <em>defrost</em> setiap interval tetap (mis. $45$–$60\ \mathrm{menit}$) saat suhu koil di bawah ambang, bahkan jika udara kering dan koil masih bersih (<em>mal-defrost</em>). Sumber: ASHRAE (2024), Bab 9.</li>
    <li><em>Demand defrost</em> memantau penyimpangan $\Delta T = T_{\mathrm{air,in}} - T_{\mathrm{coil}}$ atau penurunan tekanan/aliran udara untuk memulai defrost hanya saat es benar-benar menghambat transfer panas.</li>
    <li>Penghentian defrost (<em>termination</em>) umumnya dilakukan ketika sensor suhu koil bawah mencapai sekitar $10^\circ\mathrm{C}$–$15^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\mathrm{drop}}$ (K): kenaikan perbedaan suhu udara luar terhadap permukaan koil akibat lapisan es.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemicu adaptif: mulai defrost jika $\Delta T_{\mathrm{drop}}$ melampaui ambang desain (mis. $4$–$6\ \mathrm{K}$) selama waktu tunda tertentu (mis. $3\ \mathrm{menit}$) guna menghindari alarm semu.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: mengurangi jumlah <em>mal-defrost</em> dari $12$ siklus/hari menjadi $4$ siklus/hari pada unit dengan penalti $0{,}530\ \mathrm{kWh}$ per siklus menghemat $4{,}24\ \mathrm{kWh_{th}}$ per hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Algoritma kontrol dijelaskan pada level logika teknik, bukan kode PLC spesifik merek.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan efisiensi musiman SCOP pada Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menetapkan ambang penghentian defrost terlalu rendah ($2^\circ\mathrm{C}$) sehingga bagian bawah koil tetap membeku berlapis-lapis.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Strategi Desain untuk Meminimalkan Gangguan Defrost</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penataan drainase, tangki penyangga, dan pemanas karter untuk operasi musim dingin yang andal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tangki penyangga hidronik (Bab 4C) menjaga agar air tidak terlalu dingin selama siklus balik sehingga mencegah alarm beku pada BPHE. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Koating hidrofilik membantu air lelehan mengalir cepat membentuk lapisan tipis alih-alih butiran air yang mudah membeku kembali (<em>refreezing</em>).</li>
    <li>Bila ruang dilengkapi dua modul pompa kalor, penjadwalan <em>defrost</em> bergantian (<em>staggered defrost</em>) menjaga pasokan panas tetap kontinu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu jeda antar-unit: minimal $15$–$20\ \mathrm{menit}$ agar dua modul tidak melakukan defrost bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kapasitas energi tersimpan dalam tangki penyangga: $E_{\mathrm{buf}} = m_w c_{p,w} \Delta T_{\mathrm{allow}}$ harus melebihi energi tarik satu siklus defrost.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: tangki penyangga $180\ \mathrm{L}$ dengan penurunan suhu izin $3{,}0\ \mathrm{K}$ menyediakan energi $180 \times 4{,}184 \times 3{,}0 = 2\,259\ \mathrm{kJ}$ ($0{,}628\ \mathrm{kWh}$), mencukupi penuh kebutuhan energi satu siklus defrost $5\ \mathrm{menit}$ pada $6{,}0\ \mathrm{kW}$ ($1\,800\ \mathrm{kJ}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemanas jejak listrik (<em>heat tracing</em>) saluran drainase bangunan besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4C dan Bab 8B menjadi satu panduan desain terpadu.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghubungkan tangki penyangga terlalu kecil atau melupakan pengaturan <em>staggered defrost</em> pada instalasi multi-unit.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 9: Titik Bivalen, Kapasitas Puncak, dan Sistem Hibrida</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pencocokan kurva beban pemanasan gedung terhadap kurva kapasitas pompa kalor, penentuan titik bivalen, serta perancangan operasi pemanas cadangan hibrida.</p>

  <details>
  <summary><h3>A. Kurva Beban Bangunan vs Kurva Kapasitas Pompa Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik potong antara kenaikan beban bangunan dan penurunan kapasitas pompa kalor saat suhu udara luar turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban panas gedung meningkat kira-kira linear saat suhu luar turun, sedangkan kapasitas ASHP justru turun mengikuti densitas uap refrigeran. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Titik potong kedua kurva disebut <strong>titik keseimbangan (<em>balance point</em>)</strong> atau <strong>titik bivalen</strong>.</li>
    <li>Merancang ASHP agar memenuhi 100% beban hari terdingin tanpa pemanas bantu sering tidak ekonomis karena unit menjadi jauh kebesaran pada sebagian besar jam operasi tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\mathrm{load}}(T_a) = UA(T_{\mathrm{bal}} - T_a)$; $T_{\mathrm{biv}}$ (°C): suhu titik bivalen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $\dot{Q}_{\mathrm{hp}}(T_a)$ terhadap $\dot{Q}_{\mathrm{load}}(T_a)$ untuk rentang suhu desain lokasi; selisih positif adalah defisit yang harus dipasok pemanas cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bangunan dengan $UA = 0{,}25\ \mathrm{kW/K}$ dan $T_{\mathrm{bal}} = 20^\circ\mathrm{C}$ memiliki beban $2{,}50\ \mathrm{kW}$ pada $10^\circ\mathrm{C}$, $5{,}00\ \mathrm{kW}$ pada $0^\circ\mathrm{C}$, dan $7{,}50\ \mathrm{kW}$ pada $-10^\circ\mathrm{C}$; untuk unit $\dot{Q}_{\mathrm{hp}} = 10{,}0 + 0{,}25T_a$, titik bivalen berada tepat di $T_{\mathrm{biv}} = -10^\circ\mathrm{C}$ ($7{,}50\ \mathrm{kW}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Beban panas diasumsikan kuasi-tunak berbasis UA selubung.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan mode bivalen Bab 9B–9D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung kapasitas ASHP hanya dari angka katalog A7/W35 tanpa memeriksa defisit kapasitas pada suhu terdingin.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Mode Operasi: Monovalen, Bivalen Paralel, dan Bivalen Alternatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih strategi pengoperasian pemanas bantu agar sesuai dengan ketersediaan sumber energi dan batas tekanan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Monovalen</strong>: pompa kalor melayani $100\%$ beban sepanjang tahun tanpa pemanas cadangan (lazim pada GSHP atau iklim hangat). Sumber: ASHRAE (2024), Bab 9.</li>
    <li><strong>Bivalen paralel</strong>: pemanas bantu (listrik/boiler) menyala berdampingan dengan pompa kalor di bawah $T_{\mathrm{biv}}$ untuk menutupi defisit kapasitas.</li>
    <li><strong>Bivalen alternatif</strong>: pompa kalor dimatikan sepenuhnya di bawah suhu potong tertentu (<em>cut-out</em>) dan beban beralih 100% ke boiler.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{cut}}$ (°C): suhu penghentian pompa kalor pada mode alternatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode bivalen paralel bila tarif listrik lebih murah atau COP masih di atas rasio harga listrik terhadap bahan bakar; gunakan mode alternatif bila COP jatuh di bawah ambang ekonomis.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila rasio harga listrik per kWh terhadap bahan bakar gas per kWh termal adalah $2{,}0$, maka ambang ekonomis peralihan ke boiler ($\eta=0{,}88$) adalah $\mathrm{COP}_{\mathrm{min}} = 2{,}0 \times 0{,}88 = 1{,}76$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kebijakan subsidi energi lokal tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan perbandingan boiler Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mematikan pompa kalor terlalu dini pada suhu $+5^\circ\mathrm{C}$ ketika COP-nya masih di atas $3{,}0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Pemanas Bantu Resistansi Listrik (Backup Strip Heater)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran pemanas listrik cadangan untuk puncak beban singkat serta mitigasi lonjakan arus penyalaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanas resistansi terintegrasi murah secara modal namun ber-COP $\approx 1{,}0$, sehingga hanya boleh menyala bertahap (<em>staged</em>) saat defisit nyata atau saat pemanasan cepat. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Di gedung besar, penyalaan serentak beberapa strip heater berisiko memicu lonjakan biaya beban puncak listrik (<em>demand charge</em>).</li>
    <li>Batas daya sirkuit kelistrikan panel gedung harus memperhitungkan arus beban penuh kompresor ditambah pemanas bantu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\mathrm{aux}} = \max(0, \dot{Q}_{\mathrm{load}} - \dot{Q}_{\mathrm{hp}})$ (kW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi pemanas cadangan menjadi minimal 2–3 tahap (mis. $3\ \mathrm{kW} + 3\ \mathrm{kW}$ atau $3\ \mathrm{kW} + 6\ \mathrm{kW}$) dengan penguncian tunda waktu antar tahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada suhu desain $-10^\circ\mathrm{C}$ bila beban bangunan $12{,}0\ \mathrm{kW}$ sementara kapasitas pompa kalor turun ke $7{,}5\ \mathrm{kW}$, kapasitas pemanas cadangan minimum adalah $4{,}5\ \mathrm{kW}$ (dipilih $6{,}0\ \mathrm{kW}$ dua tahap $2 \times 3\ \mathrm{kW}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar instalasi kabel listrik PUIL secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis biaya operasi tahunan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan termostat memicu pemanas resistansi setiap kali pengguna menaikkan set-point $1^\circ\mathrm{C}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Pompa Kalor Hibrida dengan Boiler Gas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan integrasi retrofit pompa kalor berdampingan dengan boiler gas eksisting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada bangunan tua beradiator suhu tinggi ($60^\circ\mathrm{C}$), memasang pompa kalor hibrida memungkinkan sebagian besar beban tahunan dilayani pompa kalor di suhu sedang, sementara boiler mengambil alih puncak dingin. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pengaturan seri maupun paralel memerlukan katup pencampur dan pengaman aliran balik agar air panas $70^\circ\mathrm{C}$ dari boiler tidak merusak kondensor pompa kalor.</li>
    <li>Pendekatan hibrida menekan biaya peningkatan daya listrik gedung sekaligus menurunkan emisi gas rumah kaca secara signifikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{CO}_{2,\mathrm{sp}}$ ($\mathrm{g/kWh_{th}}$): intensitas emisi karbon per energi panas berguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ambang karbon peralihan: beralih ke boiler saat $\mathrm{EF}_{\mathrm{grid}} / \mathrm{COP}(T_a) \gt \mathrm{EF}_{\mathrm{gas}} / \eta_{\mathrm{boiler}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: dengan faktor emisi ilustrasi grid $780\ \mathrm{g/kWh_e}$ dan gas alam $202\ \mathrm{g/kWh_{th}}$ ($\eta=0{,}88 \Rightarrow 229{,}5\ \mathrm{g/kWh_{th}}$), pompa kalor lebih rendah emisi ketika $\mathrm{COP} \gt 3{,}40$ (pada $\mathrm{COP}=3{,}8$: $205{,}3\ \mathrm{g/kWh_{th}}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Angka faktor emisi bersifat ilustratif; gunakan faktor grid resmi lokasi proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan perbandingan emisi dan biaya Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalirkan air balik bersuhu $65^\circ\mathrm{C}$ dari boiler langsung memasuki kondensor pompa kalor berbatas operasi $55^\circ\mathrm{C}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Fraksi Energi Tahunan Pemanas Cadangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pemanas cadangan berkapasitas besar biasanya hanya menyuplai sebagian kecil energi tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena jam kejadian suhu ekstrem sangat sedikit dalam setahun, pompa kalor yang berukuran $70\%$–$80\%$ beban puncak tetap mampu menyuplai lebih dari $90\%$–$95\%$ kebutuhan energi tahunan. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Prinsip ini menghemat investasi kompresor dan mencegah kelebihan kapasitas di musim transisi.</li>
    <li>Verifikasi dilakukan dengan metode bin temperatur (Bab 2D).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\mathrm{hp}} = E_{\mathrm{hp}} / (E_{\mathrm{hp}} + E_{\mathrm{aux}})$: fraksi energi tahunan oleh pompa kalor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total energi panas tiap bin yang berada di atas dan di bawah $T_{\mathrm{biv}}$, lalu tentukan proporsi kontribusi tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: jika total beban tahunan $12\,375{,}0\ \mathrm{kWh_{th}}$ dan pemanas cadangan hanya menutup defisit $2\ \mathrm{kW}$ selama $250\ \mathrm{jam}$ puncak ($500{,}0\ \mathrm{kWh_{th}}$), maka fraksi energi pompa kalor tetap mencapai $96{,}0\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan menggunakan profil iklim tipikal satu tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan integrasi beban puncak sebelum beralih ke sistem air panas khusus (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memperbesar kapasitas pompa kalor sebesar $40\%$ hanya demi menutupi $20\ \mathrm{jam}$ suhu ekstrem tahunan.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 10: Heat Pump Water Heater (HPWH) untuk Domestik dan Komersial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perancangan, stratifikasi tangki, penempatan udara masuk, serta perhitungan waktu pemulihan unit pemanas air pompa kalor (HPWH) untuk rumah tangga, hotel, dan rumah sakit.</p>

  <details>
  <summary><h3>A. Arsitektur Terpadu (All-in-One) vs Split HPWH</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan konfigurasi tangki terintegrasi di dalam ruangan terhadap sistem split dengan unit luar terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HPWH <em>all-in-one</em> meletakkan kompresor dan evaporator udara di atas tangki insulasi sehingga mudah dipasang di ruang utilitas, sekaligus mendinginkan dan mengeringkan udara sekitar. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>HPWH <em>split</em> memisahkan unit evaporator di luar ruangan sehingga kebisingan tidak masuk ke kamar dan tidak mendinginkan ruang ber-AC yang bersebelahan.</li>
    <li>Untuk kapasitas komersial besar ($>1000\ \mathrm{L}$), unit pompa kalor air panas dihubungkan secara modular ke satu atau beberapa tangki berinsulasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$V_{\mathrm{tank}}$ (L): volume tangki penyimpanan; $\tau_{\mathrm{rec}}$ (jam): waktu pemulihan suhu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi volume udara minimum ruangan untuk HPWH <em>all-in-one</em> (lazim $\ge 20$–$28\ \mathrm{m^3}$ atau dilengkapi saluran udara ke luar).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: HPWH $300\ \mathrm{L}$ memanaskan air dari $27^\circ\mathrm{C}$ ke $60^\circ\mathrm{C}$ ($E = 11{,}506\ \mathrm{kWh_{th}}$); dengan $\mathrm{COP} = 4{,}0$, listrik terpakai hanya $2{,}877\ \mathrm{kWh_e}$ (hemat $75{,}0\%$ dibanding pemanas resistansi ideal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi bejana bertekanan atau anoda korban anti-karat secara metalurgi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan tangki DHW Bab 4D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menempatkan HPWH <em>all-in-one</em> di lemari sempit tertutup sehingga suhu udara ruang cepat turun dan COP anjlok.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Koil Kondensor Lilit Luar (Wrap-Around) vs Penukar Kalor Pelat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keamanan sanitasi air minum dan efisiensi transfer panas antara koil lilit luar dinding tangki dan pompa sirkulasi eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koil lilit luar (<em>microchannel/copper wrap-around</em>) memindahkan panas menembus dinding tangki baja sehingga refrigeran tidak pernah bersentuhan langsung dengan air minum jika terjadi kebocoran. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Penukar kalor pelat dinding ganda (<em>double-wall BPHE</em>) digunakan pada HPWH komersial berkapasitas besar untuk mempertahankan laju transfer tinggi sekaligus aman terhadap kontaminasi silang.</li>
    <li>Sirkulasi paksa melalui pompa eksternal membantu menjaga suhu pasokan stabil namun membutuhkan kontrol laju alir agar stratifikasi tidak rusak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\mathrm{wall}}$ ($\mathrm{m^2\cdot K/W}$): tahanan termal dinding tangki antara koil lilit dan air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa standar dinding ganda atau media antara untuk setiap sistem refrigeran sintetis yang melayani air minum langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: penukar kalor pelat eksternal dengan beda suhu jepit $3\ \mathrm{K}$ (kondensasi $58^\circ\mathrm{C}$ untuk air $55^\circ\mathrm{C}$) dibanding koil lilit ber-approach $7\ \mathrm{K}$ ($62^\circ\mathrm{C}$) menaikkan $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $9{,}058$ menjadi $10{,}035$ pada udara $25^\circ\mathrm{C}$ (naik $10{,}8\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dampak perpindahan panas tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan desain <em>gas cooler</em> CO₂ Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang penukar kalor pelat tunggal bertekanan tinggi untuk air minum tanpa proteksi kebocoran silang.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Stratifikasi Termal Tangki dan Penempatan Sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga lapisan air panas di bagian atas dan air dingin di bagian bawah tangki agar efisiensi HPWH tetap tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondensor pompa kalor bekerja jauh lebih efisien ketika disuplai air dingin dari dasar tangki ($25^\circ\mathrm{C}$–$30^\circ\mathrm{C}$), bukan air campuran hangat ($50^\circ\mathrm{C}$). Sumber: NaReCO2 Handbook (2009), Bab 5.</li>
    <li>Pengadukan berlebih akibat laju alir pompa terlalu tinggi atau desain pipa masuk tanpa penyebar (<em>diffuser</em>) merusak stratifikasi dan menjatuhkan COP.</li>
    <li>Sensor bawah mengatur start-up pompa kalor, sedangkan sensor atas menjaga ketersediaan pasokan panas puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\mathrm{strat}} = T_{\mathrm{top}} - T_{\mathrm{bot}}$ (K): derajat stratifikasi vertikal tangki.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang <em>diffuser</em> di saluran masuk air dingin bawah dan batasi kecepatan aliran masuk di bawah $0{,}5\ \mathrm{m/s}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: jika air masuk kondensor naik dari $28^\circ\mathrm{C}$ (terstratifikasi) menjadi $48^\circ\mathrm{C}$ (teraduk rata) untuk target keluaran $60^\circ\mathrm{C}$, kenaikan suhu kondensasi rata-rata sekitar $10\ \mathrm{K}$ dapat menurunkan COP sebesar $20\%$–$25\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Simulasi CFD stratifikasi tangki berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk performa HPWH CO₂ transkritis pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengembalikan jalur air dingin hasil sirkulasi gedung ke bagian tengah atau atas tangki penyimpanan utama.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Kebutuhan Sanitasi (Anti-Legionella) dan Kontrol Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jadwal pemanasan termal aman terhadap bakteri <em>Legionella</em> tanpa mengorbankan efisiensi harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bakteri <em>Legionella</em> berkembang cepat pada rentang air hangat $25^\circ\mathrm{C}$–$45^\circ\mathrm{C}$ dan dimusnahkan secara termal pada suhu $\ge 60^\circ\mathrm{C}$. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Menjaga tangki di $60^\circ\mathrm{C}$ sepanjang waktu menurunkan COP secara permanen; praktik hemat energi menggunakan set-point harian $50^\circ\mathrm{C}$–$52^\circ\mathrm{C}$ disertai siklus pasteurisasi mingguan $60^\circ\mathrm{C}$–$65^\circ\mathrm{C}$.</li>
    <li>Katup pencampur termostatik (TMV) wajib dipasang di keluaran tangki untuk mencegah luka bakar (<em>scalding</em>) di keran pengguna ($40^\circ\mathrm{C}$–$45^\circ\mathrm{C}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TMV: <em>Thermostatic Mixing Valve</em>; $T_{\mathrm{tap}}$ (°C): suhu aman air keluaran keran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan jadwal pasteurisasi satu jam pada beban rendah malam hari dan verifikasi suhu kembali loop sirkulasi tetap di atas $50^\circ\mathrm{C}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada udara tropis $25^\circ\mathrm{C}$, menurunkan set-point harian dari $65^\circ\mathrm{C}$ ($\mathrm{COP}_{\mathrm{Carnot}}=8{,}454$) ke $55^\circ\mathrm{C}$ ($\mathrm{COP}_{\mathrm{Carnot}}=10{,}938$) meningkatkan potensi efisiensi teoretis sebesar $29{,}4\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan medis/sanitasi bangunan resmi mengikuti regulasi kesehatan setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi ekonomi operasional Bab 14 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalurkan air $65^\circ\mathrm{C}$ langsung ke pancuran mandi hotel tanpa katup pencampur termostatik.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Sizing Tangki dan Pompa Kalor untuk Beban Puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kombinasi ukuran tangki dan kapasitas HPWH agar memenuhi puncak pemakaian pagi dan sore secara ekonomis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari pemanas instan berdaya besar, HPWH mengandalkan penyimpanan termal agar kapasitas kompresor tetap kecil dan waktu jalan panjang. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Prinsip utama: volume tangki menanggung lonjakan puncak $1$–$2\ \mathrm{jam}$, sedangkan daya pompa kalor mengisi ulang energi selama jeda antar puncak.</li>
    <li>Tangki yang terlalu kecil memaksa pemanas listrik cadangan aktif setiap jam puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\mathrm{peak}} = V_{\mathrm{peak}} c_{p,w} (T_h - T_c) / 3600$ ($\mathrm{kWh_{th}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan total kebutuhan energi harian $E_{\mathrm{day}}$, pilih waktu pemulihan desain (mis. $6$–$10\ \mathrm{jam}$/hari), lalu hitung kapasitas HPWH $\dot{Q}_{\mathrm{hp}} = E_{\mathrm{day}} / t_{\mathrm{run}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: hotel dengan kebutuhan $1000\ \mathrm{L/hari}$ ($28^\circ\mathrm{C} \to 60^\circ\mathrm{C}$) membutuhkan $E_{\mathrm{day}} = 37{,}19\ \mathrm{kWh_{th}}$; dengan target operasi $8\ \mathrm{jam/hari}$, kapasitas HPWH minimum adalah $4{,}65\ \mathrm{kW_{th}}$ (dipilih unit $5{,}0\ \mathrm{kW_{th}}$ dengan tangki $1000\ \mathrm{L}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Profil pemakaian aktual wajib diverifikasi dengan data okupansi proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan payback hotel tropis pada Bab 17D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih kapasitas HPWH terlalu kecil tanpa pemanas bantu atau tangki cadangan untuk lonjakan check-in hotel.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 11: Integrasi Pompa Kalor dengan Sistem Pemanas Gedung</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan integrasi mekanis dan hidraulik pompa kalor dengan pemancar panas gedung (lantai radiasi, fan coil unit, radiator suhu rendah) serta perancangan skema perpipaan primer-sekunder.</p>

  <details>
  <summary><h3>A. Kecocokan Suhu Pemancar Panas: Lantai Radiasi, FCU, dan Radiator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kesesuaian jenis terminal panas gedung terhadap rentang suhu kerja optimal pompa kalor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanas lantai radiasi memiliki luas perpindahan panas masif sehingga cukup disuplai air $30^\circ\mathrm{C}$–$35^\circ\mathrm{C}$ dengan COP sangat tinggi. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li><em>Fan Coil Unit</em> (FCU) berkoil baris dalam mampu bekerja efisien pada $40^\circ\mathrm{C}$–$45^\circ\mathrm{C}$ sekaligus melayani mode pendinginan.</li>
    <li>Radiator besi tuang lama dirancang untuk $70/50^\circ\mathrm{C}$ sehingga pada proyek retrofit wajib diperbesar luasnya atau dipadukan dengan sistem hibrida.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\mathrm{rad}} \propto (\Delta T_{\mathrm{mean}})^n$; eksponen tipikal radiator $n \approx 1{,}3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila menurunkan suhu air radiator eksisting, hitung ulang keluaran panas dengan faktor $(\Delta T_{\mathrm{baru}}/\Delta T_{\mathrm{lama}})^{1{,}3}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: radiator berkapasitas $2{,}0\ \mathrm{kW}$ pada rata-rata air $65^\circ\mathrm{C}$ ruang $20^\circ\mathrm{C}$ ($\Delta T=45\ \mathrm{K}$) jika disuplai air pompa kalor rata-rata $45^\circ\mathrm{C}$ ($\Delta T=25\ \mathrm{K}$) hanya menghasilkan $2{,}0 \times (25/45)^{1{,}3} = 0{,}93\ \mathrm{kW}$ (turun $53{,}5\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tata letak pipa spiral lantai radiasi mengikuti panduan arsitektur dan standar kenyamanan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kurva kompensasi cuaca Bab 4B pada level gedung nyata.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengganti boiler gas $70^\circ\mathrm{C}$ langsung dengan pompa kalor $45^\circ\mathrm{C}$ tanpa memperbesar luas permukaan radiator.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Decoupling Hidraulik: Low-Loss Header vs Buffer Tank</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga laju alir konstan di sisi pompa kalor sementara sirkuit distribusi gedung memodulasi katup zona secara bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penutupan katup termostatik zona gedung membuat debit sirkuit sekunder turun drastis; jika terhubung langsung, penukar kalor pompa kalor bisa mengalami aliran kurang dan trip. Sumber: ASHRAE (2024), Bab 9.</li>
    <li><em>Low-loss header</em> (pemisah hidraulik) maupun <em>buffer tank</em> memisahkan tekanan pompa primer dan sekunder sehingga keduanya bebas beroperasi optimal.</li>
    <li>Usahakan debit primer sedikit lebih tinggi ($5\%$–$10\%$) dari debit sekunder saat beban penuh agar suhu pasokan tidak tercampur turun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{V}_{\mathrm{prim}}$: debit loop pompa kalor; $\dot{V}_{\mathrm{sek}}$: debit distribusi zona gedung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>buffer tank</em> bila diperlukan pula penyimpanan volume air minimum untuk anti-short-cycling dan dukungan <em>defrost</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit $12{,}0\ \mathrm{kW}$ dengan debit primer $\dot{V}_{\mathrm{prim}} = 34{,}4\ \mathrm{L/menit}$ ($0{,}574\ \mathrm{kg/s}$) yang terhubung ke tiga zona aktif parsial ($20\ \mathrm{L/menit}$) melalui <em>buffer tank</em> tetap mempertahankan debit aman melintasi BPHE ($34{,}4\ \mathrm{L/menit}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Detail pengelasan kolektor header berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran tangki penyangga Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengoperasikan dua pompa seri tanpa pemisah hidraulik sehingga terjadi ketidakseimbangan laju alir dan kebisingan katup.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Desain Pipa, Isolasi Termal, dan Pencegahan Rugi Distribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas kecepatan aliran pipa dan ketebalan isolasi agar energi panas pompa kalor tidak terbuang di lorong teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan aliran air yang terlalu tinggi ($>1{,}5\ \mathrm{m/s}$ pada pipa kecil) memicu rugi tekan besar dan bising erosi. Sumber: McQuiston et al. (2023), Bab 10.</li>
    <li>Pipa air panas dan dingin wajib dilapisi isolasi sel tertutup (<em>elastomeric foam</em>) tahan uap air agar tidak mengembun saat mode pendinginan.</li>
    <li>Rugi panas pipa di ruang tak terkondisi dapat memangkas $3\%$–$8\%$ keluaran sistem bila isolasi terputus di siku atau katup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$v = \dot{V} / A_{\mathrm{in}}$ (m/s); batas nyaman tipikal $0{,}6$–$1{,}2\ \mathrm{m/s}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diameter dalam pipa minimum dari debit desain dan pastikan katup, saringan, serta flensa turut terisolasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: debit $0{,}574\ \mathrm{kg/s}$ ($0{,}000574\ \mathrm{m^3/s}$) pada pipa DN25 berdiameter dalam $27\ \mathrm{mm}$ ($A = 5{,}73 \times 10^{-4}\ \mathrm{m^2}$) menghasilkan kecepatan $v = 1{,}00\ \mathrm{m/s}$ (tepat berada dalam rentang aman).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis korosi galvanik antar pipa logam mengacu standar perpipaan.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan rugi daya pompa Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan segmen katup dan sambungan flensa di luar ruangan tanpa jaket isolasi pelindung cuaca.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Penyetimbangan Hidraulik dan Pencegahan Overflow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan katup penyeimbang statis atau dinamis (PICV) agar seluruh lantai gedung menerima jatah aliran yang adil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa penyeimbangan hidraulik, zona dekat ruang mesin menerima aliran berlebih sementara zona terjauh kekurangan panas. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Katup PICV (<em>Pressure-Independent Control Valve</em>) secara otomatis menahan debit stabil meski tekanan sistem berfluktuasi akibat buka-tutup zona lain.</li>
    <li>Penyetimbangan berbasis suhu balik seragam menaikkan COP pompa kalor karena mencegah <em>short-circuiting</em> air panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PICV: <em>Pressure-Independent Control Valve</em>; $\Delta p_{\mathrm{min}}$: tekanan kerja minimum katup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan penyesuaian debit mulai dari cabang terjauh (<em>index circuit</em>) menuju cabang terdekat sambil memantau $\Delta T_w$ tiap zona.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila cabang dekat menyerap $2\times$ debit desain ($\Delta T_w$ turun menjadi $2{,}5\ \mathrm{K}$) akibat tidak diseimbangkan, suhu air balik ke pompa kalor naik $2{,}5\ \mathrm{K}$ sehingga menurunkan efisiensi kondensor secara langsung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kalibrasi merek katup spesifik mengikuti lembar teknis pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perancangan perpipaan Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menambah kecepatan pompa utama secara paksa demi mengatasi cabang terjauh yang dingin alih-alih menyeimbangkan cabang terdekat.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Strategi Zoning, Penyimpanan Termal, dan Smart Grid Ready</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan inersia termal gedung dan tangki penyimpan untuk menggeser jam operasi pompa kalor ke waktu energi murah atau surya berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gedung terisolasi baik berfungsi sebagai baterai termal alami yang mampu menyerap pemanasan awal (<em>pre-heating</em>) $1$–$2\ \mathrm{K}$ saat listrik surya atap (PLTS) melimpah. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Tangki air panas berinsulasi memungkinkan pengoperasian HPWH pada siang hari ketika suhu udara luar tertinggi dan produksi PLTS memuncak.</li>
    <li>Antarmuka <em>SG-Ready</em> mengatur mode siaga, normal, dorong (<em>boost</em>), atau pemanasan paksa berdasarkan sinyal daya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\mathrm{shift}} = m_{\mathrm{eff}} c_{\mathrm{eff}} \Delta T_{\mathrm{pre}}$ (kWh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser jadwal pemanasan tangki DHW ke rentang pukul $10.00$–$15.00$ untuk memaksimalkan COP udara siang dan pemanfaatan listrik surya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: menaikkan suhu udara luar operasi HPWH dari malam hari ($23^\circ\mathrm{C}$) ke siang hari ($31^\circ\mathrm{C}$) untuk air $60^\circ\mathrm{C}$ meningkatkan $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $9{,}004$ menjadi $11{,}488$ (naik $27{,}6\%$ potensi teoretis).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi inverter baterai listrik lithium maupun skema tarif ekspor-impor PLN.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke analisis aplikasi tropis Indonesia pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan seluruh sistem pemanas air gedung menyala penuh pada jam beban puncak malam hari.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teknologi Pompa Kalor CO₂ (R-744) Transkritis: Termodinamika & Gas Cooler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah prinsip dasar siklus transkritis CO₂ (R-744), profil pendinginan gas superkritis yang cocok dengan pemanasan air bertemperatur glide besar, serta pengendalian tekanan sisi tinggi optimal.</p>

  <details>
  <summary><h3>A. Sifat Unik R-744: Titik Kritis Rendah dan Keamanan A1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas karakteristik termofisika karbon dioksida ($T_{\mathrm{crit}} = 31{,}1^\circ\mathrm{C}$, $P_{\mathrm{crit}} = 7{,}38\ \mathrm{MPa}$) sebagai refrigeran alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CO₂ (R-744) bersifat tidak mudah terbakar, tidak beracun pada konsentrasi rendah (kelas A1), murah, dan memiliki GWP = 1 serta ODP = 0. Sumber: NaReCO2 Handbook (2009), Bab 5.</li>
    <li>Karena suhu kritisnya hanya $31{,}1^\circ\mathrm{C}$, pompa kalor air panas beroperasi di atas tekanan kritis (<em>siklus transkritis</em>) sehingga sisi panas tidak mengalami kondensasi dua fasa melainkan pendinginan gas superkritis.</li>
    <li>Kapasitas volumetrik CO₂ jauh lebih besar daripada refrigeran sintetis sehingga diameter pipa dan kompresor menjadi sangat ringkas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{crit}} = 31{,}1^\circ\mathrm{C}$; $P_{\mathrm{crit}} = 7{,}38\ \mathrm{MPa}$; $GWP = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh komponen sisi tekanan tinggi bersertifikasi kerja transkritis ($10$–$13\ \mathrm{MPa}$) dan tahan terhadap perubahan tekanan mendadak.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada kondisi evaporasi $-10^\circ\mathrm{C}$ ($2{,}65\ \mathrm{MPa}$) menuju sisi tekanan tinggi $10{,}0\ \mathrm{MPa}$, rasio tekanan R-744 adalah $\mathrm{PR} = 3{,}77$ (lebih rendah dibanding R-32 $4{,}79$ pada $-10/45^\circ\mathrm{C}$) meski perbedaan tekanan absolutnya mencapai $7{,}35\ \mathrm{MPa}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Data tabel sifat superkritis rinci merujuk basis data REFPROP/CoolProp.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun dasar untuk aplikasi HPWH CO₂ pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap tekanan tinggi siklus transkritis selalu berpasangan langsung dengan suhu keluaran seperti siklus subkritis konvensional.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Siklus Lorentzen dan Kecocokan Temperatur Glide</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pendinginan gas kontinu dalam <em>gas cooler</em> menyamai profil kenaikan suhu air dari dingin ke sangat panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada refrigeran konvensional, suhu kondensasi datar menciptakan perbedaan suhu (<em>pinch</em>) besar di ujung masuk air dingin sehingga destruksi eksergi tinggi. Sumber: NaReCO2 Handbook (2009), Bab 5.2.</li>
    <li>Pada siklus Lorentzen (CO₂ transkritis), suhu gas turun mulus mengikuti kenaikan suhu air dari $15^\circ\mathrm{C}$ menuju $70^\circ\mathrm{C}$–$90^\circ\mathrm{C}$ dalam penukar kalor aliran berlawanan (<em>counterflow</em>).</li>
    <li>Inilah alasan pompa kalor CO₂ sangat unggul untuk pemanas air sekali lalu (<em>single-pass water heating</em>) bersuhu keluaran tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{lm}} = \frac{T_{\mathrm{out}} - T_{\mathrm{in}}}{\ln(T_{\mathrm{out}}/T_{\mathrm{in}})} - 273{,}15$ (°C): suhu rata-rata termodinamika Lorenz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan suhu rata-rata Lorenz untuk membandingkan siklus CO₂ glide besar secara adil terhadap batas ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pemanasan air dari $15^\circ\mathrm{C}$ ke $70^\circ\mathrm{C}$ memiliki $T_{\mathrm{lm}} = 41{,}70^\circ\mathrm{C}$; terhadap evaporasi $5^\circ\mathrm{C}$, nilai $\mathrm{COP}_{\mathrm{Lorenz},H} = (41{,}70+273{,}15)/(41{,}70-5) = 8{,}579$ (jauh lebih tinggi daripada batas Carnot datar di $70^\circ\mathrm{C}$ sebesar $5{,}279$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi aliran berlawanan <em>gas cooler</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan desain stratifikasi tangki Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan pompa kalor CO₂ dengan air balik sudah panas ($55^\circ\mathrm{C}$) sehingga kehilangan keunggulan <em>temperature glide</em>.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Optimasi Tekanan Sisi Tinggi (High-Side Pressure Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keberadaan tekanan buang optimal yang memaksimalkan COP pada tiap suhu keluar <em>gas cooler</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada daerah superkritis, tekanan dan suhu merupakan dua variabel bebas. Menaikkan tekanan akan menambah kalor buang sekaligus menambah kerja kompresor; terdapat satu titik optimum $P_{\mathrm{opt}}$ yang memaksimalkan COP. Sumber: NaReCO2 Handbook (2009), Bab 5.3.</li>
    <li>Posisi $P_{\mathrm{opt}}$ sangat dipengaruhi oleh suhu CO₂ keluar <em>gas cooler</em> ($T_{\mathrm{gc,out}}$), yang ditentukan oleh suhu air dingin masuk.</li>
    <li>Katup ekspansi elektronik sisi tinggi (<em>back-pressure valve / HPV</em>) mengatur $P_{\mathrm{gc}}$ secara aktif agar selalu mengikuti $P_{\mathrm{opt}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HPV: <em>High Pressure Valve</em>; $T_{\mathrm{gc,out}}$ (°C): suhu CO₂ keluar <em>gas cooler</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan korelasi kontrol tekanan optimum (mis. pendekatan linear pabrikan terhadap $T_{\mathrm{gc,out}}$) untuk menjaga sistem beroperasi pada puncak kurva COP.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: saat $T_{\mathrm{gc,out}}$ naik dari $25^\circ\mathrm{C}$ (air masuk dingin) menjadi $38^\circ\mathrm{C}$ (air masuk hangat), tekanan optimum bergeser dari sekitar $8{,}0$–$8{,}5\ \mathrm{MPa}$ ke $9{,}5$–$10{,}2\ \mathrm{MPa}$; jika tekanan tertahan terlalu rendah, COP jatuh lebih dari $20\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Nilai eksak kurva optimum bergantung pada sifat aktual kompresor dan efisiensi IHX.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan peran EXV Bab 7C dengan kendali spesifik R-744.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengunci tekanan sisi tinggi pada satu angka tetap tanpa menyesuaikan perubahan suhu air masuk musiman.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Internal Heat Exchanger (IHX) dan Ejector Ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas komponen peningkat kinerja untuk menekan rugi ekspansi besar (<em>throttling loss</em>) pada siklus CO₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan tekanan dari $10\ \mathrm{MPa}$ ke $3\ \mathrm{MPa}$ lewat katup ekspansi biasa membuang banyak energi kerja potensial. Sumber: NaReCO2 Handbook (2009), Bab 4.</li>
    <li><em>Internal Heat Exchanger</em> (IHX) menukar kalor dari gas keluar <em>gas cooler</em> ke uap isap kompresor, menurunkan $T_{\mathrm{gc,out}}$ dan menambah kapasitas spesifik meski sedikit menaikkan suhu buang kompresor.</li>
    <li><em>Ejector</em> dua fasa memulihkan sebagian energi ekspansi untuk menaikkan tekanan isap kompresor, berpotensi mendongkrak COP $8\%$–$15\%$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IHX: <em>Internal Heat Exchanger</em>; $\Delta P_{\mathrm{lift,ej}}$ (MPa): kenaikan tekanan akibat ejector.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau batas suhu buang kompresor saat menggunakan IHX agar tidak melebihi batas termal oli pelumas (lazim $130^\circ\mathrm{C}$–$140^\circ\mathrm{C}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada operasi R-744 $-10^\circ\mathrm{C}$/$10{,}0\ \mathrm{MPa}$, suhu buang isentropik sudah mencapai $98{,}0^\circ\mathrm{C}$ (sebelum efisiensi isentropik aktual); penambahan IHX berlebih dapat mendorong suhu buang aktual melampaui $130^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Geometri internal nosel supersonik ejector berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis keandalan sistem CO₂ pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang IHX berukuran terlalu besar pada iklim panas tanpa membatasi suhu buang maksimum kompresor.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Dampak Suhu Air Masuk terhadap Efisiensi Gas Cooler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sensitivitas tajam kinerja CO₂ terhadap suhu air dingin masuk dan larangan percampuran air balik panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem HPWH CO₂, suhu air masuk $15^\circ\mathrm{C}$–$20^\circ\mathrm{C}$ menghasilkan COP puncak karena CO₂ dapat didinginkan di bawah $T_{\mathrm{crit}}$ ($31{,}1^\circ\mathrm{C}$) menuju keadaan cairan rapat. Sumber: NaReCO2 Handbook (2009), Bab 5.4.</li>
    <li>Ketika suhu air masuk naik di atas $35^\circ\mathrm{C}$–$40^\circ\mathrm{C}$ (mis. pada loop sirkulasi gedung tanpa pemisahan stratifikasi), kapasitas spesifik pemanasan turun tajam.</li>
    <li>Oleh karena itu, desain pipa balik sirkulasi gedung harus dipisahkan dari tangki utama dingin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{w,\mathrm{in,gc}}$ (°C): suhu air masuk <em>gas cooler</em>; $\Delta T_{\mathrm{approach}}$ (K): selisih suhu CO₂ keluar terhadap air masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga $\Delta T_{\mathrm{approach}} = T_{\mathrm{gc,out}} - T_{w,\mathrm{in,gc}} \le 3\ \mathrm{K}$ melalui desain aliran berlawanan ramping.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: sistem CO₂ HPWH pada titik A15/W65 dengan air masuk dingin mencapai $\mathrm{COP}_{\mathrm{act}} = 3{,}60$ ($\mathrm{COP}_{\mathrm{Carnot}}=6{,}763$, $\eta_{II}=53{,}2\%$); bila air masuk naik hingga $40^\circ\mathrm{C}$, COP praktis turun di bawah $2{,}50$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada siklus CO₂ transkritis satu tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat menentukan keberhasilan aplikasi CO₂ di iklim tropis (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalurkan pipa resirkulasi air panas $55^\circ\mathrm{C}$ langsung ke dasar tangki tempat hisapan <em>gas cooler</em> CO₂.</li>
  </ul>

  </details>

  <details>
  <summary><h3>F. Batas Desain Keselamatan Tekanan Tinggi R-744</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan standar komponen, pengujian tekanan, dan pencegahan risiko sesak napas akibat kebocoran CO₂ di ruang tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena tekanan kerja CO₂ mencapai $10$–$13\ \mathrm{MPa}$, pipa tembaga biasa tidak memadai; digunakan pipa baja tahan karat atau tembaga paduan besi (CuFe2P/K65) bertekanan tinggi. Sumber: NaReCO2 Handbook (2009), Bab 4.</li>
    <li>Pada kondisi diam saat cuaca panas (<em>standstill pressure</em>), tekanan sistem dapat naik tajam; unit harus dilengkapi unit pendingin bantu kecil atau PRV berkapasitas cukup.</li>
    <li>Meski tak beracun, kebocoran masif CO₂ di ruang mesin bawah tanah berpotensi menggeser oksigen sehingga memerlukan detektor gas CO₂ dan ventilasi darurat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CuFe2P (K65): paduan tembaga berkekuatan tinggi untuk tekanan transkritis; IDLH CO₂: batas konsentrasi bahaya sesak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pengujian tekan hidrostatik/nitrogen sesuai standar bejana tekan dan sediakan katup pelepas ke area terbuka aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada tekanan desain kerja maksimum $12{,}0\ \mathrm{MPa}$, batas uji kekuatan minimum sistem umumnya $1{,}43\times$ hingga $1{,}5\times$ ($17{,}2$–$18{,}0\ \mathrm{MPa}$ sesuai standar keselamatan terkait).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rancangan detail perpipaan mengacu pada EN 378 / ASHRAE 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar pengaman Bab 7E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan pipa tembaga tipis AC konvensional (R-410A) untuk perbaikan saluran tekanan tinggi unit R-744.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 13: Penerapan CO₂ (R-744) Heat Pump Water Heater & Skala Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan prinsip transkritis Bab 12 pada sistem pemanas air domestik (seperti arsitektur EcoCute), hotel, binatu, dan proses pemanasan air suhu tinggi industri.</p>

  <details>
  <summary><h3>A. Arsitektur Single-Pass CO₂ HPWH</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan cara kerja aliran satu kali lewat (<em>single-pass</em>) yang langsung memanaskan air dingin masuk menjadi $65^\circ\mathrm{C}$–$90^\circ\mathrm{C}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari HPWH konvensional yang mensirkulasikan air tangki berulang kali, CO₂ HPWH memanaskan aliran air lambat langsung dari $15^\circ\mathrm{C}$–$25^\circ\mathrm{C}$ menjadi $65^\circ\mathrm{C}$–$90^\circ\mathrm{C}$ dalam satu lintasan. Sumber: NaReCO2 Handbook (2009), Bab 5.4.</li>
    <li>Air panas langsung disimpan di bagian atas tangki berinsulasi sementara lapisan bawah tetap dingin untuk pasokan <em>gas cooler</em> berikutnya.</li>
    <li>Kontrol kecepatan pompa air secara variabel mengunci suhu keluaran agar selalu stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_{\mathrm{sp}} = \frac{\dot{Q}_{\mathrm{gc}}}{c_{p,w}(T_{\mathrm{out}} - T_{\mathrm{in}})}$ (kg/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan bukaan atau putaran pompa secara presisi karena beda suhu air ($\Delta T_w$) sangat lebar ($40$–$60\ \mathrm{K}$) dibanding sistem hidronik biasa ($5\ \mathrm{K}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit CO₂ $15{,}0\ \mathrm{kW_{th}}$ memanaskan air dari $25^\circ\mathrm{C}$ ke $75^\circ\mathrm{C}$ ($\Delta T_w = 50\ \mathrm{K}$) memerlukan debit sangat kecil $\dot{m} = 15{,}0 / (4{,}184 \times 50) = 0{,}0717\ \mathrm{kg/s}$ ($4{,}30\ \mathrm{L/menit}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kontrol elektronika katup air berkecepatan tinggi dibahas pada level konsep.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung keuntungan glide temperatur Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang pompa sirkulasi besar layaknya sistem $\Delta T = 5\ \mathrm{K}$ sehingga air keluar tidak pernah mencapai $65^\circ\mathrm{C}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Produksi Air Panas Suhu Tinggi ($65^\circ\mathrm{C}$–$90^\circ\mathrm{C}$) Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemanfaatan CO₂ HPWH untuk sanitasi pangan, rumah sakit, dan pemanasan awal umpan boiler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refrigeran sintetis standar (R-410A, R-32) umumnya terbatas hingga suhu air $55^\circ\mathrm{C}$–$60^\circ\mathrm{C}$; CO₂ transkritis mudah menembus $70^\circ\mathrm{C}$–$90^\circ\mathrm{C}$ tanpa bantuan pemanas listrik. Sumber: NaReCO2 Handbook (2009), Bab 5.4.</li>
    <li>Pemanfaatan pada proses industri makanan/minuman atau CIP (<em>Clean-In-Place</em>) mampu menggantikan sebagian besar beban uap boiler bahan bakar fosil.</li>
    <li>Kinerja puncak tetap mensyaratkan suhu air masukan dingin atau sumber panas buang industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CIP: <em>Clean-In-Place</em>; $T_{\mathrm{proc}}$ (°C): suhu air panas proses industri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya energi per $\mathrm{kWh_{th}}$ CO₂ HPWH terhadap boiler gas/diesel setempat pada suhu pasokan $75^\circ\mathrm{C}$–$85^\circ\mathrm{C}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pabrik makanan membutuhkan $500\ \mathrm{kWh_{th}/hari}$ air $80^\circ\mathrm{C}$ (dari air kota $25^\circ\mathrm{C}$); pada $\mathrm{COP} = 3{,}40$, CO₂ HPWH hanya mengonsumsi $147{,}1\ \mathrm{kWh_e/hari}$ dibanding pemanas listrik ($510{,}2\ \mathrm{kWh_e/hari}$ pada $\eta=0{,}98$, hemat $71{,}2\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pompa kalor uap di atas $100^\circ\mathrm{C}$.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pemulihan panas limbah Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan CO₂ transkritis pada proses sirkulasi tertutup bersuhu air balik $65^\circ\mathrm{C}$ menuju $75^\circ\mathrm{C}$ (glide sempit).</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Kinerja CO₂ HPWH di Iklim Dingin vs Tropis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan CO₂ pada kondisi musim dingin ekstrem terhadap performa di daerah tropis yang air masuknya hangat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Jepang dan Eropa Utara (air masuk $5^\circ\mathrm{C}$–$15^\circ\mathrm{C}$), CO₂ HPWH mencapai COP unggul dan tetap memproduksi air $65^\circ\mathrm{C}$ hingga udara luar $-15^\circ\mathrm{C}$. Sumber: NaReCO2 Handbook (2009), Bab 5.5.</li>
    <li>Di iklim tropis Indonesia, udara luar hangat ($25^\circ\mathrm{C}$–$32^\circ\mathrm{C}$) menguntungkan evaporator, tetapi suhu air kota masuk lebih tinggi ($26^\circ\mathrm{C}$–$30^\circ\mathrm{C}$) sehingga sedikit mempersempit margin subkritis <em>gas cooler</em>.</li>
    <li>Oleh karena itu, pemilihan antara R-744, R-32, atau R-290 di Indonesia wajib mempertimbangkan target suhu air keluaran ($55^\circ\mathrm{C}$ vs $75^\circ\mathrm{C}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{w,\mathrm{in}}$: suhu air masuk kota; $T_{a,\mathrm{evap}}$: suhu udara luar tropis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R-32/R-290 untuk air panas $50^\circ\mathrm{C}$–$55^\circ\mathrm{C}$ biasa di tropis; gunakan CO₂ transkritis bila target suhu air $\ge 65^\circ\mathrm{C}$–$90^\circ\mathrm{C}$ atau ruang mensyaratkan refrigeran A1 GWP=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada udara tropis $28^\circ\mathrm{C}$ menuju air $60^\circ\mathrm{C}$ ($\mathrm{COP}_{\mathrm{Carnot}}=10{,}411$), HPWH R-32/R-290 umumnya memberi COP sangat kompetitif ($4{,}0$–$4{,}5$) dengan biaya tekanan jauh lebih rendah dibanding sistem transkritis $10\ \mathrm{MPa}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan bersifat umum; uji spesifikasi pabrikan tetap diutamakan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan teknologi Indonesia tropis pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan CO₂ otomatis selalu lebih efisien dari refrigeran lain pada seluruh aplikasi air hangat suhu rendah.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Kebutuhan Perawatan Khusus dan Kesiapan Teknisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi peralatan servis, alat vakum, serta kompetensi keselamatan yang dibutuhkan untuk memelihara pompa kalor CO₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manifold gauge, selang, dan botol pemulihan refrigeran R-410A tidak dapat digunakan pada sisi tekanan tinggi CO₂. Sumber: NaReCO2 Handbook (2009), Bab 4.</li>
    <li>Minyak pelumas PAG (<em>Polyalkylene Glycol</em>) atau POE khusus bersifat sangat higroskopis sehingga prosedur vakum mendalam wajib dipatuhi.</li>
    <li>Pembuangan refrigeran CO₂ berlebih dilakukan secara terkendali di ruang terbuka karena sifatnya aman secara ozon namun dapat menimbulkan bahaya sesak bila terakumulasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PAG/POE: oli pelumas kompresor CO₂; $P_{\mathrm{vakum}}$: target vakum instalasi $\le 500\ \mathrm{mikron}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ketersediaan teknisi bersertifikat tekanan tinggi dan suku cadang katup HPV sebelum memutuskan pengadaan CO₂ di daerah terpencil.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: kenaikan kadar uap air residu dalam sistem akibat vakum tidak tuntas berisiko membentuk es di katup ekspansi serta menurunkan keandalan katup HPV secara drastis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur operasional bengkel spesifik mengikuti standar pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pertimbangan risiko pemeliharaan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengisi sistem CO₂ dari tabung dalam fase gas biasa saat suhu sekitar rendah tanpa memperhatikan risiko pembekuan es kering (<em>dry ice</em>) di bawah titik tripel ($0{,}518\ \mathrm{MPa}$).</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Ringkasan Desain Tangki Penyimpanan untuk CO₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan rasio tinggi-ke-diameter tangki dan strategi anti-pengadukan untuk mempertahankan profil dingin dasar tangki.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tangki penyimpanan ramping vertikal ($H/D \ge 2{,}5$) mempertahankan stratifikasi lebih baik daripada tangki lebar pendek. Sumber: NaReCO2 Handbook (2009), Bab 5.4.</li>
    <li>Pipa penarikan air panas menuju beban diambil dari puncak tangki, sedangkan air dingin masuk menuju <em>gas cooler</em> diambil dari dasar tangki.</li>
    <li>Jika tersedia kebutuhan resirkulasi gedung, gunakan tangki penukar kalor sekunder atau pemanas balik terpisah agar air balik $55^\circ\mathrm{C}$ tidak merusak lapisan bawah tangki utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H/D$: rasio tinggi terhadap diameter tangki vertikal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa volume dingin tersedia pada dasar tangki selama siklus pemulihan agar $T_{w,\mathrm{in,gc}}$ tetap serendah mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: tangki vertikal $1000\ \mathrm{L}$ ($1{,}0\ \mathrm{m^3}$) berdiameter dalam $0{,}80\ \mathrm{m}$ memiliki tinggi kolom air $1{,}99\ \mathrm{m}$ ($H/D = 2{,}49$), mendekati rasio ideal stratifikasi vertikal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Desain ketebalan dinding tangki mengikuti kode bejana tekan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan materi Bab 10C dan Bab 12E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menempatkan pipa pengembalian loop air panas langsung ke lubang bawah tangki utama CO₂.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan Tekno-Ekonomi: Pompa Kalor vs Boiler dan Pemanas Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif biaya energi per kWh termal, kebutuhan daya listrik tersambung, emisi karbon operasional, serta masa pengembalian modal (payback) di antara tiga teknologi pemanas air dan ruang.</p>

  <details>
  <summary><h3>A. Biaya Energi per $\mathrm{kWh_{th}}$: Listrik, LPG/Gas, dan Pompa Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya operasional murni untuk setiap $100\ \mathrm{kWh_{th}}$ energi panas berguna dengan asumsi harga eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanas resistansi listrik memiliki efisiensi mendekati $98\%$, namun membayar harga listrik penuh untuk setiap unit panas. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Boiler gas/LPG memiliki efisiensi termal bersih ($\eta = 85\%$–$92\%$ untuk tipe non-kondensasi) dan bergantung pada nilai kalor bawah (LHV) bahan bakar.</li>
    <li>Pompa kalor membagi biaya listrik dengan $\mathrm{COP}_{\mathrm{sys}}$ sehingga biaya per unit panas turun drastis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi eksplisit ilustrasi Indonesia: tarif listrik Rp 1.700/kWh; LPG Rp 16.000/kg ($\mathrm{LHV}=12{,}8\ \mathrm{kWh/kg}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya$/\mathrm{kWh_{th}}$: Resistansi $= C_e / \eta_{\mathrm{res}}$; Boiler $= (C_{\mathrm{kg}}/\mathrm{LHV}) / \eta_b$; HP $= C_e / \mathrm{COP}_{\mathrm{sys}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi ($100\ \mathrm{kWh_{th}}$): Resistansi ($\eta=0{,}98$) $= 102{,}04\ \mathrm{kWh_e}$ (Rp 173.469); Boiler LPG ($\eta=0{,}88$) $= 8{,}88\ \mathrm{kg}$ (Rp 142.045); Pompa Kalor ($\mathrm{COP}=3{,}8$) $= 26{,}32\ \mathrm{kWh_e}$ (Rp 44.737) — hemat $74{,}2\%$ vs resistansi dan $68{,}5\%$ vs LPG.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Harga energi lokal berubah mengikuti waktu dan golongan pelanggan; gunakan tarif aktual saat analisis proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan payback Bab 14C dan studi hotel Bab 17D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membandingkan harga per kWh listrik dengan harga per kg LPG tanpa membagi nilai kalor dan efisiensi masing-masing alat.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Kebutuhan Daya Tersambung Panel Listrik Gedung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan kapasitas trafo, kabel utama, dan biaya beban tetap listrik akibat pemakaian pompa kalor dibanding pemanas resistansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti pemanas air resistansi besar dengan pompa kalor menurunkan beban arus puncak panel listrik sekitar $65\%$–$75\%$. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pengurangan kapasitas daya ini sering kali menghemat biaya tambah daya listrik PLN atau ruang trafo gedung baru.</li>
    <li>Pemanas cadangan resistansi (bila ada) harus diinterlock agar tidak menyala bersamaan pada beban puncak bangunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$P_{e,\mathrm{peak}} = \dot{Q}_{H,\mathrm{peak}} / \mathrm{COP}_{\mathrm{design}}$ (kW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih daya listrik puncak dan konversikan ke arus fasa-tiga ($I = P / (\sqrt{3} V \cos\phi)$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: sistem pemanas air $40{,}0\ \mathrm{kW_{th}}$ membutuhkan daya listrik $40{,}8\ \mathrm{kW_e}$ bila memakai resistansi ($\eta=0{,}98$), namun hanya $10{,}5\ \mathrm{kW_e}$ bila memakai pompa kalor ($\mathrm{COP}=3{,}80$), menghemat kapasitas panel sebesar $30{,}3\ \mathrm{kW_e}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung faktor daya motor induksi spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perencanaan elektrikal proyek gedung baru.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan pemanas listrik backup diaktifkan penuh tanpa memperhitungkan batas MCB panel utama.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Analisis Payback Sederhana dan Biaya Siklus Hidup (LCC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu pengembalian selisih investasi awal (CAPEX) pompa kalor terhadap pemanas konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meskipun investasi awal pompa kalor lebih tinggi dari pemanas listrik atau boiler kecil, penghematan energi harian yang besar lazim mengembalikan modal dalam $2$–$5\ \mathrm{tahun}$ pada beban komersial tinggi. Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Untuk evaluasi lebih teliti, tambahkan biaya perawatan tahunan, masa pakai kompresor ($10$–$15\ \mathrm{tahun}$), dan nilai waktu uang.</li>
    <li>Beban dengan jam operasi tinggi (hotel, rumah sakit, binatu) memberi payback tercepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{PB} = \Delta \mathrm{CAPEX} / \Delta \mathrm{OPEX}_{\mathrm{tahunan}}$ (tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi harian $E_{\mathrm{day}}$, selisih biaya operasi tahunan $\Delta \mathrm{OPEX}$, lalu bagi selisih harga perangkat $\Delta \mathrm{CAPEX}$ dengannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi (hotel $1000\ \mathrm{L/hari}$, $28^\circ\mathrm{C} \to 60^\circ\mathrm{C}$, $E_{\mathrm{day}}=37{,}19\ \mathrm{kWh_{th}}$): penghematan vs resistansi ($\eta=0{,}98$) terhadap HP ($\mathrm{COP}=4{,}0$) pada Rp 1.700/kWh adalah Rp 48.709/hari (Rp 17.778.774/tahun); dengan $\Delta \mathrm{CAPEX}$ Rp 45.000.000, payback sederhana adalah $2{,}53\ \mathrm{tahun}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan tidak menyertakan bunga pinjaman atau eskalasi tarif.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menilai kelayakan bisnis pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menilai investasi pompa kalor hanya dari harga beli unit awal tanpa menghitung biaya listrik selama $10\ \mathrm{tahun}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perbandingan Emisi Karbon Operasional (Listrik vs Gas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi ambang intensitas emisi listrik agar penggunaan pompa kalor benar-benar menurunkan jejak karbon dibanding boiler gas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan emisi pompa kalor bergantung pada dua faktor: nilai COP musiman dan intensitas emisi karbon jaringan listrik setempat ($\mathrm{EF}_{\mathrm{grid}}$). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Semakin besar porsi pembangkit surya, angin, air, atau panas bumi dalam jaringan listrik, semakin besar pengurangan emisi pompa kalor dibanding boiler fosil.</li>
    <li>Pada jaringan listrik dominan batubara, pompa kalor ber-COP rendah bisa menghasilkan emisi lebih tinggi daripada boiler gas kondensasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{EF}_{\mathrm{th}} = \mathrm{EF}_{\mathrm{grid}} / \mathrm{COP}$ ($\mathrm{g\ CO_2/kWh_{th}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\mathrm{EF}_{\mathrm{th}}$ pompa kalor terhadap $\mathrm{EF}_{\mathrm{gas}}/\eta_{\mathrm{boiler}}$ untuk kondisi jaringan proyek.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi (ilustrasi $\mathrm{EF}_{\mathrm{grid}}=780\ \mathrm{g/kWh_e}$, $\mathrm{EF}_{\mathrm{gas}}=202\ \mathrm{g/kWh_{th}}$): Resistansi $= 795{,}9$, Boiler gas ($\eta=0{,}88$) $= 229{,}5$, HP ($\mathrm{COP}=3{,}8$) $= 205{,}3$, dan HP ($\mathrm{COP}=4{,}5$) $= 173{,}3\ \mathrm{g\ CO_2/kWh_{th}}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung emisi terwujud (<em>embodied carbon</em>) pembuatan unit maupun kebocoran refrigeran.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi keberlanjutan Bab 7D (GWP refrigeran).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengklaim pompa kalor selalu bebas emisi tanpa memperhitungkan bauran energi pembangkit listrik nasional.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Boiler vs Pompa Kalor pada Beban Intermiten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi skenario di mana boiler bahan bakar fosil atau pemanas listrik instan masih lebih praktis secara teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk fasilitas yang hanya butuh air panas $2$–$3\ \mathrm{kali}$ sebulan atau beban puncak singkat ekstrem tanpa ruang tangki, biaya modal pompa kalor tidak terbayar kembali. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pompa kalor juga memiliki batas suhu air keluaran praktis ($55^\circ\mathrm{C}$–$90^\circ\mathrm{C}$ tergantung refrigeran) sehingga uap proses bertekanan tinggi tetap membutuhkan boiler.</li>
    <li>Pemilihan rekayasa yang jujur memadukan kedua teknologi bila beban tahunan sangat timpang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CF: <em>Capacity Factor</em> tahunan pemakaian beban panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau faktor jam pemakaian tahunan; jika di bawah ambang ekonomis proyek, pertahankan pemanas sederhana atau sistem hibrida.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila hotel hanya terisi rata-rata $20\%$ dari kasus Bab 14C (penghematan menjadi Rp 3.555.755/tahun), maka masa pengembalian modal melonjak dari $2{,}53\ \mathrm{tahun}$ menjadi $12{,}66\ \mathrm{tahun}$ (mendekati umur kompresor).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya analisis tekno-ekonomi beban operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan perbandingan sistem konvensional sebelum masuk ke pengujian dan keandalan (Bab 15–16).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memaksakan pemasangan pompa kalor mahal pada vila musiman yang hanya digunakan beberapa akhir pekan dalam setahun.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 15: Instrumentasi, Pengujian Lapangan, dan Audit Kinerja Pompa Kalor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan prosedur pengukuran suhu, debit air, dan daya listrik untuk memverifikasi apakah pompa kalor yang terpasang benar-benar mencapai COP desainnya.</p>

  <details>
  <summary><h3>A. Pengukuran Suhu Air dan Udara Berpresisi Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan penempatan sensor suhu agar bebas dari kesalahan pembacaan akibat konduksi pipa maupun radiasi luar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan pembacaan beda suhu $\Delta T_w$ sebesar $0{,}5\ \mathrm{K}$ pada sistem $\Delta T_w = 5\ \mathrm{K}$ langsung menciptakan galat kapasitas dan COP sebesar $10\%$. Sumber: Stoecker &amp; Jones (1982), Bab 1.</li>
    <li>Sensor suhu air wajib dipasang memakai kantong termal (<em>thermowell</em>) terisi pasta konduktif di tengah aliran, bukan sekadar diikat di luar isolasi pipa.</li>
    <li>Sensor suhu udara luar harus terlindung dari sinar matahari langsung (<em>radiation shield</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\epsilon_{\dot{Q}} \approx \frac{\delta(\Delta T_w)}{\Delta T_w}$: sensitivitas galat kapasitas terhadap galat ukur suhu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pencocokan silang (<em>pair matching</em>) sensor suhu masuk dan keluar dalam wadah air sama sebelum pemasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada sistem $\Delta T_w = 5{,}0\ \mathrm{K}$ ($\dot{Q}_H = 12{,}0\ \mathrm{kW}$), galat bias sensor sebesar $+0{,}5\ \mathrm{K}$ menghasilkan pembacaan semu $\Delta T_w = 5{,}5\ \mathrm{K}$ dan menaikkan estimasi kapasitas menjadi $13{,}20\ \mathrm{kW}$ (galat $+10{,}0\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode kalibrasi metrologi laboratorium bersertifikat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama uji terima lapangan (<em>commissioning</em>) Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengukur suhu pipa PVC atau tembaga dengan termometer inframerah dari kejauhan dan menganggapnya suhu air di dalamnya.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Pengukuran Debit Air dan Daya Listrik Aktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur laju alir volumetrik air dan daya listrik aktif ($\mathrm{kW}$, bukan $\mathrm{kVA}$) untuk perhitungan COP lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alat ukur aliran ultrasonik <em>clamp-on</em> cocok untuk audit tanpa memotong pipa, selama jarak pipa lurus hulu–hilir memenuhi syarat profil aliran ($\ge 10D$ hulu, $5D$ hilir). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Daya listrik wajib diukur dengan wattmeter atau power analyzer yang membaca daya aktif ($P = VI\cos\phi$) termasuk seluruh pompa dan kipas bantu.</li>
    <li>Menggunakan arus saja dikali tegangan tanpa faktor daya akan melebih-lebihkan input daya dan mengecilkan estimasi COP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_H = \dot{V} \rho c_{p,w} (T_{\mathrm{LWT}} - T_{\mathrm{RWT}})$; $P_e = \sqrt{3} V I \cos\phi$ (3 fasa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat data serentak setiap $1$–$5\ \mathrm{menit}$ selama operasi tunak minimal $30\ \mathrm{menit}$ (atau beberapa siklus defrost penuh bila ada).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: unit 3-fasa terukur $V=380\ \mathrm{V}$, $I=5{,}4\ \mathrm{A}$, $\cos\phi=0{,}85$ memiliki daya semu $3{,}55\ \mathrm{kVA}$ namun daya aktif aktual $P_e = 3{,}02\ \mathrm{kW}$; kesalahan memakai daya semu menurunkan COP semu sebesar $15{,}0\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan panel listrik tegangan rendah harus dipatuhi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama data suhu Bab 15A untuk audit energi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung daya listrik dari arus pelat nama maksimum (RLA) kompresor alih-alih daya terukur.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Uji Keseimbangan Energi Sisi Refrigeran vs Sisi Air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi keakuratan pengukuran lapangan melalui pemeriksaan konsistensi antara panas masuk, kerja listrik, dan panas keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih antara keluaran panas terukur di sisi air dan jumlah serapan evaporator + daya kompresor lazim berada di bawah $5\%$–$10\%$ (setelah rugi kulit kompresor). Sumber: Stoecker &amp; Jones (1982), Bab 10.</li>
    <li>Ketimpangan besar menunjukkan adanya sensor suhu meleset, gelembung udara di pipa, atau salah pengaturan diameter pipa pada flowmeter ultrasonik.</li>
    <li>Verifikasi keseimbangan energi mencegah kesimpulan keliru bahwa unit pompa kalor rusak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Residu neraca: $\epsilon_E = \frac{|\dot{Q}_H - (\dot{Q}_L + \dot{W}_{\mathrm{in}})|}{\dot{Q}_H} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terima set data uji bila residu neraca energi $\le 5\%$ pada operasi tunak; ulangi pemeriksaan sensor bila melampaui $10\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila tercatat $\dot{Q}_L = 9{,}0\ \mathrm{kW}$, $\dot{W}_{\mathrm{in}} = 3{,}0\ \mathrm{kW}$, dan $\dot{Q}_H = 11{,}6\ \mathrm{kW}$, residu neraca adalah $|11{,}6 - 12{,}0|/11{,}6 = 3{,}4\%$ (lolos uji validasi, selisih wajar akibat rugi panas kulit).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan transien selama start-up kompresor.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kembali ke neraca energi Bab 1A.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyusun laporan kinerja proyek hanya dari satu bacaan sesaat tanpa pemeriksaan neraca energi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Diagnosis Anomali dari Pembacaan Superheat dan Subcooling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca indikasi kekurangan refrigeran, koil kotor, atau sumbatan aliran dari pasangan nilai <em>superheat</em> dan <em>subcooling</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Superheat</em> sangat tinggi disertai <em>subcooling</em> rendah umumnya menandakan muatan refrigeran kurang atau kebocoran. Sumber: Stoecker &amp; Jones (1982), Bab 14.</li>
    <li><em>Superheat</em> rendah mendekati nol menandakan risiko cairan kembali ke kompresor akibat katup ekspansi macet membuka atau aliran udara evaporator terlalu rendah.</li>
    <li>Tekanan kondensasi tinggi dengan <em>subcooling</em> tinggi sering mengindikasikan kondensor kotor atau pompa air melemah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SH $= T_{\mathrm{suction}} - T_{\mathrm{sat}}(P_{\mathrm{evap}})$; SC $= T_{\mathrm{sat}}(P_{\mathrm{cond}}) - T_{\mathrm{liquid}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan SH/SC terukur terhadap rentang nominal pabrikan (umumnya SH $4$–$7\ \mathrm{K}$, SC $4$–$8\ \mathrm{K}$) sebelum mengambil keputusan pengisian refrigeran.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada tekanan isap R-32 $0{,}583\ \mathrm{MPa}$ ($T_{\mathrm{sat}}=-10^\circ\mathrm{C}$), bila suhu pipa isap terukur $+4^\circ\mathrm{C}$, maka $\mathrm{SH} = 14\ \mathrm{K}$ (terlalu tinggi, indikasi kurang refrigeran atau hambatan aliran di EXV).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti pemeriksaan kebocoran fisik dengan detektor elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung prosedur pemeliharaan keandalan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menambah muatan refrigeran setiap kali melihat tekanan isap rendah tanpa memeriksa kebersihan filter atau laju alir udara/air.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Evaluasi Ketidakpastian Propagasi COP Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rentang ketidakpastian hasil COP berdasarkan toleransi alat ukur suhu, debit, dan daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil audit energi tanpa pernyataan ketidakpastian tidak dapat digunakan untuk klaim garansi performa pabrikan. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Propagasi galat relatif mengikuti akar jumlah kuadrat (RSS) dari galat relatif debit, $\Delta T_w$, dan daya listrik.</li>
    <li>Kenaikan $\Delta T_w$ yang terukur dengan akurat sangat efektif memperkecil ketidakpastian COP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\delta \mathrm{COP}}{\mathrm{COP}} = \sqrt{\left(\frac{\delta \dot{V}}{\dot{V}}\right)^2 + \left(\frac{\delta \Delta T_w}{\Delta T_w}\right)^2 + \left(\frac{\delta P_e}{P_e}\right)^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kontribusi masing-masing sensor; perbaiki sensor dengan kontribusi galat kuadrat terbesar lebih dulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: dengan galat debit $3{,}0\%$, galat $\Delta T_w$ $4{,}0\%$ ($0{,}2\ \mathrm{K}$ pada $5{,}0\ \mathrm{K}$), dan galat wattmeter $1{,}0\%$, ketidakpastian gabungan COP adalah $\sqrt{9+16+1} = 5{,}10\%$ (rentang $4{,}00 \pm 0{,}20$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan variabel galat saling bebas (tidak berkorelasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek verifikasi kuantitatif sebelum masuk ke komisioning Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melaporkan COP lapangan hingga tiga angka di belakang koma padahal sensor suhu saja hanya akurat $\pm 0{,}5\ \mathrm{K}$.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 16: Komisioning, Pemeliharaan, dan Keandalan Operasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun daftar periksa komisioning, jadwal perawatan preventif, deteksi dini gangguan, dan pencegahan kegagalan dini kompresor pada sistem pompa kalor.</p>

  <details>
  <summary><h3>A. Daftar Periksa Komisioning (Commissioning Checklist)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh aspek mekanis, hidraulik, elektrikal, dan kontrol lolos uji sebelum serah terima operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komisioning mencakup pembersihan saringan Y, pengurasan udara (<em>air purging</em>), uji kekencangan vakum refrigeran, verifikasi arah putaran pompa/kipas, dan uji interlock aliran. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pengujian sakelar aliran (<em>flow switch</em>) wajib dilakukan dengan menutup katup uji sementara dan memastikan unit mati aman dalam hitungan detik.</li>
    <li>Rekam seluruh nilai dasar (<em>baseline</em>) tekanan, suhu, dan arus sebagai acuan perawatan tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen <em>baseline</em>: daftar suhu masuk–keluar, $\Delta p$ BPHE, SH, SC, dan arus beban penuh pada kondisi awal bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan unit minimal $2\ \mathrm{jam}$ berturut-turut di mode beban utama sambil memeriksa kebocoran air, getaran pipa, dan pembuangan kondensat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: penurunan laju alir uji di bawah ambang trip (mis. $70\%$ dari nominal $34{,}4\ \mathrm{L/menit}$, yaitu $24{,}1\ \mathrm{L/menit}$) harus memicu penghentian kompresor sebelum suhu permukaan BPHE turun di bawah $2^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji sertifikasi kelistrikan bangunan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti teknik pengukuran Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyerahkan instalasi kepada pemilik gedung hanya dengan menyalakan unit $10\ \mathrm{menit}$ tanpa menguji proteksi aliran.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Perawatan Preventif Koil Udara, Saringan Air, dan Kualitas Fluida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jadwal pembersihan komponen kritis agar COP tidak merosot seiring waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Debu, serangga, dan polusi pada sirip koil luar menaikkan beda suhu evaporator/kondensor sehingga menggerus COP sebesar $10\%$–$25\%$. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Pembersihan koil udara menggunakan semprotan air bertekanan rendah searah sirip (bukan <em>jet washer</em> tekanan tinggi yang menekuk sirip).</li>
    <li>Periksa pH, kekerasan air, dan kondisi antibeku glikol setiap tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval tipikal: koil udara tiap $3$–$6\ \mathrm{bulan}$ (lebih rapat di lingkungan berdebu); saringan air tiap $6\ \mathrm{bulan}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau kenaikan arus kompresor atau kenaikan $\Delta p$ penukar kalor terhadap baseline komisioning sebagai pemicu pembersihan berbasis kondisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: penurunan suhu evaporasi $4\ \mathrm{K}$ akibat koil kotor (dari $7^\circ\mathrm{C}$ ke $3^\circ\mathrm{C}$ pada pasokan $35^\circ\mathrm{C}$) memangkas $\mathrm{COP}_{\mathrm{Carnot},H}$ dari $11{,}005$ menjadi $9{,}630$ (rugi potensi $12{,}5\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan bahan kimia pembersih harus aman bagi lapisan anti-korosi koil.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan saringan Bab 5F.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyemprot koil aluminium dengan cairan pembersih asam keras tanpa dibilas bersih sehingga mempercepat korosi sirip.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Pencegahan Kegagalan Kompresor: Slug, Oli, dan Short-Cycling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi empat penyebab tersering kematian dini kompresor pompa kalor dan pencegahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Liquid slugging</em> (cairan masuk silinder/scroll) terjadi akibat kurangnya akumulator isap, <em>superheat</em> terlalu rendah, atau pemanas karter oli mati saat dingin. Sumber: Stoecker &amp; Jones (1982), Bab 11.</li>
    <li><em>Short-cycling</em> (kompresor hidup-mati $>6$ kali per jam) membuang pelumas dan mempercepat keausan kontaktor serta motor.</li>
    <li>Batas suhu buang berlebih menguraikan oli pelumas dan meninggalkan endapan asam di lilitan motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas start kompresor: ideal $\le 4$–$6$ kali/jam dengan waktu tunda anti-siklus minimal $3$–$5\ \mathrm{menit}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pemanas karter dinyalakan minimal $12\ \mathrm{jam}$ sebelum start perdana pasca pemasangan atau pemadaman panjang di suhu rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: jika tangki penyangga terlalu kecil (mis. hanya $30\ \mathrm{L}$ untuk unit $12{,}0\ \mathrm{kW}$ pada beban parsial $2{,}0\ \mathrm{kW}$ dengan beda mati-hidup $3\ \mathrm{K}$), kapasitas simpan hanya $376{,}6\ \mathrm{kJ}$ sehingga kompresor akan mati setiap $3{,}1\ \mathrm{menit}$ (berbahaya <em>short-cycling</em>).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis metalurgi kerusakan bantalan kompresor di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan pemilihan <em>buffer tank</em> Bab 4C dan kontrol inverter Bab 3C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus waktu tunda <em>anti-short-cycle</em> di pengontrol demi mengejar respons suhu instan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Deteksi Kebocoran Refrigeran dan Dampak Lingkungannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsekuensi teknis penurunan COP dan emisi GRK akibat kebocoran refrigeran kecil jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebocoran kecil $5\%$–$10\%$ per tahun menurunkan efisiensi secara diam-diam dan memicu lonjakan suhu buang kompresor sebelum sistem benar-benar trip tekanan rendah. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Titik rawan kebocoran meliputi sambungan <em>flare</em>, pentil servis (<em>Schrader valve</em>), dan getaran pipa di dekat kompresor.</li>
    <li>Untuk refrigeran mudah terbakar (A2L/A3), pemeriksaan kebocoran dan perbaikan wajib dilakukan dengan detektor tersertifikasi serta pembersihan gas nitrogen kering.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GWP × massa bocor = $\mathrm{kg\ CO_2e}$ emisi langsung tahunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tahan tekanan nitrogen kering minimal $24\ \mathrm{jam}$ pada pipa baru sebelum pengisian refrigeran.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: kebocoran $1{,}0\ \mathrm{kg/tahun}$ R-410A (GWP $\approx 2088$) setara emisi $2\,088\ \mathrm{kg\ CO_2e/tahun}$, dibandingkan kebocoran $1{,}0\ \mathrm{kg/tahun}$ R-32 (GWP $\approx 675$) sebesar $675\ \mathrm{kg\ CO_2e}$ dan R-744 (GWP $= 1$) hanya $1\ \mathrm{kg\ CO_2e}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pemulihan dan pemusnahan refrigeran mengikuti peraturan lingkungan hidup.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi klasifikasi refrigeran Bab 7D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengisi ulang refrigeran setiap tahun tanpa pernah mencari dan menambal titik kebocorannya.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Log Kinerja dan Troubleshooting Terstruktur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur diagnosis cepat ketika pompa kalor tidak mencapai suhu target atau mengalami alarm berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur troubleshooting sistematis selalu dimulai dari sisi beban (aliran air/udara, saringan, katup), berlanjut ke sisi kelistrikan, lalu baru ke sisi refrigeran. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Catatan tren harian (suhu masuk/keluar, arus, jumlah jam operasi, kode alarm) mempercepat identifikasi penyumbatan bertahap.</li>
    <li>Hampir separuh panggilan servis di lapangan berakar pada aliran air/udara terhambat, bukan kerusakan kompresor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur 4 langkah: Beban/Aliran $\to$ Sensor &amp; Kontrol $\to$ Kelistrikan $\to$ Siklus Refrigeran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kode alarm historis dengan parameter baseline komisioning Bab 16A sebelum mengganti komponen mahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: jika suhu air keluar turun di bawah target saat $\Delta T_w$ melonjak dari $5\ \mathrm{K}$ menjadi $10\ \mathrm{K}$, penyebab paling mungkin adalah debit air turun setengah (saringan Y kotor atau pompa macet), bukan kekurangan refrigeran.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Daftar kode galat spesifik merek merujuk manual resmi produsen.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh instrumen diagnosis Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung membongkar rangkaian refrigeran saat akar masalah sebenarnya hanyalah katup isolasi air tertutup sebagian.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 17: Prospek dan Strategi Penerapan Pompa Kalor di Indonesia Tropis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas peluang dan batasan penerapan pompa kalor pada iklim tropis Indonesia—di mana pemanasan ruang tidak diperlukan kecuali di dataran tinggi, namun kebutuhan air panas domestik/komersial dan pemulihan panas pendinginan sangat besar.</p>

  <details>
  <summary><h3>A. Karakteristik Iklim Tropis: Tanpa Musim Beku, Beban Dingin Dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan pemilihan teknologi pompa kalor terhadap suhu udara hangat ($24^\circ\mathrm{C}$–$34^\circ\mathrm{C}$) dan kelembapan tinggi Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di hampir seluruh wilayah Indonesia, tidak ada kebutuhan pemanasan ruang gedung maupun risiko <em>frost/defrost</em> pada koil luar. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Kondisi ini membuat keunggulan GSHP iklim empat musim menjadi tidak ekonomis untuk aplikasi standar, sedangkan ASHP khusus pemanas air (HPWH) dan unit pemulihan panas justru berada pada suhu operasi terbaiknya.</li>
    <li>Kelembapan tinggi dan udara pesisir menuntut perhatian khusus pada lapisan pelindung anti-korosi sirip aluminium.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_a$ Indonesia dataran rendah: rata-rata $26^\circ\mathrm{C}$–$32^\circ\mathrm{C}$; dataran tinggi ($>1200\ \mathrm{mdpl}$): dapat turun ke $10^\circ\mathrm{C}$–$18^\circ\mathrm{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan investasi pompa kalor pada tiga segmen utama: HPWH hunian/komersial, pemulihan panas AC/chiller (4-pipa), dan pemanasan proses industri suhu menengah ($50^\circ\mathrm{C}$–$85^\circ\mathrm{C}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada udara malam tropis $25^\circ\mathrm{C}$ untuk menghasilkan air panas $55^\circ\mathrm{C}$, nilai $\mathrm{COP}_{\mathrm{Carnot},H}$ mencapai $10{,}938$ (hampir dua kali lipat kondisi iklim dingin $-5^\circ\mathrm{C} \to 45^\circ\mathrm{C}$ sebesar $6{,}363$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kebijakan energi bangunan nasional atau insentif pajak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas cakupan awal dengan kondisi lapangan pembaca di Indonesia.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan pedoman ukuran pemanas cadangan (strip heater) iklim dingin Eropa ke instalasi hotel di Jakarta atau Bali.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Peluang Utama: HPWH untuk Hotel, Rumah Sakit, dan Hunian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi potensi substitusi pemanas air listrik dan boiler LPG di sektor akomodasi dan layanan kesehatan tropis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hotel bintang, rumah sakit, asrama, dan pusat kebugaran di Indonesia membutuhkan pasokan air panas stabil sepanjang tahun sambil mengoperasikan pendingin ruangan terus-menerus. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Mengganti pemanas listrik kamar satu per satu (<em>point-of-use</em>) dengan sistem HPWH terpusat berkapasitas besar menurunkan konsumsi energi air panas hingga $70\%$–$75\%$.</li>
    <li>Ruang utilitas atau atap hotel menyediakan aliran udara hangat yang melimpah untuk evaporator HPWH.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hemat listrik: $\approx 1 - (\mathrm{COP}_{\mathrm{res}} / \mathrm{COP}_{\mathrm{HPWH}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan tangki penyimpanan terstratifikasi agar kapasitas HPWH cukup dioperasikan pada jam siang ketika suhu udara luar paling tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: peralihan dari pemanas resistansi ($\eta=0{,}98$) ke HPWH ($\mathrm{COP}=4{,}20$) pada udara $25^\circ\mathrm{C}$ menuju air $55^\circ\mathrm{C}$ memangkas konsumsi listrik sebesar $1 - 0{,}98/4{,}20 = 76{,}7\%$ (dari $102{,}0\ \mathrm{kWh_e}$ menjadi $23{,}8\ \mathrm{kWh_e}$ per $100\ \mathrm{kWh_{th}}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Angka penghematan bergantung pada perawatan rutin dan profil okupansi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan perhitungan Bab 10E dan Bab 14C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan air buangan udara dingin dari HPWH <em>all-in-one</em> mengarah langsung ke selasar tamu tanpa dimanfaatkan atau dibuang keluar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Desuperheater & Pemulihan Panas AC untuk Air Panas Gratis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan panas buang kondensor AC atau chiller di gedung tropis untuk memanaskan air tanpa kerja kompresor tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap AC yang mendinginkan kamar hotel atau ruang server di Indonesia membuang $120\%$–$130\%$ energi listrik ditambah beban dingin ke udara luar sebagai panas buang kondensor. Sumber: Stoecker &amp; Jones (1982), Bab 10.</li>
    <li>Dengan memasang penukar kalor pemulihan panas (<em>desuperheater</em>) atau chiller 4-pipa (Bab 5E), panas buang tersebut langsung digunakan untuk memanaskan air mandi hotel atau air kolam renang.</li>
    <li>Keuntungan ganda: beban kerja kipas kondensor/menara pendingin berkurang sementara air panas diperoleh dengan biaya energi marginal mendekati nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\mathrm{reject}} = \dot{Q}_C + \dot{W}_{\mathrm{comp}}$ (kW): total potensi panas buang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kecocokan waktu (<em>simultaneity</em>) antara jam puncak pendinginan ruang dan jam puncak pemakaian air panas; gunakan tangki penyimpan untuk menjembatani jeda waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: chiller berkapasitas dingin $75{,}0\ \mathrm{kW_{th}}$ ($\dot{W}=25{,}0\ \mathrm{kW_e}$) membuang $100{,}0\ \mathrm{kW_{th}}$ panas kondensor; pemulihan bahkan $35\%$ dari panas tersebut sudah memasok $35{,}0\ \mathrm{kW_{th}}$ air panas (cukup untuk lebih dari $900\ \mathrm{L/jam}$ air $28^\circ\mathrm{C} \to 60^\circ\mathrm{C}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pipa refrigeran khusus modifikasi AC split rumah tangga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 5E dengan iklim tropis.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang <em>desuperheater</em> pada AC yang jam nyalanya sangat singkat sehingga air tangki tidak pernah tercapai suhunya.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Tantangan Pesisir, Kelembapan, dan Pemilihan Material</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi degradasi peralatan akibat korosi garam laut, air tanah berkapur, dan pemeliharaan di luar Jawa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian besar hotel resor tropis terletak di kawasan pesisir dengan udara mengandung garam tinggi yang cepat merusak sirip aluminium polos. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Solusi desain mencakup koil bersirip berlapis epoksi/<em>gold fin</em>, casing baja tahan karat atau berlapis bubuk tahan UV, serta pelapisan papan sirkuit elektronik (<em>conformal coating</em>).</li>
    <li>Di area dengan air tanah berkapur tinggi (<em>hard water</em>), wajib dipasang sistem pelunak air (<em>water softener</em>) sebelum tangki dan penukar kalor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korosi garam (<em>marine grade</em>); TDS (mg/L): total padatan terlarut air umpan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil uji laboratorium kualitas air baku sebelum memilih material penukar kalor (tembaga/SS316/titanium).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: lapisan kerak kapur tipis $1\ \mathrm{mm}$ ($k \approx 1{,}0\ \mathrm{W/(m\cdot K)}$) menambah tahanan termal $0{,}001\ \mathrm{m^2\cdot K/W}$, yang pada fluks $15\ \mathrm{kW/m^2}$ langsung menaikkan beda suhu penukar kalor sebesar $15\ \mathrm{K}$ dan memangkas COP secara tajam.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar uji kabut garam mengikuti norma material pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan kualitas air Bab 5F.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasang unit kondensor standar non-coastal hanya $100\ \mathrm{m}$ dari pantai sehingga koil hancur dalam waktu kurang dari tiga tahun.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Studi Kasus Ringkas: Hotel Pesisir 1000 L/hari + Evaluasi PLTS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mensintesiskan perhitungan beban, pemilihan unit, biaya energi, dan integrasi siang hari dengan panel surya atap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi HPWH dengan PLTS atap di Indonesia menciptakan sinergi ideal: produksi listrik surya puncak pada pukul $10.00$–$15.00$ bertepatan dengan suhu udara luar tertinggi (COP tertinggi). Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Tangki berinsulasi menyimpan energi termal tersebut untuk melayani pemakaian mandi sore dan pagi tanpa membutuhkan baterai listrik mahal.</li>
    <li>Desain harus mencantumkan opsi pemanas cadangan kecil untuk kegagalan darurat atau perawatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas harian $1000\ \mathrm{L/hari}$; $\Delta T = 32\ \mathrm{K}$ ($28^\circ\mathrm{C} \to 60^\circ\mathrm{C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Padankan daya listrik HPWH ($\approx 1{,}25\ \mathrm{kW_e}$ untuk $5{,}0\ \mathrm{kW_{th}}$) terhadap porsi daya surplus PLTS siang hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: hotel dengan $E_{\mathrm{day}} = 37{,}19\ \mathrm{kWh_{th}}$ menggunakan HPWH $5{,}0\ \mathrm{kW_{th}}$ ($\mathrm{COP}=4{,}0$) hanya membutuhkan $9{,}30\ \mathrm{kWh_e/hari}$ (hemat Rp 17,78 juta/tahun terhadap resistansi listrik Rp 1.700/kWh; payback $2{,}53\ \mathrm{tahun}$ pada selisih modal Rp 45 juta).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya contoh perhitungan tekno-ekonomi awal berbasis asumsi eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum penerapan praktis seluruh bab buku untuk konteks lokal Indonesia.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan baterai lithium mahal semata-mata untuk menyimpan listrik pemanas air alih-alih menyimpannya sebagai energi termal dalam tangki air.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Desain, Batas Validitas, dan Langkah Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum alur kerja perancangan sistem pompa kalor dari identifikasi beban hingga komisioning, batas validitas model, serta penunjuk ke buku lanjutan di cabang Konversi Energi dan Termofluida.</p>

  <details>
  <summary><h3>A. Alur Kerja Perancangan End-to-End 7 Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan peta keputusan berurutan dari kebutuhan beban termal hingga verifikasi kinerja lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perancangan pompa kalor yang andal tidak dimulai dari memilih merek, melainkan dari pemetaan profil suhu sumber, suhu beban, dan variasi jam operasi tahunan. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Urutan baku: (1) definisi beban &amp; profil suhu; (2) pemilihan sumber (udara/air/tanah); (3) evaluasi <em>frost/defrost</em> &amp; titik bivalen; (4) pemilihan refrigeran &amp; arsitektur; (5) ukuran tangki/pipa/pompa; (6) tekno-ekonomi; (7) komisioning &amp; audit energi.</li>
    <li>Setiap langkah memiliki verifikasi kuantitatif terhadap satuan SI dan batas keselamatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram alur keputusan teknis berbasis parameter $\Delta T_{\mathrm{lift}}$, beban puncak, dan ketersediaan sumber panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kembali apakah ada asumsi yang dilanggar di setiap peralihan tahap (mis. suhu air balik terlalu tinggi untuk CO₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: proyek air panas hotel $1000\ \mathrm{L/hari}$ ($28 \to 60^\circ\mathrm{C}$) melintasi seluruh 7 langkah menghasilkan unit HPWH udara-ke-air $5{,}0\ \mathrm{kW_{th}}$ ($\mathrm{COP}=4{,}0$), tangki $1000\ \mathrm{L}$, listrik harian $9{,}30\ \mathrm{kWh_e}$, dan payback $2{,}53\ \mathrm{tahun}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Merangkum seluruh cakupan Bab 1–17 tanpa menambah materi baru.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai panduan ringkas proyek bagi insinyur pelaksana.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melompat langsung ke pemesanan kapasitas unit dari katalog tanpa melewati langkah verifikasi profil suhu dan hidraulik.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Matriks Pemilihan Cepat Berdasarkan Aplikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan ringkasan pemetaan aplikasi nyata terhadap arsitektur dan kelas refrigeran yang paling sesuai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang hunian/kantor dengan beban dingin-panas bergantian cocok memakai ASHP udara-ke-udara inverter/VRF (R-32). Sumber: McQuiston et al. (2023), Bab 15.</li>
    <li>Air panas domestik hotel tropis ($50^\circ\mathrm{C}$–$60^\circ\mathrm{C}$) cocok memakai HPWH udara-ke-air (R-32/R-290) atau unit 4-pipa pemulihan panas.</li>
    <li>Air panas proses industri suhu tinggi ($65^\circ\mathrm{C}$–$90^\circ\mathrm{C}$) dengan air masuk dingin sangat cocok memakai CO₂ (R-744) transkritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria dominan: target suhu pasokan $T_H$, glide suhu $\Delta T_w$, suhu sumber $T_L$, dan batas keselamatan ruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks sebagai penyaring awal untuk mempersempit 2–3 kandidat terbaik sebelum menjalankan simulasi energi rinci.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: aplikasi pemanasan air $15^\circ\mathrm{C} \to 75^\circ\mathrm{C}$ memiliki glide lebar $60\ \mathrm{K}$ sehingga memenuhi syarat ideal R-744 transkritis, sedangkan air $28^\circ\mathrm{C} \to 52^\circ\mathrm{C}$ cukup dipenuhi unit R-32/R-290 subkritis bertekanan jauh lebih rendah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi akhir tetap tunduk pada ketersediaan suku cadang dan teknisi lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3–6, Bab 10, Bab 12–13, dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai satu teknologi tunggal sebagai jawaban seragam untuk seluruh rentang suhu dan jenis sumber.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Batas Validitas Model Sederhana dalam Buku Ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan kondisi ketika perhitungan kuasi-tunak dan estimasi Carnot tidak lagi memadai sehingga memerlukan simulasi dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi berbasis $\mathrm{COP}_{\mathrm{Carnot}}$ dan metode bin tiga titik sangat baik untuk studi kelayakan awal, namun tidak menangkap dinamika start-up menit ke menit atau interaksi kontrol PID. Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 11.</li>
    <li>Sistem besar multi-unit (chiller 4-pipa kompleks, jaringan district heating, atau proses industri kontinu) memerlukan simulasi per jam berbasis kurva kinerja penuh pabrikan.</li>
    <li>Uji verifikasi lapangan (Bab 15) selalu menjadi penentu akhir kinerja nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model kuasi-tunak vs simulasi transien berbasis deret waktu tahunan ($8760\ \mathrm{jam}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan tingkat ketelitian simulasi bila nilai proyek besar atau ketika profil beban berubah drastis antar jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: perbedaan antara metode bin sederhana ($\mathrm{SCOP}=3{,}373$ pada Bab 2D) dan operasi nyata di lapangan umumnya berkisar $\pm 5\%$–$12\%$ akibat rugi start-stop, <em>defrost</em>, dan ketidakseimbangan hidraulik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kejujuran rekayasa tentang ketidakpastian model.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan ketidakpastian pengukuran Bab 15E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan estimasi $\eta_{II}$ konstan sebagai angka jaminan kontrak performa hukum.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Kesalahan Desain Paling Mahal dalam Praktik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum daftar singkat kesalahan fatal yang paling sering menyebabkan kegagalan proyek pompa kalor di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan paling umum meliputi: (1) mengabaikan suhu buang dan pembekuan (<em>defrost</em>); (2) memilih debit air terlalu rendah tanpa tangki penyangga; (3) salah mencampur air balik panas pada sistem CO₂; (4) mengabaikan perlindungan korosi pesisir; (5) melewatkan komisioning sensor aliran. Sumber: ASHRAE (2024), Bab 9.</li>
    <li>Setiap kesalahan tersebut dapat dihindari sejak tahap gambar desain dengan biaya nol atau sangat kecil.</li>
    <li>Lakukan tinjauan sejawat (<em>design review</em>) lintas disiplin mekanikal dan elektrikal sebelum pengadaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist tinjauan desain bebas kesalahan kritis pra-pengadaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kelima titik kegagalan tersebut satu per satu sebelum menerbitkan spesifikasi tender peralatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pemasangan saringan Y dan sakelar aliran berbiaya sangat kecil dibanding risiko kerusakan BPHE akibat pembekuan, sementara perlindungan anti-korosi pesisir mencegah penggantian dini koil luar dalam $<3\ \mathrm{tahun}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Merupakan sintesis praktis dari bagian Kesalahan Umum Bab 1–17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan pemeriksaan akhir sebelum pelaksanaan proyek.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memotong komponen pengaman (akumulator, saringan Y, TMV, atau proteksi aliran) demi menekan penawaran harga awal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Peta Lanjutan ke Buku Terkait di Seri Ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca ke buku pendamping untuk pendalaman teori siklus, psikrometri udara lembap, dan pemodelan lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk penurunan dasar COP, entropi, eksergi, dan perbandingan siklus Carnot/absorpsi secara mendalam, lanjutkan ke <strong>Buku 68</strong> (Konversi Energi dan Termofluida). Sumber: Çengel, Boles, &amp; Kanoğlu (2019), Bab 6 &amp; 11.</li>
    <li>Untuk perhitungan kelembapan udara lembap, titik embun, dan diagram psikrometri proses pendinginan-pemanasan udara, rujuk <strong>Buku 53</strong> (Konversi Energi dan Termofluida).</li>
    <li>Untuk analisis perpindahan kalor penukar kalor numerik dan simulasi distribusi suhu transien, rujuk buku konduksi/konveksi numerik pada cabang yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan buku: Buku 53 (Psikrometri) $\leftrightarrow$ Buku 56 (Pompa Kalor) $\leftrightarrow$ Buku 68 (Siklus &amp; COP Dasar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buku ini bersama tabel sifat refrigeran aktual (REFPROP/CoolProp) dan lembar data pabrikan terbaru saat mengerjakan proyek nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: perhitungan psikrometri laju kondensasi uap air di evaporator tropis diselesaikan di Buku 53, lalu hasilnya dimasukkan sebagai beban laten evaporator ke neraca energi Buku 56 ($\dot{Q}_H = \dot{Q}_L + \dot{W}_{\mathrm{in}}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kohesi kurikulum antar-buku tanpa mengulang isi buku lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan rangkaian 18 bab Blueprint Buku 56.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan asumsi tetap dari satu contoh buku tanpa memperbarui data katalog refrigeran terbaru.</li>
  </ul>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>ASHRAE (2024). <em>2024 ASHRAE Handbook : HVAC Systems and Equipment</em> (SI Edition). American Society of Heating, Refrigerating and Air-Conditioning Engineers. ISBN 978-1-955516-84-6.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (ed. ke-9, SI Units). McGraw-Hill Education. ISBN 978-981-315-787-3 (edisi AS: 978-1-260-09268-4).</li>
  <li>McQuiston, F. C., Parker, J. D., Spitler, J. D., &amp; Taherian, H. (2023). <em>Heating, Ventilating, and Air Conditioning: Analysis and Design</em> (ed. ke-7). John Wiley &amp; Sons. ISBN 978-1-119-89414-8.</li>
  <li>NaReCO2 Project / KHLim vzw (2009). <em>CO₂ Refrigeration Systems Overview (NaReCO2 Handbook)</em>. Leonardo da Vinci Project. ISBN 978-90-813467-3-3.</li>
  <li>Stoecker, W. F., &amp; Jones, J. W. (1982). <em>Refrigeration and Air Conditioning</em> (ed. ke-2). McGraw-Hill. ISBN 978-0-07-061619-6.</li>
</ol>
