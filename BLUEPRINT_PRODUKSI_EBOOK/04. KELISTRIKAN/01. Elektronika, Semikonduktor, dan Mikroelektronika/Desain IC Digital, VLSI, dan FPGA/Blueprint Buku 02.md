<h1>Gerbang Logika CMOS: Dari Inverter ke Complex Gates</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas perancangan rangkaian digital berbasis transistor CMOS komplementer (nMOS dan pMOS) pada tingkat gerbang, meliputi model arus-tegangan dan efek saluran pendek, karakteristik statik (VTC, V_M, margin derau) dan dinamik (kapasitansi, R_eff, slew, rantai inverter) inverter CMOS, disipasi daya (dinamis, glitching, hubung singkat, kebocoran statis, PDP/EDP), topologi CMOS statik (NAND, NOR, AOI/OAI, jaringan jembatan, XOR/XNOR, Mirror Adder), aturan sizing dan input ordering, optimasi jalur berbasis Logical Effort dan tunda Elmore, Pass Transistor Logic dan Transmission Gate, keluarga ratioed logic (pseudo-nMOS, DCVSL, CPL/SRPL), logika dinamik dan Domino beserta mitigasi charge sharing, gerbang khusus (tristate, Schmitt trigger, level shifter, ICG, buffer), integritas sinyal dan keandalan (SSN, crosstalk, latch-up, NBTI/HCI, SET), variasi proses dan sudut PVT (Monte Carlo, body biasing, kuantisasi FinFET), tata letak tingkat sel (aturan lambda, stick diagram, jalur Euler, sel standar, AD/PD), serta simulasi SPICE dan karakterisasi NLDM. Buku ini TIDAK membahas aljabar Boolean abstrak dan peta Karnaugh (Buku 01), FSM dan RTL sekuensial (Buku 03), bahasa Verilog/VHDL (Buku 04), sintesis logika dan technology mapping (Buku 05), Static Timing Analysis PrimeTime (Buku 06), arsitektur FPGA (Buku 07), physical design VLSI floorplanning hingga GDSII (Buku 08), maupun proses fabrikasi foundry.</p>

<h2>Daftar Bab Buku 02</h2>

<details>
<summary><h2>Bab 1: Evolusi Teknologi MOS, Struktur Komplementer nMOS-pMOS, dan Prinsip Saklar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada arsitektur komplementer pasangan transistor nMOS dan pMOS sebagai saklar digital ideal maupun resistif serta konvensi pita tegangan logika JEDEC. Proses fabrikasi wafer, fotolitografi, dan implantasi ion di foundry tidak dibahas di sini.</p>

  <details>
  <summary><h3>A. Penemuan Logika CMOS Komplementer dan Perbandingan terhadap NMOS serta TTL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada lahirnya topologi komplementer Wanlass dan Sah (1963) serta alasan dominasi CMOS atas keluarga logika berarus statis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan disipasi daya statis mendekati nol pada rangkaian CMOS komplementer dibandingkan logika beban resistor NMOS maupun transistor bipolar TTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan pasangan komplementer p-channel dan n-channel oleh Wanlass &amp; Sah (1963) untuk memutus jalur arus DC pada kondisi mantap.</li>
    <li>Perbandingan kerapatan integrasi, daya statis per gerbang, dan margin derau antara TTL, NMOS enhancement/depletion-load, dan CMOS.</li>
    <li>Peran simetri pull-up aktif pMOS dan pull-down aktif nMOS dalam menghasilkan ayunan tegangan penuh rail-to-rail (0 hingga VDD).</li>
    <li>Rujukan utama: Wanlass &amp; Sah (1963), IEEE ISSCC Digest, pp. 32–33; Weste &amp; Harris (2011), CMOS VLSI Design (4th ed.), Bab 1 (§1.1–§1.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logika CMOS (Complementary Metal-Oxide-Semiconductor) adalah keluarga rangkaian digital yang menggunakan jaringan pull-up (PUN) berbasis pMOS dan jaringan pull-down (PDN) berbasis nMOS secara saling melengkapi; pada kondisi tunak hanya satu jaringan yang konduktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya statis ideal P_stat = V_DD * I_leak dengan I_leak ~ 0 pada saklar ideal (dibandingkan P_stat = V_DD^2 / (2 * R_L) pada gerbang NMOS beban resistor R_L saat keluaran rendah). Rasio daya dinamis-statis dihitung dari P_total = P_dyn + P_stat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang NAND2 NMOS beban resistor (V_DD = 5 V, R_L = 10 kOhm, duty cycle keluaran LOW 50%) menyerap daya statis rata-rata P_stat = 0,5 * (5^2 / 10.000) = 1,25 mW per gerbang, sehingga 100.000 gerbang memboroskan 125 W; pada CMOS dengan I_leak = 10 nA per gerbang, daya statis total hanya 100.000 * 5 V * 10 nA = 5 mW. Latihan: Hitung penghematan daya statis untuk 50.000 gerbang pada V_DD = 3,3 V jika R_L NMOS = 15 kOhm dan I_leak CMOS = 5 nA.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada perbandingan arsitektur keluarga logika digital tanpa mengulas fisika sambungan p-n bipolar TTL secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan historis dan konseptual sebelum membahas struktur fisik terminal nMOS dan pMOS pada Subbab 1.B serta kurva VTC pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka CMOS tidak mengonsumsi daya sama sekali; pada kenyataannya daya dinamis pensaklaran dan arus bocor subambang pada teknologi nanometer tetap signifikan.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Empat Terminal MOSFET (nMOS dan pMOS) sebagai Elemen Rangkaian</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah fungsi keempat terminal MOSFET (Gate, Drain, Source, Bulk/Body) serta polaritas tegangan pengaktifan nMOS dan pMOS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi terminal Source, Drain, Gate, dan Body pada skema nMOS maupun pMOS berdasarkan arah potensial tertinggi dan terendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri fisik Source dan Drain pada MOSFET planar serta definisi Source berdasarkan pembawa muatan mayoritas (potensial terendah untuk nMOS, tertinggi untuk pMOS).</li>
    <li>Polaritas tegangan ambang enhancement-mode: V_tn &gt; 0 pada nMOS dan V_tp &lt; 0 pada pMOS.</li>
    <li>Aturan koneksi terminal Body/Bulk standar: Body nMOS ke GND (V_SS) dan Body pMOS ke V_DD untuk menjaga bias balik dioda substrat.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Digital Integrated Circuits (2nd ed.), Bab 3 (§3.3.1); Kang, Leblebici, &amp; Kim (2015), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada nMOS, elektron mengalir dari Source ke Drain ketika V_GS &gt; V_tn; pada pMOS, lubang (hole) mengalir dari Source ke Drain ketika V_SG &gt; |V_tp| (atau V_GS &lt; V_tp). Simbol panah pada kaki Source atau Body menunjukkan arah dioda p-n substrat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat inversi kuat (saklar ON): V_GS &gt; V_tn (nMOS) dan V_SG &gt; |V_tp| (pMOS). Syarat non-konduksi dioda badan: V_SB &gt;= 0 (nMOS) dan V_BS &gt;= 0 (pMOS).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sebuah transistor nMOS dengan V_tn = 0,45 V dan terminal kanan terhubung ke 0 V sementara terminal kiri ke 1,2 V dan Gate ke 1,8 V, maka terminal kanan adalah Source (V_S = 0 V), terminal kiri adalah Drain (V_D = 1,2 V), sehingga V_GS = 1,8 V &gt; 0,45 V (ON). Latihan: Tentukan terminal Source, Drain, dan status ON/OFF untuk pMOS dengan V_tp = -0,50 V jika Gate = 0,4 V, terminal atas = 1,8 V, terminal bawah = 1,1 V, dan Body = 1,8 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses implantasi sumur (n-well/p-well) di fabrikasi maupun efek kuantum oksida gerbang ultra-tipis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.A dan menjadi prasyarat langsung untuk model saklar ideal Subbab 1.C serta penurunan persamaan arus pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kaki Source dan Drain bersifat tetap secara permanen pada skema; pada pass transistor (Bab 11), peran Source dan Drain dapat bertukar sesuai tegangan simpul.</p>

  </details>

  <details>
  <summary><h3>C. Model Saklar Ideal vs Model Saklar Resistif (RC) pada Transistor MOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan abstraksi saklar biner ideal dengan model saklar berhambatan seri dan kapasitansi gerbang untuk analisis orde pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan transistor nMOS dan pMOS sebagai saklar terbuka/tertutup ideal serta saklar resistif R_on dengan kapasitor beban C_g untuk estimasi waktu tunda awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saklar ideal: impedansi nol saat ON dan tak terhingga saat OFF, lengkap dengan perilaku degradasi sinyal nMOS melewatkan '1' lemah (V_DD - V_tn) dan pMOS melewatkan '0' lemah (|V_tp|).</li>
    <li>Model saklar resistif tingkat pertama: resistansi kanal efektif R_n dan R_p yang berbanding terbalik dengan rasio aspek W/L.</li>
    <li>Penggabungan kapasitansi masukan gerbang C_g dan kapasitansi difusi C_d untuk analisis transien RC.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), CMOS VLSI Design (4th ed.), Bab 1 (§1.3) &amp; Bab 4 (§4.3.1–§4.3.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model saklar resistif merepresentasikan MOSFET aktif sebagai saklar seri dengan resistor linier efektif R_eff = k_R * (L / W), di mana k_R bergantung pada teknologi proses dan V_DD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Degradasi level pass: V_out,max(nMOS) = V_DD - V_tn; V_out,min(pMOS) = |V_tp|. 2) Resistansi efektif: R_n = R_sq,n * (L/W_n) dan R_p = R_sq,p * (L/W_p) dengan R_p ~ 2 hingga 3 kali R_n untuk ukuran W/L yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada teknologi 180 nm (V_DD = 1,8 V, V_tn = 0,4 V, |V_tp| = 0,45 V), nMOS yang menyalurkan logika '1' ke kapasitor beban hanya mampu mengisi hingga 1,8 - 0,4 = 1,4 V (atau lebih rendah akibat efek tubuh), sedangkan pMOS yang menarik ke '0' berhenti di 0,45 V. Latihan: Jika R_eff sebuah nMOS ukuran minimum (W/L = 2) adalah 6 kOhm dan R_p ~ 2,2 * R_n pada ukuran sama, tentukan lebar W_p agar resistansi pMOS menyamai nMOS tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis transien rinci menggunakan Elmore delay dibahas khusus di Bab 10, bukan di subbab pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Subbab 1.B ke analisis topologi jaringan PUN/PDN di Subbab 1.D dan model RC Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model saklar ideal untuk menghitung waktu tunda propagasi; saklar ideal menghasilkan tunda 0 ps dan menyembunyikan masalah threshold drop.</p>

  </details>

  <details>
  <summary><h3>D. Aturan Topologi Pull-Up dan Pull-Down Komplementer Tanpa Kontensi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan syarat struktural agar gerbang CMOS statik tidak pernah mengalami jalur hubung singkat permanen (V_DD ke GND) maupun simpul keluaran mengambang (Z).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keabsahan topologi gerbang CMOS statik dengan memverifikasi sifat saling eksklusif dan komplementer antara PUN dan PDN.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat bebas kontensi: PUN dan PDN tidak boleh konduktif secara bersamaan pada kombinasi masukan statik mana pun.</li>
    <li>Syarat bebas simpul mengambang: minimal satu jaringan (PUN atau PDN) harus aktif untuk setiap vektor masukan biner.</li>
    <li>Prinsip dualitas graf seri-paralel: koneksi paralel pada nMOS berkorespondensi dengan koneksi seri pada pMOS dan sebaliknya.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Baker (2019), CMOS: Circuit Design, Layout, and Simulation (4th ed.), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi konduksi PUN (F_PUN) dan PDN (F_PDN) memenuhi relasi komplementer F_PUN(X) = NOT(F_PDN(X)) untuk semua vektor masukan X in {0, 1}^n, sehingga Y = NOT(F_PDN(X)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n variabel masukan: F_PDN . F_PUN = 0 (syarat non-kontensi) dan F_PDN + F_PUN = 1 (syarat tidak mengambang). Jumlah transistor pada gerbang CMOS statik standar dengan n literal tak terduplikasi adalah 2n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gerbang NOR2 dengan masukan A, B, PDN terdiri atas dua nMOS paralel (F_PDN = A + B) dan PUN terdiri atas dua pMOS seri (F_PUN = A' . B'). Untuk (A,B) = (0,1), F_PDN = 1 dan F_PUN = 0 (keluaran ditarik ke GND tanpa kontensi). Latihan: Buktikan dengan tabel kebenaran 4 baris bahwa topologi 2 nMOS seri + 2 pMOS paralel memenuhi F_PDN . F_PUN = 0 dan F_PDN + F_PUN = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk logika CMOS statik komplementer; pengecualian terkendali seperti ratioed logic dan tristate dibahas di Bab 12 dan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi Bab 6 (jaringan PUN/PDN umum) dan Bab 7 (gerbang kompleks AOI/OAI).</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan transistor nMOS di sisi V_DD pada jaringan pull-up statik; hal ini mengakibatkan keluaran HIGH terdegradasi sebesar V_tn dan melemahkan margin derau.</p>

  </details>

  <details>
  <summary><h3>E. Standar Level Tegangan Logika CMOS (JEDEC 3,3 V, 1,8 V, hingga Sub-1 V) dan Margin Antarmuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengaitkan pita tegangan gerbang CMOS dengan standar industri JEDEC JESD8C.01 dan JESD8-7A.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kompatibilitas antarmuka logika antar-keluarga tegangan CMOS menggunakan batas V_IH, V_IL, V_OH, dan V_OL standar JEDEC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evolusi standar tegangan catu CMOS: 5 V (TTL/CMOS awal), 3,3 V (LVCMOS JESD8C.01), 1,8 V (JESD8-7A), dan 1,2 V / 1,0 V pada node lanjut.</li>
    <li>Definisi spesifikasi DC standar: V_IH(min) = 0,65*V_DD dan V_IL(max) = 0,35*V_DD pada JESD8-7A (1,8 V +/- 0,15 V).</li>
    <li>Risiko kerusakan oksida gerbang dan arus proteksi dioda ESD ketika menghubungkan keluaran 3,3 V langsung ke masukan 1,8 V tanpa level shifter.</li>
    <li>Rujukan utama: JEDEC Standard JESD8-7A (2006), 1.8 V Power Supply Voltage and Interface Standard; Weste &amp; Harris (2011), Bab 2 (§2.5.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita tegangan antarmuka LVCMOS mendefinisikan daerah terlarang (undefined region) antara V_IL(max) dan V_IH(min) di mana keadaan logika keluaran gerbang penerima tidak dijamin oleh spesifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berdasarkan JEDEC JESD8-7A (rentang normal V_DD = 1,65 V–1,95 V): V_IH(min) = 0,65 * V_DD; V_IL(max) = 0,35 * V_DD; V_OH(min) = V_DD - 0,45 V (pada I_OH = -2 mA); V_OL(max) = 0,45 V (pada I_OL = 2 mA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V_DD = 1,80 V sesuai JESD8-7A, diperoleh V_IH(min) = 0,65 * 1,80 = 1,17 V, V_IL(max) = 0,35 * 1,80 = 0,63 V, V_OH(min) = 1,35 V, dan V_OL(max) = 0,45 V, sehingga margin derau minimum spesifikasi adalah NM_H = 1,35 - 1,17 = 0,18 V dan NM_L = 0,63 - 0,45 = 0,18 V. Latihan: Hitung V_IH(min), V_IL(max), NM_H, dan NM_L pada kondisi V_DD minimum 1,65 V dan periksa apakah keluaran 1,8 V dapat langsung menggerakkan penerima 3,3 V yang menuntut V_IH(min) = 2,0 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rangkaian level shifter antar-domain tegangan dibahas rinci pada Subbab 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi pengait praktis menuju analisis VTC dan margin derau intrinsik CMOS pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sinyal 1,8 V selalu terbaca sebagai '1' oleh gerbang 3,3 V; pada LVCMOS 3,3 V (V_IH(min) = 2,0 V), tegangan 1,8 V berada di zona terlarang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Karakteristik Arus-Tegangan MOSFET dan Efek Saluran Pendek</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada model analitis arus drain MOSFET (Shichman-Hodges dan alpha-power) serta efek non-ideal saluran pendek yang menentukan arus penggerak dan arus bocor gerbang logika CMOS.</p>

  <details>
  <summary><h3>A. Model Kuadratik Shichman-Hodges: Wilayah Cut-Off, Linear (Trioda), dan Saturasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan persamaan arus drain I_D model kanal panjang sebagai dasar analisis tangan rangkaian digital.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan wilayah kerja MOSFET (cut-off, linear, atau saturasi) serta menghitung arus I_D menggunakan parameter proses k'_n, k'_p, W/L, dan V_t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah cut-off (V_GS &lt;= V_tn): arus kanal ideal I_D = 0.</li>
    <li>Wilayah linear/trioda (V_GS &gt; V_tn dan V_DS &lt; V_GS - V_tn): perilaku resistor terkendali tegangan.</li>
    <li>Wilayah saturasi/aktif (V_GS &gt; V_tn dan V_DS &gt;= V_GS - V_tn): arus drain bergantung kuadratik terhadap tegangan overdrive (V_GS - V_tn).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3 (§3.3.2); Kang, Leblebici, &amp; Kim (2015), CMOS Digital Integrated Circuits (4th ed.), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan overdrive (tegangan saturasi efektif) didefinisikan sebagai V_ov = V_GS - V_tn untuk nMOS (dan V_SG - |V_tp| untuk pMOS). Faktor transkonduktansi perangkat adalah beta = k' * (W/L) dengan k' = mu * C_ox.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nMOS: Cut-off (I_D = 0); Linear (I_D = k'_n (W/L) [(V_GS - V_tn)V_DS - 0,5 V_DS^2]); Saturasi (I_D = 0,5 k'_n (W/L) (V_GS - V_tn)^2). Untuk pMOS, substitusi V_GS -&gt; V_SG, V_DS -&gt; V_SD, V_tn -&gt; |V_tp|, dan k'_n -&gt; k'_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui nMOS dengan k'_n = 180 uA/V^2, W/L = 4, V_tn = 0,45 V, V_GS = 1,8 V, dan V_DS = 1,2 V. Karena V_ov = 1,8 - 0,45 = 1,35 V dan V_DS = 1,2 V &lt; 1,35 V, transistor berada di wilayah linear: I_D = 180e-6 * 4 * [1,35*1,2 - 0,5*(1,2^2)] = 720e-6 * (1,62 - 0,72) = 648 uA. Latihan: Hitung ulang I_D jika V_DS dinaikkan menjadi 1,8 V (saturasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan modulasi panjang saluran dan saturasi kecepatan yang dibahas pada Subbab 2.B dan 2.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar matematis langsung untuk penurunan kurva VTC inverter CMOS di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus saturasi saat V_DS kecil (misalnya ketika keluaran inverter hampir mencapai 0 V); pada kondisi V_DS &lt; V_ov wajib menggunakan persamaan linear.</p>

  </details>

  <details>
  <summary><h3>B. Degradasi Mobilitas, Saturasi Kecepatan Pembawa, dan Model Alpha-Power</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penyimpangan perangkat sub-mikron dari hukum kuadratik serta memperkenalkan model alpha-power Sakurai-Newton (1990).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan arus saturasi MOSFET saluran pendek akibat saturasi kecepatan pembawa menggunakan parameter V_Dsat dan indeks alpha-power.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme saturasi kecepatan pembawa (velocity saturation) saat medan listrik lateral melebihi E_c (~1,5–3 V/um untuk elektron di silikon).</li>
    <li>Perubahan ketergantungan arus saturasi dari kuadratik (V_GS - V_t)^2 menjadi hampir linear (V_GS - V_t)^alpha dengan alpha ~ 1,1–1,5.</li>
    <li>Formulasi model alpha-power Sakurai &amp; Newton (1990) dan implikasinya terhadap berkurangnya keunggulan paralelisasi serta perubahan sensitivitas kemiringan masukan.</li>
    <li>Rujukan utama: Sakurai &amp; Newton (1990), IEEE JSSC, Vol. 25, No. 2, pp. 584–594; Weste &amp; Harris (2011), Bab 2 (§2.4.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan jenuh pembawa v_sat (~10^7 cm/s untuk elektron Si) membatasi arus drain maksimum sehingga transistor masuk saturasi pada V_Dsat &lt; V_GS - V_tn.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model batas kecepatan ekstrem: I_Dsat = W * C_ox * v_sat * (V_GS - V_tn - V_Dsat) atau versi unified model Rabaey. Model Sakurai-Newton: I_D = I_D0 * ((V_GS - V_t)/(V_DD - V_t))^alpha untuk wilayah saturasi, dengan alpha = 2 (kanal panjang) hingga alpha ~ 1,2 (saluran pendek).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah nMOS 90 nm (V_DD = 1,2 V, V_tn = 0,35 V) mengikuti model alpha-power dengan alpha = 1,3 dan I_D0 = 600 uA pada V_GS = 1,2 V. Jika V_GS turun ke 0,8 V, maka I_D = 600 uA * ((0,8 - 0,35)/(1,2 - 0,35))^1,3 = 600 * (0,45/0,85)^1,3 = 600 * 0,437 = 262,2 uA (sedangkan model kuadratik alpha=2 memprediksi hanya 168,2 uA). Latihan: Bandingkan rasio penurunan arus jika V_DD diturunkan dari 1,2 V ke 1,0 V antara alpha = 1,3 dan alpha = 2,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan empiris BSIM4 beratus parameter; fokus pada model analitis tingkat rangkaian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa transistor nMOS seri pada gerbang NAND saluran pendek mengalami penalti arus yang lebih ringan daripada prediksi model kuadratik (Bab 6 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum kuadratik murni pada teknologi &lt; 0,25 um; hal ini menaksir terlalu rendah arus pada tegangan menengah dan melebih-lebihkan rasio arus pMOS/nMOS.</p>

  </details>

  <details>
  <summary><h3>C. Modulasi Panjang Saluran (Lambda) dan Efek Tubuh (Body Effect) pada Tumpukan Transistor</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis ketergantungan arus saturasi terhadap V_DS dan kenaikan tegangan ambang V_t ketika V_SB tidak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran tegangan ambang V_t akibat body effect serta pengaruh modulasi panjang saluran lambda terhadap resistansi keluaran transistor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemendekan panjang saluran efektif L_eff seiring kenaikan V_DS melalui parameter modulasi panjang saluran lambda (1/V).</li>
    <li>Persamaan efek tubuh (body effect): kenaikan V_tn ketika V_SB &gt; 0 pada transistor nMOS di posisi atas tumpukan gerbang NAND atau pass transistor.</li>
    <li>Dampak gabungan lambda dan body effect terhadap penurunan arus penggerak dan pergeseran titik trip logika.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3 (§3.3.2); Weste &amp; Harris (2011), Bab 2 (§2.4.2–§2.4.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulasi panjang saluran (CLM) menambah faktor (1 + lambda * V_DS) pada arus saturasi, menghasilkan resistansi keluaran hingga r_o ~ 1/(lambda * I_D). Body effect meningkatkan |V_t| saat Source tidak terhubung ke Body.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) I_Dsat(CLM) = I_Dsat0 * (1 + lambda * V_DS). 2) Body effect nMOS: V_tn = V_t0 + gamma * (sqrt(|2*phi_F| + V_SB) - sqrt(|2*phi_F|)), dengan gamma = koefisien body-effect (V^0.5) dan 2*phi_F ~ 0,6–0,8 V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah nMOS memiliki V_t0 = 0,40 V, gamma = 0,45 V^0,5, dan 2*phi_F = 0,70 V. Jika simpul Source berada pada V_SB = 0,60 V (misalnya transistor atas pada tumpukan atau pass transistor), maka V_tn = 0,40 + 0,45 * (sqrt(1,30) - sqrt(0,70)) = 0,40 + 0,45 * (1,140 - 0,837) = 0,536 V (naik 136 mV). Latihan: Hitung V_tn jika V_SB = 1,2 V dan tentukan tegangan maksimum yang dapat dilewatkan nMOS saat V_G = 1,8 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan substrat seragam; efek reverse short-channel effect (RSCE) pada implantasi halo hanya disebut sebagai catatan koreksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung untuk analisis urutan masukan gerbang NAND (Bab 8.D), charge sharing (Bab 13.D), dan degradasi tegangan pass transistor (Bab 11.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan V_t0 konstan untuk seluruh transistor dalam tumpukan seri; transistor yang jauh dari rel catu mengalami V_SB &gt; 0 sehingga V_t-nya lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Arus Bocor Subambang (Subthreshold Leakage), DIBL, dan Kebocoran Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah mekanisme arus bocor utama pada kondisi OFF yang mendominasi daya statis CMOS modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus bocor subambang menggunakan kemiringan subambang S serta menjelaskan pengaruh DIBL dan gate tunneling terhadap kebocoran statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduksi difusi subambang saat V_GS &lt; V_t dan definisi kemiringan subambang S (mV/dekade, batas termal ln(10)*kT/q ~ 60 mV/dek pada 300 K).</li>
    <li>Drain-Induced Barrier Lowering (DIBL): penurunan V_t efektif akibat tegangan V_DS tinggi pada kanal pendek.</li>
    <li>Arus tunneling oksida gerbang (I_gate) dan arus bocor sambungan p-n balik (GIDL &amp; reverse-bias junction leakage).</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 2 (§2.4.4) &amp; Bab 5 (§5.3.1); Kang, Leblebici, &amp; Kim (2015), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan subambang S adalah kenaikan tegangan V_GS yang dibutuhkan untuk menaikkan arus bocor subambang sebesar satu dekade (faktor 10), tipikal 80–110 mV/dek pada MOSFET planar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_sub = I_0 * exp((V_GS - V_t + eta * V_DS) / (n * V_T)) * (1 - exp(-V_DS / V_T)), dengan V_T = kT/q (~25,85 mV pada 300 K), S = n * V_T * ln(10), dan eta = koefisien DIBL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah nMOS memiliki S = 90 mV/dek dan arus I_sub = 100 nA pada V_t = 0,35 V (V_GS = 0 V). Jika dipilih perangkat High-Vt dengan V_t = 0,53 V (selisih Delta V_t = 180 mV), maka arus bocor turun sebesar 10^(180/90) = 100 kali lipat menjadi 1 nA. Latihan: Hitung faktor kenaikan arus bocor jika suhu naik sehingga S memburuk dan V_t turun 60 mV pada S = 85 mV/dek.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan sistem power management tingkat chip; teknik mitigasi tingkat gerbang dibahas di Bab 5.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kuantitatif untuk perhitungan daya statis gerbang (Bab 5.D) dan kegagalan penyimpanan muatan di logika dinamik (Bab 13.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap I_D = 0 mutlak saat V_GS = 0 V; sifat eksponensial I_sub membuat penurunan V_t kecil sekalipun melipatgandakan daya statis.</p>

  </details>

  <details>
  <summary><h3>E. Ketergantungan Suhu dan Tegangan Ambang terhadap Performa Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengevaluasi bagaimana perubahan suhu sambungan T mempengaruhi mobilitas, V_t, arus ON, dan arus bocor, termasuk fenomena temperature inversion.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi arah perubahan waktu tunda dan arus bocor gerbang CMOS saat suhu operasi meningkat pada berbagai rezim V_DD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan mobilitas pembawa muatan (mu ~ T^-1,5 hingga T^-2) akibat hamburan fonon ketika suhu naik.</li>
    <li>Penurunan besaran |V_t| (-1 hingga -2 mV/K) seiring kenaikan suhu dan dampaknya terhadap kenaikan arus subambang.</li>
    <li>Fenomena temperature inversion pada V_DD rendah: tunda menjadi lebih cepat pada suhu tinggi karena dominasi kenaikan overdrive (V_DD - V_t) atas penurunan mobilitas.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 2 (§2.4.5); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3 (§3.3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperature inversion adalah kondisi pada tegangan suplai rendah (mendekati V_t) di mana kenaikan suhu mempercepat pensaklaran gerbang (kebalikan dari perilaku klasik pada V_DD nominal tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_t(T) = V_t(T_0) - kappa_T * (T - T_0) dengan kappa_T ~ 1,5 mV/K; mu(T) = mu(T_0) * (T / T_0)^(-m) dengan m ~ 1,5. Rasio sensitivitas I_ON bergantung pada turunan d(mu*(V_DD - V_t)^alpha)/dT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu perangkat memiliki V_t(25 C) = 0,40 V, kappa_T = 1,5 mV/K, dan m = 1,5. Pada T = 105 C (Delta T = 80 K), V_t turun menjadi 0,40 - 0,12 = 0,28 V, sementara mobilitas turun (378/298)^(-1,5) = 0,700 kali. Pada V_DD = 1,8 V (alpha = 1,3), faktor arus berubah 0,700 * ((1,8-0,28)/(1,8-0,40))^1,3 = 0,78 kali (lebih lambat). Namun pada V_DD = 0,65 V, faktor menjadi 0,700 * (0,37/0,25)^1,3 = 1,16 kali (lebih cepat). Latihan: Tentukan suhu transisi/perbandingan arus pada V_DD = 0,90 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan termal paket IC maupun analisis thermal runaway tingkat chip.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani fisika perangkat Bab 2 dengan penetapan sudut PVT (slow-hot vs slow-cold) pada Bab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu mengasumsikan kondisi terburuk (worst-case slow) berada pada suhu tertinggi; pada teknologi tegangan ultra-rendah, sudut tercepat/terlambat dapat bertukar antara 125 C dan -40 C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Inverter CMOS Statik: Kurva Transfer Tegangan (VTC) dan Margin Derau</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara mendalam karakteristik DC inverter CMOS sebagai gerbang acuan seluruh keluarga logika statik, meliputi lima wilayah VTC, penentuan titik trip V_M, margin derau, dan implikasi penskalaan tegangan.</p>

  <details>
  <summary><h3>A. Lima Wilayah Operasi pada Kurva Transfer Tegangan (VTC) Inverter CMOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan kondisi kerja nMOS dan pMOS di sepanjang sapuan V_in dari 0 hingga V_DD.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi rezim operasi (cut-off, linear, saturasi) kedua transistor pada kelima segmen kurva V_out vs V_in.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah I (0 &lt;= V_in &lt; V_tn): nMOS cut-off, pMOS linear, V_out = V_DD.</li>
    <li>Wilayah II (V_tn &lt;= V_in &lt; V_M): nMOS saturasi, pMOS linear.</li>
    <li>Wilayah III (sekitar V_in = V_M): kedua transistor berada di saturasi dengan arus puncak V_DD-GND dan penguatan tegangan tertinggi.</li>
    <li>Wilayah IV (V_M &lt; V_in &lt;= V_DD - |V_tp|) dan Wilayah V (V_in &gt; V_DD - |V_tp|): nMOS linear, pMOS saturasi lalu cut-off (V_out = 0).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.2–§5.3); Kang, Leblebici, &amp; Kim (2015), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Voltage Transfer Characteristic (VTC) adalah grafik hubungan tunak V_out sebagai fungsi V_in, yang menunjukkan perilaku regeneratif gerbang digital pada wilayah transisi III.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi batas wilayah: V_DS,n = V_out dan V_SD,p = V_DD - V_out. Wilayah III memenuhi sekaligus V_out &gt;= V_in - V_tn dan V_DD - V_out &gt;= V_DD - V_in - |V_tp|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada inverter dengan V_DD = 1,8 V, V_tn = 0,40 V, |V_tp| = 0,45 V, dan V_M = 0,88 V, ketika V_in = 0,60 V dan V_out = 1,72 V, nMOS memiliki V_ov,n = 0,20 V &lt; V_DS,n = 1,72 V (saturasi), sedangkan pMOS memiliki V_ov,p = 1,20 - 0,45 = 0,75 V &gt; V_SD,p = 0,08 V (linear), sehingga berada di Wilayah II. Latihan: Tentukan wilayah operasi kedua transistor ketika V_in = 1,25 V dan V_out = 0,15 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis di sini bersifat kuasi-statik (DC); efek kapasitansi umpan balik C_gd selama pensaklaran cepat dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung persamaan arus Subbab 2.A dan menjadi fondasi untuk penurunan V_M pada Subbab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira di Wilayah II pMOS berada dalam saturasi karena arus masih kecil; justru pMOS berada di wilayah linear dengan resistansi kanal kecil sehingga V_out dekat dengan V_DD.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Tegangan Ambang Logika (V_M) dan Pengaruh Rasio Beta (beta_n / beta_p)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan rumus eksplisit titik balik V_in = V_out = V_M sebagai fungsi rasio kekuatan nMOS terhadap pMOS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung V_M serta merancang rasio ukuran (W/L)_p / (W/L)_n untuk menempatkan V_M pada nilai target tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyetaraan arus I_Dn(saturasi) = I_Dp(saturasi) pada titik V_in = V_out = V_M.</li>
    <li>Rumus V_M untuk model kuadratik dan modifikasi untuk model saturasi kecepatan (alpha = 1).</li>
    <li>Pergeseran VTC ke kiri (skewed-low / HI-skewed) dan ke kanan (skewed-high) melalui pengaturan rasio beta_n / beta_p.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.3.1); Weste &amp; Harris (2011), Bab 2 (§2.5.1–§2.5.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan ambang logika (switching threshold) V_M adalah titik pada VTC di mana V_in = V_out. Pada kondisi simetris ideal, V_M = V_DD / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model kuadratik: V_M = (V_tn + sqrt(beta_p/beta_n) * (V_DD - |V_tp|)) / (1 + sqrt(beta_p/beta_n)), di mana r = sqrt(beta_p/beta_n) = sqrt((k'_p (W/L)_p) / (k'_n (W/L)_n)). Untuk V_M = V_DD/2 dengan |V_tp| = V_tn, dibutuhkan beta_p = beta_n, yakni (W/L)_p / (W/L)_n = k'_n / k'_p = mu_n / mu_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui V_DD = 1,8 V, V_tn = 0,40 V, |V_tp| = 0,45 V, k'_n = 200 uA/V^2, k'_p = 80 uA/V^2, (W/L)_n = 2, dan (W/L)_p = 4. Maka beta_n = 400 uA/V^2, beta_p = 320 uA/V^2, r = sqrt(320/400) = 0,894. Diperoleh V_M = (0,40 + 0,894*(1,8 - 0,45)) / (1 + 0,894) = (0,40 + 1,207) / 1,894 = 0,848 V. Latihan: Tentukan rasio (W/L)_p / (W/L)_n agar V_M tepat bernilai 0,90 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek modulasi panjang saluran lambda pada perhitungan orde pertama V_M.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dengan konsep beta-ratio effect yang dipakai pada perancangan gerbang skewed dan sizing Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran W_p = W_n lalu berharap V_M = V_DD/2; karena mu_n &gt; mu_p (~2 hingga 2,5 kali), W_p = W_n membuat V_M bergeser di bawah V_DD/2.</p>

  </details>

  <details>
  <summary><h3>C. Penentuan Titik Kritis V_IL, V_IH, V_OL, V_OH, dan Penguatan Tegangan (Gain)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan nilai titik belok kemiringan -1 pada VTC serta penguatan kecil-sinyal di sekitar V_M.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan V_IL dan V_IH dari syarat kemiringan dV_out/dV_in = -1 serta menghitung gain transisi g pada inverter CMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi V_OL = 0 V dan V_OH = V_DD pada inverter CMOS statik tanpa beban DC.</li>
    <li>Penurunan V_IL (nMOS saturasi, pMOS linear) dan V_IH (nMOS linear, pMOS saturasi) dari turunan dV_out/dV_in = -1.</li>
    <li>Model linier sepotong-sepotong (piecewise-linear) VTC menggunakan penguatan g di V_M.</li>
    <li>Rujukan utama: Kang, Leblebici, &amp; Kim (2015), Bab 5; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik V_IL adalah tegangan masukan tertinggi di mana kemiringan VTC mencapai -1 sebelum transisi turun; V_IH adalah tegangan masukan terendah di mana kemiringan VTC kembali mencapai -1 setelah transisi turun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk r = 1 dan V_tn = |V_tp| = V_t: V_IL = (3 V_DD + 2 V_t) / 8 (hampiran kuadratik) dan V_IH = (5 V_DD - 2 V_t) / 8; atau melalui pendekatan linier sepotong dengan bati tegangan tengah g = -(g_mn + g_mp) * (r_on || r_op), sehingga V_IL ~ V_M - V_DD/(2|g|) dan V_IH ~ V_M + V_DD/(2|g|).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter simetris (V_DD = 1,8 V, V_t = 0,40 V, V_M = 0,90 V) memiliki g_mn + g_mp = 1,2 mS dan r_on || r_op = 12 kOhm. Maka gain transisi g = -1,2e-3 * 12e3 = -14,4. Menggunakan hampiran linier V_IL ~ 0,90 - 1,8/(2*14,4) = 0,838 V dan V_IH ~ 0,90 + 0,0625 = 0,963 V. Latihan: Hitung V_IL dan V_IH menggunakan rumus kuadratik eksak untuk beta_n = beta_p.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis titik kritis hanya untuk inverter tunggal; pergeseran V_IL/V_IH akibat struktur asimetris NAND/NOR dibahas di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi perhitungan margin derau pada Subbab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan V_tn langsung sebagai V_IL dan V_DD - |V_tp| sebagai V_IH; nilai V_IL sebenarnya lebih tinggi dari V_tn karena penguatan VTC baru mencapai -1 setelah nMOS cukup konduktif.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Margin Derau Statik (NM_H dan NM_L) serta Sifat Regeneratif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkuantifikasi ketahanan gerbang terhadap derau tegangan DC dan menjelaskan mekanisme pemulihan sinyal pada rantai gerbang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung NM_H dan NM_L serta membuktikan sifat regeneratif rantai inverter CMOS terhadap sinyal masukan yang terdegradasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi NM_L = V_IL - V_OL dan NM_H = V_OH - V_IH.</li>
    <li>Hubungan antara tingginya penguatan |g| di wilayah transisi dengan lebarnya margin derau dan sempitnya zona ketidakpastian.</li>
    <li>Properti regeneratif (signal restoration): rantai gerbang CMOS memulihkan deviasi tegangan di setiap tingkat asalkan sinyal berada dalam margin derau.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 1 (§1.3.2) &amp; Bab 5 (§5.3.2); Weste &amp; Harris (2011), Bab 2 (§2.5.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin derau (Noise Margin) menyatakan amplitudo derau statik maksimum yang dapat ditoleransi pada masukan gerbang tanpa menyebabkan kesalahan interpretasi logika pada gerbang penerima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>NM_L = V_IL - V_OL; NM_H = V_OH - V_IH. Untuk gerbang CMOS statik, V_OL = 0 dan V_OH = V_DD sehingga NM_L = V_IL dan NM_H = V_DD - V_IH. Syarat regeneratif membutuhkan |g| &gt; 1 di sekitar V_M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari Subbab 3.C (V_DD = 1,8 V, V_IL = 0,838 V, V_IH = 0,963 V, V_OL = 0 V, V_OH = 1,8 V), diperoleh NM_L = 0,838 V dan NM_H = 1,8 - 0,963 = 0,837 V. Jika inverter pertama menerima masukan kotor V_in = 0,70 V (&lt; V_IL), keluarannya akan terdorong naik mendekati V_DD dan pada tingkat kedua pulih penuh ke 1,80 V. Latihan: Tentukan NM_L dan NM_H jika ukuran nMOS diperbesar 4 kali lipat sehingga V_M turun menjadi 0,68 V dengan |g| = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Margin derau statik (DC) tidak memperhitungkan durasi pulsa derau; ketahanan terhadap derau transien pulsa sempit (dynamic noise margin) bergantung pada tunda gerbang.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spesifikasi VTC ke spesifikasi antarmuka JEDEC (Subbab 1.E) dan stabilitas gerbang rasio (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira NM_H + NM_L dapat melebihi V_DD; jumlah keduanya selalu V_DD - (V_IH - V_IL) &lt; V_DD karena lebar zona transisi positif.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Penskalaan Tegangan Catu V_DD terhadap VTC dan Operasi Sub-Threshold</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengevaluasi ketajaman VTC saat V_DD diturunkan mendekati V_tn + |V_tp| hingga masuk ke rezim sub-threshold.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas tegangan suplai minimum teoretis V_DD,min agar inverter CMOS tetap bersifat regeneratif (|g| &gt; 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan bentuk VTC saat V_DD diturunkan dari 1,8 V ke 0,6 V hingga 0,2 V.</li>
    <li>Batas tegangan suplai minimum teoretis agar gain |g| &gt; 1 (batas Swanson-Meindl ~ 2 hingga 4 kali kT/q * n).</li>
    <li>Trade-off antara margin derau, variasi proses, dan keandalan operasi ultra-low-voltage (ULV).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.6); Baker (2019), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rezim sub-threshold terjadi ketika V_DD &lt; V_tn + |V_tp| (atau V_DD &lt; max(V_tn, |V_tp|)), di mana transistor tidak pernah masuk inversi kuat saat beralih dan arus kendali berasal dari arus difusi eksponensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gain subambang maksimum inverter simetris (mengabaikan DIBL): |g_max| ~ (1 / n) * (exp(V_DD / (2 * V_T)) - 1), sehingga syarat regenerasi |g_max| &gt; 1 memberikan batas bawah teoretis Swanson–Meindl V_DD,min = 2 * V_T * ln(1 + n) ~ 40–100 mV pada suhu ruang secara ideal (praktis ~250–350 mV karena variasi proses).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 300 K (V_T = 25,85 mV) dan faktor idealitas n = 1,4, batas minimum teoretis V_DD agar |g_max| &gt; 1 adalah 2 * 25,85 * ln(1 + 1,4) ~ 45,3 mV (pada V_DD = 50 mV, |g_max| ~ (1/1,4)*(exp(50/51,7) - 1) ~ 1,16 &gt; 1), namun untuk menjaga NM &gt; 50 mV di seluruh sudut proses biasanya dibutuhkan V_DD &gt;= 0,30 V. Latihan: Hitung estimasi |g_max| subambang pada V_DD = 0,25 V, n = 1,4, dan T = 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan sistem catu daya DVFS tingkat chip; fokus pada perilaku statik inverter.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan arus bocor subambang (Subbab 2.D) dan penskalaan Dennard (Subbab 3.F).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan gerbang CMOS berhenti berfungsi secara fungsional begitu V_DD &lt; V_t; secara prinsip gerbang tetap dapat berfungsi sebagai pengalih logika di sub-threshold asalkan gain &gt; 1, meski jauh lebih lambat.</p>

  </details>

  <details>
  <summary><h3>F. Penskalaan Dennard Klasik vs Batas Non-Scaling V_t pada Teknologi Nanometer</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan skema penskalaan ideal Dennard (1974) dengan realitas era pasca-Dennard di mana V_DD dan V_t tidak lagi dapat diskalakan proporsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor peningkatan kerapatan, kecepatan, dan kerapatan daya pada penskalaan Dennard serta menjelaskan mengapa era tersebut berakhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum penskalaan medan konstan (constant-field scaling) Dennard et al. (1974): dimensi L, W, t_ox dan tegangan V_DD, V_t dibagi faktor S (&gt;1), doping dikali S.</li>
    <li>Hasil ideal Dennard: kerapatan gerbang naik S^2, tunda turun 1/S, daya per gerbang turun 1/S^2, dan kerapatan daya (W/cm^2) tetap konstan.</li>
    <li>Kegagalan penskalaan V_t akibat batas termal kemiringan subambang (~60 mV/dek) yang memaksa V_DD tertahan di ~0,7–1,0 V dan memicu lonjakan kerapatan daya.</li>
    <li>Rujukan utama: Dennard et al. (1974), IEEE JSSC, Vol. 9, No. 5, pp. 256–268; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3 (§3.5) &amp; Bab 5 (§5.6).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan Dennard adalah aturan penskalaan proporsional dengan faktor S &gt; 1 yang mempertahankan besar medan listrik internal perangkat konstan agar keandalan oksida dan perilaku perangkat tetap terjaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penskalaan medan konstan (faktor S): L' = L/S, W' = W/S, t_ox' = t_ox/S, V_DD' = V_DD/S, C' = C/S, f' = S*f, P_dyn' = C' * V_DD'^2 * f' = P_dyn / S^2, dan kerapatan daya (P_dyn' / Area') = (P_dyn/S^2) / (Area/S^2) = konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan faktor penskalaan Dennard S = 1,4 (setara satu generasi teknologi), luas per gerbang menyusut 1/(1,4^2) = 0,51 kali (kerapatan naik ~2x), frekuensi naik 1,4x, dan daya per gerbang turun 0,51x sehingga daya per satuan luas tetap 1x. Namun jika V_DD tidak ikut turun (constant-voltage scaling, V_DD' = V_DD), maka daya per gerbang hanya turun ~1/S atau konstan sementara luas turun S^2, menyebabkan kerapatan daya melonjak S^2 hingga S^3 kali! Latihan: Hitung rasio kerapatan daya jika dimensi diskalakan S = 2 tetapi V_DD hanya turun dari 1,2 V ke 1,0 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dampak penskalaan terhadap karakteristik gerbang logika CMOS; arsitektur multi-core tingkat sistem berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan memotivasi pentingnya analisis tunda (Bab 4) dan manajemen daya (Bab 5) pada gerbang CMOS modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengecilkan ukuran transistor otomatis menurunkan konsumsi daya total chip; tanpa penurunan V_DD sepadan, kepadatan daya justru meningkat tajam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Inverter CMOS Dinamik: Kapasitansi, Model RC, dan Waktu Tunda Propagasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis perilaku transien inverter CMOS untuk menghitung waktu naik, waktu turun, dan waktu tunda propagasi melalui model kapasitansi MOSFET, resistansi efektif, pengaruh input slope, serta perancangan rantai inverter.</p>

  <details>
  <summary><h3>A. Kapasitansi Gerbang, Kapasitansi Difusi, dan Efek Miller pada Inverter CMOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan seluruh komponen kapasitansi parasitik internal dan eksternal yang membentuk beban C_L pada simpul keluaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total kapasitansi beban C_L pada keluaran inverter yang terdiri atas kapasitansi difusi diri, kapasitansi kawat, dan kapasitansi gerbang beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitansi gerbang intrinsik C_g = C_ox * W * L dan kapasitansi tumpang tindih C_gso, C_gdo.</li>
    <li>Efek Miller pada kapasitansi gate-to-drain (C_gd): karena keluaran berayun berlawanan arah dengan masukan (Delta V_out = -V_DD saat Delta V_in = +V_DD), muatan efektif C_gd berlipat ganda menjadi 2 * C_gd.</li>
    <li>Kapasitansi difusi sambungan balik (C_db): komponen pelat bawah (area C_j) dan dinding samping (perimeter C_jsw) dengan faktor koreksi tegangan K_eq.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3 (§3.3.3) &amp; Bab 5 (§5.4.1); Weste &amp; Harris (2011), Bab 4 (§4.3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi beban total C_L pada simpul keluaran gerbang adalah jumlah kapasitansi difusi diri pengemudi (C_self = C_db,n + C_db,p + 2*C_gd,n + 2*C_gd,p), kapasitansi interkoneksi lokal C_w, dan kapasitansi masukan gerbang tujuan C_fanout.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C_L = C_db,n + C_db,p + 2(C_gd,n + C_gd,p) + C_w + sum(C_g,load). Faktor linearisasi sambungan balik: K_eq = (-phi_0^m / ((V_high - V_low)(1-m))) * [(phi_0 - V_high)^(1-m) - (phi_0 - V_low)^(1-m)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter menggerakkan 4 inverter identik (C_g,inv = 3,2 fF per inverter), kawat lokal C_w = 2,0 fF, C_db,total = 2,8 fF, dan C_gd,total = 0,6 fF (efektif Miller 2*0,6 = 1,2 fF). Total beban C_L = 2,8 + 1,2 + 2,0 + 4*3,2 = 18,8 fF. Latihan: Hitung persentase kontribusi kapasitansi diri (parasitik) terhadap C_L jika fan-out dikurangi dari 4 menjadi 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi kapasitansi dari geometri layout 2D/3D terperinci dibahas pada Subbab 17.E dan 18.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen C dalam perhitungan konstanta waktu RC pada Subbab 4.B dan 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor pengali 2 pada C_gd akibat efek Miller saat menghitung beban transien inverter pembalik.</p>

  </details>

  <details>
  <summary><h3>B. Resistansi Efektif R_eff dan Penurunan Waktu Tunda Propagasi (t_pHL, t_pLH)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan metode resistansi ekivalen rata-rata untuk mengonversi persamaan diferensial non-linear pengosongan/pengisian kapasitor menjadi rumus tunda RC sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tunda t_pHL, t_pLH, dan t_pd rata-rata menggunakan model resistansi efektif R_eff dan metode integrasi arus rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi waktu tunda propagasi 50%-ke-50% (t_pHL, t_pLH, t_pd = (t_pHL + t_pLH)/2) serta waktu naik/turun 10%-90% (t_r, t_f).</li>
    <li>Penurunan resistansi efektif R_eff sebagai rata-rata integral V_DS / I_D sepanjang ayunan V_DD hingga V_DD/2.</li>
    <li>Hubungan t_p = 0,69 * R_eff * C_L dan t_r/f ~ 2,2 * R_eff * C_L untuk masukan step ideal.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.4.2); Weste &amp; Harris (2011), Bab 4 (§4.3.1, §4.3.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi efektif R_eff adalah nilai resistor konstan ekivalen yang menghasilkan waktu pengisian/pengosongan dari V_DD ke V_DD/2 yang sama persis dengan kurva I-V MOSFET non-linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_eff = (1 / (V_DD/2)) * integral_{V_DD/2}^{V_DD} (V / I_D(V)) dV ~ (3/4) * (V_DD / I_Dsat) * (1 - (7/9)*lambda*V_DD). Waktu tunda: t_pHL = ln(2) * R_eff,n * C_L ~ 0,69 * R_eff,n * C_L; t_pLH = 0,69 * R_eff,p * C_L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter memiliki R_eff,n = 4,5 kOhm, R_eff,p = 5,2 kOhm, dan C_L = 20 fF. Dengan masukan step ideal, t_pHL = 0,69 * 4.500 * 20e-15 = 62,1 ps, t_pLH = 0,69 * 5.200 * 20e-15 = 71,8 ps, dan t_pd = (62,1 + 71,8)/2 = 66,95 ps, sedangkan waktu turun t_f(90%-10%) ~ 2,2 * 4.500 * 20e-15 = 198 ps. Latihan: Tentukan faktor pengali lebar W_p agar t_pLH menyamai t_pHL = 62,1 ps dengan asumsi R_eff,p berbanding terbalik terhadap W_p (abaikan sedikit kenaikan C_self).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus 0,69 * R_eff * C_L berlaku untuk masukan step ideal; koreksi untuk sinyal ramp lambat dibahas pada Subbab 4.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar metode penjumlahan tunda RC pada Subbab 8.A dan pohon Elmore Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan V_DD / I_Dsat langsung tanpa faktor koreksi (~0,75) sebagai R_eff; saat V_DS tinggi di awal transisi, transistor berada di saturasi sehingga arus rata-rata lebih rendah dari arus linear murni.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Kemiringan Sinyal Masukan (Input Slew) terhadap Waktu Tunda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa waktu naik/turun sinyal masukan (t_in) menambah waktu tunda efektif dan menghasilkan fenomena overshoot awal melalui C_gd.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi penambahan waktu tunda akibat kemiringan sinyal masukan menggunakan model analitis t_p(ramp) dan efek kopling C_gd.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterlambatan saat transistor pengemudi baru mulai aktif ketika V_in melewati V_tn dan pengurangan arus penggerak selama V_in belum mencapai V_DD.</li>
    <li>Formula pendekatan t_p(ramp) = sqrt(t_p(step)^2 + (t_in / 2)^2) atau model linier t_p = t_p0 + eta * t_in.</li>
    <li>Fenomena bootstrap/overshoot awal melalui kapasitansi umpan balik C_gd sebelum transistor pulldown konduktif penuh.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.4.2); Weste &amp; Harris (2011), Bab 4 (§4.6.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input slew (waktu transisi masukan t_in atau tau_in) adalah waktu yang dibutuhkan sinyal masukan untuk berayun antara 10% dan 90% (atau 20%–80%) dari V_DD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hampiran kuadratik: t_pHL(ramp) = sqrt(t_pHL(step)^2 + (t_r,in / 2)^2) untuk t_r,in yang moderat, atau model linier empiris library sel: t_p = c_0 + c_1 * C_L + c_2 * t_in.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tunda masukan-step inverter adalah t_pHL(step) = 40 ps dan sinyal masukan memiliki waktu naik t_r,in = 120 ps, maka dengan hampiran akar kuadrat diperoleh t_pHL(ramp) = sqrt(40^2 + (120/2)^2) = sqrt(1600 + 3600) = 72,1 ps (naik 80% dibanding masukan step!). Latihan: Hitung rasio kenaikan tunda jika t_r,in dipercepat menjadi 30 ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Model NLDM 2D berbasis tabel lookup untuk alat sintesis dan STA dibahas di Subbab 18.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa menjaga slew sinyal seragam pada rantai gerbang (Subbab 4.D) juga menekan daya hubung singkat (Bab 5.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur tunda gerbang di SPICE memakai pulsa masukan ideal dengan rise time 0,1 ps; hal ini menyembunyikan kontribusi slew hingga 30–50% pada jalur nyata.</p>

  </details>

  <details>
  <summary><h3>D. Rantai Inverter (Inverter Chain), Penentuan Jumlah Tingkat, dan Fan-Out Optimal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan solusi analitis untuk menggerakkan beban kapasitif besar C_L menggunakan kaskade N inverter yang diskalakan secara geometris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah tingkat N dan faktor pembesaran u optimal pada rantai inverter untuk meminimalkan total waktu tunda ke beban besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan tunda rantai N inverter: t_total = N * t_p0 * (1 + F^(1/N) / gamma), di mana F = C_L / C_in,1 dan gamma = C_self / C_g.</li>
    <li>Bukti analitis bahwa fan-out per tingkat optimal f* memenuhi persamaan f* = exp(1 + gamma / f*) (hampiran klasik f* = e ~ 2,72 saat gamma = 0; f* ~ 3,6–4 saat gamma ~ 1).</li>
    <li>Trade-off antara kecepatan, luas silikon, dan energi: memilih f = 4 (FO4) sebagai kompromi praktis yang hanya menambah tunda &lt; 5% di atas optimum.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.4.3); Sutherland, Sproull, &amp; Harris (1999), Logical Effort, Bab 1–2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fan-out listrik total F = C_L / C_in,1 adalah rasio antara kapasitansi beban akhir dan kapasitansi masukan inverter tingkat pertama. Metrik FO4 (Fan-Out of 4 inverter delay) adalah tunda satu inverter yang menggerakkan empat inverter identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk N tingkat dengan ukuran naik bertahap faktor f = F^(1/N): t_total = N * t_p0 * (1 + f / gamma) di mana t_p0 = 0,69 * R_eq * C_self adalah tunda intrinsik tanpa beban luar (atau t_total = t_inv * sum(gamma + f_i)). Kondisi optimum d(t_total)/dN = 0 menghasilkan f* = exp(1 + gamma / f*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu inverter masukan kecil (C_in,1 = 5 fF) harus menggerakkan beban bus/pad C_L = 5,12 pF (F = 5120 / 5 = 1024). Dengan aturan praktis FO4 (f = 4), jumlah tingkat optimal adalah N = log_4(1024) = 5 tingkat (ukuran berurutan: 1x, 4x, 16x, 64x, 256x). Jika t_p0 = 15 ps dan gamma = 1, tunda per tingkat = 15 * (1 + 4/1) = 75 ps, total tunda = 5 * 75 = 375 ps (jauh lebih cepat daripada 1 inverter langsung: 15 * (1 + 1024) = 15.375 ps!). Latihan: Bandingkan total tunda untuk F = 1024 jika digunakan N = 4 tingkat (f = 5,66) dan N = 6 tingkat (f = 3,17).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rantai inverter murni; perluasan ke gerbang multi-input dengan cabang (branching) dibahas pada Bab 9 (Logical Effort).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus khusus paling sederhana bagi metode Logical Effort pada Bab 9 dan perancangan buffer beban berat pada Subbab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tepat N = ln(F) tanpa mempertimbangkan kapasitansi parasitik diri (gamma ~ 1); hal itu menghasilkan terlalu banyak tingkat dan justru menambah tunda parasitik serta daya.</p>

  </details>

  <details>
  <summary><h3>E. Osilator Cincin (Ring Oscillator) sebagai Tolok Ukur Frekuensi Teknologi CMOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan prinsip kerja osilator cincin ganjil untuk mengukur FO1/FO4 dan waktu tunda rata-rata gerbang secara eksperimental maupun simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi osilasi ring oscillator N-tingkat serta mengekstrak t_pd gerbang dari periode osilasi yang terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat Barkhausen dan jumlah tingkat ganjil N (3, 5, 7, ..., 101) agar sistem tidak stabil secara DC dan terus berosilasi.</li>
    <li>Hubungan periode osilasi T = 2 * N * t_pd karena setiap tepi sinyal merambat mengelilingi cincin sebanyak dua kali per siklus penuh.</li>
    <li>Penggunaan ring oscillator berbeban (loaded RO) untuk mengisolasi metrik FO4 suatu proses.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 8 (§8.5.1); Baker (2019), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ring oscillator adalah rantai tertutup berjumlah ganjil N inverter identik di mana keluaran tingkat ke-N diumpanbalikkan ke masukan tingkat ke-1, menghasilkan gelombang persegi periodik berfrekuensi f_osc = 1 / (2 * N * t_pd).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_osc = 1 / (2 * N * t_pd), sehingga t_pd = 1 / (2 * N * f_osc). Untuk N = 31 inverter dengan t_pd = 25 ps, T = 62 * 25 ps = 1,55 ns dan f_osc = 645,16 MHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah osilator cincin 101-tingkat berbeban FO4 diukur berosilasi pada frekuensi f_osc = 123,76 MHz. Maka periode T = 1 / 123,76e6 = 8,08 ns, dan tunda FO4 teknologi tersebut adalah t_FO4 = 8,08 ns / (2 * 101) = 40,0 ps. Latihan: Tentukan jumlah tingkat ganjil minimal yang diperlukan jika osilator harus beroperasi di bawah 500 MHz pada proses dengan t_pd = 18 ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PLL atau VCO terkendali tegangan untuk sintesis clock; fokus pada karakterisasi tunda gerbang logika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi alat ukur langsung saat melakukan karakterisasi SPICE pada Subbab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dalam rumus T = 2 * N * t_pd; satu siklus penuh mencakup transisi naik maupun transisi turun mengelilingi seluruh cincin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Disipasi Daya Statis, Dinamis, Hubung Singkat, dan Optimasi Energi-Tunda</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah seluruh komponen konsumsi daya pada gerbang CMOS (pensaklaran kapasitif, glitching, arus hubung singkat, dan kebocoran statis) serta metrik optimasi energi-tunda tingkat gerbang.</p>

  <details>
  <summary><h3>A. Daya Dinamis Pensaklaran Kapasitif dan Faktor Aktivitas (alpha)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan energi per transisi dan daya rata-rata pengisian-pengosongan kapasitansi beban C_L.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi pensaklaran E_sw dan daya dinamis P_dyn dari C_L, V_DD, frekuensi clock f, dan faktor aktivitas probabilistik alpha.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan energi dari catu daya saat mengisi C_L dari 0 ke V_DD: E_supply = C_L * V_DD^2 (setengahnya tersimpan di C_L sebagai 0,5*C_L*V_DD^2 dan setengahnya terdisipasi di pMOS, lalu setengah sisanya terdisipasi di nMOS saat pengosongan).</li>
    <li>Definisi faktor aktivitas alpha_0-&gt;1 untuk transisi keluaran 0-&gt;1 per siklus clock.</li>
    <li>Perhitungan alpha untuk gerbang statik (NAND2, NOR2, XOR2) berdasarkan probabilitas masukan statis p_A, p_B.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.5.1); Weste &amp; Harris (2011), Bab 5 (§5.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor aktivitas alpha_0-&gt;1 adalah probabilitas rata-rata sebuah simpul bertransisi dari 0 ke 1 dalam satu periode clock. Untuk masukan acak merata p(1) = 0,5 pada sinyal tak berkorelasi, alpha_0-&gt;1 = p(0) * p(1) = 0,25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_dyn = alpha_0-&gt;1 * C_L * V_DD^2 * f_clk. Untuk gerbang statik dengan masukan independen: P_1(NAND2) = 1 - p_A * p_B -&gt; alpha_NAND2 = (1 - p_A * p_B) * (p_A * p_B). Jika p_A = p_B = 0,5, maka alpha_NAND2 = (3/4)*(1/4) = 3/16 = 0,1875.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang NAND2 dengan p_A = p_B = 0,5 menggerakkan C_L = 30 fF pada V_DD = 1,2 V dan f_clk = 2 GHz. Faktor aktivitasnya alpha = 3/16 = 0,1875, sehingga P_dyn = 0,1875 * 30e-15 * (1,2^2) * 2e9 = 16,2 uW. Latihan: Hitung faktor aktivitas dan daya dinamis gerbang NOR2 serta XOR2 pada kondisi C_L, V_DD, f_clk, dan p_A = p_B = 0,5 yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan sinyal masukan tak berkorelasi secara spasial maupun temporal; korelasi jalur nyata dievaluasi di simulator gate-level.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen daya utama yang dibandingkan dengan daya hubung singkat (Subbab 5.C) dan daya statis (Subbab 5.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan faktor 0,5 ke dalam rumus P_dyn ketika alpha sudah didefinisikan sebagai probabilitas transisi penuh 0-&gt;1; faktor 0,5 hanya muncul jika menggunakan laju toggle (baik 0-&gt;1 maupun 1-&gt;0).</p>

  </details>

  <details>
  <summary><h3>B. Daya Ekstra Akibat Glitching (Dynamic Hazards) pada Rantai Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana ketidakseimbangan waktu kedatangan sinyal antar-cabang memicu transisi palsu yang memboroskan daya dinamis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber glitch pada jaringan logika multi-tingkat dan meredamnya dengan penyeimbangan jalur atau penataan topologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme terbentuknya glitch ketika jalur masukan sebuah gerbang memiliki perbedaan tunda (skew) melebihi tunda inersia gerbang.</li>
    <li>Perbandingan kerentanan glitch antara pohon seimbang (balanced tree) dan rantai berjenjang (chain) untuk fungsi 4-input.</li>
    <li>Teknik mitigasi tingkat gerbang: penyeimbangan tunda jalur, gate sizing selektif, dan penundaan masukan cepat.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.5.1) &amp; Bab 6 (§6.2.1); Weste &amp; Harris (2011), Bab 5 (§5.2.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glitch adalah transisi pulsa palsu (0-&gt;1-&gt;0 atau 1-&gt;0-&gt;1) pada simpul keluaran sebelum mencapai nilai tunak logisnya akibat kedatangan sinyal masukan yang tidak serentak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontribusi glitching terhadap faktor aktivitas efektif: alpha_eff = alpha_ideal + alpha_glitch, dengan energi terbuang tambahan per glitch penuh ~ C_L * V_DD^2 (atau parsial jika ayunan tidak penuh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang XOR2 dengan masukan A = 0-&gt;1 pada t = 0 ps dan B = 1-&gt;0 pada t = 150 ps (skew 150 ps, tunda gerbang 35 ps) semestinya mempertahankan keluaran Y = 1 konstan, namun sempat bertransisi 1-&gt;0-&gt;1 selama ~150 ps, menambah konsumsi energi 1 * C_L * V_DD^2 per kejadian meski fungsi logisnya tak berubah. Latihan: Bandingkan potensi glitch antara implementasi AND4 berbasis rantai ((A.B).C).D dan pohon seimbang (A.B).(C.D) jika semua masukan berubah serentak.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hazard murni aljabar Boolean sudah dibahas di Buku 01 (Bab 16); di sini fokus pada dampak energi dan penyeimbangan tunda fisik CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan penataan urutan masukan dan sizing jalur di Bab 8 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transisi palsu berdurasi pendek tidak memakan daya; meskipun tidak selalu mencapai V_DD penuh, pengisian-pengosongan parsial pada jaringan ber-fanout besar dapat menyumbang 15–30% total daya dinamis.</p>

  </details>

  <details>
  <summary><h3>C. Daya Hubung Singkat (Short-Circuit Power) dan Model Veendrick</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodelkan arus langsung dari V_DD ke GND ketika kedua transistor nMOS dan pMOS konduktif secara bersamaan selama transisi masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya hubung singkat P_sc menggunakan rumus Veendrick (1984) dan merancang slew agar porsinya tetap di bawah 10% daya dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jendela waktu konduksi simultan: V_tn &lt; V_in &lt; V_DD - |V_tp|.</li>
    <li>Penurunan rumus Veendrick (1984) tanpa beban: P_sc = (beta / 12) * (V_DD - 2*V_t)^3 * tau_in * f_clk.</li>
    <li>Pengaruh beban kapasitif C_L terhadap P_sc: C_L besar membuat V_out lambat berubah sehingga mengurangi V_DS pada salah satu transistor dan menekan P_sc.</li>
    <li>Rujukan utama: Veendrick (1984), IEEE JSSC, Vol. SC-19, No. 4, pp. 468–474; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.5.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya hubung singkat (short-circuit / crowbar power) P_sc adalah disipasi daya akibat arus searah sesaat dari V_DD ke GND melalui pasangan PUN dan PDN yang sama-sama aktif saat V_in melintasi daerah transisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus Veendrick (inverter simetris tanpa beban, V_tn = |V_tp| = V_t, beta_n = beta_p = beta): P_sc = (beta / 12) * (V_DD - 2*V_t)^3 * tau_in * f_clk, dengan tau_in = waktu transisi penuh 0–100%. Syarat desain umum: t_out &gt;= t_in menjaga P_sc &lt; 10% * P_dyn.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter simetris (beta = 400 uA/V^2, V_DD = 1,8 V, V_t = 0,40 V) beroperasi pada f_clk = 500 MHz dengan waktu transisi masukan tau_in = 200 ps. Maka (V_DD - 2*V_t)^3 = (1,0)^3 = 1,0 V^3, dan P_sc = (400e-6 / 12) * 1,0 * 200e-12 * 500e6 = 3,33 uW. Jika tau_in diperlambat 5 kali menjadi 1 ns (sinyal sangat lambat), P_sc melonjak menjadi 16,67 uW. Latihan: Hitung V_DD batas atas di mana P_sc teoritis menjadi nol untuk V_t = 0,40 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Veendrick klasik memakai model kuadratik; koreksi alpha-power untuk saluran pendek cukup dicatat kecenderungannya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pentingnya kontrol input slew (Subbab 4.C) dan menjadi salah satu alasan mengapa V_DD &lt; 2*V_t menghilangkan daya hubung singkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya hubung singkat lebih besar saat beban C_L besar; sebenarnya P_sc paling besar justru saat beban C_L sangat kecil dan sinyal masukan sangat lambat.</p>

  </details>

  <details>
  <summary><h3>D. Daya Bocor Statis, Efek Tumpukan (Stack Effect), dan Strategi Multi-V_t</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas cara menekan arus bocor subambang pada tingkat gerbang melalui efek tumpukan transistor dan pemilihan sel multi-V_t.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi pengurangan arus bocor akibat transistor bertumpuk seri (stack effect) serta menerapkan strategi dual-V_t pada jalur kritis vs non-kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme stack effect: dua transistor seri dalam keadaan OFF menghasilkan simpul tengah V_X &gt; 0 yang menekan V_GS transistor atas menjadi negatif, menurunkan V_DS transistor bawah (mengurangi DIBL), dan menaikkan V_t melalui body effect.</li>
    <li>Penggunaan sel Low-Vt (LVT) hanya pada jalur kritis dan High-Vt (HVT) pada jalur non-kritis.</li>
    <li>Perbandingan arus bocor NAND2 pada kombinasi masukan (0,0), (0,1), (1,0), dan (1,1) sebagai dasar teknik input vector control.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 5 (§5.3.1–§5.3.3); Kang, Leblebici, &amp; Kim (2015), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stack effect adalah penurunan eksponensial arus bocor subambang (tipikal 5–10 kali lipat) ketika dua atau lebih transistor seri sama-sama dalam keadaan OFF dibandingkan satu transistor tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor reduksi stack dua nMOS OFF: I_leak(stack) / I_leak(single) ~ exp(-V_X * (1 + lambda_DIBL) / (n * V_T)) ~ 0,1–0,2, di mana V_X ~ 50–100 mV pada simpul tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gerbang NAND2 (V_DD = 1,2 V), saat A = B = 0 kedua nMOS seri OFF sehingga arus bocor hanya ~1,2 nA (stack effect), sedangkan saat A = 1, B = 0 hanya satu nMOS OFF sehingga arus bocor mencapai ~10 nA; saat A = B = 1, dua pMOS paralel sama-sama OFF sehingga arus bocor sebesar 2 * I_leak,p. Dengan mengganti 80% sel non-kritis dari LVT (I_leak = 50 nA) ke HVT (I_leak = 2 nA), daya statis blok turun dari 100% menjadi 0,2*1 + 0,8*(2/50) = 23,2%. Latihan: Tentukan vektor masukan yang menghasilkan daya bocor terendah untuk gerbang NOR2.</p>

  <h4>Batas Cakupan</h4>
  <p>Power gating tingkat blok dan arsitektur sleep transistor tingkat chip berada di luar cakupan buku tingkat gerbang ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung persamaan subambang dan DIBL dari Subbab 2.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti seluruh sel menjadi HVT tanpa memeriksa slack timing; hal ini dapat memicu pelanggaran waktu tunda pada jalur kritis.</p>

  </details>

  <details>
  <summary><h3>E. Metrik PDP, EDP, dan Kurva Trade-Off Energi-Tunda terhadap V_DD dan Sizing</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan kriteria evaluasi efisiensi energi-kinerja gerbang CMOS serta penentuan titik V_DD optimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Power-Delay Product (PDP) dan Energy-Delay Product (EDP) serta menentukan arah optimasi V_DD dan ukuran gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi PDP = P_avg * t_pd = E_sw (joule) sebagai energi per operasi pensaklaran.</li>
    <li>Definisi EDP = PDP * t_pd = E_sw * t_pd (J.s) untuk menyeimbangkan energi dan kecepatan secara bersamaan.</li>
    <li>Sensitivitas EDP terhadap penskalaan V_DD dan titik minimum energi total (E_total = E_dyn + E_leak) pada tegangan near-threshold.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.5.4); Weste &amp; Harris (2011), Bab 5 (§5.2–§5.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Power-Delay Product (PDP) mengukur energi rata-rata yang dikonsumsi per peristiwa pensaklaran, sedangkan Energy-Delay Product (EDP) memberi bobot setara pada pengurangan energi dan peningkatan kecepatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PDP = alpha * C_L * V_DD^2 (untuk komponen dinamis). EDP = alpha * C_L * V_DD^2 * t_pd, di mana t_pd ~ C_L * V_DD / (V_DD - V_t)^alpha, sehingga EDP ~ V_DD^3 / (V_DD - V_t)^alpha.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang bekerja pada C_L = 20 fF, alpha = 0,25, V_DD = 1,2 V, V_t = 0,35 V, dengan t_pd = 30 ps. Maka PDP = 0,25 * 20e-15 * 1,44 = 7,2 fJ, dan EDP = 7,2e-15 * 30e-12 = 2,16e-25 J.s. Jika V_DD diturunkan ke 0,9 V (alpha_pow = 1,3), t_pd naik menjadi 30 * (0,9/1,2) * ((1,2-0,35)/(0,9-0,35))^1,3 = 39,7 ps (+32%), sementara PDP turun menjadi 4,05 fJ (-44%) dan EDP membaik menjadi 1,61e-25 J.s (-25%). Latihan: Cari nilai V_DD minimum EDP secara analitis untuk model alpha_pow = 2 (hasil klasik V_DD = 3 * V_t).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi hanya pada tingkat gerbang dan jalur logika pendek; arsitektur paralelisme/pipelining tingkat sistem tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menjadi kriteria evaluasi saat membandingkan berbagai gaya logika (Static, PTL, Ratioed, Domino) di Bab 6–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai PDP saja untuk menilai efisiensi; PDP dapat diturunkan terus dengan menurunkan V_DD secara ekstrem hingga rangkaian menjadi sangat lambat dan energi bocor terakumulasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Prinsip Rangkaian Logika CMOS Statik: Jaringan Pull-Up (PUN) dan Pull-Down (PDN)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada sintesis dasar gerbang logika CMOS statik komplementer (NAND, NOR, serta gerbang non-inverting dua tingkat), hukum dualitas PUN/PDN, dan batasan praktis penumpukan transistor seri.</p>

  <details>
  <summary><h3>A. Dualitas Komplementer Jaringan Pull-Up (pMOS) dan Pull-Down (nMOS)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memformalkan konversi aljabar antara ekspresi penentu jalur ke GND (PDN) dan jalur ke V_DD (PUN).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun topologi PUN dan PDN yang saling komplementer untuk fungsi Boolean dasar dengan menjamin tidak ada jalur hubung singkat maupun simpul mengambang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pengaitan operasi logika ke topologi saklar: konjungsi (AND) dipetakan ke hubungan seri, disjungsi (OR) dipetakan ke hubungan paralel.</li>
    <li>Penggunaan teorema De Morgan untuk menurunkan jaringan pMOS (PUN) dari komplemen ekspresi PDN tanpa mengubah polaritas masukan.</li>
    <li>Penghitungan jumlah transistor 2N pada gerbang CMOS statik dengan N literal masukan.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Weste &amp; Harris (2011), Bab 1 (§1.4.2–§1.4.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dualitas komplementer CMOS menyatakan bahwa setiap blok seri di PDN berkorespondensi dengan blok paralel di PUN untuk variabel yang sama (dan sebaliknya), sehingga Y = NOT(F_PDN) terealisasi secara alami dengan 2N transistor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika F_PDN = A . B + C, maka F_PUN = NOT(A . B + C) = (A' + B') . C'. Karena pMOS aktif saat gate bernilai 0 (merealisasikan komplemen variabel), gerbang pMOS menerima A, B secara paralel yang diserikan dengan pMOS bermasukan C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gerbang NAND3 Y = (A.B.C)', PDN memakai 3 nMOS seri (F_PDN = A.B.C) dan PUN memakai 3 pMOS paralel (F_PUN = A'+B'+C'), total 6 transistor. Saat (A,B,C) = (1,1,0), nMOS C mati dan pMOS C menyala sehingga Y = V_DD tanpa kontensi. Latihan: Gambarlah skema transistor dan verifikasi seluruh 8 baris kebenaran untuk gerbang NOR3 Y = (A+B+C)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada jaringan seri-paralel murni; topologi jembatan non-seri-paralel dibahas di Subbab 7.D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip non-kontensi dari Subbab 1.D dan menjadi dasar sintesis AOI/OAI di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik aturan sehingga nMOS diletakkan di PUN atau membiarkan pMOS seri di NOR diberi masukan terbalik; pMOS selalu aktif saat masukan bernilai 0.</p>

  </details>

  <details>
  <summary><h3>B. Sifat Inverting Alami CMOS Statik dan Konstruksi Gerbang Non-Inverting (AND, OR, Buffer)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa satu tingkat gerbang CMOS statik selalu menghasilkan fungsi negatif-unate (inverting) dan cara membangun fungsi positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat inverting satu-tingkat CMOS statik serta merancang gerbang AND, OR, dan Buffer dua tingkat beserta perbandingan tundanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti fisika sifat inverting: menaikkan tegangan masukan selalu menguatkan nMOS (menarik keluaran turun) dan melemahkan pMOS (memutus tarikan naik).</li>
    <li>Konstruksi AND2 = NAND2 + INV (6 transistor) dan OR2 = NOR2 + INV (6 transistor).</li>
    <li>Perbandingan dua-tingkat non-inverting terhadap kompleksitas satu tingkat AOI/OAI yang mampu menghemat 2–4 transistor.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.4.3); Uyemura (2002), Introduction to VLSI Circuits and Systems, Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi inverting (negative-unate) adalah fungsi logika yang keluarannya berubah monoton tidak-naik (1-&gt;0 atau tetap) ketika salah satu variabel masukannya naik dari 0 ke 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah transistor gerbang N-input: NAND_N / NOR_N = 2N; AND_N / OR_N = 2N + 2. Tunda total dua tingkat: t_pd(AND2) = t_pd(NAND2) + t_pd(INV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang AND2 dibangun dari NAND2 (4 transistor) diikuti inverter (2 transistor), total 6 transistor. Jika t_pd(NAND2) = 28 ps dan t_pd(INV) = 18 ps pada beban standar, tunda AND2 menjadi 46 ps. Sebaliknya, jika fungsi AND digabung dengan gerbang berikutnya menjadi NAND-NAND, dua inverter berurutan saling meniadakan dan memangkas 2 transistor serta 18 ps. Latihan: Bandingkan jumlah transistor dan tingkat logika untuk Y = A.B + C.D menggunakan (a) AND2+AND2+OR2 dan (b) NAND2+NAND2+NAND2.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi aljabar Boolean multi-tingkat sudah tuntas di Buku 01 (Bab 13); subbab ini fokus pada biaya transistor fisik dan tingkat CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca pada alasan efisiensi gerbang kompleks AOI/OAI di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membuat gerbang AND2 satu tingkat hanya dengan menukar posisi nMOS ke atas dan pMOS ke bawah; hal ini menghasilkan degradasi ambang V_t di kedua rel.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Struktural Gerbang NAND vs NOR: Asimetri Mobilitas dan Kapasitansi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis keunggulan inheren topologi NAND dibandingkan NOR dalam desain CMOS konvensional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi keunggulan luas, kapasitansi masukan, dan kecepatan gerbang NAND dibanding NOR untuk jumlah masukan N yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada NAND-N, transistor seri berada di PDN (nMOS dengan mobilitas tinggi mu_n) dan transistor paralel berada di PUN (pMOS dengan mobilitas rendah mu_p).</li>
    <li>Pada NOR-N, pMOS yang lambat justru ditumpuk seri di PUN sehingga membutuhkan lebar W_p = N * (mu_n/mu_p) * W_n untuk menyamai resistansi inverter acuan.</li>
    <li>Dampak lebar W_p pada NOR terhadap lonjakan kapasitansi masukan C_in dan kapasitansi difusi internal.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Weste &amp; Harris (2011), Bab 4 (§4.4.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimetri mobilitas mu_n / mu_p (~2 hingga 2,5 pada silikon bulk planar) menyebabkan pMOS membutuhkan lebar kanal lebih besar untuk konduktansi yang setara dengan nMOS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan rasio mobilitas r_mu = mu_n / mu_p = 2 dan lebar unit nMOS = 1, pMOS inverter = 2: Total lebar transistor pada NAND2 (nMOS = 2+2, pMOS = 2+2) adalah 8 unit (C_in = 4/3 C_inv); pada NOR2 (nMOS = 1+1, pMOS = 4+4) total lebar adalah 10 unit (C_in = 5/3 C_inv). Untuk N=4: C_in(NAND4) = 6/3 = 2 C_inv, sedangkan C_in(NOR4) = 9/3 = 3 C_inv.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gerbang 3-input dengan resistansi pull-up dan pull-down setara inverter (1x nMOS, 2x pMOS), NAND3 memerlukan 3 nMOS seri berukuran masing-masing 3x dan 3 pMOS paralel 2x, sehingga setiap input melihat kapasitansi (3+2) = 5 unit (5/3 kali inverter). NOR3 memerlukan 3 nMOS paralel 1x dan 3 pMOS seri berukuran 3*2 = 6x, sehingga setiap input melihat (1+6) = 7 unit (7/3 kali inverter, 40% lebih berat!). Latihan: Hitung total lebar silikon dan kapasitansi per masukan untuk NAND4 dan NOR4 dengan rasio pMOS/nMOS = 2,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk CMOS planar bulk standar; pada teknologi FinFET ber-mobilitas lubang lebih seimbang (strain engineering), selisih r_mu menyempit namun prinsip perbandingan tetap berlaku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan logical effort g_NAND &lt; g_NOR di Bab 9 dan preferensi sintesis berbasis NAND di Buku 05.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang rangkaian besar dengan dominasi gerbang NOR ber-fan-in lebar; hal ini membebani gerbang pengemudi dengan kapasitansi masukan pMOS yang sangat besar.</p>

  </details>

  <details>
  <summary><h3>D. Dampak Penumpukan Seri (Transistor Stacking) dan Batas Fan-In Praktis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa jumlah transistor seri dalam PDN maupun PUN dibatasi secara ketat pada sel standar CMOS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas fan-in praktis (maksimum 3–4 seri) berdasarkan pertumbuhan kuadratik tunda Elmore, efek tubuh, dan luas area.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan tunda tumpukan N transistor seri secara O(N^2) akibat resistansi seri bertingkat dan kapasitansi difusi simpul internal.</li>
    <li>Penurunan tegangan overdrive V_GS - V_tn pada transistor atas di PDN karena kenaikan tegangan simpul internal V_X &gt; 0 serta efek tubuh (gamma).</li>
    <li>Dekomposisi gerbang ber-fan-in besar (mis. NAND8 atau NOR8) menjadi pohon gerbang ber-fan-in 2–4.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Sutherland, Sproull, &amp; Harris (1999), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas fan-in praktis adalah jumlah maksimum masukan seri yang masih ekonomis dan cepat dalam satu gerbang CMOS statik tunggal, lazimnya &lt;= 4 untuk nMOS seri (NAND4) dan &lt;= 2–3 untuk pMOS seri (NOR2/NOR3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda tumpukan N transistor identik berukuran W: t_p ~ 0,69 * R_unit * C_unit * N*(N+1)/2 (pertumbuhan kuadratik!). Jika N = 8 dalam satu gerbang NAND8 berukuran minimum, faktor tunda naik 8*9/2 = 36 kali lipat dibanding inverter tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah fungsi AND8 (8 masukan) jika dibangun dengan 1 gerbang NAND8 (8 nMOS seri) + 1 INV menghasilkan tunda tumpukan ~36 * tau_0 (atau butuh nMOS 8x yang sangat boros area). Jika didekomposisi menjadi pohon NAND4 (2 buah) -&gt; NOR2 -&gt; INV (atau NAND2 -&gt; NOR2 -&gt; NAND2 -&gt; INV), kedalaman tumpukan maksimal hanya 2–4 transistor dan tunda turun lebih dari 50%. Latihan: Rancang topologi pohon terbaik untuk fungsi NAND6 dengan batas maksimal 3 transistor seri per tingkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pohon gerbang optimal memakai metode Logical Effort dibahas lengkap di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efek tubuh (Subbab 2.C) dengan teknik dekomposisi fan-in dan Elmore delay (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat gerbang NOR5 atau NAND8 satu tingkat di dalam library sel standar; kecuali untuk logika lambat berdaya ultra-rendah, tumpukan &gt; 4 merusak slew dan tunda.</p>

  </details>

  <details>
  <summary><h3>E. Pergeseran Titik Trip (V_M) dan Asimetri Margin Derau pada Gerbang Multi-Masukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis bagaimana VTC gerbang NAND dan NOR bergeser bergantung pada berapa banyak masukan yang beralih secara serentak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi pergeseran V_M dan margin derau pada gerbang NAND2 dan NOR2 antara skenario transisi satu masukan vs seluruh masukan serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan konduktansi efektif ketika hanya 1 pMOS aktif dibanding 2 pMOS paralel aktif bersamaan pada NAND2.</li>
    <li>Perubahan VTC NAND2 untuk kasus: A=B (bersamaan), A=1 &amp; B berubah (atas vs bawah).</li>
    <li>Perbedaan titik trip antara masukan atas dan masukan bawah akibat tegangan simpul internal dan body effect.</li>
    <li>Rujukan utama: Kang, Leblebici, &amp; Kim (2015), Bab 5; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerbang multi-masukan, gerbang tidak lagi memiliki satu kurva VTC tunggal, melainkan himpunan kurva VTC yang bergantung pada pola vektor masukan statik dan jumlah transistor paralel yang ikut aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada NAND2 simetris (W_n = 2*W_n,inv, W_p = W_p,inv): jika kedua masukan beralih serentak (A=B), PUN terdiri atas 2 pMOS paralel (beta_p,eff = 2*beta_p,inv) sedangkan PDN seri bernilai beta_n,inv, sehingga r_eff = sqrt(2) * r_inv dan V_M bergeser ke atas (&gt; V_DD/2). Jika A=1 dan hanya B berubah, beta_p,eff = beta_p,inv sehingga V_M lebih dekat ke V_DD/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk NAND2 (V_DD = 1,8 V, V_t = 0,40 V, beta_p,inv = beta_n,inv), saat A=1 tetap dan B disapu, r_eff = 1 -&gt; V_M = 0,90 V. Namun saat A=B disapu serentak, 2 pMOS paralel menggandakan arus pull-up sehingga r_eff = sqrt(2) = 1,414, menggeser V_M = (0,40 + 1,414*1,40)/(1 + 1,414) = 0,986 V (+86 mV). Latihan: Lakukan perhitungan serupa untuk NOR2 saat A=0 tetap vs A=B disapu serentak.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kuasi-statik; efek charge sharing transien pada simpul internal dibahas di Bab 8 dan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani analisis VTC inverter Bab 3 dengan gerbang multi-input Bab 6 serta penataan urutan masukan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap NM_L dan NM_H gerbang NAND2 selalu identik di semua pin masukan; pin yang paling dekat ke keluaran umumnya memiliki V_M sedikit berbeda dibanding pin dekat GND.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perancangan Gerbang Kompleks AOI, OAI, dan Jaringan Saklar Non-Seri-Paralel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan bahasan pada sintesis gerbang kompleks tunggal (AOI/OAI), transformasi topologi De Morgan dan bubble pushing, jaringan jembatan non-seri-paralel, serta implementasi XOR/XNOR dan penjumlah penuh CMOS statik.</p>

  <details>
  <summary><h3>A. Sintesis Langsung Topologi AOI (AND-OR-Invert) dan OAI (OR-AND-Invert)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengajarkan metode sistematis mengubah ekspresi Boolean bertingkat menjadi satu gerbang CMOS kompleks tanpa gerbang perantara.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mensintesis skema transistor lengkap gerbang AOI21, AOI22, OAI21, dan OAI22 beserta jumlah transistor dan kedalamannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi penamaan standar sel AOI_xy dan OAI_xy (misalnya AOI22 untuk Y = NOT(A.B + C.D)).</li>
    <li>Konstruksi langsung PDN dari ekspresi di bawah tanda komplemen, lalu dualisasi graf ke PUN.</li>
    <li>Penghematan transistor dan tunda: AOI22 memakai 8 transistor dan 1 tingkat tunda, dibandingkan NAND2+NAND2+NOR2+INV yang memakai 14 transistor dan 3 tingkat.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.4.5) &amp; Bab 9; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang kompleks AOI (AND-OR-Invert) atau OAI (OR-AND-Invert) adalah satu sel CMOS statik tunggal yang mengimplementasikan fungsi gabungan dua atau lebih operasi AND/OR diikuti pembalikan keluaran secara langsung dalam satu pasang PUN-PDN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AOI21: Y = NOT(A.B + C) -&gt; PDN: (nA seri nB) paralel nC; PUN: (pA paralel pB) seri pC (6 transistor). OAI22: Y = NOT((A+B).(C+D)) -&gt; PDN: (nA paralel nB) seri (nC paralel nD); PUN: (pA seri pB) paralel (pC seri pD) (8 transistor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk merancang fungsi Y = NOT(A.B + C.D + E) (AOI221): PDN terdiri atas tiga cabang paralel—cabang 1 (nMOS A seri B), cabang 2 (nMOS C seri D), cabang 3 (nMOS E tunggal). PUN merupakan dualnya: tiga blok seri—blok 1 (pMOS A paralel B), blok 2 (pMOS C paralel D), blok 3 (pMOS E tunggal), total 10 transistor dalam 1 tingkat (kedalaman nMOS maks 2, pMOS maks 3). Latihan: Gambarlah skema transistor penuh untuk gerbang OAI211 Y = NOT((A+B).C.D) dan hitung kedalaman tumpukan PDN serta PUN-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemetaan library otomatis (technology mapping) oleh Synopsys Design Compiler yang dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip dualitas Bab 6.A dan menjadi objek utama penentuan sizing (Bab 8) serta Euler path layout (Bab 17.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan inversi pada akhir ekspresi saat membaca topologi PDN; setiap jaringan tunggal CMOS statik selalu menghasilkan komplemen dari fungsi konduksi PDN.</p>

  </details>

  <details>
  <summary><h3>B. Manipulasi Ekspresi dan Teknik Bubble Pushing untuk Mengurangi Jumlah Tingkat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mempraktikkan transformasi aljabar-grafis agar fungsi Boolean non-inverting atau ber-inversi acak dapat dipetakan ke gerbang kompleks AOI/OAI secara efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan jaringan gerbang komposit menggunakan bubble pushing dan hukum De Morgan sehingga meminimalkan jumlah inverter tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan bubble pushing: menggeser gelembung inversi melintasi gerbang AND/OR sambil menukar jenis gerbangnya.</li>
    <li>Penyerapan inverter ke dalam kompleks AOI/OAI bila tersedia sinyal masukan komplementer (atau dengan menukar AOI &lt;-&gt; OAI via dualitas).</li>
    <li>Analisis contoh nyata: konversi fungsi mayoritas Y = A.B + B.C + A.C menjadi bentuk inverting agar hanya memakai 1 gerbang kompleks + 1 inverter.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.4.5) &amp; Bab 9 (§9.2); Kang, Leblebici, &amp; Kim (2015), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bubble pushing adalah metode grafis berbasis teorema De Morgan untuk merelokasi simpul inversi (gelembung) di antara tingkat gerbang sehingga cocok dengan sifat inverting alami gerbang CMOS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Transformasi utama: NOT(A.B) = A' + B' (NAND &lt;-&gt; OR dengan masukan terinversi); NOT(A+B) = A' . B' (NOR &lt;-&gt; AND dengan masukan terinversi). Fungsi mayoritas terinversi: MAJ'(A,B,C) = NOT(A.B + C.(A+B)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi carry-out penjumlah penuh C_out = A.B + B.C + A.C dapat ditulis ulang sebagai C_out = A.B + C.(A+B). Karena CMOS bersifat inverting, dibangun satu gerbang kompleks C_out' = NOT(A.B + C.(A+B)) (hanya 10 transistor dengan kedalaman tumpukan maks 2 di PDN dan 2 di PUN) diikuti 1 inverter (2 transistor), total 12 transistor! Jika diimplementasikan langsung sebagai AND-AND-AND-OR3 tanpa penyerapan, diperlukan 24 transistor. Latihan: Gunakan bubble pushing untuk meminimalkan jumlah transistor implementasi CMOS statik dari Y = A.(B + C) + D'.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi Boolean murni tanpa mempertimbangkan topologi transistor sudah dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju desain mirror adder di Subbab 7.E dan perhitungan logical effort gerbang kompleks di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan bubble pushing pada satu cabang fan-out tanpa menduplikasi atau menyesuaikan gelembung pada cabang lain yang terhubung ke simpul sama.</p>

  </details>

  <details>
  <summary><h3>C. Dualitas Graf Planar dan Sintesis Jaringan Jembatan (Bridge Circuits) Non-Seri-Paralel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperluas desain CMOS di luar jaringan seri-paralel murni dengan memanfaatkan graf dual planar untuk topologi jembatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun jaringan jembatan (bridge) CMOS statik yang lebih ringkas serta menurunkan graf dual PUN dari graf planar PDN.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan jaringan seri-paralel pada fungsi simetris atau fungsi jembatan (seperti XNOR/komparator atau fungsi 5-variabel tertentu).</li>
    <li>Prosedur konstruksi graf dual planar: menempatkan simpul PUN di dalam setiap wilayah (face) PDN termasuk wilayah luar V_DD/GND, lalu menarik sisi pMOS memotong sisi nMOS.</li>
    <li>Verifikasi ketiadaan sneak path (jalur bocor/konduksi tak diinginkan) pada jembatan dua arah.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Uyemura (2002), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan jembatan (bridge network) adalah topologi transistor di mana terdapat transistor penghubung horizontal (jembatan) antar-cabang paralel sehingga jaringan tidak dapat difaktorkan menjadi bentuk seri-paralel murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi PDN berbasis jembatan F_PDN = A.D + B.E + A.C.E + B.C.D (5 transistor nMOS dengan C sebagai jembatan antara simpul tengah A-D dan B-E), graf dual planarnya menghasilkan jembatan PUN berjumlah 5 pMOS untuk F_PUN = A'.B' + D'.E' + A'.C'.E' + B'.C'.D' (ekuivalen bentuk Product-of-Sums (A'+D').(B'+E').(A'+C'+E').(B'+C'+D')) — menghemat 4 transistor dibanding bentuk seri-paralel terfaktor (14 vs 10 transistor!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jembatan 5-transistor (A atas-kiri, D bawah-kiri, B atas-kanan, E bawah-kanan, C jembatan tengah), ketika (A,B,C,D,E) = (1,0,1,0,1), jalur konduksi PDN mengalir melalui A -&gt; C -&gt; E ke GND (F_PDN = 1). Melalui graf dual planar, di PUN sisi A dan D sejajar dari V_DD menuju simpul tengah M1 dan M2, sisi B dan E sejajar dari M1 dan M2 menuju keluaran Y, serta C menghubungkan M1 dengan M2; saat (1,0,1,0,1), pMOS A=1 (mati), D=0 (aktif), B=0 (aktif), E=1 (mati), dan pMOS C=1 (mati), sehingga jalur V_DD-&gt;A-&gt;M1 terputus, jalur M2-&gt;C-&gt;M1 terputus, dan jalur M2-&gt;E-&gt;Y juga terputus—akibatnya tidak ada jalur kontinu dari V_DD ke Y (F_PUN = 0). Latihan: Verifikasi kombinasi (A,B,C,D,E) = (0,0,1,1,1) pada kedua jaringan jembatan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk graf PDN yang planar; untuk graf non-planar, teknik jembatan tidak memiliki dual planar sederhana dan harus difaktorkan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teori saklar Shannon (Buku 01 Bab 1) ke ranah graf dual CMOS fisik dan berlanjut ke Mirror Adder Subbab 7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang jembatan satu arah tanpa memeriksa jalur balik (sneak path) pada graf PDN atau menggambar graf dual secara non-planar.</p>

  </details>

  <details>
  <summary><h3>D. Perancangan Gerbang XOR dan XNOR dalam CMOS Statik Konvensional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan variasi implementasi gerbang XOR2 dan XNOR2 berbasis CMOS statik penuh (tanpa pass-transistor).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang gerbang XOR2/XNOR2 CMOS statik menggunakan ekspresi AOI dengan sinyal terinversi maupun sinyal tunggal (8, 10, dan 12 transistor).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Implementasi XOR2 langsung dengan 12 transistor (memakai 2 inverter untuk A', B' + AOI22 untuk Y = (A'.B' + A.B)').</li>
    <li>Implementasi XOR2 10-transistor tanpa inverter tambahan dengan memanfaatkan keluaran NOR2 sebagai sinyal bantu (A+B)'.</li>
    <li>Analisis ketidakseimbangan beban masukan dan perbedaan tunda antara jalur ber-inverter vs jalur langsung.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 9 (§9.2.1); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang XOR2 CMOS statik penuh menghasilkan ayunan penuh rail-to-rail dengan margin derau tinggi tanpa mengandalkan pass-transistor, namun memerlukan sinyal komplementer atau topologi gabungan dua tingkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identitas AOI untuk XOR2: A XOR B = NOT(A.B + A'.B') (memakai A', B') atau A XOR B = NOT(A.B + (A+B)') — tidak butuh inverter penuh karena (A+B)' cukup dibentuk oleh 1 NOR2 yang membangkitkan sinyal S = (A+B)' untuk masuk ke gerbang AOI21 Y = NOT(A.B + S)! Jumlah transistor: NOR2 (4T) + AOI21 (6T) = 10 transistor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada XOR2 10-transistor (S = NOR2(A,B), Y = NOT(A.B + S)): saat (A,B) = (0,0), S = 1 sehingga cabang tunggal nMOS S di AOI21 menyala dan menarik Y = 0; saat (A,B) = (0,1), S = 0 dan A.B = 0 sehingga Y = 1; saat (A,B) = (1,1), S = 0 dan A.B = 1 sehingga cabang seri A.B menarik Y = 0. Latihan: Turunkan topologi XNOR2 10-transistor menggunakan NAND2 + OAI21 dan verifikasi keempat baris tabel kebenarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi XOR berbasis Transmission Gate (6–8 transistor) dibahas terpisah di Bab 11.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding dasar bagi XOR berbasis Transmission Gate (Bab 11) dan CPL (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal S = (A+B)' pada XOR 10-transistor bebas glitch; karena S tertunda satu tahap NOR2 dibanding sinyal langsung A dan B, terdapat ketidakseimbangan tunda pada transisi (0,1)-&gt;(1,0).</p>

  </details>

  <details>
  <summary><h3>E. Topologi Mirror Adder: Gerbang Kompleks CMOS Statik untuk Penjumlah Penuh 1-Bit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah desain klasik Mirror Adder 28-transistor (atau 24-transistor tanpa inverter keluaran) yang mengoptimalkan simetri dan kecepatan jalur carry.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema Mirror Adder CMOS statik dan menjelaskan mengapa jalur C_in -&gt; C_out dipercepat dibanding implementasi gerbang dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan simetri sempurna PUN dan PDN pada pembangkitan C_out' = NOT(A.B + C_in.(A+B)) dan S' = NOT(A.B.C_in + C_out'.(A+B+C_in)).</li>
    <li>Penggunaan ulang sinyal C_out' secara langsung ke blok S' tanpa menunggu inverter C_out.</li>
    <li>Penempatan pin C_in di posisi terdekat ke simpul keluaran C_out' untuk meminimalkan tunda ripple-carry.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 11 (§11.2.1); Weste &amp; Harris (2011), Bab 11 (§11.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mirror Adder adalah implementasi CMOS statik terintegrasi dari 1-bit Full Adder di mana topologi PUN dan PDN dibuat simetris (cerminan geometris satu sama lain) untuk meminimalkan kapasitansi internal dan mempercepat lintasan carry.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S = A.B.C_in + C_out'.(A + B + C_in) (identitas tepat: jika C_out'=0 maka C_out=1 sehingga S = A.B.C_in; jika C_out'=1 maka C_out=0 sehingga A.B.C_in=0 dan S = A+B+C_in). Jumlah transistor: 10 (C_out') + 14 (S') + 4 (2 inverter keluaran C_out, S) = 28 transistor (atau 24 transistor jika fase terinversi diterima).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji kasus (A, B, C_in) = (1, 0, 1): C_out' = NOT(1.0 + 1.(1+0)) = NOT(1) = 0 (C_out = 1). Kemudian di blok S': A.B.C_in = 0 dan C_out'.(A+B+C_in) = 0.(1) = 0, sehingga S' = NOT(0) = 1 dan setelah inverter diperoleh S = 0. Total tunda jalur kritis C_in -&gt; C_out' hanya melewati 1 tingkat gerbang kompleks (2 transistor seri). Latihan: Verifikasi kasus (A, B, C_in) = (1, 1, 1) dan hitung beban kapasitif yang dilihat oleh pin C_in pada Mirror Adder 28-T.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur adder multi-bit (Carry-Lookahead, Kogge-Stone) tingkat sistem; fokus pada sel 1-bit sebagai studi kasus kompleksitas gerbang CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi studi kasus pembanding di Subbab 18.E terhadap Full Adder berbasis Transmission Gate dan CPL.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan transistor C_in di dasar tumpukan (dekat V_DD/GND); hal ini memaksa pengisian/pengosongan kapasitansi simpul internal saat C_in tiba paling akhir pada rantai ripple-carry.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengukuran Rasio Transistor (Sizing) dan Penataan Urutan Masukan (Input Ordering)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan metode kuantitatif penentuan ukuran lebar kanal W/L transistor dalam gerbang kompleks statik, tapering pada tumpukan seri, penataan urutan sinyal datang paling akhir, serta penyeimbangan simetri rise/fall.</p>

  <details>
  <summary><h3>A. Aturan Sizing Setara Inverter Acuan untuk Gerbang NAND, NOR, dan AOI/OAI</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan prosedur standar menetapkan lebar W setiap transistor agar resistansi worst-case PUN dan PDN menyamai inverter acuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ukuran W_n dan W_p setiap cabang gerbang kompleks AOI/OAI agar memiliki kekuatan penggerak (drive strength) 1x setara inverter acuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan inverter acuan 1x: nMOS lebar W_n = 1 (atau 2 unit) dan pMOS lebar W_p = r_mu * W_n (umumnya r_mu = 2).</li>
    <li>Aturan penjumlahan resistansi jalur terpanjang: jika jalur worst-case dari keluaran ke rel memiliki k transistor seri, masing-masing transistor pada jalur itu diskalakan k kali.</li>
    <li>Penentuan ukuran cabang paralel pada AOI/OAI berdasarkan jalur konduksi terburuk (hanya satu cabang paralel yang aktif).</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.4.1); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sizing setara inverter (equivalent-inverter sizing) adalah metode penentuan lebar W tiap transistor dalam gerbang kompleks sehingga resistansi efektif terburuk baik saat pull-down maupun pull-up tidak melebihi resistansi inverter acuan 1x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika jalur seri terburuk pada PDN terdiri atas k_n transistor nMOS, maka tiap transistor diberi lebar k_n * W_n,inv sehingga R_total = k_n * (R_n,inv / k_n) = R_n,inv. Demikian pula untuk k_p transistor pMOS seri di PUN: lebar = k_p * W_p,inv.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan gerbang AOI21 Y = NOT(A.B + C) dengan inverter acuan W_n = 1, W_p = 2. Pada PDN: cabang A.B memiliki 2 nMOS seri -&gt; masing-masing berukuran 2; cabang C hanya 1 nMOS -&gt; berukuran 1. Pada PUN: jalur terburuk dari V_DD ke Y melewati blok (A||B) seri C (panjang 2 pMOS seri!) -&gt; pMOS A, B, dan C masing-masing berukuran 2 * 2 = 4. Total lebar input A = 2+4=6, B = 2+4=6, C = 1+4=5. Latihan: Tentukan ukuran seluruh transistor untuk gerbang OAI22 Y = NOT((A+B).(C+D)) setara inverter 1x (W_n=1, W_p=2).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan model resistor linier sederhana; koreksi akibat saturasi kecepatan dibahas pada Subbab 8.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi perhitungan Logical Effort di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi lebar pada cabang paralel (misalnya membuat pMOS A dan B masing-masing setengah ukuran karena ada 2 paralel); pada kondisi terburuk hanya salah satu yang menyala sehingga keduanya harus berukuran penuh.</p>

  </details>

  <details>
  <summary><h3>B. Dampak Saturasi Kecepatan terhadap Sizing Tumpukan Seri</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa transistor nMOS seri pada teknologi nanometer tidak perlu diskalakan penuh sebesar k kali seperti prediksi model linier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan faktor scaling tumpukan nMOS seri pada teknologi saluran pendek berdasarkan fenomena V_DS terbagi dan berkurangnya saturasi kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada k nMOS seri, tegangan V_DS total terbagi ke k transistor sehingga tiap transistor bekerja dengan medan lateral lebih rendah (kurang mengalami saturasi kecepatan).</li>
    <li>Hasil empiris pada proses sub-100 nm: arus dua nMOS seri ukuran 1x berkurang hanya ~30–40% (bukan 50%) dibanding satu nMOS 1x.</li>
    <li>Implikasi praktis: penggunaan ukuran nMOS sedikit lebih kecil dari k * W_n (misalnya ~1,5x untuk NAND2) menghemat kapasitansi dan daya dengan penalti tunda minimal.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Weste &amp; Harris (2011), Bab 2 (§2.4.1) &amp; Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Velocity-saturation relief pada tumpukan seri adalah berkurangnya derajat saturasi kecepatan pada transistor seri akibat pembagian tegangan V_DS di sepanjang tumpukan sehingga resistansi per transistor lebih rendah dari ekspektasi model kuadratik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk model alpha-power dengan alpha ~ 1,2: rasio arus tumpukan 2 nMOS identik I_stack2 / I_single berkisar 0,58–0,65 (lebih besar dari 0,50 pada model resistor linier).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 2 nMOS seri ukuran 1x menghasilkan I_stack2 = 0,62 * I_single, maka untuk menyamai I_single hanya dibutuhkan ukuran 1 / 0,62 = 1,61x (bukan 2,0x). Pengurangan lebar dari 2,0x ke 1,61x memangkas kapasitansi masukan nMOS sebesar ~20% dan kapasitansi difusi simpul internal sebesar ~20%. Latihan: Hitung penghematan total kapasitansi gerbang pada NAND3 jika faktor scaling per nMOS diturunkan dari 3,0x menjadi 2,2x dengan W_p = 2,0x tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan rasio eksak antar-node memerlukan simulasi SPICE seperti di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung model Sakurai-Newton (Subbab 2.B) ke dalam aturan sizing praktis Subbab 8.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor scaling terlalu besar (misalnya 4x atau 5x) pada nMOS seri di teknologi saluran pendek; penambahan kapasitansi difusi internal justru dapat memperlambat gerbang.</p>

  </details>

  <details>
  <summary><h3>C. Progressive Transistor Sizing (Tapering) pada Tumpukan Seri Panjang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji teknik pengecilan bertahap lebar transistor dari arah rel catu (GND/V_DD) menuju simpul keluaran untuk meminimalkan tunda Elmore.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip progressive sizing (tapering) pada tumpukan seri 3–4 transistor dan menghitung penurunan konstanta waktu RC-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa transistor paling dekat keluaran (paling atas di PDN) lebih sensitif terhadap kapasitansi difusi keluaran C_L, sedangkan transistor dekat GND lebih baik berukuran besar karena hanya membebani simpul internal.</li>
    <li>Pola ukuran bertahap: W_bottom &gt; W_mid &gt; W_top pada PDN (atau W_top_VDD &gt; W_bottom pada PUN).</li>
    <li>Trade-off antara keuntungan kecepatan (5–15% pada tumpukan &gt;= 4) dengan kerumitan layout dan hilangnya kemudahan Euler path.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Kang, Leblebici, &amp; Kim (2015), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Progressive transistor sizing (tapering) adalah penentuan lebar transistor yang semakin besar mendekati rel catu (GND untuk PDN, V_DD untuk PUN) guna mengurangi resistansi pada bagian yang mengalirkan muatan seluruh simpul internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rantai N transistor dengan resistansi R_i ~ 1/W_i dan kapasitansi simpul C_i ~ W_i + W_{i+1}: tunda Elmore t_p = 0,69 * sum_{i=1}^{N} (C_i * sum_{j=1}^{i} R_j), di mana suku R_1 (transistor paling dekat GND) dikalikan oleh seluruh kapasitansi C_1 + C_2 + ... + C_L, sehingga pembesaran W_1 memberi dampak terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tumpukan 4 nMOS (N=4) dengan rata-rata ukuran 4x, membandingkan ukuran seragam [4, 4, 4, 4] terhadap ukuran tapered [5,5; 4,5; 3,5; 2,5] (total lebar sama = 16): pada kasus tapered, resistansi R_1 turun sehingga kontribusi R_1 * C_L berkurang, sekaligus C_db di keluaran mengecil dari porsi 4 ke 2,5, menurunkan t_pHL sekitar 8–12%. Latihan: Tuliskan persamaan Elmore 3-simpul untuk NAND3 seragam [3, 3, 3] vs tapered [4, 3, 2] dengan C_L = 4 unit dan C_diff = 1 unit per W.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak efektif pada gerbang ber-fan-in 2 (NAND2/NOR2) karena peningkatan kerumitan layout tidak sebanding dengan keuntungan tunda (&lt;2%).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung persamaan tunda Elmore yang dibahas lebih formal pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik arah tapering (membuat transistor paling dekat keluaran yang paling besar); hal ini justru menambah kapasitansi beban di keluaran sekaligus memperbesar resistansi di kaki bawah.</p>

  </details>

  <details>
  <summary><h3>D. Penataan Urutan Masukan (Input Ordering) untuk Sinyal Datang Terakhir</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menentukan di mana sinyal kritis yang datang paling akhir (late-arriving signal) harus disambungkan pada tumpukan transistor seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan sinyal datang paling akhir pada transistor yang paling dekat dengan simpul keluaran guna meminimalkan waktu tunda jalur kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario sinyal awal (early signals) sudah menyalakan transistor di sisi bawah sehingga seluruh kapasitansi simpul internal telah ter-discharge (atau ter-charge) sebelum sinyal akhir tiba.</li>
    <li>Penempatan sinyal akhir di transistor teratas PDN (terdekat keluaran Y) agar hanya perlu mengosongkan kapasitansi keluaran C_L melalui resistansi total.</li>
    <li>Perbandingan terhadap penempatan sinyal akhir di kaki terbawah (dekat GND) yang memaksa pengosongan seluruh simpul internal C_1, C_2 saat sinyal akhir tiba.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1); Weste &amp; Harris (2011), Bab 4 (§4.3.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input ordering adalah teknik penugasan pin logika masukan yang secara fungsional simetris (komutatif, seperti A, B, C pada NAND3) ke posisi fisik atas-tengah-bawah pada tumpukan seri berdasarkan waktu kedatangan sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sinyal kritis tiba saat t_late: penempatan di atas (dekat Y) memberi t_p ~ 0,69 * (R_1 + R_2 + R_3) * C_L; penempatan di bawah (dekat GND) memberi t_p ~ 0,69 * [R_1*(C_1 + C_2 + C_L) + R_2*(C_2 + C_L) + R_3*C_L], lebih lambat sebesar 0,69 * [R_1*(C_1 + C_2) + R_2*C_2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada NAND3 (R_1 = R_2 = R_3 = 1 kOhm, C_1 = C_2 = 5 fF, C_L = 15 fF), jika sinyal kritis C tiba terakhir sementara A=1, B=1 sudah stabil (V_X1 = V_X2 = 0 V): meletakkan C di transistor teratas menghasilkan tunda 0,69 * 3 kOhm * 15 fF = 31,05 ps; meletakkan C di transistor terbawah (saat X_1, X_2 sebelumnya terisi ke V_DD - V_tn) menghasilkan 0,69 * [1*(5+5+15) + 1*(5+15) + 1*15] = 0,69 * 60 = 41,4 ps (+33% lebih lambat!). Latihan: Hitung selisih tunda untuk gerbang NOR3 dengan kondisi simpul internal PUN terisi/kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk masukan yang secara logis dapat dipertukarkan (komutatif) di dalam satu blok seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik krusial pada jalur ripple-carry Mirror Adder (Subbab 7.E) dan analisis Elmore Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal paling lambat ke transistor paling bawah hanya karena terlihat lebih rapi di skema.</p>

  </details>

  <details>
  <summary><h3>E. Penyeimbangan Simetri Rise/Fall (t_pHL = t_pLH) vs Optimasi Tunda Rata-Rata (t_pd)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan strategi sizing simetris (beta_n = beta_p) terhadap sizing minimum tunda rata-rata (minimum average delay).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rasio W_p / W_n optimal sesuai target desain: apakah untuk simetri tepi naik/turun yang identik atau untuk meminimalkan tunda rata-rata dan luas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio W_p/W_n = mu_n/mu_p (~2 hingga 2,5) menghasilkan t_pHL = t_pLH dan V_M = V_DD/2, tetapi memperbesar kapasitansi diri pMOS.</li>
    <li>Penurunan analitis rasio optimal untuk minimum t_pd rata-rata: W_p/W_n = sqrt(mu_n / mu_p) (~1,4 hingga 1,6) karena memperbesar W_p juga menambah C_db,p dan C_g,p.</li>
    <li>Penggunaan gerbang skewed (HI-skew atau LO-skew) untuk mempercepat satu arah transisi kritis saja.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5 (§5.4.2); Weste &amp; Harris (2011), Bab 4 (§4.4.1) &amp; Bab 9 (§9.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio P/N optimal untuk tunda rata-rata (equal-delay vs minimum-delay P/N ratio) adalah perbandingan lebar pMOS terhadap nMOS yang meminimalkan t_pd = (t_pHL + t_pLH)/2 dengan memperhitungkan beban kapasitansi gerbang dan difusi akibat lebar pMOS itu sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika r_mu = mu_n / mu_p dan ukuran nMOS = 1, tunda rata-rata untuk fan-out h sebanding dengan (1 + r_mu/beta) * (1 + beta) dengan beta = W_p/W_n. Turunan d(t_pd)/d(beta) = 0 menghasilkan beta_opt = sqrt(r_mu).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses dengan r_mu = mu_n / mu_p = 2,25: untuk t_pHL = t_pLH (simetris), dipilih beta = W_p / W_n = 2,25. Namun untuk meminimalkan tunda rata-rata t_pd pada rantai gerbang, beta_opt = sqrt(2,25) = 1,50. Pemilihan beta = 1,50 (misal pMOS 1,5x lebih lebar dari nMOS) mengurangi kapasitansi total sebesar (1+1,5)/(1+2,25) = 23% dan mempercepat t_pd rata-rata sekitar 3–5% meski t_pLH sedikit lebih lambat dari t_pHL. Latihan: Hitung perbandingan t_pd dan luas untuk r_mu = 2,5 antara beta = 2,5 dan beta = sqrt(2,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Gerbang skewed berlebih tidak boleh dipakai pada sinyal clock karena menyebabkan duty-cycle distortion.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan langsung dipakai sebagai standar definisi unit inverter pada Bab 9 (Logical Effort).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa rasio P/N = 2,5 di seluruh library sel tanpa alasan; library sel standar modern umumnya memakai rasio P/N sekitar 1,4–1,8 untuk keseimbangan daya, area, dan tunda rata-rata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Metode Logical Effort untuk Optimasi Kecepatan Jalur Gerbang CMOS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan metode Logical Effort oleh Sutherland, Sproull, &amp; Harris (1999) sebagai kerangka analitis cepat untuk menghitung tunda dan menentukan ukuran optimal gerbang di sepanjang jalur logika multi-tingkat.</p>

  <details>
  <summary><h3>A. Formulasi Dasar Tunda Ternormalisasi: d = g.h + p</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan dekomposisi tunda gerbang menjadi komponen intrinsik (p) dan komponen beban (f = g.h) yang dinormalisasi terhadap konstanta waktu proses tau.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menghitung tunda ternormalisasi d dari suatu gerbang tunggal berdasarkan logical effort (g), electrical effort (h), dan parasitic delay (p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi waktu terhadap konstanta proses tau = 3 * R_inv * C_inv (sehingga tunda inverter dengan gamma=1 dan fan-out h bernilai d = h + 1).</li>
    <li>Pemisahan effort delay (f = g * h) yang bergantung pada ukuran gerbang &amp; beban dari parasitic delay (p) yang hanya bergantung pada topologi diri.</li>
    <li>Definisi g = C_in,gate / C_in,inv untuk arus keluaran yang sama, dan h = C_out / C_in,gate.</li>
    <li>Rujukan utama: Sutherland, Sproull, &amp; Harris (1999), Logical Effort: Designing Fast CMOS Circuits, Bab 1; Weste &amp; Harris (2011), Bab 4 (§4.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logical effort (g) mengukur seberapa buruk kemampuan gerbang menghasilkan arus keluaran dibanding inverter untuk kapasitansi masukan yang sama (g_inv = 1). Electrical effort (h) adalah rasio kapasitansi beban luar terhadap kapasitansi masukan gerbang tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d_abs = tau * d = tau * (f + p) = tau * (g * h + p), di mana f = g * h disebut stage effort.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang NAND2 memiliki g = 4/3 dan p = 2 (dengan satuan tau = 12 ps, sehingga t_FO4 = 5 * 12 = 60 ps). Jika NAND2 tersebut memiliki C_in = 8 fF dan menggerakkan beban C_out = 24 fF, maka h = 24 / 8 = 3, f = (4/3)*3 = 4, d = 4 + 2 = 6 satuan tau, dan tunda absolutnya d_abs = 6 * 12 = 72 ps. Latihan: Hitung tunda dalam satuan tau dan pikodetik jika C_out dinaikkan menjadi 48 fF.</p>

  <h4>Batas Cakupan</h4>
  <p>Model dasar mengasumsikan rasio pMOS/nMOS = 2 dan mengabaikan efek slew serta kapasitansi kawat (dibahas di Subbab 9.F).</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi model rantai inverter Subbab 4.D ke seluruh jenis gerbang logika CMOS.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan tau (tunda dasar 1x tanpa parasitik ~ 1/5 FO4) dengan FO4 (~ 5*tau); selalu pastikan apakah nilai tunda dinyatakan dalam satuan tau atau FO4.</p>

  </details>

  <details>
  <summary><h3>B. Ekstraksi Nilai g dan p untuk Inverter, NAND, NOR, AOI, OAI, dan MUX</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan tabel nilai logical effort g dan parasitic delay p berdasarkan skema sizing setara inverter (Bab 8.A).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dari awal (first principles) nilai g per pin masukan dan p untuk gerbang simetris maupun asimetris (AOI/OAI).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel g untuk gerbang simetris (dengan r_mu = 2): INV (g=1), NAND_N (g=(N+2)/3), NOR_N (g=(2N+1)/3), MUX2 berbasis TG/tristate (g=2).</li>
    <li>Perhitungan g per pin pada gerbang asimetris seperti AOI21 (g_A=g_B=6/3=2, g_C=5/3) dan OAI21.</li>
    <li>Estimasi parasitic delay p berdasarkan jumlah total lebar difusi pada simpul keluaran relatif terhadap inverter (p_inv = 1, p_NAND_N ~ N, p_NOR_N ~ N).</li>
    <li>Rujukan utama: Sutherland, Sproull, &amp; Harris (1999), Bab 3–4; Weste &amp; Harris (2011), Bab 4 (§4.4.1–§4.4.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gerbang asimetris, logical effort per masukan g_i adalah rasio kapasitansi masukan pada pin i terhadap kapasitansi masukan inverter acuan (3 unit untuk W_n=1, W_p=2) ketika gerbang disetel agar arus worst-case-nya sama dengan inverter acuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>g_inv = 3/3 = 1; g_NAND2 = (2+2)/3 = 4/3; g_NAND3 = (3+2)/3 = 5/3; g_NOR2 = (1+4)/3 = 5/3; g_NOR3 = (1+6)/3 = 7/3. Untuk AOI22 (Y = NOT(A.B + C.D)): PDN tiap nMOS = 2, PUN tiap pMOS = 4, sehingga g tiap pin = (2+4)/3 = 6/3 = 2,0, dan p_AOI22 ~ (2*2 + 2*4)/3 = 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung g per pin dan p untuk gerbang OAI21 Y = NOT((A+B).C) dengan W_n,inv = 1, W_p,inv = 2 (total C_inv = 3). Di PDN: jalur seri terburuk melewati (A||B) seri C (2 nMOS seri), sehingga semua nMOS berukuran 2. Di PUN: cabang A.B seri (2 pMOS seri -&gt; ukuran 4), cabang C paralel (1 pMOS -&gt; ukuran 2). Maka: g_A = g_B = (2+4)/3 = 2,0; g_C = (2+2)/3 = 4/3 = 1,33. Dengan menempatkan blok paralel A||B di sisi keluaran Y, total lebar difusi di simpul Y adalah nMOS (2+2 = 4) + pMOS (4+2 = 6) -&gt; p_OAI21 = 10/3 = 3,33. Latihan: Turunkan g per pin untuk AOI211 Y = NOT(A.B + C + D).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai analitis g dan p dapat diekstrak lebih presisi dari simulasi SPICE seperti dijelaskan di Subbab 18.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung hasil sizing Bab 8.A dan menjadi input bagi optimasi jalur di Subbab 9.C dan 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan g = 1 untuk semua gerbang atau melupakan bahwa pin masukan berbeda pada AOI/OAI memiliki nilai g_i yang berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Effort Jalur: G, Branching Effort (B), H, dan Path Effort (F = G.B.H)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperluas analisis ke jalur multi-tingkat yang memiliki percabangan fan-out ke gerbang di luar jalur kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Path Logical Effort (G), Path Branching Effort (B), Path Electrical Effort (H), dan Total Path Effort (F) pada jaringan logika bercabang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi G = prod(g_i) sepanjang jalur kritis yang dianalisis.</li>
    <li>Definisi branching effort per tingkat b_i = (C_onpath + C_offpath) / C_onpath dan B = prod(b_i) (peringatan: B bukan hasil kali fan-out biasa jika C_offpath diketahui!).</li>
    <li>Teorema fundamental: H = C_out,path / C_in,path dan F = G * B * H (karena prod(h_i) = B * H).</li>
    <li>Rujukan utama: Sutherland, Sproull, &amp; Harris (1999), Bab 1 (§1.2) &amp; Bab 2; Weste &amp; Harris (2011), Bab 4 (§4.4.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Branching effort (b) memperhitungkan beban kapasitif yang keluar dari jalur utama menuju cabang samping (off-path); jika seluruh beban berada di jalur utama, b = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G = prod_{i=1}^{N} g_i; B = prod_{i=1}^{N} b_i dengan b_i = (C_on,i + C_off,i) / C_on,i; H = C_out / C_in; F = G * B * H; Total parasitic delay P = sum_{i=1}^{N} p_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur terdiri atas 3 tingkat: (1) NAND2 (g1=4/3) yang bercabang ke 1 jalur identik di luar jalur (b1 = 2), (2) NOR2 (g2=5/3, b2 = 1), (3) INV (g3=1, b3 = 1). Diketahui C_in,1 = 10 fF dan C_out,3 = 180 fF. Maka G = (4/3)*(5/3)*1 = 20/9 = 2,22; B = 2*1*1 = 2; H = 180/10 = 18; sehingga F = (20/9) * 2 * 18 = 80. Latihan: Hitung ulang F jika tingkat 2 juga bercabang ke dua gerbang tambahan dengan kapasitansi masing-masing setara C_on,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan cabang off-path dapat diskalakan proporsional atau telah diketahui rasio kapasitansinya terhadap jalur utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah persiapan mutlak sebelum menentukan ukuran optimal gerbang per tingkat pada Subbab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan stage effort f_i secara terpisah tanpa memasukkan B; tanpa B, ukuran gerbang yang dihitung akan terlalu kecil untuk menggerakkan cabang samping.</p>

  </details>

  <details>
  <summary><h3>D. Optimasi Ukuran Gerbang Multi-Tingkat dengan Penyetaraan Stage Effort (f* = F^(1/N))</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan algoritma backward sizing untuk menentukan kapasitansi masukan optimal C_in,i di setiap tingkat jalur logika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meminimalkan total tunda jalur logika N-tingkat dengan menyamakan stage effort f* = F^(1/N) dan menghitung ukuran kapasitif setiap gerbang dari belakang ke depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ketaksamaan AM-GM / kalkulus Lagrange: tunda minimum D_min = N * F^(1/N) + P dicapai tepat saat f_1 = f_2 = ... = f_N = f* = F^(1/N).</li>
    <li>Algoritma sizing mundur (backward capacitance propagation): C_in,i = (g_i * C_out,i) / f*, dengan C_out,i = C_on,i + C_off,i = b_i * C_in,i+1.</li>
    <li>Konversi C_in,i menjadi ukuran relatif transistor (W_n, W_p) setiap gerbang.</li>
    <li>Rujukan utama: Sutherland, Sproull, &amp; Harris (1999), Bab 1–2; Weste &amp; Harris (2011), Bab 4 (§4.4.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Equal stage effort adalah kondisi optimum matematis di mana setiap tingkat dalam jalur logika memikul beban usaha yang sama (f* = F^(1/N)) sehingga tidak ada satu tingkat pun yang menjadi leher botol tunda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f* = F^(1/N); D_min = N * f* + sum(p_i); ukuran masukan tingkat ke-i: C_in,i = (g_i * b_i * C_in,i+1) / f* (dimulai dari C_in,N+1 = C_out,path).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan Subbab 9.C (N=3, F=80, C_in,1=10 fF, C_out=180 fF, P = 2+2+1 = 5): diperoleh f* = 80^(1/3) = 4,309, dan D_min = 3*(4,309) + 5 = 17,93 tau (~3,6 FO4). Menghitung dari belakang: C_in,3 (INV, g3=1) = (1 * 180) / 4,309 = 41,77 fF; C_in,2 (NOR2, g2=5/3, b2=1) = ((5/3) * 41,77) / 4,309 = 16,16 fF; verifikasi C_in,1 (NAND2, g1=4/3, b1=2) = ((4/3) * 2 * 16,16) / 4,309 = 10,00 fF (cocok tepat!). Latihan: Tentukan ukuran C_in untuk jalur 4 tingkat: NAND3 -&gt; INV -&gt; NOR2 -&gt; INV dengan C_in,1 = 12 fF, C_out = 240 fF, dan B = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi ini hanya meminimalkan tunda; penyesuaian untuk menghemat daya (membiarkan f* sedikit lebih tinggi di tingkat akhir) memerlukan metode Lagrange berbobot daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti praktis metode Logical Effort dan berlanjut ke pemilihan jumlah tingkat N* pada Subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perhitungan sizing dari depan ke belakang tanpa mengetahui f* terlebih dahulu, atau lupa mengalikan b_i saat menghitung C_out,i.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan Jumlah Tingkat Optimal (N*) dan Restrukturisasi Topologi Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara memilih jumlah tingkat N terbaik dengan menambahkan atau menghapus pasangan inverter serta mengganti topologi (misal NOR -&gt; NAND).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah tingkat N* yang memberikan tunda total terkecil (aturan praktis f* ~ 3,5–4,5) dan membandingkan alternatif dekomposisi gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis Sutherland-Sproull-Harris: tunda minimum tercapai saat stage effort f* berada di kisaran 3,4 hingga 4,5 (kurva D terhadap N sangat landai di sekitar f* = 4).</li>
    <li>Kapan harus menambah 2 inverter (buffer) pada akhir jalur beban berat vs kapan membuang inverter berlebih.</li>
    <li>Perbandingan alternatif topologi untuk fungsi 8-input AND: NAND8+INV (2 tingkat) vs NAND4+NOR2+NAND2+INV (4 tingkat) menggunakan metrik D_min.</li>
    <li>Rujukan utama: Sutherland, Sproull, &amp; Harris (1999), Bab 1 (§1.3) &amp; Bab 4; Weste &amp; Harris (2011), Bab 4 (§4.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Best number of stages N* adalah bilangan bulat tingkat (yang konsisten dengan polaritas keluaran yang diminta) yang meminimalkan D = N * F^(1/N) + sum(p_i), biasanya menghasilkan f* mendekati 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rantai dengan p_inv = 1, turunan dD/dN = 0 menghasilkan f* ~ 3,59. Jika f* &gt; 5, menambahkan sepasang inverter (N -&gt; N + 2) umumnya mempercepat rangkaian; jika f* &lt; 2,5, mengurangi jumlah tingkat atau menggabungkan gerbang ke AOI/OAI lebih cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur logika 2-tingkat (NAND2 -&gt; NOR2) memiliki G = 20/9, B = 1, H = 90, sehingga F = 200. Dengan N = 2: f* = sqrt(200) = 14,14 (&gt; 5!) dan D = 2*14,14 + (2+2) = 32,28 tau. Jika ditambah 2 inverter di belakang (N = 4, G tetap 20/9, F tetap 200, P = 2+2+1+1 = 6): f* = 200^(1/4) = 3,76 (ideal!), dan D = 4*3,76 + 6 = 21,04 tau (35% lebih cepat!). Latihan: Hitung apakah penambahan 2 inverter lagi (menjadi N = 6) masih mempercepat atau justru memperlambat jalur tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengoptimalkan tunda; jika jalur memiliki slack positif yang cukup, jumlah tingkat lebih sedikit tetap dipilih untuk menghemat area dan daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan hasil Subbab 9.D dan dipakai untuk memilih antara gerbang kompleks 1-tingkat vs dekomposisi multi-tingkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah satu inverter tunggal tanpa menyesuaikan polaritas logika; penambahan inverter harus berpasangan (genap) kecuali inversi dapat diserap ke dalam gerbang tetangga.</p>

  </details>

  <details>
  <summary><h3>F. Batas Keabsahan Logical Effort: Efek Slew, Kapasitansi Kawat, dan Cabang Asimetris</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkritisi asumsi ideal metode Logical Effort agar perancang tahu kapan model ini akurat dan kapan harus dikalibrasi dengan simulasi SPICE.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi empat keterbatasan utama metode Logical Effort dan menerapkan koreksi praktis saat menghadapi beban interkoneksi kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi stage effort seragam menyebabkan input slew antar-tingkat hampir seragam, namun runtuh jika ada batas ukuran maksimum/minimum sel atau cabang dengan beban sangat timpang.</li>
    <li>Kapasitansi kawat tetap C_wire di tengah jalur melanggar asumsi bahwa seluruh beban proporsional terhadap ukuran gerbang berikutnya (mengubah B menjadi bergantung ukuran).</li>
    <li>Keterbatasan untuk pass transistor dan logic non-restoring karena sinyal tidak diregenerasi di setiap simpul.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.5.5); Sutherland, Sproull, &amp; Harris (1999), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas keabsahan Logical Effort muncul ketika beban non-skalabel (kapasitansi kawat C_wire konstan atau ukuran maksimum transistor yang dibatasi) memutus proporsionalitas antara C_out dan ukuran gerbang tingkat berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika terdapat kawat konstan C_w antara tingkat i dan i+1, branching effort lokal menjadi b_i = (C_in,i+1 + C_w) / C_in,i+1 yang bergantung pada C_in,i+1, sehingga rumus tertutup F = G.B.H tidak lagi eksak dan memerlukan iterasi 2–3 langkah atau optimasi numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tingkat 1 menggerakkan kawat panjang berkapasitansi tetap C_w = 100 fF menuju tingkat 2 berukuran C_in,2 = 25 fF, maka menganggap B tetap saat memperbesar tingkat 1 dan 2 adalah keliru: jika C_in,2 diperbesar menjadi 50 fF, b_1 turun dari (25+100)/25 = 5 menjadi (50+100)/50 = 3! Latihan: Hitung jumlah iterasi untuk menemukan ukuran C_in,2 yang menyeimbangkan f_1 dan f_2 bila C_in,1 = 10 fF, C_w = 100 fF, C_out,2 = 200 fF (keduanya INV).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi interkoneksi global dengan repeater insertion dibahas di Physical Design (Buku 08), bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengarahkan pembaca ke model RC Elmore yang lebih akurat untuk simpul internal dan kawat di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai hasil Logical Effort mentah-mentah hingga desimal kedua tanpa memeriksa ukuran minimum/maksimum sel di library atau pengaruh kapasitansi kawat tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Model Tunda Elmore pada Jaringan Transistor dan Pohon RC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan bahasan pada pemodelan tunda Elmore (Elmore 1948) pada pohon RC terdistribusi di dalam gerbang CMOS (simpul internal tumpukan seri) dan interkoneksi lokal antar-sel.</p>

  <details>
  <summary><h3>A. Formulasi Tunda Elmore pada Pohon RC dan Makna Resistansi Bersama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan rumus tunda Elmore dari fungsi alih linear sebagai penjumlahan hasil kali kapasitansi simpul dengan resistansi jalur bersama menuju sumber.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus tunda Elmore untuk menghitung konstanta waktu dominan pada sembarang pohon RC pasif tanpa loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tunda Elmore oleh W. C. Elmore (1948) sebagai momen pertama tanggapan impuls (titik tengah kurva transisi untuk jaringan monoton).</li>
    <li>Pengertian resistansi bersama (shared path resistance) R_ik antara lintasan dari akar sumber ke simpul i dan dari akar ke simpul target k.</li>
    <li>Konversi tunda propagasi 50% menggunakan faktor ln(2) ~ 0,69 * tau_Elmore.</li>
    <li>Rujukan utama: Elmore (1948), Journal of Applied Physics, Vol. 19, No. 1, pp. 55–63; Weste &amp; Harris (2011), Bab 4 (§4.3.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon RC dengan akar di sumber tegangan (V_DD atau GND), tunda Elmore menuju simpul k adalah jumlah seluruh kapasitansi simpul C_i yang masing-masing dikalikan dengan resistansi bersama R_ik antara jalur (akar -&gt; i) dan jalur (akar -&gt; k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_Elmore,k = sum_{i=1}^{M} C_i * R_ik; waktu tunda 50%: t_pd,k ~ 0,69 * tau_Elmore,k. Khusus untuk rantai lurus N segmen tanpa cabang: tau_Elmore,N = sum_{i=1}^{N} C_i * (sum_{j=1}^{i} R_j).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pohon RC memiliki R_1 = 2 kOhm dari akar ke simpul 1 (C_1 = 4 fF), lalu bercabang ke R_2 = 1 kOhm menuju simpul 2 (C_2 = 6 fF) dan R_3 = 3 kOhm menuju simpul 3 (C_3 = 8 fF). Untuk simpul target k = 3: R_13 = R_1 = 2 kOhm, R_23 = R_1 = 2 kOhm, R_33 = R_1 + R_3 = 5 kOhm. Maka tau_Elmore,3 = 4*(2) + 6*(2) + 8*(5) = 8 + 12 + 40 = 60 ps, sehingga t_pd,3 ~ 0,69 * 60 = 41,4 ps. Latihan: Hitung tau_Elmore dan t_pd menuju simpul 2 pada pohon yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Model Elmore tidak berlaku langsung bila jaringan memiliki loop tertutup (harus diubah ke pohon ekivalen terlebih dahulu) atau efek induktansi signifikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan kerangka matematis formal bagi estimasi tunda tumpukan seri Bab 8.C–D dan pohon RC gerbang di Subbab 10.B–D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan C_i hanya dengan resistansi lokal R_i alih-alih resistansi bersama R_ik; setiap kapasitor cabang samping ikut membebani jalur menuju target lewat segmen bersama.</p>

  </details>

  <details>
  <summary><h3>B. Pemodelan Kapasitansi Simpul Internal pada Tumpukan NAND, NOR, dan AOI</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan kapasitansi difusi simpul internal (source/drain bersama) dan efek berbagi difusi (shared diffusion) pada gerbang CMOS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun jaringan RC ekivalen lengkap sebuah gerbang NAND3 atau AOI21 beserta nilai C_int pada tiap simpul antar-transistor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal kapasitansi simpul internal: gabungan kapasitansi difusi drain transistor bawah dan source transistor atas (atau daerah difusi bersama yang lebih kecil).</li>
    <li>Perbedaan besar kapasitansi ketika dua transistor seri berbagi satu pulau difusi (shared diffusion -&gt; ~1*C_d) dibanding terpisah oleh kontak logam (~2*C_d).</li>
    <li>Pemetaan topologi transistor aktif menjadi pohon RC tergantung kombinasi masukan.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.3.5–§4.3.6); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi simpul internal C_int adalah total kapasitansi parasitik sambungan p-n dan overlap gerbang-difusi pada simpul perantara di dalam tumpukan seri transistor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk difusi terpisah: C_int ~ C_diff(W_bawah) + C_diff(W_atas) + C_overlap. Untuk difusi terbagi (merged diffusion): C_int ~ 0,5 hingga 1,0 * C_diff(W) karena pengurangan luas dan hilangnya dinding samping batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada NAND3 berukuran unit W_n = 3x (dengan C_diff = 1 fF per 1x lebar pada difusi standar), simpul keluaran Y (dibagi dengan 3 pMOS 2x) memiliki C_Y = C_diff,n(3x) + C_diff,p(6x) = 3 + 6 = 9 fF, sedangkan dua simpul internal X_1 dan X_2 (berbagi difusi antar nMOS 3x) masing-masing memiliki C_int ~ 3 fF. Jika dihitung Elmore t_pHL (dengan R_n = 2 kOhm per segmen 3x): tau = 3*(2) + 3*(4) + (9 + C_ext)*(6). Latihan: Bandingkan tau_Elmore jika kedua nMOS tidak berbagi difusi sehingga C_int = 6 fF.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi kapasitansi dinding samping vs area secara geometris dirinci lebih lanjut pada Subbab 17.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri fisik Bab 17 dengan perhitungan tunda worst-case di Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kapasitansi simpul internal sama sekali pada gerbang fan-in &gt;= 3; untuk beban eksternal kecil (C_ext kecil), C_int menyumbang &gt; 30% total parasitic delay.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Tunda Worst-Case vs Best-Case Bergantung Pola Transisi Masukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis ketergantungan waktu tunda terhadap kombinasi input yang beralih serentak vs berurutan pada jaringan paralel dan seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pola vektor masukan yang menghasilkan t_pHL dan t_pLH tercepat (best-case) serta terlambat (worst-case) pada gerbang kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus tercepat pull-up pada NAND2: kedua masukan turun serentak (A=B: 1-&gt;0) mengaktifkan 2 pMOS paralel (R_eff = R_p/2), memangkas t_pLH hampir separuh dibanding hanya 1 masukan turun.</li>
    <li>Kasus terlambat pull-down pada NAND2: B=1 sudah stabil (simpul tengah di 0 V) lalu A naik 0-&gt;1, vs kondisi awal A=0, B=0 lalu kedua masukan naik atau hanya kaki bawah naik.</li>
    <li>Dampak pola transisi ini pada pemodelan worst-case STA library sel (state-dependent delay).</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.3.5); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>State-dependent delay adalah variasi waktu tunda propagasi suatu gerbang untuk pin masukan yang sama bergantung pada keadaan logika pin masukan lainnya dan kondisi muatan awal simpul internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada NAND2 dengan R_p per pMOS dan total kapasitansi C_L: t_pLH(worst, 1 pMOS ON) = 0,69 * R_p * C_L; t_pLH(best, 2 pMOS ON) = 0,69 * (R_p / 2) * C_L = 0,5 * t_pLH(worst).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang NOR3 (3 nMOS paralel beresistansi masing-masing R_n = 4 kOhm, C_L = 12 fF) memiliki t_pHL(worst) saat hanya 1 masukan naik 0-&gt;1 sebesar 0,69 * 4.000 * 12e-15 = 33,1 ps. Namun jika ketiga masukan naik serentak (A=B=C: 0-&gt;1), ketiga nMOS paralel aktif bersamaan sehingga R_eff = 4.000 / 3 = 1.333 Ohm dan t_pHL(best) turun menjadi 11,0 ps (3 kali lebih cepat!). Latihan: Tentukan kombinasi transisi masukan yang menghasilkan t_pLH tercepat dan terlambat pada gerbang AOI22.</p>

  <h4>Batas Cakupan</h4>
  <p>Library timing NLDM lengkap di file .lib dibahas pada Subbab 18.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena mismatch waktu kedatangan sinyal yang memicu glitching pada Subbab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka tunda single-input switching saja saat memeriksa risiko hold-time violation; kasus best-case (multi-input switching) selalu lebih cepat dan menentukan batas hold.</p>

  </details>

  <details>
  <summary><h3>D. Pemodelan Interkoneksi Lokal Antar-Gerbang (Model Lumped, Pi, dan T)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodelkan kabel pendek antar-sel standar menggunakan segmen RC terdistribusi tingkat gerbang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan kabel penghubung antar-gerbang menggunakan model lumped, L, T, dan Pi serta menghitung tunda Elmore gabungannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan kapasitansi kawat lokal dapat dimodelkan sebagai lumped C_w saja (saat R_wire &lt;&lt; R_driver) dan kapan R_wire harus disertakan.</li>
    <li>Model Pi-1 dan Pi-N segmen terdistribusi untuk kawat menengah: t_wire = 0,69 * R_w * C_w / 2 (hampiran 0,35 * R_w * C_w).</li>
    <li>Penggabungan resistansi gerbang pengemudi R_drv dengan kawat (R_w, C_w) dan beban penerima C_gate: tau = R_drv*(C_w + C_gate) + R_w*(0,5*C_w + C_gate).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 4 (§4.3–§4.4); Weste &amp; Harris (2011), Bab 6 (§6.3.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Pi (pi-model) kawat membagi kapasitansi total kawat C_w menjadi dua kapasitor C_w/2 di ujung kiri dan kanan dengan resistor R_w di tengah untuk merepresentasikan karakteristik RC terdistribusi orde pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pengemudi R_drv -&gt; kawat (R_w, C_w model Pi) -&gt; beban C_g: tau_Elmore = R_drv * (C_self + C_w + C_g) + R_w * (0,5*C_w + C_g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter (R_drv = 2 kOhm, C_self = 2 fF) menggerakkan beban C_g = 10 fF melalui jalur Metal-1 sepanjang 100 um (R_w = 500 Ohm, C_w = 20 fF). Menggunakan model Pi: tau = 2000*(2 + 20 + 10)e-15 + 500*(10 + 10)e-15 = 64 ps + 10 ps = 74 ps, sehingga t_pd ~ 0,69 * 74 = 51,1 ps. Latihan: Hitung kesalahan (error) jika resistansi kawat R_w = 500 Ohm diabaikan dan kawat dimodelkan sebagai kapasitor lumped murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk interkoneksi lokal/menengah ber-RC; efek induktansi saluran transmisi (RLC) dan repeater bus global dibahas pada Physical Design (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi model kapasitas kawat tetap yang membatasi Logical Effort pada Subbab 9.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tunda kawat terdistribusi sebagai 0,69 * R_w * C_w (terlalu besar 2x lipat); pada jalur RC terdistribusi seragam tanpa beban ujung, faktor Elmore-nya adalah 0,5 * R_w * C_w sehingga t_pd ~ 0,35 * R_w * C_w.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi Parameter R_eff dan C_g Model Elmore terhadap Simulasi SPICE</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan prosedur empiris mengekstrak R_eff dan C_eff agar model tangan Elmore cocok dalam galat &lt; 10% terhadap simulasi BSIM4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkalibrasi nilai R_eff,n, R_eff,p, dan C_g per mikrometer lebar transistor dari dua titik simulasi SPICE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi C_g per um dari pengukuran waktu tunda terhadap dua nilai kapasitansi beban berbeda: slope = dt_pd / dC_L = 0,69 * R_eff.</li>
    <li>Ekstraksi C_self dari perpotongan sumbu (intercept) C_L = 0.</li>
    <li>Perbandingan akurasi model RC terkalibrasi terhadap SPICE untuk gerbang kompleks.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 8 (§8.4.4–§8.4.5); Sutherland, Sproull, &amp; Harris (1999), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi RC adalah proses pencocokan parameter linier R_eff dan C_self dari kemiringan dan titik potong kurva t_pd(C_L) hasil simulasi transien non-linier SPICE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_eff = (t_pd(C_2) - t_pd(C_1)) / (0,69 * (C_2 - C_1)); C_self = t_pd(0) / (0,69 * R_eff).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simulasi SPICE inverter dengan W_n = 1 um menghasilkan t_pHL = 18 ps pada C_ext = 10 fF dan t_pHL = 38,7 ps pada C_ext = 25 fF. Kemiringan kurva = (38,7 - 18) / 15 = 1,38 ps/fF = 1,38 kOhm. Maka R_eff,n = 1,38 / 0,69 = 2,00 kOhm, dan pada C_ext = 10 fF diperoleh t_pHL(0) = 18 - 1,38*10 = 4,2 ps -&gt; C_self = 4,2 / 1,38 = 3,04 fF. Latihan: Ulangi kalibrasi untuk t_pLH jika terukur 22 ps pada 10 fF dan 46,84 ps pada 25 fF.</p>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi harus dilakukan per sudut PVT dan pada input slew nominal yang representatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan mempersiapkan pembaca untuk prosedur simulasi SPICE di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrak R_eff dari kurva DC V_DS / I_D pada satu titik saja; nilai DC statik tidak mencerminkan rata-rata arus selama ayunan transien dinamis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pass Transistor Logic (PTL) dan Transmission Gate (TG)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas keluarga logika saklar seri menggunakan transistor tunggal (nMOS pass transistor) maupun pasangan paralel komplementer (transmission gate), termasuk analisis degradasi tegangan ambang, resistansi paralel, dan rangkaian pemulih level.</p>

  <details>
  <summary><h3>A. Prinsip Pass Transistor nMOS Tunggal dan Penurunan Tegangan Ambang (V_DD - V_tn)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah perilaku pengisian dan pengosongan kapasitor beban melalui satu saklar nMOS seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tegangan keluaran maksimum pada pass transistor nMOS (termasuk koreksi body effect) serta menjelaskan bahaya mengalirkan sinyal terdegradasi ke gerbang lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>nMOS melewatkan logika '0' secara kuat (hingga 0 V), namun melewatkan logika '1' secara lemah (berhenti saat V_out = V_DD - V_tn(V_out)).</li>
    <li>Pengaruh body effect (V_SB = V_out &gt; 0) yang membuat penurunan tegangan lebih besar dari V_t0.</li>
    <li>Konsekuensi fatal menyambungkan keluaran '1' lemah ke gate pass transistor berikutnya (kehilangan 2*V_tn) atau ke inverter CMOS (arus statis pMOS menyala).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.3); Weste &amp; Harris (2011), Bab 2 (§2.5.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pass transistor logic (PTL) menggunakan terminal Source/Drain sebagai masukan sinyal dan Gate sebagai sinyal kendali seleksi, berbeda dari CMOS statik di mana Source selalu terhubung ke rel catu V_DD/GND.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas atas pengisian melalui nMOS dengan V_G = V_DD dan V_B = 0: V_out,max = V_DD - [V_t0 + gamma * (sqrt(2*phi_F + V_out,max) - sqrt(2*phi_F))].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V_DD = 1,8 V, V_t0 = 0,40 V, gamma = 0,45 V^0,5, dan 2*phi_F = 0,70 V, jika V_G = V_DD = 1,8 V dan masukan = 1,8 V: tebakan awal V_out = 1,40 V memberi V_tn(1,40) = 0,40 + 0,45*(sqrt(2,10) - sqrt(0,70)) = 0,40 + 0,45*(1,449 - 0,837) = 0,675 V -&gt; V_out = 1,8 - 0,675 = 1,125 V (iterasi lanjut konvergen di ~1,16 V, tepatnya 1,163 V). Jika 1,163 V masuk ke inverter penerima dengan |V_tp| = 0,45 V (ambang mati pMOS = 1,35 V), pMOS tetap menyala dan membocorkan arus statis! Latihan: Hitung konvergensi V_out,max hingga galat &lt; 5 mV untuk kasus di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis di sini hanya untuk pass transistor nMOS tunggal; penggunaan pMOS tunggal (lemah di '0') mengikuti prinsip dual yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan persamaan body effect dari Subbab 2.C dan memotivasi kebutuhan Transmission Gate (Subbab 11.B) serta Level Restorer (Subbab 11.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dua pass transistor nMOS secara berantai dari keluaran yang satu ke gate yang lain; hal ini dapat menurunkan tegangan hingga di bawah ambang logika.</p>

  </details>

  <details>
  <summary><h3>B. Transmission Gate (TG) Komplementer dan Karakteristik Resistansi Paralel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana pasangan paralel nMOS dan pMOS dengan sinyal kendali S dan S' menghilangkan degradasi tegangan ambang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memplot resistansi ekivalen R_TG(V_out) sepanjang ayunan 0 hingga V_DD dan membuktikan ayunan rail-to-rail penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja TG: saat S=1 dan S'=0, nMOS aktif kuat untuk V_out rendah (0 hingga V_DD - V_tn) sementara pMOS aktif kuat untuk V_out tinggi (|V_tp| hingga V_DD).</li>
    <li>Kurva resistansi paralel R_TG = R_n || R_p yang relatif konstan di seluruh rentang tegangan 0 hingga V_DD.</li>
    <li>Persyaratan sinyal kendali komplementer (S dan S') serta kerentanan terhadap clock/control skew.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.3); Weste &amp; Harris (2011), Bab 1 (§1.4.6) &amp; Bab 9 (§9.2.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmission Gate (TG) adalah saklar dua-arah (bidirectional) yang dibentuk oleh satu nMOS dan satu pMOS terhubung paralel pada Source dan Drain-nya, dikendalikan oleh sinyal S (ke gate nMOS) dan S' (ke gate pMOS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_TG(V_out) = (R_n(V_out) * R_p(V_out)) / (R_n(V_out) + R_p(V_out)). Untuk ukuran W_n = W_p (atau W_p ~ 1,5–2 W_n), R_TG kira-kira bernilai konstan ~ R_eff,n di tengah rentang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada TG berukuran W_n = 1 um, W_p = 2 um (V_DD = 1,8 V, V_tn = |V_tp| = 0,45 V): saat V_out = 0,2 V, nMOS di wilayah linear (R_n ~ 2,1 kOhm) dan pMOS cut-off -&gt; R_TG = 2,1 kOhm; saat V_out = 0,9 V, kedua transistor di saturasi/linear (R_n ~ 3,8 kOhm, R_p ~ 4,0 kOhm) -&gt; R_TG = 3,8 || 4,0 = 1,95 kOhm; saat V_out = 1,6 V, pMOS linear (R_p ~ 2,2 kOhm) dan nMOS cut-off -&gt; R_TG = 2,2 kOhm. Hasilnya R_TG stabil di ~2 kOhm dengan ayunan penuh 0–1,8 V! Latihan: Analisis apa yang terjadi jika V_DD diturunkan menjadi 0,70 V saat V_tn = |V_tp| = 0,45 V (apakah masih ada wilayah di mana keduanya mati bersamaan di tengah ayunan?).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas saklar transmisi analog presisi rendah-distorsi (bootstrapped switch) untuk ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Menghilangkan masalah threshold drop dari Subbab 11.A dan menjadi blok bangunan MUX serta XOR pada Subbab 11.C–D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan TG tanpa menyertakan inverter pembangkit S' dalam hitungan biaya transistor atau lupa bahwa TG tidak memulihkan sinyal (non-restoring) jika dirangkai seri tanpa buffer.</p>

  </details>

  <details>
  <summary><h3>C. Perancangan Multiplexer 2:1 dan 4:1 Berbasis Transmission Gate vs CMOS Statik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan implementasi MUX berbasis TG terhadap MUX berbasis gerbang AOI22/OAI statik dari segi jumlah transistor, tunda, dan kapasitansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang MUX 2:1 dan 4:1 menggunakan TG (6T/8T dan 16T/20T) serta membandingkan kinerjanya terhadap implementasi CMOS statik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MUX 2:1 berbasis TG inverting (hanya 4 transistor TG + 2 transistor inverter selektor S' + opsional inverter keluaran = 6 atau 8 transistor), dibanding 12 transistor pada NAND2-NAND2-NAND2+INV.</li>
    <li>Perhatian penting pada MUX berbasis TG: resistansi pengemudi di hulu (upstream driver) ikut masuk ke dalam rantai seri RC sehingga menunda sinyal jika berantai panjang.</li>
    <li>Pencegahan tabrakan selektor saat S dan S' memiliki skew waktu kedatangan (make-before-break vs break-before-make).</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 9 (§9.2.2) &amp; Bab 11; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MUX berbasis Transmission Gate menyeleksi salah satu dari beberapa masukan data dengan mengaktifkan tepat satu TG dan mematikan TG lainnya, sehingga simpul keluaran tidak pernah mengambang maupun mengalami kontensi DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda rantai k MUX-TG seri sebelum buffer: t_pd = 0,69 * sum_{i=0}^{k-1} (R_drv + i * R_TG) * C_int + 0,69 * (R_drv + k * R_TG) * C_L dengan C_int sebagai kapasitansi simpul di depan tiap tingkat TG dan C_L sebagai total kapasitansi simpul keluaran akhir (tumbuh kuadratik O(k^2) terhadap jumlah tingkat seri k!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MUX 4:1 dapat dibangun dalam dua tingkat pohon TG (total 6 buah TG = 12T + 2 inverter selektor 4T = 16T, atau 18T dengan inverter keluaran). Jika R_drv = 2 kOhm, tiap TG memiliki R_TG = 2 kOhm dan C_int = 4 fF, dan C_L = 12 fF: tunda Elmore melalui 2 TG seri adalah 0,69 * [2000*4 + 4000*4 + 6000*12]*1e-15 = 0,69 * 96 ps = 66,2 ps. Jika dirangkai 6 tingkat TG tanpa buffer, tunda melonjak &gt; 400 ps! Latihan: Bandingkan jumlah transistor dan beban masukan selektor S antara MUX 2:1 TG (6T + 2T inv) dan MUX 2:1 AOI22 (8T + 2T inv + 2T inv S').</p>

  <h4>Batas Cakupan</h4>
  <p>MUX lebar untuk LUT FPGA dibahas di Buku 07; fokus di sini pada sel MUX standar ASIC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan aturan praktis menyisipkan inverter/buffer setiap 2–3 tingkat TG dan menjadi dasar desain D-latch pada Subbab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kedua jalur masukan data A dan B terhubung langsung ke luar sel tanpa isolasi buffer ketika sel MUX dipakai sebagai sel standar ber-input banyak; variasi impedansi sumber A dan B mengubah waktu tunda sel secara tidak terduga.</p>

  </details>

  <details>
  <summary><h3>D. Implementasi XOR/XNOR Efisien dan D-Latch Berbasis Transmission Gate</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan efisiensi luar biasa TG dalam membangun gerbang XOR/XNOR 6-transistor serta elemen penyimpan statik dasar (D-Latch).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema XOR2/XNOR2 6-transistor dan D-Latch berbasis TG serta membedakan versi restoring vs non-restoring.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>XOR2 berbasis TG 6-transistor (2T inverter B-&gt;B', 2T TG yang dikontrol B/B' melewatkan A, dan 2T pass/inverter tambahan) — lebih ringkas daripada 10T–12T CMOS statik.</li>
    <li>Konstruksi D-Latch statik berbasis dua TG dan dua inverter loop umpan balik (master/slave building block) dengan pemutusan jalur umpan balik saat transparan.</li>
    <li>Kebutuhan isolasi keluaran (buffered output) agar beban luar tidak merusak isi latch saat fasa hold.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.3) &amp; Bab 7 (§7.3); Weste &amp; Harris (2011), Bab 9–10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>XOR berbasis TG memandang fungsi A XOR B sebagai multiplexer terkendali B: jika B = 0 keluaran adalah A, jika B = 1 keluaran adalah A' (atau menggunakan passthrough B melalui TG saat A=0 dan inverter A saat A=1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A XOR B = B'.A + B.A'. Pada D-Latch TG: saat CLK = 1, TG_1 ON (menyalurkan D ke Q') dan TG_2 (jalur feedback) OFF; saat CLK = 0, TG_1 OFF dan TG_2 ON (mengunci Q' melalui loop 2 inverter).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada XOR2 TG 6-transistor (membutuhkan A, A', B, atau versi 8T dengan inverter B-&gt;B'): saat B = 0 (B' = 1), TG atas ON menyalurkan A langsung ke Y; saat B = 1 (B' = 0), pasangan nMOS-pMOS bawah (dengan source terhubung ke B/B' dan gate ke A) membalik A menjadi A' ke Y — total hanya 6 transistor (dengan inverter B-&gt;B' sudah termasuk, atau 8T dengan buffer keluaran). Latihan: Telusuri kondisi semua 6 transistor XOR tersebut untuk keempat kombinasi (A, B) in {00, 01, 10, 11}.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain flip-flop sekuensial lengkap dan metastabilitas timing dibahas di Buku 03 dan Buku 06; di sini D-Latch hanya dibahas sebagai aplikasi langsung sel TG.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan XOR statik (Subbab 7.D) dan menjadi bahan perbandingan terhadap CPL di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat D-Latch feedback dengan inverter lemah tanpa memutus jalur feedback saat penulisan; jika tanpa TG pemutus (jammed latch), ukuran inverter masukan harus jauh lebih besar agar mampu mengalahkan feedback (ratioed contention).</p>

  </details>

  <details>
  <summary><h3>E. Teknik Level Restoration (Keeper pMOS), Aturan Anti-Floating Node, dan Penyelarasan Kaskade PTL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan aturan desain wajib agar rangkaian PTL nMOS-only dapat bekerja andal tanpa bocor arus statis di gerbang penerima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rangkaian level restorer pMOS pada keluaran PTL serta menghitung rasio ukuran minimum agar pulldown nMOS tetap mampu mengalahkan keeper.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja level restorer: satu pMOS lemah (umpan balik dari keluaran inverter ke simpul masukannya) menarik simpul V_X dari V_DD - V_tn naik penuh ke V_DD.</li>
    <li>Syarat rasio sizing saat menarik V_X ke '0': arus pulldown rantai PTL + pengemudi harus jauh lebih kuat dari arus keeper pMOS (rasio resistansi keeper &gt;= 4–10 kali R_PDN).</li>
    <li>Aturan desain PTL wajib: tidak ada simpul mengambang pada kombinasi input mana pun, dan maksimal 2–3 pass transistor seri sebelum restorasi.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.3); Kang, Leblebici, &amp; Kim (2015), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Level restorer adalah transistor pMOS lemah (berukuran panjang kanal L &gt; L_min atau lebar W kecil) yang gerbangnya dikendalikan oleh keluaran inverter penyangga untuk memulihkan level '1' terdegradasi (V_DD - V_tn) kembali penuh ke V_DD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat V_X hendak ditarik ke 0 oleh rantai nMOS PTL (resistansi total R_PTL_chain), pembagi tegangan dengan pMOS keeper (resistansi R_keep) harus menjaga V_X &lt; V_M(inverter). Dengan R_keep &gt;= 5 * R_PTL_chain, titik trip terlewati dengan aman dan keeper segera mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur PTL 2-nMOS seri (R_PTL = 3 kOhm) menggerakkan inverter (V_M = 0,85 V pada V_DD = 1,8 V) yang dilengkapi pMOS level restorer. Agar V_X saat transisi 1-&gt;0 turun jauh di bawah 0,85 V dengan margin aman (mis. &lt;= 0,30 V saat keeper masih aktif), dibutuhkan pembagi tegangan R_PTL / (R_PTL + R_keep) &lt;= 0,30 / 1,80 = 1/6, sehingga R_keep &gt;= 5 * R_PTL = 15 kOhm. Jika nMOS PTL memakai L = 180 nm, W = 1 um (R ~ 1,5 kOhm/buah), maka keeper pMOS dibuat dengan W = 0,25 um dan L = 0,54 um (panjang 3x L_min). Latihan: Hitung apa yang terjadi jika keeper dibuat terlalu kuat (R_keep = 2 kOhm): buktikan rangkaian gagal beralih ke '0'.</p>

  <h4>Batas Cakupan</h4>
  <p>Keeper untuk logika dinamik/Domino memiliki pertimbangan tambahan (noise vs speed) yang dibahas pada Bab 13.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menjadi jembatan ke CPL/SRPL pada Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pMOS ukuran minimum L_min sebagai level restorer tanpa memperpanjang L; keeper yang terlalu kuat menyebabkan kegagalan fungsional (stuck-at-1) pada sudut proses SF (Slow nMOS, Fast pMOS).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keluarga Logika Rasio (Ratioed Logic), Pseudo-nMOS, dan DCVSL</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji keluarga logika yang mengganti jaringan PUN penuh dengan beban tunggal atau pasangan cross-coupled untuk memangkas kapasitansi masukan dan jumlah transistor, beserta konsekuensi kontensi statis dan aturan penentuan rasionya.</p>

  <details>
  <summary><h3>A. Konsep Dasar Ratioed Logic dan Trade-Off Kontensi Arus Statis vs Kapasitansi Masukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan filosofi ratioless (CMOS statik) terhadap ratioed logic di mana kebenaran logika V_OL bergantung pada rasio ukuran transistor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan mendasar antara gerbang ratioless dan ratioed serta mengkuantifikasi pengurangan beban masukan dan penalti daya statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa gerbang dengan N masukan pada ratioed logic hanya membutuhkan N + 1 transistor (bukan 2N).</li>
    <li>Pengurangan dramatic logical effort masukan karena transistor masukan hanya menggerakkan nMOS PDN (tidak ada pMOS berkapasitansi besar di setiap pin).</li>
    <li>Munculnya arus statis konstan saat keluaran berada di kondisi LOW ('0') dan ketergantungan V_OL terhadap rasio beta_n / beta_p.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.2); Weste &amp; Harris (2011), Bab 9 (§9.2.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ratioed logic adalah keluarga rangkaian MOS di mana jaringan pull-down aktif bekerja melawan perangkat pull-up yang selalu aktif (atau aktif bersyarat) sehingga tegangan keluaran rendah V_OL tidak mencapai 0 V dan nilainya ditentukan oleh rasio kekuatan (W/L) pulldown terhadap pullup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gerbang NOR N-masukan: jumlah transistor CMOS statik = 2N, sedangkan pseudo-nMOS = N + 1. Kapasitansi masukan turun dari (W_n + N*W_p) menjadi hanya W_n (penghematan &gt; 70% untuk N besar!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gerbang NOR8 (8 masukan), CMOS statik membutuhkan 16 transistor dengan 8 pMOS seri berukuran sangat lebar (8 * 2 = 16x per pin!), menghasilkan beban input 17 unit per pin. Sebaliknya, NOR8 pseudo-nMOS hanya memakai 9 transistor (8 nMOS paralel + 1 pMOS beban selalu ON), dan beban tiap input hanya 1 unit nMOS (atau ~2 unit jika nMOS diperbesar 2x)! Namun saat salah satu masukan bernilai '1', arus statis mengalir terus melalui pMOS beban. Latihan: Hitung jumlah transistor dan total lebar gerbang masukan untuk fungsi AOI442 dalam CMOS statik vs pseudo-nMOS.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada beban pMOS (pseudo-nMOS) dan varian diferensial/pass-transistor; beban resistor poli atau depletion-nMOS klasik hanya disinggung sebagai latar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar bagi perancangan kuantitatif pseudo-nMOS (Subbab 12.B) dan penghapusan arus statis melalui DCVSL (Subbab 12.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gerbang ratioed secara bebas pada jalur ber-duty-cycle keluaran LOW tinggi tanpa memperhitungkan anggaran daya statis.</p>

  </details>

  <details>
  <summary><h3>B. Gerbang Pseudo-nMOS: Perhitungan Rasio Sizing untuk Menjamin V_OL dan Margin Derau</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan persamaan arus untuk menentukan ukuran pMOS beban agar V_OL berada jauh di bawah V_IL gerbang berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung V_OL secara analitis pada gerbang pseudo-nMOS serta menentukan rasio ukuran (W/L)_n / (W/L)_p untuk memenuhi target V_OL dan NM_L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyetaraan arus I_Dn(linear) = I_Dp(saturasi) saat keluaran berada di kondisi mantap V_out = V_OL.</li>
    <li>Penurunan rasio beta_n / beta_p minimum agar V_OL &lt;= 0,1 * V_DD (tipikal beta_n / beta_p &gt;= 4–8, atau lebar W_n / W_p ~ 2–4).</li>
    <li>Perhitungan t_pLH (ditarik oleh pMOS lemah tunggal) yang jauh lebih lambat dari t_pHL serta logical effort pseudo-nMOS (g_up vs g_down).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.2); Kang, Leblebici, &amp; Kim (2015), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang pseudo-nMOS adalah implementasi ratioed logic yang menggunakan satu transistor pMOS dengan gate terhubung permanen ke GND (selalu ON) sebagai beban jaringan PDN nMOS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi keluaran V_out = V_OL (nMOS di wilayah linear, pMOS di saturasi karena V_SD,p = V_DD - V_OL &gt; V_DD - |V_tp|): k'_n (W/L)_n * [(V_DD - V_tn)V_OL - 0,5 V_OL^2] = 0,5 * k'_p (W/L)_p * (V_DD - |V_tp|)^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter pseudo-nMOS memiliki V_DD = 1,8 V, V_tn = |V_tp| = 0,40 V, k'_n = 200 uA/V^2, k'_p = 80 uA/V^2, dan (W/L)_n = 4. Tentukan (W/L)_p maksimum agar V_OL &lt;= 0,18 V (10% V_DD). Sisi kiri: I_Dn = 200*(4)*[(1,4)*0,18 - 0,5*(0,18^2)] = 800*(0,252 - 0,0162) = 188,6 uA. Sisi kanan: I_Dp = 0,5 * 80 * (W/L)_p * (1,4^2) = 78,4 * (W/L)_p. Maka (W/L)_p &lt;= 188,6 / 78,4 = 2,40 (biasanya dipilih lebih kecil lagi, misalnya 1,0–1,5 untuk menjaga margin di sudut SF!). Latihan: Hitung V_OL jika (W/L)_p = 1,2 dan (W/L)_n = 4 serta hitung daya statis ketika keluaran LOW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak cocok untuk tegangan suplai sangat rendah (mendekati V_t) karena sensitivitas V_OL terhadap variasi proses meningkat tajam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perbandingan terhadap DCVSL (Subbab 12.C) yang menghilangkan daya statisnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio pMOS/nMOS = 2 seperti CMOS statik pada gerbang pseudo-nMOS; rasio itu menyebabkan V_OL mendekati V_DD/2 dan gerbang gagal mencapai logika '0' yang valid.</p>

  </details>

  <details>
  <summary><h3>C. Differential Cascode Voltage Switch Logic (DCVSL): Penghapusan Daya Statis via Cross-Coupled pMOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah arsitektur logika diferensial DCVSL (Heller et al., 1984) yang mempertahankan keunggulan input nMOS-only tanpa kebocoran arus DC statis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pasangan pohon PDN komplementer untuk gerbang DCVSL (mis. AND/NAND, XOR/XNOR) dan menganalisis mekanisme switching kait (latch) pMOS-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur DCVSL: dua jaringan PDN nMOS yang saling komplementer (mengimplementasikan F dan F') dengan pasangan pMOS cross-coupled di atasnya.</li>
    <li>Penghapusan daya statis: setelah simpul jatuh ke GND, pMOS pasangannya terbuka penuh ke V_DD dan pMOS sisi aktif terputus (V_SG = 0).</li>
    <li>Berbagi cabang transistor (shared transistor tree) pada PDN diferensial untuk fungsi kompleks seperti XOR/XNOR (hanya butuh 8 transistor total untuk XOR+XNOR!).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.2); Weste &amp; Harris (2011), Bab 9 (§9.2.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DCVSL (Differential Cascode Voltage Switch Logic) adalah keluarga logika dual-rail ratioed di mana sepasang pMOS silang (cross-coupled) memulihkan ayunan penuh rail-to-rail dan memutus arus statis setelah transisi selesai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah transistor XOR/XNOR dalam DCVSL dengan pohon nMOS berbagi: 2 pMOS cross-coupled + 6 nMOS pohon diferensial = 8 transistor (menghasilkan sekaligus Q = A XOR B dan Q' = A XNOR B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gerbang DCVSL AND/NAND (masukan A, B, A', B'): PDN kiri (keluaran OUT_bar = (A.B)') terdiri atas A seri B; PDN kanan (keluaran OUT = A.B) terdiri atas A' paralel B'. Saat A=1, B=1: PDN kiri konduktif menarik OUT_bar ke 0 V, yang kemudian menyalakan pMOS kanan untuk menarik OUT ke V_DD; OUT = V_DD mematikan pMOS kiri sehingga arus statis nol! Namun selama transisi berlangsung, PDN kiri harus mengalahkan pMOS kiri yang masih ON (tetap butuh ratio sizing!). Latihan: Gambarlah pohon PDN berbagi untuk DCVSL XOR/XNOR dan telusuri transisi dari (0,0) ke (0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan sinyal masukan dalam bentuk diferensial (A dan A'), sehingga menggandakan jumlah jalur kabel perutean.</p>

  <h4>Keterkaitan</h4>
  <p>Menghilangkan kelemahan arus statis Subbab 12.B dan menjadi pembanding terhadap CPL di Subbab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira DCVSL tidak memiliki kontensi sama sekali; meskipun arus DC nol di kondisi mantap, kontensi sesaat tetap terjadi saat pergantian state sehingga nMOS PDN harus cukup kuat mengalahkan pMOS cross-coupled.</p>

  </details>

  <details>
  <summary><h3>D. Complementary Pass-Transistor Logic (CPL) dan Swing-Restored Pass-Transistor Logic (SRPL)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas keluarga logika pass-transistor diferensial berkecepatan tinggi yang memadukan jaringan selektor nMOS ganda dengan pemulih level.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang gerbang AND/NAND, OR/NOR, dan XOR/XNOR dalam gaya CPL serta menjelaskan perbedaan pemulihannya dibanding SRPL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur CPL: dua jaringan pass-transistor nMOS simetris yang menerima sinyal dan komplemennya, diikuti sepasang inverter keluaran (dan cross-coupled pMOS keeper).</li>
    <li>Keseragaman topologi CPL: gerbang AND/NAND, OR/NOR, dan XOR/XNOR semuanya memakai tepat 4 nMOS + 2 inverter (+ 2 pMOS keeper).</li>
    <li>Perbedaan CPL (output melewati inverter buffer, isolasi beban baik) vs SRPL (output langsung dari simpul pass-transistor dengan latch inverter silang, lebih rentan terhadap beban kapasitif luar).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.2.3); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPL (Complementary Pass-Transistor Logic) adalah keluarga logika dual-rail yang menggunakan pohon saklar nMOS murni untuk mengevaluasi fungsi logika beserta komplemennya secara simultan, lalu memulihkan level tegangan dan mengisolasi beban melalui inverter keluaran dengan keeper.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Topologi universal CPL 2-input (keluaran F dan F'): cabang F memakai nMOS1 (drain=A, gate=B) paralel nMOS2 (drain=C_in, gate=B'), di mana untuk AND/NAND C_in = B (atau GND/A), untuk XOR/XNOR cabang F memakai drain=A (gate=B') paralel drain=A' (gate=B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada CPL XOR/XNOR: rel atas (menghasilkan (A XOR B)') diberi pasangan nMOS drain=A' (gate=B') paralel drain=A (gate=B), dan setelah inverter menjadi A XOR B; rel bawah memakai drain=A (gate=B') paralel drain=A' (gate=B), dan setelah inverter menjadi (A XOR B)'. Saat (A,B)=(1,0) dengan komplemen (A',B')=(0,1): rel atas dengan B'=1 memilih drain=A'=0 (0 V kuat), sedangkan rel bawah dengan B'=1 memilih drain=A=1 (V_DD - V_tn), lalu keeper pMOS di rel bawah memulihkan ke V_DD penuh, sehingga setelah inverter keluarannya 1 (XOR) dan 0 (XNOR). Latihan: Rancang topologi CPL untuk menghasilkan AND2 dan NAND2 sekaligus dengan 4 nMOS pass + 2 inverter.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gaya logika bipolar-CMOS (BiCMOS) atau ECL yang sudah ditinggalkan pada SoC digital modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep PTL (Bab 11) dan pemulihan diferensial cross-coupled (Subbab 12.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan keeper pMOS pada CPL; tanpa keeper, simpul '1' lemah (V_DD - V_tn) membuat pMOS pada inverter keluaran tetap menyala sebagian dan membocorkan arus statis besar.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Ratioed Logic Dipilih Dibanding CMOS Statik: Analisis Daya, Area, dan Margin</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum matriks keputusan rekayasa untuk memilih gaya logika statik, pseudo-nMOS, DCVSL, atau CPL dalam desain blok nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dan memilih keluarga logika terbaik berdasarkan kriteria fan-in, kebutuhan sinyal diferensial, batas daya statis, dan keandalan pada sudut PVT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan pseudo-nMOS pada decoder ROM/PLA atau gerbang NOR ber-fan-in sangat lebar (&gt;= 8) di mana kondisi aktif jarang terjadi (low duty cycle).</li>
    <li>Keunggulan DCVSL/CPL pada blok aritmetika berkecepatan tinggi yang secara alami membutuhkan keluaran diferensial (mis. tree multiplier atau ALU).</li>
    <li>Alasan dominasi CMOS statik pada 95%+ sel standar modern: ketahanan terhadap penskalaan V_DD rendah, variasi proses tinggi, dan daya statis rendah.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.4); Weste &amp; Harris (2011), Bab 9 (§9.2–§9.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks pemilihan keluarga logika mengevaluasi trade-off antara kompleksitas jumlah transistor, kapasitas masukan (logical effort), daya statis vs dinamis, sensitivitas variasi proses, dan kebutuhan routing diferensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria break-even daya pseudo-nMOS vs CMOS statik: P_stat(pseudo) = D_LOW * V_DD * I_OL harus lebih kecil dari penghematan daya dinamis Delta P_dyn = Delta C_in * V_DD^2 * alpha * f_clk agar pseudo-nMOS efisien secara energi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah decoder alamat 6-bit (64 baris NOR6) hanya memiliki 1 baris yang keluaran-nya HIGH dan 63 baris yang LOW setiap saat. Jika seluruh 64 baris dibuat dengan pseudo-nMOS (V_DD = 1,2 V, I_OL = 80 uA per baris), 63 baris yang LOW akan membocorkan 63 * 1,2 V * 80 uA = 6,05 mW terus-menerus! Sebaliknya, pada baris yang hampir selalu HIGH (misalnya hit-detector CAM yang 99% waktunya bernilai '1'/miss jika di-precharge atau NAND), arus statis jarang mengalir. Latihan: Evaluasi apakah gerbang NOR16 pada jalur frekuensi 2 GHz lebih baik memakai pseudo-nMOS atau pohon CMOS statik bila duty-cycle keluaran LOW adalah 5% dan I_OL = 50 uA.</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan tingkat sistem seperti pilihan keluarga memori SRAM 6T/8T dibahas di sub-bidang memori terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantarkan ke keluarga logika berdetak (clocked) pada Bab 13 (Logika Dinamik &amp; Domino).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih CPL atau pseudo-nMOS di proses FinFET sub-16 nm hanya demi menghemat transistor; pada teknologi modern biaya routing kawat diferensial dan sensitivitas rasio di sudut PVT jauh lebih mahal daripada luas transistor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Logika Dinamik, Domino Logic, dan Fenomena Charge Sharing</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas logika dinamis berdetak dua fasa (precharge dan evaluate), masalah kaskade non-monoton, arsitektur Domino Logic, analisis dan mitigasi charge sharing, serta kerentanan kebocoran dan derau.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Dua Fasa (Precharge dan Evaluate) pada Gerbang Dinamik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan arsitektur gerbang dinamik nMOS-PDN dengan transistor precharge pMOS dan transistor footer nMOS yang dikendalikan clock phi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan operasi fasa precharge dan evaluate pada gerbang dinamik serta menghitung penurunan logical effort-nya dibanding CMOS statik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fasa precharge (phi = 0): pMOS atas aktif mengisi simpul dinamis Z ke V_DD, sementara footer nMOS mati mencegah jalur hubung singkat ke GND.</li>
    <li>Fasa evaluate (phi = 1): pMOS precharge mati, footer nMOS menyala; Z hanya dapat turun ke 0 jika PDN konduktif (atau tetap di V_DD sebagai muatan kapasitif).</li>
    <li>Keunggulan kecepatan: bebas kontensi, jumlah transistor N + 2, dan logical effort sangat rendah (g &lt; 1, misalnya g_NAND2_dyn = 2/3 atau 3/3 dengan footer).</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.3.1); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang logika dinamik menyimpan keadaan logika sementara dalam bentuk muatan pada kapasitansi simpul keluaran selama fasa evaluasi, dengan menggunakan sinyal clock untuk bergantian melakukan prapengisian (precharge) dan evaluasi bersyarat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gerbang NAND2 dinamik ber-footer (ukuran PDN + footer setara resistansi inverter 1x -&gt; masing-masing nMOS berukuran 3x): kapasitansi masukan per pin menjadi C_in = 3 unit sehingga untuk 3 nMOS seri (A, B, footer) diperoleh g_dyn = 3/3 = 1,0 (bandingkan NAND2 statik g = 4/3 = 1,33). Tanpa footer (footless): g_dyn = 2/3 = 0,67!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang NOR4 dinamik (4 nMOS paralel ukuran 2x + 1 footer ukuran 2x + 1 pMOS precharge ukuran 1x): setiap masukan hanya melihat 1 transistor nMOS berukuran 2x, sedangkan inverter acuan 1x (W_n=1, W_p=2) memiliki C_in = 3x. Dengan kekuatan pulldown setara inverter 1x (2 nMOS seri: input + footer masing-masing 2x), logical effort NOR4 dinamik hanya g = 2/3 = 0,67 — dibandingkan g = 9/3 = 3,0 pada NOR4 CMOS statik (4,5 kali lebih ringan!). Latihan: Hitung logical effort dan parasitic delay dari NAND3 dinamik dengan dan tanpa transistor footer.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan logika dinamik untuk perancangan sel sekuensial (TSPC flip-flop) dibahas di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keunggulan input kapasitif rendah seperti ratioed logic (Bab 12) tanpa arus statis DC, namun memunculkan masalah kaskade (Subbab 13.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan footer transistor pada tingkat pertama gerbang dinamik tanpa menjamin bahwa seluruh masukan berada di '0' selama fasa precharge; tanpa jaminan itu, terjadi hubung singkat langsung dari V_DD ke GND saat phi = 0.</p>

  </details>

  <details>
  <summary><h3>B. Masalah Kaskade Gerbang Dinamik (Monotonicity Rule) dan Kegagalan Evaluasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan mengapa dua gerbang dinamik murni tidak boleh disambung langsung secara berurutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendemonstrasikan terjadinya hilangnya muatan palsu (false discharge) ketika gerbang dinamik menerima masukan yang bertransisi 1-&gt;0 selama fasa evaluasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan monotonisitas (monotonicity rule): selama fasa evaluasi (phi = 1), masukan gerbang dinamik nMOS hanya boleh stabil atau bertransisi naik (0-&gt;1), tidak boleh pernah turun (1-&gt;0).</li>
    <li>Bukti kegagalan kaskade langsung: saat precharge (phi=0), simpul Z1 terisi ke V_DD (=1), sehingga pada awal evaluasi (phi=1) nMOS pada gerbang ke-2 langsung menyala dan mulai mengosongkan Z2 sebelum Z1 selesai turun ke 0!</li>
    <li>Karena Z2 adalah simpul dinamik tanpa pull-up saat phi=1, muatan Z2 yang terlanjur hilang tidak dapat dipulihkan hingga siklus precharge berikutnya.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.3.2); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan monotonisitas gerbang dinamik menuntut agar seluruh sinyal masukan ke jaringan PDN nMOS bersifat monotonically rising (hanya 0-&gt;0 atau 0-&gt;1) selama jendela evaluasi berlangsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu kegagalan kaskade: jika tunda gerbang 1 (t_pHL,1) lebih besar dari waktu yang dibutuhkan gerbang 2 untuk menurunkan Z2 di bawah V_M (atau V_tn), kesalahan logis permanen terjadi di siklus tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua inverter dinamik disambung langsung (Z1 masuk ke gate nMOS inverter 2 untuk menghasilkan Z2). Selama precharge (phi=0), Z1=1 dan Z2=1. Misalkan masukan In = 1 (sehingga semestinya Z1=0 dan Z2=1). Saat phi naik ke 1: Z1 mulai turun dari V_DD ke 0 (memakan 25 ps), tetapi pada t = 0..15 ps tegangan Z1 masih &gt; V_tn sehingga nMOS tingkat 2 ikut menyala dan mengosongkan Z2 sebagian atau penuh ke 0 V! Akibatnya Z2 rusak permanen menjadi 0 padahal seharusnya 1. Latihan: Jelaskan skenario serupa jika sebuah gerbang CMOS statik NAND2 disisipkan di antara gerbang dinamik 1 dan 2 (apakah aman?).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk dinamik nMOS PDN; aturan berlawanan (monotonically falling) berlaku untuk dinamik pMOS PUN (Subbab 13.F).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung lahirnya Domino Logic pada Subbab 13.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran Z dinamis langsung ke gerbang dinamik lain atau ke rangkaian logika non-inverting yang dapat menghasilkan tepi turun saat phi = 1.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur Domino Logic dan Penyisipan Inverter Statik (Non-Inverting)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana penambahan inverter statik di keluaran setiap gerbang dinamik memulihkan sifat monotonik dan memungkinkan kaskade berkecepatan tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rantai Domino Logic multi-tingkat, menghitung logical effort total per pasang (dinamik + inverter), dan mengenali keterbatasan sifat non-inverting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur Domino Logic (Krambeck et al., 1982): gerbang dinamik nMOS-PDN diikuti oleh inverter statik ber-rasio skewed-high (pMOS lebih kuat agar transisi 0-&gt;1 cepat).</li>
    <li>Mengapa aturan monotonisitas terpenuhi: selama precharge Z=1 sehingga keluaran inverter Out=0; selama evaluasi Z hanya bisa tetap 1 atau turun ke 0, sehingga Out hanya bisa tetap 0 atau naik 0-&gt;1!</li>
    <li>Keterbatasan utama Domino: setiap gerbang hanya menghasilkan fungsi non-inverting (AND, OR, Buffer), sehingga membutuhkan dual-rail Domino bila butuh inversi.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.3.2); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domino Logic adalah gaya logika dinamis di mana setiap tingkat terdiri atas gerbang evaluasi nMOS dinamis yang diikuti inverter statik; penamaan 'domino' berasal dari efek berantai transisi 0-&gt;1 yang merambat seperti jatuhnya deretan kartu domino selama fasa evaluasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skewed inverter pada Domino: rasio W_p/W_n dibuat lebih besar (HI-skew, misal W_p = 2–3 * W_n atau bahkan W_p = 4 * W_n) karena inverter hanya perlu cepat pada transisi naik (Z turun -&gt; Out naik) saat evaluasi, sedangkan transisi turun terjadi saat precharge.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang Domino AND2 terdiri atas NAND2 dinamik ber-footer (2 nMOS seri + footer masing-masing ukuran 3x -&gt; C_in = 3) diikuti oleh HI-skew inverter (W_n=1, W_p=4 -&gt; C_in,inv = 5, sedangkan pMOS-nya 2x lebih kuat dari inverter standar sehingga ukuran gerbang dinamik cukup diperkecil). Pada rantai 4 tingkat Domino, saat phi=0 semua keluaran antar-tingkat berreset ke 0 dalam satu siklus precharge paralel, lalu saat phi=1 sinyal 0-&gt;1 merambat berurutan hanya melewati tepi cepat tiap tingkat. Latihan: Rancang fungsi Domino untuk Y = (A.B + C.D) dan hitung total transistornya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik clock delayed domino atau skewed-clocking tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah kaskade Subbab 13.B dan membawa kita ke masalah charge sharing pada Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai inverter simetris atau LO-skew pada keluaran gerbang Domino; hal itu memperlambat transisi kritis 0-&gt;1 saat fasa evaluasi.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Charge Sharing pada Simpul Internal dan Mitigasinya (Keeper &amp; Secondary Precharge)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan persamaan konservasi muatan saat simpul internal tak bermuatan terhubung ke simpul dinamis Z selama fasa evaluasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan tegangan Delta V_Z akibat charge sharing pada gerbang dinamik serta merancang secondary precharge atau keeper pMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme charge sharing: selama precharge Z terisi ke V_DD sementara simpul internal C_a di bawah transistor atas berada di 0 V; saat evaluasi jika transistor atas menyala (sementara transistor bawah tetap mati), muatan C_Z terbagi ke C_a.</li>
    <li>Dua kasus konservasi muatan: kasus C_a kecil (Delta V_Z &lt; V_tn sehingga V_a mentok cut-off di V_DD - V_tn dan V_Z,akhir = V_DD - (C_a / C_Z) * (V_DD - V_tn)) dan kasus C_a besar (Delta V_Z &gt;= V_tn sehingga V_a tetap di bawah V_DD - V_tn dan kedua simpul setimbang pada V_Z,akhir = V_DD * C_Z / (C_Z + C_a)).</li>
    <li>Tiga solusi pencegahan: menambahkan pMOS keeper lemah, precharge simpul internal (secondary precharge), dan menaikkan rasio C_Z / C_a.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.3.1); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Charge sharing (berbagi muatan) adalah redistribusi muatan listrik dari kapasitor keluaran dinamik C_Z ke kapasitansi parasitik simpul internal C_a ketika transistor penghubungnya menyala tanpa adanya jalur ke GND.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena gerbang nMOS seri atas terhubung ke V_DD dan V_a &lt;= V_Z (sehingga simpul a berperan sebagai Source), nMOS mati saat V_a mencapai V_DD - V_tn. Untuk kasus C_a kecil (ketika Delta V_Z &lt; V_tn, yakni V_DD * C_Z / (C_Z + C_a) &gt; V_DD - V_tn), simpul a berhenti di V_DD - V_tn sehingga Q_awal = C_Z*V_DD = C_Z*V_Z,akhir + C_a*(V_DD - V_tn) memberi V_Z,akhir = V_DD - (C_a / C_Z) * (V_DD - V_tn) dan Delta V_Z = (C_a / C_Z) * (V_DD - V_tn). Untuk kasus C_a besar (ketika Delta V_Z &gt;= V_tn), nMOS tetap ON penuh hingga kedua simpul setimbang pada V_Z,akhir = V_DD * C_Z / (C_Z + C_a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang dinamik (V_DD = 1,8 V, V_tn = 0,40 V) memiliki C_Z = 20 fF. Kasus 1 (C_a besar = 10 fF, awalnya 0 V): saat nMOS atas menyala (bawah tetap mati), kesetimbangan memberi V_Z,akhir = 1,8 * 20 / (20 + 10) = 1,20 V (Delta V_Z = 0,60 V &gt;= 0,40 V; karena V_GS = 1,8 - 1,20 = 0,60 V &gt; V_tn, nMOS tetap ON hingga setimbang di 1,20 V). Kasus 2 (C_a kecil = 4 fF): nilai kesetimbangan 1,8 * 20 / 24 = 1,50 V &gt; V_DD - V_tn (1,40 V), sehingga nMOS cut-off saat V_a mencapai 1,40 V dan menghasilkan V_Z,akhir = 1,8 - (4/20) * (1,8 - 0,40) = 1,52 V. Latihan: Hitung V_Z,akhir jika C_Z = 20 fF dan terdapat dua simpul internal C_a1 = 8 fF serta C_a2 = 8 fF yang sama-sama kosong dan terhubung saat evaluasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek charge sharing juga muncul secara ringan pada gerbang statik namun tidak merusak level logika mantap karena PUN tetap aktif; pada dinamik sifatnya fatal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis keandalan gerbang Domino Subbab 13.C dan menggunakan prinsip rasio keeper dari Subbab 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan nMOS seri atas cut-off pada V_Z - V_tn alih-alih V_DD - V_tn, atau menerapkan rumus kesetimbangan V_DD * C_Z / (C_Z + C_a) pada kasus C_a kecil ketika V_a sudah mentok cut-off di V_DD - V_tn.</p>

  </details>

  <details>
  <summary><h3>E. Kebocoran Subthreshold, Clock Feedthrough, dan Noise Sensitivity pada Logika Dinamik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah kerentanan gerbang dinamik terhadap hilangnya muatan akibat arus bocor dan kopling kapasitif di era nanometer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu retensi maksimum (atau frekuensi clock minimum) gerbang dinamik akibat kebocoran subambang serta merancang keeper untuk menahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya muatan C_Z akibat arus bocor subambang PDN pada fasa evaluasi ketika semua masukan idealnya '0' (worst-case pada NOR lebar!).</li>
    <li>Clock feedthrough melalui kapasitansi tumpang tindih C_gd transistor precharge saat phi naik 0-&gt;1 (mendorong V_Z di atas V_DD atau menariknya turun saat phi turun).</li>
    <li>Rendahnya ambang switching gerbang dinamik (V_M_dinamik = V_tn, hanya ~0,3–0,4 V, jauh di bawah V_DD/2!) yang membuat logika dinamik sangat peka terhadap derau crosstalk.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.3.1); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas frekuensi minimum f_min logika dinamik adalah frekuensi clock terendah agar muatan pada simpul dinamis C_Z tidak merosot di bawah V_IH gerbang penerima akibat arus bocor selama satu setengah periode evaluasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu retensi maksimum tanpa keeper: t_hold,max = (C_Z * Delta V_max) / I_leak,total, sehingga f_min = 1 / (2 * t_hold,max). Contoh dengan keeper: arus keeper I_keep harus melebihi I_leak,worst_case pada sudut proses Fast-nMOS Hot (FF, 125 C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gerbang NOR16 dinamik (tanpa keeper) memiliki C_Z = 25 fF, toleransi drop maksimum Delta V_max = 0,25 V pada V_DD = 1,0 V, dan tiap cabang nMOS membocorkan 150 nA pada 125 C (total I_leak = 16 * 150 nA = 2,4 uA). Waktu retensi hanya t_hold,max = (25e-15 * 0,25) / 2,4e-6 = 2,60 ns, sehingga clock tidak boleh berhenti atau turun di bawah f_min = 1 / (2 * 2,60 ns) = 192 MHz! Oleh karena itu keeper pMOS wajib dipasang pada teknologi &lt; 130 nm. Latihan: Tentukan ukuran minimum keeper pMOS yang dibutuhkan untuk mengimbangi I_leak = 2,4 uA dengan faktor keamanan 3x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur clock-gating tingkat sistem untuk menjaga f_min; fokus pada ketahanan sel dinamik tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika kebocoran Bab 2.D dengan batas keandalan Domino pada teknologi lanjut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan clock (clock gating) saat fasa evaluasi (phi = 1) pada gerbang dinamik tanpa keeper; clock pada Domino harus selalu dihentikan pada fasa precharge (phi = 0).</p>

  </details>

  <details>
  <summary><h3>F. Dual-Rail Domino dan np-CMOS (Zipper) untuk Fungsi Inversi dan Kecepatan Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas dua solusi utama terhadap keterbatasan non-inverting Domino Logic standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang gerbang Dual-Rail Domino (AND/NAND, XOR/XNOR) dan menjelaskan cara kerja np-CMOS (NORA) yang mengganti inverter dengan tahap evaluasi pMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dual-Rail Domino: membangun dua gerbang dinamik paralel untuk menghasilkan Y dan Y' secara simultan (menggunakan masukan diferensial A, A', B, B').</li>
    <li>Keunggulan Dual-Rail Domino: mampu merealisasikan gerbang apa pun (termasuk XOR dan MUX) dalam 1 tingkat Domino tanpa melanggar aturan monotonisitas.</li>
    <li>np-CMOS (NORA / Zipper): menyelingi tahap nMOS-PDN (dievaluasi saat phi=1) dengan tahap pMOS-PUN (dievaluasi saat phi'=0) secara langsung tanpa inverter perantara.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6 (§6.3.3); Weste &amp; Harris (2011), Bab 9 (§9.2.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dual-Rail Domino adalah teknik logika dinamis diferensial yang menyediakan baik fungsi asli maupun komplemennya pada setiap tingkat, sedangkan np-CMOS menyambungkan gerbang dinamis nMOS dan pMOS secara bergantian dengan clock komplementer phi dan phi'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Dual-Rail Domino: selama precharge (phi=0), kedua keluaran (Out_T, Out_F) bernilai 0; selama evaluate (phi=1), tepat satu dari keduanya bertransisi 0-&gt;1 (monoton!). Pada np-CMOS: keluaran tahap nMOS (precharged ke 1, turun 1-&gt;0 saat evaluasi) menggerakkan tahap pMOS (precharged ke 0, naik 0-&gt;1 saat evaluasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Dual-Rail Domino XOR2: cabang Y (Out_T) memakai PDN (A.B' + A'.B), cabang Y' (Out_F) memakai PDN (A.B + A'.B'), masing-masing diikuti inverter statik dan keeper. Saat phi=0: kedua simpul dinamik = 1, sehingga (Out_T, Out_F) = (0,0). Saat phi=1 dengan (A,B)=(1,0) -&gt; (A',B')=(0,1): cabang PDN (A.B') menyala menarik simpul dinamik Y ke 0, sehingga Out_T naik 0-&gt;1 sementara Out_F tetap 0. Latihan: Verifikasi keamanan monotonisitas pada kaskade np-CMOS 3-tingkat (n-blok -&gt; p-blok -&gt; n-blok).</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi pipelining NORA tingkat register dibahas pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan melengkapi spektrum seluruh keluarga logika CMOS tingkat gerbang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan np-CMOS selalu lebih cepat dari Domino; karena tahap pMOS memiliki mobilitas lubang lebih rendah dan logical effort lebih besar, np-CMOS jarang mengungguli Domino nMOS-only pada prosesor berkecepatan tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Gerbang Khusus: Tristate Buffer, Schmitt Trigger, dan Level Shifter</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada sel gerbang khusus yang krusial dalam integrasi IC digital: pengendali bus tiga keadaan (tristate), penolak derau ber-histeresis (Schmitt trigger), pengubah domain tegangan (level shifter), serta sel clock gating dan buffer beban berat.</p>

  <details>
  <summary><h3>A. Perancangan Tristate Inverter dan Tristate Buffer untuk Bus Bersama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah topologi gerbang tiga-keadaan (0, 1, dan High-Z) serta syarat pencegahan bus contention.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema tristate inverter 4-transistor dan tristate buffer 6-transistor serta menentukan urutan penempatan transistor enable terhadap masukan data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi tristate inverter (C^2MOS-like): dua transistor kendali EN/EN' ditambahkan seri dengan pasangan nMOS/pMOS masukan data A.</li>
    <li>Penempatan transistor data A lebih dekat ke keluaran (atau sebaliknya) dan dampaknya terhadap kapasitansi beban serta charge sharing saat High-Z.</li>
    <li>Risiko bus contention (dua driver aktif berlawanan pada bus yang sama) akibat skew sinyal enable dan alternatif multiplexer bus on-chip.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.4.7) &amp; Bab 9; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tristate buffer/inverter adalah gerbang yang memiliki keadaan keluaran ketiga berupa impedansi tinggi (High-Z) ketika sinyal aktif EN bernilai tidak aktif, memutus baik jalur pull-up maupun pull-down secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Logical effort tristate inverter dengan 2 transistor seri di PUN dan 2 di PDN (masing-masing berukuran 2x untuk nMOS dan 4x untuk pMOS): g_A = (2+4)/3 = 2,0 per pin (jika EN juga dihitung dengan ukuran sama).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bus 1-bit yang dikendarai oleh 4 buah tristate inverter, ketika EN_1 = 1 dan EN_2..4 = 0, hanya driver 1 yang aktif sementara tiga lainnya dalam kondisi High-Z (menyumbang hanya kapasitansi difusi drain C_db, bukan konduktansi). Namun jika EN_1 turun terlambat 50 ps saat EN_2 sudah naik (overlap 50 ps dengan Data_1 = 1 dan Data_2 = 0), terjadi arus hubung singkat bus contention sebesar V_DD / (R_p1 + R_n2) selama 50 ps! Latihan: Gambarlah skema tristate non-inverting buffer (NAND + NOR + pMOS/nMOS keluaran) yang mencegah kedua transistor keluaran aktif saat EN = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol arbitrasi bus tingkat sistem (AXI/AHB); fokus pada rangkaian transistor sel tristate.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen inti pada sel I/O dua arah dan pembanding terhadap MUX berbasis TG di Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tristate bus di dalam inti ASIC modern tanpa proteksi non-overlapping enable; pada SoC modern, MUX statik lebih disukai untuk bus internal demi menghindari kondisi High-Z mengambang.</p>

  </details>

  <details>
  <summary><h3>B. Schmitt Trigger CMOS: Umpan Balik Positif untuk Histeresis Tegangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis rangkaian Schmitt trigger CMOS 6-transistor yang menghasilkan dua ambang switching berbeda (V_T+ dan V_T-) untuk menolak derau pada sinyal lambat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tegangan ambang naik V_T+ dan ambang turun V_T- pada Schmitt trigger CMOS 6-transistor serta merancang lebar histeresis V_H.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa inverter standar gagal pada sinyal masukan lambat berderau (memicu osilasi/chattering keluaran di sekitar V_M).</li>
    <li>Topologi klasik Schmitt trigger CMOS 6-transistor (Dokic / Steyaert): dua nMOS seri (N1, N2) dengan transistor umpan balik N3 menarik simpul tengah ke V_DD saat V_out = V_DD, serta simetri pMOS (P1, P2, P3).</li>
    <li>Penurunan rumus V_T+ (saat V_in naik) dan V_T- (saat V_in turun) dari rasio beta_N1 / beta_N3.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 7 (§7.6); Baker (2019), Bab 18.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Schmitt trigger CMOS adalah gerbang pembalik ber-histeresis yang memiliki ambang transisi naik lebih tinggi (V_T+ &gt; V_M) dan ambang transisi turun lebih rendah (V_T- &lt; V_M), membentuk lebar histeresis V_H = V_T+ - V_T-.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk transisi naik (saat V_out masih = V_DD, N3 aktif menarik simpul tengah X mendekati V_DD - V_tn): V_T+ dicapai saat N1 mulai mengalahkan N3 sehingga V_X turun ke V_tn -&gt; V_T+ = (V_DD + sqrt(beta_1/beta_3) * V_tn) / (1 + sqrt(beta_1/beta_3)) (atau varian eksak ketika X = V_T+ - V_tn). Semakin besar beta_3 relatif terhadap beta_1, semakin tinggi V_T+ dan semakin lebar histeresisnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Schmitt trigger 6T dengan V_DD = 1,8 V dan V_tn = |V_tp| = 0,40 V, jika rasio beta_1 / beta_3 = 1,0: saat V_in naik menuju titik trip V_T+, N2 mulai konduktif pada V_X = V_T+ - V_tn; penyetaraan arus saturasi N1 dan N3 memberikan V_T+ = (1,8 + 1*0,40) / (1 + 1) = 1,10 V (jauh di atas V_M = 0,90 V!). Secara simetris dengan beta_P1/beta_P3 = 1, diperoleh V_T- = 0,70 V, sehingga lebar histeresis V_H = 1,10 - 0,70 = 0,40 V. Latihan: Tentukan rasio beta_1 / beta_3 agar V_T+ = 1,25 V pada V_DD = 1,8 V, V_tn = 0,40 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian komparator analog diferensial dengan histeresis arus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketahanan derau melampaui batas margin derau statik inverter pada Subbab 3.D dan sesuai spesifikasi opsional JEDEC JESD8-7A (Subbab 1.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang rasio umpan balik terlalu kuat (beta_3 &gt;&gt; beta_1) sehingga V_T+ melebihi V_DD atau V_T- turun di bawah 0 V, yang membuat gerbang terkunci permanen.</p>

  </details>

  <details>
  <summary><h3>C. Level Shifter Antar-Domain Tegangan (V_DDL ke V_DDH) Tanpa Kebocoran Statis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merancang sel pengubah level tegangan dari domain inti bertegangan rendah (mis. 0,9 V) ke domain I/O atau domain kinerja tinggi (mis. 1,8 V).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya menghubungkan sinyal V_DDL langsung ke gerbang V_DDH serta merancang level shifter cross-coupled yang bebas arus statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa sinyal 0,9 V tidak dapat langsung menggerakkan inverter 1,8 V: saat masukan = 0,9 V, pMOS 1,8 V (|V_tp| = 0,45 V) memiliki V_SG = 0,9 V &gt; 0,45 V sehingga tetap aktif dan membocorkan arus DC!</li>
    <li>Arsitektur Differential Cross-Coupled Voltage Level Shifter (DCVS-LS): pasangan nMOS masukan (domain V_DDL) melawan pasangan pMOS cross-coupled (domain V_DDH).</li>
    <li>Persyaratan sizing rasio (contention resolution) agar nMOS ber-V_GS = V_DDL mampu membalik latch pMOS ber-V_DDH (atau penambahan transistor pelepas muatan / current-limiter).</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 5 (§5.3.4); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Level shifter (penggeser level) adalah sel antarmuka yang menerjemahkan ayunan sinyal logika dari domain catu tegangan rendah (0–V_DDL) ke domain catu tegangan tinggi (0–V_DDH) sambil menjaga arus statis nol di kondisi mantap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pembalikan state pada DCVS-LS: arus saturasi nMOS pada V_GS = V_DDL harus melebihi arus pMOS cross-coupled pada V_SG = V_DDH, menuntut (W/L)_n / (W/L)_p &gt; (mu_p / mu_n) * ((V_DDH - |V_tp|) / (V_DDL - V_tn))^alpha.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah sinyal dari V_DDL = 0,9 V ke V_DDH = 1,8 V (V_tn = |V_tp| = 0,40 V, mu_n/mu_p = 2, alpha = 1,3): rasio overdrive adalah (1,8 - 0,4)/(0,9 - 0,4) = 1,4 / 0,5 = 2,8. Maka syarat minimum (W/L)_n / (W/L)_p &gt; 0,5 * (2,8)^1,3 = 0,5 * 3,81 = 1,91; secara praktis dipilih W_n / W_p = 4 hingga 6 agar dapat beralih andal di sudut proses SF. Latihan: Hitung mengapa penurunan V_DDL ke 0,6 V terhadap V_DDH = 1,8 V sering memerlukan level shifter dua-tahap atau arsitektur Wilson current-mirror.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas level shifter tegangan tinggi &gt; 5 V (LDMOS/DMOS); fokus pada antarmuka inti-ke-I/O CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah kompatibilitas tegangan JEDEC yang diperkenalkan pada Subbab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan inverter biasa sebagai pengganti level shifter saat naik dari V_DDL ke V_DDH; sebaliknya, turun dari V_DDH ke V_DDL cukup memakai inverter bertoleransi tegangan V_DDH (selama oksida tahan).</p>

  </details>

  <details>
  <summary><h3>D. Integrated Clock Gating (ICG) Cell Tingkat Gerbang Bebas Glitch</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah struktur internal sel ICG standar yang digunakan untuk memutus distribusi sinyal clock ke blok non-aktif secara aman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan clock gating berbasis gerbang AND sederhana (rentan glitch) dari sel ICG berbasis latch-AND yang bebas glitch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya menggabungkan EN dan CLK dengan gerbang AND2 biasa: jika EN berubah saat CLK = 1, muncul pulsa clock terpotong (runt pulse / glitch) yang merusak flip-flop.</li>
    <li>Arsitektur ICG: D-Latch negatif (aktif rendah saat CLK = 0) menangkap sinyal EN, kemudian keluarannya di-AND-kan dengan CLK.</li>
    <li>Keunggulan latch aktif-rendah: sinyal enable yang masuk ke gerbang AND selalu stabil sepanjang seluruh fasa CLK = 1.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 5 (§5.5.3) &amp; Bab 10; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrated Clock Gating (ICG) cell adalah sel standar khusus yang menggabungkan sebuah latch sensitif-level-rendah dan sebuah gerbang AND2 (atau NOR2) untuk menghasilkan sinyal clock tergerbang GCLK = CLK . EN_latched tanpa memotong lebar pulsa clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan fungsional ICG (positive-edge clocked system): Q_latch = EN saat CLK = 0, dan menahan nilai saat CLK = 1; GCLK = CLK AND Q_latch. Waktu setup EN mengacu pada tepi turun CLK (bukan tepi naik!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah blok memiliki sinyal CLK berperiode 2 ns (1 ns HIGH, 1 ns LOW). Jika EN naik pada t = 0,4 ns (saat CLK = 1), pada gerbang AND2 biasa GCLK akan langsung naik pada t = 0,4 ns dan turun pada t = 1,0 ns (menghasilkan pulsa sempit 0,6 ns!). Pada sel ICG, karena latch transparan hanya saat CLK = 0, kenaikan EN pada t = 0,4 ns tertahan hingga CLK turun ke 0 pada t = 1,0 ns, lalu diteruskan bersih pada siklus CLK = 1 berikutnya (t = 2,0..3,0 ns) dengan lebar penuh 1,0 ns. Latihan: Rancang versi ICG untuk sistem negative-edge (clock berhenti di HIGH) menggunakan latch aktif-tinggi dan gerbang OR2.</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi penyisipan clock gating otomatis pada kode RTL dibahas pada Buku 03 dan Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan elemen D-Latch TG dari Subbab 11.D untuk aplikasi penghematan daya dinamis Bab 5.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gerbang AND2 standar untuk mematikan clock pada desain ASIC; hal ini hampir pasti menimbulkan pelanggaran lebar pulsa minimum dan glitch pada clock.</p>

  </details>

  <details>
  <summary><h3>E. Sel Buffer, Repeater, dan Driver Beban Tinggi pada Library Sel Standar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan desain sel buffer non-inverting (BUF_X4, BUF_X8, BUF_X16) serta sel clock buffer simetris (CKBUF) dalam library sel standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan desain buffer data biasa (BUF) dengan clock buffer simetris (CKBUF) dan menghitung ukuran rantai internalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa sel BUF dibangun dari dua inverter dengan ukuran meningkat (mis. 1x -&gt; 4x) agar pin masukan tetap ringan sementara daya dorong keluaran tinggi.</li>
    <li>Perbedaan kritis CKBUF vs BUF: CKBUF disetel dengan rasio P/N presisi agar t_pHL = t_pLH (zero duty-cycle distortion) dan memiliki rise/fall time simetris.</li>
    <li>Penggunaan multi-finger transistor (lipatan gerbang) pada sel driver besar (X8, X16) agar muat dalam tinggi rel standar sel.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.5) &amp; Bab 6 (§6.4.2); Baker (2019), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buffer penggerak tinggi adalah sel dua-tingkat non-inverting (INV1 -&gt; INV2) dengan faktor pembesaran internal u ~ 3–4, sedangkan clock buffer simetris (CKBUF) adalah varian ber-rasio seimbang untuk meminimalkan distorsi siklus kerja (duty-cycle distortion) pada pohon clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Distorsi duty cycle per tingkat inverter: Delta_DC = |t_pHL - t_pLH|. Jika ketidakseimbangan per tingkat 10 ps dan pohon clock melewati 10 tingkat BUF tak-simetris, distorsi terakumulasi menjadi 100 ps (10% pada clock 1 GHz!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sel standar BUF_X16 memiliki kapasitansi masukan 4 fF dan keluaran setara 16x inverter standar (C_in,total = 64 fF di tingkat kedua). Dengan rantai dua inverter internal (1x -&gt; 4x -&gt; 16x atau 2x -&gt; 16x): jika dipilih 2-tingkat (1x -&gt; 16x, stage effort = 16), tunda internalnya tinggi; jika dibuat 2-tingkat optimal (tingkat 1 berukuran 1x dengan C_in = 4 fF menggerakkan tingkat 2 berukuran 4x yang kemudian menggerakkan beban luar setara 16x), stage effort seimbang di f = 4. Latihan: Hitung jumlah finger paralel untuk transistor pMOS selebar total 12 um jika tinggi maksimal 1 finger pada sel standar adalah 1,5 um.</p>

  <h4>Batas Cakupan</h4>
  <p>Penempatan fisik repeater di sepanjang jalur global chip dibahas di Buku 08 (Physical Design).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan mengaplikasikan langsung optimasi rantai inverter (Subbab 4.D) dan simetri P/N (Subbab 8.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sel data BUF_X8 biasa pada jalur distribusi clock utama; perbedaan kecil antara t_pHL dan t_pLH pada sel data dapat menyempitkan pulsa clock hingga gagal mengunci flip-flop.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Integritas Sinyal, Derau, Crosstalk, dan Keandalan Tingkat Gerbang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada fenomena degradasi integritas sinyal dan keandalan fisik yang memengaruhi operasi gerbang CMOS: power/ground bounce, capacitive crosstalk, latch-up SCR parasitik, penuaan NBTI/HCI, dan gangguan radiasi SET.</p>

  <details>
  <summary><h3>A. Power/Ground Bounce (Simultaneous Switching Noise) pada Rel Catu Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis lonjakan tegangan L di/dt pada rel catu daya dan ground akibat pengosongan/pengisian arus cepat secara serentak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplitudo ground bounce Delta V_GND dari induktansi parasitik L dan laju perubahan arus di/dt serta merancang kapasitor dekopling lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal induktansi L pada kawat ikat paket (bondwire) dan jaringan distribusi daya on-chip.</li>
    <li>Dampak ground bounce: menaikkan potensial GND lokal sehingga V_GS gerbang tenang turun (melambat) atau memicu false switching pada penerima eksternal.</li>
    <li>Mitigasi tingkat gerbang: slew rate limiting pada driver besar, staggered switching, dan penyisipan sel decap (decoupling capacitor).</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.3) &amp; Bab 13; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simultaneous Switching Noise (SSN) atau power/ground bounce adalah fluktuasi tegangan sementara pada rel V_DD atau V_SS (Delta V = L * dI/dt) ketika banyak gerbang atau driver I/O bertransisi pada saat bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Delta V_bounce = L_eff * N * (dI_single / dt) + I_total * R_rail. Jika muatan dekopling disediakan oleh kapasitor lokal C_decap untuk mengizinkan riak maksimum Delta V_max, dibutuhkan C_decap &gt;= (N * C_L * V_DD) / Delta V_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Delapan driver keluaran beralih 1-&gt;0 secara bersamaan, masing-masing menarik arus puncak 15 mA dalam waktu naik arus dt = 150 ps melalui induktansi ground bersama L_gnd = 1,2 nH. Laju total dI/dt = 8 * (15e-3 / 150e-12) = 0,8 A/ns = 8e8 A/s. Ground bounce mencapai Delta V = 1,2e-9 * 8e8 = 0,96 V! Pada V_DD = 1,8 V, lonjakan 0,96 V melampaui NM_L dan dapat membalik gerbang tenang! Latihan: Hitung kapasitansi dekopling lokal C_decap yang diperlukan agar riak tegangan pada beban total 8 * 5 pF = 40 pF (V_DD = 1,8 V) tidak melebihi 90 mV.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain jaringan grid daya global (power grid IR-drop) dibahas dalam Physical Design (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bahaya nyata jika slew dibuat terlalu tajam pada buffer besar (Subbab 14.E) tanpa dekopling.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung margin derau menggunakan nilai GND ideal 0 V mutlak; pada bus paralel berkecepatan tinggi, SSN menyita sebagian besar anggaran NM_L.</p>

  </details>

  <details>
  <summary><h3>B. Capacitive Crosstalk dan Pergeseran Tunda (Miller Coupling Factor)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodelkan kopling kapasitif antar-jalur berdekatan yang menyebabkan pulsa glitch pada jalur diam (victim) maupun percepatan/perlambatan tunda saat aggressor beralih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung puncak tegangan crosstalk pada simpul victim serta menentukan Miller Coupling Factor (MCF = 0, 1, atau 2) untuk analisis tunda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi tegangan kapasitif C_c / (C_c + C_gnd) antara kapasitansi kopling C_c dan kapasitansi ke ground C_gnd, diperparah oleh rasio resistansi driver victim vs aggressor.</li>
    <li>Tiga kasus transisi tetangga: searah (MCF = 0, lebih cepat), victim diam (MCF = 1), berlawanan arah (MCF = 2, paling lambat!).</li>
    <li>Penggunaan perisai (shielding) GND atau memperbesar jarak kawat serta menaikkan kekuatan driver victim.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 6 (§6.3.3, §6.4.3); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 4 &amp; Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Capacitive crosstalk adalah perpindahan muatan melalui kapasitansi antar-konduktor C_c ketika jalur aggressor bertransisi, menghasilkan gangguan tegangan pada jalur victim atau mengubah kapasitansi efektif selama transisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas atas tegangan glitch (aggressor step ideal, victim tertahan oleh R_vic = tak hingga / sangat besar): Delta V_vic = V_DD * (C_c / (C_c + C_gnd)). Kapasitansi efektif kopling: C_eff = MCF * C_c, dengan MCF in [0, 2] (atau hingga ~3 pada kasus ekstrem perbedaan slew).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua jalur berdekatan memiliki C_c = 12 fF dan masing-masing C_gnd = 18 fF pada V_DD = 1,2 V. Jika jalur aggressor bertransisi 0-&gt;1 sangat cepat sementara victim ditahan oleh pengemudi lemah (R_vic besar), puncak glitch teoritis mencapai 1,2 * (12 / (12 + 18)) = 0,48 V (40% V_DD — sangat berbahaya untuk gerbang dinamik dengan V_tn = 0,35 V!). Saat keduanya beralih berlawanan arah, beban efektif kopling adalah 2 * 12 = 24 fF sehingga total beban menjadi 18 + 24 = 42 fF (naik 40% dari kasus statik). Latihan: Hitung total beban efektif pada victim jika aggressor beralih searah.</p>

  <h4>Batas Cakupan</h4>
  <p>Induktif crosstalk pada bus frekuensi multi-GHz berpanjang milimeter dibahas pada analisis interkoneksi global (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kerentanan tinggi gerbang dinamik (Subbab 13.E) terhadap derau kopling dibanding CMOS statik.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai MCF = 1 untuk seluruh perhitungan tunda jalur kritis; kasus berlawanan arah (MCF = 2) wajib dipakai untuk setup worst-case dan MCF = 0 untuk hold best-case.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena Latch-Up Parasitik (SCR p-n-p-n) dan Aturan Guard Ring / Substrate Tap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan struktur tiristor parasitik inheren pada teknologi bulk CMOS serta cara mencegah pemicuan hubung singkat katastropik V_DD-GND.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar rangkaian ekivalen SCR dua-transistor BJT parasitik pada CMOS bulk serta merancang penempatan tap sumur/substrat dan guard ring.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbentuknya BJT parasitik vertikal p-n-p (emitter p+ di n-well, base n-well, collector p-substrate) dan BJT lateral n-p-n (emitter n+, base p-substrate, collector n-well).</li>
    <li>Syarat terjadinya latch-up: produk penguatan arus beta_pnp * beta_npn &gt;= 1 dan jatuh tegangan I_trig * R_well &gt;= 0,7 V atau I_trig * R_sub &gt;= 0,7 V.</li>
    <li>Teknik pencegahan wajib di tingkat sel dan I/O: memperkecil R_well dan R_sub melalui jarak tap rapat (tap-cell), menanam guard ring ganda, dan memakai substrat epitaksial.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.3.6); Baker (2019), Bab 2 &amp; Bab 15.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latch-up adalah kondisi penyalaan tak terkendali tiristor parasitik (p-n-p-n) di dalam struktur bulk CMOS yang membentuk jalur hubung singkat berimpedansi sangat rendah antara V_DD dan GND hingga catu daya dimatikan atau chip terbakar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi pemicuan latch-up: beta_npn * beta_pnp &gt;= 1 + (I_Rw / I_b)..., atau syarat sederhana R_sub * I_sub &gt;= V_BE,on (~0,7 V) dan R_well * I_well &gt;= 0,7 V untuk menyalakan umpan balik positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu sel standar memiliki resistansi jalur sumur n-well ke kontak V_DD terdekat sebesar R_well = 350 Ohm. Jika lonjakan injeksi arus ESD atau overshoot di pin I/O menyuntikkan I_inj = 2,5 mA ke sumur tersebut, jatuh tegangan R_well * I_inj = 350 * 2,5e-3 = 0,875 V (&gt; 0,7 V!), memicu BJT p-n-p menyala dan berisiko memicu latch-up jika beta_npn * beta_pnp &gt;= 1. Dengan menempatkan tap-cell setiap 20 um, R_well turun di bawah 80 Ohm sehingga jatuh tegangan hanya 0,20 V (aman!). Latihan: Jelaskan mengapa teknologi SOI (Silicon-on-Insulator) dan FinFET terisolasi secara alami kebal terhadap latch-up bulk klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sirkuit proteksi ESD primer (diode clamp / GGNMOS) di pad I/O secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisik perangkat bulk dengan aturan tata letak tap-cell pada sel standar di Bab 17.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat sel standar tanpa memperhitungkan jarak maksimum ke well-tap / substrate-tap (tapless cell tanpa menyisipkan tap-cell berkala pada baris sel).</p>

  </details>

  <details>
  <summary><h3>D. Degradasi Keandalan Gerbang: NBTI, PBTI, HCI, dan Electromigration</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas penuaan transistor (aging) selama masa pakai chip yang menggeser tegangan ambang V_t dan memperlambat gerbang CMOS seiring waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mekanisme penuaan NBTI/PBTI (bias statik) dan HCI (pensaklaran aktif) serta menghitung guardband tunda yang diperlukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negative Bias Temperature Instability (NBTI): kenaikan |V_tp| pada pMOS ketika tertekan lama dengan V_GS = -V_DD (V_in = 0) pada suhu tinggi.</li>
    <li>Positive Bias Temperature Instability (PBTI) pada nMOS ber-dielektrik High-k metal gate (HKMG).</li>
    <li>Hot Carrier Injection (HCI): kerusakan antarmuka oksida akibat elektron berenergi tinggi selama pensaklaran dinamis nMOS, dan Electromigration (EM) pada logam rel catu sel.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.3.1–§7.3.3); Kang, Leblebici, &amp; Kim (2015), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NBTI (Negative Bias Temperature Instability) adalah mekanisme degradasi keandalan utama pada pMOS yang menyebabkan peningkatan bertahap |V_tp| (tipikal 20–50 mV selama 10 tahun operasi) akibat terputusnya ikatan Si-H di antarmuka Si/SiO2 ketika gate diberi bias negatif kontinu pada suhu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertumbuhan pergeseran tegangan ambang NBTI terhadap waktu t mengikuti hukum pangkat: Delta |V_tp|(t) = A * exp(-E_a / kT) * (V_DD)^m * t^n, dengan eksponen waktu n ~ 0,16–0,25. Dampak terhadap tunda: Delta t_p / t_p ~ alpha * Delta |V_tp| / (V_DD - |V_tp|).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu proses 45 nm (V_DD = 1,0 V, |V_tp0| = 0,35 V, alpha = 1,3) mengalami pergeseran NBTI sebesar Delta |V_tp| = 45 mV setelah 10 tahun pada kondisi DC stress terburuk. Overdrive pMOS turun dari 0,65 V menjadi 0,605 V, menyebabkan persentase kenaikan t_pLH sekitar 1,3 * (0,045 / 0,65) = 9,0%. Oleh karena itu library sel harus menyisakan timing guardband ~10% saat sign-off. Latihan: Mengapa sel jalur clock yang terus berosilasi 50% duty cycle mengalami degradasi NBTI lebih ringan daripada gerbang kontrol statik yang terus menahan masukan '0' selama berbulan-bulan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian wafer-level reliability (WLR) di pabrik semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen tambahan pada margin sudut proses (aging corner) di Bab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kelayakan tunda pada kondisi fresh-silicon (t = 0) sudah menjamin chip lolos selama 10 tahun; tanpa margin NBTI/HCI, jalur kritis dapat gagal di tahun ke-3.</p>

  </details>

  <details>
  <summary><h3>E. Single-Event Transient (SET) dan Ketahanan Gerbang terhadap Partikel Bermuatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana tumbukan partikel kosmik atau alfa membangkitkan pulsa tegangan sesaat pada simpul difusi gerbang dan cara mitigasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung muatan kritis Q_crit pada simpul keluaran gerbang CMOS dan menjelaskan faktor-faktor yang memengaruhi sensitivitas terhadap Single-Event Transient (SET).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pengumpulan muatan (drift dan funneling) saat partikel bermuatan menembus sambungan drain terbias balik.</li>
    <li>Definisi muatan kritis Q_crit = C_node * V_trip (atau integrasi arus pulsa untuk membalik simpul melampaui lebar pulsa tunda inersia gerbang penerima).</li>
    <li>Peran redaman listrik (electrical masking), redaman logika (logical masking), dan redaman jendela latch (latching-window masking) pada gerbang CMOS.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.3.4); Kang, Leblebici, &amp; Kim (2015), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Single-Event Transient (SET) adalah pulsa glitch tegangan sementara pada keluaran gerbang kombinasional akibat tumbukan partikel berenergi tinggi (alfa atau neutron kosmik) yang menyuntikkan muatan Q_dep &gt; Q_crit ke simpul drain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi orde pertama muatan kritis: Q_crit ~ C_node * (V_DD / 2) + I_restore * t_pulse, di mana I_restore adalah arus pemulihan dari transistor yang sedang ON (pMOS jika keluaran HIGH, nMOS jika keluaran LOW).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah simpul keluaran inverter kecil memiliki C_node = 4 fF pada V_DD = 1,0 V dan arus pemulihan pMOS I_restore = 120 uA selama pulsa tumbukan berdurasi t_pulse = 50 ps. Muatan kritisnya adalah Q_crit ~ 4e-15 * 0,5 + 120e-6 * 50e-12 = 2 fC + 6 fC = 8 fC. Jika partikel menyuntikkan 15 fC, terbentuk pulsa negatif hingga 0 V; namun jika durasinya lebih sempit dari tunda inersia gerbang penerima (~40 ps), pulsa tersebut dapat teredam secara listrik (electrical masking). Latihan: Bandingkan Q_crit gerbang statik berukuran 4x terhadap simpul dinamik (I_restore = 0 saat evaluasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik mitigasi tingkat sistem seperti Triple Modular Redundancy (TMR) dan ECC memori dibahas pada arsitektur tahan-kesalahan terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menegaskan mengapa gerbang berukuran lebih besar dan CMOS statik jauh lebih tangguh daripada simpul dinamik berkapasitansi kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya memori SRAM/latch (SEU) yang terpengaruh radiasi; pada teknologi &lt; 65 nm dengan tunda gerbang &lt; 20 ps, SET pada gerbang kombinasional juga dapat merambat dan tertangkap oleh flip-flop.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Variasi Proses, Sudut PVT, dan Desain Gerbang CMOS Berbasis Statistik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sumber variasi parameter acak dan sistematis (RDF, LER), pemodelan sudut proses-tegangan-suhu (PVT corners), analisis Monte Carlo pada VTC dan tunda, teknik body biasing, serta dampak kuantisasi FinFET terhadap desain gerbang.</p>

  <details>
  <summary><h3>A. Sumber Variasi Sistematis dan Acak (RDF, LER) pada V_t dan L_eff</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan variasi die-to-die (global/sistematis) dari variasi within-die (lokal/acak) yang merusak kecocokan pasangan transistor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simpangan baku tegangan ambang sigma(V_t) menggunakan hukum Pelgrom berdasarkan luas gerbang W * L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi sistematis (inter-die &amp; intra-die): fluktuasi ketebalan oksida, jarak difusi, efek densitas pola CMP, dan perbedaan panjang saluran L_eff.</li>
    <li>Variasi acak murni: Random Dopant Fluctuation (RDF) akibat jumlah atom dopan diskret di kanal kecil serta Line-Edge Roughness (LER) pada pola gate.</li>
    <li>Hukum Pelgrom (1989): sigma(Delta V_t) = A_Vt / sqrt(W * L), menunjukkan bahwa transistor berukuran minimum mengalami variasi V_t terbesar.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.5); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3 (§3.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Pelgrom menyatakan bahwa varians selisih tegangan ambang antara dua transistor identik berdekatan berbanding terbalik dengan luas aktif kanal (W * L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>sigma(Delta V_t) = A_Vt / sqrt(W * L), dan untuk satu transistor sigma(V_t) = (A_Vt / sqrt(2)) / sqrt(W * L), dengan konstanta Pelgrom A_Vt tipikal ~ 2,5–4,5 mV.um pada teknologi planar CMOS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada teknologi 65 nm dengan A_Vt = 3,5 mV.um, sebuah transistor berukuran minimum L = 0,065 um dan W = 0,15 um memiliki luas W*L = 0,00975 um^2. Maka simpangan baku mismatch pasangan adalah sigma(Delta V_t) = 3,5 / sqrt(0,00975) = 35,4 mV (sehingga deviasi 3-sigma mencapai 106 mV!). Jika luas diperbesar 4 kali (W = 0,30 um, L = 0,13 um), sigma turun separuh menjadi 17,7 mV. Latihan: Hitung peluang (dalam persentase) bahwa selisih V_t pasangan melebihi 70 mV pada ukuran minimum tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi wafer-level di fab; fokus pada pemodelan statistik di tingkat perancangan sel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar statistik bagi penetapan PVT corners (Subbab 16.B) dan simulasi Monte Carlo (Subbab 16.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh transistor di dalam satu chip memiliki V_t yang persis sama; mismatch lokal antar-transistor tetangga sangat menentukan keandalan gerbang ratioed dan level shifter.</p>

  </details>

  <details>
  <summary><h3>B. Sudut Proses, Tegangan, dan Suhu (PVT Corners: SS, TT, FF, SF, FS)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan matriks sudut PVT yang wajib dipenuhi oleh setiap gerbang CMOS dalam desain ASIC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sudut PVT terburuk untuk tunda maksimum (setup), tunda minimum (hold), kebocoran maksimum, dan ketidakseimbangan rasio P/N (SF/FS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti lima sudut proses transistor: TT (Typical-Typical), FF (Fast nMOS, Fast pMOS), SS (Slow-Slow), FS (Fast nMOS, Slow pMOS), dan SF (Slow nMOS, Fast pMOS).</li>
    <li>Kombinasi sudut ekstrem untuk waktu tunda: Setup worst-case (SS, V_DD min, T max atau T min jika temperature inversion); Hold best-case (FF, V_DD max, T min/max).</li>
    <li>Mengapa sudut miring (skewed corners) SF dan FS sangat kritis untuk gerbang rasio, pass-transistor keeper, dan DCVSL.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.2.4); Baker (2019), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PVT corners adalah himpunan kombinasi nilai ekstrem terjamin dari parameter Proses (P: SS/TT/FF/SF/FS), Tegangan catu (V: V_DD +/- 10%), dan Suhu sambungan (T: -40 C hingga +125 C) yang harus dilalui rangkaian tanpa kegagalan fungsional maupun timing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang variasi tunda antar-sudut: t_pd(SS, V_min, T_max) dapat mencapai 2,0–2,8 kali lipat t_pd(FF, V_max, T_min), sedangkan arus bocor I_leak(FF, V_max, 125 C) dapat melonjak 20–50 kali lipat dibanding kondisi TT pada 25 C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menguji gerbang Domino dengan keeper pMOS (Subbab 13.E), dua sudut berlawanan wajib diuji: (1) sudut FS pada 125 C (nMOS sangat cepat/bocor tinggi, pMOS lemah) untuk memastikan keeper cukup kuat menahan kebocoran PDN; (2) sudut SF pada -40 C (nMOS lemah, pMOS keeper sangat kuat) untuk memastikan PDN masih mampu menarik simpul dinamis turun ke 0 V tanpa terjebak! Latihan: Tentukan sudut PVT yang paling berbahaya untuk (a) margin derau NM_L inverter simetris dan (b) ground bounce pada bus driver.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi library sudut PVT ke dalam alur STA multi-corner multi-mode (MCMM) dibahas di Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efek suhu (Subbab 2.E) dan variasi proses (Subbab 16.A) ke verifikasi SPICE (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mensimulasikan sudut TT, FF, dan SS lalu melupakan sudut miring SF dan FS; banyak kegagalan fungsional pada ratioed logic dan level shifter hanya muncul di SF atau FS.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Sensitivitas Monte Carlo pada VTC dan Tunda Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa desain berbasis sudut (corner-based) terlalu pesimistis untuk variasi acak lokal dan bagaimana simulasi Monte Carlo menggantikannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan analisis worst-case corner dari simulasi Monte Carlo serta menghitung simpangan baku tunda rantai N-gerbang melalui penjumlahan varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa corner SS mengasumsikan seluruh 100% transistor di jalur sama-sama berada di ekor 3-sigma secara serentak (terlalu pesimistis untuk variasi acak within-die).</li>
    <li>Statistik penjumlahan variasi tunda acak di jalur N tingkat identik tak-berkorelasi: sigma_total = sqrt(N) * sigma_gate, sehingga variasi relatif sigma_total / mu_total mengecil seiring 1 / sqrt(N)!</li>
    <li>Prosedur analisis Monte Carlo (N = 1000+ sampel) di SPICE untuk mengukur ekor distribusi V_M, NM_L, NM_H, dan t_pd.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 7 (§7.5.1–§7.5.3); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi Monte Carlo pada gerbang CMOS adalah teknik pengambilan sampel acak parameter transistor (seperti V_t dan L per perangkat) berulang kali sesuai distribusi Gaussian-nya untuk memetakan distribusi statistik tunda, margin derau, dan yield fungsional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rantai N gerbang independen dengan rata-rata mu_g dan simpangan baku acak sigma_g: mu_total = N * mu_g dan sigma_total = sqrt(N) * sigma_g, sehingga koefisien variasi CV_total = sigma_total / mu_total = (sigma_g / mu_g) / sqrt(N).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu inverter tunggal memiliki tunda rata-rata mu_g = 25 ps dengan simpangan baku acak sigma_g = 3,0 ps (CV = 12%). Pada rantai kritis sepanjang N = 16 tingkat, tunda rata-rata menjadi 16 * 25 = 400 ps, namun simpangan baku acak total bukan 16 * 3 = 48 ps, melainkan sqrt(16) * 3,0 = 12,0 ps (CV turun menjadi 12 / 400 = 3%!). Efek perataan statistik (averaging effect) ini mendasari teknik On-Chip Variation (OCV / AOCV). Latihan: Jika suatu chip menuntut yield jalur sebesar 99,87% (batas +3 sigma), bandingkan batas tunda maksimum untuk 16 tingkat memakai metode corner naif (+3*sigma per tingkat) vs metode statistik (+3*sqrt(N)*sigma).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik Advanced OCV / Parametric OCV tingkat chip dibahas pada Buku 06 (Static Timing Analysis).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis sudut PVT Subbab 16.B dan menggunakan parameter Pelgrom dari Subbab 16.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah sampel Monte Carlo terlalu sedikit (mis. 30 run) untuk memprediksi kegagalan langka (5–6 sigma); untuk estimasi yield ekor ekstrem diperlukan ratusan hingga ribuan run atau teknik importance sampling.</p>

  </details>

  <details>
  <summary><h3>D. Body Biasing (Forward dan Reverse Body Bias) untuk Kompensasi Variasi dan Leakage</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas pengaturan aktif potensial terminal Body/Bulk (V_SB != 0) guna menggeser V_t secara dinamis pasca-fabrikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan efek Forward Body Bias (FBB) dan Reverse Body Bias (RBB) terhadap V_t, kecepatan gerbang, arus bocor, dan risiko dioda substrat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reverse Body Bias (RBB: V_Bn &lt; 0 pada nMOS, V_Bp &gt; V_DD pada pMOS): menaikkan |V_t|, memperlambat gerbang, tetapi menekan arus bocor subambang saat mode siaga.</li>
    <li>Forward Body Bias (FBB: V_Bn &gt; 0 sedikit pada nMOS, mis. +0,3 V): menurunkan |V_t| untuk mempercepat jalur lambat (kompensasi sudut SS) dan memperbaiki kemiringan variasi.</li>
    <li>Batas aman FBB (V_BS &lt; 0,5 V) agar dioda sambungan source-body tidak menyala konduktif dan memicu arus bocor atau latch-up, serta kebutuhan teknologi triple-well / FDSOI.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 5 (§5.3.4); Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Body biasing adalah teknik penalaan tegangan ambang V_t setelah chip diproduksi dengan memberikan tegangan bias terpisah pada terminal sumur/substrat relatif terhadap terminal Source.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_tn(V_BS) = V_t0 + gamma * (sqrt(2*phi_F - V_BS) - sqrt(2*phi_F)), di mana V_BS &lt; 0 berarti RBB (V_tn naik) dan V_BS &gt; 0 berarti FBB (V_tn turun). Pada teknologi FDSOI modern, koefisien body bias (~80–100 mV/V) jauh lebih efektif daripada bulk planar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah blok nMOS (V_t0 = 0,40 V, gamma = 0,40 V^0,5, 2*phi_F = 0,70 V, S = 85 mV/dek) diberi Reverse Body Bias V_BS = -1,0 V saat mode tidur. Tegangan ambang naik menjadi V_tn = 0,40 + 0,40 * (sqrt(1,70) - sqrt(0,70)) = 0,40 + 0,40 * (1,304 - 0,837) = 0,587 V (naik 187 mV). Kenaikan V_tn 187 mV ini memangkas arus bocor subambang sebesar 10^(187/85) = 158 kali lipat (meski kenaikan GIDL membatasi penghematan total di kisaran 10–30x pada V_BS ekstrem). Latihan: Hitung penurunan V_tn jika diterapkan Forward Body Bias V_BS = +0,30 V dan pastikan dioda source-body tetap aman (&lt; 0,6 V).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain charge pump pembangkit tegangan negatif on-chip.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan persamaan body effect Subbab 2.C secara produktif untuk mengendalikan kebocoran Subbab 5.D dan sudut proses Subbab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan RBB pada transistor nMOS bulk biasa tanpa isolasi triple-well; pada p-substrate tunggal tanpa deep n-well, menurunkan tegangan substrat akan memengaruhi seluruh chip.</p>

  </details>

  <details>
  <summary><h3>E. Transisi Planar ke FinFET dan Gate-All-Around (GAA): Kuantisasi Lebar Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjembatani teori gerbang CMOS klasik ke node teknologi modern (&lt; 22 nm) di mana lebar kanal tidak lagi kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan sizing lebar W kontinu pada planar vs kuantisasi jumlah fin (N_fin) pada FinFET serta dampaknya terhadap desain rasio gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa planar bulk runtuh di bawah 20 nm (DIBL parah dan S memburuk) dan bagaimana struktur FinFET 3D (tri-gate) serta GAA nanosheet memulihkan kendali elektrostatik (S ~ 65 mV/dek).</li>
    <li>Kuantisasi lebar efektif pada FinFET: W_eff = N_fin * (2 * H_fin + T_fin), sehingga ukuran transistor hanya bisa berupa kelipatan bulat N_fin = 1, 2, 3, ...</li>
    <li>Implikasi pada gerbang rasio dan tata letak: sulitnya membuat keeper sangat lemah (harus menumpuk seri beberapa perangkat L_min atau memakai multi-fin minimum), serta mobilitas pMOS yang mendekati nMOS karena strain SiGe.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 3 (§3.4.4) &amp; Bab 18; Kang, Leblebici, &amp; Kim (2015), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuantisasi lebar (width quantization) pada FinFET adalah pembatasan lebar konduksi efektif transistor menjadi kelipatan diskret dari keliling satu sirip silikon (fin), yaitu W_eff = N_fin * W_fin_unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>W_eff = N_fin * (2 * H_fin + T_fin). Contoh: jika H_fin = 42 nm dan T_fin = 7 nm, maka 1 fin memiliki lebar efektif W_unit = 2(42) + 7 = 91 nm; transistor tidak bisa dibuat selebar 120 nm, melainkan harus memilih 1 fin (91 nm) atau 2 fin (182 nm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam desain keeper lemah atau level shifter pada teknologi FinFET 7 nm (di mana 1 fin adalah ukuran minimum yang diizinkan dan mu_n ~ mu_p ~ 1,1–1,2), perancang tidak dapat lagi mengecilkan lebar W_p menjadi 0,25x dari W_n! Sebagai gantinya, untuk melemahkan keeper pMOS menjadi 1/4 kekuatan nMOS 1-fin, perancang menumpuk 3 atau 4 transistor pMOS 1-fin secara seri (atau memakai transistor High-Vt ber-channel panjang). Latihan: Hitung pilihan rasio W_p / W_n terdekat dari nilai target 1,5 jika kedua transistor hanya tersedia dalam kelipatan integer N_fin in {1, 2, 3, 4}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika fabrikasi etsa sirip atau epitaksi SiGe; fokus pada kendala desain gerbang logika tingkat rangkaian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan memperbarui aturan sizing Bab 8 serta tata letak sel standar Bab 17 untuk era FinFET.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan ukuran transistor pecahan (misalnya W = 1,35x ukuran minimum) dalam skema sel FinFET; ukuran di FinFET wajib berupa jumlah integer fin (atau jumlah lembar nanosheet pada GAA).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tata Letak Tingkat Gerbang: Stick Diagram, Jalur Euler, dan Sel Standar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan bahasan pada penerjemahan skema transistor gerbang CMOS menjadi tata letak fisik tingkat sel menggunakan aturan desain lambda, stick diagram, metode jalur Euler (Euler path), arsitektur sel standar, dan ekstraksi kapasitansi difusi.</p>

  <details>
  <summary><h3>A. Aturan Desain Berbasis Lambda (MOSIS SCMOS) dan Lapisan Dasar Tata Letak CMOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan abstraksi aturan desain geometris berbasis parameter skala lambda untuk menjamin tata letak bebas pelanggaran DRC dasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan desain minimum berbasis lambda (lebar poli, jarak difusi, overlap kontak, dan spasi n-well) pada tata letak gerbang CMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep aturan desain scalable lambda (Mead &amp; Conway 1980; MOSIS SCMOS): L_min = 2*lambda sebagai setengah pitch gerbang.</li>
    <li>Empat aturan DRC inti tingkat gerbang: lebar minimum poli (2*lambda), ekstensi poli melewati difusi (endcap &gt;= 2*lambda), jarak antar-difusi aktif, dan ukuran kontak + surround difusi/logam (2*lambda kotak + 1*lambda margin).</li>
    <li>Pemisahan lapisan n-well (untuk pMOS) dan p-substrate (untuk nMOS) dengan jarak aman antar-sumur.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.5.3) &amp; Bab 3 (§3.3.3); Mead &amp; Conway (1980), Introduction to VLSI Systems, Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan desain berbasis lambda (lambda-based design rules) menormalisasi seluruh dimensi geometris minimum tata letak IC terhadap satu satuan panjang dasar lambda (setengah panjang saluran transistor minimum), sehingga tata letak mudah diskalakan lintas generasi proses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tipikal MOSIS SCMOS: L_gate = 2*lambda; lebar aktif minimum = 3*lambda; ukuran kotak kontak = 2*lambda x 2*lambda dengan overlap logam/aktif &gt;= 1*lambda (total tapak kontak = 4*lambda x 4*lambda); pitch minimum dua gerbang poli dengan kontak di antaranya = 2 + 1 + 2 + 1 + 2 = 8*lambda (tanpa kontak = 2 + 3 + 2 = 7*lambda atau 5*lambda).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses dengan lambda = 0,09 um (teknologi 180 nm, L_min = 2*lambda = 0,18 um), dua transistor nMOS seri yang dipisahkan oleh kontak logam ke simpul tengah membutuhkan jarak pusat-ke-pusat poli minimal adalah 2*lambda (lebar poli) + 2*lambda (jarak poli-kontak kiri) + 2*lambda (lebar kontak) + 2*lambda (jarak kontak-poli kanan) = 8*lambda = 0,72 um. Jika kedua nMOS berbagi difusi TANPA kontak di tengah, jarak pusat-ke-pusat poli turun menjadi 5*lambda = 0,45 um (hemat 37,5%!). Latihan: Hitung lebar minimum sebuah inverter 1x (W_n = 4*lambda, W_p = 8*lambda) beserta rel V_DD/GND selebar 4*lambda.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan desain nanometer modern menggunakan aturan berbasis mikron/nanometer dengan gridded routing dan DFM kompleks (dibahas di Buku 08); aturan lambda digunakan untuk pemahaman konseptual sel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghematan luas pada metode Euler path di Subbab 17.C dan perhitungan kapasitansi tata letak Subbab 17.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan ekstensi poli (gate endcap &gt;= 2*lambda) melewati tepi difusi aktif; tanpa endcap, kesalahan pelurusan masker membuat ujung saluran transistor bocor langsung menghubungkan Source dan Drain.</p>

  </details>

  <details>
  <summary><h3>B. Metode Stick Diagram untuk Perencanaan Topologi Sel CMOS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengajarkan representasi skematis topologi layout tanpa skala piksel presisi guna merencanakan perutean lapisan poli, difusi, dan logam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar stick diagram berstandar warna untuk inverter, NAND2, NOR2, dan gerbang kompleks dengan meminimalkan persilangan logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi warna standar stick diagram: hijau (difusi n+), kuning/cokelat (difusi p+), merah (polysilicon), biru (Metal-1), hitam (kontak/via).</li>
    <li>Aturan pembentukan transistor: setiap perpotongan garis merah (poli) melintasi garis difusi (hijau/kuning) membentuk satu MOSFET (nMOS/pMOS).</li>
    <li>Tata letak baris sejajar standar: rel V_DD (biru) di atas, jalur difusi p+ di paruh atas, jalur difusi n+ di paruh bawah, rel GND (biru) di bawah, dan poli vertikal menghubungkan gate pMOS dan nMOS dengan masukan sama.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.5.5); Uyemura (2002), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stick diagram adalah diagram topologi kartun berwarna yang merepresentasikan jalur lapisan konduktor sebagai garis berdimensi nol dan kontak sebagai titik hitam, digunakan untuk memverifikasi konektivitas dan urutan transistor sebelum menggambar poligon layout penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan topologi dasar: dua garis pada lapisan yang sama yang saling bersilangan berarti terhubung singkat (short circuit); dua garis pada lapisan berbeda yang bersilangan hanya terhubung jika diberi kontak (kecuali poli melintasi difusi yang membentuk gerbang transistor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk stick diagram NAND2: tarik garis biru V_DD di atas dan GND di bawah; gambar dua garis poli vertikal merah berlabel A dan B; letakkan pita difusi n+ horizontal memotong A lalu B (membentuk 2 nMOS seri, ujung kiri ke GND lewat kontak biru, ujung kanan ke keluaran Y); letakkan pita difusi p+ horizontal memotong A lalu B (membentuk 2 pMOS di mana ujung kiri dan kanan keduanya dihubungkan ke V_DD dan titik tengah di antara A dan B ditarik ke Y — menghasilkan 2 pMOS paralel dengan difusi kontinu!). Latihan: Gambarlah stick diagram dengan teknik berbagi difusi yang sama untuk gerbang NOR2.</p>

  <h4>Batas Cakupan</h4>
  <p>Stick diagram tidak memverifikasi kecukupan jarak DRC antar-kabel paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal visual sebelum menerapkan algoritma Euler path untuk gerbang kompleks pada Subbab 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan jalur logam langsung melintasi difusi tanpa kontak, atau memotong pita difusi dengan poli pada sinyal yang tidak seharusnya membentuk transistor (poli tidak boleh digunakan sebagai kawat lompat di atas pita aktif).</p>

  </details>

  <details>
  <summary><h3>C. Metode Jalur Euler (Euler Path) untuk Tata Letak Gerbang Kompleks Tanpa Putus Difusi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerapkan teori graf Euler untuk menemukan urutan pin gerbang poli yang memungkinkan seluruh nMOS dan pMOS disusun dalam satu pita difusi kontinu tanpa celah pemisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan pasangan jalur Euler identik pada graf PDN dan PUN suatu gerbang kompleks (AOI/OAI) serta menyusun urutan stick diagram-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa putus difusi (diffusion break) memperlebar sel dan menambah kapasitansi simpul internal.</li>
    <li>Prosedur Euler Path (Uehara &amp; vanCleemput, 1981): membuat graf dual PUN dan PDN (simpul = simpul listrik, sisi berlabel nama masukan = transistor), lalu mencari satu lintasan Euler dengan urutan label sisi yang persis sama pada kedua graf.</li>
    <li>Strategi ketika jalur Euler bersama tidak ada: membalik urutan cabang paralel atau menyisipkan celah difusi tunggal (single diffusion break) di titik paling hemat.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.5.5) &amp; Bab 9; Kang, Leblebici, &amp; Kim (2015), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur Euler pada graf gerbang CMOS adalah lintasan yang mengunjungi setiap sisi (transistor) tepat satu kali; jika ditemukan urutan label masukan yang identik baik di graf PDN maupun graf PUN, seluruh gerbang kompleks dapat digambar hanya dalam satu baris difusi p+ dan satu baris difusi n+ kontinu tanpa putus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat eksistensi jalur Euler pada satu graf: jumlah simpul berderajat ganjil harus 0 atau 2. Untuk sel AOI21 Y = NOT(A.B + C), urutan gerbang valid bersama pada PDN dan PUN adalah [B, A, C] (atau kebalikannya [C, A, B]): pada PDN menelusuri Y --B--&gt; simpul_tengah --A--&gt; GND --C--&gt; Y, dan pada PUN menelusuri simpul_tengah --B--&gt; V_DD --A--&gt; simpul_tengah --C--&gt; Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gerbang OAI21 Y = NOT((A+B).C), graf PDN memiliki simpul (Y, X, GND) dengan sisi Y--X berlabel C serta dua sisi paralel X--GND berlabel A dan B, sedangkan graf PUN memiliki simpul (V_DD, M, Y) dengan sisi V_DD--M berlabel A, M--Y berlabel B, dan V_DD--Y berlabel C. Urutan gerbang bersama [C, A, B] valid pada kedua graf: di PDN menelusuri Y --C--&gt; X --A--&gt; GND --B--&gt; X, dan di PUN menelusuri Y --C--&gt; V_DD --A--&gt; M --B--&gt; Y, sehingga menghasilkan strip poli lurus yang kontinu tanpa pemutusan difusi. Latihan: Carilah urutan jalur Euler bersama untuk gerbang AOI22 Y = NOT(A.B + C.D).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penempatan sel otomatis tingkat blok; fokus pada penyusunan transistor dalam satu sel standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan stick diagram Subbab 17.B dan secara langsung memengaruhi pengurangan kapasitansi C_int pada Subbab 10.B dan 17.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih urutan pin sembarangan (misal [A, B, C, D] untuk AOI22) lalu memaksanya tanpa putus difusi; pada AOI22 dengan penempatan cabang standar Y-A-X1-B-GND dan Y-C-X2-D-GND, urutan [A, B, C, D] memutus koneksi PDN di antara B (di GND) dan C (di Y), sehingga memerlukan pemutusan pita atau urutan Euler bersama yang tepat seperti [B, A, C, D] atau [A, B, D, C].</p>

  </details>

  <details>
  <summary><h3>D. Arsitektur Sel Standar (Standard Cell): Tinggi Seragam, Rel Daya, dan Pin Track</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan aturan arsitektural agar berbagai sel gerbang (INV, NAND, AOI, MUX) dapat disusun bersebelahan dalam baris sel standar yang kompatibel dengan alat Place &amp; Route.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kerangka sel standar dengan tinggi baris konstan (mis. 9-track atau 12-track), lebar rel daya tetap, dan posisi pin I/O pada grid perutean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standarisasi tinggi sel berdasarkan jumlah jalur perutean horizontal (routing tracks, misalnya 7T, 9T, 12T) untuk menyeimbangkan kepadatan vs kecepatan.</li>
    <li>Penyelarasan posisi rel V_DD dan V_SS serta batas n-well di seluruh sel agar dapat disambung berdempetan (abutment) antar-sel tanpa jembatan kabel.</li>
    <li>Aturan penyisipan tap-cell berkala, filler-cell untuk kontinuitas sumur, dan posisi pin I/O pada perpotongan grid Metal-1/Metal-2.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.10.2) &amp; Bab 14; Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 8 (§8.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel standar (standard cell) adalah blok tata letak gerbang logika terkarakterisasi dengan tinggi tetap dan lebar bervariasi (kelipatan pitch poli/M2) yang dirancang untuk dirakit otomatis dalam baris-baris sejajar oleh alat Place &amp; Route.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi sel H_cell = N_tracks * Pitch_M2. Misalnya pada sel 9-track dengan Pitch_M2 = 0,20 um, H_cell = 1,80 um; luas sel = H_cell * (N_CPP * Pitch_Poly), di mana Pitch_Poly = Contacted Poly Pitch (CPP).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses dengan CPP = 200 nm dan M2 pitch = 180 nm menggunakan arsitektur 9-track: tinggi sel standar adalah 9 * 180 = 1.620 nm (1,62 um), dengan lebar rel V_DD dan V_SS masing-masing 180 nm di tepi atas dan bawah. Sebuah inverter 1x memerlukan 3 CPP (1 difusi + 2 batas sel atau 1+2 dummy/isolation), lebarnya = 3 * 200 = 600 nm, sehingga luasnya 1,62 * 0,60 = 0,972 um^2. Latihan: Hitung perkiraan lebar maksimum transistor pMOS dan nMOS yang muat di dalam sel 9-track ber-tinggi 1,62 um jika jarak ke rel dan batas sumur menyisakan 0,90 um ruang aktif vertikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Alur Place &amp; Route chip penuh (floorplanning hingga GDSII) dibahas pada Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat aturan tap-cell (Subbab 15.C) dan Euler path (Subbab 17.C) ke dalam standar industri library sel.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan pin masukan sel di luar grid track Metal-2 atau terlalu berdekatan sehingga router gagal mengakses pin tanpa memicu pelanggaran jarak DRC.</p>

  </details>

  <details>
  <summary><h3>E. Ekstraksi Kapasitansi Difusi dari Tata Letak (Area, Perimeter, dan Shared Diffusion)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghitung secara presisi parameter parasitik AD, PD, AS, PS dari poligon layout untuk dimasukkan ke dalam simulasi SPICE.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas difusi (AD/AS) dan keliling dinding samping (PD/PS) dari tata letak sel standar serta menunjukkan penghematan C_db akibat berbagi difusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter SPICE: AD (Area Drain), PD (Perimeter Drain), AS (Area Source), PS (Perimeter Source).</li>
    <li>Perbedaan keliling dinding samping: tepi difusi yang berbatasan dengan oksida isolasi (STI/LOCOS) menyumbang C_jsw, sedangkan tepi yang berbatasan dengan saluran di bawah poli menyumbang C_jswg.</li>
    <li>Perbandingan nilai AD/PD antara transistor berjari tunggal (1-finger) dan multi-jari (2-finger/folded) untuk lebar total W yang sama.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.3.6) &amp; Bab 8 (§8.4.4); Baker (2019), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lipatan transistor (transistor folding / multi-finger) membagi satu transistor lebar W menjadi k jari paralel masing-masing selebar W/k sehingga simpul drain di tengah dipakai bersama, memangkas luas dan keliling difusi drain hingga hampir separuhnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 1-finger lebar W dengan panjang pulau difusi L_diff (berisi kontak): AD = W * L_diff; PD = 2*L_diff + W (tanpa sisi gerbang) atau 2*(L_diff + W). Untuk 2-finger (tiap jari W/2, drain bersama di tengah selebar W/2): AD_total = (W/2) * L_diff (turun 50%!) dan PD_total = 2 * L_diff (hanya dua ujung sempit!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah nMOS berlebar W = 4 um dengan L_diff = 0,5 um, C_j = 1,0 fF/um^2, dan C_jsw = 0,3 fF/um: (a) Pada tata letak 1-finger: AD = 4 * 0,5 = 2,0 um^2, PD = 4 + 2*(0,5) = 5,0 um (atau 9,0 um jika sisi gate dihitung terpisah), menghasilkan C_db = 2,0*(1,0) + 5,0*(0,3) = 3,5 fF. (b) Jika dilipat menjadi 2-finger (masing-masing 2 um, drain bersama di tengah): AD = 2 * 0,5 = 1,0 um^2, PD = 2*(0,5) = 1,0 um, menghasilkan C_db = 1,0*(1,0) + 1,0*(0,3) = 1,3 fF (turun 63%!). Latihan: Hitung AD, AS, PD, PS untuk konfigurasi 4-finger dengan lebar total W = 8 um dan L_diff = 0,5 um.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi parasitik LPE lengkap (R dan C kopling antar-lapisan logam 3D) dilakukan oleh alat ekstraksi layout komersial pada alur Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyediakan parameter geometri eksak bagi netlist SPICE pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis AD = AS = 0 pada netlist SPICE saat mensimulasikan gerbang berkecepatan tinggi; mengabaikan difusi drain membuat hasil tunda SPICE terlalu optimis 15–30%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Karakterisasi, Simulasi SPICE, dan Validasi Library Sel Gerbang CMOS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup buku dengan membahas verifikasi tingkat transistor melalui simulasi SPICE, ekstraksi metrik DC/transien dan tabel NLDM untuk alur sintesis/STA, verifikasi kelistrikan sel standar, serta studi kasus perbandingan lengkap 1-bit Full Adder.</p>

  <details>
  <summary><h3>A. Penyusunan Netlist SPICE Tingkat Transistor dan Model Perangkat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mempraktikkan penulisan netlist subcircuit (.subckt) gerbang CMOS yang akurat dengan menyertakan ukuran W, L, AD, AS, PD, dan PS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis netlist SPICE lengkap untuk inverter dan gerbang kompleks AOI21 lengkap dengan sumber daya, beban, dan deklarasi .subckt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks elemen MOSFET: M&lt;nama&gt; &lt;drain&gt; &lt;gate&gt; &lt;source&gt; &lt;bulk&gt; &lt;model&gt; W=... L=... AD=... AS=... PD=... PS=....</li>
    <li>Pentingnya menyambungkan node bulk secara eksplisit (nMOS ke V_SS/GND, pMOS ke V_DD) terutama pada gerbang ber-tumpukan seri.</li>
    <li>Perbedaan tingkat model: Level 1 (Shichman-Hodges untuk verifikasi teori tangan) vs BSIM4/BSIM-CMG untuk akurasi silikon modern.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 8 (§8.2); Baker (2019), Bab 5 &amp; Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Netlist SPICE tingkat transistor adalah deskripsi tekstual topologi rangkaian yang memetakan setiap MOSFET ke empat simpul listriknya (D, G, S, B), dimensi geometrisnya (W, L, AD, PD, AS, PS), serta tautan ke berkas model semikonduktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format baris standar SPICE: Mn1 Y A X GND NMOS W=0.6u L=0.18u AD=0.3p AS=0.3p PD=1.6u PS=1.6u. Pada blok .subckt AOI21 A B C Y VDD VSS, simpul internal X hanya bersifat lokal di dalam subcircuit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gerbang NAND2 (masukan A, B, keluaran Y, catu VDD, VSS) berukuran W_n=0,8u, W_p=0,8u, L=0,18u: netlist memuat dua pMOS paralel (Mp1 Y A VDD VDD PMOS; Mp2 Y B VDD VDD PMOS) dan dua nMOS seri (Mn1 Y A X VSS NMOS; Mn2 X B VSS VSS NMOS) dengan simpul tengah X menghubungkan Source Mn1 ke Drain Mn2, sedangkan Bulk Mn1 tetap ke VSS (bukan X!) untuk memodelkan body effect secara benar. Latihan: Tuliskan blok .subckt lengkap untuk gerbang OAI21 Y = NOT((A+B).C) dengan menyertakan estimasi AD/AS/PD/PS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks verilog-A atau pemodelan perangkat kompak BSIM secara matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan seluruh skema dan parameter geometri Bab 6–17 ke dalam format yang dapat dieksekusi oleh simulator pada Subbab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan terminal Bulk nMOS atas ke simpul Source-nya (X) pada proses bulk CMOS; pada CMOS sumur tunggal p-substrate, seluruh nMOS berbagi Bulk di GND sehingga body effect wajib aktif.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran DC (VTC, Margin Derau) dan Transien (t_pd, Slew, Energi) dengan .measure</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan teknik simulasi SPICE untuk mengekstrak seluruh metrik kinerja statik dan dinamik gerbang secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perintah .dc, .tran, dan .measure SPICE untuk memperoleh V_M, NM_H, NM_L, t_pHL, t_pLH, serta energi total pensaklaran E_sw.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi .dc V_in 0 V_DD 0.005 untuk memplot VTC dan .measure mencari V_M (saat V(out)=V(in)) serta V_IL/V_IH (saat deriv(V(out))=-1).</li>
    <li>Simulasi .tran dengan pre-conditioning dua tingkat inverter pengemudi sebelum gerbang uji (Device Under Test) agar bentuk gelombang masukan realistis (bukan step ideal).</li>
    <li>Pengukuran t_pHL, t_pLH pada 50% V_DD, rise/fall slew pada 10%–90% (atau 20%–80%), serta integrasi daya total .measure tran E_sw INTEG (-I(VDD)*V_DD) selama satu siklus transisi.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 8 (§8.2.2–§8.2.5); Baker (2019), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian uji realistis (testbench dengan pre-driver) menempatkan minimal satu hingga dua tingkat inverter sebelum gerbang uji (DUT) dan beban kapasitif (atau fan-out sel nyata) sesudahnya agar efek input slew dan Miller C_gd terukur akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perintah ukur tunda SPICE: .meas tran tpHL TRIG v(in) VAL='0.5*VDD' RISE=1 TARG v(out) VAL='0.5*VDD' FALL=1; energi total satu transisi naik+turun: E_cycle = integral_{t1}^{t2} (-I(V_VDD) * V_DD) dt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam simulasi transien pada V_DD = 1,2 V (periode 2 ns, sinyal masuk melalui 2 inverter buffer dengan slew 40 ps), hasil .meas mencatat t_in_50 = 1,000 ns, t_out_fall_50 = 1,028 ns -&gt; t_pHL = 28,0 ps; t_out_rise_50 = 2,032 ns terhadap t_in_fall_50 = 2,000 ns -&gt; t_pLH = 32,0 ps; sehingga t_pd = 30,0 ps. Integrasi arus catu daya dari t = 0,9 ns hingga 2,5 ns menghasilkan E_cycle = 18,4 fJ (sudah mencakup komponen dinamis C*V^2, short-circuit, dan kebocoran). Latihan: Tuliskan perintah .meas untuk mengekstrak V_IL dan V_IH dari kurva .dc pada NGSPICE/HSPICE.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi RF S-parameter maupun analisis AC small-signal untuk penguat analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan data terukur untuk kalibrasi model RC (Subbab 10.E) dan pengisian tabel library pada Subbab 18.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur arus dari catu V_DD yang juga memberi daya ke inverter pre-driver; gerbang uji (DUT) harus memiliki sumber tegangan V_DD_DUT terpisah agar arus yang diintegrasikan hanya milik DUT.</p>

  </details>

  <details>
  <summary><h3>C. Karakterisasi Non-Linear Delay Model (NLDM) Tabel 2D untuk Library Sel (.lib)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjembatani desain gerbang CMOS tingkat transistor dengan alur sintesis logika dan Static Timing Analysis (Buku 05 dan 06) melalui pembentukan model Liberty (.lib).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan struktur tabel lookup 2D NLDM (index_1: input_net_transition, index_2: total_output_net_capacitance) serta cara interpolasi bilinear untuk cell_delay dan output_slew.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa model k-factor linier gagal pada sub-mikron dan digantikan oleh Non-Linear Delay Model (NLDM) berbentuk matriks 7x7.</li>
    <li>Empat tabel wajib per timing arc (mis. pin A -&gt; Y): cell_rise, cell_fall, rise_transition, dan fall_transition, plus tabel internal_power.</li>
    <li>Metode interpolasi bilinear dua dimensi untuk nilai input slew dan output load yang berada di antara titik indeks tabel.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 4 (§4.6.2); Sutherland, Sproull, &amp; Harris (1999), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NLDM (Non-Linear Delay Model) adalah representasi abstrak waktu tunda dan slew keluaran sebuah sel standar dalam format berkas Liberty (.lib) berupa tabel 2 dimensi yang diindeks oleh waktu transisi masukan (slew_in) dan kapasitansi beban keluaran (C_load).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpolasi bilinear pada sel tabel [s_1, s_2] x [C_1, C_2]: f(s, C) = (1-u)(1-v)f(s_1,C_1) + u(1-v)f(s_2,C_1) + (1-u)v*f(s_1,C_2) + u*v*f(s_2,C_2), dengan u = (s - s_1)/(s_2 - s_1) dan v = (C - C_1)/(C_2 - C_1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebagian tabel cell_fall (ps) untuk NAND2 pin A-&gt;Y memiliki indeks slew [20 ps, 60 ps] dan beban [10 fF, 30 fF] dengan nilai: f(20,10)=24, f(60,10)=36, f(20,30)=52, f(60,30)=68. Untuk kondisi operasi s = 40 ps (u = 0,5) dan C = 15 fF (v = 0,25): f(40,15) = (0,5)(0,75)(24) + (0,5)(0,75)(36) + (0,5)(0,25)(52) + (0,5)(0,25)(68) = 9,0 + 13,5 + 6,5 + 8,5 = 37,5 ps. Latihan: Hitung estimasi rise_transition apabila pada s = 50 ps dan C = 25 fF nilai keempat sudutnya berturut-turut [30, 50, 70, 94] ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Model arus tingkat lanjut seperti CCS (Composite Current Source) dan ECSM hanya dicatat sebagai penerus NLDM untuk efek interkoneksi resistif tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keluaran karakterisasi SPICE Subbab 18.B sekaligus masukan langsung bagi proses Synthesis &amp; Technology Mapping (Buku 05) serta STA PrimeTime (Buku 06).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rentang indeks beban dan slew tabel terlalu sempit sehingga alat STA terpaksa melakukan ekstrapolasi linear di luar tabel yang sangat tidak akurat.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Fungsional, ERC (Electrical Rule Check), dan Pemeriksaan Sudut Tingkat Sel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan daftar periksa validasi akhir sebelum sebuah sel gerbang CMOS dinyatakan layak masuk ke dalam library produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pemeriksaan Electrical Rule Check (ERC) dan verifikasi fungsional menyeluruh terhadap seluruh vektor masukan dan sudut PVT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan ERC tingkat transistor: deteksi simpul mengambang (floating gate/output), jalur hubung singkat DC V_DD-GND pada kombinasi statik, dan koneksi sumur/bulk yang terbalik (forward-biased diode).</li>
    <li>Verifikasi ekuivalensi fungsional (functional equivalence) netlist SPICE terhadap tabel kebenaran logika di semua sudut PVT.</li>
    <li>Validasi batas degradasi V_OL/V_OH, rasio arus bocor statis maksimum, serta pin capacitance consistency.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 1 (§1.11) &amp; Bab 15; Baker (2019), Bab 15.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Electrical Rule Check (ERC) tingkat sel adalah audit otomatis terhadap netlist dan tata letak untuk menangkap pelanggaran kelistrikan (seperti gate tak terhubung, short-circuit permanen, atau sumur tanpa tap) yang sering tidak terdeteksi hanya oleh tes logika fungsional pada sudut TT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lolos validasi sel: (1) 2^n vektor kebenaran 100% cocok pada seluruh kombinasi sudut (SS, TT, FF, SF, FS); (2) V_OL &lt; 0,05*V_DD dan V_OH &gt; 0,95*V_DD untuk CMOS statik; (3) arus statis DC di setiap state mantap &lt; batas spesifikasi bocor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sel MUX 2:1 berbasis PTL lolos tes fungsional di sudut TT pada V_DD = 1,8 V, namun gagal pada pemeriksaan ERC/PVT karena: (a) ditemukan arus statis 120 uA saat selektor S = 1 akibat keeper pMOS lupa dihubungkan di salah satu cabang, dan (b) saat (S, S') memiliki skew 60 ps terjadi lonjakan arus sesaat 1,5 mA. Setelah keeper terhubung dan inverter selektor diperkuat, arus statis turun menjadi 8 nA dan seluruh 8 kombinasi (A, B, S) lolos di 5 sudut PVT. Latihan: Susun daftar 5 item pemeriksaan ERC wajib untuk sel baru bertipe AOI22.</p>

  <h4>Batas Cakupan</h4>
  <p>DRC/LVS fisik poligon GDSII penuh antar-blok chip dibahas pada Buku 08 (Physical Design).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh aturan anti-kontensi (Bab 1.D), level restoration (Bab 11.E), dan PVT (Bab 16.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji beberapa pola masukan acak atau sudut TT saja; gerbang dengan kesalahan koneksi bulk atau keeper lemah sering tampak bekerja normal di TT tetapi gagal total di sudut SF/FS.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus Perancangan Komparatif 1-Bit Full Adder: Static CMOS vs Mirror Adder vs TG vs CPL</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup ini mensintesis seluruh konsep buku melalui evaluasi kuantitatif empat arsitektur 1-bit Full Adder pada teknologi CMOS standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara kuantitatif jumlah transistor, kapasitansi masukan, tunda kritis C_in-&gt;C_out, konsumsi energi, dan ketahanan PVT keempat topologi Full Adder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jumlah transistor: Static CMOS gerbang dasar (~36–40T), Mirror Adder (28T), Transmission-Gate Full Adder (24T / 20T), dan CPL Full Adder (32T termasuk inverter &amp; keeper).</li>
    <li>Evaluasi jalur kritis carry (C_in -&gt; C_out) pada rantai 16-bit ripple-carry adder: keunggulan Mirror Adder (1 tingkat kompleks) vs TG (butuh buffer berkala untuk memutus rantai RC).</li>
    <li>Evaluasi daya dinamis, daya statis, dan ketahanan penskalaan V_DD rendah hingga near-threshold.</li>
    <li>Rujukan utama: Rabaey, Chandrakasan, &amp; Nikolić (2003), Bab 11 (§11.2.1); Weste &amp; Harris (2011), Bab 11 (§11.2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus komparatif Full Adder 1-bit mengukur metrik gabungan (jumlah transistor, FO4 delay, energi per operasi, dan PDP/EDP) antar-keluarga logika CMOS pada beban dan proses yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rantai M-bit ripple-carry adder (M = 16): t_total(Mirror) ~ M * t_carry_1bit (linier terhadap M karena setiap sel mengisolasi beban); sedangkan pada TG tanpa buffer antar-bit, t_total(TG_unbuffered) ~ O(M^2) sehingga wajib diberi buffer setiap 2–4 bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses 180 nm (V_DD = 1,8 V, beban C_out = 20 fF): (1) Mirror Adder 28T memiliki t_carry = 85 ps, t_sum = 135 ps, E_sw = 92 fJ, bekerja andal hingga V_DD = 0,6 V; (2) TG Full Adder 24T memiliki C_in lebih ringan dan E_sw = 74 fJ (hemat ~20% energi), t_sum = 110 ps, namun pada rantai 8-bit memerlukan buffer carry tambahan; (3) CPL Full Adder mencapai t_carry = 75 ps tetapi mengonsumsi E_sw = 128 fJ (+39%) akibat aktivitas sinyal diferensial ganda dan kesulitan pada V_DD &lt; 1,0 V. Latihan: Tentukan pilihan topologi terbaik untuk dua skenario berlawanan: (a) prosesor IoT ultra-low-voltage 0,5 V dan (b) blok ALU 1,2 V berfrekuensi tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur adder paralel cepat tingkat RTL/datapath seperti Brent-Kung atau Wallace tree.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Buku 02 (dari Bab 1 hingga Bab 18) dan menjadi jembatan langsung menuju desain RTL sekuensial pada Buku 03.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih topologi CPL atau TG hanya berdasarkan jumlah transistor terendah pada kertas tanpa memperhitungkan kebutuhan buffer isolasi pada kaskade panjang dan beban routing diferensial.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Baker, R. J. (2019). CMOS: Circuit Design, Layout, and Simulation (4th ed.). Wiley-IEEE Press. ISBN 978-1-119-48151-5.</li>
  <li>Dennard, R. H., Gaensslen, F. H., Yu, H.-N., Rideout, V. L., Bassous, E., &amp; LeBlanc, A. R. (1974). "Design of Ion-Implanted MOSFET's with Very Small Physical Dimensions." IEEE Journal of Solid-State Circuits, Vol. 9, No. 5, pp. 256–268.</li>
  <li>Elmore, W. C. (1948). "The Transient Response of Damped Linear Networks with Particular Regard to Wideband Amplifiers." Journal of Applied Physics, Vol. 19, No. 1, pp. 55–63.</li>
  <li>Heller, L. G., Griffin, W. R., Davis, J. W., &amp; Thoma, N. G. (1984). "Cascode Voltage Switch Logic: A Differential CMOS Logic Family." IEEE International Solid-State Circuits Conference (ISSCC) Digest of Technical Papers, pp. 16–17.</li>
  <li>JEDEC Solid State Technology Association. (2006). 1.8 V +/- 0.15 V (Normal Range) and 1.2 V – 1.95 V (Wide Range) Power Supply Voltage and Interface Standard for Nonterminated Digital Integrated Circuits (JESD8-7A).</li>
  <li>JEDEC Solid State Technology Association. (2007). Interface Standard for Nominal 3 V/3.3 V Supply Digital Integrated Circuits (JESD8C.01).</li>
  <li>Kang, S.-M., Leblebici, Y., &amp; Kim, C. (2015). CMOS Digital Integrated Circuits: Analysis and Design (4th ed.). McGraw-Hill Education. ISBN 978-0-07-338062-9.</li>
  <li>Krambeck, R. H., Lee, C. M., &amp; Law, H.-F. S. (1982). "High-Speed Compact Circuits with CMOS." IEEE Journal of Solid-State Circuits, Vol. SC-17, No. 3, pp. 614–619.</li>
  <li>Mead, C., &amp; Conway, L. (1980). Introduction to VLSI Systems. Addison-Wesley. ISBN 978-0-201-04358-7.</li>
  <li>Pelgrom, M. J. M., Duinmaijer, A. C. J., &amp; Welbers, A. P. G. (1989). "Matching Properties of MOS Transistors." IEEE Journal of Solid-State Circuits, Vol. 24, No. 5, pp. 1433–1439.</li>
  <li>Rabaey, J. M., Chandrakasan, A., &amp; Nikolić, B. (2003). Digital Integrated Circuits: A Design Perspective (2nd ed.). Prentice-Hall / Pearson. ISBN 978-0-13-090996-1.</li>
  <li>Sakurai, T., &amp; Newton, A. R. (1990). "Alpha-Power Law MOSFET Model and its Applications to CMOS Inverter Delay and Other Formulas." IEEE Journal of Solid-State Circuits, Vol. 25, No. 2, pp. 584–594.</li>
  <li>Sutherland, I. E., Sproull, R. F., &amp; Harris, D. (1999). Logical Effort: Designing Fast CMOS Circuits. Morgan Kaufmann. ISBN 978-1-55860-557-2.</li>
  <li>Uehara, T., &amp; vanCleemput, W. M. (1981). "Optimal Layout of CMOS Functional Arrays." IEEE Transactions on Computers, Vol. C-30, No. 5, pp. 305–312.</li>
  <li>Uyemura, J. P. (2002). Introduction to VLSI Circuits and Systems. John Wiley &amp; Sons. ISBN 978-0-471-12704-8.</li>
  <li>Veendrick, H. J. M. (1984). "Short-Circuit Dissipation of Static CMOS Circuitry and Its Impact on the Design of Buffer Circuits." IEEE Journal of Solid-State Circuits, Vol. SC-19, No. 4, pp. 468–474.</li>
  <li>Wanlass, F. M., &amp; Sah, C.-T. (1963). "Nanowatt Logic Using Field-Effect Metal-Oxide Semiconductor Triodes." IEEE International Solid-State Circuits Conference (ISSCC) Digest of Technical Papers, pp. 32–33.</li>
  <li>Weste, N. H. E., &amp; Harris, D. M. (2011). CMOS VLSI Design: A Circuits and Systems Perspective (4th ed.). Addison-Wesley / Pearson. ISBN 978-0-321-54774-3.</li>
</ul>
