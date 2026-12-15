<h1>Sintesis Logika dan Technology Mapping</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas secara mendalam teori, algoritma, struktur data, dan alur praktis sintesis logika serta pemetaan teknologi (technology mapping) dari Register-Transfer Level (RTL) menuju netlist sel standar siap-tempat (gate-level netlist) pada desain ASIC digital. Ruang lingkup mencakup taksonomi sintesis dan metrik QoR (WNS, TNS, area, daya), elaborasi HDL (resolusi parameter, inferensi flip-flop/latch/RAM, ekstraksi pohon multiplexer dan operator aritmetika), ekstraksi FSM, minimisasi state, serta penyandian state (binary, Gray, one-hot, NOVA, JEDI, dan safe FSM), representasi jaringan Boolean multi-tingkat (DAG, factored form, And-Inverter Graph dengan structural hashing, dan ROBDD lokal), optimasi logika independen-teknologi (pembagian aljabar vs Boolean, ekstraksi kernel/co-kernel, elimination/decomposition/extraction, resubstitusi, Fast Extract, SDC/ODC/CODC, windowing, penghapusan redundansi, serta DAG-aware AIG rewriting/refactoring/balancing/FRAIG), anatomi berkas pustaka sel standar Liberty (.lib) mencakup model NLDM, CCS/ECSM, daya internal/bocor, keluarga multi-Vt, dan sel khusus (ICG/tie-cell), algoritma technology mapping klasik berbasis pohon (DAGON/Keutzer) dan modern berbasis DAG (k-feasible cut enumeration, supergate, area flow, exact area, dan gain-based mapping), pemodelan kapasitansi kawat (Wire Load Model hingga sintesis topografis sadar-fisik dan back-annotation SPEF), kendala sintesis SDC (clock, I/O budget, timing exceptions, DRC, proteksi objek), optimasi pasca-pemetaan (gate sizing diskrit, buffering van Ginneken, kloning, pin swapping, restructuring, mitigasi glitch berbasis SAIF, dan leakage recovery), sintesis datapath/DesignWare (adder prefix, pengali Booth-Wallace, Carry-Save Arithmetic, dan boundary optimization), optimasi sekuensial (retiming Leiserson-Saxe, clock gating bertingkat, dan Multi-Bit Flip-Flop), penyisipan DFT saat sintesis (Muxed-D scan, DFT DRC, scan stitching, lock-up latch, SCANDEF, dan kompresi scan), alur skrip Synopsys Design Compiler dan Yosys/ABC, serta verifikasi pasca-sintesis (Logic Equivalence Checking dengan SVF dan simulasi gate-level SDF) beserta studi kasus penutupan QoR. Buku ini TIDAK membahas aljabar Boolean abstrak, peta Karnaugh, dan minimisasi dua-tingkat Espresso sebagai topik tersendiri (Buku 01), perancangan rangkaian transistor CMOS dan layout sel standar fisik (Buku 02), perancangan konseptual arsitektur FSM/pipeline/CDC/FIFO (Buku 03), sintaksis bahasa Verilog/SystemVerilog/VHDL maupun verifikasi testbench UVM (Buku 04), Static Timing Analysis signoff PrimeTime dan efek OCV/crosstalk (Buku 06), arsitektur internal FPGA spesifik vendor Vivado/Quartus beserta BRAM/DSP48 (Buku 07), maupun tahap Physical Design VLSI floorplanning, CTS, routing, dan signoff GDSII (Buku 08).</p>

<h2>Daftar Bab Buku 05</h2>

<details>
<summary><h2>Bab 1: Ekosistem Sintesis Logika dan Alur RTL-ke-Gerbang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada definisi formal sintesis logika, arsitektur alur transformasi RTL menuju netlist gerbang, metrik Quality of Results (QoR), dan posisi tahap sintesis dalam alur desain ASIC.</p>

  <details>
  <summary><h3>A. Taksonomi Sintesis Logika dalam Diagram Y Gajski-Kuhn</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memposisikan sintesis logika pada sumbu perilaku dan struktur dalam diagram Y Gajski-Kuhn.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sintesis tingkat-tinggi (HLS), sintesis RTL-ke-gerbang, dan tata letak fisik pada diagram Y Gajski-Kuhn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga domain representasi perangkat keras: behavioral, structural, dan physical.</li>
    <li>Perpindahan tingkat abstraksi dari Register-Transfer Level (RTL) ke netlist tingkat-gerbang (gate-level netlist).</li>
    <li>Perbedaan prinsip antara kompilator perangkat lunak dan synthesizer perangkat keras.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 1 (§1.1-§1.3); Bhatnagar (2002), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sintesis logika adalah proses translasi dan optimasi deskripsi perilaku atau aliran data RTL menjadi jaringan interkoneksi sel standar fisik yang memenuhi kendala pewaktuan, area, dan daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan fungsi sintesis: S(R, L, C) -> G, dengan R menyatakan deskripsi RTL, L pustaka sel standar target, C himpunan kendala desain (timing, area, power), dan G netlist gerbang teroptimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok RTL `assign y = (a & b) | c;` pada domain perilaku dipetakan ke domain struktural menjadi instansiasi sel `AOI21_X1` diikuti `INV_X1` dari pustaka sel standar. Latihan: Klasifikasikan 4 artefak berikut ke sumbu diagram Y: kode SystemVerilog FSM, netlist Verilog pasca-sintesis, berkas LEF/DEF, dan tabel kebenaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kompilasi C-ke-RTL (High-Level Synthesis) maupun langkah place-and-route fisik (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka konseptual bagi seluruh tahap elaborasi, optimasi independen-teknologi, dan pemetaan teknologi pada Bab 2 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sintesis logika dengan kompilasi simulasi HDL; kompilator simulator mengeksekusi semantik kejadian, sedangkan synthesizer mengekstrak perangkat keras fisik.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi Alur Sintesis: Elaborasi, Independen-Teknologi, dan Technology Mapping</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tiga fase berurutan pada mesin sintesis logika modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri transformasi representasi desain dari berkas HDL hingga netlist sel standar terpetakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (Front-end / Translasi): parsing HDL, elaborasi parameter, dan pembentukan GTECH/RTL netlist generik.</li>
    <li>Fase 2 (Optimasi Independen-Teknologi): penyederhanaan Boolean multi-tingkat, dekomposisi, dan penulisan ulang AIG.</li>
    <li>Fase 3 (Technology Mapping): pencocokan sel standar dari pustaka target (.lib) beserta penyanggaan dan sizing.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian I-II; Synopsys (2023), Design Compiler Flow.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Netlist generik (GTECH atau RTLIL) adalah representasi sirkuit berbasis gerbang ideal tanpa ukuran fisik maupun tunda teknologi tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pipa sintesis: HDL -> Elaborasi(GTECH) -> Optimasi_TI(N_opt) -> TechMap(N_opt, Lib, SDC) -> Netlist_Gate.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi 4-variabel pada fase GTECH berbentuk pohon gerbang AND/OR ideal 5 tingkat; setelah fase independen-teknologi direduksi menjadi 3 tingkat, lalu pada fase technology mapping dipetakan menjadi 2 sel `NAND2_X2` dan `OAI21_X1`. Latihan: Urutkan 5 keluaran berkas antara pada alur Yosys (`read_verilog`, `proc`, `opt`, `abc`, `write_verilog`) ke dalam 3 fase sintesis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci sintaksis perintah spesifik alat EDA yang dibahas tuntas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mendefinisikan peta jalan materi: Bab 2-3 membahas Fase 1, Bab 4-7 membahas Fase 2, dan Bab 8-13 membahas Fase 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan technology mapping sebelum optimasi struktur logika selesai sehingga pustaka sel menerima jaringan dengan redundansi tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Metrik Quality of Results (QoR): PPA dan Trade-Off Desain</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan ukuran keberhasilan sintesis melalui ruang trade-off Power, Performance, and Area (PPA).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi laporan QoR sintesis berdasarkan WNS, TNS, luas sel total, dan konsumsi daya dinamis serta statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik kinerja: Worst Negative Slack (WNS), Total Negative Slack (TNS), dan frekuensi maksimum f_max.</li>
    <li>Metrik area: total cell area (um^2 atau ekuivalen gerbang NAND2), jumlah sel kombinasional vs sekuensial, dan rasio buffer.</li>
    <li>Metrik daya: daya dinamis (P_dyn = alpha * C * V^2 * f) dan daya bocor statis (P_leak = I_leak * V).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 1 & Bab 8; Synopsys (2023), QoR Reporting.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quality of Results (QoR) adalah skor komposit kualitas netlist hasil sintesis yang diukur dari pemenuhan kendala pewaktuan, efisiensi luas silikon, dan anggaran daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TNS = sum(min(0, slack_i)) untuk semua endpoint i; WNS = min_i(slack_i); Gate Equivalent (GE) = Area_Total / Area_NAND2_1X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desain memiliki 3 jalur gagal dengan slack masing-masing -0,18 ns, -0,07 ns, dan -0,05 ns; maka WNS = -0,18 ns dan TNS = -0,30 ns. Jika luas total 4.800 um^2 dan luas NAND2_X1 adalah 1,2 um^2, maka desain setara 4.000 GE. Latihan: Hitung persentase kenaikan daya dinamis jika upaya penutupan timing menaikkan kapasitansi total dari 12 pF menjadi 15 pF pada tegangan dan frekuensi tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis STA signoff pasca-routing beserta efek crosstalk OCV (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fungsi objektif bagi seluruh algoritma optimasi area, tunda, dan daya pada Bab 5, Bab 10, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa WNS bernilai nol tanpa memeriksa TNS dan persentase sel buffer yang membengkak di atas 25% total sel.</p>

  </details>

  <details>
  <summary><h3>D. Peran Berkas Masukan dan Keluaran dalam Lingkungan Sintesis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menginventarisasi artefak masukan wajib dan artefak keluaran standar pada sesi sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan berkas masukan sintesis serta memetakan fungsi setiap berkas keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan wajib: berkas RTL (Verilog/SystemVerilog/VHDL), pustaka sel standar (.lib / .db), dan berkas kendala (SDC).</li>
    <li>Masukan opsional sadar-fisik: berkas LEF/Milkyway/NDM dan floorplan DEF.</li>
    <li>Keluaran utama: netlist gate-level (.v), berkas kendala terpropagasi (.sdc), laporan QoR/timing/area, dan berkas SVF/DDC untuk verifikasi ekuivalensi.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 2-3; Synopsys (2023), Design Compiler Inputs and Outputs.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas SVF (Setup Verification Form) adalah log transformasi struktur desain selama sintesis yang dipakai alat formal equivalence checking untuk memetakan sinyal RTL ke netlist gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelengkapan sesi sintesis valid: Inputs = {RTL, Lib(.db/.lib), SDC} -> Outputs = {Netlist(.v), SDC_out, Reports, SVF}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa berkas `.lib` yang memuat tabel tunda NLDM, synthesizer dapat melakukan elaborasi ke GTECH tetapi gagal mengeksekusi perintah `compile_ultra` atau `abc -liberty`. Latihan: Pasangkan setiap berkas keluaran (.v, .sdc, .svf, .spef) dengan konsumen tahap hilirnya (LEC, P&R, STA).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format GDSII maupun aturan DRC/LVS foundry (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani anatomi berkas Liberty pada Bab 8 dan kendala SDC pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan verifikasi ekuivalensi formal (LEC) pada netlist hasil retiming tanpa menyertakan berkas panduan SVF.</p>

  </details>

  <details>
  <summary><h3>E. Batas Tanggung Jawab Sintesis Logika terhadap Verifikasi, STA, dan Physical Design</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menetapkan garis pemisah tegas antara tanggung jawab sintesis logika dan tahap desain IC bertetangga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi masalah yang harus diselesaikan di dalam sintesis versus masalah yang menjadi ranah RTL, STA signoff, atau P&R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ke hulu (RTL): sintesis tidak memperbaiki bug fungsional atau pelanggaran Clock Domain Crossing (CDC) dalam kode RTL.</li>
    <li>Batas ke hilir (STA & P&R): estimasi tunda kawat saat sintesis bersifat aproksimasi sebelum penempatan sel dan routing aktual.</li>
    <li>Kapan melakukan iterasi RTL vs penyetelan skrip sintesis (re-pipelining vs SDC relaxation).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 1 & Bab 9; Synopsys (2023), Physical Synthesis Guidelines.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi sintesis-fisik adalah tingkat kedekatan nilai slack dan luas antara estimasi pasca-sintesis dengan hasil aktual pasca-routing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Deviasi tunda kawat: delta_T = |T_route - T_synth| / T_route; target korelasi sehat pada teknologi sub-28nm mensyaratkan delta_T <= 10%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jalur kritis pasca-sintesis memiliki 18 tingkat logika pada periode clock 1,0 ns (tunda gerbang saja sudah 1,15 ns), penyetelan SDC tidak akan menutup timing; desainer harus memecah pipeline di RTL. Latihan: Tentukan apakah pelanggaran hold-time besar sebelum clock tree synthesis (CTS) harus diperbaiki saat sintesis atau ditunda hingga tahap CTS/P&R.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik perbaikan CDC RTL (Buku 03) maupun penyisipan clock tree fisik (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas batasan topik sebelum masuk ke elaborasi RTL pada Bab 2 dan pemodelan kawat pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa synthesizer memperbaiki pelanggaran hold-time di tahap sintesis awal sebelum pohon clock fisik terbentuk, yang justru menambah buffer berlebihan dan merusak setup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Elaborasi HDL dan Inferensi Komponen RTL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme internal kompilator sintesis saat mengubah struktur sintaksis HDL menjadi jaringan RTL generik, meliputi elaborasi parameter, inferensi register/latch, pemecahan multiplexer, dan inferensi memori.</p>

  <details>
  <summary><h3>A. Parsing, Elaborasi Hierarki, dan Penguraian Parameter</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan proses pembangunan Abstract Syntax Tree (AST) dan evaluasi konstanta statis selama elaborasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri bagaimana modul berparameter dan blok generate dibentangkan menjadi hierarki instansiasi datar atau terstruktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap analisis (parsing ke AST) vs tahap elaborasi (resolusi parameter, ukuran bus, dan unrolling `generate`/`for`).</li>
    <li>Propagasi konstanta (constant folding) dan eliminasi cabang mati pada waktu elaborasi.</li>
    <li>Pengelolaan nama hierarki unik dan port slicing antar-modul.</li>
    <li>Rujukan utama: Wolf & Glaser (2013), Bagian 2-3; Synopsys (2023), Elaborating Designs.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elaborasi adalah proses mengevaluasi seluruh ekspresi statis, parameter, dan konstruksi generatif pada AST HDL untuk menghasilkan struktur instansiasi modul konkret dengan lebar bit tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi perulangan statis: `for (i = 0; i < N; i = i + 1)` menghasilkan N salinan sub-jaringan terhubung paralel dengan indeks konstanta i in {0, ..., N-1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul `adder #(WIDTH=8)` yang diinstansiasi dua kali dengan `WIDTH=4` dan `WIDTH=16` menghasilkan dua entitas terelaborasi berbeda `adder_WIDTH4` dan `adder_WIDTH16` di memori synthesizer. Latihan: Hitung jumlah sel AND generik hasil elaborasi dari `for (i=0; i<4; i=i+1) assign y[i] = (SEL==1) ? a[i] & b[i] : 1'b0;` ketika `SEL` bernilai parameter konstan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan sintaksis penulisan `generate` dan `parameter` di SystemVerilog/VHDL (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat sebelum inferensi elemen penyimpan dan kontrol pada Subbab B dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai batas perulangan `for` non-statis yang bergantung pada sinyal runtime sehingga proses elaborasi gagal berhenti atau ditolak synthesizer.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme Inferensi Flip-Flop, Latch, dan Kontrol Reset/Enable</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah algoritma pengenalan elemen sekuensial dari graf aliran kontrol blok prosedural.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi tipe elemen penyimpan (D-FF asinkron/sinkron, clock-enable FF, atau D-latch) yang diinferensi synthesizer dari pola kendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi sensitivitas tepi clock (`posedge`/`negedge`) dan pemisahan sinyal reset asinkron.</li>
    <li>Inferensi jalur `clock_enable` (CE) vs umpan balik multiplexer D-FF.</li>
    <li>Deteksi penugasan tidak lengkap pada blok kombinasional sebagai pemicu inferensi D-latch.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 4; Wolf & Glaser (2013), proc_dff Pass.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inferensi sekuensial adalah pemetaan pola penugasan bersyarat dalam graf kendali HDL menjadi sel flip-flop atau latch generik beserta pin kontrol Set, Reset, dan Enable.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan inferensi latch: Jika variabel V pada blok sensitif-level memiliki setidaknya satu jalur alur kontrol tanpa penugasan nilai baru, maka V diinferensi menjadi latch dengan sinyal gerbang G = union(kondisi jalur penugasan V).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada `always @(posedge clk) if (en) q <= d;`, synthesizer dapat menginferensi flip-flop dengan multiplexer 2:1 di masukan D (`d` saat `en=1`, `q` saat `en=0`) atau memetakannya ke sel khusus DFF dengan pin `E` jika tersedia di pustaka. Latihan: Tentukan sirkuit GTECH hasil inferensi jika cabang `else` pada `if (rst_n) q <= 0; else if (en) q <= d;` dihilangkan pada blok `always @(*)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gaya penulisan kode SystemVerilog `always_ff` atau VHDL `process` (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan konversi menjadi sel D-FF ber-clock-gate pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penugasan `q <= q;` di dalam blok kombinasional menghilangkan latch, padahal justru memaksa pembentukan loop umpan balik latch.</p>

  </details>

  <details>
  <summary><h3>C. Ekstraksi Pohon Multiplexer dari Percabangan if-else dan case</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis bagaimana synthesizer menerjemahkan konstruksi percabangan menjadi struktur rantai prioritas atau pohon paralel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan struktur perangkat keras hasil terjemahan `if-else` bertingkat dengan pernyataan `case` paralel serta dampak direktif `full_case`/`parallel_case`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Translasi `if-else-if` menjadi rantai multiplexer 2:1 berprioritas (priority encoder) dengan tunda O(N).</li>
    <li>Translasi `case` dengan selektor saling lepas menjadi pohon multiplexer N:1 seimbang dengan tunda O(log N).</li>
    <li>Semantik dan bahaya penyalahgunaan pragma `full_case` dan `parallel_case`.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 4; Synopsys (2023), Inferring Multiplexers.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan prioritas adalah kaskade multiplexer 2:1 di mana kondisi cabang awal memiliki prioritas seleksi lebih tinggi sehingga jalur sinyal cabang akhir melewati seluruh tingkat logika sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman tunda rantai prioritas N cabang: D_prio = (N - 1) * t_mux2; kedalaman pohon paralel seimbang: D_bal = ceil(log2(N)) * t_mux2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 16 kondisi cabang, rantai `if-else` menghasilkan kedalaman 15 tingkat MUX2, sedangkan struktur `case` paralel seimbang hanya membutuhkan 4 tingkat MUX2 (penghematan tunda logika sekitar 73%). Latihan: Rancang tabel kebenaran untuk menunjukkan ketidakcocokan simulasi-sintesis ketika `parallel_case` dipasang pada ekspresi `case` yang memiliki dua kondisi bernilai benar bersamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis `unique case` atau `priority case` SystemVerilog dari sisi bahasa (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan struktur awal jaringan Boolean sebelum dekomposisi aljabar pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan direktif sintesis `full_case` secara sembarangan untuk menekan peringatan latch, yang diam-diam mengubah fungsi logika menjadi don't care dan memicu ketidakcocokan pasca-sintesis.</p>

  </details>

  <details>
  <summary><h3>D. Inferensi Memori (RAM/ROM) dan Penghilangan Register Redundan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pemetaan larik dua dimensi menjadi blok memori makro versus larik flip-flop serta pembersihan register mati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami syarat-syarat inferensi memori pada synthesizer serta mekanisme eliminasi register konstan dan duplikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pemetaan larik `reg [W-1:0] mem [0:D-1]` ke makro SRAM sinkron vs register file.</li>
    <li>Optimasi sekuensial awal: penghapusan flip-flop konstan (constant propagation across registers) dan flip-flop tanpa fanout.</li>
    <li>Penggabungan flip-flop identik (equivalent register merging) pada tahap RTL.</li>
    <li>Rujukan utama: Wolf & Glaser (2013), memory_map & opt_dff; Synopsys (2023), Memory Inference.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghapusan register mati (dead register elimination) adalah penghapusan flip-flop yang keluarannya tidak memengaruhi satu pun keluaran utama modul atau register lain yang teramati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas efisiensi inferensi register file vs makro SRAM: jika jumlah bit total B = W * D melebihi ambang pustaka (misalnya B >= 1.024 bit) dan hanya memiliki 1-2 port baca/tulis sinkron, pemetaan makro menghemat area ~60-80% dibanding D-FF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larik `mem[0:255]` selebar 32 bit (8.192 bit) yang dibaca secara asinkron (`assign dout = mem[addr]`) gagal dipetakan ke SRAM sinkron dan memaksa synthesizer membentuk 8.192 flip-flop plus pohon MUX 256:1. Latihan: Identifikasi 2 register yang akan dihapus oleh pas `opt_dff` pada jaringan dengan `q1 <= 1'b0;` konstan dan `q2 <= d;` yang tidak terhubung ke port output.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur blok BRAM fisik FPGA tertentu (Buku 07) maupun BIST memori (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan manajemen kendala multicycle pada memori di Bab 12 dan retiming register di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan reset asinkron ke seluruh isi larik memori besar sehingga synthesizer tidak dapat memetakannya ke makro SRAM fisik.</p>

  </details>

  <details>
  <summary><h3>E. Ekstraksi Operator Aritmetika dan Penanganan Pembagian Konstanta</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas bagaimana operator aritmetika HDL diisolasi menjadi sel makro generik (DW/RTLIL) pada tahap elaborasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri pembentukan blok operator aritmetika generik serta penyederhanaan operasi perkalian/pembagian konstanta pada tahap translasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan sel operator generik (`+`, `-`, `*`, `<`, `==`) beserta propagasi lebar bit bertanda dan tak bertanda.</li>
    <li>Reduksi perkalian dan pembagian dengan pangkat dua menjadi pergeseran bit (bit-shifter) bebas logika.</li>
    <li>Ekstraksi penjumlahan berantai (adder tree) dan pemanfaatan *resource sharing* awal pada cabang saling lepas.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 4; Synopsys (2023), Resource Sharing and Datapath Extraction.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resource sharing adalah teknik berbagi satu unit fungsional aritmetika (seperti adder atau multiplier) di antara dua cabang kondisi yang saling lepas dengan menempatkan multiplexer di masukan operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan area resource sharing: Area_sebelum = 2 * A_op + A_mux_out; Area_sesudah = A_op + 2 * A_mux_in (menguntungkan bila A_op > 2 * A_mux_in - A_mux_out).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi `if (sel) y = a + b; else y = c + d;` untuk lebar 32-bit membutuhkan dua adder 32-bit (masing-masing ~320 GE) jika tidak dibagi, atau satu adder 32-bit ditambah dua MUX 2:1 32-bit (~128 GE) jika resource sharing diaktifkan, menghemat ~192 GE. Latihan: Hitung jumlah sel logika yang dibutuhkan untuk ekspresi `y = x * 8` pada bus 16-bit setelah optimasi konstanta.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci arsitektur internal Carry-Lookahead atau Booth-Wallace yang dibahas mendalam di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung bagi mesin optimasi datapath DesignWare pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan resource sharing secara paksa pada jalur waktu kritis sehingga tambahan multiplexer di sisi masukan justru melanggar batas setup time.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sintesis FSM dan Penetapan Pengkodean</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada algoritma ekstraksi Finite State Machine (FSM) oleh synthesizer, teknik penetapan kode state (state assignment) untuk optimasi area/kecepatan, serta minimisasi jumlah state.</p>

  <details>
  <summary><h3>A. Deteksi dan Ekstraksi Tabel Transisi State oleh Synthesizer</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan metode otomatis alat sintesis dalam mengenali register state dan graf transisi dari kode RTL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami syarat keterbacaan graf FSM oleh synthesizer dan struktur State Transition Graph (STG) internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pengenalan register state: umpan balik ke diri sendiri dengan masukan nilai konstanta atau parameter state.</li>
    <li>Pembentukan representasi State Transition Graph (STG) dan tabel transisi simbolik.</li>
    <li>Peran atribut panduan ekstraksi FSM pada Synopsys dan Yosys (`fsm_extract`).</li>
    <li>Rujukan utama: De Micheli (1994), Bab 9 (§9.1-§9.2); Wolf & Glaser (2013), fsm_detect.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>State Transition Graph (STG) adalah graf berarah G(V, E) di mana simpul V menyatakan state simbolik dan sisi berlabel E menyatakan kondisi masukan beserta keluaran transisi antar-state.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi transisi dan keluaran FSM Mealy: s_{t+1} = delta(s_t, x_t) dan y_t = lambda(s_t, x_t); untuk Moore: y_t = lambda(s_t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika register `state` dalam satu modul juga menerima penulisan dari sinyal eksternal non-konstanta `state <= ext_bus;`, pas `fsm_detect` membatalkan ekstraksi FSM karena ruang state menjadi tidak tertutup. Latihan: Gambar STG dari 4 baris transisi `case (state)` dan tentukan jumlah simpul serta derajat keluar maksimumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip perancangan konseptual diagram Moore vs Mealy (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>STG hasil ekstraksi di subbab ini menjadi masukan bagi minimisasi state dan penyandian ulang pada Subbab B-D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan logika datapath ke dalam register state yang sama sehingga synthesizer gagal mengisolasi FSM.</p>

  </details>

  <details>
  <summary><h3>B. Minimisasi State Ekuivalen (Algoritma Partisi dan Implication Table)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas reduksi jumlah state redundan sebelum tahap penyandian biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan algoritma partisi kelas ekuivalensi untuk mereduksi ukuran FSM lengkap tanpa mengubah perilaku eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi k-ekuivalensi dan ekuivalensi state tak-terhingga pada FSM terdefinisi penuh.</li>
    <li>Prosedur algoritma partisi berulang (Hopcroft / Paull-Unger) untuk penggabungan state.</li>
    <li>Pengenalan masalah state tidak terdefinisi penuh (incompletely specified FSM) dan konsep *compatible states*.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 9 (§9.2); Hassoun & Sasao (2002), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua state s_i dan s_j dikatakan ekuivalen jika untuk setiap barisan masukan terhingga, keduanya menghasilkan barisan keluaran yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Iterasi partisi P_k: dua state berada pada blok yang sama di P_{k+1} jika dan hanya jika keduanya berada pada blok yang sama di P_k dan untuk setiap masukan x, state berikutnya delta(s_i, x) dan delta(s_j, x) juga berada pada blok yang sama di P_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: FSM dengan 6 state (S0-S5) menghasilkan partisi awal P0 = {(S0,S2,S4), (S1,S3,S5)} berdasarkan keluaran yang sama. Setelah pengecekan transisi pada P1, ditemukan S2 dan S4 selalu menuju blok yang identik sehingga digabung, mereduksi FSM menjadi 5 state (tetap 3 bit register, namun menyederhanakan logika next-state). Latihan: Lakukan iterasi partisi P0 hingga P2 pada tabel transisi 5-state yang diberikan hingga konvergen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode heuristik eksak NP-complete untuk penyederhanaan FSM tak-lengkap skala ribuan state.</p>

  <h4>Keterkaitan</h4>
  <p>Jumlah state minimal hasil subbab ini menentukan panjang bit minimum penyandian pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua state yang memiliki keluaran sama pada satu langkah tanpa memverifikasi kesamaan blok tujuan transisi untuk seluruh kombinasi masukan.</p>

  </details>

  <details>
  <summary><h3>C. Algoritma State Assignment: Binary, Gray, dan One-Hot Encoding</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan strategi penyandian bit state untuk mengoptimalkan jumlah flip-flop atau kedalaman logika dekoder.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skema penyandian biner, Gray, atau one-hot berdasarkan jumlah state, target teknologi (ASIC vs FPGA), dan kendala tunda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyandian biner kompak (ceil(log2(N)) FF): meminimalkan jumlah flip-flop tetapi memperbesar logika next-state.</li>
    <li>Penyandian Gray: menjamin jarak Hamming = 1 antar-transisi berurutan untuk mengurangi switching power dan glitch.</li>
    <li>Penyandian One-Hot (N FF): hanya 1 bit aktif per state, mempercepat dekoder next-state dan keluaran secara drastis.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 9 (§9.3); Bhatnagar (2002), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>State assignment (penyandian state) adalah pemetaan injektif dari himpunan state simbolik S ke ruang vektor biner {0, 1}^k dengan k >= ceil(log2(|S|)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kebutuhan flip-flop: k_bin = ceil(log2(N)); k_onehot = N. Jarak Hamming antara kode u dan v: d_H(u, v) = sum_i |u_i - v_i|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk FSM 12 state, penyandian biner memakai 4 flip-flop dengan fungsi next-state hingga 4 variabel plus masukan; penyandian one-hot memakai 12 flip-flop tetapi setiap bit next-state hanya memeriksa kondisi transisi masuk terkait (fan-in kecil, tunda lebih cepat ~35%). Latihan: Hitung total transisi bit rata-rata per siklus untuk siklus 8-state menggunakan kode biner 3-bit dibandingkan kode Gray 3-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi khusus LUT FPGA pada arsitektur vendor spesifik (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan optimasi aljabar logika next-state pada Bab 5 dan penghematan daya switching pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai one-hot encoding untuk FSM berkapasitas sangat besar (>128 state) di ASIC yang justru membuat area flip-flop dan jaringan clock tree membengkak.</p>

  </details>

  <details>
  <summary><h3>D. Penyandian Berbasis Optimasi Logika (NOVA dan JEDI)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan pendekatan penyandian simbolik berbasis minimisasi dua-tingkat dan multi-tingkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara algoritma NOVA dan JEDI menurunkan kendala kedekatan bit (face constraint) dari implikasi simbolik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep implikasi simbolik dua-tingkat (dichotomy constraints) pada NOVA untuk meminimalkan jumlah product term PLA/sum-of-products.</li>
    <li>Heuristik kedekatan input/output pada JEDI untuk memaksimalkan faktor bersama dalam jaringan multi-tingkat.</li>
    <li>Pemilihan bobot pasangan state yang sering berbagi state tujuan atau keluaran yang sama.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 9 (§9.3.2-§9.3.4); Hassoun & Sasao (2002), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Face constraint (kendala muka kubus) adalah syarat agar kode biner dari sekelompok state yang memiliki transisi atau keluaran identik menempati satu sub-kubus Boolean bersama tanpa mencakup state lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Objektif penempatan JEDI: minimalkan sum_{i,j} w(s_i, s_j) * d_H(code(s_i), code(s_j)), dengan w(s_i, s_j) menyatakan bobot afinitas pasangan state.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika state S1, S2, dan S3 semuanya berpindah ke S0 saat `ack=1`, memberi kode `001`, `011`, `101` atau menempatkannya pada sub-kubus `*01` (misal `001`, `101` untuk 2 state) menyederhanakan ekspresi `next_state = S0` menjadi satu suku tunggal `ack & ~b1 & b0` daripada tiga minterm terpisah. Latihan: Tentukan kode 2-bit terbaik untuk 4 state (S0-S3) apabila pasangan (S0, S1) dan (S2, S3) masing-masing memiliki bobot afinitas tertinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian teoritis kompleksitas NP-hard dari graph embedding.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil penyandian ke representasi kubus dan factored form pada Bab 4 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan urutan definisi `parameter IDLE=0, RUN=1, ...` di kode RTL selalu optimal tanpa mengizinkan synthesizer melakukan re-encoding otomatis.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan State Ilegal, Pemulihan Otomatis, dan Safe FSM Synthesis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas implikasi penyisipan kode pengaman state tak terpakai terhadap optimasi sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kendala dan pragmas sintesis agar FSM aman dari kondisi lock-up tanpa mengorbankan optimasi secara berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber state ilegal: gangguan radiasi (SEU), kesalahan reset, atau penyandian non-penuh (2^k - N state tak terpakai).</li>
    <li>Perilaku default synthesizer yang memperlakukan state tak terpakai sebagai Don't Care (berpotensi menciptakan siklus mati/lock-up).</li>
    <li>Konfigurasi atribut `safe_fsm` / `fsm_safe_state` dan kompensasi area logika pemulihan.</li>
    <li>Rujukan utama: Synopsys (2023), Safe FSM Synthesis; Wolf & Glaser (2013), fsm_opt.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Safe FSM adalah mesin state hasil sintesis yang menjamin seluruh 2^k - N kombinasi bit state ilegal memiliki jalur transisi deterministik kembali ke state reset atau state aman dalam jumlah siklus terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah state tak terpakai: N_unused = 2^k - N. Pada one-hot dengan N=10, terdapat 2^10 - 10 = 1.014 state ilegal yang berpotensi dimasuki saat glitch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada FSM 5-state yang disandikan 3 bit (`000`-`100`), tiga kode (`101`, `110`, `111`) adalah state tak terpakai. Synthesizer normal menganggapnya Don't Care; bila glitch mengubah state menjadi `111`, cabang `default: next = IDLE` tidak terjamin aktif kecuali atribut `safe_fsm` diaktifkan, yang menambah ~4 gerbang dekoder untuk mengarahkan `101..111` kembali ke `000`. Latihan: Hitung jumlah state ilegal pada FSM one-hot 6-state dan jelaskan mengapa klausa `default` biasa di RTL sering dihapus oleh optimasi Don't Care.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik Triple Modular Redundancy (TMR) tingkat fisik untuk mitigasi radiasi dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan konsep optimasi Don't Care (SDC/ODC) yang dibahas formal di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan klausa `default: state <= IDLE;` di RTL sambil menganggapnya otomatis terlindungi saat sintesis tanpa mengecek apakah alat EDA menghapus cabang tersebut sebagai unreachable state.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Representasi Jaringan Boolean Multi-Tingkat (DAG, Factored Form, AIG)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada struktur data internal yang dipakai synthesizer modern untuk merepresentasikan dan memanipulasi fungsi Boolean multi-tingkat berskala jutaan gerbang.</p>

  <details>
  <summary><h3>A. Keterbatasan Dua-Tingkat (SOP/PLA) dan Motivasi Jaringan Multi-Tingkat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa representasi Sum-of-Products dua-tingkat tidak skalabel untuk fungsi aritmetika dan sirkuit IC modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kompleksitas ukuran SOP dua-tingkat terhadap jaringan multi-tingkat pada fungsi seperti paritas dan pengganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ledakan jumlah product term eksponensial pada fungsi paritas (XOR N-input memerlukan 2^{N-1} kubus SOP).</li>
    <li>Keunggulan jaringan multi-tingkat dalam faktorisasi bersama, kedalaman terukur, dan pengurangan fan-in gerbang fisik.</li>
    <li>Perbandingan metrik literal SOP vs literal factored form.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian I (§1.1); De Micheli (1994), Bab 8 (§8.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan Boolean multi-tingkat adalah graf berarah tak bersiklus (DAG) di mana setiap simpul internal merepresentasikan fungsi logika lokal ber-fan-in terbatas yang keluarannya dapat dipakai ulang oleh banyak simpul lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran SOP fungsi paritas N-bit: |SOP(XOR_N)| = 2^{N-1} suku dengan N * 2^{N-1} literal; sedangkan jaringan multi-tingkat pohon XOR2 hanya membutuhkan (N - 1) gerbang XOR2 atau 4(N - 1) literal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi paritas 16-bit, representasi SOP memerlukan 32.768 product term (524.288 literal), mustahil dipetakan ke sel standar; jaringan pohon multi-tingkat hanya membutuhkan 15 gerbang XOR2 (kedalaman 4 tingkat). Latihan: Hitung jumlah literal SOP vs jaringan multi-tingkat untuk fungsi `(a + b)(c + d)(e + f)(g + h)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma minimisasi dua-tingkat Quine-McCluskey dan Espresso (Buku 01).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis bagi seluruh representasi graf pada Subbab B hingga E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba meratakan (flatten) modul aritmetika atau rangkaian paritas lebar menjadi satu ekspresi SOP dua-tingkat sebelum pemetaan.</p>

  </details>

  <details>
  <summary><h3>B. Graf Berarah Tak Bersiklus (DAG) untuk Jaringan Logika Kombinasional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan model formal jaringan Boolean sebagai Directed Acyclic Graph (DAG).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fanin, fanout, level topologis, dan waktu tiba sinyal (arrival time) pada sebuah DAG jaringan logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi simpul masukan primer (PI), keluaran primer (PO), simpul internal, dan tepi terarah.</li>
    <li>Atribut simpul: transitive fanin (TFI), transitive fanout (TFO), dan kedalaman level logika.</li>
    <li>Syarat asiklik pada jaringan kombinasional serta pemecahan loop pada batas register (PPI/PPO).</li>
    <li>Rujukan utama: De Micheli (1994), Bab 8 (§8.1.1); Brayton et al. (1990), Bagian II.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transitive Fanin (TFI) dari simpul v adalah himpunan seluruh simpul yang memiliki lintasan berarah menuju v; Transitive Fanout (TFO) adalah himpunan seluruh simpul yang dapat dicapai dari v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Level topologis simpul v: level(v) = 0 jika v in PI, selain itu level(v) = 1 + max_{u in fanin(v)} level(u).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada DAG dengan PI={a,b,c}, v1=AND(a,b), v2=NOT(c), v3=OR(v1,v2), level(v1)=1, level(v2)=1, dan level(v3)=2; TFI(v3)={a,b,c,v1,v2}. Latihan: Tentukan urutan topologis dan TFO(a) dari DAG yang terdiri atas 6 simpul internal dengan dua simpul PO.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis siklus kombinasional palsu (false combinational loops) pada STA (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Struktur DAG ini digunakan langsung pada algoritma AIG rewriting (Bab 7) dan pemetaan berbasis pohon/DAG (Bab 9-10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan substitusi simpul u ke simpul v ketika u berada di dalam TFO(v), yang menciptakan siklus kombinasional ilegal di dalam DAG.</p>

  </details>

  <details>
  <summary><h3>C. Factored Form, Sum-of-Products Lokal, dan Pengukuran Jumlah Literal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas representasi fungsi lokal di dalam setiap simpul jaringan Boolean menggunakan factored form.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi ekspresi SOP ke factored form serta menggunakannya sebagai indikator estimasi area sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rekursif factored form sebagai generalisasi SOP dan Product-of-Sums (POS).</li>
    <li>Konsep *unate* dan *binate* fungsi lokal serta kompleksitas literal (L_SOP vs L_FF).</li>
    <li>Korelasi erat antara jumlah literal factored form dengan jumlah pasangan transistor CMOS seri-paralel.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian III (§3.1); De Micheli (1994), Bab 8 (§8.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Factored form adalah ekspresi Boolean bertingkat yang dibentuk secara rekursif dari penjumlahan dan perkalian ekspresi lain tanpa memerlukan penyebaran penuh ke bentuk dua-tingkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran nilai literal: Nilai(F) = jumlah kemunculan variabel (positif atau negatif) dalam factored form F; penghematan dari pemfaktoran ab + ac -> a(b + c) menurunkan literal dari 4 menjadi 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f = ace + ade + bce + bde + cfg + dfg dalam SOP memiliki 18 literal; dalam factored form f = (a + b)(c + d)e + (c + d)fg = (c + d)((a + b)e + fg) hanya memiliki 8 literal (reduksi 55,6%). Latihan: Ubah f = abcd + abce + abdf + abef menjadi factored form dengan jumlah literal minimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis gerbang kompleks CMOS tingkat transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi representasi target untuk operasi pembagian aljabar dan ekstraksi kernel pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur kualitas optimasi jaringan multi-tingkat hanya dengan menghitung jumlah gerbang tanpa memperhatikan jumlah literal yang memengaruhi fan-in dan area.</p>

  </details>

  <details>
  <summary><h3>D. And-Inverter Graph (AIG): Struktur, Inversi Tepi, dan Structural Hashing</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan struktur data utama mesin sintesis modern, yaitu And-Inverter Graph (AIG).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun representasi AIG suatu fungsi Boolean serta menerapkan aturan structural hashing satu-pass.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi AIG: hanya simpul AND 2-input dan atribut polaritas (komplemen) pada sisi penghubung.</li>
    <li>Hukum De Morgan untuk mengonversi OR, NAND, NOR, dan XOR ke dalam simpul AND dan inversi tepi.</li>
    <li>Mekanisme *structural hashing* (strash) dengan tabel hash kanonik (left_child, right_child, inv_flags).</li>
    <li>Rujukan utama: Mishchenko et al. (2006), Bagian 2; Hassoun & Sasao (2002), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>And-Inverter Graph (AIG) adalah DAG homogen yang hanya memuat simpul gerbang AND ber-fan-in 2 dengan tepi berlabel polaritas opsional (komplemen/negasi) yang menyimpan inversi tanpa simpul NOT terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan konversi dasar ke AIG: a OR b = NOT(NOT(a) AND NOT(b)); a XOR b = (a NAND NOT(b)) AND (NOT(a) NAND b) membutuhkan 3 simpul AND2 dan tepi terinversi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua ekspresi terpisah `f1 = ~(a & b)` dan `f2 = (a & b) & c` dalam AIG berbagi simpul AND2 yang sama untuk `(a & b)` karena structural hashing mendeteksi pasangan kunci kanonik `(a, b, 0, 0)` sudah ada di tabel hash; `f1` cukup menandai tepi keluar dengan flag inversi. Latihan: Gambarkan AIG dengan jumlah simpul AND2 minimal untuk fungsi MUX 2:1 `y = s ? b : a`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma rewriting dan cut-enumeration AIG yang dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi struktur data kerja inti bagi optimasi Bab 7 dan pemetaan DAG berbasis cut pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat simpul NOT eksplisit di dalam AIG atau gagal menormalisasi urutan anak (left <= right) sebelum melakukan lookup tabel structural hashing.</p>

  </details>

  <details>
  <summary><h3>E. Binary Decision Diagram (ROBDD) dan Representasi Fungsi Lokal Simpul</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas peran Reduced Ordered Binary Decision Diagram (ROBDD) sebagai struktur kanonik pendamping dalam sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun ROBDD sederhana dan memahami pemanfaatannya untuk pengecekan kesetaraan fungsi serta komputasi Don't Care.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan reduksi ROBDD: penghapusan simpul redundan (low == high) dan penggabungan subgraf isomorfik.</li>
    <li>Sifat kanonik ROBDD pada urutan variabel tetap dan operasi `Apply` serta `ITE` (If-Then-Else).</li>
    <li>Keterbatasan ukuran ROBDD pada fungsi pengali (multiplier) serta penggunaannya sebatas fungsi lokal berjendela kecil.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 2 (§2.5); Hassoun & Sasao (2002), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ROBDD adalah graf keputusan biner berakar yang terurut secara ketat berdasarkan indeks variabel dan tereduksi penuh sehingga setiap fungsi Boolean memiliki bentuk graf kanonik yang unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi Shannon di balik simpul ROBDD: f = x_i * f_{x_i=1} + x_i' * f_{x_i=0} = ITE(x_i, f_{x_i=1}, f_{x_i=0}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi f = a * b + c dengan urutan variabel a < b < c, ekspansi di a menghasilkan cabang a=0 -> c dan cabang a=1 -> b + c; saat b=1 pada cabang a=1, hasilnya konstanta 1, sedangkan saat b=0 hasilnya menunjuk ke simpul c yang sama dengan cabang a=0 (berbagi subgraf). Latihan: Bangun ROBDD untuk fungsi mayoritas 3-input M(a,b,c) = ab + bc + ac dengan urutan a < b < c.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma model checking formal berbasis BDD untuk verifikasi protokol (di luar lingkup sintesis logika).</p>

  <h4>Keterkaitan</h4>
  <p>ROBDD dipakai dalam analisis fungsi lokal pada komputasi Don't Care (Bab 6) dan pengecekan ekuivalensi komplementer (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun ROBDD global untuk sirkuit pengali 32-bit yang berujung pada kehabisan memori akibat kompleksitas simpul eksponensial.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Optimasi Logika Independen-Teknologi: Aljabar dan Dekomposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada transformasi struktur jaringan Boolean multi-tingkat tanpa ketergantungan pada pustaka sel standar, meliputi operasi aljabar, ekstraksi kernel, eliminasi, dan resubstitusi.</p>

  <details>
  <summary><h3>A. Model Pembagian Aljabar (Algebraic Division) vs Pembagian Boolean</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan algoritma pembagian cepat berbasis ekspresi (algebraic) dengan pembagian penuh berbasis identitas Boolean.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur pembagian aljabar f / d = (q, r) dan mengidentifikasi kasus di mana pembagian Boolean menghasilkan sisa lebih kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pembagian aljabar: kubus pada hasil bagi q dan pembagi d memiliki himpunan variabel saling lepas (orthogonal support).</li>
    <li>Algoritma `WEAK_DIV(f, d)` berbasis himpunan kubus dalam waktu polinomial.</li>
    <li>Contoh kasus pembagian Boolean yang memanfaatkan identitas x * x = x dan x * x' = 0.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian III (§3.2); De Micheli (1994), Bab 8 (§8.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian aljabar memandang ekspresi Boolean sebagai polinomial biasa tanpa menerapkan identitas komplementasi (a * a' = 0) dan idempotensi (a * a = a) selama proses pencocokan suku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil bagi aljabar: f = q * d + r, dengan q = intersection_{c_i in d} {u | u * c_i in f dan supp(u) intersect supp(c_i) = empty}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan f = ac + ad + bc + bd + e dan pembagi d = a + b. Untuk kubus a: {c, d}; untuk kubus b: {c, d}; irisannya q = c + d, dan sisa r = e. Sebaliknya, pada f = x + yz dibagi d = x + y, pembagian aljabar gagal (q=0), padahal secara Boolean (x + y)(x + z) = x + xz + yx + yz = x + yz. Latihan: Hitung hasil bagi aljabar q dan sisa r dari f = abg + acg + adf + aef + gh terhadap pembagi d = b + c.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemecahan SAT solver untuk pembagian Boolean umum skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi primitif dasar bagi algoritma ekstraksi kernel pada Subbab B dan resubstitusi pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membagi f dengan pembagi d yang tidak ortogonal secara aljabar menggunakan algoritma `WEAK_DIV` dan mengharapkan hasil faktorisasi Boolean ditemukan.</p>

  </details>

  <details>
  <summary><h3>B. Ekstraksi Kernel dan Co-Kernel untuk Faktorisasi Bersama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas teknik sistematis menemukan pembagi bersama terbaik antar-simpul jaringan menggunakan himpunan kernel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh kernel dan co-kernel suatu ekspresi Boolean menggunakan algoritma rekursif serta memilih kandidat ekstraksi terbaik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ekspresi bebas-kubus (cube-free) dan kernel ke-0 serta kernel tingkat lebih tinggi.</li>
    <li>Algoritma pembangkitan kernel rekursif beserta pasangan co-kernelnya.</li>
    <li>Konstruksi matriks ko-kernel-kubus untuk mencari perpotongan pembagi bersama di antara banyak fungsi.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian III (§3.3); De Micheli (1994), Bab 8 (§8.3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kernel dari suatu ekspresi SOP f adalah hasil bagi bebas-kubus (tidak ada satu literal pun yang membagi semua sukunya) yang diperoleh dengan membagi f oleh suatu kubus c (disebut co-kernel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangan co-kernel/kernel: k = f / c dengan k bebas-kubus; dua ekspresi f dan g memiliki pembagi aljabar bersama non-kubus jika dan hanya jika irisan antara himpunan kernel f dan g memiliki minimal 2 kubus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f = ace + ade + bce + bde + cfg, pembagian oleh kubus e menghasilkan c(a+b) + d(a+b) -> faktor bebas-kubus k1 = ac + ad + bc + bd (co-kernel e); pembagian k1 oleh a menghasilkan kernel tingkat-0 k2 = c + d (co-kernel ae). Matriks kernel langsung mendeteksi k2 = c + d sebagai pembagi bersama bernilai tinggi. Latihan: Temukan seluruh kernel dan co-kernel dari ekspresi f = abcd + abce + adef.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas heuristik optimasi matriks persegi panjang (rectangle covering) secara detail matematis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel hasil ekstraksi digunakan oleh operasi dekomposisi dan ekstraksi pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah hasil bagi f / c sudah bebas-kubus sebelum memasukkannya ke daftar kernel sehingga menghasilkan pembagi redundan.</p>

  </details>

  <details>
  <summary><h3>C. Operasi Jaringan: Elimination, Decomposition, dan Extraction</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan tiga transformasi struktural utama pada jaringan Boolean multi-tingkat dalam sistem seperti SIS/MIS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan efek dari operasi eliminate, decompose, dan extract terhadap jumlah simpul, literal, dan kedalaman DAG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elimination (collapsing): meruntuhkan simpul perantara ke dalam fanout-nya untuk mengurangi kedalaman level dengan risiko kenaikan literal.</li>
    <li>Decomposition: memecah satu simpul ber-fan-in besar menjadi beberapa simpul lebih kecil memakai pembagi tunggal.</li>
    <li>Extraction: membentuk simpul baru untuk pembagi bersama yang dipakai oleh dua atau lebih simpul berbeda.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian III (§3.4); De Micheli (1994), Bab 8 (§8.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eliminasi simpul v, ditulis value(v), adalah selisih jumlah literal jaringan sebelum dan sesudah simpul v diruntuhkan ke seluruh simpul fanout-nya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi penghematan ekstraksi pembagi d dengan m kemunculan: savings = (m - 1) * (lit(d) - 1) - 1 (untuk kasus multi-literal sederhana).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul x = a + b ber-fanout 3 ke simpul f1, f2, f3 (masing-masing memakai x sekali). Eliminasi x menambah 3 * 2 = 6 literal di f1..f3 dan menghapus 2 literal definisi x plus 3 referensi x (total delta = +1 literal, tetapi memendekkan kedalaman sebesar 1 tingkat). Latihan: Hitung nilai delta literal jika simpul y = abc dipakai oleh 4 simpul berbeda dan kemudian diekstrak dari bentuk terurai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan perintah skrip SIS/ABC spesifik untuk eksekusi berulang (lihat Bab 7 dan Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan mekanisme manipulasi DAG yang dipandu oleh kendala waktu pada Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan elimination tanpa batas ambang literal sehingga ukuran jaringan membengkak tak terkendali dan memperlambat technology mapping.</p>

  </details>

  <details>
  <summary><h3>D. Resubstitusi Berbasis Jaringan dan Penghematan Literal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas teknik menggantikan sebagian fungsi suatu simpul dengan memanfaatkan keluaran simpul lain yang sudah ada di jaringan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan operasi resubstitusi aljabar maupun Boolean untuk menghilangkan logika duplikat antar-cabang jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep resubstitusi: menguji apakah fungsi simpul g dapat dibagi oleh simpul h yang sudah eksis di DAG (tanpa menciptakan siklus).</li>
    <li>Penggunaan resubstitusi berbasis struktur (k-resubstitution) dan resubstitusi berbasis simulasi/SAT pada jaringan besar.</li>
    <li>Evaluasi biaya literal sebelum dan sesudah penyambungan tepi baru.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian III (§3.4.3); Mishchenko et al. (2006), Bagian 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resubstitusi simpul g menggunakan himpunan kandidat {h_1, ..., h_k} adalah penulisan ulang fungsi f_g sebagai fungsi lokal baru f'_g(fanins, h_1, ..., h_k) yang mengurangi jumlah gerbang atau literal sambil mempertahankan perilaku fungsional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat keamanan topologis resubstitusi: h bukan bagian dari TFO(g), atau secara ekuivalen level(h) < level_target(g) bila menjaga kendala kedalaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jaringan memiliki g = ab + ac + d dan simpul lain h = b + c. Karena level(h) tidak bergantung pada g, resubstitusi membagi g oleh h menjadi g = a*h + d, mengurangi ekspresi g dari 5 literal menjadi 3 literal dan menghapus ketergantungan langsung pada b dan c. Latihan: Periksa apakah simpul p = a'b' dapat diresubstitusikan ke dalam q = ab + a'b' + c jika p bergantung pada suatu simpul di dalam TFO(q).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail implementasi berbasis windowing dan simulasi bit-paralel pada ABC (dibahas di Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar metode resubstitusi berbasis Don't Care pada Bab 6 dan optimasi AIG pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima kandidat resubstitusi h yang memperpendek literal di simpul g tetapi membuat simpul kritis h menanggung beban fanout berlebih sehingga merusak timing.</p>

  </details>

  <details>
  <summary><h3>E. Pemfaktoran Cepat (Fast Extract / FX) dan Ekstraksi Kubus Dua-Literal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan algoritma Fast Extract (FX) yang mempercepat faktorisasi pada jaringan industri berkapasitas besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara algoritma FX mengekstrak pembagi dua-kubus dan dua-literal dalam kompleksitas mendekati linear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bottleneck komputasi pada ekstraksi kernel penuh untuk desain ratusan ribu gerbang.</li>
    <li>Pembatasan kandidat pembagi hanya pada pembagi dua-kubus dan kubus dua-literal (double-cube dan single-cube divisors).</li>
    <li>Pembaruan inkremental tabel bobot pasca-ekstraksi untuk menjaga kecepatan eksekusi.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 4; De Micheli (1994), Bab 8 (§8.3.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Double-cube divisor (pembagi dua-kubus) adalah ekspresi bebas-kubus yang terdiri atas tepat dua kubus (seperti ab + cd atau a + bc) yang diekstrak dari dua pasang kubus di dalam SOP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompleksitas ekstraksi pembagi dua-kubus pada suatu simpul dengan k kubus adalah O(k^2) lokal per simpul, jauh lebih ringan dibanding eksplorasi seluruh himpunan kernel berorde eksponensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fungsi f = abc + abd + efc + efd, algoritma FX mendeteksi pasangan kubus dua-literal (c + d) yang muncul dua kali dan kubus dua-literal (ab) serta (ef), lalu mengekstrak simpul t = c + d terlebih dahulu karena bobot penghematan literalnya tertinggi. Latihan: Daftarkan seluruh pembagi dua-kubus dasar dari f = x1 x2 + x1 x3 + x4 x2 + x4 x3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembandingan benchmark waktu eksekusi empiris di berbagai skrip komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metode aljabar klasik sebelum beralih ke optimasi berbasis kondisi sekitar (Don't Care) di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus pembagi dua-literal yang hanya muncul sekali di seluruh jaringan sehingga menambah simpul perantara tanpa penghematan area.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Optimasi Berbasis Don't Care (SDC, ODC, CODC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemanfaatan konteks jaringan sekitar (Satisfiability, Observability, dan Compatible Observability Don't Care) serta penghapusan redundansi untuk menyederhanakan simpul Boolean.</p>

  <details>
  <summary><h3>A. Satisfiability Don't Care (SDC) dari Struktur Fanin Jaringan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana kombinasi nilai sinyal internal yang mustahil terjadi memunculkan SDC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ekspresi SDC suatu simpul dari relasi fungsi simpul-simpul masukan di TFI-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan SDC: kombinasi variabel internal yang melanggar persamaan y_i = f_i(fanins).</li>
    <li>Rumus lokal SDC untuk setiap simpul internal: SDC_i = y_i XOR f_i.</li>
    <li>Penggunaan SDC lokal untuk menyederhanakan tabel kebenaran simpul di hilirnya.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian IV (§4.1); De Micheli (1994), Bab 8 (§8.4.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satisfiability Don't Care (SDC) adalah himpunan pola nilai variabel internal jaringan yang tidak pernah dapat dihasilkan oleh nilai masukan primer mana pun karena keterkaitan logika antarsimpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>SDC global jaringan: SDC = OR_{i} (y_i XOR f_i(x_i)); untuk satu simpul i, kondisi tak mungkin terjadi saat y_i != f_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan simpul p = a & b dan simpul q = a | b memberi masukan ke simpul r = p & ~q. Karena p = 1 mengimplikasikan a = 1 dan b = 1, maka q wajib bernilai 1; kombinasi (p=1, q=0) masuk ke dalam SDC = p & ~q, sehingga fungsi lokal r dapat disederhanakan menjadi konstanta 0. Latihan: Tentukan himpunan SDC pada pasangan simpul x = a ^ b dan y = a & b, lalu sederhanakan f = x & y.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas SDC eksternal (XDC) yang berasal dari asumsi lingkungan antarmuka modul.</p>

  <h4>Keterkaitan</h4>
  <p>Digabungkan dengan ODC pada Subbab B untuk membentuk himpunan Don't Care total suatu simpul.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan SDC yang diturunkan dari jaringan sebelum modifikasi tanpa memperbarui ulang SDC setelah simpul pembentuknya diubah.</p>

  </details>

  <details>
  <summary><h3>B. Observability Don't Care (ODC) dan Metode Propagasi Terbalik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kondisi masukan yang membuat perubahan nilai suatu simpul tidak memengaruhi satu pun keluaran primer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ODC suatu simpul dengan metode turunan Boolean (Boolean difference) di sepanjang lintasan ke keluaran primer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sensitivitas atau Boolean difference dF/dy_i = F|_{y_i=1} XOR F|_{y_i=0}.</li>
    <li>Hubungan ODC sebagai komplemen dari Boolean difference: ODC_i = NOT(dF/dy_i).</li>
    <li>Kebergantungan ODC antar-simpul: perubahan satu simpul dapat membatalkan ODC simpul lain secara bersamaan.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian IV (§4.2); De Micheli (1994), Bab 8 (§8.4.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Observability Don't Care (ODC) pada simpul y_i adalah himpunan kondisi masukan yang menyebabkan nilai seluruh keluaran primer jaringan tetap identik terlepas apakah y_i bernilai 0 atau 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk keluaran primer jamak Z_1, ..., Z_m: ODC_i = AND_{j=1}^m NOT(dZ_j / dy_i) = AND_{j=1}^m (Z_j|_{y_i=1} XNOR Z_j|_{y_i=0}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika simpul y masuk ke gerbang OR dua masukan `Z = y | s`, maka saat s = 1 keluaran Z selalu 1 tidak peduli nilai y. Jadi Boolean difference dZ/dy = ~s, dan ODC_y = s. Jika fungsi lokal y memiliki suku yang hanya aktif saat s = 1, suku tersebut boleh dihapus. Latihan: Hitung ODC simpul w pada rangkaian Z = (w & a) ^ b.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis keteramatan dalam konteks generasi vektor uji ATPG (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi penyusunan CODC yang aman untuk optimasi paralel pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan dua simpul secara bersamaan memakai ODC masing-masing secara terpisah, yang berisiko mengubah perilaku fungsional gabungan.</p>

  </details>

  <details>
  <summary><h3>C. Compatible Observability Don't Care (CODC) untuk Optimasi Aman</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan solusi atas masalah ketidakcocokan ODC saat banyak simpul disederhanakan tanpa recomputasi penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip himpunan bagian kompatibel (CODC) serta urutan perhitungannya dari keluaran ke masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah non-kompatibilitas ODC klasik ketika dua simpul di jalur yang sama atau paralel diubah berurutan.</li>
    <li>Konstruksi CODC secara topologis terbalik (dari PO menuju PI) memakai operator konsensus/penghapusan ketergantungan.</li>
    <li>Keunggulan CODC: himpunan Don't Care yang dijamin tetap valid meski simpul lain juga dimodifikasi memakai CODC-nya.</li>
    <li>Rujukan utama: Brayton et al. (1990), Bagian IV (§4.3); Hassoun & Sasao (2002), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Compatible Observability Don't Care (CODC) adalah himpunan bagian dari ODC yang bersifat saling kompatibel di seluruh simpul jaringan sehingga optimasi menggunakan CODC pada setiap simpul dapat dilakukan secara independen tanpa merusak kebenaran global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyebaran terbalik pada tepi e = (u, v) dengan urutan fanin v ditetapkan (u_1 < ... < u_k): CODC(e) dihitung dari CODC(v) dengan mensyaratkan independensi terhadap variabel masukan berindeks lebih awal via operator smoothing/universal quantification.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gerbang AND dua masukan `v = u1 & u2` dengan prioritas u1 < u2, ODC penuh adalah `u2=0` untuk u1 dan `u1=0` untuk u2. Agar kompatibel, CODC menyusutkan hak Don't Care sehingga u1 mendapat `~u2` dan u2 hanya mendapat kondisi ketika `u1=0` secara tak bersyarat terhadap perubahan u1 (yaitu disaring lewat fungsi awal u1), mencegah keduanya saling menyederhanakan diri menjadi 1 sekaligus. Latihan: Bandingkan ukuran minterm ODC penuh vs CODC untuk tepi masukan gerbang NOR2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian formal teorema kompatibilitas Save-ODC.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung oleh algoritma minimisasi simpul berbasis ESPRESSO dan windowing pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ODC biasa seolah-olah CODC tanpa menghitung ulang ODC setelah setiap penerimaan modifikasi simpul.</p>

  </details>

  <details>
  <summary><h3>D. Minimisasi Simpul Lokal dengan Two-Level Minimizer dan Windowing</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan strategi membatasi ruang komputasi Don't Care menggunakan jendela topologis (window) agar skalabel pada jutaan gerbang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan konsep k-feasible windowing dan memetakan komputasi Don't Care lokal ke minimisasi tabel kebenaran atau SAT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan komputasi Don't Care global berbasis BDD pada desain berskala besar.</li>
    <li>Konsep *windowing*: mengekstrak sub-DAG terisolasi berbatas M tingkat ke arah TFI dan N tingkat ke arah TFO dari simpul target.</li>
    <li>Penyederhanaan fungsi simpul menggunakan minimizer lokal (Espresso/SOP) atau pembuktian SAT berbasis implikasi.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 3; Mishchenko et al. (2006), Bagian 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Window (jendela topologis) untuk simpul pivot v adalah subgraf terhubung dari DAG jaringan yang mencakup v, himpunan akar daun (leaves) di sisi TFI sebagai batas masukan lokal, dan himpunan akar keluaran (roots) di sisi TFO sebagai batas pengamatan lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran jendela standar (n_in, n_out) = (4, 3): melacak hingga 4 tingkat logika mundur dan 3 tingkat logika maju sehingga jumlah variabel masukan jendela berkisar 8-16 buah (terkelola oleh simulasi/SAT cepat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jaringan 500.000 gerbang, menghitung BDD global gagal, tetapi dengan mengekstrak window (3, 2) berisikan 12 gerbang dan 9 variabel daun di sekitar simpul pivot, alat sintesis dapat menghitung SDC/ODC lokal dalam < 1 milidetik dan memangkas 2 gerbang redundan. Latihan: Gambarkan batas leaves dan roots untuk window (2, 1) pada sebuah DAG berisikan 7 simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemecah SAT CDCL (Conflict-Driven Clause Learning) secara internal.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik windowing ini juga menjadi mesin utama pada AIG resubstitution (Bab 7) dan area recovery (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih batas leaves pada window yang tidak membentuk *vertex cut* lengkap dari seluruh jalur ke roots sehingga informasi ketergantungan sinyal bocor keluar jendela.</p>

  </details>

  <details>
  <summary><h3>E. Penghapusan Redundansi dan Optimasi Berbasis Implikasi (Redundancy Removal)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas teknik langsung menghapus koneksi kawat yang stuck-at-0 atau stuck-at-1 redundan melalui pembuktian implikasi logis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara kesalahan stuck-at tak-teruji (untestable fault) dengan redundansi logika dan cara menghapusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema kesetaraan: sebuah koneksi redundan jika dan hanya jika fault stuck-at-0 atau stuck-at-1 pada kawat tersebut tidak dapat dideteksi di keluaran primer.</li>
    <li>Penghapusan kawat redundan diikuti penyebaran konstanta dan penyusutan gerbang.</li>
    <li>Metode *recursive learning* dan *SAT sweeping* untuk menemukan simpul-simpul ekuivalen di seluruh jaringan.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 8 (§8.4.4); Hassoun & Sasao (2002), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SAT sweeping (fraiging) adalah teknik menggabungkan simulasi acak dan pemecah SAT untuk mendeteksi serta menyatukan simpul-simpul yang terbukti ekuivalen secara fungsional (atau saling komplemen) di dalam DAG.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji redundansi kawat w stuck-at-v: bentuk miter M(X) = F_asli(X) XOR F_{w=v}(X); jika M(X) tidak memiliki solusi (UNSAT), maka w dapat diganti konstanta v secara aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangkaian `z = (a & b) | (~a & c) | (b & c)`, suku konsensus `(b & c)` memiliki fault stuck-at-0 yang tak terdeteksi (UNSAT pada miter), sehingga kawat masukan `(b & c)` ke gerbang OR dapat diputus, menghemat 1 gerbang AND2 dan menyusutkan OR3 menjadi OR2. Latihan: Buktikan memakai aljabar atau SAT bahwa fault stuck-at-0 pada jalur `(b & c)` di ekspresi konsensus di atas bersifat redundan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan pola uji (ATPG) untuk pengujian cacat manufaktur di fab (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju teknik rewriting dan fraiging berbasis AIG pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus rangkaian sinkronizer atau penyangga penahan glitch yang sengaja dibuat redundan secara logika statis tanpa memasang atribut `dont_touch`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Penulisan Ulang AIG Berbasis DAG dan Penyeimbangan Kedalaman</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada algoritma optimasi modern berbasis And-Inverter Graph (AIG) seperti yang diimplementasikan di Berkeley ABC, meliputi DAG-aware rewriting, refactoring, balancing, dan perintah komposit.</p>

  <details>
  <summary><h3>A. Prinsip DAG-Aware AIG Rewriting dan Tabel NPN-Equivalence</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah algoritma inti AIG rewriting yang menggantikan subgraf 4-input kecil secara berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara `rewrite` mengevaluasi 4-feasible cut dan menggantinya dengan implementasi AIG optimal dari tabel kelas NPN.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi *k-feasible cut* (dengan k = 4) pada suatu simpul AIG dan ekstraksi fungsi Boolean via *truth table* 16-bit.</li>
    <li>Klasifikasi kelas ekuivalensi NPN (Negation of inputs, Permutation of inputs, Negation of output) yang mereduksi 65.536 fungsi 4-variabel menjadi 222 kelas kanonik.</li>
    <li>Strategi *zero-cost replacement* dan *DAG-aware node sharing* menggunakan tabel structural hashing.</li>
    <li>Rujukan utama: Mishchenko et al. (2006), Bagian 2-4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas ekuivalensi NPN adalah kelompok fungsi Boolean yang dapat diubah satu sama lain hanya dengan menegasikan masukan, menukar urutan masukan, dan/atau menegasikan keluaran; keempat fungsi tersebut memiliki struktur graf AIG dasar yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah fungsi Boolean 4-variabel adalah 2^{2^4} = 65.536; jumlah kelas NPN untuk 4-variabel adalah tepat 222 kelas yang seluruh subgraf AIG optimalnya dapat disimpan dalam tabel lookup pra-komputasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Subgraf 4-input dengan 5 simpul AND2 memiliki truth table 16-bit `0x8888` setelah kanonisasi NPN cocok dengan kelas `ab` (1 simpul AND2) atau bentuk terfaktorkan 3 simpul AND2. Mesin `rewrite` menghitung MFFC (Maximum Fanout-Free Cone) dari simpul saat ini, mengukur potensi penghematan simpul dengan memperhitungkan simpul yang sudah ada di hash table (DAG-aware), lalu menggantinya bila simpul berkurang (atau tetap sama bila mengaktifkan opsi `-z`). Latihan: Hitung banyaknya bit truth table yang dibutuhkan untuk 5-input cut dan jelaskan mengapa k=4 menjadi standar emas AIG rewriting.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian matematis teori grup Polya untuk enumerasi 222 kelas NPN.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi operasi `refactor` (Subbab B) dan *cut enumeration* pada technology mapping (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan penggantian subgraf secara lokal (tree-based) tanpa memeriksa apakah simpul baru sudah eksis di hash table global sehingga melewatkan peluang sharing antar-cabang.</p>

  </details>

  <details>
  <summary><h3>B. AIG Refactoring dan Resubstitution Berbasis Jendela</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas dua pelengkap rewriting yang mampu melompati batas 4-input, yaitu `refactor` dan `resub`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan subgraf dan mekanisme kerja `refactor` (MFFC) terhadap `resub` (k-resubstitution) pada AIG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi cone bebas fanout maksimum (MFFC) berkapasitas besar (10-15 input) pada operasi `refactor`.</li>
    <li>Konversi MFFC menjadi SOP/factored form, penyederhanaan ulang, dan rekonstruksi menjadi pohon AIG baru.</li>
    <li>Algoritma `resub`: menggantikan simpul target menggunakan kombinasi hingga k (biasanya k <= 3) simpul pembagi yang sudah ada di jendela tanpa menambah simpul baru.</li>
    <li>Rujukan utama: Mishchenko et al. (2006), Bagian 3-5; Hassoun & Sasao (2002), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maximum Fanout-Free Cone (MFFC) dari simpul v adalah himpunan simpul di dalam TFI(v) sedemikian rupa sehingga setiap lintasan dari simpul-simpul tersebut menuju keluaran primer wajib melewati v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran penghematan MFFC: bila seluruh simpul dalam MFFC(v) dihapus saat v diganti struktur baru dengan N_baru simpul, keuntungan bersih adalah |MFFC(v)| - N_baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah cone 10-input terdiri dari 18 simpul AND2 di dalam MFFC simpul v. Karena `rewrite` hanya melihat 4-input cut, struktur global cone itu terlewatkan. Operasi `refactor` mengekstrak seluruh 18 simpul tersebut, memfaktorkannya ulang dengan algoritma aljabar cepat menjadi factored form baru, lalu membangunnya kembali hanya dengan 12 simpul AND2 (hemat 6 simpul). Latihan: Identifikasi simpul-simpul mana yang termasuk dan tidak termasuk MFFC(v) pada suatu subgraf kecil yang memiliki satu cabang fanout keluar ke simpul lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemetaan LUT FPGA yang memakai teknik serupa (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Bekerja berdampingan dengan `balance` (Subbab C) dalam membentuk skrip optimasi iteratif (Subbab D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan simpul yang memiliki fanout eksternal keluar dari cone ke dalam perhitungan penghematan MFFC, padahal simpul tersebut tidak dapat dihapus.</p>

  </details>

  <details>
  <summary><h3>C. Penyeimbangan Kedalaman AIG (Tree Balancing) untuk Reduksi Tunda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan algoritma `balance` yang meminimalkan kedalaman level logika AIG menggunakan sifat asosiatif dan komutatif gerbang AND.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan algoritma tree balancing berbobot waktu tiba (arrival time) untuk memangkas kedalaman jalur kritis AIG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi rantai gerbang AND berurutan menjadi pohon biner seimbang (kedalaman O(log2 N)).</li>
    <li>Penyeimbangan sadar-waktu-tiba (arrival-time-aware balancing) dengan menggabungkan sinyal yang datang lebih awal terlebih dahulu.</li>
    <li>Larangan membalik batas tepi yang memiliki inversi (karena AND diikuti NOT bukan operasi asosiatif terhadap AND berikutnya).</li>
    <li>Rujukan utama: Mishchenko et al. (2006), Bagian 4; De Micheli (1994), Bab 8 (§8.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tree balancing pada AIG adalah restrukturisasi pohon multi-input AND (super-gate AND murni tanpa tepi terinversi internal) untuk meminimalkan tinggi maksimum pohon atau waktu tiba maksimum keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk N masukan dengan waktu tiba seragam 0, kedalaman minimum pohon AND2 adalah ceil(log2(N)). Dengan waktu tiba heterogen t_1 <= t_2 <= ... <= t_N, algoritma Huffman-like selalu memasangkan dua sinyal berwaktu tiba terkecil terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat sinyal a, b, c, d memiliki waktu tiba masing-masing 0, 0, 1, dan 3 tingkat, digabung menjadi `(((a & b) & c) & d)`. Rantai linear menghasilkan waktu tiba akhir 4. Dengan pohon seimbang naif `(a & b) & (c & d)`, waktu tiba `c & d` menjadi 4 dan hasil akhir 5. Sebaliknya, algoritma sadar-waktu-tiba memasangkan `(a & b)` (tiba=1), lalu `((a & b) & c)` (tiba=2), dan terakhir digabung dengan `d` (tiba=3) menghasilkan waktu tiba akhir 4 (lebih cepat dari pohon seimbang naif!). Latihan: Susun pohon AND2 optimal untuk 5 sinyal dengan waktu tiba {0, 1, 1, 2, 4}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas restructuring gerbang kompleks pasca-pemetaan yang memakai tunda aktual sel standar (Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan kedalaman awal DAG sebelum masuk ke proses pemetaan berbasis cut pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyeimbangkan rantai NAND2 secara langsung sebagai operator asosiatif tanpa memperhitungkan inversi antar-gerbang.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi Skrip Optimasi Iteratif (resyn, resyn2, dan compress2)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas mengapa kombinasi terurut dari `balance`, `rewrite`, `refactor`, dan `resub` menghasilkan konvergensi QoR jauh lebih baik dibanding eksekusi tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis fungsi setiap langkah dalam skrip standar `resyn2` dan merancang urutan eksekusi sesuai target area atau kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinergi antar-operator: `balance` membuka peluang `rewrite` baru; `rewrite` dan `refactor` mengubah struktur agar `balance` efektif lagi.</li>
    <li>Anatomi skrip klasik `resyn2`: `b; rw; rf; b; rw; rwz; b; rfz; rwz; b` (10 pas cepat).</li>
    <li>Peran zero-cost pass (`rwz`, `rfz`) untuk lolos dari minimum lokal dengan mengacak bentuk tanpa menambah jumlah simpul.</li>
    <li>Rujukan utama: Mishchenko et al. (2006), Bagian 5; Wolf & Glaser (2013), abc Pass.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zero-cost pass (`rwz` / `rfz`) adalah eksekusi rewriting atau refactoring yang mengizinkan penggantian subgraf meskipun jumlah simpul baru sama persis dengan jumlah simpul lama, bertujuan membuka topologi alternatif bagi pas berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus konvergensi standar: setiap iterasi `resyn2` umumnya memangkas 10-25% simpul AIG pada putaran pertama dan melandai < 2% pada putaran ke-3 hingga ke-4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangkaian aritmetika acak dengan 1.200 simpul AIG dan kedalaman 28, menjalankan `rw` berulang kali berhenti di 1.050 simpul (kedalaman 26). Menjalankan satu siklus `resyn2` (`b; rw; rf; b; ...`) mereduksinya menjadi 890 simpul dengan kedalaman 16 karena `balance` meratakan pohon terlebih dahulu sehingga cut 4-input menangkap simpul baru yang sebelumnya terpisah. Latihan: Jelaskan perbedaan dampak urutan `b; rw` dibanding `rw; b` terhadap jumlah simpul dan kedalaman akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan skrip multi-threading atau skrip khusus FPGA LUT-6.</p>

  <h4>Keterkaitan</h4>
  <p>Skrip ini dijalankan langsung oleh mesin `abc` di dalam alur Yosys (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang `resyn2` puluhan kali berturut-turut tanpa batas henti sehingga waktu komputasi membesar tanpa penurunan area berarti.</p>

  </details>

  <details>
  <summary><h3>E. Fraiging (Functionally Reduced AIG) dan Pembersihan Simpul Ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas teknik penggabungan simpul yang berbeda secara struktur tetapi identik secara fungsi Boolean pada AIG.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alur kerja algoritma FRAIG yang memadukan simulasi vektor acak dengan pembuktian SAT inkremental.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan *structural hashing*: hanya mendeteksi kesamaan topologis, gagal mendeteksi `(a & b) | (a & ~b)` ekuivalen dengan `a`.</li>
    <li>Penyaringan kandidat pasangan ekuivalen menggunakan simulasi vektor bit 64-bit dan tabel tanda tangan (signature).</li>
    <li>Verifikasi formal dengan SAT solver inkremental dan penyatuan kelas ekuivalensi sambil menjaga ketiadaan siklus.</li>
    <li>Rujukan utama: Mishchenko et al. (2006), Bagian 2 & 5; Hassoun & Sasao (2002), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FRAIG (Functionally Reduced And-Inverter Graph) adalah AIG semi-kanonik di mana tidak ada dua simpul berbeda yang memiliki fungsi Boolean identik atau saling komplemen terhadap himpunan masukan primer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saringan simulasi: jika dua simpul u dan v menghasilkan vektor simulasi S(u) != S(v) dan S(u) != ~S(v) untuk k vektor uji (misal 1.024 bit), keduanya pasti tidak ekuivalen; hanya pasangan dengan S(u) == S(v) (atau komplemennya) yang dikirim ke SAT solver.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua modul dekoder paralel menghasilkan simpul `n1 = (a | b) & (a | ~b)` dan `n2 = a`. Structural hashing gagal menyatukannya karena grafnya berbeda. Simulasi 64-bit menunjukkan tanda tangan identik, lalu SAT solver membuktikan `n1 XOR n2` bernilai UNSAT; FRAIG menggabungkan `n1` ke `n2` dan menghapus 3 simpul AND2. Latihan: Mengapa saat menggabungkan dua simpul ekuivalen, simpul yang memiliki level topologis lebih tinggi harus diarahkan menunjuk ke simpul berlevel lebih rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemrosesan konflik CDCL di dalam mesin SAT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin jaringan AIG sebersih mungkin sebelum diserahkan ke proses technology mapping di Bab 9 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti simpul berlevel rendah dengan simpul ekuivalen berlevel lebih tinggi di TFO-nya, yang dapat menciptakan siklus kombinasional pada graf.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pustaka Sel Standar dan Anatomi Berkas Liberty (.lib)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada struktur data dan model fisik di dalam berkas Liberty (.lib) yang dibaca oleh synthesizer selama tahap pemetaan teknologi dan optimasi PPA.</p>

  <details>
  <summary><h3>A. Struktur Hierarkis Berkas Liberty (.lib) dan Kelompok Karakterisasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah organisasi berkas Liberty dari level pustaka, level sel, hingga level pin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menafsirkan atribut utama tingkat pustaka, sel, dan pin pada berkas `.lib` standar industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Header pustaka: unit pengukuran (`time_unit`, `capacitive_load_unit`, `voltage_unit`, `leakage_power_unit`), kondisi operasi PVT (`nom_process`, `nom_voltage`, `nom_temperature`), dan ambang slew/delay (`slew_lower_threshold_pct_rise`, `input_threshold_pct_rise`).</li>
    <li>Atribut tingkat sel (`cell`): `area`, `cell_leakage_power`, `dont_use`, `dont_touch`.</li>
    <li>Atribut tingkat pin (`pin`): `direction`, `capacitance`, `max_capacitance`, `max_transition`, `function` (ekspresi Boolean).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 3; Synopsys (2023), Liberty Reference Manual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas Liberty (`.lib`) adalah basis data teks terstruktur standar industri yang menyimpan deskripsi fungsi logika, model pewaktuan, konsumsi daya, dan batasan desain elektrik untuk setiap sel standar dalam suatu teknologi proses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan titik ukur tunda (default 50%-50%): t_delay = t(V_out = 0,5 * V_dd) - t(V_in = 0,5 * V_dd); waktu transisi (slew) umumnya diukur antara 10%-90% atau 20%-80% (dikalibrasi melalui `slew_derate_from_library`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sel `NAND2_X1`, header menyatakan `capacitive_load_unit (1, pf);`, pin masukan `A1` memiliki `capacitance : 0.0025;` (artinya 2,5 fF), pin keluaran `ZN` memiliki `function : "!(A1 & A2)";` dan `max_capacitance : 0.080;` (80 fF). Latihan: Identifikasi 4 atribut wajib pada blok `cell` dan `pin` yang dipakai synthesizer untuk mengecek pelanggaran Design Rule Constraint (DRC).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode simulasi SPICE tingkat transistor untuk menghasilkan angka karakterisasi `.lib` (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh nilai kapasitansi, fungsi, dan tunda di sini menjadi parameter langsung bagi algoritma pemetaan Bab 9-13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua berkas `.lib` yang memiliki `slew_derate_from_library` atau definisi ambang 30%-70% vs 10%-90% berbeda tanpa menyamakan skala, yang menyebabkan kalkulasi tunda keliru.</p>

  </details>

  <details>
  <summary><h3>B. Model Tunda Non-Linear Delay Model (NLDM) dan Interpolasi Bilinear</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara mesin sintesis menghitung tunda propagasi dan slew keluaran menggunakan tabel lookup dua dimensi NLDM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan perhitungan interpolasi bilinear manual dari tabel `cell_rise` / `rise_transition` pada berkas `.lib`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur `lu_table_template` 2D berindeks `input_net_transition` (S_in) dan `total_output_net_capacitance` (C_load).</li>
    <li>Tabel terpisah per busur pewaktuan (`timing_sense`: `positive_unate`, `negative_unate`, `non_unate`) untuk naik (`cell_rise`, `rise_transition`) dan turun (`cell_fall`, `fall_transition`).</li>
    <li>Rumus interpolasi dan ekstrapolasi bilinear saat titik operasi berada di antara indeks tabel.</li>
    <li>Rujukan utama: Synopsys (2023), Liberty NLDM Modeling; Bhatnagar (2002), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Non-Linear Delay Model (NLDM) adalah model pewaktuan berbasis tabel empiris dua dimensi yang memetakan pasangan waktu transisi sinyal masukan dan total kapasitansi beban keluaran ke tunda sel serta waktu transisi keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpolasi bilinear pada grid [x_1, x_2] x [y_1, y_2]: f(x,y) = (1 / ((x_2-x_1)(y_2-y_1))) * [ f(x_1,y_1)(x_2-x)(y_2-y) + f(x_2,y_1)(x-x_1)(y_2-y) + f(x_1,y_2)(x_2-x)(y-y_1) + f(x_2,y_2)(x-x_1)(y-y_1) ].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel `cell_rise` memiliki indeks S_in = {0,02, 0,10} ns dan C_load = {0,01, 0,05} pF dengan nilai pojok (20, 40) ps pada S_in=0,02 dan (36, 60) ps pada S_in=0,10. Untuk S_in = 0,06 ns (tengah) dan C_load = 0,03 pF (tengah), interpolasi bilinear menghasilkan (20+40+36+60)/4 = 39 ps. Latihan: Hitung `cell_fall` dan `fall_transition` untuk S_in = 0,04 ns dan C_load = 0,02 pF dari matriks 2x2 yang diberikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi karakterisasi SPICE di balik angka tabel NLDM.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fungsi biaya tunda inti pada pemetaan berorientasi tunda di Bab 9, Bab 10, dan sizing di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan indeks C_load di luar batas maksimum tabel NLDM sehingga synthesizer melakukan ekstrapolasi linear yang tidak akurat.</p>

  </details>

  <details>
  <summary><h3>C. Model Sumber Arus: CCS (Composite Current Source) dan ECSM</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan keterbatasan NLDM pada node proses sub-45nm dan solusi berbasis bentuk gelombang arus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa model berbasis sumber arus (CCS/ECSM) menggantikan NLDM untuk akurasi beban kawat RC tinggi pada node lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan NLDM: mengasumsikan beban keluaran berupa kapasitor murni tunggal, gagal menangkap efek perisai resistansi kawat (resistive shielding).</li>
    <li>Prinsip CCS Timing: memodelkan driver sebagai sumber arus non-linear bergantung waktu I(t) dan tegangan.</li>
    <li>Peran model penerima kapasitif kompleks (C1, C2) dalam mencocokkan bentuk gelombang tegangan secara akurat.</li>
    <li>Rujukan utama: Synopsys (2023), Liberty CCS Modeling.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Composite Current Source (CCS) adalah model pustaka tingkat lanjut yang merepresentasikan karakteristik driver melalui bentuk gelombang arus keluaran I_out(t) untuk memodelkan beban impedansi RC terdistribusi secara akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arus keluaran total ke jaringan RC: I_drv(t) = f(V_out(t), S_in, t); melalui integrasi numerik terhadap matriks RC beban, diperoleh kurva V_out(t) yang menangkap efek *resistive shielding* saat R_wire sebanding dengan R_on driver.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada node 7nm, kawat panjang memiliki R_wire = 400 Ohm dan C_wire = 20 fF. Driver kuat hanya melihat sebagian kapasitansi di dekat pangkal kawat pada awal transisi (efek resistive shielding), membuat slew awal di pangkal lebih cepat daripada prediksi NLDM berbasis C_total = 20 fF, sementara ujung jauh kawat jauh lebih lambat. CCS memprediksi perbedaan ini dengan deviasi < 2% terhadap SPICE. Latihan: Jelaskan perbedaan data yang disimpan dalam blok `output_current_rise` pada CCS dibanding `cell_rise` pada NLDM.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penyederhanaan model order-reduction jaringan RC (PRIMA/AWE) secara rinci (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting saat menjalankan sintesis sadar-fisik (Bab 11) pada teknologi sub-28nm.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai berkas `.lib` NLDM biasa pada node 14nm/7nm untuk jalur dengan interkoneksi panjang lalu mengharapkan korelasi timing ketat terhadap signoff.</p>

  </details>

  <details>
  <summary><h3>D. Karakterisasi Daya Dinamis (Internal Power) dan Daya Statis (Leakage)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tabel dan atribut konsumsi energi per kejadian switching serta daya bocor per kondisi masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi switching internal sel dan daya bocor rata-rata berdasarkan state probabilitas sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan komponen daya dinamis: daya pengisian beban eksternal (0,5 * C_load * V^2 * f * alpha) vs `internal_power` (energi arus hubung-singkat dan kapasitansi internal sel).</li>
    <li>Tabel 2D `rise_power` / `fall_power` dalam satuan pJ atau uW/MHz berdasarkan S_in dan C_load.</li>
    <li>Tabel `leakage_power` bergantung keadaan logika masukan (`when : "!A1 & A2"`) vs `cell_leakage_power` rata-rata.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 3; Synopsys (2023), Liberty Power Modeling.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Internal power pada Liberty adalah energi yang terdisipasi di dalam batas sel itu sendiri selama proses peralihan logika (meliputi kapasitansi node internal dan arus hubung-singkat PMOS-NMOS sementara), di luar energi pengisian kapasitansi beban eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya dinamis total satu sel: P_dyn = (E_internal(S_in, C_load) + 0.5 * C_load * V_dd^2) * toggle_rate; Daya bocor rata-rata: P_leak = sum_k Prob(state_k) * P_leak(state_k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sel `INV_X2` memiliki E_internal = 0,012 pJ pada S_in=0,05 ns, C_load=0,02 pF, V_dd=0,8 V. Energi beban per transisi penuh adalah 0,5 * 0,02 pF * (0,8)^2 = 0,0064 pJ. Jika pin bertransisi pada toggle rate 200 MHz (100 juta pasang rise+fall per detik), P_dyn = (0,012 + 0,0064) pJ * 2e8 /s = 3,68 uW (di luar faktor pembagian siklus clock tergantung konvensi `internal_power` Liberty). Latihan: Hitung daya bocor rata-rata sel NAND2 jika tabel `leakage_power` bernilai 2 nW (00), 8 nW (01), 10 nW (10), dan 25 nW (11) dengan probabilitas masukan A=0,5 dan B=0,5 saling bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis drop tegangan IR dan electromigration (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fungsi biaya pada optimasi daya selama technology mapping dan pemilihan multi-Vt di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan energi `internal_power` dengan hanya menghitung 0,5 * C_load * V^2 * f, yang sering meleset hingga 30-50% pada teknologi lanjut dengan sel besar atau masukan slew lambat.</p>

  </details>

  <details>
  <summary><h3>E. Keluarga Sel Standar, Kekuatan Drive, Multi-Vt, dan Atribut dont_use</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan ragam varian sel dalam satu pustaka dan bagaimana desainer mengendalikan penggunaannya oleh synthesizer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun strategi seleksi varian drive strength, multi-Vt, serta pengecualian sel melalui atribut `dont_use`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum drive strength (`X0P5`, `X1`, `X2`, `X4`, `X8`, `X16`): hubungan antara luas/kapasitansi masukan dengan resistansi penggerak keluaran.</li>
    <li>Keluarga multi-threshold voltage: LVT (cepat, bocor tinggi), SVT/RVT (seimbang), HVT (lambat, bocor rendah).</li>
    <li>Kapan memberi tanda `dont_use` pada sel bermasalah (sel drive sangat lemah `X0P5`, sel drive raksasa `X32`, sel DFF tanpa reset, atau sel kompleks rentan routability).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 3 & Bab 8; Synopsys (2023), Library Cell Constraints.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-Vt library adalah koleksi sel standar yang identik secara jejak fisik (footprint) dan fungsi logika tetapi menggunakan doping tegangan ambang transistor berbeda (LVT, RVT, HVT) untuk menukar kecepatan terhadap arus bocor statis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penukar footprint: karena jejak pin dan ukuran luar LVT/RVT/HVT identik, swapping `INV_X2_RVT -> INV_X2_LVT` mengubah tunda ~15-25% dan menaikkan leakage 3x-10x dengan delta area = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada desain berdaya rendah, seluruh sel awalnya dipetakan ke HVT. Jalur kritis dengan slack -0,12 ns diperbaiki dengan menukar 4 sel di jalur tersebut dari HVT ke LVT (menghemat 0,14 ns, slack menjadi +0,02 ns), sementara 95% sel non-kritis tetap HVT sehingga total leakage hanya naik 8%. Latihan: Jelaskan mengapa sel inverter ber-drive `X0P5` sering diberi atribut `set_dont_use` pada desain berkecepatan tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain tata letak standar-cell row dan tap-cell di fisik (Buku 02 & Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi algoritma pemetaan berbasis area/tunda (Bab 9-10) dan gate sizing / Vt swapping (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Memblokir terlalu banyak sel kompleks (`AOI`, `OAI`, `MUX`) dengan `dont_use`, yang memaksa synthesizer memecah logika menjadi gerbang NAND/NOR dasar dan memperburuk area serta kedalaman logika.</p>

  </details>

  <details>
  <summary><h3>F. Model Elemen Sekuensial dan Sel Khusus (ICG, Tie-Cell, Level Shifter)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan blok deskripsi elemen sekuensial dan sel infrastruktur daya di dalam berkas `.lib`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca definisi `ff(...)`, constraint `setup`/`hold`, dan fungsi sel khusus seperti Integrated Clock Gating (ICG) serta tie-high/tie-low.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi elemen penyimpan `ff (IQ, IQN)` dan `latch` di Liberty beserta `next_state`, `clocked_on`, `clear`, dan `preset`.</li>
    <li>Tabel kendala pewaktuan sekuensial: `setup_rising`, `hold_rising`, `recovery_rising`, `removal_rising`, dan `min_pulse_width`.</li>
    <li>Sel khusus: `clock_gating_integrated_cell` (ICG), `tiehi`/`tielo` (menghindari sambungan langsung ke rel Vdd/Vss), dan sel multi-bit flip-flop (MBFF).</li>
    <li>Rujukan utama: Synopsys (2023), Liberty Sequential and Special Cell Modeling; Bhatnagar (2002), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrated Clock Gating (ICG) cell adalah sel standar terpadu yang menggabungkan latch peka-level negatif dan gerbang AND (atau OR) dalam satu paket terkarakterisasi untuk menghentikan detak clock secara bebas-glitch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pewaktuan jalur data antar-flip-flop: T_clk_to_q(FF1) + T_comb + T_setup(FF2) <= T_period + T_skew; untuk kendala hold: T_clk_to_q(FF1) + T_comb >= T_hold(FF2) + T_skew.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada berkas `.lib`, pin `D` dari `DFFR_X1` memuat grup `timing() { timing_type : setup_rising; related_pin : "CK"; rise_constraint(...) }` yang diindeks oleh `constrained_pin_transition` (slew D) dan `related_pin_transition` (slew CK). Sementara itu, nilai konstanta `1'b0` pada netlist dipetakan ke sel `TIELO` alih-alih disambung langsung ke `VSS` guna mencegah kerusakan oksida gerbang akibat antena/ESD. Latihan: Mengapa sel ICG menggunakan latch aktif-rendah sebelum gerbang AND untuk clock aktif-naik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis margin OCV/AOCV/POCV pada signoff STA (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi penyisipan clock gating otomatis dan penggabungan multi-bit FF pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus atribut `clock_gating_integrated_cell` atau tidak menyediakan sel ICG di `.lib`, sehingga synthesizer membangun clock gating diskrit dari latch + gerbang AND terpisah yang rawan glitch akibat routing.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Formulasi Technology Mapping Berbasis Pohon (DAGON dan Keutzer)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada algoritma klasik pencocokan pola berbasis pohon (tree covering) yang dicetuskan oleh Keutzer (DAGON) untuk memetakan graf subjek ke pustaka sel standar.</p>

  <details>
  <summary><h3>A. Dekomposisi ke Graf Dasar (Subject Graph) dan Pola Pustaka (Pattern Graphs)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan langkah pra-pemrosesan sebelum pencocokan pohon: menormalkan jaringan dan sel pustaka ke bentuk kanonik NAND2 + INV.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi jaringan logika serta sel pustaka (`AOI21`, `OAI22`, `MUX2`) ke dalam graf dasar NAND2/INV beserta variasi polanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan himpunan gerbang dasar kanonik (base functions): `NAND2` dan `INV` (atau `NOR2` dan `INV`).</li>
    <li>Penguraian jaringan input menjadi *subject graph* berbasis gerbang dasar.</li>
    <li>Pembangkitan seluruh *pattern graph* non-isomorfik untuk setiap sel di pustaka (mengantisipasi simetri pin dan variasi dekomposisi).</li>
    <li>Rujukan utama: Keutzer (1987), Bagian 2-3; De Micheli (1994), Bab 10 (§10.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subject graph adalah representasi graf berarah dari jaringan logika yang hanya tersusun atas primitif kanonik (seperti NAND2 dan NOT); pattern graph adalah representasi graf kanonik dari sebuah sel standar dalam pustaka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan dekomposisi dasar: AND2(a, b) = INV(NAND2(a, b)); OR2(a, b) = NAND2(INV(a), INV(b)); untuk gerbang AND4, terdapat dua bentuk pohon biner tak-isomorfik: rantai seimbang ((a&b)&(c&d)) dan rantai miring (((a&b)&c)&d).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sel `AOI21` dengan fungsi `Y = ~((A1 & A2) | B)` diuraikan ke bentuk dasar menjadi `NAND2(INV(NAND2(A1, A2)), INV(B))`? Koreksi aljabar: `~((A1 & A2) | B) = ~(A1 & A2) & ~B = INV(NAND2(NAND2(A1, A2), INV(B)))`. Jika pustaka tidak menyertakan semua dekomposisi pohon yang mungkin untuk sel 4-input, pemeta pohon akan gagal mencocokkan bentuk alternatif di subject graph. Latihan: Uraikan sel `OAI21` (`Y = ~((A1 | A2) & B)`) menjadi graf NAND2 + INV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi berbasis AIG/cut yang menggantikan graf NAND2+INV pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan masukan graf untuk algoritma pemecahan DAG menjadi hutan pohon pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membuat satu pattern graph untuk sel 4-input asosiatif seperti `NAND4`, sehingga subject graph berbentuk pohon seimbang gagal cocok dengan pola rantai linear.</p>

  </details>

  <details>
  <summary><h3>B. Partisi DAG menjadi Hutan Pohon (Tree Partitioning) pada Titik Multi-Fanout</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan alasan masalah covering DAG umum bersifat NP-hard dan bagaimana DAGON mereduksinya menjadi masalah pada pohon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah DAG jaringan logika pada simpul multi-fanout menjadi kumpulan pohon terpisah beserta pemetaan ulang batasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompleksitas DAG covering (NP-hard) vs tree covering (waktu linear O(|V|)).</li>
    <li>Aturan pemotongan: setiap simpul dengan fanout > 1 dijadikan akar pohon baru dan masukan daun bagi pohon-pohon hilirnya.</li>
    <li>Keterbatasan partisi pohon: sel kompleks tidak dapat melintasi batas simpul multi-fanout (memicu kehilangan peluang pemetaan).</li>
    <li>Rujukan utama: Keutzer (1987), Bagian 3; De Micheli (1994), Bab 10 (§10.2.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tree partitioning adalah prosedur memecah DAG jaringan menjadi himpunan pohon-pohon saling lepas (forest of trees) dengan memutus sisi keluar dari setiap simpul ber-fanout >= 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika DAG G memiliki k simpul ber-fanout >= 2 dan m keluaran primer, jumlah pohon terpisah yang dihasilkan paling banyak k + m pohon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul `n1 = NAND2(a, b)` dipakai oleh `n2 = INV(n1)` dan `n3 = NAND2(n1, c)`. Karena fanout(n1) = 2, DAG dipotong tepat setelah `n1`: Pohon 1 berakar di `n1`, Pohon 2 berakar di `n2` (dengan daun `n1`), dan Pohon 3 berakar di `n3` (dengan daun `n1` dan `c`). Akibatnya, `n1` dan `n2` tidak bisa digabung menjadi satu sel `AND2` tanpa duplikasi simpul `n1`. Latihan: Pecahlah sebuah DAG berisikan 8 simpul dengan 2 titik multi-fanout menjadi hutan pohon terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pemetaan lintas-fanout tanpa pemotongan pohon (dibahas pada Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan unit-unit pohon yang diselesaikan oleh pemrograman dinamis di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan pola sel tunggal menutupi simpul internal yang memiliki fanout eksternal keluar dari pola tanpa menduplikasi simpul tersebut, yang merusak koneksi cabang lain.</p>

  </details>

  <details>
  <summary><h3>C. Pemrograman Dinamis (Dynamic Programming) untuk Optimasi Area pada Pohon</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjabarkan algoritma DAGON yang menemukan penutupan pohon dengan biaya area minimum secara eksak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi penelusuran post-order (bottom-up) untuk menghitung biaya area optimal di setiap simpul pohon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran *post-order* (dari daun ke akar) pada setiap pohon subjek.</li>
    <li>Evaluasi pencocokan seluruh pattern graph di setiap simpul v: Cost(v) = min_{pola p cocok di v} [ Area(p) + sum_{u in daun(p)} Cost(u) ].</li>
    <li>Penambahan pasangan inverter ganda (double-inverter insertion) di setiap sisi graf untuk memperluas peluang pencocokan pola sel terinversi (NAND/NOR/AOI).</li>
    <li>Rujukan utama: Keutzer (1987), Bagian 4; De Micheli (1994), Bab 10 (§10.2.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optimal tree covering untuk area adalah teknik pemrograman dinamis yang menjamin penemuan kombinasi sel pustaka berbiaya area total terkecil bagi sebuah subject tree dalam waktu linear terhadap jumlah simpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Relasi rekurensi DP: C(v) = 0 jika v in leaves; selain itu C(v) = min_{m in Matches(v)} ( Area(cell(m)) + sum_{w in inputs(m)} C(w) ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan area `INV=2`, `NAND2=3`, `AND2=4`, `AOI21=4`. Pada rantai `y = INV(NAND2(a, b))`, simpul `n1 = NAND2(a, b)` cocok dengan `NAND2` (biaya 3). Di akar `y = INV(n1)`: cocok dengan `INV` + biaya(n1) = 2 + 3 = 5, tetapi cocok juga dengan pola `AND2` (daun a, b) dengan biaya 4 + 0 = 4. DP memilih `AND2` (biaya 4). Latihan: Hitung biaya area minimum dan kombinasi sel terpilih pada pohon 5-simpul dengan tabel biaya sel yang diberikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan ukuran drive strength sel yang berbeda pada fungsi yang sama (lihat Subbab D dan Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teoretis bagi seluruh algoritma pencocokan pohon dan variasi untuk tunda pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan penyisipan pasangan inverter virtual pada graf sehingga pohon berbasis `NAND2` gagal dicocokkan dengan sel `NOR2` atau `OR2`.</p>

  </details>

  <details>
  <summary><h3>D. Tree Covering Berorientasi Tunda (Minimum Delay) dan Kurva Trade-Off Area-Tunda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodifikasi pemrograman dinamis DAGON dari fungsi biaya aditif (area) menjadi fungsi biaya maksimum (tunda/arrival time).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan DP untuk meminimalkan waktu tiba di akar pohon serta memahami pencatatan kurva Pareto area-tunda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sifat biaya: area bersifat aditif (penjumlahan cabang), sedangkan waktu tiba bersifat maksima (arrival_out = max_i (arrival_in_i + delay_i)).</li>
    <li>Keterbatasan model beban konstan vs perlunya mempertimbangkan kapasitansi masukan sel (load-dependent delay) saat bottom-up DP.</li>
    <li>Konsep *load-binning* atau penyimpanan kurva solusi Pareto (area vs arrival time) di setiap simpul.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 10 (§10.2.4); Hassoun & Sasao (2002), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva trade-off area-tunda pada suatu simpul adalah himpunan solusi pemetaan tak-terdominasi (Pareto frontier) yang mencatat pasangan (Arrival_Time, Area) terbaik yang dapat dicapai oleh sub-pohon berakar di simpul tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu tiba di akar pola m dengan sel c: T_arr(v, m) = max_{pin_i in inputs(m)} ( T_arr(u_i) + D_pin_to_out(c, pin_i, C_load_v) ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada simpul v, solusi pemetaan A memakai `AOI21_X1` dengan (Area=4, T_arr=120 ps) dan solusi B memakai `NAND2_X2 + INV_X2` dengan (Area=7, T_arr=95 ps). Keduanya disimpan pada kurva Pareto karena A unggul di area dan B unggul di kecepatan; solusi C dengan (Area=8, T_arr=110 ps) dibuang karena didominasi oleh B. Latihan: Saringlah 5 kandidat solusi (Area, T_arr) pada satu simpul untuk menyisakan hanya titik-titik Pareto frontier.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan beban C_load aktual sebelum langkah backward traversal dari akar (lihat Subbab E dan Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep kurva Pareto di sini berkembang menjadi pemilihan supergate dan bin kapasitansi di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan asumsi tunda konstan per sel (unit delay) saat melakukan tree covering untuk desain ASIC berkecepatan tinggi, yang mengabaikan efek fanout dan kapasitansi input.</p>

  </details>

  <details>
  <summary><h3>E. Boolean Matching vs Structural Matching dan Pemanfaatan ROBDD/Signature</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan pencocokan struktural berbasis graf (tree matching) dengan pencocokan fungsional murni (Boolean matching).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan Boolean matching dalam mengenali sel kompleks (seperti MUX, XOR/XNOR, dan sel non-tree) dibanding pencocokan graf struktural.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan *structural matching*: sel seperti `MUX2`, `XOR2`, atau `XNOR2` memiliki representasi graf NAND2/INV yang bercabang (DAG, bukan pohon) dan banyak varian dekomposisi.</li>
    <li>Prinsip *Boolean matching*: menguji apakah fungsi f(x_1, ..., x_n) suatu sub-jaringan ekuivalen NPN dengan fungsi g(y_1, ..., y_m) suatu sel pustaka.</li>
    <li>Metode percepatan Boolean matching: penyaringan dengan tanda tangan simetri variabel, jumlah minterm, dan kanonisasi NPN.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 10 (§10.3); Hassoun & Sasao (2002), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boolean matching adalah teknik pencocokan teknologi berbasis kesetaraan fungsi Boolean (di bawah permutasi dan negasi pin masukan) antara sepotong sub-jaringan subjek dengan sel di dalam pustaka, terlepas dari topologi internal grafnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sel dengan k masukan, terdapat k! * 2^{k+1} kemungkinan pemetaan NPN; untuk k = 4, ruang pencocokan berjumlah 24 * 32 = 768 kombinasi yang dapat disaring menjadi < 5 kandidat lewat signature bobot cofactor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jaringan `y = (a & s) | (b & ~s)` diuraikan ke struktur NAND2 membentuk pola bercabang. Structural tree matcher sering memetakannya ke 3 gerbang NAND2 (total area 9), sedangkan Boolean matcher membandingkan truth table `0xCA` fungsi tersebut terhadap sel `MUX2_X1` di `.lib` dan memetakannya langsung menjadi 1 sel `MUX2_X1` (area 5). Latihan: Hitung jumlah kemungkinan kombinasi NPN untuk sel 3-input dan jelaskan bagaimana simetri antara pin A1 dan A2 pada `AOI21` memangkas ruang pencarian tersebut menjadi setengahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemetaan DAG berbasis cut enumeration modern (dibahas tuntas di Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual dari DAGON (pencocokan pohon struktural) menuju pemetaan DAG berbasis Boolean/NPN modern pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pencocokan pohon struktural murni tanpa Boolean matching ketika pustaka target kaya akan sel multiplexer, adder, dan gerbang XOR/XNOR majemuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemetaan Berbasis DAG, Cut Enumeration, dan Supergate</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada algoritma technology mapping modern berbasis DAG (tanpa memecah jaringan menjadi pohon), khususnya enumerasi k-feasible cut, penyusunan supergate pada pustaka sel standar, dan pemulihan area berbasis area flow.</p>

  <details>
  <summary><h3>A. Algoritma Enumerasi k-Feasible Cut pada AIG/DAG</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah teknik enumerasi seluruh potongan (cut) masukan berkapasitas hingga k (umumnya k = 4 atau 5) di setiap simpul AIG.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung himpunan k-feasible cut pada setiap simpul DAG secara bottom-up menggunakan operasi perkalian himpunan cut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cut C(v): himpunan simpul daun yang memutus seluruh jalur dari masukan primer ke simpul v.</li>
    <li>Definisi *trivial cut* {v} dan *k-feasible cut* (|C| <= k) beserta *cut dominance* (membuang cut yang menjadi superset cut lain).</li>
    <li>Rumus iteratif bottom-up: Phi(v) = { {v} } union { c_1 union c_2 | c_1 in Phi(left), c_2 in Phi(right), |c_1 union c_2| <= k }.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 6; Mishchenko et al. (2006), Bagian 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah k-feasible cut dari simpul v adalah himpunan bagian simpul C dengan ukuran maksimal k sedemikian rupa sehingga setiap lintasan dari masukan primer menuju v melewati tepat satu atau lebih elemen di C, dan tidak ada anggota C yang berada pada jalur antara anggota lain dengan v (irredundant cut).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komputasi himpunan cut di simpul AND2 v dengan anak u dan w: Phi(v) = {{v}} union filter_{<=k}( Phi(u) x Phi(w) ); jumlah cut per simpul umumnya dibatasi oleh parameter `priority cuts` (misalnya 8-12 cut terbaik) agar tetap linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika simpul u memiliki cut {{u}, {a, b}} dan simpul w memiliki cut {{w}, {b, c}}, maka perkalian untuk k=3 di simpul v = AND(u, w) menghasilkan cut baru: {u, w}, {u, b, c}, {a, b, w}, dan {a, b, c} (di samping trivial cut {v}). Semua memiliki ukuran <= 3 sehingga lolos saringan. Latihan: Hitung seluruh 4-feasible cut pada simpul puncak sebuah pohon 6-input yang seimbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan cut khusus arsitektur Look-Up Table (LUT) FPGA (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Himpunan cut yang ditemukan di sini menjadi kandidat sub-fungsi yang akan dicocokkan ke supergate pustaka di Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyaring dominated cuts (misalnya mempertahankan {a, b, c} ketika {a, b} saja sudah membentuk cut valid pada fanin yang sama) sehingga jumlah cut meledak secara kombinatorial.</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan Supergate Library dari Sel Standar (.lib)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa pencocokan langsung ke satu sel tunggal pada DAG menghasilkan efek struktural bias dan bagaimana supergate mengatasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konsep supergate serta proses pra-komputasinya dari kombinasi 1 hingga 3 tingkat sel standar pustaka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi supergate: gabungan kecil 1-3 sel standar yang membentuk fungsi 4-input hingga 6-input beserta karakterisasi tunda dan areanya yang eksak.</li>
    <li>Mengatasi masalah *structural bias* (ketergantungan pada cara jaringan awal diuraikan ke NAND2/AIG).</li>
    <li>Pengelompokan supergate ke dalam tabel hash berdasarkan kelas kanonik NPN dari fungsi 4-5 variabelnya.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 6; Wolf & Glaser (2013), abc Techmap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Supergate adalah komposisi terstruktur dari satu atau beberapa sel standar pustaka (misalnya `NAND2` diikuti `INV`, atau dua `NAND2` masuk ke `NOR2`) yang diperlakukan sebagai satu blok makro komposit dalam pencocokan cut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap fungsi kelas NPN k-input (k <= 5) dipetakan ke daftar supergate tak-terdominasi yang bervariasi dalam komposisi area dan vektor tunda pin-ke-keluaran (pin-to-pin delay profile).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi `F = ~(a & b & c & d)` pada pustaka yang hanya memiliki sel maksimum 3-input (`NAND3`, `NOR2`, `INV`), pencocokan sel tunggal terpaksa berhenti di gerbang 3-input. Pustaka supergate membangkitkan gabungan `NOR2(INV(NAND2(a,b)), INV(NAND2(c,d)))` maupun `NAND2(INV(NAND3(a,b,c)), d)` dan mencocokkan keduanya sekaligus dengan profil tunda pin masing-masing untuk dipilih sesuai waktu tiba aktual sinyal a, b, c, d. Latihan: Bangun 2 supergate berbeda untuk fungsi 4-input `F = (a & b) | (c & d)` menggunakan hanya sel `NAND2`, `NOR2`, dan `INV`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan sel dengan banyak keluaran (multi-output cells seperti full-adder 2-output) secara penuh (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani berkas Liberty (Bab 8) ke mesin pencocokan berbasis cut pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangkitkan supergate hingga kedalaman terlalu besar (>4 tingkat sel) yang menyebabkan tabel supergate berukuran gigabita dan memperlambat waktu mulai sintesis.</p>

  </details>

  <details>
  <summary><h3>C. Estimasi Area Flow dan Exact Area pada Pemetaan DAG</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyelesaikan masalah penghitungan biaya area pada DAG yang memiliki simpul ber-fanout ganda (berbagi logika).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan metrik `area flow` (estimasi global cepat) dan `exact area` (perhitungan lokal berbasis MFFC) dalam pemilihan cut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa penjumlahan area pohon biasa salah besar pada DAG: menghitung ganda area sub-jaringan yang dibagi bersama.</li>
    <li>Definisi *area flow*: membagi area kumulatif simpul dengan perkiraan jumlah fanout-nya (`EstRefs`).</li>
    <li>Definisi *exact area*: menghitung pengurangan area aktual jika suatu cut dipilih dan simpul-simpul yang hanya direferensikan oleh cut tersebut (MFFC lokal) dihapus.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 6; Mishchenko et al. (2006), Bagian 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Area flow (AF) adalah heuristik biaya aditif untuk DAG mapping yang mendistribusikan biaya area sebuah simpul secara merata kepada seluruh fanout-nya guna menghargai simpul yang dipakai bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AreaFlow(v, cut C) = [ Area(supergate(C)) + sum_{u in C} AreaFlow(u) ] / max(1, EstRefs(v)); dengan EstRefs(v) adalah rata-rata tertimbang antara jumlah fanout struktural di AIG dan referensi pemetaan pas sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul `u` memiliki area flow 4 dan dipakai oleh 4 simpul hilir (`EstRefs = 4`). Saat simpul hilir mengevaluasi cut yang memakai `u`, biaya yang dibebankan hanyalah `4 / 4 = 1` per cabang, sehingga pemeta cenderung memilih `u` ketimbang menduplikasi logika `u` di keempat cabang (yang total areanya menjadi 16). Setelah pemetaan awal, pas lanjutan memakai `exact area` dengan melacak referensi aktual. Latihan: Hitung `AreaFlow` untuk simpul v dengan area supergate = 6, memiliki 2 masukan cut ber-AreaFlow 3 dan 5, serta `EstRefs(v) = 2`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan khusus optimasi switching power (dibahas di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metrik pembanding dalam alur pemetaan multi-pas pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `exact area` pada pas pemetaan pertama sebelum ada satu pun pemetaan awal yang menentukan jumlah referensi simpul aktual.</p>

  </details>

  <details>
  <summary><h3>D. Alur Pemetaan Multi-Pas (Delay Pass, Area Flow Pass, Exact Area Pass)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan strategi eksekusi pemetaan berulang multi-pas untuk mencapai keseimbangan optimal antara tunda jalur kritis dan area total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri urutan 3 hingga 4 pas pemetaan pada pemeta DAG modern serta alasan di balik setiap pas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pas 1 (Delay-oriented pass): memilih cut dan supergate di setiap simpul untuk meminimalkan arrival time maksimum global tanpa memedulikan area berlebih.</li>
    <li>Pas 2 (Global area recovery via Area Flow): menghitung required time secara top-down dari PO, lalu memilih ulang cut ber-area-flow terendah pada simpul yang memiliki slack positif.</li>
    <li>Pas 3 (Local area recovery via Exact Area): penyempurnaan akhir memakai exact area sambil menjaga batas required time.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 6; Synopsys (2023), Delay and Area Recovery.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slack-constrained area recovery adalah proses mengganti pilihan cut/supergate pada jalur non-kritis menjadi alternatif berarea lebih kecil selama waktu tiba baru tidak melampaui required time simpul tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat penerimaan cut pengganti C' di simpul v saat pas area recovery: Arrival(v, C') <= Required(v) dan ExactArea(v, C') < ExactArea(v, C_lama).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pas 1 mencapai waktu tiba terburuk 850 ps di semua PO dengan luas total 12.000 um^2. Pada target periode clock 1.000 ps, Pas 2 menetapkan required time 1.000 ps di PO dan menyebar ke belakang; seluruh jalur dengan slack > 150 ps diperbolehkan mengganti supergate cepat-besar menjadi supergate lambat-kecil, memangkas area menjadi 9.200 um^2 sementara waktu tiba tetap <= 980 ps. Latihan: Jelaskan mengapa Pas 2 harus menggunakan required time hasil Pas 1 (atau target SDC) saat memilih ulang cut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sizing diskrit ulang dan penyisipan buffer pasca-mapping (Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan netlist terpetakan awal sebelum masuk tahap estimasi kawat (Bab 11) dan perbaikan QoR pasca-pemetaan (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan Pas 1 berhenti tanpa menjalankan pas area recovery sehingga jalur non-kritis dibanjiri sel berkecepatan tinggi yang boros area dan daya.</p>

  </details>

  <details>
  <summary><h3>E. Pencocokan Berbasis Beban Aktual dan Pemilihan Cut Sadar-Gain (Gain-Based Mapping)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan integrasi model tunda linier/gain-based (Logical Effort) ke dalam pemilihan cut untuk menghindari iterasi sizing berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung estimasi tunda berbasis logical effort (parasitic delay + effort delay) pada tahap pemilihan cut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paradoks chicken-and-egg pada technology mapping: tunda sel bergantung pada C_load hilir, padahal sel hilir belum dipilih saat traversal bottom-up.</li>
    <li>Solusi *gain-based synthesis* (Logical Effort): memisahkan tunda intrinsik (p) dan faktor skala beban (g * h) untuk memperkirakan tunda konstan jika sel diskalakan proporsional terhadap bebannya.</li>
    <li>Penyelarasan kapasitansi masukan dan pemilihan drive strength awal selama traversal top-down.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 6; Bhatnagar (2002), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gain-based synthesis adalah metode pemetaan teknologi yang mengasumsikan setiap sel dapat diukur ulang (sized) secara kontinu untuk menjaga rasio beban terhadap kapasitansi masukan (electrical effort) tetap konstan, sehingga tunda per tingkat dapat diprediksi sebelum ukuran sel final ditetapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model tunda linear Logical Effort: D = tau * (g * h + p), dengan g = logical effort sel, h = C_load / C_in (electrical effort), p = parasitic delay, dan tau = konstanta tunda inverter teknologi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada teknologi dengan tau = 10 ps, gerbang `NAND2` memiliki g = 4/3 dan p = 2. Jika pemeta menargetkan electrical effort seragam h = 3, estimasi tunda satu tingkat NAND2 adalah 10 * ((4/3)*3 + 2) = 60 ps, terlepas dari berapa beban absolut di hilir (karena ukuran `X1/X2/X4` akan disesuaikan belakangan agar C_load/C_in mendekati 3). Latihan: Hitung estimasi tunda gerbang `NOR2` (g = 5/3, p = 2) pada kondisi tau = 10 ps dan h = 3, lalu bandingkan dengan `NAND2`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori lengkap desain transistor Logical Effort (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke algoritma gate sizing dan buffering diskrit pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan hasil estimasi gain-based mapping selalu tercapai di dunia nyata tanpa memeriksa batas `max_capacitance` atau ukuran maksimum sel (`X16`) yang tersedia di pustaka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pemodelan Kapasitansi Kawat: Wire Load Model hingga Sintesis Sadar-Fisik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada cara synthesizer memodelkan efek parasitik interkoneksi (R dan C kawat) sebelum routing fisik dilakukan, mulai dari Wire Load Model hingga topologi sadar-fisik.</p>

  <details>
  <summary><h3>A. Wire Load Model (WLM): Tabel Fanout-ke-Panjang dan Mode Top/Enclosed</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah model statistik klasik berbasis fanout yang digunakan dalam sintesis logika non-fisik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung estimasi kapasitansi dan resistansi kawat dari tabel Wire Load Model serta membandingkan mode propagasi hierarki.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tabel WLM di berkas `.lib`: pemetaan jumlah fanout net -> perkiraan panjang kawat (L), C_wire = L * C_per_unit, dan R_wire = L * R_per_unit.</li>
    <li>Pemilihan otomatis WLM berdasarkan estimasi luas blok desain (`wire_load_selection`).</li>
    <li>Perbedaan tiga mode hierarki WLM: `top` (paling pesimis), `enclosed` (blok terkecil pelingkup net), dan `segmented` (antar-batas hierarki).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 3 & Bab 5; Synopsys (2023), Wire Load Models.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wire Load Model (WLM) adalah model empiris berbasis statistik pasca-routing dari desain referensi sebelumnya yang memperkirakan panjang, kapasitansi, dan resistansi sebuah net hanya berdasarkan jumlah fanout-nya dan total luas blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitansi beban total net pada WLM: C_total(net) = C_wire(fanout, blok) + sum_{pin in sinks(net)} C_pin(pin); dengan C_wire = length(fanout) * capacitance_factor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pustaka WLM `medium_10k`, sebuah net ber-fanout 3 memiliki panjang estimasi 25 um, faktor C = 0,2 fF/um, dan R = 0,15 Ohm/um, sehingga C_wire = 5,0 fF dan R_wire = 3,75 Ohm. Jika masing-masing 3 pin penerima berkapasitansi 2,0 fF, maka C_total = 5,0 + 3*(2,0) = 11,0 fF. Latihan: Hitung C_total dan R_wire sebuah net ber-fanout 5 jika tabel WLM memberi panjang 40 um plus kemiringan (slope) 12 um per fanout tambahan di atas 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi parasitik RC 3D penuh (SPEF) pasca-routing (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan nilai C_load yang dimasukkan ke interpolasi tabel NLDM pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan WLM mode `top` untuk seluruh sub-modul kecil di dalam SoC raksasa, yang menyebabkan synthesizer menyisipkan buffer raksasa secara berlebihan untuk kawat lokal yang sebenarnya sangat pendek.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan WLM pada Teknologi Sub-90nm dan Efek Interkoneksi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa asumsi statistik WLM runtuh pada node teknologi modern di mana tunda kawat mendominasi tunda gerbang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis sumber kesalahan korelasi WLM pada teknologi sub-90nm hingga sub-7nm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran dominasi tunda: di bawah 90nm, tunda RC kawat panjang (>60% tunda jalur) melampaui tunda intrinsik gerbang.</li>
    <li>Kegagalan korelasi fanout-ke-panjang: dua net sama-sama ber-fanout 2 dapat memiliki panjang 5 um (lokal) atau 1.500 um (lintas chip).</li>
    <li>Munculnya siklus iterasi tak berujung (timing closure loop) antara sintesis logika dan place-and-route.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 9; Synopsys (2023), Limitations of Wire Load Models.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Miskorelasi WLM adalah selisih ekstrem antara estimasi tunda net berbasis fanout saat sintesis terhadap tunda aktual net berbasis jarak Manhattan (HPWL) setelah penempatan sel fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda kawat terdistribusi model Elmore: T_elmore = 0,5 * R_wire * C_wire + R_wire * C_sink_total = 0,5 * r * c * L^2 + r * L * C_sink (tumbuh kuadratik terhadap panjang L tanpa repeater).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah net ber-fanout 1 menghubungkan blok DSP di sisi kiri chip ke memori SRAM sejauh L = 1.200 um (r = 0,8 Ohm/um, c = 0,2 fF/um, C_sink = 3 fF). WLM memprediksi panjang hanya 10 um (T_elmore ~ 0,03 ps), sedangkan fisik aktual menghasilkan T_elmore = 0,5*(960)*(240 fF) + 960*(3 fF) = 118 ps, meleset ribuan kali lipat. Latihan: Hitung peningkatan tunda Elmore apabila panjang kawat tanpa repeater digandakan dari 500 um menjadi 1.000 um.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi efek induktansi L dan crosstalk kopling kapasitif C_c pada STA signoff (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama hadirnya mode sintesis sadar-fisik pada Subbab C dan D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan optimasi agresif dengan WLM usang pada node 28nm ke bawah, yang menyebabkan desain lulus sintesis namun gagal parah saat routing.</p>

  </details>

  <details>
  <summary><h3>C. Mode Topographical dan Physical-Aware Synthesis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan cara sintesis modern memakai data floorplan dan penempatan kasar virtual (coarse placement) untuk memprediksi panjang kawat secara akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alur kerja sintesis topografis (seperti `compile_ultra -spg` / Physical Guidance) dan artefak fisik yang dibutuhkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan fisik untuk sintesis topografis: berkas LEF/NDM (geometri makro & sel), lapisan routing (tech LEF / TLUPlus), dan floorplan DEF (batas area, posisi pin IO, posisi makro SRAM/PLL).</li>
    <li>Penempatan kasar virtual (virtual coarse placement) di dalam synthesizer dan estimasi panjang kawat berbasis rute Steiner/HPWL.</li>
    <li>Ekspor panduan penempatan fisik (physical guidance / DEF) menuju alat Place-and-Route.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 9; Synopsys (2023), Design Compiler Graphical / Topographical Mode.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sintesis topografis (physical-aware synthesis) adalah metode sintesis yang melakukan penempatan sel virtual di atas floorplan aktual secara simultan selama optimasi logika dan pemetaan teknologi guna menghitung parasitik R/C kawat berdasarkan koordinat fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi panjang kawat Half-Perimeter Wirelength (HPWL): L_HPWL = (max_x - min_x) + (max_y - min_y) dari kotak pembatas (bounding box) seluruh pin yang terhubung pada net.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam mode topografis dengan floorplan DEF berukuran 1.000 x 1.000 um, synthesizer menempatkan register pengirim di koordinat (100, 200) dan register penerima di (850, 750) yang terhalang makro SRAM di tengah. Synthesizer langsung menghitung jarak rute memutar L ~ 1.400 um, menyisipkan 2 repeater buffer selama sintesis, dan menulis koordinat kasar ke DEF untuk P&R. Latihan: Hitung nilai HPWL untuk sebuah net 3-pin dengan koordinat pin (50, 100), (250, 400), dan (180, 120).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail algoritma global placement analitik (ePlace/RePlAce) atau detail routing maze/A* (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menggantikan posisi WLM untuk memberi data beban kawat yang akurat ke optimasi timing dan sizing pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan sintesis topografis dengan floorplan DEF yang pin I/O dan makro-makronya masih menumpuk di titik asal (0, 0), yang justru merusak estimasi panjang kawat.</p>

  </details>

  <details>
  <summary><h3>D. Zero-Wire-Load Synthesis dan Restrukturisasi Sadar-Kongesti</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas dua topik khusus dalam estimasi fisik saat sintesis: pendekatan Zero-WLM untuk iterasi cepat dan mitigasi kongesti routing sejak tahap sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan Zero-WLM layak dipakai serta bagaimana synthesizer mendeteksi dan mengurai area padat routing (congestion hotspot).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep Zero-Wire-Load Model (Z-WLM): mengabaikan C_wire saat sintesis awal agar tidak terjadi over-buffering oleh WLM pesimis sebelum P&R.</li>
    <li>Pemetaan peta kepadatan pin (pin density) dan kebutuhan track routing global (GRC) selama sintesis topografis.</li>
    <li>Teknik mitigasi kongesti saat sintesis: pembatasan sel berkepadatan pin tinggi (`AOI222`, `MUX4`), pelebaran sel virtual, dan penguraian pohon MUX raksasa.</li>
    <li>Rujukan utama: Synopsys (2023), Congestion Optimization in Physical Synthesis; Bhatnagar (2002), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongesti routing pada tahap sintesis adalah kondisi ketika estimasi jumlah jalur kawat yang melintasi batas sel kisi routing global (Global Routing Cell / GRC) melebihi kapasitas track logam yang tersedia pada lapisan tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kongesti GRC: R_cong = Demand_tracks / Supply_tracks; area dengan R_cong > 1,0 memerlukan pengurangan kepadatan logika atau pemindahan struktur mux kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah crossbar multiplexer 16x16 pada jalur bus 64-bit memusatkan ratusan sel `MUX4` di area sempit dengan kepadatan pin > 0,85 per site dan kongesti GRC 1,25. Dengan mengaktifkan opsi sadar-kongesti (`compile_ultra -spg -congestion`), synthesizer menyebarkan logika dekoder dan membatasi pengelompokan sel ber-pin padat sehingga kongesti turun ke 0,92. Latihan: Jelaskan risiko memakai Zero-WLM pada desain berfrekuensi tinggi dengan makro memori tersebar luas tanpa menjalankan sintesis topografis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan DRC/short routing aktual pada lapisan metal M1-M10 (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pemilihan sel pustaka pada Bab 8 dan penutupan QoR pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kongesti > 1,10 lolos dari tahap sintesis topografis dengan harapan P&R akan menyelesaikannya secara ajaib tanpa merusak timing.</p>

  </details>

  <details>
  <summary><h3>E. Aliran Balik (Back-Annotation) SPEF dan Re-Sintesis Inkremental</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara memanfaatkan berkas parasitik aktual pasca-placement/routing (SPEF/PDEF) untuk melakukan perbaikan inkremental pada netlist sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan alur back-annotation parasitik dari P&R kembali ke synthesizer untuk iterasi penutupan timing inkremental.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran berkas SPEF (Standard Parasitic Exchange Format) dan PDEF dalam membawa data R/C aktual ke mesin sintesis.</li>
    <li>Perbedaan re-sintesis penuh vs *incremental compile* (`compile_ultra -incremental`) menggunakan parasitik teranotasi.</li>
    <li>Menjaga stabilitas penempatan fisik saat melakukan gate sizing atau restructuring lokal pasca-back-annotation.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 9; Synopsys (2023), Back-Annotation and Incremental Synthesis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Back-annotation parasitik adalah proses memasukkan nilai resistansi dan kapasitansi interkoneksi aktual dari tahap fisik (dalam format SPEF atau SDF) ke dalam lingkungan sintesis untuk menggantikan model estimasi WLM/topografis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi pembaruan inkremental: hanya netlist pada region atau jalur dengan WNS_post_place < 0 yang diizinkan mengalami sizing/restructuring agar korelasi bagian lain yang sudah lulus tetap terjaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah tahap initial placement di P&R, berkas SPEF diekspor dan dibaca oleh Design Compiler (`read_parasitics design.spef`). Ditemukan 12 jalur kritis baru akibat kawat panjang tak terduga; menjalankan `compile_ultra -incremental` memetakan ulang 30 sel di jalur tersebut dan menutup WNS dari -0,22 ns menjadi +0,01 ns tanpa mengubah 98% netlist lainnya. Latihan: Mengapa menjalankan re-sintesis penuh dari nol (non-inkremental) setelah membaca SPEF sering kali justru membatalkan validitas file SPEF itu sendiri?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik Engineering Change Order (ECO) fisik pasca-signoff tape-out (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus umpan balik fisik menuju optimasi inkremental pada Bab 13 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca berkas SPEF pasca-routing ke dalam synthesizer lalu melakukan perubahan topologi besar-besaran yang menghapus nama-nama net asli sehingga data parasitik di SPEF tidak lagi cocok.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kendala Sintesis (SDC) dan Penganggaran Waktu Awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penggunaan Synopsys Design Constraints (SDC) khusus sebagai fungsi kendala pengarah optimasi sintesis logika (bukan prosedur analisis STA signoff mendalam).</p>

  <details>
  <summary><h3>A. Definisi Clock Utama, Generated Clock, dan Clock Uncertainty untuk Sintesis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara mendefinisikan domain clock dan margin ketidakpastian yang memandu synthesizer mengoptimalkan jalur register-ke-register.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis perintah `create_clock`, `create_generated_clock`, dan `set_clock_uncertainty` yang tepat sasaran untuk tahap sintesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perintah `create_clock`: periode, bentuk gelombang (`-waveform`), dan penanganan *virtual clock* untuk jalur I/O.</li>
    <li>Perintah `create_generated_clock` untuk pembagi clock internal (`-divide_by`, `-multiply_by`, `-edges`) agar relasi fase tetap terlacak.</li>
    <li>Penetapan `set_clock_uncertainty` saat sintesis: menyisipkan anggaran margin untuk *clock jitter*, *clock skew* pra-CTS, dan margin OCV awal.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 6; Synopsys (2023), SDC Constraints for Synthesis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clock uncertainty pada tahap sintesis adalah pengurangan waktu efektif periode clock yang sengaja ditambahkan desainer untuk mencadangkan margin bagi ketidaksempurnaan pohon clock fisik (skew), jitter PLL, dan variasi proses sebelum CTS dibangun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periode efektif target sintesis: T_eff = T_period - T_uncertainty_setup; misalnya untuk T_period = 2,0 ns (500 MHz) dan uncertainty pra-CTS 0,25 ns, synthesizer mengoptimalkan logika kombinasional agar muat dalam 1,75 ns.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pembagi frekuensi membagi clock 100 MHz (`clk_main`, T=10 ns) menjadi 50 MHz di output flip-flop `u_div/Q`. Jika desainer memakai `create_clock` baru alih-alih `create_generated_clock -source [get_ports clk_main] -divide_by 2 [get_pins u_div/Q]`, synthesizer tidak menghitung tunda jaringan clock menuju `u_div/CK` dan menganggap kedua clock asinkron/terpisah secara fase. Latihan: Tuliskan baris perintah SDC untuk clock 400 MHz dengan duty cycle 50%, latency sumber 0,3 ns, dan uncertainty pra-CTS 0,15 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis propagasi clock tree pasca-CTS atau derating AOCV/POCV pada signoff STA (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan batas required time bagi seluruh mesin pemetaan (Bab 10) dan optimasi jalur kritis (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memberi `set_clock_uncertainty` saat sintesis (memakai nilai default 0), sehingga netlist hasil sintesis ber-slack +0,01 ns langsung gagal saat CTS memunculkan skew fisik 0,15 ns.</p>

  </details>

  <details>
  <summary><h3>B. Penganggaran Batas Masukan dan Keluaran (Input/Output Delay & Driving Cell)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pemodelan antarmuka batas modul terhadap dunia luar melalui `set_input_delay`, `set_output_delay`, `set_driving_cell`, dan `set_load`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun anggaran waktu batas (boundary timing budget) pada port I/O blok agar logika tepi teroptimasi seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep penganggaran waktu port I/O: alokasi persentase periode (misal 60% eksternal, 40% internal) bila modul disintesis terpisah (bottom-up).</li>
    <li>Perintah `set_input_delay` dan `set_output_delay` mengacu ke clock fisik atau virtual clock.</li>
    <li>Pemodelan kekuatan penggerak luar (`set_driving_cell` / `set_input_transition`) dan beban luar (`set_load`) agar port tidak diasumsikan memiliki drive tak terhingga atau beban nol.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 6; Synopsys (2023), Constraining I/O Ports.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input delay adalah waktu tunda eksternal yang telah terpakai oleh logika di luar blok sebelum sinyal tiba di port masukan blok pada tepi clock acuan; output delay adalah waktu yang dibutuhkan logika eksternal setelah sinyal meninggalkan port keluaran blok sebelum ditangkap register luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa anggaran logika internal untuk jalur input-ke-register: T_int_in = T_period - T_input_delay - T_setup - T_uncertainty; untuk register-ke-output: T_int_out = T_period - T_clk_to_q - T_output_delay - T_uncertainty.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok A berperiode 10 ns menerima data dari blok tetangga dengan `set_input_delay -max 6.0 -clock clk [get_ports data_in]` serta `set_driving_cell -lib_cell BUF_X2 [get_ports data_in]`. Synthesizer hanya memiliki sisa anggaran < 4,0 ns dari port `data_in` ke FF internal pertama dan memperhitungkan slew keluaran `BUF_X2` alih-alih mengasumsikan sinyal ideal 0 ps. Latihan: Hitung sisa anggaran logika internal untuk port keluaran jika T_period = 5 ns, T_clk_to_q = 0,25 ns, T_uncertainty = 0,2 ns, dan `set_output_delay -max 3.0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakterisasi timing antarmuka board/DDR tingkat sistem (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi penyanggaan (buffering) port masukan/keluaran pada optimasi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan port masukan dan keluaran tanpa `set_input_delay`/`set_output_delay` atau tanpa `set_driving_cell`, yang membuat logika antarmuka sama sekali tidak dioptimalkan oleh synthesizer.</p>

  </details>

  <details>
  <summary><h3>C. Pengecualian Pewaktuan Saat Sintesis: False Path, Multicycle Path, dan Group Path</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana mengarahkan fokus energi optimasi synthesizer dengan mengecualikan jalur non-fungsional dan mengelompokkan jalur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan `set_false_path`, `set_multicycle_path`, dan `group_path` untuk mencegah pemborosan area atau kegagalan penutupan jalur kritis palsu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan `set_false_path` untuk jalur sinyal konfigurasi statis, reset asinkron, dan lintasan CDC antar-clock asinkron (`set_clock_groups -asynchronous`).</li>
    <li>Penggunaan `set_multicycle_path -setup N` dan `-hold (N-1)` untuk operator aritmetika multi-siklus agar tidak dipaksa tutup dalam 1 siklus.</li>
    <li>Strategi `group_path -weight` dan `-critical_range` untuk mencegah satu jalur terburuk memblokir optimasi jalur kritis lain.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 6; Synopsys (2023), Timing Exceptions and Path Groups.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Path grouping adalah pengelompokan jalur pewaktuan ke dalam kategori terpisah (misal `REG2REG`, `IN2REG`, `REG2OUT`) sehingga mesin optimasi sintesis berusaha memperbaiki slack pada setiap grup secara paralel, tidak hanya terpaku pada satu jalur terburuk global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pasangan multicycle N siklus: `set_multicycle_path N -setup -from A -to B` wajib disertai `set_multicycle_path (N-1) -hold -from A -to B` agar pemeriksaan hold tetap berada di tepi peluncuran siklus ke-0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pengali 64-bit bekerja dalam 2 siklus clock (T=2 ns). Tanpa `set_multicycle_path 2 -setup`, synthesizer mencoba memaksa pengali selesai dalam 2 ns, gagal dengan WNS = -1,4 ns, dan membuang ribuan um^2 buffer serta menghentikan optimasi jalur `REG2REG` lain yang hanya kurang -0,05 ns. Memasang multicycle 2 dan `group_path` langsung membebaskan synthesizer untuk menutup jalur-jalur 1-siklus tersebut. Latihan: Mengapa melupakan klausa `-hold (N-1)` setelah memasang `set_multicycle_path 3 -setup` menyebabkan ribuan pelanggaran hold palsu?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penelusuran formal verifikasi kebenaran false path menggunakan model checker.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan prioritas jalur yang dikerjakan oleh algoritma restructuring dan sizing pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang `set_false_path` pada jalur fungsional yang sebenarnya aktif dalam 1 siklus hanya demi membuat laporan sintesis tampak hijau.</p>

  </details>

  <details>
  <summary><h3>D. Kendala Aturan Desain (DRC): Max Transition, Max Capacitance, dan Max Fanout</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan kendala elektrik wajib (Design Rule Constraints) yang selalu diprioritaskan di atas optimasi area dan sering kali di atas timing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sumber kendala DRC (pustaka `.lib` vs skrip SDC) dan cara synthesizer memperbaikinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber DRC: nilai default di `.lib` vs penimpaan lebih ketat melalui `set_max_transition`, `set_max_capacitance`, dan `set_max_fanout` di SDC.</li>
    <li>Dampak fisik pelanggaran transisi lambat: kenaikan daya hubung-singkat, ketidakakuratan interpolasi tabel NLDM, dan kerentanan noise.</li>
    <li>Hierarki prioritas synthesizer: perbaikan pelanggaran DRC (transisi/kapasitansi) selalu diutamakan saat `compile`.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 6; Synopsys (2023), Design Rule Constraints.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Design Rule Constraints (DRC) dalam sintesis adalah batasan elektrik maksimum pada waktu transisi sinyal (slew), beban kapasitif total, atau jumlah fanout yang tidak boleh dilanggar oleh satu pun net agar rangkaian berfungsi andal secara fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kendala efektif pada suatu pin/net: MaxTrans_efektif = min(MaxTrans_lib, MaxTrans_SDC); MaxCap_efektif = min(MaxCap_lib, MaxCap_SDC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sinyal kontrol `mode_sel` terhubung ke 120 flip-flop dengan total C_load = 350 fF, melebihi `max_capacitance` driver `BUF_X2` (80 fF). Synthesizer secara otomatis menyisipkan pohon buffer 2 tingkat (`BUF_X4` menggerakkan empat `BUF_X2`, masing-masing menggerakkan 30 FF) untuk memecah beban di bawah 80 fF per cabang. Latihan: Tentukan nilai `max_transition` efektif jika `.lib` menetapkan 0,45 ns untuk pin input, sementara berkas SDC proyek menetapkan `set_max_transition 0.25 [current_design]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan Design Rule Check (DRC) geometri lapisan logam di tata letak fisik (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Memicu penyisipan pohon buffer dan kloning gerbang yang dibahas mekanismenya pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `set_max_fanout` yang terlalu kecil (misalnya 4) di seluruh desain secara global, yang memaksa terbentuknya pohon buffer raksasa dan merusak area serta daya.</p>

  </details>

  <details>
  <summary><h3>E. Kendala Operasi Khusus: Case Analysis, Disable Timing, dan Dont_Touch</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kendala pengunci struktur dan mode operasi selama sintesis logika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `set_case_analysis`, `set_disable_timing`, dan `set_dont_touch` secara terukur tanpa melumpuhkan optimasi desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran `set_case_analysis`: mengunci mode fungsional vs mode uji (`scan_enable = 0`) selama optimasi jalur fungsional.</li>
    <li>Peran `set_disable_timing`: memutus busur pewaktuan tertentu (misal memutus jalur balik loop kombinasional palsu atau pin mux tertentu).</li>
    <li>Peran `set_dont_touch` dan `set_size_only`: melindungi jaringan kritis (sinkronizer CDC, analog wrapper, struktur khusus) agar tidak diubah atau dihapus.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 6; Synopsys (2023), Protecting Design Objects.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`set_dont_touch` adalah atribut proteksi pada sel, net, atau modul yang melarang synthesizer memodifikasi, menggabungkan, mengoptimalkan, atau menghapus objek tersebut selama seluruh fase kompilasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbedaan tingkat proteksi: `dont_touch` mengunci fungsi sekaligus ukuran sel (tidak boleh di-size); `size_only` mengunci fungsi dan struktur interkoneksi tetapi masih mengizinkan penggantian drive strength sel (`X1` -> `X4`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul sinkronizer 2-FF untuk sinyal CDC ditandai `set_dont_touch [get_cells u_sync/*]` (atau `size_only`) agar synthesizer tidak menyisipkan gerbang logika atau menggabungkannya dalam retiming. Sementara itu, `set_case_analysis 0 [get_ports test_mode]` memastikan optimasi sintesis fokus pada jalur normal sambil tetap memelihara jalur scan via DRC. Latihan: Kapan Anda lebih memilih `set_size_only` daripada `set_dont_touch` pada sebuah blok mux clock-switching manual?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis Multi-Mode Multi-Corner (MMMC) signoff di PrimeTime (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan proteksi rantai scan pada penyisipan DFT di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang `set_case_analysis 0` pada port `scan_mode` tanpa hati-hati di sesi sintesis awal sebelum DFT selesai, atau membiarkan `dont_touch` terpasang pada blok logika reguler sehingga menghalangi penutupan timing.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Optimasi Area, Tunda, dan Daya Selama Pemetaan (Restructuring & Sizing)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada teknik transformasi netlist pasca-pemetaan (post-mapping optimization) untuk menutup pelanggaran timing, memperbaiki DRC, dan menekan konsumsi daya dinamis serta statis.</p>

  <details>
  <summary><h3>A. Gate Sizing Diskrit dan Penyetelan Kekuatan Drive (Upsizing/Downsizing)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan algoritma pemilihan ukuran drive strength sel standar dari keluarga footprint yang sama pada netlist terpetakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek upsizing dan downsizing terhadap tunda sel kritis maupun beban sel pendorong di hulunya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme *upsizing*: menukar sel kritis ke drive lebih besar (misal `X1 -> X4`) untuk mempercepat pengisian beban hilir, dengan trade-off menaikkan `C_in` yang membebani driver sebelumnya.</li>
    <li>Mekanisme *downsizing*: mengecilkan sel di jalur ber-slack positif (`X4 -> X1`) untuk menghemat area, daya dinamis, dan meringankan beban driver hulu.</li>
    <li>Formulasi Lagrange multiplier / sensitivitas gradien (delta_delay / delta_area) untuk sizing optimal.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 10 (§10.4); Hassoun & Sasao (2002), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gate sizing diskrit adalah masalah optimasi kombinatorial memilih satu varian ukuran fisik (`X1`, `X2`, `X4`, dst.) bagi setiap gerbang dalam netlist dari pustaka diskrit untuk meminimalkan area/daya di bawah kendala batas tunda jalur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi keuntungan upsizing gerbang g (didorong driver p): Delta_T_total = Delta_T(g) + Delta_T(p) < 0, di mana Delta_T(g) < 0 (percepatan di g) dan Delta_T(p) > 0 (perlambatan di p akibat kenaikan C_in(g)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah `NAND2_X1` (C_in=2 fF) menjadi `NAND2_X4` (C_in=8 fF) mempercepat tunda `NAND2` itu sendiri sebesar -45 ps karena beban kawat hilirnya 60 fF. Namun, driver sebelumnya `INV_X1` kini menanggung tambahan beban +6 fF yang memperlambat `INV_X1` sebesar +25 ps; keuntungan bersihnya adalah -20 ps. Jika driver sebelumnya terlalu lemah hingga melambat +55 ps, upsizing justru merusak timing! Latihan: Tentukan apakah menaikkan ukuran sel ke-3 pada rantai 4-gerbang menghasilkan keuntungan bersih bila data sensitivitas tunda per fF driver ke-2 diberikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sizing transistor kontinu berbasis ukuran lebar kanal W/L (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi operasi perbaikan timing yang paling sering dieksekusi setelah pemetaan DAG Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan upsizing seluruh sel di jalur kritis secara membabi buta tanpa memeriksa apakah kenaikan kapasitansi masukan justru memperlambat gerbang hulu lebih besar daripada percepatan yang didapat.</p>

  </details>

  <details>
  <summary><h3>B. Penyisipan Buffer (Buffering) dan Kloning Gerbang untuk Isolasi Beban</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan dua teknik struktural menangani net dengan fanout tinggi atau beban asimetris: penyisipan pohon buffer dan duplikasi sel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan harus menyisipkan pohon buffer (van Ginneken) versus melakukan kloning gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma van Ginneken (pemrograman dinamis) untuk penyisipan buffer optimal di atas pohon perutean.</li>
    <li>Isolasi beban cabang kritis (load shielding): memisahkan cabang non-kritis berbeban besar di balik satu buffer agar jalur kritis langsung melihat beban minimal.</li>
    <li>Kloning gerbang (gate cloning / replication): menggandakan sel sumber yang memiliki fanout tinggi daripada menyisipkan buffer seri (menghindari tambahan 1 tingkat tunda buffer).</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 7; Bhatnagar (2002), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Load shielding (perisai beban) adalah penyisipan buffer pada titik percabangan net kritis yang memisahkan sejumlah penerima non-kritis berkapasitansi total besar sehingga sel penggerak kritis hanya merasakan kapasitansi masukan satu buffer kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan tunda kloning vs buffering: Buffering menambah tunda t_buf di jalur cabang terbuffer, sedangkan kloning menduplikasi Area(g) tetapi mempertahankan tunda 1 tingkat gerbang sambil membagi beban C_total menjadi C_total / 2 per klon (dengan syarat driver hulu mampu menanggung 2 * C_in(g)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah register Q menggerakkan 1 jalur kritis (C=3 fF, slack -40 ps) dan 15 jalur non-kritis (total C=60 fF, slack +500 ps). Menyisipkan `BUF_X4` (C_in=6 fF) di depan 15 jalur non-kritis menurunkan beban yang dilihat Q dari 63 fF menjadi 3 + 6 = 9 fF, mempercepat jalur kritis sebesar +65 ps (slack menjadi +25 ps) sementara jalur non-kritis tetap aman (+410 ps). Latihan: Gambarkan skema kloning gerbang `NAND2_X2` ber-fanout 8 menjadi dua `NAND2_X1` dan jelaskan dampaknya pada beban masukan driver sebelumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyisipan buffer pohon clock (CTS) fisik pada Place-and-Route (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pemenuhan DRC `max_capacitance` (Bab 12) dan estimasi panjang kawat fisik (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan buffer secara keliru pada cabang yang paling kritis alih-alih di belakang percabangan untuk mengisolasi cabang-cabang non-kritis.</p>

  </details>

  <details>
  <summary><h3>C. Pin Swapping, Restructuring Lokal, dan De-Morgan Transformation</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas transformasi cepat pasca-pemetaan yang menukar urutan pin atau merombak 2-4 gerbang kritis tanpa mengulang pemetaan global.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pin swapping, dekomposisi ulang gerbang kritis, dan duplikasi logika lokal untuk memangkas waktu tiba sinyal terlama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin swapping pada gerbang simetris (`NAND`, `NOR`, `AND`, `OR`): memindahkan sinyal yang datang paling lambat (late-arriving signal) ke pin yang paling dekat ke node keluaran (tunda tercepat).</li>
    <li>Restructuring lokal (critical-path restructuring): menarik sinyal kritis mendekati keluaran dengan mendekomposisi fungsi memakai ekspansi Shannon (`f = s*f_1 + s'*f_0`) atau hukum distributif.</li>
    <li>Penghapusan inverter ganda (inverter collapsing) dan pengubahan polaritas gerbang (De Morgan pushing).</li>
    <li>Rujukan utama: De Micheli (1994), Bab 10 (§10.4); Bhatnagar (2002), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pin swapping adalah penukaran koneksi sinyal antar-pin yang secara logika simetris pada sebuah sel standar untuk menyelaraskan sinyal paling lambat ke pin fisik yang memiliki tunda propagasi terpendek menuju keluaran sel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada struktur seri transistor NMOS di gerbang `NAND3`, pin paling atas (terdekat ke keluaran) memiliki tunda intrinsik lebih kecil sekitar 10-20% daripada pin paling bawah (terdekat ke ground) akibat efek kapasitansi internal node seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sel `NAND3_X1`, pin A1 memiliki tunda 38 ps dan pin A3 memiliki tunda 52 ps. Sinyal kritis `late_sig` (tiba=400 ps) terhubung ke A3, sedangkan `early_sig` (tiba=150 ps) ke A1 (output=452 ps). Dengan menukar kedua pin tersebut, `late_sig` masuk ke A1 dan output tiba pada 400 + 38 = 438 ps (menghemat 14 ps dengan nol biaya area maupun daya!). Latihan: Terapkan ekspansi Shannon pada sebuah rangkaian kritis `y = (a & b & c) | (d & e)` di mana sinyal `d` tiba jauh lebih lambat dari `a, b, c, e` untuk memindahkan `d` ke multiplexer di tingkat paling akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penukaran pin yang tidak ekuivalen secara logika seperti masukan data vs selektor pada `MUX`.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan netlist terpetakan dari Bab 10 dan sering dilakukan bersama sizing pada Subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan ekspansi Shannon untuk memindahkan satu sinyal kritis ke tingkat akhir pada banyak jalur paralel sekaligus, yang dapat menggandakan area sub-jaringan.</p>

  </details>

  <details>
  <summary><h3>D. Optimasi Daya Dinamis: Glitch Reduction, Restructuring Berbobot Aktivitas, dan Pin Ordering</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada pengurangan komponen daya switching dinamis menggunakan profil aktivitas sinyal (SAIF/VCD).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan berkas aktivitas switching (SAIF) untuk mengarahkan synthesizer menekan glitch dan mereduksi kapasitansi node beraktivitas tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan profil aktivitas nyata melalui berkas SAIF (Switching Activity Interchange Format) atau estimasi propagasi probabilistik vectorless.</li>
    <li>Penekanan *glitch* (transisi palsu) dengan menyeimbangkan kedalaman jalur menuju gerbang beraktivitas tinggi.</li>
    <li>Restructuring berorientasi daya: menarik sinyal beraktivitas tinggi (high-toggle) sedekat mungkin ke keluaran agar node internal tidak ikut ber-toggle, serta menyembunyikan net berkapasitansi besar di belakang gerbang penghenti.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 8; Synopsys (2023), Dynamic Power Optimization.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glitch (hazard dinamis) adalah transisi tegangan singkat tak-fungsional pada keluaran gerbang kombinasional yang muncul akibat perbedaan waktu tiba sinyal-sinyal masukannya, yang mengonsumsi daya dinamis tanpa melakukan komputasi berguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya switching net i: P_sw(i) = 0,5 * alpha_i * C_total(i) * V_dd^2 * f_clk; menyembunyikan net ber-alpha tinggi ke dalam pin internal sel ber-C_in kecil menurunkan faktor (alpha_i * C_total(i)) secara drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi `y = a & b & c` menerima sinyal `c` dengan aktivitas toggle alpha=0,45 dan `a, b` dengan alpha=0,02. Jika disusun `((c & a) & b)` dengan net antara berkapasitansi tinggi, net antara ikut ber-toggle sering. Dengan menukar susunan menjadi `((a & b) & c)` (menggunakan pin-swapping atau restructuring), node berkapasitansi besar di dalam rantai hanya mengikuti aktivitas `a` dan `b` yang sangat rendah, memangkas daya switching blok tersebut hingga 40%. Latihan: Jelaskan mengapa pohon logika yang tidak seimbang pada gerbang XOR ber-input 8 menghasilkan daya glitch jauh lebih tinggi daripada pohon seimbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik reduksi daya tingkat arsitektur seperti DVFS dan Power Gating multitegangan UPF (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik penghentian clock (clock gating) di tingkat register pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan optimasi daya dinamis dengan asumsi aktivitas seragam (default toggle rate 0,1 atau 0,2 di semua net) tanpa memberikan berkas SAIF dari simulasi testbench realistis.</p>

  </details>

  <details>
  <summary><h3>E. Optimasi Daya Bocor (Leakage Recovery) dan Pemilihan Multi-Vt</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mekanisme penggantian sel berbasis ambang tegangan (LVT/RVT/HVT) untuk meminimalkan arus bocor statis tanpa melanggar timing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan alur kerja multi-Vt dual-pass dan menghitung penghematan daya bocor dari distribusi rasio LVT/RVT/HVT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan profil kebocoran: sel LVT 10x lebih cepat-bocor dibanding RVT dan hingga 30-100x dibanding HVT pada node sub-28nm.</li>
    <li>Alur multi-Vt terbalik: memetakan awal dengan HVT (atau RVT), menukar sel di jalur kritis ke LVT secukupnya untuk menutup WNS, lalu menukar balik sel ber-slack positif ke HVT.</li>
    <li>Kombinasi *downsizing* + *HVT swapping* sebagai strategi ganda pemulihan daya bocor (*leakage recovery*).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 8; Synopsys (2023), Multi-Vt Leakage Optimization.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-Vt leakage recovery adalah fase optimasi pasca-pemetaan yang menggantikan sel bertegangan ambang rendah (LVT) pada jalur ber-slack positif dengan sel ekuivalen bertegangan ambang tinggi (HVT/RVT) dari footprint identik tanpa merusak batas waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi objektif penukaran per sel i (greedy sensitivity): pilih sel dengan rasio (Delta_Leakage_i / Delta_Delay_i) terbesar yang memenuhi Delta_Delay_i <= Slack_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desain awal dipetakan bebas menggunakan campuran sel sehingga rasio LVT mencapai 45% (daya bocor total 18 mW). Setelah menjalankan fase leakage recovery dengan batas persentase LVT maksimum 10%, 35% sel di jalur dengan slack > 80 ps ditukar ke RVT/HVT; WNS tetap +0,01 ns sementara daya bocor turun menjadi 5,4 mW (penghematan 70%). Latihan: Urutkan 3 kandidat sel LVT di jalur non-kritis untuk ditukar ke HVT berdasarkan nilai sensitivitas Delta_Leak / Delta_Delay masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi power switches (header/footer) untuk memutus catu daya blok tidur (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan secara langsung atribut keluarga multi-Vt yang dibahas di Bab 8 Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memblokir penggunaan sel LVT sama sekali sejak awal proyek (`set_dont_use *LVT*`) pada desain berfrekuensi tinggi, yang memaksa synthesizer menyisipkan buffer dan sizing RVT raksasa sehingga area dan daya dinamis justru meledak.</p>

  </details>

  <details>
  <summary><h3>F. Optimasi Area Recovery Pasca-Pemetaan dan Penghapusan Sel Redundan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pembersihan akhir netlist terpetakan melalui penghapusan buffer berlebih, penggabungan gerbang, dan pemanfaatan sel majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber pembengkakan area pasca-sizing dan teknik pemulihan area terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghapusan rantai inverter genap (`INV -> INV`) dan buffer tak perlu yang tersisa dari tahap perbaikan DRC awal.</li>
    <li>Penggabungan gerbang diskrit menjadi sel kompleks (`NAND2 + INV -> AND2`, atau kombinasi menjadi `AOI21`/`OAI21`).</li>
    <li>Evaluasi rasio utilisasi area dan pemangkasan akhir dengan batas toleransi slack (misal `area_recovery` hingga slack minimum +5 ps).</li>
    <li>Rujukan utama: Synopsys (2023), Area Recovery Optimization; Bhatnagar (2002), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Post-mapping area recovery adalah tahap pemangkasan luas silikon pada netlist yang sudah memenuhi target pewaktuan melalui downsizing, collapsing buffer/inverter, dan pengemasan ulang gerbang ke sel kompleks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasan aman pemulihan area: seluruh modifikasi wajib mempertahankan Slack(net) >= Margin_target (misal >= 0 atau >= 10 ps untuk toleransi variasi fisik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama perbaikan timing di Bab 13, sebuah jalur mendapat 4 buffer bertingkat akibat cabang sementara yang kemudian di-restructure. Di tahap area recovery, synthesizer mendeteksi dua pasang `INV -> INV` yang kini ber-fanout 1 di jalur dengan slack +120 ps, lalu meruntuhkannya, menghemat 4 sel (8 um^2) dan sekaligus memperbaiki margin timing sebesar +35 ps. Latihan: Temukan 3 peluang penghematan area dari cuplikan netlist gerbang berisikan 7 sel (`INV`, `NAND2`, `NOR2`) tanpa mengubah fungsi logika.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penghapusan sel filler atau decap fisik pada P&R (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah penutup siklus optimasi kombinasional sebelum masuk ke sintesis datapath (Bab 14) dan optimasi sekuensial (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan area recovery dengan margin slack 0 ps tepat tanpa menyisakan toleransi untuk penyimpangan routing fisik yang akan datang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sintesis Datapath dan Operator Aritmetika (DesignWare)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme sintesis makro operator aritmetika (penjumlah, pengali, pembanding), transformasi carry-save arithmetic, dan pemilihan arsitektur berbasis kendala timing/area oleh mesin datapath.</p>

  <details>
  <summary><h3>A. Pemilihan Arsitektur Penjumlah (Adder): Ripple-Carry, Carry-Lookahead, hingga Prefix Tree</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana synthesizer memilih implementasi fisik blok penjumlah (adder) secara otomatis berdasarkan target slack.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kompleksitas area dan tunda dari Ripple-Carry (RCA), Carry-Select (CSLA), dan Parallel-Prefix Adder (Kogge-Stone / Brent-Kung).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan Ripple-Carry Adder (tunda O(N), area O(N)) vs Carry-Lookahead / Parallel-Prefix (tunda O(log N)).</li>
    <li>Spektrum arsitektur prefix: Brent-Kung (area kecil, fanout rendah) vs Kogge-Stone (tunda minimum, kepadatan kawat tinggi) vs Han-Carlson.</li>
    <li>Mekanisme pemilihan otomatis arsitektur DesignWare (`DW01_add`) berdasarkan kurva kendala timing-vs-area.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 9; Synopsys (2023), DesignWare Datapath Synthesis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parallel-Prefix Adder adalah arsitektur penjumlah cepat yang menghitung sinyal Generate (G_i = a_i & b_i) dan Propagate (P_i = a_i ^ b_i) secara paralel menggunakan pohon operator asosiatif prefiks berkecepatan O(log2 N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk adder N-bit: Ripple-Carry memiliki kedalaman ~N tingkat FA; Brent-Kung memiliki kedalaman 2*log2(N)-1 tingkat dengan ~2N sel prefiks; Kogge-Stone memiliki kedalaman log2(N) tingkat dengan ~N*log2(N) sel prefiks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk penjumlah 32-bit, jika slack longgar (> 4 ns), DesignWare memilih `rpl` (Ripple-Carry, ~250 GE). Jika target clock sangat ketat (< 0,8 ns), synthesizer otomatis beralih ke `clf` atau `pparch` (Parallel Prefix, ~550 GE) yang memangkas kedalaman logika dari 32 tingkat carry menjadi ~6 tingkat prefix. Latihan: Bandingkan jumlah tingkat kedalaman logika dan perkiraan jumlah sel prefiks untuk adder 16-bit antara Ripple-Carry, Brent-Kung, dan Kogge-Stone.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan manual layout transistor Manchester Carry Chain atau domino logic (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas topik ekstraksi operator dasar dari Bab 2 Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa menulis kode struktural Ripple-Carry Adder secara manual di RTL untuk operasi `+` lebar, yang mencegah synthesizer memilih arsitektur Parallel-Prefix cepat saat target frekuensi dinaikkan.</p>

  </details>

  <details>
  <summary><h3>B. Sintesis Pengali (Multiplier): Radiks Booth, Pohon Wallace/Dadda, dan Final Adder</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah tiga tahap struktur internal blok pengali berkecepatan tinggi yang dibangkitkan oleh synthesizer datapath.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan peran Booth recoding, kompresor 3:2 / 4:2 pada pohon reduksi produk parsial, dan CPA akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Pembangkitan produk parsial dengan Modified Booth Encoding (Radix-4) untuk memangkas jumlah baris produk parsial menjadi separuh (N/2).</li>
    <li>Tahap 2: Reduksi produk parsial menggunakan pohon Wallace atau Dadda berbasis Full-Adder (kompresor 3:2) dan kompresor 4:2.</li>
    <li>Tahap 3: Carry-Propagate Adder (CPA) cepat di tingkat akhir untuk menjumlahkan dua vektor sisa (Sum dan Carry).</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 9; De Micheli (1994), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modified Booth Encoding (Radix-4) adalah teknik penyandian pengali dalam kelompok 3-bit bertumpang-tindih untuk menghasilkan faktor {-2, -1, 0, +1, +2} sehingga jumlah produk parsial pengalian N x N bit menyusut dari N baris menjadi N/2 + 1 baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi pohon reduksi Wallace untuk K baris produk parsial berkurang menurut rasio faktor 1,5 per tingkat kompresor 3:2: kedalaman sekitar ceil(log_{1,5}(K/2)) tingkat FA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengali 16x16 bit tanpa Booth memiliki 16 baris produk parsial (membutuhkan ~6 tingkat kompresor 3:2). Dengan Radix-4 Booth encoding, baris menyusut menjadi 8 baris (atau 9 untuk unsigned), memangkas pohon kompresor menjadi 4 tingkat FA sebelum masuk CPA 32-bit akhir. Latihan: Hitung jumlah baris produk parsial untuk pengali bertanda 32x32 bit dengan dan tanpa Radix-4 Booth encoding.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain DSP48 hardcoded internal pada FPGA (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen utama yang dioptimalkan menggunakan Carry-Save Arithmetic pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan operator `*` di RTL lalu menyintesisnya tanpa optimasi datapath (atau meratakan menjadi gerbang acak sebelum pengenalan DW), yang menghasilkan jaringan gerbang sangat lambat dan boros area.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi Carry-Save Arithmetic (CSA) untuk Rantai Penjumlahan dan MAC</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan teknik penggabungan deretan penjumlahan bertingkat menggunakan representasi redundan Carry-Save agar propagasi carry hanya terjadi sekali di akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah rantai operator `a + b + c + d` atau `a * b + c` menjadi pohon Carry-Save Adder (CSA) tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa penggabungan beberapa adder berurutan (`(a + b) + (c + d)`) boros: memaksa propagasi carry penuh berkali-kali.</li>
    <li>Prinsip Carry-Save Representation: menjaga hasil antara dalam pasangan vektor (Sum, Carry) tanpa merambatkan carry ke kiri.</li>
    <li>Fused Multiply-Accumulate (MAC): menyatukan produk parsial `a * b` dengan masukan akumulasi `c` ke dalam pohon kompresor yang sama sebelum satu CPA final.</li>
    <li>Rujukan utama: Synopsys (2023), Datapath Clustering & Carry-Save Optimization; Hassoun & Sasao (2002), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Carry-Save Arithmetic (CSA) adalah teknik komputasi aritmetika yang menunda penyelesaian propagasi carry di antara beberapa penjumlahan berurutan dengan menyimpan setiap hasil antara sebagai dua vektor biner terpisah (Sum dan Carry) hingga operasi penjumlahan terakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda 4-input adder `a + b + c + d` lebar N-bit: tanpa CSA = 2 * T_CPA(N); dengan CSA = 2 * T_FA (konstan, tidak bergantung N!) + 1 * T_CPA(N).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ekspresi `y = a * b + c + d` (16-bit), bila disintesis sebagai blok terpisah, `a * b` memiliki CPA 32-bit, diikuti dua adder 32-bit lagi (total 3 CPA beruntun). Dengan datapath clustering CSA, vektor `c` dan `d` langsung dimasukkan ke pohon Wallace pengali `a * b` sehingga hanya ada satu CPA 32-bit di akhir (memangkas ~35% area dan ~45% tunda jalur kritis). Latihan: Gambarkan diagram blok CSA untuk menjumlahkan 4 bilangan 8-bit `w + x + y + z` hingga menghasilkan 1 keluaran biner tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatasan batas modul hierarki yang menghalangi clustering (akan dibahas pada Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung erat dengan teknik retiming register di dalam datapath pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memecah ekspresi `a * b + c` ke dalam sub-modul terpisah dengan batas `dont_touch` atau hierarki kaku yang mencegah synthesizer menggabungkan pohon CSA lintas batas modul.</p>

  </details>

  <details>
  <summary><h3>D. Sintesis Komparator, Shifter, dan Sub-Ekspresi Aritmetika Bersama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas optimasi spesifik untuk operator pembanding (`<`, `>`, `==`), penggeser barel (barrel shifter), dan penghapusan komputasi aritmetika berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara synthesizer merampingkan pembanding konstanta, barrel shifter, dan berbagi sub-ekspresi datapath.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimasi pembanding terhadap konstanta (`x < 16` -> cukup cek bit-bit MSB) dan konversi komparator ketidaksamaan ke subtractor yang hanya mengambil bit MSB/borrow.</li>
    <li>Struktur logaritmik Barrel Shifter (O(log N) tingkat MUX 2:1) vs pergeseran konstanta bebas-gerbang.</li>
    <li>Common Subexpression Sharing pada tingkat word-level (memakai ulang hasil `a + b` untuk `(a + b) + c` dan `(a + b) < d`).</li>
    <li>Rujukan utama: Synopsys (2023), Datapath Subexpression Sharing; De Micheli (1994), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Word-level Common Subexpression Sharing (CSE) adalah identifikasi dan penggunaan ulang blok operator aritmetika yang identik secara aljabar (seperti `a + b` yang muncul di beberapa cabang atau ekspresi) sebelum blok tersebut diuraikan ke level gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komparator `A < B` untuk bilangan N-bit tak-bertanda ekuivalen dengan memeriksa bit pinjam (borrow-out) dari pengurangan `A - B`, atau struktur pohon gerbang O(log2 N) tanpa membutuhkan logika bit Sum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi `if (addr >= 32'h0000_1000 && addr < 32'h0000_2000)` pada awalnya tampak membutuhkan dua komparator 32-bit. Pada tahap optimasi datapath/konstanta, synthesizer mereduksinya menjadi satu pengecekan kesamaan sederhana `addr[31:12] == 20'h00001` (hemat > 90% gerbang!). Latihan: Sederhanakan secara logika ekspresi `x >= 8` untuk bilangan 8-bit tak bertanda `x[7:0]` menjadi gerbang dasar tanpa adder.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas unit komputasi floating-point IEEE 754 penuh atau pembagi iteratif CORDIC.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan optimasi operator RTL sebelum dipecah menjadi AIG atau sel standar di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai operator `==` atau `<` dengan konstanta non-pangkat-dua di luar kebutuhan lalu mengharapkan ukuran gerbang sekecil pengecekan bit pangkat dua.</p>

  </details>

  <details>
  <summary><h3>E. Batas Hierarki dan Boundary Optimization pada Blok Datapath</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas dampak batas modul (hierarchy boundary) terhadap kualitas sintesis datapath dan kapan `ungroup` dibutuhkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan batas hierarki harus dibuka (`ungroup` / `boundary_optimization`) agar blok datapath dapat berpadu optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak batas modul kaku: mencegah CSA clustering, konstanta propagasi lintas modul, dan penghapusan bit mati (unused output bits).</li>
    <li>Mekanisme *boundary optimization*: propagasi konstanta, inversi fase pin, dan penghapusan pin tak terhubung melintasi batas hierarki tanpa membubarkan modul.</li>
    <li>Kapan melakukan *ungrouping* (auto-ungrouping berorientasi area/timing) vs mempertahankan hierarki demi keterbacaan verifikasi LEC dan floorplanning.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 5; Synopsys (2023), Boundary Optimization and Ungrouping.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boundary optimization adalah teknik sintesis lintas-hierarki yang menyebarkan konstanta, menggabungkan pin ekuivalen, dan menukar polaritas sinyal melewati port sub-modul tanpa menghancurkan struktur hierarki modul aslinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh propagasi konstanta lintas batas: jika port masukan `mode` pada `sub_u1` selalu diikat ke `1'b0` dari modul induk, boundary optimization menyederhanakan seluruh logika internal `sub_u1` yang bergantung pada `mode` sekaligus menghapus port tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul `alu_core` menghasilkan keluaran penjumlahan 32-bit `sum[31:0]`, tetapi modul induk hanya membaca bit `sum[15:0]` dan mengabaikan 16 bit atas. Dengan boundary optimization aktif, synthesizer memangkas logika bit `16..31` di dalam `alu_core`, menghemat hampir 50% area adder. Latihan: Jelaskan mengapa mengaktifkan auto-ungrouping secara penuh pada blok kecil mempercepat QoR, tetapi meng-ungroup seluruh chip menjadi satu modul datar justru menyulitkan LEC dan floorplanning.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema partisi fisik hierarkis (Top-Down vs Bottom-Up P&R) pada chip multi-juta gerbang (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi strategi kunci pada penyusunan skrip `compile_ultra` di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan boundary optimization di seluruh desain saat melakukan sintesis bottom-up tanpa alasan verifikasi yang jelas, yang membuat port-port konstan dan bit tak terpakai tetap disintesis penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Optimasi Sekuensial Tingkat Sintesis: Retiming dan Clock Gating</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada teknik transformasi posisi dan kendali elemen penyimpan (register) selama sintesis, yaitu retiming (Leiserson-Saxe), register balancing, penyisipan clock gating otomatis (ICG), dan penggabungan Multi-Bit Flip-Flop (MBFF).</p>

  <details>
  <summary><h3>A. Teori Retiming Leiserson-Saxe dan Graf Bobot Register</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan formulasi matematis pemindahan register melintasi gerbang kombinasional tanpa mengubah perilaku input-output eksternal sirkuit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan rangkaian sinkron sebagai graf berarah berbobot register dan memverifikasi syarat validitas vektor retiming.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi graf retiming G(V, E, d, w): simpul v memiliki tunda d(v) dan sisi e=(u, v) memiliki bobot w(e) >= 0 (jumlah register).</li>
    <li>Operasi retiming r(v): memindahkan r(v) register dari setiap sisi keluar v menuju setiap sisi masuk v.</li>
    <li>Rumus bobot sisi baru w_r(e) = w(e) + r(v) - r(u) dan syarat validitas fisik w_r(e) >= 0.</li>
    <li>Rujukan utama: De Micheli (1994), Bab 9 (§9.4); Hassoun & Sasao (2002), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Retiming adalah transformasi sekuensial yang merelokasi posisi register di dalam jaringan sinkron melintasi batas gerbang kombinasional untuk meminimalkan periode clock atau jumlah total register sambil mempertahankan kesetaraan perilaku fungsional siklus-demi-siklus pada port I/O.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bobot sisi setelah retiming: w_r(u, v) = w(u, v) + r(v) - r(u) >= 0; jumlah total register dalam sebuah siklus tertutup C bersifat invarian terhadap nilai r(v) mana pun: sum_{e in C} w_r(e) = sum_{e in C} w(e).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua blok kombinasional beruntun u1 (4 ns) dan u2 (3 ns) diikuti blok v (2 ns) dipisahkan oleh 1 register di antara u2 dan v (periode clock minimum = 7 ns). Dengan menggeser register ke kiri melewati u2 menuju batas antara u1 dan u2, periode clock turun dari 7 ns menjadi max(4, 3+2) = 5 ns tanpa menambah jumlah register di dalam lintasan tertutup. Latihan: Buktikan bahwa retiming tidak pernah dapat mengubah jumlah total register di dalam sebuah loop umpan balik tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi ekuivalensi sekuensial penuh untuk retiming tak-terbatas (lihat Bab 18 untuk peran berkas panduan SVF).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teoretis bagi fitur `optimize_registers` dan pipelining otomatis pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai retiming r(v) yang menghasilkan bobot sisi negatif w_r(e) < 0 (register negatif tidak dapat diwujudkan secara fisik).</p>

  </details>

  <details>
  <summary><h3>B. Aplikasi Retiming: Adaptive Pipelining, Register Balancing, dan Kendala Reset</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penerapan praktis retiming di alat EDA untuk menyeimbangkan tahap pipeline datapath serta kendala inisialisasi state.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaktifkan register balancing secara aman serta menangani masalah reset/inisialisasi saat register berpindah posisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus penggunaan utama: pengali atau blok DSP ber-pipeline (memasukkan register di ujung blok RTL, lalu membiarkan `optimize_registers` mendistribusikannya ke tengah pohon logika).</li>
    <li>Masalah *initial state* / reset: memindahkan register melewati gerbang AND/OR menuntut perhitungan ulang nilai reset (preset vs clear) atau pelarangan retiming pada register ber-reset kompleks.</li>
    <li>Pembatasan retiming melalui `set_dont_retime` pada register sinkronizer CDC dan register antarmuka eksternal.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 5; Synopsys (2023), Register Retiming.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Register balancing adalah proses retiming otomatis yang menggeser posisi flip-flop di antara dua tahap pipeline yang tidak seimbang tundanya hingga waktu tiba jalur kombinasional di kedua sisi menjadi hampir sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periode clock optimal setelah balancing dua tahap berurutan dengan total tunda T_1 + T_2: T_opt >= (T_1 + T_2) / 2 (dibatasi oleh granuralitas tunda gerbang individual).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desainer menulis pengali 32x32 bit diikuti 1 tingkat register pipeline tambahan di keluaran (`T1 = 2,4 ns`, `T2 = 0,2 ns`, target `1,5 ns`). Mengaktifkan `optimize_registers` menggeser register tersebut masuk ke tengah pohon reduksi Wallace pengali sehingga kedua tahap menjadi `T1' = 1,35 ns` dan `T2' = 1,25 ns` (memenuhi target `1,5 ns`!). Latihan: Apa yang terjadi pada nilai reset sebuah flip-flop yang awalnya di-reset ke `0`, jika flip-flop tersebut digeser mundur melewati sebuah inverter `INV`?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyisipan tahap pipeline baru secara otomatis yang mengubah latensi siklus I/O blok.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat efektif bila dipasangkan dengan blok datapath Bab 14; perubahan strukturnya wajib direkam ke berkas SVF untuk Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan retiming pada seluruh chip termasuk register antarmuka bus atau sinkronizer CDC, yang merusak protokol latensi atau membuat verifikasi formal gagal.</p>

  </details>

  <details>
  <summary><h3>C. Penyisipan Clock Gating Otomatis (ICG) dan Arsitektur Latch-Based</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas transformasi pola `if (en) q <= d;` dari multiplexer umpan balik menjadi sel Integrated Clock Gating (ICG) untuk menghemat daya dinamis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis penghematan daya clock gating serta mengkonfigurasi parameter penyisipan ICG (lebar bit minimum dan fanout maksimum).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber pemborosan daya: jaringan clock dan pin clock flip-flop ber-toggle setiap siklus meskipun data register tidak berubah.</li>
    <li>Mengapa gerbang AND langsung pada clock menimbulkan glitch, dan cara latch aktif-rendah di dalam sel ICG (`latch + AND`) menjamin sinyal enable stabil saat clock tinggi.</li>
    <li>Parameter penyetelan: `minimum_bitwidth` (misal >= 4 bit agar daya sel ICG lebih kecil daripada daya MUX+clock yang dihemat) dan `max_fanout` per ICG.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 8; Synopsys (2023), Clock Gating Synthesis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clock gating adalah teknik reduksi daya dinamis yang mematikan sementara pulsa clock menuju sekelompok flip-flop pada siklus di mana nilai register tersebut tidak perlu diperbarui, sekaligus menghapus multiplexer umpan balik pada pin D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang impas (break-even) penyisipan 1 sel ICG pada bank register N-bit: N * (P_mux_feedback + P_clk_pin_ff * (1 - alpha_en)) > P_icg_overhead; umumnya impas tercapai mulai N >= 4 bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bank register 32-bit `reg_bank` diperbarui hanya 10% dari waktu (`en = 1` pada 10% siklus). Tanpa clock gating, 32 FF menerima 100% pulsa clock dan memakai 32 MUX2:1 di pin D. Dengan menyisipkan 1 sel `ICG_X2`, 32 MUX2:1 dihapus dan clock pada 32 FF mati selama 90% siklus, memangkas daya dinamis bank register tersebut hingga ~75%. Latihan: Jelaskan mengapa menyisipkan 1 sel ICG terpisah untuk register kontrol 1-bit justru dapat menaikkan konsumsi daya total.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyeimbangan clock skew fisik antar-cabang ICG saat Clock Tree Synthesis (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi sel `clock_gating_integrated_cell` dari Bab 8 Subbab F dan terhubung ke pin `test_mode` DFT pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghubungkan sinyal `test_enable` / `scan_enable` ke pin `TE` sel ICG saat sintesis, sehingga clock terhenti saat mode uji scan dan seluruh FF tidak dapat digeser.</p>

  </details>

  <details>
  <summary><h3>D. Multi-Level Clock Gating dan Hierarchical Gating Merging</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas optimasi lanjutan ketika suatu desain memiliki banyak kondisi enable bersarang atau berulang di berbagai modul.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan clock gating satu tingkat dengan multi-level clock gating serta memahami teknik penggabungan sinyal enable ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan bank register yang berbagi ekspresi enable identik (`clock_gating_sharing`) untuk menekan jumlah sel ICG dan area pohon clock.</li>
    <li>Multi-level clock gating: menempatkan ICG induk untuk kondisi global (misal `block_en`) di hulu ICG anak (`lane_en`) agar ICG anak dan kawat cabangnya juga ikut mati.</li>
    <li>Trade-off penambahan kedalaman tunda pada jalur clock (penambahan tingkat ICG memperumit skew dan membutuhkan kontrol ketat saat CTS).</li>
    <li>Rujukan utama: Synopsys (2023), Multi-Level and Hierarchical Clock Gating.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-level clock gating adalah penyusunan bertingkat dua atau lebih sel ICG secara seri pada jaringan distribusi clock di mana ICG tingkat hulu mematikan detak clock yang masuk ke ICG tingkat hilir saat kondisi enable induk tidak aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi penyisipan ICG tingkat-2: E_induk harus merupakan superset logis dari kondisi aktif anak (E_anak => E_induk) dan mengendalikan cukup banyak ICG anak (misal >= 4 ICG anak) agar penghematan daya jaringan clock menengah melebihi tambahan beban tunda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pemroses paket memiliki 8 lane identik, masing-masing punya 1 ICG lokal (`lane_en[0..7]`) yang memicu 64 FF. Jika seluruh blok sedang idle (`core_active = 0`), ke-8 ICG lokal tersebut masih menerima clock utama. Dengan menyisipkan 1 ICG induk berbasis `core_active` di hulu ke-8 ICG lokal, jaringan cabang menuju ke-8 ICG ikut mati total saat idle. Latihan: Apa dampak penambahan 2 tingkat ICG secara seri terhadap ketidakpastian clock (`clock_uncertainty`) dan kebutuhan waktu setup sinyal `EN` pada ICG tingkat-2?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur pembagian domain daya UPF (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Memerlukan pengaturan SDC dan pengelompokan clock gating yang rapi pada skrip Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat rantai clock gating hingga 4-5 tingkat berturut-turut, yang membuat selisih insertion delay antar-cabang terlalu besar untuk diseimbangkan oleh CTS.</p>

  </details>

  <details>
  <summary><h3>E. Penggabungan Multi-Bit Flip-Flop (MBFF) dan Penghematan Daya Clock</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas pengemasan beberapa flip-flop 1-bit yang berbagi clock dan kontrol sama menjadi satu sel standar multi-bit (2-bit, 4-bit, 8-bit FF).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keuntungan PPA dari penggabungan Multi-Bit Flip-Flop (MBFF) saat sintesis topografis serta syarat pengelompokannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur sel MBFF di pustaka `.lib`: satu inverter clock internal bersama menggerakkan 2, 4, atau 8 elemen latch master-slave sekaligus.</li>
    <li>Keuntungan PPA: pengurangan area 10-20%, penurunan jumlah sink pohon clock sebesar 50-75%, dan penghematan daya dinamis clock signifikan.</li>
    <li>Syarat penggabungan saat sintesis: sinyal clock, reset/set, dan scan-enable identik, serta jarak fisik berdekatan pada sintesis topografis agar tidak merusak timing rute data.</li>
    <li>Rujukan utama: Synopsys (2023), Multi-Bit Register Banking; Bhatnagar (2002), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-Bit Flip-Flop (MBFF) banking adalah penggabungan K buah flip-flop 1-bit (umumnya K = 2 atau 4) yang memiliki sinyal clock dan kontrol sinkronisasi identik ke dalam satu sel standar tunggal yang berbagi driver clock internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi beban sink pohon clock oleh 4-bit MBFF: jumlah titik akhir clock (clock sinks) menyusut dari N menjadi N/4, memangkas kapasitansi kawat dan jumlah buffer CTS secara proporsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bus pipeline 64-bit terdiri dari 64 buah `DFFR_X1` (luas 4,0 um^2 per bit = 256 um^2, 64 sink clock). Dengan MBFF banking 4-bit (`DFFR4_X1`, luas 13,2 um^2 per 4 bit), luas total turun menjadi 16 * 13,2 = 211,2 um^2 (hemat 17,5%), jumlah sink clock turun dari 64 menjadi 16, dan daya jaringan clock berkurang ~28%. Latihan: Mengapa penggabungan MBFF sebaiknya dilakukan dengan informasi koordinat fisik (mode topografis) daripada hanya berdasarkan kesamaan nama bus di RTL?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemecahan kembali MBFF (debunking/debanking) saat tahap P&R jika terjadi pelanggaran setup lokal (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan struktur sel MBFF di Liberty (Bab 8) dan penataan rantai scan di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan flip-flop yang lokasinya berjauhan secara fisik di ujung berlawanan floorplan ke dalam satu sel MBFF 4-bit, yang memaksa kawat sinyal data memanjang drastis dan merusak timing.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Penyisipan Design-for-Testability (DFT) Selama Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada aspek integrasi DFT yang terjadi di dalam tahap sintesis logika (scan replacement, penyambungan scan chain, test-point insertion awal, dan DRC scan), bukan pembangkitan pola ATPG maupun BIST fisik.</p>

  <details>
  <summary><h3>A. Konversi Scan Flip-Flop (Muxed-D Scan) dan Compile Scan-Ready</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan proses penggantian flip-flop biasa menjadi sel Scan Flip-Flop (`SDFF`) di dalam fase sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan alur satu-langkah (`compile -scan`) dan penyisipan scan terpisah serta memperhitungkan overhead area dan tunda dari mux scan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi Muxed-D Scan Flip-Flop: penambahan multiplexer 2:1 (`SI`, `SE`) di depan pin `D` di dalam sel standar.</li>
    <li>Mengapa sintesis wajib mengetahui keberadaan scan sejak awal (`compile_ultra -scan`): memperhitungkan tambahan tunda dan area `SDFF` terhadap jalur fungsional sebelum timing ditutup.</li>
    <li>Pengecualian scan (`set_scan_element false`): register konstan, sinkronizer CDC, dan register sensitif keamanan.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 7; Synopsys (2023), Scan Synthesis Flow.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Scan replacement adalah proses mengganti flip-flop non-scan (`DFF`) di netlist dengan padanan scan flip-flop (`SDFF`) yang dilengkapi pin masukan uji `SI` (Scan In) dan pemilih `SE` (Scan Enable) tanpa mengubah perilaku fungsional normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Overhead tunda fungsional Muxed-D Scan: t_setup_sdff + t_mux_internal ~= t_setup_dff + (15 s.d. 30 ps), sementara area sel meningkat sekitar 10-20% per flip-flop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika desainer menyintesis chip tanpa opsi `-scan` terlebih dahulu, lalu menukar 50.000 `DFF` menjadi `SDFF` secara paksa pasca-sintesis, seluruh jalur kritis yang semula ber-slack +10 ps langsung berubah menjadi -15 ps karena overhead tunda multiplexer internal `SDFF` belum dianggarkan. Sebaliknya, memakai `compile_ultra -scan` langsung mengoptimalkan logika kombinasional dengan memakai karakteristik tunda `SDFF` sejak awal. Latihan: Sebutkan 2 kategori flip-flop yang wajib dikecualikan dari konversi scan dan jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode LSSD (Level-Sensitive Scan Design) berbasis clock terpisah atau boundary scan JTAG IEEE 1149.1 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan varian sel `SDFF` dari Liberty (Bab 8) dan mempersiapkan netlist untuk penyambungan rantai pada Subbab B-C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan flag `-scan` saat kompilasi awal pada desain berkecepatan tinggi lalu terkejut saat tahap DFT merusak WNS desain.</p>

  </details>

  <details>
  <summary><h3>B. Aturan DRC Scan Saat Sintesis: Clock, Reset Asinkron, dan Latch</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemeriksaan Design Rule Check (DRC) DFT yang harus lulus sebelum rantai scan dapat dirangkai secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan memperbaiki pelanggaran DFT DRC umum seperti gated clock tak terkontrol, reset internal, dan latch transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak testability: selama mode uji (`test_mode=1`), seluruh clock FF scan dan reset asinkron harus dapat dikendalikan langsung dari port primer uji.</li>
    <li>Penanganan pembagi clock internal dan mux clock fungsional dengan menyisipkan mux bypass uji (`test_clock_mux`).</li>
    <li>Penanganan pin `TE` pada sel ICG (Bab 15) dan penetapan latch non-scan ke kondisi transparan atau bypass selama scan.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 7; Synopsys (2023), DFT Design Rule Checking.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DFT Design Rule Check (DFT DRC) adalah verifikasi struktural otomatis selama sintesis untuk memastikan seluruh sel scan dapat dikendalikan clock dan reset-nya dari port eksternal saat sinyal `test_mode` diaktifkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kontrolabilitas clock scan: untuk setiap `SDFF` dalam rantai, harus terdapat lintasan sensitif dari suatu port `test_clock` ke pin `CK` ketika `test_mode = 1` dan seluruh sumber reset asinkron berada pada kondisi tidak-aktif (de-asserted).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flip-flop `u_reg` mendapat clock dari output divider internal `u_div/Q` dan reset asinkron dari logika internal `err_flag & sw_rst`. Saat DFT DRC dijalankan (`dft_drc`), alat melaporkan 2 pelanggaran: *uncontrollable clock* dan *uncontrollable asynchronous set/reset*. Solusinya adalah menyisipkan 2-to-1 mux uji berbasis `test_mode`: pada pin `CK` memilih `clk_ext` saat `test_mode=1`, dan pada pin `RST_N` mem-bypass logika internal dengan `test_mode ? rst_n_ext : internal_rst_n`. Latihan: Tuliskan logika pengaman pin `TE` (Test Enable) pada sel ICG agar clock selalu lolos saat mode shift scan (`SE=1`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generasi pola uji ATPG atau kompresi EDT/XOR untuk tester ATE (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan konflik antara optimasi clock gating (Bab 15) dengan kebutuhan pengujian produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sinyal `scan_enable` (yang berubah nilai antara fase shift dan capture) alih-alih `test_mode` (statis selama seluruh pengujian) untuk mem-bypass mux clock atau reset asinkron.</p>

  </details>

  <details>
  <summary><h3>C. Penyambungan Rantai Scan (Scan Stitching), Multi-Clock Domain, dan Lock-Up Latch</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan algoritma penyambungan pin `Q` ke `SI` antar-SDFF menjadi satu atau beberapa rantai shift register.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang konfigurasi panjang rantai scan, pemisahan domain clock, dan penyisipan lock-up latch untuk mencegah kegagalan hold-time saat shift.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan jumlah dan panjang rantai scan (keseimbangan antara jumlah pin I/O uji dan waktu pergeseran siklus tester).</li>
    <li>Pengurutan domain clock (mengelompokkan tepi aktif yang sama dan menempatkan `negedge` sebelum `posedge` atau antar-clock berbeda).</li>
    <li>Penyisipan otomatis *lock-up latch* saat rantai scan melintasi dua domain clock berbeda atau sub-blok berjauhan.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 7; Synopsys (2023), Scan Chain Stitching.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lock-up latch adalah elemen latch transparan aktif-berlawanan yang disisipkan di antara dua flip-flop berurutan dalam satu rantai scan yang berasal dari domain clock berbeda untuk memberikan setengah siklus margin tambahan guna mencegah pelanggaran hold-time akibat clock skew.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu shift 1 pola uji pada N_ff total yang dibagi ke dalam M rantai scan berfrekuensi f_shift: T_shift = ceil(N_ff / M) / f_shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desain memiliki 12.000 flip-flop: 8.000 pada `clk_a` dan 4.000 pada `clk_b`, disusun ke dalam 4 rantai scan (masing-masing 3.000 FF). Rantai ke-3 harus melintasi dari `clk_a` ke `clk_b`; karena kedua pohon clock memiliki skew tak terprediksi saat shift, synthesizer menyisipkan sebuah lock-up latch aktif-rendah pada perbatasan antara FF terakhir `clk_a` dan FF pertama `clk_b` sehingga data `Q` ditahan setengah siklus sebelum ditangkap. Latihan: Hitung pengurangan waktu shift per pola jika 20.000 FF disusun dalam 20 rantai scan dibandingkan 4 rantai scan pada frekuensi shift 25 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengurutan ulang rantai scan berbasis koordinat fisik (physical scan reordering) di tahap P&R (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan generasi berkas SCANDEF untuk diserahkan ke alat P&R (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan perlintasan domain clock berbeda di dalam satu rantai scan tanpa menyisipkan lock-up latch, yang menyebabkan data korup selama fase shift.</p>

  </details>

  <details>
  <summary><h3>D. Dampak Rantai Scan pada QoR dan Integrasi Scan Reordering (SCANDEF)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana jalur shift scan memengaruhi timing fungsional, kongesti routing, dan solusi pertukaran data SCANDEF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis beban tambahan jalur `Q -> SI` pada netlist sintesis dan menyiapkan berkas SCANDEF agar P&R dapat menata ulang rantai secara fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban kapasitif tambahan pada pin `Q` setiap SDFF akibat harus menggerakkan `SI` FF berikutnya (memengaruhi tunda jalur fungsional!).</li>
    <li>Masalah kongesti kawat acak jika scan stitching hanya mengikuti urutan alfabetis nama instansiasi saat sintesis.</li>
    <li>Ekspor berkas SCANDEF (`write_scan_def`) yang mendefinisikan grup rantai yang boleh diurutkan ulang secara fisik oleh alat Place-and-Route.</li>
    <li>Rujukan utama: Synopsys (2023), SCANDEF and Physical Scan Optimization; Bhatnagar (2002), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SCANDEF adalah bagian terstandarisasi di dalam berkas Design Exchange Format (DEF) yang mendeskripsikan komponen, batasan partisi, dan elemen mengambang (floating bits) dari setiap rantai scan sehingga alat penempatan fisik diizinkan mengurutkan ulang sambungan `Q -> SI` demi meminimalkan panjang kawat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengurangan panjang kawat scan dengan reordering fisik: umumnya memangkas total panjang kawat rantai scan hingga 50-75% dibanding urutan leksikografis netlist sintesis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah scan stitching alfabetis di sintesis, `reg_a[0]` yang ditempatkan di pojok kiri bawah chip tersambung ke `reg_b[0]` di pojok kanan atas chip, lalu kembali ke kiri untuk `reg_c[0]`, menciptakan benang kusut dan pelanggaran DRC `max_capacitance`. Dengan mengekspor `write_scan_def`, alat P&R memutus koneksi sementara dan menyambung ulang rantai mengikuti rute terpendek (tetangga terdekat), menghilangkan kongesti dan memangkas beban kapasitif pin `Q`. Latihan: Mengapa sebuah register di jalur data paling kritis sebaiknya ditempatkan atau dilindungi agar pin `Q`-nya tidak dibebani sinyal `SI` dengan panjang kawat besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Traveling Salesman Problem (TSP) yang dijalankan oleh router fisik saat mengurutkan ulang SCANDEF (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani keluaran netlist sintesis menuju alur Place-and-Route pada Bab 17 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis netlist hasil scan stitching tanpa menghasilkan berkas SCANDEF, atau mengunci urutan rantai scan secara permanen sehingga P&R dilarang melakukan reordering.</p>

  </details>

  <details>
  <summary><h3>E. Kompresi Scan, Test Point Insertion Awal, dan Isolasi Memori Saat Uji</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan penyisipan logika pendukung testability tingkat lanjut selama sintesis: dekompresor/kompaktor scan dan wrapper memori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami arsitektur penyisipan scan compression (EDT/DFTMAX) serta peran wrapper bypass di sekeliling makro memori selama sintesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur *Scan Compression*: menyebarkan sedikit saluran input eksternal (`SI_ext`, misal 4 pin) ke puluhan/ratusan rantai internal pendek melalui dekompresor kombinasional/XOR dan kompaktor X-tolerant.</li>
    <li>Penyisipan *Test Point* (titik kontrol dan titik observasi) untuk meningkatkan cakupan fault (fault coverage) pada logika berfan-in dalam yang sulit dijangkau.</li>
    <li>Bypass/Shadow logic pada makro SRAM agar jalur hilir dari output SRAM tetap teruji tanpa bergantung isi memori.</li>
    <li>Rujukan utama: Synopsys (2023), Scan Compression Synthesis; Bhatnagar (2002), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Scan compression adalah penyisipan logika dekompresor di sisi masukan dan kompaktor di sisi keluaran rantai-rantai scan internal selama sintesis untuk melipatgandakan jumlah rantai paralel (rasio kompresi 10x-100x) tanpa menambah jumlah pin I/O chip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kompresi nominal: CR = N_internal_chains / N_external_channels; misalnya 4 saluran eksternal menggerakkan 128 rantai internal menghasilkan CR = 32x, memangkas waktu uji ATE hampir 32 kali lipat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chip dengan 100.000 FF hanya memiliki 8 pin I/O untuk scan (4 in, 4 out). Tanpa kompresi, 4 rantai masing-masing berisi 25.000 FF. Dengan menyisipkan blok kompresi 25x saat sintesis (`set_scan_compression_configuration`), 4 pin masukan mengumpani 100 rantai internal pendek masing-masing 1.000 FF, memangkas volume data uji dan waktu sewa mesin ATE sebesar 96%. Latihan: Jelaskan mengapa kompaktor di ujung rantai scan perlu bersifat X-tolerant jika terdapat satu jalur sumber tak terdefinisi (X) dari makro memori non-scan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma deteksi fault stuck-at vs transition-delay at-speed pada level ATPG (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan netlist siap-uji sebelum tahap penutupan verifikasi formal di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan jalur yang melewati makro SRAM tidak di-bypass ke dalam kompaktor tanpa pelindung X-masking, yang membuat seluruh hasil kompresi pada siklus tersebut rusak oleh nilai `X`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Alur Praktis Synopsys Design Compiler dan Yosys/ABC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada implementasi skrip alur kerja nyata di dua mesin sintesis terkemuka: Synopsys Design Compiler (standar industri komersial ASIC) dan Yosys + Berkeley ABC (standar sumber terbuka).</p>

  <details>
  <summary><h3>A. Konfigurasi Lingkungan Synopsys Design Compiler (.synopsys_dc.setup)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan variabel pustaka wajib dan penyiapan ruang kerja sebelum membaca RTL di Design Compiler.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun berkas `.synopsys_dc.setup` dengan penetapan `target_library`, `link_library`, `search_path`, dan `synthetic_library` yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fungsi `target_library` (sel yang boleh dipakai saat pemetaan), `link_library` (seluruh referensi termasuk makro SRAM/IP dan `*` memori DC), dan `symbol_library`.</li>
    <li>Penambahan `dw_foundation.sldb` pada `synthetic_library` untuk mengaktifkan pustaka datapath DesignWare.</li>
    <li>Pengaturan direktori kerja `define_design_lib WORK` dan manajemen pustaka biner `.db` terkompilasi.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 2; Synopsys (2023), Design Compiler Setup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target library di Design Compiler adalah daftar berkas `.db` sel standar yang diizinkan untuk diinstansiasi selama pemetaan teknologi, sedangkan link library adalah daftar berkas referensi (mencakup target library ditambah makro IP, I/O pad, dan memori) yang dipakai untuk menyelesaikan referensi instansiasi yang sudah ada di RTL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan standar `link_library`: wajib menyertakan karakter `*` di awal daftar (`set link_library [concat "*" $target_library $macro_libs]`) agar DC mencari desain yang sudah dimuat di RAM terlebih dahulu sebelum mencari ke berkas disk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang pemula memasukkan `sram_4kx32.db` ke dalam `target_library` (bukan hanya `link_library`), synthesizer dapat mencoba memetakan logika RTL acak menggunakan blok SRAM tersebut atau memicu galat karakterisasi; sebaliknya jika `sram_4kx32.db` lupa dimasukkan ke `link_library`, perintah `link` gagal dengan pesan *Unable to resolve reference*. Latihan: Tuliskan 6 baris skrip Tcl `.synopsys_dc.setup` yang memisahkan `stdcell_rvt.db`, `stdcell_lvt.db`, `pll_macro.db`, dan `dw_foundation.sldb`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip setup khusus alat Place-and-Route IC Compiler II / Innovus (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan seluruh pustaka Liberty (Bab 8) agar siap dipakai oleh perintah kompilasi di Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan simbol `*` di dalam `link_library` sehingga perintah `link` gagal menemukan sub-modul yang baru saja dielaborasikan di memori.</p>

  </details>

  <details>
  <summary><h3>B. Skrip Kompilasi Industri Design Compiler: Analyze, Elaborate, hingga compile_ultra</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah urutan perintah Tcl standar industri untuk menjalankan sintesis dari pembacaan RTL hingga penulisan keluaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis skrip sintesis end-to-end Design Compiler lengkap dengan flag `compile_ultra` yang tepat untuk target aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase baca dan tautan: `analyze -format sverilog`, `elaborate <top> -parameters ...`, `current_design`, dan `link` (memastikan 0 *unresolved reference*).</li>
    <li>Penerapan SDC, `check_design`, `check_timing`, dan `set_fix_multiple_port_nets -all -buffer_constants` (mencegah *assign* dan net terhubung ganda yang ditolak P&R).</li>
    <li>Penggunaan opsi `compile_ultra`: `-gate_clock`, `-scan`, `-spg`, `-no_autoungroup`, dan `-retime` beserta pas `compile_ultra -incremental`.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 5; Synopsys (2023), compile_ultra Reference.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`set_fix_multiple_port_nets -all -buffer_constants` adalah perintah wajib pasca-elaborasi di Design Compiler yang menyisipkan buffer pemisah pada port keluaran yang terhubung langsung ke port lain atau konstanta agar netlist tidak memuat pernyataan `assign` atau feedthrough telanjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola alur eksekusi DC: `analyze` -> `elaborate` -> `link` -> `uniquify` -> `source constraints.sdc` -> `compile_ultra -gate_clock -scan` -> `dft_drc/insert_dft` -> `compile_ultra -incremental` -> `write -format verilog/ddc/sdc/svf`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada modul dengan dua instansiasi identik `u_ch0` dan `u_ch1` dari `channel_proc`, perintah `compile_ultra` secara otomatis mengeksekusi `uniquify` agar masing-masing instansiasi dapat dioptimalkan secara terpisah sesuai beban port lokalnya (misal `u_ch0` kritis di-upsize, `u_ch1` longgar di-downsize). Sebelum `write`, menjalankan `change_names -rules verilog -hierarchy` membersihkan karakter ilegal seperti `[` atau `/` dari nama net internal. Latihan: Mengapa perintah `change_names -rules verilog -hierarchy` harus dijalankan sebelum menulis netlist `.v` keluar dari Design Compiler?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip sintesis FPGA Synplify atau Vivado (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kendala SDC (Bab 12), optimasi QoR (Bab 13), datapath (Bab 14), clock gating (Bab 15), dan DFT (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis netlist Verilog keluar tanpa `change_names -rules verilog -hierarchy` dan tanpa `set_fix_multiple_port_nets`, yang menyebabkan alat P&R atau LEC gagal membaca netlist akibat pernyataan `assign` dan nama sinyal berkarakter ilegal.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur Yosys RTLIL dan Alur Pas Sintesis Sumber Terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan arsitektur internal Yosys (RTL Intermediate Language / RTLIL) dan fungsi setiap pas standar dari `read_verilog` hingga `techmap`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis skrip Yosys terstruktur untuk melakukan elaborasi, pembersihan RTL, dan persiapan pemetaan sel standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi internal RTLIL: sel word-level (`$add`, `$mux`, `$dff`, `$pmux`) dan kabel (wires) beserta pas `hierarchy -check -top`.</li>
    <li>Pas `proc`: mengonversi blok prosedural `always` menjadi multiplexer dan register (`proc_dff`, `proc_mux`, `proc_clean`).</li>
    <li>Pas optimasi RTL (`opt`): propagasi konstanta, penghapusan sel mati (`opt_clean`), penggabungan MUX, dan ekstraksi FSM (`fsm`).</li>
    <li>Rujukan utama: Wolf & Glaser (2013), Bagian 2-4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RTLIL (Register-Transfer Level Intermediate Language) adalah struktur data representasi perantara di dalam Yosys yang menyimpan modul sebagai graf sel word-level dan bit-level generik sebelum dikonversi ke gerbang dasar atau netlist sel standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kanonik pas `synth` generik di Yosys: `hierarchy` -> `proc` -> `opt_expr` -> `opt_clean` -> `fsm` -> `opt` -> `memory` -> `opt` -> `techmap` (ke gerbang 1-bit `$_AND_`, `$_NOT_`, `$_DFF_P_`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika skrip Yosys membaca modul RTL berisi FSM dan array RAM, menjalankan `proc` terlebih dahulu mengubah blok `always` menjadi sel `$mux` dan `$dff`. Selanjutnya, `opt -full` melipat cabang konstan, lalu `memory` mengubah blok array menjadi makro memori, dan `techmap` memecah seluruh operator aritmetika `$add`/`$mul` menjadi sel logika 1-bit siap dikirim ke ABC. Latihan: Jelaskan perbedaan output netlist jika perintah `flatten` dijalankan sebelum `opt` dibandingkan membiarkan desain tetap hierarkis di Yosys.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plugin SystemVerilog komersial atau pas khusus target FPGA `synth_ice40`/`synth_xilinx` (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fase elaborasi (Bab 2) dan ekstraksi FSM (Bab 3) ke mesin pemetaan ABC di Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil perintah `abc` secara langsung setelah `read_verilog` sebelum menjalankan `proc` dan `techmap`, yang gagal karena ABC hanya menerima jaringan gerbang logika 1-bit.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi Berkeley ABC dan Yosys untuk Technology Mapping ASIC (.lib)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mekanisme integrasi Yosys dengan Berkeley ABC untuk memetakan logika kombinasional dan flip-flop ke pustaka sel standar `.lib`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi pemetaan flip-flop (`dfflibmap`) dan pemetaan logika kombinasional (`abc -liberty` / `abc -D`) di Yosys.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan tugas di Yosys ASIC: `dfflibmap -liberty mylib.lib` memetakan sel sekuensial (`$_DFF_P_` -> `DFFR_X1`), sedangkan `abc -liberty mylib.lib` memetakan sel kombinasional.</li>
    <li>Penentuan target periode clock pada ABC (`abc -D <ps>`), pemakaian berkas `constr` sederhana, dan pengisian skrip optimasi ABC (`-script`).</li>
    <li>Penanganan sel `tiehi`/`tielo` (`hilomap`) dan pembersihan akhir (`opt_clean -purge`, `stat -liberty mylib.lib`).</li>
    <li>Rujukan utama: Wolf & Glaser (2013), Bagian 4; Mishchenko et al. (2006), Bagian 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`dfflibmap` adalah pas Yosys yang mencocokkan sel penyimpan generik bertipe edge/reset/enable (`$_DFF_*`, `$_SDFF_*`) terhadap definisi `ff(...)` di dalam berkas Liberty `.lib` tanpa melibatkan ABC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter target waktu di ABC: `-D <nilai_ps>` menginstruksikan pas `map` di dalam ABC untuk mengarahkan delay pass mencapai tunda kombinasional maksimum <nilai_ps> pikodetik sebelum menjalankan pas area recovery.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip ASIC OpenLane/Yosys untuk teknologi SkyWater 130nm menjalankan: `dfflibmap -liberty sky130.lib`, diikuti `abc -liberty sky130.lib -D 5000` (target 5 ns = 200 MHz), lalu `hilomap -hicell sky130_fd_sc_hd__conb_1 HI -locell sky130_fd_sc_hd__conb_1 LO` untuk mengganti konstanta `1'b1`/`1'b0` menjadi sel pengikat fisik, dan terakhir `stat -liberty sky130.lib` mencetak total luas dalam um^2. Latihan: Apa akibatnya jika perintah `hilomap` dilewatkan pada aliran Yosys untuk teknologi ASIC?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas OpenSTA/OpenROAD place-and-route di hilir OpenLane (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung algoritma AIG rewriting (Bab 7) dan DAG mapping (Bab 10) melalui antarmuka Yosys-ABC.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh varian sel berkekuatan drive tinggi yang tidak diinginkan ke dalam `.lib` yang diberikan ke ABC tanpa menyaringnya (atau memakai `-dont_use`), sehingga ABC memilih sel tidak ramah routing.</p>

  </details>

  <details>
  <summary><h3>E. Diagnostik Laporan Sintesis: Membaca Log, Warning Kritis, dan Laporan QoR</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih pembaca melakukan triase terhadap ribuan baris log sintesis untuk menemukan peringatan yang berpotensi merusak silikon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan warning kosmetik dari warning fatal pada log Design Compiler maupun Yosys serta memvalidasi laporan QoR (`report_qor`, `report_timing`, `report_area`).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi peringatan kritis di DC (`OPT-109` / latch inference, `ELAB-311` / sensitivitas tidak lengkap, `TIM-111` / unconstrained endpoint, `UID-` / unresolved reference).</li>
    <li>Pengecekan `report_qor`: memantau jumlah total leaf cell, rasio area kombinasional vs sekuensial, jumlah jalur gagal per path group, dan jumlah pelanggaran DRC.</li>
    <li>Validasi `report_constraint -all_violators` untuk memastikan nol pelanggaran `max_transition`, `max_capacitance`, dan setup.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 5 & Bab 10; Synopsys (2023), Analyzing Synthesis Reports.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unconstrained path / endpoint dalam laporan sintesis adalah register atau port keluaran yang tidak memiliki jalur clock atau kendala `set_output_delay` yang valid, sehingga synthesizer mengabaikannya selama optimasi pewaktuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa lulus sintesis (Synthesis Signoff Checklist): Unresolved = 0; Unintended Latch = 0; Unconstrained Endpoints = 0; Max_Trans/Max_Cap Violators = 0; WNS >= 0 (untuk seluruh grup REG2REG).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan `report_qor` menunjukkan WNS = 0,00 ns dan TNS = 0,00 ns, tampak hijau. Namun saat memeriksa `check_timing`, ditemukan 420 *unconstrained endpoints* akibat lupa menyertakan `create_generated_clock` pada clock pembagi internal `clk_div2`; seluruh logika di domain `clk_div2` sama sekali belum dioptimalkan! Latihan: Identifikasi arti dan tindakan perbaikan dari pesan `Warning: Inferred latch for signal 'next_state' in design 'ctrl_fsm'` pada log sintesis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penandatanganan signoff timing multi-corner MMMC pasca-routing di PrimeTime (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kontrol kualitas sebelum menyerahkan netlist ke verifikasi formal pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca baris ringkasan WNS = 0,00 di `report_qor` tanpa menjalankan `check_timing` dan memeriksa `report_constraint -all_violators`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Verifikasi Pasca-Sintesis: LEC dan Simulasi Gate-Level (SDF)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada verifikasi kebenaran fungsional dan pewaktuan netlist hasil sintesis terhadap RTL sumber melalui Formal Equivalence Checking dan simulasi gate-level beranotasi SDF.</p>

  <details>
  <summary><h3>A. Logic Equivalence Checking (LEC): Key-Point Matching dan Cone-of-Influence</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah cara alat verifikasi formal (Synopsys Formality / Cadence Conformal / Yosys equiv) membuktikan netlist gerbang 100% ekuivalen dengan RTL tanpa simulasi vektor uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alur dua langkah LEC: pemetaan titik kunci (key-point mapping) dan pembuktian ekuivalensi per kerucut logika (compare point verification).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran model *Golden* (RTL asli) vs *Revised* (netlist gate-level pasca-sintesis).</li>
    <li>Definisi *Compare Points* / *Key Points*: keluaran primer (PO), flip-flop (DFF), latch, dan kotak hitam (blackbox) makro memori.</li>
    <li>Tahap 1 (Mapping): pencocokan pasangan DFF antara Golden dan Revised berdasarkan nama atau struktur; Tahap 2 (Compare): membuktikan fungsi Boolean setiap Cone-of-Influence identik lewat SAT/BDD.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 11; Synopsys (2023), Formality Equivalence Checking.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logic Equivalence Checking (LEC) adalah teknik verifikasi formal statis yang membuktikan secara matematis bahwa netlist hasil sintesis (Revised) memiliki fungsi Boolean yang identik pada seluruh compare point terhadap deskripsi RTL sumber (Golden) untuk semua kemungkinan kombinasi masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompleksitas yang teratasi oleh pemecahan kerucut: alih-alih membuktikan kesetaraan seluruh chip sekaligus, LEC memecah sirkuit menjadi N kerucut logika kombinasional di belakang setiap compare point p_i dan menguji miter M_i = F_gold(p_i) XOR F_rev(p_i) == 0 (UNSAT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chip berkapasitas 500.000 gerbang memiliki 25.000 flip-flop dan 200 port keluaran. LEC memetakan 25.200 pasang compare point, lalu menguji 25.200 masalah SAT/BDD berukuran kecil (masing-masing rata-rata < 200 gerbang di TFI-nya) dalam waktu kurang dari 3 menit dengan cakupan 100% ruang input. Latihan: Jelaskan mengapa penambahan 1 buah inverter pada pin `Q` sebuah flip-flop akibat *phase inversion* saat boundary optimization membuat LEC melaporkan *non-equivalent* jika tidak dipetakan sebagai *inverted register*.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi fungsional testbench RTL atau UVM (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah verifikasi wajib setelah netlist keluar dari Design Compiler atau Yosys pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan simulasi gate-level beberapa ribu siklus saja untuk menggantikan LEC; simulasi tidak pernah menjamin cakupan 100% seluruh kombinasi bit masukan.</p>

  </details>

  <details>
  <summary><h3>B. Menangani Kegagalan LEC: Berkas SVF, Retiming, dan Kendala Scan Mode</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penyebab paling umum kegagalan LEC palsu (false failing points) pada netlist hasil sintesis agresif dan cara menyelesaikannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi berkas panduan SVF dan aturan `set_constant` pada mode uji DFT agar LEC memverifikasi netlist hasil retiming dan clock gating dengan sukses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa optimasi agresif memicu gagal pemetaan di LEC: penggantian nama register saat `ungroup`, *phase inversion* pada register, penggabungan MBFF, dan *retiming*.</li>
    <li>Cara kerja berkas panduan `svf` (`set_svf` di DC, `set_guidance` di Formality): merekam setiap transformasi struktural secara berurutan agar LEC dapat memutar ulang pemetaan titik kunci.</li>
    <li>Penguncian pin uji saat LEC (`set_constant test_mode 0` dan `set_constant scan_enable 0`) pada model Revised agar logika jalur scan tidak merusak perbandingan fungsional.</li>
    <li>Rujukan utama: Synopsys (2023), SVF Guidance and DFT Verification; Bhatnagar (2002), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>False failing point dalam LEC adalah pelaporan ketidaksetaraan antara Golden dan Revised yang bukan disebabkan oleh bug sintesis, melainkan oleh ketidakcocokan konfigurasi mode uji (`scan_enable` dibiarkan mengambang) atau hilangnya panduan pemetaan transformasi register.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi penyamaan lingkungan uji pada LEC: F_rev(X, test_mode=0, scan_enable=0) === F_gold(X) untuk semua masukan fungsional X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Netlist pasca-sintesis mengandung sel `SDFF` dan `ICG` dengan pin `TE` serta hasil penggabungan 4-bit MBFF. Saat LEC dijalankan tanpa menyertakan `svf` dan tanpa mengunci `scan_enable = 0`, 4.000 titik gagal muncul seketika karena di model Revised pin `Q` dapat menerima jalur `SI` ketika `scan_enable=1`, dan nama register 4-bit `reg_mbff` tidak ditemukan di RTL. Memuat `set_svf synth.svf` dan mengunci `scan_enable = 0` menyelesaikan 100% compare point menjadi `SUCCEEDED`. Latihan: Apa yang harus dilakukan di LEC jika Golden RTL memiliki kondisi Don't Care eksplisit (`x` pada `case` default) yang dioptimalkan oleh synthesizer menjadi 0 atau 1?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik formal sequential equivalence checking (SEC) berbasis induksi k-step tanpa panduan SVF.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus SVF yang diperkenalkan pada Bab 1 Subbab D serta transformasi retiming/MBFF (Bab 15) dan scan (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan pengecekan Don't Care secara serampangan atau memaksa menyamakan titik gagal dengan asumsi salah tanpa memeriksa apakah ketidakcocokan berasal dari `full_case` berbahaya.</p>

  </details>

  <details>
  <summary><h3>C. Simulasi Gate-Level (GLS) dengan Anotasi SDF dan Deteksi X-Propagation</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan peran pelengkap dari Gate-Level Simulation (GLS) pasca-sintesis untuk memverifikasi perilaku reset, X-state, dan pewaktuan SDF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan simulasi gate-level dengan anotasi tunda SDF dan mendiagnosis penyebab propagasi nilai tak terdefinisi (`X`) pada netlist gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa GLS masih diperlukan di samping LEC dan STA: memverifikasi urutan inisialisasi reset, mendeteksi X-optimism di RTL vs X-pessimism di sel standar, serta mengecek pelanggaran timing pada CDC.</li>
    <li>Pembacaan berkas Standard Delay Format (`$sdf_annotate`) ke dalam netlist gerbang untuk simulasi ber-tunda (timing simulation) vs zero-delay simulation.</li>
    <li>Penanganan X-propagation palsu di flip-flop sinkronizer atau sel `MUX2` (`a=1, b=1, sel=X` -> keluaran 1 pada dunia nyata, namun beberapa model primitif Verilog menghasilkan `X`).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 10; Synopsys (2023), Gate-Level Simulation and SDF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SDF (Standard Delay Format) adalah berkas teks terstandarisasi IEEE 1497 yang memuat nilai tunda sel (IOPATH) dan batasan waktu setup/hold (TIMINGCHECK) per instansiasi spesifik pada netlist gate-level untuk dianotasikan ke simulator HDL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format tupel waktu SDF: `(min:typ:max)`, misalnya `(0.042:0.065:0.098)` dalam satuan `TIMESCALE 1ns` berarti tunda minimum 42 ps, tipikal 65 ps, dan maksimum 98 ps.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam simulasi RTL, `if (sel) y = a; else y = b;` ketika `a=1, b=1, sel=X` mengevaluasi cabang `else` dan menghasilkan `y=1` (X-optimism). Pada netlist gate-level sel `MUX2_X1`, bila model perilaku sel di pustaka tidak memakai ekspresi reduksi khusus, `sel=X` menyebabkan keluaran `y=X` yang merambat ke ratusan flip-flop di siklus berikutnya. Untuk register sinkronizer CDC yang sengaja mengalami pelanggaran setup/hold di GLS, desainer menonaktifkan `notifier` timing check hanya pada register sinkronizer tersebut (`tcheck -off`). Latihan: Jelaskan perbedaan tujuan menjalankan zero-delay GLS sebelum SDF GLS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi GLS penuh pasca-routing menggunakan SDF signoff multikorner (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil verifikasi netlist ke pengalaman simulasi HDL pada Buku 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan `timingcheck` aktif pada flip-flop tahap pertama sinkronizer CDC saat menjalankan SDF GLS, yang membanjiri seluruh chip dengan nilai `X` setiap kali sinyal asinkron melintas.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Ekuivalensi Sekuensial (SEC) Tanpa Panduan SVF</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan skenario ketika berkas SVF tidak tersedia atau transformasi register lintas-siklus terlalu kompleks sehingga membutuhkan Sequential Equivalence Checking.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan Combinational EC (CEC) terhadap Sequential EC (SEC) berbasis mesin induksi k-step dan unrolling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan CEC murni: menuntut korespondensi 1-ke-1 pada seluruh flip-flop antara Golden dan Revised.</li>
    <li>Metode SEC: memodelkan kedua desain sebagai Product Finite State Machine (PFSM) dan membuktikan kesetaraan keluaran pada setiap siklus t >= 0 dari state reset.</li>
    <li>Penggunaan mesin SEC berbasis k-induction dan IC3/PDR (Property Directed Reachability) pada blok retiming berat atau FSM re-encoding manual.</li>
    <li>Rujukan utama: Hassoun & Sasao (2002), Bab 11; Mishchenko et al. (2006), Bagian 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sequential Equivalence Checking (SEC) adalah metode verifikasi formal yang membuktikan kesetaraan perilaku I/O antara dua rangkaian sekuensial yang memiliki jumlah, posisi, atau penyandian flip-flop berbeda tanpa mengasumsikan pemetaan key-point 1-ke-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Basis induksi k-langkah SEC: (1) Base case: untuk k siklus pertama dari state reset S0, F_gold(t) == F_rev(t); (2) Inductive step: jika F_gold == F_rev selama k siklus berturut-turut dari sembarang state, maka F_gold == F_rev juga berlaku pada siklus ke-(k+1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul FSM 12-state disintesis ulang dengan konversi dari pengkodean biner (4 FF) menjadi one-hot (12 FF) serta mengalami penggabungan register konstan, sementara berkas SVF terhapus. CEC gagal total karena jumlah FF berubah dari 4 menjadi 12. Menjalankan mesin SEC (`dprove` pada ABC atau Conformal SEC) membuktikan kesetaraan perilaku I/O dalam 12 detik lewat k-induction. Latihan: Mengapa SEC tetap memiliki biaya komputasi jauh lebih tinggi daripada CEC sehingga tidak dipakai untuk seluruh chip jutaan gerbang sekaligus?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma verifikasi properti SVA umum di luar ekuivalensi dua desain (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan verifikasi transformasi FSM (Bab 3) dan retiming/register elimination (Bab 2 dan Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan SEC pada seluruh SoC sekaligus alih-alih mengisolasi hanya sub-modul yang mengalami perubahan jumlah/posisi register.</p>

  </details>

  <details>
  <summary><h3>E. Audit Diagnostik Ketidakcocokan Pra/Pasca-Sintesis (Debugging Mismatch)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan prosedur sistematis melacak akar masalah ketika LEC atau GLS melaporkan kegagalan nyata antara RTL dan netlist.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisolasi sumber mismatch (pragma `full_case`/`parallel_case`, latch tak disengaja, atau reset asinkron ganda) dari counterexample LEC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca pola *counterexample* (pola vektor masukan yang memicu keluaran berbeda antara Golden dan Revised).</li>
    <li>Daftar tersangka utama mismatch nyata: penggunaan `full_case`/`parallel_case` keliru, inisialisasi variabel `initial` non-synthesizable di RTL, `x`-assignment di cabang `default`, dan selisih interpretasi `signed`/`unsigned`.</li>
    <li>Uji silang cepat menggunakan Yosys `equiv_simple` / `equiv_induct` untuk memverifikasi perbaikan pada modul kecil.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 10; Wolf & Glaser (2013), equiv Pass.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Counterexample LEC adalah penetapan nilai biner konkret pada masukan primer dan pseudo-masukan register (PPI) yang dihasilkan oleh mesin SAT/BDD saat menemukan bahwa keluaran kerucut logika Golden dan Revised bernilai berlawanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur isolasi akar masalah: Counterexample -> Simulasi 1-siklus pada Golden & Revised -> Cek nilai sinyal perantara di Cone-of-Influence -> Identifikasi gerbang/konstruksi RTL sumber divergensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LEC melaporkan 1 titik gagal pada `fsm_out` dengan counterexample `sel = 2'b11`. Setelah diperiksa di RTL, terdapat `case (sel) // synopsys parallel_case` dengan cabang `2'b1x` dan `2'bx1`. Pada RTL simulasi (Golden), cabang pertama (`2'b1x`) menang untuk `2'b11`, sedangkan di netlist hasil sintesis (Revised), `parallel_case` menganggap keduanya saling lepas dan menggabungkan keluaran secara OR, menghasilkan nilai berbeda saat `2'b11`. Menghapus pragma `parallel_case` langsung memperbaiki mismatch. Latihan: Jelaskan bagaimana pernyataan `reg q = 1'b0;` di Verilog menyebabkan mismatch antara simulasi RTL awal dengan netlist ASIC pasca-sintesis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debugging bug fungsional desain RTL murni terhadap spesifikasi arsitektur (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke kesalahan elaborasi HDL pada Bab 2 sebelum masuk ke studi kasus terpadu di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah pengecualian di skrip LEC untuk mengabaikan titik gagal tanpa membuktikan terlebih dahulu apakah ketidaksamaan tersebut berasal dari konstruksi RTL yang cacat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Penutupan QoR dan Kesiapan Handoff ke Place-and-Route</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada studi kasus industri end-to-end penutupan metrik PPA (timing, daya, dan kongesti fisik) selama sintesis serta audit daftar periksa paket artefak handoff menuju tahap Place-and-Route.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Penutupan Timing Jalur Kritis Datapath Berkecepatan Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyajikan studi kasus terpadu mendiagnosis dan menutup jalur kritis pada blok akselerator MAC 32-bit yang gagal timing pasca-sintesis awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan diagnostik terstruktur (SDC -> Datapath -> Restructuring/Pipeline -> Sizing) untuk menutup WNS negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil awal kasus: akselerator MAC 32-bit berfrekuensi target 800 MHz (T = 1,25 ns), hasil kompilasi awal menunjukkan WNS = -0,34 ns dan TNS = -18,5 ns dengan 42 tingkat logika.</li>
    <li>Langkah 1 (Diagnostik `report_timing`): menemukan 2 penambah berantai di sub-modul terpisah tidak tergabung menjadi CSA dan beberapa sinyal kontrol ber-fanout 64.</li>
    <li>Langkah 2 (Perbaikan bertahap): mengaktifkan *boundary optimization* / *ungroup* lokal untuk memicu CSA clustering, mengaktifkan `optimize_registers` (retiming 1 tahap pipeline keluaran), dan menyetel `group_path -weight`.</li>
    <li>Hasil akhir terukur: kedalaman menyusut menjadi 19 tingkat, WNS berubah menjadi +0,04 ns, TNS = 0,00 ns, dengan kenaikan area hanya 4,2%.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 5 & Bab 9; Synopsys (2023), Timing Closure Methodology.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan QoR (QoR closure) dalam sintesis adalah proses iteratif berbasis data laporan timing, area, dan daya untuk menyelaraskan kendala SDC, struktur RTL/hierarki, dan strategi kompilasi hingga seluruh target metrik desain terpenuhi dengan margin aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dekomposisi tunda jalur kritis awal (1,59 ns pada periode 1,25 ns): T_setup_ff (0,08) + T_clk2q (0,11) + T_comb_42_level (1,25) + T_uncertainty (0,15) = 1,59 ns (WNS = -0,34 ns). Setelah optimasi: T_comb turun ke 0,87 ns sehingga total = 1,21 ns (WNS = +0,04 ns).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada langkah diagnostik pertama, laporan `report_timing -nets -capacitance -transition` memperlihatkan satu net `valid_pipe` memiliki transisi 0,48 ns karena menggerakkan 64 sel secara langsung, menyumbang 0,18 ns tunda sendiri. Perbaikan kombinasi CSA clustering (-0,20 ns), kloning/buffering `valid_pipe` (-0,12 ns), dan gate sizing (-0,06 ns) menghasilkan total percepatan 0,38 ns yang menutup defisit -0,34 ns menjadi +0,04 ns. Latihan: Susun daftar prioritas 4 langkah perbaikan jika laporan `report_timing` jalur terburuk menunjukkan 65% tunda berasal dari net dengan fanout 120 dan sisanya dari 18 tingkat logika kombinasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutupan timing pasca-routing akibat efek antena atau crosstalk fisik (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh teknik Bab 11, 12, 13, 14, dan 15 dalam satu alur diagnostik nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung meminta tim RTL menulis ulang kode dari awal sebelum memeriksa apakah kegagalan timing disebabkan oleh batas hierarki yang menghalangi CSA atau pelanggaran DRC transisi pada net ber-fanout tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Optimasi Terpadu Daya Rendah Berbasis SAIF dan Multi-Vt</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyajikan studi kasus kedua yang berfokus pada penekanan daya dinamis serta statis pada subsistem IoT berdaya ultra-rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi alur optimasi daya berbasis SAIF + ICG + Multi-Vt + MBFF dan mengevaluasi kontribusi penghematan tiap tahap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil awal kasus: subsistem kontrol IoT dengan target daya total <= 15 mW; sintesis default menghasilkan daya dinamis 14,2 mW dan daya bocor 6,8 mW (total 21,0 mW).</li>
    <li>Eksekusi bertahap: menyisipkan ICG (`minimum_bitwidth 4`) -> mengaktifkan MBFF 4-bit -> membaca berkas aktivitas SAIF realistis -> menjalankan *leakage recovery* multi-Vt (batas LVT <= 8%).</li>
    <li>Hasil akhir terukur: daya dinamis turun menjadi 7,9 mW (-44%) dan daya bocor turun menjadi 2,1 mW (-69%), total 10,0 mW dengan WNS tetap +0,05 ns.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 8; Synopsys (2023), Power Optimization Methodology.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur sintesis berorientasi daya total (total-power-aware synthesis) adalah strategi kompilasi yang mengoptimalkan fungsi biaya gabungan daya dinamis (switching + internal) dan daya bocor statis secara serentak menggunakan profil aktivitas SAIF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontribusi reduksi daya pada studi kasus: P_total_awal = 14,2 + 6,8 = 21,0 mW -> ICG + MBFF (-5,4 mW dinamis) + SAIF restructuring (-0,9 mW dinamis) + Multi-Vt HVT/RVT recovery (-4,7 mW bocor) = 10,0 mW (total penghematan 52,4%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat skrip awal hanya mengaktifkan leakage recovery tanpa SAIF, daya bocor memang turun ke 2,2 mW tetapi daya dinamis tetap 14,0 mW (total 16,2 mW, masih melanggar target 15 mW). Setelah menambahkan berkas SAIF dari skenario operasi aktif-tidur 20/80, clock gating + MBFF + restructuring berbobot aktivitas memangkas daya dinamis sebesar 6,3 mW sehingga total daya aman di 10,0 mW. Latihan: Mengapa pada teknologi sub-28nm dengan siklus kerja aktif rendah (duty cycle 5%), pemilihan rasio HVT tinggi sering kali memberikan penghematan energi baterai lebih besar dibanding optimasi kapasitansi kecil?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi fisik multi-voltage UPF atau DVFS tingkat sistem (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 8 (Liberty power), Bab 13 (glitches & multi-Vt), dan Bab 15 (ICG & MBFF).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan optimasi daya agresif memakai berkas SAIF dari skenario reset atau idle murni, yang menipu synthesizer untuk memperlambat jalur data aktif karena mengira aktivitas toggle-nya nol.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Mitigasi Kongesti Routing dan Korelasi Topografis Lintas-Makro</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas kasus desain SoC yang gagal di tahap Place-and-Route akibat kongesti routing parah di antara makro SRAM dan cara mengatasinya sejak sintesis topografis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis hotspot kongesti pada laporan sintesis topografis dan memperbaikinya via penyesuaian sel serta restrukturisasi mux.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil masalah: SoC berisikan 16 makro SRAM membentuk lorong sempit (narrow channel) di tengah floorplan; sintesis non-topografis menghasilkan netlist dengan 8.500 overflow routing di P&R.</li>
    <li>Diagnostik pada mode topografis (`-spg`): peta kepadatan pin (`report_congestion`) menyoroti area MUX crossbar 32:1 dengan kepadatan pin > 0,90 dan banyak sel `AOI222`/`OAI222` bertumpuk.</li>
    <li>Mitigasi di sintesis: membatasi pemakaian sel ber-pin padat (`set_dont_use`), mengaktifkan `compile_ultra -spg -congestion`, dan mendistribusikan logika mux dengan kepadatan area lebih longgar di lorong makro.</li>
    <li>Rujukan utama: Synopsys (2023), Congestion Optimization in Physical Synthesis; Bhatnagar (2002), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hotspot kepadatan pin (pin density hotspot) adalah wilayah kecil pada floorplan virtual di mana konsentrasi pin input/output sel standar melampaui kapasitas track routing lokal untuk menghubungkannya tanpa melanggar aturan jarak minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target kepadatan sel efektif di lorong sempit antar-makro: utilisasi sel <= 65% dan kepadatan pin rata-rata <= 0,65 pin per site agar routing overflow mendekati 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengevaluasi laporan `report_congestion -grc_based` di dalam Design Compiler Graphical, insinyur menemukan bahwa 1.200 sel `MUX4_X1` dan `OAI222_X1` berkumpul pada lorong selebar 40 um di antara dua blok SRAM. Mengaktifkan mode sadar-kongesti dan memberi `set_dont_use` pada sel 6-input berkepadatan pin tinggi menyebarkan struktur MUX menjadi gerbang 2-3 input berutilisasi lokal 60%, menurunkan routing overflow pasca-P&R dari 8.500 menjadi < 50. Latihan: Jelaskan hubungan timbal balik antara memaksakan kompresi area maksimum dengan timbulnya hotspot kongesti routing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penataan ulang makro SRAM pada floorplan fisik (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti teori estimasi fisik dan kongesti dari Bab 11 Subbab C dan D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih sel kompleks ber-pin banyak secara ekstrem demi memangkas luas sel total 3%, yang justru memicu ledakan kongesti routing sehingga P&R terpaksa memutar rute jauh dan merusak timing.</p>

  </details>

  <details>
  <summary><h3>D. Audit Daftar Periksa Artefak Handoff Sintesis-ke-P&R</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum daftar periksa teknis wajib sebelum bundel netlist hasil sintesis diserahkan secara resmi kepada tim Place-and-Route.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit otomatis terhadap kelengkapan dan kebersihan seluruh berkas handoff sintesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit netlist Verilog (`.v`): 0 pernyataan `assign`, 0 sel `unmapped` / `GTECH`, 0 floating input pada sel aktif, penamaan bersih (`change_names`), dan sel `tiehi`/`tielo` terpasang.</li>
    <li>Audit kendala (`.sdc`): tidak ada *unconstrained endpoint*, tidak ada clock yang tertinggal, serta margin `clock_uncertainty` terdokumentasi jelas untuk tahap pra-CTS vs pasca-CTS.</li>
    <li>Audit DFT & fisik: berkas `.scan.def` cocok 100% dengan nama instansiasi netlist `.v`, dan laporan `dft_drc` bersih (0 error).</li>
    <li>Audit verifikasi: laporan Formality/Conformal LEC berstatus `SUCCEEDED` 100%.</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 10; Synopsys (2023), P&R Handoff Guidelines.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket handoff sintesis-ke-P&R adalah bundel artefak terverifikasi (netlist gate-level bersih, SDC tervalidasi, berkas SCANDEF, serta DEF penempatan kasar jika mode topografis) yang seluruhnya telah lulus pemeriksaan LEC, DRC, dan timing checklist.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi integritas 5 artefak utama: Hash/Timestamp konsisten antara {`design.v`, `design.sdc`, `design.scan.def`, `design.svf`, `lec_report.rpt`} dari satu run kompilasi yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menyerahkan bundel ke tim P&R, skrip audit CI/CD mengecek: (1) `grep -c "assign " design.v` == 0, (2) `check_timing` menunjukkan 0 unconstrained endpoints, (3) `report_constraint -all_violators` kosong, (4) `write_scan_def` terbaca tanpa error di parser DEF, dan (5) Formality LEC melaporkan `Verification SUCCEEDED`. Jika salah satu gagal, handoff ditolak otomatis. Latihan: Mengapa keberadaan pernyataan `assign out = in;` atau `assign a = 1'b0;` di dalam netlist gate-level sering ditolak oleh alat Place-and-Route?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daftar periksa signoff tape-out GDSII setelah routing selesai (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik serah terima resmi dari seluruh proses Buku 05 ke alur fisik Buku 08.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil berkas `.sdc` dari run kemarin lalu memasangkannya dengan netlist `.v` dan `.scan.def` dari run hari ini yang sudah mengubah hierarki dan nama sel.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Iterasi ECO Pra-Layout dan Umpan Balik Terstruktur ke Tim RTL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas mekanisme penutupan celah akhir ketika hasil penempatan awal di P&R menuntut perubahan kecil (ECO) atau revisi RTL terarah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan melakukan *functional/timing ECO* di netlist sintesis versus mengembalikan masalah ke tim RTL untuk perbaikan struktural.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria eskalasi ke RTL: kedalaman logika bawaan melebihi batas fisik teknologi (misal > 30 tingkat pada 1 GHz), pelanggaran arsitektur CDC, atau bug fungsional kritis.</li>
    <li>Kriteria perbaikan lokal di sintesis (Pre-layout ECO): penyetelan skew/uncertainty lokal, pemecahan fanout spesifik, atau penambahan *spare cells* / perubahan logika kecil terisolasi.</li>
    <li>Menyusun laporan umpan balik terukur ke tim RTL (menyebutkan nama sinyal register awal-akhir, jumlah tingkat logika, dan estimasi tunda sel saja tanpa kawat).</li>
    <li>Rujukan utama: Bhatnagar (2002), Bab 9-10; Synopsys (2023), Incremental Synthesis and ECO.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pre-layout Engineering Change Order (ECO) adalah modifikasi netlist terlokalisasi yang dilakukan di lingkungan sintesis terhadap berkas netlist yang sudah hampir final untuk menambal bug minor atau celah timing tanpa mengulang sintesis penuh dari awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan batas fisik teknologi (Zero-Wire-Load Floor): jika T_comb_gerbang_saja (dengan kawat = 0) sudah melebihi 85% dari T_period - T_setup - T_clk2q, maka penutupan timing di P&R mustahil tanpa memotong pipeline di RTL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah sintesis topografis agresif pada blok enkripsi 1,2 GHz (T=833 ps), satu jalur masih gagal -190 ps meski tunda kawatnya hanya 30 ps (tunda gerbangnya sendiri sudah 850 ps melintasi 28 tingkat logika). Insinyur sintesis membuat laporan umpan balik presisi ke tim RTL: menunjukkan bahwa 28 tingkat logika antara `round_reg` dan `state_reg` melampaui batas fisik 1,2 GHz dan merekomendasikan pemecahan 1 tahap pipeline di antara ronde ke-1 dan ke-2. Latihan: Hitung jumlah tingkat logika maksimum teoretis untuk periode clock 1,0 ns jika rata-rata tunda 1 tingkat gerbang + kawat lokal adalah 45 ps dan total overhead FF + uncertainty + setup adalah 280 ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik mask-programmable Metal-Only ECO pasca-tape-out (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus kolaborasi antara perancangan RTL (Buku 03-04), sintesis logika (Buku 05), dan implementasi fisik (Buku 08).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang berminggu-minggu mencoba menyetel skrip sintesis untuk menutup jalur yang secara matematis memiliki tunda gerbang murni lebih besar daripada periode clock.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
  <li>Bhatnagar, H. (2002). <em>Advanced ASIC Chip Synthesis: Using Synopsys Design Compiler, Physical Compiler, and PrimeTime</em> (2nd ed.). Boston: Kluwer Academic Publishers. (ISBN 0-7923-7644-7)</li>
  <li>Brayton, R. K., Hachtel, G. D., &amp; Sangiovanni-Vincentelli, A. L. (1990). &ldquo;Multilevel logic synthesis.&rdquo; <em>Proceedings of the IEEE</em>, 78(2), 264&ndash;300.</li>
  <li>De Micheli, G. (1994). <em>Synthesis and Optimization of Digital Circuits</em>. New York: McGraw-Hill. (ISBN 978-0070163331)</li>
  <li>Hassoun, S., &amp; Sasao, T. (Eds.). (2002). <em>Logic Synthesis and Verification</em>. Boston: Kluwer Academic Publishers. (ISBN 0-7923-7606-4)</li>
  <li>Keutzer, K. (1987). &ldquo;DAGON: Technology binding and local optimization by DAG matching.&rdquo; <em>Proceedings of the 24th ACM/IEEE Design Automation Conference (DAC)</em>, pp. 341&ndash;347.</li>
  <li>Mishchenko, A., Chatterjee, S., &amp; Brayton, R. (2006). &ldquo;DAG-aware AIG rewriting: A fresh look at combinational logic synthesis.&rdquo; <em>Proceedings of the 43rd ACM/IEEE Design Automation Conference (DAC)</em>, pp. 532&ndash;535.</li>
  <li>Synopsys, Inc. (2023). <em>Design Compiler User Guide &amp; Liberty (.lib) Reference Manual</em>. Mountain View, CA: Synopsys.</li>
  <li>Wolf, C., &amp; Glaser, J. (2013). &ldquo;Yosys &mdash; A Free Verilog Synthesis Suite.&rdquo; <em>Proceedings of Austrochip 2013</em>, pp. 1&ndash;6. (DOI: 10.1117/12.2015733)</li>
</ul>
