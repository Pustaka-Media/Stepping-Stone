<h1>PLA, PAL, dan CPLD: Logika Terprogram</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> PLA (programmable logic array); PAL (programmable array logic); CPLD; GAL; fuse/antifuse; aplikasi decoder dan state machine. TIDAK membahas FPGA (dibahas di rumpun Desain IC Digital, VLSI, dan FPGA (Elektronika, Semikonduktor, dan Mikroelektronika))</p>

<details>
<summary><h2>Bab 1: Taksonomi dan Kedudukan Perangkat Logika Terprogram (PLD)</h2></summary>

<p><strong>Catatan:</strong> Evolusi logika diskrit TTL 74xx menuju SPLD (PROM, PLA, PAL, GAL) dan CPLD, serta penegasan batas terhadap FPGA. Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <details>
  <summary><h3>A. Keterbatasan gerbang logika diskrit (SSI/MSI) pada desain sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan jumlah IC, luas PCB, dan daya saat mengganti beberapa IC 74xx dengan satu chip PLD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keterbatasan gerbang logika diskrit (SSI/MSI) pada desain sistem pada Bab 1 (Taksonomi dan Kedudukan Perangkat Logika Terprogram (PLD)) (melibatkan GAL22V10, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keterbatasan gerbang logika diskrit (ssi/msi) pada desain sistem</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keterbatasan gerbang logika diskrit (ssi/msi) pada desain sistem (acuan numerik: 96 pin, 24 pin, 75%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keterbatasan gerbang logika diskrit (ssi/msi) pada desain sistem</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem glue logic diskrit (AND, OR, Inverter, decoder, latch) memakan banyak paket DIP/SOIC, memperpanjang jalur PCB, dan menambah titik kegagalan solder. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio konsolidasi = jumlah_IC_diskrit / jumlah_PLD; pengurangan pin solder = total_pin_diskrit − pin_PLD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu rangkaian dekoder alamat + arbitrase bus menggunakan 6 IC 74HCxx (total 84–96 pin solder, konsumsi tipikal ~12 mW + ruang PCB besar). Seluruh logika tersebut muat dalam 1 chip GAL22V10 (24 pin). Jumlah pin solder berkurang 75%! Latihan: (1) Hitung penghematan jumlah IC jika 10 chip 74LSxx diganti satu EPM3064A. (2) Sebutkan dua risiko reliabilitas jalur PCB panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau konsolidasi logika lem (glue logic) skala kecil hingga menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi dasar mempelajari seluruh keluarga PLA, PAL, GAL, dan CPLD. Bahasan ini dilanjutkan menuju "Peta keluarga PLD: PROM, PLA, PAL, GAL, dan CPLD".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua IC logika terprogram selalu memerlukan baterai cadangan atau memori konfigurasi eksternal.</p>

  </details>

  <details>
  <summary><h3>B. Peta keluarga PLD: PROM, PLA, PAL, GAL, dan CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan struktur matriks AND dan OR (tetap vs terprogram) pada PROM, PLA, PAL, dan CPLD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Peta keluarga PLD: PROM, PLA, PAL, GAL, dan CPLD pada Bab 1 (Taksonomi dan Kedudukan Perangkat Logika Terprogram (PLD)) (melibatkan PLA, PAL, GAL, CPLD, EEPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada peta keluarga pld: prom, pla, pal, gal, dan cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada peta keluarga pld: prom, pla, pal, gal, dan cpld</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait peta keluarga pld: prom, pla, pal, gal, dan cpld</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PROM: AND tetap, OR terprogram. PAL: AND terprogram, OR tetap. PLA: keduanya terprogram. GAL: evolusi EEPROM dari PAL dengan Output Logic Macrocell (OLMC). CPLD: kumpulan banyak blok PAL/PLA saling terhubung. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fleksibilitas pemetaan meningkat dari PROM → PAL → PLA → CPLD; kepadatan pin-ke-pin delay tercepat tetap pada arsitektur SPLD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengimplementasikan 4 fungsi Boolean masing-masing dengan 3 minterm berbeda yang berbagi 5 product term bersama, PLA cukup memprogram 5 baris AND unik, sedangkan PROM 4-masukan memaksa alokasi penuh 16 baris. Latihan: (1) Lengkapi tabel tetap/terprogram untuk AND dan OR pada PROM, PAL, dan PLA. (2) Mengapa PAL lebih cepat dan murah dibanding PLA pada era bipolar?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur SRAM Look-Up Table (LUT) milik FPGA.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka pembanding utama yang dirujuk kembali di setiap bab buku ini. Bahasan ini dilanjutkan menuju "Bentuk baku Sum-of-Products (SOP) dan hubungan ke larik AND-OR".</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar definisi PAL dan PLA saat ditanya matriks mana yang tetap.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk baku Sum-of-Products (SOP) dan hubungan ke larik AND-OR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi ekspresi Boolean sembarang ke bentuk kanonik SOP dan menghitung jumlah product term minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Bentuk baku Sum-of-Products (SOP) dan hubungan ke larik AND-OR pada Bab 1 (Taksonomi dan Kedudukan Perangkat Logika Terprogram (PLD))</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada bentuk baku sum-of-products (sop) dan hubungan ke larik and-or</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada bentuk baku sum-of-products (sop) dan hubungan ke larik and-or</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait bentuk baku sum-of-products (sop) dan hubungan ke larik and-or</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi Boolean kombinasional dapat ditulis sebagai penjumlahan (OR) dari beberapa perkalian (AND) literal input asli maupun komplemennya: SOP dua tingkat. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F = Σ P_i, dengan tiap P_i adalah product term AND; kedalaman gerbang tetap = 2 tingkat (setelah inverter input).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi F = A(B + C') + B'C diuraikan menjadi SOP: F = AB + AC' + B'C. Terdapat 3 product term (PT): P1 = AB, P2 = AC', P3 = B'C. Jumlah jalur baris AND yang dipakai = 3. Latihan: (1) Ubah F = (A + B)(A' + C) menjadi bentuk SOP paling ringkas. (2) Mengapa SOP dua tingkat menjamin waktu tunda propagasi seragam?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup reduksi peta Karnaugh multi-variabel penuh atau metode Quine-McCluskey.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa dasar pemetaan fungsi logika ke dalam matriks PLA/PAL. Bahasan ini dilanjutkan menuju "Konsep reprogrammability: fuse, antifuse, EPROM, EEPROM, Flash".</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ekspresi tiga atau empat tingkat langsung ke PAL tanpa menguraikannya ke SOP.</p>

  </details>

  <details>
  <summary><h3>D. Konsep reprogrammability: fuse, antifuse, EPROM, EEPROM, Flash</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan teknologi sakelar fisik PLD berdasarkan sifat OTP terhadap kemampuan hapus-ulang elektrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konsep reprogrammability: fuse, antifuse, EPROM, EEPROM, Flash pada Bab 1 (Taksonomi dan Kedudukan Perangkat Logika Terprogram (PLD)) (melibatkan EPROM, EEPROM, PAL, OTP, GAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konsep reprogrammability: fuse, antifuse, eprom, eeprom, flash</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konsep reprogrammability: fuse, antifuse, eprom, eeprom, flash</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konsep reprogrammability: fuse, antifuse, eprom, eeprom, flash</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PAL awal memakai sekering Ti-W (OTP). GAL dan MAX 3000A memakai sel EEPROM/E2CMOS. CoolRunner-II memakai sel CMOS non-volatil terprogram lewat JTAG. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reusability: OTP = 1× program; E2CMOS/EEPROM (GAL22LV10, MAX 3000A) ≥ 100 siklus hapus/tulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tahap prototipe membutuhkan 12 kali revisi pinout dan persamaan logika. Jika memakai PAL OTP seharga Rp 15.000/unit, biaya chip = 12 × Rp 15.000 = Rp 180.000. Memakai 1 chip GAL22V10 reprogrammable (100 siklus) hanya membutuhkan satu keping untuk seluruh iterasi. Latihan: (1) Bandingkan ketahanan radiasi antifuse vs E2CMOS. (2) Kapan OTP fuse masih dipilih di sektor militer/dirgantara?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail tegangan dan fisika oksida dirinci di bab 6–7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknologi sel semikonduktor dengan kepraktisan rekayasa PLD. Bahasan ini dilanjutkan menuju "Batas cakupan buku: batas CPLD vs FPGA".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh perangkat berlabel CPLD bersifat volatil seperti FPGA SRAM.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan buku: batas CPLD vs FPGA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan CPLD non-volatil instant-on berbasis SOP dengan FPGA berbasis SRAM LUT untuk memilih platform yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Batas cakupan buku: batas CPLD vs FPGA pada Bab 1 (Taksonomi dan Kedudukan Perangkat Logika Terprogram (PLD)) (melibatkan CPLD, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada batas cakupan buku: batas cpld vs fpga</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada batas cakupan buku: batas cpld vs fpga (acuan numerik: 10 ns, 1 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait batas cakupan buku: batas cpld vs fpga</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPLD umumnya berkapasitas puluhan hingga ratusan makrocell (instant-on, deterministik pin-to-pin delay 4–10 ns). FPGA menyediakan ribuan hingga jutaan LUT dan blok DSP/RAM terdedikasi. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator pilihan: glue logic cepat &amp; instant-on ≤ 512 makrocell → CPLD; pemrosesan sinyal kompleks &amp; soft-core CPU → FPGA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motherboard server membutuhkan pengendali urutan daya (power sequencing) yang aktif kurang dari 1 ms tepat saat catu 3,3 V naik. CPLD instant-on langsung bekerja tanpa chip Flash boot eksternal, berbeda dengan FPGA SRAM yang harus memuat bitstream terlebih dahulu. Latihan: (1) Sebutkan dua keunggulan FPGA yang tidak dimiliki CPLD. (2) Mengapa pembahasan arsitektur FPGA dipisahkan ke rumpun Desain IC Digital, VLSI, dan FPGA?</p>

  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas arsitektur internal FPGA (dibahas di rumpun Desain IC Digital, VLSI, dan FPGA).</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan koridor yang tegas sepanjang 23 bab buku ini. Bahasan ini dilanjutkan menuju Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih FPGA mahal berkapasitas besar beserta Flash boot eksternal hanya untuk dekoder alamat 20-pin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aljabar Boolean Terapan dan Simplifikasi SOP untuk PLD</h2></summary>

<p><strong>Catatan:</strong> Teknik penyederhanaan ekspresi SOP, berbagi product term antar-keluaran (multi-output minimization), dan pemetaan polaritas aktif-tinggi/rendah. Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992).</p>

  <details>
  <summary><h3>A. Konvensi notasi array AND-OR terprogram pada skema PLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan menggambar simbol matriks titik silang (× untuk koneksi utuh, kosong untuk putus) pada diagram PLD standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konvensi notasi array AND-OR terprogram pada skema PLD pada Bab 2 (Aljabar Boolean Terapan dan Simplifikasi SOP untuk PLD) (melibatkan PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konvensi notasi array and-or terprogram pada skema pld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konvensi notasi array and-or terprogram pada skema pld</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konvensi notasi array and-or terprogram pada skema pld</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada skema PLD, satu garis horizontal melambangkan sebuah gerbang AND dengan banyak input; setiap persilangan dengan garis vertikal literal diberi tanda × bila terhubung. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu chip dengan n input dan p product term memiliki n × 2 × p titik silang potensial di bidang AND.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah blok PAL memiliki 8 input (16 garis vertikal true/komplemen) dan 8 product term. Jumlah titik silang bidang AND = 16 × 8 = 128 titik. Persamaan P1 = A·B'·C diberi 3 tanda × pada kolom A, B', dan C. Latihan: (1) Hitung jumlah titik silang bidang AND pada chip dengan 16 input dan 64 product term. (2) Apa arti sebuah baris AND yang seluruh persilangannya diberi tanda ×?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada notasi skema logika, bukan tata letak transistor fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat menggambar tabel pemrograman PLA/PAL pada bab 3–5. Bahasan ini dilanjutkan menuju "Peta Karnaugh dan pemanfaatan kondisi don't care (X)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar persilangan kosong sebagai titik koneksi terhubung sehingga mengacaukan fungsi Boolean.</p>

  </details>

  <details>
  <summary><h3>B. Peta Karnaugh dan pemanfaatan kondisi don't care (X)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan fungsi 4-variabel memakai kondisi don't care untuk memangkas jumlah product term hingga muat dalam PAL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Peta Karnaugh dan pemanfaatan kondisi don't care (X) pada Bab 2 (Aljabar Boolean Terapan dan Simplifikasi SOP untuk PLD) (melibatkan K-map)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada peta karnaugh dan pemanfaatan kondisi don't care (x)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada peta karnaugh dan pemanfaatan kondisi don't care (x)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait peta karnaugh dan pemanfaatan kondisi don't care (x)</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi don't care (d atau X) mewakili kombinasi input yang mustahil terjadi atau keluarannya tidak memengaruhi sistem, sehingga dapat diperlakukan sebagai 1 atau 0 untuk memperbesar grup K-map. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah PT tereduksi ≤ batas PT maksimum makrocell PAL (misal 7 PT pada PAL16L8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi BCD F(A,B,C,D) = Σm(0, 2, 5, 7, 8, 10) dengan don't care Σd(11–15). Menggabungkan X pada 10–15 membentuk dua grup besar: B'D' (Σm(0,2,8,10)) dan BD (Σm(5,7)). Total hanya 2 PT! Tanpa don't care butuh 3 PT. Latihan: (1) Sederhanakan Σm(1,3,5,7,9) + Σd(11–15). (2) Mengapa don't care tidak boleh disalahgunakan pada input yang kelak mungkin aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas hingga 4–5 variabel manual; lebih dari 5 variabel memakai perangkat lunak sintesis (bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat agar desain hemat product term dan mudah muat di SPLD kecil. Bahasan ini dilanjutkan menuju "Minimasi multi-keluaran (product term sharing)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan sel don't care saja tanpa mencakup satu pun minterm 1 yang wajib.</p>

  </details>

  <details>
  <summary><h3>C. Minimasi multi-keluaran (product term sharing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan product term bersama antar dua atau lebih fungsi keluaran untuk efisiensi maksimal pada arsitektur PLA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Minimasi multi-keluaran (product term sharing) pada Bab 2 (Aljabar Boolean Terapan dan Simplifikasi SOP untuk PLD) (melibatkan PLA, PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada minimasi multi-keluaran (product term sharing)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada minimasi multi-keluaran (product term sharing) (acuan numerik: 33%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait minimasi multi-keluaran (product term sharing)</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimasi terpisah per fungsi sering gagal mencapai total product term minimum. Pada PLA, satu baris AND dapat dihubungkan ke banyak gerbang OR sekaligus. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total baris AND PLA = jumlah anggota himpunan gabungan product term unik dari seluruh keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan F1 = A'B' + AC + BC dan F2 = A'B' + AB' + BC. Jika disederhanakan terpisah: 3 + 3 = 6 PT. Karena P = A'B' dan P = BC dipakai bersama, PLA hanya membutuhkan 4 baris AND unik (A'B', AC, AB', BC) — hemat 33%! Latihan: (1) Hitung penghematan baris AND pada F1 = Σm(0,1,4,5), F2 = Σm(1,5,6,7). (2) Mengapa berbagi PT tidak menghemat ruang pada PAL standar (kecuali ada expander)?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menyentuh expander product term pada CPLD MAX 3000A (bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Keunggulan inti PLA dibandingkan PAL yang dibahas rinci pada bab 3. Bahasan ini dilanjutkan menuju "Hukum De Morgan dan pemilihan polaritas keluaran (active-high vs active-low)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil minimasi individual otomatis optimal untuk array PLA bersama.</p>

  </details>

  <details>
  <summary><h3>D. Hukum De Morgan dan pemilihan polaritas keluaran (active-high vs active-low)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah fungsi SOP yang melampaui kuota product term PAL menjadi fungsi komplemen F' (POS) agar muat dalam batas makrocell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Hukum De Morgan dan pemilihan polaritas keluaran (active-high vs active-low) pada Bab 2 (Aljabar Boolean Terapan dan Simplifikasi SOP untuk PLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada hukum de morgan dan pemilihan polaritas keluaran (active-high vs active-low)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada hukum de morgan dan pemilihan polaritas keluaran (active-high vs active-low)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait hukum de morgan dan pemilihan polaritas keluaran (active-high vs active-low)</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika fungsi F butuh lebih dari 7 product term, periksa komplemennya F' (dari minterm 0). Jika F' lebih ringkas, program F' ke array AND-OR lalu aktifkan inverter keluaran programmable. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F = (F')' diterapkan lewat mux polaritas XOR di makrocell GAL/CPLD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi 4-input menghasilkan 1 di 15 dari 16 baris kebenaran (hanya bernilai 0 di A=B=C=D=0). Mengimplementasikan F langsung butuh 4 PT (A+B+C+D). Namun F' = A'B'C'D' hanya butuh 1 product term! Dengan inverter keluaran, total PT turun dari 4 menjadi 1. Latihan: (1) Tentukan polaritas optimal untuk fungsi 3-input F = Σm(0,1,2,3,4,5,6). (2) Apa hubungan antara pemrograman bit XOR=1 dan logika aktif-rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau polaritas pada output logic macrocell.</p>

  <h4>Keterkaitan</h4>
  <p>Trik klasik wajib untuk memasukkan logika lebar ke dalam PAL16L8/GAL22V10. Bahasan ini dilanjutkan menuju "Factoring multi-level dan batas dua tingkat SOP".</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda aktif-tinggi/rendah pada dokumentasi pin setelah memilih komplemen F'.</p>

  </details>

  <details>
  <summary><h3>E. Factoring multi-level dan batas dua tingkat SOP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan ekspresi ber-fan-in besar harus dipecah menjadi dua lintasan (two-pass) melalui feedback makrocell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Factoring multi-level dan batas dua tingkat SOP pada Bab 2 (Aljabar Boolean Terapan dan Simplifikasi SOP untuk PLD) (melibatkan GAL22V10)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada factoring multi-level dan batas dua tingkat sop</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada factoring multi-level dan batas dua tingkat sop (acuan numerik: 1 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait factoring multi-level dan batas dua tingkat sop</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dengan terlalu banyak product term dapat dipecah menjadi sinyal antara T yang diumpankan kembali ke matriks AND lewat jalur feedback internal. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Texas Instruments PAL16L8/PAL16R8 Datasheet (1992).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penalti waktu tunda two-pass = 2 × t_PD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi paritas 6-bit (XOR 6 input) membutuhkan 32 product term dalam SOP 2-tingkat — jauh melampaui kuota 8–16 PT GAL22V10. Dengan memecahnya: T = A⊕B⊕C (4 PT, 1 pin feedback) dan Y = T⊕D⊕E⊕F (8 PT), fungsi muat di satu chip! Latihan: (1) Hitung jumlah PT SOP langsung untuk fungsi XOR 4-bit. (2) Berapa total delay pada GAL22V10-10 jika memakai 2 lintasan feedback?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung delay routing tambahan antar LAB di CPLD.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas feedback makrocell pada PAL/GAL. Bahasan ini dilanjutkan menuju Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penggandaan waktu tunda propagasi ketika sinyal melewati makrocell dua kali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Arsitektur Programmable Logic Array (PLA)</h2></summary>

<p><strong>Catatan:</strong> Struktur internal matriks ganda AND-OR terprogram pada PLA, tabel pemrograman, fleksibilitas berbagi product term, serta studi implementasi. Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern).</p>

  <details>
  <summary><h3>A. Diagram blok dan dimensi PLA (n × k × m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah total titik silang terprogram pada bidang AND dan bidang OR sebuah PLA berukuran n × k × m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Diagram blok dan dimensi PLA (n × k × m) pada Bab 3 (Arsitektur Programmable Logic Array (PLA)) (melibatkan PLA)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada diagram blok dan dimensi pla (n × k × m)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada diagram blok dan dimensi pla (n × k × m)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait diagram blok dan dimensi pla (n × k × m)</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PLA memiliki n input, k gerbang AND (product term), dan m output OR (ditambah m gerbang XOR opsional untuk pemilihan polaritas true/complement). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik silang AND = 2n × k; titik silang OR = k × m; total = k × (2n + m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>PLA berukuran 4 × 6 × 2 (4 input, 6 PT, 2 output): bidang AND memiliki 2(4)×6 = 48 titik; bidang OR memiliki 6×2 = 12 titik; total 60 titik silang terprogram (jauh lebih ringkas daripada PROM 4-input × 2-output). Latihan: (1) Hitung total titik silang untuk PLA 8 × 16 × 4. (2) Mengapa ukuran k tidak selalu sama dengan 2^n?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tata letak silikon bipolar atau NMOS pull-up historis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur efisiensi dibanding PAL (bab 4) dan PLA di dalam CoolRunner-II (bab 12). Bahasan ini dilanjutkan menuju "Menyusun tabel pemrograman PLA (PLA Program Table)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan n langsung dengan k tanpa faktor 2 untuk jalur komplemen input.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun tabel pemrograman PLA (PLA Program Table)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan sekumpulan fungsi Boolean SOP menjadi tabel biner kode 0, 1, dan dash (−) untuk bidang AND serta bidang OR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menyusun tabel pemrograman PLA (PLA Program Table) pada Bab 3 (Arsitektur Programmable Logic Array (PLA)) (melibatkan PLA)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menyusun tabel pemrograman pla (pla program table)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menyusun tabel pemrograman pla (pla program table)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menyusun tabel pemrograman pla (pla program table)</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kolom input tabel PLA: 1 = literal asli, 0 = komplemen, − (dash) = tidak dipakai. Pada kolom output: 1 = PT terhubung ke gerbang OR terkait (0 atau − = tidak terhubung). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap baris tabel merepresentasikan tepat 1 gerbang AND (product term).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi F1 = AB' + AC dan F2 = AC + A'B disusun dalam 3 baris PT: (1) AB' → input 10−, output 10; (2) AC → input 1−1, output 11; (3) A'B → input 01−, output 01. Latihan: (1) Susun tabel pemrograman PLA untuk F1 = X'Z + XY' dan F2 = X'Z + YZ. (2) Berapa banyak tanda × yang harus terpasang pada contoh di atas?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi seluruh output aktif-tinggi (true) tanpa kolom polaritas T/C.</p>

  <h4>Keterkaitan</h4>
  <p>Format baku sebelum sintesis HDL otomatis. Bahasan ini dilanjutkan menuju "Inverter XOR terprogram pada keluaran PLA".</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan 0 pada kolom input untuk literal yang tidak muncul, padahal seharusnya tanda dash (−).</p>

  </details>

  <details>
  <summary><h3>C. Inverter XOR terprogram pada keluaran PLA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan jumlah baris product term dengan memilih kombinasi polaritas True (T) atau Complement (C) secara independen per output.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Inverter XOR terprogram pada keluaran PLA pada Bab 3 (Arsitektur Programmable Logic Array (PLA)) (melibatkan PLA)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada inverter xor terprogram pada keluaran pla</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada inverter xor terprogram pada keluaran pla</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait inverter xor terprogram pada keluaran pla</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang XOR 2-input di tiap keluaran PLA menerima hasil gerbang OR dan satu bit konfigurasi (0 = True/normal, 1 = Complement/inverted). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_out = OR_sum ⊕ bit_polaritas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F1 = Σm(0,1,2,3,5,7), bentuk True butuh 2 PT (A' + C). Untuk F2 = Σm(0,1,4,5,6,7), bentuk komplemen F2' jauh lebih ringkas dan dapat memakai PT bersama dari F1! Latihan: (1) Buktikan secara aljabar bahwa XOR dengan logika 1 selalu menginversi sinyal. (2) Berapa bit konfigurasi polaritas tambahan untuk PLA 8-output?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau XOR statis konfigurasi, bukan XOR dinamis.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep yang dipakai ulang secara luas pada OLMC GAL dan makrocell CPLD. Bahasan ini dilanjutkan menuju "Kelebihan dan kelemahan waktu tunda PLA dibandingkan PAL".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bit XOR harus diprogram menjadi 1 untuk semua keluaran aktif-rendah tanpa membalik tabel kebenaran.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan dan kelemahan waktu tunda PLA dibandingkan PAL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dua bidang terprogram menyebabkan PLA klasik lebih lambat daripada PAL klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kelebihan dan kelemahan waktu tunda PLA dibandingkan PAL pada Bab 3 (Arsitektur Programmable Logic Array (PLA)) (melibatkan PLA, PAL, CPLD, CoolRunner-II)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kelebihan dan kelemahan waktu tunda pla dibandingkan pal</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kelebihan dan kelemahan waktu tunda pla dibandingkan pal (acuan numerik: 40 ns, 15 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kelebihan dan kelemahan waktu tunda pla dibandingkan pal</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sakelar terprogram (fuse/transistor) menambah kapasitansi parasitik dan resistansi seri. Karena PLA memiliki dua bidang terprogram (AND dan OR), total delay propagasinya lebih tinggi daripada PAL (hanya AND terprogram). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_PD_PLA ≈ t_inv + t_AND_prog + t_OR_prog + t_XOR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada era bipolar klasik, PLA memiliki delay khas 25–40 ns sementara PAL berdaya sama mencapai 10–15 ns karena bidang OR PAL dibuat tetap (hardwired) berimpedansi rendah. Latihan: (1) Mengapa CPLD modern seperti CoolRunner-II kembali memilih arsitektur PLA di dalam Function Block-nya? (2) Apa akibat kapasitansi tinggi terhadap konsumsi daya dinamis?</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan bersifat arsitektural klasik vs CMOS modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani bab 3 ke arsitektur PAL (bab 4) dan CoolRunner-II (bab 12). Bahasan ini dilanjutkan menuju "Folded PLA dan implementasi PLA modern di dalam CPLD".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lebih fleksibelnya matriks OR PLA selalu berarti performa frekuensi clock lebih cepat.</p>

  </details>

  <details>
  <summary><h3>E. Folded PLA dan implementasi PLA modern di dalam CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana arsitektur PLA modern (misal Function Block 40-input 56-PT pada CoolRunner-II) memaksimalkan routing internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Folded PLA dan implementasi PLA modern di dalam CPLD pada Bab 3 (Arsitektur Programmable Logic Array (PLA)) (melibatkan PLA, CPLD, CMOS, CoolRunner-II, PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada folded pla dan implementasi pla modern di dalam cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada folded pla dan implementasi pla modern di dalam cpld (acuan numerik: 0,5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait folded pla dan implementasi pla modern di dalam cpld</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada CPLD modern berbasis CMOS 0,18 µm, delay tambahan bidang OR terprogram sangat kecil (~0,5 ns), sementara kemampuan berbagi 56 product term antar 16 makrocell menghilangkan kemacetan pemetaan pin (pin-locking). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Xilinx CoolRunner-II XC2C64A DS311 (arsitektur PLA modern).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>100% routability product term dalam satu Function Block (setiap makrocell dapat memakai hingga 56 PT bila perlu).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu output membutuhkan 18 product term sementara 15 output lain hanya butuh 1–2 PT, CPLD PLA CoolRunner-II langsung mengalokasikan 18 PT ke makrocell tersebut tanpa gagal fitting atau membuang jalur expander eksternal. Latihan: (1) Bandingkan pemanfaatan PT antara PLA 56-PT bersama dan PAL 7-PT tetap. (2) Mengapa pinout retention penting saat PCB sudah dicetak?</p>

  <h4>Batas Cakupan</h4>
  <p>Detail penuh CoolRunner-II dibahas khusus di bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep klasik PLA ke perangkat CPLD industri nyata. Bahasan ini dilanjutkan menuju Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap PLA sudah punah total, padahal hidup kembali sebagai inti blok fungsi CPLD daya rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Arsitektur Programmable Array Logic (PAL)</h2></summary>

<p><strong>Catatan:</strong> Keluarga PAL klasik (PAL16L8, PAL16R4, PAL16R6, PAL16R8), tata cara membaca kode seri, bidang OR tetap, serta feedback terdaftar. Rujukan utama: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018).</p>

  <details>
  <summary><h3>A. Struktur AND terprogram dan OR tetap pada PAL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mengapa pemasangan gerbang OR tetap (fixed OR) menyederhanakan silikon sekaligus mempercepat t_PD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur AND terprogram dan OR tetap pada PAL pada Bab 4 (Arsitektur Programmable Array Logic (PAL)) (melibatkan PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur and terprogram dan or tetap pada pal</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur and terprogram dan or tetap pada pal</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur and terprogram dan or tetap pada pal</li>
    <li>Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap gerbang OR pada PAL dihubungkan permanen ke sejumlah kecil baris AND tertentu (umumnya 7 atau 8 PT). Hanya bidang AND yang memiliki elemen terprogram. Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah titik silang PAL = 2n × total_PT_AND (lebih kecil dibanding PLA berukuran sebanding).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>PAL dengan 10 input, 8 output, dan 8 PT/output memiliki total 64 baris AND dan 20 × 64 = 1.280 titik silang (nol titik silang di bidang OR). Jalur output jauh lebih pendek sehingga delay propagasi turun tajam. Latihan: (1) Hitung jumlah titik silang PAL dengan 16 input dan 64 PT. (2) Apa yang terjadi jika satu fungsi membutuhkan 9 PT sementara batas gerbang OR adalah 8?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada SPLD bipolar/CMOS klasik tanpa expander CPLD.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk membaca keluarga PAL16L8 dan PAL16R8. Bahasan ini dilanjutkan menuju "Konvensi penamaan seri PAL (PAL16L8, PAL16R8, PAL20V8)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membagikan satu product term ke dua gerbang OR berbeda pada chip PAL standar.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi penamaan seri PAL (PAL16L8, PAL16R8, PAL20V8)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan setiap angka dan huruf pada nomor seri PAL menjadi jumlah input, tipe output, dan jumlah pin keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konvensi penamaan seri PAL (PAL16L8, PAL16R8, PAL20V8) pada Bab 4 (Arsitektur Programmable Array Logic (PAL)) (melibatkan PAL, PAL16L8, PAL16R8, PAL16R4, PAL20L8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konvensi penamaan seri pal (pal16l8, pal16r8, pal20v8)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konvensi penamaan seri pal (pal16l8, pal16r8, pal20v8) (acuan numerik: 8 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konvensi penamaan seri pal (pal16l8, pal16r8, pal20v8)</li>
    <li>Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format: PAL[I][T][O], dengan I = jumlah maksimum input bidang AND, T = tipe output (H = aktif-tinggi, L = aktif-rendah, R = registered, V = versatile/macrocell), O = jumlah output aktif. Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PAL16L8: 16 input maks (10 dedikasi + 6 I/O bidirectional feedback), 8 output kombinasional aktif-rendah. PAL16R8: 16 input maks (8 dedikasi + 8 feedback Q'), 8 output flip-flop D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membaca PAL16R6: maksimal 16 input ke array AND, 6 output registered (flip-flop D dengan clock bersama), dan 2 output tersisa bersifat kombinasional aktif-rendah (L). Total tetap 8 output dalam paket 20-pin DIP. Latihan: (1) Tafsirkan kode PAL16R4 dan PAL20L8. (2) Mengapa PAL16R8 menyediakan 8 pin dedikasi input dibandingkan 10 pada PAL16L8?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup varian eksotik seri 24-pin lama.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan identifikasi cepat saat membaca skema papan elektronika lawas maupun dokumentasi sistem. Bahasan ini dilanjutkan menuju "Spesifikasi kinerja TI PAL16L8 dan PAL16R8 (1992)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka angka 16 pada PAL16L8 berarti chip tersebut memiliki 16 pin input terpisah di luar pin output.</p>

  </details>

  <details>
  <summary><h3>C. Spesifikasi kinerja TI PAL16L8 dan PAL16R8 (1992)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perbandingan kecepatan dan daya antara varian High-Speed A dan Half-Power A-2 pada datasheet TI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Spesifikasi kinerja TI PAL16L8 dan PAL16R8 (1992) pada Bab 4 (Arsitektur Programmable Array Logic (PAL)) (melibatkan PAL16L8, PAL16R8, TTL, PAL16R8A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada spesifikasi kinerja ti pal16l8 dan pal16r8 (1992)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada spesifikasi kinerja ti pal16l8 dan pal16r8 (1992) (acuan numerik: 25 MHz, 16 MHz, 55 °C, 125 °C, 40 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait spesifikasi kinerja ti pal16l8 dan pal16r8 (1992)</li>
    <li>Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datasheet Texas Instruments (Revised Sept 1992) memadukan teknologi Advanced Low-Power Schottky (ALS) TTL dengan sekering titanium-tungsten (Ti-W): varian A mencapai f_max min 25 MHz, varian A-2 (half-power) mencapai f_max min 16 MHz, rentang suhu militer −55 °C hingga 125 °C. Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_siklus_min = 1 / f_max_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada PAL16R8A (25 MHz min), periode clock minimum = 1 / 25 MHz = 40 ns. Pada varian hemat daya PAL16R8A-2 (16 MHz min), periode clock minimum = 62,5 ns dengan konsumsi arus pasokan dipangkas hingga separuhnya. Latihan: (1) Berapa margin waktu jika sistem bekerja pada clock 10 MHz memakai PAL16R8A-2? (2) Mengapa sekering Ti-W dipilih untuk ketahanan suhu militer 125 °C?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci arus I_CC absolut per sub-varian kemasan plastik/keramik.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti angka primer sejarah transisi TTL diskrit menuju PLD. Bahasan ini dilanjutkan menuju "Output tri-state dan pin I/O bidirectional pada PAL16L8".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka kecepatan varian A-2 dengan spesifikasi 25 MHz milik varian A.</p>

  </details>

  <details>
  <summary><h3>D. Output tri-state dan pin I/O bidirectional pada PAL16L8</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan product term ke-8 pada setiap output PAL16L8 sebagai sinyal kendali output enable (OE) dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Output tri-state dan pin I/O bidirectional pada PAL16L8 pada Bab 4 (Arsitektur Programmable Array Logic (PAL)) (melibatkan PAL16L8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada output tri-state dan pin i/o bidirectional pada pal16l8</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada output tri-state dan pin i/o bidirectional pada pal16l8</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait output tri-state dan pin i/o bidirectional pada pal16l8</li>
    <li>Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PAL16L8 mengalokasikan 7 PT untuk logika data SOP dan 1 PT khusus untuk mengendalikan buffer tri-state (OE). Ketika OE tidak aktif, pin berfungsi murni sebagai pin input ke array AND. Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas logika per pin = 7 PT data + 1 PT OE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengimplementasikan dekoder bus data 2-arah, pin IO1 dihubungkan ke sinyal RD/WR via PT ke-8 (OE). Saat baca (OE=1), chip mengemudi bus; saat tulis (OE=0), pin menjadi Hi-Z dan diteruskan sebagai input ke matriks AND. Latihan: (1) Apa yang terjadi jika PT ke-8 dibiarkan tidak terhubung (seluruh fuse utuh)? (2) Berapa jumlah maksimum PT data pada satu output PAL16L8?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bus-hold latch internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perancangan antarmuka bus data di bab aplikasi 19. Bahasan ini dilanjutkan menuju "Flip-flop D terdaftar dan feedback internal pada PAL16R8".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh 8 baris AND pada PAL16L8 bebas dipakai sebagai penjumlahan SOP data.</p>

  </details>

  <details>
  <summary><h3>E. Flip-flop D terdaftar dan feedback internal pada PAL16R8</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang register geser dan state machine sinkron sederhana memakai 8 flip-flop D terintegrasi di PAL16R8.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Flip-flop D terdaftar dan feedback internal pada PAL16R8 pada Bab 4 (Arsitektur Programmable Array Logic (PAL)) (melibatkan PAL16R8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada flip-flop d terdaftar dan feedback internal pada pal16r8</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada flip-flop d terdaftar dan feedback internal pada pal16r8 (acuan numerik: 1 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait flip-flop d terdaftar dan feedback internal pada pal16r8</li>
    <li>Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada PAL16R8, seluruh 8 flip-flop D berbagi 1 pin CLK (pin 1) dan 1 pin /OE global (pin 11). Keluaran Q dan Q' diumpankan kembali secara internal ke bidang AND untuk membentuk transisi state berikutnya. Sumber: Texas Instruments PAL16L8 / PAL16R8 Datasheet (Revised Sept 1992); Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Q(t+1) = SOP(input_eksternal, Q_sekarang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuat pencacah sinkron 3-bit modulo-8: Q0+ = Q0'; Q1+ = Q1 ⊕ Q0; Q2+ = Q2 ⊕ (Q1·Q0). Ketiga fungsi langsung dipetakan menggunakan masing-masing 1–3 PT pada 3 makrocell PAL16R8 tanpa kabel feedback eksternal di PCB! Latihan: (1) Rancang persamaan D untuk pencacah 2-bit Gray code. (2) Mengapa pin /OE pada PAL16R8 memutus keluaran ke pin luar namun tidak memutus feedback internal?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas asynchronous reset per flip-flop (fitur ini baru hadir di GAL22V10/CPLD).</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke bab 18 (implementasi FSM). Bahasan ini dilanjutkan menuju Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin output Q eksternal kembali ke pin input dengan jalur PCB padahal feedback internal sudah tersedia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10</h2></summary>

<p><strong>Catatan:</strong> Lompatan ke teknologi E2CMOS dapat dihapus elektrik, Output Logic Macrocell (OLMC) universal, dan studi datasheet Lattice GAL22V10D/GAL22LV10. Rujukan utama: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <details>
  <summary><h3>A. Teknologi E2CMOS dan keunggulan GAL atas PAL bipolar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan arus daya, kecepatan, kemampuan hapus ulang elektrik, serta retensi data GAL terhadap PAL Ti-W.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Teknologi E2CMOS dan keunggulan GAL atas PAL bipolar pada Bab 5 (Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10) (melibatkan GAL, PAL, CMOS, GAL22V10, OTP)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada teknologi e2cmos dan keunggulan gal atas pal bipolar</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada teknologi e2cmos dan keunggulan gal atas pal bipolar (acuan numerik: 100 ms, 100%, 180 mA, 45 mA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait teknologi e2cmos dan keunggulan gal atas pal bipolar</li>
    <li>Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GAL memakai sel E2CMOS (Electrically Erasable CMOS) yang mampu dihapus secara elektrik dalam kurang dari 100 ms, diuji 100% di pabrik, memiliki retensi data 20 tahun, serta ketahanan ≥100 siklus tulis/hapus. Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan daya tipikal 50%–75% dibanding PAL bipolar setara (misal 45 mA pada quarter-power / 90 mA pada low-power GAL22V10).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti 1 keping PAL22V10 bipolar (arus tipikal ~180 mA @ 5 V = 900 mW) dengan GAL22V10 quarter-power (45 mA @ 5 V = 225 mW) menghemat 675 mW panas per chip dan memangkas suhu operasional kotak tertutup secara signifikan. Latihan: (1) Hitung penghematan daya untuk papan berisi 4 chip. (2) Mengapa GAL dapat diuji 100% sebelum dikirim ke pelanggan, berbeda dengan PAL OTP?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci struktur kimia sel UltraMOS milik Lattice.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perangkat SPLD paling ikonik dan umum dipelajari di laboratorium elektronika digital. Bahasan ini dilanjutkan menuju "Anatomi Output Logic Macrocell (OLMC) GAL16V8".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira chip GAL harus disinari lampu UV untuk menghapus logikanya.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi Output Logic Macrocell (OLMC) GAL16V8</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami tiga mode konfigurasi (Simple, Complex, Registered) melalui bit arsitektur global SYN, AC0, dan AC1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Anatomi Output Logic Macrocell (OLMC) GAL16V8 pada Bab 5 (Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10) (melibatkan OLMC, GAL16V8, PAL, PAL16L8, PAL16R8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada anatomi output logic macrocell (olmc) gal16v8</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada anatomi output logic macrocell (olmc) gal16v8</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait anatomi output logic macrocell (olmc) gal16v8</li>
    <li>Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GAL16V8 dapat mengemulasikan hampir seluruh keluarga PAL 20-pin (10L8, 12H6, 16L8, 16R4, 16R6, 16R8) hanya dengan mengatur konfigurasi fuse kontrol pada 8 OLMC-nya. Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bit S0 dan AC1 per makrocell memilih polaritas aktif-tinggi/rendah serta mode pin input/output/registered.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu jenis stok komponen GAL16V8 di gudang dapat diprogram menjadi pengganti PAL16L8 di lini A maupun PAL16R8 di lini B, menyederhanakan BOM (Bill of Materials) dan mengurangi risiko kehabisan stok. Latihan: (1) Apa batasan mode Registered pada GAL16V8 terkait pin 1 dan pin 11? (2) Mengapa fitur security bit melindungi pola fuse dari pembacaan balik?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep arsitektur emulasi PAL tanpa tabel fuse-map biner JEDEC.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan OLMC lebih fleksibel milik GAL22V10. Bahasan ini dilanjutkan menuju "Arsitektur GAL22V10: distribusi variabel product term (8 hingga 16 PT)".</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pin 1 (CLK) dan pin 11 (/OE) terkunci fungsinya ketika GAL16V8 masuk ke mode Registered.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur GAL22V10: distribusi variabel product term (8 hingga 16 PT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pin output optimal pada GAL22V10 berdasarkan jumlah product term tidak simetris pada masing-masing OLMC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Arsitektur GAL22V10: distribusi variabel product term (8 hingga 16 PT) pada Bab 5 (Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10) (melibatkan GAL22V10, OLMC)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada arsitektur gal22v10: distribusi variabel product term (8 hingga 16 pt)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada arsitektur gal22v10: distribusi variabel product term (8 hingga 16 pt) (acuan numerik: 24 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait arsitektur gal22v10: distribusi variabel product term (8 hingga 16 pt)</li>
    <li>Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GAL22V10 memiliki 24 pin (12 dedikasi input, 10 OLMC I/O). Alih-alih 8 PT seragam, alokasi product term dibuat bervariasi: 8, 10, 12, 14, 16, 16, 14, 12, 10, dan 8 PT (total 120 PT logika + 10 OE + 1 AR + 1 SP = 132 PT). Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan optimal menempatkan fungsi Boolean terumit pada pin tengah (OLMC 4 dan 5, masing-masing 16 PT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang insinyur merancang dekoder 15-PT dan sinyal parity sederhana 2-PT. Jika dekoder dipaksakan ke OLMC 0 (8 PT), kompilasi gagal. Memindahkannya ke OLMC 4 (16 PT) dan menaruh parity di OLMC 0 (8 PT) langsung berhasil dengan ruang cadangan 1 PT. Latihan: (1) Hitung total product term logika pada kesepuluh OLMC GAL22V10. (2) Sebutkan fungsi global AR (Asynchronous Reset) dan SP (Synchronous Preset).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memetakan nomor pin DIP-24 vs PLCC-28 satu per satu.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat menentukan keberhasilan fitting ketika menulis berkas CUPL/ABEL untuk GAL22V10. Bahasan ini dilanjutkan menuju "Kendali mode OLMC GAL22V10 (bit S0 dan S1)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan nomor pin secara acak pada skema PCB sebelum memastikan kuota PT masing-masing OLMC mencukupi.</p>

  </details>

  <details>
  <summary><h3>D. Kendali mode OLMC GAL22V10 (bit S0 dan S1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kombinasi bit S0 dan S1 untuk menghasilkan empat mode keluaran: Combinatorial/Registered × Active-High/Low.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kendali mode OLMC GAL22V10 (bit S0 dan S1) pada Bab 5 (Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10) (melibatkan OLMC, GAL22V10, FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kendali mode olmc gal22v10 (bit s0 dan s1)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kendali mode olmc gal22v10 (bit s0 dan s1) (acuan numerik: 2 bit, 6 pin, 4 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kendali mode olmc gal22v10 (bit s0 dan s1)</li>
    <li>Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap OLMC GAL22V10 independen diatur oleh 2 bit: S1 memilih Combinatorial (1) atau Registered (0); S0 memilih Active-High (1) atau Active-Low (0). Reset (AR) dan Preset (SP) tetap bekerja pada Q internal flip-flop terlepas dari polaritas S0. Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi (S1, S0): (0,0)=Reg Low, (0,1)=Reg High, (1,0)=Comb Low, (1,1)=Comb High.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu GAL22V10 mampu sekaligus mengoperasikan 6 pin sebagai flip-flop D pencacah (S1=0) dan 4 pin sebagai dekoder alamat kombinasional (S1=1), dengan polaritas masing-masing disesuaikan kebutuhan IC tujuan. Latihan: (1) Jika S0=0 (Active-Low) dan pulsa AR aktif, apakah tegangan pin fisik keluaran menjadi HIGH atau LOW? (2) Mengapa fitur Reset/Preset di atas Q penting dipahami saat inisialisasi FSM?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada kondisi pin OE mematikan output (Hi-Z).</p>

  <h4>Keterkaitan</h4>
  <p>Membahas fitur fleksibilitas tertinggi di kelas SPLD 24-pin. Bahasan ini dilanjutkan menuju "Spesifikasi kecepatan dan antarmuka GAL22V10D / GAL22LV10".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal Asynchronous Reset (AR) selalu menghasilkan tegangan fisik 0 V pada mode keluaran Active-Low.</p>

  </details>

  <details>
  <summary><h3>E. Spesifikasi kecepatan dan antarmuka GAL22V10D / GAL22LV10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi maksimum sistem state machine memakai t_PD, t_CO, dan t_SU dari datasheet Lattice GAL22LV10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Spesifikasi kecepatan dan antarmuka GAL22V10D / GAL22LV10 pada Bab 5 (Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10) (melibatkan GAL22V10D, GAL22LV10, GAL22LV10D, FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada spesifikasi kecepatan dan antarmuka gal22v10d / gal22lv10</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada spesifikasi kecepatan dan antarmuka gal22v10d / gal22lv10 (acuan numerik: 4 ns, 250 MHz, 3 ns, 3,5 ns, 100 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait spesifikasi kecepatan dan antarmuka gal22v10d / gal22lv10</li>
    <li>Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datasheet Lattice GAL22LV10D (3,3 V dengan input 5 V tolerant): t_PD maks 4 ns, F_max hingga 250 MHz, t_CO maks 3 ns (3,5 ns pada varian 5 V GAL22V10D), waktu hapus elektrik kurang dari 100 ms. Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_max_internal = 1 / (t_CO + t_SU); t_PD membatasi jalur kombinasional murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada varian GAL22V10D-10 (t_PD maks = 10 ns, f_max = 125 MHz, VCC 4,75–5,25 V, I_CC = 130 mA), satu siklus FSM tunggal berjarak t = 8 ns. Jika jalur membutuhkan dua lintasan eksternal lewat pin, delay menjadi 2 × 10 ns = 20 ns (maks 50 MHz). Latihan: (1) Hitung periode clock minimum untuk F_max = 250 MHz. (2) Keuntungan apa yang diberikan input 5 V-tolerant pada sistem logika campuran 3,3 V / 5 V?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengingat status produk EOL/discontinued pada PCN#09-10 Lattice, perangkat ini dipakai sebagai fondasi teknis &amp; desain pemeliharaan sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur performa sebelum beralih ke keluarga CPLD. Bahasan ini dilanjutkan menuju "Preload register dan pengujian fungsional 100%".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka f_max 250 MHz varian −4 ns untuk sistem PCB yang memakai varian −10 ns.</p>

  </details>

  <details>
  <summary><h3>F. Preload register dan pengujian fungsional 100%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan manfaat mode Register Preload dan Power-On Reset dalam verifikasi chip GAL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Preload register dan pengujian fungsional 100% pada Bab 5 (Arsitektur Generic Array Logic (GAL): GAL16V8 dan GAL22V10) (melibatkan GAL22V10)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada preload register dan pengujian fungsional 100%</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada preload register dan pengujian fungsional 100% (acuan numerik: 0xFF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait preload register dan pengujian fungsional 100%</li>
    <li>Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GAL22V10 menyediakan fitur preload yang memungkinkan alat uji memasukkan sembarang pola state ke dalam flip-flop sebelum memberi pulsa clock tunggal, memastikan cakupan uji fungsional tanpa urutan reset panjang. Sumber: Lattice Semiconductor GAL22V10D / GAL22LV10 Data Sheet (v06).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cakupan uji state = 2^k kemungkinan keadaan dalam satu langkah injeksi preload.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin keadaan 8-bit (256 state), mencapai state ke-255 secara berurutan butuh 255 pulsa clock. Dengan Register Preload, tester langsung menyuntikkan nilai 0xFF dalam 1 langkah lalu memverifikasi transisi keluarnya. Latihan: (1) Apa peran Power-On Reset (POR) internal saat daya dinyalakan? (2) Mengapa pengujian transisi state penting bagi sistem kritis?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman vector file JEDEC tester.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju konsep Boundary-Scan JTAG pada CPLD (bab 14). Bahasan ini dilanjutkan menuju Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh state flip-flop saat power-on berada di kondisi acak tanpa mengandalkan reset terdefinisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknologi Elemen Terprogram: Fuse dan Antifuse</h2></summary>

<p><strong>Catatan:</strong> Fisika dan kelistrikan sakelar sekali-program (OTP): sekering titanium-tungsten (Ti-W), polysilicon, serta antifuse dielektrik ONO/amorf silikon. Rujukan utama: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <details>
  <summary><h3>A. Struktur fisik sekering titanium-tungsten (Ti-W) pada PAL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi pemutusan sekering mikro dan menjelaskan sifat open-circuit permanen pada PAL bipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur fisik sekering titanium-tungsten (Ti-W) pada PAL pada Bab 6 (Teknologi Elemen Terprogram: Fuse dan Antifuse) (melibatkan PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur fisik sekering titanium-tungsten (ti-w) pada pal</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur fisik sekering titanium-tungsten (ti-w) pada pal (acuan numerik: 55 mA, 15 µs, 10 MΩ, 70 mA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur fisik sekering titanium-tungsten (ti-w) pada pal</li>
    <li>Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sekering Ti-W (titanium-tungsten) ditempatkan seri dengan emiter transistor bipolar di setiap titik persimpangan bidang AND. Sebelum diprogram seluruh fuse terhubung; saat diprogram pulsa arus memutus jalur. Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi putus E_fuse ≈ I_prog² × R_fuse × t_pulse.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sekering mikro beresistansi 20 Ω dialiri pulsa arus 55 mA selama 15 µs. Energi terdisipasi = (0,055)² × 20 × 15e-6 = 0,908 µJ, cukup memutus filamen menjadi celah terbuka beresistansi lebih dari 10 MΩ. Latihan: (1) Hitung energi bila arus dinaikkan ke 70 mA. (2) Mengapa fenomena grow-back dapat terjadi bila pulsa pemrograman terlalu pendek?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metalurgi sputtering lapisan tipis pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan teknologi historis di balik PAL16L8/PAL16R8. Bahasan ini dilanjutkan menuju "Mekanisme antifuse: Oxide-Nitride-Oxide (ONO) dan amorf silikon".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengembalikan koneksi fuse yang telah putus menggunakan tegangan balik.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme antifuse: Oxide-Nitride-Oxide (ONO) dan amorf silikon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat awal open-circuit antifuse dibandingkan sifat awal short-circuit pada fuse konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mekanisme antifuse: Oxide-Nitride-Oxide (ONO) dan amorf silikon pada Bab 6 (Teknologi Elemen Terprogram: Fuse dan Antifuse)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mekanisme antifuse: oxide-nitride-oxide (ono) dan amorf silikon</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mekanisme antifuse: oxide-nitride-oxide (ono) dan amorf silikon (acuan numerik: 100 MΩ, 2%, 98%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mekanisme antifuse: oxide-nitride-oxide (ono) dan amorf silikon</li>
    <li>Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Antifuse awalnya berupa isolator beresistansi sangat tinggi (lebih dari 100 MΩ). Pemberian tegangan tinggi memicu dielectric breakdown terlokalisasi sehingga membentuk filamen konduktif beresistansi rendah (~50–300 Ω). Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_ON antifuse (50–300 Ω) lebih rendah daripada switch SRAM pass-transistor (~1 kΩ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu array berkapasitas 10.000 persimpangan yang hanya membutuhkan 200 koneksi aktif, antifuse hanya memprogram 200 titik (2%), sedangkan fuse konvensional harus memutus 9.800 titik (98%)! Latihan: (1) Bandingkan persentase jumlah pulsa pemrograman fuse vs antifuse pada desain jarang (sparse). (2) Apa keuntungan ketahanan antifuse terhadap lonjakan radiasi partikel?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses produksi chip antifuse Actel/Microchip khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi cakupan eksplisit Batas Cakupan buku (fuse/antifuse). Bahasan ini dilanjutkan menuju "Kapasitansi parasitik dan resistansi seri elemen OTP".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran impedansi ON antifuse dengan kawat logam ideal 0 Ω.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitansi parasitik dan resistansi seri elemen OTP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta waktu RC sebuah jalur sinyal yang melewati sakelar antifuse atau pass-transistor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kapasitansi parasitik dan resistansi seri elemen OTP pada Bab 6 (Teknologi Elemen Terprogram: Fuse dan Antifuse) (melibatkan OTP, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kapasitansi parasitik dan resistansi seri elemen otp</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kapasitansi parasitik dan resistansi seri elemen otp (acuan numerik: 20 fF, 1 pF, 103,5 ps, 690 ps, 2 pF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kapasitansi parasitik dan resistansi seri elemen otp</li>
    <li>Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik silang tidak terprogram tetap menyumbang kapasitansi parasitik kecil (C_off ~5–20 fF). Total kapasitansi baris = jumlah titik × C_off. Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Delay RC ≈ 0,69 × R_on × C_total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur interconnect melewati antifuse beresistansi R_on = 150 Ω menggerakkan 100 titik silang (C_off = 10 fF/titik → C_total = 1 pF). Delay RC = 0,69 × 150 × 1e-12 = 103,5 ps. Bandingkan dengan SRAM pass-transistor R_on = 1.000 Ω yang memberi 690 ps (6,7× lebih lambat!). Latihan: (1) Hitung delay RC jika R_on = 250 Ω dan C_total = 2 pF. (2) Mengapa elemen OTP unggul pada delay sinyal kecepatan tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Model orde pertama RC terpusat tanpa efek induktansi jalur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan kecepatan fisik arsitektur antifuse dan fuse. Bahasan ini dilanjutkan menuju "Keandalan, efek penuaan, dan proteksi bit keamanan".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan akumulasi kapasitansi titik silang mati saat menghitung waktu tunda array besar.</p>

  </details>

  <details>
  <summary><h3>D. Keandalan, efek penuaan, dan proteksi bit keamanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mekanisme kegagalan fuse/antifuse serta peran security fuse dalam mencegah pembajakan desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keandalan, efek penuaan, dan proteksi bit keamanan pada Bab 6 (Teknologi Elemen Terprogram: Fuse dan Antifuse) (melibatkan GAL, PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keandalan, efek penuaan, dan proteksi bit keamanan</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keandalan, efek penuaan, dan proteksi bit keamanan</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keandalan, efek penuaan, dan proteksi bit keamanan</li>
    <li>Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemrograman security bit memutus jalur baca-ulang internal ke pin output sehingga pola fuse/antifuse tidak dapat disalin memakai programmer. Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Trade-off: security bit melindungi kekayaan intelektual (IP), tetapi mencegah verifikasi pasca-program.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada produksi massal kontroler mesin, teknisi memprogram ribuan GAL/PAL, memverifikasi checksum terlebih dahulu, lalu terakhir memutus security bit sehingga pesaing tidak dapat mengkloning berkas JEDEC. Latihan: (1) Mengapa verifikasi checksum harus dilakukan sebelum security bit diaktifkan? (2) Apa dampak radiasi sinar kosmik terhadap sel antifuse?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teknik reverse-engineering fisik dekapulasi chip.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk aplikasi komersial, pertahanan, dan dirgantara. Bahasan ini dilanjutkan menuju "Perbandingan kuantitatif fuse vs antifuse vs sel E2CMOS".</p>

  <h4>Kesalahan umum</h4>
  <p>Memprogram security bit di langkah pertama sebelum melakukan uji fungsional.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan kuantitatif fuse vs antifuse vs sel E2CMOS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel keputusan pemilihan teknologi sakelar terprogram berdasarkan daya, kecepatan, siklus ulang, dan kerapatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbandingan kuantitatif fuse vs antifuse vs sel E2CMOS pada Bab 6 (Teknologi Elemen Terprogram: Fuse dan Antifuse) (melibatkan OTP, EEPROM, JTAG, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbandingan kuantitatif fuse vs antifuse vs sel e2cmos</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbandingan kuantitatif fuse vs antifuse vs sel e2cmos</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbandingan kuantitatif fuse vs antifuse vs sel e2cmos</li>
    <li>Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fuse: cepat, OTP, boros daya bipolar. Antifuse: padat, cepat, OTP, kebal radiasi. E2CMOS/EEPROM: reprogrammable ≥100 siklus, hemat daya, sangat praktis untuk prototipe dan ISP. Sumber: Texas Instruments PAL16L8 Datasheet (1992); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi empat sumbu: reprogrammability, daya statis, ketahanan radiasi, dan biaya per koneksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satelit orbit tinggi yang menuntut kekebalan SEU/SEL tanpa reprogrammability → antifuse OTP. Untuk papan kendali industri yang mungkin butuh pembaruan logika lewat JTAG → CPLD E2CMOS/Flash. Latihan: (1) Sebutkan dua alasan fuse Ti-W kini hampir seluruhnya digantikan E2CMOS pada desain baru. (2) Mengapa jumlah koneksi aktif yang sedikit menguntungkan antifuse?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan teknologi sel untuk PLD/CPLD.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan elemen OTP sebelum masuk ke sel non-volatil E2CMOS di bab 7. Bahasan ini dilanjutkan menuju Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyarankan fuse Ti-W untuk produk konsumen yang memerlukan pembaruan firmware berkala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teknologi Sel Non-Volatil E2CMOS dan Flash pada CPLD</h2></summary>

<p><strong>Catatan:</strong> Bagaimana sel EEPROM/Flash menggantikan sekering fisik, menjaga sifat instant-on, serta menghitung batas siklus pemrograman dan retensi data. Rujukan utama: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Struktur sel E2CMOS dan penyimpanan muatan floating-gate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana sel E2CMOS mengendalikan transistor sakelar di persimpangan matriks logika AND tanpa fuse.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur sel E2CMOS dan penyimpanan muatan floating-gate pada Bab 7 (Teknologi Sel Non-Volatil E2CMOS dan Flash pada CPLD) (melibatkan GAL22LV10, EPROM, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur sel e2cmos dan penyimpanan muatan floating-gate</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur sel e2cmos dan penyimpanan muatan floating-gate (acuan numerik: 100 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur sel e2cmos dan penyimpanan muatan floating-gate</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alih-alih memutus kawat, sel E2CMOS menyimpan atau membuang elektron pada floating gate untuk menyalakan/mematikan transistor pass di dalam bidang AND. Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran tegangan ambang ΔV_TH menentukan kondisi sakelar logika (terhubung atau terputus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada GAL22LV10, penghapusan listrik massal menarik elektron keluar dari seluruh sel dalam waktu kurang dari 100 ms, mengembalikan matriks ke keadaan awal siap diprogram ulang. Latihan: (1) Mengapa sel E2CMOS tidak butuh jendela kaca kuarsa seperti UV-EPROM? (2) Sebutkan keuntungan utama sifat instant-on dibandingkan FPGA SRAM.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi sel untuk sakelar logika PLD, bukan array penyimpanan data massal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika memori non-volatil (Buku 31) dengan arsitektur PLD modern. Bahasan ini dilanjutkan menuju "Daya tahan siklus tulis/hapus (100 siklus) dan retensi 20 tahun".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus bocor transistor konfigurasi E2CMOS memerlukan refresh periodik seperti DRAM.</p>

  </details>

  <details>
  <summary><h3>B. Daya tahan siklus tulis/hapus (100 siklus) dan retensi 20 tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kelayakan umur pemakaian E2CMOS/CPLD berdasarkan spesifikasi datasheet MAX 3000A dan GAL22LV10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Daya tahan siklus tulis/hapus (100 siklus) dan retensi 20 tahun pada Bab 7 (Teknologi Sel Non-Volatil E2CMOS dan Flash pada CPLD) (melibatkan GAL22LV10, MAX 3000A, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada daya tahan siklus tulis/hapus (100 siklus) dan retensi 20 tahun</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada daya tahan siklus tulis/hapus (100 siklus) dan retensi 20 tahun (acuan numerik: 85 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait daya tahan siklus tulis/hapus (100 siklus) dan retensi 20 tahun</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baik Lattice GAL22LV10 maupun Altera MAX 3000A menjamin minimal 100 siklus erase/write dengan retensi data lebih dari 20 tahun tanpa daya. Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Margin umur = Batas_siklus_datasheet / Jumlah_revisi_seumur_hidup_produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah produk industri diprogram 1 kali di pabrik, 2 kali saat uji QA, dan diperkirakan menerima 5 kali pembaruan lapangan selama 15 tahun (total 8 siklus). Dengan rating 100 siklus pada MAX 3000A, tersedia margin keselamatan 12,5×! Latihan: (1) Mengapa CPLD tidak boleh dipakai untuk menulis ulang logika setiap menit? (2) Apa konsekuensi melebihi 100 siklus hapus/tulis pada suhu 85 °C?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian akselerasi suhu tinggi HTOL.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan tujuan sel konfigurasi (jarang diubah) vs EEPROM data (sering diubah). Bahasan ini dilanjutkan menuju "Teknologi Fast Zero Power (FZP) pada CPLD CoolRunner-II".</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang sistem yang memprogram ulang konfigurasi CPLD secara dinamis setiap hari untuk menyimpan data sensor.</p>

  </details>

  <details>
  <summary><h3>C. Teknologi Fast Zero Power (FZP) pada CPLD CoolRunner-II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penghapusan sense amplifier bipolar/analog menurunkan arus standby dari miliampere menjadi mikroampere.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Teknologi Fast Zero Power (FZP) pada CPLD CoolRunner-II pada Bab 7 (Teknologi Sel Non-Volatil E2CMOS dan Flash pada CPLD) (melibatkan CPLD, CoolRunner-II, CMOS, XC2C64A, EEPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada teknologi fast zero power (fzp) pada cpld coolrunner-ii</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada teknologi fast zero power (fzp) pada cpld coolrunner-ii (acuan numerik: 31 µA, 50 mA, 165 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait teknologi fast zero power (fzp) pada cpld coolrunner-ii</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPLD tradisional memakai sense amplifier arus konstan untuk membaca gerbang AND lebar dengan cepat, sehingga arus statis mencapai puluhan miliampere. Teknologi FZP pada CoolRunner-II memakai logika CMOS penuh tanpa sense amp. Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_standby = VCC × I_CCSB; CoolRunner-II XC2C64A memiliki I_CCSB tipikal 31 µA (maks 100 µA komersial, 165 µA industrial) @ 1,9 V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan daya standby XC2C64A @ 1,8 V (tipikal 16–31 µA → 29–56 µW) melawan CPLD EEPROM lama 50 mA @ 3,3 V (165 mW). Penghematan daya standby mencapai hampir 3.000× lipat! Latihan: (1) Hitung daya standby maksimum XC2C64A industrial (1,9 V, 165 µA). (2) Mengapa arsitektur CMOS murni cocok untuk perangkat bertenaga baterai?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sirkuit komparator internal sense amp analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti keunggulan daya rendah CoolRunner-II di bab 12. Bahasan ini dilanjutkan menuju "Mekanisme Instant-On dan perilaku daya saat power-up".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh CPLD otomatis hemat daya mikroampere tanpa membedakan arsitektur sense-amp vs FZP.</p>

  </details>

  <details>
  <summary><h3>D. Mekanisme Instant-On dan perilaku daya saat power-up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis urutan bangun (wake-up) CPLD non-volatil dibandingkan waktu konfigurasi ratusan milidetik FPGA SRAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mekanisme Instant-On dan perilaku daya saat power-up pada Bab 7 (Teknologi Sel Non-Volatil E2CMOS dan Flash pada CPLD) (melibatkan EEPROM, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mekanisme instant-on dan perilaku daya saat power-up</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mekanisme instant-on dan perilaku daya saat power-up (acuan numerik: 500 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mekanisme instant-on dan perilaku daya saat power-up</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena peta koneksi tersimpan langsung di sel EEPROM/Flash internal di tiap gerbang, CPLD siap menjalankan logika segera setelah tegangan VCC melewati ambang Power-On Reset (POR) dalam orde ratusan mikrodetik. Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_aktif = T_ramp_VCC + T_POR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Server membutuhkan pengawas rel daya yang langsung mematikan suplai CPU bila terjadi hubung singkat 500 µs setelah tombol power ditekan. CPLD E2CMOS/Flash yang sudah aktif seketika mampu mengambil keputusan proteksi tanpa menunggu pemuatan bitstream eksternal. Latihan: (1) Mengapa pin I/O dijaga dalam kondisi Hi-Z (weak pull-up) selama T_POR? (2) Sebutkan aplikasi lain yang menuntut instant-on.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci arus inrush ramp-up khusus per vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu alasan utama CPLD tetap bertahan kuat berdampingan dengan FPGA. Bahasan ini dilanjutkan menuju "Proteksi baca-ulang dan keamanan bitstream konfigurasi".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CPLD juga membutuhkan chip SPI Flash terpisah di luar paket untuk melakukan boot.</p>

  </details>

  <details>
  <summary><h3>E. Proteksi baca-ulang dan keamanan bitstream konfigurasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan bit keamanan (design security) pada GAL/CPLD untuk mencegah ekstraksi pola JEDEC/SVF lewat JTAG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Proteksi baca-ulang dan keamanan bitstream konfigurasi pada Bab 7 (Teknologi Sel Non-Volatil E2CMOS dan Flash pada CPLD) (melibatkan CoolRunner-II, JTAG, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada proteksi baca-ulang dan keamanan bitstream konfigurasi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada proteksi baca-ulang dan keamanan bitstream konfigurasi</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait proteksi baca-ulang dan keamanan bitstream konfigurasi</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CoolRunner-II menyediakan empat tingkat keamanan desain untuk memblokir pembacaan balik maupun penulisan ulang parsial melalui antarmuka JTAG IEEE 1149.1. Sumber: Lattice GAL22LV10 Data Sheet (v06); Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mode aman: Read-back dinonaktifkan; hanya operasi Erase penuh + reprogram ulang yang diizinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan otomasi mengaktifkan security bit setelah pemrograman akhir di lini perakitan. Jika kompetitor menghubungkan kabel JTAG untuk membaca ulang berkas konfigurasi, port hanya mengembalikan pola acak/0 tanpa membocorkan persamaan logika. Latihan: (1) Bagaimana cara memperbarui chip CPLD yang sudah dikunci? (2) Mengapa pin-locking tetap terjaga meski chip di-erase ulang?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup serangan side-channel power analysis (DPA).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek keamanan produksi sebelum melangkah ke arsitektur makro CPLD. Bahasan ini dilanjutkan menuju Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyimpan berkas sumber/JEDEC asli setelah mengunci perangkat produksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Transisi dari SPLD ke Arsitektur CPLD</h2></summary>

<p><strong>Catatan:</strong> Mengapa menumpuk puluhan SPLD di PCB gagal berskala, dan bagaimana CPLD menyatukan banyak Logic Array Block melalui Programmable Interconnect Array. Rujukan utama: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Keterbatasan penskalaan matriks tunggal SPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pertumbuhan kuadratis luas matriks AND-OR ketika jumlah input dan makrocell digandakan dalam satu array datar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keterbatasan penskalaan matriks tunggal SPLD pada Bab 8 (Transisi dari SPLD ke Arsitektur CPLD) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keterbatasan penskalaan matriks tunggal spld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keterbatasan penskalaan matriks tunggal spld</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keterbatasan penskalaan matriks tunggal spld</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu bidang AND tunggal diperbesar dari 16 menjadi 128 input dan 8 menjadi 128 makrocell, jumlah titik silang melonjak secara kuadratis sehingga kapasitansi, daya, dan delay meledak. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik silang array tunggal ~ O(I × P); misal naik 8× input × 16× PT = 128× lebih besar!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memperbesar SPLD 16-input 64-PT (2.048 titik) secara datar menjadi 128-input 1.024-PT membutuhkan 262.144 titik silang — 128× lebih padat dan tidak efisien. Solusi CPLD: pecah menjadi 8 blok kecil masing-masing 16 makrocell yang dihubungkan matriks switching terpusat. Latihan: (1) Bandingkan titik silang array datar 64×512 vs 4 blok 32×128. (2) Mengapa kapasitansi garis panjang merusak waktu tunda?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ideal mengabaikan overhead area matriks interkoneksi pusat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis lahirnya konsep Complex PLD (CPLD). Bahasan ini dilanjutkan menuju "Struktur modular CPLD: LAB / Function Block".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CPLD hanyalah satu array GAL raksasa tanpa segmentasi blok.</p>

  </details>

  <details>
  <summary><h3>B. Struktur modular CPLD: LAB / Function Block</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan organisasi internal blok logika (16 makrocell per LAB pada MAX 3000A atau per FB pada CoolRunner-II).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur modular CPLD: LAB / Function Block pada Bab 8 (Transisi dari SPLD ke Arsitektur CPLD) (melibatkan CPLD, CoolRunner-II, EPM3064A, EPM3256A, EPM3512A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur modular cpld: lab / function block</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur modular cpld: lab / function block</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur modular cpld: lab / function block</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPLD membagi sumber daya menjadi beberapa blok logika identik: Logic Array Block (LAB) pada keluarga MAX Altera, atau Function Block (FB) pada Xilinx CoolRunner-II/XC9500. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah blok = Total_makrocell / makrocell_per_blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Chip EPM3064A (64 makrocell) memiliki 64 / 16 = 4 LAB. Chip EPM3256A (256 makrocell) memiliki 256 / 16 = 16 LAB. Chip EPM3512A (512 makrocell) memiliki 32 LAB. Latihan: (1) Hitung jumlah Function Block pada XC2C256 (16 makrocell/FB). (2) Mengapa pengelompokan 16 makrocell per blok menjadi standar industri yang awet?</p>

  <h4>Batas Cakupan</h4>
  <p>Detail expander di dalam LAB dibahas mendalam di bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka struktural utama untuk memahami datasheet seluruh vendor CPLD. Bahasan ini dilanjutkan menuju "Matriks interkoneksi global (PIA / AIM / ZIA)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas CPLD hanya dari jumlah pin I/O tanpa memeriksa jumlah makrocell dan blok.</p>

  </details>

  <details>
  <summary><h3>C. Matriks interkoneksi global (PIA / AIM / ZIA)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi Programmable Interconnect Array (PIA) dalam menjamin waktu tunda yang seragam dan dapat diprediksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Matriks interkoneksi global (PIA / AIM / ZIA) pada Bab 8 (Transisi dari SPLD ke Arsitektur CPLD) (melibatkan MAX 3000A, CoolRunner-II, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada matriks interkoneksi global (pia / aim / zia)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada matriks interkoneksi global (pia / aim / zia)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait matriks interkoneksi global (pia / aim / zia)</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh input dedikasi, pin I/O, dan keluaran makrocell masuk ke satu bus global terpusat (PIA pada MAX 3000A, AIM pada CoolRunner-II). Setiap sinyal menempuh satu kali lompatan seragam antar blok. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_PD_total = t_in + t_PIA + t_LAB + t_out (deterministik!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada MAX 3000A, perpindahan sinyal dari LAB 1 ke LAB 4 memiliki waktu tunda PIA yang hampir identik dengan perpindahan dari LAB 1 ke LAB 2. Sifat deterministik ini mempermudah pencapaian timing closure tanpa routing acak panjang. Latihan: (1) Bandingkan sifat deterministik delay PIA CPLD terhadap routing bersegmen FPGA. (2) Kapan PIA dapat mengalami kemacetan (routing congestion)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur switch matrix berlapis milik FPGA.</p>

  <h4>Keterkaitan</h4>
  <p>Kelebihan utama CPLD dalam sistem kontrol berpewaktuan ketat. Bahasan ini dilanjutkan menuju "Dedicated control signals: GCLK, GCLR, dan GOE".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perpindahan sinyal antar blok pada CPLD bebas delay tambahan sama sekali.</p>

  </details>

  <details>
  <summary><h3>D. Dedicated control signals: GCLK, GCLR, dan GOE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan jalur clock, reset, dan output enable global ber-skew rendah untuk menjaga kestabilan mesin sinkron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Dedicated control signals: GCLK, GCLR, dan GOE pada Bab 8 (Transisi dari SPLD ke Arsitektur CPLD) (melibatkan CPLD, MAX 3000A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada dedicated control signals: gclk, gclr, dan goe</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada dedicated control signals: gclk, gclr, dan goe (acuan numerik: 4 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait dedicated control signals: gclk, gclr, dan goe</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPLD menyediakan 2–4 pin input dedikasi berkecepatan tinggi yang terhubung langsung ke setiap makrocell melalui jalur distribusi global tanpa membebani matriks logika lokal. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Clock skew antar makrocell dijaga sangat kecil (kurang dari 0,5 ns) dibanding clock turunan logika (gated clock).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>MAX 3000A menyediakan 4 sinyal dedikasi (2 clock global GCLK1/GCLK2, 1 clear global, dan pin OE global). Menggerakkan counter 32-bit memakai GCLK1 menjamin seluruh 32 flip-flop berpindah serentak tanpa glitch atau pelanggaran hold time. Latihan: (1) Mengapa gated clock dari keluaran LUT/makrocell sebaiknya dihindari? (2) Bagaimana cara membuat clock terbagi secara sinkron yang aman (clock enable)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PLL/DLL karena tidak tersedia pada CPLD dasar MAX 3000A/CoolRunner-II.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip wajib desain sinkron pada bab 18 (FSM) dan bab 20 (timing). Bahasan ini dilanjutkan menuju "Kepadatan ekuivalen gerbang dan metrik kapasitas nyata".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sinyal kombinasional hasil gerbang AND sebagai input clock flip-flop untuk menghemat pin.</p>

  </details>

  <details>
  <summary><h3>E. Kepadatan ekuivalen gerbang dan metrik kapasitas nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan angka usable gates (600–10.000 gate pada MAX 3000A) secara kritis dibandingkan jumlah makrocell dan flip-flop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kepadatan ekuivalen gerbang dan metrik kapasitas nyata pada Bab 8 (Transisi dari SPLD ke Arsitektur CPLD) (melibatkan EPM3064A, XC2C64A, EPM3032A, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kepadatan ekuivalen gerbang dan metrik kapasitas nyata</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kepadatan ekuivalen gerbang dan metrik kapasitas nyata (acuan numerik: 6%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kepadatan ekuivalen gerbang dan metrik kapasitas nyata</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu makrocell mengandung 1 flip-flop plus array SOP yang setara kira-kira 15–20 gerbang logika diskrit. Angka usable gates pabrik sering bersifat optimis tergantung struktur desain. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi konservatif: 1 makrocell ≈ 1 register (bit state) + 1 fungsi SOP sedang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Desain membutuhkan 3 buah register 16-bit (48 flip-flop) ditambah 12 output dekoder kombinasional (total 60 makrocell). Pilihan tepat adalah EPM3064A atau XC2C64A (64 makrocell, cadangan 4 makrocell ≈ 6%). Jangan memilih EPM3032A meskipun brosur menyebutnya mampu menampung banyak gerbang kombinasional! Latihan: (1) Pilih ukuran CPLD untuk 90 flip-flop dan 10 sinyal kombinasional. (2) Mengapa pin user I/O selalu lebih sedikit daripada jumlah makrocell pada paket kecil?</p>

  <h4>Batas Cakupan</h4>
  <p>Metrik khusus CPLD, berbeda dengan logic cells/slices FPGA.</p>

  <h4>Keterkaitan</h4>
  <p>Disiplin pemilihan komponen sebelum merancang papan PCB. Bahasan ini dilanjutkan menuju Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih chip 32-makrocell untuk desain 40-bit register dengan alasan kapasitas usable gates di brosur terlihat cukup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Makrocell CPLD: Flip-Flop, Mux, dan Expander Product Term</h2></summary>

<p><strong>Catatan:</strong> Anatomi detail makrocell CPLD modern: opsi D/T/JK/SR flip-flop, bypass kombinasional, parallel expander, dan shared expander. Rujukan utama: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Konfigurasi flip-flop D, T, JK, dan SR terprogram</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi fungsi pencacah dari flip-flop D ke flip-flop T untuk memangkas kebutuhan product term hingga lebih dari separuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konfigurasi flip-flop D, T, JK, dan SR terprogram pada Bab 9 (Makrocell CPLD: Flip-Flop, Mux, dan Expander Product Term) (melibatkan MAX 3000A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konfigurasi flip-flop d, t, jk, dan sr terprogram</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konfigurasi flip-flop d, t, jk, dan sr terprogram (acuan numerik: 83%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konfigurasi flip-flop d, t, jk, dan sr terprogram</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap makrocell MAX 3000A dapat dikonfigurasi secara individual menjadi register D, T, JK, atau SR (atau di-bypass menjadi kombinasional). Pada counter sinkron, persamaan T sering jauh lebih ringkas daripada D. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_k = Q_{k-1} · Q_{k-2} · ... · Q_0 (1 product term per bit untuk counter naik biner!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pencacah biner sinkron 6-bit bit MSB (Q5): memakai flip-flop D membutuhkan 6 product term (Q5 ⊕ (Q4·Q3·Q2·Q1·Q0)). Memakai flip-flop T hanya butuh 1 product term tunggal (T5 = Q4·Q3·Q2·Q1·Q0)! Penghematan PT sebesar 83%. Latihan: (1) Tulis persamaan T3 dan D3 untuk counter 4-bit. (2) Kapan flip-flop D tetap lebih efisien daripada flip-flop T?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup flip-flop DualEDGE khusus CoolRunner-II (dibahas di bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi senjata optimasi utama saat merancang pencacah lebar di CPLD. Bahasan ini dilanjutkan menuju "Parallel expander untuk peminjaman product term antar-makrocell".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh register CPLD hanya mampu bekerja dalam mode D seperti PAL16R8 lawas.</p>

  </details>

  <details>
  <summary><h3>B. Parallel expander untuk peminjaman product term antar-makrocell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penalti waktu tunda tambahan saat meminjam product term dari makrocell tetangga dalam satu LAB MAX 3000A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Parallel expander untuk peminjaman product term antar-makrocell pada Bab 9 (Makrocell CPLD: Flip-Flop, Mux, dan Expander Product Term) (melibatkan MAX 3000A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada parallel expander untuk peminjaman product term antar-makrocell</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada parallel expander untuk peminjaman product term antar-makrocell (acuan numerik: 2,4 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait parallel expander untuk peminjaman product term antar-makrocell</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu fungsi melebihi kuota dasar 5 PT per makrocell, MAX 3000A mengizinkan peminjaman parallel expander dari makrocell sebelah (hingga 32 product term total per makrocell). Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap rantai expander menambah sedikit waktu tunda propagasi (t_PEXP tipikal ~0,8–1,5 ns).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pembanding 10-bit membutuhkan 20 product term pada satu output. Dengan 5 PT dasar + 15 PT pinjaman (3 blok expander @ 5 PT), seluruh pembanding muat dalam satu makrocell dengan tambahan delay ~2,4 ns dibanding jalur normal. Latihan: (1) Berapa makrocell tetangga yang harus dikorbankan bila meminjam 15 PT? (2) Mengapa parallel expander tidak butuh lintasan balik lewat PIA?</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus arsitektur PAL-based CPLD (MAX 3000A); PLA-based CoolRunner-II tidak butuh expander.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana CPLD mengatasi kekakuan batas PT milik SPLD klasik. Bahasan ini dilanjutkan menuju "Shared expander (NAND terbalik bersama dalam satu LAB)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penambahan expander hingga 32 PT tidak memengaruhi frekuensi maksimum jalur kritis.</p>

  </details>

  <details>
  <summary><h3>C. Shared expander (NAND terbalik bersama dalam satu LAB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan shared expander berbasis gerbang NAND yang dapat dipakai bersama oleh banyak makrocell di LAB yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Shared expander (NAND terbalik bersama dalam satu LAB) pada Bab 9 (Makrocell CPLD: Flip-Flop, Mux, dan Expander Product Term) (melibatkan NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada shared expander (nand terbalik bersama dalam satu lab)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada shared expander (nand terbalik bersama dalam satu lab)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait shared expander (nand terbalik bersama dalam satu lab)</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Shared expander adalah satu gerbang AND tunggal dengan keluaran terbalik (NAND) yang diumpankan kembali ke matriks lokal LAB agar beberapa makrocell berbeda dapat memakainya bersamaan. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocok untuk fungsi berpola komplemen umum atau sub-ekspresi bersama dalam satu LAB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu LAB pengendali bus, keempat makrocell alamat membutuhkan kondisi valid bersama (CS_BASE = (A15·A14'·A13·MREQ)') untuk mengaktifkan dekoder masing-masing. Satu shared expander menghitung sinyal itu sekali saja dan membagikannya ke keempat makrocell. Latihan: (1) Bedakan shared expander vs parallel expander dari sisi delay dan pembagian. (2) Kapan fitter otomatis memilih shared expander?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep fungsi, tanpa tabel bit konfigurasi internal Quartus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi mekanisme efisiensi logika internal MAX 3000A. Bahasan ini dilanjutkan menuju "Mode buried macrocell (register tersembunyi tanpa pin I/O)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka pemakaian shared expander menghabiskan 1 pin I/O fisik chip.</p>

  </details>

  <details>
  <summary><h3>D. Mode buried macrocell (register tersembunyi tanpa pin I/O)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghemat pin paket chip dengan menempatkan bit state internal FSM atau counter pada makrocell yang tidak dihubungkan ke pin fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mode buried macrocell (register tersembunyi tanpa pin I/O) pada Bab 9 (Makrocell CPLD: Flip-Flop, Mux, dan Expander Product Term) (melibatkan PAL16R8, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mode buried macrocell (register tersembunyi tanpa pin i/o)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mode buried macrocell (register tersembunyi tanpa pin i/o) (acuan numerik: 2 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mode buried macrocell (register tersembunyi tanpa pin i/o)</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada SPLD seperti PAL16R8, setiap flip-flop terikat ke pin luar. Pada CPLD modern, keluaran makrocell dapat diumpankan kembali ke PIA secara internal (buried) sehingga pin fisiknya tetap bebas dipakai sebagai input murni. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas pin efektif = N_IO_bebas + N_buried_register.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin keadaan 12-state (4 flip-flop) menggerakkan 2 pin output lampu lalu lintas. Pada CPLD, keempat flip-flop state berjalan sebagai buried register sementara hanya 2 pin dipakai sebagai output fisik, menyisakan seluruh pin lain untuk sensor dan tombol. Latihan: (1) Mengapa desain paket QFP-44 dengan 64 makrocell tetap mampu memakai semua 64 makrocell? (2) Sebutkan kerugian kecil saat melakukan debug sinyal buried tanpa test pin.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi Logic Analyzer internal.</p>

  <h4>Keterkaitan</h4>
  <p>Kelebihan vital CPLD atas susunan diskrit GAL/PAL. Bahasan ini dilanjutkan menuju "Kendali clock enable, preset, dan clear per makrocell".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira chip EPM3064A dalam paket 44-pin hanya memiliki 34 flip-flop karena hanya ada 34 pin user I/O.</p>

  </details>

  <details>
  <summary><h3>E. Kendali clock enable, preset, dan clear per makrocell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan clock enable sinkron alih-alih gated clock pada register CPLD agar bebas dari glitch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kendali clock enable, preset, dan clear per makrocell pada Bab 9 (Makrocell CPLD: Flip-Flop, Mux, dan Expander Product Term) (melibatkan MAX 3000A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kendali clock enable, preset, dan clear per makrocell</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kendali clock enable, preset, dan clear per makrocell (acuan numerik: 50 MHz, 20 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kendali clock enable, preset, dan clear per makrocell</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap makrocell MAX 3000A menyediakan sinyal clear, preset, clock, dan clock enable individual (dapat bersumber dari pin global maupun product term lokal). Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat sinkron bersih: seluruh flip-flop dalam satu domain berbagi GCLK; laju update diatur oleh CE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memperbarui register PWM hanya setiap 10 siklus clock sistem 50 MHz, buat sinyal pulsa ENABLE 1-siklus selebar 20 ns lalu hubungkan ke input CE flip-flop (bukan ke pin CLK). Timing analyzer tetap mudah memverifikasi setup/hold seluruh chip. Latihan: (1) Apa bahaya menggunakan keluaran komparator langsung sebagai CLK? (2) Bagaimana inisialisasi awal ditentukan saat Clear dan Preset sama-sama diaktifkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas domain crossing sinkronizer 2-FF secara penuh (bab 20).</p>

  <h4>Keterkaitan</h4>
  <p>Standar emas perancangan HDL untuk CPLD. Bahasan ini dilanjutkan menuju Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi frekuensi clock 50 MHz memakai counter lalu menyambungkannya langsung ke pin clock flip-flop tahap berikutnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate</h2></summary>

<p><strong>Catatan:</strong> Integrasi fisik CPLD dalam sistem tegangan campuran (1,5 V hingga 5,0 V), pengendalian slew rate, open-drain, serta Schmitt-trigger input. Rujukan utama: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. MultiVolt I/O dan translasi level antar tegangan (1,5 V–5,0 V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi bank I/O terpisah pada CPLD agar langsung berperan sebagai level shifter tanpa IC translator tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: MultiVolt I/O dan translasi level antar tegangan (1,5 V–5,0 V) pada Bab 10 (Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate) (melibatkan CoolRunner-II, XC2C64A, MAX 3000A, I2C, TTL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada multivolt i/o dan translasi level antar tegangan (1,5 v–5,0 v)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada multivolt i/o dan translasi level antar tegangan (1,5 v–5,0 v)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait multivolt i/o dan translasi level antar tegangan (1,5 v–5,0 v)</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CoolRunner-II XC2C64A (inti 1,8 V) memiliki 2 bank VCCIO terpisah yang mendukung 1,5 V, 1,8 V, 2,5 V, dan 3,3 V. MAX 3000A (inti 3,3 V) memiliki MultiVolt I/O yang kompatibel 5,0 V, 3,3 V, dan 2,5 V. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompatibilitas logika aman bila V_OH_min(pengirim) ≥ V_IH_min(penerima) dan V_OL_max(pengirim) ≤ V_IL_max(penerima).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler 3,3 V perlu berkomunikasi dengan sensor I2C 1,8 V dan layar LCD paralel 5 V. Dengan satu XC2C64A (Bank 1 = 3,3 V, Bank 2 = 1,8 V), translasi dua arah selesai di dalam chip tanpa IC shifter TXB0104 eksternal. Latihan: (1) Periksa margin noise jika MAX 3000A (3,3 V) menggerakkan input TTL 5 V (V_IH_min = 2,0 V). (2) Mengapa pin VCCIO tidak boleh melebihi rating absolut datasheet?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau translasi level tegangan statis DC.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi paling populer kedua CPLD modern setelah glue logic. Bahasan ini dilanjutkan menuju "Kendali slew rate keluaran untuk menekan EMI dan ringing".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran CPLD 5 V langsung ke input MCU 3,3 V non-tolerant sehingga merusak dioda proteksi ESD.</p>

  </details>

  <details>
  <summary><h3>B. Kendali slew rate keluaran untuk menekan EMI dan ringing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih mode slow slew rate atau fast slew rate berdasarkan panjang jalur PCB dan batas waktu tunda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kendali slew rate keluaran untuk menekan EMI dan ringing pada Bab 10 (Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kendali slew rate keluaran untuk menekan emi dan ringing</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kendali slew rate keluaran untuk menekan emi dan ringing (acuan numerik: 4 ns, 1 ns, 500 MHz, 125 MHz, 2,5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kendali slew rate keluaran untuk menekan emi dan ringing</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slow slew rate memperlambat tepi naik/turun pin output (misal menambah ~2–4 ns delay) guna memangkas komponen frekuensi tinggi harmonisa yang memicu EMI dan overshoot. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi lutut harmonisa f_knee ≈ 0,5 / t_r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tepi cepat t_r = 1 ns menghasilkan harmonisa signifikan hingga f_knee = 500 MHz. Mengaktifkan slow slew rate (t_r = 4 ns) memangkas f_knee menjadi 125 MHz — menurunkan radiasi EMI drastis pada kabel pita panjang. Latihan: (1) Kapan fast slew rate wajib dipertahankan? (2) Hitung f_knee jika t_r = 2,5 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung spektrum FFT radiasi elektromagnetik secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Praktek layout PCB penting pada bab integritas sinyal. Bahasan ini dilanjutkan menuju "Keluaran open-drain untuk Wired-OR dan antarmuka I2C".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan fast slew rate di seluruh pin LED dan relay lambat sehingga memicu ground bounce.</p>

  </details>

  <details>
  <summary><h3>C. Keluaran open-drain untuk Wired-OR dan antarmuka I2C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi pin CPLD menjadi open-drain agar dapat berbagi jalur bus bersama tanpa risiko hubung singkat (contention).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keluaran open-drain untuk Wired-OR dan antarmuka I2C pada Bab 10 (Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate) (melibatkan I2C, CPLD, Verilog)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keluaran open-drain untuk wired-or dan antarmuka i2c</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keluaran open-drain untuk wired-or dan antarmuka i2c (acuan numerik: 4,7 kΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keluaran open-drain untuk wired-or dan antarmuka i2c</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Driver open-drain hanya menarik pin ke GND (logika 0) atau melepasnya ke Hi-Z (logika 1 dibentuk resistor pull-up eksternal). Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Logika Wired-AND: jalur bernilai LOW jika salah satu atau lebih perangkat menarik ke GND.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga sinyal peringatan suhu aktif-rendah (/OT1, /OT2, /OT3) dari berbagai papan masuk ke satu jalur interrupt bersama /FAULT menggunakan keluaran open-drain CPLD dan satu resistor pull-up 4,7 kΩ ke 3,3 V. Tidak terjadi bus contention walaupun dua papan aktif bersamaan. Latihan: (1) Hitung arus sink saat pin menarik GND dari 3,3 V via pull-up 4,7 kΩ. (2) Bagaimana cara membuat open-drain di HDL (Verilog)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus R_max pull-up I2C (sudah rinci di Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat merancang peripheral I2C/SMBus di CPLD. Bahasan ini dilanjutkan menuju "Input Schmitt-trigger (histeresis) untuk sinyal lambat/berderau".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengemudikan bus bersama dengan keluaran push-pull biasa sehingga arus hubung-singkat memanaskan chip.</p>

  </details>

  <details>
  <summary><h3>D. Input Schmitt-trigger (histeresis) untuk sinyal lambat/berderau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaktifkan histeresis Schmitt-trigger pada pin input CoolRunner-II untuk mencegah osilasi palsu akibat tombol atau sensor lambat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Input Schmitt-trigger (histeresis) untuk sinyal lambat/berderau pada Bab 10 (Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate) (melibatkan CMOS, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada input schmitt-trigger (histeresis) untuk sinyal lambat/berderau</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada input schmitt-trigger (histeresis) untuk sinyal lambat/berderau (acuan numerik: 80 mV, 300 mV, 160 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait input schmitt-trigger (histeresis) untuk sinyal lambat/berderau</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input CMOS biasa berosilasi (chattering) saat sinyal melintasi titik ambang dengan lambat atau berderau. Schmitt-trigger memiliki dua ambang terpisah: V_T+ (naik) dan V_T− (turun). Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar pita histeresis V_hyst = V_T+ − V_T−.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal RC tombol reset naik perlahan dengan riak derau ±80 mV. Input CMOS standar dapat memicu 5 kali pulsa clock palsu! Dengan Schmitt-trigger ber-histeresis 300 mV (lebih besar dari riak 160 mV pk-pk), hanya 1 transisi bersih yang diteruskan ke logika internal. Latihan: (1) Mengapa input Schmitt-trigger juga mendukung sinyal 1,5 V pada XC2C64A? (2) Apa risiko menyambung kapasitor besar langsung ke pin input tanpa histeresis?</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai ambang V_T+/V_T− spesifik merujuk ke tabel DC datasheet.</p>

  <h4>Keterkaitan</h4>
  <p>Fitur andalan CoolRunner-II untuk antarmuka lingkungan industri berderau. Bahasan ini dilanjutkan menuju "Fitur bus-hold, weak pull-up, dan programmable ground".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Schmitt-trigger saja sudah cukup menghilangkan pantulan mekanis (bouncing) 10 ms tombol tanpa debouncer digital.</p>

  </details>

  <details>
  <summary><h3>E. Fitur bus-hold, weak pull-up, dan programmable ground</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamankan pin tidak terpakai agar tidak mengambang (floating) dan mengurangi arus bocor CMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Fitur bus-hold, weak pull-up, dan programmable ground pada Bab 10 (Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate) (melibatkan CPLD, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada fitur bus-hold, weak pull-up, dan programmable ground</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada fitur bus-hold, weak pull-up, dan programmable ground</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait fitur bus-hold, weak pull-up, dan programmable ground</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pin input mengambang berada di tegangan tengah VDD/2 sehingga menyalakan transistor PMOS dan NMOS serentak (shoot-through current). CPLD menyediakan weak pull-up, bus-hold, atau ground terprogram. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan wajib: tidak boleh ada satu pun pin input CMOS yang dibiarkan floating tanpa pull-up/pull-down.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada XC2C64A, menghubungkan pin tak terpakai sebagai programmable ground lalu menyambungkannya ke bidang GND PCB menambah jalur pengembalian arus lokal sekaligus menekan ground bounce. Latihan: (1) Mengapa fitur bus-hold lebih hemat daya daripada pull-up resistor pada bus tiga-keadaan? (2) Apa akibat mengaktifkan pull-up internal pada pin yang di luar ditarik kuat ke GND?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kemasan BGA ball-out.</p>

  <h4>Keterkaitan</h4>
  <p>Praktek desain keandalan DC standar pada setiap papan CPLD. Bahasan ini dilanjutkan menuju "Hot-socketing (hot-plug) dan pencegahan arus bocor balik".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan 15 pin input cadangan CPLD mengambang di udara sehingga arus standby membengkak.</p>

  </details>

  <details>
  <summary><h3>F. Hot-socketing (hot-plug) dan pencegahan arus bocor balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan CPLD dapat dipasang atau diberi sinyal sebelum rel daya VCC aktif tanpa merusak dioda input.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Hot-socketing (hot-plug) dan pencegahan arus bocor balik pada Bab 10 (Arsitektur I/O Bank, MultiVolt, dan Kendali Slew Rate) (melibatkan CPLD, MAX 3000A, CoolRunner-II, CMOS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada hot-socketing (hot-plug) dan pencegahan arus bocor balik</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada hot-socketing (hot-plug) dan pencegahan arus bocor balik</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait hot-socketing (hot-plug) dan pencegahan arus bocor balik</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPLD hot-pluggable seperti MAX 3000A dan CoolRunner-II membatasi arus bocor input selama VCC = 0 V agar tidak menyalakan chip secara parasitik (back-powering) lewat pin data. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arus bocor I/O saat power-off dijaga sangat kecil (umumnya mikroampere).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kartu ekspansi ditancapkan ke backplane aktif saat sinyal bus 3,3 V sudah berjalan sebelum pin VCC kartu menyentuh konektor. Dukungan hot-socketing mencegah lonjakan arus dan kerusakan sel I/O CPLD. Latihan: (1) Apa fenomena back-powering pada IC CMOS konvensional? (2) Mengapa pin power-on I/O harus berada di Hi-Z?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit eFuse hot-swap catu daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kesiapan CPLD untuk sistem telekomunikasi dan rak server modular. Bahasan ini dilanjutkan menuju Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua chip 3,3 V lama aman menerima sinyal aktif saat VCC chip masih mati.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi Arsitektur Industri 1: Altera/Intel MAX 3000A</h2></summary>

<p><strong>Catatan:</strong> Bedah mendalam arsitektur keluarga EEPROM CPLD paling populer (EPM3032A hingga EPM3512A), LAB, PIA, dan perhitungan waktu tunda. Rujukan utama: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a).</p>

  <details>
  <summary><h3>A. Ikhtisar lini perangkat EPM3032A hingga EPM3512A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih anggota keluarga MAX 3000A yang tepat berdasarkan kebutuhan makrocell, jumlah LAB, I/O, dan paket.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ikhtisar lini perangkat EPM3032A hingga EPM3512A pada Bab 11 (Studi Arsitektur Industri 1: Altera/Intel MAX 3000A) (melibatkan EPM3032A, EPM3512A, MAX 3000A, EPM3064A, EPM3128A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ikhtisar lini perangkat epm3032a hingga epm3512a</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ikhtisar lini perangkat epm3032a hingga epm3512a (acuan numerik: 20%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ikhtisar lini perangkat epm3032a hingga epm3512a</li>
    <li>Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MAX 3000A mencakup 5 density: EPM3032A (32 MC, 2 LAB), EPM3064A (64 MC, 4 LAB), EPM3128A (128 MC, 8 LAB), EPM3256A (256 MC, 16 LAB), dan EPM3512A (512 MC, 32 LAB). Seluruhnya memakai sel CMOS EEPROM 3,3 V. Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio konsisten: 16 makrocell per LAB; 6 Output Enable global (10 OE pada EPM3512A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin kontrol memiliki 48 register state/counter, 14 sinyal kombinasional, dan membutuhkan 30 user I/O. EPM3032A terlalu kecil (32 MC). EPM3064A (64 MC, 4 LAB, tersedia dalam paket TQFP-44 dengan 34 I/O) memenuhi seluruh syarat dengan cadangan 2 MC dan 4 I/O. Latihan: (1) Hitung jumlah LAB pada EPM3256A. (2) Mengapa penting menyisakan 15–20% cadangan makrocell untuk revisi masa depan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup seri lanjutan MAX II/MAX V yang memakai arsitektur LUT berbasis Flash.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh konkret pertama dari keluarga CPLD komersial. Bahasan ini dilanjutkan menuju "Model pewaktuan dan pin-to-pin delay 4,5 ns MAX 3000A".</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih paket EPM3064ATC44 tanpa mengecek bahwa 4 pin digunakan JTAG sehingga tidak bisa dipakai sebagai I/O bebas bila ISP aktif.</p>

  </details>

  <details>
  <summary><h3>B. Model pewaktuan dan pin-to-pin delay 4,5 ns MAX 3000A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung t_PD, t_CO, t_SU, dan f_CNT maksimum dari grade kecepatan −4, −5, −6, −7, dan −10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Model pewaktuan dan pin-to-pin delay 4,5 ns MAX 3000A pada Bab 11 (Studi Arsitektur Industri 1: Altera/Intel MAX 3000A) (melibatkan MAX 3000A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada model pewaktuan dan pin-to-pin delay 4,5 ns max 3000a</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada model pewaktuan dan pin-to-pin delay 4,5 ns max 3000a (acuan numerik: 4,5 ns, 227,3 MHz, 10 ns, 25 ns, 15 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait model pewaktuan dan pin-to-pin delay 4,5 ns max 3000a</li>
    <li>Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datasheet MAX 3000A mencatat pin-to-pin logic delay tercepat 4,5 ns (grade −4) dan frekuensi counter maksimum hingga 227,3 MHz. Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_CNT_max = 1 / (t_SU + t_CO_internal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk varian komersial ekonomis EPM3064ATC44-10 (pin-to-pin t_PD = 10 ns): jalur dekoder alamat kombinasional selesai dalam 10 ns. Jika CPU bus memiliki jendela akses 25 ns, masih tersisa margin 15 ns yang sangat longgar. Latihan: (1) Berapa periode minimum counter pada 227,3 MHz? (2) Mengapa grade kecepatan lebih cepat (−4) berharga jauh lebih mahal daripada −10?</p>

  <h4>Batas Cakupan</h4>
  <p>Angka pasti t_SU/t_CO tiap sub-grade diambil dari tabel timing AC resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan perancangan timing closure bab 20. Bahasan ini dilanjutkan menuju "Mode hemat daya per makrocell (Power-Saving Mode)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh jalur yang melewati 3 tingkat parallel expander tetap memiliki delay 4,5 ns.</p>

  </details>

  <details>
  <summary><h3>C. Mode hemat daya per makrocell (Power-Saving Mode)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan konsumsi daya aktif dengan mengaktifkan bit Turbo-Off pada makrocell non-kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mode hemat daya per makrocell (Power-Saving Mode) pada Bab 11 (Studi Arsitektur Industri 1: Altera/Intel MAX 3000A) (melibatkan MAX 3000A, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mode hemat daya per makrocell (power-saving mode)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mode hemat daya per makrocell (power-saving mode) (acuan numerik: 50%, 50 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mode hemat daya per makrocell (power-saving mode)</li>
    <li>Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MAX 3000A menyediakan bit power-saving per makrocell yang memangkas arus sense amplifier lebih dari 50% per makrocell dengan kompensasi sedikit tambahan waktu tunda. Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total daya = P_macrocell_turbo + P_macrocell_lowpower + P_IO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 64 makrocell di EPM3064A, hanya 8 makrocell (antarmuka bus 50 MHz) yang butuh kecepatan penuh (Turbo On). Sebanyak 56 makrocell sisanya (LED, tombol, dekoder lambat) disetel ke Power-Saving Mode, memangkas konsumsi daya dinamis hampir setengahnya. Latihan: (1) Mengapa fitur ini disebut penghematan lokal tanpa mengorbankan jalur kritis? (2) Apa konsekuensi mengaktifkan Turbo-Off pada sinyal ber-delay ketat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan thermal resistance θ_JA paket.</p>

  <h4>Keterkaitan</h4>
  <p>Trik optimasi daya penting untuk CPLD berbasis EEPROM sense-amp. Bahasan ini dilanjutkan menuju "Kepatuhan bus PCI dan dukungan industrial −40 °C hingga +85 °C".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur semua makrocell ke Turbo-On secara default padahal 80% logika bekerja di bawah 1 MHz.</p>

  </details>

  <details>
  <summary><h3>D. Kepatuhan bus PCI dan dukungan industrial −40 °C hingga +85 °C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi syarat pewaktuan antarmuka bus PCI 33 MHz / 3,3 V–5 V pada MAX 3000A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kepatuhan bus PCI dan dukungan industrial −40 °C hingga +85 °C pada Bab 11 (Studi Arsitektur Industri 1: Altera/Intel MAX 3000A) (melibatkan MAX 3000A, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kepatuhan bus pci dan dukungan industrial −40 °c hingga +85 °c</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kepatuhan bus pci dan dukungan industrial −40 °c hingga +85 °c (acuan numerik: 7 ns, 11 ns, 33 MHz, 4,5 ns, 6 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kepatuhan bus pci dan dukungan industrial −40 °c hingga +85 °c</li>
    <li>Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Varian speed grade −4 hingga −10 pada MAX 3000A memenuhi spesifikasi waktu dan tingkat tegangan PCI Local Bus Rev. 2.2 (setup 7 ns, clock-to-out 11 ns untuk PCI 33 MHz). Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periode PCI 33 MHz = 30,3 ns; syarat CPLD t_CO ≤ 11 ns dan t_SU ≤ 7 ns.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena EPM3064A MultiVolt I/O mendukung sinyal 5 V maupun 3,3 V secara langsung dengan t_PD hingga 4,5 ns, satu chip mampu berfungsi penuh sebagai target state machine antarmuka PCI tanpa IC transceiver ekstra. Latihan: (1) Hitung margin waktu jika t_CO = 6 ns dan t_SU = 4 ns pada PCI 33 MHz. (2) Apa pentingnya rentang suhu industrial untuk perangkat pabrik?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kesesuaian fisik/timing PCI dasar, bukan protokol PCI Express.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti fleksibilitas historis MAX 3000A di peralatan industri dan telekomunikasi. Bahasan ini dilanjutkan menuju "Alur desain Quartus II/Lite dan verifikasi laporan fitting".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat kapasitas beban pin dan slew rate pada bus PCI.</p>

  </details>

  <details>
  <summary><h3>E. Alur desain Quartus II/Lite dan verifikasi laporan fitting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca laporan Fitter (.fit.rpt) untuk memastikan pemakaian makrocell, pinout, expander, dan status timing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Alur desain Quartus II/Lite dan verifikasi laporan fitting pada Bab 11 (Studi Arsitektur Industri 1: Altera/Intel MAX 3000A) (melibatkan EPM3064A, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada alur desain quartus ii/lite dan verifikasi laporan fitting</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada alur desain quartus ii/lite dan verifikasi laporan fitting (acuan numerik: 84%, 112 MHz, 50 MHz, 11,1 ns, 100%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait alur desain quartus ii/lite dan verifikasi laporan fitting</li>
    <li>Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan fitting menampilkan persentase makrocell terpakai, penggunaan shared/parallel expander, sinyal global, serta apakah seluruh pin assignment berhasil dikunci (pin-locking). Sumber: Altera Corporation MAX 3000A Programmable Logic Device Family Data Sheet (m3000a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator sehat desain: utilisasi makrocell ≤ 85% dan 0 pelanggaran setup/hold (slack ≥ 0 ns).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah sintesis, laporan menunjukkan EPM3064A memakai 54/64 makrocell (84%), 2 shared expander, dan f_max = 112 MHz untuk target 50 MHz (slack positif +11,1 ns). Desain aman diprogram dan dicetak ke PCB. Latihan: (1) Apa tindakan pertama jika pemakaian makrocell mencapai 100% dan Fitter gagal? (2) Mengapa pin assignment tidak boleh dipaksa ke pin yang memblokir JTAG?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempraktikkan klik antarmuka GUI langkah demi langkah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke pemrograman HDL bab 17. Bahasan ini dilanjutkan menuju Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencetak berkas Gerber PCB sebelum menjalankan kompilasi dan uji pin-locking di perangkat lunak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi Arsitektur Industri 2: Xilinx/AMD CoolRunner-II</h2></summary>

<p><strong>Catatan:</strong> Bedah mendalam CPLD ultra-rendah daya 1,8 V berbasis arsitektur PLA modern, Fast Zero Power (FZP), DualEDGE flip-flop, dan DataGATE. Rujukan utama: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief.</p>

  <details>
  <summary><h3>A. Keluarga CoolRunner-II (XC2C32A hingga XC2C512) dan arsitektur PLA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur PLA 40-input 56-PT di Function Block CoolRunner-II terhadap arsitektur PAL + expander MAX 3000A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keluarga CoolRunner-II (XC2C32A hingga XC2C512) dan arsitektur PLA pada Bab 12 (Studi Arsitektur Industri 2: Xilinx/AMD CoolRunner-II) (melibatkan CoolRunner-II, XC2C32A, PLA, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keluarga coolrunner-ii (xc2c32a hingga xc2c512) dan arsitektur pla</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keluarga coolrunner-ii (xc2c32a hingga xc2c512) dan arsitektur pla (acuan numerik: 100%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keluarga coolrunner-ii (xc2c32a hingga xc2c512) dan arsitektur pla</li>
    <li>Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap Function Block (FB) XC2C64A berisi 16 makrocell dengan matriks PLA 40 input dan 56 product term bersama (100% product term routability tanpa penalti expander terpisah). Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>XC2C64A: 4 FB × 16 MC = 64 MC; tegangan inti VCC = 1,8 V (1,7–1,9 V); t_PD tercepat 4,6 ns.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada desain dekoder besar yang mengonsumsi 24 PT di 1 makrocell dan 2 PT di 15 makrocell lain (total 54 PT), seluruh blok tetap muat di 1 Function Block CoolRunner-II (batas 56 PT) tanpa meminjam atau mengorbankan makrocell tetangga! Latihan: (1) Hitung sisa PT pada Function Block tersebut. (2) Mengapa arsitektur PLA menjaga pinout retention jauh lebih baik saat revisi logika?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada XC2C64A sebagai wakil representatif keluarga 0,18 µm CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Pembanding langsung atas arsitektur PAL-based MAX 3000A (bab 11). Bahasan ini dilanjutkan menuju "Fitur DualEDGE flip-flop dan CoolCLOCK (pembagi-pengganda clock)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arsitektur PLA di CoolRunner-II memiliki keterbatasan delay tinggi seperti PLA bipolar klasik.</p>

  </details>

  <details>
  <summary><h3>B. Fitur DualEDGE flip-flop dan CoolCLOCK (pembagi-pengganda clock)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan throughput transfer data dua kali lipat pada clock yang sama memakai mode DualEDGE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Fitur DualEDGE flip-flop dan CoolCLOCK (pembagi-pengganda clock) pada Bab 12 (Studi Arsitektur Industri 2: Xilinx/AMD CoolRunner-II) (melibatkan CoolRunner-II)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada fitur dualedge flip-flop dan coolclock (pembagi-pengganda clock)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada fitur dualedge flip-flop dan coolclock (pembagi-pengganda clock) (acuan numerik: 100 Mbps, 100 MHz, 50 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait fitur dualedge flip-flop dan coolclock (pembagi-pengganda clock)</li>
    <li>Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CoolRunner-II menyediakan flip-flop DualEDGE yang dapat dipicu pada tepi naik MAUPUN tepi turun clock sekaligus. CoolCLOCK memadukan clock divider dan doubler internal untuk memangkas daya jalur clock. Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju transfer DualEDGE = 2 × f_CLK (efek mirip DDR pada sistem logika!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah register geser sinkron menerima aliran data 100 Mbps. Memakai flip-flop biasa butuh clock 100 MHz. Dengan mengaktifkan DualEDGE pada CoolRunner-II, clock sistem cukup 50 MHz — memangkas separuh daya dinamis switching jalur distribusi clock! Latihan: (1) Apa syarat duty cycle clock agar DualEDGE aman tanpa pelanggaran setup/hold? (2) Sebutkan kerugian jika clock memiliki duty cycle 30/70.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sirkuit analog PLL karena CoolCLOCK murni digital.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh inovasi tingkat makrocell pada CPLD generasi lanjut. Bahasan ini dilanjutkan menuju "DataGATE: pemblokiran sinyal input untuk hemat daya dinamis".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan DualEDGE tanpa memastikan sumber clock memiliki duty cycle mendekati 50%.</p>

  </details>

  <details>
  <summary><h3>C. DataGATE: pemblokiran sinyal input untuk hemat daya dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan fitur DataGATE untuk menahan perubahan tegangan input yang tidak sedang dibutuhkan agar tidak membebani matriks internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: DataGATE: pemblokiran sinyal input untuk hemat daya dinamis pada Bab 12 (Studi Arsitektur Industri 2: Xilinx/AMD CoolRunner-II) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada datagate: pemblokiran sinyal input untuk hemat daya dinamis</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada datagate: pemblokiran sinyal input untuk hemat daya dinamis (acuan numerik: 30 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait datagate: pemblokiran sinyal input untuk hemat daya dinamis</li>
    <li>Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DataGATE adalah sakelar latch pass-transistor di setiap pin input yang dapat dikendalikan logika internal untuk memutus sinyal switching berkecepatan tinggi saat mode hemat daya aktif. Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_dinamis = Σ (α · C · V² · f); DataGATE menekan faktor aktivitas α → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perangkat genggam, bus data eksternal 16-bit terus berubah-ubah 30 MHz menuju perangkat lain. Saat CPLD tidak sedang dipilih (/CS = 1), DataGATE mengunci input sehingga arus dinamis CPLD turun drastis seakan bus diam. Latihan: (1) Apa beda penghematan DataGATE vs mode tidur MCU? (2) Mengapa pin input penting seperti tombol wakeup tidak boleh diblokir DataGATE?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip fungsional DataGATE.</p>

  <h4>Keterkaitan</h4>
  <p>Fitur unik untuk sistem bertenaga baterai portabel. Bahasan ini dilanjutkan menuju "Anggaran daya VCC, VCCIO, dan ICCSB pada XC2C64A".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci jalur sinyal yang justru berfungsi sebagai pemanggil keluar dari mode standby.</p>

  </details>

  <details>
  <summary><h3>D. Anggaran daya VCC, VCCIO, dan ICCSB pada XC2C64A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung umur baterai dan konsumsi total daya XC2C64A berdasarkan tabel DC datasheet DS311.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Anggaran daya VCC, VCCIO, dan ICCSB pada XC2C64A pada Bab 12 (Studi Arsitektur Industri 2: Xilinx/AMD CoolRunner-II) (melibatkan XC2C64A, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada anggaran daya vcc, vccio, dan iccsb pada xc2c64a</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada anggaran daya vcc, vccio, dan iccsb pada xc2c64a (acuan numerik: 31 µA, 100 µA, 43 µA, 165 µA, 16 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait anggaran daya vcc, vccio, dan iccsb pada xc2c64a</li>
    <li>Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DS311 mencatat VCC inti 1,7–1,9 V, VCCIO 1,5–3,3 V, VCCAUX (JTAG) 1,7–3,6 V. Arus standby komersial tipikal 31 µA (maks 100 µA), industrial tipikal 43 µA (maks 165 µA). Pada mode zero-power terbaik (product brief) turun hingga ~12–16 µA. Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_total = (VCC × I_CC) + (VCCIO × I_IO_dinamis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor IoT memakai baterai 3,0 V 1.000 mAh (dengan buck 1,8 V efisiensi 85%) dalam mode standby 99% waktu. Pada batas terburuk industrial XC2C64A (I_CCSB maks 165 µA @ 1,9 V → 313,5 µW), arus sisi baterai ≈ 123 µA. Umur baterai ≈ 1.000 mAh / 0,123 mA ≈ 8.130 jam (~11,1 bulan). Pada nilai tipikal 43 µA, umur melonjak lebih dari 3,5 tahun! Latihan: (1) Hitung daya standby tipikal komersial (31 µA @ 1,9 V). (2) Mengapa VCCAUX terpisah penting saat pemrograman JTAG?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung self-discharge baterai atau beban perangkat lain di papan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan disiplin membaca nilai min/max datasheet dari Buku 31. Bahasan ini dilanjutkan menuju "Perbandingan langsung: GAL22V10 vs MAX 3000A vs CoolRunner-II".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka tipikal 15 µA untuk desain industrial 85 °C yang sebenarnya membutuhkan anggaran hingga 165 µA.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan langsung: GAL22V10 vs MAX 3000A vs CoolRunner-II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks pemilihan teknis lengkap antara tiga generasi utama PLD/CPLD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbandingan langsung: GAL22V10 vs MAX 3000A vs CoolRunner-II pada Bab 12 (Studi Arsitektur Industri 2: Xilinx/AMD CoolRunner-II) (melibatkan GAL22V10, MAX 3000A, CoolRunner-II, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbandingan langsung: gal22v10 vs max 3000a vs coolrunner-ii</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbandingan langsung: gal22v10 vs max 3000a vs coolrunner-ii (acuan numerik: 5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbandingan langsung: gal22v10 vs max 3000a vs coolrunner-ii</li>
    <li>Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiganya sama-sama non-volatil instant-on berkecepatan 4–5 ns, tetapi berbeda tajam di kepadatan, tegangan inti, daya standby, serta fleksibilitas routing. Sumber: Xilinx DS311 XC2C64A CoolRunner-II CPLD Data Sheet (2004–2008); CoolRunner-II Product Brief.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter pembanding: kapasitas MC, arsitektur FB, tegangan inti/IO, arus standby, dan ISP JTAG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Desain retro 5 V sederhana (8 output) → GAL22V10. Antarmuka sistem 3,3 V/5 V berbiaya rendah (64–256 MC) → MAX 3000A. Perangkat portabel bertenaga baterai 1,8 V–3,3 V berdaya mikroampere → CoolRunner-II XC2C64A. Latihan: (1) Perangkat mana yang paling unggul untuk pinout retention? (2) Sebutkan dua kesamaan mendasar antara MAX 3000A dan CoolRunner-II.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan keluarga CPLD seri baru seperti MAX 10 atau MachXO.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus perangkat industri utama sebelum masuk ke JTAG dan metodologi desain. Bahasan ini dilanjutkan menuju Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih CoolRunner-II 1,8 V untuk papan lama 5 V murni tanpa memperhatikan batas maksimum VCCIO 3,6 V.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Antarmuka Pemrograman Dalam Sistem (ISP) dan JTAG</h2></summary>

<p><strong>Catatan:</strong> Standar IEEE 1149.1 (JTAG) dan IEEE 1532 untuk memprogram ulang CPLD langsung di atas PCB tanpa melepas chip dari soket. Rujukan utama: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Evolusi dari programmer eksternal (DIP socket) ke ISP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan teknis dan logistik pemrograman langsung di PCB (In-System Programming).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Evolusi dari programmer eksternal (DIP socket) ke ISP pada Bab 13 (Antarmuka Pemrograman Dalam Sistem (ISP) dan JTAG) (melibatkan PAL, GAL, CPLD, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada evolusi dari programmer eksternal (dip socket) ke isp</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada evolusi dari programmer eksternal (dip socket) ke isp (acuan numerik: 4 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait evolusi dari programmer eksternal (dip socket) ke isp</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Chip lama (PAL/GAL DIP) harus dicabut, dimasukkan ke soket programmer khusus, lalu dipasang lagi. CPLD paket SMD (TQFP/QFN/BGA) diprogram langsung di papan melalui 4 pin JTAG. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan biaya: meniadakan soket mekanis mahal dan mengurangi risiko kaki IC bengkok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada produksi 1.000 papan kontroler SMT, teknisi cukup menempelkan pogo-pin header JTAG selama 2 detik di stasiun uji akhir untuk memprogram CPLD sekaligus menguji sambungan solder papan. Latihan: (1) Mengapa soket fisik tidak praktis untuk paket VQFP-100 atau BGA-56? (2) Sebutkan satu risiko jika jalur JTAG tidak diberi titik uji (test point) di PCB.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas programmer paralel antik tahun 1980-an.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar operasional pemrograman CPLD di laboratorium. Bahasan ini dilanjutkan menuju "Empat sinyal inti JTAG IEEE 1149.1 (TCK, TMS, TDI, TDO)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain PCB CPLD SMD tanpa menyisakan header atau test point untuk antarmuka JTAG.</p>

  </details>

  <details>
  <summary><h3>B. Empat sinyal inti JTAG IEEE 1149.1 (TCK, TMS, TDI, TDO)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri fungsi masing-masing pin TAP (Test Access Port) dan cara merangkai beberapa chip dalam satu daisy chain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Empat sinyal inti JTAG IEEE 1149.1 (TCK, TMS, TDI, TDO) pada Bab 13 (Antarmuka Pemrograman Dalam Sistem (ISP) dan JTAG) (melibatkan JTAG, CPLD, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada empat sinyal inti jtag ieee 1149.1 (tck, tms, tdi, tdo)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada empat sinyal inti jtag ieee 1149.1 (tck, tms, tdi, tdo)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait empat sinyal inti jtag ieee 1149.1 (tck, tms, tdi, tdo)</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TCK: clock sinkron uji; TMS: pemilih transisi state machine TAP; TDI: input data serial; TDO: output data serial. Pin TDO chip pertama disambungkan ke TDI chip kedua dalam rantai seri. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TCK dan TMS terhubung paralel ke seluruh chip; TDI/TDO terhubung seri berantai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah papan memiliki 1 CPLD EPM3064A dan 1 prosesor ARM dalam satu rantai JTAG: Header TDI → CPLD TDI, CPLD TDO → ARM TDI, ARM TDO → Header TDO. Semua chip tetap dapat diprogram atau diuji independen memakai perintah BYPASS. Latihan: (1) Berapa resistor pull-up/pull-down disarankan pada TMS dan TCK agar TAP tidak aktif acak? (2) Apa akibat jika TDO chip 1 tersambung ke TDO chip 2?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bit stream instruksi IR/DR tingkat rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Praktek wajib perancangan perangkat keras modern. Bahasan ini dilanjutkan menuju "Mesin keadaan TAP Controller (16 state)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung seluruh pin TDI bersama secara paralel atau lupa memasang pull-down pada pin TCK.</p>

  </details>

  <details>
  <summary><h3>C. Mesin keadaan TAP Controller (16 state)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana kombinasi nilai TMS pada setiap tepi naik TCK memindahkan controller antara Shift-IR dan Shift-DR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mesin keadaan TAP Controller (16 state) pada Bab 13 (Antarmuka Pemrograman Dalam Sistem (ISP) dan JTAG) (melibatkan FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mesin keadaan tap controller (16 state)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mesin keadaan tap controller (16 state)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mesin keadaan tap controller (16 state)</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TAP Controller adalah FSM 16-state standar yang mereset kembali ke state Test-Logic-Reset bila TMS ditahan tinggi (1) selama 5 siklus TCK berturut-turut. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reset universal JTAG: 5× TCK dengan TMS = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat programmer mulai berkomunikasi, langkah pertama selalu mengirim 5 pulsa TCK dengan TMS = 1 untuk memastikan seluruh chip di rantai berada di state Test-Logic-Reset yang seragam sebelum memuat instruksi baru. Latihan: (1) Sebutkan fungsi dua cabang utama FSM TAP (DR-Scan dan IR-Scan). (2) Mengapa TMS dicuplik pada tepi naik TCK sementara TDO berubah pada tepi turun?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menampilkan tabel transisi lengkap ke-16 state.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan ketahanan sinkronisasi protokol IEEE 1149.1. Bahasan ini dilanjutkan menuju "Standar IEEE 1532 untuk pemrograman ISP cepat dan terpadu".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira TDO diperbarui di tepi naik TCK yang sama dengan pencuplikan TDI chip berikutnya.</p>

  </details>

  <details>
  <summary><h3>D. Standar IEEE 1532 untuk pemrograman ISP cepat dan terpadu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran bit ISP_Done dan fitur pull-up I/O internal selama proses pemrograman berlangsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Standar IEEE 1532 untuk pemrograman ISP cepat dan terpadu pada Bab 13 (Antarmuka Pemrograman Dalam Sistem (ISP) dan JTAG) (melibatkan CPLD, MAX 3000A, POF, SVF)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada standar ieee 1532 untuk pemrograman isp cepat dan terpadu</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada standar ieee 1532 untuk pemrograman isp cepat dan terpadu (acuan numerik: 60%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait standar ieee 1532 untuk pemrograman isp cepat dan terpadu</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IEEE 1532 menyeragamkan instruksi hapus, program, dan verifikasi lintas vendor CPLD. MAX 3000A menyertakan bit ISP_Done dan resistor pull-up I/O sementara agar papan luar tidak menerima sinyal acak saat chip sedang diprogram. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu pemrograman tipikal CPLD 64–128 MC melalui JTAG berkisar 0,5–3 detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika listrik mati ketika pemrograman baru selesai 60%, bit ISP_Done belum ter-set. Saat daya menyala kembali, MAX 3000A menahan seluruh pin I/O pada impedansi tinggi (Hi-Z) sehingga motor atau aktuator tidak bergerak tak terkendali! Latihan: (1) Apa pentingnya fitur pin pull-up selama ISP di papan nyata? (2) Sebutkan format berkas standar ISP (JEDEC, POF, SVF, XSVF).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas script otomatisasi Jam STAPL secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keamanan operasional ketika memperbarui logika di lapangan. Bahasan ini dilanjutkan menuju "Boundary-Scan Testing (BST) untuk deteksi hubung-singkat PCB".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan output CPLD mempertahankan nilai logika lamanya selama siklus Erase berlangsung.</p>

  </details>

  <details>
  <summary><h3>E. Boundary-Scan Testing (BST) untuk deteksi hubung-singkat PCB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan register boundary-scan di tiap pin I/O untuk menguji solder open/short tanpa probe jarum fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Boundary-Scan Testing (BST) untuk deteksi hubung-singkat PCB pada Bab 13 (Antarmuka Pemrograman Dalam Sistem (ISP) dan JTAG) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada boundary-scan testing (bst) untuk deteksi hubung-singkat pcb</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada boundary-scan testing (bst) untuk deteksi hubung-singkat pcb</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait boundary-scan testing (bst) untuk deteksi hubung-singkat pcb</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Register BST menyelipkan sel flip-flop transparan di antara logika inti dan setiap pin I/O luar. Alat uji dapat memaksa pin bernilai 0/1 dan membaca balik status pin tetangga guna mendeteksi solder bridging. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keunggulan: mampu menguji jalur PCB tersembunyi di bawah kemasan BGA yang tak terjangkau osiloskop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada papan CPLD BGA-56, tester menyetel pin bola B2 menjadi 1 lalu membaca bola tetangga C2. Jika C2 ikut berubah menjadi 1 padahal seharusnya terputus, terdeteksi hubung singkat solder (bridge) tepat di antara B2 dan C2 tanpa membongkar papan! Latihan: (1) Bedakan mode EXTEST dan SAMPLE/PRELOAD. (2) Mengapa pin power dan ground tidak memiliki sel BST?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak ATPG komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai tambah besar JTAG di luar sekadar pemrograman ulang. Bahasan ini dilanjutkan menuju Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap JTAG hanya berguna untuk mengunduh berkas program saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Format Berkas Konfigurasi: JEDEC, POF, SVF, dan XSVF</h2></summary>

<p><strong>Catatan:</strong> Memahami isi berkas hasil sintesis dan pemetaan fuse/konfigurasi agar tidak tertukar saat produksi maupun pemrograman lapangan via mikrokontroler. Rujukan utama: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Struktur berkas JEDEC (.jed) pada PAL, GAL, dan CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca header utama, peta fuse (L), checksum fuse (C), dan security bit pada berkas teks ASCII JEDEC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur berkas JEDEC (.jed) pada PAL, GAL, dan CPLD pada Bab 14 (Format Berkas Konfigurasi: JEDEC, POF, SVF, dan XSVF) (melibatkan PAL, GAL, CPLD, JESD3, GAL22V10)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur berkas jedec (.jed) pada pal, gal, dan cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur berkas jedec (.jed) pada pal, gal, dan cpld</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur berkas jedec (.jed) pada pal, gal, dan cpld</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format JEDEC (JESD3) adalah standar berkas teks ASCII berisi urutan alamat fuse biner 0/1. Penanda 'L' menunjuk nomor awal fuse, 'C' memuat checksum 16-bit isi array, dan 'G1' menandakan pengaktifan security bit. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi integritas: hitung checksum seluruh baris fuse dan bandingkan dengan field C di akhir berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengompilasi persamaan dekoder GAL22V10, muncul berkas dekoder.jed dengan 'QF5892*' (total 5.892 fuse), baris 'L0000 101100...' serta checksum 'C4A2F*'. Jika programmer menghasilkan checksum berbeda, ada kesalahan transmisi atau tipe chip yang salah. Latihan: (1) Apa arti penanda 'F0*' atau 'F1*' pada berkas JEDEC? (2) Mengapa berkas JEDEC mudah di-diff dalam sistem kontrol versi Git?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan nomor bit fuse-map per produk.</p>

  <h4>Keterkaitan</h4>
  <p>Berkas utama yang digunakan untuk pemrograman GAL dan CoolRunner-II. Bahasan ini dilanjutkan menuju "Berkas POF, JAM/STAPL, dan SVF untuk ekosistem CPLD".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengedit angka 0/1 pada berkas .jed secara manual tanpa memperbarui checksum akhir C.</p>

  </details>

  <details>
  <summary><h3>B. Berkas POF, JAM/STAPL, dan SVF untuk ekosistem CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format berkas yang tepat untuk programmer meja kerja terhadap pemrograman otomatis berbasis mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Berkas POF, JAM/STAPL, dan SVF untuk ekosistem CPLD pada Bab 14 (Format Berkas Konfigurasi: JEDEC, POF, SVF, dan XSVF) (melibatkan POF, STAPL, SVF, CPLD, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada berkas pof, jam/stapl, dan svf untuk ekosistem cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada berkas pof, jam/stapl, dan svf untuk ekosistem cpld (acuan numerik: 400 KB, 35 KB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait berkas pof, jam/stapl, dan svf untuk ekosistem cpld</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>POF (Programmer Object File) adalah format biner milik Altera/Intel. SVF (Serial Vector Format) berisi perintah teks JTAG portabel independen vendor. JAM/STAPL adalah skrip eksekusi ringan untuk prosesor tertanam. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran berkas: SVF (teks) besar; XSVF (biner terkompresi) jauh lebih hemat ruang Flash mikrokontroler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin industri memiliki mikrokontroler utama yang juga harus memperbarui CPLD di papan anak saat boot. Menyimpan berkas SVF teks 400 KB boros ruang; mengonversinya menjadi XSVF biner 35 KB memungkinkan file muat di dalam Flash internal MCU. Latihan: (1) Bandingkan portabilitas SVF vs POF lintas alat programmer. (2) Mengapa checksum wajib dicek sebelum mengirim vektor SVF?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menulis parser XSVF dalam bahasa C di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju pembaruan lapangan (in-field upgrade). Bahasan ini dilanjutkan menuju "Checksum dan verifikasi pasca-pemrograman".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim berkas .jed mentah langsung ke jalur TDI JTAG tanpa menerjemahkannya ke urutan vektor JTAG.</p>

  </details>

  <details>
  <summary><h3>C. Checksum dan verifikasi pasca-pemrograman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan mekanisme verifikasi tiga tahap: Blank Check, Program, dan Verify Read-back.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Checksum dan verifikasi pasca-pemrograman pada Bab 14 (Format Berkas Konfigurasi: JEDEC, POF, SVF, dan XSVF) (melibatkan OTP, PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada checksum dan verifikasi pasca-pemrograman</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada checksum dan verifikasi pasca-pemrograman</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait checksum dan verifikasi pasca-pemrograman</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blank check memastikan seluruh sel dalam kondisi terhapus bersih sebelum ditulis. Verify membandingkan isi fisik chip pasca-pemrograman terhadap berkas sumber sebelum security bit dikunci. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tingkat keberhasilan lini produksi diukur dari pass rate verifikasi tahap akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Programmer gagal saat langkah Verify pada alamat fuse 2.048. Pemeriksaan ulang menunjukkan tegangan VCC programming sedikit drop ke 4,4 V akibat kabel terlalu panjang; perbaikan catu menuntaskan masalah. Latihan: (1) Mengapa Blank Check diwajibkan pada chip OTP PAL? (2) Apa dampak melakukan Verify setelah security bit G1 diprogram?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prosedur QA dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan hasil pemrograman di lab dan pabrik. Bahasan ini dilanjutkan menuju "Manajemen versi firmware logika dan pelabelan fisik chip".</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah verifikasi otomatis demi menghemat 1 detik waktu pemrograman per unit.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen versi firmware logika dan pelabelan fisik chip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun konvensi penamaan berkas dan pelabelan stiker revisi pada perangkat PLD/CPLD produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Manajemen versi firmware logika dan pelabelan fisik chip pada Bab 14 (Format Berkas Konfigurasi: JEDEC, POF, SVF, dan XSVF) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada manajemen versi firmware logika dan pelabelan fisik chip</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada manajemen versi firmware logika dan pelabelan fisik chip (acuan numerik: 8 bit, 0xFF, 0x13)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait manajemen versi firmware logika dan pelabelan fisik chip</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan software di PC, logika PLD tidak selalu mudah menampilkan nomor versi di layar. Menyertakan register ID versi 4–8 bit (read-only) yang dapat dibaca CPU sangat membantu pelacakan lapangan. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format register versi: REV[7:4] = Mayor, REV[3:0] = Minor (misal 0x21 = v2.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di papan CPU + CPLD, satu alamat memori I/O (misal 0xFF) dipetakan sebagai register read-only CPLD yang mengembalikan konstanta 0x13. Saat troubleshooting jarak jauh, teknisi cukup membaca alamat tersebut untuk tahu persis revisi CPLD yang terpasang! Latihan: (1) Berapa makrocell dibutuhkan untuk register konstanta 8-bit? (2) Mengapa pin ID versi jauh lebih andal daripada stiker kertas yang mudah lepas?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar sistem PLM enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Praktik terbaik profesional dari meja kerja insinyur. Bahasan ini dilanjutkan menuju "Rekonstruksi logika lama (migrasi PAL ke GAL/CPLD)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan berjam-jam melacak bug yang ternyata disebabkan chip CPLD di papan masih memakai revisi v1.0 lama.</p>

  </details>

  <details>
  <summary><h3>E. Rekonstruksi logika lama (migrasi PAL ke GAL/CPLD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur migrasi aman ketika chip PAL lawas berstatus End-of-Life (EOL) harus diganti GAL atau CPLD modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Rekonstruksi logika lama (migrasi PAL ke GAL/CPLD) pada Bab 14 (Format Berkas Konfigurasi: JEDEC, POF, SVF, dan XSVF) (melibatkan PAL, GAL, CPLD, PAL16L8, GAL16V8D)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada rekonstruksi logika lama (migrasi pal ke gal/cpld)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada rekonstruksi logika lama (migrasi pal ke gal/cpld) (acuan numerik: 100%, 4 ns, 25 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait rekonstruksi logika lama (migrasi pal ke gal/cpld)</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Migrasi dilakukan dengan menyalin persamaan fungsional/tabel kebenaran (bukan sekadar menyalin pinout mentah), memverifikasi level tegangan (5 V vs 3,3 V tolerant), serta memeriksa margin waktu t_PD dan polaritas. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesetaraan: jalankan testbench simulasi pada vektor uji yang identik terhadap model lama dan baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengganti PAL16L8 lama yang mulai langka dengan GAL16V8D, berkas .jed PAL16L8 tidak selalu langsung kompatibel biner, namun dapat dikonversi memakai utilitas konversi PAL-ke-GAL lalu diuji ulang seluruh 100% vektor fungsinya. Latihan: (1) Mengapa perbedaan kecepatan (GAL 4 ns menggantikan PAL 25 ns) justru kadang memicu glitch baru di papan lama? (2) Apa pentingnya mengecek kapasitansi dan arus drive output?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek teknis legal/perangkat milik sendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk pemeliharaan sistem industri dan instrumen lawas. Bahasan ini dilanjutkan menuju Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti IC 25 ns dengan chip ultra-cepat 4 ns tanpa memeriksa ulang race condition dan ringing jalur PCB.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Bahasa Deskripsi Perangkat Keras Klasik: CUPL dan ABEL</h2></summary>

<p><strong>Catatan:</strong> Pengenalan bahasa pemrograman PLD era SPLD/GAL (WinCUPL dan ABEL) untuk menyusun persamaan logika, tabel kebenaran, dan berkas JEDEC. Rujukan utama: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL.</p>

  <details>
  <summary><h3>A. Struktur program WinCUPL untuk GAL16V8 dan GAL22V10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis berkas .PLD lengkap berisi deklarasi Header, Pin Assignment, operator logika, dan persamaan SOP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur program WinCUPL untuk GAL16V8 dan GAL22V10 pada Bab 15 (Bahasa Deskripsi Perangkat Keras Klasik: CUPL dan ABEL) (melibatkan GAL16V8, GAL22V10, CUPL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur program wincupl untuk gal16v8 dan gal22v10</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur program wincupl untuk gal16v8 dan gal22v10</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur program wincupl untuk gal16v8 dan gal22v10</li>
    <li>Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CUPL menggunakan operator: ! (NOT), &amp; (AND), # (OR), $ (XOR). Ekstensi .d menunjuk masukan D flip-flop, .oe untuk output enable, dan .ar/.sp untuk reset/preset. Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: !CS_RAM = A15 &amp; !A14 &amp; !MREQ;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada GAL22V10, persamaan pencacah 1-bit toggle ditulis: Q0.d = !Q0; sedangkan kontrol reset asinkron ditulis: Q0.ar = RST;. Setelah dikompilasi WinCUPL, dihasilkan berkas .jed dan laporan .doc yang merinci jumlah PT terpakai per pin! Latihan: (1) Tulis persamaan CUPL untuk output aktif-rendah /CS_IO yang aktif saat A15=1, A14=1, dan /IORQ=0. (2) Apa arti operator ! sebelum nama pin?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau sintaks inti CUPL yang dipakai untuk SPLD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat tercepat untuk memprogram GAL16V8/GAL22V10 hingga saat ini. Bahasan ini dilanjutkan menuju "Mendefinisikan tabel kebenaran (TABLE) dan rentang alamat (FIELD)".</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan titik koma (;) di akhir persamaan atau menukar operator &amp; dan #.</p>

  </details>

  <details>
  <summary><h3>B. Mendefinisikan tabel kebenaran (TABLE) dan rentang alamat (FIELD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan penulisan dekoder 7-segmen dan rentang alamat heksadesimal menggunakan fitur FIELD dan TABLE di CUPL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mendefinisikan tabel kebenaran (TABLE) dan rentang alamat (FIELD) pada Bab 15 (Bahasa Deskripsi Perangkat Keras Klasik: CUPL dan ABEL) (melibatkan CUPL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mendefinisikan tabel kebenaran (table) dan rentang alamat (field)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mendefinisikan tabel kebenaran (table) dan rentang alamat (field) (acuan numerik: 8 KiB, 64 KiB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mendefinisikan tabel kebenaran (table) dan rentang alamat (field)</li>
    <li>Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FIELD mengelompokkan beberapa pin input menjadi satu bus vektor. Operator rentang (misal ADDR:[8000..BFFF]) otomatis dikonversi kompilator menjadi persamaan SOP terminimasi. Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>FIELD Addr = [A15..A0]; !CS_ROM = Addr:[0..7];</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mendekode 1 area memori 8 KiB pada ruang alamat 64 KiB (8 blok × 8 KiB), cukup satu baris: !CS_RAM = Addr:[8000..9FFF]; tanpa menuliskan tiga kali aljabar Boolean manual. Latihan: (1) Tulis blok TABLE CUPL untuk mengubah input biner 2-bit menjadi kode Gray 2-bit. (2) Apa keuntungan memakai sintaks FIELD untuk keterbacaan skema?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup seluruh ekspresi lanjutan WinCUPL.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi risiko kesalahan ketik saat mendekode bus lebar. Bahasan ini dilanjutkan menuju "Sintaks mesin keadaan (SEQUENCE) pada CUPL dan ABEL".</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas rentang alamat tidak sejajar pangkat dua (non-aligned) sehingga menyedot banyak product term.</p>

  </details>

  <details>
  <summary><h3>C. Sintaks mesin keadaan (SEQUENCE) pada CUPL dan ABEL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengimplementasikan diagram keadaan (FSM) langsung dengan pernyataan PRESENT dan NEXT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Sintaks mesin keadaan (SEQUENCE) pada CUPL dan ABEL pada Bab 15 (Bahasa Deskripsi Perangkat Keras Klasik: CUPL dan ABEL) (melibatkan CUPL, ABEL, FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada sintaks mesin keadaan (sequence) pada cupl dan abel</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada sintaks mesin keadaan (sequence) pada cupl dan abel</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait sintaks mesin keadaan (sequence) pada cupl dan abel</li>
    <li>Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kata kunci SEQUENCE mengelompokkan register state. Setiap state dijelaskan dengan transisi kondisi IF ... NEXT ..., dan kompilator otomatis menurunkan persamaan SOP untuk flip-flop D. Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur: PRESENT S0 IF IN NEXT S1; DEFAULT NEXT S0;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>FSM detektor urutan lampu lalu lintas 3-state (MERAH → HIJAU → KUNING) ditulis ringkas dalam 6 baris SEQUENCE. WinCUPL otomatis meminimalkan SOP setiap bit register state dan memverifikasi tidak ada konflik transisi. Latihan: (1) Tambahkan state darurat KEDIP ketika input FAULT aktif. (2) Mengapa klausa DEFAULT wajib ditulis untuk mencegah state terkunci (lock-up)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi encoding one-hot lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar praktis sebelum masuk ke Verilog/VHDL pada bab 16–18. Bahasan ini dilanjutkan menuju "Simulasi vektor uji dengan WinSIM (.SI file)".</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mendefinisikan transisi keluar dari state tidak terpakai sehingga chip macet bila terkena gangguan daya.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi vektor uji dengan WinSIM (.SI file)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun berkas vektor simulasi untuk memverifikasi kebenaran persamaan logika sebelum memprogram chip fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Simulasi vektor uji dengan WinSIM (.SI file) pada Bab 15 (Bahasa Deskripsi Perangkat Keras Klasik: CUPL dan ABEL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada simulasi vektor uji dengan winsim (.si file)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada simulasi vektor uji dengan winsim (.si file)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait simulasi vektor uji dengan winsim (.si file)</li>
    <li>Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas simulasi .SI berisi daftar pin (ORDER) dan baris vektor uji (0, 1 untuk input; L, H, X untuk ekspektasi output). Kompilator membandingkan hasil simulasi terhadap ekspektasi baris per baris. Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tuntas untuk n ≤ 8 input: 2^n baris vektor exhaustive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dekoder alamat 4-input diuji seluruh 16 kombinasi masukannya di WinSIM. Saat satu baris gagal (diharapkan L tetapi keluar H), bug polaritas aktif-rendah langsung tertangkap di komputer sebelum satu chip pun diprogram! Latihan: (1) Tuliskan 4 baris vektor uji untuk gerbang XOR 2-input. (2) Apa arti simbol 'C' pada baris clock simulasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau simulasi fungsional (bukan timing gate-level).</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan kebiasaan simulasi sebelum perangkat keras. Bahasan ini dilanjutkan menuju "Transisi dari CUPL/ABEL menuju VHDL dan Verilog".</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasang chip di papan tanpa simulasi lalu menyalahkan chip rusak ketika logika terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari CUPL/ABEL menuju VHDL dan Verilog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui kapan bahasa SPLD klasik sudah tidak memadai dan kapan harus beralih ke HDL standar industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Transisi dari CUPL/ABEL menuju VHDL dan Verilog pada Bab 15 (Bahasa Deskripsi Perangkat Keras Klasik: CUPL dan ABEL) (melibatkan CUPL, ABEL, VHDL, Verilog, GAL22V10)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada transisi dari cupl/abel menuju vhdl dan verilog</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada transisi dari cupl/abel menuju vhdl dan verilog</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait transisi dari cupl/abel menuju vhdl dan verilog</li>
    <li>Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CUPL/ABEL sangat cepat untuk GAL22V10 (≤10 makrocell), namun tidak cocok untuk desain modular ratusan makrocell. CPLD seperti MAX 3000A dan CoolRunner-II dirancang penuh untuk VHDL dan Verilog. Sumber: Lattice GAL22V10 Data Sheet; praktik standar sintesis SPLD/GAL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: 1 chip GAL → CUPL/ABEL; CPLD ≥ 32 MC → Verilog/VHDL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek arbitrase bus 64-makrocell ditulis jauh lebih bersih dalam 80 baris modul Verilog yang terstruktur, dapat diuji dengan testbench otomatis, serta portabel dipindahkan dari MAX 3000A ke CoolRunner-II tanpa menulis ulang persamaan Boolean mentah. Latihan: (1) Sebutkan dua keunggulan Verilog/VHDL dibandingkan CUPL. (2) Mengapa memahami persamaan SOP dasar tetap membantu saat membaca laporan hasil sintesis Verilog?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan SystemVerilog tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke bab 16 (Verilog dan VHDL untuk CPLD). Bahasan ini dilanjutkan menuju Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan menulis desain CPLD 256-makrocell menggunakan ratusan baris persamaan Boolean datar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Verilog dan VHDL untuk Sintesis CPLD</h2></summary>

<p><strong>Catatan:</strong> Penulisan kode HDL yang hemat product term dan ramah arsitektur CPLD: kombinasional, sekuensial, tri-state, serta penghindaran latch tak disengaja. Rujukan utama: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018).</p>

  <details>
  <summary><h3>A. Gaya penulisan kombinasional ramah CPLD (assign &amp; always @*)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis dekoder alamat dan multiplexer dalam Verilog yang langsung tersintesis menjadi SOP ringkas tanpa latch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Gaya penulisan kombinasional ramah CPLD (assign &amp; always @*) pada Bab 16 (Verilog dan VHDL untuk Sintesis CPLD) (melibatkan CPLD, VHDL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada gaya penulisan kombinasional ramah cpld (assign &amp; always @*)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada gaya penulisan kombinasional ramah cpld (assign &amp; always @*)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait gaya penulisan kombinasional ramah cpld (assign &amp; always @*)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan kontinu (assign) cocok untuk fungsi Boolean sederhana. Blok always @(*) (atau process di VHDL) dipakai untuk case/if-else dengan syarat seluruh cabang menetapkan nilai output. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan anti-latch: beri nilai default di baris pertama blok always @(*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dekoder: assign cs_ram_n = ~(addr[15] &amp; ~addr[14] &amp; ~mreq_n); langsung tersintesis menjadi tepat 1 product term tunggal dan 1 inverter keluaran. Latihan: (1) Tulis potongan always @(*) untuk mux 4-ke-1 bebas latch. (2) Mengapa latch yang tidak sengaja terbentuk berbahaya bagi timing CPLD?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sintaks sintesis dasar, bukan simulasi event queue rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi utama menulis aplikasi bab 17–19. Bahasan ini dilanjutkan menuju "Gaya penulisan sekuensial sinkron (always @(posedge clk))".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan cabang else pada blok if di always @(*) sehingga synthesizer diam-diam membuat latch.</p>

  </details>

  <details>
  <summary><h3>B. Gaya penulisan sekuensial sinkron (always @(posedge clk))</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan flip-flop D dengan asynchronous reset dan synchronous clock enable yang bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Gaya penulisan sekuensial sinkron (always @(posedge clk)) pada Bab 16 (Verilog dan VHDL untuk Sintesis CPLD) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada gaya penulisan sekuensial sinkron (always @(posedge clk))</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada gaya penulisan sekuensial sinkron (always @(posedge clk))</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait gaya penulisan sekuensial sinkron (always @(posedge clk))</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan non-blocking assignment (&lt;=) di dalam blok always @(posedge clk) agar simulasi akurat mencerminkan perpindahan register paralel di perangkat keras. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur baku: if (!rst_n) q &lt;= 0; else if (ce) q &lt;= d;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register 8-bit dengan clock enable dan reset aktif-rendah memakai tepat 8 makrocell CPLD tanpa tambahan logika clock gating. Latihan: (1) Apa perbedaan hasil sintesis antara blocking (=) dan non-blocking (&lt;=) dalam rantai shift register 2-FF? (2) Mengapa reset sinkron vs asinkron memiliki trade-off product term di CPLD?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi multi-clock kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Standar industri wajib di seluruh desain CPLD modern. Bahasan ini dilanjutkan menuju "Inferensi buffer tri-state dan pin bidirectional (inout)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan assignment blocking (=) di dalam blok register sekuensial sehingga memicu race condition saat simulasi.</p>

  </details>

  <details>
  <summary><h3>C. Inferensi buffer tri-state dan pin bidirectional (inout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan pin bus dua arah pada CPLD menggunakan nilai impedansi tinggi 1'bz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Inferensi buffer tri-state dan pin bidirectional (inout) pada Bab 16 (Verilog dan VHDL untuk Sintesis CPLD) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada inferensi buffer tri-state dan pin bidirectional (inout)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada inferensi buffer tri-state dan pin bidirectional (inout)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait inferensi buffer tri-state dan pin bidirectional (inout)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator kondisional assign data_bus = oe ? data_out : 8'hZZ; memerintahkan synthesizer memetakan sinyal oe langsung ke mux output enable makrocell. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membaca bus: data_in = data_bus; (ketika oe = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada antarmuka bus data mikrokontroler 8-bit, hanya ketika cs_n == 0 dan rd_n == 0 sinyal oe bernilai 1 untuk mengemudi bus data; selain itu pin CPLD melepas bus (Hi-Z) agar tidak bertabrakan dengan RAM/ROM lain. Latihan: (1) Apa yang terjadi jika oe bernilai 1 secara bersamaan saat CPU sedang menulis? (2) Mengapa tri-state internal di dalam blok CPLD harus dihindari (hanya di pin I/O)?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tri-state pin I/O eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada bab 19 (antarmuka bus dan periferal). Bahasan ini dilanjutkan menuju "Konversi kode aritmetika dan batas pemakaian adder/multiplier di CPLD".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung dua sinyal internal dengan 1'bz di dalam CPLD padahal bus internal CPLD memakai mux.</p>

  </details>

  <details>
  <summary><h3>D. Konversi kode aritmetika dan batas pemakaian adder/multiplier di CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan ledakan product term ketika mensintesis operasi penjumlahan, pengurangan, atau perkalian lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konversi kode aritmetika dan batas pemakaian adder/multiplier di CPLD pada Bab 16 (Verilog dan VHDL untuk Sintesis CPLD) (melibatkan CPLD, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konversi kode aritmetika dan batas pemakaian adder/multiplier di cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konversi kode aritmetika dan batas pemakaian adder/multiplier di cpld (acuan numerik: 8 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konversi kode aritmetika dan batas pemakaian adder/multiplier di cpld</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan 1-bit sederhana butuh sedikit PT, tetapi ripple-carry adder lebar atau pengali 8×8 bit memakan sangat banyak product term jika dipaksa dalam SOP dua tingkat. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi kasar: multiplier N×N murni kombinasional tidak cocok untuk CPLD kecil (&lt;128 MC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan sederhana counter &lt;= counter + 1; (16-bit) hanya butuh ~16 makrocell menggunakan mode flip-flop T atau carry-save lokal. Sebaliknya, ekspresi y &lt;= a * b; (8×8 bit) dapat menghabiskan ratusan makrocell dan membuat fitting gagal di EPM3064A! Latihan: (1) Kapan perkalian dengan konstanta 2^k jauh lebih murah (cukup shift bit)? (2) Sebutkan alternatif serial jika harus mengalikan dua bilangan pada CPLD kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas blok DSP multiplier (hanya ada di FPGA).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga desain tetap realistis terhadap kapasitas CPLD. Bahasan ini dilanjutkan menuju "Penyusunan testbench mandiri untuk verifikasi fungsional".</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis operator perkalian (*) atau pembagian (/) sembarangan pada kode CPLD 64-makrocell.</p>

  </details>

  <details>
  <summary><h3>E. Penyusunan testbench mandiri untuk verifikasi fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang testbench Verilog sederhana yang membangkitkan clock, reset, stimulus, dan pengecekan otomatis (self-checking).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Penyusunan testbench mandiri untuk verifikasi fungsional pada Bab 16 (Verilog dan VHDL untuk Sintesis CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada penyusunan testbench mandiri untuk verifikasi fungsional</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada penyusunan testbench mandiri untuk verifikasi fungsional</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait penyusunan testbench mandiri untuk verifikasi fungsional</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Testbench adalah modul non-sintesis yang membungkus Device Under Test (DUT), menyuntikkan pola uji, lalu menampilkan PASS/FAIL via $display atau assert. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur: inisialisasi → reset → stimulus berurutan → pemeriksaan keluaran → $finish.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Testbench untuk dekoder alamat menguji 8 rentang alamat penting secara otomatis dan mencetak pesan ERROR jika ada satu pun pin /CS yang aktif bersamaan (overlap). Latihan: (1) Mengapa dua pin /CS aktif bersamaan adalah kesalahan fatal pada bus memori? (2) Apa keuntungan testbench self-checking dibandingkan sekadar melihat gelombang secara manual?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip dasar testbench tanpa UVM/SystemVerilog.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kebenaran fungsional sebelum proses fitting dan pemrograman fisik. Bahasan ini dilanjutkan menuju Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan simulasi testbench pada perubahan kecil 1 baris kode yang ternyata memicu bug.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Alur Sintesis, Optimasi Product Term, dan Fitting CPLD</h2></summary>

<p><strong>Catatan:</strong> Tahapan kompilasi dari kode HDL/CUPL menjadi netlist gate, minimasi Espresso, technology mapping ke LAB/FB, serta pin-locking. Rujukan utama: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Tahapan alur sintesis: RTL → Optimasi → Fit → Timing → JED/POF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan lima tahapan utama toolchain CPLD serta mengenali berkas keluaran penting pada tiap tahap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Tahapan alur sintesis: RTL → Optimasi → Fit → Timing → JED/POF pada Bab 17 (Alur Sintesis, Optimasi Product Term, dan Fitting CPLD) (melibatkan POF)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada tahapan alur sintesis: rtl → optimasi → fit → timing → jed/pof</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada tahapan alur sintesis: rtl → optimasi → fit → timing → jed/pof</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait tahapan alur sintesis: rtl → optimasi → fit → timing → jed/pof</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur dimulai dari parsing HDL menjadi persamaan logika (RTL), diikuti minimasi Boolean (algoritma Espresso/SIS), pemetaan ke blok LAB/FB (Fitting), verifikasi Static Timing Analysis (STA), dan pembuatan berkas pemrograman. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Iterasi ulang hanya terjadi bila tahap Fit gagal atau Timing slack bernilai negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika laporan tahap Fitting menyebutkan 'Insufficient product terms in LAB 2', desainer tidak perlu langsung mengganti chip; lakukan faktorisasi persamaan atau relaksasi kunci pin untuk memberi ruang bagi fitter memindahkan sebagian makrocell ke LAB 3. Latihan: (1) Apa bedanya kesalahan sintesis sintaks dengan kegagalan Fitting? (2) Mengapa STA harus dijalankan setelah Fitting selesai?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan arsitektur internal synthesizer berlisensi.</p>

  <h4>Keterkaitan</h4>
  <p>Peta jalan lengkap dari ide kode sampai chip siap diprogram. Bahasan ini dilanjutkan menuju "Algoritma minimasi heuristik Espresso untuk variabel banyak".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan (warning) jumlah product term tinggi pada laporan sintesis.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma minimasi heuristik Espresso untuk variabel banyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa metode K-map manual berhenti efektif pada lebih dari 5 variabel dan digantikan heuristik Espresso.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Algoritma minimasi heuristik Espresso untuk variabel banyak pada Bab 17 (Alur Sintesis, Optimasi Product Term, dan Fitting CPLD) (melibatkan K-map, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada algoritma minimasi heuristik espresso untuk variabel banyak</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada algoritma minimasi heuristik espresso untuk variabel banyak</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait algoritma minimasi heuristik espresso untuk variabel banyak</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sel K-map tumbuh eksponensial 2^n. Untuk 16 variabel (65.536 sel), metode eksak Quine-McCluskey pun terlalu lambat. Espresso menemukan solusi dekat-optimal dengan tiga operasi: EXPAND, IRREDUNDANT, dan REDUCE. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompleksitas K-map = 2^n; pada 20 variabel mencapai 1.048.576 kombinasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dekoder alamat 20-bit (A19–A0), K-map manual sama sekali mustahil. Espresso langsung menghasilkan persamaan SOP minimum dalam waktu kurang dari 50 milidetik untuk mengaktifkan 8 rentang chip-select berbeda. Latihan: (1) Mengapa solusi heuristik Espresso tetap sangat dekat dengan minimum global untuk sebagian besar kasus CPLD? (2) Apa pengaruh don't care pada hasil Espresso?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kode sumber algoritma Espresso.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori K-map bab 2 dengan kenyataan sintesis otomatis. Bahasan ini dilanjutkan menuju "Strategi pin-locking dan dampak perubahan logika pada PCB jadi".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil optimasi perangkat lunak hanya berlaku jika seluruh input disusun manual dalam tabel kebenaran.</p>

  </details>

  <details>
  <summary><h3>C. Strategi pin-locking dan dampak perubahan logika pada PCB jadi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan ruang cadangan LAB/FB agar revisi logika tetap memakai susunan pin PCB yang sudah dicetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Strategi pin-locking dan dampak perubahan logika pada PCB jadi pada Bab 17 (Alur Sintesis, Optimasi Product Term, dan Fitting CPLD) (melibatkan MAX 3000A, CoolRunner-II, PLA, CPLD, PAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada strategi pin-locking dan dampak perubahan logika pada pcb jadi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada strategi pin-locking dan dampak perubahan logika pada pcb jadi (acuan numerik: 70%, 20%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait strategi pin-locking dan dampak perubahan logika pada pcb jadi</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pin-locking adalah penguncian penugasan sinyal ke nomor pin fisik tertentu. Ketika PCB sudah dicetak, menggeser satu pin berarti memutus/menyolder ulang kawat jumper. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target aman desain awal: utilisasi makrocell ≤ 75%–80% dan product term ≤ 70%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Altera MAX 3000A mendukung advanced pin-locking; CoolRunner-II menonjolkan pinout retention berkat PLA 56-PT bersama. Jika papan awal hanya memanfaatkan 45/64 makrocell (70%), penambahan 1 filter debounce baru masih dapat dikompilasi tanpa memindahkan satu pun pin lama. Latihan: (1) Mengapa membiarkan 20% cadangan makrocell penting sebelum mencetak Gerber? (2) Bandingkan kemudahan pin-locking antara PLA CPLD dan PAL CPLD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik board swap pin pada level skema Altium/KiCad.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu pertimbangan industri paling menentukan dalam memilih CPLD. Bahasan ini dilanjutkan menuju "Menghindari fan-in berlebihan dan pemecahan blok logika".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi 63 dari 64 makrocell pada desain v1.0 sehingga revisi bug sekecil apa pun memaksa cetak ulang PCB.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari fan-in berlebihan dan pemecahan blok logika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekan jumlah sinyal input unik yang masuk ke satu LAB/FB (batas fan-in) agar Fitting berhasil mulus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menghindari fan-in berlebihan dan pemecahan blok logika pada Bab 17 (Alur Sintesis, Optimasi Product Term, dan Fitting CPLD) (melibatkan MAX 3000A, CoolRunner-II)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menghindari fan-in berlebihan dan pemecahan blok logika</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menghindari fan-in berlebihan dan pemecahan blok logika (acuan numerik: 14 pin, 10 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menghindari fan-in berlebihan dan pemecahan blok logika</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap LAB MAX 3000A atau Function Block CoolRunner-II memiliki batas maksimum input yang ditarik dari PIA/AIM (misal 36 input di MAX 3000A, 40 input di CoolRunner-II). Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat Fitting FB: jumlah sinyal unik dari seluruh makrocell dalam 1 blok ≤ batas fan-in FB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat dekoder alamat masing-masing membaca 14 pin berbeda (total 56 input unik). Jika seluruhnya dipaksa masuk ke satu FB CoolRunner-II (batas 40 input), fitter akan gagal walaupun baru memakai 4/16 makrocell! Solusi: bagi menjadi 2 FB (masing-masing 28 input unik). Latihan: (1) Hitung jumlah input unik maksimum bila 2 fungsi berbagi 10 pin alamat A0–A9. (2) Bagaimana cara menolong fitter mengelompokkan sinyal?</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai batas fan-in spesifik bergantung pada keluarga CPLD.</p>

  <h4>Keterkaitan</h4>
  <p>Penyebab paling sering kegagalan Fitting yang membingungkan pemula. Bahasan ini dilanjutkan menuju "Laporan pemanfaatan sumber daya dan evaluasi margin ekspansi".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa pemakaian makrocell dan lupa bahwa batas fan-in Function Block juga dapat jenuh.</p>

  </details>

  <details>
  <summary><h3>E. Laporan pemanfaatan sumber daya dan evaluasi margin ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit metrik utama laporan fitter sebelum menyatakan desain siap masuk tahap produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Laporan pemanfaatan sumber daya dan evaluasi margin ekspansi pada Bab 17 (Alur Sintesis, Optimasi Product Term, dan Fitting CPLD) (melibatkan XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada laporan pemanfaatan sumber daya dan evaluasi margin ekspansi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada laporan pemanfaatan sumber daya dan evaluasi margin ekspansi (acuan numerik: 75%, 68%, 72%, 4,2 ns, 0,3 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait laporan pemanfaatan sumber daya dan evaluasi margin ekspansi</li>
    <li>Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit laporan meliputi: (1) Persentase makrocell &amp; register, (2) Jumlah PT per blok, (3) Fan-in per LAB/FB, (4) Status pin-locking, (5) Static Timing Slack seluruh jalur. Sumber: Altera MAX 3000A Datasheet (m3000a); Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus: 0 error, seluruh jalur positif slack (≥ 0 ns), utilisasi MC ≤ 85%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan desain final menunjukkan: XC2C64A menggunakan 48/64 MC (75%), PT rata-rata 38/56 per FB (68%), fan-in maks 29/40 (72%), slack setup terburuk +4,2 ns. Desain lulus audit produksi dengan ruang ekspansi sehat. Latihan: (1) Jika PT satu blok mencapai 56/56, langkah mitigasi apa yang sebaiknya dilakukan sebelum rilis? (2) Mengapa slack negatif −0,3 ns tidak boleh diabaikan meski terlihat kecil?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup laporan analisis konsumsi daya dinamis vektor VCD.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup disiplin sintesis sebelum masuk ke bab aplikasi nyata (bab 18–19). Bahasan ini dilanjutkan menuju Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan slack negatif kecil dengan harapan suhu ruang menyelamatkan perangkat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi 1: Desain Address Decoder dan Glue Logic Sistem</h2></summary>

<p><strong>Catatan:</strong> Implementasi langsung dekoder alamat memori, pemetaan I/O, logika pembangkit chip-select (/CS), dan arbitrase bus CPU menggunakan PAL/GAL/CPLD. Rujukan utama: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet.</p>

  <details>
  <summary><h3>A. Address decoder penuh (full decoding) vs parsial (partial decoding)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persamaan logika /CS bebas aliasing serta menghitung jumlah foldback/mirroring pada decoding parsial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Address decoder penuh (full decoding) vs parsial (partial decoding) pada Bab 18 (Aplikasi 1: Desain Address Decoder dan Glue Logic Sistem) (melibatkan SRAM, CPLD, GAL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada address decoder penuh (full decoding) vs parsial (partial decoding)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada address decoder penuh (full decoding) vs parsial (partial decoding) (acuan numerik: 64 KiB, 8 KiB, 0x8000, 0x9FFF, 0xA000)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait address decoder penuh (full decoding) vs parsial (partial decoding)</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Full decoding memeriksa seluruh bit alamat atas yang relevan sehingga setiap perangkat menempati tepat satu rentang unik. Partial decoding mengabaikan sebagian bit alamat guna menyederhanakan gerbang namun menciptakan alamat bayangan (mirror). Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah alamat bayangan = 2^(jumlah_bit_alamat_diabaikan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CPU 16-bit (A0–A15, 64 KiB) memetakan SRAM 8 KiB (A0–A12). Bit atas tersisa: A15, A14, A13. Full decoding memakai ketiga bit (misal /CS_RAM = !(A15 &amp; !A14 &amp; !A13)). Jika A13 diabaikan, SRAM muncul dua kali (mirroring di 0x8000–0x9FFF dan 0xA000–0xBFFF). Pada CPLD/GAL, full decoding tidak menambah biaya IC sehingga selalu disarankan! Latihan: (1) Tulis persamaan /CS penuh untuk ROM 16 KiB di 0x0000–0x3FFF. (2) Berapa banyak mirror jika 2 bit alamat atas diabaikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bus memori paralel sinkron/asinkron mikroprosesor klasik dan tertanam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung materi Buku 31 (peta memori SRAM/ROM/EEPROM) dengan PLD. Bahasan ini dilanjutkan menuju "Pembangkit wait-state otomatis untuk memori/periferal lambat".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal /MREQ atau /IORQ tidak masuk ke persamaan dekoder sehingga perangkat I/O ikut aktif saat akses memori.</p>

  </details>

  <details>
  <summary><h3>B. Pembangkit wait-state otomatis untuk memori/periferal lambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang shift register sederhana di GAL22V10/CPLD untuk menyisipkan jeda 1–3 siklus clock saat CPU mengakses EEPROM/IO lambat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pembangkit wait-state otomatis untuk memori/periferal lambat pada Bab 18 (Aplikasi 1: Desain Address Decoder dan Glue Logic Sistem) (melibatkan EEPROM, AT28C256, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pembangkit wait-state otomatis untuk memori/periferal lambat</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pembangkit wait-state otomatis untuk memori/periferal lambat (acuan numerik: 25 MHz, 40 ns, 80 ns, 150 ns, 160 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pembangkit wait-state otomatis untuk memori/periferal lambat</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika /CS perangkat lambat aktif, mesin penghitung kecil menarik sinyal /WAIT atau /READY CPU ke rendah selama N siklus clock sebelum mengizinkan siklus selesai. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Durasi akses efektif = (N_siklus_dasar + N_wait) × T_CLK.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CPU 25 MHz (T = 40 ns, baca dasar 2 siklus = 80 ns) mengakses EEPROM paralel AT28C256 (t_ACC = 150 ns). Dibutuhkan minimal 2 wait-state (4 × 40 ns = 160 ns, margin +10 ns). Dua flip-flop D pada CPLD otomatis menurunkan /READY selama 2 siklus setiap kali /CS_EEPROM aktif. Latihan: (1) Hitung jumlah wait-state jika EEPROM diganti varian 250 ns. (2) Mengapa /WAIT harus segera dilepas saat /CS kembali tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup handshaking DMA multi-master.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi nyata antara Buku 31 (AT28C256) dan Buku 32 (CPLD). Bahasan ini dilanjutkan menuju "Penggantian bus multiplexer dan latch alamat (ALE demux)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan /CS lambat ke pin /WAIT secara kombinasional tanpa register sehingga CPU terkunci permanen.</p>

  </details>

  <details>
  <summary><h3>C. Penggantian bus multiplexer dan latch alamat (ALE demux)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan latch alamat-data ter-multiplex (AD0–AD7) dan dekoder /CS dalam satu CPLD tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Penggantian bus multiplexer dan latch alamat (ALE demux) pada Bab 18 (Aplikasi 1: Desain Address Decoder dan Glue Logic Sistem) (melibatkan CPLD, EPM3064A, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada penggantian bus multiplexer dan latch alamat (ale demux)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada penggantian bus multiplexer dan latch alamat (ale demux) (acuan numerik: 60%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait penggantian bus multiplexer dan latch alamat (ale demux)</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mikrokontroler klasik (seperti 8051/8085) membagi pin bawah AD0–AD7 untuk alamat dan data. CPLD menangkap alamat saat sinyal ALE tinggi sekaligus mendekode chip-select tanpa IC 74HC373 terpisah. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur latch transparan: if (ALE) addr_low &lt;= AD;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu EPM3064A menggantikan 1 chip latch 74HC373, 1 dekoder 74HC138, dan 2 gerbang NAND 74HC00 (menghemat 4 paket IC dan ruang PCB lebih dari 60%). Latihan: (1) Mengapa latch transparan hanya dibenarkan pada bagian demux ALE dan dihindari di logika sinkron umum? (2) Sebutkan urutan waktu antara jatuhnya ALE dan aktifnya /RD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar bus berkecepatan tinggi PCIe/AXI.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan klasik glue logic paling umum di dunia industri. Bahasan ini dilanjutkan menuju "Arbitrase bus sederhana (round-robin / fixed priority)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil data AD0–AD7 pada tepi naik ALE ketika sinyal alamat belum stabil (seharusnya tepi turun ALE).</p>

  </details>

  <details>
  <summary><h3>D. Arbitrase bus sederhana (round-robin / fixed priority)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun logika Request/Grant (/REQ, /GNT) dua master agar tidak pernah mengakses bus bersama di saat yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Arbitrase bus sederhana (round-robin / fixed priority) pada Bab 18 (Aplikasi 1: Desain Address Decoder dan Glue Logic Sistem)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada arbitrase bus sederhana (round-robin / fixed priority)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada arbitrase bus sederhana (round-robin / fixed priority)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait arbitrase bus sederhana (round-robin / fixed priority)</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arbiter menerima permintaan dari dua master (misal CPU dan DMA). Hanya satu sinyal grant boleh aktif (mutually exclusive) setelah bus dipastikan idle. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aman: GNT_A · GNT_B = 0 untuk setiap siklus waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada prioritas tetap (DMA lebih tinggi dari CPU): GNT_DMA = REQ_DMA &amp; !GNT_CPU; GNT_CPU = REQ_CPU &amp; !REQ_DMA &amp; !GNT_DMA;. Menambahkan flip-flop state memastikan pergantian hanya terjadi di tepi clock agar bebas glitch. Latihan: (1) Apa risiko starvation bagi CPU jika DMA memiliki prioritas tetap dan terus aktif? (2) Bagaimana skema round-robin mencegah starvation?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koherensi cache multi-core.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan logika sekuensial CPLD untuk manajemen sistem. Bahasan ini dilanjutkan menuju "Interrupt controller dan prioritas masking sederhana".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti prioritas secara kombinasional murni tanpa menjaga siklus selesai sehingga memotong transaksi yang sedang berjalan.</p>

  </details>

  <details>
  <summary><h3>E. Interrupt controller dan prioritas masking sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan hingga 8 sinyal interrupt menjadi satu pin /IRQ ke CPU dilengkapi register status dan mask.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Interrupt controller dan prioritas masking sederhana pada Bab 18 (Aplikasi 1: Desain Address Decoder dan Glue Logic Sistem) (melibatkan CPLD, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada interrupt controller dan prioritas masking sederhana</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada interrupt controller dan prioritas masking sederhana (acuan numerik: 1 pin, 0xF0)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait interrupt controller dan prioritas masking sederhana</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPLD menampung 8 jalur permintaan eksternal, memfilter lewat register mask (ditulis CPU), dan membangkitkan 1 pin /IRQ aktif-rendah beserta register vektor prioritas tertinggi saat dibaca CPU. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>IRQ_active = | (pending_reg &amp; mask_reg).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 8 input sensor kritis masuk ke CPLD EPM3064A, CPU tidak lagi kehabisan pin interupsi eksternal. Satu transaksi baca ke alamat 0xF0 langsung mengembalikan kode bit prioritas tertinggi yang memicu gangguan. Latihan: (1) Berapa flip-flop yang dibutuhkan untuk register mask 8-bit dan pending latch 8-bit? (2) Mengapa register pending sebaiknya memakai mekanisme write-1-to-clear (W1C)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol APIC/NVIC modern.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata untuk memperluas kemampuan mikrokontroler ber-pin terbatas. Bahasan ini dilanjutkan menuju Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung sinyal level mentah ke CPU tanpa register latch sehingga pulsa singkat hilang sebelum terbaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD</h2></summary>

<p><strong>Catatan:</strong> Metodologi perancangan FSM Moore dan Mealy, pemilihan encoding state (biner, Gray, one-hot), pencegahan illegal state, dan studi kasus nyata. Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <details>
  <summary><h3>A. Perbandingan FSM Moore vs Mealy pada CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara keluaran stabil sinkron (Moore) atau respons 1 siklus lebih cepat (Mealy) sesuai karakteristik antarmuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbandingan FSM Moore vs Mealy pada CPLD pada Bab 19 (Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD) (melibatkan FSM, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbandingan fsm moore vs mealy pada cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbandingan fsm moore vs mealy pada cpld</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbandingan fsm moore vs mealy pada cpld</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Moore, output hanya bergantung pada state sekarang (bebas glitch input langsung, namun lambat 1 siklus). Pada Mealy, output bergantung pada state sekarang DAN input eksternal (lebih cepat, tetapi rentan glitch bila input berubah asinkron). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah state Moore umumnya ≥ jumlah state Mealy untuk fungsi yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengendalikan sinyal tulis aktif-rendah /WE memori eksternal, pilihlah FSM Moore agar tidak muncul pulsa glitch pendek akibat noise pada pin input. Untuk deteksi urutan sinkron murni, Mealy dapat menghemat 1–2 state. Latihan: (1) Mengapa output Mealy sebaiknya diregister ulang sebelum keluar ke pin chip? (2) Gambar perbedaan blok diagram Moore vs Mealy.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada FSM sinkron clock tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk seluruh modul kendali pada PAL16R8, GAL22V10, dan CPLD. Bahasan ini dilanjutkan menuju "Strategi encoding state: Binary, Gray, dan One-Hot".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan output Mealy tak teregister langsung sebagai sinyal /WE atau clock perangkat luar.</p>

  </details>

  <details>
  <summary><h3>B. Strategi encoding state: Binary, Gray, dan One-Hot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung trade-off jumlah flip-flop vs lebar product term dekoder next-state untuk FSM 8 state di CPLD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Strategi encoding state: Binary, Gray, dan One-Hot pada Bab 19 (Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD) (melibatkan GAL22V10, FSM, CPLD, CoolRunner-II)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada strategi encoding state: binary, gray, dan one-hot</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada strategi encoding state: binary, gray, dan one-hot (acuan numerik: 1 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait strategi encoding state: binary, gray, dan one-hot</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Binary encoding memakai ceil(log2(N)) flip-flop (paling hemat register, dekoder next-state lebih kompleks). Gray encoding hanya mengubah 1 bit tiap transisi (menekan glitch &amp; daya). One-hot memakai N flip-flop (dekoder next-state paling sederhana &amp; cepat). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk N = 8 state: Binary = 3 FF; Gray = 3 FF; One-hot = 8 FF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada GAL22V10 (hanya 10 makrocell), FSM 8-state sebaiknya memakai Binary/Gray (3 FF, sisa 7 makrocell untuk output!). Sebaliknya, pada CPLD CoolRunner-II 64 MC dengan banyak buried register nganggur, One-hot (8 FF) dapat menyederhanakan persamaan next-state dan mempercepat f_max. Latihan: (1) Hitung jumlah FF untuk FSM 16-state memakai Binary vs One-hot. (2) Kapan Gray code wajib dipilih?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teknik encoding minimum-bit berbasis teori automata.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana arsitektur hardware memengaruhi gaya desain FSM. Bahasan ini dilanjutkan menuju "Penanganan unused/illegal state dan ketahanan self-recovering".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai One-hot encoding untuk FSM 12-state di GAL22V10 sehingga langsung kehabisan makrocell.</p>

  </details>

  <details>
  <summary><h3>C. Penanganan unused/illegal state dan ketahanan self-recovering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan FSM tidak terjebak di state mati (lock-up) ketika terjadi gangguan ESD atau brown-out.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Penanganan unused/illegal state dan ketahanan self-recovering pada Bab 19 (Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD) (melibatkan FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada penanganan unused/illegal state dan ketahanan self-recovering</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada penanganan unused/illegal state dan ketahanan self-recovering</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait penanganan unused/illegal state dan ketahanan self-recovering</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSM 5-state yang memakai 3 flip-flop biner memiliki 2^3 − 5 = 3 state tak terpakai. Jika tidak ditangani, lonjakan listrik dapat melempar register ke state ilegal dan membekukan sistem selamanya. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu definisikan default: state &lt;= S_IDLE; pada pernyataan case FSM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di kontroler pintu otomatis (5 state), state 101, 110, dan 111 sengaja diarahkan kembali ke S_IDLE pada tepi clock berikutnya sehingga bila terjadi glitch ESD, sistem langsung pulih otomatis dalam 1 siklus clock. Latihan: (1) Berapa banyak state tak terpakai pada FSM 6-state memakai One-hot encoding (6 FF)? (2) Apa opsi atribut HDL agar synthesizer tidak menghapus logika pemulihan state ilegal?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik triple modular redundancy (TMR) dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Praktek keselamatan penting untuk perangkat industri. Bahasan ini dilanjutkan menuju "Studi kasus FSM 1: Pengendali lampu lalu lintas dan timer".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira synthesizer selalu menyimpan cabang default case walaupun menganggap state tersebut 'unreachable'.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus FSM 1: Pengendali lampu lalu lintas dan timer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang FSM 4-state dilengkapi prescaler dan timer durasi detik yang pas di 1 CPLD EPM3064A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi kasus FSM 1: Pengendali lampu lalu lintas dan timer pada Bab 19 (Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD) (melibatkan FSM, EPM3064A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus fsm 1: pengendali lampu lalu lintas dan timer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus fsm 1: pengendali lampu lalu lintas dan timer (acuan numerik: 1 MHz, 1 Hz, 53%, 1 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus fsm 1: pengendali lampu lalu lintas dan timer</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem menggunakan prescaler clock 1 MHz → pulsa clock-enable 1 Hz (20-bit counter), counter durasi fase (6-bit), dan FSM 4-state (HIJAU_U, KUNING_U, HIJAU_T, KUNING_T) beserta 6 output LED. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total estimasi makrocell = 20 (prescaler) + 6 (durasi) + 2 (FSM biner) + 6 (LED) = 34 MC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena total 34 makrocell muat rapi di EPM3064A (64 MC, utilisasi 53%), masih tersisa 30 makrocell untuk menambahkan sensor tombol penyeberangan pejalan kaki dan mode darurat kedip malam hari. Latihan: (1) Berapa makrocell yang dihemat jika prescaler memakai input clock luar 1 kHz? (2) Rancang transisi tombol pejalan kaki ke dalam FSM.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembagian anggaran makrocell dan arsitektur logika.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh integrasi lengkap counter + FSM + dekoder output. Bahasan ini dilanjutkan menuju "Studi kasus FSM 2: Master SPI / UART TX sederhana di CPLD".</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat 4 buah counter terpisah untuk masing-masing lampu alih-alih 1 timer bersama yang di-load nilai durasi.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus FSM 2: Master SPI / UART TX sederhana di CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun FSM pemindah bit serial (parallel-to-serial) berkecepatan tinggi di CoolRunner-II XC2C64A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi kasus FSM 2: Master SPI / UART TX sederhana di CPLD pada Bab 19 (Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD) (melibatkan FSM, SPI, UART, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus fsm 2: master spi / uart tx sederhana di cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus fsm 2: master spi / uart tx sederhana di cpld (acuan numerik: 1,8432 MHz, 0,0%, 2 bit, 4 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus fsm 2: master spi / uart tx sederhana di cpld</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin UART TX 8N1 membutuhkan register geser 10-bit (1 start bit, 8 data bit, 1 stop bit), baud-rate generator, pencacah bit 4-bit, dan FSM 3-state (IDLE, SHIFT, DONE). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagi baud rate N_div = f_CLK / baud_rate.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk clock 1,8432 MHz dan baud rate 115.200 bps: N_div = 1.843.200 / 115.200 = tepat 16 (error 0,0%!). Hanya dibutuhkan pembagi 4-bit, shift register 10-bit, counter 4-bit, dan 2 bit state = 20 makrocell. Latihan: (1) Hitung persentase error baud rate jika memakai clock 4 MHz untuk 115.200 bps. (2) Mengapa kristal 1,8432 MHz populer dalam komunikasi serial?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup UART RX dengan oversampling 16×.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan CPLD 64-makrocell sanggup menjalankan kontroler protokol komunikasi nyata. Bahasan ini dilanjutkan menuju "Studi kasus FSM 3: Antarmuka rotary encoder dan debouncer".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan clock sistem sembarang tanpa menghitung error baud rate (&gt;2% menyebabkan framing error).</p>

  </details>

  <details>
  <summary><h3>F. Studi kasus FSM 3: Antarmuka rotary encoder dan debouncer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang dekoder kuadratur (A/B) plus filter debounce sinkron 4-bit untuk sakelar mekanis tanpa komponen RC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi kasus FSM 3: Antarmuka rotary encoder dan debouncer pada Bab 19 (Aplikasi 2: Perancangan Finite State Machine (FSM) di PLD/CPLD) (melibatkan FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus fsm 3: antarmuka rotary encoder dan debouncer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus fsm 3: antarmuka rotary encoder dan debouncer (acuan numerik: 10 ms, 1 ms, 5 ms, 2 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus fsm 3: antarmuka rotary encoder dan debouncer</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tombol mekanis memantul (bounce) selama 2–10 ms. Shift register 3-bit atau counter yang dicuplik setiap 1 ms (CE_1kHz) memastikan sinyal hanya diterima setelah stabil selama 3–5 ms berturut-turut. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dekoder kuadratur memanfaatkan FSM 4-state dari pasangan sinyal (A, B) yang telah disinkronisasi 2-FF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua input encoder A dan B masuk ke sinkronizer 2-FF untuk mencegah metastabilitas, lalu perubahan tepi dibandingkan dengan state sebelumnya untuk menghasilkan pulsa INC (arah searah jarum jam) atau DEC (berlawanan) tanpa melewatkan langkah walaupun diputar cepat. Latihan: (1) Berapa waktu konfirmasi debounce jika clock enable 2 ms dan shift register 4-bit? (2) Mengapa menyambung pin tombol mekanis langsung ke input counter menghasilkan hitungan melompat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter interpolasi encoder optik sub-mikron.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan praktis sangat umum pada panel instrumen industri. Bahasan ini dilanjutkan menuju Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pulsa tombol langsung di tepi sinyal mentah tanpa sinkronizer 2-FF dan debouncer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Analisis Pewaktuan Statis (STA) dan Clock Domain Crossing</h2></summary>

<p><strong>Catatan:</strong> Verifikasi setup time, hold time, frekuensi maksimum (f_max), clock skew, dan pencegahan metastabilitas pada desain CPLD. Rujukan utama: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Persamaan dasar setup time, hold time, dan f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi maksimum sistem sinkron serta memverifikasi tidak ada pelanggaran hold time di CPLD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Persamaan dasar setup time, hold time, dan f_max pada Bab 20 (Analisis Pewaktuan Statis (STA) dan Clock Domain Crossing) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada persamaan dasar setup time, hold time, dan f_max</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada persamaan dasar setup time, hold time, dan f_max (acuan numerik: 3,5 ns, 5,5 ns, 2,5 ns, 0,5 ns, 11,0 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait persamaan dasar setup time, hold time, dan f_max</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data dari flip-flop sumber harus tiba di flip-flop tujuan sebelum batas setup (t_SU) tepi clock berikutnya, tetapi tidak boleh tiba terlalu cepat sehingga merusak data lama (melanggar t_H). Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_min = t_CO + t_comb + t_PIA + t_SU − t_skew; f_max = 1 / T_min; syarat hold: t_CO_min + t_comb_min ≥ t_H + t_skew.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suatu jalur CPLD: t_CO = 3,5 ns, t_comb+PIA = 5,5 ns, t_SU = 2,5 ns, t_skew = 0,5 ns. Maka T_min = 3,5 + 5,5 + 2,5 − 0,5 = 11,0 ns → f_max = 90,9 MHz. Jika target sistem 50 MHz (T = 20 ns), setup slack = 20 − 11 = +9,0 ns (aman!). Latihan: (1) Hitung f_max jika t_comb membengkak menjadi 9,5 ns karena expander. (2) Mengapa menaikkan frekuensi clock tidak pernah menyelesaikan pelanggaran hold time?</p>

  <h4>Batas Cakupan</h4>
  <p>Model jalur register-ke-register internal.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi utama memahami laporan Static Timing Analysis (STA). Bahasan ini dilanjutkan menuju "Waktu tunda eksternal I/O (t_PD, t_CO, t_SU, t_H pin-to-pin)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menurunkan frekuensi clock dapat memperbaiki hold violation (hold tidak bergantung pada periode clock).</p>

  </details>

  <details>
  <summary><h3>B. Waktu tunda eksternal I/O (t_PD, t_CO, t_SU, t_H pin-to-pin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung margin waktu antar dua chip berbeda (misal CPU dan CPLD) di atas jalur PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Waktu tunda eksternal I/O (t_PD, t_CO, t_SU, t_H pin-to-pin) pada Bab 20 (Analisis Pewaktuan Statis (STA) dan Clock Domain Crossing) (melibatkan CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada waktu tunda eksternal i/o (t_pd, t_co, t_su, t_h pin-to-pin)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada waktu tunda eksternal i/o (t_pd, t_co, t_su, t_h pin-to-pin) (acuan numerik: 40 MHz, 25 ns, 9 ns, 1 ns, 6 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait waktu tunda eksternal i/o (t_pd, t_co, t_su, t_h pin-to-pin)</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada antarmuka chip-ke-chip, waktu propagasi PCB (t_PCB) wajib dihitung baik untuk jalur data maupun jalur clock. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_clock ≥ t_CO_CPU + t_PCB_data + t_SU_CPLD − t_PCB_clk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CPU 40 MHz (T = 25 ns, t_CO = 9 ns) mengirim data melalui jalur PCB 15 cm (~1 ns) ke CPLD (t_SU = 6 ns, t_PCB_clk = 0,5 ns). Margin setup = 25 − (9 + 1 + 6 − 0,5) = +9,5 ns. Latihan: (1) Hitung ulang margin jika jalur data diperpanjang hingga 45 cm (~3 ns). (2) Mengapa timing pin-to-pin selalu lebih besar dari timing internal CPLD?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan beban kapasitansi pin sesuai standar datasheet (umumnya 30–35 pF).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan datasheet IC dengan verifikasi papan sistem nyata. Bahasan ini dilanjutkan menuju "Clock skew dan aturan distribusi clock global".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil angka f_max internal CPLD untuk menilai apakah chip sanggup menangkap data dari bus eksternal pada kecepatan sama.</p>

  </details>

  <details>
  <summary><h3>C. Clock skew dan aturan distribusi clock global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai bahaya clock skew besar akibat merutekan sinyal clock lewat matriks logika biasa alih-alih pin GCLK.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Clock skew dan aturan distribusi clock global pada Bab 20 (Analisis Pewaktuan Statis (STA) dan Clock Domain Crossing)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada clock skew dan aturan distribusi clock global</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada clock skew dan aturan distribusi clock global (acuan numerik: 3,5 ns, 1,5 ns, 0,5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait clock skew dan aturan distribusi clock global</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clock skew adalah selisih waktu kedatangan tepi clock di dua flip-flop berbeda. Skew yang melebihi t_CO_min + t_comb_min memicu hold violation fatal. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi wajib: seluruh flip-flop dalam 1 domain memakai jalur dedicated GCLK (skew kurang dari 0,5 ns).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika insinyur membagi clock menggunakan gerbang AND di dalam makrocell, delay tambahan 3,5 ns menciptakan skew besar antara FF sumber (pakai clock asli) dan FF tujuan (pakai clock ter-gating). Data baru langsung menimpa data lama sebelum FF tujuan sempat mencuplik! Latihan: (1) Hitung hold slack jika t_CO_min = 1,5 ns, t_comb = 0,5 ns, t_H = 0,5 ns, dan t_skew = 3,5 ns. (2) Bagaimana cara meniru fungsi clock gating tanpa menyentuh jalur clock?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis on-chip variation (OCV) proses nanometer lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu penyebab bug paling sulit dilacak pada sistem digital cepat. Bahasan ini dilanjutkan menuju "Metastabilitas dan sinkronizer 2 flip-flop (2-FF)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sembarang pin I/O biasa sebagai input clock utama padahal pin GCLK tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Metastabilitas dan sinkronizer 2 flip-flop (2-FF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan MTBF (Mean Time Between Failures) secara eksponensial saat menyinkronkan sinyal asinkron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Metastabilitas dan sinkronizer 2 flip-flop (2-FF) pada Bab 20 (Analisis Pewaktuan Statis (STA) dan Clock Domain Crossing)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada metastabilitas dan sinkronizer 2 flip-flop (2-ff)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada metastabilitas dan sinkronizer 2 flip-flop (2-ff) (acuan numerik: 1 Hz, 50 MHz, 0,2 ns, 20 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait metastabilitas dan sinkronizer 2 flip-flop (2-ff)</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika input asinkron berubah tepat di dalam jendela setup/hold flip-flop, output dapat berada di tegangan tengah tak tentu (metastabil) sebelum akhirnya jatuh ke 0 atau 1. Menambah flip-flop kedua memberi 1 periode clock penuh bagi sinyal untuk pulih. Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MTBF = exp(t_res / τ) / (f_CLK × f_data × T_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian pencuplik tombol 1 Hz pada clock 50 MHz memiliki konstanta τ ~0,2 ns. Menambah 1 tahap FF ekstra (2-FF synchronizer) memberi waktu penyelesaian t_res = 20 ns → faktor exp(20/0,2) meningkatkan MTBF hingga orde miliaran tahun! Latihan: (1) Mengapa sinyal bus multi-bit (misal counter 8-bit) TIDAK boleh disinkronkan hanya memakai 2-FF per bit? (2) Sebutkan cara aman mengirim nilai counter lintas domain clock (Gray code).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus MTBF hanya sebagai gambaran ketergantungan eksponensial terhadap t_res.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan pada semua pin input tombol, sensor, dan protokol luar asinkron. Bahasan ini dilanjutkan menuju "Batas suhu, tegangan, dan corner analysis (worst-case)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumpankan satu pin input asinkron langsung ke dua cabang logika berbeda tanpa sinkronizer tunggal terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Batas suhu, tegangan, dan corner analysis (worst-case)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa STA selalu mengevaluasi sudut paling lambat (Slow corner: suhu tinggi, VCC minimum) dan tercepat (Fast corner).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Batas suhu, tegangan, dan corner analysis (worst-case) pada Bab 20 (Analisis Pewaktuan Statis (STA) dan Clock Domain Crossing) (melibatkan CMOS, CPLD, MAX 3000A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada batas suhu, tegangan, dan corner analysis (worst-case)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada batas suhu, tegangan, dan corner analysis (worst-case) (acuan numerik: 25 °C, 75 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait batas suhu, tegangan, dan corner analysis (worst-case)</li>
    <li>Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transistor CMOS melambat pada suhu panas dan tegangan rendah (rawan setup violation), serta mempercepat pada suhu dingin dan tegangan tinggi (rawan hold violation). Sumber: Lattice GAL22LV10 Data Sheet; Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setup diverifikasi pada Slow Corner (85 °C, VCC_min); Hold diverifikasi pada Fast Corner (−40 °C, VCC_max).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Desain CPLD MAX 3000A berjalan lancar di meja laboratorium bersuhu 25 °C dan 3,35 V, tetapi macet ketika dimasukkan ke ruang mesin pabrik 75 °C dengan catu daya sedikit turun ke 3,05 V. Pemeriksaan Slow Corner akan mengungkap setup slack negatif sebelum produksi! Latihan: (1) Corner mana yang paling berisiko memicu hold violation? (2) Mengapa pengujian di suhu ruang tidak menjamin ketahanan industrial?</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai derating absolut mengikuti tabel AC pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Disiplin akhir sebelum melangkah ke desain PCB dan debugging. Bahasan ini dilanjutkan menuju Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji prototipe di suhu ruangan ber-AC dan mengabaikan uji margin suhu tinggi/rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Integritas Sinyal, Catu Daya, dan Layout PCB CPLD</h2></summary>

<p><strong>Catatan:</strong> Penempatan kapasitor decoupling, ground plane, terminasi sinyal cepat, perlindungan ESD, dan pedoman tata letak header JTAG. Rujukan utama: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Decoupling lokal dan pemisahan rel VCCINT / VCCIO / VCCAUX</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan kapasitor keramik decoupling dengan benar di sekitar pin daya CPLD multi-tegangan seperti CoolRunner-II.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Decoupling lokal dan pemisahan rel VCCINT / VCCIO / VCCAUX pada Bab 21 (Integritas Sinyal, Catu Daya, dan Layout PCB CPLD) (melibatkan CoolRunner-II, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada decoupling lokal dan pemisahan rel vccint / vccio / vccaux</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada decoupling lokal dan pemisahan rel vccint / vccio / vccaux (acuan numerik: 100 nF, 10 µF, 300 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait decoupling lokal dan pemisahan rel vccint / vccio / vccaux</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CoolRunner-II memisahkan suplai inti 1,8 V (VCCINT), suplai bank I/O (VCCIO), dan JTAG (VCCAUX). Setiap pin pasangan VCC/GND harus memiliki 1 kapasitor keramik 100 nF sedekat mungkin (&lt;3 mm) plus kapasitor bulk 4,7–10 µF per chip. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induktansi loop parasitik berbanding lurus dengan luas area lintasan pin → kapasitor → via → GND.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitor 100 nF diletakkan 2 cm jauhnya dari pin VCCIO, induktansi jalur (~20 nH) menghambat pasokan arus transien ketika 16 output beralih bersamaan, menyebabkan riak tegangan lebih dari 300 mV dan memicu reset palsu. Latihan: (1) Mengapa dua nilai kapasitor berbeda (100 nF + 10 µF) dipasang paralel? (2) Sebutkan akibat mencampur VCCINT 1,8 V dengan VCCIO 3,3 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi impedansi PDN frekuensi GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi fisik menjaga keandalan CPLD di atas PCB. Bahasan ini dilanjutkan menuju "Ground plane utuh dan pencegahan ground bounce pada output paralel".</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh kapasitor decoupling berjajar rapi di sudut papan agar terlihat estetis namun jauh dari pin IC.</p>

  </details>

  <details>
  <summary><h3>B. Ground plane utuh dan pencegahan ground bounce pada output paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi tegangan lonjakan ground bounce saat banyak pin keluaran bus beralih dari 1 ke 0 secara bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ground plane utuh dan pencegahan ground bounce pada output paralel pada Bab 21 (Integritas Sinyal, Catu Daya, dan Layout PCB CPLD) (melibatkan CoolRunner-II)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ground plane utuh dan pencegahan ground bounce pada output paralel</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ground plane utuh dan pencegahan ground bounce pada output paralel</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ground plane utuh dan pencegahan ground bounce pada output paralel</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 4-lapis ideal: Lapis 1 sinyal, Lapis 2 GND plane utuh, Lapis 3 Power plane, Lapis 4 sinyal. Hindari memotong bidang GND tepat di bawah jalur bus cepat. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_bounce = N × L_eff × (dI / dt); aktifkan slow slew rate untuk memperbesar dt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bus data 16-bit beralih serentak pada pin-pin yang berdekatan. Memakai bidang GND utuh dan menghubungkan pin cadangan CoolRunner-II sebagai programmable ground memangkas L_eff hingga separuh sehingga tegangan ground bounce turun di bawah batas margin noise V_IL. Latihan: (1) Mengapa menyebar pin keluaran bus lebar di antara pin GND mengurangi SSO? (2) Apa risiko jika dua jalur clock melintasi celah (split) pada GND plane?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tata letak BGA micro-via.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan pengendalian slew rate bab 10. Bahasan ini dilanjutkan menuju "Pedoman layout jalur JTAG dan proteksi EMI/ESD".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar papan 2-lapis tanpa bidang ground tuang (copper pour) untuk CPLD berkecepatan 4–5 ns.</p>

  </details>

  <details>
  <summary><h3>C. Pedoman layout jalur JTAG dan proteksi EMI/ESD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang koneksi header JTAG bebas noise agar proses pemrograman ISP tidak gagal di tengah jalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pedoman layout jalur JTAG dan proteksi EMI/ESD pada Bab 21 (Integritas Sinyal, Catu Daya, dan Layout PCB CPLD) (melibatkan JTAG, CoolRunner-II)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pedoman layout jalur jtag dan proteksi emi/esd</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pedoman layout jalur jtag dan proteksi emi/esd (acuan numerik: 10 kΩ, 30%, 0%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pedoman layout jalur jtag dan proteksi emi/esd</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal TCK wajib ditarik ke GND via pull-down 4,7–10 kΩ agar tepi clock palsu tidak muncul saat kabel dicabut. TMS dan TDI ditarik ke VCCAUX via pull-up 10 kΩ. Jaga jalur kabel ISP tetap pendek (kurang dari 15–20 cm). Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan resistor seri 22–33 Ω pada pin TCK bila header terletak cukup jauh untuk meredam ringing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada produksi massal, kabel pita JTAG 50 cm tanpa resistor terminasi memantulkan sinyal TCK sehingga menghasilkan double-clocking palsu dan kegagalan Verify 30% unit. Menambahkan 33 Ω di sumber dan memperpendek kabel menjadi 12 cm menurunkan tingkat gagal ke 0%. Latihan: (1) Mengapa pin TCK sangat sensitif terhadap pantulan (ringing)? (2) Berapa nilai tegangan referensi pin VREF konektor JTAG pada CoolRunner-II?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar ESD IEC 61000-4-2 level sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Jaminan praktis agar papan pertama langsung dapat diprogram. Bahasan ini dilanjutkan menuju "Pencegahan back-powering dan proteksi input 5 V".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan TCK mengambang tanpa resistor pull-down saat header JTAG tidak terpasang.</p>

  </details>

  <details>
  <summary><h3>D. Pencegahan back-powering dan proteksi input 5 V</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga pin I/O saat mencampurkan perangkat 3,3 V dan 5 V atau ketika dua papan memiliki sakelar daya terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pencegahan back-powering dan proteksi input 5 V pada Bab 21 (Integritas Sinyal, Catu Daya, dan Layout PCB CPLD) (melibatkan CPLD, CoolRunner-II, MAX 3000A, TTL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pencegahan back-powering dan proteksi input 5 v</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pencegahan back-powering dan proteksi input 5 v (acuan numerik: 1 kΩ, 2 kΩ, 1,8 kΩ, 3,3 kΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pencegahan back-powering dan proteksi input 5 v</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan input menerima tegangan ≤ V_max_tolerant. Gunakan resistor seri pembatas arus bila menggerakkan sinyal lintas papan yang dapat menyala tidak bersamaan pada chip non-hot-swap. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas arus dioda klem ESD umumnya kecil (kurang dari 5–10 mA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sinyal 5 V masuk ke input CPLD 3,3 V yang TIDAK 5 V-tolerant (seperti CoolRunner-II tanpa bank sesuai). Pembatas tegangan resistor 1 kΩ + 2 kΩ (pembagi 2/3 → 3,33 V) melindungi pin input dari kerusakan permanen. Latihan: (1) Hitung tegangan pembagi dari 5 V memakai R1 = 1,8 kΩ dan R2 = 3,3 kΩ. (2) Mengapa MAX 3000A lebih praktis bila berhadapan langsung dengan logika TTL 5 V lama?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada antarmuka DC statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelamatkan komponen dari kerusakan dini saat integrasi sistem. Bahasan ini dilanjutkan menuju "Test point, status LED, dan aksesibilitas debugging PCB".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim seluruh CPLD 3,3 V otomatis tahan tegangan 5 V tanpa memeriksa tabel Absolute Maximum Ratings.</p>

  </details>

  <details>
  <summary><h3>E. Test point, status LED, dan aksesibilitas debugging PCB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan titik uji fisik penting agar pelacakan kesalahan di atas papan jauh lebih cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Test point, status LED, dan aksesibilitas debugging PCB pada Bab 21 (Integritas Sinyal, Catu Daya, dan Layout PCB CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada test point, status led, dan aksesibilitas debugging pcb</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada test point, status led, dan aksesibilitas debugging pcb (acuan numerik: 2 pin, 1 Hz, 32 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait test point, status led, dan aksesibilitas debugging pcb</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisihkan 1–2 pin I/O cadangan menuju header test point dan 1 LED indikator detak hidup (heartbeat) untuk mengonfirmasi clock global aktif dan chip tidak macet. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Heartbeat divider 24–25 bit dari clock 25–50 MHz berkedip ~1–2 Hz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat papan prototipe baru dinyalakan, LED heartbeat yang berkedip 1 Hz dalam 1 detik pertama langsung membuktikan: rel daya VCC stabil, osilator kristal hidup, chip terprogram sukses, dan sinyal reset sudah dilepas! Latihan: (1) Hitung bit pembagi untuk membuat kedip ~1 Hz dari clock 32 MHz. (2) Mengapa menyisakan 2 pin spare menuju pad test point sangat menghemat waktu saat debug?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas probe aktif diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Kebiasaan rekayasa yang membedakan insinyur berpengalaman. Bahasan ini dilanjutkan menuju Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat papan CPLD tanpa satu pun test point, LED indikator, atau akses cadangan ke pin clock.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Pengujian, Debugging, dan Troubleshooting Desain PLD/CPLD</h2></summary>

<p><strong>Catatan:</strong> Teknik sistematis melacak penyebab bug pada desain PAL, GAL, dan CPLD: kegagalan program, glitch keluaran, masalah daya, hingga perbedaan simulasi vs perangkat keras. Rujukan utama: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet.</p>

  <details>
  <summary><h3>A. Alur isolasi cepat: chip tidak mau terdeteksi di JTAG</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan daftar periksa 5 langkah ketika perangkat lunak programmer gagal mengenali IDCODE chip CPLD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Alur isolasi cepat: chip tidak mau terdeteksi di JTAG pada Bab 22 (Pengujian, Debugging, dan Troubleshooting Desain PLD/CPLD) (melibatkan JTAG, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada alur isolasi cepat: chip tidak mau terdeteksi di jtag</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada alur isolasi cepat: chip tidak mau terdeteksi di jtag</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait alur isolasi cepat: chip tidak mau terdeteksi di jtag</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan deteksi JTAG hampir selalu disebabkan oleh: (1) VCCINT/VCCAUX tidak sesuai atau drop, (2) Koneksi TDI/TDO terbalik, (3) TCK/TMS terganggu derau atau short, (4) Solder kaki pin IC belum menempel (cold joint), (5) Chip palsu/rusak. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan ukur: tegangan VCC/VCCAUX → kontinuitas GND → pin TDI/TDO/TCK/TMS → uji dengan osiloskop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang insinyur tidak dapat memprogram XC2C64A. Pengukuran multimeter menunjukkan VCCINT = 1,8 V normal, tetapi pin VCCAUX masih 0 V karena jumper pemilih tegangan bank lupa dipasang! Memasang jumper langsung memunculkan IDCODE yang benar. Latihan: (1) Apa arti pesan 'All 0s' vs 'All 1s' saat pemindaian rantai JTAG? (2) Mengapa kabel USB programmer yang terlalu panjang bisa merusak sinyal TCK?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau troubleshooting perangkat keras tingkat papan.</p>

  <h4>Keterkaitan</h4>
  <p>Masalah nomor satu yang ditemui saat pertama menyalakan papan CPLD. Bahasan ini dilanjutkan menuju "Perbedaan hasil simulasi vs perilaku fisik di papan".</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti IC CPLD baru dengan solder udara panas sebelum memeriksa tegangan VCCAUX dan orientasi kabel JTAG.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan hasil simulasi vs perilaku fisik di papan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab klasik mengapa desain yang lulus 100% simulasi fungsional justru gagal saat dipasang di PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbedaan hasil simulasi vs perilaku fisik di papan pada Bab 22 (Pengujian, Debugging, dan Troubleshooting Desain PLD/CPLD) (melibatkan FSM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbedaan hasil simulasi vs perilaku fisik di papan</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbedaan hasil simulasi vs perilaku fisik di papan (acuan numerik: 20 ns, 5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbedaan hasil simulasi vs perilaku fisik di papan</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi fungsional ideal mengabaikan: bouncing tombol mekanis, sinyal asinkron metastabil, polaritas pin reset terbalik, pantulan jalur PCB, dan perbedaan urutan power-up chip luar. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa berurutan: polaritas reset → kualitas clock di osiloskop → sinkronisasi input asinkron → timing STA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di simulasi, FSM langsung mulai dari state IDLE setelah reset = 1 selama 20 ns. Di papan nyata, tombol reset terhubung aktif-rendah (0), sehingga chip tertahan dalam kondisi reset permanen sepanjang waktu! Latihan: (1) Sebutkan dua cara menguji apakah sinyal clock benar-benar sampai ke pin GCLK. (2) Bagaimana cara mendeteksi glitch pulsa sangat sempit (&lt;5 ns) dengan osiloskop?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup verifikasi formal matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan pola pikir verifikasi realistis. Bahasan ini dilanjutkan menuju "Deteksi glitch dan bus contention dengan osiloskop &amp; logic analyzer".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil simulasi yang mulus menjamin 100% papan fisik langsung bebas masalah.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi glitch dan bus contention dengan osiloskop &amp; logic analyzer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan tabrakan driver bus (tegangan setengah level) dan glitch kombinasional memakai instrumen ukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Deteksi glitch dan bus contention dengan osiloskop &amp; logic analyzer pada Bab 22 (Pengujian, Debugging, dan Troubleshooting Desain PLD/CPLD) (melibatkan SRAM, CPLD)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada deteksi glitch dan bus contention dengan osiloskop &amp; logic analyzer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada deteksi glitch dan bus contention dengan osiloskop &amp; logic analyzer (acuan numerik: 15 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait deteksi glitch dan bus contention dengan osiloskop &amp; logic analyzer</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bus contention muncul di osiloskop sebagai tangga tegangan menengah (antara V_OL dan V_OH, misal ~1,5 V pada sistem 3,3 V) disertai lonjakan panas IC. Glitch muncul sebagai pulsa jarum sempit tepat saat beberapa bit alamat berubah tidak serentak. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode persistent/trigger width pada osiloskop untuk menangkap pulsa anomali kurang dari 10 ns.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat bus data 8-bit terpantau di level 1,4 V selama 15 ns di setiap transisi baca-ke-tulis, terkonfirmasi chip SRAM dan CPLD sama-sama aktif sesaat. Menambah jeda 1 siklus pada sinyal /OE CPLD langsung mengembalikan gelombang persegi tajam 0 V / 3,3 V. Latihan: (1) Mengapa logic analyzer digital biasa berisiko gagal melihat tegangan menengah bus contention? (2) Bagaimana memperbaiki glitch pada output dekoder kombinasional?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik probe impedansi tinggi khusus RF.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teori bus contention dari Buku 31 dan bab 4 buku ini. Bahasan ini dilanjutkan menuju "Menangani panas berlebih dan arus standby abnormal".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan logic analyzer biner 0/1 saat menyelidiki kerusakan arus panas atau level tegangan aneh.</p>

  </details>

  <details>
  <summary><h3>D. Menangani panas berlebih dan arus standby abnormal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis penyebab arus statis CPLD jauh melampaui nilai datasheet (misal puluhan mA di atas spesifikasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menangani panas berlebih dan arus standby abnormal pada Bab 22 (Pengujian, Debugging, dan Troubleshooting Desain PLD/CPLD) (melibatkan MAX 3000A, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menangani panas berlebih dan arus standby abnormal</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menangani panas berlebih dan arus standby abnormal (acuan numerik: 18 mA, 0,1 mA, 10 pin, 45 µA, 70 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menangani panas berlebih dan arus standby abnormal</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebab paling umum: (1) Pin input mengambang di dekat VDD/2, (2) Pin output terhubung singkat ke GND/VCC atau ke driver lain, (3) Bank VCCIO kelebihan tegangan, (4) Seluruh makrocell MAX 3000A dibiarkan mode Turbo-On padahal beban ringan. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan I_CC ukur saat papan tanpa beban output vs beban normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arus standby XC2C64A tercatat 18 mA padahal seharusnya kurang dari 0,1 mA. Pemeriksaan menunjukkan 10 pin cadangan yang tidak disetel ke pull-up/ground terprogram mengambang di dekat 0,9 V. Mengaktifkan internal bus-hold/weak pull-up langsung menjatuhkan arus kembali ke 45 µA! Latihan: (1) Sebutkan cara aman melacak pin mana yang menjadi penyebab arus bocor tinggi. (2) Apa indikasi bila suhu chip langsung naik lebih dari 70 °C dalam 5 detik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencitraan termal industri penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spesifikasi arus DC bab 11–12 dengan diagnostik nyata. Bahasan ini dilanjutkan menuju "Pengujian umur, burn-in, dan pencatatan bug desain".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira IC CPLD yang hangat saat tanpa beban switching adalah hal wajar pada perangkat CMOS modern.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian umur, burn-in, dan pencatatan bug desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur uji regresi sederhana dan log revisi perangkat keras agar bug lama tidak terulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengujian umur, burn-in, dan pencatatan bug desain pada Bab 22 (Pengujian, Debugging, dan Troubleshooting Desain PLD/CPLD) (melibatkan POF)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengujian umur, burn-in, dan pencatatan bug desain</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengujian umur, burn-in, dan pencatatan bug desain</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengujian umur, burn-in, dan pencatatan bug desain</li>
    <li>Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap temuan bug harus direkam bersama: gejala, akar masalah, perubahan HDL/skema, nomor revisi JEDEC/POF baru, dan vektor testbench tambahan yang menangkap bug tersebut. Sumber: Altera MAX 3000A Datasheet; Xilinx CoolRunner-II DS311; Lattice GAL22LV10 Data Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus kualitas: temukan bug → tulis vektor uji gagal → perbaiki desain → pastikan seluruh uji lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bug glitch /CS ditemukan saat transisi alamat A15. Setelah persamaan diperbaiki, tim menambahkan skenario transisi A15 tersebut ke dalam berkas testbench otomatis agar tidak pernah kambuh pada revisi fitur berikutnya. Latihan: (1) Mengapa pengujian regresi otomatis penting untuk desain berumur panjang? (2) Sebutkan manfaat menyimpan catatan checksum JEDEC tiap rilis produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar sertifikasi ISO 9001.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek praktis verifikasi perangkat keras. Bahasan ini dilanjutkan menuju Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki bug secara cepat tanpa mencatat revisi atau menambahkan kasus uji baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Studi Kasus Terpadu dan Transisi Menuju Arsitektur FPGA</h2></summary>

<p><strong>Catatan:</strong> Integrasi keseluruhan materi buku dalam dua proyek terpadu lengkap, daftar periksa pemilihan PLD, serta peta jalan menuju rumpun FPGA. Rujukan utama: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Konsolidasi papan CPU klasik memakai 1 GAL22V10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pemetaan pin dan alokasi product term untuk menggantikan 5 IC logika TTL pada sistem mikroprosesor 8-bit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi Kasus 1: Konsolidasi papan CPU klasik memakai 1 GAL22V10 pada Bab 23 (Studi Kasus Terpadu dan Transisi Menuju Arsitektur FPGA) (melibatkan GAL22V10, OLMC, GAL22V10D, CUPL)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus 1: konsolidasi papan cpu klasik memakai 1 gal22v10</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus 1: konsolidasi papan cpu klasik memakai 1 gal22v10 (acuan numerik: 32 KB, 80%, 0x8000, 0xFFFF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus 1: konsolidasi papan cpu klasik memakai 1 gal22v10</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan: /CS_ROM (32 KB), /CS_RAM (32 KB), 2× /CS_IO (masing-masing 256 byte), /WE_RAM, /OE_RAM, plus sinyal /WAIT 1-siklus untuk periferal lambat. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan OLMC: letakkan dekoder /CS_IO paling rumit pada OLMC 4–5 (16 PT), sinyal sederhana pada OLMC 0/9 (8 PT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh fungsi (6 kombinasional + 2 flip-flop state wait-state) menempati 8 dari 10 OLMC GAL22V10D (80% utilisasi) dalam satu paket 24-pin DIP, menyisakan 2 OLMC cadangan dan memangkas jumlah paket IC dari 6 menjadi 1! Latihan: (1) Tulis persamaan CUPL untuk /CS_RAM (0x8000–0xFFFF). (2) Mengapa pin 1 wajib dipakai untuk input clock saat 2 OLMC disetel mode Registered?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup antarmuka bus sinkron/asinkron 8-bit sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh konsep bab 2, 4, 5, 15, dan 18. Bahasan ini dilanjutkan menuju "Studi Kasus 2: Pengendali urutan daya server berbasis CoolRunner-II".</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih GAL16V8 tanpa mengecek bahwa jumlah input alamat + sinyal kontrol melebihi batas pin.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Pengendali urutan daya server berbasis CoolRunner-II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang power sequencer 4 rel tegangan (5 V → 3,3 V → 1,8 V → 1,2 V) instant-on dengan deteksi fault memakai XC2C64A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi Kasus 2: Pengendali urutan daya server berbasis CoolRunner-II pada Bab 23 (Studi Kasus Terpadu dan Transisi Menuju Arsitektur FPGA) (melibatkan CoolRunner-II, XC2C64A, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus 2: pengendali urutan daya server berbasis coolrunner-ii</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus 2: pengendali urutan daya server berbasis coolrunner-ii (acuan numerik: 10 ms, 31 µA, 55%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus 2: pengendali urutan daya server berbasis coolrunner-ii</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan nyala dipicu tombol power: aktifkan EN_5V, tunggu PG_5V=1 selama 10 ms, aktifkan EN_3V3, tunggu PG_3V3=1, lanjut EN_1V8 dan EN_1V2. Jika salah satu sinyal Power-Good (PG) jatuh, matikan seluruh rel terbalik dan nyalakan LED fault. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas: prescaler + timer 10 ms (20 MC) + FSM 6-state (3 FF) + latch fault (4 MC) + logika kontrol (8 MC) = 35 MC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>XC2C64A (64 MC, 4 FB, instant-on, VCC 1,8 V dengan I/O bank 3,3 V, standby ~31 µA typ) langsung mengawasi papan tepat saat daya masuk tanpa chip boot tambahan. Utilisasi 55% memberi cadangan besar untuk tambahan sensor suhu. Latihan: (1) Tambahkan mekanisme retry otomatis 3 kali sebelum latch mati permanen. (2) Mengapa FPGA SRAM tidak cocok untuk tugas pengawas awal rel daya ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit MOSFET load switch atau regulator DC-DC eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi industri paling hidup dari CPLD modern hingga hari ini. Bahasan ini dilanjutkan menuju "Daftar periksa pemilihan akhir: TTL vs GAL vs CPLD".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan delay loop sederhana tanpa memantau umpan balik pin Power-Good (PG) dari setiap regulator.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa pemilihan akhir: TTL vs GAL vs CPLD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pohon keputusan terukur berdasarkan jumlah fungsi, daya, tegangan, delay, dan biaya BOM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Daftar periksa pemilihan akhir: TTL vs GAL vs CPLD pada Bab 23 (Studi Kasus Terpadu dan Transisi Menuju Arsitektur FPGA) (melibatkan TTL, GAL, CPLD, GAL22V10, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada daftar periksa pemilihan akhir: ttl vs gal vs cpld</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada daftar periksa pemilihan akhir: ttl vs gal vs cpld</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait daftar periksa pemilihan akhir: ttl vs gal vs cpld</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: 1–2 gerbang sederhana → single-gate 74LVC1Gxx. Dekoder 5 V kecil / pemeliharaan lama → GAL22V10 (perhatikan status EOL). Glue logic 32–512 MC, multi-tegangan, instant-on, JTAG ISP → CPLD (MAX 3000A / CoolRunner-II atau penerus modern). Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan 15–25% margin cadangan makrocell dan pastikan ketersediaan stok jangka panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada proyek baru dengan 48 makrocell dan antarmuka campuran 1,8 V / 3,3 V bertenaga baterai, pohon keputusan langsung menunjuk keluarga CoolRunner-II XC2C64A (bukan 10 IC 74HC dan bukan MAX 3000A 3,3 V). Latihan: (1) Pilih teknologi untuk kebutuhan hanya 1 gerbang inverter di papan sempit. (2) Mengapa status siklus hidup (active vs EOL) wajib diperiksa sebelum merancang produk massal?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan harga distributor real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Pedoman praktis langsung pakai untuk insinyur sistem. Bahasan ini dilanjutkan menuju "Panduan audit desain CPLD sebelum fabrikasi papan".</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih perangkat klasik yang sudah berstatus End-of-Life (EOL) untuk desain produk massal baru berumur 10 tahun.</p>

  </details>

  <details>
  <summary><h3>D. Panduan audit desain CPLD sebelum fabrikasi papan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi 6 gerbang kesiapan produksi: pin-locking, margin timing, tegangan I/O, JTAG ISP, decoupling, dan pin tak terpakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Panduan audit desain CPLD sebelum fabrikasi papan pada Bab 23 (Studi Kasus Terpadu dan Transisi Menuju Arsitektur FPGA) (melibatkan CPLD, JTAG, XC2C64A)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada panduan audit desain cpld sebelum fabrikasi papan</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada panduan audit desain cpld sebelum fabrikasi papan (acuan numerik: 85%, 0 ns, 100 nF, 3 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait panduan audit desain cpld sebelum fabrikasi papan</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit mencakup: (1) Laporan fitting ≤ 85% MC, (2) STA slack ≥ 0 ns pada slow &amp; fast corner, (3) Kesesuaian V_IH/V_IL dan 5 V-tolerant, (4) Header JTAG + pull-down TCK, (5) Kapasitor 100 nF dekat tiap VCC, (6) Tidak ada pin input floating. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap gerbang wajib memiliki bukti numerik/laporan tertulis sebelum status Ready for Gerber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat audit desain XC2C64A, ditemukan pin VCCAUX lupa disambung ke 3,3 V dan 3 pin input belum diberi pull-up. Kedua masalah diperbaiki di skema dalam 10 menit, menyelamatkan biaya cetak ulang prototipe papan 4-lapis. Latihan: (1) Tambahkan 2 butir audit khusus bila desain menggunakan fitur open-drain. (2) Mengapa penting mencocokkan laporan pinout .pin dengan simbol skema KiCad/Altium?</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa khusus tingkat papan PLD/CPLD.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup operasional yang konsisten dengan format buku sebelumnya. Bahasan ini dilanjutkan menuju "Jembatan menuju rumpun FPGA dan desain IC digital lanjut".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim berkas Gerber sebelum mengunci pinout dan menjalankan ulang fitter.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan menuju rumpun FPGA dan desain IC digital lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kompetensi yang sudah tuntas di Buku 32 serta memetakan konsep baru yang akan dipelajari di rumpun FPGA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Jembatan menuju rumpun FPGA dan desain IC digital lanjut pada Bab 23 (Studi Kasus Terpadu dan Transisi Menuju Arsitektur FPGA) (melibatkan PLA, PAL, GAL, OTP, JTAG)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada jembatan menuju rumpun fpga dan desain ic digital lanjut</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada jembatan menuju rumpun fpga dan desain ic digital lanjut</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait jembatan menuju rumpun fpga dan desain ic digital lanjut</li>
    <li>Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Buku 32 telah dituntaskan logika dua tingkat SOP (PLA/PAL/GAL), sakelar OTP/E2CMOS/FZP, makrocell, ekspander, ISP JTAG, FSM, dan STA dasar CPLD. Batas menuju desain berskala ribuan hingga jutaan gerbang beralih ke arsitektur berbasis Look-Up Table (LUT), routing terprogram bersegmen, Block RAM, dan DSP slice. Sumber: Texas Instruments PAL16L8; Lattice GAL22V10; Altera MAX 3000A; Xilinx CoolRunner-II DS311.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta estafet: SPLD/CPLD (Buku 32) → FPGA &amp; Desain IC Digital / VLSI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat kebutuhan proyek melampaui 512 makrocell — misalnya pemrosesan citra kamera real-time, protokol Ethernet Gigabit, atau prosesor soft-core — insinyur berpindah dari CPLD ke FPGA. Seluruh kemampuan Verilog/VHDL, FSM Moore/Mealy, sinkronizer 2-FF, dan analisis timing dari Buku 32 langsung menjadi modal utama di sana! Latihan: (1) Sebutkan tiga perbedaan struktural terbesar antara CPLD dan FPGA. (2) Bagian mana dari kode Verilog CPLD yang dapat langsung digunakan ulang di FPGA?</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan kembali Batas Cakupan: buku ini TIDAK membahas arsitektur internal FPGA (dibahas di rumpun Desain IC Digital, VLSI, dan FPGA).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 23 bab secara utuh dan terarah ke kelanjutan kurikulum. Bahasan ini dilanjutkan menuju penutup evaluasi buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas bahasan CPLD dengan detail bitstream SRAM, DSP slice, atau PLL kompleks milik FPGA.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ul>
  <li>Texas Instruments (1992). PAL16L8 / PAL16R8 Programmable Array Logic Data Sheet, Revised September 1992. https://www.engrcs.com/components/PAL16L8.pdf</li>
  <li>Lattice Semiconductor. GAL22LV10 / GAL22V10D Data Sheet (v06). https://www.latticesemi.com/view_document?document_id=118</li>
  <li>Altera Corporation (now Intel). MAX 3000A Programmable Logic Device Family Data Sheet (m3000a). https://www.mouser.com/datasheet/2/612/m3000a-1299426.pdf</li>
  <li>Xilinx, Inc. (now AMD) (2004–2008). DS311 XC2C64A CoolRunner-II CPLD Data Sheet. https://docs.amd.com/api/khub/documents/UtKLibA3ai3f0m~JD8BVRw/content</li>
  <li>Mano, M. M., &amp; Ciletti, M. D. (2018). Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog (6th ed.). Pearson.</li>
  <li>Harris, D. M., &amp; Harris, S. L. (2007). Digital Design and Computer Architecture. Morgan Kaufmann.</li>
</ul>
</details>
