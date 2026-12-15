<h1>Verilog dan VHDL: Bahasa Deskripsi Perangkat Keras</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas sintaksis, semantik simulasi berbasis kejadian, aturan tipe data, pemodelan struktural/dataflow/behavioral, penyandian RTL siap-sintesis, dan konstruksi verifikasi fungsional pada Verilog (IEEE Std 1364-2005), SystemVerilog (IEEE Std 1800-2017/2023), serta VHDL (IEEE Std 1076-2008/2019), meliputi evolusi standar dan paradigma konkurensi perangkat keras, elemen leksikal dan sistem logika 4-state/9-state (`logic` vs `std_logic`), anatomi `module` vs `entity`/`architecture` beserta pencegahan implicit net (`default_nettype none`) dan `bind`, pemodelan `assign`/`when-else`/`with-select` dan replikasi berparameter (`parameter`/`generic`/`generate`), antrean kejadian simulasi (*Stratified Event Queue*, wilayah Preponed/Observed/Reactive, siklus delta VHDL, eliminasi *race condition*, dan model tunda inertial/transport), blok prosedural kombinasional (`always_comb`/`always @(*)`/`process(all)`/`always_latch`) serta eliminasi latch tak disengaja, blok prosedural sekuensial (`always_ff`, `rising_edge(clk)`, template reset, blocking vs non-blocking, `signal` vs `variable` VHDL, gaya FSM 2-blok/3-blok), operator HDL, aturan panjang bit *self-determined* vs *context-determined*, aritmetika `signed`/`unsigned`/`IEEE.numeric_std`, dan *indexed part-select*, percabangan `if-else`/`case`/`unique`/`priority`/`case inside`/`case?` serta perulangan statis `for` (`break`/`continue`/`return`), tipe data terstruktur dan paket (`enum`, `struct packed`, `union packed`, `record`, `package`, `typedef`/`subtype`, `$bits`/`'range`), antarmuka SystemVerilog `interface`/`modport`, inferensi memori RAM/ROM dan `$readmemh`/`textio`, serta atribut sintesis `(* ... *)`, subset siap-sintesis dan pencegahan *pre/post-synthesis mismatch*, testbench klasik (`clocking block`, BFM, *self-checking*, VCD), OOP dan *constrained-random verification* (`class`, `queue`, `associative array`, `rand`/`constraint`, `fork-join`, `mailbox`, `virtual interface`), SystemVerilog Assertions (SVA & PSL VHDL), Functional Coverage (`covergroup`/`coverpoint`/`cross`), pengantar UVM (IEEE Std 1800.2-2020), serta simulasi campuran (*mixed-language*), DPI-C, dan alur *linting* HDL. Buku ini TIDAK membahas aljabar Boolean abstrak dan peta Karnaugh (Buku 01), desain transistor CMOS dan sel standar (Buku 02), teori perancangan arsitektur FSM/FSMD/pipeline/CDC/FIFO secara konseptual (Buku 03), algoritma sintesis logika dan technology mapping (Buku 05), Static Timing Analysis PrimeTime/SDC (Buku 06), arsitektur internal FPGA spesifik vendor Vivado/Quartus (Buku 07), maupun physical design VLSI floorplanning hingga GDSII (Buku 08).</p>

<h2>Daftar Bab Buku 04</h2>

<details>
<summary><h2>Bab 1: Evolusi Standar HDL, Paradigma Konkurensi Perangkat Keras, dan Perbandingan Verilog/SystemVerilog vs VHDL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada sejarah standar IEEE untuk Verilog, SystemVerilog, dan VHDL, perbedaan fundamental antara eksekusi perangkat keras konkurensi dan perangkat lunak sekuensial, serta kriteria pemilihan bahasa di industri ASIC dan FPGA.</p>

  <details>
  <summary><h3>A. Lahirnya HDL dan Garis Waktu Standar IEEE 1364, IEEE 1800, dan IEEE 1076</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menelusuri evolusi standar resmi Verilog, SystemVerilog, dan VHDL serta implikasinya terhadap kompatibilitas kode lintas-alat EDA.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan perbedaan cakupan fitur antara standar IEEE 1364-2005 (Verilog), IEEE 1800-2017/2023 (SystemVerilog), dan IEEE 1076-2008/2019 (VHDL) saat memilih dialek proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul Verilog (Gateway Design Automation, 1984) hingga penggabungan IEEE 1364-2005 ke dalam IEEE 1800-2009/2017/2023.</li>
    <li>Asal-usul VHDL (program VHSIC DoD AS, berbasis Ada) dari IEEE 1076-1987 hingga IEEE 1076-2008 dan 1076-2019 (integrasi PSL).</li>
    <li>Status akhir IEEE 1364-2005 sebagai standar Verilog terakhir sebelum seluruh pengembangan berlanjut di IEEE 1800.</li>
    <li>Rujukan utama: IEEE Std 1364-2005 (halaman iv); IEEE Std 1800-2023 (Pendahuluan); IEEE Std 1076-2019 (Pendahuluan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hardware Description Language (HDL) adalah bahasa formal yang dapat dibaca mesin dan manusia untuk memodelkan struktur, perilaku konkurensi, dan pewaktuan rangkaian elektronik digital pada berbagai tingkat abstraksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan flag kompiler berdasarkan standar: Verilog-2001/2005 memakai `-g2005` / `+verilog2001ext+.v`; SystemVerilog memakai `-sv` (IEEE 1800-2017/2023); VHDL-2008/2019 memakai `-2008` / `-2019`. Kompatibilitas mundur IEEE 1800 menjamin modul IEEE 1364-2005 valid dikompilasi sebagai SystemVerilog sepanjang tidak memakai kata kunci baru (misalnya `logic`, `bit`, `interface`) sebagai pengenal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah proyek warisan memakai nama sinyal `logic` di berkas `.v` (IEEE 1364-2005). Saat dikompilasi dengan flag `-sv` (IEEE 1800), kompilator menolak karena `logic` adalah kata kunci cadangan SystemVerilog; solusinya adalah memisahkan unit kompilasi atau memakai direktif `` `begin_keywords "1364-2005" `` hingga `` `end_keywords ``. Latihan: Identifikasi 5 kata kunci IEEE 1800-2017 yang berpotensi bentrok jika berkas Verilog-2001 dikompilasi dalam mode SystemVerilog.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail sintaksis tiap konstruksi bahasa (dibahas di Bab 2–17) maupun sejarah semikonduktor transistor (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks standar bagi seluruh pembahasan sintaksis dan kompatibilitas kompilator pada Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan fitur SystemVerilog seperti `always_ff` atau `logic` ke dalam berkas yang dikompilasi sebagai Verilog-2001 murni tanpa mengaktifkan dukungan IEEE 1800.</p>

  </details>

  <details>
  <summary><h3>B. Paradigma Konkurensi Perangkat Keras vs Eksekusi Sekuensial Perangkat Lunak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini meluruskan miskonsepsi pemrogram perangkat lunak saat berpindah ke bahasa deskripsi perangkat keras.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan eksekusi paralel antar-blok konkurensi HDL dengan eksekusi berurutan di dalam blok prosedural.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model eksekusi CPU (fetch-decode-execute satu instruksi per saat) vs jaringan gerbang fisik yang aktif serentak.</li>
    <li>Pernyataan konkurensi tingkat modul/arsitektur (`assign`, instansiasi modul, `always`/`process`) berjalan paralel tanpa bergantung urutan baris.</li>
    <li>Pernyataan sekuensial di dalam `always`/`process` mengevaluasi alur kontrol dari atas ke bawah dalam satu waktu simulasi.</li>
    <li>Rujukan utama: Palnitkar (2003), Bab 1 (§1.2–§1.4); Ashenden (2008), Bab 1 (§1.2–§1.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konkurensi struktural adalah sifat eksekusi simulasi dan sintesis di mana setiap blok prosedural, penugasan kontinu, dan komponen terinstansiasi aktif secara simultan dan dipicu oleh perubahan sinyal pada daftar sensitivitasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terdapat $N$ blok konkurensi independen dalam satu modul/arsitektur, seluruh $N$ blok dievaluasi pada langkah waktu simulasi $t$ yang sama ($\Delta t_{\text{sim}} = 0$ antar-blok), sehingga urutan penulisan blok $B_1$ dan $B_2$ di berkas sumber tidak mengubah topologi perangkat keras hasil sintesis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dua penugasan kontinu Verilog `assign y = a &amp; b;` dan `assign a = x | z;`, meskipun `y` ditulis lebih dulu di baris 10 dan `a` di baris 11, perubahan `x` dari 0 ke 1 tetap memicu pembaruan `a` lalu `y` pada waktu simulasi yang sama (secara fisik kabel `a` terhubung ke gerbang AND `y`). Latihan: Tuliskan tiga pernyataan konkurensi VHDL untuk rangkaian penjumlah setengah (*half-adder*) dalam urutan acak dan tunjukkan mengapa topologi netlist-nya identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail algoritma penjadwalan antrean kejadian (*event queue*) secara internal (dibahas pada Bab 5).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat konseptual sebelum memahami antrean kejadian di Bab 5 serta blok prosedural di Bab 6 dan 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pernyataan `assign` atau blok `always` yang ditulis di bagian atas berkas selalu dieksekusi lebih dahulu daripada blok di bagian bawah.</p>

  </details>

  <details>
  <summary><h3>C. Tingkat Abstraksi Pemodelan HDL: Behavioral, RTL, Dataflow, dan Gate-Level</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan empat tingkat abstraksi penulisan HDL serta hubungannya dengan kelayakan sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan potongan kode HDL ke dalam abstraksi Behavioral, RTL, Dataflow, atau Gate-Level beserta tujuan penggunaannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Abstraksi Behavioral/Algorithmic: berorientasi algoritma dan waktu tunda (`#10`, `wait for`), umumnya untuk testbench dan model referensi.</li>
    <li>Abstraksi RTL (Register Transfer Level): memodelkan aliran data antar-register yang disinkronkan clock dan siap disintesis.</li>
    <li>Abstraksi Dataflow dan Gate-Level: persamaan Boolean kontinu serta instansiasi primitif gerbang (`and`, `or`, `xor`).</li>
    <li>Rujukan utama: Palnitkar (2003), Bab 2 (§2.3–§2.5); Gajski / Chu (2008), Bab 1 (§1.1–§1.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemodelan RTL dalam HDL adalah gaya penulisan kode yang mendeskripsikan perpindahan data antar-elemen penyimpan sinkron melalui operasi kombinasional antar-siklus clock tanpa bergantung pada tunda waktu absolut (`#delay`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Spektrum abstraksi bergerak dari tinggi ke rendah: $\text{Behavioral (Testbench)} \rightarrow \text{RTL (Siap-Sintesis)} \rightarrow \text{Dataflow} \rightarrow \text{Gate-Level Netlist}$. Semakin tinggi abstraksi, semakin ringkas jumlah baris kode ($\text{LOC}$), namun hanya subset RTL, Dataflow, dan Gate-Level yang dipetakan oleh alat sintesis menjadi gerbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah multiplexer 2:1 dapat ditulis pada level Gate-Level (`and`, `not`, `or`), Dataflow (`assign y = sel ? b : a;`), atau Behavioral (`if (sel) y = b; else y = a;` di dalam `always_comb`). Ketiganya menghasilkan fungsi logika yang sama, tetapi model Behavioral dengan `#5` di dalamnya hanya sah untuk simulasi, bukan sintesis RTL. Latihan: Tulis ulang deskripsi Gate-Level sebuah dekoder 2-ke-4 menjadi model RTL Dataflow dalam VHDL dan Verilog.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori arsitektur datapath dan FSMD secara mendalam karena telah dibahas di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep arsitektur RTL dari Buku 03 dengan sintaksis HDL konkret di Bab 3–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan konstruksi behavioral berbasis waktu seperti `#5` atau `wait for 10 ns` ke dalam modul RTL yang hendak disintesis dengan asumsi alat sintesis akan menciptakan penunda fisik 10 ns.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Filosofis dan Teknis: Pengetikan Kuat VHDL vs Fleksibilitas Verilog/SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan sistem tipe, ergonomi penulisan, dan kekuatan ekosistem antara VHDL dan keluarga Verilog/SystemVerilog.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keunggulan serta risiko masing-masing bahasa ditinjau dari sistem tipe (*strong typing*), lebar bit implisit, dan kapabilitas verifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem tipe ketat (*strong typing*) VHDL: mencegah pencampuran langsung `std_logic_vector`, `unsigned`, dan `integer` tanpa konversi eksplisit.</li>
    <li>Sistem tipe longgar (*weak typing*) Verilog: konversi otomatis dan pemotongan/pelebaran bit diam-diam yang mempercepat penulisan namun rawan bug.</li>
    <li>Perluasan SystemVerilog (IEEE 1800) yang menjembatani kesenjangan tipe (`enum`, `struct`, `typedef`) serta menambahkan fitur verifikasi OOP dan SVA.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 2; Sutherland, Davidmann, &amp; Flake (2010), Bab 1 (§1.1–§1.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strong typing adalah kebijakan pemeriksaan tipe statik pada waktu kompilasi yang mewajibkan kesesuaian tipe objek dan ukuran vektor secara eksplisit sebelum operasi aritmetika atau penugasan dapat dikompilasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Verilog-2001, jika `a` selebar $W_a$ bit dan `b` selebar $W_b$ bit dengan $W_a < W_b$, penugasan `a = b` memotong $(W_b - W_a)$ bit MSB secara diam-diam. Sebaliknya, pada VHDL pernyataan `a <= b;` akan langsung ditolak saat kompilasi (*compile-time error*) apabila `a'length /= b'length` atau tipenya berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika `reg [3:0] sum;` diberi `sum = 4'd10 + 4'd9;` (= 19 = `5'b10011`), Verilog diam-diam memotong bit ke-5 sehingga `sum` bernilai `4'b0011` (3) tanpa galat kompilasi. Di VHDL dengan `signal sum : unsigned(3 downto 0);`, penugasan `sum <= to_unsigned(10, 4) + to_unsigned(9, 4);` tetap 4-bit tetapi operasi `a + b` antara `std_logic_vector` dan `integer` langsung dicegah kompilator. Latihan: Identifikasi dua kasus di mana pemotongan bit implisit Verilog dapat menyembunyikan bug overflow pada penghitung alamat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memihak salah satu bahasa sebagai mutlak unggul; fokus pada kesadaran risiko kompilasi vs simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar untuk memahami sistem tipe detail pada Bab 2 dan penanganan panjang bit pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiadaan pesan galat kompilasi pada Verilog berarti lebar bit antar-sinyal pada koneksi modul atau ekspresi aritmetika sudah cocok.</p>

  </details>

  <details>
  <summary><h3>E. Alur Kompilasi, Elaborasi, dan Simulasi pada Alat EDA (ModelSim/Questa, VCS, GHDL, Verilator)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan tiga fase eksekusi alat simulasi HDL dari pembacaan berkas sumber hingga eksekusi gelombang sinyal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kesalahan fase kompilasi (*compile*), elaborasi (*elaborate*), dan simulasi (*run*) beserta urutan perintah pustaka kerja (*work library*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase Kompilasi (`vlog`/`vcom`/`ghdl -a`): analisis leksikal, sintaksis, dan penyimpanan unit desain ke dalam pustaka kerja (`work`).</li>
    <li>Fase Elaborasi (`vsim`/`xelab`/`ghdl -e`): penyelesaian hierarki instansiasi, evaluasi `parameter`/`generic`, serta pembentukan struktur memori statik.</li>
    <li>Fase Simulasi (`run`): eksekusi antrean kejadian dari waktu $t = 0$ hingga `$finish` atau kondisi berhenti.</li>
    <li>Rujukan utama: Chu (2008), Bab 2 (§2.6); Bergeron (2003), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elaborasi adalah proses pembentangan (*flattening*) seluruh hierarki modul atau entitas mulai dari unit puncak (*top-level*), pengikatan port, dan penetapan nilai parameter konstan sebelum waktu simulasi $t = 0$ dimulai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan dependensi kompilasi pada VHDL bersifat top-down/bottom-up ketat: paket (`package`) $\rightarrow$ entitas (`entity`) $\rightarrow$ arsitektur (`architecture`) $\rightarrow$ entitas induk (*top-level*), sedangkan pada Verilog/SystemVerilog urutan berkas modul tidak terikat kecuali untuk berkas makro (`` `include ``) dan `package` yang diimpor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada alur VHDL di ModelSim/GHDL, mengompilasi `top_entity.vhd` sebelum `alu_pkg.vhd` menghasilkan galat `Unknown identifier 'alu_pkg'` pada fase kompilasi. Jika `alu_pkg.vhd` dikompilasi lebih dulu ke pustaka `work`, namun port `width` diisi nilai negatif saat instansiasi, galat baru muncul pada fase elaborasi (`Range constraint violated`). Latihan: Susun urutan perintah kompilasi dan elaborasi yang benar untuk proyek campuran 1 paket VHDL, 2 entitas komponen, dan 1 testbench puncak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alur sintesis FPGA vendor-spesifik Vivado/Quartus (Buku 07) maupun optimasi netlist fisik (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk menjalankan seluruh contoh simulasi pada Bab 5 serta testbench pada Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengompilasi ulang berkas paket (`package`) tanpa mengompilasi ulang berkas entitas/modul yang mengimpornya, sehingga simulator menggunakan definisi paket usang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Elemen Leksikal, Sistem Nilai Logika 4-State/9-State, dan Aturan Tipe Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada aturan penulisan token leksikal, literal bilangan, sistem logika multi-nilai (4-state Verilog/SV dan 9-state IEEE 1164 VHDL), serta pemilihan tipe data yang tepat untuk desain RTL dan verifikasi.</p>

  <details>
  <summary><h3>A. Elemen Leksikal, Pengenal, Sensitivitas Huruf, dan Direktif Kompilator</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas aturan dasar penamaan pengenal, komentar, spasi, dan direktif praprosesor dalam Verilog/SV dan VHDL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kode HDL yang bebas dari konflik sensitivitas huruf (*case sensitivity*) dan penyalahgunaan direktif praprosesor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan krusial: Verilog/SystemVerilog bersifat *case-sensitive* (`Data_In` != `data_in`), sedangkan VHDL bersifat *case-insensitive* (`Data_In` == `data_in`).</li>
    <li>Aturan pengenal standar vs *escaped identifiers* (`\bus+1 ` di Verilog/SV dan `\bus+1\` di VHDL).</li>
    <li>Direktif praprosesor Verilog/SV (`` `define ``, `` `ifdef ``, `` `include ``, `` `timescale ``) yang tidak ada di VHDL (digantikan `generic`, `generate`, dan konstanta paket).</li>
    <li>Rujukan utama: IEEE Computer Society (2006) — IEEE Std 1364-2005 (§3.1–§3.7, §19); IEEE Computer Society (2019) — IEEE Std 1076-2019 (§15).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Direktif `` `timescale <unit>/<precision> `` pada Verilog/SystemVerilog menetapkan satuan waktu referensi untuk penundaan `#` dan resolusi pembulatan terkecil yang digunakan simulator dalam modul tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah modul memiliki `` `timescale 1ns/10ps ``, maka penundaan `#2.346` dibulatkan menjadi $2{,}35\text{ ns}$ (kelipatan $10\text{ ps}$ terdekat, yaitu $235$ satuan presisi). Rasio $\text{unit} / \text{precision}$ tidak boleh lebih kecil dari $1$ dan memengaruhi konsumsi memori serta kecepatan simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika modul A memakai `` `timescale 1ns/1ps `` dan modul B memakai `` `timescale 10ns/1ns ``, lalu testbench memanggil `#5` di modul A ($5\text{ ns}$) dan `#5` di modul B ($50\text{ ns}$), ketidakkonsistenan urutan kompilasi dapat menyebabkan salah tafsir periode clock. Pada IEEE 1800, masalah ini dicegah dengan memakai `timeunit 1ns; timeprecision 1ps;` di dalam lingkup `module`. Latihan: Hitung nilai tunda aktual dalam pikodetik untuk pernyataan `#1.234` pada `` `timescale 10ns/100ps ``.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis makro praprosesor kompleks untuk testbench UVM (dibahas pada Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aturan dasar penulisan token sebelum menyusun deklarasi sinyal di Subbab 2.B–2.E dan modul di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat dua sinyal bernama `clk` dan `Clk` dalam satu modul Verilog lalu memindahkan logikanya ke VHDL, yang langsung menyebabkan galat deklarasi ganda karena VHDL *case-insensitive*.</p>

  </details>

  <details>
  <summary><h3>B. Sistem Nilai Logika 4-State (0, 1, X, Z) pada Verilog/SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada makna fisika dan semantik simulasi dari empat nilai logika dasar Verilog/SystemVerilog serta operasi terhadap nilai tak tentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perambatan nilai `X` (*unknown*) dan `Z` (*high-impedance*) serta menghindari penyembunyian bug oleh operator kesetaraan `==` vs `===`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat keadaan logika IEEE 1364/1800: `0` (rendah), `1` (tinggi), `X` (tidak diketahui/konflik driver), `Z` (impedansi tinggi/mengambang).</li>
    <li>Perbedaan operator kesetaraan logika (`==`, `!=`) yang menghasilkan `X` jika ada bit `X`/`Z`, dengan kesetaraan kasus (`===`, `!==`) yang membandingkan bit secara eksak.</li>
    <li>Perilaku *X-optimism* pada blok `if (cond)` di Verilog (memperlakukan kondisi `X` sama dengan `0`/false) dan risikonya pada verifikasi.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§6.3, §11.4.5); Sutherland &amp; Mills / Sutherland (2017), Bab 2 (§2.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai `X` (*unknown*) merepresentasikan keadaan tegangan yang belum diinisialisasi atau hasil pertentangan dua penggerak (*multi-driver contention*) yang mendorong `0` dan `1` secara bersamaan ke satu jala (*net*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan propagasi logika 4-state dasar: $0 \land X = 0$, $1 \land X = X$, $1 \lor X = 1$, $0 \lor X = X$. Pada perbandingan `a == b`, jika salah satu bit `a` atau `b` bernilai `X` atau `Z`, hasilnya adalah `1'bx` (dievaluasi palsu dalam `if`), sedangkan `(4'b10x1 === 4'b10x1)` menghasilkan `1'b1`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah register belum di-reset sehingga `rst_n = 1'bx`. Pada kode `if (rst_n == 1'b0) q <= 0; else q <= d;`, kondisi `1'bx == 1'b0` menghasilkan `1'bx`, lalu `if (1'bx)` memilih cabang `else` secara diam-diam (*X-optimism*), seolah-olah reset tidak aktif! Sebaliknya, pada gerbang `y = rst_n &amp; d`, jika `d = 0` maka `y = 0`, tetapi jika `d = 1` maka `y = X`. Latihan: Tentukan hasil evaluasi ekspresi `(4'b101z == 4'b101z)` dan `(4'b101z === 4'b101z)` serta jelaskan dampaknya jika dipakai dalam pernyataan `if` testbench.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tipe 2-state (`bit`, `int`) secara penuh di sini (dibahas di Subbab 2.E).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk memahami tipe `wire`/`reg`/`logic` pada Subbab 2.D serta *case equality* `casez`/`casex` di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai operator `==` di testbench untuk memeriksa apakah sinyal keluaran DUT bernilai `X`, yang selalu gagal mendeteksi `X` karena `(dut_out == 4'bxxxx)` menghasilkan `X` (bukan `1`).</p>

  </details>

  <details>
  <summary><h3>C. Sistem Nilai Logika 9-State (`std_ulogic` / `std_logic`) pada IEEE 1164 VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas sistem logika 9-nilai standar IEEE 1164 VHDL beserta konsep fungsi resolusi (*resolution function*).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kegunaan `std_ulogic` (tanpa resolusi) dan `std_logic` (dengan resolusi) serta membaca tabel resolusi 9-state pada VHDL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sembilan nilai `std_ulogic` di paket `IEEE.std_logic_1164`: `'U'` (uninitialized), `'X'` (forcing unknown), `'0'`, `'1'`, `'Z'`, `'W'` (weak unknown), `'L'` (weak 0), `'H'` (weak 1), `'-'` (don't care).</li>
    <li>Perbedaan fundamental `std_ulogic` (*unresolved*) yang mendeteksi multi-driver pada waktu kompilasi vs `std_logic` (*resolved*) yang mengizinkan bus tristate.</li>
    <li>Mekanisme fungsi resolusi `resolved()` ketika dua proses menggerakkan sinyal `std_logic` yang sama.</li>
    <li>Rujukan utama: IEEE Std 1076-2019 (§16.3 / IEEE 1164); Ashenden (2008), Bab 9 (§9.2); Pedroni (2010), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi resolusi adalah fungsi asosiatif dan komutatif yang dipanggil secara otomatis oleh simulator VHDL untuk menentukan nilai akhir suatu sinyal `std_logic` apabila sinyal tersebut memiliki lebih dari satu sumber penggerak (*driver*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan dominasi kekuatan pada `resolution_table` IEEE 1164: Penggerak kuat (*forcing*: `'0'`, `'1'`, `'X'`) mengalahkan penggerak lemah (*weak*: `'L'`, `'H'`, `'W'`), dan keduanya mengalahkan `'Z'`. Pertentangan dua penggerak sekuat yang berlawanan menghasilkan `'X'` (misalnya `'0'` + `'1'` $\rightarrow$ `'X'`, sedangkan `'L'` + `'1'` $\rightarrow$ `'1'`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur bus data `sda` terhubung ke pull-up eksternal bernilai `'H'` dan satu driver open-drain. Ketika driver mengeluarkan `'Z'`, hasil resolusi `'H'` + `'Z'` adalah `'H'` (logika tinggi lemah). Ketika driver menarik bus ke `'0'`, hasil resolusi `'H'` + `'0'` adalah `'0'` (kuat mengalahkan lemah). Jika dua driver sama-sama mendorong `'0'` dan `'1'`, hasilnya `'X'`. Latihan: Tentukan nilai resolusi untuk pasangan driver `('U', '1')`, `('W', '0')`, dan `('L', 'H')` berdasarkan paket `std_logic_1164`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tipe `bit` biner murni VHDL karena dalam praktik industri RTL modern digantikan oleh `std_ulogic`/`std_logic`.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Subbab 2.B (4-state Verilog/SV) dan menjadi dasar deklarasi port entitas VHDL di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tipe `std_logic` pada sinyal internal non-tristate lalu secara tidak sengaja mengisinya dari dua proses `process` berbeda, yang tidak memicu galat kompilasi melainkan menghasilkan `'X'` saat simulasi.</p>

  </details>

  <details>
  <summary><h3>D. Net (`wire`) vs Variabel (`reg`) di Verilog serta Penyatuan Tipe `logic` di SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah perbedaan konseptual antara `wire` dan `reg` di Verilog klasik serta penyederhanaan tipe `logic` pada SystemVerilog.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe `wire`, `reg`, `logic`, dan `tri` secara tepat sesuai aturan penggerak (*single driver* vs *multi-driver*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`wire` (keluarga `net`): merepresentasikan sambungan fisik tanpa memori; wajib digerakkan oleh `assign` atau keluaran modul; mendukung multi-driver.</li>
    <li>`reg` (keluarga `variable` di Verilog): menyimpan nilai antar-event prosedural di dalam `always`/`initial`; bukan berarti selalu disintesis menjadi flip-flop.</li>
    <li>Tipe `logic` pada SystemVerilog: menggantikan `wire` dan `reg` untuk sinyal *single-driver* (boleh dipakai di `assign`, `always_*`, maupun koneksi port).</li>
    <li>Rujukan utama: Cummings &amp; Salz (2006), §2; Sutherland (2017), Bab 2 (§2.2–§2.3); IEEE Std 1800-2023 (§6.5–§6.8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe `logic` dalam SystemVerilog adalah tipe data 4-state serba guna yang mengizinkan penugasan prosedural maupun kontinu, namun secara ketat membatasi jumlah sumber penggerak (*driver*) maksimal satu (*single-driver check*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kompilasi SystemVerilog: jika sinyal `s` bertipe `logic` digerakkan oleh dua blok `always` atau kombinasi `assign` + `always`, kompilator melaporkan *multi-driver error* saat elaborasi. Untuk bus dua arah (`inout`) atau multi-driver, tetap wajib menggunakan `wire` (atau `tri`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Verilog-2001, sinyal yang dihitung di blok kombinasional `always @(*)` wajib dideklarasikan sebagai `reg y;`, meskipun hasilnya hanyalah gerbang AND tanpa flip-flop. Pada SystemVerilog, deklarasi `logic y;` berlaku baik untuk `assign y = a &amp; b;` maupun di dalam `always_comb y = a &amp; b;`, sekaligus langsung menangkap kesalahan tak sengaja jika `y` juga diisi di `always_ff`. Latihan: Klasifikasikan empat sinyal berikut (`clk`, `bus_data_inout`, `alu_out`, `state_q`) ke tipe `logic` atau `wire` di SystemVerilog dan beri alasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tipe *nettype* buatan pengguna (*user-defined nettype*) untuk pemodelan sinyal campuran analog-digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung untuk deklarasi port modul pada Bab 3 dan blok prosedural pada Bab 6–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap variabel bertipe `reg` di Verilog otomatis disintesis menjadi flip-flop, padahal `reg` dalam `always @(*)` disintesis menjadi logika kombinasional.</p>

  </details>

  <details>
  <summary><h3>E. Literal Bilangan, Vektor Packed vs Unpacked, dan Tipe 2-State (`bit`, `int`) untuk Verifikasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas format penulisan konstanta bilangan, perbedaan array *packed* dan *unpacked*, serta penggunaan tipe 2-state.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan literal bilangan bertanda/tak-bertanda dengan lebar bit tepat serta membedakan deklarasi vektor *packed* dan *unpacked* di SystemVerilog dan VHDL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format literal Verilog/SV `<lebar>'<s?><basis><nilai>` (misalnya `8'shF4`, `12'b1010_0011_1100`, `'0`, `'1`, `'x`).</li>
    <li>Literal VHDL: biner `"1010"`, heksadesimal `X"A5"`, berbasis `16#FF#`, serta `others => '0'`.</li>
    <li>Perbedaan *packed array* `logic [3:0][7:0] data` (bit bersebelahan, dapat dioperasi aritmetika) vs *unpacked array* `logic [7:0] mem [0:255]` (elemen terpisah).</li>
    <li>Tipe 2-state SystemVerilog (`bit`, `byte`, `int`, `shortint`, `longint`) untuk meningkatkan kecepatan simulasi testbench dan risikonya jika dipakai pada RTL.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 2 (§2.4–§2.6) &amp; Bab 4; Ashenden (2008), Bab 3–4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Packed array adalah himpunan bit yang disusun berurutan secara fisik dalam memori simulator sehingga seluruh larik dapat diperlakukan sebagai satu vektor tunggal dalam operasi penugasan, irisan (*slicing*), maupun aritmetika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran total bit untuk larik *packed* $N$-dimensi `logic [D_1-1:0][D_2-1:0] v;` adalah $W_{\text{total}} = D_1 \times D_2$ bit. Sementara itu, pada tipe 2-state `bit` semua bit diinisialisasi ke `0` pada $t = 0$ (bukan `X`), sehingga penggunaan `bit` pada RTL berisiko menyembunyikan bug register tidak ter-reset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deklarasi `logic [3:0][7:0] word32;` membentuk vektor kontigu 32-bit yang terdiri atas 4 byte; ekspresi `word32[2]` mengambil byte ke-2 (8 bit), dan `word32 + 32'd1` sah dilakukan. Sebaliknya, `logic [7:0] mem [4];` adalah *unpacked array* sehingga `mem + 1` tidak valid secara sintaksis. Pada `logic [7:0] a = '1;`, seluruh 8 bit otomatis diisi `1` (`8'hFF`), berbeda dengan `logic [7:0] a = 1;` yang hanya mengisi `8'h01`. Latihan: Tuliskan deklarasi matriks 4x16-bit sebagai *packed array* 2D dalam SystemVerilog dan sebagai tipe `array` bertipe dalam VHDL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tipe dinamis seperti *dynamic array* dan *queue* (dibahas di Bab 14 untuk verifikasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengindeksan larik saat membahas operator bit di Bab 8 dan pemodelan memori di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `logic [7:0] bus = 1'b1;` dengan harapan seluruh bit menjadi `1` (yang terjadi adalah `8'b0000_0001`), alih-alih memakai `fill literal` `'1` di SystemVerilog atau `(others => '1')` di VHDL.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Struktur Modul Verilog/SystemVerilog vs Entity–Architecture VHDL serta Hierarki Port</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas anatomi unit desain dasar pada kedua bahasa—`module` pada Verilog/SystemVerilog serta `entity` dan `architecture` pada VHDL—beserta aturan koneksi port dan pemodelan hierarkis.</p>

  <details>
  <summary><h3>A. Anatomi `module` (Gaya ANSI vs Non-ANSI) di Verilog dan SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan struktur deklarasi modul serta alasan standar industri mewajibkan gaya port ANSI (IEEE 1364-2001/1800).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis deklarasi `module` bergaya ANSI dengan arah port, tipe data, dan parameter yang bersih serta bebas deklarasi ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan gaya Non-ANSI (Verilog-1995: nama port di header, arah dan tipe diulang di badan modul) vs gaya ANSI (Verilog-2001/SV).</li>
    <li>Arah port (`input`, `output`, `inout`, `ref` pada SV) serta aturan implisit tipe `wire` vs `logic`.</li>
    <li>Penggunaan `#(parameter ...)` pada header modul untuk konfigurasi lebar data dan kedalaman saat instansiasi.</li>
    <li>Rujukan utama: Palnitkar (2003), Bab 4 (§4.1–§4.2); Sutherland (2017), Bab 3 (§3.1–§3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deklarasi port gaya ANSI adalah sintaksis header modul yang menyatukan daftar nama port, arah (`input`/`output`/`inout`), tipe data (`logic`/`wire`), dan lebar bit langsung di dalam tanda kurung daftar port modul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan arah port terhadap koneksi luar dan dalam pada SystemVerilog: port `input` bertindak sebagai penerima di dalam modul (tidak boleh digerakkan oleh blok internal modul tersebut); port `output` bertipe `logic` boleh digerakkan oleh `always_*` atau `assign`, tetapi modul pemanggil hanya boleh menghubungkannya ke jala/variabel tanpa penggerak lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `module adder #(parameter int W = 8) (input logic [W-1:0] a, b, output logic [W:0] sum);` jauh lebih ringkas dan aman dibanding gaya Verilog-1995 karena menghilangkan duplikasi nama `a, b, sum` di tiga tempat berbeda. Jika `a` tidak diberi tipe eksplisit pada `input [7:0] a`, ia otomatis bertipe `wire`. Latihan: Konversikan deklarasi modul 3-port bergaya Verilog-1995 menjadi deklarasi gaya ANSI SystemVerilog dengan parameter lebar bit default 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `interface` SystemVerilog sebagai pengganti daftar port panjang (dibahas di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi wadah struktural bagi seluruh pernyataan dataflow dan prosedural di Bab 4–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendeklarasikan `output reg [7:0] y` lalu menghubungkannya ke sinyal `reg` lain pada modul induk saat instansiasi (keluaran modul wajib dihubungkan ke `wire` atau `logic`, bukan `reg` jika di Verilog-2001).</p>

  </details>

  <details>
  <summary><h3>B. Anatomi `entity` dan `architecture` serta Gaya Pemodelan VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah pemisahan antara antarmuka eksternal (`entity`) dan implementasi internal (`architecture`) dalam VHDL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan antarmuka eksternal (`entity`) dari satu atau lebih implementasi (`architecture`) dalam VHDL serta memahami mode port (`in`, `out`, `inout`, `buffer`).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi `library IEEE;` dan `use IEEE.std_logic_1164.all;` yang wajib diulang sebelum setiap pasangan `entity`/`architecture` baru.</li>
    <li>Peran `entity` (mendefinisikan `generic` dan `port`) vs `architecture` (mendeklarasikan sinyal internal dan pernyataan konkurensi).</li>
    <li>Mode port VHDL: `in`, `out`, `inout`, `buffer`, serta perubahan aturan VHDL-2008 yang mengizinkan pembacaan internal terhadap port mode `out`.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 1 &amp; Bab 5 (§5.1–§5.2); IEEE Std 1076-2019 (§3.2–§3.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan `entity` dan `architecture` adalah mekanisme modularitas VHDL di mana satu antarmuka perangkat keras (`entity`) dapat memiliki beberapa implementasi internal berbeda (misalnya `rtl`, `behavioral`, `gate_level`) yang dipilih melalui `configuration` atau instansiasi langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum VHDL-2008, port bermode `out` tidak dapat dibaca di sisi kanan (*RHS*) pernyataan di dalam `architecture` yang sama (harus memakai sinyal perantara `s_q` atau mode `buffer`). Mulai IEEE 1076-2008, pembacaan internal port `out` diizinkan secara resmi sehingga penggunaan `buffer` tidak lagi disarankan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah counter 4-bit pada VHDL-1993 membutuhkan `signal q_int : unsigned(3 downto 0);` agar dapat menulis `q_int <= q_int + 1;` lalu `q <= std_logic_vector(q_int);`. Pada VHDL-2008, jika `q` bertipe `unsigned` bermode `out`, ekspresi `q <= q + 1;` di dalam proses sudah sah secara sintaksis. Latihan: Tulis kerangka lengkap `entity` dan `architecture rtl` sebuah register geser 8-bit dengan port `generic (WIDTH : positive := 8)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausa `configuration` tingkat lanjut secara rinci; fokus pada instansiasi langsung `entity work.nama(arsitektur)`.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan konseptual bagi Subbab 3.A untuk membandingkan unit desain dasar Verilog/SV dan VHDL.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan ulang `library IEEE; use IEEE.std_logic_1164.all;` sebelum `entity` kedua di dalam satu berkas `.vhd` yang memuat lebih dari satu entitas.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Koneksi Port: Positional, Named Mapping, dan Koneksi Parsial</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan metode penyambungan port saat instansiasi modul atau komponen dan bahaya koneksi berbasis posisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan modul hierarkis menggunakan *named port mapping* serta mengelola port tidak terpakai secara aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi berbasis posisi (*positional mapping*) vs berbasis nama (*named mapping*: `.port_name(sig)` di Verilog/SV dan `port_name => sig` di VHDL).</li>
    <li>Shorthand SystemVerilog: `.name` (implicit port connection) dan `.*` (wildcard connection) serta syarat kecocokan tipe dan lebarnya.</li>
    <li>Penanganan port tak terpakai: dibiarkan kosong `.err()` di Verilog/SV atau memakai kata kunci `open` di VHDL (hanya sah untuk mode `out`/`inout`).</li>
    <li>Rujukan utama: Sutherland (2017), Bab 3 (§3.3); Ashenden (2008), Bab 5 (§5.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Named port mapping adalah teknik pengikatan port saat instansiasi yang mencocokkan nama formal port pada sub-modul dengan nama sinyal aktual pada modul induk secara eksplisit tanpa bergantung pada urutan deklarasi port.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk modul dengan $P$ port, penggunaan `.*` pada SystemVerilog mengikat otomatis setiap port yang namanya dan lebar bitnya persis sama dengan sinyal di modul induk, sambil tetap mewajibkan pengecualian eksplisit `.port(ekspresi)` untuk port yang namanya berbeda atau sengaja dibiarkan terbuka `.port()`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika modul `uart_tx` memiliki port `(clk, rst_n, tx_data, tx_valid, tx_out)` lalu suatu hari `rst_n` dan `clk` tertukar urutannya saat refaktor, instansiasi posisional `uart_tx u0 (sys_clk, sys_rst_n, ...);` akan menyambungkan reset ke pin clock secara diam-diam! Dengan *named mapping* `.clk(sys_clk), .rst_n(sys_rst_n)`, kesalahan terhindar 100%. Di VHDL, port keluaran yang tidak dipakai ditulis `tx_busy => open`. Latihan: Tulis ulang instansiasi posisional 5-port Verilog berikut ke bentuk *named mapping* dan bentuk shorthand `.name` SystemVerilog.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *alias* dan *virtual interface* testbench (dibahas di Bab 11 dan Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi pemodelan struktural berulang menggunakan `generate` di Bab 4 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai *positional mapping* pada modul berukuran besar, atau membiarkan port `input` terbuka (`open`/kosong) sehingga mengambang pada nilai `Z` atau `U`.</p>

  </details>

  <details>
  <summary><h3>D. Deklarasi Jala Implisit (`default_nettype none`) dan Pencegahan Salah Ketik Nama Sinyal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas salah satu sumber bug paling berbahaya pada Verilog klasik, yaitu penciptaan `wire` 1-bit otomatis akibat salah ketik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaktifkan `` `default_nettype none `` dan mengenali bagaimana Verilog menciptakan jala implisit 1-bit secara diam-diam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku bawaan IEEE 1364: setiap pengenal tak terdeklarasi yang muncul di instansiasi port atau sisi kiri `assign` otomatis dibuatkan sebagai `wire` 1-bit.</li>
    <li>Dampak fatal pada bus multi-bit: salah ketik `data_bus_o` menjadi `data_buss_o` pada instansiasi modul memotong bus menjadi 1-bit mengambang.</li>
    <li>Solusi wajib industri: menaruh `` `default_nettype none `` di awal berkas dan `` `default_nettype wire `` di akhir berkas.</li>
    <li>Mengapa masalah ini tidak pernah terjadi pada VHDL karena seluruh sinyal wajib dideklarasikan sebelum `begin`.</li>
    <li>Rujukan utama: Sutherland &amp; Mills / Sutherland (2017), Bab 3 (§3.4); IEEE Std 1364-2005 (§19.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implicit net adalah jala bertipe `wire` selebar 1-bit yang disisipkan secara otomatis oleh kompilator Verilog ketika menemukan nama sinyal yang belum pernah dideklarasikan di dalam instansiasi port atau pernyataan `assign`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan direktif `` `default_nettype none `` aktif, himpunan sinyal yang sah digunakan di badan modul harus merupakan subset dari sinyal yang dideklarasikan eksplisit ($S_{\text{pakai}} \subseteq S_{\text{deklarasi}}$); setiap pelanggaran memicu galat kompilasi seketika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada modul induk terdapat sinyal `logic [15:0] alu_res;`. Saat menginstansiasi sub-modul `u_alu (.res(alu_ress))`, tanpa `` `default_nettype none ``, kompilator membuat `wire alu_ress;` selebar 1-bit (memotong 15 bit teratas dan memutus koneksi ke `alu_res`!). Dengan `` `default_nettype none ``, kompilator langsung berhenti dengan galat `alu_ress is not declared`. Latihan: Tunjukkan cara penempatan pasangan `` `default_nettype none `` dan `` `default_nettype wire `` yang aman agar tidak merusak berkas pustaka pihak ketiga yang dikompilasi setelahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi aturan *linter* eksternal seperti Verilator atau SpyGlass (dibahas di Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi praktik deklarasi modul pada Subbab 3.A dan 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `` `default_nettype none `` di awal berkas tetapi lupa mengembalikannya ke `` `default_nettype wire `` di akhir berkas, sehingga menyebabkan kegagalan kompilasi pada berkas IP vendor berikutnya.</p>

  </details>

  <details>
  <summary><h3>E. Hierarki Penamaan Sinyal, Pengikatan Lintas-Modul, dan `bind` untuk Verifikasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara mereferensikan sinyal internal sub-modul dalam simulasi/testbench serta konstruksi `bind` SystemVerilog.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengakses sinyal hierarkis menggunakan *hierarchical path* untuk debugging dan menyisipkan modul pemantau (*monitor/SVA*) dengan `bind` tanpa mengubah kode RTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaksis *hierarchical reference* Verilog/SV (`tb.u_dut.u_core.state_q`) dan aturan bahwa referensi hierarkis hanya untuk simulasi, bukan sintesis.</li>
    <li>External names VHDL-2008 (`<< signal .tb.u_dut.state_q : std_logic_vector >>`) sebagai padanan akses hierarkis untuk testbench.</li>
    <li>Konstruksi `bind` SystemVerilog: menempelkan modul/interface pemeriksa atau SVA ke target modul tanpa menyentuh berkas RTL.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§23.6, §23.11); Ashenden (2008), Bab 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi `bind` adalah direktif elaborasi SystemVerilog yang menginstansiasi sebuah modul atau antarmuka verifikasi ke dalam ruang lingkup instansi atau seluruh instansi dari suatu modul target secara non-intrusif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format `bind target_module checker_module inst_name (.port_chk(target_internal_sig));` mengikat sinyal internal `target_internal_sig` di dalam setiap instansi `target_module` ke port `checker_module` pada fase elaborasi, tanpa memodifikasi daftar port `target_module`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memantau apakah FIFO internal di dalam `u_dma` pernah *overflow* saat simulasi tanpa mengubah berkas RTL `dma.sv`, testbench menulis `bind dma_fifo fifo_sva_chk u_chk (.clk(clk), .full(full), .wr_en(wr_en));`. Saat sintesis ASIC/FPGA, berkas testbench dan pernyataan `bind` tersebut tidak ikut disintesis. Latihan: Tulis pernyataan `bind` untuk menempelkan pemeriksa protokol `axi_chk` hanya pada satu instansi spesifik `tb.u_soc.u_uart0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan ekspresi SVA di dalam modul pemeriksa (dibahas di Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur hierarki modul Bab 3 dengan teknik observasi testbench pada Bab 13 dan SVA pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh referensi hierarkis `u_sub.internal_sig` di dalam kode RTL yang hendak disintesis, yang ditolak oleh seluruh alat sintesis karena melanggar batas enkapsulasi port.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pemodelan Dataflow dan Struktural: `assign`, Concurrent Signal Assignment, dan Instansiasi Berparameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pernyataan konkurensi non-prosedural untuk pemodelan dataflow dan penyusunan blok struktural berparameter dalam Verilog/SystemVerilog dan VHDL.</p>

  <details>
  <summary><h3>A. Continuous Assignment (`assign`) pada Verilog/SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas semantik eksekusi `assign` eksplisit maupun implisit serta hubungannya dengan propagasi perubahan sinyal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `assign` untuk memodelkan logika kombinasional dataflow serta memahami pemicuan ulang otomatis setiap kali operan sisi kanan berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaksis `assign net_lhs = expr_rhs;` serta aturan bahwa sisi kiri wajib bertipe `net` (`wire`) atau variabel `single-driver` (`logic`).</li>
    <li>Evaluasi berbasis kejadian: perubahan pada sembarang sinyal di `expr_rhs` langsung memicu evaluasi ulang dan pembaruan `net_lhs`.</li>
    <li>Penggunaan operator kondisional bersarang `assign y = sel[1] ? (sel[0] ? d : c) : (sel[0] ? b : a);` untuk multiplexer.</li>
    <li>Rujukan utama: Palnitkar (2003), Bab 6 (§6.1–§6.2); Chu (2008), Bab 3 (§3.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Continuous assignment (`assign`) adalah pernyataan konkurensi yang mengikat sebuah ekspresi kombinasional secara permanen ke sebuah jala atau sinyal `logic`, sehingga nilai sinyal tujuan selalu mencerminkan hasil evaluasi terkini dari ekspresi tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pernyataan `assign y = f(x_1, x_2, ..., x_k);`, daftar sensitivitas implisitnya adalah himpunan seluruh sinyal pembacaan $\{x_1, x_2, ..., x_k\}$. Setiap transisi $\Delta x_i \neq 0$ menjadwalkan evaluasi ulang $f(\cdot)$ pada antrean Active.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pembanding kesetaraan dan besar 8-bit ditulis dengan dua baris dataflow: `assign eq = (a == b);` dan `assign gt = (a > b);`. Jika `a` dan `b` berubah di waktu $t = 20\text{ ns}$, kedua baris dievaluasi bersamaan tanpa memerlukan blok `always`. Latihan: Tulis pernyataan `assign` untuk penjumlah penuh (*full-adder*) 1-bit yang menghasilkan `sum` dan `cout` dari `a, b, cin`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `assign` prosedural yang usang (`assign`/`deassign` di dalam `always`) karena tidak siap sintesis dan dihapus dari praktik modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bentuk dasar pemodelan dataflow sebelum membandingkannya dengan blok `always_comb` di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat loop kombinasional tak terputus seperti `assign a = ~a;` yang menyebabkan simulator macet pada waktu simulasi tetap ($\Delta t = 0$) dalam osilasi tak terbatas.</p>

  </details>

  <details>
  <summary><h3>B. Concurrent Signal Assignment (`<=`, `when-else`, `with-select`) pada VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan tiga bentuk penugasan sinyal konkurensi di badan `architecture` VHDL serta perbedaan prioritas di antara ketiganya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara *simple*, *conditional* (`when-else`), dan *selected* (`with-select`) signal assignment sesuai struktur prioritas logika yang diinginkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simple concurrent signal assignment: `y <= a and b;` sebagai padanan langsung `assign`.</li>
    <li>Conditional signal assignment (`when-else`): memodelkan rantai prioritas (*priority-encoded mux*) yang dievaluasi berurutan dari atas ke bawah.</li>
    <li>Selected signal assignment (`with-select`): memodelkan multiplexer paralel tanpa prioritas dengan syarat cakupan lengkap (`when others`).</li>
    <li>Rujukan utama: Ashenden (2008), Bab 5 (§5.1); Pedroni (2010), Bab 5 (§5.1–§5.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selected signal assignment (`with sel select y <= ...`) adalah pernyataan konkurensi VHDL yang memilih tepat satu nilai ekspresi berdasarkan pencocokan tunggal terhadap sinyal pemilih `sel` dengan seluruh kemungkinan nilai wajib tercakup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `when-else` dengan $k$ cabang, cabang ke-$i$ hanya aktif apabila kondisi $C_i$ benar dan seluruh kondisi sebelumnya salah: $E_i = C_i \land \bigwedge_{j=1}^{i-1} \neg C_j$ (membentuk rantai prioritas berkedalaman $O(k)$). Sebaliknya, pada `with-select` kondisi cabang bersifat saling eksklusif sehingga disintesis menjadi struktur paralel bermuktiplexer seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk encoder prioritas 4-ke-2 di mana `req(3)` berprioritas tertinggi, digunakan `when-else`: `code <= "11" when req(3) = '1' else "10" when req(2) = '1' else "01" when req(1) = '1' else "00";`. Sebaliknya, untuk multiplexer 4:1 berdasar `sel`, `with sel select y <= d0 when "00", d1 when "01", d2 when "10", d3 when others;` lebih tepat karena seluruh cabang setara. Latihan: Ubah kode `with-select` dekoder 2-ke-4 menjadi `when-else` dan identifikasi perbedaannya jika `sel` bernilai `"1X"` saat simulasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penugasan `after` untuk model tunda inersial/transpor di dalam RTL (penjelasan model tunda simulasi ada di Bab 5).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan langsung Subbab 4.A dalam ekosistem VHDL dan melandasi pemilihan `case` vs `if-elsif` pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan cabang `when others =>` pada pernyataan `with-select` dengan sinyal `std_logic_vector`, yang menyebabkan galat kompilasi karena nilai `'U'`, `'X'`, `'Z'` tidak tercakup.</p>

  </details>

  <details>
  <summary><h3>C. Primitif Gerbang Bawaan Verilog dan Pemodelan Struktural Netlist</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan primitif gerbang bawaan Verilog serta peran pemodelan struktural dalam menyusun netlist.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menulis instansiasi primitif gerbang bawaan Verilog beserta arah argumen portnya (keluaran pertama, masukan berikutnya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Primitif logika bawaan Verilog: `and`, `nand`, `or`, `nor`, `xor`, `xnor`, `buf`, `not` (multi-input, 1 output di posisi argumen pertama).</li>
    <li>Primitif tristate: `bufif0`, `bufif1`, `notif0`, `notif1` untuk pemodelan bus tiga keadaan.</li>
    <li>Peran pemodelan struktural dalam menyusun komponen kecil menjadi sistem besar (*hierarchical composition*) dan membaca netlist pasca-sintesis.</li>
    <li>Rujukan utama: Palnitkar (2003), Bab 5 (§5.1–§5.2); IEEE Std 1364-2005 (§7).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Primitif gerbang bawaan (*built-in gate primitives*) adalah komponen logika standar yang telah didefinisikan di dalam inti bahasa Verilog sehingga dapat langsung diinstansiasi tanpa deklarasi modul terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konvensi urutan argumen primitif gerbang $N$-masukan adalah `gate_type inst_name (out, in_1, in_2, ..., in_N);`, sedangkan untuk `buf`/`not` adalah `gate_type inst_name (out_1, ..., out_M, in);`. Setiap masukan menerima argumen skalar 1-bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah multiplexer 2:1 berbasis primitif gerbang ditulis sebagai: `not u_inv (sel_n, sel); and u_a0 (t0, a, sel_n); and u_a1 (t1, b, sel); or u_or (y, t0, t1);`. Kemampuan membaca sintaksis ini sangat penting saat memeriksa *gate-level netlist* hasil sintesis ketika melakukan verifikasi pasca-sintesis. Latihan: Tulis model struktural gerbang bawaan Verilog untuk rangkaian XOR 2-masukan menggunakan hanya primitif `nand`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis manual berbasis gerbang untuk rangkaian besar karena desain RTL modern memakai deskripsi behavioral/dataflow.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerbang logika fisik dari Buku 02 dengan representasi netlist di dalam simulator Verilog.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan sinyal keluaran di posisi argumen terakhir pada primitif `and (a, b, out)` (terbalik dengan konvensi fungsi C), sehingga `a` menjadi keluaran dan `out` menjadi masukan.</p>

  </details>

  <details>
  <summary><h3>D. Parameterisasi Komponen: `parameter`, `localparam`, dan `generic`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada mekanisme penulisan komponen HDL yang dapat digunakan ulang (*reusable IP*) melalui parameter konstan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan `parameter` (dapat ditimpa dari luar) dengan `localparam` (konstanta internal), serta menggunakan `generic` VHDL termasuk atribut `'range` dan `'length`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `parameter` (antarmuka konfigurasi saat instansiasi) vs `localparam` (konstanta turunan internal, misalnya `localparam ADDR_W = $clog2(DEPTH);`).</li>
    <li>Penghindaran `defparam` yang telah usang (*deprecated* di IEEE 1364-2005/1800) demi penimpaan `#(.PARAM(val))` pada instansiasi.</li>
    <li>Deklarasi `generic` VHDL beserta penggunaan atribut tak-terbatasi (*unconstrained array*) seperti `std_logic_vector` pada port entitas.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 3 (§3.5); Ashenden (2008), Bab 12 (§12.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`localparam` adalah parameter konstan pada tingkat modul Verilog/SystemVerilog yang nilainya dihitung pada waktu elaborasi (sering dari `parameter` lain) dan dikunci agar tidak dapat ditimpa dari modul induk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memori berkapasitas $D$ entri, lebar alamat dihitung saat elaborasi memakai fungsi sistem `$clog2(D)` di SystemVerilog atau `integer(ceil(log2(real(D))))` di paket `IEEE.math_real` VHDL, dengan syarat $D \ge 2$ (untuk $D = 1$, `$clog2(1) = 0$ sehingga memerlukan penjagaan `DEPTH > 1 ? $clog2(DEPTH) : 1`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `module sync_fifo #(parameter int DEPTH = 16, parameter int DATA_W = 8) (input logic [DATA_W-1:0] din, ...); localparam int PTR_W = $clog2(DEPTH);`. Jika pengguna menimpa `#(.DEPTH(64))` saat instansiasi, `PTR_W` otomatis menjadi 6, sedangkan upaya menimpa `PTR_W` dari luar akan ditolak kompilator. Latihan: Tulis entitas VHDL berparameter `generic (DEPTH : positive := 16)` dengan port `addr` yang lebarnya dihitung otomatis menggunakan fungsi `math_real` atau `natural`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *type parameterization* (`parameter type T = logic`) tingkat lanjut untuk testbench OOP (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi konstruksi `generate` berulang di Subbab 4.E dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `defparam u_dut.WIDTH = 32;` yang menyebabkan ketergantungan hierarki rapuh dan ditolak oleh banyak alat sintesis modern, atau lupa menjaga kasus `DEPTH = 1` pada `$clog2(DEPTH)`.</p>

  </details>

  <details>
  <summary><h3>E. Replikasi Struktural Konkurensi dengan `generate` (`for-generate` dan `if-generate`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan konstruksi `generate` untuk membangun struktur perangkat keras berulang atau bersyarat pada waktu elaborasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun larik komponen berulang (*ripple-carry adder*, *multi-lane pipeline*) serta memilih implementasi bersyarat menggunakan blok `generate`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `genvar` (variabel khusus elaborasi) dengan `int`/`integer` dalam blok `for` runtime.</li>
    <li>Sintaksis `for (genvar i = 0; i < N; i++) begin : gen_lane ... end` di SystemVerilog dan `gen_lane : for i in 0 to N-1 generate ... end generate;` di VHDL.</li>
    <li>Instansiasi bersyarat dengan `if (USE_PIPE) ... else ...` di dalam `generate` (VHDL-2008 mendukung `if-elsif-else generate` dan `case generate`).</li>
    <li>Rujukan utama: Chu (2008), Bab 4; Ashenden (2008), Bab 14 (§14.2); IEEE Std 1800-2023 (§27).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blok `generate` adalah mekanisme ekspansi statik pada fase elaborasi yang membentangkan (*unroll*) instansiasi modul, pernyataan konkurensi, atau blok `always`/`process` sebanyak jumlah tetap yang ditentukan oleh parameter konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `for (genvar i = 0; i < N; i++)` membungkus sebuah modul dengan $M$ flip-flop, maka pada elaborasi terbentuk tepat $N$ instansi bernama hierarkis `gen_blk[0].u_sub` hingga `gen_blk[N-1].u_sub` dengan total $N \times M$ flip-flop fisik sebelum simulasi dimulai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membangun penjumlah *ripple-carry* $N$-bit dari $N$ buah `full_adder` 1-bit: dideklarasikan `logic [N:0] c; assign c[0] = cin;`, lalu di dalam `for (genvar i = 0; i < N; i++) begin : g_fa full_adder u_fa (.a(a[i]), .b(b[i]), .cin(c[i]), .sum(sum[i]), .cout(c[i+1])); end`, dan terakhir `assign cout = c[N];`. Latihan: Tulis blok `if-generate` dalam VHDL-2008 untuk memilih antara instansiasi `fast_mult` jika `SPEED_OPT = true` atau `area_mult` jika `false`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perulangan `for` prosedural di dalam `always_comb` (dibahas di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan parameterisasi pada Subbab 4.D dengan koneksi port pada Subbab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai variabel runtime `int i` sebagai indeks `generate`, atau membiarkan blok `generate` tanpa label nama blok (`: g_nama`) yang menyulitkan pelacakan hierarki sinyal di simulator.</p>

  </details>

  <details>
  <summary><h3>F. Pustaka Primitif dan Pemisahan Paket Konfigurasi Lintas-Arsitektur</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas cara mengorganisasikan variasi implementasi perangkat keras agar portabel antara simulasi behavioral dan model teknologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola kompilasi bersyarat (*conditional compilation*) di Verilog/SV dan pemilihan arsitektur ganda di VHDL tanpa menduplikasi kode sumber.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompilasi bersyarat Verilog/SV menggunakan `` `ifdef SIM_ONLY `` vs parameterisasi `generate`.</li>
    <li>Kelebihan `generate` dibanding `` `ifdef ``: seluruh cabang tetap diperiksa sintaksisnya oleh kompilator meski tidak dipilih saat elaborasi.</li>
    <li>Pemanfaatan banyak `architecture` untuk satu `entity` di VHDL (`entity.arch`) serta direktif `configuration` dasar.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 13 (§13.1–§13.2); Sutherland (2017), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompilasi bersyarat (*conditional compilation*) adalah penyertaan atau pengabaian baris kode sumber pada tahap praproses berdasarkan definisi makro (`` `ifdef ``) sebelum analisis sintaksis dijalankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Risiko kebusukan kode (*code rot*) pada `` `ifdef `` muncul apabila cabang yang jarang diaktifkan tidak pernah melewati kompilator, sedangkan pada `if-generate` dengan parameter statik, seluruh $K$ cabang wajib valid secara sintaksis pada setiap kali kompilasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul memori memiliki implementasi behavioral untuk simulasi cepat dan pemanggilan makro RAM untuk sintesis. Jika dipakai `if (IS_SIM) begin : g_sim ... end else begin : g_asic ... end`, setiap kompilasi memvalidasi kedua cabang. Di VHDL, hal yang sama dapat dicapai lewat dua arsitektur terpisah `architecture sim of sram` dan `architecture rtl of sram`, lalu dipilih saat instansiasi `u_ram : entity work.sram(rtl)`. Latihan: Bandingkan dampak pemeliharaan kode jika fitur debug UART diaktifkan lewat `` `ifdef DEBUG `` versus `parameter bit DEBUG_EN = 0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas makro vendor spesifik FPGA seperti XPM Vivado atau Altera megafunction (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan pemodelan dataflow dan struktural Bab 4 serta terhubung ke topik penyandian siap-sintesis di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh pernyataan `` `ifdef `` di tengah ekspresi port sehingga menyebabkan perbedaan jumlah koma antarcabang dan kegagalan kompilasi saat makro diaktifkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Antrean Kejadian Simulasi (Stratified Event Queue &amp; Siklus Delta) serta Determinisme Simulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme internal simulator HDL dalam menjadwalkan dan mengeksekusi perubahan sinyal pada waktu simulasi diskret, sebagai kunci utama mencegah *race condition*.</p>

  <details>
  <summary><h3>A. Verilog Stratified Event Queue (IEEE 1364): Active, Inactive, NBA, dan Monitor</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah struktur empat wilayah antrean kejadian pada satu slot waktu simulasi Verilog standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri urutan eksekusi penugasan *blocking* (`=`), *non-blocking* (`<=`), `#0`, dan `$monitor` di dalam satu slot waktu simulasi Verilog.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 4 wilayah dalam *Stratified Event Queue* pada waktu $t$: (1) Active, (2) Inactive (`#0`), (3) Nonblocking Assign Update (NBA), (4) Postponed/Monitor (`$monitor`, `$strobe`).</li>
    <li>Eksekusi non-deterministik antarkejadian di dalam wilayah Active: simulator bebas memilih urutan eksekusi blok `always` yang terpicu bersamaan.</li>
    <li>Mengapa evaluasi sisi kanan (*RHS*) `<=` dilakukan di Active, sedangkan pembaruan sisi kiri (*LHS*) ditunda ke wilayah NBA.</li>
    <li>Rujukan utama: Cummings (2000), §6; IEEE Std 1364-2005 (§11.3–§11.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stratified Event Queue adalah antrean berlapis milik simulator Verilog yang memisahkan kejadian-kejadian pada satu nilai waktu simulasi $t$ yang sama ke dalam wilayah berprioritas agar evaluasi logika kombinasional, pembaruan register, dan pencatatan hasil tidak saling bertabrakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan transisi wilayah dalam satu langkah waktu $t$: $\text{Active} \rightarrow \text{Inactive (\#0)} \rightarrow \text{NBA Update} \rightarrow (\text{kembali ke Active jika ada pemicuan baru}) \rightarrow \text{Postponed}$. Perubahan di wilayah NBA yang memicu blok `always @(*)` memutar ulang loop $\text{NBA} \rightarrow \text{Active}$ pada waktu $t$ yang tetap sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika terdapat dua blok `always @(posedge clk)` yang saling bertukar nilai register dengan penugasan *non-blocking* (`a <= b;` dan `b <= a;`), di wilayah Active simulator membaca nilai lama `b` dan `a` terlebih dahulu (misal `a=1, b=0`), lalu menjadwalkan pembaruan ke wilayah NBA. Setelah seluruh blok di Active selesai, wilayah NBA menulis `a=0` dan `b=1` secara simultan. Nilai yang tercetak oleh `$display` (di Active) adalah nilai lama (`1, 0`), sedangkan `$strobe` (di Postponed) mencetak nilai baru (`0, 1`). Latihan: Telusuri keluaran `$display` dan `$strobe` untuk potongan kode `a = 1; b <= a; a = 2;` di dalam satu blok `initial`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas wilayah tambahan khusus testbench SystemVerilog seperti Observed dan Reactive (dibahas di Subbab 5.B).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teoretis mutlak bagi aturan penggunaan `=` vs `<=` di Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai penundaan `#0` untuk mencoba memaksa urutan eksekusi antar-blok RTL, yang hanya mengaburkan masalah dan melanggar aturan sintesis.</p>

  </details>

  <details>
  <summary><h3>B. Perluasan Event Regions pada SystemVerilog (IEEE 1800): Preponed, Observed, dan Reactive</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana SystemVerilog memperluas antrean Verilog untuk mengisolasi desain RTL dari assertions dan testbench berorientasi program.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 17 wilayah kejadian SystemVerilog—khususnya Preponed, Active/NBA, Observed, dan Reactive—guna mencegah *race condition* antara DUT dan testbench.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah Preponed (`#1step` sampling): membaca nilai sinyal stabil tepat sebelum ada perubahan apa pun pada slot waktu $t$ (digunakan oleh SVA).</li>
    <li>Active Region Set (Active, Inactive, NBA) untuk eksekusi RTL (`module`).</li>
    <li>Wilayah Observed (evaluasi *concurrent assertions*) serta Reactive Region Set (Reactive, Re-Inactive, Re-NBA) untuk eksekusi blok `program` dan *testbench*.</li>
    <li>Wilayah Postponed untuk `$strobe` dan `$monitor` setelah seluruh iterasi wilayah stabil.</li>
    <li>Rujukan utama: Cummings &amp; Salz (2006), §2.2; IEEE Std 1800-2023 (§4.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah Preponed adalah wilayah paling awal dalam satu slot waktu simulasi SystemVerilog yang hanya mengeksekusi penyamplingan nilai sinyal sebelum wilayah Active memodifikasi variabel apa pun pada waktu tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur utama satu slot waktu SystemVerilog: $\text{Preponed} \rightarrow [\text{Active} \leftrightarrow \text{Inactive} \leftrightarrow \text{NBA}] \rightarrow \text{Observed} \rightarrow [\text{Reactive} \leftrightarrow \text{Re-Inactive} \leftrightarrow \text{Re-NBA}] \rightarrow \text{Postponed}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika `posedge clk` terjadi pada $t = 10\text{ ns}$, sebuah assertion `assert property (@(posedge clk) req |=> ack);` menyampling nilai `req` dari wilayah **Preponed** (nilai sebelum flip-flop pada $t = 10\text{ ns}$ berubah), lalu mengevaluasi ekspresinya di wilayah **Observed** setelah wilayah Active/NBA selesai memperbarui seluruh logika RTL, dan akhirnya blok `program` testbench merespons di wilayah **Reactive** tanpa bertabrakan dengan DUT. Latihan: Jelaskan mengapa meletakkan stimulus testbench di dalam blok `program` (atau `clocking block`) mencegah race pada tepi clock yang sama dengan RTL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis detail `clocking block` dan SVA (dibahas di Bab 13 dan Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 5.A dan menjadi landasan penjadwalan untuk verifikasi SVA pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pernyataan `assert property` menyampling nilai sinyal setelah pembaruan NBA pada tepi clock yang sama, padahal ia menyampling nilai stabil di wilayah Preponed.</p>

  </details>

  <details>
  <summary><h3>C. Siklus Delta (Delta Cycle) pada Simulator VHDL dan Semantik Penundaan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah model eksekusi dua fase (*evaluate-update*) berbasis siklus delta dalam standar IEEE 1076 VHDL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri evolusi nilai sinyal VHDL melintasi beberapa siklus delta ($t + k\delta$) pada satu waktu simulasi yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus simulasi VHDL terdiri atas fase *Signal Update* (memperbarui driver) diikuti fase *Process Execution* (menjalankan proses yang sensitif terhadap sinyal yang berubah).</li>
    <li>Konsep *delta delay* ($\delta$): penugasan sinyal `y <= a;` tanpa klausa `after` berlaku setelah $\delta \rightarrow 0$ waktu fisik, yaitu pada siklus delta berikutnya.</li>
    <li>Perbedaan penugasan *signal* (`<=`, ditunda ke siklus delta berikutnya) vs *variable* (`:=`, langsung berlaku seketika di dalam proses).</li>
    <li>Rujukan utama: Ashenden (2008), Bab 5 (§5.2) &amp; Bab 15; IEEE Std 1076-2019 (§14.7).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus delta (*delta cycle*) adalah satu langkah iterasi mikro dalam waktu simulasi nol ($\Delta t = 0$) di simulator VHDL yang memisahkan evaluasi seluruh proses aktif dari pembaruan nilai sinyal yang dijadwalkan oleh proses-proses tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah rantai logika kombinasional terdiri atas $K$ proses atau penugasan sinyal berurutan tanpa `after`, propagasi dari masukan ke keluaran menempuh tepat $K$ siklus delta: $t_{\text{stabil}} = t_0 + K\delta$, dengan nilai waktu jam dinding simulasi tetap $t_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $t = 10\text{ ns}$, sinyal `a` berubah dari `'0'` ke `'1'`. Proses 1 menulis `b <= not a;`, dan Proses 2 menulis `c <= not b;`. Pada $10\text{ ns} + 0\delta$: `a='1'`, `b` dan `c` masih nilai lama; Proses 1 menjadwalkan `b <= '0'`. Pada $10\text{ ns} + 1\delta$: `b` menjadi `'0'`, memicu Proses 2 yang menjadwalkan `c <= '1'`. Pada $10\text{ ns} + 2\delta$: `c` menjadi `'1'`, tidak ada lagi proses terpicu, sehingga simulasi maju ke waktu fisik berikutnya. Latihan: Gambarkan tabel jejak siklus delta untuk rangkaian flip-flop D yang mendapatkan sinyal clock lewat buffer `clk_buf <= clk;` versus flip-flop yang langsung memakai `clk` (skenario *delta-cycle clock skew*).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan tunda *inertial* vs *transport* secara mendalam (dibahas pada Subbab 5.E).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan konseptual VHDL untuk *Stratified Event Queue* Verilog pada Subbab 5.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggandakan clock dengan `clk_div <= clk;` pada VHDL lalu membandingkan data antar-domain `clk` dan `clk_div`, yang menciptakan pergeseran 1 siklus delta dan menyebabkan *hold violation* fungsional di simulasi.</p>

  </details>

  <details>
  <summary><h3>D. Race Condition dalam Simulasi HDL: Penyebab dan Strategi Eliminasi Deterministik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi pola kode yang menghasilkan keluaran berbeda antar-simulator akibat *race condition* dan cara menghilangkannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki *race condition* yang muncul akibat penulisan *blocking* antar-blok sekuensial, *clock gating* simulasi, atau tabrakan testbench-DUT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi *simulation race condition*: keluaran simulasi bergantung pada urutan arbitrer penjadwalan blok oleh simulator.</li>
    <li>Pola klasik 1: memakai `=` (blocking) di dalam dua blok `always @(posedge clk)` yang membentuk pipeline/shift register.</li>
    <li>Pola klasik 2: menurunkan clock melalui logika kombinasional (`assign clk2 = clk &amp; en;`) yang memisahkan fase aktif `clk` dan `clk2` ke siklus delta/NBA berbeda.</li>
    <li>Pola klasik 3: testbench menggerakkan input DUT menggunakan penugasan blocking `=` tepat pada `@(posedge clk)`.</li>
    <li>Rujukan utama: Cummings (2000), §2–§5; Cummings &amp; Salz (2006), §2.1 &amp; §3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Race condition simulasi adalah kondisi cacat determinisme di mana dua atau lebih kejadian dijadwalkan pada wilayah prioritas yang sama (misalnya Active) untuk memodifikasi dan membaca variabel yang sama, sehingga urutan eksekusi vendor simulator menentukan hasil akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan Emas Penghindaran Race (Cummings): (1) Sekuensial pakai `<=`; (2) Latches pakai `<=`; (3) Kombinasional di `always` pakai `=`; (4) Campuran sekuensial+kombinasional dalam satu `always` pakai `<=`; (5) Jangan menugaskan variabel yang sama dari lebih dari satu `always`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua blok `always @(posedge clk) q1 = d;` dan `always @(posedge clk) q2 = q1;`. Jika simulator mengeksekusi blok kedua lebih dulu, `q2` mendapat nilai lama `q1` (shift register 2 tahap). Jika simulator mengeksekusi blok pertama lebih dulu, `q1` langsung tertimpa `d` dan `q2` mendapat `d` di siklus yang sama (shift register runtuh menjadi 1 tahap!). Mengubah `=` menjadi `<=` menghilangkan race condition 100%. Latihan: Identifikasi sumber race condition pada testbench yang menulis `@(posedge clk) din = 8'hAA;` dan perbaiki menggunakan `@(negedge clk)` atau `<=`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *race* fisik listrik antar-transistor di silikon (Buku 02 &amp; Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi justifikasi langsung bagi seluruh konvensi penugasan pada Bab 6, Bab 7, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan sebuah kode RTL bebas race condition hanya karena simulasi di satu simulator kebetulan mengeluarkan hasil yang diharapkan.</p>

  </details>

  <details>
  <summary><h3>E. Model Penundaan Simulasi: Inertial Delay, Transport Delay, dan Penjagaan Waktu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan perbedaan model tunda *inertial* dan *transport* saat memodelkan jalur kabel atau gerbang dalam simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku penolakan pulsa sempit pada *inertial delay* dengan penerusan seluruh pulsa pada *transport delay*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inertial delay (bawaan `assign #5 y = a;` di Verilog dan `y <= a after 5 ns;` di VHDL): pulsa masukan yang lebih sempit dari batas penundaan tidak diteruskan ke keluaran.</li>
    <li>Transport delay (`y <= transport a after 5 ns;` di VHDL atau penundaan intra-assignment/non-blocking tertentu di Verilog): meneruskan seluruh perubahan gelombang tanpa menyaring pulsa sempit.</li>
    <li>Penggunaan `reject ... inertial` pada VHDL untuk memisahkan waktu tolak pulsa dari waktu propagasi.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 5 (§5.2); IEEE Std 1364-2005 (§6.1.3 &amp; §9.7).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inertial delay adalah model penundaan simulasi yang mensyaratkan sinyal masukan bertahan stabil sekurang-kurangnya selama durasi batas inersia $\tau_{\text{rej}}$ sebelum memengaruhi keluaran, sehingga memodelkan kapasitas energi pensaklaran gerbang logika fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pulsa masukan memiliki lebar $W_{\text{pulsa}}$ dan gerbang memiliki penundaan inersia $\tau_d$: bila $W_{\text{pulsa}} < \tau_d$, pulsa ditolak (keluaran tetap); bila $W_{\text{pulsa}} \ge \tau_d$, pulsa muncul di keluaran tertunda sebesar $\tau_d$. Pada *transport delay*, seluruh pulsa dengan $W_{\text{pulsa}} > 0$ diteruskan tertunda $\tau_d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah jalur transmisi memiliki tunda kabel $5\text{ ns}$ yang dilewati pulsa uji selebar $2\text{ ns}$. Jika dimodelkan dengan `y <= a after 5 ns;` (inertial bawaan), pulsa $2\text{ ns}$ lenyap karena $2\text{ ns} < 5\text{ ns}$! Untuk memodelkan jalur kabel ideal yang meneruskan pulsa sempit, wajib ditulis `y <= transport a after 5 ns;` di VHDL (atau dengan `<= #5 a;` pada konteks non-blocking tertentu di Verilog). Latihan: Gambarkan bentuk gelombang keluaran untuk pulsa masukan selebar $3\text{ ns}$ pada gerbang dengan tunda `reject 2 ns inertial 5 ns`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anotasi SDF (*Standard Delay Format*) dan tabel timing *specify block* pasca-layout secara mendalam (Buku 06 &amp; Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan mekanisme simulator di Bab 5 sebelum masuk ke blok prosedural siap-sintesis di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model *inertial delay* untuk memodelkan jalur interkoneksi panjang pada testbench lalu heran melihat pulsa sempit (*glitch* atau *pulse*) hilang dari hasil gelombang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Blok Prosedural Kombinasional: `always_comb`/`always @(*)` vs `process` dan Eliminasi Latch</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penulisan logika kombinasional di dalam blok prosedural HDL, pengelolaan daftar sensitivitas otomatis, serta teknik pencegahan inferensi latch tak disengaja.</p>

  <details>
  <summary><h3>A. Semantik `always @(*)` Verilog-2001 vs `always_comb` SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan keterbatasan daftar sensitivitas `always @(*)` di Verilog klasik dengan perbaikan semantik `always_comb` di SystemVerilog.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan empat keunggulan `always_comb` atas `always @(*)` serta kapan pemanggilan fungsi di dalam blok kombinasional dapat memicu bug simulasi di Verilog.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`always @(*)` tidak peka terhadap sinyal yang dibaca di dalam fungsi (`function`) yang dipanggil oleh blok tersebut.</li>
    <li>`always_comb` otomatis melacak seluruh sinyal pembacaan hingga ke dalam pemanggilan `function` secara rekursif.</li>
    <li>`always_comb` mengeksekusi satu kali pada waktu $t = 0$ setelah `initial`/`always` dimulai, mencegah ketidaksesuaian inisialisasi awal.</li>
    <li>`always_comb` melarang variabel LHS ditulis oleh blok prosedural lain (*single-driver enforcement*) dan memperingatkan jika ada inferensi latch.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 5 (§5.1–§5.3); IEEE Std 1800-2023 (§9.2.2.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`always_comb` adalah konstruksi blok prosedural khusus logika kombinasional dalam SystemVerilog yang secara otomatis menyusun daftar sensitivitas mendalam (termasuk fungsi), mengeksekusi evaluasi awal pada waktu nol, dan menegakkan aturan *single-driver*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `always @(*)` memanggil `func(a)` yang secara internal membaca variabel modul `mode`, himpunan sensitivitas `always @(*)` hanya $\{a\}$, sedangkan pada `always_comb` himpunan sensitivitasnya adalah $\{a, \text{mode}\}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah blok `always @(*)` memanggil fungsi `calc_parity(data)` yang di dalamnya turut membaca sinyal global `odd_en`. Saat simulasi, perubahan `odd_en` ketika `data` diam tidak memicu ulang `always @(*)` (mismatch pra-sintesis vs pasca-sintesis!). Mengganti `always @(*)` menjadi `always_comb` langsung memasukkan `odd_en` ke daftar sensitivitas. Latihan: Tulis ulang sebuah blok `always @(a, b, sel)` yang memiliki daftar sensitivitas tak lengkap menjadi `always_comb` dan identifikasi sinyal yang sebelumnya terlewat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `always_latch` (dibahas di Subbab 6.E).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip antrean kejadian Bab 5 dan menjadi pasangan bagi `process(all)` VHDL di Subbab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis daftar sensitivitas manual `always @(a or b)` lalu menambah sinyal `c` di dalam badan blok tanpa menambah `c` ke daftar sensitivitas.</p>

  </details>

  <details>
  <summary><h3>B. Proses Kombinasional VHDL: Daftar Sensitivitas Eksplisit vs `process(all)` (VHDL-2008)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas penulisan proses kombinasional di VHDL serta lompatan keamanan yang dibawa oleh `process(all)` pada IEEE 1076-2008.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun proses kombinasional VHDL yang lengkap daftar sensitivitasnya dan menggunakan `process(all)` dengan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan VHDL-1993/2002: setiap sinyal yang dibaca di sisi kanan atau kondisi `if`/`case` wajib tercantum di `process(s1, s2, ...)`.</li>
    <li>Dampak daftar sensitivitas tak lengkap di VHDL: alat sintesis mengabaikan daftar sensitivitas untuk logika kombinasional, sehingga simulasi RTL berbeda dengan netlist hasil sintesis.</li>
    <li>Fitur `process(all)` pada VHDL-2008 (IEEE 1076-2008) yang secara otomatis memasukkan seluruh sinyal pembacaan.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 5 (§5.2) &amp; Bab 22; IEEE Std 1076-2019 (§11.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`process(all)` adalah sintaksis proses kombinasional pada standar VHDL-2008 ke atas yang menginstruksikan kompilator untuk menyertakan seluruh sinyal yang dibaca di dalam badan proses (termasuk di dalam subprogram lokal) ke dalam daftar sensitivitas secara otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk proses VHDL kombinasional yang valid tanpa `wait`, daftar sensitivitas $S_{\text{sens}}$ wajib memenuhi $S_{\text{baca}} \subseteq S_{\text{sens}}$; jika tidak, sinyal $x \in S_{\text{baca}} \setminus S_{\text{sens}}$ bertingkah seolah terkunci memori di simulasi namun kombinasional murni di perangkat keras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada `process(a, b) begin if sel = '1' then y <= a; else y <= b; end if; end process;`, sinyal `sel` terbaca di kondisi `if` tetapi lupa ditulis di `process(a, b)`. Saat `sel` berubah sementara `a` dan `b` tetap, simulator tidak menjalankan proses sehingga `y` membeku, padahal alat sintesis tetap membuat mux 2:1. Dengan `process(all)`, `sel` otomatis dipantau. Latihan: Periksa potongan `process(x, y)` berikut dan daftarkan seluruh sinyal yang harus ditambahkan agar ekuivalen dengan `process(all)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses `wait on` / `wait until` untuk testbench (dibahas di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan VHDL bagi Subbab 6.A (`always_comb`).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan fitur `process(all)` di kode tanpa mengaktifkan flag kompilasi VHDL-2008 (`-2008`) pada alat EDA.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Penugasan Blocking (`=`) dan Eliminasi Latch Tidak Disengaja</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada mengapa blok kombinasional wajib memakai blocking assignment (`=`) dan bagaimana cabang tak lengkap menginferensi D-latch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah inferensi latch tak disengaja menggunakan penugasan default di awal blok serta memahami risiko pembacaan-sebelum-penulisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa blocking assignment (`=`) digunakan di dalam `always_comb`/`always @(*)`: agar nilai sementara langsung tersedia untuk baris berikutnya dalam satu evaluasi.</li>
    <li>Penyebab inferensi latch: variabel keluaran tidak diberi nilai pada salah satu jalur `if` (tanpa `else`) atau `case` (tanpa `default`).</li>
    <li>Teknik *default assignment* di baris paling atas `always_comb` atau `process(all)` untuk menjamin setiap keluaran selalu terdefinisi pada seluruh cabang.</li>
    <li>Rujukan utama: Cummings (2000), §5 (Guideline 3); Chu (2008), Bab 3 (§3.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unintentional latch inference adalah terbentuknya elemen penyimpan transparan (D-latch) oleh alat sintesis karena sebuah sinyal keluaran pada blok kombinasional tidak diberi penugasan di semua cabang eksekusi yang mungkin, sehingga sistem harus mempertahankan nilai lamanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah blok kombinasional dengan $K$ jalur kontrol bebas latch apabila untuk setiap kombinasi masukan, setiap variabel keluaran $y_j$ dieksekusi oleh minimal satu penugasan: $\forall \vec{x} \in I,\; N_{\text{assign}}(y_j, \vec{x}) \ge 1$. Menaruh `y_j = default_val;` di awal blok menjamin $N_{\text{assign}} \ge 1$ untuk seluruh $\vec{x}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kode `always_comb begin if (en) y = d; end`, ketika `en == 0`, `y` mempertahankan nilai lama -> tersintesis D-latch! Perbaikan bersihnya: `always_comb begin y = '0'; if (en) y = d; end` (atau memakai cabang `else y = '0';`). Di VHDL: menaruh `y <= '0';` tepat sebelum `if en = '1' then y <= d; end if;` memanfaatkan aturan *last-scheduled-assignment-wins* di dalam satu proses sehingga tidak terbentuk latch. Latihan: Temukan 2 jalur tersembunyi yang menginferensi latch pada FSM next-state dengan 3 cabang `if-else if` tanpa `else` dan tanpa nilai default.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan latch disengaja (`always_latch`) atau *time borrowing* (dibahas di Subbab 6.E dan Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib sebelum menulis blok logika *next-state* dan *output* FSM pada Bab 7 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai variabel sebelum menugaskannya di dalam `always_comb` (misalnya `y = y + 1;` di blok kombinasional), yang langsung menciptakan loop kombinasional umpan-balik atau latch.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi (`function`) Siap-Sintesis pada SystemVerilog dan VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan subprogram `function` untuk membungkus logika kombinasional yang berulang agar kode RTL bersih dan modular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis `function` berparameter atau murni kombinasional di SystemVerilog dan VHDL yang dapat disintesis tanpa efek samping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat `function` siap-sintesis: nol waktu simulasi (tanpa `#delay`/`wait`), deterministik, tidak mengubah sinyal global di luar nilai kembali.</li>
    <li>Pemakaian `function automatic` di SystemVerilog agar variabel lokal terisolasi per pemanggilan dan aman terhadap pemanggilan konkuren.</li>
    <li>Deklarasi `pure function` vs `impure function` pada VHDL dan penempatannya di dalam `package` atau bagian deklaratif `architecture`.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 5; Ashenden (2008), Bab 7 (§7.1–§7.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pure function (VHDL) atau `function automatic` (SystemVerilog) dalam konteks RTL adalah subprogram tanpa status (*stateless*) yang memetakan argumen masukan ke satu nilai keluaran melalui ekspresi kombinasional murni dalam nol waktu simulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap pemanggilan fungsi kombinasional `f(x_1, ..., x_k)` oleh alat sintesis diuraikan (*inlined*) menjadi jaringan gerbang kombinasional independen; jika dipanggil $M$ kali di dalam modul, tercipta $M$ salinan jaringan gerbang (kecuali fungsi yang identik dioptimasi ulang oleh alat sintesis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi konversi biner-ke-Gray $N$-bit dalam SystemVerilog: `function automatic logic [7:0] bin2gray(input logic [7:0] b); return b ^ (b >> 1); endfunction`. Dalam VHDL: `function bin2gray(b : std_logic_vector) return std_logic_vector is begin return b xor ('0' &amp; b(b'high downto b'low+1)); end function;`. Latihan: Tulis fungsi siap-sintesis `popcount8` yang menghitung jumlah bit `'1'` pada vektor 8-bit dalam SystemVerilog atau VHDL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `task` SystemVerilog dan `procedure` VHDL berwaktu untuk testbench (dibahas di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung modularitas fungsi pada `always_comb` (Subbab 6.A) dan paket proyek (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi non-`automatic` (statik) di Verilog-2001 yang dipanggil oleh dua blok `always` secara bersamaan, sehingga variabel lokal fungsi saling menimpa di simulasi.</p>

  </details>

  <details>
  <summary><h3>E. Pemodelan Latch Disengaja (`always_latch` vs `process`) dan Kapan Harus Dihindari</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan sintaksis yang tepat apabila perancang secara sadar memodelkan D-latch (misalnya untuk gerbang *clock gating* ICG) serta batasan penggunaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan model D-latch secara eksplisit menggunakan `always_latch` atau proses VHDL ber-enable dan membedakannya dari bug latch tak disengaja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaksis SystemVerilog `always_latch` untuk menyatakan niat eksplisit ke alat sintesis dan *linter* bahwa latch memang diinginkan.</li>
    <li>Penugasan *non-blocking* (`<=`) di dalam `always_latch` (sesuai aturan Cummings) untuk mencegah race simulasi saat sinyal enable aktif.</li>
    <li>Model RTL standar sel *Integrated Clock Gating* (ICG): latch aktif-rendah pada sinyal `en` diikuti gerbang AND dengan `clk`.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 5 (§5.4); Cummings (2000), §5 (Guideline 2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`always_latch` adalah blok prosedural SystemVerilog dengan semantik daftar sensitivitas otomatis identik `always_comb`, namun menginstruksikan kompilator dan *linter* untuk memverifikasi bahwa blok tersebut memang menginferensi elemen penyimpan latch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model ICG bebas-glitch: saat `clk == 0`, latch transparan menangkap `en_lat <= en_in`; saat `clk == 1`, `en_lat` terkunci sehingga `clk_gated = clk &amp; en_lat` bebas dari pulsa terpotong selama `en_in` berubah di paruh tinggi clock.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `always_latch begin if (!clk) en_lat <= en | test_en; end assign gclk = clk &amp; en_lat;`. Pada VHDL: `process(clk, en, test_en) begin if clk = '0' then en_lat <= en or test_en; end if; end process;`. Memakai `always_latch` membuat *linter* tidak mengeluarkan peringatan palsu *unintended latch*, sementara jika ada kode lain di `always_comb` yang menghasilkan latch, *linter* tetap menangkapnya sebagai galat. Latihan: Jelaskan apa yang terjadi jika pada contoh ICG di atas, kondisi latch ditulis `if (clk)` (aktif-tinggi) alih-alih `if (!clk)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi transistor atau aturan timing *time borrowing* ICG secara rinci (telah dibahas di Buku 02 &amp; Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan blok non-edge-triggered Bab 6 sebelum masuk ke register *edge-triggered* di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memodelkan latch menggunakan `always_comb` sehingga *linter* dan rekan tim menganggapnya sebagai bug logika kombinasional tak lengkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Blok Prosedural Sekuensial: `always_ff`, `rising_edge(clk)`, Blocking vs Non-Blocking, dan Signal vs Variable</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penyandian flip-flop dan register sinkron *edge-triggered* pada Verilog/SystemVerilog dan VHDL, aturan reset sinkron vs asinkron dalam sintaksis HDL, serta perbedaan mendasar `signal` vs `variable`.</p>

  <details>
  <summary><h3>A. Flip-Flop Edge-Triggered: `always_ff @(posedge clk)` vs `rising_edge(clk)`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan sintaksis penyandian register sinkron pada SystemVerilog dan VHDL serta alasan `rising_edge()` lebih unggul daripada `clk'event`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan register *edge-triggered* siap-sintesis menggunakan `always_ff` dan `rising_edge(clk)` dengan jaminan tidak menginferensi logika kombinasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaksis SystemVerilog `always_ff @(posedge clk)`: memverifikasi bahwa setiap jalur menghasilkan flip-flop dan melarang penugasan ke variabel yang sama dari blok lain.</li>
    <li>Perbandingan `rising_edge(clk)` vs `clk'event and clk = '1'` pada VHDL: `rising_edge()` hanya bernilai benar pada transisi `'0'/'L'` $\rightarrow$ `'1'/'H'`, menolak transisi `'U'` $\rightarrow$ `'1'` di awal simulasi.</li>
    <li>Penulisan register dengan sinyal `enable` (`if (en) q <= d;`) sebagai pola *clock enable* standar yang disintesis tanpa memutus jaringan clock.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 6 (§6.1–§6.2); Ashenden (2008), Bab 5 (§5.2); IEEE Std 1076-2019.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`rising_edge(s)` adalah fungsi dalam paket `IEEE.std_logic_1164` yang mengembalikan `TRUE` secara ketat hanya ketika terjadi kejadian (*event*) pada `s` dari nilai logika rendah (`'0'` atau `'L'`) ke nilai logika tinggi (`'1'` atau `'H'`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada awal simulasi ($t = 0$), sinyal `clk` sering bertransisi dari `'U'` ke `'1'`. Ekspresi `clk'event and clk = '1'` bernilai `TRUE` (memicu register secara palsu pada inisialisasi `'U' -> '1'`), sedangkan `rising_edge(clk)` bernilai `FALSE` karena `'U'` bukan keadaan logika rendah yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Register 8-bit ber-enable pada SystemVerilog: `always_ff @(posedge clk) begin if (en) q <= d; end`. Pada VHDL: `process(clk) begin if rising_edge(clk) then if en = '1' then q <= d; end if; end if; end process;`. Perhatikan bahwa `en` dan `d` tidak boleh dimasukkan ke daftar sensitivitas proses sekuensial sinkron karena perubahan `d`/`en` di tengah siklus clock tidak boleh memicu evaluasi register. Latihan: Tunjukkan kondisi nilai `clk` sebelum dan sesudah transisi yang membuat `clk'event and clk = '1'` berbeda hasil dengan `rising_edge(clk)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori fisika setup/hold flip-flop (Buku 03) maupun implementasi transistor DFF (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konstruksi inti bagi seluruh desain FSM, counter, dan pipeline pada kode HDL.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sinyal data `d` atau `en` ke dalam daftar sensitivitas `always_ff @(posedge clk or d)` atau `process(clk, en)`, yang merupakan kesalahan sintaksis/semantik pada template register sinkron.</p>

  </details>

  <details>
  <summary><h3>B. Reset Sinkron vs Reset Asinkron dalam Template HDL (`negedge rst_n` vs `process(clk, rst)`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada aturan penulisan template HDL untuk reset sinkron dan asinkron agar dikenali dengan benar oleh simulator maupun alat sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan template HDL yang akurat untuk reset sinkron dan asinkron aktif-tinggi/aktif-rendah serta menghindari kesalahan pencampuran tepi clock dan reset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Template reset sinkron: `rst_n` tidak masuk ke daftar sensitivitas (`always_ff @(posedge clk)` / `process(clk)`), diuji sebagai cabang `if (!rst_n)` pertama di dalam blok.</li>
    <li>Template reset asinkron aktif-rendah: `always_ff @(posedge clk or negedge rst_n)` dan `process(clk, rst_n)` dengan `if rst_n = '0' then ... elsif rising_edge(clk) then ...`.</li>
    <li>Aturan wajib reset asinkron: polaritas tepi di daftar sensitivitas (`negedge rst_n`) harus persis cocok dengan kondisi `if (!rst_n)` di badan blok.</li>
    <li>Penghindaran pencampuran register ber-reset dan tanpa-reset di dalam satu blok `always_ff` yang sama.</li>
    <li>Rujukan utama: Cummings, Mills, &amp; Golson (2003), §3–§5; Sutherland (2017), Bab 6 (§6.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Template reset asinkron HDL adalah pola penyandian blok sekuensial di mana sinyal reset dicantumkan pada daftar sensitivitas blok (`posedge`/`negedge` di SV atau `process(clk, rst)` di VHDL) dan dievaluasi pada cabang `if` prioritas tertinggi sebelum pengujian tepi clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kesesuaian polaritas reset asinkron: jika daftar sensitivitas memakai `negedge rst_n`, maka kondisi cabang pertama wajib `if (!rst_n)` (atau `if (rst_n == 1'b0)`); jika memakai `posedge rst`, wajib `if (rst)`. Ketidakcocokan antara tepi sensitivitas dan kondisi `if` menyebabkan alat sintesis menolak kode atau menghasilkan rangkaian salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Salah satu kesalahan paling sering dijumpai adalah menulis dua register di satu `always_ff`: `always_ff @(posedge clk or negedge rst_n) begin if (!rst_n) q1 <= 0; else begin q1 <= d1; q2 <= d2; end end`. Di sini `q2` tidak di-reset saat `!rst_n`, sehingga alat sintesis terpaksa menjadikan `!rst_n` sebagai *enable* atau sinyal *hold* pada `q2` alih-alih flip-flop tanpa reset! Solusinya: pisahkan `q2` ke blok `always_ff @(posedge clk)` tersendiri. Latihan: Tulis template VHDL lengkap untuk register 16-bit dengan reset asinkron aktif-rendah `rst_n` dan `enable` sinkron `en`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan *reset synchronizer* multi-domain (telah dibahas di Buku 03, Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 7.A dan terhubung dengan aturan penyandian siap-sintesis di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `always_ff @(posedge clk or posedge rst_n)` lalu di dalamnya memeriksa `if (!rst_n)`, sehingga flip-flop justru ter-reset saat reset dilepas (`0 -> 1`), bukan saat reset ditekan (`1 -> 0`).</p>

  </details>

  <details>
  <summary><h3>C. Blocking (`=`) vs Non-Blocking (`<=`) dalam Penjadwalan Register dan Pipeline</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan teori *Stratified Event Queue* Bab 5 secara langsung dengan praktik penulisan register bertingkat dan *shift register*.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi hasil sintesis dan simulasi ketika memakai `=` vs `<=` pada register bertingkat dan pipeline di dalam `always_ff`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa `q1 <= d; q2 <= q1;` di dalam satu `always_ff @(posedge clk)` menghasilkan 2 flip-flop berantai (*shift register 2-tahap*).</li>
    <li>Mengapa `q1 = d; q2 = q1;` di dalam satu `always_ff @(posedge clk)` membuat `q1` langsung menimpa nilai sebelum dibaca `q2`, sehingga `q1` menjadi variabel sementara dan `q2` tersintesis sebagai 1 flip-flop saja.</li>
    <li>Kapan variabel sementara ber-`=` (blocking) di dalam `always_ff` diperbolehkan dengan syarat ketat tidak dibaca dari luar blok (atau lebih aman dihindari sama sekali).</li>
    <li>Rujukan utama: Cummings (2000), §3–§5; Sutherland (2017), Bab 6 (§6.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Non-blocking assignment (`<=`) adalah penugasan prosedural yang mengevaluasi ekspresi sisi kanan secara seketika pada wilayah Active, namun menunda penulisan ke variabel sisi kiri hingga wilayah NBA pada akhir siklus evaluasi tepi clock.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rantai $N$ pernyataan berurutan di dalam satu `always_ff @(posedge clk)`: jika ditulis `q[i] <= q[i-1];` untuk $i = 1..N$, dibutuhkan tepat $N$ siklus clock agar data `q[0]` sampai ke `q[N]`. Jika ditulis `q[i] = q[i-1];` (blocking) secara menaik $i = 1..N$, seluruh rantai runtuh menjadi $1$ siklus clock dan $1$ flip-flop fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertukaran dua register `a <= b; b <= a;` pada `always_ff @(posedge clk)` membaca nilai lama `a` dan `b` di Active, lalu menukarnya serentak di NBA (menghasilkan 2 flip-flop saling silang). Jika ditulis `a = b; b = a;`, maka `a` tertimpa `b` lebih dulu sehingga `b = a` hanya menyalin `b` ke `b`, menghapus register `a`! Latihan: Prediksi jumlah flip-flop hasil sintesis dan nilai keluaran `q1, q2, q3` pada 3 siklus clock pertama untuk urutan `q3 = q2; q2 = q1; q1 = d;` versus `q1 = d; q2 = q1; q3 = q2;`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penugasan `<=` dengan tunda intra-assignment `#t` di luar testbench.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teori Bab 5 (Subbab 5.A &amp; 5.D) secara langsung pada blok sekuensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur `=` dan `<=` pada variabel yang sama di dalam satu `always_ff`, yang ditolak oleh kompilator SystemVerilog dan memicu perilaku tidak terduga pada alat sintesis.</p>

  </details>

  <details>
  <summary><h3>D. `signal` vs `variable` pada Proses Sekuensial VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah perbedaan semantik antara `signal` (`<=`) dan `variable` (`:=`) di dalam `process` VHDL serta dampaknya pada jumlah register yang disintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan `variable` (`:=`) di dalam proses VHDL untuk perhitungan kombinasional antara (*intermediate*) tanpa menciptakan flip-flop berlebih, serta mengenali risiko membaca `variable` sebelum ditugaskan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penugasan `signal` (`<=`) di `process(clk)`: nilai baru baru berlaku pada siklus delta berikutnya (identik dengan `<=` non-blocking Verilog).</li>
    <li>Penugasan `variable` (`:=`) di `process(clk)`: nilai baru langsung berlaku pada baris berikutnya (identik dengan `=` blocking Verilog).</li>
    <li>Aturan sintesis penting: jika `variable` dibaca **sebelum** ditulis di dalam `process(clk)`, alat sintesis menginferensi flip-flop untuk `variable` tersebut; jika ditulis **sebelum** dibaca, ia hanya menjadi kawat kombinasional sementara!</li>
    <li>Rujukan utama: Ashenden (2008), Bab 5 (§5.2); Pedroni (2010), Bab 7 (§7.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel VHDL (`variable`) adalah objek penyimpanan lokal di dalam ruang lingkup `process`, `function`, atau `procedure` yang diperbarui seketika pada saat pernyataan `:=` dieksekusi, tanpa menunggu siklus delta berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk `variable v` di dalam `if rising_edge(clk) then`: bila `v` muncul di sisi kanan (*RHS*) sebelum baris `v := ...` di dalam blok, status `v` dipertahankan antar-siklus clock (1 register fisik). Bila `v := expr;` selalu mendahului pembacaan `v`, `v` bersifat *transient* (0 register fisik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam `process(clk)` VHDL, menulis `v_sum := a + b; reg_out <= v_sum + c;` menghitung `v_sum` secara kombinasional lalu menyimpan `v_sum + c` ke dalam 1 register `reg_out`. Sebaliknya, jika menulis `v_cnt := v_cnt + 1;` (`v_cnt` dibaca sebelum ditulis), maka `v_cnt` disintesis menjadi register pencacah! Latihan: Tentukan berapa banyak register flip-flop yang disintesis dari sebuah `process(clk)` yang mendeklarasikan `variable tmp` lalu menuliskan `q <= tmp; tmp := d;`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `shared variable` bertipe `protected` VHDL yang hanya untuk testbench.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan VHDL bagi Subbab 7.C (`=` vs `<=` Verilog/SV).</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan kode dari `variable` ke `signal` di dalam `process(clk)` tanpa menyadari bahwa `signal <=` menunda pembacaan nilai baru hingga tepi clock berikutnya (menambah latensi 1 siklus!).</p>

  </details>

  <details>
  <summary><h3>E. Pemodelan Register Multi-Bit, Shift Register, dan Penulisan FSM 2-Block/3-Block dalam HDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan penerapan idiomatik blok sekuensial dan kombinasional untuk menyusun register geser serta gaya penulisan FSM standar industri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan model *shift register* dengan operator konkatenasi/irisan dan struktur FSM 2-blok/3-blok yang bersih di SystemVerilog dan VHDL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Idiom *shift register* $N$-tahap ringkas: `sreg <= {sreg[N-2:0], din};` di SystemVerilog dan `sreg <= sreg(N-2 downto 0) &amp; din;` di VHDL.</li>
    <li>Pola FSM 2-blok (1 `always_ff` untuk register state + 1 `always_comb` untuk *next-state* dan *output*) vs 3-blok (memisahkan *output* terdaftar di `always_ff`).</li>
    <li>Penggunaan tipe `enum` SystemVerilog dan tipe enumerasi VHDL untuk nama state yang terbaca saat debugging gelombang.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 8; Chu (2008), Bab 4 &amp; Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya penulisan FSM 2-blok/3-blok adalah konvensi pemisahan kode HDL yang mengisolasi register penyimpan keadaan di dalam satu blok `always_ff`/`process(clk)` dari logika penentu keadaan berikutnya di blok `always_comb`/`process(all)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada FSM 3-blok ber-output terdaftar (*registered output*), penugasan keluaran pada blok sekuensial harus mengevaluasi `next_state` (bukan `state`) di dalam `case (next_state)` agar keluaran berubah serentak pada tepi clock saat state berpindah tanpa tambahan latensi 1 siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SystemVerilog, state dideklarasikan dengan `typedef enum logic [1:0] {IDLE, RUN, DONE} state_t; state_t state, next_state;`. Blok 1: `always_ff @(posedge clk or negedge rst_n) if (!rst_n) state <= IDLE; else state <= next_state;`. Blok 2: `always_comb begin next_state = state; ... case (state) ... endcase end`. Latihan: Tulis ulang struktur *shift register* 8-bit geser kanan dengan masukan serial `din` dan keluaran paralel `pout` dalam SystemVerilog dan VHDL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori minimisasi state Mealy/Moore atau pengkodean Hamming/One-hot secara teoretis karena telah dibahas di Buku 03 (Bab 4–7).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan blok sekuensial Bab 7 dengan tipe `enum` di Bab 10 dan aturan sintesis Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat FSM 1-blok penuh yang mencampur logika kombinasional kompleks dan keluaran Mealy di dalam `always_ff`, sehingga keluaran tertunda 1 siklus tak terduga dan kode sulit dibaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Operator HDL, Aritmetika Bertanda/Tak-Bertanda (`numeric_std`), dan Pelebaran Panjang Bit</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada semantik operator di Verilog/SystemVerilog dan VHDL, aturan panjang bit ekspresi (*context-determined* vs *self-determined*) menurut IEEE 1364/1800, serta penggunaan paket `IEEE.numeric_std`.</p>

  <details>
  <summary><h3>A. Operator Bitwise, Logika, Reduksi, Shift (`<<` vs `<<<`), dan Konkatenasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah perbedaan operator yang sering tertukar di Verilog/SystemVerilog serta padanannya di VHDL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan operator bitwise (`&amp;`, `|`, `~`) dengan operator logika (`&amp;&amp;`, `||`, `!`), operator reduksi unari, serta shift logika vs aritmetika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `&amp;` (bitwise, hasil selebar operan) vs `&amp;&amp;` (logika Boolean, hasil 1-bit): misalnya `4'b1010 &amp; 4'b0101 = 4'b0000`, sedangkan `4'b1010 &amp;&amp; 4'b0101 = 1'b1`.</li>
    <li>Operator reduksi unari Verilog/SV (`&amp;a`, `|a`, `^a`) vs fungsi `and`/`or`/`xor` reduksi pada VHDL-2008.</li>
    <li>Logical shift (`>>`, `<<` mengisi 0) vs Arithmetic shift (`>>>`, `<<<` memperluas bit tanda *sign bit* hanya jika operan bertipe `signed`).</li>
    <li>Operator konkatenasi `{a, b}` dan replikasi `{4{a[7]}}` di SV vs operator `&amp;` di VHDL.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 4 (§4.1–§4.4); IEEE Std 1800-2023 (§11.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator reduksi unari adalah operator yang menerima satu vektor $W$-bit dan menerapkan gerbang logika berantai antarseluruh bitnya sehingga menghasilkan nilai skalar 1-bit (misalnya `^v` menghitung paritas genap dari seluruh bit `v`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk vektor bertanda $W$-bit `logic signed [W-1:0] x;`, operasi `x >>> k` ($0 \le k < W$) menyalin bit tanda `x[W-1]` ke $k$ posisi MSB teratas, menjaga nilai $x / 2^k$ (pembulatan ke $-\infty$). Namun jika `x` bertipe `unsigned` (bawaan `logic`), `x >>> k` identik dengan `x >> k` (mengisi `0`)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika `logic signed [7:0] a = 8'shE0;` (-32) dan `logic [7:0] b = 8'hE0;` (224 tak-bertanda), maka `a >>> 2` menghasilkan `8'shF8` (-8), sedangkan `b >>> 2` menghasilkan `8'h38` (+56) karena `b` tak bertanda! Contoh lain: untuk memperluas tanda 8-bit `x` ke 16-bit tanpa `$signed`, digunakan replikasi `{{8{x[7]}}, x}`. Latihan: Hitung hasil dari `&amp;(4'b1101)`, `&amp;&amp;(4'b1101)`, dan `~|(4'b0010)` pada SystemVerilog.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi rangkaian hardware *barrel shifter* secara arsitektural (dibahas di Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi manipulasi bit pada ekspresi aritmetika di Subbab 8.B–8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `if (~flag)` alih-alih `if (!flag)` pada sinyal multi-bit `flag = 4'b0001` (`~4'b0001` = `4'b1110` yang bernilai TRUE di `if`, padahal niatnya adalah NOT logika `!4'b0001` = `0`).</p>

  </details>

  <details>
  <summary><h3>B. Aturan Panjang Bit Ekspresi Verilog/SV (*Self-Determined* vs *Context-Determined*)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan aturan penentuan lebar bit IEEE 1364/1800 yang sangat krusial untuk mencegah hilangnya bit carry atau salah pembandingan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah sebuah operasi aritmetika di Verilog/SV dievaluasi dengan lebar maksimum operan + LHS (*context-determined*) atau hanya operan internalnya (*self-determined*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi *context-determined* (seperti `+`, `-`, `&amp;`): lebar evaluasi sama dengan $\max(W_{\text{LHS}}, W_{\text{op1}}, W_{\text{op2}})$.</li>
    <li>Ekspresi *self-determined* (seperti di dalam `{...}`, atau perbandingan `==`, `>`, `<=`): operan dievaluasi pada lebar maksimum operannya sendiri tanpa melihat LHS!</li>
    <li>Bahaya klasik: `sum = a + b;` (jika `sum` 9-bit dan `a, b` 8-bit, carry terhitung; tetapi pada `(a + b) >> 1` atau `if ((a + b) > 255)`, jika `a, b` 8-bit maka `a + b` meluap di 8-bit!).</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§11.6); Chu (2008), Bab 3 (§3.2.8); Sutherland (2017), Bab 4 (§4.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Context-determined expression adalah ekspresi yang lebar bit perhitungannya ditentukan tidak hanya oleh operannya sendiri, melainkan ikut diperlebar mengikuti lebar sinyal tujuan sisi kiri (*LHS*) atau ekspresi induknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk penugasan `logic [W_lhs-1:0] y = a + b;` dengan `a` ($W_a$-bit) dan `b` ($W_b$-bit): lebar evaluasi penjumlahan adalah $W_{\text{eval}} = \max(W_{\text{lhs}}, W_a, W_b)$. Sebaliknya, pada `{a + b}` atau `(a + b) == c`, jika `c` 8-bit dan `a, b` 8-bit, maka $W_{\text{eval}} = \max(W_a, W_b) = 8$, sehingga bit ke-9 hilang!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui `logic [7:0] a = 8'd200, b = 8'd100;`. Jika ditulis `logic [8:0] avg = (a + b) >> 1;`, karena `avg` 9-bit ikut memperlebar konteks `>>`, `(a + b)` dihitung dalam 9-bit (= 300), lalu digeser menjadi 150. Namun jika ditulis `if ((a + b) > 9'd255)`, hati-hati: perbandingan `>` memaksa lebar kedua sisi sama yaitu 9-bit (karena `9'd255` 9-bit), tetapi jika ditulis `if ((a + b) > 255)` di mana `255` literal tak berukuran = 32-bit, maka evaluasi menjadi 32-bit; sebaliknya pada `logic flag = (a + b) > 8'd255;`, keduanya 8-bit sehingga `200+100 = 44 < 255` -> `flag = 0` (salah!). Solusi aman: `{1'b0, a} + {1'b0, b}`. Latihan: Prediksi nilai `logic [8:0] s = {a + b};` ketika `a = 8'd200` dan `b = 8'd100`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator aritmetika *floating-point* `real` untuk testbench.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan akar masalah kesalahan aritmetika tersembunyi di Verilog/SystemVerilog sebelum membandingkannya dengan aturan ketat VHDL di Subbab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `{cout, sum} = a + b;` tidak bermasalah karena LHS 9-bit, namun menulis `logic [8:0] x = {1'b0, (a + b)};` mengakibatkan `a + b` di dalam konkatenasi bersifat *self-determined* 8-bit sehingga carry hilang!</p>

  </details>

  <details>
  <summary><h3>C. Aritmetika `signed` vs `unsigned` dan Jebakan Pencampuran Tanda di Verilog/SV</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah aturan konversi tanda otomatis IEEE 1364/1800 yang menyebabkan hasil salah ketika ekspresi mencampur operan bertanda dan tak-bertanda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari jebakan pencampuran operan `signed` dan `unsigned` di Verilog/SystemVerilog serta memakai `$signed()`/`signed'()` secara aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan emas IEEE 1800: sebuah ekspresi biner diperlakukan sebagai `signed` **hanya jika seluruh operannya bertanda**; jika ada satu saja operan `unsigned`, seluruh ekspresi turun menjadi `unsigned`!</li>
    <li>Dampak fatal: `signed_val + unsigned_val` atau `signed_val < 4'd1` mengubah bilangan negatif (misalnya `-1` = `4'b1111`) menjadi `+15` tak-bertanda!</li>
    <li>Casting eksplisit di SystemVerilog (`signed'(x)`, `unsigned'(x)`) serta aturan *zero-extension* vs *sign-extension*.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 4 (§4.3); IEEE Std 1800-2023 (§11.8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan koersi tanda (*sign coercion*) pada Verilog/SystemVerilog menyatakan bahwa operator aritmetika atau relasional hanya menggunakan representasi komplemen dua (*signed*) apabila seluruh sub-ekspresi operan di dalamnya bertipe `signed`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `a` bertipe `logic signed [7:0]` bernilai $-5$ (`8'hFB` = $251$ tak-bertanda) dan `b` bertipe `logic [7:0]` (unsigned) bernilai `8'd10`: ekspresi `a < b` mengevaluasi $251 < 10 \rightarrow \text{FALSE (0)}$, bukan $-5 < 10 \rightarrow \text{TRUE (1)}$. Untuk memaksa perbandingan bertanda yang benar: `$signed(a) < $signed({1'b0, b})` (9-bit bertanda).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah filter memiliki koefisien `logic signed [7:0] coef = -8'sd4;` dan sampel `logic [7:0] pix = 8'd100;`. Jika ditulis `prod = coef * pix;`, karena `pix` tak bertanda, `coef` diperlakukan sebagai `252` sehingga `prod = 25200` alih-alih `-400`! Cara benarnya: memperluas `pix` dengan bit nol di MSB lalu meng-cast ke bertanda: `prod = coef * $signed({1'b0, pix});`. Latihan: Perbaiki ekspresi `logic signed [15:0] res = a + b[7:0];` dengan `a` bertanda 16-bit dan `b` bertanda 16-bit (perhatikan bahwa irisan `b[7:0]` selalu menghasilkan tipe `unsigned`!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika titik tetap (*fixed-point*) Q-format secara mendalam (termasuk dalam contoh aplikasi di subbab ini dan Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan lebar bit pada Subbab 8.B dan membedakannya dari tipe eksplisit VHDL di Subbab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengiris sebagian bit dari sinyal bertanda (seperti `a[7:0]`) lalu mengira hasilnya masih bertanda—di Verilog/SV, setiap *part-select* (`[m:n]`) selalu menghasilkan tipe `unsigned`!</p>

  </details>

  <details>
  <summary><h3>D. Aritmetika VHDL Modern dengan `IEEE.numeric_std` vs Paket Usang (`std_logic_arith`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menegaskan standar resmi VHDL untuk aritmetika menggunakan `numeric_std` serta fungsi `resize()`, `to_unsigned()`, dan `to_signed()`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan operasi aritmetika, konversi tipe, dan perubahan lebar bit yang aman di VHDL menggunakan `IEEE.numeric_std`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa paket non-standar `std_logic_arith`, `std_logic_unsigned`, dan `std_logic_signed` harus dihindari (tidak standar IEEE, konflik simbol jika dipakai bersamaan).</li>
    <li>Tipe `unsigned` dan `signed` di paket `IEEE.numeric_std` beserta `numeric_std_unsigned` (VHDL-2008).</li>
    <li>Aturan panjang bit penjumlahan di `numeric_std`: hasil `a + b` memiliki lebar $\max(\text{a'length}, \text{b'length})$, sehingga penambahan bit carry memerlukan `resize(a, W+1) + resize(b, W+1)` (atau `'0' &amp; a` untuk `unsigned`).</li>
    <li>Konversi antar-tipe: `std_logic_vector(u)`, `unsigned(slv)`, `to_integer(u)`, `to_unsigned(val, W)`.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 9 (§9.3); Pedroni (2010), Bab 4; IEEE Std 1076-2019 (§16.7).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`IEEE.numeric_std` adalah paket standar resmi IEEE 1076 yang mendefinisikan tipe vektor numerik `unsigned` dan `signed` berbasis `std_logic` lengkap dengan operator aritmetika, perbandingan, pergeseran, dan fungsi konversi ukuran `resize()`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk `u : unsigned(7 downto 0)` dan `s : signed(7 downto 0)`: `resize(u, 12)` menyisipkan empat bit `'0'` di MSB, sedangkan `resize(s, 12)` menyalin bit tanda `s(7)` ke empat posisi MSB (*sign extension*) sehingga nilai aritmetika tetap terjaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengalikan dua sinyal `a, b : signed(7 downto 0)` menjadi `p : signed(15 downto 0)` di VHDL: `p <= a * b;` langsung menghasilkan lebar $8 + 8 = 16$ bit sesuai aturan `numeric_std`. Namun untuk penjumlahan dengan carry ke `sum : unsigned(8 downto 0)`, penulisan `sum <= a + b;` akan gagal saat kompilasi karena `a + b` hanya 8-bit; penulisan yang benar adalah `sum <= resize(a, 9) + resize(b, 9);`. Latihan: Tuliskan fungsi konversi satu baris di VHDL `numeric_std` untuk mengubah `slv : std_logic_vector(7 downto 0)` bertanda menjadi `integer`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paket `fixed_pkg` dan `float_pkg` VHDL-2008 secara mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan VHDL bagi Subbab 8.B dan 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengimpor `use IEEE.std_logic_arith.all;` dan `use IEEE.numeric_std.all;` sekaligus dalam satu entitas, yang memicu ambiguitas kompilator pada definisi tipe `signed` dan `unsigned`.</p>

  </details>

  <details>
  <summary><h3>E. Ekspresi Relasional, Pengubahan Ukuran Eksplisit, dan Tipe Casting SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum praktik terbaik untuk menjaga konsistensi lebar bit pada perbandingan, pengindeksan dinamis, dan *type casting*.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan *size casting* (`W'(expr)`), *indexed part-select* (`+:`, `-:`), dan operator penyeleksi lebar yang bersih dari peringatan *linter*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Size casting di SystemVerilog: `N'(a) + N'(b)` dan `(W+1)'(a)` untuk menghindari peringatan ketidakcocokan lebar bit (*width mismatch*).</li>
    <li>Indexed part-select dinamis `bus[idx*8 +: 8]` (lebar konstan 8, indeks awal dinamis) yang siap-sintesis di Verilog-2001/SV, menggantikan `bus[idx*8+7 : idx*8]` yang ilegal.</li>
    <li>Aturan pengirisan *slice* dinamis di VHDL: `bus(idx*8 + 7 downto idx*8)`.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 4 (§4.5); IEEE Std 1800-2023 (§6.24, §11.5.1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indexed part-select (`base +: width` atau `base -: width`) adalah operator pengirisan vektor Verilog/SystemVerilog yang membolehkan alamat awal `base` berupa sinyal dinamis selama `width` merupakan konstanta elaborasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspresi `vec[k +: W]` memilih irisan `vec[k + W - 1 : k]` (untuk vektor berindeks menurun `[MSB:0]`), sedangkan `vec[k -: W]` memilih `vec[k : k - W + 1]`. Lebar hasil selalu konstan sebesar $W$ bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengekstrak byte ke-`sel` (0..3) dari kata 32-bit `logic [31:0] word32;`, penulisan `word32[sel*8+7 : sel*8]` ditolak kompilator karena batas atas dan bawah tidak boleh keduanya dinamis dengan selisih konstan tersirat. Penulisan yang sah dan siap-sintesis adalah `byte_out = word32[sel*8 +: 8];`. Contoh casting ukuran: untuk menambah `1` ke sinyal `cnt` selebar `W` bit tanpa peringatan `32-bit literal assigned to W-bit`: `cnt <= cnt + W'(1);`. Latihan: Tulis ekspresi `indexed part-select` untuk mengganti 4 bit pada posisi `nibble_idx` dari register 32-bit, serta padanannya dalam VHDL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator streaming `{>>{...}}` untuk testbench (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan operator Bab 8 dan mempersiapkan penggunaan larik/struct di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `cnt <= cnt + 1;` di dalam kode yang diaudit ketat oleh *linter*, karena angka `1` tanpa awalan lebar adalah literal `integer` 32-bit yang memicu peringatan pemotongan bit (*width truncation*).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Konstruksi Percabangan, Seleksi, dan Perulangan: `case`/`unique`/`priority`, VHDL `case`, dan `for`</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada struktur kontrol prosedural dalam HDL serta implikasi perangkat kerasnya (prioritas berantai vs multiplexer paralel, dan perulangan statis yang dapat dibuka oleh alat sintesis).</p>

  <details>
  <summary><h3>A. `if-else` vs `case` dan Implikasi Struktur Prioritas vs Paralel pada Perangkat Keras</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan topologi gerbang hasil sintesis dari struktur `if-else if` berantai versus `case` datar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara `if-else if` dan `case` berdasarkan apakah kondisi cabang bersifat berprioritas atau saling eksklusif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai `if-else if` memodelkan struktur berprioritas (*priority encoder*): cabang atas mendapat jalur tercepat dan menimpa cabang bawah.</li>
    <li>`case` memodelkan dekoder/multiplexer datar (*parallel mux*) apabila seluruh item kasus konstan dan saling eksklusif.</li>
    <li>Peran cabang `default` (Verilog/SV) dan `when others` (VHDL) sebagai jaring pengaman terhadap nilai tak terduga dan inferensi latch.</li>
    <li>Rujukan utama: Palnitkar (2003), Bab 7 (§7.3–§7.4); Chu (2008), Bab 3 (§3.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur seleksi paralel adalah konstruksi percabangan di mana syarat setiap cabang dievaluasi terhadap satu ekspresi pemilih yang sama dengan nilai-nilai konstan yang saling lepas, memungkinkan sintesis menjadi multiplexer seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $N$ cabang seleksi: rantai `if-else if` memiliki kedalaman logika selektor $O(N)$ jika tidak disederhanakan alat sintesis, sedangkan `case` dengan item konstan unik memiliki kedalaman pohon multiplexer $O(\log_2 N)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengendali interupsi dengan 4 jalur `irq[3:0]` di mana `irq[3]` paling tinggi wajib memakai `if (irq[3]) ... else if (irq[2]) ...` agar prioritasnya eksplisit. Sebaliknya, dekoder opcode ALU 3-bit (`000`..`111`) memakai `case (opcode)` agar setiap instruksi memiliki tunda seimbang. Latihan: Tulis dua versi dekoder 2-ke-4 dengan sinyal `en`—satu menggunakan `if-else` dan satu menggunakan `case`—lalu identifikasi jalur terpanjangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimasi *boolean flattening* oleh alat sintesis (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas topik percabangan dataflow `when-else`/`with-select` dari Bab 4 ke ranah prosedural.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `case` tanpa `default` di dalam `always_comb` saat hanya sebagian nilai enumerasi atau bit yang ditangani, sehingga alat sintesis menyisipkan latch.</p>

  </details>

  <details>
  <summary><h3>B. Jebakan `casez`/`casex` Verilog Klasik dan Atribut `full_case`/`parallel_case`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas bahaya historis dari `casex`, `casez`, dan pragmas sintesis `full_case`/`parallel_case` serta cara menghindarinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa `casex` dan pragma `// synopsys full_case parallel_case` dianggap berbahaya dan menggantinya dengan `casez` atau konstruk SystemVerilog modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`casex` menganggap `'x'`, `'z'`, dan `'?'` sebagai *don't care*: jika sinyal masukan bernilai `'x'` saat simulasi, ia bisa cocok dengan cabang pertama secara salah!</li>
    <li>`casez` hanya menganggap `'z'` dan `'?'` sebagai *don't care* (tetap membedakan `'x'`).</li>
    <li>Mengapa direktif `// synopsys full_case parallel_case` dilarang: menyebabkan perbedaan perilaku antara simulasi RTL (tidak tahu pragma) dan netlist hasil sintesis!</li>
    <li>Rujukan utama: Cummings / Sutherland (2017), Bab 7 (§7.3); Sutherland &amp; Mills (2006).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pragma sintesis tersembunyi (*synthesis pragma*) adalah komentar khusus (seperti `// synopsys parallel_case`) yang diabaikan oleh simulator tetapi dibaca oleh alat sintesis untuk mengubah semantik percabangan kode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah `casex (sel)` memiliki item `4'b1???` di baris pertama dan saat reset belum selesai `sel == 4'bxxxx`, maka pada simulasi `casex` mencocokkan `4'bxxxx` dengan `4'b1???` sebagai TRUE (*false match*), sementara `casez` menolaknya ke `default`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah *priority encoder* dengan `casez (req)` dan item `4'b1???: idx = 3; 4'b01??: idx = 2; ... default: idx = 0;` aman terhadap nilai `X` karena `casez` hanya mengabaikan bit bertanda `?`/`z`. Sebaliknya, jika memakai `casex` lalu `req = 4'bxxxx` di awal simulasi, cabang `4'b1???` langsung aktif dan menyembunyikan bug reset! Latihan: Tunjukkan skenario spesifik di mana penambahan `// synopsys full_case` pada FSM menyebabkan simulasi RTL tidak cocok dengan simulasi netlist pasca-sintesis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *case inside* SystemVerilog secara terpisah dari Subbab 9.C (dibahas di Subbab 9.C).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan transisi ke kata kunci aman `unique` dan `priority` SystemVerilog di Subbab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `casex` dengan alasan lebih singkat ketimbang `if-else if` tanpa menyadari risiko pencocokan liar terhadap nilai `X`.</p>

  </details>

  <details>
  <summary><h3>C. Kualifikasi Percabangan SystemVerilog: `unique`, `unique0`, `priority`, dan `case ... inside`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas fitur SystemVerilog yang menggantikan pragma `full_case`/`parallel_case` secara resmi di dalam standar IEEE 1800.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `unique case`, `priority case`, dan `case (x) inside` untuk mengomunikasikan niat paralel/lengkap baik ke simulator maupun ke alat sintesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`unique case` / `unique if`: menyatakan cabang saling eksklusif dan lengkap; simulator mengeluarkan peringatan runtime jika lebih dari satu cabang cocok atau tidak ada cabang cocok.</li>
    <li>`unique0 case`: cabang saling eksklusif tetapi boleh tidak ada yang cocok (tidak wajib lengkap).</li>
    <li>`priority case` / `priority if`: menyatakan urutan prioritas wajib dievaluasi dari atas dan minimal satu cabang harus cocok.</li>
    <li>`case (expr) inside`: mendukung pencocokan rentang `[8:15]` dan wildcard `?` (hanya `z`/`?` yang *don't care* pada item kasus, aman dari `X`!).</li>
    <li>Rujukan utama: Sutherland (2017), Bab 7 (§7.2–§7.4); IEEE Std 1800-2023 (§12.4.2, §12.5.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`unique case` adalah kualifikator percabangan SystemVerilog yang menginstruksikan alat sintesis untuk mengimplementasikan seleksi paralel tanpa prioritas sekaligus mewajibkan simulator memeriksa secara dinamis bahwa tepat satu cabang terpenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kualifikator `unique` menjamin dua sifat pada himpunan kondisi cabang $\{C_1, ..., C_k\}$: (1) Saling eksklusif: $\forall i \neq j,\; C_i \land C_j = 0$; (2) Lengkap: $\bigvee_{i=1}^k C_i = 1$. Pelanggaran salah satu sifat langsung dilaporkan sebagai *runtime warning* oleh simulator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah dekoder alamat bus dengan rentang memori ditulis dengan `unique case (addr) inside`: `[16'h0000:16'h0FFF]: sel_rom = 1; [16'h1000:16'h3FFF]: sel_ram = 1; default: sel_err = 1; endcase`. Jika dua rentang tak sengaja tumpang tindih, simulator langsung melaporkannya saat simulasi, dan alat sintesis aman mengoptimalkannya secara paralel. Latihan: Pilih kualifikator yang tepat (`unique`, `unique0`, atau `priority`) untuk masing-masing kasus: (a) mux 4:1, (b) encoder prioritas 4-ke-2, (c) dekoder 3 alamat register yang boleh idle jika tak ada yang cocok.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `randcase` yang hanya digunakan pada testbench acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah pragma pada Subbab 9.B dan menjadi standar penulisan FSM di Bab 7 &amp; 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `unique case` pada *one-hot* FSM tanpa cabang `default` lalu lupa bahwa pada siklus reset sebelum nilai stabil `state` bernilai `0000`, sehingga memicu banjir peringatan runtime di simulator (solusinya: gunakan `unique0` atau tambahkan `default`).</p>

  </details>

  <details>
  <summary><h3>D. Seleksi `case`, `case?` (VHDL-2008), dan Aturan Cakupan Lengkap di VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada pernyataan `case` di dalam proses VHDL serta fitur pencocokan *don't care* `case?` di VHDL-2008.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pernyataan `case` dan `case?` VHDL yang lengkap serta memahami aturan tipe ekspresi pemilih statik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat `case` VHDL: seluruh pilihan (`when`) harus merupakan ekspresi konstan statis yang saling lepas dan mencakup seluruh nilai tipe pemilih.</li>
    <li>Menggunakan rentang (`when 0 to 7 =>`) dan pilihan gabungan (`when "00" | "01" =>`) pada `case` VHDL.</li>
    <li>Fitur `case?` (*matching case*) pada VHDL-2008: mencocokkan nilai `'-'` (*don't care*) menggunakan fungsi `"?="` secara aman.</li>
    <li>Rujukan utama: Ashenden (2008), Bab 3 (§3.4) &amp; Bab 22; IEEE Std 1076-2019 (§10.9).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`case?` (*matching case statement*) adalah perluasan VHDL-2008 yang menggunakan operator pencocokan `"?="` sehingga bit `'-'` pada pola pilihan diperlakukan sebagai wildcard untuk pencocokan prioritas atau paralel tanpa masalah `casex` Verilog.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dengan `case` biasa yang menguji kesetaraan eksak `=` (di mana `'1' = '-'` bernilai `FALSE`), pada `case?` operator `'1' ?= '-'` dan `'0' ?= '-'` keduanya mengembalikan `'1'` (cocok).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah *priority encoder* 4-bit dalam VHDL-2008 ditulis ringkas dengan `case? req is when "1---" => code <= "11"; when "01--" => code <= "10"; when "001-" => code <= "01"; when others => code <= "00"; end case?;`. Bandingkan dengan `case` biasa yang tidak akan cocok jika `req` bernilai `'1'` dan `'0'` dibandingkan dengan `'-'`. Latihan: Tulis pernyataan `case` VHDL untuk sebuah pengurai instruksi 4-bit di mana nilai `0..3` memilih operasi A, `4..7` operasi B, dan sisanya `NOP`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `with-select` konkurensi di luar proses (telah dibahas di Bab 4.B).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan VHDL bagi `case`/`case ... inside` SystemVerilog pada Subbab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai simbol `'-'` di dalam pernyataan `case` biasa (tanpa tanda tanya `?`), sehingga cabang tidak pernah terpanggil saat simulasi karena `std_logic` `'1'` tidak sama dengan `'-'`.</p>

  </details>

  <details>
  <summary><h3>E. Perulangan Prosedural (`for`, `repeat`, `while`) dan Aturan Pembukaan Statis (*Loop Unrolling*)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan perbedaan perulangan prosedural di dalam `always`/`process` dengan `generate` struktural, serta syarat agar perulangan dapat disintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan perulangan `for` dengan batas statis di dalam blok kombinasional/sekuensial untuk operasi vektor paralel yang ringkas dan siap disintesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan perulangan `for` di dalam `always_comb`/`always_ff` (menguraikan operasi kombinasional/register secara paralel dalam 1 siklus) vs pemakaian di software (iterasi sekuensial).</li>
    <li>Syarat wajib sintesis: batas awal, batas akhir, dan langkah perulangan harus konstan pada waktu elaborasi (*statically determinable*).</li>
    <li>Mengapa `while`, `forever`, dan `repeat` (dengan jumlah dinamis) hanya sah di testbench, bukan RTL siap-sintesis.</li>
    <li>Deklarasi variabel loop lokal `for (int i = 0; i < N; i++)` di SystemVerilog untuk mencegah konflik variabel indeks antar-blok.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 7 (§7.5); Chu (2008), Bab 3; Ashenden (2008), Bab 3 (§3.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop unrolling oleh alat sintesis adalah proses membentangkan seluruh $N$ iterasi perulangan `for` berbatas konstan di dalam satu blok prosedural menjadi $N$ salinan logika perangkat keras paralel yang dievaluasi dalam satu siklus yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perulangan `for (int i = 0; i < N; i++)` di dalam `always_comb` yang melakukan `parity ^= data[i];`, alat sintesis membentangkannya menjadi pohon gerbang XOR $(N-1)$ buah dengan kedalaman logika $O(\log_2 N)$, bukan penghitung iterasi berdurasi $N$ siklus clock.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membalik urutan bit vektor 32-bit `din` menjadi `dout`: `always_comb begin for (int i = 0; i < 32; i++) dout[i] = din[31 - i]; end`. Di VHDL: `process(all) begin for i in 0 to 31 loop dout(i) <= din(31 - i); end loop; end process;`. Hasil sintesisnya adalah 0 gerbang—hanya pengkabelan silang! Latihan: Tulis fungsi *leading-zero counter* atau pencari posisi bit `'1'` paling kiri pada vektor 8-bit memakai perulangan `for` di dalam `always_comb` dan jelaskan struktur gerbang prioritas yang terbentuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `foreach` pada *dynamic array* dan *queue* untuk testbench (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penggunaan `for-generate` (Bab 4.E) dengan menunjukkan kapan `for` prosedural lebih tepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu variabel indeks global `integer i;` untuk dua blok `always` terpisah di Verilog-2001, yang menyebabkan *race condition* pada variabel `i` saat simulasi.</p>

  </details>

  <details>
  <summary><h3>F. Pencabangan Awal (`return`, `break`, `continue`) dan Pengendalian Aliran Prosedural di SystemVerilog</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas konstruksi pengendalian aliran modern SystemVerilog (`return`, `break`, `continue`) yang menyederhanakan fungsi dan perulangan tanpa perlu `disable` blok seperti Verilog klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis logika pencari prioritas dan pemrosesan paket di dalam `function` atau loop `for` secara bersih menggunakan `return`, `break`, dan `continue` serta memahami dukungan sintesisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan `break` (keluar dari loop) dan `continue` (lompat ke iterasi berikutnya) di SystemVerilog menggantikan blok bernama `disable blk_name;` Verilog-2001.</li>
    <li>Pernyataan `return expr;` di dalam `function` untuk keluar dini (*early exit*) saat kondisi ditemukan.</li>
    <li>Padanan VHDL: pernyataan `exit` (untuk `break`) dan `next` (untuk `continue`) di dalam `loop`, serta `return` di dalam `function`.</li>
    <li>Rujukan utama: Sutherland, Davidmann, &amp; Flake (2010), Bab 6; IEEE Std 1800-2023 (§12.7–§12.8); Ashenden (2008), Bab 3 (§3.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan lompatan terstruktur (`break`/`exit`, `continue`/`next`, `return`) adalah instruksi pengubah aliran eksekusi lokal di dalam loop atau subprogram yang menghentikan iterasi atau mengembalikan nilai fungsi lebih awal secara deterministik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika sebuah fungsi dengan loop `for (int i = 0; i < N; i++) if (req[i]) return i;` disintesis, keluar dini dengan `return`/`break` dipetakan oleh alat sintesis menjadi jaringan mux berprioritas (*priority mux chain*) yang berhenti memilih indeks setelah bit `req[i]` pertama yang bernilai `1` ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pencari bit `'1'` terendah (*find-first-set*) 8-bit dalam SystemVerilog: `function automatic logic [2:0] ffs8(input logic [7:0] v); for (int i = 0; i < 8; i++) begin if (v[i]) return i[2:0]; end return 3'd0; endfunction`. Di VHDL: `for i in 0 to 7 loop if v(i) = '1' then idx := to_unsigned(i, 3); exit; end if; end loop;`. Latihan: Tulis ulang fungsi `ffs8` di atas memakai `break` dan variabel hasil tanpa `return` di dalam loop, lalu verifikasi kesesuaian hasilnya untuk `v = 8'b0010_1000`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `fork-join` dan `disable fork` untuk pengendalian utas paralel testbench (dibahas di Bab 13–14).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan menyempurnakan pola perulangan dari Subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `disable block_name;` di Verilog-2001 di dalam blok yang dipanggil berulang kali secara paralel, karena `disable` mematikan seluruh instansi blok tersebut termasuk utas pemanggil lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tipe Data Terstruktur dan Paket: `enum`, `struct`, `union`, `package` vs `record` dan `package` VHDL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada abstraksi data tingkat tinggi yang dapat disintesis—yaitu tipe enumerasi, tipe gabungan rekaman/struktur, dan pengelompokan definisi bersama dalam `package`.</p>

  <details>
  <summary><h3>A. Tipe Enumerasi (`enum` SystemVerilog vs `type state_t is (...)` VHDL)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan tipe enumerasi berketikan kuat untuk merepresentasikan state FSM, opcode, dan mode operasi secara aman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan `typedef enum` dengan pengkodean eksplisit di SystemVerilog serta tipe enumerasi dan atribut `'pos`/`'val` di VHDL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan `enum` atas `` `define `` dan `localparam`: pemeriksaan tipe kuat (mencegah penugasan angka mentah tanpa cast) dan tampilan nama simbolik di penampil gelombang.</li>
    <li>Penetapan tipe dasar dan pengkodean eksplisit di SV: `typedef enum logic [2:0] {IDLE = 3'b001, RUN = 3'b010, ERR = 3'b100} state_t;` (cocok untuk one-hot).</li>
    <li>Metode bawaan `enum` di SV (`.first()`, `.next()`, `.name()`) untuk testbench dan logging.</li>
    <li>Deklarasi enumerasi VHDL `type state_t is (IDLE, RUN, ERR);` beserta atribut penyandian sintesis (`attribute enum_encoding`).</li>
    <li>Rujukan utama: Sutherland (2017), Bab 2 (§2.7) &amp; Bab 8; Ashenden (2008), Bab 3 (§3.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe enumerasi (`enum`) adalah tipe data pengguna yang membatasi himpunan nilai sah suatu variabel hanya pada daftar konstanta simbolik yang dideklarasikan secara eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `enum` SystemVerilog memuat $M$ label tanpa penetapan tipe dasar, tipe bawaannya adalah `int` (32-bit 2-state!). Untuk RTL siap-sintesis 4-state, wajib menentukan tipe dasar selebar $W \ge \lceil \log_2 M \rceil$ bit secara eksplisit, misalnya `enum logic [W-1:0]`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang perancang menulis `typedef enum {S0, S1, S2, S3} st_t;`, maka `st_t` memakai `int` 32-bit dan tidak bisa mendeteksi `X`! Sebaliknya, `typedef enum logic [1:0] {S0=2'b00, S1=2'b01, S2=2'b11, S3=2'b10} gray_st_t;` hanya memakai 2 flip-flop 4-state dengan urutan Gray code yang tepat. Pada VHDL, `type gray_st_t is (S0, S1, S2, S3);` otomatis disintesis dengan lebar minimum $\lceil \log_2 4 \rceil = 2$ bit oleh alat sintesis. Latihan: Deklarasikan tipe `enum` 4-state *one-hot* untuk 5 keadaan dalam SystemVerilog dan tampilkan namanya saat transisi memakai `.name()`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori optimasi pengkodean FSM (telah dibahas di Buku 03, Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan tipe state yang bersih untuk pola FSM pada Bab 7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menugaskan konstanta integer langsung ke variabel `enum` SystemVerilog (`state = 2'b01;`), yang ditolak kompilator karena melanggar *strong typing* `enum` (wajib memakai label atau `state_t'(2'b01)`).</p>

  </details>

  <details>
  <summary><h3>B. Struktur Data Gabungan: `struct packed`/`unpacked` SystemVerilog vs `record` VHDL</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara mengelompokkan beberapa sinyal terkait menjadi satu bundel bus logis menggunakan `struct` dan `record`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan `struct packed` dan `struct unpacked` SystemVerilog serta menulis `record` VHDL (termasuk *view* VHDL-2019) untuk menyederhanakan daftar port.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`typedef struct packed { logic valid; logic [7:0] addr; logic [31:0] data; } bus_pkt_t;` (seluruh field tersusun menjadi satu vektor bit kontigu!).</li>
    <li>`struct unpacked` (bawaan tanpa kata kunci `packed`): cocok untuk data campuran bertipe `string`/dinamis di testbench, tidak dapat langsung diiris sebagai vektor.</li>
    <li>Tipe `record` di VHDL sebagai padanan gabungan sinyal heterogen serta pengelompokan sinyal searah pada port.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 2 (§2.8); Ashenden (2008), Bab 4 (§4.2); IEEE Std 1800-2023 (§7.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`struct packed` adalah tipe struktur SystemVerilog yang seluruh anggotanya bertipe *integral/packed* dan dirangkai menjadi satu vektor bit tunggal yang dapat dilewatkan langsung antar-port, disambung ke bus, atau disimpan di FIFO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar bit total sebuah `struct packed` adalah jumlah lebar bit seluruh field-nya: $W_{\text{total}} = \sum_{i=1}^k W_i$. Field pertama yang dideklarasikan menempati bit paling signifikan (MSB), sehingga `pkt[W_total-1 -: W_1]` identik dengan `pkt.field1`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah paket AXI-Stream sederhana `typedef struct packed { logic tlast; logic [3:0] tkeep; logic [31:0] tdata; } axis_t;` memiliki total lebar $1 + 4 + 32 = 37$ bit. Untuk menaruhnya ke dalam FIFO selebar `DATA_W = $bits(axis_t)`, perancang cukup mendeklarasikan port `input axis_t s_axis` dan mengakses `s_axis.tlast` tanpa menghitung indeks irisan manual! Di VHDL: `type axis_t is record tlast : std_logic; tkeep : std_logic_vector(3 downto 0); tdata : std_logic_vector(31 downto 0); end record;`. Latihan: Hitung lebar `$bits(pkt_t)` dan rentang bit field kedua untuk `struct packed { logic [3:0] opcode; logic [11:0] imm; logic [15:0] src; }`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `modport` untuk bundling sinyal dua arah (`in` dan `out` sekaligus — dibahas di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan parameterisasi lebar data port di Bab 3–4 dan menjadi elemen transaksi di Bab 14–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendeklarasikan `struct` tanpa kata kunci `packed` lalu mencoba menggunakannya pada penugasan vektor atau operator `$bits` di RTL yang membutuhkan susunan bit kontigu.</p>

  </details>

  <details>
  <summary><h3>C. `union` (Packed dan Tagged) SystemVerilog untuk Interpretasi Multi-Format Data</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah penggunaan `union packed` dan `union soft` (IEEE 1800-2023) untuk memandang register yang sama dari dua format field berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `union packed` untuk mendekode format instruksi RISC-V/paket jaringan tanpa menulis ribuan ekspresi irisan bit manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`union packed`: seluruh anggota berbagi ruang penyimpanan bit yang sama; pada IEEE 1800-2017 seluruh anggota wajib memiliki lebar bit persis sama (`$bits` identik).</li>
    <li>Perluasan IEEE 1800-2023: `union soft packed` mengizinkan anggota dengan lebar bit berbeda tanpa galat kompilasi.</li>
    <li>Konsep *tagged union* untuk keamanan tipe di testbench/model referensi.</li>
    <li>Rujukan utama: Sutherland, Davidmann, &amp; Flake (2010), Bab 5; IEEE Std 1800-2023 (§7.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`union packed` adalah tipe gabungan di mana dua atau lebih definisi field/struktur memetakan ke rangkaian bit fisik yang sama persis, sehingga penulisan ke satu anggota langsung terbaca melalui format anggota lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `union packed { A_t a; B_t b; }` menurut IEEE 1800-2017, wajib dipenuhi $\text{width}(A_t) = \text{width}(B_t)$, dan penggunaan perangkat keras fisiknya tetap $1 \times \text{width}(A_t)$ bit (bukan penjumlahan lebarnya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah instruksi 32-bit dapat berupa format R-type atau I-type. Dengan `typedef union packed { r_type_t r; i_type_t i; logic [31:0] raw; } instr_u;` (ketiganya tepat 32-bit), penugasan `instr.raw = imem_rdata;` membuat dekoder dapat langsung membaca `instr.r.rs1` maupun `instr.i.imm12` secara serentak tanpa logika mux tambahan! Latihan: Rancang `union packed` 16-bit yang dapat dibaca sebagai 16-bit penuh (`raw`) maupun sebagai dua byte (`hi_byte`, `lo_byte`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `union` tak bertipe di bahasa C/DPI (dibahas di Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi `struct packed` pada Subbab 10.B untuk pemodelan format paket dan instruksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat anggota `union packed` dengan panjang bit tidak sama pada proyek yang memakai standar IEEE 1800-2017 (misal 16-bit dan 8-bit) tanpa menambahkan `padding` atau memakai mode `soft` IEEE 1800-2023.</p>

  </details>

  <details>
  <summary><h3>D. Pengelompokan Konstanta, Tipe, dan Fungsi Bersama dengan `package` (SystemVerilog &amp; VHDL)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan arsitektur manajemen kode bersama menggunakan `package` sebagai pengganti `` `include `` global.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengorganisasikan parameter proyek, tipe `enum`/`struct`/`record`, dan fungsi utilitas ke dalam `package` serta mengimpornya dengan bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa `package` jauh lebih aman dibanding `` `include "defs.vh" ``: mencegah polusi ruang nama global (`$unit`) dan mendukung kompilasi terpisah.</li>
    <li>Sintaksis `package my_pkg; ... endpackage` dan pengimporan `import my_pkg::*;` (atau selektif `import my_pkg::state_t;`) di SystemVerilog termasuk di header daftar port modul.</li>
    <li>Pemisahan `package` (deklarasi antarmuka) dan `package body` (implementasi subprogram) pada VHDL (`use work.my_pkg.all;`).</li>
    <li>Rujukan utama: Sutherland (2017), Bab 3 (§3.6); Ashenden (2008), Bab 10 (§10.1–§10.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`package` adalah unit desain mandiri pada SystemVerilog dan VHDL yang membungkus deklarasi tipe, konstanta, parameter, dan subprogram agar dapat dibagikan secara terkontrol ke berbagai modul/entitas tanpa duplikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada SystemVerilog, jika modul memakai tipe `pkg::pkt_t` di daftar port ANSI-nya, pernyataan `import pkg::*;` wajib ditulis **sebelum** daftar port di header modul (`module dut import pkg::*; #(parameter ...) (input pkg::pkt_t din, ...);`) atau memakai pengenal berkualifikasi `pkg::pkt_t`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di `soc_pkg.sv` didefinisikan `localparam int XLEN = 32; typedef enum logic [1:0] {OKAY=0, EXOKAY=1, SLVERR=2, DECERR=3} resp_t;`. Modul master mengimpor `module axi_master import soc_pkg::*; (output resp_t resp, ...);`. Di VHDL, `package soc_pkg is constant XLEN : positive := 32; type resp_t is (OKAY, EXOKAY, SLVERR, DECERR); end package;`. Latihan: Refaktor dua berkas modul SystemVerilog yang berbagi `` `define DATA_W 32 `` dan tipe `op_t` ke dalam satu berkas `alu_pkg.sv` yang diimpor pada header port kedua modul.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `uvm_pkg` dan hierarki kelas OOP testbench (dibahas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi wadah penyimpanan bagi tipe-tipe `enum`, `struct`, dan `union` dari Subbab 10.A–10.C serta fungsi dari Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `import my_pkg::*;` di dalam badan modul (setelah tanda `);` daftar port), sehingga kompilator gagal mengenali tipe `my_pkg` yang sudah digunakan pada deklarasi port modul tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Definisi Tipe Alias (`typedef`), Subtipe (`subtype` VHDL), dan Atribut Tipe (`$bits`, `'range`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan teknik abstraksi ukuran dan batasan rentang tipe agar kode RTL mudah diadaptasi saat lebar bus berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kode generik menggunakan `typedef` dan `$bits()` di SystemVerilog serta `subtype` dan atribut `'range`/`'high`/`'low` di VHDL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`typedef` di SystemVerilog untuk menyingkat tipe vektor kompleks dan menyediakan abstraksi tipe berparameter.</li>
    <li>Operator `$bits(expr_or_type)` di SystemVerilog untuk memperoleh lebar total bit secara otomatis pada elaborasi (aman untuk `struct`/`enum`/`vector`).</li>
    <li>`subtype` di VHDL untuk membatasi rentang tipe dasar (misalnya `subtype byte_t is std_logic_vector(7 downto 0);` atau `subtype nibble_int is integer range 0 to 15;`).</li>
    <li>Penggunaan atribut VHDL (`x'range`, `x'reverse_range`, `x'length`, `x'left`, `x'right`) agar fungsi dan proses bekerja untuk sembarang rentang vektor.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 2; Ashenden (2008), Bab 4 (§4.1) &amp; Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atribut tipe dan `subtype` adalah mekanisme introspeksi ukuran statik pada waktu elaborasi yang memisahkan definisi rentang sinyal dari logika pemrosesannya sehingga kode tetap berlaku saat dimensi bus diubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sinyal vektor `s` dengan arah indeks apa pun (`7 downto 0` maupun `0 to 7`), atribut `s'length` selalu bernilai $8$, sedangkan `s'range` secara otomatis mengembang menjadi rentang eksak `s'left` hingga `s'right` di dalam `for i in s'range loop`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fungsi pembersih bus VHDL `zero_vec(s)`, menuliskan `variable res : std_logic_vector(s'range) := (others => '0');` menjamin fungsi bekerja baik untuk sinyal `(7 downto 0)` maupun `(15 downto 8)` maupun `(0 to 3)` tanpa galat batas indeks! Pada SystemVerilog, `logic [$bits(my_struct_t)-1:0] raw_bus;` otomatis menyesuaikan lebar bila ada field baru ditambahkan ke `my_struct_t`. Latihan: Tulis fungsi VHDL generik yang menerima `std_logic_vector` berindeks sembarang (`to` atau `downto`) dan mengembalikan paritas XOR seluruh bitnya memakai atribut `'range`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `class` dan `type` generik OOP (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan melengkapi perangkat tipe data terstruktur untuk dipakai pada antarmuka Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis indeks keras `7 downto 0` di dalam fungsi atau proses yang menerima sinyal `unconstrained std_logic_vector` (yang bisa saja dikirim oleh pemanggil sebagai `15 downto 8`), memicu *range mismatch* saat elaborasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Antarmuka (`interface` &amp; `modport` SystemVerilog) serta Pemodelan Memori dan File I/O dalam HDL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada enkapsulasi saluran komunikasi antar-modul menggunakan SystemVerilog `interface`/`modport`, konsep `view` VHDL-2019, serta idiom HDL untuk inferensi memori RAM/ROM dan pembacaan berkas inisialisasi.</p>

  <details>
  <summary><h3>A. Bundling Sinyal dengan SystemVerilog `interface` dan Akses Terkontrol lewat `modport`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah cara mengganti puluhan port kabel manual dengan satu objek `interface` serta pembatasan arah sinyal lewat `modport`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang `interface` SystemVerilog berparameter dengan deklarasi `modport` terpisah untuk sisi pengirim (*master/initiator*) dan penerima (*slave/target*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi `interface axi_stream_if #(parameter int W = 32) (input logic aclk, aresetn); ... endinterface`.</li>
    <li>Peran `modport`: menetapkan arah `input`/`output` yang berbeda untuk sudut pandang modul `master` vs `slave` vs `monitor`.</li>
    <li>Keunggulan pemeliharaan: menambah satu sinyal protokol (misal `tuser`) cukup di dalam `interface`, tanpa mengubah header modul yang tidak memakainya.</li>
    <li>Padanan VHDL-2019: fitur *interface* dan `view` pada `record` untuk menentukan arah port elemen record.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 9 (§9.1–§9.3); Sutherland, Davidmann, &amp; Flake (2010), Bab 10; IEEE Std 1076-2019 (§6.5.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`modport` (*module port*) adalah deklarasi sub-antarmuka di dalam `interface` SystemVerilog yang membatasi arah akses (`input`, `output`, `inout`) setiap sinyal antarmuka berdasarkan peran modul yang terhubung dengannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah bus memiliki $S$ sinyal terarah dan menghubungkan $M$ modul berantai, deklarasi port tradisional memerlukan penulisan ulang $2 \times S \times M$ baris deklarasi port+koneksi; dengan `interface`, deklarasi berkurang menjadi $S$ baris di definisi `interface` + $M$ baris koneksi `bus_if.master` / `bus_if.slave`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada `interface valid_ready_if #(parameter int W=8) (input logic clk); logic valid, ready; logic [W-1:0] data; modport tx (input clk, ready, output valid, data); modport rx (input clk, valid, data, output ready); endinterface`. Modul pengirim cukup mendeklarasikan port `valid_ready_if.tx m_axis`, dan jika kelak `ready` terbalik arah oleh kesalahan ketik di modul pengirim, kompilator langsung menolaknya karena `ready` bertipe `input` pada `modport tx`. Latihan: Tambahkan `modport mon` (seluruh sinyal bertipe `input`) ke `valid_ready_if` untuk modul pemantau pasif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `clocking block` di dalam `interface` (dibahas di Bab 13) maupun `virtual interface` OOP (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan koneksi port Bab 3 dan struktur data Bab 10 untuk bus dua-arah kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan `interface` tanpa menyebut `modport` (`valid_ready_if m_axis`) pada modul RTL siap-sintesis, yang membuat arah port menjadi ambigu bagi beberapa alat sintesis dan menghilangkan proteksi penggerak.</p>

  </details>

  <details>
  <summary><h3>B. Metode/Tugas di dalam `interface` (`task`/`function`) dan Parameterisasi Antarmuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas penempatan subprogram protokol (*Bus Functional Model*) serta fungsi pembantu di dalam badan `interface`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menanamkan `function` siap-sintesis maupun `task` transaksional testbench di dalam `interface` dan mengaksesnya melalui `modport import`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan `function` kombinasional di dalam `interface` (dapat diekspor ke modul lewat `modport` dengan `import func_name`).</li>
    <li>Menempatkan `task` berwaktu (misalnya `send_beat(input logic [31:0] d)`) di dalam `interface` untuk dipakai oleh testbench.</li>
    <li>Mengakses parameter antarmuka di dalam modul terhubung melalui ekspresi `bus_if.W` atau tipe bertipe `typedef` di dalam `interface`.</li>
    <li>Rujukan utama: Sutherland, Davidmann, &amp; Flake (2010), Bab 10 (§10.4–§10.5); IEEE Std 1800-2023 (§25.5–§25.7).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modport `import` adalah klausa di dalam deklarasi `modport` yang memberikan hak akses kepada modul terhubung untuk memanggil `function` atau `task` yang didefinisikan di dalam `interface`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan sintesis: hanya `function` kombinasional murni (nol waktu simulasi, tanpa kontrol peristiwa `@`) yang diekspor lewat `modport import` yang boleh dipanggil oleh kode RTL siap-sintesis; `task` berwaktu di `interface` hanya sah dipanggil dari testbench.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam `valid_ready_if`, dapat ditambahkan `task automatic push_data(input logic [W-1:0] d); valid <= 1'b1; data <= d; @(posedge clk); while (!ready) @(posedge clk); valid <= 1'b0; endtask`. Testbench cukup memanggil `vif.push_data(8'hA5);` tanpa mengulang loop jabat-tangan di setiap kasus uji! Latihan: Tulis `function automatic logic is_handshake();` di dalam `valid_ready_if` yang mengembalikan `valid &amp; ready` dan ekspor ke `modport mon`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas driver UVM (dibahas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 11.A dengan abstraksi transaksi testbench pada Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil `task` berwaktu milik `interface` dari dalam kode RTL siap-sintesis, yang langsung ditolak oleh alat sintesis.</p>

  </details>

  <details>
  <summary><h3>C. Idiom HDL untuk Inferensi Memori: Single-Port &amp; Dual-Port RAM serta ROM</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada pola penulisan larik memori HDL agar alat sintesis memetakannya ke blok RAM keras (*Block RAM/SRAM*) alih-alih ribuan flip-flop.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis template RTL untuk *Single-Port RAM* (read-first vs write-first), *Simple Dual-Port RAM*, dan *ROM* sinkron dalam SystemVerilog dan VHDL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi larik memori: `logic [DATA_W-1:0] mem [0:DEPTH-1];` di SV dan `type mem_t is array (0 to DEPTH-1) of std_logic_vector(DATA_W-1 downto 0);` di VHDL.</li>
    <li>Mengapa pembacaan sinkron (`always_ff @(posedge clk) rdata <= mem[raddr];`) wajib dipakai untuk inferensi Block RAM, sedangkan pembacaan asinkron (`assign rdata = mem[raddr];`) memaksa LUTRAM/flip-flop.</li>
    <li>Mengapa array memori TIDAK boleh di-reset dengan loop `for` saat `if (!rst_n)` (mencegah inferensi Block RAM dan meledakkan jumlah flip-flop).</li>
    <li>Perbedaan idiom *write-first* (read-through) vs *read-first* (old-data) pada konflik alamat baca-tulis bersamaan.</li>
    <li>Rujukan utama: Chu (2008), Bab 11–12; Sutherland (2017), Bab 4 (§4.2) &amp; Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inferensi memori sinkron adalah pengenalan pola akses larik oleh alat sintesis di dalam blok `always_ff`/`process(clk)` tanpa reset global untuk dipetakan langsung ke makro SRAM/BRAM fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika larik berkapasitas $D = 4096$ kata selebar $W = 32$ bit ditulis dengan reset asinkron `for (int i=0; i<4096; i++) mem[i] <= 0;`, maka alat sintesis terpaksa membangun $4096 \times 32 = 131.072$ buah flip-flop + mux alih-alih 4 buah blok BRAM 36Kb.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Template *Simple Dual-Port RAM* (read-first) siap-BRAM dalam SystemVerilog: `always_ff @(posedge clk) begin if (we) mem[waddr] <= wdata; rdata <= mem[raddr]; end`. Jika `waddr == raddr` dan `we == 1`, karena keduanya non-blocking `<=`, `rdata` mendapat nilai **lama** `mem[raddr]` (*read-first*). Untuk mode *write-first* di VHDL, alamat atau data baru diteruskan lewat sinyal/variabel bypass. Latihan: Tulis template *Simple Dual-Port RAM* 256 x 16-bit dalam VHDL menggunakan `type ram_t is array` dan jelaskan mengapa port baca tidak boleh berada di luar `rising_edge(clk)` jika targetnya BRAM.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur fisik sel 6T-SRAM maupun penempatan BRAM FPGA spesifik vendor (Buku 02 &amp; Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar implementasi buffer FIFO dan memori instruksi/data pada sistem HDL.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan `if (!rst_n) for (i=0; i<DEPTH; i++) mem[i] <= '0';` pada modul RAM dengan niat membersihkan memori saat reset, sehingga sintesis berjalan berjam-jam dan memakan 100% resource register.</p>

  </details>

  <details>
  <summary><h3>D. Inisialisasi Memori dan Pembacaan Berkas Eksternal (`$readmemh`/`$readmemb` vs `std.textio`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara memuat tabel lookup (ROM) atau bobot memori dari berkas teks `.hex`/`.bin` dalam Verilog/SV dan VHDL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `$readmemh`/`$readmemb` di Verilog/SV dan fungsi pembacaan berkas `std.textio` (*impure function*) di VHDL untuk menginisialisasi memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaksis `$readmemh("rom.hex", mem, start_addr, end_addr);` dan `$readmemb("rom.bin", mem);` di dalam blok `initial`.</li>
    <li>Format berkas `.hex` (mendukung komentar `//` dan penanda alamat `@0A`) serta keharusan jumlah kata sesuai kapasitas larik.</li>
    <li>Inisialisasi ROM VHDL saat elaborasi menggunakan `impure function` yang membaca baris melalui `std.textio` (`readline`, `hread`) dan mengembalikan `constant rom_t`.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§21.4); Ashenden (2008), Bab 17 (§17.1–§17.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$readmemh` adalah tugas sistem IEEE 1364/1800 yang memparsing berkas teks berisi angka heksadesimal untuk mengisi elemen-elemen *unpacked array* memori pada waktu nol ($t = 0$) maupun selama simulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika larik `logic [15:0] rom [0:255]` diisi menggunakan `$readmemh("fw.hex", rom);`, maka berkas `fw.hex` idealnya memuat tepat $256$ kata heksadesimal masing-masing $\le 16$ bit (4 digit hex); apabila jumlah baris kurang dari 256 tanpa penanda alamat, elemen sisa tetap bernilai `X` di simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menginisialisasi tabel sinus 64 entri 12-bit: `initial begin $readmemh("sin_lut.hex", rom_mem); end`. Di VHDL, fungsi `impure function init_rom(file_name : string) return rom_t` membuka berkas dengan `file f : text open read_mode is file_name;`, membaca tiap baris memakai `hread(line_buf, tmp_slv)`, lalu menugaskan `constant ROM : rom_t := init_rom("sin_lut.hex");`. Latihan: Tulis tiga baris pertama berkas `.hex` menggunakan penanda alamat `@10` untuk mengisi alamat 16–18 pada memori 8-bit, serta jelaskan nilai alamat 0–15 jika tidak diisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `$fopen`/`$fwrite` untuk logging hasil testbench (dibahas di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi template memori Subbab 11.C dengan mekanisme pengisian data awal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `$readmemh` langsung di dalam `always_ff` alih-alih `initial`, atau menaruh spasi/karakter `0x` di dalam berkas `.hex` (`0xFF` tidak valid pada `$readmemh`; harus ditulis `FF`).</p>

  </details>

  <details>
  <summary><h3>E. Atribut Sintesis Standar dan Penjagaan Jala terhadap Optimasi (`(* keep *)`, `(* dont_touch *)`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan sintaksis atribut resmi IEEE untuk memberi petunjuk kepada alat sintesis tanpa merusak portabilitas kode simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan atribut HDL resmi (`(* ... *)` di Verilog/SV dan `attribute` di VHDL) untuk mengendalikan pengkodean RAM/ROM atau menjaga register sinkronisator dari penyatuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaksis atribut Verilog-2001/SV: `(* attr_name = "value" *)` (resmi IEEE 1364-2001/1800, menggantikan komentar pragma `// synopsys ...`).</li>
    <li>Sintaksis atribut VHDL: `attribute attr_name : string; attribute attr_name of sig_name : signal is "value";`.</li>
    <li>Penerapan penting: `ASYNC_REG` / `dont_touch` pada flip-flop sinkronisator CDC serta `ram_style` (`block` vs `distributed`) pada memori.</li>
    <li>Rujukan utama: IEEE Std 1364-2005 (§3.8); IEEE Std 1800-2023 (§5.12); Ashenden (2008), Bab 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atribut HDL (`attribute`) adalah metadata terstruktur yang melekat langsung pada objek deklarasi (sinyal, modul, register) dan diabaikan oleh simulator fungsional sambil dibaca secara resmi oleh alat sintesis maupun implementasi fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dengan komentar pragma yang bersifat teks mentah, atribut `(* ASYNC_REG = "TRUE" *) logic [1:0] sync_ff;` terikat ke pengenal `sync_ff` di dalam pohon sintaksis abstrak (AST) kompilator sehingga tidak mudah terlepas saat kode diformat ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memastikan dua flip-flop sinkronisator CDC tidak digabung menjadi shift-register SRL16 pada FPGA atau dioptimasi ulang: di SystemVerilog ditulis `(* ASYNC_REG = "TRUE" *) logic sync_s1, sync_s2;`; di VHDL ditulis `attribute ASYNC_REG : string; attribute ASYNC_REG of sync_s1, sync_s2 : signal is "TRUE";`. Latihan: Tuliskan deklarasi memori 1024 x 8-bit dengan atribut `ram_style = "block"` dalam SystemVerilog dan VHDL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas berkas batasan waktu SDC/XDC eksternal (Buku 06 &amp; Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan menjembatani deskripsi RTL memori/register ke tahap sintesis pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan atribut `(* ... *)` setelah titik koma (`;`) alih-alih tepat sebelum deklarasi sinyal atau blok yang dituju, sehingga atribut menempel pada pernyataan berikutnya atau memicu galat sintaksis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Gaya Penyandian HDL Siap-Sintesis (*Synthesizable Subset*) dan Konstruksi Non-Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemisahan tegas antara subset HDL yang dapat dipetakan ke perangkat keras oleh alat sintesis dan konstruksi bahasa yang hanya berlaku untuk pemodelan atau simulasi.</p>

  <details>
  <summary><h3>A. Peta Konstruksi Siap-Sintesis vs Konstruksi Khusus Simulasi (Verilog/SV dan VHDL)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menginventarisasi daftar konstruksi bahasa yang sah untuk RTL produksi versus konstruksi yang hanya untuk testbench.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit berkas RTL dan mengidentifikasi konstruksi non-sintesis seperti `initial`, `#delay`, `wait for`, `real`, atau pembagian non-konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi non-sintesis di Verilog/SV: blok `initial` (kecuali inisialisasi FPGA BRAM/register tertentu), kontrol tunda `#`, `wait`, `fork-join`, `while` tak terbatas, tipe `real`/`string`/`class`, serta `===`/`!==`.</li>
    <li>Konstruksi non-sintesis di VHDL: klausa `after`, `wait for`, `assert`/`report`, berkas `textio` runtime, tipe `real` non-konstan, dan alokasi pointer `access`.</li>
    <li>Konstruksi siap-sintesis penuh: `assign`, `always_comb`, `always_ff`, `process(clk)`, `process(all)`, `case`, `if`, `for` berbatas konstan, `generate`, `enum`, `struct packed`.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 1 &amp; Lampiran; Palnitkar (2003), Bab 14; Chu (2008), Bab 3–4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Synthesizable HDL subset adalah himpunan bagian dari standar bahasa Verilog/SystemVerilog atau VHDL yang memiliki pemetaan deterministik ke elemen gerbang kombinasional, flip-flop, latch, atau blok memori pada netlist ASIC/FPGA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah modul RTL memuat ekspresi pembagian `q = a / b;` di mana `b` bukan pangkat dua konstan ($b \neq 2^k$), alat sintesis FPGA/ASIC akan gagal atau menghasilkan puluhan tingkat logika kombinasional berlatensi 1 siklus yang merusak frekuensi maksimum ($f_{\max} \propto 1 / W_{\text{bit}}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti `assign div8 = x / 8;` dengan `assign div8 = x >> 3;` atau `assign mod8 = x % 8;` dengan `assign mod8 = x[2:0];` menjaga kode tetap ringan disintesis. Sebaliknya, menulis `always @(posedge clk) q <= #2 d;` mengabaikan `#2` saat sintesis ASIC (yang berarti simulasi RTL berbeda 2 ns dengan netlist!). Latihan: Periksa 6 potongan pernyataan HDL campuran berikut dan tandai mana yang *synthesizable* ASIC, mana yang hanya FPGA-specific (`initial reg = 0;`), dan mana yang murni *simulation-only* (`#10`, `===`, `real`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemetaan gerbang *technology mapping* internal alat sintesis (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar periksa utama sebelum menulis modul RTL produksi atau menjalankan *linter* di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai operator `===` di dalam blok `if` RTL untuk mengecek apakah sinyal tidak bernilai `X`—alat sintesis mengabaikan atau menolak `===` karena `X`/`Z` bukan nilai tegangan logika di gerbang fisik.</p>

  </details>

  <details>
  <summary><h3>B. Inisialisasi Variabel Deklarasi (`logic x = 0;`) vs Reset Eksplisit pada ASIC dan FPGA</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan perbedaan kritis perilaku inisialisasi inline antara simulator, target FPGA (yang mendukung bitstream init), dan target ASIC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan inisialisasi inline boleh dipakai dan mengapa target ASIC mewajibkan reset eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku `logic q = 1'b0;` di Verilog/SV: dieksekusi di wilayah `initial` pada $t = 0$ sebelum `always` berjalan!</li>
    <li>Bahaya tersembunyi di simulasi RTL ASIC: inisialisasi `logic q = 1'b0;` menyembunyikan bug flip-flop yang lupa di-reset saat simulasi, padahal di silikon ASIC flip-flop menyala acak!</li>
    <li>Aturan FPGA vs ASIC: bitstream FPGA mampu memuat nilai awal `INIT` ke flip-flop dan BRAM, sedangkan standard-cell ASIC tidak memiliki nilai awal tanpa pin reset fisik.</li>
    <li>Rujukan utama: Cummings, Mills, &amp; Golson (2003), §2; Sutherland (2017), Bab 6 (§6.3.4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variable declaration initialization adalah pemberian nilai awal langsung pada baris deklarasi sinyal (`logic sig = 0;` atau `signal sig : std_logic := '0';`) yang berlaku pada waktu $t = 0$ di simulator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada desain target ASIC, probabilitas sebuah register $W$-bit tanpa reset aktif menyala pada keadaan awal yang diinginkan adalah $1 / 2^W$; untuk $W = 32$, peluang gagal acak saat *power-on* adalah $1 - 2^{-32} \approx 99{,}99999998\%$, meskipun simulasi dengan `logic [31:0] r = 0;` selalu tampak sukses 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang perancang menulis `logic [3:0] state = 4'd0;` lalu lupa memasukkan `state <= IDLE;` di dalam cabang `if (!rst_n)`, simulasi RTL tetap berjalan mulus dari `0` dan lolos seluruh tes! Namun ketika masuk *gate-level simulation* dengan inisialisasi `X` pada seluruh flip-flop ASIC, `state` tetap `X` selamanya. Oleh karena itu, standar RTL lintas-platform melarang inisialisasi deklarasi pada register datapath/kendali dan mewajibkan nilai `X` pada $t = 0$ sebelum pulsa reset diterapkan. Latihan: Jelaskan perbedaan perilaku simulasi antara `logic a = 0;` dan `always_ff @(posedge clk) if (!rst_n) a <= 0;` ketika pulsa reset diberikan ulang di tengah simulasi pada $t = 500\text{ ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian *Power-On Reset* (POR) analog (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi template reset pada Bab 7.B dari sudut pandang verifikasi pra-sintesis vs pasca-sintesis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai default deklarasi `:= '0'` pada semua sinyal VHDL untuk menghindari tanda `'U'` di awal simulasi alih-alih membangun urutan reset yang benar di testbench.</p>

  </details>

  <details>
  <summary><h3>C. Penghindaran *Pre-Synthesis vs Post-Synthesis Simulation Mismatch*</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum seluruh sumber ketidakcocokan antara hasil simulasi kode RTL dan hasil simulasi netlist gerbang hasil sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan mencegah 5 penyebab utama *simulation mismatch* antara RTL dan *gate-level netlist*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber 1: Daftar sensitivitas tidak lengkap pada `always @(...)` atau `process(...)` (diatasi dengan `always_comb`/`process(all)`).</li>
    <li>Sumber 2: Pragma sintesis `full_case`/`parallel_case` dan penggunaan `casex` (diatasi dengan `unique`/`priority`/`casez`).</li>
    <li>Sumber 3: Penugasan *blocking* pada `always_ff` atau tunda `#` di dalam blok RTL.</li>
    <li>Sumber 4: Nilai `X`-optimism pada `if (cond)` ketika sinyal belum di-reset (diatasi dengan pemeriksaan `X` dan reset bersih).</li>
    <li>Sumber 5: Logika `Z` internal (bus tristate di dalam chip yang diubah alat sintesis menjadi mux).</li>
    <li>Rujukan utama: Cummings (2000), §2–§4; Sutherland &amp; Mills (2006); Sutherland (2017), Bab 1 &amp; Bab 5–7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pre-synthesis vs post-synthesis mismatch adalah penyimpangan fungsional di mana simulator mengeluarkan pola keluaran berbeda antara berkas RTL asli dengan berkas *gate-level netlist* hasil sintesis meskipun diberi stimulus testbench yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $\mathcal{F}_{\text{RTL}}(I)$ adalah keluaran simulasi RTL dan $\mathcal{F}_{\text{GLS}}(I)$ adalah keluaran simulasi *gate-level*, kesetaraan fungsional mensyaratkan $\mathcal{F}_{\text{RTL}}(I) \equiv \mathcal{F}_{\text{GLS}}(I)$ pada setiap tepi clock stabil setelah fase reset selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah blok `always @(a) y = a &amp; b;` mensimulasikan `b` seolah di-latch, padahal alat sintesis membuat gerbang `AND(a, b)` murni. Ketika `a = 1` dan `b` berubah dari `0` ke `1`, simulasi RTL menunjukkan `y = 0`, sedangkan simulasi *gate-level* menunjukkan `y = 1`! Latihan: Analisis potongan kode `if (en) q <= d; else q <= 1'bz;` untuk bus internal modul dan jelaskan mengapa hasil sintesis ASIC mengubah `1'bz` secara berbeda dengan simulasi RTL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksesuaian waktu (*timing violation*) pasca-layout akibat *clock skew* (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pelajaran dari Bab 5, 6, 7, dan 9 menjadi kerangka pencegahan *mismatch*.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan simulasi *gate-level* atau *formal equivalence checking* (LEC) dengan asumsi bahwa kode RTL yang lulus *linting* pasti ekuivalen dengan netlist sintesis.</p>

  </details>

  <details>
  <summary><h3>D. Multi-Driver Detection, Bus Tristate I/O (`inout`), dan Penanganan Nilai `Z`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan satu-satunya tempat yang sah untuk nilai impedansi tinggi (`Z`), yaitu pin `inout` di batas terluar chip, beserta sintaksis pengendaliannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis modul penyangga dua arah (*bidirectional I/O buffer*) yang siap disintesis pada batas chip menggunakan `wire`/`inout` dan `std_logic`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan industri: nilai `'Z'` (*high-impedance*) hanya boleh digunakan pada port `inout` tingkat paling atas (*pad ring*), bukan di bus internal SoC (bus internal memakai multiplexer).</li>
    <li>Idiom SystemVerilog untuk pin I2C/GPIO `inout wire sda`: `assign sda = oe ? data_out : 1'bz; assign data_in = sda;`.</li>
    <li>Idiom VHDL untuk pin `inout std_logic`: `sda <= data_out when oe = '1' else 'Z'; data_in <= sda;`.</li>
    <li>Mengapa port `inout` di SystemVerilog wajib bertipe `wire`/`tri`, bukan `logic`.</li>
    <li>Rujukan utama: Chu (2008), Bab 3; Sutherland (2017), Bab 3 (§3.1); Ashenden (2008), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bidirectional I/O buffer adalah struktur antarmuka tiga-keadaan (*tristate*) pada pin fisik yang menggabungkan satu jalur keluaran ber-enable (`oe`) dan satu jalur masukan pembacaan pada satu kabel fisik `inout` yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pin open-drain seperti I2C (`sda`), penggerak hanya menarik ke `'0'` saat `drv_low = 1` dan melepas ke `'Z'` saat `drv_low = 0`: `assign sda = drv_low ? 1'b0 : 1'bz;`. Pada testbench, resistor *pull-up* dimodelkan dengan `pullup(sda);` (Verilog) atau `sda <= 'H';` (VHDL).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul GPIO 8-bit `inout wire [7:0] gpio_pin` memiliki register arah `dir[7:0]` (1 = output, 0 = input). Pemodelan per bit ditulis `for (genvar i = 0; i < 8; i++) begin assign gpio_pin[i] = dir[i] ? out_reg[i] : 1'bz; assign in_reg[i] = gpio_pin[i]; end`. Jika `dir[3] == 0`, pin 3 berimpedansi tinggi sehingga perangkat luar dapat menggerakkannya ke `in_reg[3]`. Latihan: Tulis entitas dan arsitektur VHDL untuk transceiver 8-bit `inout std_logic_vector(7 downto 0)` dengan sinyal kendali arah `oe` dan `dir`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian transistor *ESD protection* dan *slew-rate control* pada I/O pad fisik (Buku 02 &amp; Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem nilai 4-state/9-state (Bab 2.B–2.C) dengan aplikasi port `inout` (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mendeklarasikan port `inout logic data_io` di SystemVerilog, yang langsung ditolak kompilator karena `logic` hanya mendukung satu penggerak (*single-driver*), bukan bus dua arah.</p>

  </details>

  <details>
  <summary><h3>E. Modularitas Hierarkis, Konvensi Penamaan Sinyal RTL, dan Pemisahan Paket Proyek</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum konvensi penamaan dan organisasi berkas proyek HDL berskala tim agar mudah diaudit, disintesis, dan diverifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun struktur direktori proyek HDL serta menerapkan konvensi sufiks/prefiks sinyal untuk mencegah kesalahan koneksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi penamaan sinyal standar: `_i` (input), `_o` (output), `_n` (aktif-rendah), `_q` (keluaran register), `_d` (masukan register/next), `_ff` / `_r` (register), `p_` (parameter), `c_` (konstanta).</li>
    <li>Aturan satu modul/entitas per berkas dengan nama berkas sama persis dengan nama modul (`uart_rx.sv` / `uart_rx.vhd`).</li>
    <li>Pemisahan tegas antara direktori `rtl/`, `pkg/`, `tb/`, dan `sva/` agar daftar berkas sintesis (*filelist*) tidak pernah tercampur berkas simulasi.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 1 &amp; Bab 3; Chu (2008), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penamaan RTL adalah sistem prefiks dan sufiks baku pada pengenal sinyal yang secara visual membedakan arah port, polaritas aktif, status terdaftar (*registered*) vs kombinasional, serta domain clock langsung dari nama sinyalnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan *filelist* sintesis ($F_{\text{rtl}}$) dan simulasi ($F_{\text{tb}}$) menjamin $F_{\text{rtl}} \cap F_{\text{tb}} = \emptyset$ untuk berkas top-level testbench, sementara `pkg` dikompilasi paling awal sebelum berkas modul pengguna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melihat baris `assign next_cnt_d = (rst_n_i == 1'b0) ? '0 : cnt_q + 1'b1;` langsung memberi tahu peninjau kode bahwa `rst_n_i` adalah port masukan aktif-rendah, `cnt_q` adalah register, dan `next_cnt_d` adalah kawat kombinasional. Latihan: Susun daftar urut kompilasi (`filelist.f`) untuk proyek SPI Controller yang terdiri atas `spi_pkg.sv`, `spi_if.sv`, `spi_shift.sv`, `spi_top.sv`, `spi_sva.sv`, dan `tb_spi_top.sv`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip Makefile/CMake alat EDA spesifik vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian desain RTL (Bab 1–12) sebelum masuk ke bagian verifikasi HDL (Bab 13–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh berkas testbench dan `rtl` di folder yang sama lalu memakai wildcard `*.sv` pada skrip sintesis, sehingga alat sintesis mencoba mensintesis modul testbench.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Arsitektur Testbench Klasik: Pembangkitan Stimulus, Jam/Reset, dan Self-Checking Testbench</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pembangunan lingkungan uji deterministik (*directed testbench*) di Verilog/SystemVerilog dan VHDL, meliputi pembangkit clock/reset, `clocking block`, berkas vektor uji, serta pengecekan hasil otomatis.</p>

  <details>
  <summary><h3>A. Anatomi Testbench Dasar, Pembangkitan Clock/Reset, dan Penghentian Simulasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan komponen inti sebuah testbench mandiri (*self-contained testbench*) tanpa port eksternal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kerangka testbench lengkap dengan pembangkit clock bebas-drift, pulsa reset terukur, serta mekanisme *timeout watchdog* dan `$finish`/`std.env.stop`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Modul testbench puncak tanpa daftar port (`module tb_top;` / `entity tb_top is end entity;`).</li>
    <li>Pembangkit clock Verilog/SV (`initial begin clk = 0; forever #(CLK_PERIOD/2.0) clk = ~clk; end`) vs VHDL (`clk <= not clk after CLK_PERIOD / 2;` atau loop dengan variabel `sim_done`).</li>
    <li>Pembangkit reset sinkron/asinkron yang mengaktifkan reset selama beberapa siklus penuh sebelum stimulus dimulai.</li>
    <li>Penjaga waktu habis (*watchdog timer*) agar simulasi yang macet tidak berjalan selamanya di CI/CD.</li>
    <li>Rujukan utama: Bergeron (2003), Bab 3 (§3.1–§3.4); Chu (2008), Bab 1 (§1.7).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Self-contained testbench adalah modul atau entitas tingkat paling atas tanpa port I/O yang menginstansiasi *Device Under Test* (DUT), membangkitkan sinyal clock/reset dan stimulus masukan, serta memeriksa kebenaran keluaran DUT secara otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk periode clock $T_{\text{clk}} = 10\text{ ns}$ ($f = 100\text{ MHz}$) dengan siklus tugas 50%, waktu tunda setengah periode adalah $T_{\text{half}} = 5\text{ ns}$. Jika batas *watchdog* ditetapkan $N_{\text{max}} = 10.000$ siklus, simulasi dihentikan paksa pada $t_{\text{max}} = 100\text{ }\mu\text{s}$ bila penanda selesai belum aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di VHDL-2008, testbench dapat dihentikan secara bersih tanpa membuat galat `failure` palsu memakai paket standar `use std.env.stop;` setelah proses stimulus selesai (`stop;` menghentikan loop pembangkit clock secara otomatis). Di SystemVerilog, `initial begin #100_000; $fatal(1, "TIMEOUT: Simulasi macet!"); end` berjalan paralel sebagai watchdog. Latihan: Tulis pembangkit clock 125 MHz (periode 8 ns) dan pulsa reset aktif-rendah selama 5 siklus clock penuh dalam SystemVerilog dan VHDL-2008.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lingkungan verifikasi berbasis kelas OOP/UVM (dibahas di Bab 14 dan 17).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan penjadwalan waktu simulasi Bab 5 ke dalam lingkungan uji nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat pembangkit clock VHDL memakai `clk <= not clk after 5 ns;` tanpa kondisi berhenti `if not sim_done`, sehingga simulasi di GHDL/ModelSim tidak pernah berhenti sendiri (*infinite simulation*).</p>

  </details>

  <details>
  <summary><h3>B. Sinkronisasi Stimulus dengan `clocking block` (SystemVerilog) dan Penyelarasan Tepi Clock</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menghilangkan *race condition* antara testbench dan DUT di SystemVerilog menggunakan `clocking block`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan `clocking block` di dalam `interface` dengan `default input #1step output #0` (atau skew terukur) untuk menggerakkan dan menyampling sinyal DUT secara deterministik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah penulisan `@(posedge clk) sig = val;` di testbench: bertabrakan dengan wilayah Active RTL pada tepi clock yang sama!</li>
    <li>Sintaksis `clocking cb @(posedge clk); default input #1step output #0; output req; input ack; endclocking`.</li>
    <li>Semantik `#1step` (menyamping di wilayah Preponed sebelum DUT berubah) dan penulisan `cb.req <= 1'b1;` (menggerakkan di wilayah Re-NBA/NBA setelah RTL menyampling nilai lama).</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 4 (§4.2–§4.4); Cummings &amp; Salz (2006), §2.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`clocking block` adalah konstruksi SystemVerilog yang mengelompokkan sinyal-sinyal sinkron terhadap satu kejadian clock tertentu sambil menetapkan waktu penundaan penyamplingan masukan (*input skew*) dan penggerakan keluaran (*output skew*) untuk mengisolasi testbench dari race condition RTL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan `default input #1step output #1ns;` pada `@(posedge clk)`: setiap pembacaan `cb.ack` mengambil nilai sinyal dari wilayah Preponed tepat sebelum tepi clock, sedangkan setiap penugasan `cb.req <= val;` memperbarui pin DUT $1\text{ ns}$ **setelah** tepi clock (memberi *hold time* simulasi $1\text{ ns}$ yang bersih).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika testbench memanggil `@(cb); if (cb.ack) cb.req <= 1'b0;`, testbench menyampling `ack` sebelum flip-flop DUT berubah pada tepi clock, lalu memperbarui `req` di wilayah NBA/Re-NBA sehingga DUT baru melihat `req = 0` pada tepi clock berikutnya (meniru perilaku register fisik!). Latihan: Jelaskan perbedaan gelombang antara menulis `req = 1;` sebelum `@(posedge clk)` dengan memakai `cb.req <= 1;` di dalam `clocking block`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `program` block secara mendalam karena praktik modern UVM lebih mengandalkan `clocking block` di `interface`.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perluasan wilayah kejadian SystemVerilog dari Subbab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur akses langsung ke sinyal `vif.req` dengan akses lewat `clocking block` `vif.cb.req` pada driver yang sama, yang memicu konflik penggerak atau kebingungan waktu pembaruan.</p>

  </details>

  <details>
  <summary><h3>C. Task/Procedure Berwaktu untuk Bus Functional Model (BFM) Sederhana</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara memodularisasi urutan transaksi protokol (seperti tulis/baca SPI, UART, atau bus register) menjadi `task` atau `procedure`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun *Bus Functional Model* (BFM) berbasis `task` SystemVerilog dan `procedure` VHDL untuk menyederhanakan skenario pengujian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `task` (boleh mengandung `#delay`, `@(posedge clk)`, `wait`) dengan `function` (nol waktu simulasi) di Verilog/SystemVerilog.</li>
    <li>Deklarasi `procedure` pada VHDL yang menerima sinyal port (`signal clk : in std_logic; signal req : out std_logic`) sebagai parameter formal.</li>
    <li>Membuat BFM transaksi tulis/baca sederhana: `bus_write(addr, data)` dan `bus_read(addr, exp_data)`.</li>
    <li>Rujukan utama: Bergeron (2003), Bab 4; Ashenden (2008), Bab 7 (§7.3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bus Functional Model (BFM) prosedural adalah sekumpulan `task` atau `procedure` testbench yang menerjemahkan operasi abstrak tingkat transaksi (seperti `write(addr, data)`) menjadi urutan transisi sinyal per siklus clock sesuai spesifikasi waktu protokol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu transaksi BFM berlatensi $L$ siklus menyembunyikan $L$ kali tunggu tepi clock (`repeat (L) @(posedge clk);`) di balik satu panggilan subprogram, sehingga skenario uji dengan $N$ transaksi hanya membutuhkan $O(N)$ baris kode pemanggilan alih-alih $O(N \cdot L)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di SystemVerilog: `task automatic apb_write(input logic [15:0] addr, input logic [31:0] data); @(posedge pclk); psel <= 1; pwrite <= 1; paddr <= addr; pwdata <= data; penable <= 0; @(posedge pclk); penable <= 1; @(posedge pclk); while (!pready) @(posedge pclk); psel <= 0; penable <= 0; endtask`. Testbench cukup menulis `apb_write(16'h0004, 32'hDEAD_BEEF);`. Latihan: Tulis `procedure` VHDL untuk membangkitkan satu transaksi jabat-tangan *valid/ready* pada sisi pengirim dengan argumen `data_in`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan BFM berbasis kelas UVM driver/sequencer (dibahas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep `task` di `interface` pada Subbab 11.B untuk testbench modular.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kata kunci `automatic` pada `task` Verilog/SV yang dipanggil secara paralel oleh dua utas `fork-join`, sehingga argumen dan variabel lokal kedua panggilan saling menimpa.</p>

  </details>

  <details>
  <summary><h3>D. Testbench Membaca/Menulis Berkas Vektor Uji (`$fopen`, `$fscanf`, `std.textio`) dan Model Referensi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan teknik memisahkan data uji dari kode HDL melalui berkas eksternal serta membandingkan keluaran DUT dengan model referensi (*golden model*).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca vektor uji dari berkas eksternal dan membangun *self-checking* testbench dengan pencatat lulus/gagal otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi berkas Verilog/SV: `fd = $fopen("vec.txt", "r");`, loop `while (!$feof(fd))`, `$fscanf(fd, "%h %h", a, b);`, dan `$fclose(fd);`.</li>
    <li>Operasi berkas VHDL dengan `std.textio` dan `IEEE.std_logic_textio` (terintegrasi penuh di `std_logic_1164` pada VHDL-2008): `readline`, `hread`, `write`, `writeline`.</li>
    <li>Arsitektur *Self-Checking Testbench*: menghitung keluaran harapan (*golden reference*) secara algoritmik atau membaca dari berkas, lalu membandingkan otomatis terhadap keluaran DUT (tanpa inspeksi mata di waveform!).</li>
    <li>Rujukan utama: Bergeron (2003), Bab 3–4; IEEE Std 1800-2023 (§21.3); Ashenden (2008), Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Self-checking testbench adalah lingkungan simulasi yang secara otomatis membandingkan setiap respons DUT terhadap nilai ekspektasi dari model referensi dan melaporkan jumlah kesalahan (*error count*) di akhir simulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika testbench menjalankan $N_{\text{vec}}$ vektor uji dan mencatat `err_cnt`, syarat kelulusan deterministik regresi adalah `err_cnt == 0 &amp;&amp; vec_cnt == N_vec` sebelum `$finish` dipanggil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada testbench pengali 16-bit, alih-alih memeriksa gelombang secara manual, testbench menulis `logic [31:0] exp = $signed(a) * $signed(b); if (dut_p !== exp) begin $error("FAIL: %0d*%0d exp=%0d got=%0d", a, b, exp, dut_p); err_cnt++; end`. Perhatikan penggunaan `!==` (bukan `!=`) agar nilai `X` pada `dut_p` langsung tertangkap sebagai kegagalan! Latihan: Tulis potongan loop pembacaan berkas `vectors.txt` (berisi 3 kolom heksadesimal: `a`, `b`, `exp_sum`) dalam SystemVerilog atau VHDL beserta penghitung `pass_cnt` dan `fail_cnt`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koneksi *golden model* berbahasa C lewat DPI-C (dibahas di Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi pola *scoreboard* otomatis yang akan diangkat ke OOP pada Bab 14 dan UVM pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai operator `!=` saat membandingkan keluaran DUT dengan `exp` di testbench; jika `dut_p` bernilai `32'hxxxx_xxxx`, ekspresi `dut_p != exp` bernilai `X` (dianggap FALSE oleh `if`), sehingga bug lolos tanpa pesan error!</p>

  </details>

  <details>
  <summary><h3>E. Pesan Diagnostik (`$display`, `$error`, `assert/report`) dan Perekaman Gelombang (VCD/FSDB)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas tingkat keparahan pesan log simulasi standar serta cara mengendalikan perekaman sinyal untuk debugging efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hierarki pesan diagnostik (`$info`, `$warning`, `$error`, `$fatal` di SV dan `severity note/warning/error/failure` di VHDL) serta `$dumpvars` untuk menghasilkan berkas gelombang VCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat tingkat keparahan pesan SystemVerilog (`$info`, `$warning`, `$error`, `$fatal`) vs empat tingkat `report ... severity` VHDL (`note`, `warning`, `error`, `failure`).</li>
    <li>Perbedaan `$display` (langsung di Active), `$strobe` (di Postponed setelah NBA stabil), dan `$monitor` (otomatis mencetak tiap ada perubahan sinyal).</li>
    <li>Perekaman gelombang standar IEEE `$dumpfile("wave.vcd"); $dumpvars(0, tb_top);` serta pembatasan kedalaman (`level = 1` atau `$dumpoff`/`$dumpon`) pada simulasi besar.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§20.10, §21.2, §21.7); Ashenden (2008), Bab 5 (§5.6).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Value Change Dump (VCD) adalah format berkas teks standar IEEE 1364 yang merekam perubahan nilai setiap sinyal terpilih beserta stempel waktunya untuk dianalisis oleh penampil gelombang (*waveform viewer*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menjalankan `$dumpvars(0, tb_top)` merekam seluruh sinyal hingga kedalaman hierarki tak terbatas di bawah `tb_top`, yang ukurannya tumbuh sebanding dengan $N_{\text{sinyal}} \times N_{\text{transisi}}$. Untuk simulasi panjang ($> 10^6$ siklus), pembatasan ke `$dumpvars(2, tb_top.u_dut)` atau jendela waktu `$dumpon`/`$dumpoff` memangkas ukuran berkas secara drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di VHDL, pernyataan `assert dut_out = exp_out report "Mismatch pada alamat " &amp; to_hstring(addr) severity error;` otomatis mencetak pesan dengan waktu simulasi jika kondisi salah, tanpa menghentikan simulasi (berbeda dengan `severity failure` yang langsung menghentikan simulator). Di SystemVerilog, `$error("Mismatch...")` menaikkan penghitung error simulator sedangkan `$fatal(1, ...)` langsung keluar dengan kode exit non-nol untuk skrip CI. Latihan: Jelaskan kapan `$strobe` wajib dipilih menggantikan `$display` saat mencetak hasil register di dalam blok uji pada tepi clock.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format berpemilik seperti FSDB atau WLF di luar prinsip pembatasan dump.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan testbench klasik Bab 13 sebelum memasuki verifikasi berorientasi objek di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan `$dumpvars(0, tb_top)` tanpa batas pada simulasi jutaan siklus regresi malam (*nightly regression*), sehingga memenuhi ruang disk dan memperlambat simulasi hingga 10x lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pemrograman Berorientasi Objek (OOP) dan Verifikasi Terkendala-Acak (*Constrained-Random*) di SystemVerilog</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada fitur verifikasi tingkat lanjut SystemVerilog (IEEE 1800)—yaitu kelas OOP, struktur data dinamis, pembangkitan acak terkendala (`rand`/`constraint`), dan sinkronisasi antar-utas (`mailbox`/`semaphore`) sebagai jembatan menuju UVM.</p>

  <details>
  <summary><h3>A. Kelas OOP SystemVerilog: Enkapsulasi, Pewarisan, Polimorfisme (`virtual`), dan Konstruktor</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan fondasi pemrograman berorientasi objek di SystemVerilog untuk memodelkan transaksi dan komponen verifikasi yang dapat diperluas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang hierarki kelas transaksi dan komponen testbench menggunakan `class`, `extends`, `virtual function`, dan `super.new()`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi `class Packet; rand bit [7:0] addr; function new(...); ... endfunction endclass` dan perbedaan alokasi dinamis (handle objek) vs modul statis.</li>
    <li>Pewarisan (`class ErrPacket extends Packet;`) dan pemanggilan `super.new()` pada konstruktor.</li>
    <li>Polimorfisme dengan kata kunci `virtual` pada metode kelas dasar agar pemanggilan melalui handle kelas dasar mengeksekusi implementasi kelas turunan.</li>
    <li>Fitur IEEE 1800-2023 tambahan: kualifikator `:final` pada kelas/metode untuk mencegah override dan `:extends` untuk keamanan pewarisan.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 5 &amp; Bab 8; IEEE Std 1800-2023 (§8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polimorfisme dalam OOP SystemVerilog adalah kemampuan sebuah handle bertipe kelas dasar (`base_h`) untuk merujuk ke objek kelas turunan (`ext_h`) dan mengeksekusi metode versi kelas turunan tersebut secara dinamis pada waktu simulasi melalui deklarasi `virtual`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `class Base` mendefinisikan `function void print()` **tanpa** `virtual`, dan `class Child extends Base` menimpa `print()`, maka pemanggilan `base_h.print()` tetap mengeksekusi milik `Base` (ikatan statis). Dengan menambahkan `virtual function void print()`, `base_h.print()` mengeksekusi milik `Child` (ikatan dinamis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kelas transaksi `class AxiTx; rand bit [31:0] addr; virtual function void display(); $display("Addr=%h", addr); endfunction endclass`. Kelas turunan `class BurstTx extends AxiTx; rand int len; virtual function void display(); super.display(); $display("Len=%0d", len); endfunction endclass`. Sebuah *scoreboard* yang hanya menyimpan antrean `AxiTx` dapat memanggil `tx.display()` dan tetap mencetak panjang burst jika objeknya adalah `BurstTx`! Latihan: Tulis definisi kelas dasar `MemTx` dan kelas turunan `WriteMemTx` dengan metode `virtual function bit compare(MemTx rhs);`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `class` untuk RTL (kelas OOP SystemVerilog bersifat murni non-sintesis untuk verifikasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi seluruh komponen kelas testbench (Generator, Driver, Monitor, Scoreboard) dan arsitektur UVM pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin objek dengan `tx2 = tx1;` lalu mengubah `tx2.addr` sambil mengira `tx1` tidak berubah—di SystemVerilog, `tx2 = tx1` hanya menyalin *handle* (pointer), bukan membuat salinan objek baru!</p>

  </details>

  <details>
  <summary><h3>B. Struktur Data Dinamis Testbench: Dynamic Array, Associative Array, dan Queue (`[$]`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan tiga struktur koleksi dinamis SystemVerilog yang menggantikan larik ukuran tetap saat membangun *scoreboard* dan pemodelan memori besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menggunakan *dynamic array*, *queue* (FIFO verifikasi), dan *associative array* (memori sparse) beserta metode manipulasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dynamic array (`int d[]; d = new[N];`): ukuran ditentukan saat runtime setelah simulasi berjalan.</li>
    <li>Queue (`Packet q[$]; q.push_back(pkt); pkt = q.pop_front();`): antrean O(1) ideal untuk FIFO harapan di *scoreboard*.</li>
    <li>Associative array (`bit [31:0] mem_model[bit [31:0]];`): hanya mengalokasikan memori untuk alamat yang benar-benar ditulis (hemat RAM saat memodelkan ruang alamat 4 GB!).</li>
    <li>Metode pencarian/agregasi array: `.find()`, `.find_index()`, `.sum()`, `.sort()`, `.unique()`.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 2 (§2.4–§2.8); IEEE Std 1800-2023 (§7.5–§7.10).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Associative array adalah tabel hash (*sparse storage*) dalam SystemVerilog yang mengindeks elemen dengan tipe kunci sembarang (seperti alamat 32-bit atau string) dan hanya mengalokasikan memori untuk indeks yang pernah ditulisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memodelkan memori berruang alamat $2^{32}$ kata 32-bit di mana simulasi hanya mengakses $K = 5.000$ alamat unik: larik statis/dinamis membutuhkan $2^{32} \times 4\text{ B} = 16\text{ GB}$ RAM (gagal alokasi), sedangkan *associative array* hanya membutuhkan $O(K)$ ruang memori ($< 1\text{ MB}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam *scoreboard*, setiap transaksi yang dikirim ke DUT dimasukkan ke queue `exp_q.push_back(tx);`. Saat monitor menerima keluaran dari DUT, *scoreboard* memeriksa `if (exp_q.size() == 0) $error("Unexpected output!"); else exp_tx = exp_q.pop_front();`. Untuk mencari semua elemen antrean dengan `addr == 32'h100`, digunakan `matched = exp_q.find_first_index(x) with (x.addr == 32'h100);`. Latihan: Tulis kode model referensi memori 64-bit menggunakan *associative array* yang mengembalikan nilai default `64'hDEAD_DEAD_DEAD_DEAD` jika alamat belum pernah ditulis (menggunakan metode `.exists(addr)`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaksesan larik dinamis dari kode RTL (seluruhnya hanya untuk testbench).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman tipe array statis (Bab 2.E) dengan struktur dinamis untuk verifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca `mem_model[addr]` pada *associative array* sebelum memeriksa `mem_model.exists(addr)`, yang mengembalikan nilai default tipe tanpa membedakan antara alamat tak terinisialisasi dan alamat yang memang bernilai 0.</p>

  </details>

  <details>
  <summary><h3>C. Pembangkitan Stimulus Terkendala-Acak (`rand`, `randc`, `constraint`, dan `dist`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah mesin *Constrained-Random Verification* (CRV) SystemVerilog untuk menemukan bug sudut (*corner case*) secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan variabel `rand`/`randc`, blok `constraint` relasional, implikasi `->`, distribusi berbobot `dist`, serta memeriksa status keberhasilan `.randomize()`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `rand` (acak dengan pengulangan) vs `randc` (*random cyclic*: seluruh nilai unik keluar satu per satu sebelum mengulang siklus).</li>
    <li>Penulisan `constraint` dengan operator rentang `inside {[0:15]}`, implikasi `(mode == WRITE) -> (len <= 8);`, dan distribusi bobot `dist { 0 := 40, [1:14] :/ 50, 15 := 10 };`.</li>
    <li>Perbedaan bobot `:=` (bobot per nilai di dalam rentang) vs `:/` (bobot dibagi rata ke seluruh nilai di dalam rentang).</li>
    <li>Kewajiban memeriksa nilai balik `assert(tx.randomize()) else $fatal(1, "Solver gagal");` serta mengendalikan kontradiksi dengan `soft` constraint.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 6 (§6.1–§6.9); IEEE Std 1800-2023 (§18).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Constrained-Random Verification (CRV) adalah metodologi pembangkitan stimulus uji di mana nilai masukan dibangkitkan secara acak oleh *constraint solver* sambil tetap mematuhi seluruh aturan protokol dan skenario yang dirumuskan dalam blok `constraint`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada distribusi `x dist { 0 := 20, [1:4] :/ 80 };`: total bobot adalah $20 + 80 = 100$. Nilai $x=0$ memiliki peluang $20/100 = 20\%$, sedangkan setiap nilai di $[1..4]$ memiliki peluang $(80 / 4) / 100 = 20\%$. Bila `[1:4] := 80` yang dipakai, total bobot menjadi $20 + 4 \times 80 = 340$, sehingga peluang $x=0$ turun menjadi $20/340 \approx 5{,}88\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kelas `BusReq` memiliki `rand bit [3:0] len; rand bit [31:0] addr; constraint c_align { addr[1:0] == 2'b00; } constraint c_len { len dist { 1 := 50, [2:8] :/ 40, 16 := 10 }; }`. Jika pada suatu tes khusus dibutuhkan `len == 16`, penulisan `tx.randomize() with { len == 16; }` akan sukses apabila `c_len` memperbolehkan `16`, tetapi gagal jika bertentangan dengan `constraint` keras lain (kecuali `constraint` dasar memakai kata kunci `soft`). Latihan: Hitung probabilitas masing-masing nilai untuk `rand bit [2:0] delay; constraint c_d { delay dist { 0 := 10, [1:3] := 10, [4:7] :/ 20 }; }`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma internal SAT/BDD milik *constraint solver* simulator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber transaksi acak yang akan diukur kelengkapannya oleh *Functional Coverage* di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ekspresi `a < b < c;` di dalam blok `constraint`—di SystemVerilog `(a < b)` dievaluasi menjadi 1-bit `0` atau `1`, lalu dibandingkan dengan `c`! Harus ditulis terpisah `a < b; b < c;`.</p>

  </details>

  <details>
  <summary><h3>D. Konkurensi Utas (`fork-join`, `join_any`, `join_none`) dan Sinkronisasi (`mailbox`, `semaphore`, `event`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menjalankan generator, driver, dan monitor secara paralel dan berkomunikasi aman antar-utas testbench.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan ketiga varian `fork-join`, `mailbox` berparameter, `semaphore`, dan `event` untuk membangun arsitektur testbench multi-utas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `fork ... join` (tunggu semua selesai), `fork ... join_any` (lanjut jika salah satu selesai, misalnya untuk *timeout*), dan `fork ... join_none` (langsung lanjut tanpa menunggu).</li>
    <li>Jebakan variabel loop di dalam `fork ... join_none` (wajib memakai `automatic int j = i;` sebelum `fork`!).</li>
    <li>Komunikasi transaksi aman antar-komponen menggunakan `mailbox #(Packet) mbx = new();` (`.put()` / `.get()`).</li>
    <li>Penggunaan `semaphore` (`.get(1)` / `.put(1)`) untuk akses eksklusif ke satu bus bersama, dan `event` (`-> ev;` / `@(ev)` atau `wait(ev.triggered)`) untuk sinkronisasi tanpa race.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 7 (§7.1–§7.7); IEEE Std 1800-2023 (§9.3, §15).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`mailbox` adalah kanal komunikasi antrean sinkron/asinkron aman-utas (*thread-safe*) di SystemVerilog yang memindahkan handle objek atau data dari satu proses produsen (`put`) ke proses konsumen (`get`) dengan mekanisme pemblokiran otomatis saat kosong atau penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `fork ... join_none` dibuat di dalam loop `for (int i = 0; i < 4; i++)`, seluruh 4 utas anak baru mulai berjalan setelah loop selesai sehingga semuanya melihat `i == 4`—kecuali disalin lebih dulu ke variabel lokal `automatic int id = i;` sebelum blok `fork`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menerapkan *timeout* $10\text{ }\mu\text{s}$ saat menunggu transaksi selesai: `fork begin wait_done(); end begin #10_000; $fatal(1, "Timeout"); end join_any disable fork;`. Begitu salah satu cabang selesai (baik `wait_done` maupun `#10_000`), `join_any` keluar dan `disable fork;` mematikan cabang lainnya secara bersih. Latihan: Tulis skenario dua master (`M0`, `M1`) yang berebut satu bus memakai `semaphore bus_lock = new(1);`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `uvm_analysis_port` dan TLM FIFO (dibahas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menyusun kerangka komunikasi antar-komponen yang menjadi fondasi pola Generator–Driver–Monitor–Scoreboard.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `@(ev)` setelah `-> ev;` terjadi pada siklus delta yang sama (yang membuat proses menunggu macet selamanya), alih-alih memakai `wait(ev.triggered)` yang menangkap event yang sudah terpicu pada slot waktu tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Virtual Interface (`virtual interface`) sebagai Jembatan Kelas OOP ke Sinyal RTL Statis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa kelas dinamis tidak dapat terhubung langsung ke port modul dan bagaimana `virtual interface` menyelesaikan masalah tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melewatkan `virtual interface` ke dalam konstruktor kelas Driver/Monitor SystemVerilog dan menghindari error *null handle dereference*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa `class` (objek dinamis yang dibuat saat runtime) tidak boleh menginstansiasi `module` atau `interface` statis secara langsung.</li>
    <li>Deklarasi `virtual axi_if vif;` di dalam `class Driver;` dan penerimaan handle dari `tb_top` lewat konstruktor `new(virtual axi_if vif)`.</li>
    <li>Penambahan *null-check* defensif (`if (vif == null) $fatal(1, "vif not set");`) sebelum simulasi dijalankan.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 10 (§10.1–§10.3); Sutherland, Davidmann, &amp; Flake (2010), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`virtual interface` adalah variabel bertipe *handle* di dalam kelas SystemVerilog yang menyimpan referensi ke sebuah instansi fisik `interface` statis yang telah dielaborasi pada hierarki modul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pengikatan statis-ke-dinamis: `tb_top` (statis) menginstansiasi `my_if u_if(clk);` $\rightarrow$ meneruskan referensi `u_if` ke `Driver drv = new(u_if);` (atau `uvm_config_db::set`) $\rightarrow$ `drv.vif.cb.sig <= val;` mengakses pin DUT tanpa ketergantungan nama hierarki keras (*hardcoded path*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika proyek memiliki 4 kanal UART identik, kita cukup membuat satu kelas `UartDriver` yang menerima `virtual uart_if vif;` dan menginstansiasi 4 objek `drv[i] = new(u_uart_if[i]);`. Jika `drv[2]` lupa diberi `u_uart_if[2]`, pemeriksaan `if (vif == null)` saat awal simulasi langsung memberi pesan jelas daripada *crash* misterius saat menulis `vif.tx`. Latihan: Tulis kelas `SimpleMonitor` lengkap dengan `virtual valid_ready_if.mon vif`, konstruktor `new()`, dan task `run()` yang mendorong data ke `mailbox` setiap kali `valid &amp;&amp; ready`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `uvm_config_db` (dibahas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan menyatukan antarmuka Bab 11, kelas OOP Bab 14, dan siap berintegrasi dengan SVA di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendeklarasikan `virtual my_if.modport_name` lalu mencoba mengakses sinyal yang tidak tercantum di `modport_name`, atau lupa menginisialisasi `vif` sebelum memanggil task `run()`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: SystemVerilog Assertions (SVA): Immediate, Concurrent Assertions, Sequence, dan Property</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada bahasa spesifikasi properti formal dan dinamis bawaan SystemVerilog (SVA) beserta padanan PSL pada VHDL-2008/2019, untuk memeriksa kebenaran protokol secara temporal pada waktu simulasi maupun verifikasi formal.</p>

  <details>
  <summary><h3>A. Immediate Assertions vs Deferred Assertions (`assert #0` / `assert final`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan assertion prosedural seketika dengan *deferred assertion* yang bebas dari *glitch* siklus delta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan `assert`, `assert #0`, dan `assert final` di dalam blok `always_comb`/`always_ff` serta menjelaskan mengapa *immediate assertion* biasa dapat memicu *false failure* akibat glitch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Immediate assertion (`assert (cond) else $error(...);`): dievaluasi seketika di dalam aliran kode prosedural (mirip `if (!cond)`).</li>
    <li>Bahaya *glitch* pada immediate assertion di `always_comb`: blok dievaluasi berulang kali pada siklus delta yang sama saat sinyal masuk belum stabil serentak.</li>
    <li>Solusi IEEE 1800-2009/2017/2023: *Observed deferred immediate assertion* (`assert #0 (cond)`) dan *Final deferred immediate assertion* (`assert final (cond)`) yang menunda pelaporan hingga wilayah Observed/Postponed bila tidak tertimpa evaluasi ulang.</li>
    <li>Padanan di VHDL: pernyataan `assert cond report "..." severity error;` di dalam proses maupun sebagai pernyataan konkurensi.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§16.3–§16.4); Sutherland (2017), Bab 5 &amp; Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deferred immediate assertion (`assert #0` atau `assert final`) adalah pernyataan pemeriksaan prosedural yang menunda aksi lulus/gagal (*action block*) ke akhir wilayah evaluasi agar pemicuan transien sementara (*zero-width glitch*) pada siklus yang sama otomatis dibatalkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `always_comb` dievaluasi dua kali pada $t = 50\text{ ns}$ (pertama `a=1, b=0` saat `a` lebih dulu berubah, lalu `a=1, b=1` setelah 1 siklus delta), `assert (!(a &amp;&amp; !b))` biasa gagal di evaluasi pertama, sedangkan `assert #0 (!(a &amp;&amp; !b))` membatalkan antrean kegagalan evaluasi pertama ketika evaluasi kedua menghasilkan TRUE pada $t = 50\text{ ns}$ yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan kondisi *one-hot* pada sinyal `state` di dalam blok kombinasional: `always_comb begin assert #0 ($onehot(state)) else $error("State bukan one-hot: %b", state); ... end`. Saat reset atau perubahan beberapa bit bersamaan, `assert #0` hanya melapor jika di akhir slot waktu kondisi `one-hot` benar-benar dilanggar. Latihan: Tunjukkan skenario 2-sinyal `req` dan `gnt` di dalam `always_comb` yang memicu galat palsu pada `assert`, lalu perbaiki dengan `assert #0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengecekan lintas-siklus clock (dibahas pada Subbab 15.B–15.F).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan antrean kejadian Bab 5.B (Preponed/Observed) dengan teknik pengecekan SVA.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `assert (a == b);` tanpa `#0` di dalam blok `always_comb` yang sensitif terhadap banyak sinyal dari NBA berbeda, sehingga membanjiri log dengan kegagalan semu akibat glitch delta-cycle.</p>

  </details>

  <details>
  <summary><h3>B. Concurrent Assertions: Penyamplingan Wilayah Preponed dan Struktur `property`/`assert`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah cara kerja *concurrent assertions* yang berjalan terus-menerus pada setiap tepi clock dengan penyamplingan bebas-race.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan `property` bernama, menghubungkannya ke `assert property`, `assume property`, dan `cover property`, serta memahami peran `disable iff`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan semantik: *concurrent assertion* menyampling seluruh variabel ekspresi di wilayah **Preponed** (nilai sebelum tepi clock) dan dievaluasi di wilayah **Observed**.</li>
    <li>Tiga direktif utama: `assert property` (memeriksa DUT), `assume property` (membatasi masukan untuk *formal verification* / mendokumentasikan kontrak lingkungan), dan `cover property` (merekam apakah skenario benar-benar pernah terjadi).</li>
    <li>Klausa `disable iff (!rst_n)` untuk menonaktifkan evaluasi properti selama reset aktif.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 11; IEEE Std 1800-2023 (§16.5, §16.14).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Concurrent assertion adalah pernyataan verifikasi temporal berbasis clock yang dievaluasi pada setiap kemunculan kejadian clock menggunakan nilai sinyal stabil dari wilayah Preponed, sehingga kebal terhadap *race condition* blok prosedural.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah properti standar ber-reset `property p_chk; @(posedge clk) disable iff (!rst_n) <antecedent> |-> <consequent>; endproperty` tidak akan melaporkan kegagalan selama `rst_n == 0` dan hanya mengevaluasi `<consequent>` apabila `<antecedent>` terpenuhi pada penyamplingan Preponed di tepi `posedge clk`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memastikan `ack` tidak pernah aktif jika `rst_n == 0` atau memastikan tidak ada *overflow* pada FIFO: `property p_no_ovf; @(posedge clk) disable iff (!rst_n) !(full &amp;&amp; wr_en); endproperty a_no_ovf: assert property (p_no_ovf) else $error("FIFO Overflow!"); c_full: cover property (@(posedge clk) disable iff (!rst_n) full);`. `c_full` membuktikan selama regresi bahwa kondisi `full` memang pernah tercapai! Latihan: Tuliskan `property` dan dua direktif (`assert` dan `cover`) untuk sinyal *valid/ready* yang memverifikasi bahwa `valid` tidak pernah bernilai `X` setelah reset dilepas (`!$isunknown(valid)`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma *model checking* pada alat verifikasi formal komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung pengetahuan wilayah Preponed/Observed dari Bab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan `disable iff (!rst_n)` pada `assert property`, sehingga properti langsung gagal pada siklus-siklus awal ketika register DUT masih dalam proses reset.</p>

  </details>

  <details>
  <summary><h3>C. Ekspresi Sequence Temporal (`##n`, `##[m:n]`) dan Operator Implikasi (`|->` vs `|=>`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan sintaksis dasar penyusunan urutan kejadian lintas-siklus clock dan dua jenis operator implikasi SVA.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan implikasi *overlapping* (`|->`) dan *non-overlapping* (`|=>`) serta menuliskan rentang tunda siklus `##[m:n]` dengan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator penunda siklus: `##0` (siklus sama), `##1` (1 siklus berikutnya), `##[1:4]` (rentang 1 hingga 4 siklus), `##[1:$]` (1 siklus hingga tak terbatas).</li>
    <li>Implikasi overlapping (`A |-> B`): jika `A` cocok pada siklus $t$, `B` mulai dievaluasi pada siklus $t$ yang sama (`A |-> ##1 B` ekuivalen dengan `A |=> B`).</li>
    <li>Implikasi non-overlapping (`A |=> B`): jika `A` cocok pada siklus $t$, `B` mulai dievaluasi pada siklus $t + 1$.</li>
    <li>Konsep *vacuous pass* (lulus hampa): ketika `antecedent` bernilai FALSE, implikasi dianggap lulus secara vakum (sehingga `cover property` wajib ditulis sebagai `sequence` atau memakai `&amp;&amp;`, bukan `|->`!).</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 11; IEEE Std 1800-2023 (§16.7, §16.12).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator implikasi SVA (`|->` dan `|=>`) menghubungkan syarat pemicu (*antecedent*) di sisi kiri dengan perilaku yang wajib dipenuhi (*consequent*) di sisi kanan hanya pada saat *antecedent* cocok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk implikasi `A |-> ##[1:3] B`: jika `A` bernilai `1` pada tepi clock $k$, properti dinyatakan **LULUS** jika `B` bernilai `1` pada setidaknya satu di antara tepi clock $\{k+1, k+2, k+3\}$, dan **GAGAL** pada tepi $k+3$ jika `B` bernilai `0` pada ketiga siklus tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Protokol jabat-tangan *request-grant* mensyaratkan setelah `req` naik, `gnt` harus aktif antara 1 hingga 3 siklus kemudian: `property p_req_gnt; @(posedge clk) disable iff (!rst_n) $rose(req) |-> ##[1:3] gnt; endproperty`. Jika `req` naik pada siklus $t=5$ dan `gnt` baru aktif pada siklus $t=9$, assertion gagal pada $t=8$. Latihan: Jelaskan mengapa menulis `cover property (req |-> ##1 ack);` akan menyesatkan metrik coverage (selalu 100% *vacuous pass* saat `req == 0`) dan tuliskan bentuk `cover property` yang benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator pengulangan (*repetition*) kompleks (dibahas di Subbab 15.D).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung penulisan spesifikasi protokol bus pada Bab 15.D–15.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `##[1:$]` di dalam `assert property` tanpa batas atas (jika `ack` tak pernah datang hingga akhir simulasi, assertion hanya menggantung terbuka sebagai *pending* tanpa melapor kegagalan, kecuali memakai `strong(...)` atau batas konstan `##[1:16]`).</p>

  </details>

  <details>
  <summary><h3>D. Operator Pengulangan SVA (`[*m:n]`, `[=m:n]`, `[->m:n]`) dan Komposisi Sequence</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah tiga operator pengulangan sinyal di SVA yang kerap membingungkan perancang protokol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengulangan berurutan (`[*n]`), pengulangan tak berurutan (`[=n]`), dan pengulangan goto (`[->n]`) serta menyusunnya dalam sequence.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Consecutive repetition (`sig[*3]` atau `sig[*1:4]`): `sig` harus bernilai `1` selama $n$ siklus **berturut-turut** tanpa terputus.</li>
    <li>Non-consecutive repetition (`sig[=2]`): `sig` bernilai `1` sebanyak 2 kali secara total (boleh diselingi siklus `0`), dan ekspresi berikutnya boleh cocok kapan saja setelah kemunculan ke-2 (bahkan setelah siklus `0` tambahan).</li>
    <li>Goto repetition (`sig[->2]`): `sig` bernilai `1` sebanyak 2 kali secara tidak berurutan, dan pencocokan **tepat berakhir pada siklus kemunculan ke-2** sehingga `##1 next_sig` langsung mengikuti tepat 1 siklus setelah kemunculan ke-2!</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§16.9.2); Spear &amp; Tumbush (2012), Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Goto repetition (`b[->m]`) adalah operator pengulangan non-konsekutif yang mencocokkan kemunculan sinyal `b` tepat sebanyak $m$ kali dan mengakhiri pencocokan sequence persis pada siklus di mana `b` bernilai benar untuk ke-$m$ kalinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan `a ##1 b[->2] ##1 c` vs `a ##1 b[=2] ##1 c`: pada pola `a=1` di $t=0$, `b=1` di $t=1, 3$, dan `c=1` di $t=5$ (dengan `b=0` di $t=2, 4$): `b[->2] ##1 c` **gagal** karena menuntut `c=1` tepat di $t=4$ ($3+1$), sedangkan `b[=2] ##1 c` **lulus** karena `b[=2]` mengizinkan `b=0` di $t=4$ sebelum `c=1` di $t=5$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transaksi burst SPI mengirim kata awal `start`, diikuti 8 kali pulsa `sclk_rise` (tidak harus di siklus clock sistem yang berturutan), lalu tepat 1 siklus setelah pulsa ke-8 sinyal `cs_n` harus naik: `property p_spi_done; @(posedge clk) disable iff (!rst_n) $rose(start) |-> sclk_rise[->8] ##1 $rose(cs_n); endproperty`. Latihan: Gambarkan tabel jejak 7 siklus (t0..t6) untuk membuktikan perbedaan kecocokan antara `req ##1 ack[->2] ##1 done` dan `req ##1 ack[=2] ##1 done`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator sequence `and`, `or`, `intersect`, `within`, dan `throughout` secara terpisah dari aplikasinya pada Subbab 15.E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi operator penunda Subbab 15.C untuk protokol multi-siklus kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `[*4]` ketika sinyal `enable` boleh turun sementara (*backpressure/wait state*), padahal yang dimaksud adalah `[->4]`.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi Sistem Sampel (`$rose`, `$fell`, `$stable`, `$past`), `throughout`, dan Variabel Lokal SVA</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas fungsi bawaan SVA untuk mendeteksi tepi perubahan sinyal antar-siklus serta menyimpan data transaksi di dalam sequence untuk dicek di akhir burst.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `$rose`, `$fell`, `$stable`, `$past`, `throughout`, dan variabel lokal sequence untuk memverifikasi integritas data protokol (seperti *AXI-Stream* atau *valid/ready*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi deteksi transisi terhadap siklus clock sebelumnya: `$rose(s)`, `$fell(s)`, `$stable(s)`, `$changed(s)`, dan `$past(expr, N)` (nilai $N$ siklus lalu).</li>
    <li>Operator `cond throughout seq`: memastikan kondisi `cond` tetap bernilai benar di **setiap** siklus selama `seq` berlangsung.</li>
    <li>Variabel lokal di dalam `property`/`sequence` (misalnya `logic [31:0] v_data;`) untuk menangkap nilai saat `valid` aktif dan membandingkannya beberapa siklus kemudian.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§16.9.3, §16.10); Sutherland (2017), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel lokal SVA adalah variabel dinamis berlingkup per-utas evaluasi yang diciptakan ketika sebuah instansi *sequence* dimulai, memungkinkan nilai sinyal pada awal transaksi disimpan untuk dibandingkan pada akhir transaksi beberapa siklus kemudian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan stabilitas jabat-tangan *valid/ready* (ARM AMBA AXI-Stream): jika pada siklus $t$ berlaku `valid &amp;&amp; !ready`, maka pada siklus $t+1$ wajib berlaku `valid &amp;&amp; $stable(tdata) &amp;&amp; $stable(tlast)`. Nilai `$past(x, 1)` pada siklus reset pertama belum terdefinisi kecuali dijaga dengan `disable iff` atau ekspresi gating.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memeriksa bahwa data tidak berubah saat terjadi *backpressure* (`valid &amp;&amp; !ready`), serta memeriksa integritas pipeline berlatensi tetap 3 siklus (`out_data == $past(in_data, 3)`): `property p_axis_hold; @(posedge aclk) disable iff (!aresetn) (tvalid &amp;&amp; !tready) |=> (tvalid &amp;&amp; $stable(tdata)); endproperty`. Dan dengan variabel lokal untuk antrean 1-siklus: `property p_echo; logic [7:0] d; @(posedge clk) (req, d = din) |=> ##2 (dout == d + 8'd1); endproperty`. Latihan: Tulis `property` SVA menggunakan variabel lokal untuk memeriksa bahwa setiap paket yang masuk ke FIFO 4-siklus (`push`, `wdata`) keluar dengan nilai sama pada `pop` ketika `cnt == 1` (FIFO berisi 1 kata).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemanggilan fungsi berwaktu di dalam SVA (hanya fungsi murni/void `$display` di *sequence match item*).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan SVA mampu memeriksa kebenaran data (*data integrity*), bukan sekadar sinyal kontrol.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `$past(in_data, 3)` di dalam `assert property` tanpa `disable iff` atau tanpa menunggu 3 siklus setelah reset lepas (`$past` pada 2 siklus pertama membaca nilai `X` pra-reset).</p>

  </details>

  <details>
  <summary><h3>F. Pengikatan SVA Terpisah (`bind`), Integrasi PSL di VHDL-2019, dan SVA untuk Verifikasi Formal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan arsitektur penempatan berkas SVA terpisah dari RTL menggunakan `bind`, dukungan PSL pada VHDL, dan perbedaan SVA untuk simulasi vs formal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kode SVA dari modul RTL dengan `bind`, mengenali sintaksis PSL VHDL, serta menghindari konstruksi SVA yang tidak ramah verifikasi formal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan berkas `rtl_dut.sv` dan `rtl_dut_sva.sv` yang ditempelkan via `bind` agar alat sintesis tidak terganggu konstruksi verifikasi kompleks.</li>
    <li>Integrasi *Property Specification Language* (PSL, IEEE 1850) ke dalam standar IEEE 1076-2008/2019 VHDL (`-- psl assert always (req -> next[1 to 3] ack) @(rising_edge(clk));`).</li>
    <li>Perbedaan gaya SVA untuk simulasi vs formal (*Bounded Model Checking*): menghindari penundaan tak terbatas `[*0:$]` pada formal yang memperbesar kedalaman ruang keadaan.</li>
    <li>Rujukan utama: IEEE Std 1076-2019 (Pendahuluan &amp; PSL); IEEE Std 1800-2023 (§23.11).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi PSL dalam VHDL (IEEE 1076-2008/2019) adalah penyertaan langsung pernyataan temporal *Property Specification Language* di dalam unit desain VHDL (sebagai pernyataan atau komentar khusus PSL) tanpa memerlukan bahasa eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pembatasan ruang keadaan formal (*state-space depth*), pemeriksaan FIFO berkapasitas $D$ entri lebih efisien dimodelkan menggunakan penghitung `shadow_cnt` terikat di modul `sva_checker` ($O(\log_2 D)$ state) dibandingkan merangkai $D$ buah klausa temporal `##[1:$]`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul pemeriksa `fifo_sva #(parameter int DEPTH=16) (input logic clk, rst_n, wr_en, rd_en, full, empty);` diikatkan ke seluruh instansi `sync_fifo` lewat berkas `tb_binds.sv`: `bind sync_fifo fifo_sva #(.DEPTH(DEPTH)) u_sva (.*);`. Di VHDL-2019, properti yang sama dapat ditulis memakai PSL `psl default clock is rising_edge(clk); psl assert always (not (full and wr_en));`. Latihan: Tulis modul pemeriksa SVA terpisah untuk `valid_ready_if` dan ikatkan ke modul `dut_core` menggunakan pernyataan `bind`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengoperasian alat formal komersial seperti JasperGold atau VC Formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan `bind` (Bab 3.E) dengan seluruh kemampuan SVA Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh ekspresi `always` atau SVA non-standar langsung di tengah berkas RTL tanpa membungkusnya dengan `` `ifndef SYNTHESIS `` atau memisahkannya via `bind`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Functional Coverage (*Covergroup*, *Coverpoint*, *Cross*) dan Penutupan Verifikasi (*Coverage Closure*)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pengukuran kelengkapan skenario fungsional yang telah diuji oleh testbench menggunakan konstruksi `covergroup` SystemVerilog (IEEE 1800) serta strategi penutupan coverage.</p>

  <details>
  <summary><h3>A. Code Coverage vs Functional Coverage: Mengapa 100% Line Coverage Belum Menjamin Desain Bebas Bug</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan metrik cakupan struktural otomatis (code coverage) dengan metrik cakupan fungsional berbasis spesifikasi (functional coverage).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan *line/branch/toggle/FSM coverage* dari *functional coverage* serta mengidentifikasi celah yang hanya dapat ditangkap oleh *functional coverage*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Code coverage (diukur otomatis oleh simulator pada RTL): Line/Statement, Branch/Condition, Expression, Toggle, dan FSM State/Transition.</li>
    <li>Functional coverage (didefinisikan oleh insinyur verifikasi berdasarkan rencana uji): mengukur apakah kombinasi skenario transaksi, *corner case*, dan protokol benar-benar terjadi.</li>
    <li>Mengapa 100% *code coverage* tidak cukup: baris kode yang tidak ditulis (fitur yang lupa diimplementasikan atau kombinasi dua fitur paralel seperti `full` bersamaan `rd_en`) tidak terukur oleh *code coverage*.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 9 (§9.1–§9.2); Bergeron (2003), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Functional coverage adalah metrik verifikasi berbasis spesifikasi yang mencatat seberapa lengkap ruang skenario fungsional, nilai parameter transaksi, dan interaksi lintas-fitur yang telah dieksekusi selama simulasi regresi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ruang uji terdiri atas *code coverage* $C_{\text{code}}$ dan *functional coverage* $C_{\text{func}}$, kelayakan *tape-out* menuntut kedua metrik mencapai target (umumnya $C_{\text{code}} \ge 98\%$ terjustifikasi dan $C_{\text{func}} = 100\%$); nilai $C_{\text{code}} = 100\%$ dengan $C_{\text{func}} = 60\%$ menandakan $40\%$ skenario spesifikasi belum teruji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul ALU memiliki baris `case (op) ... endcase`. Tes acak menjalankan 4 operasi masing-masing 1 kali, sehingga *line coverage* = 100%, *branch coverage* = 100%. Namun ternyata tidak satu pun tes menguji kasus `overflow` saat `op == SUB` dengan dua bilangan negatif! Hanya `covergroup` yang menyilangkan `op` dan `overflow_flag` yang mampu mengungkap celah tersebut. Latihan: Berikan satu contoh bug desain pada pengendali DMA yang lolos 100% *line coverage* namun tertangkap jika ada *functional coverage*.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat pelaporan coverage khusus vendor (seperti URG atau Questa CoverCheck).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stimulus acak CRV (Bab 14.C) dengan metrik pengukur kualitas stimulus di Bab 16.B–16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan verifikasi begitu *line coverage* mencapai 100% tanpa memeriksa apakah kombinasi kondisi antar-modul dan *corner case* telah tersentuh.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi `covergroup`, `coverpoint`, dan Peristiwa Sampling (`@(posedge clk)` vs `.sample()`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas deklarasi `covergroup` di dalam kelas atau modul serta dua cara pemicuan penyamplingan data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan `covergroup` berparameter, menempatkan `coverpoint`, dan memicu penyamplingan baik melalui event clock maupun pemanggilan metode `.sample()` secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi `covergroup cg_tx @(posedge clk);` (otomatis sampling pada event) vs `covergroup cg_tx; ... endgroup` dengan pemanggilan manual `cg.sample();` di dalam monitor.</li>
    <li>Penempatan `covergroup` di dalam kelas (hanya boleh dideklarasikan tanpa event jika memakai `sample(Transaction tr)` argumen di IEEE 1800).</li>
    <li>Penggunaan opsi `option.per_instance = 1;` agar laporan coverage tiap instansi objek (misalnya port 0 vs port 1) tidak digabung rata.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 9 (§9.3–§9.4); IEEE Std 1800-2023 (§19.3–§19.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`covergroup` adalah tipe kontainer verifikasi SystemVerilog yang membungkus satu atau lebih `coverpoint` dan `cross`, beserta aturan pemicuan sampling dan opsi pengumpulan statistik cakupan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persentase cakupan sebuah `covergroup` dengan $K$ buah `coverpoint`/`cross` berbobot $w_i$ adalah $C_{\text{cg}} = \frac{\sum_{i=1}^K w_i \cdot C_i}{\sum_{i=1}^K w_i} \times 100\%$, dengan $C_i = \frac{N_{\text{bin\_terkena}, i}}{N_{\text{bin\_total}, i}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam kelas `AxiMonitor`: `covergroup cg_axi with function sample(AxiTx tx); option.per_instance = 1; cp_len: coverpoint tx.len; cp_burst: coverpoint tx.burst; endgroup`. Setiap kali monitor menangkap transaksi sah di bus, monitor memanggil `cg_axi.sample(tx);`. Cara ini jauh lebih bersih daripada sampling tiap clock karena transaksi idle tidak ikut terhitung! Latihan: Tulis `covergroup` dengan metode `sample(bit [7:0] addr, bit wr)` yang mengumpulkan cakupan alamat dan arah akses hanya saat `valid &amp;&amp; ready`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `covergroup` pada antarmuka transaksi UVM TLM (dibahas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi wadah sintaksis bagi definisi *bin* (Subbab 16.C) dan *cross coverage* (Subbab 16.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memanggil `cg = new();` di dalam konstruktor kelas `new()` sebelum memanggil `cg.sample()`, yang menyebabkan *null object dereference* saat simulasi.</p>

  </details>

  <details>
  <summary><h3>C. Definisi `bins`, `ignore_bins`, `illegal_bins`, dan Transition Bins (`a => b`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara membagi ruang nilai sinyal menjadi ember (*bins*) yang bermakna serta menyaring nilai ilegal atau tidak relevan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan rentang `bins`, menyisihkan kombinasi tak mungkin dengan `ignore_bins`, menandai pelanggaran dengan `illegal_bins`, serta melacak transisi state dengan `=>`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Explicit bins: `bins low = {[0:15]}; bins mid[] = {[16:31]};` (`[]` membuat 1 bin terpisah per nilai, bukan 1 bin gabungan!).</li>
    <li>`bins other = default;` untuk menampung nilai sisa tanpa dihitung dalam persentase coverage utama.</li>
    <li>`ignore_bins` (mengecualikan nilai yang tidak relevan dari penyebut coverage) vs `illegal_bins` (memicu galat runtime jika nilai tersebut pernah tersampling!).</li>
    <li>Transition bins: `bins idle_to_run = (IDLE => RUN);` dan wildcard bins.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 9 (§9.5–§9.7); IEEE Std 1800-2023 (§19.5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`bins` adalah partisi nilai atau urutan transisi di dalam sebuah `coverpoint` yang menjadi unit penghitung ketercapaian pengujian; setiap bin dianggap tercakup (*covered*) apabila terkena minimal sebanyak `option.at_least` kali (bawaan = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada deklarasi `bins range_a = {[0:7]};` terbentuk $1$ bin (tercapai jika muncul minimal satu angka di $0..7$), sedangkan `bins range_b[] = {[0:7]};` membentuk $8$ bin terpisah (seluruh $8$ angka $0, 1, ..., 7$ harus muncul agar cakupan mencapai $100\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memeriksa panjang burst 4-bit `len`: `cp_len: coverpoint tx.len { bins single = {0}; bins short_b = {[1:3]}; bins long_b[] = {[4:7]}; illegal_bins inv = {[8:15]}; }`. Di sini terbentuk $1 + 1 + 4 = 6$ bin aktif (nilai $8..15$ dianggap ilegal dan langsung memicu error bila muncul!). Untuk memeriksa transisi mode: `cp_mode: coverpoint mode { bins up_dn = (0 => 1 => 0); }`. Latihan: Hitung jumlah total bin yang terbentuk pada `coverpoint x { bins a = {[0:3]}; bins b[2] = {[4:9]}; bins c[] = {10, 12}; ignore_bins ig = {11}; }` dan jelaskan nilai berapa saja yang masuk ke `b[0]` dan `b[1]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `covergroup extends` dan *coverpoint overriding* IEEE 1800-2023 secara mendalam selain konsep dasarnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan `coverpoint` terpartisi untuk dikombinasikan melalui `cross` pada Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `bins all_vals = {[0:255]};` tanpa `[]` lalu mengira 100% coverage berarti seluruh 256 nilai sudah teruji, padahal cukup 1 nilai (misalnya `0`) terkena sekali maka bin tersebut sudah bernilai 100%!</p>

  </details>

  <details>
  <summary><h3>D. Cross Coverage (`cross`) dan Penyaringan Kombinasi (`binsof`, `intersect`) serta Ekstensi IEEE 1800-2023</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada cakupan silang antar-dua atau lebih `coverpoint` serta teknik membuang kombinasi mustahil secara matematis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun `cross` antar-`coverpoint` dan menyaring pasangan tak relevan menggunakan `ignore_bins` dengan ekspresi `binsof()` dan `intersect`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deklarasi `cross cp_op, cp_size;` menghasilkan perkalian Kartesius $N_{\text{op}} \times N_{\text{size}}$ bin kombinasi.</li>
    <li>Menghindari ledakan jumlah bin pada `cross` dengan mempartisi `coverpoint` terlebih dahulu menjadi rentang bermakna.</li>
    <li>Menyaring kombinasi yang tidak sah secara protokol memakai `ignore_bins no_wr_zero = binsof(cp_op.WRITE) &amp;&amp; binsof(cp_size) intersect {0};`.</li>
    <li>Fitur IEEE 1800-2023: pewarisan dan perluasan `covergroup` (*extending coverpoints*) untuk menambah `coverpoint` atau `cross` baru pada subkelas.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 9 (§9.8); IEEE Std 1800-2023 (§19.6).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`cross` coverage adalah konstruksi `covergroup` yang membentuk produk Kartesius dari bin-bin dua atau lebih `coverpoint` untuk memastikan kombinasi antar-variabel (seperti jenis operasi versus ukuran transfer) telah diuji bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `cp_a` memiliki $M$ bin aktif dan `cp_b` memiliki $N$ bin aktif, lalu terdapat $K$ kombinasi yang dibuang dengan `ignore_bins`, maka jumlah bin efektif pada `cross cp_a, cp_b` adalah $N_{\text{eff}} = (M \times N) - K$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bus memiliki `cp_cmd` (2 bin: `READ`, `WRITE`) dan `cp_burst` (3 bin: `SINGLE`, `INCR4`, `WRAP4`), serta aturan protokol bahwa `WRITE` tidak mendukung `WRAP4`. Maka `cx_cmd_burst: cross cp_cmd, cp_burst { ignore_bins no_wr_wrap = binsof(cp_cmd) intersect {WRITE} &amp;&amp; binsof(cp_burst) intersect {WRAP4}; }` menyisakan $(2 \times 3) - 1 = 5$ bin sah. Latihan: Hitung jumlah bin efektif untuk `cross` antara `cp_rw` (`R`, `W`) dan `cp_addr` (`low`, `mid`, `high`, `err`) jika akses `W` ke daerah `err` dikecualikan dengan `ignore_bins`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip penggabungan basis data coverage (UCDB) lintas-simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan definisi `coverpoint` Subbab 16.C dengan analisis interaksi multi-dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan `cross` langsung pada dua sinyal mentah 8-bit tanpa definisi bin rentang terlebih dahulu, yang langsung menciptakan $256 \times 256 = 65.536$ bin dan membuat *coverage closure* mustahil.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Coverage Closure: Analisis Lubang Coverage dan Penyetelan Constraint Terarah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas siklus umpan balik penutupan verifikasi (*coverage closure*) dari laporan coverage ke penyempurnaan *constraint* maupun *directed test*.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan siklus *coverage closure* secara sistematis dengan menggabungkan CRV, bobot `dist`, dan *directed corner-case test*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus *Coverage-Driven Verification* (CDV): Jalankan regresi acak banyak seed $\rightarrow$ Gabungkan laporan coverage $\rightarrow$ Identifikasi *coverage holes* $\rightarrow$ Analisis penyebab (bug DUT, constraint terlalu sempit, atau butuh tes terarah).</li>
    <li>Menangani bin langka (misalnya `full` dan `empty` bersamaan atau *back-to-back reset*) dengan menaikkan bobot `dist` atau menulis *directed sequence* khusus.</li>
    <li>Membedakan lubang coverage akibat kekurangan stimulus vs skenario mustahil yang memang harus ditandai `ignore_bins` dengan justifikasi terdokumentasi.</li>
    <li>Rujukan utama: Spear &amp; Tumbush (2012), Bab 9 (§9.10–§9.11); Bergeron (2003), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Coverage closure adalah proses iteratif menaikkan *code coverage* dan *functional coverage* dari hasil regresi gabungan menuju target 100% (atau 100% setelah pengecualian terjustifikasi) sebelum desain dinyatakan siap produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurva kejenuhan CRV mengikuti pertumbuhan logaritmik terhadap jumlah siklus: setelah $\sim 85\text{–}90\%$ bin tertutup oleh stimulus acak murni, $10\text{–}15\%$ bin sudut sisa (*corner bins*) jauh lebih efisien ditutup dengan *directed tests* atau *constrained-random* terfokus daripada menambah jutaan siklus acak buta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menjalankan 20 seed acak, `covergroup` FIFO mencapai 92%, dengan 2 bin belum terkena: `almost_full` diikuti `overflow_attempt`, dan pembacaan tepat 1 siklus setelah reset. Daripada menaikkan jumlah transaksi acak menjadi 100.000, insinyur verifikasi menambahkan `constraint c_burst_wr { wr_en dist {1:=90, 0:=10}; rd_en dist {1:=10, 0:=90}; }` pada satu tes khusus untuk membanjiri FIFO hingga `full`, langsung menutup kedua bin dalam 200 siklus! Latihan: Rancang rencana 3 langkah *coverage closure* ketika sebuah `cross` pada protokol I2C menunjukkan bin `NACK_ON_LAST_BYTE` masih 0% setelah 50 regresi acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik *machine learning* untuk optimasi seed regresi otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menghubungkan CRV (Bab 14) dengan metodologi UVM (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menambahkan `ignore_bins` pada bin yang sulit tercapai demi mengejar angka 100% di laporan tanpa memastikan apakah bin tersebut memang mustahil atau justru menyembunyikan bug DUT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pengantar Universal Verification Methodology (UVM IEEE 1800.2) dan Pemodelan Transaksi TLM</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada arsitektur standar UVM (IEEE Std 1800.2-2020) berbasis SystemVerilog—meliputi hierarki komponen, fase eksekusi, mekanisme `factory`/`config_db`, serta alur `sequence` dan TLM *analysis port*.</p>

  <details>
  <summary><h3>A. Arsitektur Hierarki UVM (`uvm_test`, `uvm_env`, `uvm_agent`, `driver`, `monitor`, `scoreboard`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan peran setiap blok bangunan standar UVM dan bagaimana mereka tersusun dalam pohon komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kelas transaksi (`uvm_object`/`uvm_sequence_item`) dari kelas komponen hierarkis (`uvm_component`) serta menyusun struktur `uvm_env` dan `uvm_agent` aktif/pasif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua akar hierarki UVM: `uvm_object` (dinamis berumur pendek seperti `uvm_sequence_item` dan `uvm_sequence`) vs `uvm_component` (statis sepanjang simulasi seperti `uvm_driver`, `uvm_monitor`, `uvm_scoreboard`).</li>
    <li>Struktur `uvm_agent`: mode `UVM_ACTIVE` (memiliki `sequencer` + `driver` + `monitor`) vs mode `UVM_PASSIVE` (hanya `monitor`, dipakai untuk memantau bus internal atau saat IP lain menjadi penggerak).</li>
    <li>Peran `uvm_env` (menggabungkan banyak agent + scoreboard + coverage) dan `uvm_test` (memilih skenario dan konfigurasi spesifik).</li>
    <li>Rujukan utama: IEEE Std 1800.2-2020 (§4, §13); Spear &amp; Tumbush (2012), Bab 11 (pengantar metodologi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`uvm_agent` adalah kontainer komponen verifikasi yang dapat digunakan ulang untuk satu antarmuka protokol spesifik, yang membungkus `uvm_sequencer`, `uvm_driver`, dan `uvm_monitor` dengan dukungan konfigurasi aktif atau pasif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hierarki penyusunan UVM selalu membentuk pohon berakar tunggal `uvm_root` (`uvm_top`): `uvm_test` $\rightarrow$ `uvm_env` $\rightarrow$ `{uvm_agent_i, uvm_scoreboard}`, dengan setiap `uvm_component` menerima argumen `(string name, uvm_component parent)` pada konstruktornya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada verifikasi sistem SoC yang memiliki master CPU dan slave SPI, `spi_agent` dikonfigurasi sebagai `UVM_PASSIVE` (hanya memantau pin SPI untuk diberikan ke scoreboard), sedangkan pada unit-level testbench modul SPI itu sendiri, `spi_agent` yang sama diset `UVM_ACTIVE` untuk menggerakkan stimulus ke DUT tanpa menulis ulang satu baris pun kode agent! Latihan: Gambarkan pohon komponen UVM untuk testbench *Dual-Port RAM* dengan 1 agen tulis aktif, 1 agen baca aktif, dan 1 scoreboard pembanding.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Register Abstraction Layer (RAL) UVM secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menaikkan pola OOP Bab 14 ke kerangka standar industri IEEE 1800.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan kelas `uvm_sequence_item` (transaksi) dari `uvm_component` atau sebaliknya, yang merusak fase UVM dan pengelolaan memori simulasi.</p>

  </details>

  <details>
  <summary><h3>B. Siklus Hidup UVM Phases (`build_phase`, `connect_phase`, `run_phase`, `report_phase`)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mekanisme sinkronisasi otomatis antar-komponen UVM melalui fase eksekusi berurutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan pembuatan objek, penyambungan port TLM, eksekusi stimulus berwaktu, dan pelaporan hasil ke dalam fase UVM yang tepat beserta pengendalian `objection`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase konstruksi nol-waktu (top-down): `build_phase` (membuat sub-komponen dengan `create()` dan mengambil konfigurasi).</li>
    <li>Fase penyambungan nol-waktu (bottom-up): `connect_phase` (menyambungkan port TLM `driver.seq_item_port.connect(sequencer.seq_item_export)`).</li>
    <li>Fase berwaktu (*task*, berjalan paralel di seluruh komponen): `run_phase` (menjalankan stimulus dan pemantauan bus).</li>
    <li>Mekanisme `phase.raise_objection(this)` dan `phase.drop_objection(this)` di `uvm_test` agar simulasi tidak langsung berhenti pada $t = 0$.</li>
    <li>Fase penutupan nol-waktu (bottom-up): `extract_phase`, `check_phase`, `report_phase`.</li>
    <li>Rujukan utama: IEEE Computer Society (2020) — IEEE Std 1800.2-2020 (§9).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UVM Phases adalah mesin keadaan sinkronisasi terstandar yang mengatur urutan eksekusi seluruh `uvm_component` mulai dari pembangunan struktur statis, penyambungan antarkomponen, simulasi paralel, hingga pelaporan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan eksekusi `run_phase`: simulator menjaga `run_phase` tetap berjalan selama jumlah *objection* aktif $N_{\text{obj}} > 0$. Begitu `drop_objection` terakhir menurunkan $N_{\text{obj}}$ menjadi $0$ (setelah *drain time* bila diset), UVM menghentikan seluruh proses di `run_phase` dan berpindah ke `extract_phase`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam `my_test::run_phase(uvm_phase phase)`: `phase.raise_objection(this); seq.start(env.agent.sqr); #100ns; phase.drop_objection(this);`. Jika `raise_objection` lupa dipanggil, `run_phase` langsung berakhir pada waktu $t = 0\text{ ns}$ sebelum satu pun transaksi sempat dikirim ke DUT! Latihan: Jelaskan mengapa penyambungan port TLM dilakukan pada `connect_phase`, bukan di dalam `build_phase`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sub-fase `run_phase` (`reset_phase`, `configure_phase`, `main_phase`, `shutdown_phase`) secara terpisah karena praktik standar menyarankan bertahan di `run_phase` tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka waktu eksekusi bagi seluruh mekanisme TLM dan `sequence` di Subbab 17.C–17.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil `raise_objection`/`drop_objection` di dalam `forever` loop pada setiap transaksi di `driver` atau `monitor` (memperlambat simulasi drastis dan berisiko menggantung), alih-alih hanya di `test` atau `sequence` tingkat atas.</p>

  </details>

  <details>
  <summary><h3>C. UVM Factory (`uvm_factory`), Makro Registrasi, dan `uvm_config_db`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah dua mekanisme utama yang membuat testbench UVM fleksibel dan dapat dikonfigurasi ulang tanpa menyunting kode komponen inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftarkan kelas ke UVM Factory menggunakan makro `` `uvm_component_utils `` / `` `uvm_object_utils ``, melakukan `type_override`, dan meneruskan `virtual interface` lewat `uvm_config_db`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Registrasi Factory (`` `uvm_component_utils(MyDriver) `` dan `` `uvm_object_utils(MyTx) ``) dan pembuatan objek wajib lewat `MyDriver::type_id::create("drv", this)` (bukan `new()` langsung!).</li>
    <li>Polymorphic override via Factory: `set_type_override_by_type(MyTx::get_type(), ErrTx::get_type());` di dalam `uvm_test` untuk menyuntikkan paket error tanpa mengubah `sequence` atau `env`.</li>
    <li>Meneruskan `virtual interface` dari `tb_top` ke `uvm_driver`/`uvm_monitor` menggunakan `uvm_config_db #(virtual my_if)::set(null, "uvm_test_top.env.agent*", "vif", u_if);` dan `uvm_config_db::get(...)`.</li>
    <li>Rujukan utama: IEEE Computer Society (2020) — IEEE Std 1800.2-2020 (§8, §12).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UVM Factory adalah implementasi pola desain *Abstract Factory* terpusat yang memungkinkan `uvm_test` mengganti tipe objek atau komponen yang diciptakan oleh sub-komponen di bawahnya pada waktu elaborasi/build tanpa memodifikasi kode sumber komponen tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `env` memanggil `MyTx::type_id::create("tx")`, Factory memeriksa tabel *override* berdasarkan tipe dan hierarki jalur instance; bila ada *override* ke `ErrTx`, Factory mengembalikan objek bertipe `ErrTx` yang kompatibel secara polimorfis dengan handle `MyTx`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di modul `tb_top`: `initial begin uvm_config_db #(virtual uart_if)::set(null, "uvm_test_top*", "vif", u_uart_if); run_test("uart_base_test"); end`. Di `uart_driver::build_phase`: `if (!uvm_config_db #(virtual uart_if)::get(this, "", "vif", vif)) `uvm_fatal("NOVIF", "Virtual interface gagal diambil!");`. Untuk tes injeksi error, `uart_err_test` cukup menambahkan `MyTx::type_id::set_type_override(ErrTx::get_type());` sebelum `super.build_phase`. Latihan: Tulis panggilan `uvm_config_db::set` dan `get` untuk meneruskan objek konfigurasi `uart_cfg` dari `uart_base_test` hanya ke `env.agent0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `uvm_resource_db` tingkat rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menggantikan pengoperan `vif` manual di Bab 14.E dengan mekanisme konfigurasi standar UVM.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat sub-komponen memakai `drv = new("drv", this);` alih-alih `MyDriver::type_id::create("drv", this);`, yang memutus kemampuan UVM Factory untuk melakukan *override*.</p>

  </details>

  <details>
  <summary><h3>D. Alur `uvm_sequence_item`, `uvm_sequence`, dan Jabat-Tangan `uvm_sequencer`–`uvm_driver`</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana stimulus tingkat transaksi dihasilkan secara dinamis oleh `sequence` dan dikonversi menjadi sinyal pin oleh `driver`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kelas `uvm_sequence` dengan `start_item`/`finish_item` dan loop `seq_item_port.get_next_item`/`item_done` di dalam `uvm_driver`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan tanggung jawab: `uvm_sequence` menentukan *apa* yang dikirim (skenario &amp; constraint), `uvm_sequencer` mengatur arbitrase antrean, dan `uvm_driver` menentukan *bagaimana* sinyal pin digerakkan.</li>
    <li>Protokol di dalam `uvm_sequence::body()`: `req = MyTx::type_id::create("req"); start_item(req); assert(req.randomize() with {...}); finish_item(req);`.</li>
    <li>Protokol di dalam `uvm_driver::run_phase()`: `forever begin seq_item_port.get_next_item(req); drive_pin(req); seq_item_port.item_done(); end`.</li>
    <li>Penggunaan *Virtual Sequence* untuk mengoordinasikan beberapa `sequencer` berbeda secara serentak.</li>
    <li>Rujukan utama: IEEE Computer Society (2020) — IEEE Std 1800.2-2020 (§14–§15).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`uvm_sequence` adalah objek prosedural berwaktu yang membangkitkan aliran `uvm_sequence_item` dan mengirimkannya melalui `uvm_sequencer` ke `uvm_driver` menggunakan mekanisme jabat-tangan tarik (*pull-based handshake*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan sinkronisasi jabat-tangan 1 item transaksi: (1) Driver memanggil `get_next_item(req)` (blokir hingga ada item); (2) Sequence memanggil `start_item(req)` (mendapat izin sequencer); (3) Sequence melakukan `.randomize()` tepat sebelum pengiriman (*just-in-time randomization*) lalu `finish_item(req)`; (4) Driver menggerakkan pin DUT lalu memanggil `item_done()` untuk membebaskan `finish_item`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `class burst_seq extends uvm_sequence #(AxiTx); ... task body(); repeat (10) begin `uvm_do_with(req, { len == 4; }) end endtask endclass` (atau secara eksplisit `start_item`/`randomize`/`finish_item` yang lebih mudah di-debug). Keunggulan *just-in-time randomization* adalah constraint dapat bergantung pada status DUT terkini saat `start_item` kembali! Latihan: Jelaskan apa yang terjadi pada simulasi apabila `driver` lupa memanggil `seq_item_port.item_done()` setelah menggerakkan satu transaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas `response` kembali (`put_response`/`get_response`) untuk protokol *pipelined out-of-order* secara mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pola Generator–Driver dari Bab 14 menjadi standar UVM.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan `.randomize()` terhadap seluruh 1.000 transaksi di dalam array sebelum loop pengiriman dimulai, alih-alih membiarkan `start_item` melakukan *late randomization* sesuai kondisi bus aktual.</p>

  </details>

  <details>
  <summary><h3>E. Komunikasi TLM (`uvm_analysis_port`, `uvm_tlm_analysis_fifo`) ke Monitor, Scoreboard, dan Coverage</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mekanisme *publish-subscribe* TLM yang menghubungkan `uvm_monitor` ke `uvm_scoreboard` dan `uvm_subscriber` coverage.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan `uvm_analysis_port`, memanggil `.write(tx)` dari monitor, dan menerima transaksi pada `scoreboard` dan `coverage collector`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola *broadcast* satu-ke-banyak (*one-to-many*): satu `uvm_analysis_port #(MyTx) ap;` di dalam `uvm_monitor` dapat terhubung ke beberapa penerima sekaligus (`scoreboard` + `coverage_subscriber`).</li>
    <li>Penggunaan `uvm_tlm_analysis_fifo #(MyTx)` di dalam `uvm_scoreboard` untuk menampung transaksi dari dua monitor berbeda (misalnya monitor input vs monitor output) secara asinkron.</li>
    <li>Metode `ap.write(tx_clone);` pada monitor (wajib melakukan `.clone()` jika objek `tx` dipakai ulang di loop monitor!).</li>
    <li>Rujukan utama: IEEE Std 1800.2-2020 (§12, §13); Spear &amp; Tumbush (2012), Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`uvm_analysis_port` adalah antarmuka komunikasi TLM (*Transaction-Level Modeling*) non-blokir satu arah yang menyiarkan salinan transaksi dari satu komponen produsen (seperti monitor) ke nol, satu, atau banyak komponen konsumen (`uvm_analysis_imp` / `uvm_tlm_analysis_fifo`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika monitor memiliki $1$ `analysis_port` yang terhubung ke $M$ pelanggan (`scoreboard` + `coverage` + `logger`), satu kali pemanggilan `ap.write(tx)` secara sinkron (nol waktu simulasi) mengeksekusi fungsi `write()` pada seluruh $M$ pelanggan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam `my_monitor::run_phase`: `forever begin collect_tx(tx); $cast(tx_copy, tx.clone()); ap.write(tx_copy); end`. Di `my_env::connect_phase`: `agent.mon.ap.connect(sb.in_fifo.analysis_export); agent.mon.ap.connect(cov.analysis_export);`. Di `my_scoreboard`, dua `uvm_tlm_analysis_fifo` (`exp_fifo` dan `act_fifo`) mengambil data dengan `exp_fifo.get(exp_tx); act_fifo.get(act_tx);` lalu memanggil `if (!exp_tx.compare(act_tx)) `uvm_error(...)`. Latihan: Jelaskan bug yang muncul jika monitor memakai satu objek `tx` yang sama berulang kali di loop tanpa `tx.clone()` sebelum `ap.write(tx)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas TLM-2.0 *generic payload* dan *blocking/non-blocking transport* untuk pemodelan SystemC.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan arsitektur UVM Bab 17 dengan menyambungkan seluruh komponen verifikasi secara bersih.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat `uvm_analysis_port` di monitor lalu lupa memanggil `ap = new("ap", this);` di `build_phase` atau konstruktor, sehingga memicu *null handle* saat `connect_phase`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Simulasi Lintas-Bahasa (Mixed-Language), Direct Programming Interface (DPI-C), dan Alur Linting HDL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada integrasi proyek dunia nyata yang menggabungkan modul Verilog/SystemVerilog dan VHDL, pemanggilan kode C/C++ via DPI-C untuk *golden model*, serta verifikasi statik (*linting*) pada alur CI/CD.</p>

  <details>
  <summary><h3>A. Simulasi Campuran (Mixed-Language): Instansiasi VHDL di dalam SystemVerilog dan Sebaliknya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan aturan pemetaan tipe port dan parameter ketika proyek mengintegrasikan IP warisan VHDL bersama kode SystemVerilog.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menginstansiasi entitas VHDL di dalam modul SystemVerilog (dan sebaliknya) beserta aturan pencocokan tipe port dan parameter/generic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa alat simulasi/sintesis modern (Questa, VCS, Xcelium, Vivado) mendukung simulasi campuran di batas instansiasi modul/entitas.</li>
    <li>Pemetaan tipe port yang didukung lintas-bahasa: `std_logic` <-> `logic`/`wire`, `std_logic_vector(N-1 downto 0)` <-> `logic [N-1:0]`, `integer` <-> `int`/`parameter`.</li>
    <li>Tipe yang TIDAK dapat langsung melintasi batas bahasa di sebagian besar alat: `struct`/`record`, `enum` pengguna, *unpacked array* multi-dimensi, dan `interface` SV (harus diratakan ke vektor bit di pembungkus *wrapper*).</li>
    <li>Rujukan utama: Sutherland, Davidmann, &amp; Flake (2010), Bab 11; Ashenden (2008), Bab 19.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mixed-language simulation adalah kemampuan simulator HDL tunggal untuk mengelaborasi dan mensimulasikan desain hierarkis yang sebagian unitnya ditulis dalam Verilog/SystemVerilog dan sebagian lainnya dalam VHDL pada satu antrean waktu simulasi yang sinkron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemetaan indeks vektor lintas-bahasa: port VHDL `d : in std_logic_vector(7 downto 0)` atau `(0 to 7)` selalu dipetakan secara posisional dari kiri ke kanan (indeks paling kiri ke MSB `logic [7:0]`, indeks paling kanan ke LSB `0`), terlepas dari angka indeksnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menginstansiasi IP VHDL `entity crc32_core is generic (POLY : std_logic_vector(31 downto 0)); port (clk : in std_logic; din : in std_logic_vector(7 downto 0); crc : out std_logic_vector(31 downto 0)); end entity;` di dalam `top.sv`, cukup ditulis `crc32_core #(.POLY(32'h04C1_1DB7)) u_crc (.clk(clk), .din(data_byte), .crc(crc_val));` (pada simulator mixed-language yang sudah mengompilasi `crc32_core` ke pustaka `work`). Jika `crc32_core` memiliki port bertipe `record`, buatlah berkas `crc32_wrap.vhd` yang meratakan record tersebut menjadi `std_logic_vector`. Latihan: Identifikasi 3 tipe port pada proyek campuran yang wajib diratakan melalui modul *wrapper* sebelum disambungkan antara VHDL dan SystemVerilog.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas flag CLI spesifik tiap simulator berpemilik untuk opsi *mixed-language*.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani seluruh materi Verilog/SV dan VHDL sepanjang Bab 1–17 ke dalam proyek integrasi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghubungkan `interface` SystemVerilog secara langsung ke `entity` VHDL, yang tidak didukung di batas lintas-bahasa.</p>

  </details>

  <details>
  <summary><h3>B. Direct Programming Interface (DPI-C) SystemVerilog untuk Golden Model C/C++</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas antarmuka standar IEEE 1800 DPI-C yang menggantikan PLI/VPI lama untuk menghubungkan testbench SystemVerilog dengan model referensi C/C++.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan `import "DPI-C"` di SystemVerilog, memetakan tipe data SV ke tipe C (`svLogicVecVal`, `int`, `chandle`), dan mengintegrasikan *golden model* C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan DPI-C atas PLI/VPI lama: pemanggilan fungsi C langsung seperti fungsi SV biasa tanpa boilerplate registrasi callback yang rumit.</li>
    <li>Dua arah DPI-C: `import "DPI-C" function int c_crc32(input byte data[], input int len);` (SV memanggil C) dan `export "DPI-C" task sv_write_bus;` (C memanggil SV).</li>
    <li>Pemetaan tipe: tipe 2-state (`int`, `byte`, `bit`) dipetakan langsung ke `int`/`uint8_t` C, sedangkan tipe 4-state (`logic`) memakai header standar `<svdpi.h>` (`svLogicVecVal`).</li>
    <li>Penggunaan `chandle` untuk menyimpan pointer struktur C/C++ di sisi SystemVerilog.</li>
    <li>Rujukan utama: IEEE Std 1800-2023 (§35 &amp; Lampiran I `svdpi.h`); Spear &amp; Tumbush (2012), Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DPI-C (*Direct Programming Interface*) adalah antarmuka bahasa asing bawaan SystemVerilog yang memungkinkan pertukaran data dan pemanggilan fungsi secara langsung antara kode verifikasi SystemVerilog dan fungsi yang dikompilasi dalam bahasa C/C++.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tipe 2-state `bit [31:0]` atau `int`, overhead pemanggilan DPI-C mendekati pemanggilan fungsi C biasa ($O(1)$ tanpa alokasi VPI handle); untuk vektor 4-state `logic [W-1:0]`, pustaka `<svdpi.h>` menyandikan tiap grup 32-bit sebagai pasangan `(aval, bval)` di dalam `svLogicVecVal`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tes enkripsi AES-128 memanggil pustaka referensi OpenSSL/C di dalam scoreboard SystemVerilog: di SV ditulis `import "DPI-C" function void aes128_ref(input byte key[16], input byte pt[16], output byte ct[16]);`. Di berkas `aes_dpi.c`: `#include "svdpi.h"` dan `void aes128_ref(const char* key, const char* pt, char* ct) { ... }`. Simulator mengompilasi kedua berkas dan menautkannya secara otomatis. Latihan: Tulis deklarasi `import "DPI-C"` dan prototipe fungsi C yang sesuai untuk menghitung checksum 16-bit dari larik dinamis `bit [7:0] payload[]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas VPI (*Verilog Procedural Interface*) tingkat rendah untuk penulisan plugin EDA.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep *golden reference model* dari Bab 13.D untuk algoritma kompleks (DSP, kriptografi, kompresi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tipe `logic` pada parameter fungsi `import "DPI-C"` lalu membacanya di kode C seolah-olah tipe `uint32_t` biasa tanpa menyertakan `#include "svdpi.h"` dan membaca `aval`/`bval`.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Linting HDL (Verilator, SpyGlass, GHDL): Menangkap Bug Sebelum Simulasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada analisis statik (*linting*) kode HDL untuk mendeteksi bug tersembunyi tanpa menjalankan simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaktifkan flag *lint* ketat (seperti `verilator --lint-only -Wall`) serta menafsirkan dan memperbaiki peringatan kritis *linter*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori pelanggaran kritis yang ditangkap *linter*: *width mismatch* (`WIDTHEXPAND`/`WIDTHTRUNC`), *unintended latch* (`LATCH`), *combinational loop* (`UNOPTFLAT`), *unused/undriven signal*, dan *blocking in sequential* (`BLKSEQ`).</li>
    <li>Mengapa `-Wall` (atau *rule deck* ASIC) harus dijalankan di setiap commit CI/CD sebelum simulasi panjang dimulai.</li>
    <li>Penanganan *waiver* (pengecualian sadar): kapan boleh membungkam peringatan lokal (`/* verilator lint_off WIDTH */ ... /* verilator lint_on WIDTH */`) disertai komentar alasan teknis.</li>
    <li>Rujukan utama: Sutherland (2017), Bab 1 &amp; Bab 4–7; Bergeron (2003), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HDL Linting adalah analisis statik kode sumber RTL pada tingkat pohon sintaksis abstrak (AST) dan graf aliran sinyal untuk mendeteksi potensi cacat sintesis, ketidakcocokan lebar bit, loop kombinasional, dan bahaya portabilitas sebelum simulasi maupun sintesis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kode RTL memiliki $N_{\text{warn}}$ peringatan *linter* pada konfigurasi `-Wall`, kebijakan *zero-warning* mensyaratkan $N_{\text{warn, unwaived}} = 0$ sebagai gerbang wajib (*merge gate*) sebelum berkas masuk ke repositori utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjalankan `verilator --lint-only -Wall uart_rx.sv` langsung menangkap baris `if (cnt == 100)` ketika `cnt` bertipe `logic [6:0]` (`100` bertipe 32-bit int -> `WIDTH` warning), dan menangkap `always_comb if (en) y = d;` sebagai `LATCH` error. Memperbaiki `100` menjadi `7'd100` dan menambah `else y = '0;` langsung membersihkan keduanya. Latihan: Sebutkan arti dari empat kode peringatan *linter* berikut (`WIDTH`, `LATCH`, `BLKSEQ`, `UNDRIVEN`) dan tuliskan contoh 1-baris kode yang memicu masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi aturan *CDC structural linting* (telah dibahas konsepnya di Buku 03, Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kualitas otomatis untuk seluruh aturan penyandian yang dipelajari di Bab 3–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh pragma `lint_off` secara global di awal berkas untuk membungkam seluruh peringatan `WIDTH`, yang justru menutup bug pemotongan alamat nyata di bagian lain modul.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi Antarmuka HDL, Komentar Terstruktur, dan Pemformatan Kode Standar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas standar dokumentasi di dalam berkas HDL agar modul IP dapat dipahami, diaudit, dan digunakan ulang oleh tim lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun header dokumentasi modul, tabel parameter/port, dan komentar niat desain (*design intent*) sesuai praktik rekayasa perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Informasi wajib pada header berkas HDL: nama modul, deskripsi fungsi, daftar parameter beserta rentang sah, domain clock dan polaritas reset, serta asumsi latensi.</li>
    <li>Komentar yang menjelaskan *mengapa* (misalnya alasan penambahan 1 register pipeline atau syarat *backpressure*), bukan mengulang *apa* yang sudah jelas dari sintaksis.</li>
    <li>Konsistensi indentasi, penyelarasan kolom port, dan pemformatan otomatis (*formatter* seperti `verible-verilog-format` atau `vsg` untuk VHDL).</li>
    <li>Rujukan utama: Bergeron (2003), Bab 2; Chu (2008), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi antarmuka HDL adalah keterangan terstruktur di dalam berkas sumber yang mendefinisikan kontrak waktu (latensi, *throughput*, jabat-tangan), asumsi clock/reset, dan rentang nilai sah parameter agar pengguna IP tidak perlu membaca seluruh logika internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah blok komentar antarmuka IP yang lengkap minimal mendokumentasikan 4 dimensi kontrak: (1) Domain clock &amp; reset; (2) Latensi siklus dari masukan valid ke keluaran valid ($L$ siklus); (3) Dukungan *backpressure* (`ready` ya/tidak); (4) Batasan nilai `parameter`/`generic`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada header `spi_master.sv`, menuliskan `// Latensi: 1 siklus setelah tx_valid &amp;&amp; tx_ready; SCLK_DIV wajib genap >= 2` langsung mencegah pengguna luar mengisi `SCLK_DIV = 1` yang dapat mematahkan pembagi clock 50% duty cycle. Latihan: Tulis blok komentar header kontrak antarmuka lengkap untuk modul `sync_fifo` berparameter `DATA_W` dan `DEPTH` (tulis mode FWFT vs standar, latensi baca, dan syarat `DEPTH` pangkat dua).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat pembangkit dokumen otomatis tertentu di luar prinsip kontrak antarmuka.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konvensi penamaan dan organisasi berkas pada Subbab 12.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah perilaku latensi atau polaritas reset di dalam kode RTL tanpa memperbarui deskripsi kontrak di header komentar modul.</p>

  </details>

  <details>
  <summary><h3>E. Checklist Transisi dari Kode HDL Terverifikasi Menuju Sintesis Logika dan Analisis Timing</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup ini merangkum daftar periksa lengkap sebelum menyerahkan berkas RTL Verilog/SystemVerilog/VHDL yang telah lulus verifikasi ke tahap sintesis logika dan STA.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit kesiapan menyeluruh (*RTL sign-off checklist*) terhadap proyek HDL sebelum memasuki tahap sintesis (Buku 05) dan Static Timing Analysis (Buku 06).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist bahasa &amp; lint: nol `implicit net` (`` `default_nettype none ``), nol *latch* tak disengaja, nol *blocking* di `always_ff`, nol *non-blocking* di `always_comb`, dan 0 unwaived lint warnings.</li>
    <li>Checklist tipe &amp; aritmetika: lebar bit eksplisit di ekspresi dan literal, bebas pencampuran `signed`/`unsigned` tak sadar, serta pemakaian `IEEE.numeric_std` di VHDL.</li>
    <li>Checklist verifikasi: seluruh tes *self-checking* lulus (`err_cnt == 0`), seluruh `assert property` SVA bebas kegagalan, *code &amp; functional coverage* memenuhi target, serta simulasi campuran/DPI-C bersih.</li>
    <li>Jembatan ke tahap hilir: ekspor daftar berkas `rtl_filelist.f` bersih untuk sintesis logika dan *technology mapping* (Buku 05) serta penulisan batasan waktu SDC untuk analisis timing (Buku 06).</li>
    <li>Rujukan utama: Sutherland (2017), Bab 1 &amp; Lampiran; Bergeron (2003), Bab 1–2; Chu (2008), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RTL Sign-Off Checklist adalah gerbang verifikasi akhir sebelum sintesis penuh yang memastikan kode HDL secara struktural siap-sintesis, bersih dari peringatan lint, dan telah lolos regresi verifikasi fungsional serta assertions.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi siap-sintesis penuh terpenuhi jika dan hanya jika empat gerbang lulus serentak: $\text{Lint}_{\text{unwaived}} = 0 \land \text{Sim\_Err} = 0 \land \text{SVA\_Fail} = 0 \land (C_{\text{func}} \ge \text{Target})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menyerahkan modul `risc_v_core` ke tim sintesis, insinyur RTL menjalankan skrip `run_signoff.sh` yang mengeksekusi: (1) `verilator --lint-only -Wall -f rtl_filelist.f` -> 0 warning; (2) regresi 50 seed UVM dengan SVA aktif -> 50/50 PASS, *functional coverage* 100%, *code coverage* 99,2%; (3) verifikasi bahwa `rtl_filelist.f` tidak mencantumkan berkas testbench atau `initial` non-sintesis. Latihan: Susun daftar periksa audit 8 poin untuk meninjau berkas `uart_tx.vhd` baru dari rekan tim sebelum diizinkan masuk ke branch utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelaksanaan sintesis logika Yosys/Design Compiler (Buku 05), Static Timing Analysis PrimeTime (Buku 06), implementasi FPGA (Buku 07), maupun physical design GDSII (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 04 sebagai jembatan langsung menuju Sintesis Logika dan Technology Mapping pada Buku 05.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan berkas RTL ke tahap sintesis hanya karena simulasi satu kasus uji sederhana tampak berjalan di gelombang, tanpa menjalankan *linting*, pemeriksaan tipe/lebar bit, dan regresi *self-checking*.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Ashenden, P. J. (2008). The Designer's Guide to VHDL (3rd ed.). Morgan Kaufmann. ISBN 978-0-12-088785-9.</li>
  <li>Bergeron, J. (2003). Writing Testbenches: Functional Verification of HDL Models (2nd ed.). Kluwer Academic Publishers / Springer. ISBN 978-1-4613-5012-5.</li>
  <li>Chu, P. P. (2008). FPGA Prototyping by Verilog Examples: Xilinx Spartan-3 Version. John Wiley &amp; Sons. ISBN 978-0-470-18532-2.</li>
  <li>Cummings, C. E. (2000). "Nonblocking Assignments in Verilog Synthesis, Coding Styles That Kill!" SNUG San Jose 2000 (Synopsys Users Group), pp. 1–24.</li>
  <li>Cummings, C. E., Mills, D., &amp; Golson, S. (2003). "Asynchronous &amp; Synchronous Reset Design Techniques — Part Deux." SNUG Boston 2003 (Synopsys Users Group), pp. 1–28.</li>
  <li>Cummings, C. E., &amp; Salz, A. (2006). "SystemVerilog Event Regions, Race Avoidance &amp; Guidelines." SNUG Boston 2006 (Synopsys Users Group), pp. 1–42.</li>
  <li>Harris, S. L., &amp; Harris, D. M. (2021). Digital Design and Computer Architecture: RISC-V Edition. Morgan Kaufmann / Elsevier. ISBN 978-0-12-820064-3.</li>
  <li>IEEE Computer Society. (2006). IEEE Standard for Verilog Hardware Description Language (IEEE Std 1364-2005). IEEE. ISBN 0-7381-4850-4.</li>
  <li>IEEE Computer Society. (2019). IEEE Standard for VHDL Language Reference Manual (IEEE Std 1076-2019, Revision of IEEE Std 1076-2008). IEEE.</li>
  <li>IEEE Computer Society. (2020). IEEE Standard for Universal Verification Methodology Language Reference Manual (IEEE Std 1800.2-2020). IEEE.</li>
  <li>IEEE Computer Society. (2024). IEEE Standard for SystemVerilog—Unified Hardware Design, Specification, and Verification Language (IEEE Std 1800-2023, Revision of IEEE Std 1800-2017). IEEE.</li>
  <li>Palnitkar, S. (2003). Verilog HDL: A Guide to Digital Design and Synthesis (2nd ed.). Prentice Hall PTR. ISBN 0-13-044911-3.</li>
  <li>Pedroni, V. A. (2010). Circuit Design and Simulation with VHDL (2nd ed.). MIT Press. ISBN 978-0-262-28890-3.</li>
  <li>Spear, C., &amp; Tumbush, G. (2012). SystemVerilog for Verification: A Guide to Learning the Testbench Language Features (3rd ed.). Springer. ISBN 978-1-4614-0714-0.</li>
  <li>Sutherland, S. (2017). RTL Modeling with SystemVerilog for Simulation and Synthesis: Using SystemVerilog for ASIC and FPGA Design. Sutherland HDL / CreateSpace. ISBN 978-1-5467-7634-5.</li>
  <li>Sutherland, S., Davidmann, S., &amp; Flake, P. (2010). SystemVerilog for Design: A Guide to Using SystemVerilog for Hardware Design and Modeling (2nd ed.). Springer. ISBN 978-1-4419-4125-1.</li>
  <li>Sutherland, S., &amp; Mills, D. (2006). Verilog and SystemVerilog Gotchas: 101 Common Coding Errors and How to Avoid Them. Springer. ISBN 978-0-387-71714-2.</li>
</ul>
