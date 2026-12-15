<h1>FSM dan Desain RTL: Register Transfer Level</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas perancangan rangkaian digital sinkron pada tingkat Register Transfer Level (RTL), meliputi pemisahan datapath dan control unit, elemen penyimpan dasar (D-latch, D-flip-flop, parameter timing setup/hold/c-q/apertur, register ber-enable, register file, shift register, counter), analisis anggaran waktu sekuensial (jalur kritis f_max, jalur tercepat hold, clock skew/jitter, time borrowing, registered I/O), teori dan metodologi Finite State Machine (model Mealy, Moore, Medvedev, Registered Mealy, konversi, ekstraksi state, minimisasi partisi/implication/merger graph, deteksi deadlock/livelock), pengkodean state (binary, one-hot, Gray, Johnson, output-coded, safe FSM recovery), implementasi logika next-state/output bebas glitch dan lookahead output registering, dekomposisi FSM kompleks (Master-Slave, Co-Operating FSM, ASM chart, microprogrammed control), arsitektur datapath RTL (lebar bit, sign extension, ALU & flag, barrel shifter, mux bus, register file bypass), metodologi FSMD dan HLSM, penjadwalan (DFG, ASAP/ALAP, List Scheduling, Left-Edge allocation, resource sharing/unrolling/chaining), pipelining RTL (cut-set, delay balancing, hazard RAW/forwarding, stall/bubble/flush, valid-pipelining), retiming Leiserson-Saxe dan C-slow retiming, antarmuka streaming valid/ready dan skid buffer serta elastic pipeline/gearbox, desain FIFO sinkron (circular buffer, Extra-MSB/counter, FWFT, depth sizing, almost-full), Clock Domain Crossing (metastabilitas, MTBF, 2-FF, toggle/pulse sync, DMUX handshake, Gray-coded Asynchronous FIFO), manajemen reset dan daya RTL (reset synchronizer, ICG, operand isolation, reset selektif), serta gaya pengkodean RTL siap-sintesis (bebas latch, 2-block/3-block FSM, non-blocking vs blocking, linting, dan self-checking testbench). Buku ini TIDAK membahas aljabar Boolean kombinasional abstrak dan peta Karnaugh (Buku 01), desain transistor CMOS dan tata letak sel standar (Buku 02), sintaksis mendalam bahasa Verilog/SystemVerilog/VHDL beserta konstruksi verifikasi UVM (Buku 04), algoritma sintesis logika dan technology mapping (Buku 05), Static Timing Analysis PrimeTime/SDC/OCV (Buku 06), arsitektur internal FPGA Vivado/Quartus (Buku 07), maupun physical design VLSI floorplanning hingga GDSII (Buku 08).</p>

<h2>Daftar Bab Buku 03</h2>

<details>
<summary><h2>Bab 1: Paradigma Desain Sinkron dan Abstraksi Register Transfer Level (RTL)</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan fondasi arsitektur digital pada tingkat Register Transfer Level (RTL), memisahkan unit kendali dan jalur data di bawah disiplin clock sinkron tanpa membahas sintaksis bahasa HDL tertentu.</p>

  <details>
  <summary><h3>A. Pemisahan Datapath dan Control Unit pada Arsitektur RTL</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sistem digital sebagai pasangan jalur data (datapath) yang mengolah kata biner dan unit kendali (control unit) yang mengatur aliran transfer antar-register.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi spesifikasi sistem digital menjadi komponen datapath dan control unit serta mendefinisikan sinyal kendali dan sinyal status di antara keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur dua-komponen RTL: datapath (register, ALU, mux, bus) dan controller (FSM).</li>
    <li>Antarmuka sinyal kendali (control words) dari controller ke datapath dan sinyal status (flags) dari datapath ke controller.</li>
    <li>Trade-off antara kompleksitas kendali terpusat versus kendali terdistribusi pada modul besar.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5 (§5.1–§5.2); Harris &amp; Harris (2021), Bab 3 &amp; Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Register Transfer Level (RTL) adalah tingkat abstraksi desain digital di mana operasi sistem dinyatakan sebagai perpindahan (transfer) data antar-register yang dipicu oleh sinyal clock dan dikendalikan oleh logika kombinasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas pemrosesan datapath berlebar W bit dengan jumlah register R dan laju clock f_clk dinyatakan oleh bandwidth transfer puncak B = W * f_clk (bit/s), sedangkan lebar kata kendali K = sum(log2(M_i)) untuk i mux berlebar M_i masukan ditambah sinyal enable register.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit akumulator 16-bit memiliki 4 register (R0–R3), 1 ALU 4-fungsi, dan 2 mux 4:1 pada masukan ALU. Dengan memakai dekoder tulis 2-ke-4, lebar kata kendali minimum K adalah 2 bit (alamat tulis R0–R3) + 1 bit (wr_en) + 2 bit (operasi ALU) + 2*2 bit (pemilih mux) = 9 bit; pada f_clk = 100 MHz, bandwidth transfer register mencapai 16 * 100e6 = 1,6 Gbps. Latihan: Rancang daftar sinyal kendali dan status untuk unit penghitung rata-rata 8 sampel 12-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi transistor tiap sel register atau mux (Buku 02) maupun sintaksis modul Verilog/VHDL (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka dasar seluruh buku ini, khususnya saat merancang FSMD pada Bab 10 dan datapath pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan logika aritmetika lebar-penuh ke dalam blok FSM kendali sehingga membuat tabel keadaan meledak secara eksponensial.</p>

  </details>

  <details>
  <summary><h3>B. Model Eksekusi Sinkron Berbasis Clock Tunggal dan Siklus Register-ke-Register</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana seluruh register dalam satu domain clock memperbarui state secara serentak pada tepi aktif clock.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung throughput, latensi siklus, dan waktu eksekusi total dari rangkaian jalur register-ke-register sinkron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip clock sinkron global dan pembagian waktu menjadi periode diskret T_clk.</li>
    <li>Jalur register-ke-register: register peluncur (launch), awan kombinasional, dan register penangkap (capture).</li>
    <li>Perbedaan latensi (waktu dari masukan ke keluaran) dan throughput (laju hasil per detik).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 14 (§14.1–§14.3); Harris &amp; Harris (2021), Bab 3 (§3.1–§3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem sinkron adalah rangkaian sekuensial di mana setiap perubahan keadaan pada seluruh elemen penyimpan hanya terjadi pada tepi aktif (rising atau falling edge) sinyal clock periodik T_clk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tugas yang membutuhkan L siklus clock dengan periode T_clk, latensi waktu T_lat = L * T_clk dan throughput untuk aliran data berkelanjutan dengan interval inisiasi II siklus adalah Theta = 1 / (II * T_clk) operasi/detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah prosesor enkripsi RTL memerlukan L = 12 siklus untuk satu blok 128-bit dengan II = 12 siklus (non-pipelined) pada T_clk = 5 ns (f_clk = 200 MHz). Latensi per blok adalah 12 * 5 ns = 60 ns, dan throughput-nya adalah 128 bit / 60 ns = 2,133 Gbps. Latihan: Hitung throughput baru jika desain diubah menjadi pipelined dengan II = 1 siklus dan T_clk = 5 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan analisis ketidakpastian clock multi-domain (CDC) yang dibahas pada Bab 16 maupun sign-off STA PrimeTime (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip siklus register-ke-register menjadi landasan langsung bagi persamaan setup dan hold pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lebih dari satu tepi clock (misalnya mencampur posedge dan negedge tanpa anggaran waktu setengah siklus) sehingga memotong margin timing menjadi separuh tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>C. Hierarki Abstraksi Desain Digital: Perilaku, RTL, Gerbang, dan Fisik</h3></summary>

  <p><strong>Catatan:</strong> Memetakan posisi RTL di antara deskripsi algoritmik tingkat tinggi dan netlist gerbang fisik melalui Gajski-Kuhn Y-Chart.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan representasi perilaku (behavioral), RTL, gerbang logika, dan fisik beserta transformasi antar-tingkatnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain Perilaku, Struktural, dan Fisik pada diagram Gajski–Kuhn Y-Chart.</li>
    <li>Perbedaan deskripsi algoritmik tak-terjadwal (untimed behavioral) dan RTL terjadwal siklus-akurat (cycle-accurate).</li>
    <li>Transformasi High-Level Synthesis (perilaku ke RTL) dan Logic Synthesis (RTL ke gerbang).</li>
    <li>Rujukan utama: Gajski (1997), Bab 1 (§1.3–§1.4) &amp; Bab 8; Vahid (2010), Bab 5 (§5.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gajski–Kuhn Y-Chart adalah kerangka konseptual tiga sumbu (Perilaku, Struktural, Fisik) dengan lingkaran konsentris yang memetakan tingkat abstraksi dari sistem arsitektural hingga tata letak transistor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kompresi deskripsi dari tingkat gerbang ke RTL dapat diperkirakan oleh faktor granularitas G_ratio = N_gates / N_ops_RTL; modul datapath 32-bit biasanya memiliki N_gates ~ 10^3–10^4 gerbang per puluhan baris operasi transfer register.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operasi RTL 'R3 <= R1 + R2' pada lebar 32-bit mewakili satu transfer terikat siklus (1 baris RTL), yang pada tingkat gerbang terealisasi menjadi ripple-carry atau carry-lookahead adder sekitar 280–450 gerbang logika dan di tingkat fisik menjadi ratusan hingga ribuan transistor CMOS. Latihan: Petakan sebuah filter FIR 4-tap dari deskripsi persamaan beda (perilaku) ke diagram blok register-adder-multiplier (RTL).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma sintesis logika (Buku 05) maupun tata letak GDSII (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani aljabar gerbang kombinasional (Buku 01) dengan penjadwalan operasi RTL pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis deskripsi perilaku murni dengan loop tanpa batas iterasi tetap atau ketergantungan waktu tak-terjadwal sambil berharap alat sintesis menghasilkan RTL efisien.</p>

  </details>

  <details>
  <summary><h3>D. Siklus Perancangan RTL: Dari Spesifikasi Fungsional ke Deskripsi Dapat-Disintesis</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan tahapan kerja insinyur desain RTL mulai dari spesifikasi antarmuka hingga kode RTL lolos linting dan simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur kerja desain RTL yang sistematis mencakup spesifikasi port, diagram waktu, pengkodean, linting, dan verifikasi fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan kontrak antarmuka: arah port, lebar bit, polaritas reset, dan protokol jabat tangan.</li>
    <li>Penyusunan diagram waktu (timing diagram) sebelum menulis baris kode RTL pertama.</li>
    <li>Peran RTL linting dalam mendeteksi inferensi latch, lebar bit tak cocok, dan domain clock tercampur.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 1 &amp; Bab 4; Dally &amp; Harting (2012), Bab 1 (§1.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RTL sign-off pra-sintesis adalah kondisi ketika model RTL telah lolos pemeriksaan aturan struktural (linting), simulasi fungsional siklus-akurat, dan cakupan transisi FSM tanpa menghasilkan peringatan kritis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Metrik cakupan verifikasi RTL dasar meliputi Statement Coverage C_stmt = N_exec / N_total * 100% dan FSM Transition Coverage C_trans = T_hit / T_valid * 100% (target pra-sintesis = 100% untuk transisi terdefinisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pengendali SPI memiliki 6 state dan 14 transisi valid. Jika simulasi awal hanya menguji mode CPOL=0 dan menyentuh 10 transisi, maka C_trans = 10/14 = 71,4%, yang menandakan 4 transisi mode CPOL=1 belum pernah dieksekusi sebelum sintesis. Latihan: Buat diagram waktu 6 siklus untuk protokol request-grant 2-siklus pada antarmuka master-slave.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi verifikasi UVM atau formal model checking secara mendalam (di luar cakupan Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur dalam subbab ini diterapkan langsung pada Bab 18 untuk praktik pengkodean RTL siap-sintesis.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis kode RTL tanpa diagram waktu acuan sehingga terjadi perbedaan interpretasi off-by-one cycle antara pengirim dan penerima.</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi Sistem Sekuensial: Kombinasional, Pipeline Tanpa Umpan Balik, dan Mesin Keadaan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tiga kelas topologi RTL berdasarkan keberadaan register dan jalur umpan balik (feedback).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan topologi rangkaian RTL ke dalam jalur kombinasional, pipeline feedforward, atau mesin keadaan berumpan-balik serta konsekuensi optimasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur kombinasional murni: keluaran hanya fungsi masukan saat ini.</li>
    <li>Pipeline feedforward: memiliki register antar-tingkat tanpa lintasan balik dari register hilir ke register hulu.</li>
    <li>Mesin keadaan (feedback sequential): keluaran register kembali menjadi masukan logika next-state.</li>
    <li>Rujukan utama: Leiserson &amp; Saxe (1991), §1–§2; Gajski (1997), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi feedforward adalah graf rangkaian berarah asiklik (DAG) pada tingkat blok di mana setiap lintasan dari masukan ke keluaran hanya melintasi register searah tanpa membentuk siklus tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada topologi feedforward berjarak pipa K tahap, penambahan register baru selalu dapat menurunkan periode clock hingga t_stage,min; sebaliknya, pada topologi berumpan-balik dengan siklus C berisi L_C register dan tunda kombinasional total D_C, batas bawah periode clock terikat oleh iteration bound T_inf = max_C (D_C / L_C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah akumulator memiliki loop 1 adder (tunda 3,2 ns) dan 1 register (t_c-q + t_su = 0,4 ns). Karena L_C = 1, iteration bound T_inf = (3,2 + 0,4) / 1 = 3,6 ns (f_max <= 277,8 MHz) dan tidak dapat dipercepat hanya dengan menambah register di dalam loop tanpa mengubah algoritma (misalnya look-ahead). Latihan: Identifikasi apakah blok CRC-16 serial termasuk feedforward atau feedback dan hitung L_C minimumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis algoritma retiming rinci dan C-slow dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori graf rangkaian di Bab 1 dengan teknik pipelining (Bab 12) dan retiming (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyisipkan register pipa tambahan secara naif di dalam loop umpan balik tanpa menyadari hal itu mengubah fungsi siklus-per-siklus (state latency) sistem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Elemen Penyimpan Dasar: Latch, Flip-Flop, dan Parameter Timing Register</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah perilaku tingkat blok logika dari latch dan flip-flop serta seluruh parameter timing yang menentukan keandalan penyimpanan data sinkron.</p>

  <details>
  <summary><h3>A. D-Latch Peka Level (Transparency Window) dan Risiko Race-Through</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis cara kerja D-latch yang meneruskan masukan ke keluaran selama sinyal enable/clock berada pada level aktif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan jendela transparansi D-latch, memprediksi efek glitch masukan saat latch terbuka, dan mengidentifikasi risiko race-through.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip level-sensitive: keluaran Q mengikuti D saat CLK = 1 (aktif tinggi) dan menahan nilai saat CLK = 0.</li>
    <li>Jendela transparansi (transparency window) dan propagasi glitch kombinasional ke hilir.</li>
    <li>Kegagalan race-through ketika dua latch dengan fase clock yang sama dihubungkan berurutan.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.2.2–§3.2.3); Weste &amp; Harris (2011), Bab 10 (§10.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D-latch adalah elemen penyimpan peka-level (level-sensitive) yang bersifat transparan (Q = D) selama sinyal kendali G berada pada level aktif dan bersifat opak (menahan nilai terakhir) saat G tidak aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Agar tidak terjadi race-through antar-latch berfase sama dengan lebar pulsa clock t_pw, disyaratkan tunda jalur terpendek t_pd,min > t_pw + t_h - t_d-q; pada desain berbasis latch dua-fase non-overlapping, dua latch dikendalikan oleh fase phi_1 dan phi_2 dengan jeda non-overlap t_nov > 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua D-latch dihubungkan seri dan keduanya memakai sinyal clock aktif tinggi dengan lebar pulsa t_pw = 2,0 ns. Jika tunda D-ke-Q latch pertama adalah 0,15 ns dan logika antar-latch hanya 0,25 ns, maka sinyal baru tiba di latch kedua pada t = 0,40 ns < 2,0 ns dan langsung menembus latch kedua (race-through!). Solusinya adalah memakai clock dua-fase atau mengubah ke D-flip-flop. Latihan: Gambar bentuk gelombang Q1 dan Q2 untuk pasangan D-latch dengan fase berlawanan (phi dan phi_bar).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skematik transistor pass-gate penyusun D-latch (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan mengapa inferensi latch tak disengaja berbahaya di RTL (Bab 18) sekaligus menjadi dasar time borrowing pada Bab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira D-latch hanya menangkap data pada tepi naik seperti flip-flop sehingga membiarkan glitch pada D lolos ke keluaran Q selama fase aktif.</p>

  </details>

  <details>
  <summary><h3>B. D-Flip-Flop Pemicu Tepi (Master-Slave Edge-Triggered) dan Mekanisme Penangkapan Data</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan konstruksi D-flip-flop dari pasangan master-slave latch berfase berlawanan agar hanya peka terhadap tepi clock.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri transfer data dari latch master ke latch slave pada tepi naik clock dan menjelaskan sifat opak di luar tepi clock.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur master-slave: master aktif saat CLK = 0, slave aktif saat CLK = 1 (positive-edge triggered).</li>
    <li>Isolasi masukan D terhadap keluaran Q sepanjang periode clock selain jendela apertur di sekitar tepi.</li>
    <li>Perbandingan D-FF pemicu tepi naik (posedge) vs tepi turun (negedge) dalam sistem setengah-siklus.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 14 (§14.2); Rabaey et al. (2003), Bab 7 (§7.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D-flip-flop pemicu tepi positif (positive-edge-triggered D-FF) adalah elemen penyimpan yang mengambil sampel masukan D secara eksklusif pada transisi clock 0 -> 1 dan mempertahankan nilai tersebut pada Q hingga tepi naik berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda clock-ke-Q flip-flop master-slave dibentuk oleh tunda penutupan master dan propagasi melalui latch slave: t_c-q = t_inv,clk + t_pd,slave, sementara waktu setup minimalnya setara dengan tunda internal latch master t_su ~ t_pd,master.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D-FF master-slave dengan tunda propagasi inverter clock 40 ps, tunda latch master 110 ps, dan tunda D-ke-Q latch slave 130 ps, diperoleh estimasi t_su ~ 110 ps dan t_c-q ~ 40 + 130 = 170 ps. Jika D berubah 30 ps sebelum tepi naik clock (melanggar t_su), latch master belum stabil sehingga slave menangkap nilai lama atau kondisi metastabil. Latihan: Tentukan nilai Q pada 5 tepi naik clock berturut-turut untuk masukan D yang berubah tepat pada tepi turun dan 0,5 ns sebelum tepi naik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganalisis variasi topologi sense-amplifier flip-flop atau pulsed-latch tingkat transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi elemen penyimpan standar untuk seluruh register state FSM (Bab 4–7) dan pipeline (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kedua tepi clock (posedge dan negedge) pada jalur data tanpa memperhitungkan duty-cycle distortion yang dapat memangkas waktu paruh siklus di bawah T_clk/2.</p>

  </details>

  <details>
  <summary><h3>C. Parameter Timing Register: Setup Time, Hold Time, Clock-to-Q, dan Jendela Apertur</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan parameter timing vendor standar pada sel flip-flop dan maknanya dalam model siklus-akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca lembar data timing flip-flop (t_su, t_h, t_c-q, t_cd,c-q) dan memetakan jendela apertur stabilitas data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setup time (t_su): waktu minimum data D harus stabil sebelum tepi aktif clock.</li>
    <li>Hold time (t_h): waktu minimum data D harus tetap stabil setelah tepi aktif clock.</li>
    <li>Propagation delay (t_c-q) vs contamination delay (t_cd,c-q) dari clock ke keluaran Q.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.5.1); Weste &amp; Harris (2011), Bab 10 (§10.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela apertur (aperture window) flip-flop adalah selang waktu [t_edge - t_su, t_edge + t_h] di sekitar tepi aktif clock dengan lebar total t_a = t_su + t_h di mana sinyal masukan D dilarang berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar jendela apertur t_a = t_su + t_h; perubahan D di dalam interval [t_clk - t_su, t_clk + t_h] memicu probabilitas kegagalan metastabilitas atau nilai Q yang tak terdefinisi, sedangkan Q mulai berubah paling cepat pada t_clk + t_cd,c-q dan dijamin stabil paling lambat pada t_clk + t_c-q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah library sel standar menetapkan D-FF memiliki t_su = 85 ps, t_h = 35 ps, t_cd,c-q = 65 ps, dan t_c-q = 140 ps. Lebar jendela apertur adalah t_a = 85 + 35 = 120 ps. Jika tepi aktif clock tiba pada t = 5,000 ns, data D wajib stabil paling lambat pada t = 4,915 ns dan baru boleh berubah kembali paling cepat pada t = 5,035 ns. Latihan: Jika suatu jalur tanpa logika kombinasional menghubungkan Q dari FF1 langsung ke D dari FF2 pada clock ideal (skew = 0), periksa apakah t_cd,c-q >= t_h terpenuhi pada contoh di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi tabel NLDM/CCS dua-dimensi bergantung slew masukan dan beban kapasitif (Buku 02 &amp; Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Keempat parameter ini merupakan variabel langsung dalam persamaan setup dan hold pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai t_c-q maksimum saat memeriksa hold time, padahal pemeriksaan hold wajib memakai nilai tercepat (t_cd,c-q).</p>

  </details>

  <details>
  <summary><h3>D. Register dengan Sinyal Enable dan Reset Sinkron versus Asinkron Dasar</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan implementasi register ber-enable (mux feedback vs gated clock) serta perilaku reset sinkron dan asinkron pada satu domain clock.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih struktur register dengan enable dan membedakan perilaku reset sinkron versus asinkron beserta syarat timing recovery/removal-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enable berbasis multiplexer 2:1 (Q_next = EN ? D : Q) dibandingkan dengan clock gating dasar.</li>
    <li>Reset sinkron: reset hanya berlaku saat tepi clock aktif (seperti sinyal data prioritas tertinggi).</li>
    <li>Reset asinkron: reset segera memaksa Q ke nilai awal tanpa menunggu clock, serta syarat reset recovery &amp; removal.</li>
    <li>Rujukan utama: Cummings, Mills, &amp; Golson (2003), §1–§5; Harris &amp; Harris (2021), Bab 3 (§3.2.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reset recovery time (t_rec) adalah waktu minimum pelepasan sinyal reset asinkron sebelum tepi aktif clock berikutnya, sedangkan reset removal time (t_rem) adalah waktu minimum sinyal reset harus bertahan setelah tepi clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Implementasi register N-bit dengan enable berbasis mux membutuhkan N buah mux 2:1 di depan N buah D-FF (penambahan tunda ~1 tingkat mux t_mux pada jalur D); pada reset sinkron, sinyal reset menambah 1 tingkat gerbang AND/MUX pada jalur data yang masuk ke perhitungan setup T_clk >= t_c-q + t_comb + t_rst_gate + t_su.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah register 32-bit memerlukan reset dan enable. Jika memakai mux-enable (t_mux = 60 ps) dan reset sinkron (t_rst = 45 ps), maka jalur data bertambah 105 ps dibanding D-FF polos, tetapi tetap bebas dari glitch pada jalur clock dan tidak memerlukan reset synchronizer khusus bila berasal dari domain clock yang sama. Sebaliknya, jika memakai reset asinkron dengan t_rec = 90 ps pada T_clk = 2 ns, sinyal reset wajib dideassert paling lambat 90 ps sebelum tepi clock. Latihan: Tentukan nilai keluaran Q saat rst_n = 0 sementara clock mati (terhenti) untuk kasus reset sinkron vs reset asinkron.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur reset synchronizer multi-FF dan distribusi reset tingkat chip dibahas rinci di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pola inisialisasi state awal s_0 pada seluruh FSM (Bab 4–7) dan FIFO (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sinyal reset eksternal yang tidak tersinkronisasi langsung ke reset asinkron FSM besar sehingga sebagian flip-flop keluar dari reset pada siklus berbeda (partial reset failure).</p>

  </details>

  <details>
  <summary><h3>E. Register File Multi-Bit, Shift Register, dan Counter Sinkron</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan blok penyimpan majemuk yang dibangun dari susunan D-FF sebagai fondasi datapath dan pewaktuan RTL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan organisasi dan kompleksitas gerbang dari register paralel, shift register (SISO/SIPO/PISO), dan counter sinkron biner/Gray.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Register paralel N-bit dengan load enable bersama.</li>
    <li>Shift register seri-paralel (SISO, SIPO, PISO) sebagai konverter antarmuka dan delay line.</li>
    <li>Counter sinkron biner, up/down counter dengan terminal count, serta ring/Johnson counter.</li>
    <li>Rujukan utama: Vahid (2010), Bab 4 (§4.1–§4.4); Dally &amp; Harting (2012), Bab 16 (§16.1–§16.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Register file kecil berbasis flip-flop adalah larik M entri register berlebar W bit dengan dekoder alamat tulis dan multiplexer pembacaan asinkron atau sinkron untuk akses cepat 1-siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah register file berbasis D-FF berkapasitas M kata x W bit dengan P port baca membutuhkan M * W flip-flop, satu dekoder alamat tulis 1-dari-M, dan P buah multiplexer M:1 selebar W bit (kompleksitas tumbuh O(M * W * P)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Register file 16 entri x 32-bit dengan 2 port baca dan 1 port tulis (seperti pada prosesor RISC sederhana) memerlukan 16 * 32 = 512 D-FF, satu dekoder tulis 4-ke-16, dan 2 * 32 = 64 buah mux 16:1. Pada shift register PISO 8-bit dengan mux 2:1 di depan tiap D-FF (pemilih shift/load), pengiriman 1 byte paralel secara seri memakan waktu 1 siklus load + 8 siklus geser = 9 siklus. Latihan: Hitung jumlah D-FF dan panjang urutan keadaan unik dari Johnson counter 5-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sel SRAM 6T atau memori BRAM fisik (Buku 02 &amp; Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penyimpan utama saat merancang datapath pada Bab 9 dan circular buffer FIFO pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ripple counter asinkron (keluaran Q satu FF menjadi clock FF berikutnya) di dalam desain RTL sinkron, yang merusak analisis timing dan menciptakan glitch pada dekoder nilai hitungan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hukum Dasar Rangkaian Sekuensial Sinkron dan Anggaran Waktu (Timing Budget)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan pertidaksamaan setup, hold, clock skew, jitter, serta time borrowing untuk menjamin rangkaian RTL beroperasi tanpa pelanggaran waktu.</p>

  <details>
  <summary><h3>A. Analisis Jalur Kritis (Setup Time Constraint) dan Penentuan Frekuensi Maksimum</h3></summary>

  <p><strong>Catatan:</strong> Menghitung periode clock minimum T_clk,min dan frekuensi operasi maksimum f_max dari jalur data terpanjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan ketaksamaan setup time jalur register-ke-register dan menghitung setup slack serta f_max rangkaian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan syarat setup dari peluncuran data di FF1 hingga penangkapan di FF2 pada tepi clock berikutnya.</li>
    <li>Definisi setup slack (Slack_setup = Waktu Dibutuhkan - Waktu Tiba Data).</li>
    <li>Identifikasi jalur kritis (critical path) dan strategi pemecahan jalur di tingkat RTL.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.5.2); Weste &amp; Harris (2011), Bab 10 (§10.1.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setup slack adalah selisih antara waktu data wajib stabil sebelum tepi penangkap (Required Time) dan waktu aktual data tiba di pin D register penangkap (Arrival Time); desain lolos setup jika Setup Slack >= 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketaksamaan setup (tanpa skew/jitter): T_clk >= t_c-q,max + t_pd,comb + t_su, sehingga frekuensi maksimum f_max = 1 / (t_c-q,max + t_pd,comb + t_su) dan Setup Slack = T_clk - (t_c-q,max + t_pd,comb + t_su).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur RTL memiliki t_c-q,max = 180 ps, tunda adder + mux t_pd,comb = 1.650 ps, dan t_su = 90 ps. Periode clock minimum adalah T_clk,min = 180 + 1.650 + 90 = 1.920 ps = 1,92 ns, sehingga f_max = 1 / 1,92 ns = 520,8 MHz. Jika target sistem adalah 500 MHz (T_clk = 2,00 ns), setup slack-nya adalah 2.000 - 1.920 = +80 ps (lulus). Latihan: Jika sebuah multiplier tambahan menambah 700 ps pada jalur tersebut, berapa persentase penurunan f_max yang terjadi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan delay kawat RC pasca-routing atau multi-corner timing di PrimeTime (Buku 06 &amp; Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran keberhasilan langsung dari teknik pipelining (Bab 12) dan retiming (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan f_max hanya ditentukan oleh tunda logika kombinasional sambil melupakan t_c-q register peluncur dan t_su register penangkap.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Jalur Tercepat (Hold Time Constraint) dan Kegagalan Shoot-Through</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bahwa data baru dari tepi clock saat ini tidak menimpa data lama yang sedang ditangkap oleh register hilir pada tepi yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan ketaksamaan hold time menggunakan contamination delay dan merancang perbaikan pelanggaran hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fundamental setup (bergantung pada T_clk) vs hold (independen terhadap T_clk).</li>
    <li>Pemakaian t_cd,c-q dan t_cd,comb (jalur terpendek) dalam pemeriksaan hold.</li>
    <li>Dampak fatal pelanggaran hold: tidak dapat diperbaiki dengan menurunkan frekuensi clock!</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.5.3); Dally &amp; Harting (2012), Bab 14 (§14.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran hold (hold violation) terjadi ketika data baru yang diluncurkan oleh tepi clock t = 0 tiba di masukan D register penangkap lebih cepat daripada berakhirnya waktu hold t_h dari tepi clock yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketaksamaan hold (pada clock ideal tanpa skew): t_cd,c-q + t_cd,comb >= t_h, dengan Hold Slack = (t_cd,c-q + t_cd,comb) - t_h. Pelanggaran hold (Hold Slack < 0) menuntut penyisipan buffer tunda pada jalur data atau pengurangan skew.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua shift register terhubung langsung (t_cd,comb = 0 ps) menggunakan FF dengan t_cd,c-q = 55 ps dan t_h = 40 ps. Pada kondisi ideal (skew = 0), Hold Slack = 55 + 0 - 40 = +15 ps (aman). Namun bila clock tiba di FF2 lebih lambat 30 ps dibanding FF1 (skew = +30 ps), syarat menjadi 55 >= 40 + 30 = 70 ps sehingga Hold Slack = -15 ps (gagal!). Memperlambat f_clk dari 500 MHz ke 10 MHz tidak akan memperbaiki kegagalan ini. Latihan: Hitung tunda buffer minimum yang harus ditambahkan pada jalur di atas agar Hold Slack >= +20 ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyisipan buffer hold secara otomatis pada clock tree synthesis dibahas di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bahaya clock gating berbasis gerbang di RTL yang menciptakan skew besar dan memicu pelanggaran hold.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengatasi rangkaian yang gagal fungsi akibat hold violation di lab dengan cara menurunkan frekuensi osilator clock.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Clock Skew dan Clock Jitter pada Margin Setup dan Hold</h3></summary>

  <p><strong>Catatan:</strong> Memasukkan efek ketidakidealannya distribusi clock spasial (skew) dan temporal (jitter) ke dalam anggaran waktu sinkron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan positive/negative clock skew serta cycle-to-cycle jitter dan memasukkannya ke persamaan setup/hold secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi clock skew: t_skew = t_clk,capture - t_clk,launch (positif membantu setup, memperburuk hold; negatif berlaku sebaliknya).</li>
    <li>Definisi clock jitter (t_jitter): variasi acak tepi clock dari siklus ke siklus yang selalu memperburuk setup.</li>
    <li>Kombinasi skenario terburuk (worst-case corner) pada anggaran waktu RTL.</li>
    <li>Rujukan utama: Rabaey et al. (2003), Bab 10 (§10.2–§10.3); Weste &amp; Harris (2011), Bab 10 (§10.1.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clock skew adalah perbedaan waktu kedatangan tepi clock yang sama secara spasial di dua register berbeda (t_skew = t_capture - t_launch), sedangkan clock jitter adalah deviasi waktu tepi clock secara temporal dari posisi periodik idealnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan ketidakpastian clock, syarat setup menjadi T_clk >= t_c-q,max + t_pd,comb + t_su - t_skew + t_jitter (untuk worst-case skew arah berlawanan gunakan -|t_skew|), dan syarat hold menjadi t_cd,c-q + t_cd,comb >= t_h + t_skew (dengan catatan jitter acak antar-tepi yang sama pada jalur sekejap bernilai 0 jika berasal dari sumber sama, atau dihitung jika ada uncertainty).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur antar-blok memiliki t_c-q,max = 150 ps, t_pd,comb = 1.400 ps, t_su = 80 ps, t_cd,c-q = 60 ps, t_cd,comb = 120 ps, dan t_h = 45 ps. Jika spesifikasi sistem mengizinkan skew hingga +/-100 ps dan jitter siklus-ke-siklus 60 ps: pada setup worst-case (t_skew = -100 ps), T_clk,min = 150 + 1.400 + 80 - (-100) + 60 = 1.790 ps (f_max = 558,7 MHz). Pada hold worst-case (t_skew = +100 ps), data tercepat tiba di 60 + 120 = 180 ps, sedangkan kebutuhan hold = 45 + 100 = 145 ps, menyisakan Hold Slack = +35 ps. Latihan: Tentukan batas maksimum t_skew positif yang masih dapat ditoleransi tanpa melanggar hold.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis On-Chip Variation (OCV/AOCV/POCV) dalam skrip SDC/PrimeTime (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan perlunya menyisihkan margin 10–15% T_clk saat merancang anggaran waktu blok RTL di Subbab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan clock jitter ke sisi yang menguntungkan pada persamaan setup atau menggunakan tanda yang sama untuk t_skew pada setup dan hold secara bersamaan tanpa memeriksa arah peluncur-penangkap.</p>

  </details>

  <details>
  <summary><h3>D. Teknik Time Borrowing pada Desain Berbasis Latch Dua-Fase</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana desain berbasis latch transparan memungkinkan tahap cepat meminjam waktu dari tahap lambat tanpa menurunkan f_clk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas maksimum waktu pinjaman (maximum borrowable time) dan membandingkan kelenturan timing latch vs flip-flop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan hard edge (flip-flop) vs soft edge (latch transparan).</li>
    <li>Mekanisme peminjaman waktu antar-setengah siklus pada sistem dua-fase phi_1 dan phi_2.</li>
    <li>Batas waktu pinjaman maksimum agar tidak melanggar penutupan fase latch berikutnya.</li>
    <li>Rujukan utama: Weste &amp; Harris (2011), Bab 10 (§10.2.3); Harris &amp; Harris (2021), Bab 3 (§3.5.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Time borrowing (cycle stealing) adalah fenomena pada rangkaian berbasis latch di mana logika kombinasional di satu tahap melampaui batas setengah periode clock dengan memanfaatkan sisa waktu dari jendela transparansi latch berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem dua-fase dengan periode T_clk, lebar pulsa aktif t_pw, jeda non-overlap t_nov, dan setup latch t_su, waktu maksimum yang boleh dipinjam oleh satu tahap adalah t_borrow,max = t_pw - t_su - t_skew, sedangkan total tunda dua tahap berurutan tetap terikat T_clk >= t_pd1 + t_pd2 + 2*t_d-q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pipeline berbasis latch dua-fase berjalan pada T_clk = 2,0 ns (f_clk = 500 MHz) dengan lebar fase aktif masing-masing t_pw = 0,90 ns (t_nov = 0,10 ns), t_d-q = 0,10 ns, t_su = 0,06 ns, dan skew = 0. Tahap 1 memiliki logika lambat t_pd1 = 1,25 ns (melampaui setengah siklus 1,0 ns!) dan Tahap 2 memiliki logika cepat t_pd2 = 0,45 ns. Batas pinjam maksimum adalah t_borrow,max = 0,90 - 0,06 = 0,84 ns. Karena Tahap 1 hanya meminjam 1,25 + 0,10 - 1,00 = 0,35 ns <= 0,84 ns, dan total 1,25 + 0,45 + 0,20 = 1,90 ns <= 2,00 ns, sistem tetap berjalan di 500 MHz! Latihan: Jika digunakan D-FF biasa, berapa f_max rangkaian tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan rangkaian clock generator non-overlapping pada tingkat transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kasus pengecualian di mana latch dipakai secara sengaja dalam prosesor berkinerja tinggi, berbeda dari larangan latch tak-disengaja di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Meminjam waktu terus-menerus di setiap tahap siklus tertutup (loop) hingga melampaui total T_clk, karena time borrowing hanya menggeser batas antar-tahap, bukan menciptakan waktu tambahan dalam satu loop tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Anggaran Waktu Antar-Blok RTL dan Strategi Penyisipan Register Batas</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan praktik pembagian anggaran tunda (input delay, internal logic, output delay) saat beberapa modul RTL diintegrasikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalokasikan anggaran waktu antar-modul RTL dan memutuskan kapan keluaran/masukan modul wajib diregister (registered I/O).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah jalur kombinasional lintas-batas modul (feedthrough combinational path) yang sulit diprediksi.</li>
    <li>Aturan desain 'register all outputs' untuk mengisolasi anggaran timing tiap modul.</li>
    <li>Pembagian anggaran waktu masukan-ke-register (t_in) dan register-ke-keluaran (t_out) dalam integrasi SoC.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 4; Dally &amp; Harting (2012), Bab 14 (§14.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran waktu antarmuka modul adalah pembagian periode clock T_clk menjadi fraksi waktu eksternal sebelum masukan register (T_in_ext) dan fraksi internal dari tepi clock hingga keluaran register atau port modul (T_out_int).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua modul berurutan A -> B tanpa register pada port keluaran A, total jalur lintas modul memenuhi T_clk >= t_c-q + t_comb_A_out + t_wire + t_comb_B_in + t_su + t_uncert; dengan mendaftarkan seluruh keluaran A (t_comb_A_out = 0), seluruh T_clk - t_c-q - t_su - t_uncert tersedia utuh bagi logika penerima di B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah subsistem DMA dan kontroler memori berbagi target T_clk = 4,0 ns (250 MHz) dengan t_c-q + t_su + uncertainty = 0,6 ns (sisa waktu logika = 3,4 ns). Tanpa aturan register keluaran, tim DMA menghabiskan 2,2 ns di sisi keluaran sementara tim memori mengasumsikan punya 2,5 ns di sisi masukan, sehingga integrasi gagal sebesar 2,2 + 2,5 - 3,4 = 1,3 ns! Dengan mewajibkan registered outputs pada batas modul, DMA memakan 0 ns tunda kombinasional di luar FF dan tim memori memiliki 3,4 ns penuh (dikurangi tunda kawat interkoneksi). Latihan: Buat tabel alokasi anggaran waktu 40%/60% untuk antarmuka tak-terdaftar pada T_clk = 5 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan perintah set_input_delay/set_output_delay di berkas SDC (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar aturan skid buffer untuk memutus jalur balik `ready` di Bab 14 serta aturan modularitas RTL di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain modul RTL dengan jalur kombinasional langsung dari port masukan ke port keluaran (comb-through), yang berpotensi membentuk combinational loop saat dihubungkan dengan modul lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teori Finite State Machine (FSM): Model Mealy, Moore, dan Medvedev</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pemahaman formal mengenai model matematis mesin keadaan berhingga serta perbedaan struktur, respons waktu, dan stabilitas keluaran tiap tipe FSM.</p>

  <details>
  <summary><h3>A. Definisi Formal 6-Tupel FSM, Graf Transisi Keadaan, dan Tabel Transisi</h3></summary>

  <p><strong>Catatan:</strong> Memformalkan FSM sebagai model matematika deterministik berhingga dan cara merepresentasikannya dalam graf maupun tabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan model 6-tupel FSM dari suatu sistem sekuensial serta menerjemahkannya secara konsisten antara State Transition Graph (STG) dan tabel transisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen 6-tupel FSM deterministik: M = (S, I, O, delta, lambda, s_0).</li>
    <li>Fungsi transisi keadaan delta: S x I -> S dan fungsi keluaran lambda.</li>
    <li>Aturan kelengkapan (completeness) dan saling-eksklusif (mutual exclusion) pada cabang transisi setiap state.</li>
    <li>Rujukan utama: Mealy (1955), §1–§2; Moore (1956), pp. 129–135; Gajski (1997), Bab 7 (§7.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Finite State Machine (FSM) deterministik adalah model komputasi berhingga yang didefinisikan oleh 6-tupel M = (S, I, O, delta, lambda, s_0), di mana S himpunan berhingga state, I alfabet masukan, O alfabet keluaran, delta fungsi transisi, lambda fungsi keluaran, dan s_0 elemen S sebagai state awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mesin dengan |S| state dan |I| = 2^m kombinasi masukan, tabel transisi penuh memiliki tepat |S| * 2^m baris; agar deterministik, pada setiap state s in S, himpunan kondisi transisi {c_1, c_2, ..., c_k} wajib memenuhi sum(c_j) = 1 (lengkap) dan c_i AND c_j = 0 untuk i != j (saling eksklusif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pengendali pintu otomatis memiliki S = {TUTUP, BUKA_PENUH, MEMBUKA}, masukan 2-bit I = (sensor, batas) -> 4 kombinasi, dan keluaran motor = {DIAM, MAJU, MUNDUR}. Tabel transisi penuh memiliki 3 * 4 = 12 baris. Pada state MEMBUKA, jika cabang ke BUKA_PENUH memakai kondisi 'batas == 1' dan cabang ke MEMBUKA memakai 'sensor == 1', maka kombinasi (sensor=1, batas=1) bersifat ambigu (melanggar mutual exclusion!). Perbaikannya adalah menetapkan prioritas 'batas == 1' dan '!batas &amp;&amp; sensor'. Latihan: Tuliskan 6-tupel lengkap untuk detektor paritas genap 1-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mesin non-deterministik (NFA) atau automata tak-berhingga seperti mesin Turing.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi notasi formal yang dipakai sepanjang Bab 5–8 untuk minimisasi, pengkodean, dan dekomposisi FSM.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat dua panah transisi keluar dari satu state pada STG dengan kondisi yang dapat bernilai benar secara bersamaan, sehingga perilaku RTL bergantung pada urutan evaluasi if-else.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur Mesin Moore: Keluaran Terdaftar Keadaan dan Stabilitas Bebas-Glitch</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan struktur blok mesin Moore di mana fungsi keluaran hanya bergantung pada state sekarang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar diagram blok mesin Moore, menentukan fungsi lambda: S -> O, dan menjelaskan keunggulan isolasi glitch pada keluarannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi keluaran Moore lambda: S -> O (tidak ada jalur langsung dari masukan I ke keluaran O).</li>
    <li>Respons keluaran terhadap perubahan masukan: selalu bergeser minimal 1 siklus clock penuh.</li>
    <li>Karakteristik timing: keluaran hanya berubah setelah tepi clock (t_c-q + t_comb_out).</li>
    <li>Rujukan utama: Moore (1956), pp. 131–137; Harris &amp; Harris (2021), Bab 3 (§3.4.1–§3.4.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin Moore adalah FSM di mana keluaran saat ini hanya merupakan fungsi dari state saat ini (O(t) = lambda(S(t))), sehingga perubahan masukan baru memengaruhi keluaran pada siklus clock berikutnya setelah state register diperbarui.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda jalur I/O pada mesin Moore tidak mengandung lintasan kombinasional langsung: T_input_to_reg >= t_comb_next + t_su dan T_reg_to_output = t_c-q + t_comb_lambda; jika keluaran dikodekan langsung dari bit state (Medvedev) atau di-register, t_comb_lambda = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mesin Moore pendeteksi pola '101' (tanpa tumpang tindih) membutuhkan 4 state: S0 (reset, Z=0), S1 ('1', Z=0), S2 ('10', Z=0), dan S3 ('101', Z=1). Saat masukan '1', '0', '1' tiba di tepi clock 1, 2, dan 3, keluaran Z baru naik menjadi 1 setelah tepi clock ke-3 (pada state S3) dan tetap stabil tanpa terpengaruh glitch jika masukan X bergetar di tengah siklus ke-3. Latihan: Gambarkan diagram waktu 5 siklus untuk X = 0,1,0,1,0 pada mesin Moore di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik penghilangan glitch pada dekoder keluaran Moore multi-bit dibahas di Bab 7.B.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan respons 1-siklus lebih cepat pada mesin Mealy di Subbab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan keluaran Moore yang tetap bergantung pada sinyal masukan di dalam blok logika keluaran (sehingga diam-diam mengubah mesin menjadi Mealy).</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur Mesin Mealy: Respons Satu Siklus Lebih Cepat dan Risiko Jalur Kombinasional I/O</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis struktur mesin Mealy di mana keluaran bergantung pada state saat ini sekaligus masukan saat ini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mesin Mealy dengan jumlah state lebih sedikit dibanding Moore serta menganalisis risiko jalur kombinasional masukan-ke-keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi keluaran Mealy lambda: S x I -> O (keluaran berada pada panah transisi, bukan di dalam lingkaran state).</li>
    <li>Keunggulan efisiensi: respons keluaran instan dalam siklus yang sama dan sering membutuhkan state lebih sedikit.</li>
    <li>Risiko: jalur kombinasional I -> O menyebarkan glitch masukan, memangkas margin timing eksternal, dan berpotensi membentuk combinational loop saat antar-Mealy saling terhubung.</li>
    <li>Rujukan utama: Mealy (1955), pp. 1045–1058; Dally &amp; Harting (2012), Bab 14 (§14.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin Mealy adalah FSM di mana nilai keluaran saat ini merupakan fungsi dari state saat ini dan nilai masukan saat ini (O(t) = lambda(S(t), I(t))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mesin Mealy, lintasan timing eksternal mencakup jalur kombinasional I -> O dengan total tunda T_comb_IO = t_ext_in + t_lambda(S,I) + t_ext_out; apabila dua mesin Mealy A dan B dihubungkan saling berumpan balik (O_A -> I_B dan O_B -> I_A), terbentuk loop kombinasional tak-terdaftar jika kedua fungsi lambda sama-sama bergantung pada masukan masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Detektor pola '101' versi Mealy hanya membutuhkan 3 state: S0 (awal), S1 ('1'), dan S2 ('10'); saat berada di S2 dan masukan X = 1 tiba sebelum tepi clock ke-3, keluaran Z langsung naik ke 1 pada siklus yang sama (1 siklus lebih awal dari Moore 4-state). Namun jika X mengalami glitch 0 -> 1 -> 0 sebelum tepi clock ke-3, Z ikut mengeluarkan pulsa glitch palsu! Latihan: Tunjukkan bagaimana dua FSM jabat-tangan Mealy (req bergantung ack, ack bergantung req) membentuk combinational loop dan osilasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi pendaftaran keluaran Mealy agar bebas glitch dibahas pada Subbab 4.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar aturan protokol AXI-Stream `valid/ready` di Bab 14 agar `valid` tidak bergantung secara kombinasional pada `ready`.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran Mealy langsung ke port keluaran modul atau ke sinyal kontrol write-enable memori yang peka glitch.</p>

  </details>

  <details>
  <summary><h3>D. Model Medvedev dan Registered Mealy sebagai Hibrida Optimal</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan dua arsitektur yang menggabungkan stabilitas keluaran terdaftar dengan efisiensi desain FSM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola Medvedev (output = bit state) dan Registered Mealy (lookahead output register) untuk menghilangkan glitch keluaran tanpa menambah latensi tak perlu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin Medvedev: kasus khusus Moore di mana fungsi keluaran adalah identitas (O = S), tanpa logika dekoder keluaran.</li>
    <li>Registered Mealy (Lookahead Output): menghitung nilai keluaran masa depan lambda(delta(S, I), I_next) atau mendaftarkan keluaran Mealy langsung ke D-FF.</li>
    <li>Perbandingan latensi, jumlah register, dan tunda clock-ke-output antara Moore, Mealy, Medvedev, dan Registered Mealy.</li>
    <li>Rujukan utama: Cummings (2000), §4–§6; Sutherland (2017), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Registered Mealy adalah arsitektur FSM di mana logika kombinasi Mealy menghitung sinyal keluaran sebelum tepi clock lalu menyimpannya ke dalam flip-flop keluaran (output register) sehingga port keluaran eksternal hanya berubah sinkron pada tepi clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mesin Medvedev, tunda dari clock ke keluaran mencapai nilai minimum teoretis T_c-o = t_c-q (t_comb_out = 0); pada Registered Mealy, T_c-o juga sama dengan t_c-q sementara jalur kritis dipindahkan ke sisi masukan sebelum register: T_clk >= t_c-q + t_next_or_out + t_su.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kontroler bus memerlukan sinyal `rd_en` dan `wr_en` yang bebas glitch dengan tunda keluaran di bawah 250 ps (T_clk = 2 ns, t_c-q = 140 ps). Bila memakai Moore dengan dekoder 2 tingkat (t_dec = 160 ps), T_c-o = 300 ps (gagal!). Dengan pola Medvedev (state bit 0 = `rd_en`, state bit 1 = `wr_en`), t_dec = 0 ps sehingga T_c-o = 140 ps (lolos dengan margin 110 ps!). Latihan: Ubah detektor '101' Mealy 3-state menjadi Registered Mealy dan bandingkan waktu naiknya Z dengan Moore 4-state.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi kode HDL 3-blok untuk Registered Mealy dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Pola output-encoded state pada Medvedev dilanjutkan pada Bab 6.E (Output-Coded State Assignment).</p>

  <h4>Kesalahan umum</h4>
  <p>Sekadar menaruh flip-flop di belakang keluaran Mealy tanpa memajukan kondisi transisi pada tabelnya, yang secara tak sengaja menunda seluruh keluaran sebesar 1 siklus clock.</p>

  </details>

  <details>
  <summary><h3>E. Ekuivalensi dan Konversi Formal Antara Mesin Mealy dan Mesin Moore</h3></summary>

  <p><strong>Catatan:</strong> Membahas prosedur algoritmik untuk mengonversi mesin Mealy ke mesin Moore melalui pemecahan state (state splitting) dan sebaliknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi mesin Mealy ke mesin Moore yang ekuivalen (bergeser 1 siklus) maupun mesin Moore ke mesin Mealy dengan jumlah state minimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ekuivalensi input-output dengan pergeseran latensi satu siklus.</li>
    <li>Konversi Moore -> Mealy: menggeser keluaran dari state tujuan s' ke setiap panah transisi menuju s'.</li>
    <li>Konversi Mealy -> Moore (State Splitting): memecah state s yang memiliki k keluaran berbeda menjadi k buah state Moore terpisah.</li>
    <li>Rujukan utama: Gajski (1997), Bab 7 (§7.1–§7.2); Harris &amp; Harris (2021), Bab 3 (§3.4.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>State splitting dalam konversi Mealy ke Moore adalah proses memecah setiap state Mealy s_i menjadi sebanyak m_i salinan state Moore terpisah apabila terdapat m_i nilai keluaran berbeda pada seluruh panah transisi yang masuk ke s_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mesin Mealy dengan |S| state dan |O| kemungkinan vektor keluaran berbeda yang masuk ke tiap state, jumlah state maksimum mesin Moore hasil konversi dibatasi oleh |S_Moore| <= sum_{i=1}^{|S|} m_i <= |S| * |O|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mesin Mealy 2-state (A dan B) memiliki keluaran Z pada panah masuk ke A berupa Z=0 (dari A) dan Z=1 (dari B), serta panah masuk ke B selalu Z=0. State A harus dipecah menjadi A0 (keluaran 0) dan A1 (keluaran 1), sedangkan B tetap satu state B0 (keluaran 0). Hasil konversi menjadi mesin Moore 3-state {A0, A1, B0}. Latihan: Konversikan mesin Moore 4-state dengan 2 nilai keluaran menjadi mesin Mealy lalu cek apakah ada state yang dapat digabung setelahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur minimisasi state lanjutan setelah konversi dibahas pada Bab 5.C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman hubungan struktural Mealy-Moore sebelum memasuki perancangan tabel keadaan pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memecah state Mealy berdasarkan variasi keluaran panah keluar (outgoing) alih-alih panah masuk (incoming), yang menghasilkan mesin Moore dengan fungsi keluaran yang salah.</p>

  </details>

  <details>
  <summary><h3>F. Timed FSM, Counter-Extended State, dan Penjaga Timeout (Timeout Guard)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perluasan model FSM murni dengan pencacah waktu (timer/counter) terpadu untuk menangani durasi siklus dan pencegahan hang pada protokol nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang FSM yang mampu memantau durasi tinggal pada suatu keadaan (state dwell time) menggunakan pencacah eksternal atau internal secara efisien tanpa meledakkan jumlah state, sekaligus melindungi mesin dari kebuntuan akibat respons periferal yang tidak kunjung datang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ledakan jumlah state (state explosion) jika waktu tunda N siklus direpresentasikan sebagai rantai N state diskret</li>
    <li>Arsitektur Counter-Extended FSM: memisahkan register keadaan kendali (state_q) dari register pencacah durasi (cnt_q)</li>
    <li>Sinyal kendali pencacah: cnt_clr saat memasuki state tunggu, cnt_en selama bertahan, dan predikat timeout (cnt_q == T_MAX - 1)</li>
    <li>Penentuan nilai ambang T_MAX berdasarkan frekuensi clock (f_clk) dan spesifikasi waktu protokol (T_wait = ceil(t_spec * f_clk))</li>
    <li>Mekanisme transisi pemulihan (timeout recovery) menuju state ERROR, RETRY, atau IDLE dengan keluaran flag kesalahan terregistrasi</li>
    <li>Rujukan utama: Vahid (2010), Bab 3 (§3.4); Harris &amp; Harris (2021), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Timed FSM (atau Counter-Extended FSM) adalah perluasan tuple FSM standar M = (S, I, O, delta, lambda, S_0) dengan menambahkan variabel pencacah bulat terbatas C dalam {0, 1, ..., N_max - 1} serta predikat pembanding c_hit = (cnt_q == K) sebagai masukan internal bagi fungsi transisi delta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah flip-flop state + counter: N_FF_ext = ceil(log2(|S|)) + ceil(log2(T_max)), dibandingkan N_FF_flat = ceil(log2(|S| + T_max - 1)) pada pengkodean biner atau |S| + T_max - 1 pada one-hot. Nilai muat/banding pencacah untuk tunda t_req pada periode clock T_clk: K = ceil(t_req / T_clk) - 1 (untuk pencacah naik dari 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pengendali jabat-tangan SPI menunggu sinyal ack paling lama 100 us pada f_clk = 50 MHz (T_clk = 20 ns), sehingga diperlukan K + 1 = 5.000 siklus. Daripada membuat 5.000 state WAIT_0..WAIT_4999, perancang memakai 1 state WAIT_ACK dan pencacah 13-bit (2^13 = 8.192 >= 5.000). Jika ack == 0 hingga cnt_q == 4999, FSM berpindah ke TIMEOUT_ERR dan menaikkan err_flag = 1. Latihan: Hitung lebar bit pencacah minimum dan nilai ambang K untuk batas tunggu 250 us pada f_clk = 80 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perancangan arsitektur RTL timer/counter terintegrasi FSM untuk protokol sinkron. Tidak membahas sintaksis blok always SystemVerilog secara mendalam (Buku 04) maupun kalibrasi timer analog/PLL (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep model Mealy/Moore pada Subbab 4.A-4.E dan menjadi jembatan konseptual menuju pemisahan kendali-dataproses penuh (FSMD) pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan off-by-one dalam membandingkan cnt_q == K (menghasilkan tunda K+1 atau K+2 siklus alih-alih K), lupa me-reset pencacah ketika keluar dini dari state WAIT sebelum timeout tercapai, serta memicu transisi timeout secara asinkron tanpa menyinkronkan sinyal eksternal terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Metodologi Perancangan FSM Klasik: Dari Spesifikasi ke Tabel Keadaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih langkah sistematis mengubah spesifikasi perilaku sistem nyata menjadi tabel keadaan minimal yang bebas deadlock dan siap dikodekan.</p>

  <details>
  <summary><h3>A. Ekstraksi State dari Spesifikasi Teks dan Detektor Urutan Bit</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi jumlah informasi historis minimum yang wajib diingat oleh state pada kasus detektor urutan tumpang-tindih dan tak tumpang-tindih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak himpunan state minimal dari spesifikasi sekuensial dan membedakan transisi balik untuk mode overlapping vs non-overlapping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip inti state sebagai rangkuman sejarah masukan masa lalu yang relevan bagi masa depan.</li>
    <li>Perancangan detektor pola bit (misalnya '1011' atau '1101') dalam mode overlapping dan non-overlapping.</li>
    <li>Penentuan panah kegagalan (fallback transition) menggunakan panjang akhiran terpanjang yang masih cocok dengan awalan pola.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.4.3); Vahid (2010), Bab 3 (§3.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode overlapping pada detektor urutan mengizinkan bit terakhir dari satu pola yang baru terdeteksi digunakan kembali sebagai bit awal pola berikutnya, sedangkan mode non-overlapping memaksa mesin kembali ke state awal setelah deteksi sukses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendeteksi pola biner sepanjang L bit, mesin Mealy memerlukan tepat L state (menyimpan awalan panjang 0 hingga L-1), sedangkan mesin Moore memerlukan L + 1 state (termasuk state terpisah saat pola panjang L tercapai).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Detektor pola '1011' model Moore membutuhkan 5 state: S0 (reset), S1 ('1'), S2 ('10'), S3 ('101'), S4 ('1011', Z=1). Pada S4 ('1011'), untuk mode overlapping jika bit berikutnya X=0 maka 5 bit terakhir adalah '10110' yang memiliki akhiran 2 bit '10' sehingga berpindah ke S2 ('10'), sedangkan jika X=1 maka '1' terakhir berlaku sebagai awalan menuju S1 ('1')! Pada mode non-overlapping, dari S4 dengan X=0 kembali ke S0 dan dengan X=1 ke S1 (jika langsung membaca pola baru) atau ke S0 (jika menunggu 1 siklus reset). Latihan: Buat tabel transisi Mealy 4-state untuk detektor '1101' mode overlapping.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencocokan string perangkat lunak (KMP) di memori utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan dasar ekstraksi state sebelum menangani protokol antarmuka pada Subbab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengembalikan semua panah gagal langsung ke S0 tanpa memeriksa apakah beberapa bit terakhir masih membentuk awalan pola yang sah (misalnya gagal di S3 '101' saat X=1 tetap menyisakan awalan '1' di S1, bukan S0).</p>

  </details>

  <details>
  <summary><h3>B. Perancangan FSM Pengendali Protokol dan Antarmuka</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan perancangan FSM pada sistem kontrol nyata seperti bus arbiter, pengendali lampu lalu lintas, dan penerima serial UART.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan protokol multi-sinyal dengan state tunggu, prioritas permintaan, dan pewaktuan siklus terstruktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arbiter 2-klien dan 4-klien (fixed priority vs round-robin berbasis pointer state).</li>
    <li>Pengendali antarmuka UART receiver (IDLE, START_BIT, DATA_BITS, STOP_BIT) dengan oversampling 16x.</li>
    <li>Pemisahan penghitung waktu (timer/counter) keluar dari FSM agar jumlah state tetap ringkas.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 14 (§14.3) &amp; Bab 22; Vahid (2010), Bab 3 (§3.3–§3.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arbiter round-robin adalah FSM pengendali sumber daya bersama yang memutar prioritas layanan antar-peminta setelah setiap pemberian izin (grant) agar tidak terjadi kelaparan (starvation) pada klien berprioritas rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada penerima UART dengan baud rate B dan clock sistem f_clk, rasio oversampling M (umumnya M = 16) memerlukan counter pembagi baud berbatas N_div = round(f_clk / (M * B)), sehingga sampling titik tengah bit data dilakukan setelah M/2 = 8 tick untuk start bit dan setiap M = 16 tick untuk 8 bit data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penerima UART 115.200 bps pada f_clk = 50 MHz dengan oversampling 16x memakai N_div = round(50.000.000 / (16 * 115.200)) = round(27,1267) = 27 (laju aktual 115.741 bps, galat 0,47% < batas toleransi ~2%). Jika timer 16-tick digabung ke dalam state FSM secara langsung untuk 10 bit frame, FSM akan meledak menjadi ~160 state; dengan memisahkan `tick_cnt` dan `bit_cnt` ke datapath, FSM kendali hanya memerlukan 4 state (IDLE, START, DATA, STOP). Latihan: Gambarkan STG arbiter round-robin 2-peminta (REQ0, REQ1) yang mempertahankan grant selama REQ masih aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan kode sintaksis modul UART lengkap dalam Verilog/VHDL (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh pemisahan counter dari FSM pada subbab ini menjadi motivasi langsung arsitektur FSMD pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu state terpisah untuk setiap siklus tunda (misal state WAIT_1 hingga WAIT_1000) alih-alih memakai counter eksternal.</p>

  </details>

  <details>
  <summary><h3>C. Minimisasi Jumlah State pada FSM Terdefinisi Penuh Menggunakan Tabel Implikasi dan Partisi</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi jumlah state redundan tanpa mengubah perilaku I/O dengan teknik partisi ekuivalensi (Hopcroft/Huffman) dan tabel implikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan seluruh pasangan state yang ekuivalen menggunakan metode partisi k-ekuivalen maupun tabel implikasi segitiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dua state ekuivalen: menghasilkan urutan keluaran identik untuk setiap urutan masukan berhingga.</li>
    <li>Metode partisi bertahap (P_0, P_1, ..., P_k) hingga konvergen (P_{k+1} = P_k).</li>
    <li>Metode tabel implikasi segitiga (implication chart) untuk melacak pasangan state tujuan yang bergantung.</li>
    <li>Rujukan utama: Gajski (1997), Bab 7 (§7.3); Kohavi &amp; Jha (2009) / Dally &amp; Harting (2012), Bab 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua state s_i dan s_j disebut k-ekuivalen jika untuk setiap urutan masukan sepanjang <= k, keduanya menghasilkan urutan keluaran yang sama; keduanya disebut ekuivalen penuh apabila hal ini berlaku untuk semua panjang k >= 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada FSM dengan N state, tabel implikasi memiliki N*(N-1)/2 sel pasangan. Algoritma partisi konvergen dalam paling banyak N - 1 iterasi, dan setiap kelas ekuivalensi dalam partisi akhir P_final direduksi menjadi tepat 1 state representatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM Moore 6-state {A, B, C, D, E, F} memiliki keluaran Z=0 untuk {A, B, C, E} dan Z=1 untuk {D, F}, dengan fungsi transisi penuh (X=0 / X=1): A->(B, A), B->(C, A), C->(B, A), D->(D, A), E->(F, E), F->(D, B). Partisi keluaran awal adalah P_0 = {A, B, C, E}{D, F}. Pada X=0, A->B, B->C, C->B (tetap di blok {A,B,C,E}), sedangkan E->F (masuk ke blok {D,F}), sehingga E terpisah menjadi P_1 = {A, B, C}{E}{D, F}. Pada tahap berikutnya untuk P_1: pada X=0, D->D dan F->D (keduanya di blok {D,F}); pada X=1, D->A dan F->B (keduanya di blok {A,B,C}), sementara A, B, C selalu kembali ke {A,B,C} baik saat X=0 maupun X=1. Maka P_2 = P_1, menghasilkan FSM minimal 3-state! Latihan: Verifikasi hasil reduksi 6 -> 3 state di atas menggunakan tabel implikasi 15 sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Minimisasi boolean gerbang kombinasional pasca-pengkodean state tidak diulang dari Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menyusutkan jumlah state sebelum dilakukan pemilihan kode biner/one-hot pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua state yang memiliki keluaran sama pada satu kondisi masukan, tetapi berbeda keluaran atau menuju ke kelas state berbeda pada kondisi masukan lainnya.</p>

  </details>

  <details>
  <summary><h3>D. Minimisasi FSM Tak Terdefinisi Penuh dengan Graf Penggabungan (Merger Graph)</h3></summary>

  <p><strong>Catatan:</strong> Menangani FSM yang memiliki kondisi masukan atau keluaran don't care (incompletely specified) di mana hubungan kompatibilitas tidak bersifat transitif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun himpunan pasangan kompatibel, mencari Maximum Compatible Classes (MCC), dan memilih penutup tertutup (closed cover) minimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan ekuivalensi (transitif) pada FSM lengkap vs kompatibilitas (non-transitif) pada FSM don't care.</li>
    <li>Syarat dua state kompatibel: keluaran tak-bertentangan dan pasangan tujuan tidak inkompatibel.</li>
    <li>Graf penggabungan (merger graph) untuk mencari kelas kompatibel maksimal dan syarat penutupan (closure).</li>
    <li>Rujukan utama: Gajski (1997), Bab 7 (§7.3–§7.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua state s_i dan s_j pada FSM tak terdefinisi penuh disebut kompatibel (s_i ~ s_j) apabila untuk setiap urutan masukan di mana kedua keluaran terdefinisi, keluaran keduanya identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Himpunan kelas kompatibel terpilih C = {C_1, C_2, ..., C_m} membentuk solusi valid jika memenuhi tiga syarat: (1) Completeness: gabungan seluruh C_r mencakup semua state S; (2) Consistency/Closure: citra setiap C_r di bawah tiap masukan I tercakup penuh dalam minimal satu C_q; (3) Minimality: |C| minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada FSM 4-state {A, B, C, D} dengan don't care keluaran, diketahui pasangan kompatibel adalah (A,B), (B,C), dan (C,D), sedangkan (A,C) dan (B,D) inkompatibel (tak transitif!). Graf penggabungan tidak memiliki segitiga penuh, sehingga MCC-nya adalah {A,B}, {B,C}, dan {C,D}. Memilih {A,B} dan {C,D} menutup semua 4 state menjadi 2 state (syarat penutupan dicek terhadap pasangan implikasi). Latihan: Buktikan mengapa relasi kompatibilitas tidak bersifat transitif menggunakan contoh 3-state sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas heuristik kompleksitas tinggi untuk ratusan state menggunakan BDD (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metode minimisasi state Bab 5.C untuk kasus protokol nyata yang punya kombinasi masukan terlarang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jika A kompatibel dengan B dan B kompatibel dengan C, maka {A, B, C} otomatis dapat digabung menjadi satu state tanpa memeriksa pasangan (A, C).</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi Kelengkapan Transisi, Deadlock, dan Livelock pada Diagram Keadaan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ketahanan graf transisi terhadap jebakan keadaan buntu (sink state) dan siklus tanpa kemajuan sebelum masuk ke implementasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit diagram keadaan secara graf-teoretis untuk mendeteksi unreachable state, deadlock, dan livelock.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi komponen terhubung kuat (Strongly Connected Component) dan state buntu (deadlock / sink state).</li>
    <li>Perbedaan deadlock (berhenti permanen tanpa jalan keluar) vs livelock (berputar terus tanpa menghasilkan progres).</li>
    <li>Audit kelengkapan cabang keluaran pada setiap simpul STG (covering all 2^m input combinations).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 14 (§14.3); Gajski (1997), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deadlock pada STG adalah keberadaan state atau himpunan state (selain state terminasi akhir yang disengaja) yang tidak memiliki transisi keluar menuju bagian lain sistem, sedangkan livelock adalah siklus tertutup di mana state terus berubah tanpa pernah mencapai kondisi penyelesaian tugas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah STG dengan graf berarah G = (S, E) bebas dari deadlock tak-disengaja apabila dari setiap state s in S yang dapat dicapai dari s_0, terdapat lintasan berarah kembali ke s_0 (atau ke himpunan state kerja utama) saat sinyal masukan normal atau timeout diberikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM jabat-tangan menunggu `ack == 1` di state WAIT_ACK tanpa timer timeout. Jika perangkat eksternal mati sebelum mengirim `ack`, FSM terjebak selamanya di WAIT_ACK (deadlock). Sebaliknya, jika FSM berpindah WAIT_ACK -> RETRY -> WAIT_ACK tanpa batas percobaan (retry_max), ia mengalami livelock. Menambahkan penghitung `timeout == 255` -> `ERROR_RECOVER` -> `IDLE` memulihkan konektivitas graf. Latihan: Periksa sebuah STG 5-state yang diberikan dan temukan satu kombinasi masukan yang menjebak mesin di state ke-4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemulihan dari state ilegal akibat gangguan bit-flip (SEU) di hardware dibahas pada Bab 6.E dan 7.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin integritas logika diagram keadaan sebelum dikodekan ke flip-flop pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa selama setiap state memiliki panah keluar untuk semua kombinasi masukan, FSM pasti bebas dari deadlock (padahal self-loop permanen tetap memenuhi kelengkapan transisi tetapi merupakan deadlock).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pengkodean State (State Encoding) dan Trade-Off Hardware</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji pemilihan representasi biner bagi setiap state FSM serta dampaknya terhadap jumlah flip-flop, kedalaman logika kombinasional, daya dinamis, dan ketahanan terhadap state ilegal.</p>

  <details>
  <summary><h3>A. Binary Encoding dan Kompleksitas Logika Dekoder Next-State</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis pengkodean biner padat yang meminimalkan jumlah flip-flop tetapi menuntut dekoder logika lebih dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah flip-flop dan state tak terpakai pada binary encoding serta mengevaluasi kompleksitas gerbang next-state-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah flip-flop minimum k = ceil(log2(N)) untuk FSM dengan N state.</li>
    <li>Kapasitas ruang kode 2^k dan munculnya 2^k - N kode state ilegal (unused states).</li>
    <li>Kecenderungan tingginya fan-in gerbang next-state dan switching multi-bit saat transisi.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.4.2); Gajski (1997), Bab 7 (§7.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Binary encoding (pengkodean biner padat) adalah pemetaan N buah state FSM ke vektor biner selebar k = ceil(log2(N)) bit menggunakan jumlah flip-flop paling sedikit secara teoretis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah flip-flop N_FF = ceil(log2(N)), jumlah state tak terpakai N_unused = 2^N_FF - N, dan jumlah kemungkinan penugasan kode unik adalah 2^N_FF! / (2^N_FF - N)! (dengan simetri komplemen/permutasi pin).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM pengendali memori memiliki N = 11 state. Dengan binary encoding, dibutuhkan N_FF = ceil(log2(11)) = 4 flip-flop, yang menyediakan 2^4 = 16 kode sehingga tersisa 16 - 11 = 5 state ilegal. Untuk menentukan setiap bit next-state D_i, logika kombinasional harus memeriksa seluruh 4 bit state saat ini ditambah sinyal masukan, sering kali menghasilkan 3–4 tingkat gerbang pada ASIC atau multi-LUT pada FPGA. Latihan: Hitung jumlah FF dan state tak terpakai untuk FSM 19-state dengan binary encoding.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma heuristik state assignment seperti NOVA/JEDI (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding dasar bagi one-hot (6.B) dan Gray encoding (6.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengkodean biner secara membuta pada FPGA berfrekuensi tinggi padahal FPGA memiliki rasio register-terhadap-LUT yang berlimpah.</p>

  </details>

  <details>
  <summary><h3>B. One-Hot Encoding untuk Kecepatan Tinggi dan Arsitektur Kaya Register</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan satu flip-flop per state agar logika transisi dan dekoder keluaran menjadi sangat dangkal dan cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan next-state dan output untuk one-hot FSM serta menentukan kapan one-hot mengungguli binary encoding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi tepat 1 bit bernilai '1' per state: N state membutuhkan N flip-flop.</li>
    <li>Penyederhanaan persamaan next-state: hanya memeriksa 1 bit state asal + kondisi cabang (OR dari semua panah masuk).</li>
    <li>Inisialisasi reset wajib: bit state awal di-set ke '1' sementara N-1 bit lainnya ke '0' (atau teknik zero-hot start).</li>
    <li>Rujukan utama: Cummings (2000), §5; Dally &amp; Harting (2012), Bab 14 (§14.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>One-hot encoding adalah skema pengkodean state dengan panjang vektor N bit untuk N state di mana setiap state direpresentasikan oleh tepat satu bit bernilai 1 dan N - 1 bit lainnya bernilai 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk N state, N_FF = N, jumlah state ilegal adalah 2^N - N, dan persamaan next-state bit j hanya berbentuk D_j = sum_{i in Pred(j)} (Q_i AND cond_{i->j}) dengan fan-in state maksimal 1 bit per suku (sangat cocok untuk arsitektur 4-LUT/6-LUT FPGA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada FSM 11-state yang sama (dari contoh 6.A), one-hot encoding memakai 11 flip-flop (naik 7 FF dibanding binary), namun jika setiap state rata-rata hanya memiliki 2 panah masuk dengan 2 sinyal kondisi, persamaan D_j cukup memakai satu gerbang 2-input AND per panah masuk + satu gerbang 2-input OR (~1 buah 6-LUT per bit state!), memotong tunda kombinasional dari 3 tingkat menjadi 1 tingkat. Jumlah state ilegal menjadi 2^11 - 11 = 2.037 kode. Latihan: Tuliskan persamaan boolean D_0, D_1, D_2, D_3 untuk FSM 4-state one-hot dari detektor '101' Moore.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan spesifik ke slice CLB Xilinx/Intel (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menuntut perhatian khusus pada penanganan illegal state (Bab 6.E) karena 2^N - N bernilai sangat besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mereset seluruh N bit flip-flop one-hot menjadi 0 semua tanpa mengeset bit IDLE ke 1 (atau tanpa membalik bit IDLE menjadi active-low), sehingga mesin mati selamanya di kode all-zero.</p>

  </details>

  <details>
  <summary><h3>C. Gray Encoding dan Minimasi Jarak Hamming Transisi untuk Daya Rendah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kode state sehingga transisi yang paling sering terjadi hanya mengubah 1 bit register guna menekan daya dinamis dan glitch dekoder.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang penugasan kode jarak Hamming-1 pada graf transisi dan menghitung pengurangan switching activity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak Hamming d_H(u, v) antar-kode dua state berturutan.</li>
    <li>Manfaat d_H = 1: hanya 1 FF beralih per siklus -> bebas static-hazard pada dekoder transisi dan konsumsi daya dinamis minimum.</li>
    <li>Keterbatasan graf non-bipartit (siklus ganjil tidak dapat seluruhnya berjarak Hamming-1).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 14 (§14.3); Gajski (1997), Bab 7 (§7.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak Hamming d_H(C(s_i), C(s_j)) adalah jumlah posisi bit yang berbeda antara vektor kode biner state s_i dan state s_j; pengkodean Gray berusaha meminimalkan sum(f_{ij} * d_H(C(s_i), C(s_j))) berbobot frekuensi transisi f_{ij}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya dinamis per transisi register proporsional terhadap jumlah bit yang berubah: P_dyn,reg = alpha_sw * C_FF * V_DD^2 * f_clk, di mana alpha_sw = E[d_H] / k. Pada siklus panjang genap (N = 2^k), penugasan Gray mencapai E[d_H] = 1 bit/transisi dibanding ~k/2 bit/transisi pada biner urut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah counter state 8-state siklik (S0->S1->...->S7->S0) pada binary biasa (000->001->...->111->000) mengalami perubahan total (1+2+1+3+1+2+1+3) = 14 bit per putaran (rata-rata 1,75 bit/transisi). Dengan Gray code (000->001->011->010->110->111->101->100->000), perubahan totalnya hanya 8 bit per putaran (1,00 bit/transisi) — menghemat 42,9% aktivitas switching register! Latihan: Coba tugaskan kode 3-bit berjarak Hamming-1 untuk siklus 5-state dan jelaskan mengapa minimal satu transisi wajib berjarak Hamming >= 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan Gray code khusus untuk pointer lintasan domain clock Asynchronous FIFO dibahas di Bab 16.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pengkodean state hemat daya (Bab 6) dengan penghilangan glitch dekoder (Bab 7.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh panah pada graf FSM berpola acak memiliki jarak Hamming-1 padahal graf tersebut memiliki simpul berderajat lebih tinggi atau siklus ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Pengkodean Johnson, Almost-One-Hot, dan Output-Coded State Assignment</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan teknik pengkodean hibrida dan berbasis keluaran untuk menghilangkan logika dekoder di luar register state.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan output-coded state assignment agar sinyal keluaran kontrol dapat diambil langsung dari bit flip-flop state.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Output-coded state assignment (Medvedev extension): menyematkan bit keluaran Moore langsung ke dalam bit atas/bawah vektor state.</li>
    <li>Almost-one-hot / modified one-hot: menggunakan kode all-zero sebagai state IDLE dan N-1 bit one-hot untuk state aktif.</li>
    <li>Johnson (twisted-ring) encoding untuk k-bit counter 2k state dengan dekoding 2-input AND.</li>
    <li>Rujukan utama: Cummings (2000), §6; Sutherland (2017), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Output-coded state assignment adalah teknik pengkodean di mana sejumlah M bit keluaran kontrol Moore ditempatkan secara eksplisit sebagai bagian dari bit vektor state, ditambah P bit pembeda unik agar setiap state tetap berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika FSM Moore memiliki M bit keluaran berbeda dan jumlah maksimal state yang berbagi vektor keluaran identik adalah K_max, maka lebar vektor state output-coded adalah W_state = M + ceil(log2(K_max)), dengan tunda logika dekoder keluaran t_comb_out = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM 6-state mengendalikan 3 sinyal keluaran (rd, wr, busy). Terdapat dua state berbeda (WAIT_RD_1 dan WAIT_RD_2) yang sama-sama mengeluarkan (rd=1, wr=0, busy=1), sedangkan 4 state lain punya kombinasi keluaran unik. Maka K_max = 2 sehingga cukup menambah ceil(log2(2)) = 1 bit pembeda di sebelah 3 bit keluaran: total 4 flip-flop! Sinyal `rd`, `wr`, dan `busy` langsung terhubung ke Q[3], Q[2], Q[1] tanpa satu pun gerbang dekoder tambahan. Latihan: Tentukan panjang vektor kode almost-one-hot untuk FSM 7-state dan tuliskan kondisi IDLE-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkodean koreksi kesalahan BCH/Hamming tingkat memori RAM (di luar cakupan Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Realisasi langsung konsep mesin Medvedev dari Bab 4.D pada tingkat pengkodean biner.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan bit pembeda unik saat dua state memiliki nilai keluaran yang sama, sehingga kedua state bertabrakan menjadi satu kode biner identik.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan Unreachable States dan Mekanisme Safe FSM Recovery</h3></summary>

  <p><strong>Catatan:</strong> Menjamin FSM tidak terkunci di state ilegal akibat cacat inisialisasi, timing glitch, atau Single-Event Upset (SEU).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mekanisme pemulihan state ilegal (default case -> IDLE vs deteksi one-hot error) serta memahami interaksi dengan optimasi sintesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber masuknya FSM ke state ilegal: pelanggaran setup/hold masukan asinkron, partial reset, atau radiasi SEU.</li>
    <li>Perbedaan perilaku sintesis dengan/tanpa klausa `default` ke state aman (IDLE).</li>
    <li>Mengapa alat sintesis sering menghapus logika recovery unreachable state kecuali diberi atribut `safe_fsm` atau logika deteksi eksplisit.</li>
    <li>Rujukan utama: Cummings (2000), §7; Sutherland &amp; Mills (2006), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Safe FSM adalah desain mesin keadaan yang menjamin bahwa apabila register state memasuki kode biner tak terpakai (unreachable state) mana pun, mesin akan kembali ke state aman yang diketahui (umumnya IDLE) dalam satu atau sejumlah kecil siklus clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk FSM one-hot N-state, jumlah bit bernilai '1' yang sah harus tepat popcount(Q) == 1; kondisi ilegal terjadi bila popcount(Q) == 0 atau popcount(Q) >= 2 (peluang satu bit-flip jatuh ke kode ilegal pada one-hot adalah 100% karena jarak Hamming minimum antar-kode one-hot adalah 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM satelit memakai 5-bit one-hot (5 state sah, 27 state ilegal). Bila satu flip-flop mengalami bit-flip dari `00100` menjadi `00110` (2 bit aktif), FSM biasa tanpa deteksi `safe` akan mengeksekusi cabang dua state sekaligus dan merusak datapath! Dengan menambahkan logika pemeriksa `valid = (Q == 5'b00001) || ... || (Q == 5'b10000)` dan memaksa transisi ke `5'b00001` (IDLE) bila `!valid` (dilindungi atribut anti-optimasi sintesis), sistem pulih dalam 1 siklus clock. Latihan: Hitung jarak Hamming minimum antar-kode one-hot dan jelaskan mengapa kode binary 3-bit untuk 8 state tidak memiliki state ilegal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema Triple Modular Redundancy (TMR) penuh tingkat sistem dirgantara secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi perancangan FSM kritis pada Bab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `default: next_state = IDLE;` lalu berasumsi alat sintesis pasti mempertahankan rangkaian pemulihan tersebut untuk state yang secara matematis tidak terjangkau dari reset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Implementasi Next-State Logic, Output Logic, dan Hazard-Free FSM</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani tabel keadaan terkodekan menjadi struktur logika implementasi di RTL yang bebas glitch dan terlindung dari kesalahan penguncian.</p>

  <details>
  <summary><h3>A. Sintesis Logika Next-State Menggunakan Gerbang Diskret, Multiplexer, dan ROM</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga gaya realisasi fungsi transisi delta: SOP/POS acak, pohon multiplexer berbasis state, dan tabel pencari ROM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan fungsi next-state menggunakan gerbang, mux, atau ROM serta menghitung ukuran memori ROM yang dibutuhkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Realisasi logika acak (random logic): penyederhanaan ekspresi boolean tiap bit D_i dari tabel eksitasi.</li>
    <li>Realisasi berbasis multiplexer: satu mux N:1 untuk tiap bit next-state dengan selektor kode state.</li>
    <li>Realisasi berbasis ROM: alamat = (state_sekarang, masukan), data = (state_berikutnya, keluaran).</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.4.2) &amp; Bab 5 (§5.5); Gajski (1997), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSM berbasis ROM adalah implementasi di mana fungsi transisi delta dan fungsi keluaran lambda disimpan sebagai tabel kebenaran di dalam memori baca-saja beralamat gabung (state saat ini || vektor masukan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk FSM dengan k bit state, m bit masukan, dan p bit keluaran, ukuran ROM yang dibutuhkan adalah C_ROM = 2^(k + m) * (k + p) bit; sebaliknya, pendekatan random logic membutuhkan biaya proporsional terhadap jumlah transisi aktif |E|, bukan 2^(k+m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM memiliki k = 4 bit state (12 state), m = 3 bit masukan, dan p = 5 bit keluaran. Implementasi ROM membutuhkan kedalaman 2^(4+3) = 128 kata dan lebar 4 + 5 = 9 bit, yakni total 128 * 9 = 1.152 bit ROM dengan tunda akses konstan tanpa bergantung kerumitan transisi. Namun jika m bertambah menjadi 10 bit masukan (hanya sedikit yang aktif di tiap state), ROM meledak menjadi 2^14 * 9 = 147.456 bit, sehingga random logic atau multiplexer berbasis kondisi jauh lebih efisien. Latihan: Hitung ukuran ROM untuk FSM 6-state, 4 masukan, dan 3 keluaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemetaan teknologi AIG/LUT (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi microprogrammed control store pada Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pendekatan ROM untuk FSM yang memiliki banyak masukan status datapath (m >= 8), yang menyebabkan pemborosan memori eksponensial.</p>

  </details>

  <details>
  <summary><h3>B. Glitch pada Logika Dekoder Keluaran dan Cara Mengisolasinya di Tingkat RTL</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana perbedaan tunda bit state register menimbulkan glitch sesaat pada dekoder keluaran Moore maupun Mealy.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi kemunculan glitch akibat skew bit state pada dekoder keluaran dan memilih teknik isolasi yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme glitch Moore: dua bit state (misal 01 -> 10) tidak berubah pada nanodetik yang sama, melewati kode transien 00 atau 11.</li>
    <li>Bahaya mengirim sinyal keluaran terdekode ke pin clock, reset, atau write-enable asinkron.</li>
    <li>Tiga solusi: Gray encoding (6.C), output registering (7.C), atau synchronous gating.</li>
    <li>Rujukan utama: Cummings (2000), §3–§4; Dally &amp; Harting (2012), Bab 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Output decoder glitch adalah pulsa sesaat tak-diinginkan pada sinyal keluaran logika kombinasional yang muncul ketika dua atau lebih bit masukan dekoder (bit register state) beralih pada waktu kedatangan yang sedikit berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika selisih waktu tunda antar-bit state Q_i dan Q_j adalah delta_t_skew dan lebar dekoder memicu keadaan transien bernilai benar selama selang tersebut, terbentuk pulsa glitch selebar tau_glitch ~ |t_c-q,i - t_c-q,j| + |t_comb,i - t_comb,j|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah dekoder Moore menghasilkan `wr_en = (state == 2'b01) || (state == 2'b10)`. Saat mesin berpindah dari `01` ke `10`, jika bit-1 naik lebih cepat 45 ps dibanding bit-0 turun, state sempat terbaca `11` (wr_en = 0 -> pulsa turun 45 ps!). Jika sebaliknya bit-0 turun lebih cepat 45 ps, state terbaca `00` (wr_en = 0). Lebih parah lagi bila transisi `00 -> 11` untuk `alert = (state == 2'b01)`: jika bit-0 naik dulu, `alert` memunculkan pulsa `1` palsu selebar 45 ps yang bisa memicu interrupt! Latihan: Tunjukkan transisi yang bebas glitch pada fungsi `wr_en` dengan kode Gray.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis eliminasi hazard K-map kombinasional murni tidak diulang dari Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi teknik lookahead output registering pada Subbab 7.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sinyal hasil dekoder kombinasional state (seperti `state == WRITE`) sebagai sinyal clock lokal atau reset asinkron bagi register lain.</p>

  </details>

  <details>
  <summary><h3>C. Lookahead Output Registering untuk Keluaran Stabil Tanpa Penambahan Latensi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan teknik menghitung nilai keluaran menggunakan ekspresi `next_state` lalu menyimpannya di D-FF agar bebas glitch pada siklus yang tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah FSM Moore atau Mealy menjadi Registered Output FSM tanpa menambah satu siklus latensi ekstra.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip lookahead: mengevaluasi fungsi keluaran terhadap `next_state` (bukan `current_state`), lalu mendaftarkannya ke flip-flop keluaran.</li>
    <li>Sinkronisasi tepi clock: nilai keluaran muncul di pin register tepat saat `current_state` memasuki state tujuan.</li>
    <li>Penanganan reset pada flip-flop keluaran agar konsisten dengan nilai keluaran state awal s_0.</li>
    <li>Rujukan utama: Cummings (2000), §4; Sutherland (2017), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lookahead output registering adalah teknik desain FSM di mana fungsi keluaran dievaluasi terhadap calon state berikutnya (next_state) pada sisi D dari flip-flop keluaran, sehingga keluaran terdaftar berubah serempak dengan state register tanpa penundaan siklus tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mesin Moore dengan fungsi keluaran lambda(S), register keluaran O_reg menangkap D_out = lambda(next_state) = lambda(delta(S, I)), sehingga pada siklus t+1: S(t+1) = delta(S(t), I(t)) dan O_reg(t+1) = lambda(S(t+1)) secara serentak dengan T_c-o = t_c-q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM memiliki state IDLE (out=0) dan ACTIVE (out=1). Pada pola Moore biasa, `out = (state == ACTIVE)`, yang mengalami tunda dekoder setelah tepi clock dan rawan glitch saat transisi multi-bit. Dengan lookahead output registering, kita mengevaluasi `next_out = (next_state == ACTIVE)` lalu mendaftarkannya ke flip-flop `out_reg <= next_out` (dengan reset `out_reg <= 0`). Begitu tepi clock memindahkan `state` dari IDLE ke ACTIVE, `out_reg` pada tepi yang persis sama ikut naik ke 1 dengan tunda hanya t_c-q dan 100% bebas glitch! Latihan: Tulis logika `next_out` untuk keluaran Mealy yang harus bernilai 1 hanya selama siklus transisi IDLE -> ACTIVE.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis blok `always_ff`/`always_comb` secara rinci (Bab 18 &amp; Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep Registered Mealy dari Bab 4.D ke dalam prosedur implementasi RTL siap-pakai.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendaftarkan `out <= (state == ACTIVE)` alih-alih `(next_state == ACTIVE)`, yang menyebabkan sinyal `out` terlambat 1 siklus penuh di belakang `state`.</p>

  </details>

  <details>
  <summary><h3>D. Proteksi State Ilegal, Lock-Up Prevention, dan Deteksi Kesalahan Hamming pada FSM Kritis</h3></summary>

  <p><strong>Catatan:</strong> Merancang FSM berkeandalan tinggi untuk aplikasi otomotif, dirgantara, dan kontrol daya yang tahan terhadap bit-flip.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pengkodean jarak Hamming-3 (SEC) atau paritas state untuk mendeteksi/mengoreksi gangguan state tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jarak Hamming kode state: d_H,min = 1 (binary), d_H,min = 2 (one-hot/parity -> deteksi 1-bit error), d_H,min = 3 (Hamming -> koreksi 1-bit error).</li>
    <li>Penambahan 1 bit paritas pada binary FSM untuk mendeteksi single-bit upset dan memicu safe-reset.</li>
    <li>Integrasi watchdog timer eksternal untuk memulihkan lock-up pada tingkat sistem.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 14; Weste &amp; Harris (2011), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengkodean state berjarak Hamming minimum d_min >= 3 (Single-Error Correcting) adalah pemetaan state ke vektor biner sedemikian rupa sehingga setiap dua kode state sah berbeda minimal 3 bit, memungkinkan koreksi otomatis 1 bit-flip tanpa jatuh ke state sah lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk melindungi N state biner (k = ceil(log2(N)) bit data) terhadap koreksi kesalahan 1-bit (SEC), jumlah bit paritas cek p harus memenuhi batas Hamming 2^p >= k + p + 1; untuk deteksi 1-bit saja (SED), cukup p = 1 bit paritas (d_min = 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM kritis 4-state (k = 2 bit) membutuhkan deteksi kesalahan 1-bit atau koreksi 1-bit. Dengan p = 3 bit cek (total 2 + 3 = 5 bit; 2^3 = 8 >= 2 + 3 + 1 = 6), empat kode sah Hamming (7,4) terpotong menjadi: S0=`00000`, S1=`01011`, S2=`10101`, S3=`11110` yang seluruhnya berjarak Hamming minimal 3! Jika SEU membalik 1 bit pada S1 menjadi `01010`, jaraknya ke S1 adalah 1 sedangkan ke state lain >= 2, sehingga dekoder langsung memulihkan ke S1 atau flag error. Latihan: Hitung total bit FF yang diperlukan untuk melindungi FSM 16-state (k = 4) dengan kode SEC penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi fisik sel DICE tahan radiasi (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam konsep Safe FSM dari Bab 6.E untuk lingkungan berisiko tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan logika koreksi error di dalam blok kombinasional tanpa melindungi kode `next_state` yang juga dihitung sebelum register.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Biaya Luas dan Jalur Kritis Antar-Skema Implementasi FSM</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi trade-off kuantitatif antara binary, Gray, one-hot, output-coded, dan ROM-based FSM di ASIC dan FPGA.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan pemilihan arsitektur FSM berdasarkan target f_max, anggaran luas (FF vs LUT/gerbang), dan konsumsi daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jumlah register, jumlah LUT/gerbang kombinasional, tunda kritis, dan daya dinamis.</li>
    <li>Karakteristik ASIC (biaya gerbang vs flip-flop seimbang -> binary/Gray sering optimal) vs FPGA (register gratis bersama LUT -> one-hot unggul hingga ~24–32 state).</li>
    <li>Aturan praktis ukuran FSM: kecil (< 8 state), menengah (8–32 state), dan besar (> 32 state -> dekomposisi/microcode).</li>
    <li>Rujukan utama: Cummings (2000), §5–§6; Harris &amp; Harris (2021), Bab 3 (§3.4.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Pareto FSM (Area vs Delay) adalah batas solusi optimal di mana tidak ada skema pengkodean lain yang sekaligus lebih cepat dan lebih kecil untuk teknologi target tertentu (ASIC atau FPGA).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi kasar luas FPGA (dalam jumlah 6-LUT + FF) untuk FSM N state dengan rata-rata derajat masuk d_in dan jumlah kondisi per cabang c_avg: Binary ~ k * ceil((k + c_avg*d_in)/6) LUT + k FF, sedangkan One-Hot ~ N * ceil((1 + c_avg*d_in)/6) LUT + N FF (dengan jalur kritis one-hot sering 1 LUT lebih dangkal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM 16-state (k = 4) dengan d_in = 2 dan c_avg = 2 disintesis ke FPGA 6-LUT. Skema Binary memakai 4 FF dan ~12 LUT (kedalaman jalur kritis 2 tingkat LUT, t_comb ~ 1,1 ns), sedangkan One-Hot memakai 16 FF dan ~16 LUT (kedalaman 1 tingkat LUT, t_comb ~ 0,55 ns). Jika target sistem adalah 400 MHz (T_clk = 2,5 ns), One-Hot dipilih karena memangkas tunda logika 50% dengan tambahan hanya 4 LUT. Sebaliknya, pada ASIC berdaya ultra-rendah pada 20 MHz, Binary/Gray dipilih karena menghemat 12 flip-flop (luas &amp; daya bocor statis lebih kecil). Latihan: Buat rekomendasi skema untuk FSM 64-state pada ASIC 50 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka pasti LUT/FF pasca-sintesis bergantung pada alat sintesis dan pemetaan teknologi (Buku 05 &amp; Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 6 dan Bab 7 sebagai bekal sebelum memecah FSM besar pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan one-hot encoding pada FSM raksasa 200-state tanpa dekomposisi sehingga terjadi kemacetan routing (routing congestion) dan penurunan f_max.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Mesin Keadaan Kompleks: Hierarki FSM, Co-Operating FSM, dan Microprogrammed Control</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi arsitektural untuk mengelola sistem kendali berskala besar agar tidak menjadi satu tabel keadaan monolitik yang mustahil dipelihara.</p>

  <details>
  <summary><h3>A. Dekomposisi FSM Besar menjadi Master-Slave (Hierarchical FSM)</h3></summary>

  <p><strong>Catatan:</strong> Memecah tugas kontrol bertingkat menjadi satu FSM induk (master) yang memanggil FSM anak (slave) melalui sinyal start dan done.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorisasi FSM monolitik besar menjadi hierarki master-slave dan menghitung pengurangan jumlah state totalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ledakan state perkalian Kartesian (state explosion) pada FSM datar.</li>
    <li>Antarmuka standar Master–Slave: `start` (pulse/level dari Master) dan `done` (status selesai dari Slave).</li>
    <li>Pencegahan re-triggering palsu saat sinyal `start` bertahan lebih dari 1 siklus.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5; Dally &amp; Harting (2012), Bab 14 &amp; Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarchical FSM (Master–Slave FSM) adalah arsitektur kendali bertingkat di mana FSM induk mendelegasikan sub-prosedur berulang ke FSM anak dan menunggu di satu state tunggu hingga FSM anak mengembalikan sinyal selesai (`done`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika suatu protokol memiliki M fase utama dan tiap fase memanggil sub-prosedur berulang sepanjang K langkah, FSM datar memerlukan O(M * K) state, sedangkan dekomposisi Master–Slave hanya memerlukan O(M + K) state total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kontroler SD-Card memiliki 6 fase perintah (INIT, CMD0, CMD8, ACMD41, READ, WRITE) yang masing-masing harus mengirim bingkai SPI 48-bit (6 byte x 8 bit + CRC = 50 langkah bila datar -> ~300 state!). Dengan memisahkannya menjadi Master FSM (6 state) dan Slave SPI-Byte FSM (4 state + counter 6-bit), total state menyusut dari ~300 menjadi hanya 10 state dengan verifikasi terpisah. Latihan: Gambarkan diagram waktu 6 siklus untuk sinyal `start`, `busy`, dan `done` antara Master dan Slave FSM.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hierarki sintaksis instansiasi modul di Verilog/VHDL (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola standar saat mengendalikan beberapa sub-blok datapath FSMD di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal `start` tetap tinggi selama seluruh durasi tunggu sehingga begitu Slave selesai dan kembali ke IDLE, Slave langsung memicu eksekusi kedua secara tak sengaja.</p>

  </details>

  <details>
  <summary><h3>B. Koordinasi Co-Operating FSM Menggunakan Protokol Request-Acknowledge</h3></summary>

  <p><strong>Catatan:</strong> Mengatur dua atau lebih FSM sejajar (peer) yang bekerja paralel dan saling bertukar informasi kemajuan tugas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang protokol jabat tangan 4-fase dan 2-fase antar-FSM sejajar tanpa risiko deadlock atau race condition.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan Master–Slave (hirarkis) vs Co-Operating FSM (paralel/peer-to-peer).</li>
    <li>Jabat tangan 4-fase (RZ: req naik -> ack naik -> req turun -> ack turun) vs 2-fase (NRZ toggle).</li>
    <li>Aturan anti-loop kombinasional: minimal satu sisi (req atau ack) wajib terdaftar di flip-flop.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 22 (§22.1–§22.2); Gajski (1997), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Co-operating FSM adalah sekumpulan FSM independen dalam sistem yang beroperasi secara konkuren dan menyinkronkan titik pertemuan eksekusinya melalui sinyal jabat tangan (request/acknowledge) atau antrean pesan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam satu domain clock sinkron, overhead siklus minimum per transaksi jabat tangan 4-fase terdaftar penuh adalah 4 siklus clock (req=1, ack=1, req=0, ack=0), sedangkan protokol 2-fase atau valid/ready terdaftar penuh dapat mencapai throughput 1 transaksi per siklus (II = 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: FSM Pengirim A menghasilkan paket 64-bit sementara FSM Penulis Flash B membutuhkan 12 siklus untuk menulis. Menggunakan jabat tangan 4-fase: (1) A menaikkan `req=1` dan menahan data; (2) B membaca data, menaikkan `ack=1`; (3) A menurunkan `req=0`; (4) B selesai menulis dan menurunkan `ack=0`. Selama `ack=1`, A dilarang memulai transaksi baru sehingga data tidak tertimpa. Latihan: Hitung throughput maksimum (transaksi/detik) jabat tangan 4-fase sinkron pada f_clk = 100 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Jabat tangan lintas domain clock asinkron (CDC handshake) dibahas khusus pada Bab 16.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual menuju antarmuka streaming `valid/ready` berkinerja tinggi di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan `req` terlalu cepat sebelum `ack` diterima (atau menaikkan `req` baru sebelum `ack` dari transaksi sebelumnya turun ke 0) pada protokol 4-fase.</p>

  </details>

  <details>
  <summary><h3>C. Algorithmic State Machine (ASM) Chart: State Box, Decision Box, dan Conditional Output</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan notasi ASM chart sebagai alat desain yang lebih ekspresif daripada STG biasa untuk merancang kendali dan datapath sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menyusun ASM chart lengkap dengan State Box, Decision Box, dan Conditional Output Box serta menerjemahkannya ke RTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga simbol baku ASM: State Box (persegi panjang, Moore outputs), Decision Box (belah ketupat, kondisi percabangan), dan Conditional Output Box (oval, Mealy outputs).</li>
    <li>Konsep ASM block: seluruh isi di antara satu State Box hingga pintu masuk State Box berikutnya dieksekusi dalam 1 siklus clock yang sama.</li>
    <li>Penerjemahan langsung ASM chart ke blok `case(state)` + `if/else` di RTL.</li>
    <li>Rujukan utama: Gajski (1997), Bab 8 (§8.1–§8.2); Vahid (2010), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ASM (Algorithmic State Machine) chart adalah diagram alir berbasis siklus clock di mana setiap blok ASM merepresentasikan tepat satu state FSM beserta seluruh keputusan percabangan dan aksi transfer register yang berlangsung pada tepi clock akhir siklus tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan validitas ASM block: dalam satu blok ASM tidak boleh ada jalur umpan balik tertutup di antara Decision Box (mencegah combinational loop), dan setiap jalur keluar dari blok ASM harus berakhir pada tepat satu State Box.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok ASM state `COMPARE`: State Box mengaktifkan keluaran Moore `busy = 1`; di bawahnya Decision Box memeriksa `A < B`: jika benar masuk ke Conditional Output Box `swap_en = 1` (Mealy) lalu menuju state `SUBTRACT`; jika salah langsung menuju state `SUBTRACT` tanpa `swap_en`. Karena berada dalam satu ASM block, `swap_en` aktif hanya pada siklus `COMPARE` ketika `A < B` terpenuhi. Latihan: Gambar ASM chart 3-state untuk algoritma pencari nilai maksimum dari 8 bilangan berurutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan diagram alir perangkat lunak tak-terjadwal yang tidak terikat pada siklus clock.</p>

  <h4>Keterkaitan</h4>
  <p>ASM chart merupakan jembatan langsung menuju pemodelan HLSM dan FSMD pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar panah dari Decision Box kembali ke Decision Box di atasnya dalam blok ASM yang sama, yang secara fisik menciptakan loop kombinasional.</p>

  </details>

  <details>
  <summary><h3>D. Kontroler Terprogram Mikro (Microprogrammed Control): Control Store dan Microsequencer</h3></summary>

  <p><strong>Catatan:</strong> Mengganti logika kendali hardwired yang rumit dengan memori instruksi mikro (microcode ROM) dan pencacah alamat mikro.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur microinstruction (horizontal vs vertical microcode) dan microsequencer untuk mengendalikan datapath kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen kontroler mikro: Control Store ROM, Microprogram Counter (uPC), dan Next-Address Logic (Mux selektor cabang).</li>
    <li>Microcode horizontal (1 bit per sinyal kontrol datapath -> lebar besar, paralelisme tinggi) vs microcode vertikal (terkodekan + dekoder -> memori lebih kecil).</li>
    <li>Mekanisme percabangan bersyarat berdasarkan status flags datapath.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 7 (konsep multicycle control); Gajski (1997), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontroler terprogram mikro adalah unit kendali RTL yang menyimpan urutan kata kendali (microinstructions) di dalam memori ROM (Control Store) dan mengeksekusinya secara berurutan atau bercabang melalui register alamat uPC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran Control Store untuk program mikro sepanjang L baris instruksi dengan K sinyal kontrol datapath dan kondisi cabang C: pada microcode horizontal, ukuran memori M_horiz = L * (K + ceil(log2(C)) + ceil(log2(L))) bit; pada microcode vertikal dengan G kelompok sinyal saling-eksklusif berukuran g_i, lebar kontrol menyusut menjadi sum(ceil(log2(g_i + 1))).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mesin komputasi matriks memiliki K = 28 sinyal kontrol datapath, C = 4 kondisi cabang, dan program mikro sepanjang L = 60 baris (alamat uPC = 6 bit). Dengan microcode horizontal, tiap baris berisi 28 (kontrol) + 2 (pilih kondisi) + 6 (alamat lompat) = 36 bit, sehingga total Control Store = 60 * 36 = 2.160 bit. Bila 24 sinyal kontrol tersebut ternyata terbagi menjadi 3 kelompok mux 8-arah yang saling eksklusif, format vertikal memangkas lebar kontrol dari 28 menjadi 4 + 3*3 = 13 bit (total hanya 60 * 21 = 1.260 bit, hemat 41,7%). Latihan: Rancang format field microinstruction untuk prosesor multicycle sederhana dengan 12 sinyal kontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur ISA prosesor lengkap (RISC-V/x86) dan hazard pipeline instruksi prosesor.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan generalisasi dari FSM berbasis ROM pada Bab 7.A untuk jumlah state/langkah besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai microcode vertikal untuk sinyal kontrol yang sebenarnya harus aktif bersamaan (non-mutually-exclusive), sehingga operasi datapath terpaksa dipecah ke banyak siklus.</p>

  </details>

  <details>
  <summary><h3>E. Trade-Off Hardwired FSM versus Microcoded Controller pada Kompleksitas Instruksi</h3></summary>

  <p><strong>Catatan:</strong> Memberikan kerangka keputusan kuantitatif untuk memilih antara hardwired FSM dan kontroler mikro.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kecepatan, fleksibilitas pembaruan, dan luas silikon antara hardwired FSM dan microprogrammed controller.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan hardwired FSM: kecepatan maksimum (1 tingkat gerbang/LUT), tanpa overhead fetch ROM.</li>
    <li>Keunggulan microcoded controller: keteraturan tata letak ROM, kemudahan patching bug (via SRAM/patch ROM), dan skalabilitas untuk ratusan langkah kontrol.</li>
    <li>Titik impas kompleksitas (crossover point): jumlah state/langkah di atas ~30–50 langkah dengan kendali datapath lebar.</li>
    <li>Rujukan utama: Gajski (1997), Bab 8; Harris &amp; Harris (2021), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Crossover point arsitektur kontrol adalah ambang kompleksitas (diukur dari jumlah state x lebar kata kontrol) di mana biaya luas dan upaya verifikasi hardwired FSM acak melampaui biaya memori dan microsequencer kontroler mikro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda siklus kontrol hardwired T_hw = t_c-q + t_next_delta + t_su (biasanya 1–3 tingkat logika), sedangkan kontroler mikro memiliki T_ucode = t_c-q,uPC + t_ROM_access + t_mux_flag + t_su (dibatasi waktu akses memori ROM).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah akselerator kriptografi bekerja di f_clk = 800 MHz (T_clk = 1,25 ns) dengan 14 langkah eksekusi tetap; waktu akses ROM microcode 0,95 ns membuat kontroler mikro nyaris mustahil memenuhi timing setelah ditambah mux cabang (1,35 ns > 1,25 ns), sehingga hardwired FSM wajib dipilih. Sebaliknya, sebuah pengontrol inisialisasi PHY DDR5 yang memiliki 180 langkah kalibrasi pada 100 MHz (T_clk = 10 ns) dan berpotensi butuh pembaruan firmware pasca-produksi jauh lebih baik dibangun memakai microcoded controller (atau soft-core kecil). Latihan: Evaluasi pilihan arsitektur kontrol untuk mesin pencuci otomatis 12-siklus vs pengendali protokol USB-PD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman bahasa assembly mikrokode tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan unit kendali murni (Bab 4–8) sebelum masuk ke perancangan datapath (Bab 9) dan integrasi FSMD (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih microcoded controller untuk blok berfrekuensi tinggi yang hanya memiliki < 10 state, yang justru menambah latensi fetch ROM dan membuang daya akses memori.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Arsitektur Datapath RTL: Register File, ALU, Shifter, dan Multiplexer</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas komponen jalur data berlebar W-bit pada tingkat RTL, meliputi representasi bilangan, aritmetika, shifter, struktur interkoneksi bus, dan akses register.</p>

  <details>
  <summary><h3>A. Organisasi Komponen Datapath: Lebar Bit, Sign Extension, dan Two's Complement</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aturan konsistensi lebar bit dan konversi bertanda/tak-bertanda agar operasi datapath bebas overflow diam-diam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan lebar bit perantara datapath serta menerapkan sign-extension dan zero-extension dengan benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi bilangan tak-bertanda [0, 2^W - 1] vs komplemen dua bertanda [-2^(W-1), 2^(W-1) - 1].</li>
    <li>Aturan pertumbuhan lebar bit (bit-growth): penjumlahan K bilangan W-bit membutuhkan W + ceil(log2(K)) bit; perkalian W1 x W2 bit membutuhkan W1 + W2 bit.</li>
    <li>Sign extension (mereplikasi MSB) vs zero extension (mengisi nol) saat menggabungkan lebar bit berbeda.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 1 &amp; Bab 5 (§5.2); Dally &amp; Harting (2012), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bit-growth adalah penambahan jumlah bit yang diperlukan pada keluaran operator aritmetika RTL guna menjamin hasil operasi tidak mengalami pemotongan (truncation) atau luapan (overflow) pada kasus nilai ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk penjumlahan N buah operan bertanda/tak-bertanda berlebar W bit, lebar akumulator anti-overflow adalah W_acc = W + ceil(log2(N)); untuk perkalian dua operan W_A dan W_B bit (tak-bertanda maupun komplemen dua), hasil eksak berlebar W_prod = W_A + W_B bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit rata-rata menjumlahkan 16 sampel ADC bertanda 12-bit (rentang -2.048 s.d. +2.047). Sebelum dijumlahkan, nilai terburuk 16 * (-2.048) = -32.768 membutuhkan lebar W_acc = 12 + ceil(log2(16)) = 16 bit bertanda (rentang -32.768 s.d. +32.767). Jika datapath memakai akumulator 12-bit tanpa bit-growth, hasil penjumlahan akan wrap-around dan rusak! Latihan: Tentukan lebar bit eksak untuk menghitung produk-jumlah (MAC) dari 8 pasang bilangan bertanda 10-bit x 8-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi floating-point IEEE 754 secara rinci maupun rangkaian adder level transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat sizing lebar register pada ALU (9.B) dan desain FSMD filter/akumulator (Bab 10.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan zero-extension pada bilangan negatif komplemen dua (misal mengubah 4-bit `1101` = -3 menjadi 8-bit `00001101` = +13 alih-alih `11111101` = -3).</p>

  </details>

  <details>
  <summary><h3>B. Perancangan ALU Multi-Fungsi, Flag Status, dan Jalur Kritisnya</h3></summary>

  <p><strong>Catatan:</strong> Mengintegrasikan operasi aritmetika dan logika ke dalam satu blok ALU dengan pembangkitan flag status bagi unit kendali.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang arsitektur ALU dengan blok adder bersama (shared adder) dan membangkitkan flag Zero, Negative, Carry, serta Overflow secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan ulang satu adder untuk penjumlahan dan pengurangan (A + B vs A + ~B + 1).</li>
    <li>Pembangkitan flag: N (MSB hasil), Z (NOR seluruh bit hasil), C (carry-out penjumlah), dan V (signed overflow = C_out XOR C_{W-1} atau perbandingan tanda operan).</li>
    <li>Dampak lebar bit W terhadap jalur kritis carry chain ALU dan pilihan topologi adder (RCA vs prefix/carry-lookahead).</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 5 (§5.2.4); Vahid (2010), Bab 4 (§4.6).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Signed Overflow Flag (V) pada ALU komplemen dua adalah sinyal status bernilai 1 apabila hasil operasi melampaui rentang [-2^(W-1), 2^(W-1) - 1], yang terdeteksi saat carry masuk ke MSB tidak sama dengan carry keluar dari MSB (V = C_{W-1} XOR C_W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ALU W-bit berbasis ripple-carry adder + mux keluaran, tunda kritis jalur penjumlahan hingga flag Zero adalah t_ALU = t_mux_B_inv + W * t_carry + t_sum + t_NOR_W_tree; pada struktur tree adder (Kogge-Stone/Brent-Kung), tunda aritmetika turun dari O(W) menjadi O(log2(W)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ALU 8-bit (rentang bertanda -128 s.d. +127), dilakukan operasi (-90) + (-60) = `10100110` + `11000100`. Penjumlahan menghasilkan carry-out C_8 = 1 dan 8-bit hasil = `01101010` (+106!). Karena carry masuk ke MSB adalah C_7 = 0 sedangkan C_8 = 1, maka V = 0 XOR 1 = 1 (overflow terdeteksi!), N = 0, Z = 0, C = 1. Jika controller hanya memeriksa bit N alih-alih (N XOR V) untuk perbandingan `<`, cabang keputusan akan salah! Latihan: Hitung keempat flag (N, Z, C, V) untuk pengurangan 8-bit (+50) - (-90).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skematik gerbang full-adder CMOS atau layout prefix tree (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan sinyal status flags yang dibaca langsung oleh blok Decision Box FSMD di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat dua unit adder terpisah di dalam ALU untuk `+` dan `-` alih-alih membagikan satu adder dengan inverter terkontrol pada masukan B dan carry-in = 1.</p>

  </details>

  <details>
  <summary><h3>C. Barrel Shifter Logaritmik versus Shift Iteratif pada Datapath RTL</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan pergeseran bit 1-siklus berbasis jaringan multiplexer bertingkat dengan shift register multi-siklus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang barrel shifter logaritmik W-bit untuk geser logika/aritmetika/rotasi serta mengevaluasi trade-off luas vs latensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan Logical Shift (isi 0), Arithmetic Right Shift (replikasi bit tanda MSB), dan Rotate (ROR/ROL).</li>
    <li>Arsitektur barrel shifter logaritmik: log2(W) tingkat mux 2:1 dengan bobot geser 1, 2, 4, ..., W/2.</li>
    <li>Perbandingan biaya luas: barrel shifter O(W log2 W) mux 1-siklus vs shift register iteratif O(W) FF selama hingga W siklus.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 5 (§5.2.5); Weste &amp; Harris (2011), Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barrel shifter logaritmik W-bit adalah jaringan kombinasional berjumlah S = ceil(log2(W)) tingkat multiplexer 2:1 di mana tingkat ke-i (i = 0..S-1) menggeser data sejauh 2^i bit jika bit selektor shamt[i] = 1, sehingga pergeseran berjarak 0 hingga W-1 selesai dalam 1 siklus clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya multiplexer 2:1 pada barrel shifter logaritmik 1-arah berlebar W bit adalah N_mux2 = W * ceil(log2(W)) dengan tunda kritis T_shift = ceil(log2(W)) * t_mux2; sebaliknya, shifter iteratif hanya memakai W mux 2:1 + W FF dengan latensi 1 hingga W-1 siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah barrel shifter 32-bit membutuhkan log2(32) = 5 tingkat mux 2:1 (bobot geser 1, 2, 4, 8, 16 bit), yakni total 32 * 5 = 160 buah mux 2:1 (1-bit) untuk satu arah geser. Untuk melakukan Arithmetic Right Shift `32'hF000_0080 >>> 5` (`shamt = 5'b00101`), tingkat bobot 1 menggeser 1 bit (memasukkan MSB=1), tingkat 2 dilewati, tingkat 4 menggeser 4 bit (memasukkan empat bit `1`), menghasilkan `32'hFF80_0004` dalam 5 * t_mux2. Latihan: Rancang trik pembalikan bit (bit-reversal) di masukan/keluaran agar satu barrel shifter kanan dapat melakukan sekaligus LSL, LSR, dan ASR.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas layout crossbar switch tingkat transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penting dalam datapath perkalian/pembagian iteratif FSMD di Bab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan shift kanan logika (`>>`) alih-alih shift kanan aritmetika (`>>>`) pada bilangan bertanda komplemen dua, yang mengubah bilangan negatif menjadi positif.</p>

  </details>

  <details>
  <summary><h3>D. Interkoneksi Datapath: Point-to-Point Multiplexer Tree versus Shared Mux Bus Internal</h3></summary>

  <p><strong>Catatan:</strong> Memilih topologi jalur transfer antar-unit di dalam datapath tanpa memakai tri-state bus internal yang bermasalah pada sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan interkoneksi berbasis mux terdistribusi dengan bus terpusat serta menjelaskan larangan tri-state internal di RTL modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan menghindari internal tri-state bus pada ASIC/FPGA modern: risiko bus contention, floating node, dan ketidakmampuan FPGA mendukung tri-state internal.</li>
    <li>Penggantian tri-state bus dengan multiplexer bus terpusat atau point-to-point mux per port masukan.</li>
    <li>Trade-off paralelisme transfer: shared bus (1 transfer/siklus) vs dedicated mux (banyak transfer paralel/siklus).</li>
    <li>Rujukan utama: Gajski (1997), Bab 6 &amp; Bab 8; Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Shared multiplexer bus adalah topologi interkoneksi datapath di mana M sumber data dikumpulkan oleh satu mux M:1 selebar W bit sebelum didistribusikan ke sejumlah tujuan, membatasi bandwidth menjadi maksimal 1 transfer kata per siklus per bus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk M sumber dan D tujuan berlebar W bit: topologi 1 shared bus membutuhkan (M-1 + 0) mux 2:1-setara berukuran W*(M-1) dan bandwidth 1*W/siklus; topologi point-to-point penuh (crossbar) membutuhkan D*W*(M-1) sel mux 2:1 tetapi memberi bandwidth hingga D*W/siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah datapath 16-bit memiliki 4 register sumber dan 2 port masukan ALU (A dan B). Jika memakai 1 shared mux bus 4:1, dibutuhkan 16 * 3 = 48 mux 2:1, namun ALU memerlukan 2 siklus hanya untuk memuat operan A lalu operan B (1 transfer/siklus). Dengan memakai 2 mux 4:1 terpisah (point-to-point ke port A dan port B), biaya naik menjadi 96 mux 2:1, tetapi kedua operan dikirim bersamaan dalam 1 siklus (throughput 2x lebih tinggi!). Latihan: Hitung jumlah mux 2:1 jika datapath 32-bit memakai 2 shared bus untuk melayani 6 sumber dan 4 register tujuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tri-state hanya dibahas secara terbatas pada pin I/O pad terluar chip, bukan interkoneksi internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan tahap binding interkoneksi pada penjadwalan datapath di Bab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis logika tri-state (`1'bz`) di dalam submodul RTL internal untuk menghemat kabel bus, yang pada FPGA akan diubah menjadi mux besar dengan peringatan sintesis atau gagal di ASIC testability (DFT).</p>

  </details>

  <details>
  <summary><h3>E. Perancangan Register File Multi-Port dan Forwarding (Bypass) Dasar Antar-Siklus</h3></summary>

  <p><strong>Catatan:</strong> Mengelola pembacaan dan penulisan register secara bersamaan serta menangani ketergantungan baca-setelah-tulis (RAW) antar-siklus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang register file 2R1W dan menambahkan jalur bypass (write-before-read forwarding) untuk mencegah pembacaan data usang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur Register File 2-Read 1-Write (2R1W): pembacaan kombinasional vs pembacaan terdaftar.</li>
    <li>Perilaku Write-First (forwarding/bypass) vs Read-First ketika alamat baca sama dengan alamat tulis pada siklus yang sama.</li>
    <li>Inisialisasi register nol (misal R0 = 0 keras pada arsitektur RISC) dan proteksi tulis R0.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 5 (§5.5) &amp; Bab 7; Dally &amp; Harting (2012), Bab 16.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Write-to-read forwarding (bypass) pada register file adalah penambahan komparator alamat `(rd_addr == wr_addr &amp;&amp; wr_en)` dan multiplexer 2:1 di keluaran port baca untuk meneruskan data tulis baru langsung ke pembaca pada siklus yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada register file M entri berlebar W bit dengan P port baca terdaftar, penambahan bypass ke 1 port tulis membutuhkan P buah komparator log2(M)-bit dan P * W buah mux 2:1, dengan overhead tunda baca tambahan sebesar max(t_comp, t_mem_read) + t_mux2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah register file 32 x 32-bit (alamat 5-bit) dengan pembacaan terdaftar memiliki `wr_en = 1`, `wr_addr = 5'd7`, `wr_data = 32'hCAFE_BABE`, dan pada siklus yang sama `rd_addr0 = 5'd7`. Tanpa logika bypass, `rd_data0` pada tepi clock berikutnya akan mengeluarkan nilai lama yang tersimpan di entri 7 (memaksa stall 1 siklus!). Dengan memasang komparator 5-bit `(rd_addr0 == wr_addr &amp;&amp; wr_en)` yang memilih `wr_data` lewat mux 2:1 32-bit, `rd_data0` langsung menerima `32'hCAFE_BABE` tanpa stall. Latihan: Tentukan ukuran komparator dan jumlah mux 2:1 untuk bypass pada register file 64 x 16-bit dengan 3 port baca dan 2 port tulis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaringan forwarding multi-tahap untuk prosesor superscalar out-of-order.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penting bagi desain pipeline RTL berkinerja tinggi di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kondisi `rd_addr == wr_addr` tak terdefinisi di RTL sehingga perilaku simulasi dan implementasi memori FPGA berbeda antara Read-First dan Write-First.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Metodologi FSMD (Finite State Machine with Datapath) dan HLSM</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan Controller FSM dan Datapath menjadi satu kesatuan desain RTL yang koheren melalui High-Level State Machine (HLSM) untuk algoritma komputasi nyata.</p>

  <details>
  <summary><h3>A. High-Level State Machine (HLSM): Pemodelan Variabel Data dan Kondisi Cabang</h3></summary>

  <p><strong>Catatan:</strong> Memperluas FSM konvensional agar dapat menyimpan variabel integer/bit-vector multi-bit serta operasi aritmetika di dalam state.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun HLSM dari pseudocode algoritma sekuensial lengkap dengan aksi transfer register dan kondisi cabang data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan FSM murni (hanya sinyal Boolean 1-bit) vs HLSM (mendukung variabel multi-bit, penjumlahan, perbandingan, dan array lokal).</li>
    <li>Pemetaan loop `while`/`for` dalam algoritma perangkat lunak ke state iterasi HLSM.</li>
    <li>Aturan semantik siklus HLSM: seluruh ekspresi sisi kanan membaca nilai register awal siklus dan memperbarui register pada tepi clock akhir siklus.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5 (§5.2–§5.3); Gajski (1997), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>High-Level State Machine (HLSM) adalah perluasan graf FSM di mana transisi dan aksi di dalam state boleh menggunakan serta memodifikasi variabel bertipe multi-bit dan ekspresi aritmetika-relasional tingkat RTL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam satu state HLSM, jika sejumlah operasi aritmetika berantai memiliki kedalaman tunda sum(t_op_j), batasan periode clock tetap menuntut sum(t_op_j) <= T_clk - t_c-q - t_su; operasi yang melampaui anggaran T_clk wajib dipecah ke dua state berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah algoritma menghitung jumlah bilangan genap dari array 16 elemen `A[0..15]`. Dalam HLSM, kita deklarasikan register `idx[3:0]`, `sum[15:0]`, dan 3 state: `IDLE` (tunggu `go==1`, set `idx=0, sum=0`), `LOOP` (`if (A[idx][0]==0) sum <= sum + A[idx]; idx <= idx + 1;` keluar saat `idx == 15`), dan `DONE` (`done = 1`). Karena setiap iterasi hanya melakukan 1 penjumlahan dan 1 inkremen paralel dalam 1 siklus, eksekusi selesai dalam 1 + 16 + 1 = 18 siklus. Latihan: Buat HLSM 4-state untuk mencari nilai minimum dari 32 elemen memori.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi otomatis C-to-RTL (High-Level Synthesis komersial) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi prosedur ekstraksi FSMD pada Subbab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis aksi berantai di dalam satu state HLSM (seperti `a = a + b; c = a * 2;`) lalu mengira nilai `a` baru langsung dipakai oleh `c` dengan biaya waktu 0, yang justru menciptakan jalur kombinasional dua-tingkat raksasa atau kesalahan semantik.</p>

  </details>

  <details>
  <summary><h3>B. Konversi HLSM ke FSMD: Ekstraksi Datapath, Sinyal Kendali, dan Controller FSM</h3></summary>

  <p><strong>Catatan:</strong> Menjabarkan prosedur 5-langkah mekanis untuk mengubah HLSM menjadi diagram blok FSMD yang siap dikodekan di RTL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak seluruh register, unit fungsional, mux, sinyal status, dan sinyal kendali dari sebuah HLSM ke arsitektur FSMD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Identifikasi setiap variabel HLSM menjadi register datapath berlebar tepat.</li>
    <li>Langkah 2: Identifikasi unit fungsional (adder, komparator, mux sumber) untuk setiap aksi transfer dan kondisi cabang.</li>
    <li>Langkah 3: Hubungkan unit ke register melalui multiplexer masukan apabila suatu register ditulis di lebih dari satu state/aksi.</li>
    <li>Langkah 4–5: Buat sinyal kontrol (load/sel) dan keluarkan sinyal status ke Controller FSM murni.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5 (§5.4); Gajski (1997), Bab 8 (§8.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSMD (Finite State Machine with Datapath) adalah realisasi struktural dari HLSM yang terpisah tegas menjadi dua modul: Datapath (berisi register data, unit aritmetika, dan mux) dan Controller (FSM murni yang hanya mengolah bit kendali dan bit status).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika register R_i di datapath memiliki K_i nilai sumber berbeda di seluruh state HLSM (selain menahan nilai lamanya), maka masukan register R_i membutuhkan satu multiplexer (K_i + 1):1 (atau K_i:1 + pin enable terpisah) dan ceil(log2(K_i)) bit kontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari HLSM pada 10.A, variabel `sum` hanya diubah di dua tempat: di-reset `0` (saat `IDLE -> LOOP`) dan ditambah `sum + A[idx]` (saat `LOOP`). Maka datapath `sum` terdiri dari 1 register 16-bit ber-enable `sum_ld` (dan mux `sum_clr` untuk memilih `0` vs `sum + A[idx]`), 1 adder 16-bit, dan 1 komparator `idx == 15` yang mengirim flag status 1-bit `idx_last` ke Controller FSM. Controller kini hanyalah FSM 3-state tanpa operasi aritmetika apa pun! Latihan: Lakukan ekstraksi FSMD lengkap untuk HLSM penghitung faktorial `N!` iteratif.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi berbagi sumber daya (sharing 1 adder untuk dua aksi di state berbeda) dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan prinsip pemisahan datapath-controller dari Bab 1.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan komparator besar (misal `A[idx] > threshold`) tertulis di dalam blok `case` Controller FSM alih-alih meletakkannya di Datapath dan hanya mengirim 1-bit flag `gt_flag` ke FSM.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus FSMD Iteratif: Algoritma Euclidean GCD dan Perkalian Shift-and-Add</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan metodologi FSMD pada dua algoritma klasik berulang yang menghemat luas perangkat keras secara drastis dibanding versi kombinasional penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang FSMD lengkap untuk algoritma GCD (Greatest Common Divisor) dan pengali shift-and-add W-bit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FSMD GCD Euclidean berbasis pengurangan berulang: `while (x != y) { if (x > y) x -= y; else y -= x; }`.</li>
    <li>Optimasi resource sharing pada GCD: memakai 1 subtractor dengan mux penukar `(x, y)` vs 2 subtractor paralel.</li>
    <li>FSMD Pengali Shift-and-Add W-bit: menggunakan akumulator 2W-bit (bagian atas untuk jumlah parsial, bagian bawah untuk pengali) dalam tepat W siklus.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5 (§5.5); Harris &amp; Harris (2021), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengali Shift-and-Add iteratif W-bit adalah FSMD yang menghitung perkalian A * B dalam W siklus clock dengan menguji LSB pengali pada tiap siklus, menambahkan A ke produk parsial jika LSB = 1, lalu menggeser kanan 1 bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pengali W-bit iteratif: luas hanya membutuhkan 1 adder W-bit dan 1 register geser (2W + 1) bit, dengan latensi tetap L = W siklus dan throughput 1/(W * T_clk), dibanding pengali kombinasional array yang membutuhkan ~W^2 full-adder dengan latensi 1 siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung GCD(42, 30) pada FSMD GCD 8-bit: Siklus 0 (load x=42, y=30); Siklus 1 (x>y -> x=42-30=12, y=30); Siklus 2 (y>x -> y=30-12=18, x=12); Siklus 3 (y>x -> y=18-12=6, x=12); Siklus 4 (x>y -> x=12-6=6, y=6); Siklus 5 (x==y -> selesai, GCD=6!). Hanya dengan 1 subtractor 8-bit, 2 register, dan 4 state FSM, hasil diperoleh dalam 5 siklus. Latihan: Telusuri isi register akumulator 8-bit tiap siklus untuk perkalian tak-bertanda 4-bit `13 * 11` (`1101 * 1011`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengali Booth radix-4 atau pohon Wallace kombinasional berkecepatan tinggi secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara konkret bagaimana FSMD menukar waktu (siklus) dengan luas silikon (jumlah adder).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan bit carry-out (bit ke-(2W+1)) saat menjumlahkan A ke setengah atas akumulator pada shift-and-add tak-bertanda, sehingga carry penjumlahan hilang sebelum digeser kanan.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus FSMD Akumulasi: Filter FIR Sekuensial dan Pengendali Burst Memori</h3></summary>

  <p><strong>Catatan:</strong> Merancang FSMD untuk aplikasi pemrosesan sinyal digital dan manajemen transfer memori berurutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang FSMD untuk filter FIR N-tap dengan 1 unit MAC (Multiply-Accumulate) serta pengendali burst read/write.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur filter FIR N-tap lipat-waktu (time-multiplexed): 1 multiplier + 1 akumulator + ROM koefisien + buffer geser/circular sampel.</li>
    <li>Perhitungan bit-growth akumulator FIR agar bebas saturasi/overflow internal.</li>
    <li>FSMD pengendali burst memori: fase alamat awal, penghitungan panjang burst (`len_cnt`), dan penanganan wait-state.</li>
    <li>Rujukan utama: Gajski (1997), Bab 8; Dally &amp; Harting (2012), Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter FIR sekuensial (folded FIR) adalah FSMD yang mengevaluasi persamaan konvolusi y[n] = sum_{k=0}^{N-1} h[k] * x[n-k] secara berurutan menggunakan tepat 1 unit MAC dalam N siklus per sampel keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk filter FIR N-tap dengan sampel masukan W_x bit dan koefisien W_h bit, lebar akumulator aman adalah W_acc = W_x + W_h + ceil(log2(N)), dan laju sampel maksimum yang didukung pada clock f_clk adalah f_s,max = f_clk / (N + N_overhead).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah filter FIR 16-tap memproses audio 16-bit dengan koefisien 16-bit pada f_clk = 100 MHz. Dengan 1 MAC unit (N = 16 siklus hitung + 2 siklus muat/simpan = 18 siklus per sampel), f_s,max = 100 MHz / 18 = 5,55 MSPS (jauh melampaui 48 kSPS audio, sehingga 1 MAC sudah sangat memadai dan menghemat 15 multiplier!). Lebar akumulator wajib adalah 16 + 16 + ceil(log2(16)) = 36 bit. Latihan: Rancang tabel state (4 state) dan daftar sinyal kendali untuk pengendali burst baca 8-kata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan koefisien filter DSP (Butterworth/Parks-McClellan) secara matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus uji langsung bagi teknik penjadwalan dan resource sharing di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong hasil perkalian ke 16-bit sebelum diakumulasikan dalam loop N-tap, yang menyebabkan galat kuantisasi besar dan overflow.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Kinerja FSMD: Siklus Eksekusi Variabel dan Trade-Off Area versus Latensi</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi efisiensi FSMD dengan latensi bergantung data (data-dependent latency) dibanding FSMD berlatensi tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung latensi terbaik, rata-rata, dan terburuk dari FSMD serta memetakan kurva desain Area-vs-Throughput.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan FSMD berlatensi tetap (fixed-latency, misal shift-and-add W siklus) vs berlatensi variabel (data-dependent, misal GCD Euclidean).</li>
    <li>Kebutuhan protokol `ready/done` pada FSMD berlatensi variabel agar modul pemanggil tidak membaca data prematur.</li>
    <li>Kapan melakukan loop unrolling (membuka sebagian iterasi) vs time-multiplexing.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5 (§5.5–§5.6); Gajski (1997), Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSMD berlatensi variabel adalah arsitektur di mana jumlah siklus clock dari sinyal `start` hingga `done` bergantung pada nilai data masukan (misalnya posisi MSB aktif atau selisih dua operan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput efektif sistem berlatensi variabel mengikuti nilai ekspektasi E[L]: Theta_eff = 1 / (E[L] * T_clk), sedangkan penentuan ukuran buffer/timeout wajib memakai batas kasus terburuk L_worst (contoh pada GCD W-bit berbasis pengurangan: L_worst = 2^W - 1 siklus saat satu operan = 1 dan operan lain = 2^W - 1!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada GCD berbasis pengurangan murni 8-bit, GCD(255, 1) membutuhkan L_worst = 254 siklus pengurangan, padahal rata-ratanya hanya ~12 siklus! Bila sistem mensyaratkan L_worst <= 16 siklus agar memenuhi tenggat waktu nyata, FSMD harus ditingkatkan menggunakan algoritma Binary GCD (Stein) yang memiliki batas terburuk O(2*W) = 16 siklus hanya dengan tambahan shifter sederhana. Latihan: Hitung penghematan waktu terburuk untuk 16-bit GCD antara metode pengurangan murni vs Binary GCD.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjadwalan formal berbasis grafik ketergantungan (DFG) untuk unrolling dan sharing dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis kinerja FSMD Bab 10 dengan algoritma scheduling/allocation pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji FSMD berlatensi variabel hanya dengan beberapa input acak rata-rata dan mengasumsikan modul hilir boleh mengambil hasil setelah jumlah siklus tetap tanpa memeriksa sinyal `done`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penjadwalan (Scheduling) dan Alokasi Sumber Daya di Tingkat RTL</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan metode pemetaan algoritma berarah (Data Flow Graph) ke jadwal siklus clock dan jumlah unit perangkat keras yang optimal.</p>

  <details>
  <summary><h3>A. Data Flow Graph (DFG) dan Analisis Ketergantungan Data</h3></summary>

  <p><strong>Catatan:</strong> Merepresentasikan operasi aritmetika dan ketergantungan antar-variabel sebagai graf berarah asiklik sebelum penjadwalan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun DFG dari ekspresi/algoritma dan membedakan ketergantungan sejati (RAW) dari ketergantungan semu (WAR/WAW).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul DFG (operasi: +, -, *, <) dan sisi berarah (aliran data antar-operasi).</li>
    <li>Ketergantungan sejati Read-After-Write (RAW) yang membatasi urutan eksekusi.</li>
    <li>Ketergantungan semu Write-After-Read (WAR) dan Write-After-Write (WAW) yang dapat dihilangkan dengan SSA (Static Single Assignment).</li>
    <li>Rujukan utama: Gajski (1997), Bab 9 (§9.1–§9.2); Vahid (2010), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data Flow Graph (DFG) adalah graf berarah G = (V, E) di mana setiap simpul v_i in V mewakili operasi fungsional dengan durasi d(v_i) dan setiap sisi e = (v_i, v_j) in E menyatakan bahwa hasil v_i menjadi masukan bagi v_j (ketergantungan RAW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam DFG asiklik, panjang lintasan kritis berjumlah K_crit = max_{p} sum_{v in p} d(v) menentukan batas bawah latensi minimum mutlak L_min >= K_crit siklus tanpa memperhatikan batasan jumlah unit fungsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk persamaan y = (a + b) * (c + d) + (e * f), DFG memiliki 5 simpul: v1=(a+b), v2=(c+d), v3=(e*f), v4=(v1*v2), dan v5=(v4+v3). Jika penjumlahan berdurasi 1 siklus dan perkalian 2 siklus: lintasan v1->v4->v5 memakan 1 + 2 + 1 = 4 siklus, lintasan v2->v4->v5 memakan 4 siklus, dan v3->v5 memakan 2 + 1 = 3 siklus, sehingga K_crit = 4 siklus! Sementara itu, jika variabel `t` ditulis ulang dua kali (WAW), pengubahan ke `t1` dan `t2` (SSA) membebaskan kedua cabang berjalan paralel. Latihan: Gambarkan DFG untuk persamaan diferensial Euler y' = y + 3*x*y*dx + u*dx dan hitung K_crit-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan Control Data Flow Graph (CDFG) dengan percabangan dinamis kompleks pada kompiler HLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi representasi masukan bagi algoritma penjadwalan ASAP, ALAP, dan List Scheduling pada Subbab 11.B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan penggunaan ulang nama variabel sementara yang sama di dalam algoritma sehingga mengira dua operasi independen tidak boleh dieksekusi pada siklus yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penjadwalan ASAP, ALAP, dan Perhitungan Mobility Operasi</h3></summary>

  <p><strong>Catatan:</strong> Menentukan rentang siklus paling awal dan paling lambat bagi setiap operasi DFG untuk menemukan operasi kritis vs operasi fleksibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jadwal ASAP, jadwal ALAP, dan nilai mobility (slack jadwal) setiap simpul dalam DFG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma ASAP (As Soon As Possible): menjadwalkan setiap simpul seawal mungkin begitu seluruh pendahulunya selesai.</li>
    <li>Algoritma ALAP (As Late As Possible): menjadwalkan mundur dari target tenggat latensi L_max.</li>
    <li>Mobility mu(v) = t_ALAP(v) - t_ASAP(v): operasi dengan mu = 0 berada pada jalur kritis jadwal.</li>
    <li>Rujukan utama: Gajski (1997), Bab 9 (§9.3); Vahid (2010), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mobility (kelonggaran jadwal) simpul operasi v adalah selisih antara waktu mulai paling lambat yang diizinkan oleh tenggat latensi L dan waktu mulai paling awal: mu(v) = t_ALAP(v) - t_ASAP(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk simpul v berdurasi d(v) = 1 siklus: t_ASAP(v) = 1 + max_{u in Pred(v)} t_ASAP(u) (dengan t_ASAP = 1 untuk simpul tanpa pendahulu), dan t_ALAP(v) = min_{w in Succ(v)} t_ALAP(w) - 1 (dengan t_ALAP = L untuk simpul tanpa penerus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan DFG dari 11.A dengan durasi tiap operasi = 1 siklus (L_min = 3 siklus karena lintasan kritis v1 -> v4 -> v5 atau v2 -> v4 -> v5 terdiri atas 3 operasi berurutan). Jadwal ASAP: t_ASAP(v1)=1, t_ASAP(v2)=1, t_ASAP(v3)=1, t_ASAP(v4)=2, t_ASAP(v5)=3. Jadwal ALAP untuk L=3: t_ALAP(v5)=3, t_ALAP(v4)=2, t_ALAP(v1)=1, t_ALAP(v2)=1, namun v3 hanya menuju v5 sehingga t_ALAP(v3)=2! Jadi mobility mu(v3) = 2 - 1 = 1 siklus (v3 boleh digeser ke siklus 2 untuk menghemat multiplier tanpa menunda hasil!). Latihan: Hitung ASAP, ALAP, dan mobility untuk DFG 6-operasi dengan L = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>ASAP dan ALAP belum mempertimbangkan batas jumlah unit adder/multiplier yang tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai mobility mu(v) menjadi fungsi prioritas utama pada List Scheduling di Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jadwal ASAP selalu lebih baik daripada ALAP, padahal ASAP menumpuk semua operasi di siklus awal dan memaksa jumlah unit fungsional puncak jauh lebih banyak.</p>

  </details>

  <details>
  <summary><h3>C. Penjadwalan Terkendala Sumber Daya (List Scheduling)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun jadwal eksekusi DFG ketika jumlah unit ALU atau multiplier dibatasi oleh anggaran luas silikon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan algoritma List Scheduling berbasis prioritas mobility untuk memperoleh latensi minimum di bawah kendala jumlah sumber daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan masalah Resource-Constrained Scheduling: batas maksimum M_k unit untuk tiap tipe operator k.</li>
    <li>Langkah List Scheduling per siklus: kumpulkan simpul siap (ready list), urutkan berdasarkan prioritas (mobility terkecil lebih dulu), dan jadwalkan hingga M_k penuh.</li>
    <li>Analisis dampak pengurangan 1 multiplier terhadap kenaikan total siklus eksekusi.</li>
    <li>Rujukan utama: Gajski (1997), Bab 9 (§9.4); Dally &amp; Harting (2012), Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>List Scheduling adalah algoritma heuristik penjadwalan siklus-demi-siklus di bawah batasan jumlah sumber daya (M_k) yang memilih operasi dari himpunan siap-eksekusi berdasarkan prioritas kelonggaran jadwal terkecil (minimum mobility).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas bawah teoretis latensi di bawah kendala M_k unit untuk N_k operasi bertipe k masing-masing berdurasi d_k adalah L >= max(K_crit, max_k ceil(N_k * d_k / M_k)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: DFG 11.B (durasi 1 siklus per operasi: 2 penjumlahan v1,v2,v5 dan 2 perkalian v3,v4) dibatasi hanya boleh memakai 1 adder dan 1 multiplier! Siklus 1: ready={v1(+), v2(+), v3(*)}. Karena M_add=1, v1 (mu=0) dipilih, v2 ditunda; M_mul=1 memilih v3 (satu-satunya '*' yang ready). Siklus 2: ready={v2(+)}; v2 dijadwalkan di adder. Siklus 3: ready={v4(*)}; v4 dijadwalkan di multiplier. Siklus 4: ready={v5(+)}; v5 dijadwalkan di adder. Total latensi hanya naik dari 3 menjadi 4 siklus, sementara biaya hardware turun separuh (1 adder + 1 multiplier)! Latihan: Jadwalkan DFG yang sama jika tersedia 2 adder dan 1 multiplier.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formulasi Integer Linear Programming (ILP) eksak untuk ratusan simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil jadwal siklus dari Subbab 11.C langsung menentukan masa hidup variabel untuk alokasi register pada Subbab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih operasi yang mobility-nya lebih besar terlebih dahulu saat kuota sumber daya penuh, yang langsung mendorong operasi jalur kritis melewati tenggat latensi.</p>

  </details>

  <details>
  <summary><h3>D. Alokasi Register (Left-Edge Algorithm) dan Binding Unit Fungsional</h3></summary>

  <p><strong>Catatan:</strong> Meminimalkan jumlah register datapath dan multiplexer interkoneksi dengan memanfaatkan masa hidup variabel yang tidak bertumpangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat diagram interval hidup (lifetime chart) variabel terjadwal dan menerapkan Left-Edge Algorithm untuk alokasi register minimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi masa hidup (lifetime) variabel: dari siklus ditulis hingga siklus terakhir dibaca.</li>
    <li>Left-Edge Algorithm pada grafik interval: mengurutkan interval berdasarkan waktu lahir lalu mengisi register serapat mungkin.</li>
    <li>Binding unit fungsional dan pengaruhnya terhadap jumlah multiplexer masukan.</li>
    <li>Rujukan utama: Gajski (1997), Bab 10 (§10.1–§10.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Left-Edge Algorithm adalah algoritma eksak berwaktu polinomial untuk mewarnai grafik interval masa hidup variabel pada jadwal non-siklik sehingga jumlah register fisik yang dibutuhkan tepat sama dengan kepadatan maksimum variabel hidup bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika K_max adalah jumlah maksimum variabel yang hidup secara bersamaan di antara batas siklus mana pun pada jadwal, maka jumlah register minimum mutlak adalah R_min = K_max; pengikatan (binding) variabel ke register yang sama hanya sah jika interval hidupnya saling lepas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari jadwal 4-siklus di 11.C (masukan a..f tersedia sepanjang siklus atau dari port), variabel antara yang dihasilkan adalah v1 (lahir akhir S1, mati S3), v3 (lahir akhir S1, mati S4), v2 (lahir akhir S2, mati S3), dan v4 (lahir akhir S3, mati S4). Pada interval [S1..S2] hidup {v1, v3}; pada [S2..S3] hidup {v1, v2, v3} (kepadatan = 3); pada [S3..S4] hidup {v3, v4}. Dengan Left-Edge: R1 menampung v1 [1..3] lalu v4 [3..4]; R2 menampung v3 [1..4]; R3 menampung v2 [2..3]. Total hanya butuh 3 register untuk 4 variabel antara! Latihan: Lakukan binding 2 buah multiplier terhadap 4 operasi perkalian agar jumlah port mux masukan minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk jadwal berulang (loop) di mana masa hidup melingkar (circular lifetime), diperlukan pewarnaan grafik melingkar di luar Left-Edge standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bagaimana mux datapath pada Bab 9.D muncul secara sistematis dari proses binding.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua variabel ke satu register hanya karena tidak pernah ditulis di siklus yang sama, padahal variabel pertama masih dibutuhkan pada siklus lebih akhir (tumpang tindih waktu baca).</p>

  </details>

  <details>
  <summary><h3>E. Resource Sharing versus Loop Unrolling dan Operation Chaining</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga transformasi arsitektur RTL untuk menyeimbangkan frekuensi clock, latensi, dan luas silikon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan melakukan resource sharing, loop unrolling, atau operation chaining berdasarkan anggaran T_clk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operation chaining: mengeksekusi 2+ operasi berurutan dalam 1 siklus jika tunda gabungannya masih <= T_clk - t_su - t_c-q.</li>
    <li>Resource sharing: memakai ulang 1 unit lambat/besar di siklus berbeda (menghemat unit, menambah mux).</li>
    <li>Loop unrolling faktor U: menggandakan tubuh loop untuk menaikkan throughput U kali dengan biaya luas ~U kali.</li>
    <li>Rujukan utama: Vahid (2010), Bab 5 (§5.6); Gajski (1997), Bab 9 (§9.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operation chaining adalah teknik menggabungkan dua atau lebih operasi DFG yang saling bergantung secara kombinasional di dalam satu siklus clock yang sama tanpa menyisipkan register perantara apabila total tundanya masih muat dalam periode clock T_clk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Chaining k operasi berurutan sah bila sum_{j=1}^{k} t_op,j <= T_clk - t_c-q - t_su - t_uncert; sementara itu, resource sharing 2 adder W-bit menjadi 1 adder menghemat luas 1 adder tetapi menambah 2 buah mux 2:1 selebar W bit dan menambah tunda kritis sebesar t_mux2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T_clk = 10 ns (100 MHz, overhead register 0,6 ns -> anggaran logika 9,4 ns), sebuah adder 16-bit memakan 1,8 ns dan komparator 16-bit memakan 1,5 ns. Dengan chaining (`(a + b) > thresh`), total tunda hanya 3,3 ns <= 9,4 ns sehingga bisa diselesaikan dalam 1 siklus (menghemat 1 register 16-bit dan 1 siklus latensi). Sebaliknya, pada resource sharing adder kecil 8-bit, menambah 2 mux 2:1 di FPGA sering kali memakan jumlah LUT yang hampir sama dengan adder kedua itu sendiri! Latihan: Hitung speedup throughput dan kenaikan luas saat filter FIR 8-tap di-unroll sebagian dengan faktor U = 2 dan U = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas unrolling otomatis pada kompiler perangkat lunak atau HLS pragmas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan penjadwalan FSMD sebelum beralih ke pipelining penuh pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan resource sharing untuk operator murah (seperti adder 4-bit atau mux kecil) di FPGA/ASIC sehingga biaya multiplexer dan routing justru lebih mahal dan lebih lambat daripada memakai dua operator terpisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teknik Pipelining pada Desain RTL</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara memecah jalur data panjang menjadi beberapa tahap pipa berregister untuk melipatgandakan frekuensi clock dan throughput.</p>

  <details>
  <summary><h3>A. Prinsip Pipelining RTL: Latensi, Throughput, Initiation Interval, dan Speedup</h3></summary>

  <p><strong>Catatan:</strong> Memformalkan perbedaan mendasar antara waktu penyelesaian satu tugas (latensi) dan laju penyelesaian aliran tugas (throughput).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung f_max, latensi, dan throughput pipeline K-tahap serta memahami batas speedup akibat ketidakseimbangan tahap dan overhead register.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan jalur kombinasional total T_comb menjadi K tahap dengan tunda maksimal tiap tahap t_stage,max.</li>
    <li>Peran overhead register t_reg = t_c-q + t_su pada setiap tahap pipa (membatasi K optimal).</li>
    <li>Initiation Interval (II = 1 untuk pipeline penuh) dan waktu pengisian pipa (pipeline fill latency).</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 3 (§3.5.4); Dally &amp; Harting (2012), Bab 23 (§23.1–§23.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pipelining RTL adalah teknik penyisipan lapisan register sinkron melintasi jalur data (feedforward cut-set) agar beberapa paket data yang berbeda dapat diproses secara tumpang tindih pada tahap yang berlainan di setiap siklus clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk logika total T_comb yang dibagi sempurna menjadi K tahap dengan overhead register t_reg = t_c-q + t_su: periode clock baru T_clk,pipe = (T_comb / K) + t_reg, latensi total menjadi T_lat = K * T_clk,pipe = T_comb + K * t_reg (sedikit naik!), sedangkan throughput puncak naik menjadi Theta = 1 / ((T_comb / K) + t_reg) (speedup mendekati K bila T_comb >> K * t_reg).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit komputasi koordinat memiliki T_comb = 6,0 ns dan t_reg = 0,3 ns. Tanpa pipeline, T_clk = 6,3 ns (f_max = 158,7 MHz, Theta = 158,7 MSPS). Jika dipecah rata menjadi K = 4 tahap (1,5 ns/tahap), maka T_clk,pipe = 1,5 + 0,3 = 1,8 ns (f_max = 555,6 MHz, speedup throughput = 3,5x!), sementara latensi satu sampel justru naik sedikit dari 6,3 ns menjadi 4 * 1,8 = 7,2 ns. Latihan: Tentukan K di mana speedup mencapai setengah dari batas asimtotiknya untuk T_comb = 6,0 ns dan t_reg = 0,3 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pipeline instruksi CPU (IF/ID/EX/MEM/WB) secara mendalam melainkan berfokus pada datapath RTL umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan persamaan setup dari Bab 3.A untuk membuktikan batas penurunan T_clk.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pipelining mempercepat latensi pemrosesan satu data tunggal (padahal latensi waktu justru bertambah sebesar K * t_reg akibat overhead flip-flop).</p>

  </details>

  <details>
  <summary><h3>B. Penyisipan Register Pipa (Feedforward Cut-Set) dan Penyeimbangan Tunda</h3></summary>

  <p><strong>Catatan:</strong> Menjamin seluruh cabang paralel dalam datapath memperoleh jumlah tahap register yang persis sama agar data tidak keluar dari sinkronisasi siklus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan feedforward cut-set pada diagram blok datapath bercabang serta menyeimbangkan jalur pintas (delay matching).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cut-set pada graf datapath: memisahkan masukan dari keluaran sehingga setiap lintasan dari input ke output melintasi tepat 1 potongan tambahan.</li>
    <li>Delay balancing register: menyisipkan register pengimbang pada jalur bypass atau koefisien agar data tiba bersamaan di tahap penggabungan.</li>
    <li>Penyeimbangan tunda antar-tahap agar tidak ada satu tahap lambat yang membatasi seluruh f_max.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 23 (§23.2); Parhi / Leiserson &amp; Saxe (1991).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Feedforward cut-set adalah partisi graf rangkaian asiklik menjadi dua himpunan simpul (hulu dan hilir) di mana seluruh sisi yang melintasi batas partisi mengarah dari hulu ke hilir; menambahkan 1 register pada setiap sisi cut-set mempertahankan ekuivalensi fungsional masukan-keluaran dengan tambahan latensi tepat +1 siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika operasi y = (a * b) + c di-pipeline dengan 2 register di jalur pengali (latensi 2 siklus) sementara sinyal `c` tidak melalui pengali, maka jalur `c` wajib diberi register pengimbang sebanyak L_match = L_cabang_lambat - L_cabang_cepat = 2 - 0 = 2 tingkat register.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit koreksi warna menghitung `out = gain * pix + offset` dengan pengali 3-siklus (tahap M1, M2, M3) dan penjumlah 1-siklus (tahap A1). Jika `offset` langsung dihubungkan ke A1 tanpa register pengimbang, `offset` dari piksel ke-(n+3) akan dijumlahkan dengan hasil `gain * pix` dari piksel ke-n! Dengan menyisipkan 3 register pipa berurutan pada jalur `offset` (sehingga berada pada cut-set yang sama), `offset[n]` tiba di A1 persis bersamaan dengan produk `gain[n] * pix[n]`. Latihan: Gambar posisi 3 cut-set pada datapath `y = (a*b) + (c+d)` jika perkalian berdurasi 3 ns dan tiap penjumlahan berdurasi 1 ns pada target T_clk = 1,5 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemindahan register melewati loop umpan balik dibahas pada Bab 13 (Retiming).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat struktural sebelum mengelola stall dan bubble di Subbab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh register pipa hanya di cabang utama yang lambat dan lupa menyisipkan register pengimbang di sinyal samping (`valid`, `tag`, `offset`, atau `last`), yang merusak keselarasan paket data.</p>

  </details>

  <details>
  <summary><h3>C. Penanganan Hazard Struktural, Hazard Data (RAW), dan Forwarding pada Pipeline RTL</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi ketergantungan ketika sebuah pipeline RTL mengolah indeks atau akumulator yang saling bergantung antar-siklus berdekatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi hazard struktural dan hazard data RAW dalam pipeline RTL serta merancang jalur forwarding atau interlocking.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hazard struktural: dua tahap pipeline mencoba mengakses satu memori/port register file yang sama secara bersamaan.</li>
    <li>Hazard data Read-After-Write (RAW): tahap awal membaca nilai variabel sebelum tahap hilir sempat menuliskannya kembali.</li>
    <li>Resolusi RAW: pipeline stall (menunggu jarak D siklus) vs bypass/forwarding jalur data dari keluaran tahap hilir langsung ke masukan ALU.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 7 (§7.5); Dally &amp; Harting (2012), Bab 23.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hazard data Read-After-Write (RAW) pada pipeline RTL terjadi ketika operasi di tahap hulu membutuhkan hasil operasi sebelumnya yang masih berada di tahap hilir pipeline dan belum ditulis ke register tujuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika jarak antara tahap pembacaan operan dan tahap penulisan hasil adalah Delta_stage siklus, maka tanpa forwarding diperlukan stall selama Delta_stage siklus per ketergantungan; dengan jalur forwarding dari keluaran tahap eksekusi ke masukan tahap eksekusi, penalti stall turun menjadi 0 siklus (untuk latensi eksekusi 1 siklus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pipeline histogram membaca RAM 1-port untuk `hist[bin] <= hist[bin] + 1` (Tahap 1: Read RAM, Tahap 2: Add +1, Tahap 3: Write RAM). Jika dua piksel berturutan jatuh pada `bin` yang sama (RAW jarak 1 dan jarak 2), pembacaan RAM mengembalikan nilai lama! Solusinya: (1) memakai dual-port RAM (mengatasi hazard struktural baca+tulis bersamaan) DAN (2) memasang komparator `bin_s1 == bin_s2` dan `bin_s1 == bin_s3` dengan mux forwarding dari Tahap 2 &amp; Tahap 3 ke keluaran baca RAM sehingga `hist[bin]` terbarui setiap siklus tanpa stall! Latihan: Hitung penurunan throughput jika histogram di atas hanya memakai stall 2 siklus tanpa forwarding pada aliran piksel konstan `bin = 5`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hazard kontrol cabang instruksi CPU (branch predictor, BTB) secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep bypass 1-siklus dari Bab 9.E ke pipeline multi-tahap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan forwarding hanya dari tahap paling akhir (Writeback) tetapi melupakan hasil antara di tahap tengah (Execute/Memory) yang jaraknya hanya 1 siklus.</p>

  </details>

  <details>
  <summary><h3>D. Pengendalian Aliran Pipeline: Stall Global, Bubble Insertion, dan Flush Bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Mengelola pembekuan sementara (stall), penyisipan gelembung kosong (`valid = 0`), dan pembatalan data salah jalur (flush) pada pipeline.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mekanisme stall global vs per-stage dan mengimplementasikan bubble serta flush dengan benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stall global: sinyal `!stall` dihubungkan ke pin `enable` seluruh tahap register pipa secara serentak.</li>
    <li>Bubble insertion: mengosongkan tahap hulu dengan menyuntikkan bit `valid = 0` sementara tahap hilir tetap maju.</li>
    <li>Flush bersyarat: membersihkan bit `valid` di tahap tertentu menjadi `0` ketika terjadi pembatalan (abort/exception).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 23 (§23.3); Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bubble (gelembung) dalam pipeline adalah slot tahap pipa yang ditandai oleh bit kendali `valid = 0` sehingga datanya bergerak maju mengikuti clock tanpa memengaruhi state permanen, memori, maupun keluaran sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pipeline K-tahap dengan sinyal `stall_req` dari tahap ke-j: dalam mode stall global, seluruh register tahap 1..K dibekukan (`en = !stall_req`); dalam mode bubble-drain, hanya tahap 1..j yang dibekukan sedangkan tahap j+1..K terus maju dan tahap j+1 menerima `valid_next = 0`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pipeline 4-tahap (S1->S2->S3->S4) mengirim hasil ke unit hilir yang terkadang sibuk (`out_ready == 0`). Jika kita memakai stall global (`pipe_en = out_ready || !valid_s4`), saat S4 penuh dan `out_ready == 0`, seluruh tahap S1–S4 membeku bersamaan; namun bila S4 kosong (`valid_s4 == 0`), S1–S3 tetap boleh bergeser maju mengisi ruang kosong di S4 (menguras bubble tanpa membuang throughput!). Penting: bit `valid` wajib di-reset ke `0`, sedangkan register data besar tidak wajib di-reset jika dikawal oleh `valid`. Latihan: Tentukan kondisi `en_i` untuk masing-masing tahap 1..4 jika S2 mengalami stall sementara S3 dan S4 tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan backpressure tanpa jalur kombinasional `stall` jarak jauh (skid buffer) dibahas pada Bab 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi elastic pipeline di Bab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membekukan seluruh data di pipeline (`en = 0`) tetapi lupa membekukan sinyal `valid` (atau sebaliknya, membiarkan register data ditimpa saat stall sementara `valid` ditahan).</p>

  </details>

  <details>
  <summary><h3>E. Pipeline Berbasis Valid/Enable Berjalan dan Pemeliharaan Urutan Paket</h3></summary>

  <p><strong>Catatan:</strong> Mengawal data yang mengalir di dalam pipeline dengan metadata pengenal (`valid`, `sop/eop`, `tag`) agar tidak perlu mereset seluruh datapath.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pipeline aliran paket dengan sinyal samping `valid` dan `last` serta menjamin urutan keluaran tetap teratur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghematan luas dan fanout reset: hanya flip-flop `valid` (1 bit/tahap) yang memerlukan reset; register datapath 64/128-bit tidak di-reset.</li>
    <li>Propagasi metadata paket (`valid`, `last`, `keep`, `id`) sejajar dengan jalur data di setiap tahap pipa.</li>
    <li>Menjaga in-order completion ketika cabang pipeline memiliki latensi berbeda (misal jalur bypass cepat vs jalur lambat).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 23; Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Valid-pipelined datapath adalah arsitektur pipeline di mana setiap tahap menyertakan satu flip-flop kontrol `valid_i` yang ikut bergeser bersama payload data; operasi penulisan efek samping hanya diizinkan bila `valid_i == 1`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan membatasi reset hanya pada K flip-flop `valid` alih-alih seluruh K * W flip-flop datapath, beban fanout jaringan reset berkurang sebesar faktor (W + 1) — misalnya untuk W = 128 bit dan K = 6 tahap, jumlah FF ter-reset turun dari 774 menjadi hanya 6 FF!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mesin hash/enkripsi 128-bit memiliki 10 tahap pipeline (1.280 FF datapath + 10 FF `valid` + 10 FF `last`). Dengan hanya mereset 10 FF `valid` menjadi `0` saat startup, tidak ada data sampah yang dianggap valid di keluaran, sementara fanout sinyal `rst_n` berkurang > 99% sehingga mudah memenuhi timing recovery reset dan menghemat routing di FPGA/ASIC. Latihan: Tunjukkan apa yang terjadi bila satu paket berjalan di jalur cepat 2-siklus dan paket berikutnya di jalur lambat 4-siklus tanpa tag urutan atau delay matching.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reorder buffer (ROB) untuk eksekusi out-of-order penuh pada CPU.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi dari pipeline internal berbasis `valid` menuju antarmuka eksternal `valid/ready` pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai register data (misal `data == 0`) sebagai penanda paket kosong, yang gagal total begitu payload data sah kebetulan bernilai nol.</p>

  </details>

  <details>
  <summary><h3>F. Pipeline Berumpan-Balik Parsial, Loop-Carried Dependence, dan C-Way Interleaving</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada kasus ketika aliran data pipa memiliki lintasan umpan-balik siklik (loop-carried dependence) berjarak iterasi d.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis batasan throughput pada pipeline RTL yang memiliki lintasan umpan-balik siklik (loop-carried dependence) melalui perhitungan Minimum Initiation Interval (MII) dan teknik C-way interleaving untuk memulihkan utilitas jalur pipa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi jarak ketergantungan iterasi (dependence distance d) dan latensi lintasan siklik (L_loop) pada pipeline berumpan-balik</li>
    <li>Penurunan batas Minimum Initiation Interval (MII = max(ceil(L_loop / d), 1)) dan dampaknya terhadap efisiensi pipeline</li>
    <li>Teknik C-way interleaving (multithreading perangkat keras atau pemrosesan C kanal independen bergiliran) untuk mengisi slot tunggu lintasan balik</li>
    <li>Trade-off penambahan bank register status untuk C kanal terhadap peningkatan throughput hingga 100% (MII efektif = 1)</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 23; Harris &amp; Harris (2021), Bab 7 (§7.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pipeline berumpan-balik parsial adalah arsitektur pipa k-tahap di mana keluaran tahap m (m <= k) dirutekan kembali ke masukan tahap n (n < m) melalui register pipa, sehingga membentuk lintasan siklik (loop-carried dependence) berlatensi L_loop = (m - n + 1) siklus clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minimum Initiation Interval untuk aliran data tunggal dengan satu lintasan balik: MII = max(ceil(L_loop / d), 1), dengan d adalah jarak iterasi ketergantungan. Efisiensi throughput efektif dengan MII > 1 tanpa interleaving: Eta = 1 / MII.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Akumulator floating-point 3-tahap (L_loop = 3 siklus) menjumlahkan satu larik berurutan (d = 1). Tanpa interleaving, hasil penjumlahan baru tersedia setiap 3 siklus (MII = 3, efisiensi throughput Eta = 1/3 = 33,3%). Dengan memecah larik menjadi C = 3 akumulator parsial independen (sum0, sum1, sum2) yang disisipkan bergiliran tiap siklus, jarak efektif menjadi d = 3 sehingga MII = ceil(3/3) = 1 dan efisiensi throughput naik menjadi 100%. Latihan: Hitung MII dan jumlah kanal interleaving C minimum yang dibutuhkan agar suatu filter IIR 4-tahap (L_loop = 4, d = 1) mencapai throughput 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mikroarsitektur forwarding dan penjadwalan aliran pada level RTL. Tidak membahas optimasi layout routing fisik kabel bypass panjang (Buku 08) ataupun analisis STA rinci lintas corner (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan hazard RAW pada Subbab 12.C dengan fokus khusus pada ketergantungan siklik lintas-iterasi dan menjadi landasan langsung bagi teknik C-slow retiming pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Prioritas multiplexer forwarding yang keliru ketika dua tahap berurutan sama-sama menulis ke register tujuan yang sama (seharusnya tahap yang lebih muda menang), serta melupakan dampak tunda multiplexer forwarding yang sering kali justru menjadi jalur kritis baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Retiming, C-Slow Retiming, dan Optimasi Jalur Kritis RTL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transformasi formal pemindahan posisi register melintasi blok logika kombinasional untuk memangkas periode clock tanpa mengubah perilaku siklus masukan-keluaran.</p>

  <details>
  <summary><h3>A. Teorema Retiming Leiserson-Saxe: Pemindahan Register Tanpa Mengubah Fungsi I/O</h3></summary>

  <p><strong>Catatan:</strong> Memformalkan aturan matematis bagaimana register dapat digeser maju atau mundur melewati gerbang kombinasional secara sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan fungsi retiming r(v) pada graf rangkaian untuk memverifikasi keabsahan pemindahan register tanpa mengubah fungsi sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi graf rangkaian G = (V, E, d, w) dengan w(e) = jumlah register pada sisi e dan d(v) = tunda simpul v.</li>
    <li>Persamaan bobot register baru: w_r(e) = w(e) + r(v) - r(u) untuk sisi e = (u -> v).</li>
    <li>Invarian siklus tertutup: jumlah register pada setiap loop tertutup C selalu konstan (w_r(C) = w(C)).</li>
    <li>Rujukan utama: Leiserson &amp; Saxe (1991), §2–§3 (Lemma 1 &amp; Corollary 2); Dally &amp; Harting (2012), Bab 23.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Retiming adalah transformasi graf rangkaian sinkron yang menetapkan bilangan bulat lag r(v) in Z pada setiap simpul kombinasional v dan mengubah jumlah register pada tiap sisi e = (u -> v) menjadi w_r(e) = w(e) + r(v) - r(u) dengan syarat w_r(e) >= 0 untuk seluruh sisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap lintasan berarah p dari u ke v, bobot register baru memenuhi w_r(p) = w(p) + r(v) - r(u); khususnya pada setiap siklus tertutup C (di mana u = v), r(v) - r(u) = 0 sehingga total register dalam loop selalu kekal: w_r(C) = w(C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur terdiri dari simpul A (tunda 4 ns) -> simpul B (tunda 4 ns) -> simpul C (tunda 1 ns), dengan 1 register berada setelah C (w(A->B)=0, w(B->C)=0, w(C->out)=1; jalur kritis = 4+4+1 = 9 ns). Dengan menggeser register dari C->out mundur ke antara A dan B (di depan masukan B) menggunakan lag r(C) = +1, r(B) = +1, r(A) = 0 (dan r(host) = 0): maka w_r(A->B) = 0 + 1 - 0 = 1, w_r(B->C) = 0 + 1 - 1 = 0, dan w_r(C->out) = 1 + 0 - 1 = 0! Kini jalur kritis terpotong dari 9 ns menjadi max(4 ns, 4+1 = 5 ns), naik kecepatan 1,8x tanpa menambah satu pun register! Latihan: Uji apakah penugasan r(A)=1, r(B)=0 pada contoh tersebut menghasilkan w_r(e) < 0 (ilegal).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemecahan sistem pertidaksamaan Bellman–Ford/MILP retiming di dalam alat sintesis (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis bagi penyeimbangan jalur (13.B) dan C-slow retiming (13.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan register hanya di salah satu cabang masukan suatu gerbang 2-input tanpa memindahkan register di cabang masukan lainnya, yang merusak keselarasan waktu antar-operan.</p>

  </details>

  <details>
  <summary><h3>B. Penyeimbangan Jalur Kritis pada Rangkaian Feedforward dan Umpan Balik</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan retiming secara manual di tingkat RTL untuk meratakan beban kombinasional yang timpang antar-tahap pipa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi ketimpangan tahap pipa dan merelokasi batas blok logika di RTL guna memaksimalkan f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola umum ketidakseimbangan RTL: tahap pertama berat (misal 4,2 ns) diikuti tahap kedua ringan (0,8 ns).</li>
    <li>Retiming maju (forward retiming: memindahkan register dari masukan ke keluaran blok) vs retiming mundur (backward retiming).</li>
    <li>Dampak retiming terhadap jumlah register total: memindahkan register melintasi gerbang fan-in > 1 dapat mengurangi FF, sedangkan melintasi fan-out > 1 dapat menambah FF.</li>
    <li>Rujukan utama: Leiserson &amp; Saxe (1991), §4–§5; Weste &amp; Harris (2011), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Backward retiming adalah teknik menarik register dari sisi keluaran suatu fungsi ber-fan-in besar ke seluruh sisi masukannya (atau memindahkan sub-blok logika dari tahap lambat ke tahap cepat setelah register) untuk menyamakan tunda kedua tahap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua tahap berurutan memiliki tunda kombinasional t_1 dan t_2 dengan t_1 > t_2, memindahkan sub-blok bertunda delta_t dari tahap 1 ke seberang register menuju tahap 2 menghasilkan tunda siklus kritis baru T_crit = max(t_1 - delta_t, t_2 + delta_t) yang minimum saat delta_t ~ (t_1 - t_2)/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit enkripsi melakukan `AddKey (1,0 ns) -> SBox (2,8 ns)` di Tahap 1 (total 3,8 ns) dan hanya `XOR (0,4 ns)` di Tahap 2 (total 0,4 ns), sehingga T_clk,min ~ 3,8 ns + t_reg. Dengan memindahkan `SBox` melewati register ke Tahap 2 (atau menggeser register ke antara `AddKey` dan `SBox`), Tahap 1 menjadi `AddKey` (1,0 ns) dan Tahap 2 menjadi `SBox -> XOR` (3,2 ns), atau bahkan membelah SBox menjadi 2 sub-tahap sehingga kedua tahap seimbang di ~2,1 ns (f_max naik dari ~245 MHz ke ~415 MHz). Latihan: Bandingkan jumlah FF sebelum dan sesudah retiming pada gerbang AND 4-input yang diikuti 1 FF (forward -> backward).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas register retiming otomatis oleh alat sintesis seperti `set_optimize_registers` (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik pipelining Bab 12 ketika batas antar-tahap awal belum optimal.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan backward retiming melewati titik percabangan besar tanpa menghitung lonjakan jumlah flip-flop yang bisa menggandakan luas dan daya clock.</p>

  </details>

  <details>
  <summary><h3>C. Iteration Bound pada Loop Umpan Balik dan Batas Fundamental Retiming</h3></summary>

  <p><strong>Catatan:</strong> Menentukan frekuensi tertinggi yang secara matematis tidak dapat dilampaui oleh retiming maupun pipelining biasa akibat adanya siklus umpan balik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung iteration bound T_inf dari graf DFG berumpan-balik dan merancang transformasi algoritmik (look-ahead) untuk menembusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa retiming tidak dapat mengubah rasio D_C / L_C pada siklus tertutup C.</li>
    <li>Perhitungan Iteration Bound: T_inf = max_{loop C} (D_C / L_C).</li>
    <li>Cara menembus iteration bound: transformasi look-ahead (unfolding/scattered look-ahead) untuk menggandakan L_C pada loop IIR/akumulator.</li>
    <li>Rujukan utama: Leiserson &amp; Saxe (1991), §2; Dally &amp; Harting (2012), Bab 23.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Iteration bound (T_inf) adalah batas bawah teoretis periode clock yang dapat dicapai oleh retiming semata pada sistem berumpan-balik, ditentukan oleh rasio maksimum antara total tunda operasi (D_C) dan jumlah register (L_C) di seluruh loop tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_inf = max_{C in Loops} ( sum_{v in C} d(v) / sum_{e in C} w(e) ). Untuk filter IIR orde-1 y[n] = a*y[n-1] + x[n] dengan t_mul = 3 ns dan t_add = 1 ns serta w(loop) = 1 register, T_inf = (3 + 1)/1 = 4 ns; dengan 1-step look-ahead y[n] = a^2*y[n-2] + a*x[n-1] + x[n], loop kini memiliki 2 register sehingga T_inf turun menjadi 4/2 = 2 ns!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kontroler PID digital memiliki loop umpan balik yang memuat 1 pengali (2,5 ns), 1 penjumlah (1,2 ns), dan 1 mux saturasi (0,5 ns) dengan total 1 register di dalam loop. Iteration bound-nya adalah T_inf = (2,5 + 1,2 + 0,5) / 1 = 4,2 ns (+ t_reg = 0,3 ns -> 4,5 ns, f_max <= 222 MHz). Menambah 10 register pipa di luar loop tidak akan menaikkan f_max melewati 222 MHz kecuali loop diubah memakai look-ahead atau C-slow! Latihan: Hitung T_inf untuk graf dengan dua loop yang saling berbagi adder: Loop 1 (D=6 ns, L=2) dan Loop 2 (D=5 ns, L=1).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap filter IIR orde tinggi dengan scattered look-ahead dibahas di literatur DSP khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batasan fisik dari konsep sistem feedback Bab 1.E dan menjadi motivasi langsung C-slow retiming pada Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha keras memecah loop umpan balik 1-register menjadi beberapa tahap pipeline di RTL tanpa menyadari bahwa menyisipkan register baru ke dalam loop mengubah fungsi transfer z^-1 menjadi z^-2.</p>

  </details>

  <details>
  <summary><h3>D. Teknik C-Slow Retiming untuk Meningkatkan Throughput dan Multi-Threading</h3></summary>

  <p><strong>Catatan:</strong> Menggandakan seluruh register dalam rangkaian menjadi C kali lipat lalu merelokasikannya agar C aliran data independen dapat diproses bergantian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan transformasi C-slow retiming pada desain berumpan-balik untuk menaikkan f_max hingga ~C kali lipat untuk C aliran independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur C-slow: mengganti setiap register tunggal menjadi rantai C buah register seri, lalu menjalankan retiming standar.</li>
    <li>Konsekuensi fungsional: rangkaian kini mengeksekusi C aliran data (thread/channel) independen secara interleaved (siklus 0 -> ch0, siklus 1 -> ch1, ...).</li>
    <li>Aplikasi nyata: prosesor barrel-multithreaded (C-thread CPU), enkripsi CBC multi-stream, dan filter IIR multi-kanal.</li>
    <li>Rujukan utama: Leiserson &amp; Saxe (1991), §6; Dally &amp; Harting (2012), Bab 23.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C-slow retiming adalah teknik mengganti setiap elemen penyimpan pada rangkaian sinkron dengan C buah register berurutan (mengalikan w(e) dengan C), lalu meretiming register tambahan tersebut ke seluruh jalur kombinasional untuk melayani C aliran data independen secara interleaving.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah transformasi C-slow, iteration bound pada setiap loop menyusut C kali lipat menjadi T_inf,C = max_C (D_C / (C * L_C)) = T_inf / C, sehingga frekuensi clock dapat naik mendekati C * f_max,awal dan throughput agregat dari C kanal naik hingga C kali lipat (sementara throughput per kanal tunggal tetap 1/C dari f_clk baru).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mesin enkripsi AES mode CBC memiliki umpan balik 1-register di loop blok 128-bit dengan tunda total 10 ns (f_max = 100 MHz, throughput 12,8 Gbps). Karena mode CBC bergantung pada blok sebelumnya, satu stream tidak bisa di-pipeline biasa. Dengan menerapkan 4-slow retiming (4 register per loop -> 4 tahap pipa di dalam loop), f_clk melonjak menjadi ~380 MHz sehingga server dapat mengenkripsi 4 koneksi TLS independen secara bergantian dengan throughput agregat 4 * (380/4) * 128 = 48,6 Gbps! Latihan: Jelaskan mengapa 4-slow retiming tidak membantu mempercepat latensi jika hanya ada 1 aliran data tunggal yang tersedia.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan thread OS atau koherensi cache prosesor multi-core.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi elegan untuk menembus batas iteration bound Bab 13.C pada aplikasi multi-kanal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan C-slow retiming pada modul tanpa memberi tag atau pemisahan state/memori untuk C aliran yang berbeda, sehingga data antar-kanal saling bercampur.</p>

  </details>

  <details>
  <summary><h3>E. Batasan Praktis Retiming: Inisialisasi Reset dan Keterlacakan Verifikasi</h3></summary>

  <p><strong>Catatan:</strong> Mengantisipasi masalah nyata ketika register hasil retiming tidak lagi memiliki padanan 1-ke-1 dengan sinyal spesifikasi awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai reset ekuivalen saat meretiming register secara manual di RTL dan menjaga keterbacaan titik uji verifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan keadaan awal (reset state): memindahkan register melewati gerbang AND/OR/INV mengubah nilai reset register baru!</li>
    <li>Mengapa alat sintesis kadang gagal meretiming register yang memiliki reset asinkron atau atribut `dont_touch`.</li>
    <li>Dampak retiming pada formal equivalence checking (LEC) dan debugging waveform.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 5; Leiserson &amp; Saxe (1991), §2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi reset pada retiming adalah syarat bahwa nilai inisialisasi flip-flop hasil pergeseran melewati logika kombinasional harus menghasilkan vektor keluaran awal yang identik pada siklus ke-0 setelah reset dilepas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua register ber-reset (Q1_rst, Q2_rst) digeser maju melewati sebuah fungsi kombinasional f(Q1, Q2) menjadi 1 register keluaran Q_out, maka nilai reset register baru wajib bernilai Q_out_rst = f(Q1_rst, Q2_rst); sebaliknya, backward retiming dari 1 register ber-reset ke k masukan sering kali tidak memiliki solusi nilai reset unik bila f tidak bijektif!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua register ber-reset `A_rst = 1` dan `B_rst = 0` masuk ke gerbang `Y = A AND B`, lalu digeser maju melewati gerbang AND menjadi 1 register `Y_reg`. Saat reset, nilai awal `Y_reg` wajib di-set menjadi `1 AND 0 = 0` (bukan 1!). Sebaliknya, jika satu register `Y_reg` bernilai reset `0` ditarik mundur melewati gerbang `A AND B`, terdapat 3 kombinasi valid `(0,0)`, `(0,1)`, dan `(1,0)` — jika fungsi lebih rumit, terkadang tidak ada pasangan reset yang cocok untuk seluruh cabang fan-out! Latihan: Tentukan nilai reset dua register masukan jika satu register keluaran bernilai reset `1` ditarik mundur melewati gerbang `Y = A NOR B`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perintah alat formal equivalence checking seperti Formality/Conformal (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori retiming Bab 13 dengan praktik reset aman Bab 17 dan linting RTL Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh register baru hasil retiming manual di-reset ke `0` secara default tanpa menghitung citra nilai reset melalui gerbang yang dilewati.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Antarmuka Aliran Data: Handshake Valid/Ready, Skid Buffer, dan Elastic Pipeline</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan antarmuka streaming sinkron berkinerja tinggi (1 kata per siklus) dengan kendali aliran backpressure yang bebas deadlock dan bebas jalur kombinasional panjang.</p>

  <details>
  <summary><h3>A. Semantik Protokol Valid/Ready (Gaya AXI-Stream) dan Aturan Bebas Deadlock</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kontrak transfer data 2-arah antara pengirim (Master/Source) dan penerima (Slave/Sink) pada setiap tepi clock.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi transfer data sah pada antarmuka `valid/ready` dan menerapkan aturan ketergantungan agar tidak terjadi deadlock.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi transfer sukses (handshake beat): terjadi pada tepi naik clock jika dan hanya jika `valid == 1` AND `ready == 1`.</li>
    <li>Aturan stabilitas Master: begitu `valid` dinaikkan ke 1, Master DILARANG menurunkan `valid` atau mengubah `data` sebelum `ready == 1` tercapai.</li>
    <li>Aturan ketergantungan anti-deadlock: Master TIDAK BOLEH menunggu `ready == 1` sebelum menaikkan `valid` (sebaliknya Slave boleh menunggu `valid == 1` sebelum menaikkan `ready`).</li>
    <li>Rujukan utama: ARM Limited (2021), AMBA AXI-Stream (§2.2–§2.3); Dally &amp; Harting (2012), Bab 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol `valid/ready` (elastic handshake) adalah mekanisme kendali aliran sinkron di mana transfer satu beat data terjadi pada tepi aktif clock hanya ketika sinyal indikasi ketersediaan data pengirim (`valid`) dan kesiapan penerima (`ready`) sama-sama bernilai 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput kanal berlebar W bit dengan fraksi siklus aktif `valid &amp;&amp; ready` sebesar eta_beat adalah Theta = eta_beat * W * f_clk; untuk mencapai pemanfaatan 100% (1 beat/siklus), `ready` harus merespons tanpa menyisipkan wait-state wajib.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pengirim A dan penerima B keduanya memakai aturan 'sopan' yang keliru: A menunggu `ready == 1` baru menaikkan `valid = 1`, sedangkan B menunggu `valid == 1` baru menaikkan `ready = 1`. Hasilnya kedua sinyal tetap 0 selamanya (deadlock instan!). Dengan mematuhi aturan AXI-Stream: A wajib menaikkan `valid = 1` secara mandiri begitu punya data (dan menahannya jika `ready == 0`), sementara B boleh menaikkan `ready = 1` lebih dulu atau setelah melihat `valid == 1`. Latihan: Gambar diagram waktu 7 siklus menunjukkan transfer 3 beat data dengan 1 siklus `valid=0` dan 2 siklus `ready=0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinyal sideband AXI4 memory-mapped lengkap (AW/W/B/AR/R channels) maupun protokol PCIe.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontrak antarmuka standar untuk skid buffer (14.C), elastic pipeline (14.D), dan FIFO (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai bus `data` pada saat `valid == 1` dan `ready == 0` sebelum beat tersebut diterima oleh penerima.</p>

  </details>

  <details>
  <summary><h3>B. Pemutusan Jalur Kombinasional Valid dan Ready</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa sinyal `valid` tidak boleh bergantung secara kombinasional pada `ready` dan dampak rantai `ready` panjang pada f_max.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi combinational loop dan jalur kritis tersembunyi pada antarmuka `valid/ready` serta merancang pemutusan jalurnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan mutlak: `valid` tidak boleh menjadi fungsi kombinasional dari `ready` (membentuk loop kombinasional jika penerima mengaitkan `ready` ke `valid`).</li>
    <li>Masalah jalur kritis backpressure: ketika N modul pipa dihubungkan seri dengan `ready_in = ready_out || !valid_reg`, rantai `ready` membentuk jalur kombinasional melintasi N tahap mundur!</li>
    <li>Kebutuhan isolasi register untuk jalur forward (`valid`/`data`) dan jalur backward (`ready`).</li>
    <li>Rujukan utama: ARM Limited (2021), §2.2; Dally &amp; Harting (2012), Bab 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Combinational ready-chain adalah lintasan logika kombinasional yang merambat mundur melalui beberapa modul berturut-turut dari port `ready` hilir menuju port `ready` hulu tanpa melewati flip-flop, sehingga memangkas f_max seluruh sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika N modul bertingkat masing-masing meneruskan `ready_in = ready_out || !valid_i` secara kombinasional dengan tunda gerbang t_gate per modul, tunda jalur balik menjadi T_ready_chain = N * t_gate + (N - 1) * t_wire yang akan melampaui T_clk pada sistem besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pipeline pengolah gambar memiliki 12 modul berurutan; tiap modul memakan tunda kombinasional 0,35 ns untuk menghitung `ready_in = ready_out || !valid_out`. Rantai 12 modul menghasilkan jalur kritis balik 12 * 0,35 = 4,2 ns (plus tunda kabel routing panjang antar-blok di SoC ~1,5 ns -> 5,7 ns!), membatasi clock di bawah 175 MHz padahal datapath internalnya sanggup 400 MHz! Memutus rantai setiap 2–3 modul dengan skid buffer mengembalikan jalur balik ke <= 1 ns. Latihan: Tunjukkan secara aljabar mengapa modul yang menulis `valid_out = valid_in &amp;&amp; ready_out` langsung membentuk loop jika terhubung ke modul dengan `ready_in = valid_out`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi kredit (credit-based flow control) untuk jaringan NoC jarak jauh secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi perancangan Skid Buffer pada Subbab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Meregister sinyal `ready` secara naif dengan 1 flip-flop biasa (`ready_in <= ready_out`), yang menyebabkan penerima terlambat 1 siklus menghentikan pengirim sehingga 1 beat data hilang/tertimpa!</p>

  </details>

  <details>
  <summary><h3>C. Skid Buffer (Register Slice 2-Entri) untuk Memutus Jalur Backpressure Ready</h3></summary>

  <p><strong>Catatan:</strong> Membangun blok penampung 2-slot yang memungkinkan sinyal `valid`, `data`, dan `ready` seluruhnya berasal langsung dari flip-flop tanpa kehilangan data saat stall.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang arsitektur dan FSM 3-state (atau 2-slot) dari sebuah Skid Buffer dan membuktikan bahwa seluruh port keluarannya terdaftar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 1 register biasa gagal memutus `ready`: ketika `ready_out` turun di siklus t, `ready_in` yang terdaftar baru turun di t+1, sehingga 1 kata ekstra terlanjur masuk (skid!).</li>
    <li>Arsitektur Skid Buffer 2-register: `main_reg` (data keluaran aktif) dan `skid_reg` (cadangan penampung 1 beat saat berhenti).</li>
    <li>Tiga keadaan operasi: EMPTY (`valid_out=0, ready_in=1`), BUSY (`valid_out=1, ready_in=1`), dan FULL (`valid_out=1, ready_in=0`).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 22 (§22.3); Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skid buffer (full register slice) adalah elemen penyangga berkapasitas 2 entri yang mendaftarkan seluruh port aliran maju (`valid_out`, `data_out`) maupun sinyal balik (`ready_in`) sehingga tidak ada jalur kombinasional yang melintasi batas modul di kedua arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk antarmuka berlebar W bit, skid buffer membutuhkan tepat 2 * (W + 1) flip-flop data/valid ditambah 1–2 FF state (`ready_in_reg`), dengan tunda I/O eksternal T_comb_through = 0 ps dan throughput puncak tetap 100% (1 beat/siklus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus 1, skid buffer dalam kondisi BUSY (`main_reg = D1`, `valid_out = 1`, `ready_in = 1`). Tiba-tiba di siklus 2, hilir menurunkan `ready_out = 0`, sementara hulu mengirim `D2` (`valid_in = 1` karena masih melihat `ready_in = 1`). Pada tepi naik siklus 2: `D1` tetap bertahan di `main_reg`, `D2` ditangkap ke `skid_reg`, dan `ready_in` diturunkan menjadi `0` (state FULL). Saat hilir kembali siap (`ready_out = 1`), `D1` keluar, `D2` bergeser dari `skid_reg` ke `main_reg`, dan `ready_in` naik kembali ke `1`. Nol data hilang dan nol jalur kombinasional lintas modul! Latihan: Lengkapi tabel transisi 3-state (EMPTY, BUSY, FULL) untuk sinyal `insert = valid_in &amp;&amp; ready_in` dan `remove = valid_out &amp;&amp; ready_out`.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk latensi perjalanan pulang-pergi lebih dari 1 siklus (seperti antar-chiplet), kapasitas buffer harus >= round-trip latency alih-alih 2 entri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi blok penyusun utama bagi elastic pipeline pada Subbab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai FIFO besar 16-kata hanya untuk memutus jalur `ready` antar-blok bersebelahan, padahal skid buffer 2-entri sudah cukup dan jauh lebih hemat luas.</p>

  </details>

  <details>
  <summary><h3>D. Arsitektur Elastic Pipeline (Join, Fork, Merge, Switch) untuk Aliran Bercabang</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan dan memisahkan beberapa jalur aliran `valid/ready` tanpa menimbulkan deadlock akibat perbedaan laju konsumen/produsen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang empat primitif kendali aliran elastis (Fork, Join, Merge, Switch) beserta syarat pemutus loop kombinasionalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fork (1-ke-N): menduplikasi satu paket ke N cabang; transfer masuk hanya sah jika semua cabang siap (`ready_in = &amp;ready_out` untuk eager fork, atau pakai register ack per cabang untuk lazy fork).</li>
    <li>Join (N-ke-1): menggabungkan N aliran masukan menjadi 1 keluaran sinkron (`valid_out = &amp;valid_in`, semua `ready_in = valid_out &amp;&amp; ready_out`).</li>
    <li>Merge / Arbiter (N-ke-1 asinkron): memilih salah satu aliran yang valid secara round-robin/prioritas.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 22 (§22.2–§22.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elastic pipeline adalah jaringan pemrosesan data di mana seluruh komponen terhubung melalui saluran `valid/ready` sehingga masing-masing tahap atau cabang dapat berhenti dan berjalan secara independen tanpa clock-enable global terpusat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada primitif Join N-masukan, apabila `ready_in[i] = (&amp;valid_in) &amp;&amp; ready_out`, maka throughput hanya mencapai 100% jika seluruh N cabang tiba bersamaan; jika cabang memiliki latensi bervariasi sebesar delta_L siklus, diperlukan FIFO peredam berkapasitas >= delta_L di cabang yang lebih cepat agar cabang lambat tidak terblokir (atau mencegah deadlock pada skema Fork-Join!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul Fork memecah aliran paket ke Cabang Cepat (latensi 1 siklus) dan Cabang Lambat (latensi 5 siklus), lalu keduanya bertemu di Join. Jika Cabang Cepat tidak memiliki buffer atau `eager fork` mengunci di Join, Cabang Cepat menunggu Cabang Lambat di Join, tetapi Cabang Lambat belum selesai karena Fork masih tertahan menunggu `ready` Cabang Cepat -> DEADLOCK! Memasang FIFO kedalaman >= 5 di Cabang Cepat (atau memakai skid/register per cabang di Fork) menghilangkan deadlock tersebut. Latihan: Tulis persamaan logika `valid_out` dan `ready_in[0..1]` untuk primitif Merge 2-ke-1 dengan prioritas tetap pada kanal 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma router wormhole/virtual-channel Network-on-Chip (NoC) tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan handshake lokal Bab 14.C dengan kebutuhan penyangga FIFO pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan Fork langsung ke dua cabang lalu menggabungkannya kembali ke Join tanpa buffer atau state tracking per cabang di Fork.</p>

  </details>

  <details>
  <summary><h3>E. Konversi Lebar Data (Gearbox / Width Converter) dengan Handshake Valid/Ready</h3></summary>

  <p><strong>Catatan:</strong> Merancang modul pengubah lebar kata (upsizer dan downsizer) serta penanganan paket yang tidak bulat kelipatan lebar bus (`last` dan `keep`).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang upsizer (lebar sempit ke lebar) dan downsizer (lebar ke sempit) lengkap dengan logika `last` dan byte-enable (`keep`).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Upsizer (misal 32-bit -> 128-bit): mengumpulkan hingga R = W_out / W_in beat sebelum menaikkan `valid_out`, atau lebih awal bila `last_in == 1`!</li>
    <li>Downsizer (misal 128-bit -> 32-bit): memancarkan R beat berturut-turut dari satu masukan lebar, menunda `ready_in` hingga beat terakhir terkirim.</li>
    <li>Penanganan paket pendek/tak-kelipatan melalui sinyal `keep` (byte mask) dan `last` (end of packet).</li>
    <li>Rujukan utama: ARM Limited (2021), AMBA AXI-Stream (§2.4); Dally &amp; Harting (2012), Bab 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Width converter (gearbox) adalah modul antarmuka streaming yang mengonversi aliran kata berlebar W_in menjadi W_out pada rasio R = max(W_in, W_out) / min(W_in, W_out) dengan tetap mempertahankan batas paket (`last`) dan byte valid (`keep`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk upsizer R:1 dengan lebar masuk W_in, dibutuhkan buffer akumulasi selebar (R - 1) * W_in bit (bila jalur akhir langsung di-bypass atau R * W_in bit bila terdaftar penuh) dan counter modulo-R selebar ceil(log2(R)) bit; rasio laju beat masuk-keluar adalah R : 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah upsizer 32-bit -> 128-bit (R = 4) menerima paket berisi 5 word 32-bit (word ke-5 membawa `last_in = 1`). Pada beat 1–4, upsizer mengumpulkan 4 word pertama ke buffer 128-bit dan mengeluarkan 1 beat 128-bit penuh (`keep_out = 16'hFFFF`, `last_out = 0`). Pada beat ke-5 (`last_in = 1`), upsizer TIDAK boleh menunggu 3 word tambahan (yang menyebabkan deadlock paket!); ia langsung mengeluarkan beat 128-bit kedua dengan `keep_out = 16'h000F` dan `last_out = 1`, lalu mereset counter ke 0. Latihan: Hitung jumlah siklus minimum untuk mengirim 3 beat masukan 128-bit melalui downsizer 128-bit -> 32-bit dengan `ready_out = 1` konstan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gearbox rasio non-integer (misal 64b/66b SerDes) yang memerlukan barrel shifter panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Banyak dipakai di depan FIFO (Bab 15) untuk menjembatani bus lebar sempit dengan memori lebar penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan flush upsizer hanya saat counter mencapai R - 1 tanpa memeriksa sinyal `last_in`, sehingga sisa akhir paket berukuran ganjil tersangkut selamanya di dalam upsizer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Desain FIFO Sinkron dan Memori Antrean RTL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan penyangga antrean First-In First-Out (FIFO) dalam satu domain clock untuk meredam ketidaksesuaian laju sesaat antara produsen dan konsumen.</p>

  <details>
  <summary><h3>A. Arsitektur Circular Buffer FIFO: Memori Dual-Port dan Pointer Baca/Tulis</h3></summary>

  <p><strong>Catatan:</strong> Mengelola larik memori tetap sebagai antrean melingkar tanpa menggeser isi data di dalam memori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang arsitektur circular buffer FIFO berkapasitas N = 2^k entri menggunakan pointer tulis dan pointer baca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa circular buffer (geser pointer) jauh lebih hemat daya dan luas dibanding shift-register FIFO (geser data).</li>
    <li>Operasi `wr_ptr`: bertambah 1 modulo N saat `wr_en &amp;&amp; !full`; operasi `rd_ptr`: bertambah 1 modulo N saat `rd_en &amp;&amp; !empty`.</li>
    <li>Pemilihan penyimpan: larik register (untuk FIFO kecil <= 32 entri) vs SRAM dual-port / BRAM (untuk FIFO besar).</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 16 &amp; Bab 22; Harris &amp; Harris (2021), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Circular buffer FIFO adalah struktur antrean berbasis larik memori berukuran D = 2^k kata dengan dua indeks melingkar (`wr_ptr` dan `rd_ptr`) yang otomatis kembali ke alamat 0 setelah mencapai D - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk FIFO berkapasitas D = 2^k kata selebar W bit menggunakan register array: kebutuhan penyimpanan adalah D * W bit data + 2 * k bit pointer (atau 2*(k+1) bit dengan MSB penanda), dan aritmetika modulo-2^k cukup berupa penjumlahan biner `ptr + 1` yang di-wrap otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FIFO 16 x 32-bit (k = 4) memakai dual-port RAM 16 entri x 32-bit. Jika saat awal `wr_ptr = 0` dan `rd_ptr = 0`, lalu terjadi 5 penulisan dan 2 pembacaan, maka `wr_ptr = 5`, `rd_ptr = 2`, dan jumlah kata tersimpan = 3 entri (pada alamat 2, 3, 4). Ketika `wr_ptr` mencapai 15 dan ditulis sekali lagi, `wr_ptr` melingkar ke 0 tanpa perlu memindahkan satu pun kata di RAM. Latihan: Bandingkan jumlah transisi bit per siklus antara shift-register FIFO 16 x 64-bit dan circular buffer FIFO 16 x 64-bit saat penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antrean berbasis linked-list dinamis atau multi-queue shared buffer NoC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi arsitektur sebelum membedakan kondisi penuh/kosong di Subbab 15.B dan FIFO asinkron di Bab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitas FIFO non-pangkat-dua (misal D = 10) bersama pointer biner wrap-around biasa tanpa komparator reset ke 0, yang merusak urutan alamat.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi Full dan Empty: Metode Extra-MSB Pointer versus Counter Jumlah Entri</h3></summary>

  <p><strong>Catatan:</strong> Memecahkan ambiguitas kondisi `wr_ptr == rd_ptr` yang terjadi baik saat FIFO kosong total maupun penuh total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan dua metode baku pembeda `full` dan `empty` serta menghitung kebutuhan logikanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambiguitas dasar: bila pointer berlebar k bit, `wr_ptr == rd_ptr` bernilai benar saat kosong (0 entri) maupun saat penuh (2^k entri).</li>
    <li>Metode 1 (Extra-MSB bit): memperlebar pointer menjadi (k + 1) bit; `empty` saat seluruh bit sama (`wr == rd`), `full` saat MSB berbeda tetapi k bit bawah sama.</li>
    <li>Metode 2 (Occupancy Counter): menyimpan register `count` selebar (k + 1) bit yang bertambah saat tulis-saja, berkurang saat baca-saja, dan tetap saat baca+tulis serentak.</li>
    <li>Rujukan utama: Cummings (2002), §3; Dally &amp; Harting (2012), Bab 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Extra-MSB pointer adalah teknik menambah satu bit tanda putaran (wrap bit) di posisi MSB pointer alamat FIFO sehingga ruang alamat virtual menjadi 2*D dan kondisi kosong serta penuh dapat dibedakan secara unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada metode Extra-MSB untuk kedalaman D = 2^k (pointer k+1 bit): `empty = (wr_ptr == rd_ptr)` dan `full = (wr_ptr[k] != rd_ptr[k]) &amp;&amp; (wr_ptr[k-1:0] == rd_ptr[k-1:0])`. Pada metode Occupancy Counter: `count` bernilai 0..D sehingga butuh ceil(log2(D + 1)) flip-flop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada FIFO kedalaman D = 8 (k = 3), pointer Extra-MSB memiliki lebar 4 bit (`[3:0]`). Setelah 8 kali tulis berurutan tanpa baca, `rd_ptr = 4'b0000` dan `wr_ptr = 4'b1000`. Karena bit-3 berbeda (`1 != 0`) sementara `[2:0]` sama (`000 == 000`), sinyal `full` langsung bernilai 1! Jika kemudian dibaca 1 kali, `rd_ptr` menjadi `4'b0001` -> `full` turun ke 0. Metode Extra-MSB sangat unggul karena pointer dapat langsung dikonversi ke Gray code untuk Asynchronous FIFO (Bab 16.E), sedangkan metode `count` mudah menyediakan status `almost_full`/`occupancy` di FIFO sinkron. Latihan: Tunjukkan nilai `count` untuk 4 kasus kombinasi `(wr_en &amp;&amp; !full, rd_en &amp;&amp; !empty)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode Extra-MSB mengasumsikan kapasitas FIFO D = 2^k; untuk D sembarang pada FIFO sinkron, gunakan Occupancy Counter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci langsung perancangan Asynchronous FIFO di Bab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengorbankan 1 slot memori (`full` saat `wr_ptr + 1 == rd_ptr`) lalu lupa bahwa kapasitas efektif FIFO menyusut menjadi D - 1.</p>

  </details>

  <details>
  <summary><h3>C. Standard FIFO versus First-Word Fall-Through (FWFT) Show-Ahead FIFO</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan timing pembacaan memori 1-siklus (standard) dengan mode look-ahead (FWFT) yang memajukan kata terdepan ke port keluaran sebelum `rd_en` diaktifkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku diagram waktu Standard FIFO vs FWFT FIFO dan merancang adaptor FWFT di depan RAM sinkron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standard FIFO: `rd_data` baru muncul 1 siklus setelah `rd_en == 1` (sehingga tidak langsung cocok untuk `valid/ready` tanpa logika ekstra).</li>
    <li>FWFT (First-Word Fall-Through): begitu FIFO tidak kosong, elemen terdepan otomatis tampil di `rd_data` (`valid = !empty`), dan `rd_en` (`ready`) bertindak sebagai sinyal konsumsi/pop!</li>
    <li>Konversi Standard Synchronous RAM (read latency 1 siklus) menjadi antarmuka FWFT menggunakan skid/prefetch stage kecil.</li>
    <li>Rujukan utama: ARM Limited (2021), AXI-Stream; Dally &amp; Harting (2012), Bab 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>First-Word Fall-Through (FWFT / Show-Ahead) FIFO adalah varian FIFO di mana kata terdepan antrean secara otomatis tersedia dan stabil pada port `dout` segera setelah FIFO keluar dari kondisi `empty`, sehingga sinyal baca berfungsi memajukan antrean ke kata berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada antarmuka streaming `valid/ready` yang terhubung ke FWFT FIFO: `m_valid = !fifo_empty` dan `fifo_rd_en = m_valid &amp;&amp; m_ready` (throughput penuh 1 beat/siklus dengan 0 siklus penalti setelah kata pertama tampil!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pengolah paket `valid/ready` membaca dari BRAM FIFO standar (latensi baca 1 siklus). Jika `m_valid` dihubungkan ke `!empty`, saat siklus pertama `rd_en` dinaikkan, `dout` BRAM belum valid sampai siklus berikutnya (off-by-one bug!). Dengan menambahkan 1 register prefetch keluaran (`dout_reg` + `dout_valid`) yang otomatis melakukan prefetch dari BRAM kapan pun `!empty &amp;&amp; (!dout_valid || m_ready)`, BRAM FIFO standar berubah menjadi FWFT penuh yang patuh 100% terhadap protokol AXI-Stream `valid/ready`. Latihan: Gambar diagram waktu 5 siklus yang membandingkan `rd_en` dan `dout` antara Standard FIFO dan FWFT FIFO saat 2 kata ditulis ke FIFO kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi primitif BRAM vendor Xilinx/Intel secara spesifik (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain FIFO Bab 15 dengan antarmuka `valid/ready` Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal `rd_en` Standard FIFO ke `m_valid &amp;&amp; m_ready` tanpa adaptor prefetch sehingga setiap kata terbaca terlambat 1 siklus atau kata pertama hilang.</p>

  </details>

  <details>
  <summary><h3>D. Penentuan Kedalaman FIFO (FIFO Depth Sizing) dari Laju Burst</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kapasitas minimum FIFO secara analitis berdasarkan profil burst pengirim dan laju pengurasan penerima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedalaman FIFO minimum D_min untuk berbagai skenario burst worst-case (termasuk kasus back-to-back burst).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter penentu: ukuran burst maksimum B kata, laju tulis f_wr (atau siklus aktif/idle), dan laju baca f_rd.</li>
    <li>Skenario terburuk (back-to-back burst): dua burst berdekatan tanpa jeda penuh di antara keduanya -> ukuran burst efektif menjadi 2*B.</li>
    <li>Pembulatan ke pangkat dua terdekat (2^k) bila memakai pointer Extra-MSB.</li>
    <li>Rujukan utama: Cummings (2002), §5; Dally &amp; Harting (2012), Bab 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FIFO depth sizing adalah perhitungan matematis kapasitas minimum antrean D_min yang diperlukan agar FIFO tidak pernah mengalami overflow selama durasi burst puncak terburuk dari sisi penulis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu burst berjumlah B kata yang ditulis pada laju efektif R_wr (kata/detik) selama T_burst = B / R_wr sementara pembaca menguras secara kontinu pada laju R_rd < R_wr, jumlah data maksimum yang menumpuk di FIFO adalah D_min = ceil( B * (1 - R_rd / R_wr) ); untuk kasus dua burst berdekatan tanpa jeda antar-burst, ganti B dengan B_eff = 2 * B (jika jeda antar-burst bisa 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul DMA menulis burst back-to-back sepanjang B = 100 kata berturut-turut dalam 100 siklus pada f_wr = 100 MHz (R_wr = 100 MSPS), sementara sisi hilir hanya membaca 1 kata setiap 2 siklus (R_rd = 50 MSPS). Selama 100 siklus penulis mengirimkan 100 kata, pembaca baru mengambil 100 * (50/100) = 50 kata, sehingga sisa menumpuk D_min = 100 - 50 = 50 kata! Jika dua burst 100 kata dapat muncul berturut-turut tanpa jeda idle (200 kata beruntun), D_min menjadi 100 kata, sehingga dipilih FIFO berukuran 2^7 = 128 entri. Latihan: Hitung D_min jika f_wr = 120 MHz (menulis 60 kata dalam 60 siklus lalu idle 60 siklus) dan f_rd = 80 MHz (membaca 1 kata per siklus domain baca secara kontinu).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis teori antrean stokastik (M/M/1) untuk trafik acak tanpa batas burst deterministik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah perancangan wajib sebelum mengimplementasikan FIFO sinkron maupun asinkron (Bab 16.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kedalaman FIFO hanya dari laju rata-rata jangka panjang (di mana R_wr,avg == R_rd,avg -> menghasilkan D = 0!) dan melupakan lonjakan burst sesaat.</p>

  </details>

  <details>
  <summary><h3>E. Sinyal Almost-Full, Almost-Empty, dan Proteksi Overflow/Underflow</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan ambang peringatan dini dan logika pengaman agar FIFO tetap aman meski terdapat latensi pipa di pengirim atau penerima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai ambang `almost_full` (programmable full) dan mengimplementasikan proteksi tulis/baca pada FIFO.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan `almost_full` (skid headroom): ketika pengirim memiliki latensi pipa P siklus setelah melihat sinyal penuh sebelum benar-benar berhenti mengirim.</li>
    <li>Penetapan ambang aman: `almost_full = (count >= D - M_margin)` dengan M_margin >= latensi round-trip penghenti.</li>
    <li>Proteksi internal wajib: mengabaikan `wr_en` saat `full` (`wr_ack` / `overflow` flag) dan mengabaikan `rd_en` saat `empty` (`underflow` flag) agar pointer tidak rusak.</li>
    <li>Rujukan utama: Cummings (2002), §4; Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang `almost_full` (programmable full) adalah sinyal peringatan dini yang aktif ketika jumlah entri terisi di FIFO mencapai batas D - M_margin, menyisakan ruang cadangan M_margin entri untuk menampung data yang masih berada dalam perjalanan pipa pengirim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pengirim membutuhkan K_stop siklus setelah `almost_full` naik untuk menghentikan pengiriman dan selama itu maksimal K_stop kata baru tiba, maka ambang maksimum `almost_full` wajib disetel pada T_af <= D - K_stop (dengan `almost_full = (count >= T_af)`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul sensor ber-pipeline 3 tahap mengirim data ke FIFO berukuran D = 64 entri. Setelah FIFO memberi sinyal berhenti, 3 kata yang sudah telanjur masuk ke pipeline sensor tetap akan tiba di port tulis FIFO. Bila pengirim hanya memantau `full` (64), 3 kata tersebut akan mengalami overflow! Dengan menyetel `almost_full` aktif saat `count >= 64 - 4 = 60` (cadangan 4 kata >= 3 kata), seluruh 3 kata in-flight tertampung aman tanpa kehilangan satu byte pun. Selain itu, di dalam FIFO tetap dipasang pengaman `if (wr_en &amp;&amp; !full)` agar `wr_ptr` tidak pernah melampaui `rd_ptr`. Latihan: Hitung ambang `almost_empty` jika konsumen melakukan prefetch burst 8-kata sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme flow control XON/XOFF pada lapisan jaringan Ethernet.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan FIFO sinkron sebelum melangkah ke domain clock ganda (CDC &amp; Async FIFO) di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan `wr_ptr` tetap bertambah ketika `wr_en == 1 &amp;&amp; full == 1`, yang seketika merusak seluruh data lama yang belum terbaca di dalam FIFO.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Clock Domain Crossing (CDC) dan Sinkronisasi Sinyal RTL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah bahaya transfer sinyal antar-domain clock asinkron atau tak-berfase-tetap serta menyajikan arsitektur sinkronisasi standar industri.</p>

  <details>
  <summary><h3>A. Fisika Metastabilitas Flip-Flop dan Perhitungan MTBF</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fenomena keluaran flip-flop yang tertahan di tegangan tengah akibat pelanggaran apertur serta cara mengukur keandalannya secara eksponensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan terjadinya metastabilitas pada sinyal asinkron dan menghitung Mean Time Between Failures (MTBF) untuk 1-FF vs 2-FF synchronizer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelanggaran jendela apertur t_a = t_su + t_h ketika data asinkron berubah bertepatan dengan tepi clock.</li>
    <li>Perilaku metastabel: keluaran Q bertahan di dekat V_DD/2 atau berosilasi sebelum meluruh secara eksponensial menuju 0 atau 1 dengan konstanta waktu tau_m.</li>
    <li>Rumus MTBF dan pengaruh dramatis penambahan waktu resolusi t_res pada 2-FF synchronizer.</li>
    <li>Rujukan utama: Dally &amp; Harting (2012), Bab 21 (§21.1–§21.2); Cummings (2008), §2–§3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metastabilitas adalah keadaan kesetimbangan tak stabil pada elemen penyimpan bistabel (flip-flop) akibat masukan D berubah di dalam jendela apertur t_a, menyebabkan keluaran Q gagal mencapai level logika sah dalam waktu t_c-q normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mean Time Between Failures (MTBF) sebuah flip-flop sinkronisasi diberikan oleh MTBF = exp(t_res / tau_m) / (T_0 * f_clk * f_data), di mana f_clk frekuensi clock penangkap, f_data laju transisi data asinkron, T_0 lebar jendela apertur efektif, tau_m konstanta waktu resolusi flip-flop, dan t_res waktu resolusi yang tersedia (pada 2-FF synchronizer: t_res = T_clk - t_su,FF2 - t_wire).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah D-FF pada proses 28 nm memiliki tau_m = 25 ps, T_0 = 80 ps, T_clk = 2,0 ns (f_clk = 500 MHz), dan sinyal tombol/asinkron beralih pada f_data = 10 MHz. Jika hanya memakai 1 FF dengan logika hilir memakan 1,5 ns (menyisakan t_res = 0,5 ns = 500 ps), maka MTBF = exp(500/25) / (80e-12 * 500e6 * 10e6) = exp(20) / (4e5) = 4,85e8 / 4e5 = 1.213 detik (~20 menit sekali sistem gagal!). Dengan menambah 1 FF sinkronisasi tanpa logika di antaranya (2-FF synchronizer, t_res = 2.000 - 100 = 1.900 ps), exp(1900/25) = exp(76) = 1,0e33 sehingga MTBF melonjak menjadi > 10^19 tahun! Latihan: Hitung rasio perbaikan MTBF apabila f_clk diturunkan dari 500 MHz menjadi 250 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran kurva karakteristik tau_m di laboratorium menggunakan osiloskop sampling (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teoretis mutlak bagi seluruh teknik CDC pada Subbab 16.B–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa menambahkan logika kombinasional di antara FF1 dan FF2 pada synchronizer tidak berbahaya (padahal setiap pikodetik tunda logika di antara keduanya memangkas t_res dan menurunkan MTBF secara eksponensial!).</p>

  </details>

  <details>
  <summary><h3>B. Two-Flip-Flop (2-FF) Synchronizer untuk Sinyal Kontrol 1-Bit</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rantai dua flip-flop tanpa logika perantara sebagai standar minimum untuk memindahkan sinyal level 1-bit antar-domain clock.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun 2-FF synchronizer yang benar dan menjelaskan syarat wajib bahwa sinyal sumber harus sudah terdaftar (registered) di domain asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 2-FF synchronizer: FF1 menangkap sinyal asinkron (boleh metastabel 1 siklus), FF2 mengambil sampel keluaran FF1 yang sudah stabil.</li>
    <li>Syarat wajib di sisi pengirim: sinyal yang melintasi batas domain WAJIB berasal langsung dari flip-flop domain asal (tanpa gerbang kombinasional!), agar glitch tidak tertangkap oleh FF1.</li>
    <li>Atribut penempatan fisik (`ASYNC_REG`): mendekatkan FF1 dan FF2 untuk memaksimalkan waktu resolusi t_res.</li>
    <li>Rujukan utama: Cummings (2008), §4; Harris &amp; Harris (2021), Bab 3 (§3.5.6).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Two-Flip-Flop (2-FF) synchronizer adalah rangkaian dua D-FF berurutan yang di-clock oleh domain tujuan tanpa logika kombinasional di antaranya untuk mengisolasi probabilitas metastabilitas FF pertama agar tidak merambat ke logika sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Latensi propagasi sinyal melalui 2-FF synchronizer berkisar antara 1 hingga 2 siklus clock tujuan (atau 2 hingga 3 siklus bila dihitung dari tepi domain asal), sementara lebar pulsa minimum sinyal asal agar dijamin tertangkap minimal satu tepi clock tujuan adalah T_pulse,min >= 1,5 * T_clk,dst (praktis >= 2 * T_clk,dst).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sinyal `tx_done` berdurasi 1 siklus pada domain clock cepat 200 MHz (T_src = 5 ns) dikirim langsung ke 2-FF synchronizer pada domain clock lambat 50 MHz (T_dst = 20 ns). Karena pulsa `tx_done` hanya selebar 5 ns << 20 ns, sebagian besar pulsa 5 ns tersebut jatuh di antara dua tepi naik clock 50 MHz dan TERLEWATKAN sama sekali oleh FF1! Untuk sinyal level lambat (misal `mode_en`), 2-FF synchronizer bekerja sempurna; untuk pulsa singkat dari domain cepat ke lambat, wajib memakai pulse/toggle synchronizer (16.C). Latihan: Jelaskan mengapa sinyal `tx_done = (state == S1) || (state == S2)` tidak boleh langsung dikirim ke domain clock lain sebelum di-register di domain asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas 3-FF synchronizer untuk clock ekstrem multi-GHz yang prinsipnya identik dengan tambahan 1 tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen dasar penyusun toggle synchronizer (16.C) dan pointer synchronizer Async FIFO (16.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan sinyal hasil logika kombinasional langsung ke batas CDC tanpa me-register-nya dulu di domain pengirim, sehingga glitch 100 ps dapat tertangkap sebagai pulsa sah di domain penerima.</p>

  </details>

  <details>
  <summary><h3>C. Bahaya Sinkronisasi Multi-Bit dan Toggle/Pulse Synchronizer</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa menyinkronkan bus multi-bit menggunakan array 2-FF paralel selalu gagal, serta cara memindahkan pulsa tunggal antar-domain dengan aman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kegagalan koherensi bus multi-bit pada 2-FF paralel dan merancang toggle synchronizer untuk transfer pulsa 1-siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan 2-FF paralel pada bus biner (misal `0111 -> 1000`): perbedaan skew jalur kawat menyebabkan sebagian bit tertangkap siklus ini dan sebagian siklus berikutnya -> muncul nilai palsu `1111` atau `0000`!</li>
    <li>Bahaya re-convergence (fan-out CDC): satu sinyal tidak boleh disinkronkan di dua synchronizer terpisah lalu digabung lagi di logika tujuan.</li>
    <li>Pulse / Toggle Synchronizer: mengubah pulsa 1-siklus menjadi transisi toggle (FF `T <= T ^ pulse`), menyinkronkannya via 2-FF, lalu mendeteksi tepi (`Q2 ^ Q3`) di domain tujuan.</li>
    <li>Rujukan utama: Cummings (2008), §5–§6; Dally &amp; Harting (2012), Bab 21.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toggle synchronizer adalah rangkaian CDC untuk sinyal pulsa berdurasi singkat yang mengonversi setiap pulsa masukan menjadi pembalikan level (toggle) di flip-flop domain asal, mengirim level tersebut melalui 2-FF synchronizer, lalu merekonstruksi pulsa 1-siklus di domain tujuan melalui detektor tepi XOR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Agar dua pulsa berurutan pada toggle synchronizer tidak saling meniadakan sebelum sempat disampel di domain tujuan, jarak waktu minimum antar-pulsa masukan harus memenuhi T_gap >= 2 * T_clk,dst + T_clk,src (jika butuh laju lebih tinggi, gunakan handshaking balik ack atau Async FIFO).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pulsa `event_pulse` selebar 1 siklus (5 ns) di domain 200 MHz diubah menjadi toggle `tog_src` yang bertahan tinggi sampai pulsa berikutnya tiba (> 50 ns kemudian). Di domain lambat 50 MHz (T_dst = 20 ns), rantai 3-FF (FF1, FF2 sebagai 2-FF sync + FF3 sebagai delay 1 siklus) mendeteksi perubahan `FF2 XOR FF3` dan membangkitkan pulsa 1-siklus (20 ns) yang tepat di domain 50 MHz! Latihan: Tunjukkan nilai salah yang mungkin muncul di domain penerima jika sebuah counter biner 4-bit berubah dari `0011` ke `0100` melalui empat 2-FF synchronizer paralel dengan skew kawat berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas SDC `set_max_delay -datapath_only` pada skrip constraint STA (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan mengapa data multi-bit wajib memakai Closed-Loop Handshake (16.D) atau Gray-Coded Async FIFO (16.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pulse synchronizer terbuka (tanpa sinyal `ack` balik) untuk memicu event yang dapat terjadi setiap siklus clock berturut-turut, yang membuat toggle berbalik dua kali sebelum tertangkap clock tujuan.</p>

  </details>

  <details>
  <summary><h3>D. Transfer Data Multi-Bit Lintas Domain Clock: Handshake Synchronizer (DMUX)</h3></summary>

  <p><strong>Catatan:</strong> Memindahkan kata data multi-bit dengan aman antar-domain asinkron menggunakan sinyal kontrol jabat tangan yang disinkronkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang Closed-Loop Request–Acknowledge Data Synchronizer (DMUX) dan menghitung latensi transfer per kata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip DMUX / Mux-Recirculation CDC: bus data multi-bit TIDAK melewati 2-FF synchronizer; data ditahan stabil di register pengirim sementara hanya 1-bit sinyal `req` yang disinkronkan via 2-FF.</li>
    <li>Penangkapan aman di domain tujuan: ketika `req_sync` naik, data dijamin sudah stabil berpuluh-puluh pikodetik lebih awal sehingga register tujuan langsung menangkap seluruh W-bit data tanpa metastabilitas.</li>
    <li>Umpan balik `ack` via 2-FF kembali ke domain asal (4-fase penuh atau toggle-ack) sebelum pengirim boleh mengubah bus data.</li>
    <li>Rujukan utama: Cummings (2008), §5.4–§5.6; Dally &amp; Harting (2012), Bab 21.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop CDC Handshake (DMUX Synchronizer) adalah mekanisme transfer bus data multi-bit lintas domain clock di mana bus data tetap statis di register sumber selama sinyal kontrol 1-bit `req` dan `ack` bertukar melalui 2-FF synchronizer di kedua arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Latensi satu transfer kata penuh pada 4-fase CDC handshake adalah L_cdc ~ 2*T_dst + 2*T_src (untuk fase naik `req` dan `ack`) plus 2*T_dst + 2*T_src (untuk fase turun) = ~4*(T_src + T_dst) siklus; karena itu, throughput maksimumnya dibatasi sekitar 1 kata tiap 6–10 siklus clock.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul konfigurasi pada clock APB 50 MHz (T_src = 20 ns) perlu mengirim register konfigurasi 32-bit ke inti DSP 200 MHz (T_dst = 5 ns). Menggunakan DMUX handshake: pengirim menaruh data 32-bit ke `cfg_reg` lalu menaikkan `req=1`. Setelah 2 siklus `clk_dst` (10 ns), `req_sync2` naik di domain DSP dan menjadi `en` bagi register penangkap `dsp_cfg_reg` (data sudah stabil sejak 10 ns lalu, 0% risiko metastabilitas!). DSP mengirim `ack=1` lewat 2-FF kembali ke APB (~40 ns), sehingga total 1 transaksi memakan ~100 ns — sangat memadai untuk register konfigurasi yang jarang berubah. Latihan: Hitung throughput maksimum (kata/detik) skema DMUX di atas untuk dua domain clock 100 MHz dan 100 MHz asinkron.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak efisien untuk aliran data kontinu berkecepatan tinggi (> 1 kata tiap beberapa siklus); untuk kasus tersebut wajib memakai Async FIFO (16.E).</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan konsep jabat tangan Bab 8.B dengan 2-FF synchronizer Bab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbarui isi register data `cfg_reg` di domain pengirim sebelum sinyal `ack_sync` dari domain penerima kembali menandakan data sudah ditangkap.</p>

  </details>

  <details>
  <summary><h3>E. Asynchronous FIFO Berbasis Gray-Code Pointer (Arsitektur Cummings)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan standar industri untuk mengalirkan data multi-bit berkecepatan penuh (1 kata/siklus) melintasi dua domain clock yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang Asynchronous FIFO lengkap dengan konversi Binary-to-Gray, 2-FF pointer sync, dan logika `full`/`empty` lintas domain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pointer wajib dikonversi ke Gray code sebelum disinkronkan oleh 2-FF ke domain seberang (hanya 1 bit berubah per transisi -> nilai yang tertangkap pasti pointer lama atau pointer baru, tak pernah nilai acak!).</li>
    <li>Wajib mendaftarkan (register) nilai Gray pointer di domain asal sebelum melintasi batas CDC (mencegah glitch konversi Binary->Gray).</li>
    <li>Persamaan `empty` di domain baca (`rgray_next == wq2_rptr`) dan persamaan `full` di domain tulis (`wgray_next == {~rq2_wptr[k:k-1], rq2_wptr[k-2:0]}`).</li>
    <li>Rujukan utama: Cummings (2002), §1–§6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asynchronous FIFO (Arsitektur Cummings) adalah penyangga dual-clock di mana penulisan dan pembacaan menggunakan clock independen, menggunakan register pointer (k+1)-bit dalam format Gray code yang disinkronkan lewat 2-FF ke domain lawan untuk mengevaluasi `full` dan `empty` secara aman dan pesimis (konservatif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kedalaman D = 2^k, pointer Gray berukuran (k + 1) bit: konversi biner-ke-Gray adalah `g = b ^ (b >> 1)`. Kondisi `wfull` di domain tulis (membandingkan `wgray_next` dengan `rq2_wptr` hasil sinkronisasi pointer baca) terpenuhi bila 2 MSB berlawanan dan (k - 1) LSB sama: `wfull = (wgray_next == {~rq2_wptr[k:k-1], rq2_wptr[k-2:0]})`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Async FIFO kedalaman D = 8 (k = 3, pointer 4-bit), saat `wr_ptr` biner mencapai 8 (`1000`, Gray = `1100`) dan `rd_ptr` biner masih 0 (`0000`, Gray = `0000`), perhatikan dua MSB-nya: `11` adalah kebalikan persis dari `00`, sedangkan 2 LSB-nya sama (`00 == 00`) -> `wfull = 1`! Misalkan saat itu juga domain baca baru saja membaca 1 kata (`rd_ptr` maju ke `0001`), karena `rq2_wptr` tertunda 2 siklus untuk sampai ke domain tulis, `wfull` tetap `1` selama 2 siklus ekstra (pesimis/konservatif: tidak pernah memicu overflow, hanya menunda tulis sebentar). Latihan: Verifikasi kondisi `wfull` di atas saat `rd_ptr` biner = 3 (`0011`) dan `wr_ptr` biner = 11 (`1011`).</p>

  <h4>Batas Cakupan</h4>
  <p>Kedalaman Async FIFO dengan Gray-code pointer standar wajib berupa pangkat dua (2^k) agar transisi wrap-around tetap berjarak Hamming-1.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Bab 15 (Circular FIFO) dan Bab 16.A–C (2-FF + Gray code).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan `~rq2_wptr[k]` hanya pada 1 MSB seperti biner biasa alih-alih membalik 2 MSB pada Gray code (yang menyebabkan kesalahan deteksi `full` pada setengah putaran memori!).</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi Struktural CDC dan Simulasi Metasabilitas RTL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada metode verifikasi aturan struktural Clock Domain Crossing serta teknik injeksi jitter/metastabilitas acak pada simulasi fungsional RTL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh lintasan sinyal lintas domain clock terlindungi oleh struktur sinkronisator yang sah dan bebas dari cacat reconvergence, glitch kombinasional, atau ketidakpastian simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan simulasi RTL deterministik standar: flip-flop simulasi tidak pernah masuk ke keadaan metastabil X kecuali diinjeksi</li>
    <li>Aturan verifikasi struktural CDC: tidak ada logika kombinasional sebelum 2-FF synchronizer, tidak ada fan-out ke dua sinkronisator terpisah</li>
    <li>Deteksi reconvergence (konvergensi ulang): dua sinyal yang disinkronkan terpisah lalu digabung kembali oleh gerbang logika pada domain tujuan</li>
    <li>Teknik simulasi injeksi penundaan acak (0 atau 1 siklus clock tujuan) pada model sinkronisator untuk menguji toleransi protokol handshake/FIFO</li>
    <li>Konstrain penempatan dan pembatasan tunda (set_false_path vs set_max_delay) di tingkat konsep RTL agar sinkronisator tidak dipecah oleh optimasi</li>
    <li>Rujukan utama: Cummings (2008), pp. 1–38; Sutherland (2017), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reconvergence CDC adalah kondisi struktural di mana dua atau lebih jalur sinyal dari domain clock sumber melintasi batas domain melalui sinkronisator independen, kemudian bertemu kembali pada logika kombinasional di domain tujuan sehingga berpotensi menghasilkan nilai transien ilegal akibat skew 1 siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidakpastian kedatangan lintas-sinkronisator untuk dua sinyal paralel: Delta_t_skew = +/- 1 * T_dst + t_route_diff. Jika Delta_t_skew != 0 menyebabkan kombinasi keadaan ilegal pada domain tujuan, probabilitas kegagalan per transisi mendekati 1 tanpa enkoding Gray atau DMUX handshake.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua sinyal kontrol req_a dan req_b dari domain clk_src (100 MHz) masing-masing melewati 2-FF synchronizer terpisah menuju domain clk_dst (f_dst = 133 MHz, T_dst = 7,52 ns), lalu digabung oleh gerbang AND (start = req_a_sync &amp; req_b_sync). Dengan selisih tunda routing t_route_diff = 0,40 ns, jendela ketidakpastian kedatangan mencapai Delta_t_skew = +/- 7,52 + 0,40 ns (rentang -7,12 ns hingga +7,92 ns), sehingga selama 1 siklus penuh pasangan (req_a_sync, req_b_sync) dapat bernilai transien ilegal 2'b10 atau 2'b01 dan memicu pulsa start palsu; injeksi penundaan acak {0, 1} siklus pada simulasi langsung menangkap cacat reconvergence ini. Latihan: Hitung rentang Delta_t_skew jika f_dst = 200 MHz (T_dst = 5,00 ns) dan t_route_diff = 0,35 ns, lalu jelaskan cara memperbaiki arsitektur sinyal req_a/req_b agar bebas reconvergence.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip verifikasi struktural CDC dan pemodelan uji di level RTL. Tidak membahas sintaksis khusus berkas SDC/PrimeTime (Buku 06) maupun metodologi testbench UVM penuh (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi desain sinkronisator 2-FF, DMUX, dan Async FIFO pada Subbab 16.B-16.E dan terhubung dengan lintasan verifikasi RTL pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap desain bebas bug CDC hanya karena simulasi RTL standar lulus, menggabungkan dua sinyal hasil 2-FF synchronizer tanpa jaminan perubahan satu-bit (Gray), serta lupa mengunci register sinkronisator dari penggabungan ulang oleh alat sintesis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Manajemen Reset, Clock Gating, dan Desain RTL Hemat Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan strategi menjaga keandalan inisialisasi seluruh sistem melalui distribusi reset yang benar serta teknik menekan daya dinamis di tingkat RTL.</p>

  <details>
  <summary><h3>A. Perbandingan Reset Sinkron versus Reset Asinkron dalam Infrastruktur SoC</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi trade-off arsitektural antara reset sinkron dan asinkron terhadap luas, frekuensi, reset tanpa clock, dan pengujian DFT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi reset (sinkron vs asinkron) berdasarkan kebutuhan hardware target (ASIC vs FPGA, ketersediaan clock saat reset).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reset sinkron: bebas glitch saat reset aktif, tidak butuh aturan recovery/removal asinkron, tetapi membutuhkan minimal 1 pulsa clock aktif agar reset bekerja.</li>
    <li>Reset asinkron: langsung mereset flip-flop meski clock belum berjalan (penting saat PLL belum lock atau kondisi power-on-reset), tetapi rentan terhadap glitch reset dan pelanggaran recovery saat pelepasan.</li>
    <li>Dampak pemilihan reset terhadap pemanfaatan primitif FF/DSP/BRAM di FPGA (beberapa blok DSP/BRAM hanya mendukung reset sinkron).</li>
    <li>Rujukan utama: Cummings, Mills, &amp; Golson (2003), §4–§5; Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reset sinkron adalah sinyal inisialisasi yang hanya memengaruhi nilai keluaran flip-flop pada tepi aktif clock, sedangkan reset asinkron langsung memaksa flip-flop ke nilai awal segera setelah sinyal reset aktif tanpa menunggu tepi clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada desain ASIC dengan N_ff flip-flop, reset sinkron menambahkan beban logika 1 gerbang AND/MUX pada jalur data D (menambah t_su efektif ~30–60 ps), sedangkan reset asinkron memakai pin clear/preset khusus FF yang memengaruhi tunda `reset-to-Q` dan menuntut syarat `t_rec` saat pelepasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pengolah sinyal di FPGA menggunakan blok DSP48 yang register pipelinenya secara fisik hanya memiliki reset sinkron. Jika desainer menulis reset asinkron di RTL untuk blok pengali-akumulator tersebut, alat sintesis terpaksa mengabaikan DSP48 dan membangun pengali dari ratusan LUT biasa (atau menambahkan mux emulasi yang memakan area besar). Sebaliknya, pada sistem kontrol daya baterai dengan osilator clock yang bisa dimatikan saat sleep, pin kontrol utama wajib memakai reset asinkron (melalui reset synchronizer) agar sistem dapat direset meski clock berhenti. Latihan: Susun tabel 5 kriteria perbandingan antara reset sinkron dan reset asinkron.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian analog Power-On-Reset (POR) band-gap pada tingkat transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi perancangan Reset Synchronizer pada Subbab 17.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur flip-flop ber-reset sinkron dan ber-reset asinkron pada satu blok sekuensial yang sama atau memberi sinyal reset asinkron yang tidak disinkronkan pelepasannya.</p>

  </details>

  <details>
  <summary><h3>B. Reset Synchronizer (Asynchronous Assert, Synchronous Deassert)</h3></summary>

  <p><strong>Catatan:</strong> Menjamin seluruh flip-flop dalam satu domain clock melepaskan reset secara serempak dan bebas metastabilitas pada tepi clock yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rangkaian Reset Synchronizer 2-FF dan menjelaskan mengapa pelepasan reset asinkron tanpa sinkronisasi dapat merusak FSM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya pelepasan reset asinkron mentah: sebagian FF keluar dari reset sebelum tepi clock, sebagian lagi sesudah tepi clock -> FSM langsung melompat ke state ilegal pada siklus ke-0!</li>
    <li>Rangkaian Reset Synchronizer: 2 buah D-FF dengan pin async reset terhubung ke `ext_rst_n`, masukan D FF1 diikat ke `1`, keluaran FF2 menjadi `sync_rst_n` bagi domain tersebut.</li>
    <li>Setiap domain clock independen di SoC wajib memiliki Reset Synchronizer-nya sendiri.</li>
    <li>Rujukan utama: Cummings, Mills, &amp; Golson (2003), §6–§7; Harris &amp; Harris (2021), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reset Synchronizer (Asynchronous Assert, Synchronous Deassert) adalah rangkaian 2-FF yang meneruskan penekanan reset eksternal secara asinkron instan (`sync_rst_n = 0`), namun menunda pelepasan reset (`sync_rst_n -> 1`) hingga tepi naik clock domain lokal setelah melalui dua tahap flip-flop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika `ext_rst_n` dilepas (0 -> 1) secara asinkron terhadap `clk`, FF1 mungkin mengalami metastabilitas selama <= 1 siklus `T_clk`, namun FF2 menjamin `sync_rst_n` hanya naik 0 -> 1 tepat `t_c-q` setelah tepi naik `clk` kedua, sehingga seluruh FF hilir menerima `sync_rst_n = 1` dengan waktu penuh `T_clk - t_c-q - t_skew >= t_rec`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah FSM one-hot 8-bit memakai reset asinkron `ext_rst_n` mentah pada `f_clk = 400 MHz` (T_clk = 2,5 ns). Karena panjang kabel routing `ext_rst_n` berbeda 400 ps ke tiap bit FF, saat tombol reset dilepas dekat tepi clock, bit IDLE (`Q[0]`) sempat melihat reset lepas dan turun dari `1` ke `0`, sementara bit `Q[1]` belum melihat reset lepas -> seluruh 8 bit menjadi `00000000` (zero-hot deadlock!) tepat saat start. Memasang Reset Synchronizer 2-FF pada `clk` memastikan `sync_rst_n` baru dilepas sinkron setelah tepi clock sehingga seluruh 8 FF memulai siklus ke-1 secara serempak. Latihan: Gambar skematik 2-FF Reset Synchronizer aktif-rendah (`rst_n`) dan jelaskan mengapa D pada FF1 diikat ke `1'b1` (bukan `1'b0`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penempatan buffer pohon reset fisik di tahap Place &amp; Route (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah partial reset yang disinggung pada Bab 2.D dan Bab 6.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai 2-FF synchronizer data biasa (tanpa pin async reset pada FF1/FF2) untuk sinyal reset, yang akan gagal melakukan reset apabila clock belum berjalan saat reset ditekan.</p>

  </details>

  <details>
  <summary><h3>C. Integrated Clock Gating (ICG) di Tingkat RTL: Pemetaan Enable ke Sel Bebas-Glitch</h3></summary>

  <p><strong>Catatan:</strong> Menghemat daya dinamis jaringan clock dan register dengan mematikan pulsa clock secara aman pada register yang sedang idle.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya clock gating berbasis gerbang AND sederhana dan cara kerja sel ICG latch-based agar bebas glitch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen daya dinamis clock: jaringan clock + toggle internal D-FF menyumbang 30–50% total daya dinamis chip.</li>
    <li>Mengapa `gclk = clk &amp;&amp; en` langsung dengan gerbang AND menghasilkan glitch fatal (clock terpotong/runt pulse) saat `en` berubah ketika `clk == 1`.</li>
    <li>Sel Integrated Clock Gating (ICG): latch aktif-rendah (menangkap `en` hanya saat `clk == 0`) diikuti gerbang AND.</li>
    <li>Cara menulis RTL ramah ICG: cukup gunakan `if (en) q <= d;` pada bank register multi-bit sehingga sintesis otomatis menyisipkan ICG.</li>
    <li>Rujukan utama: Rabaey et al. (2003), Bab 10; Weste &amp; Harris (2011), Bab 10 (§10.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrated Clock Gating (ICG) adalah sel standar latch-AND (active-low latch + 2-input AND) yang membekukan sinyal `enable` selama fase tinggi clock sehingga sinyal `gclk` hanya boleh diaktifkan atau dimatikan ketika `clk == 0`, menjamin pulsa clock keluaran selalu utuh dan bebas glitch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan daya dinamis clock dari gating bank register berlebar W bit dengan rasio aktivitas alpha_en (0 <= alpha_en <= 1) adalah Delta_P_clk = (1 - alpha_en) * (C_clk_FF * W + C_wire_local) * V_DD^2 * f_clk; di sisi lain, sinyal `en` wajib memenuhi syarat setup ke latch ICG sebelum tepi turun/naik sesuai tipe ICG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bank register 64-bit hanya memperbarui nilainya pada 10% siklus (`alpha_en = 0,10`). Bila memakai mux-enable biasa (`q <= en ? d : q`), seluruh 64 FF tetap menerima 100% pulsa clock di setiap siklus (membuang daya clock internal FF!). Dengan membiarkan alat sintesis memetakan `if (en)` ke 1 sel ICG (dengan `test_en` bypass untuk DFT), 90% pulsa clock lokal ke 64 FF tersebut dihentikan tanpa menambah 64 buah mux 2:1, menghemat ~85–90% daya clock register bank tersebut. Latihan: Gambar bentuk gelombang untuk `clk`, `en` (berubah saat `clk=1`), keluaran AND polos (`clk &amp; en`), dan keluaran ICG latch-based.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan fisik transistor sel ICG maupun penyeimbangan clock tree pasca-ICG (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep register enable dari Bab 2.D dengan sudut pandang efisiensi daya ASIC/SoC.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis clock gating manual di RTL menggunakan ekspresi `assign gclk = clk &amp; en;` yang memutus-mutus pulsa clock dan menggagalkan Static Timing Analysis.</p>

  </details>

  <details>
  <summary><h3>D. Operand Isolation dan Data Gating untuk Menekan Switching Activity Datapath</h3></summary>

  <p><strong>Catatan:</strong> Mencegah unit aritmetika besar (seperti multiplier 32-bit) ikut menghitung dan membuang daya ketika hasilnya tidak dipakai oleh mux hilir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teknik operand isolation pada datapath RTL dan menghitung pengurangan aktivitas switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemborosan daya tersembunyi: sebuah multiplier atau barrel shifter terus melakukan switching internal setiap kali masukannya berubah, meski sinyal `valid` atau selektor mux sedang memilih cabang lain.</li>
    <li>Teknik Operand Isolation: memasang gerbang AND/latch penahan (`op_a_iso = op_en ? op_a : 0` atau menahan nilai sebelumnya) di masukan unit aritmetika berat.</li>
    <li>Perbandingan biaya gerbang isolasi (1 AND per bit) vs daya yang dihemat pada unit O(W^2) seperti multiplier.</li>
    <li>Rujukan utama: Rabaey et al. (2003), Bab 11; Sutherland (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operand isolation adalah teknik desain RTL hemat daya yang membekukan masukan sinyal menuju blok kombinasional berdaya tinggi (seperti pengali atau ALU lebar) selama siklus di mana keluaran blok tersebut tidak digunakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk operator berdaya aktif P_op (misal multiplier W x W bit berkapasitas switched C_mul >> W * C_AND) yang hanya dibutuhkan pada fraksi waktu alpha_use: isolasi operan mengganti switching tak perlu menjadi biaya kecil P_iso ~ 2 * W * C_AND * V_DD^2 * f_clk * alpha_in, menghasilkan penghematan bersih bila (1 - alpha_use) * P_op >> P_iso.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah ALU memiliki pengali 32x32-bit (kapasitansi switched efektif 18 pF) dan penjumlah 32-bit (1,2 pF) yang keduanya membaca langsung dari bus register file `rs1` dan `rs2`, lalu hasilnya dipilih oleh mux keluaran. Jika instruksi perkalian hanya muncul 15% dari waktu (`alpha_use = 0,15`), selama 85% siklus lainnya pengali tetap menghabiskan daya ~0,85 * 18 pF * V^2 * f! Dengan memasang AND-gating pada masukan pengali (`mul_a = is_mul ? rs1 : 32'd0` atau latch penahan), daya dinamis pengali saat instruksi non-mul turun hampir ke nol (hemat ~85% daya pengali!). Latihan: Bandingkan `is_mul ? rs1 : 0` vs `latch` penahan nilai lama jika dua instruksi non-mul berturutan diikuti instruksi mul.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik multi-Vt atau power gating (sleep transistor) tingkat sel fisik (Buku 02 &amp; Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik clock gating register pada Subbab 17.C dengan penghematan daya pada awan kombinasional datapath (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan operand isolation pada operator kecil seperti adder 8-bit atau gerbang logika sederhana, di mana tambahan mux/AND justru memakan daya lebih besar daripada daya yang dihemat.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Reset Parsial dan Pengurangan Daya pada Memori &amp; FSM RTL</h3></summary>

  <p><strong>Catatan:</strong> Mengoptimalkan distribusi reset dan konsumsi daya dinamis di tingkat arsitektur RTL tanpa mengorbankan kebenaran fungsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah register yang wajib di-reset vs tidak wajib di-reset serta menerapkan penghematan daya pada FSM dan memori FIFO.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reset selektif: hanya register kendali (`state`, `valid`, `ptr`, `cnt`) yang di-reset; register payload data dan array memori besar dibiarkan tak-ter-reset (menghemat area FF non-reset yang lebih kecil dan fanout reset).</li>
    <li>Dampak X-propagation di simulasi jika register tak-ter-reset terbaca sebelum ditulis (cara mencegahnya dengan `valid` gating).</li>
    <li>Penghematan daya memori FIFO/RAM: menonaktifkan pin `chip_enable`/`rd_en` saat tidak ada transaksi pembacaan.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 5; Cummings (2000), §6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi reset parsial (selective reset) adalah kebijakan desain RTL yang hanya menghubungkan jaringan reset ke register status, pointer, dan kontrol aliran, sementara register datapath hilir dikawal oleh sinyal `valid` tanpa reset fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah modul RTL memiliki N_ctrl flip-flop kontrol dan N_data flip-flop datapath (umumnya N_data / N_ctrl >= 10), reset selektif mengurangi ukuran beban jaringan reset sebesar (N_ctrl / (N_ctrl + N_data)) — memangkas kebutuhan buffer pohon reset dan luas sel FF hingga ~10–15% pada bagian datapath.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pipeline pengolah video 4K memiliki 2.048 bit register data piksel per tahap dan 4 bit register kendali (`valid`, `sof`, `eol`, `err`). Dengan tidak mereset 2.048 bit piksel di setiap tahap dan hanya mereset 4 bit kendali, beban fanout reset turun > 99%. Selama bit `valid == 0`, logika hilir dilarang memakai nilai data piksel tersebut sehingga nilai tak-terinisialisasi (`X` di simulasi) tidak pernah merusak keluaran. Latihan: Identifikasi mana saja register yang wajib di-reset pada modul Skid Buffer (Bab 14.C).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar UPF/CPF (Unified Power Format) untuk multi-voltage domain (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan praktik pipeline valid-gated (Bab 12.E) dan pencegahan X-propagation (Bab 18.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan port keluaran modul atau sinyal kendali membaca register data tak-ter-reset tanpa pengawal `valid`, yang memicu X-propagation di simulasi gate-level atau keadaan acak di silikon.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Gaya Pengkodean RTL yang Dapat Disintesis dan Verifikasi Struktural</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum disiplin penulisan RTL bersih (bebas latch tak-disengaja, bebas race condition, dan lolos lint) serta metodologi testbench siklus-akurat untuk memvalidasi desain.</p>

  <details>
  <summary><h3>A. Pencegahan Inferensi Latch Tak-Disengaja: Default Awal dan Case Lengkap</h3></summary>

  <p><strong>Catatan:</strong> Menghindari jebakan klasik RTL kombinasional di mana cabang `if` atau `case` yang tidak lengkap memaksa alat sintesis menyisipkan D-latch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi setiap jalur penugasan tak lengkap pada blok logika kombinasional dan mengeliminasi inferensi latch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan inferensi memori: setiap variabel yang ditugaskan di dalam blok kombinasional WAJIB diberi nilai pada SELURUH kemungkinan cabang eksekusi; bila tidak, sintesis menyisipkan latch untuk mempertahankan nilai lama.</li>
    <li>Teknik pencegahan 1: menetapkan nilai default pada baris paling atas blok kombinasional sebelum `if` / `case`.</li>
    <li>Teknik pencegahan 2: selalu menyertakan cabang `else` dan `default:` pada `case` (dan menghindari pragmas berbahaya seperti `full_case`/`parallel_case` bila tidak mutlak perlu).</li>
    <li>Rujukan utama: Sutherland &amp; Mills (2006), Bab 4; Sutherland (2017), Bab 4 &amp; Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unintentional latch inference terjadi ketika deskripsi blok logika kombinasional tidak mendefinisikan nilai keluaran baru pada satu atau lebih kombinasi masukan, sehingga alat sintesis menyimpulkan elemen penyimpan peka-level (D-latch) untuk menahan nilai sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk blok kombinasional dengan M kondisi cabang dan K sinyal keluaran, syarat bebas latch menuntut seluruh K sinyal terdefinisi pada 100% ruang kombinasi 2^n masukan — hal ini dijamin secara struktural jika seluruh K sinyal diinisialisasi ke nilai aman (misal `next_state = state; out = 0;`) sebelum percabangan dimulai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok FSM kombinasional 4-state (`IDLE, RUN, WAIT, DONE`), seorang desainer menulis `case (state) IDLE: if (go) next = RUN; ...` tanpa memberi `next = state;` di awal blok maupun `else` di dalam `IDLE`. Ketika `state == IDLE` dan `go == 0`, variabel `next` tidak diberi nilai! Alat sintesis langsung menyisipkan D-latch di belakang `next`, yang merusak analisis STA dan memicu kegagalan hold/glitch. Menambahkan `next = state; out = 1'b0;` tepat di baris pertama blok kombinasional menutup seluruh cabang yang terlewat secara otomatis. Latihan: Temukan 2 potensi latch pada potongan kode `if (a) begin y = 1; if (b) z = 0; end else y = 0;`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis spesifik atribut `always_comb` SystemVerilog atau `process` VHDL (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan bahasan transparansi D-latch Bab 2.A dengan pola pengkodean FSM pada Subbab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan direktif sintesis `// synopsys full_case` untuk membungkam peringatan latch, yang justru membuat simulasi RTL (mempertahankan nilai lama) berbeda total dari netlist hasil sintesis (menganggap cabang tak tertulis sebagai don't care).</p>

  </details>

  <details>
  <summary><h3>B. Pola Pengkodean FSM Terstruktur (1-Block, 2-Block, dan 3-Block Style)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga gaya arsitektur penulisan FSM di RTL serta kelebihan masing-masing bagi keterbacaan, debugging, dan kualitas sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola FSM 1-blok, 2-blok, dan 3-blok serta memilih pola terbaik untuk mesin Moore, Mealy, dan Registered Output.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1-Block FSM (satu blok sekuensial): seluruh logika transisi &amp; keluaran berada di dalam blok flip-flop -> ringkas tetapi sulit membuat keluaran Mealy atau melihat sinyal `next_state` saat debugging.</li>
    <li>2-Block FSM (1 blok sekuensial `state <= next_state` + 1 blok kombinasional `next_state` &amp; `out`): pemisahan jelas antara register dan logika, standar industri untuk Moore/Mealy.</li>
    <li>3-Block FSM (1 blok sekuensial state + 1 blok kombinasional `next_state` + 1 blok sekuensial/kombinasional `out`): ideal untuk Lookahead Registered Output (Bab 7.C).</li>
    <li>Rujukan utama: Cummings (2000), §2–§4; Sutherland (2017), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2-Block FSM coding style adalah pola pemodelan RTL yang memisahkan secara fisik blok sekuensial (hanya berisi flip-flop pembaruan `state <= next_state` dan reset) dari blok kombinasional (berisi evaluasi `next_state` dan logika keluaran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pola 3-Block Registered Output FSM, latensi port keluaran tetap 0 siklus ekstra terhadap perubahan state (T_c-o = t_c-q) dengan mengorbankan tambahan tepat P buah flip-flop keluaran (untuk P sinyal keluaran) dibanding 2-Block Moore combinational output.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pengendali memori menggunakan pola 2-Block untuk logika transisinya, tetapi memiliki sinyal kritis `cs_n` dan `we_n` yang tidak boleh ber-glitch. Dengan meningkatkan strukturnya menjadi 3-Block Lookahead Registered Output (Blok 1: `state <= next_state`; Blok 2: `next_state` kombinasional; Blok 3: `always_ff` mengevaluasi `next_state` lalu mendaftarkan `cs_n <= ...; we_n <= ...`), kode tetap terstruktur rapi, sinyal `next_state` mudah dipantau di waveform simulator, dan seluruh pin keluaran chip 100% bebas glitch! Latihan: Identifikasi kelemahan utama pola 1-Block apabila sebuah keluaran Mealy harus bereaksi pada siklus yang sama dengan datangnya sinyal `req`.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh sintaksis lengkap bahasa Verilog/SystemVerilog/VHDL dibahas di Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teori Moore/Mealy/Registered Mealy (Bab 4 &amp; Bab 7.C) ke struktur blok kode RTL.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pola 1-Block lalu secara tak sengaja menempatkan penugasan blocking di dalamnya atau mencoba membaca nilai `state` baru di dalam siklus yang sama (yang menyebabkan keluaran tertinggal 1 siklus lebih lambat dari dugaan).</p>

  </details>

  <details>
  <summary><h3>C. Semantik Penugasan Blocking vs Non-Blocking dalam Model Eksekusi RTL</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan aturan fundamental event-scheduling simulator agar model simulasi RTL cocok 100% dengan perilaku perangkat keras sinkron pasca-sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme evaluasi event queue (active vs NBA region) dan menerapkan aturan penugasan bebas race-condition.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan semantik: Blocking (`=` / variabel segera) mengeksekusi dan memperbarui nilai seketika; Non-Blocking (`<=` / sinyal terjadwal) membaca semua sisi kanan di wilayah aktif lalu memperbarui sisi kiri serentak di akhir siklus delta.</li>
    <li>Mengapa pemakaian blocking (`=`) pada dua register bertingkat (`q1 = d; q2 = q1;`) menciptakan shift-register race condition di simulator meski tampak seperti 2 flip-flop.</li>
    <li>Aturan emas Cummings: pakai Non-Blocking untuk seluruh logika sekuensial (flip-flop &amp; latch), pakai Blocking untuk seluruh logika kombinasional, dan jangan mencampur keduanya dalam satu blok.</li>
    <li>Rujukan utama: Cummings (2000/2003), *Nonblocking Assignments in Verilog Synthesis*; Sutherland &amp; Mills (2006), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulation race condition pada RTL terjadi ketika dua proses sekuensial yang dipicu oleh tepi clock yang sama memiliki hasil akhir yang bergantung pada urutan acak eksekusi simulator akibat penggunaan penugasan blocking (`=`) pada register.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam model antrean peristiwa IEEE, penugasan Non-Blocking (`<=`) memisahkan fase evaluasi RHS (di Active Region) dan fase pembaruan LHS (di Non-Blocking Assignment / NBA Region), sehingga untuk N buah register berantai `q_i <= q_{i-1}`, nilai seluruh register setelah tepi clock selalu deterministik dan independen terhadap urutan penulisan blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua blok sekuensial terpisah menulis `always @(posedge clk) b = a;` dan `always @(posedge clk) c = b;`. Jika simulator menjalankan blok pertama lebih dulu, `c` langsung mendapat nilai baru `a` pada siklus yang sama (seolah 1 FF!); jika simulator menjalankan blok kedua lebih dulu, `c` mendapat nilai lama `b` (seolah 2 FF!). Setelah disintesis, hardware tetap membuat 2 FF sehingga terjadi simulation-synthesis mismatch! Mengubah keduanya ke `<=` menjamin `c` selalu tertunda tepat 1 siklus di belakang `b` pada semua simulator dan di silikon. Latihan: Jelaskan mengapa pada blok kombinasional murni (misal menghitung `tmp = a + b; y = tmp &amp; c;`) justru wajib memakai penugasan blocking (`=`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas seluruh 17 region event queue SystemVerilog untuk verifikasi/assertion (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kesesuaian antara model eksekusi sinkron Bab 1.B dan hasil simulasi RTL.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai penugasan non-blocking (`<=`) di dalam blok kombinasional berantai, yang menyebabkan variabel antara tidak langsung terlihat oleh baris di bawahnya pada evaluasi pertama.</p>

  </details>

  <details>
  <summary><h3>D. RTL Linting: Width Mismatch, Multi-Driven Net, Combinational Loop, dan X-Propagation</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit cacat struktural statis kode RTL sebelum masuk ke tahap sintesis dan simulasi panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki empat kategori kesalahan lint RTL paling berbahaya sebelum sintesis dijalankan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Width mismatch &amp; implicit truncation/extension: memotong MSB atau salah tanda saat menjumlahkan sinyal berlebar berbeda.</li>
    <li>Multi-driven net: satu sinyal ditugaskan oleh dua blok prosedural terpisah (menghasilkan konflik `X` di simulasi dan error sintesis).</li>
    <li>Combinational loop: jalur melingkar tanpa flip-flop yang membuat simulator macet (infinite zero-delay loop) dan hardware berosilasi.</li>
    <li>X-optimism vs X-pessimism: bagaimana percabangan `if (cond)` memperlakukan kondisi tak-diketahui `X` sebagai false (`else`), menyembunyikan bug reset di simulasi RTL.</li>
    <li>Rujukan utama: Sutherland &amp; Mills (2006), Bab 2, Bab 5, &amp; Bab 7; Sutherland (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RTL Linting adalah analisis statis tanpa simulasi terhadap kode RTL untuk mendeteksi cacat struktural, ketidakkonsistenan tipe/lebar bit, potensi latch, pelanggaran aturan CDC, dan pola yang rawan menimbulkan ketidakcocokan simulasi-sintesis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan konsistensi lebar bit pada penugasan `Y[W_y-1:0] = A[W_a-1:0] + B[W_b-1:0]`: tanpa pelebaran eksplisit, operator `+` dievaluasi pada lebar `max(W_y, W_a, W_b)`; kesalahan umum terjadi ketika hasil perantara di-shift atau dibandingkan sebelum dilebarkan ke `W_y`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul menghitung rata-rata dua bilangan 8-bit: `avg[7:0] = (a[7:0] + b[7:0]) >> 1;`. Karena seluruh operan di sisi kanan hanya selebar 8-bit (dan target `avg` juga 8-bit!), penjumlahan `200 + 200 = 400` (`9'b1_1001_0000`) terpotong ke 8 bit menjadi `144` (`8'b1001_0000`) SEBELUM digeser kanan 1 bit, menghasilkan rata-rata palsu `72` alih-alih `200`! Perbaikannya adalah menyambungkan bit carry nol eksplisit: `({1'b0, a} + {1'b0, b}) >> 1`. Selain itu, pada `if (rst_n == 0)` di simulasi, jika `rst_n = X`, cabang `else` dieksekusi (X-optimism) sehingga bug belum ter-reset tersembunyi hingga simulasi gate-level. Latihan: Perbaiki contoh width mismatch pada perkalian bertanda 8-bit x 8-bit yang hasilnya dimasukkan ke akumulator 20-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi skrip tool lint komersial tertentu (SpyGlass/Ascent Lint) secara spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kontrol kualitas wajib sebelum kode RTL diserahkan ke sintesis logika (Buku 05).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan lint `width mismatch` atau `unconnected port` karena mengira kode yang lolos kompilasi simulator sudah pasti benar.</p>

  </details>

  <details>
  <summary><h3>E. Testbench RTL Siklus-Akurat: Stimulus Terkendali, Scoreboard Mandiri, dan Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Merancang kerangka pengujian fungsional mandiri (self-checking testbench) untuk membuktikan kebenaran desain RTL sebelum sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun testbench RTL ber-scoreboard otomatis yang menguji sudut batas (corner cases), backpressure acak, dan cakupan transisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkit clock &amp; reset terstruktur beserta aturan waktu penggerak stimulus (drive pada tepi berlawanan atau dengan delay kecil setelah tepi aktif agar bebas race).</li>
    <li>Arsitektur Self-Checking Scoreboard: membandingkan keluaran DUT siklus-per-siklus terhadap model referensi (golden reference) dan antrean transaksi yang diharapkan.</li>
    <li>Skenario uji wajib: kasus ekstrem (0, max, min-negatif), back-to-back burst, randomized `valid`/`ready` stalls, dan pelepasan reset di tengah operasi.</li>
    <li>Rujukan utama: Harris &amp; Harris (2021), Bab 4 (§4.9); Sutherland (2017), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Self-checking testbench adalah lingkungan simulasi yang secara otomatis membangkitkan stimulus, memprediksi keluaran yang benar melalui golden model independen, membandingkan respons DUT pada tiap transaksi, serta melaporkan `PASS`/`FAIL` secara deterministik tanpa inspeksi waveform manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk antarmuka streaming dengan handshake `valid/ready`, uji stres acak menetapkan probabilitas aktif per siklus p_valid dan p_ready dalam rentang [0,1..1,0] serta mengukur total transaksi lolos N_pass == N_sent dan 0 transaksi hilang/duplikat pada seluruh mode operasi (termasuk sudut p_ready = 0 selama > D_FIFO siklus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menguji modul Upsizer 32->128-bit + FIFO 16-entri (Bab 14.E &amp; Bab 15), testbench tidak cukup hanya mengirim 1 paket berukuran kelipatan 4 word dengan `ready_out = 1`! Testbench mandiri harus: (1) mengacak `valid_in` dan `ready_out` (menguji kondisi FIFO kosong, penuh, dan `almost_full`), (2) mengirim paket panjang 1, 2, 3, 4, dan 5 word (menguji pembilasan `last_in` ganjil), (3) menaruh tiap byte yang dikirim ke dalam antrean referensi byte-per-byte di scoreboard, lalu memverifikasi setiap beat 128-bit yang keluar berdasarkan mask `keep_out` hingga antrean referensi kosong dengan 0 mismatch. Latihan: Rancang daftar 6 skenario uji wajib untuk memverifikasi Skid Buffer (Bab 14.C).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi verifikasi UVM berbasis kelas berorientasi objek ataupun formal SVA secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian pembangunan RTL Buku 03 dengan verifikasi menyeluruh sebelum masuk ke Buku 04 (HDL Lanjut) dan Buku 05 (Sintesis).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji testbench hanya dengan membaca waveform secara visual untuk 1–2 kasus normal, yang hampir selalu melewatkan bug off-by-one saat backpressure dan kondisi batas kosong/penuh.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>ARM Limited. (2021). AMBA AXI-Stream Protocol Specification (ARM IHI 0051B, Version 1.0/1.1).</li>
  <li>Cummings, C. E. (2000). "Coding and Scripting Techniques for FSM Designs with Synthesis-Optimized, Glitch-Free Outputs." SNUG Boston 2000 (Synopsys Users Group), pp. 1–20.</li>
  <li>Cummings, C. E. (2000/2003). "Nonblocking Assignments in Verilog Synthesis, Coding Styles That Kill!" SNUG San Jose 2000 (Synopsys Users Group), pp. 1–24.</li>
  <li>Cummings, C. E. (2002). "Simulation and Synthesis Techniques for Asynchronous FIFO Design." SNUG San Jose 2002 (Synopsys Users Group), pp. 1–21.</li>
  <li>Cummings, C. E., Mills, D., &amp; Golson, S. (2003). "Asynchronous &amp; Synchronous Reset Design Techniques — Part Deux." SNUG Boston 2003 (Synopsys Users Group), pp. 1–28.</li>
  <li>Cummings, C. E. (2008). "Clock Domain Crossing (CDC) Design &amp; Verification Techniques Using SystemVerilog." SNUG Boston 2008 (Synopsys Users Group), pp. 1–38.</li>
  <li>Dally, W. J., &amp; Harting, R. C. (2012). Digital Design: A Systems Approach. Cambridge University Press. ISBN 978-0-521-19950-6.</li>
  <li>Gajski, D. D. (1997). Principles of Digital Design. Prentice Hall. ISBN 978-0-13-301144-9.</li>
  <li>Harris, S. L., &amp; Harris, D. M. (2021). Digital Design and Computer Architecture: RISC-V Edition. Morgan Kaufmann / Elsevier. ISBN 978-0-12-820064-3.</li>
  <li>Leiserson, C. E., &amp; Saxe, J. B. (1991). "Retiming Synchronous Circuitry." Algorithmica, Vol. 6, No. 1–6, pp. 5–35.</li>
  <li>Mealy, G. H. (1955). "A Method for Synthesizing Sequential Circuits." Bell System Technical Journal, Vol. 34, No. 5, pp. 1045–1079.</li>
  <li>Moore, E. F. (1956). "Gedanken-experiments on Sequential Machines." In Automata Studies (Annals of Mathematics Studies, No. 34), Princeton University Press, pp. 129–153.</li>
  <li>Rabaey, J. M., Chandrakasan, A., &amp; Nikolić, B. (2003). Digital Integrated Circuits: A Design Perspective (2nd ed.). Prentice-Hall / Pearson. ISBN 978-0-13-090996-1.</li>
  <li>Sutherland, S. (2017). RTL Modeling with SystemVerilog for Simulation and Synthesis: Using SystemVerilog for ASIC and FPGA Design. Sutherland HDL / CreateSpace. ISBN 978-1-5467-7634-5.</li>
  <li>Sutherland, S., &amp; Mills, D. (2006). Verilog and SystemVerilog Gotchas: 101 Common Coding Errors and How to Avoid Them. Springer. ISBN 978-0-387-71714-2.</li>
  <li>Vahid, F. (2010). Digital Design with RTL Design, VHDL, and Verilog (2nd ed.). John Wiley &amp; Sons. ISBN 978-0-470-53108-2.</li>
  <li>Weste, N. H. E., &amp; Harris, D. M. (2011). CMOS VLSI Design: A Circuits and Systems Perspective (4th ed.). Addison-Wesley / Pearson. ISBN 978-0-321-54774-3.</li>
</ul>
